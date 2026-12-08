/* ============================================================
   مشغّل الدروس: الجلسة، أنواع التمارين العشرة، التصحيح، النهاية
   ============================================================ */

var CORRECT_LINES = ['رَائِعٌ!', '[[أَحْسَنْتَ|أَحْسَنْتِ]]!', 'مُمْتَازٌ!', 'إِجَابَةٌ صَحِيحَةٌ!', '[[بَطَلٌ|بَطَلَةٌ]]!'];

/* ---------- إنشاء الجلسة ---------- */
function makeSession(kind, course, target) {
  var refs = [];
  var title = '';
  if (kind === 'lesson') {
    refs = lessonRefs(course, target);
    title = target.title;
  } else if (kind === 'review') {
    target.lessons.forEach(function (l) { refs = refs.concat(scoredRefs(course, l)); });
    refs = shuffle(refs).slice(0, REVIEW_SIZE);
    title = 'مراجعة: ' + target.title;
  } else if (kind === 'final') {
    course.lessonsFlat.forEach(function (l) { refs = refs.concat(scoredRefs(course, l)); });
    refs = shuffle(refs).slice(0, FINAL_SIZE);
    title = 'تحدّي ' + course.title;
  } else if (kind === 'practice') {
    refs = practicePool(activeProfile());
    title = 'تدريب';
  }
  if (!refs.some(function (r) { return !isStep(r.ex); })) return null;
  /* التدريب الموجّه (بلا قلوب ومع تلميح) داخل الدرس نفسه فقط */
  refs = refs.map(function (r) {
    var c = {};
    for (var k in r) c[k] = r[k];
    c.guided = kind === 'lesson' && !!r.ex.guided;
    return c;
  });
  return {
    kind: kind, course: course, target: target, title: title,
    queue: refs.slice(), total: refs.length, pos: 0, hearts: HEARTS,
    scored: refs.filter(function (r) { return !isStep(r.ex); }).length,
    solved: 0, firstTry: 0, wrong: {}, combo: 0, stars: 0,
    phase: 'answer', sel: null, ui: {}, result: null, anim: null, tries: 0, tried: {}
  };
}
function startSession(kind, course, target) {
  var s = makeSession(kind, course, target);
  if (!s) {
    toast(T('لا توجد أسئلة هنا بعد.'));
    return;
  }
  Speech.stop();
  state.session = s;
  state.modal = null;
  state.screen = 'lesson';
  prepareExercise();
  render();
  autoSpeak();
}
function restartSession() {
  var s = state.session;
  if (!s) return;
  startSession(s.kind, s.course, s.target);
}
function exitSession() {
  Speech.stop();
  var kind = state.session ? state.session.kind : null;
  state.session = null;
  state.modal = null;
  state.screen = kind === 'practice' ? 'practice' : 'path';
}
function prepareExercise() {
  var s = state.session;
  var ex = s.queue[s.pos].ex;
  s.sel = null;
  s.result = null;
  s.phase = isStep(ex) ? 'step' : 'answer';
  s.anim = null;
  s.tries = 0;
  s.tried = {};
  var ui = {};
  switch (ex.type) {
    case 'show':
      ui.shown = 1;
      break;
    case 'word_bank': {
      /* البطاقات: كلمات الجملة (والبدائل في الجملة الشخصية) ثم الكلمات المشتّتة؛ أول given منها مثبّت في مكانه */
      ui.tiles = wbTiles(ex);
      ui.fixed = ex.given | 0;
      ui.placed = [];
      var usedT = {};
      for (var g = 0; g < ui.fixed; g++) {
        var ti = findFreeTile(ui.tiles, wbSlotWords(ex.answer[g]).map(T), usedT);
        usedT[ti] = true;
        ui.placed.push(ti);
      }
      ui.bank = shuffledIndices(ui.tiles.length).filter(function (x) { return !usedT[x]; });
      break;
    }
    case 'sequence':
      ui.fixed = ex.given | 0;
      ui.placed = [];
      for (var q = 0; q < ui.fixed; q++) ui.placed.push(q);
      ui.bank = shuffledIndices(ex.lines.length).filter(function (x) { return x >= ui.fixed; });
      break;
    case 'sort':
      ui.pool = shuffledIndices(ex.items.length);
      ui.where = {};
      ui.selItem = null;
      break;
    case 'multiple_choice':
    case 'listen_choice':
    case 'picture_choice':
    case 'fill_blank':
      ui.order = shuffledIndices(ex.options.length);
      break;
    case 'classify':
      ui.order = ex.categories.map(function (_, i) { return i; });
      break;
    case 'order':
      ui.bank = shuffledIndices(ex.items.length);
      ui.placed = [];
      break;
    case 'number_input':
      ui.value = '';
      break;
    case 'matching':
      ui.right = shuffledIndices(ex.pairs.length);
      ui.doneL = {};
      ui.selL = null;
      ui.selR = null;
      ui.flash = null;
      ui.slip = false;
      break;
  }
  s.ui = ui;
}

/* ---------- 3.2: النطق عند اللمس في مواد الإنكليزية ----------
   كل كلمة إنجليزية في نص السؤال تُنطق إذا لمسها الطفل، ولكل جملة زرّ صغير يقرؤها وحدها،
   وكل خيار أو بطاقة إنجليزية تُنطق حين تُختار. في أسئلة الاستماع لا تُنطق الخيارات قبل الإجابة. */
function tapOn() {
  var s = state.session;
  return !!(s && s.course && s.course.subject === 'english' && Speech.can('en'));
}
function enOnly(t) {
  t = String(t == null ? '' : t);
  return /[A-Za-z]/.test(t) && !HAS_AR.test(t);
}
function wordSpans(run) {
  return run.split(/(\s+)/).map(function (w) {
    var core = w.replace(/^[^A-Za-z0-9'’]+|[^A-Za-z0-9'’]+$/g, '');
    if (!/[A-Za-z]/.test(core)) return esc(w);
    return '<span class="tw" data-act="say-text" data-lang="en" data-text="' + esc(core) + '">' + esc(w) + '</span>';
  }).join('');
}
/* مثل H، لكن كل كلمة إنجليزية فيه تُنطق عند لمسها */
function HW(text) {
  if (!tapOn()) return H(text);
  var s = T(text), out = '', last = 0, m;
  var re = new RegExp(LAT_RUN.source, 'g');
  while ((m = re.exec(s))) {
    out += esc(s.slice(last, m.index)) + '<bdi class="en" lang="en" dir="ltr">' + wordSpans(m[0]) + '</bdi>';
    last = m.index + m[0].length;
  }
  return out + esc(s.slice(last));
}
/* زرّ صغير على حافّة البطاقة يقرأ الجملة الإنجليزية وحدها (لا يغيّر ارتفاع البطاقة) */
function sayBtn(text) {
  if (!tapOn() || !enOnly(T(text))) return '';
  return '<button type="button" class="card-say" data-act="say-text" data-lang="en" data-k="card-say" data-text="' + esc(speakable(T(text))) +
    '" aria-label="' + esc(T('[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى الْجُمْلَةِ')) + '">' + icoSpeaker(20) + '</button>';
}
/* نص الخيار أو البطاقة الملموسة، ليُنطق بعد اللمس (null إن لم يكن إنجليزيًّا أو كان السؤال استماعًا) */
function tapText(act, i) {
  var s = state.session;
  if (!s || s.phase !== 'answer' || !tapOn()) return null;
  var ex = s.queue[s.pos].ex, txt = null;
  switch (act) {
    case 'pick':
      if (ex.say) return null;
      if (ex.type === 'multiple_choice' || ex.type === 'fill_blank') txt = ex.options[i];
      else if (ex.type === 'find_error') txt = ex.words[i];
      else if (ex.type === 'classify') txt = ex.categories[i];
      else if (ex.type === 'picture_choice') txt = ex.options[i] && ex.options[i].label;
      break;
    case 'tile-add': txt = ex.items && ex.items[i]; break;
    case 'wb-add': txt = s.ui.tiles && s.ui.tiles[i]; break;
    case 'seq-add': txt = ex.lines && ex.lines[i] && ex.lines[i].text; break;
    case 'm-left': txt = ex.pairs && ex.pairs[i] && ex.pairs[i][0]; break;
    case 'm-right': txt = ex.pairs && ex.pairs[i] && ex.pairs[i][1]; break;
    case 'sort-item': txt = ex.items && ex.items[i] && ex.items[i].text; break;
  }
  if (txt == null) return null;
  txt = T(txt);
  return enOnly(txt) ? speakable(txt) : null;
}
function sayTapped(txt) {
  if (txt) Speech.say([{ text: txt, lang: 'en' }]);
}

