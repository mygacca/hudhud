# Subject style: Islamic education, grade 2 (`islamic-g2`)

> أسلوب مادة التربية الإسلامية للصف الثاني وحدها: رأس المادة، وخريطة الوحدات، والجرد، وقواعد الآيات والأحاديث، والأنماط، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر كتاب العام مفرَّغاً بالطريقة «أ» في Drive (`islamic-g2-book.txt`، ص ١–٧٢، بالتشكيل كما طُبع، والآيات بالرسم العثماني، والصور موصوفة). الأقرب سابقةً: `islamic-g4` (قواعد الآيات والأحاديث والأنماط P21–P24) و`arabic-g2` (تشكيل كامل لطفل في السابعة، ومعرّف البند برقم صفحته).

**Version 1.2** · 10 Dec 2026 · 1.0 approved by the user's instruction «اكمل البناء وحدة وحدة دون توقف» (the same way `arabic-g2` 1.0 was approved); every point below takes the proposal written here.

This file is for this subject only. General rules: `01`, `03`, `04`. Patterns P21–P24 are defined in `05-subject-islamic-g4.md` (not yet in `03`); they are reused here with the grade-2 changes said below.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "islamic-g2", "subject": "islamic", "grade": 2, "title": "التربية الإسلامية", "source": "كتاب التربية الدينية الإسلامية، الصف الثاني الأساسي، كتاب العام (وزارة التربية والتعليم، ٢٠٢٥–٢٠٢٦): الوحدات ١–٤ (ص ٦–٧١)."}
```

- No `digits` field: Eastern digits are the default for a non-English course.
- Lesson source `islamic-g2-<unit>.hud`; delivered `deliver/islamic-g2-<unit>.hudhud.json`.

## Lesson map

The book: one year book, two terms, four units («أدبٌ واحترامٌ»، «إنسانٌ أنا»، «أماكنُ مشرّفةٌ وأشخاصٌ مكرّمون»، «خُلُقٌ كريمٌ»), 16 short lessons of 2–4 pages (قرآن، حديث، أخلاق، سيرة), each unit closing with «التّدريبات» (one page) and an activity or project (colouring, drawing). As in `islamic-g4`, book lessons are grouped into Hudhud units by a fixed rule: **the unit's Quran lessons** in one Hudhud unit, **the rest** in a second (unit 4 is short: its three lessons make one unit). Each book lesson gives one Hudhud lesson (the Duha lessons give two by verses); each Hudhud unit ends with a unit test (`<uid>lt`, P19). Each unit's «التّدريبات» and activity is a one-lesson revision unit `<uid>lr`: the book's items first, then the cumulative review (P20).

- Unit id `u<book unit>-1`, `u<book unit>-2`, revision `u<book unit>-x`. Lesson ids `u1-1l1`, `u1-1l2`, `u1-1lt`, `u1-xlr`.
- `order` = 1000 × book unit + 10 × group; revision 1000 × unit + 900.
- `label` = «الْوَحْدَةُ الْأُولَى: الدَّرْسَانِ ١–٢» / «الْوَحْدَةُ الْأُولَى: الدُّرُوسُ ٣–٥» / «الْوَحْدَةُ الْأُولَى: التَّدْرِيبَاتُ». `title` = the book lessons' names, fully vowelled, joined by «، ».

| Unit id | order | Book lessons (as printed) | Pages | Hudhud lessons |
|---|---|---|---|---|
| u1-1 | 1010 | ١ احترامُ الوقتِ (قرآن) · ٢ سورةُ العصرِ (قرآن) | ٦–١١ | l1 الوقت · l2 العصر · lt |
| u1-2 | 1020 | ٣ أحبُّ الخيرَ (حديث) · ٤ بطاقةُ الدّخولِ إلى قلوبِ الآخرين (أخلاق) · ٥ أدبُ الانصرافِ (أخلاق) | ١٢–١٩ | l1 · l2 · l3 · lt |
| u1-x | 1900 | التّدريبات · نشاط: القمرُ ومنازلُه | ٢٠–٢٢ | lr |
| u2-1 | 2010 | ١ نِعَمُ اللَّهِ تعالى (قرآن) · ٢ سورةُ الضُّحى (قرآن) | ٢٤–٢٩ | l1 الآيات ١–٥ · l2 الآيات ٦–١١ والسورة كاملة · lt |
| u2-2 | 2020 | ٣ خيرُ البيوتِ (حديث) · ٤ اعتمادُه ﷺ على نفسِه (سيرة) | ٣٠–٣٧ | l1 · l2 · lt |
| u2-x | 2900 | التّدريبات · المشروع: الشّهداءُ أحياء | ٣٨–٤٠ | lr |
| u3-1 | 3010 | ١ أماكنُ مُشرَّفةٌ (قرآن) · ٢ سورةُ التّينِ (قرآن) | ٤٢–٤٧ | l1 الآيات ١–٣ · l2 الآيات ٤–٨ والسورة كاملة · lt |
| u3-2 | 3020 | ٣ احترامُ الوالدَين (حديث) · ٤ رحلتُه ﷺ إلى بلادِ الشّامِ (سيرة) | ٤٨–٥٥ | l1 · l2 · lt |
| u3-x | 3900 | التّدريبات · نشاط: نباتاتٌ ذُكِرَتْ في القرآنِ الكريمِ | ٥٦–٥٨ | lr |
| u4-1 | 4010 | ١ انتصارُ الحقّ (قرآن) · ٢ الرّحمةُ (حديث) · ٣ حكمتُه ﷺ (سيرة) | ٦٠–٦٩ | l1 · l2 · l3 · lt |
| u4-x | 4900 | التّدريبات · نشاط: أحلى صورةٍ | ٧٠–٧١ | lr |

11 Hudhud units, about 30 lessons. No unit: the cover, introduction and contents (pp. 1–4), the unit covers (pp. 5, 23, 41, 59), the sources page (p. 72).

## Source and inventory

- **The text:** `islamic-g2-book.txt` in the subject's Drive folder, with its map `islamic-g2-map.txt`. A copy for the tutor skill (`grade-2/islamic.md`) was sent to the user on 9 Dec 2026 but is not in the skill yet; once it is, build from the skill. No notes file: keys are checked against the text only.
- **Reading the text:** pages separated by 73 `=` with the printed number; `##` a lesson; pictures in `[ ]`, speakers of a bubble in `[ ]` after the line.
- **What an item is:** each verse; each word meaning; each hadith (text, source); each line of a story frame («إطار»); each speech bubble of a warm-up; each item of each activity; each line of «أتعلّمُ منَ الدّرسِ»; «التقويم»; each line of «أقيّمُ ذاتي»; each item of «التّدريبات».
- **Item id** `<page>.<box><n>.<item>` with the item's own page (the converter adds `p`):
  `Z` تهيئة (`6.Z.1` the first bubble) · `Q` a verse (item = verse number: `8.Q.3`) · `M` printed word meanings (`25.M.3`) · `H` a hadith (`H.1` text, `H.2` source) · `S` a story frame or a taught paragraph (`35.S.2` = its second paragraph) · `A` نشاط (`A2.3` = activity 2, item 3) · `L` أتعلّمُ منَ الدّرسِ · `E` أقيّمُ ذاتي · `T` التقويم · `W` التّدريبات (`20.W5.2`) · `N` the unit's activity or project.
  Examples: `6.A1.2` (استثمار الوقت), `9.A3.4` (الحقّ ⇔ الباطل), `25.M.2` (سجى), `38.W1.3`.
