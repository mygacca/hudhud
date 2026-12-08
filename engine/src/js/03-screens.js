/* ============================================================
   الشاشات: الترحيب، الملفات، المواد، الدرب، التدريب، الملصقات، أنا، وليّ الأمر
   كل دالة تُعيد HTML نصيًا؛ render() في الملف الأخير هي نقطة الرسم الوحيدة
   ============================================================ */

var SUBJECT_COLOR = {
  arabic: '#C63A3F', english: '#2B5BD1', math: '#6A44C8',
  science: '#25844A', social: '#A5620E', islamic: '#0B7471'
};

/* ---------- العدّ بالعربية (درس/درسان/دروس/درسًا) ---------- */
function countWord(n, f) {
  if (n === 0 && f.zero) return f.zero;
  if (n === 1) return f.one;
  if (n === 2) return f.two;
  var mod = n % 100;
  if (mod >= 3 && mod <= 10) return num(n) + ' ' + f.few;
  if (mod === 0 || mod === 1 || mod === 2) return num(n) + ' ' + f.hundred;
  return num(n) + ' ' + f.many;
}
var W_LESSONS_GEN = { one: 'درس واحد', two: 'درسين', few: 'دروس', many: 'درسًا', hundred: 'درس' };
var W_QUESTIONS = { one: 'سؤال واحد', two: 'سؤالان', few: 'أسئلة', many: 'سؤالًا', hundred: 'سؤال' };
var W_DAYS = { one: 'يوم واحد', two: 'يومان', few: 'أيام', many: 'يومًا', hundred: 'يوم' };
var W_UNITS_GEN = { one: 'وحدة واحدة', two: 'وحدتان', few: 'وحدات', many: 'وحدة', hundred: 'وحدة' };
var W_ERRORS = { one: 'خطأ واحد', two: 'خطآن', few: 'أخطاء', many: 'خطأً', hundred: 'خطأ' };
function unitOrdinal(i) { return UNIT_ORDINALS[i + 1] || num(i + 1); }
function lessonOrdinal(i) { return LESSON_ORDINALS[i + 1] || num(i + 1); }

/* ---------- الملصقات ---------- */
var STICKERS = [
  { id: 'first', icon: 'flag', color: '#B8520F', title: 'الخطوة الأولى', hint: '[[أَنْهِ|أَنْهِي]] أول درس',
    test: function (p) { return p.stats.lessons >= 1; } },
  { id: 'perfect', icon: 'star', color: '#C98A00', title: 'بلا أخطاء', hint: '[[أَنْهِ|أَنْهِي]] درسًا دون أي خطأ',
    test: function (p) { return p.stats.perfect >= 1; } },
  { id: 'streak3', icon: 'sun', color: '#E07B00', title: 'ثلاث شموس', hint: '[[تعلّم|تعلّمي]] ثلاثة أيام متتالية',
    test: function (p) { return p.stats.bestStreak >= 3; } },
  { id: 'streak7', icon: 'sun', color: '#C2410C', title: 'أسبوع مشرق', hint: '[[تعلّم|تعلّمي]] سبعة أيام متتالية',
    test: function (p) { return p.stats.bestStreak >= 7; } },
  { id: 'lessons10', icon: 'book', color: '#2B5BD1', title: 'عشرة دروس', hint: '[[أَنْهِ|أَنْهِي]] عشرة دروس',
    test: function (p) { return p.stats.lessons >= 10; } },
  { id: 'practice5', icon: 'dumbbell', color: '#6A44C8', title: '[[المتدرّب|المتدرّبة]]', hint: '[[تدرّب|تدرّبي]] خمس مرات',
    test: function (p) { return p.stats.practice >= 5; } },
  { id: 'stars100', icon: 'star', color: '#0B7471', title: '[[جامع|جامعة]] النجوم', hint: '[[اجمع|اجمعي]] مئة نجمة',
    test: function (p) { return p.stars >= 100; } },
  { id: 'unit', icon: 'medal', color: '#25844A', title: '[[بطل|بطلة]] الوحدة', hint: '[[أَنْهِ|أَنْهِي]] وحدة كاملة',
    test: function (p) { return anyUnitDone(p); } },
  { id: 'course', icon: 'trophy', color: '#C63A3F', title: '[[بطل|بطلة]] المادة', hint: '[[اجتز|اجتازي]] تحدّي مادة كاملة',
    test: function (p) { return anyFinalDone(p); } }
];
function anyUnitDone(p) {
  return coursesFor(p).some(function (c) {
    return c.units.some(function (u) { return unitComplete(p, c, u); });
  });
}
function anyFinalDone(p) {
  return coursesFor(p).some(function (c) { return !!courseProg(p, c.id).final; });
}
/* ملصق خاص لكل وحدة تعرّفه الحزمة: unit.sticker = {title, pic} */
function unitStickerDefs(p) {
  var out = [];
  coursesFor(p).forEach(function (c) {
    c.units.forEach(function (u) {
      if (!u.sticker || !u.sticker.title) return;
      out.push({
        id: 'u:' + c.id + ':' + u.id, pic: u.sticker.pic, color: SUBJECT_COLOR[c.subject],
        title: u.sticker.title, hint: '[[أَنْهِ|أَنْهِي]] ' + (u.label ? u.label : 'وحدة «' + u.title + '»'),
        test: function (pp) { return unitComplete(pp, c, u); }
      });
    });
  });
  return out;
}
function friendlyDate(key) {
  var parts = String(key).split('-');
  var d = new Date(+parts[0], +parts[1] - 1, +parts[2]);
  try {
    var txt = d.toLocaleDateString('ar', { day: 'numeric', month: 'long', year: 'numeric' });
    return arDigits(txt);
  } catch (e) {
    return arDigits(String(key));
  }
}
function allStickerDefs(p) { return STICKERS.concat(unitStickerDefs(p)); }
function awardStickers(p) {
  var fresh = [];
  allStickerDefs(p).forEach(function (d) {
    if (!p.stickers[d.id] && d.test(p)) {
      p.stickers[d.id] = dayKey();
      fresh.push(d);
    }
  });
  return fresh;
}

/* ---------- أجزاء مشتركة ---------- */
function statsHtml(p) {
  var st = streakOf(p);
  return '<div class="stats">' +
    '<span class="stat-i">' + icoSun(26) + '<span aria-hidden="true">' + num(st) + '</span><span class="sr-only">أيام متتالية: ' + num(st) + '</span></span>' +
    '<span class="stat-i">' + icoStar(26) + '<span aria-hidden="true">' + num(p.stars) + '</span><span class="sr-only">النجوم: ' + num(p.stars) + '</span></span>' +
    '</div>';
}
function navHtml(active) {
  var items = [['path', 'map', 'الدرب'], ['practice', 'dumbbell', 'تدريب'], ['stickers', 'sticker', 'ملصقاتي'], ['me', 'person', 'أنا']];
  return '<nav class="nav" aria-label="التنقل">' + items.map(function (it) {
    return '<button type="button" data-act="nav" data-to="' + it[0] + '" data-k="nav-' + it[0] + '"' +
      (active === it[0] ? ' aria-current="page"' : '') + '>' + ico(it[1], 26) + '<span>' + it[2] + '</span></button>';
  }).join('') + '</nav>';
}
function backBar(title, act, extra) {
  return '<header class="topbar"><button type="button" class="icon-btn" data-act="' + act + '" data-k="back" aria-label="رجوع">' +
    ico('back', 28) + '</button><h1 class="h1" style="flex:1">' + esc(title) + '</h1>' + (extra || '') + '</header>';
}

/* ---------- الترحيب ---------- */
function scrWelcome() {
  return '<main class="screen"><div class="center-col welcome">' + hoopoe(150, 'happy') +
    '<h1 class="h1">أهلًا بك في هُدهود!</h1>' +
    '<p class="sub">دروس المنهاج المدرسي على شكل لعبة: درب ونجوم وملصقات. ' + (SITE ? 'أنشئ ملفك واختر صفّك لتبدأ.' : 'لنبدأ بإضافة أول طفل.') + '</p>' +
    (cloudOn()
      ? '<div style="width:100%;max-width:360px;margin-top:16px;display:flex;flex-direction:column;gap:12px">' +
        '<button type="button" class="btn" data-act="login-open" data-mode="up" data-k="signup">' + ico('plus', 24) + '<span>إنشاء حساب</span></button>' +
        '<button type="button" class="btn ghost" data-act="login-open" data-mode="in" data-k="signin">' + ico('person', 24) + '<span>تسجيل الدخول</span></button>' +
        '<button type="button" class="link-btn" style="align-self:center" data-act="add-profile" data-k="add">اللعب بلا حساب (على هذا الجهاز فقط)</button></div>'
      : '<div style="width:100%;max-width:360px;margin-top:16px"><button type="button" class="btn" data-act="add-profile" data-k="add">' +
        ico('plus', 24) + '<span>إضافة طفل</span></button></div>') +
    '</div></main>';
}

