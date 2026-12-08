/* ============================================================
   الحسابات (3.5): دخول الطفل ببريد وكلمة مرور، وتقدّمه محفوظ في Firebase
   ------------------------------------------------------------
   - بلا مكتبة Firebase: واجهتها على الويب مباشرة (Identity Toolkit للدخول، Firestore REST للحفظ).
   - الإعداد {apiKey, projectId} يضعه build.js --cloud في الصفحة (<script id="hudhud-cloud">).
     بلا إعداد لا يظهر أي شيء من الحسابات، وتعمل اللعبة كما في 3.4.
   - كل حساب ملف طفل على الجهاز فيه acct = {uid, email, rt}: rt رمز التحديث، ولا تُحفظ كلمة المرور أبدًا.
     أكثر من حساب على الجهاز نفسه معًا، والتبديل بينها كالتبديل بين الأطفال.
   - المستند users/<uid> = {data: ملف الطفل بلا acct (JSON)، at: آخر تعديل، email}.
     يُسحب عند التشغيل وعند الدخول، ويُدفع بعد كل حفظ تغيّر فيه ملف الطفل.
   - التقدّم من جهازين يُدمج ولا يُستبدل: الدروس المكتملة والملصقات والأيام اتحاد، والنجوم والإحصاءات الأكبر،
     والإعدادات (الاسم والصفوف والمواد…) من الأحدث.
   ============================================================ */

var CLOUD = null;
var TOKENS = {};          /* uid → {id, exp}: رمز الدخول (ساعة واحدة) في الذاكرة فقط */
var PUSHED = {};          /* uid → آخر نص دُفع، لئلا يُدفع ما لم يتغيّر */
var pushTimer = null;

function cloudInit() {
  var c = null;
  try { c = window.__HUDHUD_CLOUD || null; } catch (e) { c = null; }
  if (!c) {
    var el = document.getElementById('hudhud-cloud');
    if (el) { try { c = JSON.parse(el.textContent); } catch (e) { c = null; } }
  }
  if (!c || !c.apiKey || !c.projectId) { CLOUD = null; return; }
  CLOUD = {
    apiKey: String(c.apiKey), projectId: String(c.projectId),
    authBase: c.authBase || 'https://identitytoolkit.googleapis.com',
    tokenBase: c.tokenBase || 'https://securetoken.googleapis.com',
    dbBase: c.dbBase || 'https://firestore.googleapis.com'
  };
}
function cloudOn() { return !!CLOUD; }

