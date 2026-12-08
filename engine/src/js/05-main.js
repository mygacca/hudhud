/* ============================================================
   الرسم والأحداث والتشغيل
   ============================================================ */

var appEl = null;
var lastView = null;

function screenSubject() {
  if (state.screen === 'lesson' && state.session) {
    var r = state.session.queue[state.session.pos];
    return r ? r.course.subject : '';
  }
  if (state.screen === 'done' && state.lastDone && state.lastDone.course) return state.lastDone.course.subject;
  if ((state.screen === 'path' || state.screen === 'guide') && COURSE_BY_ID[state.courseId]) return COURSE_BY_ID[state.courseId].subject;
  return '';
}
function guardScreen() {
  var needsProfile = ['subjects', 'path', 'guide', 'lesson', 'done', 'practice', 'stickers', 'me'];
  if (needsProfile.indexOf(state.screen) !== -1 && !activeProfile()) {
    state.screen = store.profiles.length ? 'profiles' : 'welcome';
  }
  if (state.screen === 'lesson' && !state.session) state.screen = 'path';
  if (state.screen === 'guide' && !(COURSE_BY_ID[state.courseId] && findUnit(COURSE_BY_ID[state.courseId], state.guideUnit))) state.screen = 'path';
  if (state.screen === 'path' && !COURSE_BY_ID[state.courseId]) state.screen = 'subjects';
  if (state.screen === 'done' && !state.lastDone) state.screen = 'subjects';
  if (state.screen === 'login' && !(state.login && cloudOn())) state.screen = store.profiles.length ? 'profiles' : 'welcome';
  if (state.screen === 'form' && !state.form) state.screen = store.profiles.length ? 'profiles' : 'welcome';
  if (state.screen === 'gate' && !state.gate) state.screen = 'profiles';
  if (state.screen === 'parent' && !state.parent) state.screen = 'profiles';
  if (state.screen === 'coverage' && !(state.coverage && COURSE_BY_ID[state.coverage.course] &&
    (state.coverage.unit ? findUnit(COURSE_BY_ID[state.coverage.course], state.coverage.unit) : courseCoverage(COURSE_BY_ID[state.coverage.course]))))
    state.screen = state.parent ? 'parent' : 'profiles';
  if (state.screen === 'profiles' && !store.profiles.length) state.screen = 'welcome';
}
function screenHtml() {
  switch (state.screen) {
    case 'loading': return scrLoading();
    case 'login': return scrLogin();
    case 'welcome': return scrWelcome();
    case 'profiles': return scrProfiles();
    case 'form': return scrForm();
    case 'subjects': return scrSubjects();
    case 'path': return scrPath();
    case 'guide': return scrGuide();
    case 'lesson': return scrLesson();
    case 'done': return scrDone();
    case 'practice': return scrPractice();
    case 'stickers': return scrStickers();
    case 'me': return scrMe();
    case 'gate': return scrGate();
    case 'parent': return scrParent();
    case 'coverage': return scrCoverage();
  }
  return '';
}
function viewKey() {
  var s = state.session;
  return state.screen + (state.screen === 'lesson' && s ? ':' + s.pos : '') + (state.screen === 'guide' ? ':' + state.guideUnit : '');
}
function findKey(k) {
  var list = appEl.querySelectorAll('[data-k]');
  for (var i = 0; i < list.length; i++) if (list[i].getAttribute('data-k') === k) return list[i];
  return null;
}
function scrollToCurrent() {
  var sc = appEl.querySelector('.screen');
  var node = appEl.querySelector('.node.current');
  if (!sc || !node || !node.getBoundingClientRect) return;
  var r = node.getBoundingClientRect();
  var rs = sc.getBoundingClientRect();
  sc.scrollTop += (r.top - rs.top) - rs.height * 0.42;
}
var lastModal = null;
function voicesSig() { return (Speech.can('ar') ? 'a' : '-') + (Speech.can('en') ? 'e' : '-'); }
function render() {
  guardScreen();
  var active = document.activeElement;
  var focusKey = active && active.getAttribute ? active.getAttribute('data-k') : null;
  var scroller = appEl.querySelector('.screen, .lesson-body');
  var scrollTop = scroller ? scroller.scrollTop : 0;
  /* تمرير النافذة المنبثقة يُحفظ أيضًا: إعادة الرسم وهي مفتوحة (تغيّر الأصوات مثلًا) كانت تعيدها إلى أعلاها */
  var oldDlg = appEl.querySelector('.dialog');
  var dlgTop = oldDlg ? oldDlg.scrollTop : 0;
  var modalKey = state.modal ? state.modal.type + ':' + (state.modal.id || '') : null;
  var sameModal = !!modalKey && modalKey === lastModal;
  var key = viewKey();
  var same = key === lastView;
  appEl.setAttribute('data-subject', screenSubject());
  appEl.innerHTML = screenHtml() + (state.modal ? modalHtml() : '');
  if (state.session && state.session.anim) state.session.anim = null;
  var ns = appEl.querySelector('.screen, .lesson-body');
  if (ns && same) ns.scrollTop = scrollTop;
  if (!same && state.screen === 'path') {
    if (state.pathScroll != null && ns) ns.scrollTop = state.pathScroll;
    else scrollToCurrent();
    state.pathScroll = null;
  }
  var want = state.focusNext || focusKey;
  state.focusNext = null;
  var el = null;
  if (state.modal && !sameModal) el = appEl.querySelector('.dialog button');
  else if (want) el = findKey(want);
  if (el && !el.disabled && el.focus) {
    try { el.focus({ preventScroll: true }); } catch (e) { el.focus(); }
  }
  var nd = appEl.querySelector('.dialog');
  if (nd) nd.scrollTop = sameModal ? dlgTop : 0;
  lastView = key;
  lastModal = modalKey;
}

