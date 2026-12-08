/* ============================================================
   هُدهود — النواة: الثوابت، أدوات النص، الحفظ، المناهج، الصوت
   ============================================================ */

var APP_VERSION = '3.5.0';
/* نطاق التخزين: نسخة المعاينة تُبنى بـ data-hudhud-ns فلا تختلط بيانات أطفالها ولا موادها باللعبة الحقيقية */
var NS = (document.documentElement.getAttribute('data-hudhud-ns') || '').replace(/[^a-z0-9-]/gi, '');
var STORE_KEY = NS ? 'hudhud-' + NS + ':v1' : 'hudhud:v1';
/* نسخة الموقع (3.4، build.js --site): المواد ملفات منفصلة على الموقع يقرأ المحرّك فهرسها courses/index.json،
   ولا يُنزّل إلا مواد صفوف الأطفال على هذا الجهاز. لا تُضاف فيها مواد من لوحة وليّ الأمر: مصدرها المستودع وحده. */
var SITE = document.documentElement.hasAttribute('data-hudhud-site');
var HEARTS = 5;
var REVIEW_SIZE = 8;
var FINAL_SIZE = 10;
var PRACTICE_SIZE = 8;

var SUBJECTS = {
  arabic:  { name: 'العربية' },
  english: { name: 'الإنجليزية' },
  math:    { name: 'الرياضيات' },
  science: { name: 'العلوم' },
  social:  { name: 'الاجتماعيات' },
  islamic: { name: 'التربية الإسلامية' }
};
var SUBJECT_KEYS = ['arabic', 'english', 'math', 'science', 'social', 'islamic'];
var GRADE_NAMES = ['', 'الأول', 'الثاني', 'الثالث', 'الرابع', 'الخامس', 'السادس'];
var UNIT_ORDINALS = ['', 'الأولى', 'الثانية', 'الثالثة', 'الرابعة', 'الخامسة', 'السادسة', 'السابعة', 'الثامنة', 'التاسعة', 'العاشرة'];
var LESSON_ORDINALS = ['', 'الأول', 'الثاني', 'الثالث', 'الرابع', 'الخامس', 'السادس', 'السابع', 'الثامن', 'التاسع', 'العاشر'];
var EX_TYPES = ['multiple_choice', 'true_false', 'fill_blank', 'matching', 'classify', 'find_error',
  'picture_choice', 'order', 'number_input', 'listen_choice', 'word_bank', 'sequence', 'sort'];
/* خطوات تعليم داخل الدرس (لا تُصحَّح): بطاقة قاعدة tell، ومثال محلول show */
var STEP_TYPES = ['tell', 'show'];
function isStep(ex) { return !!ex && STEP_TYPES.indexOf(ex.type) !== -1; }

/* الحالة العامة للواجهة (لا تُحفظ) */
var state = {
  screen: 'boot',
  courseId: null,
  modal: null,
  form: null,
  formBack: null,
  gate: null,
  parent: null,
  session: null,
  lastDone: null
};

/* ---------- الوقت ---------- */
function now() {
  return window.__HUDHUD_NOW ? new Date(window.__HUDHUD_NOW) : new Date();
}
function pad2(n) { return (n < 10 ? '0' : '') + n; }
function dayKey(d) {
  d = d || now();
  return d.getFullYear() + '-' + pad2(d.getMonth() + 1) + '-' + pad2(d.getDate());
}

