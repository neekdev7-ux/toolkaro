/* Unit tests for ToolKaro pure logic. Run: node tests/test_tools.js */
'use strict';
const TK = require('../assets/tools.js');
const QR = require('../assets/qr.js');
let pass = 0, fail = 0;
function eq(actual, expected, name) {
  const ok = typeof expected === 'number' && typeof actual === 'number'
    ? Math.abs(actual - expected) < 1e-9 : actual === expected;
  if (ok) { pass++; } else { fail++; console.log('FAIL', name, 'got', actual, 'want', expected); }
}
function ok(cond, name) { if (cond) pass++; else { fail++; console.log('FAIL', name); } }
const d = s => TK.parseDate(s);

// age
let a = TK.ageOn(d('2000-02-29'), d('2026-02-28'));
eq(a.years, 25, 'leap dob years before birthday');
a = TK.ageOn(d('2000-02-29'), d('2026-03-01'));
eq(a.years, 26, 'leap dob years after');
a = TK.ageOn(d('2005-12-20'), d('2026-12-20'));
eq(a.years, 21, 'birthday today years'); eq(a.months, 0, 'birthday today months'); eq(a.days, 0, 'birthday today days');
a = TK.ageOn(d('2000-01-31'), d('2026-03-01'));
eq(a.years, 26, 'month-end years'); eq(a.months, 1, 'month-end months');
let bb = TK.bornBetween(d('2026-08-01'), 21, 32, 0);
eq(TK.fmtDate(bb.latest), '1 Aug 2005', 'born latest for min 21');
eq(TK.fmtDate(bb.earliest), '2 Aug 1993', 'born earliest for max 32');

// CGPA
eq(TK.cgpaToPct(8.5, 9.5, 0), 80.75, 'CBSE 8.5');
eq(TK.cgpaToPct(8.2, 10, 0), 82, 'Anna/VTU-new 8.2');
eq(TK.cgpaToPct(8.2, 10, -7.5), 74.5, 'VTU-old 8.2');
eq(TK.cgpaToPct(8.5, 10, -5), 80, 'JNTUH 8.5');
eq(TK.pctToCgpa(80.75, 9.5, 0), 8.5, 'pct to CGPA reverse');

// marks + best of 5
let m = TK.marksPercentage([{ obtained: 88, max: 100 }, { obtained: 45, max: 50 }]);
eq(m.obtained, 133, 'marks total'); eq(Math.round(m.pct * 100) / 100, 88.67, 'marks pct weighted');
let b = TK.bestOf5({ eng: 88, lang2: 68, maths: 82, science: 85, sst: 90, skill: 98 }, 'official');
eq(b.total, 429, 'CBSE official total'); eq(b.pct, 85.8, 'CBSE official pct');
eq(b.dropped[0], 82, 'CBSE official drops maths');
b = TK.bestOf5({ eng: 84, lang2: 82, maths: 95, science: 88, sst: 79, skill: 76 }, 'english4');
eq(b.total, 428, 'english4 total'); eq(b.pct, 85.6, 'english4 pct');
b = TK.bestOf5({ eng: 90, lang2: 80, maths: 70, science: 60, sst: 50, skill: NaN }, 'official');
eq(b.total, 90 + 80 + 70 + 60 + 50, 'official no skill subject');
b = TK.bestOf5({ eng: 90, lang2: 80, maths: 70, science: 60, sst: 50, skill: 95 }, 'all');
eq(b.outOf, 600, 'all subjects out of 600');

// internal marks
let ic = TK.internalCalc([{ scored: 18, max: 25, weight: 25 }], 75, 40);
eq(ic.contribution, 18, 'internal contribution direct');
eq(ic.neededExternal, 22, 'external needed for 40');
ic = TK.internalCalc([{ scored: 16, max: 20, weight: 15 }, { scored: 9, max: 10, weight: 10 }], 75, 60);
eq(ic.contribution, 21, 'internal weighted two components');
eq(ic.neededExternal, 39, 'external needed weighted');

