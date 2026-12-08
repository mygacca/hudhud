#!/usr/bin/env node
/**
 * المُختبِر الآلي لهُدهود (عامّ: يعمل مع أي مناهج موجودة في الملف).
 *   node tools/test_harness.js [dist/hudhud.html]
 *
 * يشغّل اللعبة في متصفح افتراضي (jsdom) ويلعبها بالنقر على الأزرار الحقيقية:
 *  1) يدقّق كل حزمة منهاج مضمّنة (validate.js)
 *  2) يُنشئ طفلًا لكل صف فيه منهاج، ويلعب كل درس ومراجعة وتحدٍّ في كل مادة
 *  3) يختبر الملصقات، والقلوب والفشل، والتدريب على الأخطاء
 *  4) يختبر بمنهاج داخلي (لا يدخل لعبة المستخدم) الأنواعَ العشرة، والتأنيث والتذكير،
 *     والأرقام المشرقية، والقراءة بصوت، وقاعدة آيات القرآن، وجهازًا بلا أصوات
 *  5) يختبر الحفظ والاستعادة، وسلسلة الأيام، ولوحة وليّ الأمر ونقل التقدّم
 * لا يُسلَّم ملف لم ينجح في كل هذه الاختبارات.
 */
const fs = require('fs');
const path = require('path');
let JSDOM, VirtualConsole;
try {
  ({ JSDOM, VirtualConsole } = require(path.join(__dirname, 'node_modules', 'jsdom')));
} catch (e) {
  ({ JSDOM, VirtualConsole } = require('jsdom'));
}
const { validatePack, TYPES } = require('./validate.js');

const file = process.argv[2] || path.join(__dirname, '..', 'dist', 'hudhud.html');
const baseHtml = fs.readFileSync(file, 'utf8');
/* نطاق التخزين: نسخة المعاينة (data-hudhud-ns) تحفظ تحت مفتاحها الخاص */
const PAGE_NS = (/<html[^>]*\bdata-hudhud-ns="([a-z0-9-]+)"/i.exec(baseHtml) || [])[1] || '';
const STORE_KEY = PAGE_NS ? 'hudhud-' + PAGE_NS + ':v1' : 'hudhud:v1';

let failures = 0;
let passes = 0;
function ok(label, cond, detail) {
  if (cond) { passes++; console.log('✅ ' + label); }
  else { failures++; console.log('❌ ' + label + (detail ? '\n     ' + String(detail).slice(0, 700) : '')); }
  return !!cond;
}
function info(label) { console.log('ℹ️  ' + label); }
function section(t) { console.log('\n── ' + t + ' ──'); }

/* ---------- منهاج داخلي لاختبار المحرّك (يغطي الأنواع العشرة) ---------- */
const FIX_ID = 'zz-engine-fixture';
const FIXTURE = {
  format: 1, id: FIX_ID, subject: 'islamic', grade: 3, title: 'اختبار المحرّك',
  units: [{
    id: 'u1', title: 'وحدة اختبار', label: 'وحدة المحرّك',
    inventory: [{ id: 'p1.1.1', text: 'I am ten.' }, { id: 'p1.1.2', text: 'Zein is from Tunis.' },
      { id: 'p1.2.0', text: 'An example.', present: 'مِثَالٌ مُجَابٌ' }, { id: 'p1.3.0', text: 'Draw your family.', excluded: 'نَشَاطُ رَسْمٍ' }],
    guide: ['سَطْرٌ فِي دَلِيلِ الْوَحْدَةِ.', { h: 'الْمُفْرَدَاتُ' }, { words: [['cat', 'قِطَّةٌ'], ['play → played', 'لَعِبَ']] },
      { ex: [['I am ten years old.', 'عُمُرِي عَشْرُ سَنَوَاتٍ.'], 'He is tall.'] }, { tip: '[[انْتَبِهْ|انْتَبِهِي]]: They are twins.' }],
    sticker: { title: '[[بطل|بطلة]] الاختبار', pic: 'paw' },
    lessons: [
      {
        id: 'l1', title: 'درس القواعد',
        exercises: [
          { id: 'q1', type: 'order', quran: true, items: ['كَلِمَةٌ أُولَى', 'كَلِمَةٌ ثَانِيَةٌ', 'كَلِمَةٌ ثَالِثَةٌ'] },
          { id: 'q2', type: 'multiple_choice', quran: true, question: 'نَصٌّ مَحْمِيٌّ لِلِاخْتِبَارِ', options: ['أ', 'ب'], answer: 0 },
          { id: 's1', type: 'multiple_choice', question: 'سُؤَالٌ مَعَ رَسْمٍ', svg: '<svg viewBox="0 0 10 10"><circle cx="5" cy="5" r="4"/></svg>', options: ['نَعَمْ', 'لَا'], answer: 0 },
          { id: 'g1', type: 'true_false', statement: '[[أَنْتَ وَلَدٌ|أَنْتِ بِنْتٌ]]', answer: true }
        ]
      },
      {
        id: 'l2', title: 'درس الأنواع',
        exercises: [
          { id: 't1', type: 'fill_blank', sentence: 'A ___ can fly.', options: ['bird', 'fish', 'cat'], answer: 'bird' },
          { id: 't2', type: 'matching', pairs: [['سَمَكَةٌ', 'fish'], ['قِطَّةٌ', 'cat'], ['جَمَلٌ', 'camel']], pics: ['fish', 'cat', 'camel'] },
          { id: 't3', type: 'classify', item: 'الْقِطَّةُ', categories: ['يَطِيرُ', 'يَمْشِي'], answer: 'يَمْشِي' },
          { id: 't4', type: 'find_error', words: ['تَطِيرُ', 'السَّمَكَةُ'], errorIndex: 0, correction: 'تَسْبَحُ' },
          { id: 't5', type: 'picture_choice', say: 'fish', lang: 'en', hideLabels: true, options: [{ pic: 'fish', label: 'fish' }, { pic: 'cat', label: 'cat' }], answer: 0 },
          { id: 't6', type: 'number_input', question: 'كَمْ تُفَّاحَةً؟', count: { pic: 'apple', n: 3 }, answer: 3 },
          { id: 't7', type: 'listen_choice', say: 'camel', lang: 'en', options: ['camel', 'cat'], answer: 0 },
          { id: 't8', type: 'number_input', question: '١٠ + ٢ = ؟', answer: 12 },
          { id: 't9', type: 'multiple_choice', passage: 'Dan wakes up at half past six.\nHe goes to school at seven.', clock: '6:30',
            question: 'What time does Dan wake up?', options: ['half past six', 'seven o\'clock'], answer: 0 },
          { id: 't10', type: 'order', prompt: 'She has got blue ___.', items: ['e', 'y', 'e', 's'], joiner: '' }
        ]
      },
      {
        id: 'l3', title: 'درس التعليم',
        exercises: [
          { id: 'k1', type: 'tell', title: 'am – is – are', text: 'نَخْتَارُ حَسَبَ الْفَاعِلِ.', table: [['I → am', 'أَنَا']],
            examples: [['I **am** ten.', 'عُمُرِي عَشْرٌ.']], warn: { right: 'They are twins.', wrong: 'They is twins.' } },
          { id: 'k2', type: 'show', title: 'نَبْنِي الْوَصْفَ', steps: [['hair', 'نَبْدَأُ بِالِاسْمِ.'], ['blond hair', 'قَبْلَهُ اللَّوْنُ.'],
            ['long blond hair', 'وَقَبْلَ اللَّوْنِ الطُّولُ.']], warn: { right: 'long black hair', wrong: 'black long hair' } },
          { id: 'g1', type: 'multiple_choice', guided: true, hint: 'الْفَاعِلُ هُنَا I.', question: 'I ___ ten.', options: ['am', 'is', 'are'], answer: 0,
            bridge: 'مَنِ الْفَاعِلُ؟', covers: ['p1.1.1'] },
          { id: 'q1', type: 'multiple_choice', question: 'Zein ___ from Tunis.', options: ['is', 'am', 'are'], answer: 0, bridge: 'زَيْنٌ شَخْصٌ وَاحِدٌ.',
            covers: ['p1.1.2'] },
          { id: 'q2', type: 'true_false', statement: 'They is twins.', answer: false }
        ]
      },
      {
        id: 'l4', title: 'درس البناء', src: 'ص 11',
        exercises: [
          { id: 'w1', type: 'word_bank', answer: ['Nice', 'to', 'meet', 'you', 'too.'], extra: ['to'], src: 'ص 9، تمرين 2', bridge: 'too بِمَعْنَى أَيْضًا.' },
          { id: 'w2', type: 'word_bank', personal: true, given: 1, answer: ["I'm", ['nine', 'ten', 'eleven'], 'years', 'old.'] },
          { id: 'q3', type: 'sequence', given: 1, lines: [{ speaker: 'Jane', text: 'Hello Ahmed.' }, { speaker: 'Ahmed', text: 'Hello Jane.' },
            { speaker: 'Jane', text: 'Nice to meet you.' }, { speaker: 'Ahmed', text: 'Nice to meet you too.' }] },
          { id: 'r1', type: 'sort', bins: ['am', 'is', 'are'], items: [{ text: 'I', bin: 'am' }, { text: 'he', bin: 'is' }, { text: 'Zein', bin: 'is' },
            { text: 'they', bin: 'are' }, { text: 'Jad and Luna', bin: 'are' }] },
          { id: 'w3', type: 'word_bank', personal: true, given: 1, answer: ['Hello,', 'my', "name's", '{name}.'], extra: ['is'] }
        ]
      }
    ]
  }]
};
/* 3.2: منهاج إنكليزي صغير لاختبار النطق عند اللمس */
const ENG_ID = 'zz-english-tap';
const ENG_FIX = {
  format: 1, id: ENG_ID, subject: 'english', grade: 3, title: 'اختبار النطق',
  units: [{
    id: 'u1', title: 'Tap to hear', label: 'وحدة النطق',
    lessons: [{
      id: 'e1', title: 'درس النطق',
      exercises: [
        { id: 'kw', type: 'tell', kind: 'words', supportOnly: true, title: 'كَلِمَاتُ الدَّرْسِ', table: [['lab', 'الْمُخْتَبَرُ'], ['library', 'الْمَكْتَبَةُ']] },
        { id: 'f1', type: 'fill_blank', sentence: 'I have science ___ the lab.', options: ['in', 'on', 'to'], answer: 'in', bridge: 'أَيْنَ؟',
          support: { instruction: 'اخْتَرِ الْكَلِمَةَ. كَلِمَاتٌ: lab = الْمُخْتَبَرُ، وَ science = الْعُلُومُ', guided: true, hint: 'دَاخِلَ الْمَكَانِ نَقُولُ in بِمَعْنَى فِي.' } },
        { id: 'f2', type: 'listen_choice', say: 'library', lang: 'en', question: 'Which place is it?', options: ['library', 'classroom', 'bathroom'], answer: 0, bridge: 'اسْتَمِعْ.' },
        { id: 'f3', type: 'word_bank', answer: ['We', 'play', 'here.'], extra: ['plays'], bridge: 'we جَمَاعَةٌ.' },
        { id: 'f4', type: 'true_false', passage: 'Dan is ten.\nHe likes cats.', statement: 'Dan likes cats.', answer: true },
        /* 3.3: طبقة الدعم: خطوة للدعم فقط، ونصوص بديلة لبطاقة القاعدة وللسؤال */
        { id: 'r1', type: 'tell', title: 'in', text: 'in: دَاخِلَ الْمَكَانِ.', support: { text: 'in مَعْنَاهَا: فِي، أَيْ دَاخِلَ الْمَكَانِ.' } },
        { id: 'f5', type: 'multiple_choice', question: 'I am ___ the lab.', options: ['in', 'at the', 'of'], answer: 0, bridge: 'دَاخِلَ الْمَكَانِ.' }
      ]
    }]
  }]
};
const engTag = '<script type="application/json" data-pack="' + ENG_ID + '">' + JSON.stringify(ENG_FIX) + '</script>\n';
const fixtureTag = '<script type="application/json" data-pack="' + FIX_ID + '">' + JSON.stringify(FIXTURE) + '</script>\n';
if (baseHtml.indexOf('<script>\n(function') === -1) { console.log('❌ لم أجد نص المحرّك في الملف'); process.exit(1); }
const testHtml = baseHtml.replace('<script>\n(function', () => fixtureTag + engTag + '<script>\n(function');