/* ---------- أدوات عامة ---------- */
function esc(s) {
  return String(s == null ? '' : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}
function shuffle(arr) {
  var a = arr.slice();
  for (var i = a.length - 1; i > 0; i--) {
    var j = Math.floor(Math.random() * (i + 1));
    var t = a[i]; a[i] = a[j]; a[j] = t;
  }
  return a;
}
/* ترتيب عشوائي يضمن ألا يبقى الترتيب كما هو (حتى لا يصبح التمرين محلولًا سلفًا) */
function shuffledIndices(n) {
  var base = [];
  for (var i = 0; i < n; i++) base.push(i);
  if (n < 2) return base;
  var out = base;
  for (var tries = 0; tries < 8; tries++) {
    out = shuffle(base);
    if (out.join(',') !== base.join(',')) break;
  }
  return out;
}
function pick(arr) { return arr[Math.floor(Math.random() * arr.length)]; }

/* ---------- الأرقام ---------- */
var AR_DIG = '٠١٢٣٤٥٦٧٨٩';
function arDigits(s) { return String(s).replace(/[0-9]/g, function (d) { return AR_DIG.charAt(+d); }); }
function latDigits(s) {
  return String(s)
    .replace(/[٠-٩]/g, function (d) { return String(d.charCodeAt(0) - 0x0660); })
    .replace(/[۰-۹]/g, function (d) { return String(d.charCodeAt(0) - 0x06F0); });
}
var HAS_AR = /[\u0600-\u06FF]/;
var HAS_LAT = /[A-Za-z]/;

function currentCourse() {
  var s = state.session;
  if (state.screen === 'lesson' && s && s.queue[s.pos]) return s.queue[s.pos].course;
  return COURSE_BY_ID[state.courseId] || null;
}
function digitsMode(course) {
  var c = course || currentCourse();
  if (c && c.digits) return c.digits;
  if (c && c.subject === 'english') return 'latin';
  return 'arabic';
}
function fixDigits(s, mode) {
  s = String(s);
  if ((mode || digitsMode()) !== 'arabic') return s;
  if (HAS_LAT.test(s) && !HAS_AR.test(s)) return s;
  return arDigits(s);
}
/* أرقام الواجهة العامة (النجوم، الأيام...) بالأرقام المشرقية دائمًا */
function num(n) { return arDigits(String(n)); }

/* ---------- التذكير والتأنيث: [[مذكر|مؤنث]] ---------- */
function gender() {
  var p = activeProfile();
  return p && p.gender === 'f' ? 'f' : 'm';
}
function gtx(s, g) {
  var gg = g || gender();
  return String(s == null ? '' : s).replace(/\[\[([^|\]]*)\|([^\]]*)\]\]/g, function (_, m, f) {
    return gg === 'f' ? f : m;
  });
}
/* نص جاهز للعرض: تذكير/تأنيث + أرقام */
function T(s) {
  var out = fixDigits(gtx(s));
  if (out.indexOf('{name}') === -1) return out;
  /* {name} = اسم الطفل، لجمل مثل «Hello, my name's {name}.» */
  var p = activeProfile();
  return out.replace(/\{name\}/g, p ? p.name : '');
}

/* نص HTML آمن تُعزل فيه المقاطع الإنجليزية باتجاهها الصحيح */
var LAT_RUN = /[A-Za-z][A-Za-z0-9'’\-]*(?:[ ,.!?;:]+[A-Za-z0-9][A-Za-z0-9'’\-]*)*[.!?]?/g;
/* مثل H مع إبراز الكلمة المفتاحية: **has got** */
function HK(text) {
  var parts = String(text == null ? '' : text).split('**');
  return parts.map(function (part, k) { return k % 2 ? '<b class="kw">' + H(part) + '</b>' : H(part); }).join('');
}
function H(s) {
  s = T(s);
  var out = '', last = 0, m;
  LAT_RUN.lastIndex = 0;
  while ((m = LAT_RUN.exec(s))) {
    out += esc(s.slice(last, m.index)) + '<bdi class="en" lang="en" dir="ltr">' + esc(m[0]) + '</bdi>';
    last = m.index + m[0].length;
  }
  return out + esc(s.slice(last));
}
function dirOf(s) {
  s = String(s || '');
  if (HAS_AR.test(s)) return 'rtl';
  if (HAS_LAT.test(s)) return 'ltr';
  return 'rtl';
}

/* ---------- الحفظ على الجهاز ---------- */
var store = null;
var memOnly = false;