/* ---------- التعليمات والقراءة بصوت ---------- */
function instructionFor(ex) {
  if (ex.instruction) return ex.instruction;
  var sayOk = !ex.say || Speech.can(ex.lang === 'en' ? 'en' : 'ar');
  switch (ex.type) {
    case 'multiple_choice': return '[[اخْتَرِ|اخْتَارِي]] الْإِجَابَةَ الصَّحِيحَةَ';
    case 'true_false': return 'هَلْ هَذِهِ الْجُمْلَةُ صَحِيحَةٌ؟';
    case 'fill_blank': return '[[اخْتَرِ|اخْتَارِي]] الْكَلِمَةَ الْمُنَاسِبَةَ لِلْفَرَاغِ';
    case 'matching': return '[[صِلْ|صِلِي]] كُلَّ كَلِمَةٍ بِمَا يُنَاسِبُهَا';
    case 'classify': return 'إِلَى أَيِّ مَجْمُوعَةٍ يَنْتَمِي؟';
    case 'find_error': return '[[اضْغَطْ|اضْغَطِي]] عَلَى الْكَلِمَةِ الْخَاطِئَةِ';
    case 'picture_choice':
      if (!ex.say) return '[[اخْتَرِ|اخْتَارِي]] الصُّورَةَ الصَّحِيحَةَ';
      return sayOk ? '[[اسْتَمِعْ|اسْتَمِعِي]]، ثُمَّ [[اخْتَرِ|اخْتَارِي]] الصُّورَةَ' : '[[اقْرَأْ|اقْرَئِي]]، ثُمَّ [[اخْتَرِ|اخْتَارِي]] الصُّورَةَ';
    case 'order': return '[[رَتِّبْ|رَتِّبِي]] بِالتَّرْتِيبِ الصَّحِيحِ';
    case 'number_input': return ex.count ? '[[عُدَّ|عُدِّي]]، ثُمَّ [[اكْتُبِ|اكْتُبِي]] الْعَدَدَ' : '[[اكْتُبِ|اكْتُبِي]] الْجَوَابَ';
    case 'listen_choice':
      return sayOk ? '[[اسْتَمِعْ|اسْتَمِعِي]]، ثُمَّ [[اخْتَرِ|اخْتَارِي]] الْإِجَابَةَ' : '[[اقْرَأْ|اقْرَئِي]]، ثُمَّ [[اخْتَرِ|اخْتَارِي]] الْإِجَابَةَ';
    case 'word_bank':
      if (ex.personal) return '[[اكْتُبْ عَنْ نَفْسِكَ|اكْتُبِي عَنْ نَفْسِكِ]]: [[ابْنِ الْجُمْلَةَ بِمَا يُنَاسِبُكَ|ابْنِي الْجُمْلَةَ بِمَا يُنَاسِبُكِ]]';
      return ex.extra && ex.extra.length ? '[[ابْنِ|ابْنِي]] الْجُمْلَةَ، وَبَيْنَ الْبِطَاقَاتِ كَلِمَةٌ زَائِدَةٌ' : '[[ابْنِ|ابْنِي]] الْجُمْلَةَ';
    case 'sequence': return '[[رَتِّبِ|رَتِّبِي]] الْحِوَارَ';
    case 'sort': return '[[ضَعْ|ضَعِي]] كُلَّ بِطَاقَةٍ فِي صُنْدُوقِهَا: [[اضْغَطْ|اضْغَطِي]] الْبِطَاقَةَ ثُمَّ الصُّنْدُوقَ';
  }
  return '';
}
function sayRun(ex) {
  return { text: T(ex.say), lang: ex.lang === 'en' ? 'en' : 'ar' };
}
/* ما يُقرأ بصوت: التعليمات ثم محتوى التمرين. نص القرآن لا يُقرأ بصوت آلي أبدًا. */
function speechRuns(ex, s) {
  var runs = Speech.splitRuns(T(instructionFor(ex)));
  if (ex.quran) return runs;
  var add = function (t) { if (t) runs = runs.concat(Speech.splitRuns(T(t))); };
  var shown = function (list) {
    var order = s && s.ui && s.ui.order ? s.ui.order : list.map(function (_, i) { return i; });
    return order.map(function (i) { return list[i]; }).join('، ');
  };
  if (ex.speak) {
    add(ex.speak);
    return runs;
  }
  switch (ex.type) {
    case 'multiple_choice': add(ex.question); add(shown(ex.options)); break;
    case 'true_false': add(ex.statement); break;
    case 'fill_blank': add(ex.sentence); add(shown(ex.options)); break;
    case 'classify': add(ex.item); add(ex.categories.join('، ')); break;
    case 'find_error': add(ex.words.join(' ')); break;
    case 'picture_choice': add(ex.question); if (ex.say) runs.push(sayRun(ex)); break;
    case 'order': case 'word_bank': case 'sequence': case 'sort': add(ex.prompt); break;
    case 'number_input': add(ex.question); break;
    case 'listen_choice': add(ex.question); runs.push(sayRun(ex)); break;
  }
  return runs;
}
function speakCurrent() {
  var s = state.session;
  if (!s) return;
  Speech.say(speechRuns(s.queue[s.pos].ex, s));
}
function saySay(rate) {
  var s = state.session;
  if (!s) return;
  var ex = s.queue[s.pos].ex;
  if (ex.say) Speech.say([sayRun(ex)], rate < 1 ? rate : undefined);
}
function autoSpeak() {
  var p = activeProfile();
  var s = state.session;
  if (!p || !s) return;
  var ex = s.queue[s.pos].ex;
  if (s.phase === 'step') {
    if (ex.type === 'show') speakShowLine(ex, s.ui.shown - 1);
    return;
  }
  if (s.phase !== 'answer') return;
  if (p.autoRead) {
    Speech.say(speechRuns(ex, s));
  } else if (ex.say && (ex.type === 'listen_choice' || ex.type === 'picture_choice')) {
    Speech.say([sayRun(ex)]);
  }
}