/* ---------- تشغيل نسخة من اللعبة ---------- */
function boot(opts) {
  opts = opts || {};
  const errors = [];
  const vc = new VirtualConsole();
  vc.on('jsdomError', (e) => errors.push('jsdomError: ' + (e.stack || e.message)));
  vc.on('error', (...a) => errors.push('console.error: ' + a.join(' ')));
  const spoken = [];
  const voiceHandlers = [];
  const voiceList = opts.voices === 'none' ? []
    : [{ name: 'Test Arabic', lang: 'ar-SA', localService: true, voiceURI: 'ar' },
      { name: 'Test English', lang: 'en-US', localService: true, voiceURI: 'en' }];
  const dom = new JSDOM(opts.html || testHtml, {
    url: 'https://hudhud.test/', runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc,
    beforeParse(win) {
      if (opts.storage) win.localStorage.setItem(STORE_KEY, opts.storage);
      if (opts.now) win.__HUDHUD_NOW = opts.now;
      win.HTMLCanvasElement.prototype.getContext = function () { return null; };
      win.matchMedia = function () { return { matches: false, addListener() {}, removeListener() {}, addEventListener() {}, removeEventListener() {} }; };
      win.SpeechSynthesisUtterance = function (t) { this.text = t; this.lang = ''; this.voice = null; this.rate = 1; };
      win.speechSynthesis = { getVoices: () => voiceList, speak: (u) => spoken.push({ text: u.text, lang: u.lang, rate: u.rate }), cancel() {}, addEventListener(type, fn) { if (type === 'voiceschanged') voiceHandlers.push(fn); } };
    }
  });
  const win = dom.window;
  return { dom, win, doc: win.document, hook: win.__hudhud, errors, spoken, voiceList, voicesChanged: () => voiceHandlers.forEach((f) => f()), name: opts.name || 'نسخة' };
}
const $ = (t, sel) => t.doc.querySelector(sel);
const $$ = (t, sel) => Array.from(t.doc.querySelectorAll(sel));
const st = (t) => t.hook.state();
const store = (t) => t.hook.store();
const prof = (t, id) => store(t).profiles.find((p) => p.id === id);
let sanityFails = 0;
function sanity(t, after) {
  const app = t.doc.getElementById('app');
  const report = (label, detail) => { if (sanityFails < 6) { sanityFails++; ok(label, false, detail); } };
  const bad = ['undefined', 'NaN', '[[', ']]', '[object'].filter((w) => app.textContent.indexOf(w) !== -1);
  if (bad.length) report('نص سليم بعد «' + after + '» في شاشة ' + st(t).screen, 'وُجد: ' + bad.join('، '));
  const unnamed = Array.from(app.querySelectorAll('button')).filter((b) =>
    b.getAttribute('aria-hidden') !== 'true' && !b.textContent.trim() && !b.getAttribute('aria-label') && !b.getAttribute('aria-labelledby'));
  if (unnamed.length) report('كل زر له اسم مقروء بعد «' + after + '»', unnamed.map((b) => b.outerHTML.slice(0, 120)).join('\n     '));
  const ids = {};
  let dup = null;
  t.doc.querySelectorAll('[id]').forEach((el) => { if (ids[el.id]) dup = el.id; ids[el.id] = 1; });
  if (dup) report('لا معرّفات مكررة بعد «' + after + '»', dup);
}
function click(t, sel) {
  const el = typeof sel === 'string' ? $(t, sel) : sel;
  if (!el) throw new Error('لم أجد العنصر: ' + sel + ' (الشاشة: ' + st(t).screen + ')');
  if (el.disabled) throw new Error('العنصر معطّل: ' + sel + ' (الشاشة: ' + st(t).screen + ')');
  el.dispatchEvent(new t.win.MouseEvent('click', { bubbles: true, cancelable: true }));
  sanity(t, typeof sel === 'string' ? sel : el.getAttribute('data-act'));
}
function typeInto(t, sel, value) {
  const el = $(t, sel);
  if (!el) throw new Error('لم أجد الحقل: ' + sel);
  el.value = value;
  el.dispatchEvent(new t.win.Event('input', { bubbles: true }));
}
const kind = (t) => st(t).session && st(t).session.kind;
const phase = (t) => st(t).session ? st(t).session.phase : null;
const nodeSel = (k, id) => '.node[data-act="node"][data-kind="' + k + '"][data-id="' + id + '"]';