- **Question reference** (short): `@src ص ٦، نشاط ١` · `@src ص ٨، الآيات` · `@src ص ٢٠، التّدريبات ٥`.
- **Keys the book does not print** (nearly all): a key is used only when the lesson's own text decides it and no teacher could argue it; the card shows that text.

## Verses and hadith (the subject's own rules, from `islamic-g4`)

1. **Verbatim from the book file, never typed from memory.** Verse text is copied from the lesson's verse block (the «﴿…﴾» lines of «أستمع وأتعلّم / أقرأ وأتعلّم / أقرأ بإتقان»), never from a fragment inside an exercise (the matching p. 8 writes «ٱلعَصرُ، تَوَاصَوا» without the Uthmani marks). Before delivery `ig2_vcheck.py` (working directory) confirms that every piece between ﴿ ﴾ in the unit, every `order` with `quran` joined, and every `fill` with `quran` completed, is a substring of the book's verse text (Unicode NFC, verse numbers and spaces normalised).
2. **Spelling:** the Uthmani rasm exactly as the book prints it (ٱ، ـٰ، ـۡ، ـٗ).
3. **Never spoken by the machine voice.** A verse, or a word quoted from a verse, appears only in: a `tell`'s text line, a `row:` second cell, a guide `p:`/`txt:`, or a question flagged `quran`. Word-meaning rows are written `row: <meaning> => ﴿word﴾`. No `show` and no `eg:` contains verse text.
4. **Allowed with verses:** `order` (verse words or short verses, 2–8 tiles), `fill` (a missing word; distractors are real words from the verses on the unit's cards), `mc` (verse options), `match` (flagged). **Never** `tf`, `err`, `wbank`, or an altered verse.
5. **Hadith:** verbatim with its source as printed («(أخرجه البخاري)»، «(صحيح مسلم)»); `order` of its words (the book's own task p. 33), `fill` of a key word, `mc` on its meaning. Never altered in `tf`/`err`.
6. **Reverence:** «ﷺ» or «صلّى اللَّهُ عليه وسلّم» as the book writes it, «رضي اللَّهُ عنه»، «عليه السّلام»، «اللَّهُ تعالى». **No drawing of the Prophet, prophets, companions, or any human figure; no drawing at all in Quran and seerah lessons.**

## Usual unit structure

1. **Guide card:** «مَاذَا سَنَتَعَلَّمُ؟», one short line per book lesson, and for Quran lessons the tip «[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى الْآيَاتِ بِصَوْتِ قَارِئٍ مَعَ أَهْلِكَ، ثُمَّ [[اقْرَأْهَا|اقْرَئِيهَا]]» (the engine cannot recite or listen).
2. **A Quran lesson (P21, grade 2):** verse card `q1` (`kind: reading`, `quran`, at most about five verses), words card `t1` (`kind: words`, rows meaning ⇒ ﴿word﴾), a content card for the lesson's printed meanings («أصل بين الآية ومعناها»); a guided `mc` on a meaning; then `match` of word ⇔ meaning (the book's own pairs), `match` word ⇔ opposite, `mc` meaning, `fill` of a verse word, `order` of verse words or of whole short verses («أرتّب الآيات بحسب ورودها»), `order` of the book's meanings by the surah's order (`joiner: " ← "`), `letters` for the book's crossword words (bare letters of the meaning's Quranic word as the book's grid writes it, without Uthmani marks, as a word-spelling task, not a verse), `sort` «عَمَلٌ صَالِحٌ / غَيْرُ صَالِحٍ».
3. **A hadith lesson (P22):** hadith card (text + source), its meaning card from the lesson's own activities; `order` of the hadith in 4–8 chunks, `fill` of its key word, `mc` meaning, `sort` of the book's behaviour lists (P23).
4. **An ethics or seerah lesson:** the warm-up bubbles or story frame as a reading card (`kind: reading`, the book's own text and vowelling); the book's «ألوّن الدائرة / أختار» → `mc`; «أصل» → `match`; «✔ / ✘» → one `sort` «صَحِيحٌ / غَلَطٌ» (production), `tf` in the test; «أرتّب الأحداث» → `order` with `joiner: " ← "`; fill-in boxes («[الصندوق]») → `fill` with the box words as options; «أقترح التصرّف» (P24) → `mc` only when the lesson states the behaviour.
5. **Pictures matched to sentences** («أصلُ العبارةَ بالصّورةِ»): the picture is replaced by its short Arabic description from the book file, and the match is sentence ⇔ description (production stays with `sort` and `order`).
6. **Unit test (P19 as in `islamic-g4`):** reminder cards `k1…` («تَذْكِرَةٌ: …»), 9–11 questions, about 40% production: one or two `err` on non-Quran statements, a `sort`, a verse `order`, a `match`, a `letters`, two `tf`, the rest `fill` / `mc`.
7. **Revision units:** one lesson `<uid>lr`: copies of the unit's cards, the book's «التّدريبات» items in order, then about six cumulative items (P20).

## Language and display

- Everything in Arabic; the child addressed with `[[masc|fem]]`; the book's first-person lines («أعتذرُ، وأُلقي التّحيّةَ») stay first person.
- **Full diacritics** on everything we write: cards, instructions, options, bridges, explanations, titles (grade 2, `01` §6). The book's own lines (story frames, bubbles, hadith, «أتعلّم من الدّرس») are copied with the book's printed vowelling, no vowels added; a word a question asks about is fully vowelled in the question.
- **A seven-year-old reader:** card text one or two short sentences; options one to four words; bridges short.
- Terms exactly as in the book (كفالةُ اليتيمِ، حسنُ الصّحبةِ، أدبُ الانصرافِ، الحجرُ الأسودُ، الرّاهبُ بَحيرى، بُصرى الشّام). Numbers in words and Eastern digits. An Arabic line ends with an Arabic word (or ﷺ, ﴾, «؟», «.»).
- **Two-option book items** (the monk, the caravans, p. 53) get a third, plainly wrong option, never a second valid one.
- **Pictures:** none drawn; descriptions replace them. Library pictures for stickers only.

## Sensitive content

- **«الشّهداءُ أحياء» (project, pp. 39–40) and «واجبنا تجاه أبناء الشّهداء» (p. 33):** colouring the verse and writing a letter are manual and personal: excluded. The duty to orphans is taught from the hadith and the Prophet's ﷺ care of Ja'far's children, as the book states it.
- **Ja'far «استُشهِدَ في قتالِ الأعداءِ»:** the story frame keeps the book's sentence; questions ask about the Prophet's ﷺ care for his children, never about the fighting.

## Traps specific to this subject (each gets an independent question when its unit comes)

- **Word meanings:** ٱلۡعَصۡرِ = الزّمن; تَوَاصَوۡاْ = تناصحوا; ٱلۡحَقِّ = القرآن الكريم (not «الصّدق»); ٱلصَّبۡرِ = تحمّل الصّعاب; ٱلضُّحَىٰ = أوّل النّهار (not آخره or وسطه); سَجَىٰ = سكن وأظلم; مَا وَدَّعَكَ = ما تركك; قَلَىٰ = هجر; ٱلۡأُولَىٰ = الحياة الدّنيا; ٱلۡأٓخِرَةُ = الجنّة; عَآئِلٗا = فقيراً (not غنيّاً); ضَآلّٗا … فَهَدَىٰ = أرشد; يَتِيمٗا = الصّغير الّذي مات أبوه; تَقۡهَرۡ = تؤذي ≠ تَنۡهَرۡ = تزجر; ٱلسَّآئِلَ = المحتاج; أَحۡسَنِ تَقۡوِيمٖ = أحسن صورة; أَسۡفَلَ سَٰفِلِينَ = آخر العمر; غَيۡرُ مَمۡنُونٖ = دائم; ٱلۡفَتۡحُ = دخول مكّة المكرّمة ≠ ٱلنَّصۡرُ = الفوز; أَفۡوَاجٗا = جماعات كثيرة.
- **Opposites (Asr, Duha):** الصّالح ⇔ السّيّئ، الخسر ⇔ الفوز، الصّبر ⇔ الضّجر، الحقّ ⇔ الباطل؛ اللّيل ⇔ النّهار، الآخرة ⇔ الأولى، يعطيك ⇔ يمنعك.
- **Al-Tin's places:** التّين والزّيتون → بلاد الشّام (بيت المقدس); طور سينين → جبل في سيناء، كلّم اللَّه عنده موسى عليه السّلام; البلد الأمين → مكّة المكرّمة (الكعبة)، بُعث فيها محمّد ﷺ; عيسى عليه السّلام في بيت المقدس. The book's W2.1 «جبل الطّور في فلسطين» is false (in Sinai).
- **Greetings:** «السّلام عليكم» is said on arriving **and** on leaving (the book's p. 18 list); «إلى اللّقاء» and «تُصبحون على خير» are for leaving (the second before sleep, never as a welcome, p. 19); «صباح الخير» is a morning greeting on meeting, not for leaving. Replying with better: «وعليكم السّلام ورحمة اللَّه».
- **Hifz al-lisan / hifz al-yad** (p. 12, W5): الصّدق والكلام الطّيّب = اللّسان؛ عدم أخذ الأغراض وعدم الإيذاء = اليد.
- **Kafalat al-yatim:** رعايته والإحسان إليه (two right options in the book, «ألوّن كلّ دائرة»: asked as `sort`), not الإساءة; material help = gifts, moral = respect and the good word (the book's W2.2 «ماديّاً بالكلمة الطّيّبة» is false).
- **The Prophet's ﷺ family:** his father عبد اللَّه died before his birth; his mother آمنة بنت وهب when he was six; his grandfather عبد المطّلب when he was eight; then his uncle أبو طالب cared for him. He herded sheep in Makkah.
- **The journey to Sham:** Quraysh's caravans: الشّام صيفاً، اليمن شتاءً (the book's W2.3 «الشّام شتاءً» is false); the city بُصرى الشّام; the monk بَحيرى; he told أبا طالب to go back and beware of the Jews; order of events (arrived → the monk saw him → told Abu Talib).
- **The Black Stone:** the Prophet ﷺ spread his garment, put the stone on it, each chief held a side, then he ﷺ placed it; not عبد المطّلب, not the chiefs alone.
- **Mercy:** الرّحمة = الرّقّة واللّين (not القوّة); its opposite القسوة; three kinds: بالإنسان، بالحيوان، بالنّبات; a name of Allah for mercy: الرّحمن (in the hadith).
- **Parents:** «أمّك» three times, then «أبوك»; حسن الصّحبة = المعاملة الحسنة; حملتني أمّي تسعة أشهر (not أسابيع).

## Fixed people and scenes

None registered and none drawn. The warm-up children have no names (except أحمد وكريم وسعيد, p. 64, from the story); they are referred to by their words.

## Excluded, with reasons (starting set)

- **Reading aloud and reciting** («أستمع ثمّ أقرأ»، «أقرأ بإتقان» as a recitation task, the teacher's cloud): the engine cannot hear the child; the verses are on cards and ordered.
- **Oral talk and group work** («أعبّر شفويّاً»، «أتعاون مع أصدقائي»), **personal and self-assessment items** («أقيّم ذاتي»، «هل قمت بزيارة…»، «أحبّ أن أكون في المستقبل»، «ماذا ستتصرّف لو كنت معهم»، «لمن تعطي الرّقم… ولماذا»'s «لماذا»), **open evaluation questions with no printed answer** («عدّد بعض نعم اللَّه عليك»، «كيف تعبّر عن حبّك…»، «اكتب موقفاً…»): the answer is the child's own.
- **Drawing, colouring and tracing** (the moon's phases drawing, the plants page, «لوّن الآية»، «ارسم بطاقة»، «أصل بين النّقاط»، «أمرّر قلمي» as a tracing task — its printed meanings are kept), **the maze** (p. 67: both exits are right), **«أحلى صورة»** (a class activity with a mirror).
- **The empty second line of «أتعلّمُ منَ الدّرسِ»** (the child writes it).

## Engine features needed

1. **No recitation:** no listening to the child, no recorded reciter. Substitute: the guide tip; recitation tasks excluded.
2. **The Quran font on cards and matching:** a verse on a `tell` card or in `match` shows in the ordinary font. Substitute: verses between ﴿ ﴾; verse production through `order`, `fill`, `mc` (shown in the Quran font).
3. **No handwriting or Arabic typing:** `letters`, `fill`, `order`.

## Notes from building (v1.1)

- **Built (9 Dec 2026): the whole subject**, without stopping at the user's request: 11 units (u1-1, u1-2, u1-x, u2-1, u2-2, u2-x, u3-1, u3-2, u3-x, u4-1, u4-x), 27 lessons, 318 questions; 364 inventory items, 45 excluded with their reason. All `check.py` passes (one production warning, u3-1l2 at 38%) and every unit passed `ig2_vcheck.py`. Course file in Drive `islamic-g2.hudhud.json` (309 KB) and `islamic-g2-contents.txt`.
- **Uthmani text renders well** in the engine's Naskh font on cards and in the Quran font in `mc`/`fill`/`order` (checked on a render of Duha 1–6 and Nasr; only U+065E in «خَيۡرٞ» falls back from the Quran font to Naskh). A verse card of 6 verses (about 300 characters) fits one screen.
- **`ig2_vcheck.py`** (working directory; kept in this file's spirit, not in the project): NFC, digits and ﴿ ﴾ stripped, spaces collapsed; checks every ﴿…﴾ piece (skipping pieces with `___`), every `order` with `quran` joined by spaces, every `fill` with `quran` completed, and each of its options. A blank must be a whole verse word (a prefix such as «بِـ» stays inside the word).
- **Every card or question holding a verse carries `quran`** (the user's request, 10 Dec 2026, as in `islamic-g4`): words cards and reminder cards too, not only the verse cards. In engine 3.3 the flag on a card keeps its speech silent but does not switch it to the Quran font (only options, blanks and tiles switch). A `wbank` never carries a verse, not even in its bridge.
- **Verse in a `row:`:** always the second cell; a verse in the first cell is spoken (one slip caught in u2-x before delivery).
- **Lesson shape that worked:** Quran lessons: verse card `q…` → words card → guided meaning `mc` → `match` meanings → `match` opposites or verse parts → `order` of words (≤6 tiles) and of whole verses (3 tiles) → `fill` with distractors from the same passage → `letters` for the book's crossword words (bare letters, flagged `quran`). Hadith and seerah lessons: reading card with the book's lines as `row:` (line ⇒ short label), `order` of events with `joiner: " ← "`, `sort` for every ✔/✘ and «ألوّن الدائرة» list.
- **Picture-matching exercises** became `match` of the sentence with a short description from the book file; when two pictures could carry either sentence (p. 36 ex. 5) they were excluded.
- **Keys not printed but forced by the book:** the father's name (p. 34, p. 38 W1.4) by elimination (the same options name his grandfather and uncle); «تسعة أشهر» from the box (p. 50); the farewell phrases (p. 18). W4.1 of unit 3 (why summer to Sham, winter to Yemen) excluded: the book gives no reason.
- **Engine limits met:** `err` marks one whole token (not «وَ*…*»); an inventory line may not contain « | »; a 3-bin `sort` with three short items fits.
- **Stickers used:** clock, bird, book, sunny, house, apple, camel, fish, paw.

## Change log

- **1.2** (10 Dec 2026): the `quran` flag added to 18 cards with verses, and 3 word-bank bridges rephrased without the verse (u1-1, u1-x, u2-1, u2-x, u3-1, u3-x, u4-1, u4-x), at the user's request; no question changed otherwise.
- **1.1** (9 Dec 2026): the whole subject built (11 units, 27 lessons, 318 questions); the greetings trap corrected (السّلام عليكم also on leaving); notes on rendering, the verse check, lesson shapes, forced keys, engine limits.
- **1.0** (9 Dec 2026): first version, from the whole book text (`islamic-g2-book.txt`, method «أ», pp. 1–72) and its map: 11 units (Quran lessons together, the rest together, unit 4 in one; one-lesson revision units), item ids by page, the verse and hadith rules of `islamic-g4` with the book's Uthmani rasm, full diacritics, traps, exclusions, sensitive items, engine needs.