/* ---------- التفاعل ---------- */
function pickOption(i) {
  var s = state.session;
  if (!s || s.phase !== 'answer') return;
  var ex = s.queue[s.pos].ex;
  s.sel = ex.type === 'true_false' ? i === 1 : i;
  Sound.play('pick');
  render();
}
function tileAdd(i) {
  var s = state.session;
  if (!s || s.phase !== 'answer' || s.ui.placed.indexOf(i) !== -1) return;
  s.ui.placed.push(i);
  Sound.play('pick');
  render();
}
function tileRemove(pos) {
  var s = state.session;
  if (!s || s.phase !== 'answer') return;
  s.ui.placed.splice(pos, 1);
  Sound.play('tap');
  render();
}
/* بنك الكلمات */
function wbSlotWords(slot) { return Array.isArray(slot) ? slot : [slot]; }
function wbTiles(ex) {
  var out = [];
  ex.answer.forEach(function (slot) { wbSlotWords(slot).forEach(function (w) { out.push(T(w)); }); });
  (ex.extra || []).forEach(function (w) { out.push(T(w)); });
  return out;
}
function findFreeTile(tiles, words, used) {
  for (var i = 0; i < tiles.length; i++) if (!used[i] && words.indexOf(tiles[i]) !== -1) return i;
  return -1;
}
function wbAdd(i) {
  var s = state.session;
  if (!s || s.phase !== 'answer' || s.ui.placed.indexOf(i) !== -1) return;
  var ex = s.queue[s.pos].ex;
  if (s.ui.placed.length >= ex.answer.length) { toast(T('الْجُمْلَةُ مُكْتَمِلَةٌ. [[اضْغَطْ|اضْغَطِي]] كَلِمَةً فِيهَا لِإِعَادَتِهَا.')); return; }
  s.ui.placed.push(i);
  Sound.play('pick');
  render();
}
function wbRemove(pos) {
  var s = state.session;
  if (!s || s.phase !== 'answer' || pos < s.ui.fixed) return;
  s.ui.placed.splice(pos, 1);
  Sound.play('tap');
  render();
}
/* ترتيب الحوار */
function seqAdd(i) {
  var s = state.session;
  if (!s || s.phase !== 'answer' || s.ui.placed.indexOf(i) !== -1) return;
  s.ui.placed.push(i);
  Sound.play('pick');
  render();
}
function seqRemove(pos) {
  var s = state.session;
  if (!s || s.phase !== 'answer' || pos < s.ui.fixed) return;
  s.ui.placed.splice(pos, 1);
  Sound.play('tap');
  render();
}
/* الفرز: اضغط بطاقة ثم صندوقها؛ واضغط بطاقة داخل صندوق لإعادتها */
function sortItem(i) {
  var s = state.session;
  if (!s || s.phase !== 'answer') return;
  var ui = s.ui;
  if (ui.where[i] !== undefined) {
    delete ui.where[i];
    ui.pool.push(i);
    ui.selItem = null;
    Sound.play('tap');
  } else {
    ui.selItem = ui.selItem === i ? null : i;
    Sound.play('pick');
  }
  render();
}
function sortBin(b) {
  var s = state.session;
  if (!s || s.phase !== 'answer') return;
  var ui = s.ui;
  if (ui.selItem === null) return;
  ui.where[ui.selItem] = b;
  ui.pool = ui.pool.filter(function (x) { return x !== ui.selItem; });
  ui.selItem = null;
  Sound.play('pick');
  render();
}
function keyPress(d) {
  var s = state.session;
  if (!s || s.phase !== 'answer' || s.ui.value.length >= 4) return;
  s.ui.value += String(d);
  Sound.play('pick');
  render();
}
function keyDel() {
  var s = state.session;
  if (!s || s.phase !== 'answer') return;
  s.ui.value = s.ui.value.slice(0, -1);
  render();
}
function matchPick(side, i) {
  var s = state.session;
  if (!s || s.phase !== 'answer') return;
  var ui = s.ui;
  var ex = s.queue[s.pos].ex;
  if (ui.doneL[i]) return;
  if (side === 'L') ui.selL = i; else ui.selR = i;
  if (ui.selL !== null && ui.selR !== null) {
    var l = ui.selL, r = ui.selR;
    ui.selL = null;
    ui.selR = null;
    if (l === r) {
      ui.doneL[l] = true;
      if (Object.keys(ui.doneL).length === ex.pairs.length) {
        applyResult(true, ui.slip);
        state.focusNext = 'next';
        render();
        return;
      }
      Sound.play('match');
    } else {
      ui.flash = { l: l, r: r };
      ui.slip = true;
      Sound.play('wrong');
      var pos = s.pos;
      setTimeout(function () {
        if (state.session === s && s.pos === pos && s.ui === ui && ui.flash) {
          ui.flash = null;
          render();
        }
      }, 480);
    }
  } else {
    Sound.play('pick');
  }
  render();
}
function canCheck(ex, s) {
  switch (ex.type) {
    case 'word_bank': return s.ui.placed.length === ex.answer.length;
    case 'sequence': return s.ui.placed.length === ex.lines.length;
    case 'sort': return s.ui.pool.length === 0;
    case 'order': return s.ui.placed.length === ex.items.length;
    case 'number_input': return s.ui.value.length > 0;
    case 'matching': return false;
  }
  return s.sel !== null;
}
function evaluate(ex, s) {
  switch (ex.type) {
    case 'multiple_choice':
    case 'picture_choice':
    case 'listen_choice':
    case 'true_false':
      return s.sel === ex.answer;
    case 'fill_blank': return ex.options[s.sel] === ex.answer;
    case 'classify': return ex.categories[s.sel] === ex.answer;
    case 'find_error': return s.sel === ex.errorIndex;
    case 'order':
      return s.ui.placed.map(function (i) { return ex.items[i]; }).join('\u0001') === ex.items.join('\u0001');
    case 'number_input':
      return Number(latDigits(s.ui.value)) === Number(ex.answer);
    case 'word_bank':
      return s.ui.placed.length === ex.answer.length && ex.answer.every(function (slot, k) {
        return wbSlotWords(slot).map(T).indexOf(s.ui.tiles[s.ui.placed[k]]) !== -1;
      });
    case 'sequence':
      return s.ui.placed.length === ex.lines.length && s.ui.placed.every(function (li, k) { return ex.lines[li].text === ex.lines[k].text; });
    case 'sort':
      return ex.items.every(function (it, i) { return ex.bins[s.ui.where[i]] === it.bin; });
  }
  return false;
}
function addMistake(p, key) {
  if (p.mistakes.indexOf(key) === -1) {
    p.mistakes.push(key);
    if (p.mistakes.length > 60) p.mistakes.shift();
  }
}
function removeMistake(p, key) {
  var i = p.mistakes.indexOf(key);
  if (i !== -1) p.mistakes.splice(i, 1);
}
/* هل للسؤال فرصة ثانية؟ لا معنى لها حين يبقى خيار واحد بعد استبعاد الخطأ */
function canRetry(ex) {
  switch (ex.type) {
    case 'multiple_choice':
    case 'listen_choice':
    case 'picture_choice':
    case 'fill_blank':
      return ex.options.length >= 3;
    case 'classify': return ex.categories.length >= 3;
    case 'find_error': return ex.words.length >= 3;
    case 'order':
    case 'number_input':
    case 'word_bank':
    case 'sequence':
    case 'sort':
      return true;
  }
  return false;
}
var GENERIC_BRIDGE = '[[انْظُرْ|انْظُرِي]] إِلَى السُّؤَالِ مَرَّةً أُخْرَى، [[وَابْحَثْ|وَابْحَثِي]] عَنِ الدَّلِيلِ.';
/* softMiss: أخطاء التوصيل تُحسب في الدقة ولا تُنقص القلوب.
   الخطأ الأول: جملة جسر تشير إلى الدليل وفرصة ثانية (دون كشف الجواب).
   الخطأ الثاني (أو سؤال بخيارين): كشف الجواب مع سببه، ويعود السؤال في آخر الدرس.
   النجوم للإتقان: من الإجابة الصحيحة من أول محاولة فقط. */