/* ---------- الإجابة عبر الواجهة ---------- */
const optSel = (i) => '[data-act="pick"][data-i="' + i + '"]';
const seenTypes = new Set();
function answerCorrect(t) {
  const ex = t.hook.current().ex;
  seenTypes.add(ex.type);
  switch (ex.type) {
    case 'multiple_choice': case 'picture_choice': case 'listen_choice': click(t, optSel(ex.answer)); click(t, '[data-act="check"]'); break;
    case 'true_false': click(t, optSel(ex.answer ? 1 : 0)); click(t, '[data-act="check"]'); break;
    case 'fill_blank': click(t, optSel(ex.options.indexOf(ex.answer))); click(t, '[data-act="check"]'); break;
    case 'classify': click(t, optSel(ex.categories.indexOf(ex.answer))); click(t, '[data-act="check"]'); break;
    case 'find_error': click(t, optSel(ex.errorIndex)); click(t, '[data-act="check"]'); break;
    case 'order': ex.items.forEach((_, i) => click(t, '[data-act="tile-add"][data-i="' + i + '"]')); click(t, '[data-act="check"]'); break;
    case 'number_input': String(ex.answer).split('').forEach((d) => click(t, '[data-act="key"][data-d="' + d + '"]')); click(t, '[data-act="check"]'); break;
    case 'matching': ex.pairs.forEach((_, i) => { click(t, '[data-act="m-left"][data-i="' + i + '"]'); click(t, '[data-act="m-right"][data-i="' + i + '"]'); }); break;
    case 'word_bank': {
      const ui = t.hook.current().ui;
      const used = {};
      ui.placed.forEach((ti) => { used[ti] = true; });
      for (let k = ui.placed.length; k < ex.answer.length; k++) {
        const words = Array.isArray(ex.answer[k]) ? ex.answer[k] : [ex.answer[k]];
        const want = withName(t, words[words.length > 1 ? 1 : 0]); /* في الجملة الشخصية نختار البديل الثاني لنثبت قبول أي بديل */
        const ti = ui.tiles.findIndex((w, i) => !used[i] && w === want);
        used[ti] = true;
        click(t, '[data-act="wb-add"][data-i="' + ti + '"]');
      }
      click(t, '[data-act="check"]');
      break;
    }
    case 'sequence': {
      const ui = t.hook.current().ui;
      for (let k = ui.placed.length; k < ex.lines.length; k++) click(t, '[data-act="seq-add"][data-i="' + k + '"]');
      click(t, '[data-act="check"]');
      break;
    }
    case 'sort':
      ex.items.forEach((it, i) => {
        const ui = t.hook.current().ui;
        if (ui.where[i] !== undefined) return;
        click(t, '[data-act="sort-item"][data-i="' + i + '"]');
        click(t, '.sort-bin-head[data-b="' + ex.bins.indexOf(it.bin) + '"]');
      });
      click(t, '[data-act="check"]');
      break;
  }
  const after = t.hook.current();
  return !!(after && after.phase === 'feedback' && after.result && after.result.ok);
}
const isStepEx = (ex) => !!ex && (ex.type === 'tell' || ex.type === 'show');
/* {name} في النص = اسم الطفل النشط، كما يعرضه المحرّك */
function withName(t, w) {
  const st0 = t.hook.store();
  const p = st0.profiles.find((x) => x.id === st0.activeId);
  return String(w).split('{name}').join(p ? p.name : '');
}
const CHOICE = ['multiple_choice', 'listen_choice', 'picture_choice', 'fill_blank', 'classify', 'find_error'];
function canRetryH(ex) {
  switch (ex.type) {
    case 'multiple_choice': case 'listen_choice': case 'picture_choice': case 'fill_blank': return ex.options.length >= 3;
    case 'classify': return ex.categories.length >= 3;
    case 'find_error': return ex.words.length >= 3;
    case 'order': case 'number_input': case 'word_bank': case 'sequence': case 'sort': return true;
  }
  return false;
}
/* يتجاوز خطوات التعليم (بطاقة القاعدة، المثال المحلول) بالضغط على زرّها حتى يصل إلى سؤال */
function passStep(t) {
  for (let g = 0; g < 30; g++) {
    const c = t.hook.current();
    if (!c || !isStepEx(c.ex) || st(t).screen !== 'lesson') return;
    click(t, '[data-act="step-next"]');
  }
}
function answerWrong(t) {
  const cur = t.hook.current();
  const ex = cur.ex;
  const tried = cur.tried || {};
  const other = (n, right) => { for (let k = 1; k < n; k++) { const i = (right + k) % n; if (!tried[i]) return i; } return (right + 1) % n; };
  switch (ex.type) {
    case 'multiple_choice': case 'picture_choice': case 'listen_choice': click(t, optSel(other(ex.options.length, ex.answer))); break;
    case 'true_false': click(t, optSel(ex.answer ? 0 : 1)); break;
    case 'fill_blank': click(t, optSel(other(ex.options.length, ex.options.indexOf(ex.answer)))); break;
    case 'classify': click(t, optSel(other(ex.categories.length, ex.categories.indexOf(ex.answer)))); break;
    case 'find_error': click(t, optSel(other(ex.words.length, ex.errorIndex))); break;
    case 'order': ex.items.map((_, i) => i).reverse().forEach((i) => click(t, '[data-act="tile-add"][data-i="' + i + '"]')); break;
    case 'number_input': String(ex.answer >= 9999 ? ex.answer - 1 : ex.answer + 1).split('').forEach((d) => click(t, '[data-act="key"][data-d="' + d + '"]')); break;
    case 'matching': return null;
    case 'word_bank': {
      const ui = cur.ui;
      const used = {};
      ui.placed.forEach((ti) => { used[ti] = true; });
      const words = [];
      for (let k = ui.placed.length; k < ex.answer.length; k++) words.push(withName(t, Array.isArray(ex.answer[k]) ? ex.answer[k][0] : ex.answer[k]));
      if (ex.extra && ex.extra.length) words[0] = ex.extra[0]; else words.reverse();
      words.forEach((w) => { const ti = ui.tiles.findIndex((x, i) => !used[i] && x === w); used[ti] = true; click(t, '[data-act="wb-add"][data-i="' + ti + '"]'); });
      break;
    }
    case 'sequence': {
      const ks = [];
      for (let k = cur.ui.placed.length; k < ex.lines.length; k++) ks.push(k);
      ks.reverse().forEach((k) => click(t, '[data-act="seq-add"][data-i="' + k + '"]'));
      break;
    }
    case 'sort': {
      let first = true;
      ex.items.forEach((it, i) => {
        const ui = t.hook.current().ui;
        if (ui.where[i] !== undefined) return;
        const bi = ex.bins.indexOf(it.bin);
        click(t, '[data-act="sort-item"][data-i="' + i + '"]');
        click(t, '.sort-bin-head[data-b="' + (first ? (bi + 1) % ex.bins.length : bi) + '"]');
        first = false;
      });
      break;
    }
  }
  click(t, '[data-act="check"]');
  const after = t.hook.current();
  return !!(after && ((after.phase === 'feedback' && after.result && !after.result.ok) || after.phase === 'retry'));
}
function expectedAnswer(ex) {
  switch (ex.type) {
    case 'multiple_choice': case 'listen_choice': return ex.options[ex.answer];
    case 'picture_choice': return ex.options[ex.answer].label;
    case 'classify': case 'fill_blank': return ex.answer;
    case 'find_error': return ex.correction;
    case 'true_false': return ex.answer ? 'صَحِيحَةٌ' : 'خَاطِئَةٌ';
    case 'number_input': return String(ex.answer).replace(/[0-9]/g, (d) => '٠١٢٣٤٥٦٧٨٩'[d]);
    case 'order': return ex.items[0];
    case 'word_bank': return Array.isArray(ex.answer[0]) ? ex.answer[0][0] : ex.answer[0];
    case 'sequence': return ex.lines[0].text;
    case 'sort': return ex.bins[0];
  }
  return '';
}
function stripMarks(s) { return String(s).replace(/[\u064B-\u065F\u0670]/g, ''); }
/* يلعب الجلسة حتى النهاية؛ onEx يُستدعى عند ظهور كل تمرين */
function playSession(t, opts) {
  opts = opts || {};
  let guard = 0;
  let answered = 0;
  let wrongPending = !!opts.wrongFirst;
  while (st(t).screen === 'lesson' && guard++ < 600) {
    const cur = t.hook.current();
    if (!cur || cur.phase === 'failed') break;
    if (isStepEx(cur.ex)) { if (opts.onStep) opts.onStep(cur); passStep(t); continue; }
    if (opts.onEx) opts.onEx(cur);
    if (wrongPending && cur.ex.type !== 'matching') {
      wrongPending = false;
      const qlen = st(t).session.queue.length;
      const hearts = cur.hearts;
      const cost = cur.guided ? 0 : 1;
      const retryable = canRetryH(cur.ex);
      answerWrong(t);
      let after = t.hook.current();
      if (retryable) {
        ok('الخطأ الأول لا يكشف الجواب: تظهر جملة جسر وفرصة ثانية', after.phase === 'retry' && !!$(t, '.sheet.retry') && !$(t, '.sheet.bad'));
        ok('الخطأ الأول ' + (cost ? 'ينقص قلبًا' : 'لا ينقص قلبًا (تدريب موجّه)'), after.hearts === hearts - cost);
        click(t, '[data-act="retry-ex"]');
        after = t.hook.current();
        ok('في المحاولة الثانية يُستبعَد الخيار الخاطئ مشطوبًا', after.phase === 'answer' &&
          (CHOICE.indexOf(cur.ex.type) === -1 || $$(t, '.tried[disabled]').length === 1));
        answerWrong(t);
        after = t.hook.current();
      }
      ok('بعد الخطأ الأخير تظهر ورقة التصحيح الحمراء', after.phase === 'feedback' && !!$(t, '.sheet.bad'));
      ok('كل خطأ ' + (cost ? 'ينقص قلبًا' : 'في التدريب الموجّه لا ينقص قلبًا') + ' (' + hearts + ' ← ' + after.hearts + ')',
        after.hearts === hearts - cost * (retryable ? 2 : 1));
      ok('السؤال الخاطئ ' + (cost ? 'يعود في آخر الدرس' : 'الموجّه لا يُعاد'), st(t).session.queue.length === qlen + cost);
      const expect = expectedAnswer(cur.ex);
      const sheetTxt = ($(t, '.sheet.bad') || {}).textContent || '';
      ok('ورقة التصحيح تعرض الإجابة الصحيحة', !!expect && stripMarks(sheetTxt).indexOf(stripMarks(expect)) !== -1, 'المتوقع: ' + expect + ' | الورقة: ' + sheetTxt);
      click(t, '[data-act="next"]');
      continue;
    }
    if (opts.checkDisabled && cur.ex.type !== 'matching' && answered === 0) {
      const chk = $(t, '[data-act="check"]');
      ok('زر التحقّق معطّل قبل اختيار إجابة', chk && chk.disabled);
    }
    if (!answerCorrect(t)) return { ok: false, reason: 'إجابة صحيحة لم تُقبل: ' + cur.key + ' (' + cur.ex.type + ')' };
    answered++;
    click(t, '[data-act="next"]');
  }
  return { ok: st(t).screen === 'done', answered, screen: st(t).screen };
}
function goSubjects(t) {
  for (let i = 0; i < 3 && st(t).screen !== 'subjects'; i++) {
    if (st(t).screen === 'path') click(t, '[data-act="to-subjects"]');
    else if ($(t, '[data-act="nav"][data-to="path"]')) click(t, '[data-act="nav"][data-to="path"]');
    else break;
  }
}
function openCourse(t, id) {
  goSubjects(t);
  click(t, '[data-act="open-course"][data-id="' + id + '"]');
}
function addProfile(t, p) {
  click(t, '[data-act="add-profile"]');
  const saveBtn = $(t, '[data-act="save-profile"]');
  if (!ok('نموذج «' + p.name + '»: زر الحفظ معطّل قبل الإدخال', saveBtn.disabled)) return null;
  typeInto(t, '#f-name', p.name);
  click(t, '[data-act="form-set"][data-f="gender"][data-v="' + p.gender + '"]');
  click(t, '[data-act="form-set"][data-f="grade"][data-v="' + p.grade + '"]');
  click(t, '[data-act="form-set"][data-f="avatar"][data-v="' + p.avatar + '"]');
  click(t, '[data-act="save-profile"]');
  const created = store(t).profiles[store(t).profiles.length - 1];
  ok('أُنشئ ملف «' + p.name + '» (الصف ' + p.grade + ') وظهرت شاشة المواد', st(t).screen === 'subjects' && created.name === p.name && created.grade === p.grade && created.gender === p.gender);
  return created;
}
function switchTo(t) {
  click(t, '[data-act="nav"][data-to="me"]');
  click(t, '[data-act="switch-profile"]');
}
/* يلعب مادة كاملة: كل الدروس بالترتيب، ثم مراجعة كل وحدة، ثم التحدّي */
function playCourse(t, course, opts) {
  opts = opts || {};
  openCourse(t, course.id);
  ok('فتح مادة «' + course.title + '» (الصف ' + course.grade + ') يعرض الدرب', st(t).screen === 'path');
  let first = true;
  for (const lesson of course.lessonsFlat) {
    const cur = t.hook.pathModel().flatMap((m) => m.nodes).find((n) => n.st === 'current');
    if (!ok('الدرس «' + lesson.title + '» هو الحالي على الدرب', cur && cur.kind === 'lesson' && cur.id === lesson.id)) return false;
    click(t, nodeSel('lesson', lesson.id));
    const res = playSession(t, { wrongFirst: first && opts.wrongFirst, checkDisabled: first && opts.wrongFirst, onEx: opts.onEx });
    first = false;
    if (!ok('اكتمل الدرس «' + lesson.title + '» (' + lesson.exercises.length + ' تمارين)', res.ok, JSON.stringify(res))) return false;
    click(t, '[data-act="done-continue"]');
  }
  for (const unit of course.units) {
    if (!unit.lessons.length) continue;
    click(t, nodeSel('review', unit.id));
    const rr = playSession(t, { onEx: opts.onEx });
    ok('اكتملت مراجعة الوحدة «' + unit.title + '»', kind(t) === null && rr.ok, JSON.stringify(rr));
    click(t, '[data-act="done-continue"]');
  }
  click(t, nodeSel('final', course.id));
  const fr = playSession(t, { onEx: opts.onEx });
  ok('اكتمل تحدّي مادة «' + course.title + '»', fr.ok, JSON.stringify(fr));
  click(t, '[data-act="done-continue"]');
  return true;
}