/* ---------- نسخة الموقع: تنزيل المواد ---------- */
function scrLoading() {
  var err = state.loadErr;
  return '<main class="screen"><div class="center-col welcome">' + hoopoe(130, err ? 'sad' : 'idle') +
    (err
      ? '<h1 class="h1">تعذّر تنزيل المواد</h1><p class="sub">تحقّق من الاتصال بالإنترنت ثم أعد المحاولة. يكفي الاتصال مرة واحدة، فبعدها تعمل اللعبة بلا إنترنت.</p>' +
        '<div style="width:100%;max-width:360px;margin-top:16px"><button type="button" class="btn" data-act="site-retry" data-k="site-retry">إعادة المحاولة</button></div>'
      : '<h1 class="h1" role="status">جارٍ تنزيل المواد…</h1><p class="sub">مرة واحدة فقط، ثم تعمل اللعبة بلا إنترنت.</p>') +
    '</div></main>';
}

/* ---------- اختيار الطفل ---------- */
function scrProfiles() {
  var cards = store.profiles.map(function (p) {
    return '<button type="button" class="pcard" data-act="pick-profile" data-id="' + esc(p.id) + '" data-k="pp-' + esc(p.id) + '">' +
      avatarBadge(p.avatar) + '<span class="nm">' + esc(p.name) + '</span><span class="gr">' + gradesText(p) + '</span>' +
      (p.acct ? '<span class="gr" dir="ltr" style="font-size:13px;opacity:.8">' + esc(p.acct.email) + '</span>' : '') + '</button>';
  }).join('');
  cards += '<button type="button" class="pcard add" data-act="add-profile" data-k="add"><span class="plus-ring">' + ico('plus', 30) +
    '</span><span class="nm" style="font-size:19px">إضافة طفل</span></button>';
  /* 3.5: أكثر من حساب على الجهاز معًا، كل منها بتقدّمه */
  if (cloudOn()) cards += '<button type="button" class="pcard add" data-act="login-open" data-mode="in" data-k="signin"><span class="plus-ring">' + ico('person', 30) +
    '</span><span class="nm" style="font-size:19px">دخول بحساب</span></button>';
  return '<main class="screen"><div class="center-col pad" style="padding-top:26px">' + hoopoe(118, 'idle') +
    '<h1 class="h1 read" style="margin-top:6px">مَنْ سَيَتَعَلَّمُ الْيَوْمَ؟</h1>' +
    '<div class="pgrid">' + cards + '</div>' +
    '<button type="button" class="link-btn" style="margin-top:18px" data-act="parent" data-k="parent">' + ico('lock', 22) +
    '<span>لوحة وليّ الأمر</span></button></div></main>';
}

/* ---------- نموذج الطفل (إضافة / تعديل) ---------- */
function newForm(p) {
  return p ? { id: p.id, name: p.name, gender: p.gender, grade: p.grade, more: (p.more || []).slice(), off: (p.off || []).slice(), avatar: p.avatar }
    : { id: null, name: '', gender: '', grade: 0, more: [], off: [], avatar: 'cat' };
}
function formValid(f) {
  return !!(f && String(f.name).trim() && (f.gender === 'm' || f.gender === 'f') && f.grade >= 1 && f.grade <= 6);
}
function scrForm() {
  var f = state.form;
  var seg = function (field, val, label, pressed) {
    return '<button type="button" data-act="form-set" data-f="' + field + '" data-v="' + val + '" data-k="fs-' + field + '-' + val +
      '" aria-pressed="' + (pressed ? 'true' : 'false') + '">' + label + '</button>';
  };
  var grades = '';
  for (var g = 1; g <= 6; g++) grades += seg('grade', g, GRADE_NAMES[g], f.grade === g);
  /* صفوف أخرى (3.4): في الموقع تُعرض الصفوف التي فيها مواد فقط */
  var avail = SITE ? catalogGrades() : [1, 2, 3, 4, 5, 6];
  var more = avail.filter(function (gg) { return gg !== f.grade; }).map(function (gg) {
    var on = (f.more || []).indexOf(gg) !== -1;
    return '<button type="button" data-act="form-more" data-v="' + gg + '" data-k="fm-' + gg + '" aria-pressed="' + (on ? 'true' : 'false') + '">' + GRADE_NAMES[gg] + '</button>';
  }).join('');
  /* 3.5: مواد الصفوف المختارة، يُبقي الطفل منها ما يريد */
  var fgs = f.grade ? [f.grade].concat(f.more || []) : [];
  var pool = (SITE ? CATALOG : COURSES).filter(function (c) { return fgs.indexOf(c.grade) !== -1 && !c.sample; })
    .slice().sort(function (a, b) { return (fgs.indexOf(a.grade) - fgs.indexOf(b.grade)) || (SUBJECT_KEYS.indexOf(a.subject) - SUBJECT_KEYS.indexOf(b.subject)); });
  var picks = pool.map(function (c) {
    var on = (f.off || []).indexOf(c.id) === -1;
    return '<button type="button" data-act="form-course" data-v="' + esc(c.id) + '" data-k="fc-' + esc(c.id) + '" aria-pressed="' + (on ? 'true' : 'false') + '">' +
      H(c.title) + (fgs.length > 1 ? ' <small>(' + GRADE_NAMES[c.grade] + ')</small>' : '') + '</button>';
  }).join('');
  var availNote = SITE && avail.length
    ? '<p class="sub" style="font-size:14px;margin-top:6px">فيها مواد الآن: ' + gradesText({ grade: avail[0], more: avail.slice(1) }) + '.</p>' : '';
  var avs = AVATAR_KEYS.map(function (k) {
    return '<button type="button" data-act="form-set" data-f="avatar" data-v="' + k + '" data-k="fs-avatar-' + k +
      '" aria-pressed="' + (f.avatar === k ? 'true' : 'false') + '" aria-label="' + AVATARS[k].label + '">' + avatarBadge(k, 'sm', 44) + '</button>';
  }).join('');
  return backBar(f.id ? 'تعديل ملف الطفل' : 'طفل جديد', 'cancel-form') +
    '<main class="screen"><div class="form">' +
    '<div class="field"><label class="lbl" for="f-name">الاسم</label>' +
    '<input id="f-name" class="text-in" type="text" maxlength="24" autocomplete="off" value="' + esc(f.name) + '" data-k="f-name"></div>' +
    '<div class="field"><span class="lbl" id="l-g">ولد أم بنت؟</span><div class="seg" role="group" aria-labelledby="l-g">' +
    seg('gender', 'm', 'ولد', f.gender === 'm') + seg('gender', 'f', 'بنت', f.gender === 'f') + '</div></div>' +
    '<div class="field"><span class="lbl" id="l-gr">الصف</span><div class="seg" role="group" aria-labelledby="l-gr">' + grades + '</div>' + availNote + '</div>' +
    (more && f.grade ? '<div class="field"><span class="lbl" id="l-more">صفوف أخرى أيضًا (اختياري)</span><div class="seg wrap" role="group" aria-labelledby="l-more">' + more + '</div></div>' : '') +
    (picks ? '<div class="field"><span class="lbl" id="l-cs">المواد</span><div class="seg wrap" role="group" aria-labelledby="l-cs">' + picks + '</div>' +
      '<p class="sub" style="font-size:14px;margin-top:6px">' + esc(T('المادة غير المختارة لا تظهر ولا تُنزَّل. [[يمكنك|يمكنكِ]] تغيير ذلك متى [[شئت|شئتِ]] من «أنا».')) + '</p></div>' : '') +
    (f.acct ? '<p class="sub" dir="auto" style="font-size:15px">الحساب: <bdi dir="ltr">' + esc(f.acct.email) + '</bdi></p>' : '') +
    '<div class="field"><span class="lbl" id="l-a">الشخصية</span><div class="seg avatars" role="group" aria-labelledby="l-a">' + avs + '</div></div>' +
    '<p class="sub" style="font-size:15px">تخاطب اللعبة الطفل بصيغته (أحسنتَ أو أحسنتِ)، وتعرض مواد صفّه وما اختاره من صفوف أخرى.</p>' +
    '<button type="button" class="btn" data-act="save-profile" data-k="save"' + (formValid(f) ? '' : ' disabled') + '>حفظ</button>' +
    '</div></main>';
}