/* ---------- الإجراءات ---------- */
function navTo(to) {
  var p = activeProfile();
  if (to === 'path') {
    var cid = state.courseId || (p && p.lastCourse);
    var c = COURSE_BY_ID[cid];
    if (c && p && coursesFor(p).indexOf(c) !== -1) {
      state.courseId = cid;
      state.screen = 'path';
    } else {
      state.screen = 'subjects';
    }
  } else {
    state.screen = to;
  }
}
function openNode(kind, id) {
  var p = activeProfile();
  var c = COURSE_BY_ID[state.courseId];
  if (!p || !c) return;
  var nd = null;
  pathModel(p, c).forEach(function (m) {
    m.nodes.forEach(function (n) { if (n.kind === kind && n.id === id) nd = n; });
  });
  if (!nd) return;
  if (nd.st === 'locked') {
    Sound.play('tap');
    toast(T(kind === 'lesson' ? '[[أَكْمِلِ|أَكْمِلِي]] الدرس السابق أولًا.'
      : kind === 'review' ? '[[أَنْهِ|أَنْهِي]] دروس الوحدة أولًا.' : '[[أَنْهِ|أَنْهِي]] كل الدروس أولًا.'));
    return;
  }
  if (kind === 'lesson') startSession('lesson', c, nd.obj);
  else if (kind === 'review') startSession('review', c, nd.obj);
  else startSession('final', c, null);
}
function saveForm() {
  var f = state.form;
  if (!formValid(f)) return;
  var name = String(f.name).trim().slice(0, 24);
  if (f.id) {
    var p = profileById(f.id);
    if (p) {
      p.name = name;
      p.gender = f.gender;
      p.grade = f.grade;
      p.more = (f.more || []).slice();
      p.off = (f.off || []).slice();
      p.avatar = f.avatar;
      normalizeProfile(p);
    }
  } else {
    var np = normalizeProfile({ id: newId(), name: name, gender: f.gender, grade: f.grade, more: (f.more || []).slice(), off: (f.off || []).slice(), avatar: f.avatar, createdAt: dayKey() });
    if (f.acct) { np.acct = f.acct; store.activeId = np.id; }
    store.profiles.push(np);
    if (state.formBack !== 'parent' || !activeProfile()) {
      store.activeId = np.id;
      state.courseId = null;
    }
  }
  var back = state.formBack;
  state.form = null;
  state.screen = f.id || back === 'parent' ? (back || 'parent') : 'subjects';
  saveStore();
  siteRefresh();
}
/* نسخة الموقع: بعد تغيّر صفوف الأطفال تُنزَّل موادها الناقصة ثم يُعاد الرسم. في نسخة الملف: رسم فقط */
function siteRefresh() {
  if (!SITE) { render(); return; }
  if (!siteNeeded().length) { render(); return; }
  var back = state.screen;
  state.loadErr = false;
  state.screen = 'loading';
  render();
  siteEnsure(function (err, changed) {
    SITE_ERR = err ? 'net' : '';
    if (changed) loadPacks();
    if (state.screen === 'loading') state.screen = back === 'loading' ? 'subjects' : back;
    render();
  });
}
/* أول تشغيل للموقع: الفهرس ثم مواد الأطفال. بلا إنترنت ولا نسخة محفوظة تظهر شاشة «إعادة المحاولة» */
function siteBoot(done) {
  state.screen = 'loading';
  state.loadErr = false;
  render();
  siteLoadCatalog(function (err) {
    if (err) { state.loadErr = true; render(); return; }
    siteEnsure(function (err2) {
      SITE_ERR = err2 ? 'net' : '';
      done();
    });
  });
}
function registerSW() {
  try {
    if (!SITE || !('serviceWorker' in navigator)) return;
    if (!/^https:$/.test(location.protocol) && !/^(localhost|127\.0\.0\.1)$/.test(location.hostname)) return;
    navigator.serviceWorker.register('sw.js').catch(function () { /* اللعبة تعمل بدونه */ });
  } catch (e) { /* لا شيء */ }
}
function submitGate() {
  var g = state.gate;
  if (!g) return;
  var el = document.getElementById('gate-in');
  var v = el ? el.value : g.val;
  if (Number(latDigits(String(v).trim())) === g.a * g.b && String(v).trim() !== '') {
    state.parentBack = g.back;
    state.gate = null;
    state.parent = { tab: 'kids', code: '', importText: '', msg: '', pkgText: '', pkgName: '', plans: null, pkgErr: '', pkgMsg: '', saveMsg: '', confirmRemove: '', openCourse: '', listMsg: '' };
    state.screen = 'parent';
  } else {
    var back = g.back;
    state.gate = newGate(back);
    state.gate.wrong = true;
    state.focusNext = 'gate-in';
  }
  render();
}
function deleteProfile(id) {
  store.profiles = store.profiles.filter(function (p) { return p.id !== id; });
  if (store.activeId === id) store.activeId = store.profiles.length ? store.profiles[0].id : null;
  state.modal = null;
  saveStore();
}
function copyCode() {
  var code = state.parent && state.parent.code;
  if (!code) return;
  var ok = function () { toast('نُسخ الرمز.'); };
  var fallback = function () {
    var ta = document.getElementById('code-out');
    if (ta) {
      ta.focus();
      ta.select();
      try {
        if (document.execCommand && document.execCommand('copy')) { ok(); return; }
      } catch (e) { /* لا شيء */ }
    }
    toast('حدِّد الرمز وانسخه يدويًا.');
  };
  try {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(code).then(ok, fallback);
      return;
    }
  } catch (e) { /* لا شيء */ }
  fallback();
}
function startImport() {
  var ta = document.getElementById('code-in');
  var txt = ta ? ta.value : state.parent.importText;
  state.parent.importText = txt;
  var profiles = readCode(txt);
  if (!profiles || !profiles.length) {
    state.parent.msg = 'الرمز غير صالح. تأكّد من نسخه كاملًا.';
    return;
  }
  state.parent.msg = '';
  state.modal = { type: 'import', profiles: profiles };
}
function confirmImport() {
  var m = state.modal;
  store.profiles = m.profiles;
  store.activeId = m.profiles[0].id;
  state.courseId = null;
  saveStore();
  state.modal = null;
  state.parent.msg = 'تم الاستيراد بنجاح.';
  state.parent.importText = '';
  state.parent.code = '';
  if (SITE && siteNeeded().length) { siteRefresh(); return true; }
  return false;
}