function http(method, url, body, headers, cb) {
  var done = false;
  function end(err, d) { if (!done) { done = true; cb(err, d); } }
  try {
    var x = new XMLHttpRequest();
    x.open(method, url, true);
    x.timeout = 20000;
    Object.keys(headers || {}).forEach(function (k) { x.setRequestHeader(k, headers[k]); });
    x.onload = function () {
      var d = null;
      try { d = x.responseText ? JSON.parse(x.responseText) : null; } catch (e) { d = null; }
      if (x.status >= 200 && x.status < 300) { end(null, d); return; }
      var msg = d && d.error && (d.error.message || d.error.status) || ('HTTP ' + x.status);
      end({ status: x.status, code: String(msg).split(' ')[0] });
    };
    x.onerror = function () { end({ status: 0, code: 'NETWORK' }); };
    x.ontimeout = function () { end({ status: 0, code: 'NETWORK' }); };
    x.send(body == null ? null : body);
  } catch (e) { end({ status: 0, code: 'NETWORK' }); }
}
function cloudErrText(code) {
  var m = {
    EMAIL_EXISTS: 'هذا البريد له حساب من قبل. [[سجّل|سجّلي]] الدخول به.',
    EMAIL_NOT_FOUND: 'البريد أو كلمة المرور غير صحيحة.',
    INVALID_PASSWORD: 'البريد أو كلمة المرور غير صحيحة.',
    INVALID_LOGIN_CREDENTIALS: 'البريد أو كلمة المرور غير صحيحة.',
    INVALID_EMAIL: 'اكتب البريد كاملًا، مثل: name@example.com',
    WEAK_PASSWORD: 'كلمة المرور قصيرة: ستة أحرف أو أرقام على الأقل.',
    MISSING_PASSWORD: 'اكتب كلمة المرور.',
    TOO_MANY_ATTEMPTS_TRY_LATER: 'محاولات كثيرة. [[انتظر|انتظري]] قليلًا ثم [[حاول|حاولي]] مرة أخرى.',
    USER_DISABLED: 'هذا الحساب موقوف.',
    NETWORK: 'لا يوجد اتصال بالإنترنت. [[تحقّق|تحقّقي]] منه ثم [[حاول|حاولي]] مرة أخرى.'
  };
  return T(m[code] || 'تعذّر الدخول الآن. [[حاول|حاولي]] بعد قليل.');
}
function authCall(path, payload, cb) {
  http('POST', CLOUD.authBase + '/v1/accounts:' + path + '?key=' + encodeURIComponent(CLOUD.apiKey),
    JSON.stringify(payload), { 'Content-Type': 'application/json' }, cb);
}
/* دخول أو حساب جديد ← acct = {uid, email, rt} */
function cloudSign(email, password, signup, cb) {
  authCall(signup ? 'signUp' : 'signInWithPassword', { email: email, password: password, returnSecureToken: true }, function (err, d) {
    if (err || !d || !d.localId || !d.refreshToken) { cb(err || { code: 'BAD' }); return; }
    TOKENS[d.localId] = { id: d.idToken, exp: Date.now() + (parseInt(d.expiresIn, 10) || 3600) * 1000 - 60000 };
    cb(null, { uid: d.localId, email: String(d.email || email).toLowerCase(), rt: d.refreshToken });
  });
}
function idToken(acct, cb) {
  var t = TOKENS[acct.uid];
  if (t && t.exp > Date.now()) { cb(null, t.id); return; }
  http('POST', CLOUD.tokenBase + '/v1/token?key=' + encodeURIComponent(CLOUD.apiKey),
    'grant_type=refresh_token&refresh_token=' + encodeURIComponent(acct.rt || ''),
    { 'Content-Type': 'application/x-www-form-urlencoded' }, function (err, d) {
      if (err || !d || !d.id_token) { cb(err || { code: 'BAD' }); return; }
      TOKENS[acct.uid] = { id: d.id_token, exp: Date.now() + (parseInt(d.expires_in, 10) || 3600) * 1000 - 60000 };
      if (d.refresh_token && d.refresh_token !== acct.rt) acct.rt = d.refresh_token;
      cb(null, d.id_token);
    });
}
function docUrl(uid) {
  return CLOUD.dbBase + '/v1/projects/' + encodeURIComponent(CLOUD.projectId) +
    '/databases/(default)/documents/users/' + encodeURIComponent(uid);
}
/* ملف الطفل كما يُحفظ في الحساب: بلا acct وبلا ما يخصّ هذا الجهاز */
function cloudData(p) {
  var o = {};
  Object.keys(p).forEach(function (k) { if (k !== 'acct') o[k] = p[k]; });
  return o;
}
function cloudPull(acct, cb) {
  idToken(acct, function (err, tok) {
    if (err) { cb(err); return; }
    http('GET', docUrl(acct.uid), null, { Authorization: 'Bearer ' + tok }, function (e2, d) {
      if (e2 && e2.status === 404) { cb(null, null); return; }
      if (e2) { cb(e2); return; }
      var raw = d && d.fields && d.fields.data && d.fields.data.stringValue;
      var data = null;
      try { data = raw ? JSON.parse(raw) : null; } catch (e) { data = null; }
      cb(null, data && typeof data === 'object' ? data : null);
    });
  });
}
function cloudPush(p, cb) {
  var acct = p.acct;
  var text = JSON.stringify(cloudData(p));
  idToken(acct, function (err, tok) {
    if (err) { cb(err); return; }
    var body = JSON.stringify({ fields: {
      data: { stringValue: text },
      at: { integerValue: String(p.at || Date.now()) },
      email: { stringValue: acct.email || '' }
    } });
    http('PATCH', docUrl(acct.uid), body, { Authorization: 'Bearer ' + tok, 'Content-Type': 'application/json' }, function (e2) {
      if (!e2) PUSHED[acct.uid] = text;
      cb(e2 || null);
    });
  });
}

