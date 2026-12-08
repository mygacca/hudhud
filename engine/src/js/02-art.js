/* ============================================================
   الرسوم: أيقونات الواجهة، مكتبة الصور، الشخصيات الرمزية، هدهود، الملصقات
   كل الرسوم SVG مرسومة يدويًا بحبر كحلي (#1F2A5A) على طابع الدفتر
   ============================================================ */

var INK = '#1F2A5A';

/* ---------- أيقونات الواجهة (خطية، تأخذ لون النص) ---------- */
var ICONS = {
  flask: '<path d="M9 3h6"/><path d="M10 3v6.2L4.9 18.1A2 2 0 0 0 6.6 21h10.8a2 2 0 0 0 1.7-2.9L14 9.2V3"/><path d="M7.4 15h9.2"/>',
  globe: '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17"/><path d="M12 3.5c2.4 2.3 3.6 5.2 3.6 8.5s-1.2 6.2-3.6 8.5c-2.4-2.3-3.6-5.2-3.6-8.5s1.2-6.2 3.6-8.5z"/>',
  mosque: '<path d="M5 20.5V14a7 7 0 0 1 14 0v6.5"/><path d="M3 20.5h18"/><path d="M12 7V5.2"/><path d="M10 20.5v-2.5a2 2 0 0 1 4 0v2.5"/><path d="M13.1 1.7a1.9 1.9 0 1 0 0 2.9 1.5 1.5 0 1 1 0-2.9z" fill="currentColor" stroke="none"/>',
  math: '<path d="M7 3.8v6M4 6.8h6"/><path d="M14 6.8h6"/><path d="M4.8 14.8l4.4 4.4M9.2 14.8l-4.4 4.4"/><path d="M14 15.6h6M14 18.6h6"/>',
  book: '<path d="M5 19.5v-14A2 2 0 0 1 7 3.5h12v14H7a2 2 0 0 0-2 2z"/><path d="M5 19.5a2 2 0 0 0 2 2h12"/><path d="M9 7.5h6"/>',
  chev: '<path d="M6 9l6 6 6-6"/>',
  back: '<path d="M5 12h14M13 6l6 6-6 6"/>',
  x: '<path d="M6 6l12 12M18 6L6 18"/>',
  check: '<path d="M5.5 12.5l4.2 4.2 8.8-9.2"/>',
  lock: '<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/>',
  review: '<path d="M5 12a7 7 0 0 1 12-4.9L19 9"/><path d="M19 4.5V9h-4.5"/><path d="M19 12a7 7 0 0 1-12 4.9L5 15"/><path d="M5 19.5V15h4.5"/>',
  trophy: '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5.5A2.5 2.5 0 0 0 8 9.5"/><path d="M16 6h2.5A2.5 2.5 0 0 1 16 9.5"/><path d="M12 13v3.5"/><path d="M9 20.5h6"/><path d="M10 16.5h4v4h-4z"/>',
  map: '<path d="M3.5 6.5l5.5-2 6 2 5.5-2v13l-5.5 2-6-2-5.5 2z"/><path d="M9 4.5v13M15 6.5v13"/>',
  dumbbell: '<path d="M3.5 9.5v5M6.5 7v10M17.5 7v10M20.5 9.5v5M6.5 12h11"/>',
  sticker: '<path d="M5 3.5h14v10l-5.5 5.5H5z"/><path d="M19 13.5h-5.5V19"/>',
  person: '<circle cx="12" cy="8" r="3.6"/><path d="M5 20c1.3-3.9 4-5.6 7-5.6s5.7 1.7 7 5.6"/>',
  plus: '<path d="M12 5v14M5 12h14"/>',
  backspace: '<path d="M9 5.5h10a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H9l-6-6.5z"/><path d="M12.5 9.5l5 5M17.5 9.5l-5 5"/>',
  copy: '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>',
  swap: '<path d="M4 8h13l-3-3M20 16H7l3 3"/>',
  keyhole: '<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/><path d="M12 14.5v2.5"/>',
  medal: '<circle cx="12" cy="14.5" r="5"/><path d="M8.5 10.8L6 3.5h4l2 5 2-5h4l-2.5 7.3"/>',
  flag: '<path d="M6 21V4"/><path d="M6 4.5h11.5l-2.5 4.25 2.5 4.25H6"/>',
  paw: '<ellipse cx="12" cy="15.5" rx="4.2" ry="3.6"/><circle cx="6.5" cy="10.5" r="1.8"/><circle cx="9.8" cy="7" r="1.8"/><circle cx="14.2" cy="7" r="1.8"/><circle cx="17.5" cy="10.5" r="1.8"/>',
  bolt: '<path d="M13 3L5.5 13.5H11L10 21l8-11h-5.5z"/>'
};
function ico(name, size, sw) {
  var s = size || 24;
  return '<svg viewBox="0 0 24 24" width="' + s + '" height="' + s + '" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="' + (sw || 2.3) + '" stroke-linecap="round" stroke-linejoin="round">' + (ICONS[name] || '') + '</svg>';
}

