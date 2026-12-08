#!/usr/bin/env node
/**
 * يستخرج حِزم المناهج المضمّنة في ملف لعبة هُدهود (المنشور أو المحفوظ) إلى مجلد، ملفًا لكل حزمة.
 *   node scripts/extract_packs.js <ملف-اللعبة.html> <مجلد-الحزم>
 * الحزم التجريبية (sample: true) تُستخرج أيضًا؛ ويحذفها البناء بالخيار --no-samples.
 */
const fs = require('fs');
const path = require('path');
const [html, outDir] = process.argv.slice(2);
if (!html || !outDir) {
  console.error('الاستخدام: node scripts/extract_packs.js <ملف-اللعبة.html> <مجلد-الحزم>');
  process.exit(1);
}
const src = fs.readFileSync(html, 'utf8');
fs.mkdirSync(outDir, { recursive: true });
let n = 0;
for (const m of src.matchAll(/<script type="application\/json" data-pack="([^"]+)">([\s\S]*?)<\/script>/g)) {
  const obj = JSON.parse(m[2]);
  const file = path.join(outDir, obj.id + '.json');
  fs.writeFileSync(file, JSON.stringify(obj, null, 2) + '\n');
  const lessons = obj.units.reduce((a, u) => a + u.lessons.length, 0);
  console.log('✅ ' + obj.id + (obj.sample ? ' (تجريبي)' : '') + ': الصف ' + obj.grade + '، ' + obj.subject + '، ' + obj.units.length + ' وحدة، ' + lessons + ' درس');
  n++;
}
if (!n) {
  console.error('❌ لم أجد أي حزمة منهاج في الملف. هل هو ملف لعبة هُدهود؟');
  process.exit(1);
}