/* ---------- الدمج: التقدّم لا يضيع إذا لعب الطفل على جهازين ---------- */
var SETTING_KEYS = ['name', 'gender', 'grade', 'more', 'off', 'avatar', 'autoRead', 'unlockAll', 'support', 'lastCourse'];
function mergeProfile(local, remote) {
  var newer = (+remote.at || 0) > (+local.at || 0);
  if (newer) SETTING_KEYS.forEach(function (k) { if (remote[k] !== undefined) local[k] = remote[k]; });
  local.stars = Math.max(+local.stars || 0, +remote.stars || 0);
  Object.keys(remote.stats || {}).forEach(function (k) { local.stats[k] = Math.max(+local.stats[k] || 0, +remote.stats[k] || 0); });
  var days = {};
  (local.days || []).concat(remote.days || []).forEach(function (d) { days[d] = 1; });
  local.days = Object.keys(days).sort().slice(-400);
  Object.keys(remote.stickers || {}).forEach(function (k) { if (!local.stickers[k]) local.stickers[k] = remote.stickers[k]; });
  Object.keys(remote.courses || {}).forEach(function (cid) {
    var rc = remote.courses[cid] || {};
    var lc = courseProg(local, cid);
    Object.keys(rc.done || {}).forEach(function (k) { if (rc.done[k] && !lc.done[k]) lc.done[k] = rc.done[k]; });
    Object.keys(rc.reviews || {}).forEach(function (k) { if (rc.reviews[k] && !lc.reviews[k]) lc.reviews[k] = rc.reviews[k]; });
    if (rc.final) lc.final = rc.final;
  });
  if (newer && Array.isArray(remote.mistakes)) local.mistakes = remote.mistakes.slice();
  local.at = Math.max(+local.at || 0, +remote.at || 0);
  return normalizeProfile(local);
}

/* بعد كل حفظ (saveStore): كل ملف حساب تغيّر يُعلَّم بوقته ويُدفع بعد لحظة */
function cloudAfterSave() {
  if (!CLOUD || !store) return;
  var any = false;
  store.profiles.forEach(function (p) {
    if (!p.acct || !p.acct.uid) return;
    var text = JSON.stringify(cloudData(p));
    if (PUSHED[p.acct.uid] === text) return;
    any = true;
  });
  if (!any) return;
  clearTimeout(pushTimer);
  pushTimer = setTimeout(cloudPushAll, 1200);
}
function cloudPushAll(cb) {
  if (!CLOUD || !store) { if (cb) cb(null); return; }
  var list = store.profiles.filter(function (p) {
    return p.acct && p.acct.uid && PUSHED[p.acct.uid] !== JSON.stringify(cloudData(p));
  });
  if (!list.length) { if (cb) cb(null); return; }
  var left = list.length, firstErr = null;
  list.forEach(function (p) {
    p.at = Date.now();
    cloudPush(p, function (err) {
      if (err) firstErr = firstErr || err;
      if (--left === 0) {
        saveStoreLocal();        /* رمز تحديث جديد أو وقت جديد */
        if (cb) cb(firstErr);
      }
    });
  });
}
/* عند التشغيل: يُسحب كل حساب على الجهاز ويُدمج، ثم يُدفع ما عند الجهاز من جديد */
function cloudPullAll(cb) {
  var list = CLOUD && store ? store.profiles.filter(function (p) { return p.acct && p.acct.uid; }) : [];
  if (!list.length) { cb(false); return; }
  var left = list.length, changed = false;
  list.forEach(function (p) {
    cloudPull(p.acct, function (err, data) {
      if (!err && data) {
        var before = JSON.stringify(cloudData(p));
        mergeProfile(p, data);
        PUSHED[p.acct.uid] = JSON.stringify(cloudData(data));
        if (JSON.stringify(cloudData(p)) !== before) changed = true;
      }
      if (--left === 0) {
        saveStoreLocal();
        cloudAfterSave();
        cb(changed);
      }
    });
  });
}

