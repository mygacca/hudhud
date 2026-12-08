#!/usr/bin/env node
/* يقارن ملف المادة الجديد بالسابق: كل سؤال في السابق يجب أن يبقى في الجديد بالمعرّف نفسه والمحتوى نفسه
 * (بعد تجاهل الحقول التي تُضاف فقط: covers، bridge، guided، hint، src، recap، support). تقدّم الطفل مرتبط بهذه الأسئلة.
 *   node tools/compare_packages.js <السابق.hudhud.json> <الجديد.hudhud.json>
 */
'use strict';
const fs = require('fs');
const EXTRA = ['covers', 'bridge', 'guided', 'hint', 'src', 'recap', 'support'];
const STEPS = ['tell', 'show'];
function units(obj) {
  if (obj && obj.hudhud === 'units/1') return obj.units.map((x) => x.unit);
  if (obj && Array.isArray(obj.units)) return obj.units;
  throw new Error('ليس ملف مادة');
}
function canon(v) {
  if (Array.isArray(v)) return v.map(canon);
  if (v && typeof v === 'object') {
    const o = {};
    Object.keys(v).sort().forEach((k) => { o[k] = canon(v[k]); });
    return o;
  }
  return v;
}
function questions(obj) {
  const m = new Map();
  units(obj).forEach((u) => (u.lessons || []).forEach((l) => (l.exercises || []).forEach((e) => {
    if (STEPS.indexOf(e.type) !== -1) return;
    const core = {};
    Object.keys(e).forEach((k) => { if (EXTRA.indexOf(k) === -1) core[k] = e[k]; });
    m.set(l.id + '|' + e.id, { unit: u.id, json: JSON.stringify(canon(core)) });
  })));
  return m;
}
const [a, b] = process.argv.slice(2);
if (!a || !b) { console.error('usage: node tools/compare_packages.js <old> <new>'); process.exit(2); }
const before = questions(JSON.parse(fs.readFileSync(a, 'utf8')));
const after = questions(JSON.parse(fs.readFileSync(b, 'utf8')));
const removed = [], changed = [];
before.forEach((v, k) => {
  if (!after.has(k)) removed.push(v.unit + ' ' + k);
  else if (after.get(k).json !== v.json) changed.push(v.unit + ' ' + k);
});
let added = 0;
after.forEach((v, k) => { if (!before.has(k)) added++; });
if (removed.length) console.log('❌ أسئلة حُذفت (' + removed.length + '): ' + removed.slice(0, 12).join('، '));
if (changed.length) console.log('❌ أسئلة تغيّر محتواها (' + changed.length + '): ' + changed.slice(0, 12).join('، '));
if (!removed.length && !changed.length) {
  console.log('✅ كل الأسئلة السابقة (' + before.size + ') باقية كما هي، والجديد: ' + added + ' سؤالًا.');
  process.exit(0);
}
process.exit(1);