/* ---------- المواد ---------- */
function scrSubjects() {
  var p = activeProfile();
  var list = coursesFor(p);
  var gs = profileGrades(p);
  var tiles = (COURSES.length || SITE) ? '' : '<div class="notice" role="status" style="grid-column:1/-1;display:flex;flex-direction:column;gap:10px;align-items:flex-start">' +
    '<span>لم تُضَف أي مادة بعد. يضيفها وليّ الأمر من لوحته: «المناهج» ثم «اختيار ملف».</span>' +
    '<button type="button" class="btn ghost small" data-act="parent" data-k="parent-empty">' + ico('lock', 22) + '<span>لوحة وليّ الأمر</span></button></div>';
  var notice = '';
  if (SITE && SITE_ERR) {
    notice += '<div class="notice danger" role="alert" style="margin:12px 16px 0;display:flex;flex-direction:column;gap:10px;align-items:flex-start">' +
      '<span>تعذّر تنزيل بعض المواد. تحقّق من الاتصال بالإنترنت.</span>' +
      '<button type="button" class="btn ghost small" data-act="site-retry" data-k="site-retry">إعادة المحاولة</button></div>';
  }
  if (SITE && !list.length && !SITE_ERR) {
    notice += '<div class="notice" role="status" style="margin:12px 16px 0;display:flex;flex-direction:column;gap:10px;align-items:flex-start">' +
      '<span>' + esc(T('لا توجد مواد ل' + gradesText(p) + ' بعد. [[يمكنك|يمكنكِ]] اختيار صف آخر أو مواد أخرى من «صفوفي وموادي».')) + '</span>' +
      '<button type="button" class="btn ghost small" data-act="my-grades" data-k="my-grades-empty">صفوفي وموادي</button></div>';
  }
  var grid = function (g, soon) {
  var tiles = '';
  SUBJECT_KEYS.forEach(function (sk) {
    /* المادة التجريبية (sample) من صف آخر تُعرض مع صفّ الطفل الأساسي كما في 3.3 */
    var cs = list.filter(function (c) { return c.subject === sk && (c.grade === g || (soon && c.sample && gs.indexOf(c.grade) === -1)); });
    if (!cs.length) {
      if (!soon) return;
      tiles += '<button type="button" class="stile soon" data-subject="' + sk + '" data-act="soon" data-k="s-' + sk + '">' +
        '<span class="sicon" aria-hidden="true">' + subjectIcon(sk, 30) + '</span>' +
        '<span class="nm">' + SUBJECTS[sk].name + '</span><span class="meta">لم تُضَف بعد</span></button>';
      return;
    }
    cs.forEach(function (c) {
      var done = courseDoneCount(p, c);
      var total = c.lessonsFlat.length;
      var pct = total ? Math.round(100 * done / total) : 0;
      tiles += '<button type="button" class="stile" data-subject="' + c.subject + '" data-act="open-course" data-id="' + esc(c.id) + '" data-k="c-' + esc(c.id) + '">' +
        '<span class="sicon" aria-hidden="true">' + subjectIcon(c.subject, 30) + '</span>' +
        '<span class="nm">' + H(c.title) + '</span>' +
        (c.sample ? '<span class="tag">تجريبي</span>' : '') +
        '<span class="meta">' + num(done) + ' من ' + countWord(total, W_LESSONS_GEN) + '</span>' +
        '<span class="bar" aria-hidden="true"><span style="width:' + pct + '%"></span></span></button>';
    });
  });
  return tiles;
  };
  /* صفّ الطفل أولًا ومعه «قريبًا» للمواد التي لم تُضَف، ثم كل صف أضافه بموادّه فقط */
  var sections;
  if (gs.length === 1) sections = '<div class="sgrid">' + tiles + grid(gs[0], true) + '</div>';
  else {
    sections = gs.map(function (g, i) {
      var t = grid(g, i === 0);
      return t ? '<h2 class="sec-title">الصف ' + GRADE_NAMES[g] + '</h2><div class="sgrid">' + t + '</div>' : '';
    }).join('');
  }
  return '<header class="topbar">' +
    '<button type="button" class="icon-btn" data-act="switch-profile" data-k="switch" aria-label="تبديل الطفل" style="width:auto;gap:8px;padding:0 4px">' +
    avatarBadge(p.avatar, 'sm', 42) + '</button>' +
    '<h1 class="h1" style="flex:1;font-size:22px">مواد ' + esc(p.name) + '</h1>' + statsHtml(p) + '</header>' +
    '<main class="screen"><p class="sub read" style="margin:12px 18px 6px">' + H('[[اخْتَرْ|اخْتَارِي]] مَادَّةً [[لِتَبْدَأَ|لِتَبْدَئِي]]') + '</p>' +
    notice + sections +
    (COURSES.length ? '<div class="center-col" style="padding:14px 16px 8px"><button type="button" class="link-btn" data-act="parent" data-k="parent-subjects">' +
      ico('lock', 22) + '<span>لوحة وليّ الأمر</span></button></div>' : '') +
    '</main>' + navHtml('path');
}

/* ---------- الدرب ---------- */
var PATH_DX = [0, 62, 92, 62, 0, -62, -92, -62];
var ROW_H = 104;
var PATH_TOP = 60;

function pathModel(p, c) {
  var prog = courseProg(p, c.id);
  var flat = c.lessonsFlat;
  var st = {};
  flat.forEach(function (l, i) {
    var done = !!prog.done[l.id];
    var prevDone = i === 0 || !!prog.done[flat[i - 1].id];
    st[l.id] = done ? 'done' : ((p.unlockAll || prevDone) ? 'open' : 'locked');
  });
  var currentId = null;
  for (var i = 0; i < flat.length; i++) {
    if (st[flat[i].id] === 'open') { currentId = flat[i].id; break; }
  }
  var allDone = flat.length > 0 && flat.every(function (l) { return !!prog.done[l.id]; });
  var units = c.units.map(function (u) {
    var nodes = u.lessons.map(function (l, li) {
      return { kind: 'lesson', id: l.id, obj: l, idx: li, st: l.id === currentId ? 'current' : st[l.id] };
    });
    if (u.lessons.length) {
      nodes.push({ kind: 'review', id: u.id, obj: u, st: prog.reviews[u.id] ? 'done' : (unitComplete(p, c, u) ? 'open' : 'locked') });
    }
    return { unit: u, nodes: nodes };
  });
  if (units.length) {
    units[units.length - 1].nodes.push({ kind: 'final', id: c.id, obj: c, st: prog.final ? 'done' : (allDone ? 'open' : 'locked') });
  }
  if (!currentId) {
    outer:
    for (var a = 0; a < units.length; a++) {
      for (var b = 0; b < units[a].nodes.length; b++) {
        if (units[a].nodes[b].st === 'open') { units[a].nodes[b].st = 'current'; break outer; }
      }
    }
  }
  return units;
}
function nodeLabel(nd) {
  var stTxt = { done: 'مكتمل', current: 'الدرس الحالي', open: 'متاح', locked: 'مقفل' }[nd.st];
  if (nd.kind === 'lesson') return 'الدرس ' + lessonOrdinal(nd.idx) + ': ' + T(nd.obj.title) + '، ' + stTxt;
  if (nd.kind === 'review') return 'مراجعة الوحدة، ' + stTxt;
  return 'تحدّي المادة، ' + stTxt;
}
function nodeIcon(nd) {
  if (nd.st === 'locked' && nd.kind === 'lesson') return ico('lock', 28);
  if (nd.kind === 'review') return ico('review', 32);
  if (nd.kind === 'final') return ico('trophy', 32);
  if (nd.st === 'done') return ico('check', 32, 3.2);
  return icoStarSolid(nd.st === 'current' ? 38 : 32);
}
function unitSection(model, ui, c) {
  var nodes = model.nodes;
  var u = model.unit;
  var hgt = PATH_TOP + nodes.length * ROW_H + 8;
  var pts = nodes.map(function (nd, i) {
    return { x: 160 + PATH_DX[i % PATH_DX.length], y: PATH_TOP + i * ROW_H + ROW_H / 2 };
  });
  var d = '';
  pts.forEach(function (pt, i) {
    if (i === 0) { d += 'M' + pt.x + ' ' + pt.y; return; }
    var pr = pts[i - 1];
    d += ' C ' + pr.x + ' ' + (pr.y + ROW_H / 2) + ' ' + pt.x + ' ' + (pt.y - ROW_H / 2) + ' ' + pt.x + ' ' + pt.y;
  });
  var inner = '<svg class="trail" width="320" height="' + hgt + '" viewBox="0 0 320 ' + hgt + '" aria-hidden="true" focusable="false">' +
    '<path d="' + d + '" fill="none" style="stroke:var(--trail)" stroke-width="5" stroke-linecap="round" stroke-dasharray="0.5 13"/></svg>';
  nodes.forEach(function (nd, i) {
    var pt = pts[i];
    var cur = nd.st === 'current';
    var size = cur ? 84 : 72;
    var cls = 'node ' + (nd.st === 'locked' ? 'locked' : nd.st === 'open' ? 'open' : nd.st === 'current' ? 'current' : 'done');
    var attrs = ' data-act="node" data-kind="' + nd.kind + '" data-id="' + esc(nd.id) + '"';
    if (cur) inner += '<span class="ring" style="left:' + (pt.x - 53) + 'px;top:' + (pt.y - 53) + 'px"></span>';
    inner += '<button type="button" class="' + cls + '" style="left:' + (pt.x - size / 2) + 'px;top:' + (pt.y - size / 2) + 'px"' + attrs +
      ' data-k="n-' + nd.kind + '-' + esc(nd.id) + '" aria-label="' + esc(nodeLabel(nd)) + '">' + nodeIcon(nd) + '</button>';
    if (cur) {
      var word = nd.kind === 'lesson' ? '[[ابدأ|ابدئي]]' : nd.kind === 'review' ? '[[راجع|راجعي]]' : 'التحدّي';
      inner += '<div class="bubble-wrap" style="left:' + pt.x + 'px;top:' + (pt.y - size / 2 - 56) + 'px">' +
        '<button type="button" class="bubble" tabindex="-1" aria-hidden="true"' + attrs + '>' + esc(T(word)) + '</button></div>';
      var ms = 92;
      var onLeft = PATH_DX[i % PATH_DX.length] >= 0;
      var mx = onLeft ? pt.x - size / 2 - ms - 16 : pt.x + size / 2 + 16;
      mx = Math.max(0, Math.min(320 - ms, mx));
      inner += '<div class="path-mascot" style="left:' + mx + 'px;top:' + (pt.y - 58) + 'px">' + hoopoe(ms, 'idle', onLeft) + '</div>';
    }
  });
  var hasGuide = Array.isArray(u.guide) && u.guide.length > 0;
  var unitLabel = u.label ? T(u.label) : 'الوحدة ' + unitOrdinal(ui);
  return '<section aria-label="' + esc(unitLabel + ': ' + T(u.title)) + '">' +
    '<div class="unit-card"><div><div class="k">' + esc(unitLabel) + '، الصف ' + GRADE_NAMES[c.grade] + '</div>' +
    '<h2 class="t">' + H(u.title) + '</h2></div>' +
    (hasGuide ? '<button type="button" class="gbtn" data-act="guide" data-id="' + esc(u.id) + '" data-k="g-' + esc(u.id) + '">' +
      ico('book', 20) + '<span>دليل الوحدة</span></button>' : '') + '</div>' +
    '<div class="path-col" style="height:' + hgt + 'px">' + inner + '</div></section>';
}
function scrPath() {
  var p = activeProfile();
  var c = COURSE_BY_ID[state.courseId];
  var models = pathModel(p, c);
  var body = models.map(function (m, i) { return unitSection(m, i, c); }).join('');
  if (courseProg(p, c.id).final) {
    body += '<p class="path-end">' + esc(T('[[أنهيتَ|أنهيتِ]] هذه المادة كلها! [[يمكنك|يمكنكِ]] إعادة أي درس متى [[شئت|شئتِ]].')) + '</p>';
  }
  return '<header class="topbar"><button type="button" class="subj-chip" data-act="to-subjects" data-k="chip" aria-label="' +
    esc('تغيير المادة، المادة الحالية: ' + T(c.title)) + '"><span class="subj-dot" aria-hidden="true">' + subjectIcon(c.subject, 20) +
    '</span><span class="t">' + H(c.title) + '</span>' + ico('chev', 18, 2.6) + '</button>' + statsHtml(p) + '</header>' +
    '<main class="screen" id="path-scroll">' + body + '<div style="height:24px"></div></main>' + navHtml('path');
}