/* ---------- شاشة الدخول ---------- */
function newLogin(mode) { return { mode: mode === 'up' ? 'up' : 'in', email: '', pw: '', err: '', busy: false }; }
function scrLogin() {
  var L = state.login;
  var up = L.mode === 'up';
  return backBar(up ? 'حساب جديد' : 'تسجيل الدخول', 'login-cancel') +
    '<main class="screen"><div class="form">' +
    '<p class="sub" style="font-size:15px">' + (up
      ? 'يُحفظ تقدّمك في حسابك، [[فتجده|فتجدينه]] على أي جهاز [[تدخل|تدخلين]] منه.'
      : '[[ادخل|ادخلي]] بالبريد وكلمة المرور [[لتجد|لتجدي]] دروسك ونجومك.').replace(/\[\[[^\]]*\]\]/g, function (m) { return T(m); }) + '</p>' +
    '<div class="field"><label class="lbl" for="l-email">البريد الإلكتروني</label>' +
    '<input id="l-email" class="text-in" type="email" dir="ltr" autocomplete="username" inputmode="email" value="' + esc(L.email) + '" data-k="l-email"></div>' +
    '<div class="field"><label class="lbl" for="l-pw">كلمة المرور</label>' +
    '<input id="l-pw" class="text-in" type="password" dir="ltr" autocomplete="' + (up ? 'new-password' : 'current-password') + '" value="' + esc(L.pw) + '" data-k="l-pw">' +
    (up ? '<p class="sub" style="font-size:14px;margin-top:6px">ستة أحرف أو أرقام على الأقل.</p>' : '') + '</div>' +
    (L.err ? '<div class="notice danger" role="alert">' + esc(L.err) + '</div>' : '') +
    '<button type="button" class="btn" data-act="login-submit" data-k="login-submit"' + (L.busy ? ' disabled' : '') + '>' +
    (L.busy ? 'لحظة…' : up ? 'إنشاء الحساب' : 'دخول') + '</button>' +
    '<button type="button" class="link-btn" style="align-self:center" data-act="login-mode" data-k="login-mode">' +
    (up ? 'لديك حساب؟ سجّل الدخول' : 'ليس لديك حساب؟ أنشئ حسابًا') + '</button>' +
    '</div></main>';
}
function loginSubmit() {
  var L = state.login;
  if (!L || L.busy) return;
  var em = document.getElementById('l-email');
  var pw = document.getElementById('l-pw');
  if (em) L.email = em.value;
  if (pw) L.pw = pw.value;
  var email = String(L.email).trim().toLowerCase();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { L.err = cloudErrText('INVALID_EMAIL'); render(); return; }
  if (String(L.pw).length < 6) { L.err = cloudErrText(L.pw ? 'WEAK_PASSWORD' : 'MISSING_PASSWORD'); render(); return; }
  L.busy = true;
  L.err = '';
  render();
  var signup = L.mode === 'up';
  cloudSign(email, L.pw, signup, function (err, acct) {
    if (state.login !== L) return;
    if (err) { L.busy = false; L.err = cloudErrText(err.code); render(); return; }
    L.pw = '';
    if (signup) { loginToForm(acct); return; }
    cloudPull(acct, function (e2, data) {
      if (state.login !== L) return;
      if (e2) { L.busy = false; L.err = cloudErrText(e2.code); render(); return; }
      if (!data) { loginToForm(acct); return; }
      var p = null;
      store.profiles.forEach(function (q) { if (q.acct && q.acct.uid === acct.uid) p = q; });
      if (p) mergeProfile(p, data);
      else {
        p = normalizeProfile(clone(data));
        if (!p.id || profileById(p.id)) p.id = newId();
        store.profiles.push(p);
      }
      p.acct = acct;
      PUSHED[acct.uid] = JSON.stringify(cloudData(data));
      store.activeId = p.id;
      state.courseId = null;
      state.login = null;
      state.screen = 'subjects';
      saveStore();
      siteRefresh();
    });
  });
}
/* حساب بلا ملف بعد (جديد، أو لم يُحفظ ملفه): نموذج الطفل، ثم يُحفظ في الحساب */
function loginToForm(acct) {
  state.login = null;
  state.formBack = store.profiles.length ? 'profiles' : 'welcome';
  state.form = newForm(null);
  state.form.acct = acct;
  state.screen = 'form';
  render();
}
/* الخروج: يُدفع آخر تقدّم، ثم يُحذف الملف من هذا الجهاز (يبقى في الحساب) */
function logout(id) {
  var p = profileById(id);
  if (!p || !p.acct) return;
  cloudPushAll(function (err) {
    if (err) { toast('تعذّر حفظ آخر تقدّم في الحساب: لا يوجد اتصال. حاول مرة أخرى.'); return; }
    delete TOKENS[p.acct.uid];
    delete PUSHED[p.acct.uid];
    store.profiles = store.profiles.filter(function (q) { return q.id !== id; });
    if (store.activeId === id) store.activeId = store.profiles.length ? store.profiles[0].id : null;
    state.courseId = null;
    state.screen = store.profiles.length ? 'profiles' : 'welcome';
    saveStoreLocal();
    toast('تم الخروج. تقدّمك محفوظ في حسابك.');
    render();
  });
}