/* ======================================================================== */
section('١) التحميل وتدقيق المناهج');
const A = boot({ name: 'الجهاز الأول' });
ok('اللعبة تعمل بلا أخطاء عند التحميل', A.errors.length === 0, A.errors.join('\n'));
ok('شاشة الترحيب تظهر في أول تشغيل', st(A).screen === 'welcome');
ok('لا أخطاء في تحميل المناهج', A.hook.packErrors().length === 0, A.hook.packErrors().join('، '));
const picNames = A.hook.picNames();
const packs = [];
for (const m of baseHtml.matchAll(/<script type="application\/json" data-pack="([^"]+)">([\s\S]*?)<\/script>/g)) packs.push(JSON.parse(m[2]));
ok('في الملف ' + packs.length + ' منهاج', packs.length > 0);
let totalEx = 0;
packs.concat([FIXTURE, ENG_FIX]).forEach((p) => {
  const r = validatePack(p, picNames);
  r.warnings.forEach((w) => console.log('⚠️  ' + w));
  if (p !== FIXTURE && p !== ENG_FIX) totalEx += r.exercises;
  ok('المنهاج «' + p.id + '» سليم (' + r.lessons + ' درس، ' + r.exercises + ' تمرين)', r.errors.length === 0, r.errors.join('\n     '));
});
{
  const base = { format: 1, id: 'inv-test', subject: 'english', grade: 4, units: [{ id: 'u', title: 'U',
    inventory: [{ id: 'p1.1.1', text: 'one' }, { id: 'p1.1.2', text: 'two' }],
    lessons: [{ id: 'l', title: 'L', exercises: [
      { id: 'a', type: 'true_false', statement: 'x', answer: true, covers: ['p1.1.1'] },
      { id: 'b', type: 'true_false', statement: 'y', answer: true, covers: ['p9.9.9'] },
      { id: 'c', type: 'true_false', statement: 'z', answer: true }, { id: 'd', type: 'true_false', statement: 'w', answer: true }] }] }] };
  const r = validatePack(base, picNames);
  ok('المدقّق يرفض بندًا في الجرد لا يغطّيه شيء', r.errors.some((e) => e.indexOf('بند غير مغطّى: p1.1.2') !== -1));
  ok('المدقّق يرفض إشارة covers إلى بند غير موجود', r.errors.some((e) => e.indexOf('غير موجود في الجرد: p9.9.9') !== -1));
}
{
  const r = validatePack(ENG_FIX, picNames);
  ok('المدقّق يدقّق وضع الدعم أيضًا (نصّ بديل واحد وخطوة دعم واحدة… في الوضعين)', r.errors.length === 0 && r.support && r.support.overlays === 2 && r.support.steps === 1 &&
    r.steps === 1 && r.exercises === 5, JSON.stringify(r.support) + ' ' + r.steps);
  const bad = JSON.parse(JSON.stringify(ENG_FIX));
  const ex = bad.units[0].lessons[0].exercises;
  ex[1].support.options = ['in', 'on'];
  ex[0].covers = ['p1.1.1'];
  ex.push({ id: 'x9', type: 'true_false', statement: 'Yes.', answer: true, supportOnly: true });
  ex[5].support.text = '';
  const rb = validatePack(bad, picNames);
  const has = (t) => rb.errors.some((e) => e.indexOf(t) !== -1);
  ok('المدقّق يرفض تغيير الخيارات في طبقة الدعم', has('support لا يقبل «options»'));
  ok('المدقّق يرفض سؤالًا للدعم فقط', has('supportOnly للخطوات فقط'));
  ok('المدقّق يرفض تغطية بنود الجرد من خطوة الدعم', has('خطوة الدعم لا تغطّي'));
  ok('المدقّق يرفض نصًّا فارغًا في وضع الدعم وحده', rb.errors.some((e) => e.indexOf('وضع الدعم: ') === 0 && e.indexOf('«text»') !== -1), rb.errors.join('\n'));
}
const allCourses = A.hook.courses();
const realCourses = allCourses.filter((c) => c.id !== FIX_ID && c.id !== ENG_ID);
ok('كل المناهج حُمّلت في اللعبة', realCourses.length === packs.length);

section('٢) لعب كل مادة كاملة');
const NAMES = [['سارة', 'f', 'rabbit'], ['يوسف', 'm', 'bear'], ['مريم', 'f', 'cat'], ['آدم', 'm', 'fox'], ['هند', 'f', 'rabbit'], ['زيد', 'm', 'bear']];
const grades = Array.from(new Set(realCourses.map((c) => c.grade))).sort();
const played = new Set();
const kids = [];
let firstRun = true;
let digitsOk = true;
let ltrOk = true;
for (let gi = 0; gi < grades.length; gi++) {
  const g = grades[gi];
  const [name, gender, avatar] = NAMES[gi % NAMES.length];
  if (kids.length) switchTo(A);
  const kid = addProfile(A, { name, gender, grade: g, avatar });
  if (!kid) break;
  kids.push(kid);
  ok('القراءة بصوت ' + (g <= 2 ? 'مفعّلة' : 'مطفأة') + ' تلقائيًا للصف ' + g, kid.autoRead === (g <= 2));
  const visible = $$(A, '[data-act="open-course"]').map((b) => b.getAttribute('data-id'));
  const expectVisible = allCourses.filter((c) => c.grade === g || c.sample).map((c) => c.id);
  ok('تظهر لـ«' + name + '» مواد صفّه والمواد التجريبية فقط', expectVisible.every((id) => visible.includes(id)) && visible.length === expectVisible.length,
    'الظاهر: ' + visible.join('، '));
  const subjCount = new Set(allCourses.filter((c) => expectVisible.includes(c.id)).map((c) => c.subject)).size;
  ok('المواد غير المضافة تظهر بعلامة «لم تُضف بعد»', $$(A, '[data-act="soon"]').length === 6 - subjCount);
  for (const cid of expectVisible) {
    if (cid === FIX_ID || played.has(cid)) continue;
    played.add(cid);
    const course = allCourses.find((c) => c.id === cid);
    const digits = course.digits || (course.subject === 'english' ? 'latin' : 'arabic');
    playCourse(A, course, {
      wrongFirst: firstRun,
      onEx: (c) => {
        if (c.ex.type === 'number_input') {
          const k = $(A, '[data-act="key"][data-d="1"]');
          if (!k || k.textContent !== (digits === 'arabic' ? '١' : '1')) digitsOk = false;
        }
        if (c.ex.type === 'order' && course.subject === 'english' && /^[\x20-\x7E]+$/.test(c.ex.items.join(''))) {
          if ($(A, '.order-bank').getAttribute('dir') !== 'ltr') ltrOk = false;
        }
      }
    });
    firstRun = false;
    ok('حُفظ تقدّم مادة «' + course.title + '» كاملة', (() => {
      const pr = prof(A, kid.id).courses[cid];
      return pr && pr.final === true && course.lessonsFlat.every((l) => pr.done[l.id]);
    })());
  }
}
ok('كل مادة في الملف لُعبت حتى النهاية', realCourses.every((c) => played.has(c.id)),
  'لم تُلعب: ' + realCourses.filter((c) => !played.has(c.id)).map((c) => c.id).join('، '));
ok('لوحة الأرقام تطابق نوع أرقام كل مادة', digitsOk);
ok('الجمل الإنجليزية تُرتَّب من اليسار إلى اليمين', ltrOk);
const typesInPacks = new Set();
packs.forEach((p) => p.units.forEach((u) => u.lessons.forEach((l) => l.exercises.forEach((e) => { if (!isStepEx(e)) typesInPacks.add(e.type); }))));
ok('كل أنواع التمارين المستخدمة في المناهج (' + typesInPacks.size + ') جُرّبت', Array.from(typesInPacks).every((x) => seenTypes.has(x)));