/* ---------- التدريب ---------- */
function practicePool(p) {
  var refs = [];
  var seen = {};
  p.mistakes.slice().reverse().forEach(function (k) {
    var r = refByKey(k);
    if (r && !seen[k] && coursesFor(p).indexOf(r.course) !== -1) { seen[k] = 1; refs.push(r); }
  });
  var extra = [];
  coursesFor(p).forEach(function (c) {
    var prog = courseProg(p, c.id);
    c.lessonsFlat.forEach(function (l) {
      if (!prog.done[l.id]) return;
      scoredRefs(c, l).forEach(function (r) { if (!seen[r.key]) extra.push(r); });
    });
  });
  refs = refs.slice(0, PRACTICE_SIZE);
  shuffle(extra).forEach(function (r) { if (refs.length < PRACTICE_SIZE) refs.push(r); });
  return refs;
}
function scrPractice() {
  var p = activeProfile();
  var pool = practicePool(p);
  var mist = p.mistakes.filter(function (k) { return !!refByKey(k); }).length;
  var inner;
  if (!pool.length) {
    inner = '<div class="center-col empty">' + hoopoe(130, 'idle') +
      '<h1 class="h1">لا يوجد تدريب بعد</h1><p class="sub">' + esc(T('[[أَنْهِ|أَنْهِي]] درسًا واحدًا على الأقل، ثم [[عُدْ|عُودِي]] إلى هنا لتثبيت ما [[تعلّمته|تعلّمتِه]].')) + '</p>' +
      '<div style="width:100%;max-width:360px;margin-top:12px"><button type="button" class="btn" data-act="nav" data-to="path" data-k="go-path">إلى الدرب</button></div></div>';
  } else {
    var text;
    if (mist === 1) text = '[[لديك|لديكِ]] سؤال واحد [[أخطأتَ|أخطأتِ]] فيه من قبل. لنجرّبه مرة أخرى!';
    else if (mist === 2) text = '[[لديك|لديكِ]] سؤالان [[أخطأتَ|أخطأتِ]] فيهما من قبل. لنجرّبهما مرة أخرى!';
    else if (mist > 2) text = '[[لديك|لديكِ]] ' + countWord(mist, W_QUESTIONS) + ' [[أخطأتَ|أخطأتِ]] فيها من قبل. لنجرّبها مرة أخرى!';
    else text = 'أسئلة منوّعة من الدروس التي [[أنهيتها|أنهيتِها]]، لتبقى المعلومات في الذاكرة.';
    inner = '<div class="center-col empty">' + hoopoe(130, 'happy') +
      '<h1 class="h1">تدريب سريع</h1><p class="sub">' + esc(T(text)) + '</p>' +
      '<div style="width:100%;max-width:360px;margin-top:12px"><button type="button" class="btn" data-act="practice-start" data-k="practice-start">' +
      ico('dumbbell', 24) + '<span>' + esc(T('[[ابدأ|ابدئي]] التدريب')) + '</span></button></div></div>';
  }
  return '<header class="topbar"><h1 class="h1" style="flex:1">تدريب</h1>' + statsHtml(p) + '</header>' +
    '<main class="screen">' + inner + '</main>' + navHtml('practice');
}

/* ---------- الملصقات ---------- */
function scrStickers() {
  var p = activeProfile();
  var defs = allStickerDefs(p);
  var got = defs.filter(function (d) { return !!p.stickers[d.id]; }).length;
  var cards = defs.map(function (d) {
    var earned = !!p.stickers[d.id];
    return '<div class="stk' + (earned ? '' : ' locked') + '">' + stickerArt(d, 70) +
      '<span>' + esc(T(d.title)) + '</span>' +
      '<span class="d">' + (earned ? esc(friendlyDate(p.stickers[d.id])) : esc(T(d.hint))) + '</span>' +
      '<span class="sr-only">' + (earned ? 'حصلت عليه' : 'لم تحصل عليه بعد') + '</span></div>';
  }).join('');
  return '<header class="topbar"><h1 class="h1" style="flex:1">ملصقاتي</h1><span class="sub" style="font-weight:800">' +
    num(got) + ' من ' + num(defs.length) + '</span></header>' +
    '<main class="screen"><div class="album">' + cards + '</div></main>' + navHtml('stickers');
}

/* ---------- أنا ---------- */
var DAY_NAMES = ['أحد', 'إثنين', 'ثلاثاء', 'أربعاء', 'خميس', 'جمعة', 'سبت'];
function scrMe() {
  var p = activeProfile();
  var set = {};
  p.days.forEach(function (k) { set[k] = 1; });
  var week = '';
  for (var i = 6; i >= 0; i--) {
    var d = now();
    d.setDate(d.getDate() - i);
    var on = !!set[dayKey(d)];
    week += '<div class="day' + (on ? '' : ' off') + (i === 0 ? ' today' : '') + '"><span class="dot">' + icoSun(26) + '</span><span>' +
      DAY_NAMES[d.getDay()] + '</span><span class="sr-only">' + (on ? 'تعلّم في هذا اليوم' : 'لا نشاط') + '</span></div>';
  }
  var sw = function (act, on, label, sub) {
    return '<div class="row"><div><div class="rl" id="lb-' + act + '">' + label + '</div>' + (sub ? '<div class="rs">' + sub + '</div>' : '') + '</div>' +
      '<button type="button" class="switch" role="switch" aria-checked="' + (on ? 'true' : 'false') + '" aria-labelledby="lb-' + act + '" data-act="' + act + '" data-k="' + act + '"></button></div>';
  };
  var voiceNote = Speech.can('ar') ? 'يقرأ السؤال عند ظهوره' : 'لا يوجد صوت عربي على هذا الجهاز';
  return '<header class="topbar"><h1 class="h1" style="flex:1">أنا</h1>' + statsHtml(p) + '</header>' +
    '<main class="screen">' +
    '<div class="card me-card">' + avatarBadge(p.avatar) + '<div><div class="nm">' + esc(p.name) + '</div>' +
    '<div class="sub">' + gradesText(p) + '، ' + countWord(p.stats.lessons, { zero: 'لم يكتمل أي درس بعد', one: 'درس واحد مكتمل', two: 'درسان مكتملان', few: 'دروس مكتملة', many: 'درسًا مكتملًا', hundred: 'درس مكتمل' }) + '</div></div></div>' +
    '<h2 class="sec-title">هذا الأسبوع</h2><div class="card week">' + week + '</div>' +
    '<h2 class="sec-title">الإعدادات</h2><div class="card rows">' +
    sw('toggle-autoread', p.autoRead, 'قراءة الأسئلة بصوت', voiceNote) +
    sw('toggle-sound', store.sound, 'المؤثرات الصوتية', '') + '</div>' +
    '<div class="center-col" style="padding:18px 16px 26px;gap:4px">' +
    '<button type="button" class="link-btn" data-act="my-grades" data-k="my-grades">' + ico('book', 22) + '<span>صفوفي وموادي</span></button>' +
    (p.acct ? '<p class="sub" style="font-size:14px;margin:8px 0 0">الحساب: <bdi dir="ltr">' + esc(p.acct.email) + '</bdi></p>' +
      '<button type="button" class="link-btn" data-act="logout" data-id="' + esc(p.id) + '" data-k="logout">' + ico('back', 22) + '<span>تسجيل الخروج</span></button>' : '') +
    '<button type="button" class="link-btn" data-act="switch-profile" data-k="switch">' + ico('swap', 22) + '<span>تبديل الطفل</span></button>' +
    '<button type="button" class="link-btn" data-act="parent" data-k="parent">' + ico('lock', 22) + '<span>لوحة وليّ الأمر</span></button></div>' +
    '</main>' + navHtml('me');
}