function defaultStore() {
  return { v: 1, profiles: [], activeId: null, sound: true };
}
function normalizeProfile(p) {
  p.name = String(p.name || '').slice(0, 24);
  p.gender = p.gender === 'f' ? 'f' : 'm';
  p.grade = Math.min(6, Math.max(1, parseInt(p.grade, 10) || 1));
  /* صفوف إضافية يختارها الطفل (3.4): يرى موادها مع مواد صفّه */
  p.more = (Array.isArray(p.more) ? p.more : []).map(function (g) { return parseInt(g, 10); })
    .filter(function (g, i, a) { return g >= 1 && g <= 6 && g !== p.grade && a.indexOf(g) === i; })
    .sort(function (a, b) { return a - b; });
  p.avatar = AVATARS[p.avatar] ? p.avatar : 'cat';
  p.stars = +p.stars || 0;
  p.days = Array.isArray(p.days) ? p.days : [];
  p.stickers = p.stickers && typeof p.stickers === 'object' ? p.stickers : {};
  p.courses = p.courses && typeof p.courses === 'object' ? p.courses : {};
  p.mistakes = Array.isArray(p.mistakes) ? p.mistakes : [];
  p.stats = p.stats && typeof p.stats === 'object' ? p.stats : {};
  ['lessons', 'practice', 'answers', 'correct', 'perfect', 'bestStreak'].forEach(function (k) {
    p.stats[k] = +p.stats[k] || 0;
  });
  if (typeof p.autoRead !== 'boolean') p.autoRead = p.grade <= 2;
  if (typeof p.unlockAll !== 'boolean') p.unlockAll = false;
  if (typeof p.support !== 'boolean') p.support = false;
  /* المواد التي أخفاها الطفل من صفوفه (3.5): لا تظهر ولا تُنزَّل */
  p.off = (Array.isArray(p.off) ? p.off : []).filter(function (id, i, a) { return typeof id === 'string' && id && a.indexOf(id) === i; });
  /* حساب (3.5، 04b-cloud.js): {uid, email, rt} */
  if (p.acct && !(typeof p.acct === 'object' && p.acct.uid && p.acct.rt)) delete p.acct;
  return p;
}
function loadStore() {
  try {
    var raw = window.localStorage.getItem(STORE_KEY);
    if (raw) {
      var d = JSON.parse(raw);
      if (d && d.v === 1 && Array.isArray(d.profiles)) {
        d.profiles.forEach(normalizeProfile);
        if (typeof d.sound !== 'boolean') d.sound = true;
        store = d;
        return;
      }
    }
  } catch (e) {
    memOnly = true;
  }
  store = defaultStore();
}
function saveStore() {
  saveStoreLocal();
  cloudAfterSave();
}
function saveStoreLocal() {
  if (memOnly) return;
  try {
    window.localStorage.setItem(STORE_KEY, JSON.stringify(store));
  } catch (e) {
    memOnly = true;
  }
}
function newId() {
  return 'p' + Date.now().toString(36) + Math.floor(Math.random() * 1e6).toString(36);
}
function activeProfile() {
  if (!store) return null;
  for (var i = 0; i < store.profiles.length; i++) {
    if (store.profiles[i].id === store.activeId) return store.profiles[i];
  }
  return null;
}
function profileById(id) {
  for (var i = 0; i < store.profiles.length; i++) if (store.profiles[i].id === id) return store.profiles[i];
  return null;
}
function courseProg(p, cid) {
  if (!p.courses[cid]) p.courses[cid] = { done: {}, reviews: {}, final: false };
  var c = p.courses[cid];
  c.done = c.done || {};
  c.reviews = c.reviews || {};
  return c;
}
function markToday(p) {
  var k = dayKey();
  if (p.days.indexOf(k) === -1) {
    p.days.push(k);
    if (p.days.length > 400) p.days = p.days.slice(-400);
  }
}
function streakOf(p) {
  var set = {};
  p.days.forEach(function (k) { set[k] = 1; });
  var d = now();
  if (!set[dayKey(d)]) {
    d.setDate(d.getDate() - 1);
    if (!set[dayKey(d)]) return 0;
  }
  var n = 0;
  while (set[dayKey(d)]) {
    n++;
    d.setDate(d.getDate() - 1);
  }
  return n;
}

/* ---------- المناهج (حِزم JSON مضمّنة في الصفحة) ---------- */
var COURSES = [];
var COURSE_BY_ID = {};
var PACK_ERRORS = [];

function quickCheckPack(p) {
  if (!p || typeof p !== 'object') return 'ليس كائن JSON';
  if (!p.id) return 'بلا معرّف id';
  if (COURSE_BY_ID[p.id]) return 'معرّف مكرر';
  if (!SUBJECTS[p.subject]) return 'مادة غير معروفة: ' + p.subject;
  if (!(p.grade >= 1 && p.grade <= 6)) return 'صف غير صالح';
  if (!Array.isArray(p.units) || !p.units.length) return 'بلا وحدات';
  return null;
}
function indexPack(p) {
  p.title = p.title || SUBJECTS[p.subject].name;
  p.lessonsFlat = [];
  p.units.forEach(function (u, ui) {
    u._i = ui;
    u.lessons = Array.isArray(u.lessons) ? u.lessons : [];
    u.lessons.forEach(function (l, li) {
      l._unit = u;
      l._i = li;
      l.exercises = (Array.isArray(l.exercises) ? l.exercises : []).filter(function (ex) {
        return ex && (EX_TYPES.indexOf(ex.type) !== -1 || STEP_TYPES.indexOf(ex.type) !== -1);
      });
      p.lessonsFlat.push(l);
      l.exercises.forEach(function (ex) { if (ex.support || ex.supportOnly) p.hasSupport = true; });
    });
  });
  COURSES.push(p);
  COURSE_BY_ID[p.id] = p;
}
/* ---------- مكتبة المناهج على هذا الجهاز ----------
   المحرّك ثابت، والمواد تُضاف إليه من لوحة وليّ الأمر بملف «حزمة وحدات» يعدّه Claude:
     {hudhud: "units/1", course: {id, subject, grade, title, source}, notes?: {status}, units: [{order, unit}]}
   وتُحفظ في المتصفح (IndexedDB، أو localStorage إن تعذّر). الحِزم المضمّنة في الملف نفسه (نسخة كاملة) أساسٌ
   تُضاف فوقه وحدات المكتبة: الوحدة بالمعرّف نفسه تحلّ محلّ القديمة، والجديدة تُدرج بحسب order. */