/* ---------- أيقونات ملوّنة ثابتة ---------- */
var STAR_D = 'M12 2.8l2.75 5.57 6.15.9-4.45 4.34 1.05 6.12L12 16.84l-5.5 2.89 1.05-6.12L3.1 9.27l6.15-.9z';
function icoStar(size) {
  return '<svg viewBox="0 0 24 24" width="' + size + '" height="' + size + '" aria-hidden="true" focusable="false"><path d="' + STAR_D + '" fill="#FFC02E" stroke="' + INK + '" stroke-width="2" stroke-linejoin="round"/></svg>';
}
function icoStarSolid(size) {
  return '<svg viewBox="0 0 24 24" width="' + size + '" height="' + size + '" aria-hidden="true" focusable="false"><path d="' + STAR_D + '" fill="currentColor" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>';
}
function icoSun(size) {
  return '<svg viewBox="0 0 24 24" width="' + size + '" height="' + size + '" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="5" fill="#FFA41B" stroke="' + INK + '" stroke-width="2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>';
}
function icoHeart(size) {
  return '<svg viewBox="0 0 24 24" width="' + size + '" height="' + size + '" aria-hidden="true" focusable="false"><path d="M12 20.3s-7.6-4.6-7.6-10.2C4.4 7.3 6.5 5.2 9 5.2c1.4 0 2.4.6 3 1.6.6-1 1.6-1.6 3-1.6 2.5 0 4.6 2.1 4.6 4.9 0 5.6-7.6 10.2-7.6 10.2z" fill="#E8414B" stroke="' + INK + '" stroke-width="2" stroke-linejoin="round"/></svg>';
}
function icoTarget(size) {
  return '<svg viewBox="0 0 24 24" width="' + size + '" height="' + size + '" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9" fill="#FFFFFF" stroke="' + INK + '" stroke-width="2"/><circle cx="12" cy="12" r="5.5" fill="#E8414B" stroke="' + INK + '" stroke-width="2"/><circle cx="12" cy="12" r="2" fill="#FFFFFF" stroke="' + INK + '" stroke-width="1.6"/></svg>';
}
function icoSpeaker(size) {
  return '<svg viewBox="0 0 24 24" width="' + size + '" height="' + size + '" aria-hidden="true" focusable="false"><path d="M3.5 9.5h3.8L12 5.5v13l-4.7-4H3.5z" fill="currentColor" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><path d="M15.5 9a4 4 0 0 1 0 6M18.2 6.3a7.6 7.6 0 0 1 0 11.4" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>';
}
function icoTurtle(size) {
  return '<svg viewBox="0 0 24 24" width="' + size + '" height="' + size + '" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 15.5h14a7 7 0 0 0-14 0z"/><path d="M17.5 13.5a2.3 2.3 0 1 0 3-2.6"/><path d="M6.5 15.5v2.5M14.5 15.5v2.5"/><path d="M8 11.5l2.5 2 2.5-2"/></svg>';
}

