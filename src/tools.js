/* ToolKaro tools — all calculations run in the browser. Nothing is uploaded. */
(function (global) {
'use strict';

/* ---------- pure logic (unit-tested in Node) ---------- */
function parseDate(s) {
if (!s) return null;
var p = s.split('-'); if (p.length!== 3) return null;
var d = new Date(+p[0], +p[1] - 1, +p[2]);
return isNaN(d)? null: d;
}
function fmtDate(d) {
var months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
return d.getDate() + ' ' + months[d.getMonth()] + ' ' + d.getFullYear();
}
function ageOn(dob, on) {
var years = on.getFullYear() - dob.getFullYear();
var months = on.getMonth() - dob.getMonth();
var days = on.getDate() - dob.getDate();
if (days < 0) {
months--;
var prevMonthDays = new Date(on.getFullYear(), on.getMonth(), 0).getDate();
days += prevMonthDays;
if (dob.getDate() > prevMonthDays && on.getDate() >= prevMonthDays) days = on.getDate();
}
if (months < 0) { years--; months += 12;}
var totalDays = Math.round((on - dob) / 86400000);
return { years: years, months: months, days: days, totalDays: totalDays};
}
function bornBetween(on, minAge, maxAge, relax) {
// eligible if age >= minAge and age <= maxAge+relax (completed years, typical wording)
var latest = new Date(on.getFullYear() - minAge, on.getMonth(), on.getDate());
var earliest = new Date(on.getFullYear() - (maxAge + relax) - 1, on.getMonth(), on.getDate() + 1);
return { earliest: earliest, latest: latest};
}
var CGPA_PRESETS = {
cbse: { mult: 9.5, offset: 0, label: 'CBSE / DU: CGPA x 9.5'},
anna: { mult: 10, offset: 0, label: 'Anna University: CGPA x 10'},
'vtu-new': { mult: 10, offset: 0, label: 'VTU 2021/2022: CGPA x 10'},
'vtu-old': { mult: 10, offset: -7.5, label: 'VTU 2015/2017/2018: (CGPA - 0.75) x 10'},
jntuh: { mult: 10, offset: -5, label: 'JNTUH: (CGPA - 0.5) x 10'},
aktu: { mult: 10, offset: 0, label: 'AKTU: CGPA x 10'}
};
function cgpaToPct(cgpa, mult, offset) { return cgpa * mult + offset;}
function pctToCgpa(pct, mult, offset) { return (pct - offset) / mult;}

function marksPercentage(rows) {
var obt = 0, max = 0;
rows.forEach(function (r) { if (isFinite(r.obtained) && isFinite(r.max) && r.max > 0) { obt += r.obtained; max += r.max;}});
return { obtained: obt, max: max, pct: max? obt / max * 100: NaN};
}
function bestOf5(m, mode) {
// m: {eng, lang2, maths, science, sst, skill} skill may be NaN
var rest = [m.maths, m.science, m.sst];
if (isFinite(m.skill)) rest.push(m.skill);
var sorted = rest.slice().sort(function (a, b) { return b - a;});
var picked, dropped = [];
if (mode === 'official') { picked = [m.eng, m.lang2].concat(sorted.slice(0, 3)); dropped = sorted.slice(3);}
else if (mode === 'english4') {
var others = [m.lang2].concat(rest).sort(function (a, b) { return b - a;});
picked = [m.eng].concat(others.slice(0, 4)); dropped = others.slice(4);
} else if (mode === 'plain5') {
var all = [m.eng, m.lang2].concat(rest).sort(function (a, b) { return b - a;});
picked = all.slice(0, 5); dropped = all.slice(5);
} else { picked = [m.eng, m.lang2].concat(rest);}
var total = picked.reduce(function (s, v) { return s + v;}, 0);
return { picked: picked, dropped: dropped, total: total, outOf: picked.length * 100, pct: total / picked.length};
}
function internalCalc(components, extMax, targetTotal) {
var contribution = 0, weightSum = 0;
components.forEach(function (c) {
if (isFinite(c.scored) && isFinite(c.max) && c.max > 0 && isFinite(c.weight)) {
contribution += c.scored / c.max * c.weight; weightSum += c.weight;
}
});
var extWeight = 100 - weightSum;
var needed = extWeight > 0? (targetTotal - contribution) / extWeight * extMax: NaN;
return { contribution: contribution, weightSum: weightSum, extWeight: extWeight, neededExternal: needed};
}
function attendance(attended, total, targetPct) {
var t = targetPct / 100;
var pct = total > 0? attended / total * 100: NaN;
var canBunk = Math.floor(attended / t - total);
var needAttend = Math.ceil((t * total - attended) / (1 - t));
return { pct: pct, canBunk: Math.max(0, canBunk), needAttend: Math.max(0, needAttend)};
}
var LAND_SQFT = { sqft: 1, sqm: 10.7639104, cent: 435.6, are: 1076.39104, acre: 43560,
marla: 272.25, marlaSociety: 225, kanal: 5445, gaj: 9, guntha: 1089, hectare: 107639.104};
function landConvert(value, from, to, marlaType) {
function factor(u) { return u === 'marla' && marlaType === 'society'? LAND_SQFT.marlaSociety: LAND_SQFT[u];}
var sqft = value * factor(from);
return { sqft: sqft, result: sqft / factor(to)};
}
function parse712(s) {
var m = String(s).trim().match(/^(\d+)\.(\d{1,2})\.(\d{1,2})$/);
if (!m) return null;
var sqm = (+m[1]) * 10000 + (+m[2]) * 100 + (+m[3]);
return { sqm: sqm, guntha: sqm / 101.17141, acre: sqm / 4046.8564, sqft: sqm * 10.7639104};
}
var ONES = ['Zero','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven','Twelve','Thirteen','Fourteen','Fifteen','Sixteen','Seventeen','Eighteen','Nineteen'];
var TENS = ['', '', 'Twenty','Thirty','Forty','Fifty','Sixty','Seventy','Eighty','Ninety'];
function twoDigits(n) {
if (n < 20) return ONES[n];
return TENS[Math.floor(n / 10)] + (n % 10? '-' + ONES[n % 10]: '');
}
function threeDigits(n) {
var h = Math.floor(n / 100), r = n % 100;
return (h? ONES[h] + ' Hundred' + (r? ' ': ''): '') + (r? twoDigits(r): '');
}
function wordsIndian(n) {
if (n === 0) return 'Zero';
var parts = [];
var crore = Math.floor(n / 1e7); n %= 1e7;
var lakh = Math.floor(n / 1e5); n %= 1e5;
var thousand = Math.floor(n / 1e3); n %= 1e3;
if (crore) parts.push(wordsIndian(crore) + ' Crore');
if (lakh) parts.push(twoDigits(lakh) + ' Lakh');
if (thousand) parts.push(twoDigits(thousand) + ' Thousand');
if (n) parts.push(threeDigits(n));
return parts.join(' ');
}
function wordsIntl(n) {
if (n === 0) return 'Zero';
var scales = [[1e12, 'Trillion'], [1e9, 'Billion'], [1e6, 'Million'], [1e3, 'Thousand']];
var parts = [];
scales.forEach(function (s) {
var q = Math.floor(n / s[0]);
if (q) { parts.push(threeDigits(q) + ' ' + s[1]); n %= s[0];}
});
if (n) parts.push(threeDigits(n));
return parts.join(' ');
}
function amountInWords(amount, system) {
var rupees = Math.floor(amount);
var paise = Math.round((amount - rupees) * 100);
if (paise === 100) { rupees++; paise = 0;}
var fn = system === 'intl'? wordsIntl: wordsIndian;
var out = 'Rupees ' + fn(rupees);
if (paise) out += ' and ' + twoDigits(paise) + ' Paise';
return out + ' Only';
}
function upiLink(vpa, name, amount, note) {
var q = ['pa=' + encodeURIComponent(vpa.trim())];
if (name && name.trim()) q.push('pn=' + encodeURIComponent(name.trim()));
if (isFinite(amount) && amount > 0) q.push('am=' + amount.toFixed(2));
q.push('cu=INR');
if (note && note.trim()) q.push('tn=' + encodeURIComponent(note.trim()));
return 'upi://pay?' + q.join('&');
}
function waLink(cc, phone, message) {
var num = String(cc).replace(/\D/g, '') + String(phone).replace(/\D/g, '').replace(/^0+/, '');
var url = 'https://wa.me/' + num;
if (message && message.trim()) url += '?text=' + encodeURIComponent(message.trim());
return url;
}
function dateDuration(start, end, includeEnd) {
var sign = end >= start? 1: -1;
var a = sign > 0? start: end, b = sign > 0? end: start;
var totalDays = Math.round((b - a) / 86400000) + (includeEnd? 1: 0);
var ymd = ageOn(a, b);
if (includeEnd) { var t = ageOn(a, new Date(b.getFullYear(), b.getMonth(), b.getDate() + 1)); ymd = t;}
var business = 0, d = new Date(a);
var endIncl = includeEnd? b: new Date(b.getFullYear(), b.getMonth(), b.getDate() - 1);
while (d <= endIncl) { var dow = d.getDay(); if (dow!== 0 && dow!== 6) business++; d.setDate(d.getDate() + 1);}
return { years: ymd.years, months: ymd.months, days: ymd.days, totalDays: totalDays,
weeks: Math.floor(totalDays / 7), remDays: totalDays % 7, businessDays: business, sign: sign};
}
function cupsToGrams(cups, gramsPerCup) { return cups * gramsPerCup;}

/* stylish name generation */
var STYLE_MAPS = [
{ name: 'Small caps', map: 'ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀꜱᴛᴜᴠᴡxʏᴢ'},
{ name: 'Bold', map: '𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙', lower: '𝐚𝐛𝐜𝐝𝐞𝐟𝐠𝐡𝐢𝐣𝐤𝐥𝐦𝐧𝐨𝐩𝐪𝐫𝐬𝐭𝐮𝐯𝐰𝐱𝐲𝐳'},
{ name: 'Italic', map: '𝘈𝘉𝘊𝘋𝘌𝘍𝘎𝘏𝘐𝘑𝘒𝘓𝘔𝘕𝘖𝘗𝘘𝘙𝘚𝘛𝘜𝘝𝘞𝘟𝘠𝘡', lower: '𝘢𝘣𝘤𝘥𝘦𝘧𝘨𝘩𝘪𝘫𝘬𝘭𝘮𝘯𝘰𝘱𝘲𝘳𝘴𝘵𝘶𝘷𝘸𝘹𝘺𝘻'},
{ name: 'Gothic', map: '𝔄𝔅ℭ𝔇𝔈𝔉𝔊ℌℑ𝔍𝔎𝔏𝔐𝔑𝔒𝔓𝔔ℜ𝔖𝔗𝔘𝔙𝔚𝔛𝔜ℨ', lower: '𝔞𝔟𝔠𝔡𝔢𝔣𝔤𝔥𝔦𝔧𝔨𝔩𝔪𝔫𝔬𝔭𝔮𝔯𝔰𝔱𝔲𝔳𝔴𝔵𝔶𝔷'},
{ name: 'Script', map: '𝒜ℬ𝒞𝒟ℰℱ𝒢ℋℐ𝒥𝒦ℒℳ𝒩𝒪𝒫𝒬ℛ𝒮𝒯𝒰𝒱𝒲𝒳𝒴𝒵', lower: '𝒶𝒷𝒸𝒹ℯ𝒻ℊ𝒽𝒾𝒿𝓀𝓁𝓂𝓃ℴ𝓅𝓆𝓇𝓈𝓉𝓊𝓋𝓌𝓍𝓎𝓏'},
{ name: 'Bubble', map: 'ⒶⒷⒸⒹⒺⒻⒼⒽⒾⒿⓀⓁⓂⓃⓄⓅⓆⓇⓈⓉⓊⓋⓌⓍⓎⓏ', lower: 'ⓐⓑⓒⓓⓔⓕⓖⓗⓘⓙⓚⓛⓜⓝⓞⓟⓠⓡⓢⓣⓤⓥⓦⓧⓨⓩ'},
{ name: 'Full width', map: 'ＡＢＣＤＥＦＧＨＩＪＫＬＭＮＯＰＱＲＳＴＵＶＷＸＹＺ', lower: 'ａｂｃｄｅｆｇｈｉｊｋｌｍｎｏｐｑｒｓｔｕｖｗｘｙｚ'}
];
var FRAMES = [['꧁', '꧂'], ['亗', '亗'], ['乂', '乂'], ['★彡', '彡★'], ['『', '』'], [''],
['×͜×', ''], ['⚡', '⚡'], ['☠', '☠'], ['♛', '♛'], ['༺', '༻'], ['ᴮᴼˢˢ', ''], ['', 'ᴮᴼˢˢ'], ['꧁༒', '༒꧂']];
function mapStyle(text, style) {
var upper = Array.from(style.map), lower = style.lower? Array.from(style.lower): upper;
return Array.from(text).map(function (ch) {
if (ch >= 'A' && ch <= 'Z') return upper[ch.charCodeAt(0) - 65];
if (ch >= 'a' && ch <= 'z') return lower[ch.charCodeAt(0) - 97];
if (ch === ' ') return 'ㅤ'; // invisible space used in game names
return ch;
}).join('');
}
function charCount(s) { return Array.from(s).length;}
function stylishNames(base, limit) {
var clean = base.trim().replace(/\s+/g, ' ');
if (!clean) return [];
var out = [], seen = {};
function add(name, label) {
if (!seen[name]) { seen[name] = 1; out.push({ name: name, label: label, count: charCount(name), fits: charCount(name) <= limit});}
}
STYLE_MAPS.forEach(function (st) { add(mapStyle(clean, st), st.name);});
FRAMES.forEach(function (f, i) {
var st = STYLE_MAPS[i % 3]; // small caps / bold / italic rotate
add(f[0] + mapStyle(clean, st) + f[1], st.name + ' with frame');
});
add(clean.toUpperCase(), 'Plain caps');
add('亗' + clean + '亗', 'Plain with frame');
return out;
}

/* ---------- result sharing (pure, unit-tested) ---------- */
function buildShareText(title, resultText) {
var t = String(title || 'ToolKaro tool').trim();
var r = String(resultText || '').replace(/\s+/g, ' ').trim();
if (r.length > 220) r = r.slice(0, 217).trim() + '…';
return r ? t + ': ' + r : t + ' — free, no sign-up, runs in your browser.';
}
function shareLinks(text, url) {
var e = encodeURIComponent;
return {
whatsapp: 'https://wa.me/?text=' + e(text + '\n' + url),
facebook: 'https://www.facebook.com/sharer/sharer.php?u=' + e(url) + '&quote=' + e(text),
x: 'https://twitter.com/intent/tweet?text=' + e(text) + '&url=' + e(url),
telegram: 'https://t.me/share/url?url=' + e(url) + '&text=' + e(text)
};
}


var api = { parseDate: parseDate, fmtDate: fmtDate, ageOn: ageOn, bornBetween: bornBetween,
CGPA_PRESETS: CGPA_PRESETS, cgpaToPct: cgpaToPct, pctToCgpa: pctToCgpa,
marksPercentage: marksPercentage, bestOf5: bestOf5, internalCalc: internalCalc,
attendance: attendance, LAND_SQFT: LAND_SQFT, landConvert: landConvert, parse712: parse712,
wordsIndian: wordsIndian, wordsIntl: wordsIntl, amountInWords: amountInWords,
upiLink: upiLink, waLink: waLink, dateDuration: dateDuration, cupsToGrams: cupsToGrams,
stylishNames: stylishNames, charCount: charCount,
buildShareText: buildShareText, shareLinks: shareLinks};
if (typeof module!== 'undefined' && module.exports) module.exports = api;
global.TK = api;

/* ---------- DOM wiring (browser only) ---------- */
if (typeof document === 'undefined') return;
function $(root, sel) { return root.querySelector(sel);}
function val(root, name) { var el = root.querySelector('[name="' + name + '"]'); return el? el.value: '';}
function num(root, name) { var v = parseFloat(val(root, name)); return isFinite(v)? v: NaN;}
function fmt(n, dp) {
if (!isFinite(n)) return '—';
return n.toLocaleString('en-IN', { minimumFractionDigits: 0, maximumFractionDigits: dp == null? 2: dp});
}
function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c];});}
function resultBox(form, html) { var r = $(form, '.result'); if (r) r.innerHTML = html;}
function big(label, value, sub) {
return '<div class="result-main"><span class="result-label">' + label + '</span>' +
'<span class="result-value">' + value + '</span>' + (sub? '<span class="result-sub">' + sub + '</span>': '') + '</div>';
}
function copyText(text, btn) {
function done() { if (btn) { var old = btn.textContent; btn.textContent = 'Copied'; setTimeout(function () { btn.textContent = old;}, 1400);}}
if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, done);
else {
var ta = document.createElement('textarea'); ta.value = text; document.body.appendChild(ta);
ta.select(); try { document.execCommand('copy');} catch (e) {} ta.remove(); done();
}
}