section('٣) الملصقات');
const k0 = kids[0];
if (store(A).activeId !== k0.id) {
  switchTo(A);
  click(A, '[data-act="pick-profile"][data-id="' + k0.id + '"]');
}
const stk0 = prof(A, k0.id).stickers;
['first', 'unit', 'course'].forEach((id) => ok('حصل «' + k0.name + '» على الملصق «' + id + '»', !!stk0[id]));
const unitStickerCourses = allCourses.filter((c) => played.has(c.id) && c.units.some((u) => u.sticker));
if (unitStickerCourses.length) {
  ok('ملصقات الوحدات الخاصة تُمنح عند إكمالها', unitStickerCourses.every((c) => c.units.filter((u) => u.sticker).every((u) =>
    kids.some((k) => prof(A, k.id).stickers['u:' + c.id + ':' + u.id]))));
} else info('لا توجد ملصقات وحدات خاصة في المناهج الحالية');
click(A, '[data-act="nav"][data-to="stickers"]');
ok('ألبوم الملصقات يعرض المكتسب والمقفل', $$(A, '.stk').length > 0 && $$(A, '.stk:not(.locked)').length >= 3);

section('٤) القلوب والفشل وإعادة المحاولة');
const c0 = allCourses.find((c) => played.has(c.id) && (c.grade === k0.grade || c.sample));
openCourse(A, c0.id);
click(A, nodeSel('lesson', c0.lessonsFlat[0].id));
let wrongs = 0;
for (let guard = 0; guard < 160 && phase(A) !== 'failed'; guard++) {
  const cur = A.hook.current();
  if (isStepEx(cur.ex)) { passStep(A); continue; }
  if (cur.phase === 'feedback') { click(A, '[data-act="next"]'); continue; }
  if (cur.phase === 'retry') { click(A, '[data-act="retry-ex"]'); continue; }
  if (cur.ex.type === 'matching' || cur.guided) { answerCorrect(A); click(A, '[data-act="next"]'); continue; }
  if (answerWrong(A)) wrongs++;
}
ok('بعد ٥ أخطاء يفشل الدرس بلطف', phase(A) === 'failed' && wrongs === 5 && !!$(A, '[data-act="retry"]'));
click(A, '[data-act="retry"]');
ok('إعادة المحاولة تبدأ من جديد بخمسة قلوب', st(A).session.hearts === 5 && st(A).session.pos === 0 && ['answer', 'step'].indexOf(phase(A)) !== -1);
click(A, '[data-act="ask-exit"]');
ok('زر الإغلاق يسأل قبل الخروج', st(A).modal && st(A).modal.type === 'exit');
click(A, '[data-act="exit-lesson"]');
ok('الخروج يعود إلى الدرب', st(A).screen === 'path' && !st(A).session);

section('٥) التدريب على الأخطاء');
const activeKid = store(A).activeId;
const mistakesBefore = prof(A, activeKid).mistakes.length;
ok('الأخطاء محفوظة للتدريب', mistakesBefore > 0);
click(A, '[data-act="nav"][data-to="practice"]');
click(A, '[data-act="practice-start"]');
ok('التدريب يبدأ', st(A).screen === 'lesson' && kind(A) === 'practice');
const pr = playSession(A);
ok('اكتمل التدريب', pr.ok, JSON.stringify(pr));
ok('الأخطاء التي صُحّحت أُزيلت من قائمة التدريب', prof(A, activeKid).mistakes.length < mistakesBefore);
click(A, '[data-act="done-continue"]');
ok('بعد التدريب يعود إلى شاشة التدريب', st(A).screen === 'practice' && prof(A, activeKid).stats.practice === 1);

section('٦) المحرّك: التأنيث والتذكير، القرآن، الأنواع العشرة (منهاج اختبار داخلي)');
switchTo(A);
const layla = addProfile(A, { name: 'ليلى', gender: 'f', grade: 3, avatar: 'fox' });
openCourse(A, FIX_ID);
ok('اسم الوحدة المخصّص (label) يظهر على بطاقتها', ($(A, '.unit-card .k') || {}).textContent === 'وحدة المحرّك، الصف الثالث');
click(A, '[data-act="guide"][data-id="u1"]');
ok('دليل الوحدة يفتح في شاشة مستقلة', st(A).screen === 'guide' && !!$(A, '.guide-hero'));
ok('الدليل يعرض العنوان والفقرة وجدول المفردات والأمثلة والتنبيه',
  $$(A, '.g-h').length === 1 && $$(A, '.g-p').length === 1 && $$(A, '.g-row').length === 2 && $$(A, '.g-ex li').length === 2 && $$(A, '.g-tip').length === 1);
ok('تنبيه الدليل بصيغة المؤنث لليلى', $(A, '.g-tip').textContent.indexOf('انْتَبِهِي') !== -1);
ok('الجملة الإنجليزية في الدليل تُعرض من اليسار', ($(A, '.g-ex-main') || {}).getAttribute && $(A, '.g-ex-main').getAttribute('dir') === 'ltr');
const sg = A.spoken.length;
click(A, '.g-word[data-act="say-text"]');
ok('الضغط على كلمة في الدليل ينطقها بصوت إنجليزي', A.spoken.length === sg + 1 && A.spoken[sg].text === 'cat' && A.spoken[sg].lang === 'en-US');
click(A, $$(A, '.g-word[data-act="say-text"]')[1]);
ok('الأسهم والرموز لا تُنطق (play → played)', A.spoken[A.spoken.length - 1].text === 'play, played');
click(A, '[data-act="guide-back"]');
ok('الرجوع من الدليل إلى الدرب', st(A).screen === 'path');
const sNoAuto = A.spoken.length;
click(A, nodeSel('lesson', 'l1'));
ok('لا قراءة تلقائية لطفلة الصف الثالث', A.spoken.length === sNoAuto);
ok('التعليمات بصيغة المؤنث لليلى', $(A, '.instr').textContent.indexOf('رَتِّبِي') !== -1, $(A, '.instr').textContent);
const spokenBeforeQ = A.spoken.length;
let quranShownRight = true;
let svgShown = false;
let femStatement = false;
playSession(A, {
  onEx: (c) => {
    if (c.ex.quran) {
      const runs = A.hook.speechRuns().map((r) => r.text).join(' ');
      const words = c.ex.items || [c.ex.question];
      if (words.some((w) => runs.indexOf(w) !== -1)) quranShownRight = false;
      if (c.ex.type === 'order' && !$(A, '.tile.quran')) quranShownRight = false;
      if (c.ex.type === 'multiple_choice' && !$(A, '.q.quran')) quranShownRight = false;
    }
    if (c.ex.id === 's1' && $(A, '.ex-pic svg circle')) svgShown = true;
    if (c.ex.id === 'g1' && $(A, '.statement').textContent.indexOf('أَنْتِ بِنْتٌ') !== -1) femStatement = true;
  }
});
click(A, '[data-act="done-continue"]');
ok('نص القرآن لا يُقرأ بالصوت الآلي ويُعرض بخط المصحف', quranShownRight &&
  !A.spoken.slice(spokenBeforeQ).some((s) => /كَلِمَةٌ أُولَى|نَصٌّ مَحْمِيٌّ/.test(s.text)));
ok('الرسم الخاص (svg) يظهر في التمرين', svgShown);
ok('صيغة [[مذكر|مؤنث]] داخل المنهاج تختار المؤنث لليلى', femStatement);
let arabicKeys = false;
let enSpoken = false;
let ltrBlank = false;
let passageOk = false;
let clockOk = false;
let lettersOk = false;
click(A, nodeSel('lesson', 'l2'));
const fixTypes = new Set();
const res2 = playSession(A, {
  onEx: (c) => {
    fixTypes.add(c.ex.type);
    if (c.ex.type === 'number_input' && ($(A, '[data-act="key"][data-d="1"]') || {}).textContent === '١') arabicKeys = true;
    if (c.ex.type === 'fill_blank' && $(A, '.blank-card').getAttribute('dir') === 'ltr') ltrBlank = true;
    if (c.ex.id === 't9') {
      const psg = $(A, '.passage');
      const spokenText = A.hook.speechRuns().map((r) => r.text).join(' ');
      passageOk = !!psg && psg.getAttribute('dir') === 'ltr' && psg.querySelectorAll('p').length === 2 && spokenText.indexOf('half past six.') === -1;
      const clk = $(A, '.ex-pic.clock svg');
      clockOk = !!clk && clk.querySelectorAll('text').length === 12 && clk.querySelectorAll('path').length >= 14 &&
        Array.from(clk.querySelectorAll('text')).some((tx) => tx.textContent === '١٢');
    }
    if (c.ex.id === 't10') lettersOk = $$(A, '[data-act="tile-add"]').length === 4;
  }
});
ok('درس الأنواع اكتمل', res2.ok, JSON.stringify(res2));
click(A, '[data-act="done-continue"]');
click(A, nodeSel('lesson', 'l3'));
ok('الدرس يبدأ ببطاقة القاعدة قبل أي سؤال', A.hook.current().ex.type === 'tell' && !!$(A, '.step-card') && !$(A, '[data-act="check"]'));
ok('بطاقة القاعدة: الكلمة المفتاحية مبرزة، والخطأ الشائع مشطوب ولا يُنطق',
  ($(A, '.kw') || {}).textContent === 'am' && ($(A, '.warn-row.bad s') || {}).textContent === 'They is twins.' && !$(A, '.warn-row.bad .say-tap'));
const sp0 = A.spoken.length;
click(A, '[data-act="step-next"]');
ok('المثال المحلول يبدأ بخطوته الأولى وتُنطق', $$(A, '.show-step').length === 1 && A.spoken.length > sp0 && A.spoken[A.spoken.length - 1].text === 'hair');
click(A, '[data-act="step-next"]');
ok('كل ضغطة تكشف خطوة جديدة وتنطقها', $$(A, '.show-step').length === 2 && A.spoken[A.spoken.length - 1].text === 'blond hair' && !$(A, '.warn-box'));
click(A, '[data-act="step-next"]');
ok('بعد آخر خطوة يظهر تحذير الفخّ', $$(A, '.show-step').length === 3 && !!$(A, '.warn-box'));
click(A, '[data-act="step-next"]');
let gc = A.hook.current();
ok('التدريب الموجّه: شارة وتلميح ظاهر', gc.guided && !!$(A, '.guided-badge') && ($(A, '.hint-box') || {}).textContent.indexOf('الْفَاعِلُ هُنَا') !== -1);
click(A, optSel(1)); click(A, '[data-act="check"]');
gc = A.hook.current();
ok('خطأ التدريب الموجّه: فرصة ثانية بجملة الجسر ولا قلب ينقص', gc.phase === 'retry' && gc.hearts === 5 &&
  $(A, '.sheet.retry').textContent.indexOf('مَنِ الْفَاعِلُ؟') !== -1);