/* ---------- مكتبة الصور (للتمارين) ---------- */
/* غيمة مشتركة لرسوم الطقس */
var CLOUD_D = 'M30 68 C 16 68 13 50 27 47 C 27 33 45 27 53 38 C 59 27 79 30 78 45 C 92 45 94 68 78 68 Z';
var PICS = {
  sunny: { vb: '0 0 100 100', svg:
    '<path d="M50 10 V 21 M50 79 V 90 M10 50 H 21 M79 50 H 90 M21.7 21.7 L 29.5 29.5 M70.5 70.5 L 78.3 78.3 M21.7 78.3 L 29.5 70.5 M70.5 29.5 L 78.3 21.7" stroke="#F2A516" stroke-width="6" stroke-linecap="round"/>' +
    '<circle cx="50" cy="50" r="20" fill="#F9C74F" stroke="' + INK + '" stroke-width="4"/>' },
  cloudy: { vb: '0 0 100 100', svg:
    '<path d="' + CLOUD_D + '" transform="translate(-6 -16) scale(0.62)" fill="#C9D4E4" stroke="' + INK + '" stroke-width="5" stroke-linejoin="round"/>' +
    '<path d="' + CLOUD_D + '" transform="translate(4 6)" fill="#E3EAF5" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>' },
  rainy: { vb: '0 0 100 100', svg:
    '<path d="' + CLOUD_D + '" transform="translate(0 -15)" fill="#D5DFEE" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>' +
    '<path d="M32 62 C 32 62 26 71 26 75 A 6 6 0 0 0 38 75 C 38 71 32 62 32 62 Z" fill="#3E8EDB" stroke="' + INK + '" stroke-width="2.5" stroke-linejoin="round"/><path d="M50 70 C 50 70 44 79 44 83 A 6 6 0 0 0 56 83 C 56 79 50 70 50 70 Z" fill="#3E8EDB" stroke="' + INK + '" stroke-width="2.5" stroke-linejoin="round"/><path d="M68 62 C 68 62 62 71 62 75 A 6 6 0 0 0 74 75 C 74 71 68 62 68 62 Z" fill="#3E8EDB" stroke="' + INK + '" stroke-width="2.5" stroke-linejoin="round"/>' },
  snowy: { vb: '0 0 100 100', svg:
    '<path d="' + CLOUD_D + '" transform="translate(0 -15)" fill="#E3EAF5" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>' +
    '<path d="M32 65 V 79 M25.9 68.5 L 38.1 75.5 M25.9 75.5 L 38.1 68.5" stroke="#5B9BD5" stroke-width="3" stroke-linecap="round"/><path d="M50 77 V 91 M43.9 80.5 L 56.1 87.5 M43.9 87.5 L 56.1 80.5" stroke="#5B9BD5" stroke-width="3" stroke-linecap="round"/><path d="M68 65 V 79 M61.9 68.5 L 74.1 75.5 M61.9 75.5 L 74.1 68.5" stroke="#5B9BD5" stroke-width="3" stroke-linecap="round"/>' },
  stormy: { vb: '0 0 100 100', svg:
    '<path d="' + CLOUD_D + '" transform="translate(0 -15)" fill="#A9B6C9" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>' +
    '<path d="M55 52 L 42 72 H 52 L 45 92 L 66 66 H 55 L 62 52 Z" fill="#F9C74F" stroke="' + INK + '" stroke-width="3" stroke-linejoin="round"/>' },
  windy: { vb: '0 0 100 100', svg:
    '<path d="M12 38 H 56 C 68 38 70 22 59 20 C 52 19 48 25 51 30" fill="none" stroke="#3E8EDB" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' +
    '<path d="M12 54 H 74 C 87 54 89 72 77 75 C 70 76 66 70 69 65" fill="none" stroke="#3E8EDB" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' +
    '<path d="M22 70 H 48" fill="none" stroke="#3E8EDB" stroke-width="6" stroke-linecap="round"/>' },
  foggy: { vb: '0 0 100 100', svg:
    '<path d="' + CLOUD_D + '" transform="translate(0 -20)" fill="#E3EAF5" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>' +
    '<path d="M18 62 H 82 M26 74 H 90 M10 86 H 66" stroke="#9AA7C7" stroke-width="5" stroke-linecap="round"/>' },
  clock: { vb: '0 0 100 100', svg:
    '<path d="M17 31 C 12 20 21 9 33 12 Z" fill="#F2B233" stroke="' + INK + '" stroke-width="3.5" stroke-linejoin="round"/>' +
    '<path d="M83 31 C 88 20 79 9 67 12 Z" fill="#F2B233" stroke="' + INK + '" stroke-width="3.5" stroke-linejoin="round"/>' +
    '<path d="M29 84 L 22 94 M71 84 L 78 94" stroke="' + INK + '" stroke-width="5" stroke-linecap="round"/>' +
    '<circle cx="50" cy="54" r="37" fill="#E8563F" stroke="' + INK + '" stroke-width="4"/>' +
    '<circle cx="50" cy="54" r="28" fill="#FFFFFF" stroke="' + INK + '" stroke-width="3"/>' +
    '<path d="M50 30 V 35 M74 54 H 69 M50 78 V 73 M26 54 H 31" stroke="' + INK + '" stroke-width="3" stroke-linecap="round"/>' +
    '<path d="M50 54 L 38 47 M50 54 L 67 44" stroke="' + INK + '" stroke-width="4" stroke-linecap="round"/>' +
    '<circle cx="50" cy="54" r="3.5" fill="' + INK + '"/>' },
  house: { vb: '0 0 100 100', svg:
    '<rect x="65" y="18" width="10" height="22" fill="#B5473A" stroke="' + INK + '" stroke-width="3.5" stroke-linejoin="round"/>' +
    '<rect x="20" y="45" width="60" height="44" fill="#F6E3B4" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>' +
    '<path d="M10 49 L 50 14 L 90 49 Z" fill="#E35D4F" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>' +
    '<rect x="43" y="63" width="15" height="26" rx="2" fill="#9A6532" stroke="' + INK + '" stroke-width="3.5"/>' +
    '<circle cx="54" cy="77" r="1.8" fill="' + INK + '"/>' +
    '<rect x="26" y="55" width="12" height="12" fill="#9FD3F2" stroke="' + INK + '" stroke-width="3"/>' +
    '<rect x="63" y="55" width="12" height="12" fill="#9FD3F2" stroke="' + INK + '" stroke-width="3"/>' +
    '<path d="M32 55 V 67 M26 61 H 38 M69 55 V 67 M63 61 H 75" stroke="' + INK + '" stroke-width="2"/>' },
  book: { vb: '0 0 100 100', svg:
    '<path d="M8 30 L 8 84 C 24 80 40 82 50 88 C 60 82 76 80 92 84 L 92 30 Z" fill="#3E7BD6" stroke="' + INK + '" stroke-width="3.5" stroke-linejoin="round"/>' +
    '<path d="M50 30 C 40 23 25 21 13 25 L 13 78 C 25 74 40 76 50 82 Z" fill="#FFFFFF" stroke="' + INK + '" stroke-width="3.5" stroke-linejoin="round"/>' +
    '<path d="M50 30 C 60 23 75 21 87 25 L 87 78 C 75 74 60 76 50 82 Z" fill="#FFFFFF" stroke="' + INK + '" stroke-width="3.5" stroke-linejoin="round"/>' +
    '<path d="M21 38 C 28 36 36 37 42 40 M21 49 C 28 47 36 48 42 51 M21 60 C 28 58 36 59 42 62 M58 40 C 64 37 72 36 79 38 M58 51 C 64 48 72 47 79 49 M58 62 C 64 59 72 58 79 60" fill="none" stroke="#9AA7C7" stroke-width="2.5" stroke-linecap="round"/>' },
  arrow_left: { vb: '0 0 100 100', svg:
    '<circle cx="50" cy="50" r="40" fill="#2B6FD6" stroke="' + INK + '" stroke-width="4"/>' +
    '<path d="M62 78 L 62 50 C 62 42 58 38 50 38 L 36 38" fill="none" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>' +
    '<path d="M45 26 L 32 38 L 45 50" fill="none" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>' },
  arrow_right: { vb: '0 0 100 100', svg:
    '<circle cx="50" cy="50" r="40" fill="#2B6FD6" stroke="' + INK + '" stroke-width="4"/>' +
    '<path d="M38 78 L 38 50 C 38 42 42 38 50 38 L 64 38" fill="none" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>' +
    '<path d="M55 26 L 68 38 L 55 50" fill="none" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>' },
  arrow_up: { vb: '0 0 100 100', svg:
    '<circle cx="50" cy="50" r="40" fill="#2B6FD6" stroke="' + INK + '" stroke-width="4"/>' +
    '<path d="M50 80 L 50 28" fill="none" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round"/>' +
    '<path d="M37 40 L 50 26 L 63 40" fill="none" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>' },
  fish: { vb: '0 0 100 100', svg:
    '<path d="M10 84 C 20 78 30 90 40 84 C 50 78 60 90 70 84 C 80 78 88 86 92 84" fill="none" stroke="#7FB8E6" stroke-width="3" stroke-linecap="round"/>' +
    '<path d="M44 32 C 50 20 62 22 64 32" fill="#FF7A2F" stroke="' + INK + '" stroke-width="3" stroke-linejoin="round"/>' +
    '<path d="M70 48 L 93 32 L 91 66 Z" fill="#FF9F43" stroke="' + INK + '" stroke-width="3" stroke-linejoin="round"/>' +
    '<ellipse cx="46" cy="49" rx="30" ry="19" fill="#FF9F43" stroke="' + INK + '" stroke-width="3"/>' +
    '<path d="M53 35 C 49 43 49 55 53 63" fill="none" stroke="' + INK + '" stroke-width="2.5" stroke-linecap="round"/>' +
    '<circle cx="30" cy="45" r="5.5" fill="#FFFFFF" stroke="' + INK + '" stroke-width="2.5"/><circle cx="28.8" cy="46" r="2.6" fill="' + INK + '"/>' +
    '<path d="M17 54 C 20 56 23 56 25 54" fill="none" stroke="' + INK + '" stroke-width="2.5" stroke-linecap="round"/>' +
    '<circle cx="12" cy="30" r="3.5" fill="none" stroke="#7FB8E6" stroke-width="2.5"/><circle cx="18" cy="19" r="2.5" fill="none" stroke="#7FB8E6" stroke-width="2.5"/>' },
  camel: { vb: '10 30 226 226', svg:
    '<path d="M108 186 L 104 244" stroke="' + INK + '" stroke-width="16" stroke-linecap="round"/><path d="M108 186 L 104 244" stroke="#C8924F" stroke-width="8" stroke-linecap="round"/>' +
    '<path d="M186 184 L 190 244" stroke="' + INK + '" stroke-width="16" stroke-linecap="round"/><path d="M186 184 L 190 244" stroke="#C8924F" stroke-width="8" stroke-linecap="round"/>' +
    '<path d="M207 150 C 219 158 223 170 221 182" fill="none" stroke="' + INK + '" stroke-width="4" stroke-linecap="round"/><ellipse cx="221" cy="187" rx="4.5" ry="8" fill="' + INK + '"/>' +
    '<path d="M84 162 C 84 136 100 124 116 122 C 122 88 170 86 178 120 C 196 122 210 138 210 158 C 210 182 190 196 160 196 L 116 196 C 96 196 84 182 84 162 Z" fill="#DDAA66" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>' +
    '<path d="M124 188 L 122 244" stroke="' + INK + '" stroke-width="16" stroke-linecap="round"/><path d="M124 188 L 122 244" stroke="#DDAA66" stroke-width="8" stroke-linecap="round"/>' +
    '<path d="M170 188 L 172 244" stroke="' + INK + '" stroke-width="16" stroke-linecap="round"/><path d="M170 188 L 172 244" stroke="#DDAA66" stroke-width="8" stroke-linecap="round"/>' +
    '<path d="M92 160 C 80 132 70 108 66 88 L 96 80 C 100 100 106 114 116 124 L 124 150 Z" fill="#DDAA66"/>' +
    '<path d="M88 152 C 78 128 70 108 66 88" fill="none" stroke="' + INK + '" stroke-width="4" stroke-linecap="round"/>' +
    '<path d="M96 80 C 100 100 106 114 116 124" fill="none" stroke="' + INK + '" stroke-width="4" stroke-linecap="round"/>' +
    '<ellipse cx="82" cy="54" rx="6" ry="11" transform="rotate(35 82 54)" fill="#DDAA66" stroke="' + INK + '" stroke-width="3.5"/>' +
    '<ellipse cx="66" cy="76" rx="30" ry="22" transform="rotate(-12 66 76)" fill="#DDAA66" stroke="' + INK + '" stroke-width="4"/>' +
    '<ellipse cx="40" cy="87" rx="17" ry="14" fill="#EFCB95" stroke="' + INK + '" stroke-width="4"/>' +
    '<ellipse cx="32" cy="82" rx="2.6" ry="1.9" fill="' + INK + '"/>' +
    '<path d="M30 94 C 36 98 44 98 50 94" fill="none" stroke="' + INK + '" stroke-width="3" stroke-linecap="round"/>' +
    '<ellipse cx="63" cy="71" rx="10" ry="11" fill="#FFFFFF" stroke="' + INK + '" stroke-width="3"/><circle cx="60" cy="73" r="5.5" fill="' + INK + '"/><circle cx="58" cy="70.5" r="2" fill="#FFFFFF"/>' },
  bird: { vb: '0 0 100 100', svg:
    '<path d="M72 60 L 94 50 L 91 68 Z" fill="#8A5A34" stroke="' + INK + '" stroke-width="3" stroke-linejoin="round"/>' +
    '<path d="M48 76 L 46 88 M60 76 L 60 88 M41 89 L 50 89 M55 89 L 65 89" fill="none" stroke="' + INK + '" stroke-width="3" stroke-linecap="round"/>' +
    '<ellipse cx="54" cy="58" rx="26" ry="20" fill="#B9814F" stroke="' + INK + '" stroke-width="3"/>' +
    '<ellipse cx="45" cy="65" rx="14" ry="10" fill="#EBD3B2"/>' +
    '<path d="M52 50 C 64 43 78 49 81 60 C 70 65 59 62 52 50 Z" fill="#8A5A34" stroke="' + INK + '" stroke-width="3" stroke-linejoin="round"/>' +
    '<circle cx="34" cy="40" r="15" fill="#B9814F" stroke="' + INK + '" stroke-width="3"/>' +
    '<path d="M20 37 L 7 42 L 20 46 Z" fill="#F2B233" stroke="' + INK + '" stroke-width="2.5" stroke-linejoin="round"/>' +
    '<circle cx="30" cy="37" r="4.5" fill="#FFFFFF" stroke="' + INK + '" stroke-width="2"/><circle cx="29.2" cy="37.6" r="2.3" fill="' + INK + '"/>' },
  cat: { vb: '0 0 100 100', svg:
    '<path d="M66 84 C 88 84 94 66 84 56" fill="none" stroke="' + INK + '" stroke-width="9" stroke-linecap="round"/>' +
    '<path d="M66 84 C 88 84 94 66 84 56" fill="none" stroke="#A7AFBF" stroke-width="4" stroke-linecap="round"/>' +
    '<path d="M30 90 C 27 68 36 54 50 54 C 64 54 73 68 70 90 Z" fill="#A7AFBF" stroke="' + INK + '" stroke-width="3" stroke-linejoin="round"/>' +
    '<ellipse cx="42" cy="90" rx="7.5" ry="4.5" fill="#A7AFBF" stroke="' + INK + '" stroke-width="2.5"/><ellipse cx="58" cy="90" rx="7.5" ry="4.5" fill="#A7AFBF" stroke="' + INK + '" stroke-width="2.5"/>' +
    '<path d="M31 36 L 29 13 L 45 25 Z" fill="#A7AFBF" stroke="' + INK + '" stroke-width="3" stroke-linejoin="round"/>' +
    '<path d="M69 36 L 71 13 L 55 25 Z" fill="#A7AFBF" stroke="' + INK + '" stroke-width="3" stroke-linejoin="round"/>' +
    '<circle cx="50" cy="39" r="20" fill="#A7AFBF" stroke="' + INK + '" stroke-width="3"/>' +
    '<ellipse cx="42" cy="38" rx="3" ry="4" fill="' + INK + '"/><ellipse cx="58" cy="38" rx="3" ry="4" fill="' + INK + '"/>' +
    '<path d="M47 46 L 53 46 L 50 49 Z" fill="#E88A94"/>' +
    '<path d="M50 49 C 48.5 52 45.5 52 44.5 50 M50 49 C 51.5 52 54.5 52 55.5 50" fill="none" stroke="' + INK + '" stroke-width="2" stroke-linecap="round"/>' +
    '<path d="M36 47 L 25 45 M36 50 L 25 51 M64 47 L 75 45 M64 50 L 75 51" fill="none" stroke="' + INK + '" stroke-width="1.8" stroke-linecap="round"/>' },
  bee: { vb: '0 0 200 150', svg:
    '<ellipse cx="92" cy="36" rx="22" ry="30" transform="rotate(-20 92 36)" fill="#E3EEFF" stroke="' + INK + '" stroke-width="3.5"/>' +
    '<ellipse cx="124" cy="38" rx="20" ry="27" transform="rotate(18 124 38)" fill="#E3EEFF" stroke="' + INK + '" stroke-width="3.5"/>' +
    '<path d="M66 98 L 58 118 L 64 134 M82 104 L 76 124 L 82 140 M98 106 L 94 126 L 100 142 M112 106 L 110 126 L 116 142 M128 104 L 128 124 L 134 140 M144 98 L 146 118 L 152 134" fill="none" stroke="' + INK + '" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>' +
    '<path d="M154 73 L 172 79 L 154 85 Z" fill="' + INK + '" stroke="' + INK + '" stroke-width="2" stroke-linejoin="round"/>' +
    '<ellipse cx="104" cy="78" rx="54" ry="34" fill="#FFC531"/>' +
    '<path d="M90 47.5 L 104 45.5 L 104 110.5 L 90 108.5 Z M118 46.5 L 132 49.5 L 132 106.5 L 118 109.5 Z M146 56.6 A 54 34 0 0 1 146 99.4 Z" fill="' + INK + '"/>' +
    '<ellipse cx="104" cy="78" rx="54" ry="34" fill="none" stroke="' + INK + '" stroke-width="4"/>' +
    '<path d="M44 50 C 40 36 30 28 22 26 M54 48 C 54 36 60 26 68 22" fill="none" stroke="' + INK + '" stroke-width="3.5" stroke-linecap="round"/>' +
    '<circle cx="22" cy="26" r="4.5" fill="' + INK + '"/><circle cx="68" cy="22" r="4.5" fill="' + INK + '"/>' +
    '<circle cx="48" cy="72" r="24" fill="#FFC531" stroke="' + INK + '" stroke-width="4"/>' +
    '<circle cx="40" cy="66" r="7" fill="#FFFFFF" stroke="' + INK + '" stroke-width="2.5"/><circle cx="38.5" cy="67" r="3.8" fill="' + INK + '"/><circle cx="37" cy="65" r="1.4" fill="#FFFFFF"/>' +
    '<path d="M30 80 C 34 85 40 85 44 81" fill="none" stroke="' + INK + '" stroke-width="3" stroke-linecap="round"/>' +
    '<ellipse cx="54" cy="82" rx="6" ry="3.5" fill="#EF6F7C" opacity="0.45"/>' },
  apple: { vb: '0 0 100 100', svg:
    '<path d="M50 34 C 40 26 22 28 20 48 C 18 68 32 88 44 88 C 47 88 48 86 50 86 C 52 86 53 88 56 88 C 68 88 82 68 80 48 C 78 28 60 26 50 34 Z" fill="#E0443E" stroke="' + INK + '" stroke-width="3.5" stroke-linejoin="round"/>' +
    '<path d="M50 34 C 50 26 52 20 57 15" fill="none" stroke="' + INK + '" stroke-width="3.5" stroke-linecap="round"/>' +
    '<path d="M55 24 C 61 16 71 16 75 20 C 71 27 61 29 55 24 Z" fill="#4DAA57" stroke="' + INK + '" stroke-width="3" stroke-linejoin="round"/>' +
    '<ellipse cx="33" cy="50" rx="4.5" ry="9" fill="#FFFFFF" opacity="0.45" transform="rotate(18 33 50)"/>' },
  paw: { vb: '0 0 100 100', svg:
    '<ellipse cx="50" cy="62" rx="20" ry="17" fill="#B9814F" stroke="' + INK + '" stroke-width="3.5"/>' +
    '<ellipse cx="24" cy="42" rx="8" ry="10" fill="#B9814F" stroke="' + INK + '" stroke-width="3.5"/>' +
    '<ellipse cx="38" cy="26" rx="8" ry="10" fill="#B9814F" stroke="' + INK + '" stroke-width="3.5"/>' +
    '<ellipse cx="62" cy="26" rx="8" ry="10" fill="#B9814F" stroke="' + INK + '" stroke-width="3.5"/>' +
    '<ellipse cx="76" cy="42" rx="8" ry="10" fill="#B9814F" stroke="' + INK + '" stroke-width="3.5"/>' }
};
/* ساعة بعقارب لتمارين قراءة الوقت: clock: "h:mm" في التمرين */
function clockFace(time, size, mode) {
  var m = /^(\d{1,2}):(\d{2})$/.exec(String(time || ''));
  if (!m) return '';
  var h = (+m[1]) % 12, mi = +m[2];
  var ha = (h + mi / 60) * 30 * Math.PI / 180;
  var ma = mi * 6 * Math.PI / 180;
  var P = function (a, r) { return (50 + r * Math.sin(a)).toFixed(1) + ' ' + (50 - r * Math.cos(a)).toFixed(1); };
  var out = '<circle cx="50" cy="50" r="46" fill="#FFFFFF" stroke="' + INK + '" stroke-width="4"/>';
  for (var i = 0; i < 12; i++) {
    var a = i * 30 * Math.PI / 180;
    out += '<path d="M' + P(a, 43.5) + ' L ' + P(a, i % 3 === 0 ? 39.5 : 41.5) + '" stroke="' + INK + '" stroke-width="' + (i % 3 === 0 ? 3 : 1.8) + '" stroke-linecap="round"/>';
    var n = String(i === 0 ? 12 : i);
    if (mode === 'arabic') n = arDigits(n);
    var t = P(a, 33).split(' ');
    out += '<text x="' + t[0] + '" y="' + t[1] + '" text-anchor="middle" dominant-baseline="central" font-size="10" font-weight="700" fill="' + INK + '" style="font-family:var(--f-en)">' + n + '</text>';
  }
  out += '<path d="M50 50 L ' + P(ha, 17) + '" stroke="' + INK + '" stroke-width="5.5" stroke-linecap="round"/>';
  out += '<path d="M50 50 L ' + P(ma, 26.5) + '" stroke="#E8563F" stroke-width="3.5" stroke-linecap="round"/>';
  out += '<circle cx="50" cy="50" r="3.8" fill="' + INK + '"/>';
  return '<svg viewBox="0 0 100 100" width="' + size + '" height="' + size + '" role="img" aria-label="ساعة" focusable="false">' + out + '</svg>';
}
function hasPic(name) { return !!PICS[name]; }
function pic(name, size, label) {
  var p = PICS[name];
  if (!p) return '';
  var a = label ? ' role="img" aria-label="' + esc(label) + '"' : ' aria-hidden="true"';
  return '<svg viewBox="' + p.vb + '" width="' + size + '" height="' + size + '"' + a + ' focusable="false">' + p.svg + '</svg>';
}