// attendance / bunk
let at = TK.attendance(45, 55, 75);
eq(Math.round(at.pct * 10) / 10, 81.8, 'attendance pct');
eq(at.canBunk, 5, 'can bunk 5 (45/60=75)');
at = TK.attendance(30, 50, 75);
eq(at.needAttend, 30, 'need attend 30 (60/80=75)');
at = TK.attendance(75, 100, 75);
eq(at.canBunk, 0, 'exactly at target can bunk 0');
at = TK.attendance(85, 100, 85);
eq(at.canBunk, 0, '85 target exact');

// land
eq(TK.landConvert(10, 'cent', 'sqft').result, 4356, '10 cent sqft');
eq(TK.landConvert(1, 'acre', 'cent').result, 100, 'acre to cent');
eq(TK.landConvert(20, 'marla', 'kanal').result, 1, '20 marla = 1 kanal');
eq(TK.landConvert(10, 'marla', 'sqft').result, 2722.5, '10 marla revenue');
eq(TK.landConvert(10, 'marla', 'sqft', 'society').result, 2250, '10 marla society');
eq(TK.landConvert(40, 'guntha', 'acre').result, 1, '40 guntha = 1 acre');
eq(TK.landConvert(1, 'guntha', 'sqft').result, 1089, 'guntha sqft');
let rec = TK.parse712('1.04.50');
eq(rec.sqm, 10450, '7/12 parse sqm');
ok(Math.abs(rec.acre - 2.582) < 0.001, '7/12 acre');
eq(TK.parse712('abc'), null, '7/12 invalid');

// number to words
eq(TK.amountInWords(125450.50, 'indian'),
  'Rupees One Lakh Twenty-Five Thousand Four Hundred Fifty and Fifty Paise Only', 'words indian example');
eq(TK.wordsIndian(100000), 'One Lakh', 'one lakh');
eq(TK.wordsIndian(10000000), 'One Crore', 'one crore');
eq(TK.wordsIndian(12345678), 'One Crore Twenty-Three Lakh Forty-Five Thousand Six Hundred Seventy-Eight', 'words indian long');
eq(TK.wordsIntl(1250000), 'One Million Two Hundred Fifty Thousand', 'words intl');
eq(TK.amountInWords(0, 'indian'), 'Rupees Zero Only', 'words zero');
eq(TK.amountInWords(99.999, 'indian'), 'Rupees One Hundred Only', 'paise rounding carries');

// UPI + WhatsApp links
eq(TK.upiLink('shop@okbank', 'My Shop', 100, 'Order 5'),
  'upi://pay?pa=shop%40okbank&pn=My%20Shop&am=100.00&cu=INR&tn=Order%205', 'upi link encoding');
eq(TK.upiLink('a@b', '', NaN, ''), 'upi://pay?pa=a%40b&cu=INR', 'upi link minimal');
eq(TK.waLink('91', '98765 43210', 'Hi there!'), 'https://wa.me/919876543210?text=Hi%20there!', 'wa link');
eq(TK.waLink('+91', '09876543210', ''), 'https://wa.me/919876543210', 'wa link strips zero/plus');

// date duration
let dd = TK.dateDuration(d('2026-01-01'), d('2026-12-20'), false);
eq(dd.totalDays, 353, 'duration total days 2026');
eq(dd.years, 0, 'duration years'); eq(dd.months, 11, 'duration months'); eq(dd.days, 19, 'duration days');
dd = TK.dateDuration(d('2024-02-28'), d('2024-03-01'), false);
eq(dd.totalDays, 2, 'leap year feb duration');
dd = TK.dateDuration(d('2026-12-14'), d('2026-12-20'), true); // Mon..Sun inclusive
eq(dd.totalDays, 7, 'inclusive week days'); eq(dd.businessDays, 5, 'business days Mon-Fri');

// cups
eq(TK.cupsToGrams(2.5, 120), 300, 'flour cups to grams');
eq(TK.cupsToGrams(1, 200), 200, 'sugar cup');