function handle(act, t) {
  var p = activeProfile();
  var id = t.getAttribute('data-id');
  switch (act) {
    case 'add-profile':
      state.formBack = state.screen;
      state.form = newForm(null);
      state.screen = 'form';
      break;
    case 'edit-profile':
      state.formBack = 'parent';
      state.form = newForm(profileById(id));
      state.screen = 'form';
      break;
    case 'form-set': {
      var fld = t.getAttribute('data-f');
      var val = t.getAttribute('data-v');
      var nameEl = document.getElementById('f-name');
      if (nameEl) state.form.name = nameEl.value;
      state.form[fld] = fld === 'grade' ? +val : val;
      if (fld === 'grade') state.form.more = (state.form.more || []).filter(function (g) { return g !== +val; });
      Sound.play('pick');
      break;
    }
    case 'form-more': {
      var nm = document.getElementById('f-name');
      if (nm) state.form.name = nm.value;
      var gv = +t.getAttribute('data-v');
      var mo = state.form.more || [];
      state.form.more = mo.indexOf(gv) === -1 ? mo.concat([gv]).sort(function (a, b) { return a - b; }) : mo.filter(function (g) { return g !== gv; });
      Sound.play('pick');
      break;
    }
    case 'form-course': {
      var nm2 = document.getElementById('f-name');
      if (nm2) state.form.name = nm2.value;
      var cv = t.getAttribute('data-v');
      var of = state.form.off || [];
      state.form.off = of.indexOf(cv) === -1 ? of.concat([cv]) : of.filter(function (x) { return x !== cv; });
      Sound.play('pick');
      break;
    }
    case 'login-open':
      if (!cloudOn()) return;
      state.loginBack = state.screen;
      state.login = newLogin(t.getAttribute('data-mode'));
      state.screen = 'login';
      state.focusNext = 'l-email';
      break;
    case 'login-cancel':
      state.login = null;
      state.screen = state.loginBack && state.loginBack !== 'login' ? state.loginBack : (store.profiles.length ? 'profiles' : 'welcome');
      break;
    case 'login-mode':
      if (state.login && !state.login.busy) {
        var le = document.getElementById('l-email');
        if (le) state.login.email = le.value;
        state.login.mode = state.login.mode === 'up' ? 'in' : 'up';
        state.login.err = '';
        state.login.pw = '';
      }
      break;
    case 'login-submit': loginSubmit(); return;
    case 'logout': logout(id); return;
    case 'my-grades':
      if (!p) return;
      state.formBack = state.screen;
      state.form = newForm(p);
      state.screen = 'form';
      break;
    case 'site-retry':
      if (!CATALOG.length) { siteBoot(start2); return; }
      siteRefresh();
      return;
    case 'save-profile': saveForm(); return;
    case 'cancel-form':
      state.screen = state.formBack || (store.profiles.length ? 'profiles' : 'welcome');
      if (state.screen === 'form') state.screen = 'profiles';
      state.form = null;
      break;
    case 'pick-profile':
      store.activeId = id;
      state.courseId = null;
      saveStore();
      state.screen = 'subjects';
      Sound.play('tap');
      break;
    case 'switch-profile':
      Speech.stop();
      state.screen = 'profiles';
      break;
    case 'open-course':
      state.courseId = id;
      if (p) { p.lastCourse = id; saveStore(); }
      state.screen = 'path';
      Sound.play('tap');
      break;
    case 'soon':
      toast('ستُضاف هذه المادة قريبًا.');
      return;
    case 'to-subjects':
      state.screen = 'subjects';
      break;
    case 'nav':
      Speech.stop();
      navTo(t.getAttribute('data-to'));
      break;
    case 'node':
      openNode(t.getAttribute('data-kind'), id);
      return;
    case 'guide': {
      var sc = appEl.querySelector('.screen');
      state.pathScroll = sc ? sc.scrollTop : null;
      state.guideUnit = id;
      state.screen = 'guide';
      Speech.stop();
      break;
    }
    case 'guide-back':
      Speech.stop();
      state.screen = 'path';
      break;
    case 'say-text':
      Speech.say([{ text: t.getAttribute('data-text'), lang: t.getAttribute('data-lang') === 'en' ? 'en' : 'ar' }]);
      return;
    case 'close-modal':
      state.modal = null;
      break;
    case 'speak': speakCurrent(); return;
    case 'say': saySay(1); return;
    case 'say-slow': saySay(0.55); return;
    case 'pick': { var tx = tapText('pick', +t.getAttribute('data-i')); pickOption(+t.getAttribute('data-i')); sayTapped(tx); return; }
    case 'tile-add': { var tx = tapText('tile-add', +t.getAttribute('data-i')); tileAdd(+t.getAttribute('data-i')); sayTapped(tx); return; }
    case 'tile-remove': tileRemove(+t.getAttribute('data-pos')); return;
    case 'key': keyPress(t.getAttribute('data-d')); return;
    case 'key-del': keyDel(); return;
    case 'm-left': { var tx = tapText('m-left', +t.getAttribute('data-i')); matchPick('L', +t.getAttribute('data-i')); sayTapped(tx); return; }
    case 'm-right': { var tx = tapText('m-right', +t.getAttribute('data-i')); matchPick('R', +t.getAttribute('data-i')); sayTapped(tx); return; }
    case 'check': checkAnswer(); return;
    case 'step-next': stepNext(); return;
    case 'wb-add': { var tx = tapText('wb-add', +t.getAttribute('data-i')); wbAdd(+t.getAttribute('data-i')); sayTapped(tx); return; }
    case 'wb-remove': wbRemove(+t.getAttribute('data-pos')); return;
    case 'seq-add': { var tx = tapText('seq-add', +t.getAttribute('data-i')); seqAdd(+t.getAttribute('data-i')); sayTapped(tx); return; }
    case 'seq-remove': seqRemove(+t.getAttribute('data-pos')); return;
    case 'sort-item': { var tx = tapText('sort-item', +t.getAttribute('data-i')); sortItem(+t.getAttribute('data-i')); sayTapped(tx); return; }
    case 'sort-bin': sortBin(+t.getAttribute('data-b')); return;
    case 'retry-ex': retryExercise(); return;
    case 'recap':
      Speech.stop();
      state.modal = { type: 'recap' };
      break;
    case 'next': nextStep(); return;
    case 'ask-exit':
      state.modal = { type: 'exit' };
      break;
    case 'exit-lesson':
      exitSession();
      break;
    case 'retry': restartSession(); return;
    case 'done-continue': {
      var wasPractice = state.lastDone && state.lastDone.kind === 'practice';
      state.lastDone = null;
      state.screen = wasPractice ? 'practice' : (COURSE_BY_ID[state.courseId] ? 'path' : 'subjects');
      break;
    }
    case 'practice-start':
      startSession('practice', null, null);
      return;
    case 'toggle-autoread':
      p.autoRead = !p.autoRead;
      saveStore();
      if (p.autoRead) Speech.say(Speech.splitRuns('سأقرأ الأسئلة بصوت عالٍ.'));
      break;
    case 'toggle-sound':
      store.sound = !store.sound;
      saveStore();
      Sound.play('tap');
      break;
    case 'parent':
      Speech.stop();
      state.gate = newGate(state.screen);
      state.screen = 'gate';
      state.focusNext = 'gate-in';
      break;
    case 'gate-submit': submitGate(); return;
    case 'gate-cancel':
      state.screen = state.gate ? state.gate.back : 'profiles';
      state.gate = null;
      break;
    case 'parent-back':
      state.screen = state.parentBack && state.parentBack !== 'gate' ? state.parentBack : 'profiles';
      state.parent = null;
      break;
    case 'parent-tab':
      state.parent.tab = t.getAttribute('data-tab');
      state.focusNext = 'tab-' + state.parent.tab;
      break;
    case 'coverage':
      state.coverage = { course: id, unit: t.getAttribute('data-unit') || null };
      state.screen = 'coverage';
      break;
    case 'cov-filter': {
      var fv = t.getAttribute('data-f');
      state.coverage.filter = state.coverage.filter === fv ? '' : fv;
      state.focusNext = 'covf-' + fv;
      break;
    }
    case 'coverage-unit':
      state.coverage = { course: id, unit: t.getAttribute('data-unit'), fromCourse: true };
      state.screen = 'coverage';
      break;
    case 'coverage-back':
      if (state.coverage && state.coverage.fromCourse) {
        state.focusNext = 'covu-' + state.coverage.unit;
        state.coverage = { course: state.coverage.course, unit: null };
      } else state.screen = 'parent';
      break;
    case 'toggle-unlock': {
      var pp = profileById(id);
      if (pp) { pp.unlockAll = !pp.unlockAll; saveStore(); }
      break;
    }
    case 'toggle-support': {
      var ps = profileById(id);
      if (ps) { ps.support = !ps.support; saveStore(); }
      break;
    }
    case 'ask-delete':
      state.modal = { type: 'delete', id: id };
      break;
    case 'confirm-delete':
      deleteProfile(id);
      break;
    case 'export':
      state.parent.code = makeCode();
      state.parent.msg = '';
      state.focusNext = 'copy';
      break;
    case 'copy-code': copyCode(); return;
    case 'pkg-check': checkPackageText(); return;
    case 'pkg-clear':
      state.parent.pkgText = ''; state.parent.pkgName = ''; state.parent.plans = null; state.parent.pkgErr = ''; state.parent.pkgMsg = '';
      break;
    case 'pkg-add': addPackages(); return;
    case 'course-open':
      state.parent.openCourse = state.parent.openCourse === id ? '' : id;
      state.parent.confirmRemove = '';
      state.parent.listMsg = '';
      break;
    case 'course-file': {
      var cp = coursePackage(id);
      /* الرسالة تظهر في قسم المناهج نفسه (كانت تُكتب في قسم النسخ والنقل فلا تُرى) */
      if (cp) state.parent.listMsg = downloadText(id + '.hudhud.json', JSON.stringify(cp)) ? 'نُزّل ملف المادة.' : 'تعذّر التنزيل في هذا المتصفح.';
      break;
    }
    case 'course-remove': state.parent.confirmRemove = id; state.parent.listMsg = ''; break;
    case 'course-remove-no': state.parent.confirmRemove = ''; break;
    case 'course-remove-yes':
      removeCourse(id, function (err) {
        state.parent.confirmRemove = '';
        if (!err) state.parent.openCourse = '';
        state.parent.listMsg = err ? 'تعذّر الحذف: ' + (err.message || err) : 'حُذفت المادة من هذا الجهاز.';
        render();
      });
      return;
    case 'lib-export':
      state.parent.saveMsg = downloadText('hudhud-curricula-' + todayStamp() + '.json', JSON.stringify(libraryFile()))
        ? 'نُزّلت نسخة المناهج.' : 'تعذّر التنزيل في هذا المتصفح.';
      break;
    case 'lib-standalone':
      state.parent.saveMsg = downloadText('hudhud-' + todayStamp() + '.html', standaloneHtml(), 'text/html')
        ? 'نُزّلت اللعبة كاملة في ملف واحد.' : 'تعذّر التنزيل في هذا المتصفح.';
      break;
    case 'import': startImport(); break;
    case 'confirm-import': if (confirmImport()) return; break;
  }
  render();
}

