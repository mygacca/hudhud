#!/usr/bin/env node
/* يختبر إضافة المواد إلى المحرّك الفارغ كما يفعل وليّ الأمر:
 *   node tools/test_import.js <المحرّك الفارغ.html> <ملف مادة.hudhud.json> [مسار حفظ اللعبة الكاملة.html]
 */
'use strict';
const fs = require('fs');
const { JSDOM, VirtualConsole } = require('jsdom');

const [enginePath, pkgPath, standaloneOut] = process.argv.slice(2);
if (!enginePath || !pkgPath) { console.error('usage: node tools/test_import.js <engine.html> <pkg.json> [standalone.html]'); process.exit(2); }
const engineHtml = fs.readFileSync(enginePath, 'utf8');
const pkgText = fs.readFileSync(pkgPath, 'utf8');
const pkg = JSON.parse(pkgText);

let pass = 0, fail = 0;
function ok(cond, msg) { if (cond) { pass++; console.log('  ✅ ' + msg); } else { fail++; console.log('  ❌ ' + msg); } }

function boot(html, lib) {
  const errors = [];
  const vc = new VirtualConsole();
  vc.on('jsdomError', (e) => errors.push(e.stack || e.message));
  vc.on('error', (...a) => errors.push(a.join(' ')));
  const dom = new JSDOM(html, {
    url: 'https://hudhud.test/', runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc,
    beforeParse(win) {
      if (lib) win.localStorage.setItem('hudhud:library:v1', lib);
      win.HTMLCanvasElement.prototype.getContext = function () { return null; };
      win.matchMedia = function () { return { matches: false, addListener() {}, removeListener() {}, addEventListener() {}, removeEventListener() {} }; };
      win.SpeechSynthesisUtterance = function (t) { this.text = t; };
      win.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {}, addEventListener() {} };
    }
  });
  const win = dom.window;
  return { win, doc: win.document, hook: win.__hudhud, errors };
}
const click = (t, sel) => { const el = t.doc.querySelector(sel); if (!el) throw new Error('missing ' + sel); el.click(); };
function makeChild(t) {
  click(t, '[data-act="add-profile"]');
  const name = t.doc.querySelector('#f-name');
  name.value = 'سارة';
  name.dispatchEvent(new t.win.Event('input', { bubbles: true }));
  click(t, '[data-act="form-set"][data-f="gender"][data-v="f"]');
  click(t, '[data-act="form-set"][data-f="grade"][data-v="4"]');
  click(t, '[data-act="save-profile"]');
}
function openParent(t) {
  /* كما يفعل وليّ الأمر: طفل أولًا إن لم يوجد، ثم «أنا» داخل مادة حين لا يظهر رابط اللوحة على الشاشة */
  if (!t.doc.querySelector('[data-act="parent"]') && t.hook.store().profiles.length === 0) makeChild(t);
  if (!t.doc.querySelector('[data-act="parent"]')) {
    click(t, '[data-act="open-course"]');
    click(t, '[data-act="nav"][data-to="me"]');
  }
  click(t, '[data-act="parent"]');
  const g = t.hook.gate();
  const inp = t.doc.querySelector('#gate-in');
  inp.value = String(g.a * g.b);
  inp.dispatchEvent(new t.win.Event('input', { bubbles: true }));
  click(t, '[data-act="gate-submit"]');
  click(t, '[data-act="parent-tab"][data-tab="courses"]');
}
function paste(t, text) {
  const box = t.doc.querySelector('#pkg-in');
  box.value = text;
  box.dispatchEvent(new t.win.Event('input', { bubbles: true }));
  click(t, '[data-act="pkg-check"]');
}
const txt = (t) => t.doc.querySelector('#app').textContent;

console.log('١) المحرّك الفارغ');
let t = boot(engineHtml);
ok(t.hook.courses().length === 0, 'لا مواد في المحرّك الفارغ');
ok(t.hook.libraryMode() === 'ls', 'المكتبة في localStorage حين لا يوجد IndexedDB');
makeChild(t);
ok(txt(t).includes('لم تُضَف أي مادة بعد'), 'شاشة المواد تشرح أن وليّ الأمر يضيف المواد');

console.log('٢) إضافة ملف المادة');
openParent(t);
ok(t.hook.state().screen === 'parent', 'لوحة وليّ الأمر مفتوحة');
ok(!!t.doc.querySelector('#pkg-file') && !!t.doc.querySelector('#pkg-in'), 'زر اختيار الملف ومربع اللصق ظاهران');
paste(t, pkgText);
const plan = t.hook.state().parent.plans;
ok(plan && plan.length === 1 && plan[0].errors.length === 0, 'الفحص بلا أخطاء');
ok(plan && plan[0].add.length === pkg.units.length && plan[0].isNew, 'الخطة: ' + pkg.units.length + ' وحدة جديدة في مادة جديدة');
ok(txt(t).includes('وحدات جديدة'), 'ملخص الخطة معروض');
click(t, '[data-act="pkg-add"]');
const c = t.hook.courses().find((x) => x.id === pkg.course.id);
ok(!!c && c.units.length === pkg.units.length, 'المادة أضيفت بوحداتها كلها');
const lessons = pkg.units.reduce((n, x) => n + x.unit.lessons.length, 0);
ok(!!c && c.lessonsFlat.length === lessons, 'عدد الدروس ' + lessons);
ok(txt(t).includes('تمّت الإضافة'), 'رسالة نجاح الإضافة');
const saved = t.win.localStorage.getItem('hudhud:library:v1');
ok(!!saved && JSON.parse(saved).courses[pkg.course.id], 'المكتبة محفوظة على الجهاز');
ok(t.errors.length === 0, 'لا أخطاء برمجية (' + t.errors.slice(0, 2).join(' | ') + ')');