click(A, '[data-act="retry-ex"]');
ok('الخيار الخاطئ مستبعد في المحاولة الثانية', $(A, optSel(1)).disabled && $(A, optSel(1)).classList.contains('tried'));
click(A, optSel(0)); click(A, '[data-act="check"]');
gc = A.hook.current();
ok('الإجابة الصحيحة في المحاولة الثانية تُقبل بلا نجوم', gc.phase === 'feedback' && gc.result.ok && gc.stars === 0);
click(A, '[data-act="next"]');
click(A, '[data-act="recap"]');
ok('«ذكّرني بالقاعدة» يعرض بطاقة القاعدة وجملة الجسر', st(A).modal && st(A).modal.type === 'recap' &&
  ($(A, '.bridge-box') || {}).textContent === 'زَيْنٌ شَخْصٌ وَاحِدٌ.' && !!$(A, '.recap-body .warn-box') && A.hook.current().hearts === 5);
{
  /* 3.3.2: أندرويد يطلق voiceschanged مرارًا؛ كان كل حدث يعيد رسم النافذة فيرجع تمريرها إلى أعلاها */
  const dlg0 = $(A, '.dialog');
  A.voicesChanged(); A.voicesChanged();
  ok('حدث تغيّر الأصوات بلا تغيّر فعلي لا يعيد رسم بطاقة التذكير (فلا يضيع تمريرها)', $(A, '.dialog') === dlg0 && dlg0.isConnected);
  const saved = A.voiceList.splice(1);
  A.voicesChanged();
  ok('تغيّر توفّر الصوت فعلًا يعيد الرسم والبطاقة باقية مفتوحة', $(A, '.dialog') !== dlg0 && st(A).modal && st(A).modal.type === 'recap');
  A.voiceList.push(...saved); A.voicesChanged();
  const css = fs.readFileSync(path.join(__dirname, '..', 'src', 'style.css'), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '');
  ok('لا خاصية inset في الأنماط (تتجاهلها حاضنات WebView القديمة فتخرج النوافذ عن الشاشة)', !/(^|[;{\s])inset\s*:/.test(css));
  const ovl = (css.match(/\.overlay\s*\{[^}]*\}/) || [''])[0], dlg = (css.match(/\.dialog\s*\{[^}]*\}/) || [''])[0];
  ok('غطاء النافذة يتمرّر احتياطًا، والنافذة تنكمش وتتمرّر داخله', /overflow-y:\s*auto/.test(ovl) && /flex-direction:\s*column/.test(ovl) && /overflow-y:\s*auto/.test(dlg) && /max-height:\s*86vh/.test(dlg));
}
click(A, '[data-act="close-modal"]');
answerCorrect(A); click(A, '[data-act="next"]');
answerCorrect(A); click(A, '[data-act="next"]');
ok('النجوم للإتقان: من الإجابات الصحيحة من أول محاولة فقط، بلا مكافأة إنهاء', st(A).screen === 'done' && st(A).lastDone.stars === 4 && st(A).lastDone.acc === 67,
  JSON.stringify({ stars: st(A).lastDone && st(A).lastDone.stars, acc: st(A).lastDone && st(A).lastDone.acc }));
click(A, '[data-act="done-continue"]');
click(A, nodeSel('lesson', 'l4'));
ok('مرجع الكتاب يظهر على السؤال (مرجع التمرين يتقدّم على مرجع الدرس)', ($(A, '.src-chip') || {}).textContent === 'الْكِتَابُ: ص ٩، تمرين ٢');
ok('بنك الكلمات: الكلمة المشتّتة بين البطاقات، وعدد كلمات الجملة ظاهر', $$(A, '[data-act="wb-add"]').length === 6 && ($(A, '.wb-count') || {}).textContent.indexOf('٥') !== -1);
answerWrong(A);
ok('استعمال الكلمة المشتّتة خطأ، وتأتي فرصة ثانية', A.hook.current().phase === 'retry');
click(A, '[data-act="retry-ex"]');
ok('المحاولة الثانية تبدأ بجملة فارغة', A.hook.current().ui.placed.length === 0);
ok('بنك الكلمات يُحلّ بالترتيب الصحيح', answerCorrect(A));
click(A, '[data-act="next"]');
ok('الجملة الشخصية: مرجع الدرس، والكلمة الأولى مثبّتة، والتعليمات بصيغة المؤنث',
  ($(A, '.src-chip') || {}).textContent === 'الْكِتَابُ: ص ١١' && $$(A, '.order-answer .tile.locked[disabled]').length === 1 &&
  $(A, '.instr').textContent.indexOf('اكْتُبِي عَنْ نَفْسِكِ') !== -1);
ok('الجملة الشخصية تقبل أي بديل صحيح (ten)', answerCorrect(A) && A.hook.current().ui.tiles[A.hook.current().ui.placed[1]] === 'ten');
click(A, '[data-act="next"]');
ok('ترتيب الحوار: أسماء المتكلّمين ظاهرة والسطر الأول مثبّت', $$(A, '.seq-slot').length === 4 &&
  ($(A, '.seq-slot .seq-line.locked') || {}).textContent === 'Jane: Hello Ahmed.' && $$(A, '.seq-bank .seq-line').length === 3);
ok('الحوار يُرتَّب', answerCorrect(A));
click(A, '[data-act="next"]');
click(A, '[data-act="sort-item"][data-i="0"]');
ok('الفرز: البطاقة المختارة تُبرز والصناديق تصبح جاهزة', $(A, '[data-act="sort-item"][data-i="0"]').classList.contains('sel') && $$(A, '.sort-bin.ready').length === 3);
click(A, '.sort-bin-head[data-b="0"]');
ok('ضغط الصندوق يضع البطاقة فيه', A.hook.current().ui.where[0] === 0 && !!$(A, '.sort-bin-body [data-act="sort-item"][data-i="0"]'));
[[1, 1], [2, 2], [3, 2], [4, 2]].forEach(([i, b]) => { click(A, '[data-act="sort-item"][data-i="' + i + '"]'); click(A, '.sort-bin-head[data-b="' + b + '"]'); });
click(A, '[data-act="check"]');
ok('فرز فيه خطأ: فرصة ثانية، والخطأ ظاهر بالأحمر', A.hook.current().phase === 'retry' && $$(A, '.sort-bin .tile.wrong').length === 1);
click(A, '[data-act="retry-ex"]');
ok('في المحاولة الثانية تبقى البطاقات الصحيحة وتعود الخاطئة وحدها', A.hook.current().ui.pool.length === 1 && A.hook.current().ui.pool[0] === 2);
ok('الفرز يُكمَل', answerCorrect(A));
click(A, '[data-act="next"]');
ok('«{name}» في بطاقات الجملة يصبح اسم الطفل', $$(A, '[data-act="wb-add"]').some((b) => b.textContent === 'ليلى.'));
ok('جملة «Hello, my name\'s ليلى.» تُبنى وتُقبل', answerCorrect(A));
click(A, '[data-act="next"]');
ok('درس البناء اكتمل', st(A).screen === 'done');
click(A, '[data-act="done-continue"]');
click(A, nodeSel('review', 'u1'));
ok('المراجعة بلا خطوات تعليم، والتدريب الموجّه فيها يُحاسَب', !!st(A).session && st(A).session.queue.every((r) => !isStepEx(r.ex) && !r.guided));
if (st(A).session) { click(A, '[data-act="ask-exit"]'); click(A, '[data-act="exit-lesson"]'); }
ok('الأنواع العشرة كلها تعمل في المحرّك', TYPES.every((x) => seenTypes.has(x)), 'الناقص: ' + TYPES.filter((x) => !seenTypes.has(x)).join('، '));
ok('لوحة الأرقام مشرقية (١ ٢ ٣)', arabicKeys);
ok('نص القراءة يظهر فوق السؤال بفقراته واتجاهه، ولا يُقرأ آليًّا', passageOk);
ok('الساعة ذات العقارب تُرسم بأرقامها الاثني عشر وبأرقام المادة', clockOk);
ok('ترتيب حروف كلمة فيها حرف مكرر يعمل', lettersOk && seenTypes.has('order'));
ok('الجملة الإنجليزية تُعرض من اليسار إلى اليمين', ltrBlank);
click(A, '[data-act="nav"][data-to="me"]');
click(A, '[data-act="toggle-autoread"]');
ok('تفعيل القراءة بصوت من شاشة «أنا»', prof(A, layla.id).autoRead === true);
openCourse(A, FIX_ID);
const before3 = A.spoken.length;
click(A, nodeSel('lesson', 'l2'));
ok('بعد التفعيل يُقرأ السؤال تلقائيًا بصوت عربي', A.spoken.slice(before3).some((s) => /^ar/.test(s.lang)));
for (let guard = 0; guard < 20 && st(A).screen === 'lesson'; guard++) {
  const c = A.hook.current();
  if (c.ex.type === 'listen_choice') { enSpoken = A.spoken.some((s) => s.lang === 'en-US' && s.text === c.ex.say); break; }
  answerCorrect(A); click(A, '[data-act="next"]');
}
ok('الكلمة الإنجليزية تُنطق بصوت إنجليزي', enSpoken);
click(A, '[data-act="ask-exit"]');
click(A, '[data-act="exit-lesson"]');
switchTo(A);
addProfile(A, { name: 'عمر', gender: 'm', grade: 3, avatar: 'bear' });
openCourse(A, FIX_ID);
ok('تقدّم عمر مستقل عن ليلى (الدرس الأول هو الحالي)', A.hook.pathModel()[0].nodes[0].st === 'current');
click(A, nodeSel('lesson', 'l1'));
ok('التعليمات بصيغة المذكر لعمر', $(A, '.instr').textContent.indexOf('رَتِّبْ') !== -1, $(A, '.instr').textContent);
const sb = A.spoken.length;
click(A, '[data-act="speak"]');
ok('زر السماعة يقرأ عند الطلب', A.spoken.length > sb);
click(A, '[data-act="ask-exit"]');
click(A, '[data-act="exit-lesson"]');
ok('لا أخطاء برمجية في الجهاز الأول حتى الآن', A.errors.length === 0, A.errors.join('\n'));