var LIB_KEY = NS ? 'hudhud-' + NS + ':library:v1' : 'hudhud:library:v1';
var LIB = { v: 1, courses: {} };
var libMode = 'mem';
var libDb = null;
var EMBEDDED = [];
var LIB_SIZE = 0;                   /* حجم المكتبة بالمحارف، يُعرض في قسم المناهج (3.3.3) */
function libMeasure() { try { LIB_SIZE = JSON.stringify(LIB).length; } catch (e) { LIB_SIZE = 0; } }
var HEAD_KEYS = ['id', 'subject', 'grade', 'title', 'source', 'sample'];

function libFromLS() {
  try {
    var raw = window.localStorage.getItem(LIB_KEY);
    var d = raw ? JSON.parse(raw) : null;
    if (d && d.courses) LIB = d;
    libMode = 'ls';
  } catch (e) {
    libMode = 'mem';
  }
}
function libLoad(done) {
  var idb = null;
  try { idb = window.indexedDB || null; } catch (e) { idb = null; }
  if (!idb) { libFromLS(); libMeasure(); done(); return; }
  var finished = false;
  function finish() { if (!finished) { finished = true; libMeasure(); done(); } }
  try {
    var req = idb.open(NS ? 'hudhud-' + NS : 'hudhud', 1);
    req.onupgradeneeded = function () { req.result.createObjectStore('kv'); };
    req.onerror = function () { libFromLS(); finish(); };
    req.onsuccess = function () {
      libDb = req.result;
      try {
        var g = libDb.transaction('kv', 'readonly').objectStore('kv').get('library');
        g.onsuccess = function () {
          if (g.result && g.result.courses) LIB = g.result;
          else libFromLS();              /* مكتبة قديمة في localStorage تُنقل عند أول حفظ */
          libMode = 'idb';
          finish();
        };
        g.onerror = function () { libFromLS(); finish(); };
      } catch (e) { libFromLS(); finish(); }
    };
  } catch (e) { libFromLS(); finish(); }
}
function libSave(cb) {
  if (libMode === 'idb' && libDb) {
    try {
      var tx = libDb.transaction('kv', 'readwrite');
      tx.objectStore('kv').put(LIB, 'library');
      tx.oncomplete = function () { libMeasure(); cb(null); };
      tx.onerror = function () { cb(tx.error || new Error('idb')); };
      tx.onabort = function () { cb(tx.error || new Error('idb')); };
    } catch (e) { cb(e); }
    return;
  }
  try {
    var raw = JSON.stringify(LIB);
    window.localStorage.setItem(LIB_KEY, raw);
    LIB_SIZE = raw.length;
    cb(null);
  } catch (e) {
    cb(e);
  }
}
function headOf(o) {
  var h = {};
  HEAD_KEYS.forEach(function (k) { if (o && o[k] !== undefined) h[k] = o[k]; });
  return h;
}
function clone(o) { return JSON.parse(JSON.stringify(o)); }