/* ---------- الأحداث ---------- */
function onClick(e) {
  var t = e.target && e.target.closest ? e.target.closest('[data-act]') : null;
  if (!t || !appEl.contains(t) || t.disabled) return;
  var act = t.getAttribute('data-act');
  if (act === 'overlay') {
    if (e.target === t) { state.modal = null; render(); }
    return;
  }
  handle(act, t);
}
function onInput(e) {
  var t = e.target;
  if (t.id === 'f-name' && state.form) {
    state.form.name = t.value;
    var b = appEl.querySelector('[data-act="save-profile"]');
    if (b) b.disabled = !formValid(state.form);
  } else if ((t.id === 'l-email' || t.id === 'l-pw') && state.login) {
    state.login[t.id === 'l-email' ? 'email' : 'pw'] = t.value;
  } else if (t.id === 'gate-in' && state.gate) {
    state.gate.val = t.value;
  } else if (t.id === 'code-in' && state.parent) {
    state.parent.importText = t.value;
  } else if (t.id === 'pkg-in' && state.parent) {
    state.parent.pkgText = t.value;
  }
}
function onChange(e) {
  var t = e.target;
  if (t.id !== 'pkg-file' || !state.parent || !t.files || !t.files[0]) return;
  var f = t.files[0];
  var rd = new FileReader();
  rd.onload = function () {
    state.parent.pkgText = String(rd.result || '');
    state.parent.pkgName = f.name;
    checkPackageText();
  };
  rd.onerror = function () { state.parent.pkgErr = 'تعذّرت قراءة الملف.'; render(); };
  rd.readAsText(f);
}
function checkPackageText() {
  var pv = state.parent;
  var box = appEl.querySelector('#pkg-in');
  if (box && !pv.pkgName) pv.pkgText = box.value;
  pv.pkgMsg = ''; pv.pkgErr = ''; pv.plans = null;
  if (!pv.pkgText.trim()) { pv.pkgErr = 'اختر ملفًّا أو الصق نصّه أولًا.'; render(); return; }
  var r = readPackages(pv.pkgText);
  if (r.error) { pv.pkgErr = r.error; render(); return; }
  pv.plans = r.pkgs.map(planPackage);
  render();
}
function addPackages() {
  var pv = state.parent;
  var plans = pv.plans || [];
  if (!plans.length || plans.some(function (pl) { return pl.errors.length; })) return;
  applyPlans(plans, function (err) {
    if (err) {
      pv.pkgErr = 'تعذّر الحفظ على هذا الجهاز: ' + (err.name === 'QuotaExceededError' ? 'امتلأت مساحة التخزين.' : (err.message || err));
    } else {
      var added = 0, updated = 0;
      plans.forEach(function (pl) { added += pl.add.length; updated += pl.update.length; });
      pv.pkgMsg = 'تمّت الإضافة: ' + plans.map(function (pl) { return '«' + pl.title + '»'; }).join('، ') +
        (added ? '، وحدات جديدة: ' + num(added) : '') + (updated ? '، محدّثة: ' + num(updated) : '') + '.';
      if (plans.length === 1) pv.openCourse = plans[0].id;
      pv.plans = null; pv.pkgText = ''; pv.pkgName = '';
    }
    render();
  });
}
function onKey(e) {
  var t = e.target || {};
  var tag = t.tagName;
  if (e.key === 'Enter' && t.id === 'f-name') { e.preventDefault(); saveForm(); return; }
  if (e.key === 'Enter' && t.id === 'gate-in') { e.preventDefault(); submitGate(); return; }
  if (e.key === 'Enter' && (t.id === 'l-email' || t.id === 'l-pw')) { e.preventDefault(); loginSubmit(); return; }
  if (tag === 'INPUT' || tag === 'TEXTAREA') return;
  if (state.modal) {
    if (e.key === 'Escape') { state.modal = null; render(); }
    return;
  }
  if (state.screen !== 'lesson' || !state.session) return;
  var s = state.session;
  var ref = s.queue[s.pos];
  if (!ref) return;
  var ex = ref.ex;
  if (e.key === 'Enter') {
    var onOther = tag === 'BUTTON' && ['check', 'next'].indexOf(t.getAttribute('data-act')) === -1;
    if (onOther) return;
    if (s.phase === 'step') { e.preventDefault(); stepNext(); return; }
    if (s.phase === 'retry') { e.preventDefault(); retryExercise(); return; }
    if (s.phase === 'feedback') { e.preventDefault(); nextStep(); }
    else if (s.phase === 'answer' && canCheck(ex, s)) { e.preventDefault(); checkAnswer(); }
    return;
  }
  if (ex.type === 'number_input' && s.phase === 'answer') {
    var d = latDigits(e.key || '');
    if (/^[0-9]$/.test(d)) { e.preventDefault(); keyPress(d); }
    else if (e.key === 'Backspace') { e.preventDefault(); keyDel(); }
  }
}