// stylish names
let names = TK.stylishNames('Shadow', 14);
ok(names.length >= 15, 'name variants count');
ok(names.every(n => n.count === TK.charCount(n.name)), 'name counts consistent');
ok(names.some(n => n.fits), 'some names fit BGMI limit');
let ff = TK.stylishNames('Ghost', 12);
ok(ff.some(n => n.name.includes('꧁')), 'frame style present');
eq(TK.stylishNames('  ', 14).length, 0, 'empty name no variants');

// QR structure
let qr = QR.makeMatrix('upi://pay?pa=shop%40okbank&pn=Shop&am=100.00&cu=INR');
eq(qr.modules[0].slice(0, 7).join(''), '1111111', 'QR finder top row');
eq(qr.modules[qr.size - 8][8], 1, 'QR dark module');
eq(QR._formatBits(0).toString(2).padStart(15, '0'), '101010000010010', 'QR format bits M mask0 (known value)');
let big = QR.makeMatrix('x'.repeat(200));
eq(big.version, 10, 'QR long text version 10');
let threw = false; try { QR.makeMatrix('x'.repeat(300)); } catch (e) { threw = true; }
ok(threw, 'QR too-long throws');
ok(QR.toSVG('test').includes('<svg'), 'QR svg renders');


// RS error-correction syndrome check (independent GF arithmetic)
(function () {
  const EXP = [], LOG = [];
  let x = 1;
  for (let i = 0; i < 255; i++) { EXP[i] = x; LOG[x] = i; x <<= 1; if (x & 0x100) x ^= 0x11d; }
  const mul = (a, b) => (!a || !b) ? 0 : EXP[(LOG[a] + LOG[b]) % 255];
  const data = [0x40, 0x54, 0x84, 0x54, 0xc4, 0xc4, 0xf2, 0x05, 0x74, 0xf5, 0x24, 0xc4, 0x40, 0xec, 0x11, 0xec];
  const ec = QR._rsEncode(data, 10);
  const full = data.concat(ec);
  // evaluate message polynomial at alpha^0..alpha^9 — all syndromes must be 0
  for (let s = 0; s < 10; s++) {
    let acc = 0;
    for (const cw of full) acc = mul(acc, EXP[s]) ^ cw;
    eq(acc, 0, 'RS syndrome ' + s + ' zero');
  }
})();

// result sharing
let st = TK.buildShareText('How Many Classes Can I Bunk Calculator', 'Your attendance 81.8%  You can miss 5 more classes');
eq(st, 'How Many Classes Can I Bunk Calculator: Your attendance 81.8% You can miss 5 more classes', 'share text with result');
eq(TK.buildShareText('BGMI Stylish Name Generator', ''), 'BGMI Stylish Name Generator — free, no sign-up, runs in your browser.', 'share text page fallback');
ok(TK.buildShareText('T', 'x'.repeat(300)).length <= 225, 'share text truncated');
let sl = TK.shareLinks('A & B: 81.8%', 'https://neekdev7-ux.github.io/toolkaro/how-many-classes-can-i-bunk-calculator/');
ok(sl.whatsapp.startsWith('https://wa.me/?text='), 'whatsapp share base');
ok(sl.whatsapp.includes(encodeURIComponent('A & B: 81.8%')), 'whatsapp share encodes result');
ok(sl.whatsapp.includes(encodeURIComponent('https://neekdev7-ux.github.io/toolkaro/')), 'whatsapp share encodes url');
ok(sl.facebook.includes('facebook.com/sharer/sharer.php?u='), 'facebook share base');
ok(sl.facebook.includes('quote=' + encodeURIComponent('A & B: 81.8%')), 'facebook share quote');
ok(sl.x.includes('twitter.com/intent/tweet?text='), 'x share base');
ok(sl.telegram.includes('t.me/share/url?url='), 'telegram share base');
ok(!sl.whatsapp.includes('utm_'), 'no tracking params');

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
