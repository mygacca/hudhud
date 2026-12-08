#!/usr/bin/env node
/**
 * يبني لعبة هُدهود كملف HTML واحد مستقل:
 *   node tools/build.js [--packs <مجلد>] [--out <ملف>] [--no-samples] [--web-fonts] [--extra <ملف.json> ...] [--ns <اسم>] [--title <عنوان>]
 *   node tools/build.js --site <مجلد> --no-samples --extra <ملف.json> ... [--cloud <ملف.json>]
 * - --cloud (3.5) يضع إعداد الحسابات {apiKey, projectId} في الصفحة: دخول بالبريد، والتقدّم في Firebase. بلا إعداد لا حسابات
 * - --site (3.4) يبني نسخة الموقع في المجلد: index.html بلا مواد مضمّنة، وملف لكل مادة courses/<id>.<بصمة>.json،
 *   وفهرسها courses/index.json، وعامل الخدمة sw.js. المحرّك يُنزّل منها مواد صفوف الأطفال فقط، ولا إضافة مواد من اللوحة
 * - --ns يعزل تخزين النسخة (مثل preview) فلا تختلط بيانات أطفالها وموادها باللعبة الحقيقية على الجهاز نفسه
 *
 * - يدمج src/shell.html + src/style.css + src/js/*.js (بالترتيب الأبجدي، داخل دالة واحدة معزولة)
 * - يضمّن كل حزمة منهاج (*.json) من مجلد الحزم كوسم <script type="application/json" data-pack>
 * - --no-samples يستبعد الحزم التجريبية (sample: true)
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

const ROOT = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
let packsDir = path.join(ROOT, 'packs');
let out = path.join(ROOT, 'dist', 'hudhud.html');
let noSamples = false;
let webFonts = false;
const extra = [];
let ns = '';
let title = '';
let siteDir = '';
let cloudFile = '';
for (let i = 0; i < args.length; i++) {
  if (args[i] === '--packs') packsDir = path.resolve(args[++i]);
  else if (args[i] === '--out') out = path.resolve(args[++i]);
  else if (args[i] === '--no-samples') noSamples = true;
  else if (args[i] === '--web-fonts') webFonts = true;
  else if (args[i] === '--extra') extra.push(path.resolve(args[++i]));
  else if (args[i] === '--ns') ns = String(args[++i] || '').replace(/[^a-z0-9-]/gi, '');
  else if (args[i] === '--title') title = String(args[++i] || '');
  else if (args[i] === '--site') siteDir = path.resolve(args[++i]);
  else if (args[i] === '--cloud') cloudFile = path.resolve(args[++i]);
  else { console.error('خيار غير معروف: ' + args[i]); process.exit(1); }
}

const read = (p) => fs.readFileSync(path.join(ROOT, p), 'utf8');
const shell = read('src/shell.html');
const css = read('src/style.css');
const jsDir = path.join(ROOT, 'src', 'js');
const jsFiles = fs.readdirSync(jsDir).filter((f) => f.endsWith('.js')).sort();
const js = "(function () {\n'use strict';\n" +
  jsFiles.map((f) => '/* ---- ' + f + ' ---- */\n' + fs.readFileSync(path.join(jsDir, f), 'utf8')).join('\n') +
  '\n})();';

const packFiles = fs.existsSync(packsDir)
  ? fs.readdirSync(packsDir).filter((f) => f.endsWith('.json')).sort().map((f) => path.join(packsDir, f))
  : [];
const ids = new Set();
const tags = [];
const sitePacks = [];
for (const file of packFiles.concat(extra)) {
  let obj;
  try {
    obj = asPack(JSON.parse(fs.readFileSync(file, 'utf8')));
  } catch (e) {
    console.error('❌ ملف JSON غير صالح: ' + file + '\n   ' + e.message);
    process.exit(1);
  }
  if (noSamples && obj.sample) continue;
  if (!obj.id || ids.has(obj.id)) {
    console.error('❌ معرّف حزمة مفقود أو مكرر في: ' + file);
    process.exit(1);
  }
  ids.add(obj.id);
  if (siteDir) { sitePacks.push(obj); continue; }
  const json = JSON.stringify(obj).replace(/</g, '\\u003c').replace(/\u2028/g, '\\u2028').replace(/\u2029/g, '\\u2029');
  tags.push('<script type="application/json" data-pack="' + obj.id + '">' + json + '</script>');
}

/* الخطوط: تُضمَّن نسخ woff2 المصغّرة (tools/fonts.py) ليعمل الملف بخطوطه دون إنترنت.
   --web-fonts يستخدم رابط Google Fonts بدلها (ملف أصغر، لكنه يحتاج اتصالًا). */