/* ---------- التشغيل ---------- */
function init() {
  appEl = document.getElementById('app');
  cloudInit();
  loadStore();
  appEl.addEventListener('click', onClick);
  appEl.addEventListener('input', onInput);
  appEl.addEventListener('change', onChange);
  document.addEventListener('keydown', onKey);
  registerSW();
  libLoad(start);
}
function start() {
  if (SITE) { siteBoot(start2); return; }
  start2();
}
function start2() {
  loadPacks();
  if (!store.profiles.length) {
    state.screen = 'welcome';
  } else if (store.profiles.length === 1) {
    store.activeId = store.profiles[0].id;
    state.screen = 'subjects';
  } else {
    state.screen = 'profiles';
  }
  /* أندرويد يطلق voiceschanged مرارًا (حتى بعد كل نطق)؛ لا يُعاد الرسم إلا إن تغيّر توفّر الصوت فعلًا */
  var voiceSig = voicesSig();
  onVoicesChanged = function () {
    var sig = voicesSig();
    if (sig === voiceSig) return;
    voiceSig = sig;
    if (state.screen === 'lesson' || state.screen === 'me') render();
  };
  render();
  /* 3.5: تقدّم الحسابات من السحابة يُدمج بعد أن تظهر اللعبة، فلا ينتظره الطفل */
  if (cloudOn()) cloudPullAll(function (changed) {
    if (!changed || state.screen === 'lesson' || state.screen === 'loading') return;
    siteRefresh();
  });
}