/* ---------- الشخصيات الرمزية للأطفال ---------- */
var AVATARS = {
  cat: { bg: '#FCE3CF', label: 'قطة', svg:
    '<path d="M15 28 L 13 8 L 29 18 Z" fill="#F4A259" stroke="' + INK + '" stroke-width="2.5" stroke-linejoin="round"/>' +
    '<path d="M49 28 L 51 8 L 35 18 Z" fill="#F4A259" stroke="' + INK + '" stroke-width="2.5" stroke-linejoin="round"/>' +
    '<circle cx="32" cy="35" r="19" fill="#F4A259" stroke="' + INK + '" stroke-width="2.5"/>' +
    '<path d="M26 17.5 C 29 20 35 20 38 17.5" fill="none" stroke="#C9772E" stroke-width="2.5" stroke-linecap="round"/>' +
    '<ellipse cx="25" cy="34" rx="2.6" ry="3.4" fill="' + INK + '"/><ellipse cx="39" cy="34" rx="2.6" ry="3.4" fill="' + INK + '"/>' +
    '<path d="M29.5 41 L 34.5 41 L 32 43.5 Z" fill="#E88A94"/>' +
    '<path d="M32 43.5 C 30.5 46 28.5 46 27.5 44.5 M32 43.5 C 33.5 46 35.5 46 36.5 44.5" fill="none" stroke="' + INK + '" stroke-width="1.8" stroke-linecap="round"/>' +
    '<path d="M21 41 L 12 39 M21 44 L 12 45 M43 41 L 52 39 M43 44 L 52 45" fill="none" stroke="' + INK + '" stroke-width="1.6" stroke-linecap="round"/>' },
  bear: { bg: '#E2EAFB', label: 'دب', svg:
    '<circle cx="16" cy="19" r="8" fill="#B98552" stroke="' + INK + '" stroke-width="2.5"/><circle cx="48" cy="19" r="8" fill="#B98552" stroke="' + INK + '" stroke-width="2.5"/>' +
    '<circle cx="16" cy="19" r="3.6" fill="#E7C9A0"/><circle cx="48" cy="19" r="3.6" fill="#E7C9A0"/>' +
    '<circle cx="32" cy="35" r="20" fill="#B98552" stroke="' + INK + '" stroke-width="2.5"/>' +
    '<ellipse cx="32" cy="43" rx="10" ry="7.5" fill="#E7C9A0" stroke="' + INK + '" stroke-width="2"/>' +
    '<ellipse cx="32" cy="40" rx="3.4" ry="2.4" fill="' + INK + '"/>' +
    '<path d="M32 42.5 L 32 45.5 M28.5 46.5 C 30 48 34 48 35.5 46.5" fill="none" stroke="' + INK + '" stroke-width="1.8" stroke-linecap="round"/>' +
    '<circle cx="24.5" cy="32" r="2.6" fill="' + INK + '"/><circle cx="39.5" cy="32" r="2.6" fill="' + INK + '"/>' },
  rabbit: { bg: '#ECE6FA', label: 'أرنب', svg:
    '<ellipse cx="24" cy="16" rx="5.5" ry="13" transform="rotate(-12 24 16)" fill="#EDEBF2" stroke="' + INK + '" stroke-width="2.5"/>' +
    '<ellipse cx="40" cy="16" rx="5.5" ry="13" transform="rotate(12 40 16)" fill="#EDEBF2" stroke="' + INK + '" stroke-width="2.5"/>' +
    '<ellipse cx="24" cy="17" rx="2.4" ry="8" transform="rotate(-12 24 17)" fill="#F6AFA8"/>' +
    '<ellipse cx="40" cy="17" rx="2.4" ry="8" transform="rotate(12 40 17)" fill="#F6AFA8"/>' +
    '<circle cx="32" cy="38" r="17" fill="#EDEBF2" stroke="' + INK + '" stroke-width="2.5"/>' +
    '<circle cx="26" cy="36" r="2.5" fill="' + INK + '"/><circle cx="38" cy="36" r="2.5" fill="' + INK + '"/>' +
    '<path d="M30 42 L 34 42 L 32 44.5 Z" fill="#E88A94"/>' +
    '<path d="M32 44.5 C 30.5 47 28.5 47 27.5 45.5 M32 44.5 C 33.5 47 35.5 47 36.5 45.5" fill="none" stroke="' + INK + '" stroke-width="1.8" stroke-linecap="round"/>' +
    '<ellipse cx="23" cy="42" rx="3.5" ry="2" fill="#EF6F7C" opacity="0.4"/><ellipse cx="41" cy="42" rx="3.5" ry="2" fill="#EF6F7C" opacity="0.4"/>' },
  fox: { bg: '#DEF1E4', label: 'ثعلب', svg:
    '<path d="M18 30 C 12 20 8 10 8 4 C 16 7 24 14 28 22 Z" fill="#F3CF98" stroke="' + INK + '" stroke-width="2.5" stroke-linejoin="round"/>' +
    '<path d="M46 30 C 52 20 56 10 56 4 C 48 7 40 14 36 22 Z" fill="#F3CF98" stroke="' + INK + '" stroke-width="2.5" stroke-linejoin="round"/>' +
    '<path d="M19 26 C 15 19 12 13 12 9 C 17 11 22 16 25 21 Z" fill="#F6AFA8"/><path d="M45 26 C 49 19 52 13 52 9 C 47 11 42 16 39 21 Z" fill="#F6AFA8"/>' +
    '<path d="M14 36 C 14 26 22 20 32 20 C 42 20 50 26 50 36 C 50 46 41 54 32 57 C 23 54 14 46 14 36 Z" fill="#F3CF98" stroke="' + INK + '" stroke-width="2.5"/>' +
    '<path d="M22 40 C 25 37 29 38 32 42 C 35 38 39 37 42 40 C 41 48 37 52 32 54 C 27 52 23 48 22 40 Z" fill="#FCEBD0"/>' +
    '<ellipse cx="25" cy="35" rx="3" ry="3.6" fill="' + INK + '"/><ellipse cx="39" cy="35" rx="3" ry="3.6" fill="' + INK + '"/>' +
    '<circle cx="26" cy="33.6" r="1" fill="#FFFFFF"/><circle cx="40" cy="33.6" r="1" fill="#FFFFFF"/>' +
    '<path d="M29.5 42 C 30.5 41 33.5 41 34.5 42 C 34 44 33 45 32 45 C 31 45 30 44 29.5 42 Z" fill="' + INK + '"/>' }
};
var AVATAR_KEYS = ['cat', 'bear', 'rabbit', 'fox'];
function avatarSvg(key, size) {
  var a = AVATARS[key] || AVATARS.cat;
  return '<svg viewBox="0 0 64 64" width="' + size + '" height="' + size + '" aria-hidden="true" focusable="false">' + a.svg + '</svg>';
}
function avatarBadge(key, cls, size) {
  var a = AVATARS[key] || AVATARS.cat;
  return '<span class="avatar' + (cls ? ' ' + cls : '') + '" style="--av:' + a.bg + '" aria-hidden="true">' + avatarSvg(key, size || 66) + '</span>';
}