/* كل مادة كما يراها الطفل الآن: المضمّن ثم ما في المكتبة فوقه، مرتّبة بـ order */
function courseEntries() {
  var byId = {};
  var ids = [];
  EMBEDDED.forEach(function (p) {
    if (!byId[p.id]) ids.push(p.id);
    byId[p.id] = { head: headOf(p), notes: null, embedded: true, lib: false,
      units: (p.units || []).map(function (u, i) { return { order: (i + 1) * 10, unit: u }; }) };
  });
  /* في نسخة الموقع لا مكتبة على الجهاز: المواد من الموقع وحده */
  Object.keys(SITE ? {} : LIB.courses).forEach(function (id) {
    var lc = LIB.courses[id];
    if (!byId[id]) { ids.push(id); byId[id] = { head: {}, notes: null, embedded: false, lib: true, units: [] }; }
    var cur = byId[id];
    cur.lib = true;
    var h = headOf(lc.course);
    Object.keys(h).forEach(function (k) { cur.head[k] = h[k]; });
    if (lc.notes) cur.notes = lc.notes;
    Object.keys(lc.units || {}).forEach(function (uid) {
      var e = lc.units[uid];
      var at = -1;
      for (var i = 0; i < cur.units.length; i++) if (cur.units[i].unit.id === uid) at = i;
      var item = { order: e.order, unit: e.unit };
      if (at >= 0) cur.units[at] = item; else cur.units.push(item);
    });
  });
  return ids.map(function (id) {
    var c = byId[id];
    c.units.sort(function (a, b) { return a.order - b.order; });
    return c;
  });
}
function entryToPack(c) {
  var pack = { format: 1 };
  Object.keys(c.head).forEach(function (k) { pack[k] = c.head[k]; });
  pack.units = c.units.map(function (x) { return x.unit; });
  return pack;
}
function loadPacks() {
  COURSES = [];
  COURSE_BY_ID = {};
  PACK_ERRORS = [];
  EMBEDDED = [];
  var nodes = SITE ? [] : document.querySelectorAll('script[type="application/json"][data-pack]');
  if (SITE) siteOrder().forEach(function (id) { if (SITE_PACKS[id]) EMBEDDED.push(SITE_PACKS[id]); });
  for (var i = 0; i < nodes.length; i++) {
    try {
      EMBEDDED.push(JSON.parse(nodes[i].textContent));
    } catch (e) {
      PACK_ERRORS.push((nodes[i].getAttribute('data-pack') || '؟') + ': خطأ في صيغة JSON');
    }
  }
  courseEntries().forEach(function (c) {
    var pack = clone(entryToPack(c));
    var err = quickCheckPack(pack);
    if (err) {
      PACK_ERRORS.push((pack && pack.id || '؟') + ': ' + err);
      return;
    }
    indexPack(pack);
    COURSE_BY_ID[pack.id].fromLib = c.lib;
    COURSE_BY_ID[pack.id].embedded = c.embedded;
  });
  COURSES.sort(function (a, b) {
    return (a.grade - b.grade) ||
      (SUBJECT_KEYS.indexOf(a.subject) - SUBJECT_KEYS.indexOf(b.subject)) ||
      String(a.title).localeCompare(String(b.title), 'ar');
  });
}
/* صفوف الطفل: صفّه أولًا، ثم ما أضافه */
function profileGrades(p) {
  return [p.grade].concat((p.more || []).filter(function (g) { return g !== p.grade; }));
}
function coursesFor(p) {
  var gs = profileGrades(p);
  var off = p.off || [];
  return COURSES.filter(function (c) { return (gs.indexOf(c.grade) !== -1 || c.sample) && off.indexOf(c.id) === -1; });
}
function gradesText(p) {
  return 'الصف ' + profileGrades(p).map(function (g) { return GRADE_NAMES[g]; }).join(' و');
}

/* ---------- نسخة الموقع: فهرس المواد وتنزيلها عند الحاجة ----------
   courses/index.json = {courses: [{id, subject, grade, title, file, units, lessons}]}، و file اسم ملف فيه بصمة محتواه،
   فإذا تغيّرت المادة تغيّر اسم الملف، ويحفظه عامل الخدمة (sw.js) على الجهاز فيعمل بلا إنترنت. */
