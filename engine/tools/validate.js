#!/usr/bin/env node
/**
 * مدقّق حِزم المنهاج (صيغة 1).
 *   node tools/validate.js packs/*.json
 * أو يُستدعى من test_harness.js: validatePack(pack, picNames) → {errors, warnings}
 *
 * القاعدة: أي خطأ هنا يمنع التسليم، لأن خطأً في مفتاح إجابة يعلّم الطفل معلومة خاطئة.
 */
const fs = require('fs');
const path = require('path');

/* ملف مادة (hudhud units/1) ← حزمة يقرؤها المدقّق والبنّاء */
function asPack(obj) {
  if (obj && obj.hudhud === 'units/1' && obj.course && Array.isArray(obj.units)) {
    const pack = Object.assign({ format: 1 }, obj.course);
    pack.units = obj.units.slice().sort((a, b) => a.order - b.order).map((x) => x.unit);
    return pack;
  }
  return obj;
}

const HudValidate = require('../src/js/00-validate.js');

function picNamesFromSource() {
  const src = fs.readFileSync(path.join(__dirname, '..', 'src', 'js', '02-art.js'), 'utf8');
  const start = src.indexOf('var PICS = {');
  const end = src.indexOf('function hasPic');
  const block = src.slice(start, end);
  return Array.from(block.matchAll(/^\s{2}([a-z_]+): \{ vb:/gm)).map((m) => m[1]);
}

function validatePack(pack, picNames) {
  return HudValidate.validatePack(pack, picNames || picNamesFromSource());
}
const TYPES = HudValidate.TYPES;

module.exports = { validatePack, picNamesFromSource, TYPES };

if (require.main === module) {
  const files = process.argv.slice(2);
  if (!files.length) { console.error('الاستخدام: node tools/validate.js packs/*.json'); process.exit(1); }
  let bad = 0;
  const names = picNamesFromSource();
  for (const f of files) {
    let pack;
    try { pack = asPack(JSON.parse(fs.readFileSync(f, 'utf8'))); } catch (e) { console.log('❌ ' + f + ': JSON غير صالح: ' + e.message); bad++; continue; }
    const r = validatePack(pack, names);
    r.warnings.forEach((w) => console.log('⚠️  ' + w));
    r.errors.forEach((e) => console.log('❌ ' + e));
    if (r.errors.length) bad++;
    else {
      console.log('✅ ' + path.basename(f) + ': ' + r.lessons + ' دروس، ' + r.exercises + ' تمرينًا');
      r.coverage.forEach((c) => console.log('   📖 ' + c.unit + ': ' + c.total + ' بند في الجرد: ' + c.practised + ' مُمارَس، ' + c.presented + ' مثال، ' + c.excluded + ' مستبعد'));
      if (r.info.length) console.log('   ℹ️  وحدات بلا جرد بعد: ' + r.info.length);
      if (r.support) console.log('   🤝 وضع الدعم: ' + r.support.overlays + ' نصًّا بديلًا، و' + r.support.steps + ' خطوة دعم (دُقّق الوضعان)');
    }
  }
  process.exit(bad ? 1 : 0);
}