var ROW_TEMPLATES = {
subjects: function (i) {
return '<div class="row-line"><input class="input" name="sname" placeholder="Subject ' + i + '" aria-label="Subject name">' +
'<input class="input" name="sobt" type="number" inputmode="decimal" placeholder="Obtained" aria-label="Marks obtained">' +
'<input class="input" name="smax" type="number" inputmode="decimal" placeholder="Out of" value="100" aria-label="Maximum marks"></div>';
},
components: function (i) {
return '<div class="row-line"><input class="input" name="cname" placeholder="Component ' + i + '" aria-label="Component name">' +
'<input class="input" name="cscored" type="number" inputmode="decimal" placeholder="Scored" aria-label="Marks scored">' +
'<input class="input" name="cmax" type="number" inputmode="decimal" placeholder="Out of" aria-label="Component maximum">' +
'<input class="input" name="cweight" type="number" inputmode="decimal" placeholder="Weight %" aria-label="Weight percent"></div>';
},
ledger: function (i) {
return '<div class="row-line"><input class="input" name="lname" placeholder="Subject ' + i + '" aria-label="Subject name">' +
'<input class="input" name="latt" type="number" inputmode="numeric" placeholder="Attended" aria-label="Classes attended">' +
'<input class="input" name="ltot" type="number" inputmode="numeric" placeholder="Total" aria-label="Total classes"></div>';
}
};
function initRows(form) {
form.querySelectorAll('[data-rows]').forEach(function (box) {
var kind = box.getAttribute('data-rows');
var count = kind === 'subjects'? 5: kind === 'components'? 3: 3;
for (var i = 1; i <= count; i++) box.insertAdjacentHTML('beforeend', ROW_TEMPLATES[kind](i));
});
form.querySelectorAll('[data-add]').forEach(function (btn) {
btn.addEventListener('click', function () {
var kind = btn.getAttribute('data-add');
var box = form.querySelector('[data-rows="' + kind + '"]');
box.insertAdjacentHTML('beforeend', ROW_TEMPLATES[kind](box.children.length + 1));
form.dispatchEvent(new Event('input', { bubbles: true}));
});
});
}
function readRows(form, names) {
var cols = names.map(function (n) { return form.querySelectorAll('[name="' + n + '"]');});
var rows = [];
for (var i = 0; i < cols[0].length; i++) {
var row = {};
names.forEach(function (n, j) { row[n] = cols[j][i]? cols[j][i].value: '';});
rows.push(row);
}
return rows;
}