var CATALOG = [];
var SITE_PACKS = {};
var SITE_ERR = '';
function siteOrder() { return CATALOG.map(function (c) { return c.id; }); }
function catalogGrades() {
  var gs = [];
  CATALOG.forEach(function (c) { if (gs.indexOf(c.grade) === -1) gs.push(c.grade); });
  return gs.sort(function (a, b) { return a - b; });
}
function getJson(url, cb) {
  var done = false;
  function end(err, d) { if (!done) { done = true; cb(err, d); } }
  try {
    var x = new XMLHttpRequest();
    x.open('GET', url, true);
    x.timeout = 60000;
    x.onload = function () {
      if (x.status < 200 || x.status >= 300) { end(new Error('HTTP ' + x.status)); return; }
      try { end(null, JSON.parse(x.responseText)); } catch (e) { end(e); }
    };
    x.onerror = function () { end(new Error('net')); };
    x.ontimeout = function () { end(new Error('timeout')); };
    x.send();
  } catch (e) { end(e); }
}
function siteLoadCatalog(cb) {
  getJson('courses/index.json?t=' + Date.now(), function (err, d) {
    if (err || !d || !Array.isArray(d.courses)) { cb(err || new Error('index')); return; }
    CATALOG = d.courses.filter(function (c) { return c && c.id && c.file && SUBJECTS[c.subject] && c.grade >= 1 && c.grade <= 6; });
    cb(null);
  });
}
/* المواد التي يحتاجها أطفال هذا الجهاز ولم تُنزَّل بعد (أو تغيّر ملفها) */
function siteNeeded() {
  return CATALOG.filter(function (c) {
    var wanted = store.profiles.some(function (p) {
      return profileGrades(p).indexOf(c.grade) !== -1 && (p.off || []).indexOf(c.id) === -1;
    });
    return wanted && !(SITE_PACKS[c.id] && SITE_PACKS[c.id]._file === c.file);
  });
}
function siteEnsure(cb) {
  var need = siteNeeded();
  if (!need.length) { cb(null, false); return; }
  var left = need.length, failed = null;
  need.forEach(function (c) {
    getJson('courses/' + c.file, function (err, pack) {
      if (err || !pack || pack.id !== c.id) failed = failed || err || new Error('pack');
      else { pack._file = c.file; SITE_PACKS[c.id] = pack; }
      if (--left === 0) cb(failed, true);
    });
  });
}
function findLesson(course, lessonId) {
  for (var i = 0; i < course.lessonsFlat.length; i++) if (course.lessonsFlat[i].id === lessonId) return course.lessonsFlat[i];
  return null;
}
function findUnit(course, unitId) {
  for (var i = 0; i < course.units.length; i++) if (course.units[i].id === unitId) return course.units[i];
  return null;
}
function exKey(course, lesson, ex) { return course.id + '|' + lesson.id + '|' + ex.id; }
function refByKey(key) {
  var parts = String(key).split('|');
  var c = COURSE_BY_ID[parts[0]];
  if (!c) return null;
  var l = findLesson(c, parts[1]);
  if (!l) return null;
  var refs = lessonRefs(c, l);
  for (var i = 0; i < refs.length; i++) {
    if (refs[i].ex.id === parts[2] && !isStep(refs[i].ex)) return refs[i];
  }
  return null;
}
/* وضع الدعم (إعداد لكل طفل من لوحة وليّ الأمر): في المواد التي فيها طبقة دعم يرى الطفل
   خطوات الدعم (supportOnly، مثل بطاقة كلمات الدرس) ونصوص support بدل النصوص العادية.
   الأسئلة ومعرّفاتها ومفاتيحها واحدة في الوضعين، فالتقدّم واحد. */
function supportOn(course) {
  var p = activeProfile();
  return !!(p && p.support && course && course.hasSupport);
}
function supView(ex) {
  if (!ex.support) return ex;
  if (!ex._sv) {
    var v = {};
    for (var k in ex) if (k !== 'support' && k !== '_sv') v[k] = ex[k];
    for (var j in ex.support) v[j] = ex.support[j];
    ex._sv = v;
  }
  return ex._sv;
}
function viewExercises(course, lesson) {
  if (!supportOn(course)) return lesson.exercises.filter(function (ex) { return !ex.supportOnly; });
  return lesson.exercises.map(supView);
}
function lessonRefs(course, lesson) {
  var lastTell = null;
  var tells = {};
  var list = viewExercises(course, lesson);
  list.forEach(function (ex) { if (ex.type === 'tell') tells[ex.id] = ex; });
  return list.map(function (ex) {
    if (ex.type === 'tell') lastTell = ex;
    var recap = ex.recap && tells[ex.recap] ? tells[ex.recap] : lastTell;
    return { ex: ex, course: course, lesson: lesson, key: exKey(course, lesson, ex), recap: isStep(ex) ? null : recap };
  });
}
/* جرد الكتاب: كل بند في الوحدة إمّا مُمارَس (يغطّيه سؤال)، أو معروض مثالًا (present)، أو مستبعد بسبب مكتوب (excluded) */
function unitCoverage(u) {
  if (!Array.isArray(u.inventory) || !u.inventory.length) return null;
  var byQ = {}, byStep = {};
  u.lessons.forEach(function (l) {
    l.exercises.forEach(function (ex) {
      (ex.covers || []).forEach(function (id) {
        var m = isStep(ex) ? byStep : byQ;
        (m[id] = m[id] || []).push(ex.id);
      });
    });
  });
  var res = { total: u.inventory.length, practised: 0, presented: 0, excluded: 0, missing: 0, items: [] };
  u.inventory.forEach(function (it) {
    var st, note = '';
    if (byQ[it.id]) { st = 'practised'; note = byQ[it.id].length; }
    else if (it.present || byStep[it.id]) { st = 'presented'; note = it.present || ''; }
    else if (it.excluded) { st = 'excluded'; note = it.excluded; }
    else st = 'missing';
    res[st]++;
    res.items.push({ id: it.id, text: it.text, status: st, note: note });
  });
  return res;
}
/* الأسئلة فقط، بلا خطوات التعليم: للمراجعة والتحدّي والتدريب */
function scoredRefs(course, lesson) {
  return lessonRefs(course, lesson).filter(function (r) { return !isStep(r.ex); });
}
function courseDoneCount(p, course) {
  var prog = courseProg(p, course.id);
  var n = 0;
  course.lessonsFlat.forEach(function (l) { if (prog.done[l.id]) n++; });
  return n;
}
function unitComplete(p, course, unit) {
  var prog = courseProg(p, course.id);
  return unit.lessons.length > 0 && unit.lessons.every(function (l) { return !!prog.done[l.id]; });
}