/* ---------- هُدهود بمزاجاته: idle | happy | cheer | sad ---------- */
var HUID = 0;
function hoopoe(size, mood, flip) {
  var u = 'hd' + (++HUID);
  var h = Math.round(size * 260 / 240);
  var eye;
  if (mood === 'happy' || mood === 'cheer') {
    eye = '<path d="M71 105 Q 83 88 96 104" fill="none" stroke="' + INK + '" stroke-width="4.5" stroke-linecap="round"/>' +
      '<ellipse cx="106" cy="126" rx="10" ry="6" fill="#EF6F7C" opacity="0.6"/>';
  } else if (mood === 'sad') {
    eye = '<ellipse cx="84" cy="102" rx="13" ry="14" fill="#FFFFFF" stroke="' + INK + '" stroke-width="3"/>' +
      '<circle cx="81" cy="107" r="7" fill="' + INK + '"/><circle cx="78.5" cy="104" r="2.4" fill="#FFFFFF"/>' +
      '<path d="M70 83 L 95 89" stroke="' + INK + '" stroke-width="3.5" stroke-linecap="round"/>';
  } else {
    eye = '<ellipse cx="106" cy="128" rx="9" ry="5" fill="#EF6F7C" opacity="0.45"/>' +
      '<ellipse cx="84" cy="100" rx="13" ry="15" fill="#FFFFFF" stroke="' + INK + '" stroke-width="3"/>' +
      '<circle cx="80" cy="103" r="7.5" fill="' + INK + '"/><circle cx="77.5" cy="99.5" r="2.6" fill="#FFFFFF"/>';
  }
  var wingT = mood === 'cheer' ? ' transform="rotate(-38 112 176)"' : '';
  var crestT = mood === 'sad' ? ' transform="rotate(16 106 70)"' : '';
  var feather = '<use href="#' + u + 'f" fill="#F08A3E"/><ellipse cx="0" cy="-50" rx="5.2" ry="8" fill="' + INK + '"/><ellipse cx="0" cy="-39.5" rx="5.8" ry="2.6" fill="#FFFFFF"/><use href="#' + u + 'f" fill="none" stroke="' + INK + '" stroke-width="3.5" stroke-linejoin="round"/>';
  var crest = '';
  [-22, 4, 30, 56, 82].forEach(function (a) {
    crest += '<g transform="translate(106 70) rotate(' + a + ')">' + feather + '</g>';
  });
  var sparkle = mood === 'cheer'
    ? '<path d="M200 58 l3 7 7 3-7 3-3 7-3-7-7-3 7-3z" fill="#FFC02E" stroke="' + INK + '" stroke-width="2"/><path d="M34 40 l2.4 5.6 5.6 2.4-5.6 2.4-2.4 5.6-2.4-5.6-5.6-2.4 5.6-2.4z" fill="#FFC02E" stroke="' + INK + '" stroke-width="2"/>'
    : '';
  return '<svg viewBox="0 0 240 260" width="' + size + '" height="' + h + '" aria-hidden="true" focusable="false"' +
    (flip ? ' style="transform:scaleX(-1)"' : '') + '>' +
    '<defs><path id="' + u + 'f" d="M0 0 C -11 -18 -11 -44 0 -58 C 11 -44 11 -18 0 0 Z"/>' +
    '<clipPath id="' + u + 'w"><path d="M108 168 C 136 142 180 148 200 176 C 178 202 138 210 112 196 Z"/></clipPath>' +
    '<clipPath id="' + u + 't"><path d="M180 188 C 200 196 220 204 234 214 C 232 222 228 228 222 232 C 208 222 192 212 174 206 Z"/></clipPath></defs>' +
    '<ellipse cx="136" cy="250" rx="62" ry="7" fill="#000" opacity="0.08"/>' +
    '<g clip-path="url(#' + u + 't)"><rect x="168" y="182" width="72" height="56" fill="' + INK + '"/><path d="M207 190 L 197 228" stroke="#FFFFFF" stroke-width="8"/></g>' +
    '<path d="M180 188 C 200 196 220 204 234 214 C 232 222 228 228 222 232 C 208 222 192 212 174 206 Z" fill="none" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>' +
    '<path d="M122 220 L 118 246 M108 248 L 118 246 L 127 249 M146 218 L 146 246 M136 248 L 146 246 L 155 249" fill="none" stroke="' + INK + '" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' +
    '<ellipse cx="140" cy="182" rx="60" ry="46" fill="#F2A15F" stroke="' + INK + '" stroke-width="4"/>' +
    '<ellipse cx="114" cy="194" rx="28" ry="24" fill="#F8C792"/>' +
    '<g' + wingT + '><g clip-path="url(#' + u + 'w)"><rect x="100" y="140" width="110" height="80" fill="' + INK + '"/><path d="M128 146 L 120 208 M148 144 L 142 210 M168 148 L 164 210 M188 156 L 186 206" stroke="#FFFFFF" stroke-width="7"/></g>' +
    '<path d="M108 168 C 136 142 180 148 200 176 C 178 202 138 210 112 196 Z" fill="none" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/></g>' +
    '<g' + crestT + '>' + crest + '</g>' +
    '<circle cx="96" cy="108" r="44" fill="#F2A15F" stroke="' + INK + '" stroke-width="4"/>' +
    eye +
    '<path d="M60 98 C 40 106 20 122 6 146 C 26 134 44 126 62 120 Z" fill="#4A4560" stroke="' + INK + '" stroke-width="3.5" stroke-linejoin="round"/>' +
    sparkle +
    '</svg>';
}