console.log('٣) بعد إعادة فتح اللعبة');
let t2 = boot(engineHtml, saved);
const c2 = t2.hook.courses().find((x) => x.id === pkg.course.id);
ok(!!c2 && c2.lessonsFlat.length === lessons, 'المادة ما زالت موجودة بدروسها');
makeChild(t2);
ok(!!t2.doc.querySelector('[data-k="parent-subjects"]'), 'رابط لوحة وليّ الأمر ظاهر في شاشة المواد');

console.log('٤) تحديث وحدة، وتنبيه ضياع سؤال');
const upd = JSON.parse(pkgText);
const target = upd.units.find((x) => x.unit.lessons.some((l) => l.exercises.filter((e) => e.type !== 'tell' && e.type !== 'show').length > 2));
target.unit.title = target.unit.title + ' (updated)';
const les = target.unit.lessons.find((l) => l.exercises.filter((e) => e.type !== 'tell' && e.type !== 'show').length > 2);
/* نغيّر معرّف سؤال منشور (يختفي المعرّف القديم كما لو حُذف السؤال)، فتبقى تغطية الجرد سليمة في كل ملف */
const renIdx = les.exercises.findIndex((e) => e.type !== 'tell' && e.type !== 'show');
les.exercises[renIdx].id = les.exercises[renIdx].id + 'x';
openParent(t2);
paste(t2, JSON.stringify(upd));
const p2 = t2.hook.state().parent.plans[0];
ok(p2.update.length === 1 && p2.same.length === pkg.units.length - 1 && p2.add.length === 0, 'الخطة: وحدة محدّثة والباقي بلا تغيير');
ok(p2.lost === 1 && txt(t2).includes('يضيع تقدّم'), 'تنبيه ضياع سؤال منشور');
click(t2, '[data-act="pkg-add"]');
ok(t2.hook.courses().find((x) => x.id === pkg.course.id).units.some((u) => /\(updated\)$/.test(u.title)), 'التحديث ظاهر في اللعبة');

console.log('٥) ملف فيه خطأ يُرفض');
const bad = JSON.parse(pkgText);
outer: for (const u of bad.units) for (const l of u.unit.lessons) for (const e of l.exercises) {
  if (e.type === 'fill_blank') { e.answer = '___not-an-option___'; break outer; }
}
paste(t2, JSON.stringify(bad));
const p3 = t2.hook.state().parent.plans[0];
ok(p3.errors.length > 0 && !t2.doc.querySelector('[data-act="pkg-add"]'), 'مفتاح إجابة خاطئ يمنع الإضافة');
ok(txt(t2).includes('لا يمكن إضافة هذا الملف'), 'رسالة الخطأ معروضة لوليّ الأمر');
paste(t2, '{"hello": 1}');
ok(txt(t2).includes('ليس ملف مادة'), 'ملف غريب يُرفض برسالة واضحة');
paste(t2, '```json\n' + pkgText + '\n```');
ok(t2.hook.state().parent.plans && t2.hook.state().parent.plans[0].errors.length === 0, 'النص الملصوق مع علامات ``` يُقبل');

console.log('٦) نسخة المناهج ولعبة كاملة');
const libFile = t2.hook.libraryFile();
ok(libFile.hudhud === 'library/1' && libFile.packages.length === 1 && libFile.packages[0].notes, 'نسخة المناهج فيها المادة وحالتها');
let t3 = boot(engineHtml);
makeChild(t3); openParent(t3);
paste(t3, JSON.stringify(libFile));
click(t3, '[data-act="pkg-add"]');
ok(t3.hook.courses().length === 1, 'نسخة المناهج تُضاف إلى لعبة أخرى');
const html = t2.hook.standaloneHtml();
if (standaloneOut) fs.writeFileSync(standaloneOut, html);
let t4 = boot(html);
const c4 = t4.hook.courses().find((x) => x.id === pkg.course.id);
ok(!!c4 && c4.lessonsFlat.length === lessons, 'اللعبة الكاملة تعمل وحدها وفيها المادة (بلا إضافة)');
ok(t4.hook.libraryMode() === 'ls' && Object.keys(t4.hook.library().courses).length === 0, 'اللعبة الكاملة لا تحتاج مكتبة الجهاز');
ok(t4.errors.length === 0 && t3.errors.length === 0 && t2.errors.length === 0, 'لا أخطاء برمجية');

console.log('');
console.log(fail ? '❌ فشل ' + fail + ' من ' + (pass + fail) : '🎉 نجحت كل فحوص الإضافة (' + pass + ' فحصًا).');
process.exit(fail ? 1 : 0);