/* ---------- المؤثرات الصوتية (Web Audio بلا ملفات) ---------- */
var Sound = (function () {
  var ctx = null;
  function getCtx() {
    if (!ctx) {
      try {
        var AC = window.AudioContext || window.webkitAudioContext;
        ctx = AC ? new AC() : null;
      } catch (e) { ctx = null; }
    }
    return ctx;
  }
  function tone(freq, start, dur, type, peak) {
    var c = getCtx();
    if (!c) return;
    try {
      var osc = c.createOscillator();
      var gain = c.createGain();
      osc.type = type || 'sine';
      osc.frequency.setValueAtTime(freq, c.currentTime + start);
      gain.gain.setValueAtTime(0, c.currentTime + start);
      gain.gain.linearRampToValueAtTime(peak || 0.16, c.currentTime + start + 0.02);
      gain.gain.exponentialRampToValueAtTime(0.001, c.currentTime + start + dur);
      osc.connect(gain);
      gain.connect(c.destination);
      osc.start(c.currentTime + start);
      osc.stop(c.currentTime + start + dur + 0.05);
    } catch (e) { /* لا شيء */ }
  }
  function play(name) {
    if (!store || !store.sound) return;
    var c = getCtx();
    if (!c) return;
    if (c.state === 'suspended' && c.resume) c.resume();
    switch (name) {
      case 'tap': tone(440, 0, 0.05, 'sine', 0.06); break;
      case 'pick': tone(560, 0, 0.06, 'sine', 0.08); break;
      case 'correct': tone(523.25, 0, 0.12, 'sine', 0.15); tone(659.25, 0.09, 0.14, 'sine', 0.15); tone(783.99, 0.18, 0.22, 'sine', 0.15); break;
      case 'wrong': tone(233, 0, 0.16, 'triangle', 0.16); tone(174, 0.12, 0.24, 'triangle', 0.16); break;
      case 'match': tone(659.25, 0, 0.08, 'sine', 0.1); tone(880, 0.07, 0.1, 'sine', 0.1); break;
      case 'complete': tone(523.25, 0, 0.12, 'sine', 0.15); tone(659.25, 0.12, 0.12, 'sine', 0.15); tone(783.99, 0.24, 0.12, 'sine', 0.15); tone(1046.5, 0.36, 0.3, 'sine', 0.17); break;
      case 'sticker': tone(659.25, 0, 0.1, 'square', 0.08); tone(880, 0.1, 0.1, 'square', 0.08); tone(1174.66, 0.2, 0.25, 'square', 0.1); break;
      case 'fail': tone(300, 0, 0.2, 'triangle', 0.14); tone(200, 0.16, 0.34, 'triangle', 0.14); break;
    }
  }
  return { play: play };
})();

