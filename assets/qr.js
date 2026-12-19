/* ToolKaro QR encoder — written for this project, no third-party code.
   Byte mode, error-correction level M, versions 1-10 (up to ~213 bytes).
   Fixed mask pattern 0; format information encodes the mask, so any
   standard QR reader decodes it. Renders to SVG string or canvas. */
(function (global) {
  'use strict';

  // GF(256) tables, primitive polynomial x^8+x^4+x^3+x^2+1 (0x11d)
  var EXP = new Array(512), LOG = new Array(256);
  (function () {
    var x = 1;
    for (var i = 0; i < 255; i++) { EXP[i] = x; LOG[x] = i; x <<= 1; if (x & 0x100) x ^= 0x11d; }
    for (var j = 255; j < 512; j++) EXP[j] = EXP[j - 255];
  })();
  function gmul(a, b) { return (a === 0 || b === 0) ? 0 : EXP[LOG[a] + LOG[b]]; }

  function rsGenerator(deg) {
    var poly = [1];
    for (var i = 0; i < deg; i++) {
      var next = new Array(poly.length + 1).fill(0);
      for (var j = 0; j < poly.length; j++) {
        next[j] ^= gmul(poly[j], EXP[i]);       // multiply by alpha^i
        next[j + 1] ^= poly[j];                  // multiply by x
      }
      poly = next;
    }
    return poly; // coefficients, highest degree last
  }
  function rsEncode(data, ecLen) {
    var gen = rsGenerator(ecLen); // length ecLen+1, gen[ecLen] = 1
    var res = new Array(ecLen).fill(0);
    for (var i = 0; i < data.length; i++) {
      var factor = data[i] ^ res[ecLen - 1];
      // shift register down
      for (var j = ecLen - 1; j > 0; j--) res[j] = res[j - 1];
      res[0] = 0;
      if (factor !== 0) {
        for (var k = 0; k < ecLen; k++) res[k] ^= gmul(gen[k], factor);
      }
    }
    return res.reverse();
  }

  // EC level M block table: [ecCodewordsPerBlock, [[blockCount, dataCodewordsPerBlock], ...]]
  var BLOCKS_M = {
    1: [10, [[1, 16]]],
    2: [16, [[1, 28]]],
    3: [26, [[1, 44]]],
    4: [18, [[2, 32]]],
    5: [24, [[2, 43]]],
    6: [16, [[4, 27]]],
    7: [18, [[4, 31]]],
    8: [22, [[2, 38], [2, 39]]],
    9: [22, [[3, 36], [2, 37]]],
    10: [26, [[4, 43], [1, 44]]]
  };
  var ALIGN = {
    1: [], 2: [6, 18], 3: [6, 22], 4: [6, 26], 5: [6, 30], 6: [6, 34],
    7: [6, 22, 38], 8: [6, 24, 42], 9: [6, 26, 46], 10: [6, 28, 50]
  };
  var REMAINDER = { 1: 0, 2: 7, 3: 7, 4: 7, 5: 7, 6: 7, 7: 0, 8: 0, 9: 0, 10: 0 };

  function dataCapacity(version) {
    return BLOCKS_M[version][1].reduce(function (s, g) { return s + g[0] * g[1]; }, 0);
  }
  function utf8Bytes(str) {
    var out = [];
    var encoded = unescape(encodeURIComponent(str));
    for (var i = 0; i < encoded.length; i++) out.push(encoded.charCodeAt(i));
    return out;
  }

  function buildCodewords(bytes, version) {
    var cap = dataCapacity(version);
    var bits = [];
    function push(val, len) { for (var i = len - 1; i >= 0; i--) bits.push((val >> i) & 1); }
    push(0x4, 4); // byte mode
    push(bytes.length, version >= 10 ? 16 : 8);
    bytes.forEach(function (b) { push(b, 8); });
    var capBits = cap * 8;
    var term = Math.min(4, capBits - bits.length);
    for (var i = 0; i < term; i++) bits.push(0);
    while (bits.length % 8 !== 0) bits.push(0);
    var pads = [0xec, 0x11], p = 0;
    while (bits.length < capBits) { push(pads[p % 2], 8); p++; }
    var data = [];
    for (var j = 0; j < bits.length; j += 8) {
      var v = 0; for (var k = 0; k < 8; k++) v = (v << 1) | bits[j + k];
      data.push(v);
    }
    // split into blocks, compute EC, interleave
    var ecLen = BLOCKS_M[version][0], groups = BLOCKS_M[version][1];
    var blocks = [], offset = 0;
    groups.forEach(function (g) {
      for (var n = 0; n < g[0]; n++) {
        var block = data.slice(offset, offset + g[1]); offset += g[1];
        blocks.push({ data: block, ec: rsEncode(block, ecLen) });
      }
    });
    var out = [], maxLen = Math.max.apply(null, blocks.map(function (b) { return b.data.length; }));
    for (var a = 0; a < maxLen; a++) blocks.forEach(function (b) { if (a < b.data.length) out.push(b.data[a]); });
    for (var c = 0; c < ecLen; c++) blocks.forEach(function (b) { out.push(b.ec[c]); });
    return out;
  }

  function bchRemainder(value, gen) {
    var d = 0; while ((1 << d) <= gen) d++; d--; // degree of gen
    var rem = value;
    for (var i = 30; i >= d; i--) if (rem & (1 << i)) rem ^= gen << (i - d);
    return rem;
  }
  function formatBits(mask) {
    var data = (0x0 << 3) | mask; // EC level M indicator = 00
    var rem = bchRemainder(data << 10, 0x537);
    return ((data << 10) | rem) ^ 0x5412;
  }
  function versionBits(version) {
    var rem = bchRemainder(version << 12, 0x1f25);
    return (version << 12) | rem;
  }

  function makeMatrix(text) {
    var bytes = utf8Bytes(text);
    var version = 0;
    for (var v = 1; v <= 10; v++) {
      var headerBits = 4 + (v >= 10 ? 16 : 8);
      if (headerBits + bytes.length * 8 <= dataCapacity(v) * 8) { version = v; break; }
    }
    if (!version) throw new Error('Text too long for QR code');
    var size = 17 + version * 4;
    var mod = [], fn = [];
    for (var r = 0; r < size; r++) { mod.push(new Array(size).fill(0)); fn.push(new Array(size).fill(false)); }
    function set(row, col, val) {
      if (row >= 0 && row < size && col >= 0 && col < size) { mod[row][col] = val; fn[row][col] = true; }
    }
    // finder patterns + separators
    function finder(row, col) {
      for (var dr = -1; dr <= 7; dr++) for (var dc = -1; dc <= 7; dc++) {
        var inRing = (dr >= 0 && dr <= 6 && (dc === 0 || dc === 6)) ||
                     (dc >= 0 && dc <= 6 && (dr === 0 || dr === 6));
        var inCore = dr >= 2 && dr <= 4 && dc >= 2 && dc <= 4;
        set(row + dr, col + dc, (inRing || inCore) ? 1 : 0);
      }
    }
    finder(0, 0); finder(0, size - 7); finder(size - 7, 0);
    // timing
    for (var i = 8; i < size - 8; i++) { set(6, i, i % 2 === 0 ? 1 : 0); set(i, 6, i % 2 === 0 ? 1 : 0); }
    // alignment patterns
    var centers = ALIGN[version];
    centers.forEach(function (cr) {
      centers.forEach(function (cc) {
        if ((cr === 6 && cc === 6) || (cr === 6 && cc === size - 7) || (cr === size - 7 && cc === 6)) return;
        for (var dr = -2; dr <= 2; dr++) for (var dc = -2; dc <= 2; dc++) {
          set(cr + dr, cc + dc, Math.max(Math.abs(dr), Math.abs(dc)) !== 1 ? 1 : 0);
        }
      });
    });
    // reserve format info areas (values filled after data placement)
    for (var f = 0; f < 9; f++) { if (!fn[8][f]) set(8, f, 0); if (!fn[f][8]) set(f, 8, 0); }
    for (var g = 0; g < 8; g++) { set(8, size - 1 - g, 0); set(size - 1 - g, 8, 0); }
    set(size - 8, 8, 1); // dark module
    // version information
    if (version >= 7) {
      var vb = versionBits(version);
      for (var t = 0; t < 18; t++) {
        var bit = (vb >> t) & 1;
        set(Math.floor(t / 3), (t % 3) + size - 11, bit);
        set((t % 3) + size - 11, Math.floor(t / 3), bit);
      }
    }
    // data bits
    var codewords = buildCodewords(bytes, version);
    var bits = [];
    codewords.forEach(function (cw) { for (var b = 7; b >= 0; b--) bits.push((cw >> b) & 1); });
    for (var rb = 0; rb < REMAINDER[version]; rb++) bits.push(0);
    var mask = 0, idx = 0, upward = true;
    for (var col = size - 1; col > 0; col -= 2) {
      if (col === 6) col = 5;
      for (var step = 0; step < size; step++) {
        var row = upward ? size - 1 - step : step;
        for (var dc = 0; dc < 2; dc++) {
          var c = col - dc;
          if (!fn[row][c]) {
            var bit = idx < bits.length ? bits[idx++] : 0;
            if ((row + c) % 2 === 0) bit ^= 1; // mask 0
            mod[row][c] = bit;
          }
        }
      }
      upward = !upward;
    }
    // format information
    var fb = formatBits(mask);
    for (var k = 0; k < 15; k++) {
      var m = (fb >> k) & 1;
      if (k < 6) set(k, 8, m); else if (k < 8) set(k + 1, 8, m); else set(size - 15 + k, 8, m);
      if (k < 8) set(8, size - 1 - k, m); else if (k < 9) set(8, 15 - k, m); else set(8, 15 - k - 1, m);
    }
    set(size - 8, 8, 1);
    return { modules: mod, size: size, version: version };
  }

  function toSVG(text, px) {
    var qr = makeMatrix(text), size = qr.size, quiet = 4, total = size + quiet * 2;
    var path = '';
    for (var r = 0; r < size; r++) for (var c = 0; c < size; c++) {
      if (qr.modules[r][c]) path += 'M' + (c + quiet) + ' ' + (r + quiet) + 'h1v1h-1z';
    }
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + total + ' ' + total +
      '" width="' + (px || 220) + '" height="' + (px || 220) + '" role="img" aria-label="QR code">' +
      '<rect width="' + total + '" height="' + total + '" fill="#ffffff"/>' +
      '<path d="' + path + '" fill="#111111"/></svg>';
  }
  function drawCanvas(canvas, text, px) {
    var qr = makeMatrix(text), size = qr.size, quiet = 4, total = size + quiet * 2;
    var scale = Math.max(1, Math.floor((px || 512) / total));
    canvas.width = canvas.height = total * scale;
    var ctx = canvas.getContext('2d');
    ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = '#111111';
    for (var r = 0; r < size; r++) for (var c = 0; c < size; c++) {
      if (qr.modules[r][c]) ctx.fillRect((c + quiet) * scale, (r + quiet) * scale, scale, scale);
    }
    return canvas;
  }

  var api = { makeMatrix: makeMatrix, toSVG: toSVG, drawCanvas: drawCanvas, _rsEncode: rsEncode, _formatBits: formatBits };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  global.TKQR = api;
})(typeof window !== 'undefined' ? window : globalThis);
