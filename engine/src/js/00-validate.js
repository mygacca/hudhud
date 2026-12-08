/* مدقّق حِزم المنهاج: يعمل داخل المحرّك (عند إضافة مادة من لوحة وليّ الأمر) وفي Node (tools/validate.js).
   القاعدة: أي خطأ هنا يمنع الإضافة، لأن خطأً في مفتاح إجابة يعلّم الطفل معلومة خاطئة. */
var HudValidate = (function () {
  'use strict';
  const SUBJECTS = ['arabic', 'english', 'math', 'science', 'social', 'islamic'];
  const TYPES = ['multiple_choice', 'true_false', 'fill_blank', 'matching', 'classify', 'find_error',
    'picture_choice', 'order', 'number_input', 'listen_choice', 'word_bank', 'sequence', 'sort'];
  const STEP_TYPES = ['tell', 'show'];
  const ID_RE = /^[A-Za-z0-9_-]+$/;
  const PACK_ID_RE = /^[a-z0-9][a-z0-9-]*$/;

  function validateCore(pack, picNames) {
    const errors = [];
    const warnings = [];
    const pics = new Set(picNames || []);
    const err = (where, msg) => errors.push(where + ': ' + msg);
    const warn = (where, msg) => warnings.push(where + ': ' + msg);

    const isStr = (v) => typeof v === 'string' && v.trim().length > 0;
    const checkText = (where, v, field, optional) => {
      if (v === undefined && optional) return;
      if (!isStr(v)) { err(where, 'الحقل «' + field + '» نص فارغ أو مفقود'); return; }
      const opens = (v.match(/\[\[/g) || []).length;
      const closes = (v.match(/\]\]/g) || []).length;
      if (opens !== closes) err(where, 'صيغة [[مذكر|مؤنث]] غير مكتملة في «' + field + '»');
      const groups = v.match(/\[\[[^\]]*\]\]/g) || [];
      groups.forEach((g) => { if ((g.match(/\|/g) || []).length !== 1) err(where, 'صيغة التذكير/التأنيث يجب أن تحوي «|» واحدة: ' + g); });
      if (/TODO|\?\?\?|undefined|NaN/.test(v)) err(where, 'نص مؤقت أو تالف في «' + field + '»: ' + v);
      if (/<[^\s<>][^<>]*[^\s<>]>/.test(v)) err(where, 'نص بين أقواس < > (مكان مؤقت أو وسم) في «' + field + '»: ' + v);
    };
    const checkOptions = (where, list, field, min, max) => {
      if (!Array.isArray(list)) { err(where, '«' + field + '» يجب أن تكون مصفوفة'); return false; }
      if (list.length < min || list.length > max) err(where, '«' + field + '» يجب أن تحوي بين ' + min + ' و' + max + ' عناصر (فيها ' + list.length + ')');
      list.forEach((o, i) => checkText(where, o, field + '[' + i + ']'));
      const seen = new Set();
      list.forEach((o) => {
        const k = String(o).trim();
        if (seen.has(k)) err(where, 'خيار مكرر في «' + field + '»: ' + k);
        seen.add(k);
      });
      return true;
    };
    const checkIndex = (where, v, len, field) => {
      if (!Number.isInteger(v) || v < 0 || v >= len) err(where, '«' + field + '» يجب أن يكون رقمًا صحيحًا بين 0 و' + (len - 1) + ' (القيمة: ' + v + ')');
    };
    const checkPic = (where, name, field) => {
      if (name === undefined) return;
      if (!pics.has(name)) err(where, 'صورة غير موجودة في المكتبة «' + field + '»: ' + name + ' (المتاح: ' + Array.from(pics).join('، ') + ')');
    };

    const P = 'الحزمة ' + (pack && pack.id || '؟');
    if (!pack || typeof pack !== 'object') { err(P, 'ليست كائن JSON'); return { errors, warnings }; }
    if (pack.format !== 1) warn(P, 'الحقل format يجب أن يكون 1');
    if (!isStr(pack.id) || !PACK_ID_RE.test(pack.id)) err(P, 'المعرّف id يجب أن يكون حروفًا إنجليزية صغيرة وأرقامًا وشرطات');
    if (!SUBJECTS.includes(pack.subject)) err(P, 'subject يجب أن يكون واحدًا من: ' + SUBJECTS.join('، '));
    if (!Number.isInteger(pack.grade) || pack.grade < 1 || pack.grade > 6) err(P, 'grade يجب أن يكون من 1 إلى 6');
    checkText(P, pack.title, 'title', true);
    if (pack.digits !== undefined && !['arabic', 'latin'].includes(pack.digits)) err(P, 'digits يجب أن يكون arabic أو latin');
    if (pack.sample !== undefined && typeof pack.sample !== 'boolean') err(P, 'sample يجب أن يكون true أو false');
    if (!Array.isArray(pack.units) || !pack.units.length) { err(P, 'لا توجد وحدات'); return { errors, warnings }; }

    const unitIds = new Set();
    const lessonIds = new Set();
    let exCount = 0;
    let stepCount = 0;
    const coverage = [];
    const info = [];
    /* خطوات التعليم: tell (بطاقة قاعدة) و show (مثال محلول خطوة خطوة) */
    const checkPairs = (where, list, field, min, max) => {
      if (!Array.isArray(list) || list.length < min || list.length > max) { err(where, field + ' يجب أن تحوي من ' + min + ' إلى ' + max + ' عناصر'); return; }
      list.forEach((row, ri) => {
        if (typeof row === 'string' && field === 'examples') { checkText(where, row, field + '[' + ri + ']'); return; }
        if (!Array.isArray(row) || row.length !== 2) { err(where, field + '[' + ri + '] يجب أن يكون [نص، شرح]'); return; }
        row.forEach((cell, ci) => checkText(where, cell, field + '[' + ri + '][' + ci + ']'));
      });
    };
    const checkWarn = (where, w) => {
      if (w === undefined) return;
      if (!w || typeof w !== 'object') { err(where, 'warn يجب أن يكون {right, wrong}'); return; }
      checkText(where, w.right, 'warn.right');
      checkText(where, w.wrong, 'warn.wrong');
      checkText(where, w.note, 'warn.note', true);
    };
    const checkSvg = (where, v, name) => {
      if (typeof v !== 'string' || !/^\s*<svg[\s>]/i.test(v)) err(where, name + ' يجب أن يبدأ بوسم <svg');
      else if (/<script|\son[a-z]+\s*=|javascript:|<foreignObject|<iframe/i.test(v)) err(where, name + ' يحوي محتوى غير مسموح (سكربت أو أحداث)');
      else if (v.length > 60000) err(where, name + ' أطول من ٦٠ ألف حرف');
    };
    const checkStep = (where, st) => {
      checkText(where, st.title, 'title');
      if (st.svg !== undefined) checkSvg(where, st.svg, 'svg');
      checkText(where, st.src, 'src', true);
      if (st.type === 'tell') {
        if (st.kind !== undefined && !['rule', 'words', 'scene', 'reading'].includes(st.kind)) err(where, 'kind يجب أن يكون rule أو words أو scene أو reading');
        checkText(where, st.text, 'text', true);
        if (st.table !== undefined) checkPairs(where, st.table, 'table', 1, 10);
        if (st.examples !== undefined) checkPairs(where, st.examples, 'examples', 1, 6);
        if (st.text === undefined && st.table === undefined && st.examples === undefined) err(where, 'بطاقة القاعدة فارغة: يلزم text أو table أو examples');
      } else {
        checkPairs(where, st.steps, 'steps', 2, 6);
      }
      checkWarn(where, st.warn);
    };
    pack.units.forEach((u, ui) => {
      const U = P + ' › الوحدة ' + (ui + 1) + (u && u.id ? ' (' + u.id + ')' : '');
      if (!u || typeof u !== 'object') { err(U, 'ليست كائنًا'); return; }
      if (!isStr(u.id) || !ID_RE.test(u.id)) err(U, 'معرّف الوحدة غير صالح');
      else if (unitIds.has(u.id)) err(U, 'معرّف وحدة مكرر');
      unitIds.add(u.id);
      checkText(U, u.title, 'title');
      checkText(U, u.label, 'label', true);
      if (u.guide !== undefined) {
        /* دليل الوحدة: نص، أو {h} عنوان، أو {p} فقرة، أو {tip} تنبيه، أو {words: [[كلمة، معناها]]}، أو {ex: [جملة أو [جملة، ترجمتها]]} */
        if (!Array.isArray(u.guide)) err(U, 'guide يجب أن تكون مصفوفة');
        else u.guide.forEach((g, gi) => {
          const G = 'guide[' + gi + ']';
          if (typeof g === 'string') { checkText(U, g, G); return; }
          if (!g || typeof g !== 'object' || Array.isArray(g)) { err(U, G + ' يجب أن يكون نصًا أو كائنًا'); return; }
          const keys = Object.keys(g);
          if (keys.includes('svg')) {
            /* صورة في الدليل: {svg: "<svg…>", cap: "شرحها"} */
            if (keys.some((k) => k !== 'svg' && k !== 'cap')) { err(U, G + ': الصورة تقبل svg وcap فقط'); return; }
            checkSvg(U, g.svg, G + '.svg');
            if (g.cap !== undefined) checkText(U, g.cap, G + '.cap');
            return;
          }
          if (keys.length !== 1 || !['h', 'p', 'tip', 'words', 'ex'].includes(keys[0])) {
            err(U, G + ' يجب أن يحوي مفتاحًا واحدًا من: h، p، tip، words، ex، أو صورة {svg, cap}'); return;
          }
          const k = keys[0], v = g[k];
          if (k === 'h' || k === 'p' || k === 'tip') { checkText(U, v, G + '.' + k); return; }
          if (!Array.isArray(v) || !v.length) { err(U, G + '.' + k + ' يجب أن تكون مصفوفة غير فارغة'); return; }
          v.forEach((row, ri) => {
            const R = G + '.' + k + '[' + ri + ']';
            if (k === 'words' && !(Array.isArray(row) && row.length === 2)) { err(U, R + ' يجب أن يكون [الكلمة، معناها]'); return; }
            if (k === 'ex' && !(typeof row === 'string' || (Array.isArray(row) && row.length === 2))) { err(U, R + ' يجب أن يكون جملة أو [جملة، ترجمتها]'); return; }
            (Array.isArray(row) ? row : [row]).forEach((cell, ci) => checkText(U, cell, R + '[' + ci + ']'));
          });
        });
      }
      if (u.sticker !== undefined) {
        if (!u.sticker || typeof u.sticker !== 'object') err(U, 'sticker يجب أن يكون كائنًا {title, pic}');
        else { checkText(U, u.sticker.title, 'sticker.title'); checkPic(U, u.sticker.pic, 'sticker.pic'); }
      }
      /* جرد الكتاب: كل بند {id: "p10.6.s3", text, present?: "سبب", excluded?: "سبب"} */
      const inv = new Map();
      if (u.inventory !== undefined) {
        if (!Array.isArray(u.inventory)) err(U, 'inventory يجب أن تكون مصفوفة');
        else u.inventory.forEach((it, ii) => {
          const I = U + ' › الجرد ' + (ii + 1);
          if (!it || typeof it !== 'object') { err(I, 'البند يجب أن يكون كائنًا'); return; }
          if (!isStr(it.id) || !/^p\d+(\.[A-Za-z0-9]+)+$/.test(it.id)) err(I, 'معرّف البند يجب أن يكون مثل p10.6.s3 (الصفحة.التمرين.البند)');
          else if (inv.has(it.id)) err(I, 'معرّف بند مكرر: ' + it.id);
          checkText(I, it.text, 'text');
          checkText(I, it.present, 'present', true);
          checkText(I, it.excluded, 'excluded', true);
          if (it.present && it.excluded) err(I, 'البند لا يكون معروضًا ومستبعدًا معًا: ' + it.id);
          inv.set(it.id, it);
        });
      }
      const coveredQ = new Map();
      const coveredStep = new Set();
      if (!Array.isArray(u.lessons) || !u.lessons.length) { warn(U, 'وحدة بلا دروس'); return; }
      const closeUnit = () => {
        if (!inv.size) { if (!pack.sample) info.push(U + ': لا جرد لهذه الوحدة بعد'); return; }
        let p = 0, pr = 0, ex = 0;
        inv.forEach((it, id) => {
          if (coveredQ.has(id)) { p++; if (it.excluded) warn(U, 'البند ' + id + ' مستبعد مع أن سؤالًا يغطّيه'); }
          else if (it.present || coveredStep.has(id)) pr++;
          else if (it.excluded) ex++;
          else err(U, 'بند غير مغطّى: ' + id + ' «' + it.text + '» (يلزم سؤال يغطّيه، أو present، أو excluded بسبب)');
        });
        coverage.push({ unit: u.id, total: inv.size, practised: p, presented: pr, excluded: ex });
      };
      u.lessons.forEach((l, li) => {
        const L = U + ' › الدرس ' + (li + 1) + (l && l.id ? ' (' + l.id + ')' : '');
        if (!l || typeof l !== 'object') { err(L, 'ليس كائنًا'); return; }
        if (!isStr(l.id) || !ID_RE.test(l.id)) err(L, 'معرّف الدرس غير صالح');
        else if (lessonIds.has(l.id)) err(L, 'معرّف درس مكرر في الحزمة');
        lessonIds.add(l.id);
        checkText(L, l.title, 'title');
        checkText(L, l.src, 'src', true);
        if (!Array.isArray(l.exercises) || !l.exercises.length) { err(L, 'درس بلا تمارين'); return; }
        const scoredN = l.exercises.filter((ex) => ex && !STEP_TYPES.includes(ex.type)).length;
        if (!scoredN) err(L, 'درس بلا أسئلة (فيه خطوات تعليم فقط)');
        else if (scoredN < 4) warn(L, 'عدد الأسئلة أقل من 4');
        const exIds = new Set();
        const tellIds = new Set(l.exercises.filter((ex) => ex && ex.type === 'tell').map((ex) => ex.id));
        l.exercises.forEach((ex, ei) => {
          const E = L + ' › البند ' + (ei + 1) + (ex && ex.id ? ' (' + ex.id + ')' : '');
          if (!ex || typeof ex !== 'object') { err(E, 'ليس كائنًا'); return; }
          if (!isStr(ex.id) || !ID_RE.test(ex.id)) err(E, 'معرّف غير صالح');
          else if (exIds.has(ex.id)) err(E, 'معرّف مكرر في الدرس');
          exIds.add(ex.id);
          if (ex.covers !== undefined) {
            if (!Array.isArray(ex.covers) || !ex.covers.length) err(E, 'covers يجب أن تكون مصفوفة معرّفات من جرد الوحدة');
            else if (!inv.size) err(E, 'covers بلا جرد للوحدة (inventory)');
            else ex.covers.forEach((cid) => {
              if (!inv.has(cid)) err(E, 'covers يشير إلى بند غير موجود في الجرد: ' + cid);
              else if (STEP_TYPES.includes(ex.type)) coveredStep.add(cid);
              else coveredQ.set(cid, (coveredQ.get(cid) || []).concat(ex.id));
            });
          }
          if (STEP_TYPES.includes(ex.type)) { checkStep(E, ex); stepCount++; return; }
          exCount++;
          if (!TYPES.includes(ex.type)) { err(E, 'نوع غير معروف: ' + ex.type); return; }
          if (ex.guided !== undefined && typeof ex.guided !== 'boolean') err(E, 'guided يجب أن يكون true أو false');
          if (ex.guided && ex.hint === undefined) warn(E, 'تمرين موجّه بلا تلميح hint');
          ['hint', 'bridge', 'src'].forEach((f) => checkText(E, ex[f], f, true));
          if (ex.personal !== undefined && typeof ex.personal !== 'boolean') err(E, 'personal يجب أن يكون true أو false');
          if (ex.personal && ex.type !== 'word_bank') warn(E, 'personal مدعوم في word_bank فقط');
          if (ex.recap !== undefined && !tellIds.has(ex.recap)) err(E, 'recap يشير إلى بطاقة قاعدة غير موجودة في الدرس: ' + ex.recap);
          ['explain', 'instruction', 'speak', 'passage'].forEach((f) => checkText(E, ex[f], f, true));
          if (ex.clock !== undefined && !/^([1-9]|1[0-2]):[0-5]\d$/.test(String(ex.clock))) err(E, 'clock يجب أن يكون وقتًا بصيغة h:mm من 1:00 إلى 12:59 (القيمة: ' + ex.clock + ')');
          checkPic(E, ex.pic, 'pic');
          if (ex.svg !== undefined) {
            checkSvg(E, ex.svg, 'svg');
          }
          if (ex.quran !== undefined && typeof ex.quran !== 'boolean') err(E, 'quran يجب أن يكون true أو false');
          if (ex.quran && (ex.type === 'find_error' || ex.type === 'true_false')) {
            err(E, 'لا يجوز استخدام آية قرآنية في «' + ex.type + '» لأنه يعرض الآية بصيغة محرّفة');
          }
          if (ex.lang !== undefined && !['ar', 'en'].includes(ex.lang)) err(E, 'lang يجب أن يكون ar أو en');
          switch (ex.type) {
            case 'multiple_choice':
              checkText(E, ex.question, 'question');
              if (checkOptions(E, ex.options, 'options', 2, 4)) checkIndex(E, ex.answer, ex.options.length, 'answer');
              break;
            case 'true_false':
              checkText(E, ex.statement, 'statement');
              if (typeof ex.answer !== 'boolean') err(E, 'answer يجب أن يكون true أو false');
              break;
            case 'fill_blank':
              checkText(E, ex.sentence, 'sentence');
              if (isStr(ex.sentence) && (ex.sentence.match(/___/g) || []).length !== 1) err(E, 'الجملة يجب أن تحوي فراغًا واحدًا ___ بالضبط');
              if (checkOptions(E, ex.options, 'options', 2, 4) && !ex.options.includes(ex.answer)) err(E, 'الإجابة answer ليست ضمن الخيارات حرفيًا');
              break;
            case 'matching':
              if (!Array.isArray(ex.pairs) || ex.pairs.length < 2 || ex.pairs.length > 6) { err(E, 'pairs يجب أن تحوي من 2 إلى 6 أزواج'); break; }
              ex.pairs.forEach((pr, pi) => {
                if (!Array.isArray(pr) || pr.length !== 2) err(E, 'الزوج ' + (pi + 1) + ' يجب أن يكون [يمين، يسار]');
                else { checkText(E, pr[0], 'pairs[' + pi + '][0]'); checkText(E, pr[1], 'pairs[' + pi + '][1]'); }
              });
              ['0', '1'].forEach((side) => {
                const seen = new Set();
                ex.pairs.forEach((pr) => { if (Array.isArray(pr)) { const k = String(pr[side]).trim(); if (seen.has(k)) err(E, 'عنصر مكرر في أزواج التوصيل: ' + k); seen.add(k); } });
              });
              if (ex.pics !== undefined) {
                if (!Array.isArray(ex.pics) || ex.pics.length !== ex.pairs.length) err(E, 'pics يجب أن تكون بطول pairs نفسه');
                else ex.pics.forEach((pn, pi) => checkPic(E, pn, 'pics[' + pi + ']'));
              }
              break;
            case 'classify':
              checkText(E, ex.item, 'item');
              if (checkOptions(E, ex.categories, 'categories', 2, 4) && !ex.categories.includes(ex.answer)) err(E, 'answer ليست ضمن المجموعات');
              break;
            case 'find_error':
              if (!Array.isArray(ex.words) || ex.words.length < 2) { err(E, 'words يجب أن تحوي كلمتين على الأقل'); break; }
              ex.words.forEach((w, wi) => checkText(E, w, 'words[' + wi + ']'));
              checkIndex(E, ex.errorIndex, ex.words.length, 'errorIndex');
              checkText(E, ex.correction, 'correction');
              if (isStr(ex.correction) && ex.words[ex.errorIndex] === ex.correction) err(E, 'التصحيح مطابق للكلمة الخاطئة');
              break;
            case 'picture_choice':
              if (ex.question === undefined && ex.say === undefined) err(E, 'يلزم question أو say');
              checkText(E, ex.question, 'question', true);
              checkText(E, ex.say, 'say', true);
              if (!Array.isArray(ex.options) || ex.options.length < 2 || ex.options.length > 4) { err(E, 'options يجب أن تحوي من 2 إلى 4 صور'); break; }
              ex.options.forEach((o, oi) => {
                if (!o || typeof o !== 'object') { err(E, 'الخيار ' + (oi + 1) + ' يجب أن يكون {pic, label}'); return; }
                if (!o.pic) err(E, 'الخيار ' + (oi + 1) + ' بلا صورة');
                else checkPic(E, o.pic, 'options[' + oi + '].pic');
                checkText(E, o.label, 'options[' + oi + '].label');
              });
              if (new Set(ex.options.map((o) => o && o.pic)).size !== ex.options.length) err(E, 'صورة مكررة بين الخيارات');
              checkIndex(E, ex.answer, ex.options.length, 'answer');
              break;
            case 'order':
              checkText(E, ex.prompt, 'prompt', true);
              /* الترتيب الصحيح هو ترتيب items نفسه؛ التكرار مسموح هنا (حروف كلمة مثل e في eyes) */
              if (!Array.isArray(ex.items) || ex.items.length < 2 || ex.items.length > 8) err(E, 'items يجب أن تحوي من 2 إلى 8 بطاقات');
              else ex.items.forEach((it, ii) => checkText(E, it, 'items[' + ii + ']'));
              if (ex.joiner !== undefined && typeof ex.joiner !== 'string') err(E, 'joiner يجب أن يكون نصًا');
              break;
            case 'number_input':
              checkText(E, ex.question, 'question');
              if (!Number.isInteger(ex.answer) || ex.answer < 0 || ex.answer > 9999) err(E, 'answer يجب أن يكون عددًا صحيحًا من 0 إلى 9999');
              if (ex.count !== undefined) {
                if (!ex.count || typeof ex.count !== 'object') err(E, 'count يجب أن يكون {pic, n}');
                else {
                  checkPic(E, ex.count.pic, 'count.pic');
                  if (!Number.isInteger(ex.count.n) || ex.count.n < 1 || ex.count.n > 20) err(E, 'count.n يجب أن يكون من 1 إلى 20');
                }
              }
              break;
            case 'word_bank': {
              checkText(E, ex.prompt, 'prompt', true);
              if (!Array.isArray(ex.answer) || ex.answer.length < 2 || ex.answer.length > 10) { err(E, 'answer يجب أن تحوي من 2 إلى 10 خانات بالترتيب الصحيح'); break; }
              ex.answer.forEach((slot, si) => {
                if (Array.isArray(slot)) {
                  if (!ex.personal) err(E, 'الخانة ' + (si + 1) + ' فيها بدائل، وهذا للجمل الشخصية فقط (personal: true)');
                  if (slot.length < 2) err(E, 'البدائل في الخانة ' + (si + 1) + ' يجب أن تكون اثنين على الأقل');
                  slot.forEach((w, wi) => checkText(E, w, 'answer[' + si + '][' + wi + ']'));
                } else checkText(E, slot, 'answer[' + si + ']');
              });
              if (ex.extra !== undefined) {
                if (!Array.isArray(ex.extra) || ex.extra.length > 3) err(E, 'extra يجب أن تكون مصفوفة من كلمة إلى ثلاث كلمات مشتّتة');
                else ex.extra.forEach((w, wi) => checkText(E, w, 'extra[' + wi + ']'));
              }
              if (ex.given !== undefined) {
                if (!Number.isInteger(ex.given) || ex.given < 0 || ex.given >= ex.answer.length) err(E, 'given يجب أن يكون أقل من عدد الخانات');
                else ex.answer.slice(0, ex.given).forEach((slot, si) => { if (Array.isArray(slot)) err(E, 'الخانة المثبّتة ' + (si + 1) + ' لا تكون بدائل'); });
              }
              if (ex.joiner !== undefined && typeof ex.joiner !== 'string') err(E, 'joiner يجب أن يكون نصًا');
              break;
            }
            case 'sequence': {
              checkText(E, ex.prompt, 'prompt', true);
              if (!Array.isArray(ex.lines) || ex.lines.length < 3 || ex.lines.length > 8) { err(E, 'lines يجب أن تحوي من 3 إلى 8 أسطر بالترتيب الصحيح'); break; }
              const seenL = new Set();
              ex.lines.forEach((ln, li) => {
                if (!ln || typeof ln !== 'object') { err(E, 'السطر ' + (li + 1) + ' يجب أن يكون {speaker, text}'); return; }
                checkText(E, ln.speaker, 'lines[' + li + '].speaker');
                checkText(E, ln.text, 'lines[' + li + '].text');
                if (seenL.has(ln.text)) err(E, 'سطر مكرر: ' + ln.text);
                seenL.add(ln.text);
              });
              if (ex.given !== undefined && (!Number.isInteger(ex.given) || ex.given < 0 || ex.given > ex.lines.length - 2)) err(E, 'given يجب أن يترك سطرين على الأقل للترتيب');
              break;
            }
            case 'sort': {
              checkText(E, ex.prompt, 'prompt', true);
              if (!checkOptions(E, ex.bins, 'bins', 2, 3)) break;
              if (!Array.isArray(ex.items) || ex.items.length < 3 || ex.items.length > 10) { err(E, 'items يجب أن تحوي من 3 إلى 10 بطاقات'); break; }
              const seenI = new Set();
              ex.items.forEach((it, ii) => {
                if (!it || typeof it !== 'object') { err(E, 'البطاقة ' + (ii + 1) + ' يجب أن تكون {text, bin}'); return; }
                checkText(E, it.text, 'items[' + ii + '].text');
                if (!ex.bins.includes(it.bin)) err(E, 'صندوق البطاقة «' + it.text + '» ليس ضمن bins');
                if (seenI.has(it.text)) err(E, 'بطاقة مكررة: ' + it.text);
                seenI.add(it.text);
              });
              ex.bins.forEach((b) => { if (!ex.items.some((it) => it && it.bin === b)) warn(E, 'صندوق بلا بطاقات: ' + b); });
              break;
            }
            case 'listen_choice':
              checkText(E, ex.say, 'say');
              checkText(E, ex.question, 'question', true);
              if (checkOptions(E, ex.options, 'options', 2, 4)) checkIndex(E, ex.answer, ex.options.length, 'answer');
              break;
          }
        });
      });
      closeUnit();
    });
    if (!exCount) err(P, 'لا توجد تمارين في الحزمة كلها');
    return { errors, warnings, info, coverage, exercises: exCount, steps: stepCount, lessons: lessonIds.size };
  }

  /* طبقة الدعم (وضع الدعم لكل طفل): support = نصوص بديلة للسؤال أو بطاقة القاعدة، وsupportOnly = خطوة تظهر في وضع الدعم فقط.
     الحزمة تُدقَّق مرتين: كما يراها الطفل العادي، وكما يراها طفل الدعم. ولا تغيّر الطبقة سؤالًا ولا مفتاحًا ولا تغطية. */
  const SUP_Q = ['instruction', 'bridge', 'hint', 'explain', 'guided'];
  const SUP_TELL = ['title', 'text', 'table', 'examples'];
  const eachEx = (pack, fn) => (pack.units || []).forEach((u) => u && Array.isArray(u.lessons) && u.lessons.forEach((l) =>
    l && Array.isArray(l.exercises) && l.exercises.forEach((ex) => { if (ex && typeof ex === 'object') fn(ex, l, u); })));
  function view(pack, sup) {
    const o = Object.assign({}, pack);
    o.units = pack.units.map((u) => {
      if (!u || typeof u !== 'object' || !Array.isArray(u.lessons)) return u;
      return Object.assign({}, u, { lessons: u.lessons.map((l) => {
        if (!l || typeof l !== 'object' || !Array.isArray(l.exercises)) return l;
        const list = l.exercises.filter((ex) => sup || !(ex && ex.supportOnly)).map((ex) => {
          if (!ex || typeof ex !== 'object') return ex;
          const v = Object.assign({}, ex);
          delete v.support; delete v.supportOnly;
          if (sup && ex.support && typeof ex.support === 'object') Object.assign(v, ex.support);
          return v;
        });
        return Object.assign({}, l, { exercises: list });
      }) });
    });
    return o;
  }
  function validatePack(pack, picNames) {
    if (!pack || typeof pack !== 'object' || !Array.isArray(pack.units)) return validateCore(pack, picNames);
    const pre = [];
    let overlays = 0, extra = 0;
    eachEx(pack, (ex, l, u) => {
      const E = 'الحزمة ' + (pack.id || '؟') + ' › ' + (u.id || '؟') + ' › ' + (l.id || '؟') + ' › ' + (ex.id || '؟');
      const step = STEP_TYPES.includes(ex.type);
      if (ex.support !== undefined) {
        overlays++;
        if (!ex.support || typeof ex.support !== 'object' || Array.isArray(ex.support)) pre.push(E + ': support يجب أن يكون كائنًا');
        else {
          const allowed = ex.type === 'tell' ? SUP_TELL : step ? [] : SUP_Q;
          Object.keys(ex.support).forEach((k) => {
            if (!allowed.includes(k)) pre.push(E + ': support لا يقبل «' + k + '» (المسموح هنا: ' + (allowed.join('، ') || 'لا شيء') + ')');
            else if (ex.support[k] === null || ex.support[k] === undefined) pre.push(E + ': support.' + k + ' فارغ');
          });
        }
      }
      if (ex.supportOnly !== undefined) {
        extra++;
        if (ex.supportOnly !== true) pre.push(E + ': supportOnly يكون true أو يُحذف');
        if (!step) pre.push(E + ': supportOnly للخطوات فقط (tell أو show)، فالأسئلة واحدة في الوضعين');
        if (ex.covers !== undefined) pre.push(E + ': خطوة الدعم لا تغطّي بنود الجرد، فالتغطية واحدة في الوضعين');
        if (ex.support !== undefined) pre.push(E + ': خطوة الدعم تُكتب كاملة بلا support');
      }
    });
    const r = validateCore(view(pack, false), picNames);
    r.errors = pre.concat(r.errors);
    if (overlays || extra) {
      const s = validateCore(view(pack, true), picNames);
      s.errors.forEach((e) => { if (!r.errors.includes(e)) r.errors.push('وضع الدعم: ' + e); });
      s.warnings.forEach((w) => { if (!r.warnings.includes(w)) r.warnings.push('وضع الدعم: ' + w); });
      r.support = { overlays: overlays, steps: extra };
    }
    return r;
  }

  return { validatePack: validatePack, supportView: view, TYPES: TYPES, SUBJECTS: SUBJECTS };
})();
if (typeof module !== 'undefined' && module.exports) module.exports = HudValidate;