function applyResult(ok, softMiss) {
  var s = state.session;
  var ref = s.queue[s.pos];
  var ex = ref.ex;
  var guided = !!ref.guided;
  var p = activeProfile();
  p.stats.answers++;
  if (ok) {
    p.stats.correct++;
    s.solved++;
    var clean = s.tries === 0 && !s.wrong[ref.key] && !softMiss;
    if (clean) {
      s.firstTry++;
      s.stars += guided ? 1 : 2;
      removeMistake(p, ref.key);
      s.combo++;
    } else {
      s.combo = 0;
    }
    if (softMiss) {
      s.wrong[ref.key] = true;
      addMistake(p, ref.key);
    }
    Sound.play('correct');
    s.result = buildResult(true, ref);
    s.phase = 'feedback';
  } else {
    if (!guided) s.hearts = Math.max(0, s.hearts - 1);
    s.wrong[ref.key] = true;
    s.combo = 0;
    addMistake(p, ref.key);
    Sound.play('wrong');
    s.anim = 'shake';
    if (s.tries === 0 && canRetry(ex) && s.hearts > 0) {
      s.tries = 1;
      s.phase = 'retry';
      s.result = { ok: false, retry: true, title: 'لَيْسَ بَعْدُ!', text: ex.bridge || GENERIC_BRIDGE };
    } else {
      if (!guided) s.queue.push(ref);
      s.result = buildResult(false, ref);
      s.phase = 'feedback';
    }
  }
  saveStore();
  announce(ok ? T(s.result.title) : (s.phase === 'retry' ? T('ليس بعد. ' + s.result.text) : 'إجابة غير صحيحة'));
}
function retryExercise() {
  var s = state.session;
  if (!s || s.phase !== 'retry') return;
  var ex = s.queue[s.pos].ex;
  if (typeof s.sel === 'number') s.tried[s.sel] = true;
  s.sel = null;
  s.result = null;
  s.phase = 'answer';
  if (ex.type === 'order') s.ui.placed = [];
  if (ex.type === 'number_input') s.ui.value = '';
  if (ex.type === 'word_bank' || ex.type === 'sequence') s.ui.placed = s.ui.placed.slice(0, s.ui.fixed);
  if (ex.type === 'sort') {
    /* تبقى البطاقات الصحيحة في صناديقها، وتعود الخاطئة لتُفرز من جديد */
    Object.keys(s.ui.where).forEach(function (k) {
      if (ex.bins[s.ui.where[k]] !== ex.items[k].bin) { delete s.ui.where[k]; s.ui.pool.push(+k); }
    });
    s.ui.selItem = null;
  }
  Speech.stop();
  render();
}
/* خطوات التعليم: بطاقة القاعدة تنتهي بضغطة، والمثال المحلول يُكشف خطوة خطوة */
function speakShowLine(ex, i) {
  var line = ex.steps[i] && ex.steps[i][0];
  if (!line) return;
  var t = speakable(T(line));
  var lang = dirOf(t) === 'ltr' ? 'en' : 'ar';
  if (Speech.can(lang)) Speech.say([{ text: t, lang: lang }]);
}
function stepNext() {
  var s = state.session;
  if (!s || s.phase !== 'step') return;
  var ex = s.queue[s.pos].ex;
  if (ex.type === 'show' && s.ui.shown < ex.steps.length) {
    s.ui.shown++;
    Sound.play('pick');
    render();
    speakShowLine(ex, s.ui.shown - 1);
    return;
  }
  Speech.stop();
  s.solved++;
  s.pos++;
  if (s.pos >= s.queue.length) {
    finishSession();
    return;
  }
  prepareExercise();
  render();
  autoSpeak();
}
function checkAnswer() {
  var s = state.session;
  if (!s || s.phase !== 'answer') return;
  var ex = s.queue[s.pos].ex;
  if (!canCheck(ex, s)) return;
  applyResult(evaluate(ex, s), false);
  state.focusNext = 'next';
  render();
}
function nextStep() {
  var s = state.session;
  if (!s || s.phase !== 'feedback') return;
  Speech.stop();
  if (s.hearts <= 0) {
    s.phase = 'failed';
    Sound.play('fail');
    render();
    return;
  }
  s.pos++;
  if (s.pos >= s.queue.length) {
    finishSession();
    return;
  }
  prepareExercise();
  render();
  autoSpeak();
}

/* ---------- نتيجة التصحيح ---------- */
function correctAnswerHtml(ex) {
  var q = ex.quran ? ' class="quran"' : '';
  switch (ex.type) {
    case 'multiple_choice':
    case 'listen_choice':
      return '<span' + q + ' dir="' + dirOf(ex.options[ex.answer]) + '">' + H(ex.options[ex.answer]) + '</span>';
    case 'picture_choice':
      return '<span dir="' + dirOf(ex.options[ex.answer].label) + '">' + H(ex.options[ex.answer].label) + '</span>';
    case 'true_false':
      return ex.answer ? 'الْجُمْلَةُ صَحِيحَةٌ' : 'الْجُمْلَةُ خَاطِئَةٌ';
    case 'fill_blank': {
      var parts = String(ex.sentence).split('___');
      return '<span' + q + ' dir="' + dirOf(ex.sentence.replace('___', '')) + '">' + H(parts[0]) + '<b>' + H(ex.answer) + '</b>' + H(parts.slice(1).join('___')) + '</span>';
    }
    case 'classify':
      return H(ex.answer);
    case 'find_error': {
      var words = ex.words.map(function (w, i) { return i === ex.errorIndex ? '<b>' + H(ex.correction) + '</b>' : H(w); });
      return '<span dir="' + dirOf(ex.words.join(' ')) + '">' + words.join(' ') + '</span>';
    }
    case 'order': {
      var joiner = typeof ex.joiner === 'string' ? ex.joiner : ' ';
      return '<span' + q + ' dir="' + dirOf(ex.items.join(' ')) + '">' + H(ex.items.join(joiner)) + '</span>';
    }
    case 'number_input':
      return esc(fixDigits(String(ex.answer)));
    case 'word_bank': {
      var wj = typeof ex.joiner === 'string' ? ex.joiner : ' ';
      var wt = ex.answer.map(function (slot) { return wbSlotWords(slot).join(' / '); }).join(wj);
      return '<span dir="' + dirOf(wt) + '">' + H(wt) + '</span>';
    }
    case 'sequence':
      return '<span class="seq-answer" dir="' + dirOf(ex.lines.map(function (l) { return l.text; }).join(' ')) + '">' +
        ex.lines.map(function (l) { return '<span><b>' + H(l.speaker) + ':</b> ' + H(l.text) + '</span>'; }).join('') + '</span>';
    case 'sort':
      return '<span class="seq-answer">' + ex.bins.map(function (b) {
        return '<span><b>' + H(b) + ':</b> ' + ex.items.filter(function (it) { return it.bin === b; }).map(function (it) { return H(it.text); }).join('، ') + '</span>';
      }).join('') + '</span>';
  }
  return '';
}
function buildResult(ok, ref) {
  var ex = ref.ex;
  var s = state.session;
  var p = activeProfile();
  if (ok) {
    var title;
    if (s.combo >= 3 && s.combo % 3 === 0 && s.combo <= 9) title = num(s.combo) + ' إجابات صحيحة متتالية!';
    else if (Math.random() < 0.3) title = 'رائع يا ' + p.name + '!';
    else title = pick(CORRECT_LINES);
    return { ok: true, title: title, text: ex.explain || '' };
  }
  return { ok: false, title: 'الْإِجَابَةُ الصَّحِيحَةُ:', answer: correctAnswerHtml(ex), text: ex.explain || '' };
}

/* ---------- إنهاء الجلسة ---------- */
function streakLabel(n) {
  if (n === 1) return 'يوم';
  if (n === 2) return 'يومان متتاليان';
  if (n >= 3 && n <= 10) return 'أيام متتالية';
  return 'يومًا متتاليًا';
}
function finishSession() {
  var s = state.session;
  var p = activeProfile();
  var c = s.course;
  var acc = s.scored ? Math.round(100 * s.firstTry / s.scored) : 100;
  var perfect = s.scored > 0 && s.firstTry === s.scored;
  if (perfect) s.stars += 5;
  p.stars += s.stars;
  markToday(p);
  p.stats.bestStreak = Math.max(p.stats.bestStreak, streakOf(p));
  if (s.kind === 'lesson') {
    var prog = courseProg(p, c.id);
    var prev = prog.done[s.target.id];
    prog.done[s.target.id] = { best: Math.max(prev ? prev.best : 0, acc), at: dayKey() };
    p.stats.lessons++;
    if (perfect) p.stats.perfect++;
  } else if (s.kind === 'review') {
    courseProg(p, c.id).reviews[s.target.id] = true;
  } else if (s.kind === 'final') {
    courseProg(p, c.id).final = true;
  } else if (s.kind === 'practice') {
    p.stats.practice++;
  }
  var fresh = awardStickers(p);
  saveStore();
  state.lastDone = {
    kind: s.kind, title: s.title, stars: s.stars, acc: acc, streak: streakOf(p),
    fresh: fresh, hadMistakes: !perfect, course: c
  };
  state.session = null;
  state.screen = 'done';
  Sound.play('complete');
  if (fresh.length) setTimeout(function () { Sound.play('sticker'); }, 650);
  render();
  confetti();
}