/* ---------- القراءة بصوت (Web Speech) ---------- */
var onVoicesChanged = null;
var Speech = (function () {
  var ok = typeof window.speechSynthesis !== 'undefined' && window.speechSynthesis &&
    typeof window.SpeechSynthesisUtterance !== 'undefined';
  var voices = [];
  function load() {
    if (!ok) return;
    try { voices = window.speechSynthesis.getVoices() || []; } catch (e) { voices = []; }
  }
  function score(v) {
    var n = (v.name || '') + ' ' + (v.voiceURI || '');
    var s = 0;
    if (/(premium|enhanced|natural|neural)/i.test(n)) s += 4;
    if (/google/i.test(n)) s += 3;
    if (v.localService) s += 1;
    return s;
  }
  function voiceFor(lang) {
    var list = voices.filter(function (v) {
      return lang === 'en' ? /^en[-_](us|gb)/i.test(v.lang || '') : /^ar/i.test(v.lang || '');
    });
    if (!list.length && lang === 'en') list = voices.filter(function (v) { return /^en/i.test(v.lang || ''); });
    list.sort(function (a, b) { return score(b) - score(a); });
    return list[0] || null;
  }
  function can(lang) { return !!(ok && voiceFor(lang)); }
  function stop() {
    if (!ok) return;
    try { window.speechSynthesis.cancel(); } catch (e) { /* لا شيء */ }
  }
  function clean(t) {
    return String(t).replace(/_{2,}/g, ' ... ').replace(/[«»"]/g, ' ').replace(/\s+/g, ' ').trim();
  }
  /* runs: [{text, lang}] — يُقرأ كل مقطع بصوت لغته */
  function say(runs, rate) {
    if (!ok) return false;
    stop();
    var any = false;
    runs.forEach(function (r) {
      var t = clean(r.text);
      if (!t) return;
      var v = voiceFor(r.lang);
      if (!v) return;
      try {
        var u = new window.SpeechSynthesisUtterance(t);
        u.voice = v;
        u.lang = v.lang || (r.lang === 'en' ? 'en-US' : 'ar-SA');
        u.rate = rate || (r.lang === 'en' ? 0.85 : 0.9);
        window.speechSynthesis.speak(u);
        any = true;
      } catch (e) { /* لا شيء */ }
    });
    return any;
  }
  function splitRuns(text) {
    var runs = [];
    var s = String(text);
    var last = 0, m;
    LAT_RUN.lastIndex = 0;
    while ((m = LAT_RUN.exec(s))) {
      if (m.index > last) runs.push({ text: s.slice(last, m.index), lang: 'ar' });
      runs.push({ text: m[0], lang: 'en' });
      last = m.index + m[0].length;
    }
    if (last < s.length) runs.push({ text: s.slice(last), lang: 'ar' });
    return runs.filter(function (r) { return /[\u0600-\u06FFA-Za-z0-9]/.test(r.text); });
  }
  if (ok) {
    load();
    try {
      var handler = function () { load(); if (onVoicesChanged) onVoicesChanged(); };
      if (window.speechSynthesis.addEventListener) window.speechSynthesis.addEventListener('voiceschanged', handler);
      else window.speechSynthesis.onvoiceschanged = handler;
    } catch (e) { /* لا شيء */ }
  }
  return { ok: ok, can: can, say: say, stop: stop, splitRuns: splitRuns, load: load };
})();

/* ---------- احتفال الكونفيتي ---------- */
function reducedMotion() {
  try { return !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches); } catch (e) { return false; }
}
function confetti() {
  if (reducedMotion()) return;
  var canvas = document.getElementById('confetti');
  if (!canvas || !canvas.getContext || !window.requestAnimationFrame) return;
  var c;
  try { c = canvas.getContext('2d'); } catch (e) { c = null; }
  if (!c) return;
  var w = window.innerWidth, h = window.innerHeight, dpr = window.devicePixelRatio || 1;
  canvas.width = w * dpr;
  canvas.height = h * dpr;
  c.setTransform(dpr, 0, 0, dpr, 0, 0);
  var colors = ['#C63A3F', '#2B5BD1', '#6A44C8', '#25844A', '#A5620E', '#0B7471', '#FFC02E'];
  var pieces = [];
  for (var i = 0; i < 90; i++) {
    pieces.push({
      x: w / 2 + (Math.random() - 0.5) * 80, y: h * 0.3,
      vx: (Math.random() - 0.5) * 9, vy: -Math.random() * 9 - 3,
      s: 6 + Math.random() * 5, col: colors[i % colors.length],
      r: Math.random() * Math.PI, vr: (Math.random() - 0.5) * 0.3, round: Math.random() > 0.5
    });
  }
  var t0 = Date.now();
  (function step() {
    c.clearRect(0, 0, w, h);
    pieces.forEach(function (p) {
      p.vy += 0.28; p.x += p.vx; p.y += p.vy; p.r += p.vr;
      c.save();
      c.translate(p.x, p.y);
      c.rotate(p.r);
      c.fillStyle = p.col;
      if (p.round) { c.beginPath(); c.arc(0, 0, p.s / 2, 0, Math.PI * 2); c.fill(); }
      else c.fillRect(-p.s / 2, -p.s / 2, p.s, p.s * 0.6);
      c.restore();
    });
    if (Date.now() - t0 < 2200) window.requestAnimationFrame(step);
    else c.clearRect(0, 0, w, h);
  })();
}

/* ---------- إشعار قصير وإعلان لقارئ الشاشة ---------- */
var toastTimer = null;
function toast(msg) {
  var old = document.getElementById('toast');
  if (old && old.parentNode) old.parentNode.removeChild(old);
  var el = document.createElement('div');
  el.id = 'toast';
  el.className = 'toast';
  el.setAttribute('role', 'status');
  el.textContent = msg;
  document.body.appendChild(el);
  clearTimeout(toastTimer);
  toastTimer = setTimeout(function () { if (el.parentNode) el.parentNode.removeChild(el); }, 2600);
}
function announce(msg) {
  var el = document.getElementById('live');
  if (el) el.textContent = msg;
}