var HANDLERS = {
age: function (form) {
var dob = parseDate(val(form, 'dob')), on = parseDate(val(form, 'ason')) || new Date();
if (!dob) { resultBox(form, '<p class="hint">Enter your date of birth to see your exact age on the cut-off date.</p>'); return;}
var a = ageOn(dob, on);
var html = big('Age on ' + fmtDate(on), a.years + ' years ' + a.months + ' months ' + a.days + ' days',
fmt(a.totalDays) + ' days in total');
var min = num(form, 'minage'), max = num(form, 'maxage'), relax = num(form, 'relax') || 0;
if (isFinite(min) && isFinite(max)) {
var effMax = max + relax;
var ok = a.years >= min && a.years <= effMax;
var bb = bornBetween(on, min, max, relax);
html += '<p class="' + (ok? 'ok': 'warn') + '">' + (ok
? 'Within the ' + min + '–' + effMax + ' year limit on this date.'
: 'Outside the ' + min + '–' + effMax + ' year limit on this date.') + '</p>' +
'<p class="hint">For these limits, candidates are typically born between <strong>' + fmtDate(bb.earliest) +
'</strong> and <strong>' + fmtDate(bb.latest) + '</strong>. Exact wording differs by notification — always check the official notice.</p>';
}
resultBox(form, html);
},
gpa: function (form) {
var preset = val(form, 'preset');
var mult, offset, label;
if (preset === 'custom') { mult = num(form, 'mult'); offset = num(form, 'offset') || 0; label = 'Custom formula';}
else { var p = CGPA_PRESETS[preset] || CGPA_PRESETS.cbse; mult = p.mult; offset = p.offset; label = p.label;}
var cgpa = num(form, 'cgpa'), pct = num(form, 'pct'), html = '';
if (isFinite(cgpa)) html += big('Percentage', fmt(cgpaToPct(cgpa, mult, offset), 2) + '%', label);
if (isFinite(pct) && mult) html += big('CGPA from percentage', fmt(pctToCgpa(pct, mult, offset), 2), label);
resultBox(form, html || '<p class="hint">Enter your CGPA (10-point scale) or a percentage to convert back.</p>');
},
vtu: function (form) {
var cgpa = num(form, 'cgpa'); if (!isFinite(cgpa)) { resultBox(form, '<p class="hint">Enter your VTU CGPA.</p>'); return;}
var scheme = val(form, 'scheme');
var pct = scheme === 'old'? (cgpa - 0.75) * 10: cgpa * 10;
var other = scheme === 'old'? cgpa * 10: (cgpa - 0.75) * 10;
resultBox(form, big('Percentage', fmt(pct, 2) + '%',
scheme === 'old'? '(CGPA − 0.75) × 10 · 2015/2017/2018 schemes': 'CGPA × 10 · 2021 (final) / 2022 scheme') +
'<p class="hint">Under the other scheme this CGPA would read ' + fmt(other, 2) + '%. Use the scheme printed on your marksheet.</p>');
},
anna: function (form) {
var cgpa = num(form, 'cgpa'); if (!isFinite(cgpa)) { resultBox(form, '<p class="hint">Enter your Anna University CGPA.</p>'); return;}
resultBox(form, big('Percentage', fmt(cgpa * 10, 2) + '%', 'CGPA × 10 · Regulations 2021, clause 15.5.3'));
},
marks: function (form) {
var rows = readRows(form, ['sname', 'sobt', 'smax']).map(function (r) {
return { name: r.sname, obtained: parseFloat(r.sobt), max: parseFloat(r.smax)};
}).filter(function (r) { return isFinite(r.obtained);});
if (!rows.length) { resultBox(form, '<p class="hint">Type the marks you scored in each subject.</p>'); return;}
var res = marksPercentage(rows);
var html = big('Percentage', fmt(res.pct, 2) + '%', fmt(res.obtained) + ' out of ' + fmt(res.max) + ' marks');
var target = num(form, 'target');
if (isFinite(target) && target > res.pct) {
var needed = target / 100 * res.max - res.obtained;
html += '<p class="hint">To reach ' + fmt(target) + '% on this total you need <strong>' + fmt(Math.ceil(needed)) +
' more marks</strong> (' + fmt(target / 100 * res.max) + ' out of ' + fmt(res.max) + ').</p>';
}
resultBox(form, html);
},
cbse: function (form) {
var m = { eng: num(form, 'eng'), lang2: num(form, 'lang2'), maths: num(form, 'maths'),
science: num(form, 'science'), sst: num(form, 'sst'), skill: num(form, 'skill')};
if (![m.eng, m.lang2, m.maths, m.science, m.sst].every(isFinite)) {
resultBox(form, '<p class="hint">Enter marks for both languages, Maths, Science and Social Science. Skill subject is optional.</p>'); return;
}
var mode = val(form, 'mode'), res = bestOf5(m, mode);
var modeLabel = { official: 'Two languages + best 3 of the rest (CBSE circular rule)',
english4: 'English + best 4 (school convention)', all: 'All subjects counted', plain5: 'Plain best 5'}[mode];
resultBox(form, big('Percentage', fmt(res.pct, 2) + '%', fmt(res.total) + ' out of ' + fmt(res.outOf) + ' · ' + modeLabel) +
(res.dropped.length? '<p class="hint">Dropped from the aggregate: ' + res.dropped.map(function (v) { return fmt(v);}).join(', ') + '.</p>': ''));
},
internal: function (form) {
var comps = readRows(form, ['cname', 'cscored', 'cmax', 'cweight']).map(function (r) {
return { scored: parseFloat(r.cscored), max: parseFloat(r.cmax), weight: parseFloat(r.cweight)};
}).filter(function (c) { return isFinite(c.scored);});
if (!comps.length) { resultBox(form, '<p class="hint">Add each internal component — test, assignment, attendance — with its weight.</p>'); return;}
var extMax = num(form, 'extmax') || 75, target = num(form, 'target');
var res = internalCalc(comps, extMax, isFinite(target)? target: 40);
var html = big('Internal contribution', fmt(res.contribution, 2) + ' / ' + fmt(res.weightSum),
'External exam carries the remaining ' + fmt(res.extWeight) + ' of 100');
if (isFinite(res.neededExternal)) {
if (res.neededExternal <= 0) html += '<p class="ok">You have already reached ' + fmt(target) + ' overall from internals alone.</p>';
else if (res.neededExternal > extMax) html += '<p class="warn">Even full marks (' + fmt(extMax) + ') in the external exam cannot reach ' + fmt(target) + ' overall. Maximum possible: ' + fmt(res.contribution + res.extWeight, 1) + '.</p>';
else html += '<p class="hint">To reach <strong>' + fmt(target) + ' overall</strong>, score at least <strong>' + fmt(Math.ceil(res.neededExternal)) + ' out of ' + fmt(extMax) + '</strong> in the external exam.</p>';
}
resultBox(form, html);
},
bunk: function (form) {
var attended = num(form, 'attended'), total = num(form, 'total'), target = num(form, 'target') || 75;
var html = '';
if (isFinite(attended) && isFinite(total) && total > 0) {
var r = attendance(attended, total, target);
html += big('Current attendance', fmt(r.pct, 1) + '%', fmt(attended) + ' of ' + fmt(total) + ' classes · target ' + fmt(target) + '%');
if (r.pct >= target) html += '<p class="ok">You can miss <strong>' + r.canBunk + ' more class' + (r.canBunk === 1? '': 'es') + '</strong> and stay at or above ' + fmt(target) + '%.</p>';
else html += '<p class="warn">Attend the next <strong>' + r.needAttend + ' classes</strong> without missing to reach ' + fmt(target) + '%.</p>';
}
var ledger = readRows(form, ['lname', 'latt', 'ltot']).filter(function (r) { return isFinite(parseFloat(r.latt)) && isFinite(parseFloat(r.ltot));});
if (ledger.length) {
html += '<table class="mini"><thead><tr><th>Subject</th><th>Attendance</th><th>Buffer at ' + fmt(target) + '%</th></tr></thead><tbody>' +
ledger.map(function (r, i) {
var rr = attendance(parseFloat(r.latt), parseFloat(r.ltot), target);
return '<tr><td>' + esc(r.lname || 'Subject ' + (i + 1)) + '</td><td>' + fmt(rr.pct, 1) + '%</td><td>' +
(rr.pct >= target? 'Can miss ' + rr.canBunk: 'Attend next ' + rr.needAttend) + '</td></tr>';
}).join('') + '</tbody></table>';
}
resultBox(form, html || '<p class="hint">Enter classes attended and total classes held so far.</p>');
},
namegen: function (form) {
var limit = parseInt(form.getAttribute('data-limit'), 10) || 14;
var base = val(form, 'base');
var fitOnly = form.querySelector('[name="fitonly"]');
var names = stylishNames(base, limit);
var list = $(form, '.name-list');
if (!names.length) { resultBox(form, '<p class="hint">Type your name above — stylish versions appear here, ready to copy.</p>'); if (list) list.innerHTML = ''; return;}
var shown = names.filter(function (n) { return!fitOnly ||!fitOnly.checked || n.fits;});
resultBox(form, '<p class="hint">' + shown.length + ' styles' + (fitOnly && fitOnly.checked? ' that fit the ' + limit + '-character limit': '') + '. Tap Copy, then paste in the game rename screen.</p>');
if (list) list.innerHTML = shown.map(function (n) {
return '<div class="name-item"><span class="name-text">' + esc(n.name) + '</span>' +
'<span class="name-meta">' + esc(n.label) + ' · ' + n.count + '/' + limit + (n.fits? '': ' · too long') + '</span>' +
'<button type="button" class="btn small" data-copy="' + esc(n.name) + '">Copy</button></div>';
}).join('');
list.querySelectorAll('[data-copy]').forEach(function (btn) {
btn.addEventListener('click', function () { copyText(btn.getAttribute('data-copy'), btn);});
});
},
upi: function (form) {
var vpa = val(form, 'vpa').trim();
var box = $(form, '.qr-box');
if (!/^[\w.\-]{2,}@[a-zA-Z]{2,}/.test(vpa)) {
resultBox(form, '<p class="hint">Enter your UPI ID (like name@okhdfcbank) to create your payment link and QR code.</p>');
if (box) box.innerHTML = ''; form._link = ''; return;
}
var link = upiLink(vpa, val(form, 'pname'), num(form, 'amount'), val(form, 'note'));
form._link = link;
resultBox(form, big('Payment link ready', '<span class="mono">' + esc(link) + '</span>',
'Share it on WhatsApp or print the QR for your counter. Test with ₹1 first.'));
if (box && global.TKQR) box.innerHTML = global.TKQR.toSVG(link, 220);
},
whatsapp: function (form) {
var phone = val(form, 'phone').replace(/\D/g, '');
var box = $(form, '.qr-box');
if (phone.length < 7) {
resultBox(form, '<p class="hint">Enter your WhatsApp number to create your chat link and QR code.</p>');
if (box) box.innerHTML = ''; form._link = ''; return;
}
var link = waLink(val(form, 'cc') || '91', phone, val(form, 'message'));
form._link = link;
resultBox(form, big('WhatsApp link ready', '<span class="mono">' + esc(link) + '</span>',
'Anyone who opens it lands in a chat with you, message prefilled.'));
if (box && global.TKQR) box.innerHTML = global.TKQR.toSVG(link, 220);
},
land: function (form) {
var value = num(form, 'value'), from = val(form, 'from'), to = val(form, 'to');
var marlaType = val(form, 'marlatype') || 'revenue';
var html = '';
if (isFinite(value)) {
var r = landConvert(value, from, to, marlaType);
html += big(fmt(value) + ' ' + unitName(from) + ' =', fmt(r.result, 4) + ' ' + unitName(to),
fmt(r.sqft) + ' sq ft · ' + fmt(r.sqft / 43560, 4) + ' acre · ' + fmt(r.sqft / 10.7639104) + ' sq m');
}
var len = num(form, 'len'), wid = num(form, 'wid');
if (isFinite(len) && isFinite(wid) && len > 0 && wid > 0) {
var plotSqft = len * wid;
html += '<p class="hint">Plot ' + fmt(len) + ' × ' + fmt(wid) + ' ft = <strong>' + fmt(plotSqft) + ' sq ft = ' +
fmt(plotSqft / 435.6, 2) + ' cent</strong> = ' + fmt(plotSqft / 1089, 2) + ' guntha = ' + fmt(plotSqft / 272.25, 2) + ' marla.</p>';
}
var rec = val(form, 'record');
if (rec && rec.trim()) {
var parsed = parse712(rec);
html += parsed
? '<p class="hint">7/12 area ' + esc(rec.trim()) + ' = <strong>' + fmt(parsed.sqm) + ' sq m = ' + fmt(parsed.guntha, 2) + ' guntha = ' + fmt(parsed.acre, 3) + ' acre</strong> (' + fmt(parsed.sqft) + ' sq ft).</p>'
: '<p class="warn">That 7/12 area format was not recognised. Use hectare.are.sq m, for example 1.04.50.</p>';
}
resultBox(form, html || '<p class="hint">Enter an area to convert.</p>');
},
words: function (form) {
var amount = num(form, 'amount');
if (!isFinite(amount) || amount < 0) { resultBox(form, '<p class="hint">Enter an amount in rupees.</p>'); form._words = ''; return;}
var words = amountInWords(amount, val(form, 'system'));
form._words = words;
resultBox(form, big('Amount in words', '<span class="words">' + esc(words) + '</span>',
'₹' + fmt(amount, 2) + ' · ' + (val(form, 'system') === 'intl'? 'International system': 'Indian system (lakh / crore)')));
},
cups: function (form) {
var gpc = parseFloat(val(form, 'ingredient'));
var sel = form.querySelector('[name="ingredient"]');
var ingName = sel && sel.selectedOptions[0]? sel.selectedOptions[0].textContent: '';
var cups = num(form, 'cups'), grams = num(form, 'grams');
var last = form._lastEdited;
if (last === 'grams' && isFinite(grams)) {
var c = grams / gpc;
resultBox(form, big(fmt(grams) + ' g ' + esc(ingName) + ' =', fmt(c, 2) + ' cups',
'About ' + fmt(c * 16, 1) + ' tablespoons · 1 cup ≈ ' + fmt(gpc) + ' g for this ingredient'));
} else if (isFinite(cups)) {
var g = cupsToGrams(cups, gpc);
resultBox(form, big(fmt(cups) + ' cup' + (cups === 1? '': 's') + ' ' + esc(ingName) + ' =', fmt(g) + ' grams',
'About ' + fmt(cups * 16, 1) + ' tablespoons · ' + fmt(cups * 236.6) + ' ml · 1 cup ≈ ' + fmt(gpc) + ' g'));
} else resultBox(form, '<p class="hint">Pick an ingredient, then enter cups or grams.</p>');
},
duration: function (form) {
var start = parseDate(val(form, 'start')), end = parseDate(val(form, 'end'));
if (!start ||!end) { resultBox(form, '<p class="hint">Pick a start date and an end date.</p>'); return;}
var inc = form.querySelector('[name="include"]');
var r = dateDuration(start, end,!!(inc && inc.checked));
resultBox(form, big('Duration', r.years + ' years ' + r.months + ' months ' + r.days + ' days',
fmt(r.totalDays) + ' days total · ' + fmt(r.weeks) + ' weeks ' + r.remDays + ' days · ' + fmt(r.businessDays) + ' business days (Mon–Fri)'));
}
};
function unitName(u) {
return { sqft: 'sq ft', sqm: 'sq m', cent: 'cent', are: 'are', acre: 'acre', marla: 'marla',
kanal: 'kanal', gaj: 'gaj (sq yd)', guntha: 'guntha', hectare: 'hectare'}[u] || u;
}