/* ---------- رسم شاشة الدرس ---------- */
function qHtml(text, ex) {
  if (!text) return '';
  var d = dirOf(text);
  return '<h2 class="q' + (d === 'ltr' ? ' en-q' : '') + (ex.quran ? ' quran' : '') + '" dir="' + d + '">' + HW(text) + '</h2>';
}
function picHtml(ex) {
  if (ex.svg && /^\s*<svg[\s>]/i.test(ex.svg)) return sceneHtml(ex.svg);
  if (ex.clock) {
    var face = clockFace(ex.clock, 170, digitsMode());
    if (face) return '<div class="ex-pic clock">' + face + '</div>';
  }
  if (ex.pic && hasPic(ex.pic)) return '<div class="ex-pic">' + pic(ex.pic, 190) + '</div>';
  return '';
}
/* نص قراءة يظهر فوق التمرين (فهم المقروء، حوار...). السطر الجديد \n يبدأ فقرة. */
function passageHtml(ex) {
  if (!ex.passage) return '';
  var text = String(ex.passage);
  var d = dirOf(text);
  var lines = text.split('\n').filter(function (l) { return l.trim(); });
  return '<div class="card passage' + (d === 'ltr' ? ' en' : '') + '" dir="' + d + '">' +
    lines.map(function (l, k) { return '<p>' + (k === 0 ? sayBtn(text.replace(/\n/g, ' ')) : '') + HW(l) + '</p>'; }).join('') + '</div>';
}
function dis(s) { return s.phase !== 'answer' ? ' disabled' : ''; }
function optDis(s, i) { return s.phase !== 'answer' || (s.tried && s.tried[i]) ? ' disabled' : ''; }
/* حالة الخيار أثناء المحاولة: المختار، أو المستبعَد بعد خطأ سابق، أو الخطأ الظاهر تحت ورقة الفرصة الثانية */
function liveCls(i, s) {
  if (s.phase === 'retry' && i === s.sel) return ' wrong';
  if (s.tried && s.tried[i]) return ' tried';
  return s.sel === i && s.phase === 'answer' ? ' sel' : '';
}
function optClass(i, s, correctIdx) {
  if (s.phase === 'feedback') {
    if (i === correctIdx) return ' right';
    if (i === s.sel) return ' wrong';
    return ' dim';
  }
  return liveCls(i, s);
}
function optButton(i, s, correctIdx, inner, extraCls, textForDir) {
  return '<button type="button" class="opt' + (extraCls || '') + optClass(i, s, correctIdx) + '" data-act="pick" data-i="' + i + '" data-k="o-' + i +
    '" aria-pressed="' + (s.sel === i ? 'true' : 'false') + '"' + optDis(s, i) + (textForDir != null ? ' dir="' + dirOf(textForDir) + '"' : '') + '>' + inner + '</button>';
}
function sayBlock(ex) {
  var lang = ex.lang === 'en' ? 'en' : 'ar';
  if (Speech.can(lang)) {
    return '<div class="listen-row">' +
      '<button type="button" class="speak-btn big" data-act="say" data-k="say" aria-label="' + esc(T('[[اسْتَمِعْ|اسْتَمِعِي]]')) + '">' + icoSpeaker(46) + '</button>' +
      '<button type="button" class="speak-btn slow" data-act="say-slow" data-k="say-slow" aria-label="استماع ببطء">' + icoTurtle(32) + '</button></div>';
  }
  return '<div class="card say-card" dir="' + dirOf(ex.say) + '">' + H(ex.say) + '</div>';
}
function exMC(ex, s) {
  return qHtml(ex.question, ex) + picHtml(ex) + '<div class="opt-list">' + s.ui.order.map(function (i) {
    return optButton(i, s, ex.answer, H(ex.options[i]), ex.quran ? ' quran' : '', ex.options[i]);
  }).join('') + '</div>';
}
function exListen(ex, s) {
  return qHtml(ex.question, ex) + picHtml(ex) + sayBlock(ex) + '<div class="opt-list">' + s.ui.order.map(function (i) {
    return optButton(i, s, ex.answer, H(ex.options[i]), '', ex.options[i]);
  }).join('') + '</div>';
}
function exPicture(ex, s) {
  var head = qHtml(ex.question, ex) + (ex.say ? sayBlock(ex) : '');
  return head + '<div class="pic-grid">' + s.ui.order.map(function (i) {
    var o = ex.options[i];
    var cls = ' pic-opt' + optClass(i, s, ex.answer);
    return '<button type="button" class="opt' + cls + '" data-act="pick" data-i="' + i + '" data-k="o-' + i + '" aria-pressed="' + (s.sel === i ? 'true' : 'false') +
      '" aria-label="' + esc(T(o.label)) + '"' + optDis(s, i) + '>' + pic(o.pic, 100) +
      (ex.hideLabels ? '' : '<span dir="' + dirOf(o.label) + '">' + H(o.label) + '</span>') + '</button>';
  }).join('') + '</div>';
}
function exTF(ex, s) {
  var btn = function (val, label, icon) {
    var cls;
    if (s.phase === 'feedback') cls = val === ex.answer ? ' right' : (s.sel === val ? ' wrong' : ' dim');
    else cls = s.sel === val ? ' sel' : '';
    var i = val ? 1 : 0;
    return '<button type="button" class="opt tf-opt' + cls + '" data-act="pick" data-i="' + i + '" data-k="o-' + i + '" aria-pressed="' +
      (s.sel === val ? 'true' : 'false') + '"' + dis(s) + '>' + ico(icon, 34, 3) + '<span>' + label + '</span></button>';
  };
  return picHtml(ex) + '<div class="card statement' + (ex.quran ? ' quran' : '') + '" dir="' + dirOf(ex.statement) + '">' + sayBtn(ex.statement) + HW(ex.statement) + '</div>' +
    '<div class="tf-grid">' + btn(true, 'صح', 'check') + btn(false, 'خطأ', 'x') + '</div>';
}
function exFill(ex, s) {
  var parts = String(ex.sentence).split('___');
  var filled = s.sel !== null;
  var d = dirOf(ex.sentence.replace('___', ''));
  var slot = '<span class="slot' + (filled ? ' filled' : '') + '">' + (filled ? H(ex.options[s.sel]) : '&nbsp;') + '</span>';
  var card = '<div class="card blank-card' + (d === 'ltr' ? ' en' : '') + (ex.quran ? ' quran' : '') + '" dir="' + d + '">' +
    sayBtn(ex.sentence) + HW(parts[0]) + slot + HW(parts.slice(1).join('___')) + '</div>';
  var chips = '<div class="wchips">' + s.ui.order.map(function (i) {
    var cls;
    if (s.phase === 'feedback') cls = ex.options[i] === ex.answer ? ' right' : (i === s.sel ? ' wrong' : ' dim');
    else cls = liveCls(i, s);
    return '<button type="button" class="wchip' + cls + (ex.quran ? ' quran' : '') + '" data-act="pick" data-i="' + i + '" data-k="o-' + i + '" aria-pressed="' +
      (s.sel === i ? 'true' : 'false') + '"' + optDis(s, i) + ' dir="' + dirOf(ex.options[i]) + '">' + H(ex.options[i]) + '</button>';
  }).join('') + '</div>';
  return picHtml(ex) + card + chips;
}
function exClassify(ex, s) {
  var ci = ex.categories.indexOf(ex.answer);
  return picHtml(ex) + '<div class="card item-card" dir="' + dirOf(ex.item) + '">' + H(ex.item) + '</div>' +
    '<div class="opt-list">' + s.ui.order.map(function (i) {
      return optButton(i, s, ci, H(ex.categories[i]), '', ex.categories[i]);
    }).join('') + '</div>';
}
function exFindError(ex, s) {
  var d = dirOf(ex.words.join(' '));
  return picHtml(ex) + '<div class="wchips" dir="' + d + '">' + ex.words.map(function (w, i) {
    var cls;
    if (s.phase === 'feedback') cls = i === ex.errorIndex ? ' right' : (i === s.sel ? ' wrong' : ' dim');
    else cls = liveCls(i, s);
    return '<button type="button" class="wchip' + cls + '" data-act="pick" data-i="' + i + '" data-k="o-' + i + '" aria-pressed="' +
      (s.sel === i ? 'true' : 'false') + '"' + optDis(s, i) + '>' + H(w) + '</button>';
  }).join('') + '</div>';
}
function exOrder(ex, s) {
  var d = dirOf(ex.items.join(' '));
  var placed = s.ui.placed;
  var qcls = ex.quran ? ' quran' : '';
  var ansCls = s.phase === 'feedback' ? (s.result && s.result.ok ? ' right' : ' wrong') : (s.phase === 'retry' ? ' wrong' : '');
  var ans = '<div class="order-answer' + ansCls + '" dir="' + d + '">' + (placed.length ? placed.map(function (i, pos) {
    return '<button type="button" class="tile' + qcls + '" data-act="tile-remove" data-pos="' + pos + '" data-k="tp-' + pos + '"' + dis(s) + '>' + H(ex.items[i]) + '</button>';
  }).join('') : '<p class="order-hint">' + esc(T('[[اضْغَطْ|اضْغَطِي]] عَلَى الْبِطَاقَاتِ بِالتَّرْتِيبِ')) + '</p>') + '</div>';
  var bank = '<div class="order-bank" dir="' + d + '">' + s.ui.bank.map(function (i) {
    var used = placed.indexOf(i) !== -1;
    return '<button type="button" class="tile' + qcls + (used ? ' ghost' : '') + '" data-act="tile-add" data-i="' + i + '" data-k="tb-' + i + '"' +
      (used || s.phase !== 'answer' ? ' disabled' : '') + (used ? ' aria-hidden="true" tabindex="-1"' : '') + '>' + H(ex.items[i]) + '</button>';
  }).join('') + '</div>';
  return qHtml(ex.prompt, ex) + picHtml(ex) + ans + bank;
}
function exNumber(ex, s) {
  var mode = digitsMode();
  var countHtml = '';
  if (ex.count && hasPic(ex.count.pic)) {
    var n = Math.max(1, Math.min(20, ex.count.n | 0));
    var items = '';
    for (var i = 0; i < n; i++) items += pic(ex.count.pic, 54);
    countHtml = '<div class="count-grid" role="img" aria-label="صورة للعدّ">' + items + '</div>';
  }
  var boxCls = s.phase === 'feedback' ? (s.result && s.result.ok ? ' right' : ' wrong') : (s.phase === 'retry' ? ' wrong' : '');
  var box = '<div class="num-row"><label for="num-out">' + esc(T('[[إِجَابَتُكَ|إِجَابَتُكِ]]')) + '</label>' +
    '<output id="num-out" class="num-box' + boxCls + '" aria-live="polite">' + (s.ui.value ? esc(fixDigits(s.ui.value, mode)) : '&nbsp;') + '</output></div>';
  var keys = '';
  [1, 2, 3, 4, 5, 6, 7, 8, 9, 0].forEach(function (dg) {
    keys += '<button type="button" class="key" data-act="key" data-d="' + dg + '" data-k="key-' + dg + '"' + dis(s) + '>' +
      (mode === 'arabic' ? arDigits(String(dg)) : String(dg)) + '</button>';
  });
  keys += '<button type="button" class="key wide" data-act="key-del" data-k="key-del" aria-label="حذف"' + dis(s) + '>' + ico('backspace', 28, 2.2) + '</button>';
  return qHtml(ex.question, ex) + picHtml(ex) + countHtml + box + '<div class="keypad" dir="ltr">' + keys + '</div>';
}
function exMatching(ex, s) {
  var ui = s.ui;
  var locked = s.phase !== 'answer';
  var left = ex.pairs.map(function (pr, i) {
    var cls = ui.doneL[i] ? ' done' : (ui.flash && ui.flash.l === i ? ' wrong' : (ui.selL === i ? ' sel' : ''));
    var pc = ex.pics && ex.pics[i] && hasPic(ex.pics[i]) ? '<span class="mpic">' + pic(ex.pics[i], 40) + '</span>' : '';
    return '<button type="button" class="opt mbtn' + cls + '" data-act="m-left" data-i="' + i + '" data-k="ml-' + i + '" aria-pressed="' +
      (ui.selL === i ? 'true' : 'false') + '"' + (ui.doneL[i] || locked ? ' disabled' : '') + ' dir="' + dirOf(pr[0]) + '">' + pc + '<span>' + H(pr[0]) + '</span></button>';
  }).join('');
  var right = ui.right.map(function (i) {
    var cls = ui.doneL[i] ? ' done' : (ui.flash && ui.flash.r === i ? ' wrong' : (ui.selR === i ? ' sel' : ''));
    return '<button type="button" class="opt mbtn' + cls + '" data-act="m-right" data-i="' + i + '" data-k="mr-' + i + '" aria-pressed="' +
      (ui.selR === i ? 'true' : 'false') + '"' + (ui.doneL[i] || locked ? ' disabled' : '') + ' dir="' + dirOf(ex.pairs[i][1]) + '">' + H(ex.pairs[i][1]) + '</button>';
  }).join('');
  return picHtml(ex) + '<div class="match-grid"><div class="match-col">' + left + '</div><div class="match-col">' + right + '</div></div>';
}
function exWordBank(ex, s) {
  var ui = s.ui;
  /* الاتجاه من كلمات الجملة نفسها، لا من اسم الطفل (قد يكون بالعربية داخل جملة إنجليزية) */
  var raw = [];
  ex.answer.forEach(function (slot) { wbSlotWords(slot).forEach(function (w) { raw.push(String(w).replace(/\{name\}/g, '')); }); });
  var d = dirOf(raw.join(' '));
  var ansCls = s.phase === 'feedback' ? (s.result && s.result.ok ? ' right' : ' wrong') : (s.phase === 'retry' ? ' wrong' : '');
  var slots = ui.placed.map(function (ti, pos) {
    var locked = pos < ui.fixed;
    return '<button type="button" class="tile' + (locked ? ' locked' : '') + '" data-act="wb-remove" data-pos="' + pos + '" data-k="wp-' + pos + '"' +
      (locked || s.phase !== 'answer' ? ' disabled' : '') + '>' + H(ui.tiles[ti]) + '</button>';
  }).join('');
  var ans = '<div class="order-answer' + ansCls + '" dir="' + d + '">' +
    (slots || '<p class="order-hint">' + esc(T('[[اضْغَطْ|اضْغَطِي]] عَلَى الْكَلِمَاتِ بِالتَّرْتِيبِ')) + '</p>') + '</div>';
  var count = '<p class="wb-count">عَدَدُ كَلِمَاتِ الْجُمْلَةِ: ' + num(ex.answer.length) + '</p>';
  var bank = '<div class="order-bank" dir="' + d + '">' + ui.bank.map(function (ti) {
    var used = ui.placed.indexOf(ti) !== -1;
    return '<button type="button" class="tile' + (used ? ' ghost' : '') + '" data-act="wb-add" data-i="' + ti + '" data-k="wb-' + ti + '"' +
      (used || s.phase !== 'answer' ? ' disabled' : '') + (used ? ' aria-hidden="true" tabindex="-1"' : '') + '>' + H(ui.tiles[ti]) + '</button>';
  }).join('') + '</div>';
  return qHtml(ex.prompt, ex) + picHtml(ex) + ans + count + bank;
}
function exSequence(ex, s) {
  var ui = s.ui;
  var d = dirOf(ex.lines.map(function (l) { return l.text; }).join(' '));
  var listCls = s.phase === 'feedback' ? (s.result && s.result.ok ? ' right' : ' wrong') : (s.phase === 'retry' ? ' wrong' : '');
  var rows = '';
  for (var k = 0; k < ex.lines.length; k++) {
    var li = ui.placed[k];
    if (li === undefined) {
      rows += '<li class="seq-slot vacant"><span class="seq-n" aria-hidden="true">' + num(k + 1) + '</span><span class="seq-ph"></span></li>';
      continue;
    }
    var line = ex.lines[li];
    var locked = k < ui.fixed;
    rows += '<li class="seq-slot"><span class="seq-n" aria-hidden="true">' + num(k + 1) + '</span>' +
      '<button type="button" class="seq-line' + (locked ? ' locked' : '') + '" data-act="seq-remove" data-pos="' + k + '" data-k="sp-' + k + '"' +
      (locked || s.phase !== 'answer' ? ' disabled' : '') + ' dir="' + dirOf(line.text) + '"><b>' + H(line.speaker) + ':</b> ' + H(line.text) + '</button></li>';
  }
  var bank = ui.bank.map(function (li) {
    var used = ui.placed.indexOf(li) !== -1;
    var line = ex.lines[li];
    return '<button type="button" class="seq-line' + (used ? ' ghost' : '') + '" data-act="seq-add" data-i="' + li + '" data-k="sq-' + li + '"' +
      (used || s.phase !== 'answer' ? ' disabled' : '') + (used ? ' aria-hidden="true" tabindex="-1"' : '') + ' dir="' + dirOf(line.text) + '"><b>' +
      H(line.speaker) + ':</b> ' + H(line.text) + '</button>';
  }).join('');
  return qHtml(ex.prompt, ex) + picHtml(ex) + '<ol class="seq-list' + listCls + '" dir="' + d + '">' + rows + '</ol><div class="seq-bank">' + bank + '</div>';
}
function exSort(ex, s) {
  var ui = s.ui;
  var d = dirOf(ex.items.map(function (it) { return it.text; }).join(' '));
  var judged = s.phase === 'feedback' || s.phase === 'retry';
  var pool = ui.pool.length ? ui.pool.map(function (i) {
    return '<button type="button" class="tile' + (ui.selItem === i ? ' sel' : '') + '" data-act="sort-item" data-i="' + i + '" data-k="si-' + i + '" aria-pressed="' +
      (ui.selItem === i ? 'true' : 'false') + '"' + dis(s) + '>' + H(ex.items[i].text) + '</button>';
  }).join('') : '<p class="order-hint">' + esc(T('كُلُّ الْبِطَاقَاتِ فِي صَنَادِيقِهَا. [[اضْغَطْ|اضْغَطِي]] «[[تَحَقَّقْ|تَحَقَّقِي]]».')) + '</p>';
  var picking = ui.selItem !== null && s.phase === 'answer';
  var bins = ex.bins.map(function (b, bi) {
    var inside = Object.keys(ui.where).filter(function (k) { return ui.where[k] === bi; }).map(Number);
    var chips = inside.map(function (i) {
      var st = judged ? (ex.items[i].bin === b ? ' right' : ' wrong') : '';
      return '<button type="button" class="tile small' + st + '" data-act="sort-item" data-i="' + i + '" data-k="si-' + i + '"' + dis(s) + '>' + H(ex.items[i].text) + '</button>';
    }).join('');
    return '<div class="sort-bin' + (picking ? ' ready' : '') + '" data-act="sort-bin" data-b="' + bi + '">' +
      '<button type="button" class="sort-bin-head" data-act="sort-bin" data-b="' + bi + '" data-k="sb-' + bi + '"' + (picking ? '' : ' disabled') +
      ' dir="' + dirOf(b) + '">' + H(b) + '</button><div class="sort-bin-body" dir="' + d + '">' + chips + '</div></div>';
  }).join('');
  /* بطاقات طويلة مع ثلاثة صناديق: الصناديق صفوفًا بعرض الشاشة كي لا تضيق الكلمات */
  var longCards = ex.items.some(function (it) { return String(it.text).length > 14; });
  return qHtml(ex.prompt, ex) + picHtml(ex) + '<div class="sort-pool" dir="' + d + '">' + pool + '</div>' +
    '<div class="sort-bins n' + ex.bins.length + (longCards ? ' long' : '') + '">' + bins + '</div>';
}
function exerciseHtml(ex, s) {
  var body = '';
  switch (ex.type) {
    case 'multiple_choice': body = exMC(ex, s); break;
    case 'true_false': body = exTF(ex, s); break;
    case 'fill_blank': body = exFill(ex, s); break;
    case 'matching': body = exMatching(ex, s); break;
    case 'classify': body = exClassify(ex, s); break;
    case 'find_error': body = exFindError(ex, s); break;
    case 'picture_choice': body = exPicture(ex, s); break;
    case 'order': body = exOrder(ex, s); break;
    case 'number_input': body = exNumber(ex, s); break;
    case 'listen_choice': body = exListen(ex, s); break;
    case 'word_bank': body = exWordBank(ex, s); break;
    case 'sequence': body = exSequence(ex, s); break;
    case 'sort': body = exSort(ex, s); break;
  }
  return passageHtml(ex) + body;
}
function instrRow(ex, s) {
  var ref = s.queue[s.pos];
  var canSpeak = speechRuns(ex, s).some(function (r) { return Speech.can(r.lang); });
  var out = '<div class="instr-row">' + (canSpeak ? '<button type="button" class="speak-btn" data-act="speak" data-k="speak" aria-label="' +
    esc(T('[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى السُّؤَالِ')) + '">' + icoSpeaker(28) + '</button>' : '') +
    '<p class="instr">' + H(instructionFor(ex)) + '</p></div>';
  var tools = '';
  var src = ex.src || (ref.lesson && ref.lesson.src);
  if (src) tools += srcChip(src);
  if (ref.guided) tools += '<span class="guided-badge">تَدْرِيبٌ مُوَجَّهٌ: لَا تَنْقُصُ الْقُلُوبُ</span>';
  if (ref.recap && s.phase === 'answer') {
    tools += '<button type="button" class="recap-btn" data-act="recap" data-k="recap">' + ico('book', 18) + '<span>ذَكِّرْنِي بِالْقَاعِدَةِ</span></button>';
  }
  if (tools) out += '<div class="q-tools">' + tools + '</div>';
  if (ref.guided && ex.hint && s.phase === 'answer') {
    out += '<div class="hint-box"><span class="g-tip-i" aria-hidden="true">؟</span><p dir="' + dirOf(T(ex.hint)) + '">' + HK(ex.hint) + '</p></div>';
  }
  return out;
}
function footHtml(ex, s) {
  if (ex.type === 'matching') {
    return '<div class="lesson-foot"><p class="sub" style="text-align:center;font-size:16px">' +
      esc(T('[[اضغط|اضغطي]] على بطاقة، ثم على ما يناسبها')) + '</p></div>';
  }
  return '<div class="lesson-foot"><button type="button" class="btn" data-act="check" data-k="check"' + (canCheck(ex, s) ? '' : ' disabled') + '>' +
    esc(T('[[تحقّق|تحقّقي]]')) + '</button></div>';
}
function sheetHtml(s) {
  var r = s.result;
  return '<section class="sheet ' + (r.ok ? 'ok' : 'bad') + '">' +
    '<div class="sheet-head"><span class="stamp" aria-hidden="true">' + ico(r.ok ? 'check' : 'x', 30, 3.2) + '</span>' +
    '<div style="flex:1;min-width:0"><p class="sheet-title">' + H(r.title) + '</p>' +
    (r.answer ? '<p class="sheet-text" style="font-size:21px;font-weight:700">' + r.answer + '</p>' : '') +
    (r.text ? '<p class="sheet-text" dir="' + dirOf(T(r.text)) + '">' + H(r.text) + '</p>' : '') + '</div>' +
    '<span class="sheet-mascot" aria-hidden="true">' + hoopoe(62, r.ok ? 'happy' : 'sad', false) + '</span></div>' +
    '<button type="button" class="btn ' + (r.ok ? 'ok' : 'bad') + '" data-act="next" data-k="next">متابعة</button></section>';
}
function retrySheetHtml(s, ref) {
  var r = s.result;
  return '<section class="sheet retry">' +
    '<div class="sheet-head"><span class="stamp" aria-hidden="true">' + ico('review', 28, 2.6) + '</span>' +
    '<div style="flex:1;min-width:0"><p class="sheet-title">' + H(r.title) + '</p>' +
    '<p class="sheet-text" dir="' + dirOf(T(r.text)) + '">' + HK(r.text) + '</p></div>' +
    '<span class="sheet-mascot" aria-hidden="true">' + hoopoe(62, 'idle', false) + '</span></div>' +
    '<button type="button" class="btn" data-act="retry-ex" data-k="next">' + esc(T('[[حَاوِلْ|حَاوِلِي]] مَرَّةً أُخْرَى')) + '</button>' +
    (ref.recap ? '<button type="button" class="btn ghost small" data-act="recap" data-k="recap-sheet">' + ico('book', 20) +
      '<span>ذَكِّرْنِي بِالْقَاعِدَةِ</span></button>' : '') +
    '</section>';
}
/* الصحيح مقابل الخطأ الشائع: الخطأ مشطوب ولا يُنطق */
function warnHtml(w) {
  if (!w) return '';
  return '<div class="warn-box">' +
    '<div class="warn-row ok">' + ico('check', 20, 3) + sayTap(w.right, 'warn-right') + '</div>' +
    '<div class="warn-row bad">' + ico('x', 20, 3) + '<s dir="' + dirOf(T(w.wrong)) + '">' + H(w.wrong) + '</s></div>' +
    (w.note ? '<p class="warn-note" dir="' + dirOf(T(w.note)) + '">' + HK(w.note) + '</p>' : '') + '</div>';
}
/* صورة هادفة داخل الشرح أو التمرين: تُعرض بعرضها المكتوب في الرسم، ولا تتجاوز عرض الشاشة */
function sceneHtml(svg) {
  return svg && /^\s*<svg[\s>]/i.test(svg) ? '<div class="ex-pic scene">' + svg + '</div>' : '';
}
function tellBody(t) {
  return sceneHtml(t.svg) + (t.text ? '<p class="g-p" dir="' + dirOf(T(t.text)) + '">' + HK(t.text) + '</p>' : '') +
    (t.table ? guideBlockHtml({ words: t.table }) : '') +
    (t.examples ? guideBlockHtml({ ex: t.examples }) : '') +
    warnHtml(t.warn);
}
function srcChip(src) {
  return '<span class="src-chip">' + ico('book', 15) + '<span>' + esc(T('الْكِتَابُ: ' + src)) + '</span></span>';
}
/* نوع بطاقة الشرح يحدّد عنوانها الصغير: قاعدة (الافتراضي)، أو كلمات، أو مشهد، أو نص قراءة */
var TELL_KICKER = { rule: 'قَاعِدَةٌ جَدِيدَةٌ', words: 'كَلِمَاتٌ جَدِيدَةٌ', scene: 'مَشْهَدُ الدَّرْسِ', reading: 'قَبْلَ الْقِرَاءَةِ' };
var RECAP_KICKER = { rule: 'تَذْكِيرٌ بِالْقَاعِدَةِ', words: 'تَذْكِيرٌ بِالْكَلِمَاتِ', scene: 'تَذْكِيرٌ بِالْمَشْهَدِ', reading: 'تَذْكِيرٌ بِالنَّصِّ' };
function tellHtml(ex) {
  return '<div class="step-card"><span class="step-kicker">' + (TELL_KICKER[ex.kind] || TELL_KICKER.rule) + '</span>' + (ex.src ? srcChip(ex.src) : '') +
    '<h2 class="step-title" dir="' + dirOf(T(ex.title)) + '">' + HK(ex.title) + '</h2>' + tellBody(ex) + '</div>';
}
function showHtml(ex, s) {
  var n = s.ui.shown;
  var steps = ex.steps.slice(0, n).map(function (st, i) {
    return '<li class="show-step' + (i === n - 1 ? ' new' : '') + '"><span class="show-n" aria-hidden="true">' + num(i + 1) + '</span>' +
      '<div>' + sayTap(st[0], 'show-line') + '<span class="show-note" dir="' + dirOf(T(st[1])) + '">' + HK(st[1]) + '</span></div></li>';
  }).join('');
  return '<div class="step-card"><span class="step-kicker">مِثَالٌ مَحْلُولٌ</span>' +
    '<h2 class="step-title" dir="' + dirOf(T(ex.title)) + '">' + HK(ex.title) + '</h2>' + sceneHtml(ex.svg) +
    '<ol class="show-steps" aria-live="polite">' + steps + '</ol>' +
    (n >= ex.steps.length ? warnHtml(ex.warn) : '') + '</div>';
}
function stepFoot(ex, s) {
  var last = ex.type === 'tell' || s.ui.shown >= ex.steps.length;
  var label = ex.type === 'tell' ? 'فَهِمْتُ' : (last ? 'مُتَابَعَةٌ' : 'الْخُطْوَةُ التَّالِيَةُ');
  return '<div class="lesson-foot"><button type="button" class="btn" data-act="step-next" data-k="step-next">' + label + '</button></div>';
}
function scrFailed() {
  return '<main class="screen"><div class="center-col empty">' + hoopoe(150, 'sad') +
    '<h1 class="h1">لا بأس!</h1><p class="sub">' + esc(T('نفدت القلوب هذه المرة. كل محاولة [[تعلّمك|تعلّمكِ]] شيئًا جديدًا.')) + '</p></div></main>' +
    '<div class="foot-actions"><button type="button" class="btn" data-act="retry" data-k="retry">' + ico('review', 24) + '<span>' +
    esc(T('[[أَعِدِ|أَعِيدِي]] الْمُحَاوَلَةَ')) + '</span></button>' +
    '<button type="button" class="btn ghost" data-act="exit-lesson" data-k="leave">العودة</button></div>';
}
function scrLesson() {
  var s = state.session;
  if (s.phase === 'failed') return scrFailed();
  var ref = s.queue[s.pos];
  var ex = ref.ex;
  var pct = Math.round(100 * s.solved / s.total);
  var top = '<div class="lesson-top"><button type="button" class="icon-btn" data-act="ask-exit" data-k="exit" aria-label="إغلاق الدرس">' + ico('x', 28, 2.8) + '</button>' +
    '<div class="progress" role="progressbar" aria-label="تقدّم الدرس" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' + pct + '"><span style="width:' + pct + '%"></span></div>' +
    '<span class="stat-i" style="font-size:19px;font-weight:800">' + icoHeart(26) + '<span aria-hidden="true">' + num(s.hearts) + '</span><span class="sr-only">القلوب: ' + num(s.hearts) + '</span></span></div>';
  if (isStep(ex)) {
    return '<div class="lesson" data-subject="' + ref.course.subject + '">' + top +
      '<div class="lesson-body">' + (ex.type === 'tell' ? tellHtml(ex) : showHtml(ex, s)) + '</div>' + stepFoot(ex, s) + '</div>';
  }
  var body = '<div class="lesson-body' + (s.anim === 'shake' ? ' shake' : '') + '">' + instrRow(ex, s) + exerciseHtml(ex, s) + '</div>';
  var foot = s.phase === 'feedback' ? sheetHtml(s) : (s.phase === 'retry' ? retrySheetHtml(s, ref) : footHtml(ex, s));
  return '<div class="lesson" data-subject="' + ref.course.subject + '">' + top + body + foot + '</div>';
}
function scrDone() {
  var d = state.lastDone;
  var p = activeProfile();
  var head = {
    lesson: '[[أَنْهَيْتَ|أَنْهَيْتِ]] دَرْسَ «' + d.title + '»',
    review: '[[أَنْهَيْتَ|أَنْهَيْتِ]] مُرَاجَعَةَ الْوَحْدَةِ',
    final: '[[اجْتَزْتَ|اجْتَزْتِ]] تَحَدِّيَ الْمَادَّةِ!',
    practice: '[[أَنْهَيْتَ|أَنْهَيْتِ]] التَّدْرِيبَ'
  }[d.kind];
  var stats = '<div class="stat-grid">' +
    '<div class="stat">' + icoStar(30) + '<span class="v">+' + num(d.stars) + '</span><span class="l">نجمة</span></div>' +
    '<div class="stat">' + icoTarget(30) + '<span class="v">' + num(d.acc) + '٪</span><span class="l">دقة الإجابات</span></div>' +
    '<div class="stat">' + icoSun(30) + '<span class="v">' + num(d.streak) + '</span><span class="l">' + streakLabel(d.streak) + '</span></div></div>';
  var stk = d.fresh.map(function (sd) {
    return '<div class="card sticker-card">' + stickerArt(sd, 64) + '<div><div class="sub" style="font-size:15px">' + esc(T('ملصق جديد في [[ألبومك|ألبومكِ]]')) +
      '</div><div style="font-size:21px;font-weight:800;line-height:1.35">' + esc(T(sd.title)) + '</div></div></div>';
  }).join('');
  return '<main class="screen"><div class="center-col done-wrap">' + hoopoe(170, 'cheer') +
    '<h1 class="h1 read">' + esc(T('[[أَحْسَنْتَ|أَحْسَنْتِ]] يَا ' + p.name + '!')) + '</h1>' +
    '<p class="sub read">' + H(head) + '</p>' + stats + stk + '</div></main>' +
    '<div class="foot-actions"><button type="button" class="btn" data-act="done-continue" data-k="done-continue">متابعة</button>' +
    (d.hadMistakes && d.kind !== 'practice' ? '<button type="button" class="btn ghost" data-act="practice-start" data-k="practice-mistakes">' +
      esc(T('[[تدرّب|تدرّبي]] على الأخطاء')) + '</button>' : '') + '</div>';
}