/* واجهة للاختبار الآلي فقط: لا تستخدمها الواجهة نفسها */
window.__hudhud = {
  version: APP_VERSION,
  state: function () { return state; },
  store: function () { return store; },
  courses: function () { return COURSES; },
  site: function () { return { on: SITE, catalog: CATALOG.slice(), loaded: Object.keys(SITE_PACKS), err: SITE_ERR }; },
  packErrors: function () { return PACK_ERRORS.slice(); },
  current: function () {
    var s = state.session;
    if (!s || !s.queue[s.pos]) return null;
    var r = s.queue[s.pos];
    return { ex: r.ex, courseId: r.course.id, lessonId: r.lesson.id, key: r.key, phase: s.phase, sel: s.sel,
      ui: s.ui, hearts: s.hearts, solved: s.solved, total: s.total, result: s.result, kind: s.kind,
      tries: s.tries, tried: s.tried, guided: !!r.guided, recap: !!r.recap, stars: s.stars, scored: s.scored, firstTry: s.firstTry };
  },
  speechRuns: function () {
    var s = state.session;
    return s && s.queue[s.pos] ? speechRuns(s.queue[s.pos].ex, s) : [];
  },
  pathModel: function () {
    var p = activeProfile();
    var c = COURSE_BY_ID[state.courseId];
    return p && c ? pathModel(p, c) : null;
  },
  gate: function () { return state.gate ? { a: state.gate.a, b: state.gate.b } : null; },
  picNames: function () { return Object.keys(PICS); },
  library: function () { return LIB; },
  libraryMode: function () { return libMode; },
  libraryFile: function () { return libraryFile(); },
  standaloneHtml: function () { return standaloneHtml(); }
};

init();
