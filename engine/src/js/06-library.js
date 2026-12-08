/* ---------- إضافة المواد إلى اللعبة من ملف ----------
   دوال فقط (تُعرَّف قبل التشغيل)؛ تستعملها لوحة وليّ الأمر. الصيغ:
     حزمة وحدات:  {hudhud: "units/1", course: {...}, notes?: {status}, units: [{order, unit}]}
     نسخة المناهج: {hudhud: "library/1", packages: [حزمة وحدات، ...]}
     حزمة كاملة قديمة: {format: 1, id, subject, grade, title, units: [...]} */

function stripFences(t) {
  return String(t || '').replace(/^\uFEFF/, '').replace(/^\s*```[a-zA-Z]*\s*$/gm, '').trim();
}
function readPackages(text) {
  var obj;
  try {
    obj = JSON.parse(stripFences(text));
  } catch (e) {
    return { pkgs: [], error: 'تعذّرت قراءة الملف: ليس نصًّا بصيغة JSON سليمة. تأكّد أنك نسخت الملف كاملًا.' };
  }
  if (!obj || typeof obj !== 'object') return { pkgs: [], error: 'هذا الملف ليس ملف مادة لهُدهود.' };
  if (obj.hudhud === 'units/1') return { pkgs: [obj], error: '' };
  if (obj.hudhud === 'library/1' && Array.isArray(obj.packages)) {
    var bad = obj.packages.filter(function (p) { return !p || p.hudhud !== 'units/1'; });
    if (bad.length) return { pkgs: [], error: 'نسخة المناهج فيها جزء بصيغة غير معروفة.' };
    return { pkgs: obj.packages, error: '' };
  }
  if (obj.format === 1 && obj.id && Array.isArray(obj.units)) {
    return { pkgs: [{ hudhud: 'units/1', course: headOf(obj),
      units: obj.units.map(function (u, i) { return { order: (i + 1) * 10, unit: u }; }) }], error: '' };
  }
  return { pkgs: [], error: 'هذا الملف ليس ملف مادة لهُدهود.' };
}

function exIds(unit) {
  var ids = [];
  ((unit && unit.lessons) || []).forEach(function (l) {
    ((l && l.exercises) || []).forEach(function (ex) {
      if (ex && !isStep(ex)) ids.push(l.id + '|' + ex.id);
    });
  });
  return ids;
}

/* خطة إضافة حزمة واحدة: ما الجديد، وما المحدّث، وهل يضيع سؤال منشور، وهل المادة كلها سليمة بعد الإضافة */
function planPackage(pkg) {
  var plan = { id: '', title: '', grade: 0, subject: '', isNew: true, add: [], update: [], same: [], lost: 0,
    errors: [], warnings: 0, pkg: pkg };
  var head = pkg && pkg.course;
  if (!head || !head.id) { plan.errors.push('الملف بلا معلومات المادة (course).'); return plan; }
  plan.id = head.id;
  plan.title = head.title || head.id;
  plan.grade = head.grade;
  plan.subject = head.subject;
  if (!Array.isArray(pkg.units) || !pkg.units.length) { plan.errors.push('الملف بلا وحدات.'); return plan; }

  var entries = courseEntries();
  var cur = null;
  entries.forEach(function (c) { if (c.head.id === head.id) cur = c; });
  plan.isNew = !cur;
  var sim = cur ? clone({ head: cur.head, units: cur.units }) : { head: {}, units: [] };
  var h = headOf(head);
  Object.keys(h).forEach(function (k) { sim.head[k] = h[k]; });

  pkg.units.forEach(function (item, i) {
    var u = item && item.unit;
    if (!u || !u.id) { plan.errors.push('الوحدة رقم ' + num(i + 1) + ' في الملف بلا معرّف.'); return; }
    if (typeof item.order !== 'number') { plan.errors.push('الوحدة ' + u.id + ' بلا ترتيب (order).'); return; }
    var at = -1;
    for (var k = 0; k < sim.units.length; k++) if (sim.units[k].unit.id === u.id) at = k;
    if (at < 0) {
      plan.add.push(u.id);
      sim.units.push({ order: item.order, unit: u });
      return;
    }
    var before = sim.units[at];
    if (JSON.stringify(before.unit) === JSON.stringify(u) && before.order === item.order) {
      plan.same.push(u.id);
    } else {
      plan.update.push(u.id);
      var now = exIds(u);
      exIds(before.unit).forEach(function (id) { if (now.indexOf(id) === -1) plan.lost++; });
    }
    sim.units[at] = { order: item.order, unit: u };
  });
  var orders = {};
  sim.units.forEach(function (x) {
    if (orders[x.order]) plan.errors.push('الوحدتان ' + orders[x.order] + ' و' + x.unit.id + ' لهما الترتيب نفسه (' + x.order + ').');
    orders[x.order] = x.unit.id;
  });
  if (plan.errors.length) return plan;
  sim.units.sort(function (a, b) { return a.order - b.order; });
  var r = HudValidate.validatePack(entryToPack(sim), Object.keys(PICS));
  plan.errors = plan.errors.concat(r.errors);
  plan.warnings = r.warnings.length;
  return plan;
}

function applyPlans(plans, cb) {
  var backup = JSON.stringify(LIB);
  plans.forEach(function (plan) {
    var pkg = plan.pkg;
    var lc = LIB.courses[plan.id] || (LIB.courses[plan.id] = { course: {}, notes: null, units: {} });
    lc.course = headOf(pkg.course);
    if (pkg.notes) lc.notes = pkg.notes;
    var at = Date.now();
    pkg.units.forEach(function (item) {
      lc.units[item.unit.id] = { order: item.order, unit: item.unit, at: at };
    });
  });
  libSave(function (err) {
    if (err) { LIB = JSON.parse(backup); cb(err); return; }
    loadPacks();
    cb(null);
  });
}
function removeCourse(id, cb) {
  var backup = JSON.stringify(LIB);
  delete LIB.courses[id];
  libSave(function (err) {
    if (err) { LIB = JSON.parse(backup); cb(err); return; }
    loadPacks();
    cb(null);
  });
}

function coursePackage(id) {
  var out = null;
  courseEntries().forEach(function (c) {
    if (c.head.id !== id) return;
    out = { hudhud: 'units/1', course: c.head, units: c.units.map(function (x) { return { order: x.order, unit: x.unit }; }) };
    if (c.notes) out.notes = c.notes;
  });
  return out;
}
function libraryFile() {
  return {
    hudhud: 'library/1', app: 'hudhud', version: APP_VERSION, exported: new Date().toISOString(),
    packages: courseEntries().map(function (c) { return coursePackage(c.head.id); })
  };
}
/* لعبة كاملة في ملف واحد: المحرّك نفسه وفيه كل المواد الحالية مضمّنة (لجهاز الطفل، بلا إضافة) */
function standaloneHtml() {
  var root = document.documentElement.cloneNode(true);
  var app = root.querySelector('#app');
  if (app) app.innerHTML = '';
  Array.prototype.slice.call(root.querySelectorAll('script[data-pack]')).forEach(function (n) { n.parentNode.removeChild(n); });
  var body = root.querySelector('body');
  var engine = body.querySelector('script:not([data-pack])');
  courseEntries().forEach(function (c) {
    var sc = document.createElement('script');
    sc.setAttribute('type', 'application/json');
    sc.setAttribute('data-pack', c.head.id);
    sc.textContent = JSON.stringify(entryToPack(c)).replace(/</g, '\\u003c');
    body.insertBefore(sc, engine);
  });
  return '<!doctype html>\n' + root.outerHTML;
}
function downloadText(name, text, mime) {
  try {
    if (!window.Blob || !window.URL || !URL.createObjectURL) return false;
    var url = URL.createObjectURL(new Blob([text], { type: mime || 'application/json' }));
    var a = document.createElement('a');
    a.href = url;
    a.download = name;
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(url); if (a.parentNode) a.parentNode.removeChild(a); }, 1500);
    return true;
  } catch (e) {
    return false;
  }
}
function todayStamp() {
  var d = new Date();
  function two(n) { return (n < 10 ? '0' : '') + n; }
  return d.getFullYear() + '-' + two(d.getMonth() + 1) + '-' + two(d.getDate());
}