/* ---------- بوابة وليّ الأمر ---------- */
function newGate(back) {
  return { a: 12 + Math.floor(Math.random() * 8), b: 3 + Math.floor(Math.random() * 7), val: '', back: back, wrong: false };
}
function scrGate() {
  var g = state.gate;
  return backBar('لوحة وليّ الأمر', 'gate-cancel') +
    '<main class="screen"><div class="center-col gate' + (g.wrong ? ' shake' : '') + '">' +
    '<span class="subj-dot" style="width:64px;height:64px;border-radius:20px" aria-hidden="true">' + ico('lock', 34) + '</span>' +
    '<p class="sub">هذه المنطقة للوالدين. اكتب ناتج:</p>' +
    '<div class="q2" aria-hidden="true">' + num(g.a) + ' × ' + num(g.b) + '</div>' +
    '<label class="sr-only" for="gate-in">' + 'ناتج ' + g.a + ' ضرب ' + g.b + '</label>' +
    '<input id="gate-in" class="text-in" style="width:160px;text-align:center" type="text" inputmode="numeric" autocomplete="off" data-k="gate-in" value="' + esc(g.val) + '">' +
    (g.wrong ? '<p class="sub danger" role="alert">الناتج غير صحيح، جرّب مرة أخرى.</p>' : '') +
    '<div style="width:100%;max-width:300px;margin-top:6px"><button type="button" class="btn" data-act="gate-submit" data-k="gate-submit">دخول</button></div>' +
    '</div></main>';
}