/* ---------- share bar wiring ---------- */
function initShare() {
document.querySelectorAll('[data-share]').forEach(function (bar) {
var title = bar.getAttribute('data-share-title') || document.title;
var status = bar.querySelector('[data-share-status]');
var nativeBtn = bar.querySelector('[data-share-native]');
var copyBtn = bar.querySelector('[data-share-copy]');
function resultText() {
var main = document.querySelector('.result .result-main');
if (main) return main.innerText || main.textContent;
var name = document.querySelector('.result .name-item .name-text');
if (name) return 'Stylish name: ' + (name.innerText || name.textContent);
return '';
}
function current() {
var r = resultText();
return { text: buildShareText(title, r), url: location.href, hasResult: !!r };
}
function update() {
var c = current();
var links = shareLinks(c.text, c.url);
bar.querySelectorAll('[data-share-net]').forEach(function (a) {
a.href = links[a.getAttribute('data-share-net')] || '#';
});
if (status) status.textContent = c.hasResult
? 'Your result is ready — send it to WhatsApp, Facebook or anywhere.'
: 'Calculate first, then send the answer to WhatsApp, Facebook or anywhere.';
}
if (nativeBtn) {
if (navigator.share) {
nativeBtn.hidden = false;
nativeBtn.addEventListener('click', function () {
var c = current();
navigator.share({ title: title, text: c.text, url: c.url }).catch(function () {});
});
} else nativeBtn.remove();
}
if (copyBtn) copyBtn.addEventListener('click', function () {
var c = current(); copyText(c.text + '\n' + c.url, copyBtn);
});
var result = document.querySelector('.result');
if (result && typeof MutationObserver !== 'undefined') {
new MutationObserver(update).observe(result, { childList: true, subtree: true, characterData: true });
}
document.addEventListener('input', function () { setTimeout(update, 0); });
update();
});
}
initShare();