/* ---------- أيقونات المواد ---------- */
function subjectIcon(subject, size) {
  var s = size || 30;
  if (subject === 'arabic') return '<span class="read" style="font-size:' + Math.round(s * 1.05) + 'px;font-weight:700;line-height:1">ض</span>';
  if (subject === 'english') return '<span class="en" dir="ltr" style="font-size:' + Math.round(s * 0.85) + 'px;font-weight:700;line-height:1">Aa</span>';
  var map = { math: 'math', science: 'flask', social: 'globe', islamic: 'mosque' };
  return ico(map[subject] || 'book', s);
}

/* ---------- رسم الملصق ---------- */
function stickerArt(def, size) {
  var s = size || 64;
  var inner;
  if (def.pic && PICS[def.pic]) {
    inner = '<circle cx="32" cy="32" r="17" fill="#FFFFFF"/><svg x="18" y="18" width="28" height="28" viewBox="' + PICS[def.pic].vb + '">' + PICS[def.pic].svg + '</svg>';
  } else if (def.icon === 'star' || (def.icon !== 'sun' && !ICONS[def.icon])) {
    inner = '<g transform="translate(17 17) scale(1.25)"><path d="' + STAR_D + '" fill="#FFFFFF"/></g>';
  } else if (def.icon === 'sun') {
    inner = '<circle cx="32" cy="32" r="7" fill="#FFFFFF"/><path d="M32 17v4M32 43v4M17 32h4M43 32h4M21.4 21.4l2.8 2.8M39.8 39.8l2.8 2.8M21.4 42.6l2.8-2.8M39.8 24.2l2.8-2.8" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>';
  } else {
    inner = '<g transform="translate(18 18) scale(1.17)" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">' + (ICONS[def.icon] || ICONS.star || '') + '</g>';
  }
  return '<svg class="stk-art" viewBox="0 0 64 64" width="' + s + '" height="' + s + '" aria-hidden="true" focusable="false">' +
    '<circle cx="32" cy="32" r="29" fill="#FFFFFF" stroke="' + INK + '" stroke-width="2.5"/>' +
    '<circle cx="32" cy="32" r="23" fill="' + (def.color || '#B8520F') + '"/>' + inner + '</svg>';
}
