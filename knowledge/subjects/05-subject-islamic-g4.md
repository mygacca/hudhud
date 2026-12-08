# Subject style: Islamic education, grade 4 (`islamic-g4`)

> أسلوب مادة التربية الإسلامية للصف الرابع وحدها: رأس المادة، وخريطة الوحدات، والجرد، وقواعد الآيات والأحاديث، والأنماط المتوقَّعة، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر نصٌّ مكتوب للكتاب كله بلا فواصل صفحات وبلا وصف للصور؛ فالصفحة من الفهرس، ونشاط الصورة يُستبعد. الآية لا تُكتب من الذاكرة ولا تُعدَّل ولا تُقرأ بصوت آلي أبدًا.

**Version 1.1** · 4 Nov 2026 · 1.0 approved by the user the same day («اكمل»): every point marked (ask) as proposed

This file is for this subject only. General rules: `01`, `03`, `04`. The closest precedent is `social-g4` (same grade, same kind of source text, same grouping of short book lessons); its patterns for definitions, lists, correction, order and the unit test are reused here.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "islamic-g4", "subject": "islamic", "grade": 4, "title": "التربية الإسلامية", "source": "كتاب التربية الإسلامية، الصف الرابع الأساسي، كتاب العام (وزارة التربية والتعليم، ٢٠٢٥–٢٠٢٦): الوحدات ١–٥."}
```

- No `digits` field: Eastern Arabic digits everywhere (the engine drops the field from a course added through the parent panel).
- Lesson source `islamic-g4-<unit>.hud`; delivered `deliver/islamic-g4-<unit>.hudhud.json`.

## Lesson map **(ask: grouping and order)**

The book: five units of five short lessons (3–5 pages), each in one domain (تلاوة، استحفاظ، حديث، أخلاق، عقيدة، سيرة), each unit closing with «تدريبات الوحدة» (4–5 small items). As in `social-g4`, book lessons are grouped into Hudhud units, here by one fixed rule: **lessons 1–2** and **lessons 3–5** of each book unit. Each book lesson gives one Hudhud lesson; each Hudhud unit ends with a unit test (`<uid>lt`). The book's unit exercises are too few for a lesson of their own, so each revision unit is **one lesson** `<uid>lr`: the book's exercise items first, then the cumulative review (P20).

- Unit id `u<book unit>-1` (lessons 1–2), `u<book unit>-2` (lessons 3–5), revision `u<book unit>-x`. Lesson ids `u1-1l1`, `u1-1l2`, `u1-1lt`, `u1-xlr`.
- `order` = 1000 × book unit + 10 × group; revision 1000 × unit + 900.
- `label` = «الْوَحْدَةُ الْأُولَى: الدَّرْسَانِ ١–٢» / «الْوَحْدَةُ الْأُولَى: الدُّرُوسُ ٣–٥» / «الْوَحْدَةُ الْأُولَى: تَدْرِيبَاتُ الْوَحْدَةِ». `title` = the book lessons' names as printed, joined by «، ».

| Unit id | order | Book lessons (as printed) | Pages | Hudhud lessons |
|---|---|---|---|---|
| u1-1 | 1010 | الوحدة الأولى (صدق وبر) ١ من سورة النحل (تلاوة ١٤–١٨) · ٢ من سورة النحل (استحفاظ ٦٨–٦٩) | ٨–١٥ | 2 + test |
| u1-2 | 1020 | ٣ التاجر الصدوق · ٤ بر الوالدين · ٥ من صفات الله تعالى (الله القوي) | ١٦–٢٨ | 3 + test |
| u1-x | 1900 | تدريبات الوحدة الأولى | ضمن ٢٤–٢٨ | 1 (exercises + review) |
| u2-1 | 2010 | الوحدة الثانية (حقوق ويُسر) ١ النظافة وأثرها في سلامة البيئة · ٢ الإسلام دين اليسر | ٢٩–٣٥ | 2 + test |
| u2-2 | 2020 | ٣ حقوق وهبني الله إياها · ٤ إيذاء قريش للنبي ﷺ وأصحابه · ٥ من سورة الأعلى (١–٩) | ٣٦–٤٩ | 3 + test |
| u2-x | 2900 | تدريبات الوحدة الثانية | ضمن ٤٤–٤٩ | 1 |
| u3-1 | 3010 | الوحدة الثالثة (تقوى وأدب) ١ التوكل على الله تعالى · ٢ من سورة البلد (١١–١٨) | ٥٠–٥٧ | 2 + test |
| u3-2 | 3020 | ٣ تقوى الله تعالى وحسن الخلق · ٤ آداب الحديث في الإسلام · ٥ من سورة عبس (١–١٦) | ٥٨–٦٩ | 3 + test |
| u3-x | 3900 | تدريبات الوحدة الثالثة | ضمن ٦٥–٦٩ | 1 |
| u4-1 | 4010 | الوحدة الرابعة (إيمان ورحمة) ١ القرآن الكريم (نزوله – حفظه) · ٢ شعب الإيمان | ٧٠–٧٧ | 2 + test |
| u4-2 | 4020 | ٣ من سورة الأنعام (١٦١–١٦٣) · ٤ آداب اللباس في الإسلام · ٥ الهجرة إلى الحبشة | ٧٨–٨٨ | 3 + test |
| u4-x | 4900 | تدريبات الوحدة الرابعة | ضمن ٨٤–٨٨ | 1 |
| u5-1 | 5010 | الوحدة الخامسة (قرآن ونجاة) ١ من سورة الليل (١–١١) · ٢ سبل التقرب إلى الله تعالى | ٨٩–٩٦ | 2 + test |
| u5-2 | 5020 | ٣ آداب الاستئذان والزيارة · ٤ من سورة الأنعام (٩٥–٩٨) · ٥ الطائف – الإسراء والمعراج | ٩٧–آخر الكتاب | 3 + test |
| u5-x | 5900 | تدريبات الوحدة الخامسة | آخر الكتاب | 1 |

15 Hudhud units, 25 book lessons. The grouping keeps related lessons together (the two Nahl lessons; taqwa, manners of speech and Abasa's "do not turn away"; the two seerah lessons stay with their own unit).

## Source and inventory

- **The text** **(ask: where it lives)**: the tutor skill's `islamic.md` (`ls /mnt/skills/*/student-tutor/references/grade-4/islamic.md`), read in place, 1840 lines; map `texts/islamic-g4/00-map.txt` with each lesson's line range. Proposed: not copied into the project (124 KB) while space is short; if the skill is not enabled in a later conversation, ask the user to enable it or copy the file to `texts/islamic-g4/book.md`. `islamic-notes.md` beside it is the tutor's answer sheet: used only to double-check a key, never as a source of content.
- **No page breaks, no picture descriptions:** a lesson's pages are its range in the contents table; an activity resting on a picture is excluded with its reason.
- **What an item is:** each verse; each word meaning; each hadith (text, narrator); each line of «أتعلم من الآيات / أستنتج / أكتشف / أتعلم وأقرر / أفكر وأناقش»; each item of a printed list; each story or opening paragraph (one item, plus one per fact asked); each item of «الأنشطة», «التقويم» and «تدريبات الوحدة».
- **Item id** `<lesson's first page>.<box><n>.<item>` (the converter adds `p`):
  `Q` verse (item = verse number: `8.Q.14`) · `H` hadith or a quoted saying (`H1.1` text, `H1.2` narrator; `H2` a second hadith in the lesson) · `M` word meanings · `S` content (S0 the opening paragraph or story, S1 the first heading…) · `A` الأنشطة (A2 = activity 2) · `T` التقويم · `W` unit exercises (first page of the unit's last lesson) · `X` «للوالدين»، «نشاط لا صفي» (excluded).
  Examples: `8.Q.15`, `8.M.2` (رواسي), `16.H1.1`, `50.S1.1` (تعريف التوكل), `24.W4.1`.
- **Question reference:** `@src الدرس ١ من سورة النحل (ص ٨–١١)، التقويم ١` · `… ، أتعلم من الآيات` · `@src تدريبات الوحدة الأولى، ١`.
- **Keys the book does not print:** a key is used only when the lesson's own text states it and no teacher could argue it; the card shows that text. The tutor notes help check, never decide.

## Verses and hadith (the subject's own rules)

1. **Verbatim from the file, never typed from memory.** Verse text is copied by script from the lesson's «أتلو وأفهم / أفهم وأحفظ» block, never from a fragment quoted inside an activity (those are spelled differently). Before delivery a check (`islamic-g4_check.py`, written with the first unit) confirms that every verse piece in the unit (card text, `fill` with its answer in place, `order` items joined, verse options) is a substring of the file's verses, and every hadith piece of the file's hadith text.
2. **Spelling (ask):** the file writes the verses in standard (imla'i) spelling with full diacritics, not the Uthmani rasm of a printed mushaf. Proposed: keep the file's spelling, as it is the only text we have.
3. **Never spoken by the machine voice.** The engine reads nothing of a question flagged `quran`, but it **does** read aloud, on a tap, a card's `row:` first cell, `eg:` lines, `ok:`/`no:` lines and every `show` step, also in Arabic. So a verse, or a word quoted from a verse, appears **only** in: a `tell`'s text line, a `row:` second cell, a guide `p:`/`txt:`, or a question flagged `quran`. Word-meaning cards are written `row: <meaning> => <Quranic word>` so the Quranic word sits in the silent cell. No `show` ever contains verse text. Every question with any verse text carries `quran`.
4. **Allowed with verses:** `order` (verse words or short verses, ≤8 tiles), `fill` (a missing word; distractors are real words from the same passage), `mc` (verse options; or a meaning question with the flag), `match` (flagged, for the book's verse ⇔ lesson tasks). **Never** `tf`, `err`, `wbank` or any altered verse, not even as a distractor.
5. **Hadith:** verbatim with its narrator as printed; `order` of chunks (the book's own task), `fill`, `mc` on the narrator or meaning. Never altered in `tf`/`err`. The collection number («أخرجه الترمذي ١٢٠٩») stays on the card and is never asked (editions differ).
6. **Reverence:** «ﷺ» after the Prophet's name, «رضي الله عنه/عنها/عنهما», «عليه السلام», «الله تعالى» exactly as in the book. **No drawing of the Prophet, prophets, companions or angels, and no human figure in seerah or Quran lessons.**

## Usual unit structure

A Quran lesson: verses, word meanings, «أتعلم من الآيات», activities (the first is always «أتلو… تلاوة تجويدية بعد استماعي لها»), evaluation. A hadith lesson: an opening line, «أقرأ وأحفظ», meanings, «أفكر وأناقش», «أستنتج», activities, evaluation. An ethics, creed or seerah lesson: a story or paragraph, content headings, «أستنتج / أكتشف / أتعلم وأقرر», activities, evaluation.

1. The guide card holds «مَاذَا سَنَتَعَلَّمُ؟», a short explanation of each book lesson, and for Quran lessons the tip «[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى الْآيَاتِ بِصَوْتِ قَارِئٍ مَعَ أَهْلِكَ، ثُمَّ [[اتْلُهَا|اتْلِيهَا]]» (the engine cannot recite or listen).
2. Each concept: `tell` (definition, list or verses), a `show` on an item **not** asked (never with verse text), a guided question, then independent ones (P02). Verses and word meanings: a `tell` and a guided question, no `show` (as for reading texts, `01` 2-4).
3. Each Hudhud unit ends with its test; each revision unit is the book's exercises followed by the cumulative review.

**Patterns reused from `social-g4`:** definitions → `match` / `cls` / `letters`; a printed list → `sort` «مِنْهَا / لَيْسَتْ مِنْهَا»; «ضع ✓ وصحح» → `tf` then `err` on the same statement (non-Quran only); events → `order` with `joiner: " ← "`; the odd one out → `mc`; unit test P19 adapted (two `err`, a `sort`, an `order`, a `match`, `tf` on traps, `letters`; reminder cards `k1…`).

**New patterns expected** (proposed for `03` with the first unit that uses them):
- **P21 Quran passage** (تلاوة / استحفاظ): verses card(s) `q1` (`kind: reading`, `quran`, at most about five verses or 350 characters a card), meanings card (`kind: words`, rows meaning ⇒ word), «أتعلم من الآيات» card; questions: `match` word ⇔ meaning, `mc` meaning, `fill` on a verse, `match` verse ⇔ lesson, `mc` «أَيُّ آيَةٍ تَدُلُّ عَلَى…؟». A memorisation lesson (استحفاظ) adds `order` of verse words and of short verses (the book's «أكمل بذكر الآيات»); a recitation lesson (تلاوة) leans on meanings.
- **P22 Hadith:** hadith card (narrator + text + reference), meanings, explanation; `order` of the hadith in 5–8 chunks, `fill` of its key word, `mc` on the narrator, `match` of its commands with their meanings (the book's «أصنف الوصايا»).
- **P23 Behaviour table** («أحب أن / أكره أن»، «أفعل / لا أفعل»، «أحرص على / أتجنب»، «البر / العقوق»): `sort` into the book's two columns (production), only when the lesson's text decides every row; a row of personal feeling is excluded.
- **P24 What do you do if…** («ماذا تفعل لو»، «اختر الحل»، «تصرف في المواقف»): `mc` with the book's options; an open «التصرف» column becomes `mc` only when the lesson states the behaviour (accept the apology, return the pen and apologise).

## Language and display (ask when in doubt)

- Everything in Arabic. Addressing the child with `[[masc|fem]]`; the book's first-person lines («أحترم والدي») stay first person in sort items.
- Diacritics: grade 4, only where ambiguous, **and** on every name and term the first time a card shows it (أَبُو سَعِيدٍ الْخُدْرِيُّ، أَبُو ذَرٍّ، النَّجَاشِيُّ، جَعْفَرُ بْنُ أَبِي طَالِبٍ، زَيْدُ بْنُ حَارِثَةَ، عَبْدُ اللَّهِ بْنُ أُمِّ مَكْتُومٍ، شِعْبُ أَبِي طَالِبٍ، غَارُ حِرَاءٍ، التَّوَكُّلُ، التَّوَاكُلُ، إِمَاطَةُ الْأَذَى). Verses always as fully marked in the file.
- Terms exactly as in the book (أصحاب الميمنة، شعب الإيمان، التاجر الصدوق الأمين، سدرة المنتهى، البراق).
- Numbers in words and Eastern digits (ثَلَاثَةٌ وَعِشْرُونَ عَامًا، ١١٤ سُورَةً، ٨٣ صَحَابِيًّا). An Arabic line ends with an Arabic word (or ﷺ, ﴾).
- Two-option book items always get a third option, plainly wrong, never a second valid one.
- Pictures are rare: a small board where it carries evidence (the tree of the branches of faith, as the hadith's own image; the route of al-Isra' and al-Mi'raj as places and arrows; the two groups of Surat al-Layl side by side). Raw svg in `islamic-g4-<unit>_pics.py` as in `social-g4`. Sticker pictures from the library.

## Sensitive content (ask)

- **Political items:** «ماذا تتوقع لأهل غزة… من قبل الصهاينة المحتلين» (unit 2 exercises), the picture of «أطفال الحجارة» and the prayer for them, «مكانة بيت المقدس» discussion (unit 5 lesson 2), «أقترح سبلاً لتحرير المسجد الأقصى» (unit 5 lesson 5): excluded as opinion or picture questions; facts the book states plainly stay (al-Isra' is from al-Masjid al-Haram to al-Masjid al-Aqsa in Jerusalem; the event shows the mosque's importance to Muslims).
- **«الحراسة في سبيل الله» (unit 5 lesson 2):** taught in the book's own words («حراسة حدود البلاد وحماية الوطن»), with the hadith and the book's choices for being faithful to the homeland (love it and keep it clean, learn, strengthen ties); no violent wording added, no picture.
- **Hardship in the seerah** (Bilal under the rock, the boycott hunger, the stoning at Ta'if): the reading card keeps the book's text, but questions ask about patience, reasons, people, places and the Prophet's ﷺ supplication, never about the details of the harm. No picture.

## Traps specific to this subject (each gets an independent question when its unit comes, in the book's wording)

- **التوكل** = relying on Allah **with** work; **التواكل** = relying on Allah while leaving work (the book's examples: neglected study and asked for success → تواكل).
- **Word meanings easily swapped:** رواسي جبالاً ثوابت (not rivers); سبلاً طرقاً (not cities); غثاء يابساً، أحوى أسود; مسغبة مجاعة، مقربة قرابة في النسب، متربة فقر شديد; تصدى تقبل عليه ≠ تلهى تتشاغل; بضع ما بين الثلاثة إلى التسعة; الإصباح أول النهار، حسباناً بحساب دقيق.
- **Two Nahl passages:** 14–18 (sea, mountains, rivers, roads, stars) vs 68–69 (the bee). Three uses of the sea: fresh meat, ornaments, ships for trade and travel.
- **Narrators:** أبو سعيد الخدري (التاجر الصدوق)، ابن عباس (علموا وبشروا… and عينان لا تمسهما النار — both his)، أبو ذر (اتق الله حيثما كنت)، أبو هريرة (شعب الإيمان).
- **The Quran:** began in Ramadan on Laylat al-Qadr (not Sha'ban), in the cave of Hira' in Makkah, over 23 years, 114 surahs, revealed **in parts** (not at once) for two reasons; brought by Jibril عليه السلام.
- **Branches of faith:** «بضع وسبعون»; the highest «لا إله إلا الله», the lowest removing harm from the road, and modesty a branch; throwing rubbish is **not** removing harm.
- **The ease hadith:** three counsels العلم، التيسير، الحلم; the cure for anger is silence (and seeking refuge in Allah).
- **Abasa:** the companion عبد الله بن أم مكتوم; the Prophet ﷺ turned away because he was busy with Makkah's leaders hoping for their Islam (not because he was sure of Ibn Umm Maktum's Islam).
- **Al-Layl:** giving, piety and believing in الحسنى → اليسرى; miserliness, self-sufficiency and denial → العسرى. Allah swears by the night, the day and His own Self who created male and female.
- **Al-An'am 95:** «يخرج الحي من الميت» = the dead seed gives a green plant; «ومخرج الميت من الحي» = the dry grain from the living plant (easily swapped). Verse 97 is the one about knowledge. «الحسنة بعشر أمثالها» is the book's statement in an activity (from the verse before the lesson's verses): taught on a card as the book says, never as part of 161–163.
- **Seerah:** Quraysh's two reasons for enmity (idols; fear of losing status); the sun in the right hand and the moon in the left; the boycott in شعب أبي طالب lasted three years (two event lines in the book can swap places: never both in one `order`). Habasha: 83 companions, a just king النجاشي, جعفر بن أبي طالب spoke, the reason was torture (not poverty or war), some returned on false news of Makkah's Islam. Ta'if: with زيد بن حارثة (not زيد بن ثابت, not أبو بكر), hoping for their guidance, met with refusal. الإسراء = al-Haram → al-Aqsa; المعراج = al-Aqsa → the heavens; prayer made obligatory that night; أبو بكر called الصديق.
- **Names of Allah:** القوي = all strength comes from Him; القادر = all glorify His power; الرحمن = all need His mercy; «لا يعجزه شيء» is القوي, «لا يغيب عن علمه شيء» is not.
- **Manners:** no two whispering without the third; stand to the right or left of the door, not facing it; if not admitted, leave calmly; ask permission before leaving; do not stay long; keeping clothes clean is «مسؤوليتي»; the aims of clothing: obedience to Allah, covering and beauty.

## Fixed people and scenes

None registered and none planned: seerah and Quran lessons have no human figures (reverence rule). Ethics lessons are taught in words; a boy or girl in a home scene would only be drawn if a question needs it, then proposed for the registry.

## Excluded, with reasons (starting set)

- **«أتلو الآيات… تلاوة تجويدية بعد استماعي لها»** (activity 1 of every Quran lesson) and **«أختار مقطعاً وأحفظه وأنشده»**: the engine cannot hear the child and never recites the Quran; the guide tip sends the child to a reciter with family.
- **Picture activities** («أتأمل الصورة»، «أوازن بين الصورتين»، «أسمي مكونات الصورة»): no description in the source; facts the text writes are kept.
- **Personal, feeling and self-assessment items** («صف شعورك»، «اذكر موقفاً مررت به»، «قوّم ذاتك»، «حدد ثلاثة أعمال تؤديها كل يوم»، «ما الصفات التي تراها في والديك»، «اكتب رسالة»، «بين رأيك في المواقف»): the answer is the child's own.
- **Open suggestions with no printed answer** («اقترح حلولاً تمنعه من الغش» beyond the book's example, «اقترح أعمالاً للمحافظة على نظافة…»، «تأمل في الكون واذكر ثلاثة مظاهر»): nothing from memory.
- **Out-of-class and family activities** («نشاط لا صفي»، «ابحث بمساعدة الحاسوب»، «الصق صوراً»، «للوالدين»): manual or for parents.
- **Political opinion items** (see «Sensitive content»).

## Engine features needed

Told to the user with this proposal; engine changes happen outside this project.

1. **The Quran font on cards, matching and sorting:** the engine shows verses in the Quran font only in `mc`, `fill`, `order` (and `tf`, forbidden here). On a `tell` card, in `match`, `sort`, `cls` and a passage, a verse appears in the ordinary font. Substitute: verses on cards between ﴿ ﴾ in the ordinary font; verse production through `order`, `fill`, `mc`.
2. **Tap-to-hear ignores `quran` on cards:** a card's `row:` first cell, `eg:`, `ok:`/`no:` and `show` steps are spoken on a tap in Arabic too. Substitute: rule 3 above (verses only in silent places).
3. **No recitation:** no listening to the child, no recorded reciter. Substitute: the guide tip; recitation activities excluded.
4. **`digits` dropped** from a course added through the parent panel: Eastern digits throughout (as in `social-g4`).

## Notes from building (v1.1)

- **Verse check:** `subjects/islamic-g4_check.py` in the project (copy it to disk, run `python3 islamic-g4_check.py deliver/<unit>.hudhud.json` after `check.py`). It compares after Unicode NFD (shadda and vowel order differ between typed text and the file), strips verse numbers and ﴿ ﴾, and accepts a verse piece only if it is a substring of the file's verse blocks or its «قال تعالى» lines. Every Quran quote is written between ﴿ ﴾ so the check finds it.
- **Rendering (u1-1 screenshots):** ﴿ ﴾ show as proper ornate brackets; a word card `row: <meaning> => ﴿word﴾` puts the Quranic word on the right without a speaker and the meaning on the left with the speaker. A verse card of two long verses (about 330 characters) fits one screen.
- **Quran lesson shape (u1-1, P21):** verse cards `q1`, `q2` (`kind: reading`, `quran`), words card `t1`, then cards for the verses' content; questions: guided meaning `mc`, `match` of meanings, `sort` of what the verses mention or not (production), `order` of verse chunks (3–5 tiles), `fill` of a verse word with distractors from the same passage, `match` verse ⇔ lesson. A two-option book item became `order` of the reason chunks or got a plainly wrong third option.
- **Book ✓/✗ items:** one `sort` «عِبَارَةٌ صَحِيحَةٌ / غَيْرُ صَحِيحَةٍ» of the four statements (production), the correction in `ex:`; `err` in the unit test.
- **A book item with two right options** («يؤدي إلى: ازدهار الوطن / النشاط التجاري») keeps the book's key and replaces the second plausible option with a wrong one (تلوث البيئة).
- **Unit test:** cards `k1` words, `k2` the verses the test asks to order or complete, `k3` facts; two `err`, two `tf`, `letters`, `match`, `sort`, two verse `order`, one verse `fill` (10 questions, 40% production).
- **Unit file size:** about 55 KB a unit (u1-1).
- **Sticker pictures used:** u1-1 bee.


## Lessons learned while building (v1.2)

- **Checker limits that bite:** `order` 2–10 tiles (a long hadith or verse is split into two questions); `wbank` answer 2–10 words; `sort` needs ≥3 items in total (2 bins) and 3 bins need short items (long items overflow 390×844: shorten them); `fill` needs 3 options separated by ` / ` (a `|` inside the options breaks it); `match` ≥3 pairs; `err` marks one whole token, no period right after it.
- **Verse distractors** in `fill` must be real words from the verses shown on a card of the same unit (the check compares against the unit's own cards).
- **Production target 40%+:** a lesson of 12–13 questions needs 5–6 of `order` / `wbank` / `sort`; turn a plain `mc` into a `sort` or `wbank` when short.
- **Items whose key the text does not state** (moral situations, «ماذا تفعل لو», open suggestions, who conveyed the Quran) are excluded with a written reason; items the book gives as «كل ما ذكر صحيح» become a `sort` (فعل / لم يفعل).
- **Ambiguous word orders** (two grammatical orders, e.g. «المظهر الحضاري الجميل») are converted to a `sort` of benefits instead of an `order`.
- **Stickers used:** bee, house, book, sunny, camel, apple, bird, clock, cat, cloudy, paw, fish; unused: stormy foggy (u5 used windy, rainy, snowy).
- **Hadith** (أبو ذر, أبو هريرة, ابن عباس, الكلمة الطيبة, ليس المؤمن بالطعان, لا يتناجى اثنان): `order` of chunks, `wbank` of a half, `fill` of one key word; never `tf`/`err` on the hadith words themselves.
- **Revision units** `u<n>-x`: one lesson, the book's items first then the cumulative review with `cv:` on the unit's own `V` lines.

- **Verse in a `row:`:** the verse goes in the second cell only; put the meaning/example first (the verse check rejects a verse in the first cell).
- **Two-bin sorts** overflow beyond about 5 short items in total; keep items to a few words.
- **Unit 5 treatment:** Ta'if hardship is stated in one line without details; open items (suggest ways to liberate Al-Aqsa, ✓ list with no stated key, verse number for "knowledge") are excluded with a reason.

## Change log

- **1.0** (4 Nov 2026): first version, from the whole book text (tutor skill `islamic.md`) and its contents table; approved as proposed: 15 units (lessons 1–2, 3–5, one-lesson revision), text read from the tutor skill, verses in the file's spelling, political opinion items excluded, hardship details not asked.
- **1.1** (4 Nov 2026): notes from u1-1 (verse check in the project, rendering, Quran lesson shape, ✓/✗ as sort, unit test shape, unit size); lesson map unchanged.
- **1.2** (4 Nov 2026): lessons learned from u1-x … u4-x (checker limits, production, exclusions, stickers, hadith patterns).
- **1.3** (4 Nov 2026): after u5-1, u5-2, u5-x: verse-in-row rule, sort size limit, unit 5 exclusions, stickers. The subject is complete: 15 units.