section('٦ب) النطق عند اللمس في مواد الإنكليزية (٣.٢)');
{
  openCourse(A, ENG_ID);
  click(A, nodeSel('lesson', 'e1'));
  const words = $$(A, '.blank-card .tw');
  ok('كلمات الجملة الإنجليزية قابلة للّمس', words.length === 5 && words[0].getAttribute('data-text') === 'I', words.map((w) => w.getAttribute('data-text')).join(' '));
  let n0 = A.spoken.length;
  click(A, words[words.length - 1]);
  ok('لمس كلمة في الجملة ينطقها وحدها بصوت إنجليزي', A.spoken.length === n0 + 1 && A.spoken[n0].text === 'lab' && A.spoken[n0].lang === 'en-US', JSON.stringify(A.spoken.slice(n0)));
  n0 = A.spoken.length;
  click(A, '.blank-card .card-say');
  ok('زرّ الجملة يقرؤها وحدها (بلا التعليمات العربية)', A.spoken.length === n0 + 1 && /^I have science .* the lab\.$/.test(A.spoken[n0].text) && A.spoken[n0].lang === 'en-US', JSON.stringify(A.spoken.slice(n0)));
  n0 = A.spoken.length;
  click(A, optSel(1));
  ok('اختيار خيار إنجليزي ينطقه', A.spoken.length === n0 + 1 && A.spoken[n0].text === 'on');
  click(A, optSel(0)); click(A, '[data-act="check"]'); click(A, '[data-act="next"]');
  ok('سؤال الاستماع التالي', A.hook.current().ex.id === 'f2');
  n0 = A.spoken.length;
  click(A, optSel(1));
  ok('في سؤال الاستماع لا يُنطق الخيار قبل الإجابة', !A.spoken.slice(n0).some((x) => x.text === 'classroom'));
  click(A, optSel(0)); click(A, '[data-act="check"]'); click(A, '[data-act="next"]');
  const ui = A.hook.current().ui;
  click(A, '[data-act="wb-add"][data-i="' + ui.tiles.indexOf('We') + '"]');
  const ti = ui.tiles.indexOf('play');
  n0 = A.spoken.length;
  click(A, '[data-act="wb-add"][data-i="' + ti + '"]');
  ok('لمس بطاقة كلمة في بناء الجملة ينطقها', A.spoken.length === n0 + 1 && A.spoken[n0].text === 'play');
  answerCorrect(A); click(A, '[data-act="next"]');
  ok('نص القراءة له زرّ يقرؤه، وكلماته تُلمس', !!$(A, '.passage .card-say') && $$(A, '.passage .tw').length === 6 && !!$(A, '.statement .card-say'));
  n0 = A.spoken.length;
  click(A, '.passage .card-say');
  ok('زرّ النص يقرأ النص كله', A.spoken.length === n0 + 1 && A.spoken[n0].text === 'Dan is ten. He likes cats.', JSON.stringify(A.spoken.slice(n0)));
  click(A, '[data-act="ask-exit"]');
  click(A, '[data-act="exit-lesson"]');
  openCourse(A, FIX_ID);
  const curN = A.hook.pathModel().flatMap((m) => m.nodes).find((n) => n.st === 'current' || n.st === 'done');
  click(A, nodeSel(curN.kind, curN.id));
  ok('في غير مواد الإنكليزية لا تتغيّر الشاشة (لا كلمات ملموسة ولا زرّ جملة)', !$(A, '.tw') && !$(A, '.card-say'));
  click(A, '[data-act="ask-exit"]');
  click(A, '[data-act="exit-lesson"]');
}

section('٦ج) وضع الدعم لكل طفل (٣.٣)');
{
  const pid = store(A).activeId;
  ok('وضع الدعم مطفأ في الملف الجديد', prof(A, pid).support === false);
  openCourse(A, ENG_ID);
  click(A, nodeSel('lesson', 'e1'));
  ok('بلا دعم: لا تظهر خطوة الدعم، والتعليمات الأصلية', A.hook.current().ex.id === 'f1' && $(A, '.instr').textContent.indexOf('كَلِمَاتٌ') === -1 && !$(A, '.guided-badge'));
  click(A, '[data-act="ask-exit"]');
  click(A, '[data-act="exit-lesson"]');
  click(A, '[data-act="nav"][data-to="me"]');
  click(A, '[data-act="parent"]');
  const g = A.hook.gate();
  typeInto(A, '#gate-in', String(g.a * g.b));
  click(A, '[data-act="gate-submit"]');
  const rows = $$(A, '[data-act="toggle-support"]');
  const want = store(A).profiles.filter((p) => A.hook.courses().some((c) => c.hasSupport && c.grade === p.grade)).length;
  ok('زرّ «وضع الدعم» يظهر لكل طفل في صفّه مادة فيها دعم، فقط', rows.length === want && want >= 1, rows.length + ' / ' + want);
  click(A, '[data-act="toggle-support"][data-id="' + pid + '"]');
  const saved = Object.keys(A.win.localStorage).map((k) => A.win.localStorage.getItem(k)).join(' ');
  ok('الزرّ يشغّل وضع الدعم لهذا الطفل ويُحفظ', prof(A, pid).support === true && saved.indexOf('"support":true') !== -1);
  click(A, '[data-act="parent-back"]');
  openCourse(A, ENG_ID);
  click(A, nodeSel('lesson', 'e1'));
  ok('بالدعم: بطاقة كلمات الدرس أولًا', A.hook.current().ex.id === 'kw' && $$(A, '.lesson-body').length === 1);
  passStep(A);
  const c1 = A.hook.current();
  ok('بالدعم: تعليمات الدعم وتلميحه، والسؤال موجّه', c1.ex.id === 'f1' && $(A, '.instr').textContent.indexOf('كَلِمَاتٌ') !== -1 &&
    !!$(A, '.guided-badge') && !!$(A, '.hint-box') && st(A).session.queue[st(A).session.pos].guided === true);
  ok('بالدعم: السؤال نفسه بمفتاحه نفسه', c1.ex.answer === 'in' && c1.ex.options.join() === 'in,on,to' && st(A).session.queue[st(A).session.pos].key === ENG_ID + '|e1|f1');
  const h0 = st(A).session.hearts;
  click(A, optSel(1)); click(A, '[data-act="check"]');
  ok('الخطأ في السؤال الموجّه بالدعم لا ينقص القلوب', st(A).session.hearts === h0);
  for (let i = 0; i < 12 && A.hook.current() && A.hook.current().ex.id !== 'r1'; i++) {
    if (A.hook.current().phase === 'retry') { click(A, '[data-act="retry-ex"]'); continue; }
    answerCorrect(A); click(A, '[data-act="next"]');
  }
  ok('بالدعم: بطاقة القاعدة بنصّ الدعم', A.hook.current() && A.hook.current().ex.id === 'r1' && $(A, '.lesson-body').textContent.indexOf('أَيْ دَاخِلَ') !== -1);
  click(A, '[data-act="ask-exit"]');
  click(A, '[data-act="exit-lesson"]');
  const base = A.hook.courses().find((c) => c.id === ENG_ID).units[0].lessons[0].exercises[1];
  ok('العرض بالدعم لا يغيّر السؤال الأصلي (يعود كما هو حين يُطفأ الدعم)', base.id === 'f1' && base.instruction === undefined && !base.guided && !base.hint && !!base.support);
  prof(A, pid).support = false;
}

section('٧) الحفظ والاستعادة');
const raw = A.win.localStorage.getItem(STORE_KEY);
if (PAGE_NS) ok('نسخة «' + PAGE_NS + '» تحفظ في نطاقها ولا تلمس بيانات اللعبة الحقيقية', !A.win.localStorage.getItem('hudhud:v1'));
const B = boot({ storage: raw, name: 'إعادة فتح' });
ok('إعادة فتح اللعبة بلا أخطاء', B.errors.length === 0, B.errors.join('\n'));
const nKids = store(A).profiles.length;
ok('مع عدة أطفال تبدأ بشاشة «من سيتعلّم اليوم؟»', st(B).screen === 'profiles' && $$(B, '[data-act="pick-profile"]').length === nKids);
click(B, '[data-act="pick-profile"][data-id="' + k0.id + '"]');
const k0A = prof(A, k0.id);
const k0B = prof(B, k0.id);
ok('التقدّم والنجوم والملصقات محفوظة كما هي', JSON.stringify(k0A.courses) === JSON.stringify(k0B.courses) && k0A.stars === k0B.stars &&
  Object.keys(k0B.stickers).length === Object.keys(k0A.stickers).length);