const FONT_FACES = [
  ['Baloo Bhaijaan 2', 'baloo.woff2', '400 800'],
  ['Noto Naskh Arabic', 'naskh.woff2', '400 700'],
  ['Andika', 'andika-400.woff2', '400'],
  ['Andika', 'andika-700.woff2', '700'],
  ['Amiri Quran', 'amiri-quran.woff2', '400']
];
let shellOut = shell;
if (!webFonts) {
  const fontDir = path.join(ROOT, 'fonts');
  const faces = FONT_FACES.map(([family, fileName, weight]) => {
    const fp = path.join(fontDir, fileName);
    if (!fs.existsSync(fp)) {
      console.error('❌ الخط غير موجود: ' + fp + '\n   شغّل: python3 tools/fonts.py، أو ابنِ بالخيار --web-fonts');
      process.exit(1);
    }
    const b64 = fs.readFileSync(fp).toString('base64');
    return '@font-face{font-family:"' + family + '";src:url(data:font/woff2;base64,' + b64 + ') format("woff2");font-weight:' + weight + ';font-style:normal;font-display:swap}';
  }).join('\n');
  const linkRe = /<link rel="stylesheet" href="https:\/\/fonts\.googleapis\.com[^>]*>/;
  if (!linkRe.test(shellOut)) { console.error('❌ لم أجد رابط الخطوط في src/shell.html'); process.exit(1); }
  shellOut = shellOut.replace(linkRe, () => '<style>\n' + faces + '\n</style>');
}

let html = shellOut
  .replace('/*__CSS__*/', () => css)
  .replace('<!--__PACKS__-->', () => tags.join('\n'))
  .replace('/*__JS__*/', () => js);

if (siteDir) {
  const crypto = require('crypto');
  const cdir = path.join(siteDir, 'courses');
  fs.mkdirSync(cdir, { recursive: true });
  for (const f of fs.readdirSync(cdir)) if (f.endsWith('.json')) fs.unlinkSync(path.join(cdir, f));
  const SUBJ = ['arabic', 'english', 'math', 'science', 'social', 'islamic'];
  sitePacks.sort((a, b) => (a.grade - b.grade) || (SUBJ.indexOf(a.subject) - SUBJ.indexOf(b.subject)));
  const index = sitePacks.map((p) => {
    const json = JSON.stringify(p);
    const file = p.id + '.' + crypto.createHash('sha256').update(json).digest('hex').slice(0, 10) + '.json';
    fs.writeFileSync(path.join(cdir, file), json);
    const lessons = (p.units || []).reduce((n, u) => n + ((u.lessons || []).length), 0);
    return { id: p.id, subject: p.subject, grade: p.grade, title: p.title, file, units: (p.units || []).length, lessons, kb: Math.round(json.length / 1024) };
  });
  fs.writeFileSync(path.join(cdir, 'index.json'), JSON.stringify({ hudhud: 'site/1', courses: index }));
  html = html.replace(/<html\b/, '<html data-hudhud-site');
  /* لا ملف favicon.ico في الموقع: أيقونة فارغة تمنع طلبه وخطأ 404 عند كل زائر */
  html = html.replace('</head>', '<link rel="icon" href="data:,">\n</head>');
  out = path.join(siteDir, 'index.html');
  const build = crypto.createHash('sha256').update(html + JSON.stringify(index)).digest('hex').slice(0, 12);
  fs.writeFileSync(path.join(siteDir, 'sw.js'), read('src/sw.js').replace('__BUILD__', build));
  fs.writeFileSync(path.join(siteDir, '.nojekyll'), '');
}
if (cloudFile) {
  let cfg;
  try { cfg = JSON.parse(fs.readFileSync(cloudFile, 'utf8')); } catch (e) { console.error('❌ إعداد الحسابات ليس JSON صالحًا: ' + cloudFile); process.exit(1); }
  if (!cfg || typeof cfg.apiKey !== 'string' || !cfg.apiKey || typeof cfg.projectId !== 'string' || !cfg.projectId) {
    console.error('❌ إعداد الحسابات يحتاج apiKey وprojectId: ' + cloudFile);
    process.exit(1);
  }
  const pub = { apiKey: cfg.apiKey, projectId: cfg.projectId };
  html = html.replace('</head>', () => '<script type="application/json" id="hudhud-cloud">' + JSON.stringify(pub).replace(/</g, '\\u003c') + '</script>\n</head>');
}
fs.mkdirSync(path.dirname(out), { recursive: true });
if (ns) html = html.replace(/<html\b/, '<html data-hudhud-ns="' + ns + '"');
if (title) html = html.replace(/<title>[^<]*<\/title>/, '<title>' + title.replace(/[<&]/g, '') + '</title>');
fs.writeFileSync(out, html);
console.log('✅ بُنيت اللعبة: ' + out + ' (' + Math.round(html.length / 1024) + ' ك.ب، ' + (siteDir ? sitePacks.length + ' منهاج في ملفات منفصلة' : tags.length + ' منهاج') + '، الخطوط ' + (webFonts ? 'من الإنترنت' : 'مضمّنة') + ')');