/* ---------- لوحة وليّ الأمر ---------- */
function makeCode() {
  /* بلا بيانات الحساب: رمز النقل لا يحمل رمز الدخول؛ الحساب يُدخل إليه بالبريد على الجهاز الآخر */
  var json = JSON.stringify({ v: 1, app: 'hudhud', profiles: store.profiles.map(function (p) {
    var o = {};
    Object.keys(p).forEach(function (k) { if (k !== 'acct') o[k] = p[k]; });
    return o;
  }) });
  var b64;
  try {
    var bytes = new TextEncoder().encode(json);
    var bin = '';
    for (var i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
    b64 = btoa(bin);
  } catch (e) {
    b64 = btoa(unescape(encodeURIComponent(json)));
  }
  return 'HUD1:' + b64;
}
function readCode(code) {
  var s = String(code || '').replace(/\s+/g, '');
  if (s.indexOf('HUD1:') !== 0) return null;
  try {
    var bin = atob(s.slice(5));
    var json;
    try {
      var arr = new Uint8Array(bin.length);
      for (var i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
      json = new TextDecoder().decode(arr);
    } catch (e) {
      json = decodeURIComponent(escape(bin));
    }
    var d = JSON.parse(json);
    if (!d || d.app !== 'hudhud' || !Array.isArray(d.profiles)) return null;
    return d.profiles.filter(function (p) { return p && p.id && p.name; }).map(normalizeProfile);
  } catch (e) {
    return null;
  }
}
function scrParent() {
  var pv = state.parent;
  var kids = store.profiles.map(function (p) {
    var prog = coursesFor(p).map(function (c) {
      return '<div class="rs">' + H(c.title) + (c.sample ? ' (تجريبي)' : '') + ': ' + num(courseDoneCount(p, c)) + ' من ' +
        countWord(c.lessonsFlat.length, W_LESSONS_GEN) + '</div>';
    }).join('');
    return '<div class="card kid-card" style="margin:0 16px 14px;padding:14px">' +
      '<div style="display:flex;align-items:center;gap:12px">' + avatarBadge(p.avatar, 'sm', 42) +
      '<div style="flex:1"><div class="rl" style="font-size:19px;font-weight:800">' + esc(p.name) + '</div><div class="rs">' + gradesText(p) +
      '، ' + num(p.stars) + ' نجمة</div>' + (p.acct ? '<div class="rs" dir="ltr" style="text-align:right">' + esc(p.acct.email) + '</div>' : '') + '</div>' +
      '<button type="button" class="btn ghost small" data-act="edit-profile" data-id="' + esc(p.id) + '" data-k="edit-' + esc(p.id) + '">تعديل</button></div>' +
      '<div style="margin-top:10px">' + (prog || '<div class="rs">لا توجد مواد لصفّه بعد.</div>') + '</div>' +
      '<div class="row" style="border-bottom:none"><div><div class="rl" id="lb-u-' + esc(p.id) + '">فتح كل الدروس</div>' +
      '<div class="rs">ليبدأ من درس صفّه الحالي بدل البداية</div></div>' +
      '<button type="button" class="switch" role="switch" aria-checked="' + (p.unlockAll ? 'true' : 'false') + '" aria-labelledby="lb-u-' + esc(p.id) +
      '" data-act="toggle-unlock" data-id="' + esc(p.id) + '" data-k="unlock-' + esc(p.id) + '"></button></div>' +
      (coursesFor(p).some(function (c) { return c.hasSupport; })
        ? '<div class="row" style="border-bottom:none"><div><div class="rl" id="lb-s-' + esc(p.id) + '">وضع الدعم</div>' +
          '<div class="rs">ترجمة وشرح أكثر وتدريب موجّه، في المواد التي فيها دعم. الأسئلة والتقدّم كما هي</div></div>' +
          '<button type="button" class="switch" role="switch" aria-checked="' + (p.support ? 'true' : 'false') + '" aria-labelledby="lb-s-' + esc(p.id) +
          '" data-act="toggle-support" data-id="' + esc(p.id) + '" data-k="support-' + esc(p.id) + '"></button></div>' : '') +
      '<button type="button" class="link-btn danger" style="padding:0" data-act="ask-delete" data-id="' + esc(p.id) + '" data-k="del-' + esc(p.id) + '">حذف الملف</button>' +
      '</div>';
  }).join('');
  var errs = PACK_ERRORS.length
    ? '<div class="notice danger" role="alert">منهاج لم يُحمَّل بسبب خطأ: ' + esc(PACK_ERRORS.join('، ')) + '</div>' : '';
  /* اللوحة ثلاثة أقسام، يظهر واحد منها في كل مرة (3.3): الأطفال، المناهج، النسخ والنقل */
  var tab = PARENT_TABS[pv.tab] ? pv.tab : 'kids';
  var tabs = '<div class="ptabs" role="tablist" aria-label="أقسام اللوحة">' + Object.keys(PARENT_TABS).map(function (k) {
    return '<button type="button" role="tab" id="pt-' + k + '" aria-selected="' + (k === tab ? 'true' : 'false') + '" aria-controls="pt-panel" data-act="parent-tab" data-tab="' + k +
      '" data-k="tab-' + k + '">' + PARENT_TABS[k] + (k === 'courses' && PACK_ERRORS.length ? ' <span class="pt-dot" aria-label="فيه خطأ">!</span>' : '') + '</button>';
  }).join('') + '</div>';
  var body;
  if (tab === 'kids') {
    body = kids +
      '<div style="margin:0 16px"><button type="button" class="btn ghost" data-act="add-profile" data-k="add">' + ico('plus', 24) + '<span>إضافة طفل</span></button></div>';
  } else if (tab === 'courses') {
    body = errs + curriculaSection();
  } else {
    body = '<h2 class="sec-title">نقل التقدّم إلى جهاز آخر</h2>' +
      '<div class="card" style="margin:0 16px 14px;padding:14px;display:flex;flex-direction:column;gap:10px">' +
      '<p class="sub" style="font-size:15px">يُحفظ التقدّم على هذا الجهاز. لنقله: أنشئ رمزًا هنا، ثم الصقه في اللعبة على الجهاز الآخر.</p>' +
      '<button type="button" class="btn ghost small" style="width:100%" data-act="export" data-k="export">' + ico('copy', 22) + '<span>إنشاء رمز النقل</span></button>' +
      (pv.code ? '<label class="sr-only" for="code-out">رمز النقل</label><textarea id="code-out" class="code-box" readonly data-k="code-out">' + esc(pv.code) + '</textarea>' +
        '<button type="button" class="btn small" style="width:100%" data-act="copy-code" data-k="copy">نسخ الرمز</button>' : '') +
      '<label class="rl" for="code-in" style="margin-top:6px">استيراد رمز من جهاز آخر</label>' +
      '<textarea id="code-in" class="code-box" data-k="code-in" placeholder="HUD1:...">' + esc(pv.importText) + '</textarea>' +
      '<button type="button" class="btn ghost small" style="width:100%" data-act="import" data-k="import">استيراد</button>' +
      (pv.msg ? '<p class="sub" role="status" style="font-size:15px">' + esc(pv.msg) + '</p>' : '') +
      '</div>' + (SITE ? '' : saveCopyCard());
  }
  return backBar('لوحة وليّ الأمر', 'parent-back') + tabs +
    '<main class="screen" id="pt-panel" role="tabpanel" aria-labelledby="pt-' + tab + '">' +
    (memOnly ? '<div class="notice danger" role="alert">التخزين معطّل في هذا المتصفح، فلن يُحفظ التقدّم بعد إغلاق الصفحة.</div>' : '') +
    body +
    '<p class="sub" style="text-align:center;font-size:13px;margin:22px 0 26px">هُدهود، الإصدار ' + APP_VERSION + '</p>' +
    '</main>';
}
var PARENT_TABS = { kids: 'الأطفال', courses: 'المناهج', copy: 'النسخ والنقل' };

/* ---------- المناهج: إضافة مادة أو وحدات من ملف، وحفظ نسخة ---------- */
function planHtml(plan) {
  var head = '<div class="rl">«' + H(plan.title) + '»' + (plan.grade ? '، الصف ' + GRADE_NAMES[plan.grade] : '') +
    (plan.isNew ? ' <span class="chip ok">مادة جديدة</span>' : '') + '</div>';
  if (plan.errors.length) {
    return '<div class="plan">' + head + '<div class="notice danger" role="alert">لا يمكن إضافة هذا الملف، ففيه ' +
      countWord(plan.errors.length, W_ERRORS) + ':<ul class="plan-errs">' +
      plan.errors.slice(0, 6).map(function (e) { return '<li dir="auto">' + esc(e) + '</li>'; }).join('') +
      (plan.errors.length > 6 ? '<li>…</li>' : '') + '</ul>أرسل هذه الرسالة إلى Claude ليصحّح الملف.</div></div>';
  }
  var parts = [];
  if (plan.add.length) parts.push('وحدات جديدة: ' + num(plan.add.length));
  if (plan.update.length) parts.push('وحدات محدّثة: ' + num(plan.update.length));
  if (plan.same.length) parts.push('بلا تغيير: ' + num(plan.same.length));
  return '<div class="plan">' + head + '<div class="rs">' + parts.join(' · ') + '</div>' +
    (plan.lost ? '<div class="notice danger" role="alert">تنبيه: عدد الأسئلة القديمة التي لم تعد في الوحدات المحدّثة: ' + num(plan.lost) +
      '. يضيع تقدّم الطفل فيها.</div>' : '') + '</div>';
}
/* 3.3.3: المواد مجمّعة بحسب الصف، كل مادة سطر واحد يُفتح بالضغط عليه (أزرارها داخله)،
   وبطاقة الإضافة في أعلى القسم: مع كثرة المواد كانت في آخر صفحة طويلة جدًّا فلا يصل إليها وليّ الأمر
   ولا يرى رسائلها (نجاح الإضافة أو امتلاء التخزين). */
var W_COURSES = { one: 'مادة واحدة', two: 'مادتان', few: 'مواد', many: 'مادة', hundred: 'مادة' };
function courseRowHtml(c, open) {
  var pv = state.parent;
  var cid = esc(c.id);
  var cov = courseCoverage(c);
  var lessons = countWord(c.lessonsFlat.length, W_LESSONS_GEN).replace('درسين', 'درسان');
  var head = '<button type="button" class="crow" data-act="course-open" data-id="' + cid + '" data-k="co-' + cid +
    '" aria-expanded="' + (open ? 'true' : 'false') + '" aria-controls="cd-' + cid + '">' +
    '<span class="subj-dot" aria-hidden="true">' + subjectIcon(c.subject, 18) + '</span>' +
    '<span class="crow-main"><span class="rl">' + H(c.title) + (c.sample ? ' (تجريبي)' : '') + '</span>' +
    '<span class="rs">' + countWord(c.units.length, W_UNITS_GEN) + '، ' + lessons + (cov ? '، التغطية ' + num(cov.pct) + '٪' : '') + '</span></span>' +
    '<span class="crow-chev" aria-hidden="true">' + ico('chev', 20) + '</span></button>';
  if (!open) return '<div class="crow-wrap" data-subject="' + esc(c.subject) + '">' + head + '</div>';
  var info = '<div class="rs">' + SUBJECTS[c.subject].name + '، الصف ' + GRADE_NAMES[c.grade] +
    (SITE ? '' : c.fromLib ? '' : ' · مضمّنة في الملف') + (c.hasSupport ? ' · فيها وضع الدعم' : '') + '</div>' +
    (cov ? '<div class="rs">تغطية الكتاب: ' + num(cov.pct) + '٪ من ' + num(cov.total) + ' بندًا' + (cov.missing ? '، ' + num(cov.missing) + ' غير مغطّى' : '') + '</div>' : '');
  var acts = pv.confirmRemove === c.id
    ? '<div class="crow-acts"><button type="button" class="btn small danger" data-act="course-remove-yes" data-id="' + cid + '" data-k="rmy-' + cid + '">احذفها من هذا الجهاز</button>' +
      '<button type="button" class="btn ghost small" data-act="course-remove-no" data-k="rmn-' + cid + '">تراجع</button></div>'
    : '<div class="crow-acts">' +
      (cov ? '<button type="button" class="btn ghost small" data-act="coverage" data-id="' + cid + '" data-k="cov-' + cid + '">التغطية</button>' : '') +
      (SITE ? '' : '<button type="button" class="btn ghost small" data-act="course-file" data-id="' + cid + '" data-k="cf-' + cid + '">تنزيل ملفها</button>') +
      (c.fromLib && !SITE ? '<button type="button" class="btn ghost small" data-act="course-remove" data-id="' + cid + '" data-k="rm-' + cid + '">حذف</button>' : '') + '</div>';
  return '<div class="crow-wrap open" data-subject="' + esc(c.subject) + '">' + head +
    '<div class="crow-body" id="cd-' + cid + '">' + info + acts + '</div></div>';
}
function coursesListHtml() {
  var pv = state.parent;
  if (!COURSES.length) return '<div class="card rows"><div class="row"><div class="rs">' + (SITE ? 'لا توجد مواد لصفوف أطفالك بعد.' : 'لا توجد مواد بعد. أضف أول مادة من الأعلى.') + '</div></div></div>';
  var single = COURSES.length === 1;
  var byGrade = {};
  COURSES.forEach(function (c) { (byGrade[c.grade] = byGrade[c.grade] || []).push(c); });
  return Object.keys(byGrade).map(Number).sort(function (a, b) { return a - b; }).map(function (g) {
    var list = byGrade[g].slice().sort(function (a, b) {
      return (SUBJECT_KEYS.indexOf(a.subject) - SUBJECT_KEYS.indexOf(b.subject)) || (COURSES.indexOf(a) - COURSES.indexOf(b));
    });
    return '<h3 class="cgrp">الصف ' + GRADE_NAMES[g] + ' <span>' + countWord(list.length, W_COURSES) + '</span></h3>' +
      '<div class="card rows crows">' + list.map(function (c) {
        return courseRowHtml(c, single || pv.openCourse === c.id || pv.confirmRemove === c.id);
      }).join('') + '</div>';
  }).join('');
}
function libSizeHtml() {
  if (!LIB_SIZE) return '';
  var mb = LIB_SIZE / 1048576;
  var txt = mb >= 0.1 ? num(String(Math.round(mb * 10) / 10).replace('.', '٫')) + ' م.ب' : num(Math.max(1, Math.round(LIB_SIZE / 1024))) + ' ك.ب';
  var tight = libMode === 'ls' && mb > 3.5;
  return '<p class="sub' + (tight ? ' lib-warn' : '') + '" style="margin:14px 16px 0;font-size:14px">حجم المواد على هذا الجهاز: ' + txt +
    (libMode === 'ls' ? (tight ? '. هذا المتصفح يحفظ نحو ٥ م.ب فقط، فقد يتعذّر إضافة المزيد؛ افتح اللعبة في متصفح Chrome.' : ' (تخزين محدود في هذا المتصفح)') : '') +
    (libMode === 'mem' ? ' (لا يُحفظ بعد إغلاق الصفحة)' : '') + '</p>';
}
function curriculaSection() {
  var pv = state.parent;
  if (SITE) {
    return '<p class="sub" style="margin:0 16px 12px;font-size:15px">مواد هذا الموقع يضيفها فريق هُدهود، وتظهر للأطفال وحدها حين تُنشر. ' +
      'وهنا مواد صفوف الأطفال على هذا الجهاز وتغطيتها للكتاب.</p>' +
      '<h2 class="sec-title">مواد صفوف أطفالك' + (COURSES.length ? ' <span class="sec-n">' + countWord(COURSES.length, W_COURSES) + '</span>' : '') + '</h2>' +
      coursesListHtml() +
      (CATALOG.length ? '<p class="sub" style="margin:14px 16px 0;font-size:14px">في الموقع الآن ' + countWord(CATALOG.length, W_COURSES) + ' ل' +
        gradesText({ grade: catalogGrades()[0], more: catalogGrades().slice(1) }) + '.</p>' : '');
  }
  var chosen = pv.pkgName
    ? '<div class="row" style="border-bottom:none"><div><div class="rl">' + esc(pv.pkgName) + '</div><div class="rs">' +
      num(Math.max(1, Math.round(pv.pkgText.length / 1024))) + ' ك.ب</div></div>' +
      '<button type="button" class="link-btn" data-act="pkg-clear" data-k="pkg-clear">إلغاء</button></div>'
    : '<label class="rl" for="pkg-in">أو الصق نصّ الملف هنا</label>' +
      '<textarea id="pkg-in" class="code-box short" data-k="pkg-in" dir="ltr" placeholder=\'{"hudhud": "units/1", ...}\'>' + esc(pv.pkgText) + '</textarea>';
  var plans = pv.plans || [];
  var ok = plans.length && plans.every(function (pl) { return !pl.errors.length; });
  var addCard = '<div class="card" style="margin:0 16px 14px;padding:14px;display:flex;flex-direction:column;gap:10px">' +
    '<div class="rl" style="font-size:18px">إضافة مادة أو وحدات</div>' +
    '<p class="sub" style="font-size:15px">اختر ملف المادة الذي أعدّه Claude (ينتهي بـ <bdi dir="ltr">.hudhud.json</bdi>). تُضاف الوحدات الجديدة، وتُحدَّث الموجودة، ويبقى تقدّم الطفل.</p>' +
    '<label class="btn ghost small" style="width:100%" for="pkg-file" data-k="pkg-pick">' + ico('plus', 22) + '<span>اختيار ملف</span></label>' +
    '<input type="file" id="pkg-file" class="sr-only" accept=".json,.txt,application/json,text/plain" data-k="pkg-file">' +
    chosen +
    (pv.pkgName ? '' : '<button type="button" class="btn ghost small" style="width:100%" data-act="pkg-check" data-k="pkg-check">فحص</button>') +
    (pv.pkgErr ? '<div class="notice danger" role="alert">' + esc(pv.pkgErr) + '</div>' : '') +
    plans.map(planHtml).join('') +
    (ok ? '<button type="button" class="btn" style="width:100%" data-act="pkg-add" data-k="pkg-add">إضافة إلى اللعبة</button>' : '') +
    (pv.pkgMsg ? '<p class="sub" role="status" style="font-size:15px">' + esc(pv.pkgMsg) + '</p>' : '') +
    '</div>';
  return addCard +
    '<h2 class="sec-title">المواد على هذا الجهاز' + (COURSES.length ? ' <span class="sec-n">' + countWord(COURSES.length, W_COURSES) + '</span>' : '') + '</h2>' +
    (pv.listMsg ? '<p class="sub" role="status" style="margin:0 16px 10px;font-size:15px">' + esc(pv.listMsg) + '</p>' : '') +
    coursesListHtml() + libSizeHtml();
}
function saveCopyCard() {
  var pv = state.parent;
  return '<div class="card" style="margin:0 16px 14px;padding:14px;display:flex;flex-direction:column;gap:10px">' +
    '<div class="rl" style="font-size:18px">حفظ نسخة</div>' +
    '<p class="sub" style="font-size:15px">«نسخة المناهج» ملف فيه كل المواد لتضيفها إلى لعبة على جهاز آخر. «لعبة كاملة» ملف واحد يفتحه الطفل مباشرة وفيه كل المواد.</p>' +
    '<button type="button" class="btn ghost small" style="width:100%" data-act="lib-export" data-k="lib-export">حفظ نسخة المناهج</button>' +
    '<button type="button" class="btn ghost small" style="width:100%" data-act="lib-standalone" data-k="lib-standalone">حفظ لعبة كاملة</button>' +
    (pv.saveMsg ? '<p class="sub" role="status" style="font-size:15px">' + esc(pv.saveMsg) + '</p>' : '') +
    '</div>';
}

/* ---------- دليل الوحدة: شرح يُقرأ قبل الدروس ----------
   كتل الدليل: نص عادي، أو {h} عنوان، أو {p} فقرة، أو {tip} تنبيه،
   أو {words: [[كلمة، معناها]...]} جدول مفردات، أو {ex: [[جملة، ترجمتها] أو جملة...]} أمثلة.
   الكلمات والجمل تُنطق عند الضغط عليها إن وُجد صوت مناسب. */
function speakable(t) {
  return String(t).replace(/~~[^~]*~~/g, ' ').replace(/\*\*/g, '').replace(/_{2,}/g, ', ').replace(/[✓✗]/g, ' ').replace(/\s*(→|←|·|•)\s*/g, ', ').replace(/\s*\/\s*/g, ', ').replace(/…|\.\.\./g, ' ').trim();
}
function sayTap(text, cls) {
  var t = T(text);
  var d = dirOf(t);
  var lang = d === 'ltr' ? 'en' : 'ar';
  if (!Speech.can(lang)) return '<span class="' + cls + '" dir="' + d + '">' + HK(text) + '</span>';
  return '<button type="button" class="' + cls + ' say-tap" data-act="say-text" data-text="' + esc(speakable(t)) + '" data-lang="' + lang +
    '" dir="' + d + '"><span>' + HK(text) + '</span>' + icoSpeaker(17) + '</button>';
}
function guideBlockHtml(b) {
  if (typeof b === 'string') b = { p: b };
  if (!b || typeof b !== 'object') return '';
  if (b.svg) {
    return '<figure class="g-fig">' + sceneHtml(b.svg) +
      (b.cap ? '<figcaption dir="' + dirOf(T(b.cap)) + '">' + H(b.cap) + '</figcaption>' : '') + '</figure>';
  }
  if (b.h) return '<h2 class="g-h" dir="' + dirOf(T(b.h)) + '">' + H(b.h) + '</h2>';
  if (b.p) return '<p class="g-p" dir="' + dirOf(T(b.p)) + '">' + H(b.p) + '</p>';
  if (b.tip) return '<div class="g-tip"><span class="g-tip-i" aria-hidden="true">!</span><p dir="' + dirOf(T(b.tip)) + '">' + H(b.tip) + '</p></div>';
  if (Array.isArray(b.words)) {
    return '<div class="g-words">' + b.words.map(function (w) {
      return '<div class="g-row"><span class="g-mean" dir="' + dirOf(T(w[1])) + '">' + H(w[1]) + '</span>' + sayTap(w[0], 'g-word') + '</div>';
    }).join('') + '</div>';
  }
  if (Array.isArray(b.ex)) {
    return '<ul class="g-ex">' + b.ex.map(function (e) {
      var main = Array.isArray(e) ? e[0] : e;
      var tr = Array.isArray(e) ? e[1] : '';
      return '<li>' + sayTap(main, 'g-ex-main') + (tr ? '<span class="g-ex-tr" dir="' + dirOf(T(tr)) + '">' + H(tr) + '</span>' : '') + '</li>';
    }).join('') + '</ul>';
  }
  return '';
}
function scrGuide() {
  var c = COURSE_BY_ID[state.courseId];
  var u = findUnit(c, state.guideUnit);
  var ui = c.units.indexOf(u);
  var unitLabel = u.label ? T(u.label) : 'الوحدة ' + unitOrdinal(ui);
  return '<header class="topbar"><button type="button" class="icon-btn" data-act="guide-back" data-k="back" aria-label="رجوع">' + ico('back', 28) + '</button>' +
    '<h1 class="h1" style="flex:1">دليل الوحدة</h1></header>' +
    '<main class="screen guide-screen">' +
    '<div class="unit-card guide-hero"><div><div class="k">' + esc(unitLabel) + '، الصف ' + GRADE_NAMES[c.grade] + '</div>' +
    '<h2 class="t">' + H(u.title) + '</h2></div><span class="guide-bird" aria-hidden="true">' + hoopoe(64, 'happy', true) + '</span></div>' +
    '<div class="guide-body">' + (u.guide || []).map(guideBlockHtml).join('') + '</div>' +
    '<div class="guide-foot"><button type="button" class="btn" data-act="guide-back" data-k="guide-done">فَهِمْتُ، إِلَى الدُّرُوسِ</button></div>' +
    '</main>';
}

/* ---------- تغطية الكتاب (لوليّ الأمر) ---------- */
function unitLabelOf(c, u) { return u.label ? T(u.label) : 'الوحدة ' + unitOrdinal(c.units.indexOf(u)); }
/* تغطية الكتاب لمادة كاملة: مجموع جرد وحداتها (null إن لم يكن لها جرد) */
function courseCoverage(c) {
  var t = { total: 0, practised: 0, presented: 0, excluded: 0, missing: 0, units: [] };
  c.units.forEach(function (u) {
    var cv = unitCoverage(u);
    if (!cv) return;
    ['total', 'practised', 'presented', 'excluded', 'missing'].forEach(function (k) { t[k] += cv[k]; });
    t.units.push({ unit: u, cv: cv });
  });
  if (!t.units.length) return null;
  t.pct = Math.round(100 * (t.practised + t.presented) / t.total);
  return t;
}
function covBar(cv) {
  var w = function (n) { return (100 * n / cv.total).toFixed(2) + '%'; };
  return '<div class="cov-bar" aria-hidden="true"><span class="ok" style="width:' + w(cv.practised) + '"></span><span class="info" style="width:' + w(cv.presented) +
    '"></span><span class="off" style="width:' + w(cv.excluded) + '"></span>' + (cv.missing ? '<span class="bad" style="width:' + w(cv.missing) + '"></span>' : '') + '</div>';
}
/* شرائح الملخّص؛ في شاشة الوحدة (flt معرَّف) تصير أزرارًا تعرض بنود حالة واحدة، والضغط ثانيةً يعيد الكل */
function covChips(cv, flt) {
  var chip = function (st, cls, n, label) {
    if (!n && st !== 'practised') return '';
    if (flt === undefined) return '<span class="cov-chip ' + cls + '">' + num(n) + ' ' + label + '</span>';
    return '<button type="button" class="cov-chip ' + cls + '" aria-pressed="' + (flt === st ? 'true' : 'false') + '" data-act="cov-filter" data-f="' + st +
      '" data-k="covf-' + st + '">' + num(n) + ' ' + label + '</button>';
  };
  return '<div class="cov-sum">' + chip('practised', 'ok', cv.practised, 'مُتَدَرَّبٌ عَلَيْهِ') + chip('presented', 'info', cv.presented, 'مِثَالٌ') +
    chip('excluded', 'off', cv.excluded, 'مُسْتَبْعَدٌ') + chip('missing', 'bad', cv.missing, 'غَيْرُ مُغَطًّى') + '</div>' +
    (flt === undefined ? '' : '<p class="cov-hint">' + (flt ? 'تظهر بنود هذه الحالة فقط. اضغط الشريحة نفسها لعرض الكل.' : 'اضغط شريحة لعرض بنودها فقط، مثل «مستبعد» لترى ما تُرك ولماذا.') + '</p>');
}
/* شاشة تغطية المادة: ملخّصها ثم سطر لكل وحدة، والضغط على الوحدة يفتح بنودها */
function scrCourseCoverage(c) {
  var t = courseCoverage(c);
  var rows = t.units.map(function (x) {
    var cv = x.cv;
    return '<button type="button" class="cov-unit" data-act="coverage-unit" data-id="' + esc(c.id) + '" data-unit="' + esc(x.unit.id) + '" data-k="covu-' + esc(x.unit.id) + '">' +
      '<span class="cu-top"><span class="rl">' + esc(unitLabelOf(c, x.unit)) + '</span><span class="cu-n">' + num(cv.practised + cv.presented) + ' من ' + num(cv.total) +
      (cv.missing ? ' · <b class="danger">' + num(cv.missing) + ' غير مغطّى</b>' : '') + '</span></span>' +
      '<span class="rs" dir="auto">' + H(x.unit.title) + '</span>' + covBar(cv) + '</button>';
  }).join('');
  return backBar('تَغْطِيَةُ الْكِتَابِ', 'coverage-back') +
    '<main class="screen"><div class="cov-head"><div class="rl">' + H(c.title) + '، الصف ' + GRADE_NAMES[c.grade] + '</div>' +
    '<div class="sub" style="font-size:15px">' + num(t.pct) + '٪ من بنود الكتاب (' + num(t.total) + ' بندًا) في اللعبة: تمرين عليها أو مثال. والمستبعد له سبب مكتوب.</div>' +
    covBar(t) + covChips(t) + '</div>' +
    '<div class="cov-units">' + rows + '</div></main>';
}
var COV_STATUS = {
  practised: ['ok', 'check', 'مُتَدَرَّبٌ عَلَيْهِ'],
  presented: ['info', 'book', 'مَعْرُوضٌ مِثَالًا'],
  excluded: ['off', 'x', 'مُسْتَبْعَدٌ'],
  missing: ['bad', 'x', 'غَيْرُ مُغَطًّى']
};
function scrCoverage() {
  var c = COURSE_BY_ID[state.coverage.course];
  if (!state.coverage.unit) return scrCourseCoverage(c);
  var u = findUnit(c, state.coverage.unit);
  var cv = unitCoverage(u);
  var page = null;
  var flt = state.coverage.filter || '';
  var list = cv.items.filter(function (it) { return !flt || it.status === flt; }).map(function (it) {
    var pg = (/^p(\d+)/.exec(it.id) || [])[1];
    var head = pg !== page ? '<h3 class="cov-page">صَفْحَةُ ' + num(+pg) + '</h3>' : '';
    page = pg;
    var sd = COV_STATUS[it.status];
    var note = it.status === 'practised'
      ? 'فِي ' + countWord(it.note, { one: 'سُؤَالٍ وَاحِدٍ', two: 'سُؤَالَيْنِ', few: 'أَسْئِلَةٍ', many: 'سُؤَالًا', hundred: 'سُؤَالٍ' })
      : it.note;
    return head + '<div class="cov-item ' + sd[0] + '"><span class="cov-i" aria-hidden="true">' + ico(sd[1], 16, 3) + '</span>' +
      '<div class="cov-main"><div class="cov-text" dir="' + dirOf(T(it.text)) + '">' + H(it.text) + '</div>' +
      '<div class="cov-note"><span class="sr-only">' + sd[2] + '، </span>' + esc(sd[2]) + (note ? ' · ' + H(String(note)) : '') + '</div></div>' +
      '<span class="cov-id" dir="ltr">' + esc(it.id) + '</span></div>';
  }).join('');
  return backBar('تَغْطِيَةُ الْكِتَابِ', 'coverage-back') +
    '<main class="screen"><div class="cov-head"><div class="rl">' + H(c.title) + '، ' + esc(unitLabelOf(c, u)) + ': ' + H(u.title) + '</div>' +
    covBar(cv) + covChips(cv, flt) + '</div>' +
    '<div class="cov-list">' + list + '</div></main>';
}

/* ---------- النوافذ المنبثقة ---------- */
function modalHtml() {
  var m = state.modal;
  var inner = '';
  if (m.type === 'recap') {
    var rs = state.session;
    var rref = rs && rs.queue[rs.pos];
    var rt = rref && rref.recap;
    if (!rt) return '';
    inner = '<span class="step-kicker">' + (RECAP_KICKER[rt.kind] || RECAP_KICKER.rule) + '</span><h2 class="h1" id="dlg-t" style="margin-top:8px">' + HK(rt.title) + '</h2>' +
      (rref.ex.bridge ? '<div class="bridge-box" dir="' + dirOf(T(rref.ex.bridge)) + '">' + HK(rref.ex.bridge) + '</div>' : '') +
      '<div class="recap-body">' + tellBody(rt) + '</div>' +
      '<div class="acts"><button type="button" class="btn" data-act="close-modal" data-k="m-close">' + esc(T('[[عُدْ|عُودِي]] إِلَى السُّؤَالِ')) + '</button></div>';
  } else if (m.type === 'exit') {
    inner = '<div class="center-col" style="gap:6px">' + hoopoe(96, 'sad') +
      '<h2 class="h1" id="dlg-t">' + esc(T('هل [[تريد|تريدين]] الخروج؟')) + '</h2>' +
      '<p class="sub">سيضيع التقدّم في هذا الدرس.</p></div>' +
      '<div class="acts"><button type="button" class="btn" data-act="close-modal" data-k="m-stay">' + esc(T('[[أكمل|أكملي]] الدرس')) + '</button>' +
      '<button type="button" class="btn ghost" data-act="exit-lesson" data-k="m-exit">خروج</button></div>';
  } else if (m.type === 'delete') {
    var p = profileById(m.id);
    if (!p) return '';
    inner = '<h2 class="h1" id="dlg-t">حذف ملف ' + esc(p.name) + '؟</h2>' +
      '<p class="sub" style="margin-top:8px">سيُحذف كل تقدّمه ونجومه وملصقاته من هذا الجهاز.</p>' +
      '<div class="acts"><button type="button" class="btn bad" data-act="confirm-delete" data-id="' + esc(p.id) + '" data-k="m-del">حذف</button>' +
      '<button type="button" class="btn ghost" data-act="close-modal" data-k="m-cancel">إلغاء</button></div>';
  } else if (m.type === 'import') {
    inner = '<h2 class="h1" id="dlg-t">استيراد ' + countWord(m.profiles.length, { one: 'ملف واحد', two: 'ملفين', few: 'ملفات', many: 'ملفًا', hundred: 'ملف' }) + '؟</h2>' +
      '<p class="sub" style="margin-top:8px">سيحلّ محلّ كل الملفات الموجودة على هذا الجهاز.</p>' +
      '<div class="acts"><button type="button" class="btn" data-act="confirm-import" data-k="m-imp">استيراد</button>' +
      '<button type="button" class="btn ghost" data-act="close-modal" data-k="m-cancel">إلغاء</button></div>';
  }
  return '<div class="overlay" data-act="overlay"><div class="dialog" role="dialog" aria-modal="true" aria-labelledby="dlg-t">' + inner + '</div></div>';
}