document.querySelectorAll('form.tool').forEach(function (form) {
initRows(form);
var kind = form.getAttribute('data-tool');
var handler = HANDLERS[kind];
if (!handler) return;
// sensible defaults
if (kind === 'age') { var ason = form.querySelector('[name="ason"]'); if (ason &&!ason.value) ason.value = new Date().toISOString().slice(0, 10);}
if (kind === 'duration') {
var s = form.querySelector('[name="start"]'), e = form.querySelector('[name="end"]');
if (s &&!s.value) s.value = new Date().toISOString().slice(0, 10);
if (e &&!e.value) { var d = new Date(); d.setDate(d.getDate() + 30); e.value = d.toISOString().slice(0, 10);}
}
form.addEventListener('input', function (ev) {
if (ev.target && ev.target.name) form._lastEdited = ev.target.name;
handler(form);
});
form.addEventListener('change', function () { handler(form);});
form.addEventListener('submit', function (ev) { ev.preventDefault(); handler(form);});
// preset buttons
form.querySelectorAll('[data-target]').forEach(function (btn) {
btn.addEventListener('click', function () {
var t = form.querySelector('[name="target"]'); if (t) t.value = btn.getAttribute('data-target');
handler(form);
});
});
var presetSel = form.querySelector('[name="preset"]');
if (presetSel && kind === 'age') {
var PRESETS = { upsc: [21, 32], ssc: [18, 32], ibps: [20, 30], rrb: [18, 33]};
presetSel.addEventListener('change', function () {
var p = PRESETS[presetSel.value];
if (p) { form.querySelector('[name="minage"]').value = p[0]; form.querySelector('[name="maxage"]').value = p[1];}
handler(form);
});
}
form.querySelectorAll('[data-copy-link]').forEach(function (btn) {
btn.addEventListener('click', function () { if (form._link) copyText(form._link, btn);});
});
form.querySelectorAll('[data-copy-words]').forEach(function (btn) {
btn.addEventListener('click', function () { if (form._words) copyText(form._words, btn);});
});
form.querySelectorAll('[data-download-qr]').forEach(function (btn) {
btn.addEventListener('click', function () {
if (!form._link ||!global.TKQR) return;
var canvas = document.createElement('canvas');
global.TKQR.drawCanvas(canvas, form._link, 1024);
var a = document.createElement('a');
a.href = canvas.toDataURL('image/png'); a.download = 'toolkaro-qr.png'; a.click();
});
});
handler(form);
});

// homepage tool search/filter
var search = document.querySelector('[data-tool-search]');
if (search) {
var cards = Array.prototype.slice.call(document.querySelectorAll('.tool-card'));
var chips = document.querySelectorAll('[data-filter-cat]');
var activeCat = 'all';
function apply() {
var q = search.value.trim().toLowerCase(), shown = 0;
cards.forEach(function (card) {
var ok = (activeCat === 'all' || card.getAttribute('data-cat') === activeCat) &&
(!q || card.getAttribute('data-search').indexOf(q)!== -1);
card.style.display = ok? '': 'none'; if (ok) shown++;
});
var empty = document.querySelector('.no-results');
if (empty) empty.style.display = shown? 'none': '';
}
search.addEventListener('input', apply);
chips.forEach(function (chip) {
chip.addEventListener('click', function () {
activeCat = chip.getAttribute('data-filter-cat');
chips.forEach(function (c) { c.classList.toggle('active', c === chip);});
apply();
});
});
}
})(typeof window!== 'undefined'? window: globalThis);