section('٨) سلسلة الأيام');
const tomorrow = new Date(Date.now() + 86400000).toISOString();
const C = boot({ storage: raw, now: tomorrow, name: 'اليوم التالي' });
click(C, '[data-act="pick-profile"][data-id="' + layla.id + '"]');
openCourse(C, FIX_ID);
click(C, nodeSel('lesson', 'l1'));
playSession(C);
ok('درس في اليوم التالي يجعل السلسلة يومين', prof(C, layla.id).days.length === 2 && /٢/.test($(C, '.stat-grid .stat:last-child .v').textContent));
const later = new Date(Date.now() + 5 * 86400000).toISOString();
const D = boot({ storage: C.win.localStorage.getItem(STORE_KEY), now: later, name: 'بعد انقطاع' });
click(D, '[data-act="pick-profile"][data-id="' + layla.id + '"]');
ok('بعد انقطاع أيام تعود السلسلة إلى الصفر', /(^|\D)٠(\D|$)/.test($(D, '.stats').textContent));

section('٩) لوحة وليّ الأمر ونقل التقدّم');
click(B, '[data-act="nav"][data-to="me"]');
click(B, '[data-act="parent"]');
ok('لوحة وليّ الأمر محمية بسؤال', st(B).screen === 'gate');
typeInto(B, '#gate-in', '1');
click(B, '[data-act="gate-submit"]');
ok('الإجابة الخاطئة لا تفتح اللوحة', st(B).screen === 'gate' && !!$(B, '.danger'));
const g = B.hook.gate();
typeInto(B, '#gate-in', String(g.a * g.b));
click(B, '[data-act="gate-submit"]');
ok('الإجابة الصحيحة تفتح اللوحة', st(B).screen === 'parent');
ok('اللوحة تفتح على قسم الأطفال وحده (٣.٣)', $$(B, '[data-act="parent-tab"]').length === 3 && $(B, '[aria-selected="true"]').getAttribute('data-tab') === 'kids' &&
  $$(B, '[data-act="edit-profile"]').length === nKids && !$(B, '#pkg-in') && !$(B, '[data-act="export"]') && !$(B, '[data-act="coverage"]'));
click(B, '[data-act="parent-tab"][data-tab="courses"]');
ok('قسم المناهج يعرض كل المواد وإضافة ملف، بلا الأطفال', allCourses.every((c) => $(B, 'main').textContent.indexOf(c.title) !== -1) &&
  !!$(B, '#pkg-in') && !$(B, '[data-act="edit-profile"]'));
const invCourses = B.hook.courses().filter((c) => c.units.some((u) => Array.isArray(u.inventory) && u.inventory.length));
const nRows = $$(B, '[data-act="course-open"]').length;
ok('المواد سطور مطويّة مجمّعة بالصف، والأزرار داخلها (٣.٣.٣)', nRows === allCourses.length && $$(B, '.cgrp').length === new Set(allCourses.map((c) => c.grade)).size &&
  (allCourses.length === 1 || !$(B, '[data-act="course-file"]')) && $(B, '#pkg-in').compareDocumentPosition($(B, '.crows')) === 4);
let covN = 0;
allCourses.forEach((c) => {
  click(B, '[data-act="course-open"][data-id="' + c.id + '"]');
  if ($(B, '[data-act="coverage"][data-id="' + c.id + '"]')) covN++;
});
ok('فتح سطر المادة يُظهر أزرارها، و«التغطية» لكل مادة لها جرد (' + covN + ')', covN === invCourses.length && invCourses.length >= 1 &&
  $$(B, '.crow-wrap.open').length === 1 && !!$(B, '[data-act="course-file"]'));
if (st(B).parent.openCourse !== FIX_ID) click(B, '[data-act="course-open"][data-id="' + FIX_ID + '"]');
click(B, '[data-act="course-file"][data-id="' + FIX_ID + '"]');
ok('رسالة «تنزيل ملفها» تظهر في قسم المناهج نفسه', /ملف المادة|التنزيل/.test(st(B).parent.listMsg || '') && $(B, 'main').textContent.indexOf(st(B).parent.listMsg) !== -1);
click(B, '[data-act="coverage"][data-id="' + FIX_ID + '"]');
const fixInv = B.hook.courses().find((c) => c.id === FIX_ID).units.filter((u) => Array.isArray(u.inventory) && u.inventory.length);
ok('تغطية المادة: ملخّص وسطر لكل وحدة لها جرد', st(B).screen === 'coverage' && $$(B, '[data-act="coverage-unit"]').length === fixInv.length && !!$(B, '.cov-bar'));
click(B, '[data-act="coverage-unit"][data-unit="' + fixInv[0].id + '"]');
ok('شاشة الوحدة تعرض بنود الجرد بحالاتها', st(B).screen === 'coverage' && $$(B, '.cov-item').length === 4 &&
  $$(B, '.cov-item.ok').length === 2 && $$(B, '.cov-item.info').length === 1 && $$(B, '.cov-item.off').length === 1 &&
  $(B, '.cov-item.off').textContent.indexOf('نَشَاطُ رَسْمٍ') !== -1);
click(B, '[data-act="cov-filter"][data-f="excluded"]');
ok('الضغط على «مستبعد» يعرض المستبعد وحده', $$(B, '.cov-item').length === 1 && !!$(B, '.cov-item.off'));
click(B, '[data-act="cov-filter"][data-f="excluded"]');
ok('الضغط ثانيةً يعيد كل البنود', $$(B, '.cov-item').length === 4);
click(B, '[data-act="coverage-back"]');
ok('الرجوع من الوحدة إلى تغطية المادة', st(B).screen === 'coverage' && !!$(B, '[data-act="coverage-unit"]'));
click(B, '[data-act="coverage-back"]');
ok('الرجوع من التغطية إلى قسم المناهج نفسه، والمادة مفتوحة', st(B).screen === 'parent' && $(B, '[aria-selected="true"]').getAttribute('data-tab') === 'courses' &&
  !!$(B, '[data-act="coverage"][data-id="' + FIX_ID + '"]'));
click(B, '[data-act="parent-tab"][data-tab="copy"]');
click(B, '[data-act="export"]');
const code = ($(B, '#code-out') || {}).value || '';
ok('رمز النقل يُنشأ من قسم النسخ والنقل', code.indexOf('HUD1:') === 0 && code.length > 40);
click(B, '[data-act="parent-tab"][data-tab="kids"]');
const E = boot({ name: 'جهاز جديد' });
click(E, '[data-act="add-profile"]');
click(E, '[data-act="cancel-form"]');
ok('الإلغاء من الترحيب يعود إلى الترحيب', st(E).screen === 'welcome');
addProfile(E, { name: 'تجربة', gender: 'm', grade: 1, avatar: 'cat' });
click(E, '[data-act="nav"][data-to="me"]');
click(E, '[data-act="parent"]');
typeInto(E, '#gate-in', String(E.hook.gate().a * E.hook.gate().b));
click(E, '[data-act="gate-submit"]');
click(E, '[data-act="parent-tab"][data-tab="copy"]');
typeInto(E, '#code-in', 'رمز خاطئ');
click(E, '[data-act="import"]');
ok('الرمز الخاطئ يُرفض برسالة واضحة', !st(E).modal && $(E, 'main').textContent.indexOf('الرمز غير صالح') !== -1);
typeInto(E, '#code-in', code);
click(E, '[data-act="import"]');
ok('الرمز الصحيح يطلب تأكيد الاستيراد', st(E).modal && st(E).modal.type === 'import');
click(E, '[data-act="confirm-import"]');
ok('الاستيراد ينقل كل الأطفال بتقدّمهم', store(E).profiles.length === nKids && prof(E, k0.id).stars === k0B.stars);
const omarId = store(B).profiles.find((p) => p.name === 'عمر').id;
click(B, '[data-act="toggle-unlock"][data-id="' + omarId + '"]');
ok('فتح كل الدروس لطفل من اللوحة', prof(B, omarId).unlockAll === true);
click(B, '[data-act="ask-delete"][data-id="' + omarId + '"]');
click(B, '[data-act="confirm-delete"]');
ok('حذف ملف بعد التأكيد', store(B).profiles.length === nKids - 1);
click(B, '[data-act="parent-back"]');
ok('الرجوع من اللوحة', st(B).screen === 'me');

section('١٠) جهاز بلا أصوات');
const F = boot({ storage: raw, voices: 'none', name: 'بلا أصوات' });
click(F, '[data-act="pick-profile"][data-id="' + layla.id + '"]');
openCourse(F, FIX_ID);
click(F, nodeSel('lesson', 'l2'));
for (let guard = 0; guard < 20 && F.hook.current().ex.type !== 'picture_choice'; guard++) { answerCorrect(F); click(F, '[data-act="next"]'); }
ok('لا يظهر زر سماعة إذا لم يوجد صوت', !$(F, '[data-act="speak"]') && !$(F, '[data-act="say"]'));
ok('تمرين الاستماع يتحوّل إلى قراءة للكلمة', !!$(F, '.say-card') && $(F, '.say-card').textContent.indexOf('fish') !== -1 &&
  $(F, '.instr').textContent.indexOf('اقْرَئِي') !== -1);
click(F, '[data-act="ask-exit"]');
click(F, '[data-act="exit-lesson"]');
click(F, '[data-act="nav"][data-to="me"]');
ok('شاشة «أنا» تنبّه لغياب الصوت العربي', $(F, 'main').textContent.indexOf('لا يوجد صوت عربي') !== -1);

section('١١) نظافة التشغيل');
[A, B, C, D, E, F].forEach((t) => ok('لا أخطاء برمجية في «' + t.name + '»', t.errors.length === 0, t.errors.join('\n')));
ok('في كل شاشة: لا نصوص تالفة، ولا أزرار بلا اسم، ولا معرّفات مكررة', sanityFails === 0);

console.log('\n' + '='.repeat(56));
if (failures === 0) {
  console.log('🎉 نجحت كل الاختبارات (' + passes + ' فحصًا، ' + realCourses.length + ' منهاج، ' + totalEx + ' تمرينًا).');
  process.exit(0);
}
console.log('⚠️  فشل ' + failures + ' من ' + (passes + failures) + ' فحصًا. لا تُسلَّم اللعبة قبل إصلاحها.');
process.exit(1);
