# Subject style: Islamic education, grade 1 (`islamic-g1`)

> أسلوب مادة التربية الإسلامية للصف الأول وحدها: رأس المادة، وخريطة الوحدات، والجرد، وقواعد الآيات والأحاديث، وما يلزم قارئاً مبتدئاً، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر كتاب العام مفرَّغاً بالطريقة «أ» في Drive (`islamic-g1-book.txt`، ص ١–٥٩، بالتشكيل كما طُبع، والآيات بالرسم العثماني، والصور موصوفة). الأقرب سابقةً: `islamic-g2`.

**Version 1.1** · 29 Dec 2026 · the whole subject built; 1.0 approved by the user the same day («اعتمد وأكمل دون توقف»), the three points marked (ask) as proposed

This file is for this subject only. General rules: `01`, `03`, `04`. Patterns P21–P24 are defined in `05-subject-islamic-g4.md`; they are reused in their grade-2 form (`05-subject-islamic-g2.md`) with the grade-1 changes said below.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "islamic-g1", "subject": "islamic", "grade": 1, "title": "التربية الإسلامية", "source": "كتاب التربية الدينية الإسلامية، الصف الأول الأساسي، كتاب العام (وزارة التربية والتعليم، ٢٠٢٥–٢٠٢٦): الوحدات ١–٤ (ص ٤–٥٨)."}
```

- No `digits` field: Eastern digits are the default for a non-English course.
- Lesson source `islamic-g1-<unit>.hud`; delivered `deliver/islamic-g1-<unit>.hudhud.json`.

## Lesson map (approved)

The book: one year book, four units, 18 very short lessons (2 pages; the Fatiha and al-Ikhlas lessons 4), each unit closing with «التّدريبات» (one page), three of them also with a manual activity. The preface says the lessons are split over two terms; the book does not say where term 2 starts, so the map does not either.

**One book unit is one Hudhud unit**, and one book lesson is one Hudhud lesson, ending with one unit test (`lt`, P19). Each «التّدريبات» is a one-lesson revision unit (`lr`): the book's items first, then the cumulative review (P20). Reason for not splitting as in `islamic-g2` (Quran lessons / the rest): the lessons are half as long, and unit 1's «the rest» is two lessons on one hadith, too little for a unit and a test of its own.

- Unit id `u<book unit>-1`; revision `u<book unit>-x`. Lesson ids `u1-1l1` … `u1-1l5`, `u1-1lt`, `u1-xlr`.
- `order` = 1000 × book unit + 10; revision 1000 × unit + 900.
- `label` = «الْوَحْدَةُ الْأُولَى»; revision «الْوَحْدَةُ الْأُولَى: التَّدْرِيبَاتُ». `title` = the book unit's title, fully vowelled.

| Unit id | order | Title | Book lessons (as printed) | Pages | Lessons |
|---|---|---|---|---|---|
| u1-1 | 1010 | أحبُّ القرآنَ الكريمَ | ١ أحترمُ القرآنَ الكريمَ (قرآن، ٤–٥) · ٢ أحمدُ اللهَ تعالى (قرآن، ٦–٩: الفاتحة ١–٥) · ٣ هدايةُ اللهِ تعالى (قرآن، ١٠–١٣: الفاتحة ٦–٧ والسورة كاملة) · ٤ أتعلّمُ القرآنَ الكريمَ (حديث، ١٤–١٥) · ٥ أُعلِّمُ القرآنَ الكريمَ (حديث، ١٦–١٧) | ٤–١٧ | l1–l5 · lt |
| u1-x | 1900 | تدريبات الوحدة الأولى | التّدريبات | ١٨ | lr |
| u2-1 | 2010 | أشكرُ اللهَ على نِعَمِهِ | ١ نِعَمُ اللهِ تعالى (قرآن، ٢٢–٢٣) · ٢ أعبدُ اللهَ تعالى (قرآن، ٢٤–٢٥: سورة قريش) · ٣ أبدأُ بِاسمِ اللهِ (حديث، ٢٦–٢٧) · ٤ آدابُ الطّعامِ (حديث، ٢٨–٢٩) · ٥ نَسبُهُ الشّريفُ ﷺ (سيرة، ٣٠–٣١) | ٢٢–٣١ | l1–l5 · lt |
| u2-x | 2900 | تدريبات الوحدة الثانية | التّدريبات | ٣٢ | lr |
| u3-1 | 3010 | أحبُّ محمّداً صلّى الله عليه وسلّم | ١ وُلِدَ الهُدى (سيرة، ٣٤–٣٥) · ٢ عنايةُ اللهِ تعالى (سيرة، ٣٦–٣٧) · ٣ أحبُّ الصّدقَ (أخلاق، ٣٨–٣٩) · ٤ نظافتي (حديث، ٤٠–٤١) | ٣٤–٤١ | l1–l4 · lt |
| u3-x | 3900 | تدريبات الوحدة الثالثة | التّدريبات | ٤٢ | lr |
| u4-1 | 4010 | طيبُ الكلام | ١ اللهُ ربّي (قرآن، ٤٦–٤٩: معاني الإخلاص) · ٢ أحبُّ اللهَ تعالى (قرآن، ٥٠–٥١: السورة كاملة) · ٣ أحلى الكلام (حديث، ٥٢–٥٣) · ٤ رعايةُ اللهِ تعالى (سيرة، ٥٤–٥٥) | ٤٦–٥٥ | l1–l4 · lt |
| u4-x | 4900 | تدريبات الوحدة الرابعة | التّدريبات | ٥٦ | lr |

8 Hudhud units, 26 lessons, 273 questions (as built). A lesson that cannot reach 9 honest independent questions is merged into its neighbour, and the report says so (likeliest: u2-1l1 «نِعَمُ اللهِ تعالى»). No unit: cover, preface, contents (pp. 1–3), unit covers (pp. 21, 33, 45), manual activities (pp. 19–20, 43–44, 57–58), sources (p. 59).

## Source and inventory

- **The text:** `islamic-g1-book.txt` in the subject's Drive folder (`1mVEcCcpQtwn8XFm8B15LXcTn93ovWRvH`), with its map. A copy for the tutor skill (`grade-1/islamic.md`) was sent to the user on 27 Dec 2026 but is not in the skill yet; once it is, build from the skill. No page is flagged for its picture. No notes file: keys are checked against the text only.
- **What an item is:** each verse; each word meaning; each hadith (text, source); each sentence of a story or seerah paragraph; each item of each activity; each statement of «التّقويم»; each item of «التّدريبات».
- **Item id** `<page>.<box><n>.<item>` with the item's own page (the converter adds `p`):
  `Q` a verse (item = verse number: `12.Q.6`) · `M` printed word meanings (`24.M.2`) · `H` a hadith (`H.1` text, `H.2` source) · `S` a story or seerah paragraph, or a taught line (`34.S.3`) · `A` an activity (`A2.3` = the page's activity 2, item 3) · `T` التقويم · `W` التّدريبات (`18.W2.1`) · `N` the unit's manual activity.
  Examples: `4.S.2` (what I say on starting), `25.A2.1` (الأمان), `36.A1.2`, `56.W3.1`.
- **Question reference** (short): `@src ص ٢٥، نشاط ١` · `@src ص ١٢، سورة الفاتحة` · `@src ص ١٨، التّدريبات ٢`.
- **Keys the book does not print** (nearly all): a key is used only when the lesson's own text decides it and no teacher could argue it; the card shows that text.

## Verses and hadith (rules of `islamic-g2`, kept)

1. **Verbatim from the book file, never typed from memory**, and only from the four complete texts: al-A'raf 204 (p. 4), al-Fatiha (p. 12), Quraysh (p. 24, with its basmala line), al-Ikhlas (p. 50). Every other verse quoted in the book was compared with these four and is a piece of them; where a page prints a fragment with a mark missing (ص ١١ «ٱلضَّآلِّين»، ص ٥٠ «يُولَد»، ص ٥١ «لَّه»، and the basmala of p. 4), the complete text is used. Before delivery `ig1_vcheck.py` (working directory, on the model of `ig2_vcheck.py`) confirms every ﴿…﴾ piece, every `order` and every completed `fill` with `quran` against them (NFC, verse numbers and spaces normalised).
2. **Never spoken by the machine voice.** Verse text appears only in a `tell`'s text line, a `row:` second cell, a guide `p:`/`txt:`, or a question flagged `quran`. Word-meaning rows: `row: <meaning> => ﴿word﴾`. No `show`, `eg:`, `ex:` of an unflagged question, or bridge contains verse text. Every card or question holding a verse carries `quran`.
3. **Allowed with verses:** `order` (verse words, at most five tiles; or whole short verses, at most four), `fill`, `mc`, `match` (the book's «أصل جزء الآية بمتمّمها»). **Never** `tf`, `err`, `wbank`, or an altered verse. Distractors are real words of the same surah, and the completed wrong choice is never another verse of it.
4. **The basmala** is always treated as a verse. **Everyday phrases of remembrance** are written in ordinary spelling and may be spoken: «أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ» (not a verse), «بِاسْمِ اللَّهِ» when eating (as printed pp. 27, 32), «الْحَمْدُ لِلَّهِ» after eating (as printed p. 32).
5. **Hadith** (four: «خيركم من تعلّم القرآن وعلّمه»، «سمّ الله وكل بيمينك وكل ممّا يليك»، «الطُّهُورُ شَطْرُ الْإِيمَانِ»، «الكلمة الطّيّبة صدقة»): verbatim with the source on the card; `order` of its words or parts (the book's own task, pp. 17, 29, 53), `fill` of a key word, `mc` or `match` on its meaning. Never altered in `tf`/`err`. The source is never asked.
6. **The source of «خيركم من تعلّم القرآن وعلّمه» (approved):** the book prints «صحيح مسلم» (pp. 15, 16); the hadith is in صحيح البخاري. The card says «صحيح البخاري», the correction is reported, nothing is asked about it.
7. **Reverence:** «ﷺ» or «صلّى الله عليه وسلّم»، «الله تعالى»، «السّيّدة آمنة» as the book writes them. **No drawing of the Prophet ﷺ, his family, or any human figure in the whole subject.**

## A six-year-old who is only starting to read (the main difference from grade 2)

The engine reads aloud by itself for grades 1–2: the instruction, then the question and its options (`mc`, `fill`, `tf`, `cls`), or the `prompt:` only (`order`, `letters`, `wbank`, `sort`). It does **not** read a card's title or text line, the tiles of `order` / `wbank` / `sort`, or `match` cells; and in a question flagged `quran` it reads the **instruction only**. So:

1. **What a card teaches is in its `row:` first cells** (or `eg:`), which the child taps and hears; the text line is one short sentence at most. Each sentence of a story is its own row.
2. **In a `quran` question the task is said in `ins:`**, complete, without verse text («[[رَتِّبْ|رَتِّبِي]] كَلِمَاتِ الْآيَةِ» · «مَا مَعْنَى هَذِهِ الْكَلِمَةِ؟»).
3. **In `order`, `wbank`, `letters`, `sort` the `prompt:` or `ins:` says what is wanted.** `wbank` and hadith `order`: at most five tiles, one distractor. `sort`: two bins, four or five items of one to three words.
4. Options one to three words, three options; instructions with one verb; bridges one short question or sentence («[[تَذَكَّرْ|تَذَكَّرِي]]: كَمْ كَانَ عُمْرُهُ؟»).
5. **9–11 independent questions a lesson** (within the general 9–13), 40%+ production.
6. A device with no Arabic voice shows everything written; nothing depends on hearing alone. No `listen` questions.

## Usual unit structure

1. **Guide card:** «مَاذَا سَنَتَعَلَّمُ؟», one short line per lesson; for Quran lessons the tip «[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى السُّورَةِ بِصَوْتِ قَارِئٍ مَعَ أَهْلِكَ، ثُمَّ [[رَدِّدْهَا|رَدِّدِيهَا]]»; a last line for parents: tracing and colouring stay in the book.
2. **A Quran lesson (P21):** verse card (`kind: reading`, `quran`, at most four short verses), meanings card, facts card (al-Fatiha is the first written surah; Quraysh has four verses); guided `mc` on a meaning; then `match` word ⇔ meaning, `order` of verse words, `order` of whole verses (Quraysh and al-Ikhlas; al-Fatiha in two halves), `fill` of a verse word, `match` verse part ⇔ its completion (pp. 25, 51), `letters` for the surah's name (قريش، الإخلاص), the number of its verses (`num`), `sort` on what the surah mentions.
3. **A hadith lesson (P22):** hadith card with its source, meaning rows from the lesson; `order`, `fill`, `match` meaning, `sort` of the lesson's behaviours «سُلُوكٌ صَحِيحٌ / سُلُوكٌ غَلَطٌ» (P23), `letters` for one key word.
4. **A seerah or ethics lesson:** the paragraph as a reading card, one sentence a row in the book's words; `mc` on who, where, when, how old; `match` (الأب، الأمّ، الجدّ ⇔ الاسم); `order` of events with `joiner: " ← "`; `wbank` of a sentence; `tf` for the book's √ / × statements.
5. **The book's marks and colours:** «ألوّن الدّائرة / النّجمة» → `mc` (third option added, plainly wrong); «أضع √» on several → `sort`; «أصل الصورة بالعبارة» → `match` of the sentence with a short description, or with a drawn object; «أصل شكلين متشابهين» → `match`; «أركّب الأحرف» → `letters`; «أرتّب بالأرقام» → `order`; the √ / × tables → `sort` «صَحِيحٌ / غَلَطٌ» in the lesson, `tf` in the test.
6. **«أعبّر شفويّاً» questions with an answer in the lesson** are kept as `mc` or `wbank`: how I respect the Quran (p. 5), why Amina was glad (p. 35), who chose the name (p. 35), why Amina went to Madinah (p. 37), why I learn the Quran (p. 15).
7. **Unit test (P19 as in `islamic-g2`):** reminder cards `k1…` («تَذْكِرَةٌ: …»), 9–11 questions, about 45% production: one or two `err` on non-Quran statements, a `sort`, a verse `order`, a `match`, a `letters`, two `tf`, the rest `fill` / `mc`.
8. **Revision units:** copies of the unit's cards, the book's «التّدريبات» in order, then about five cumulative items.

## Language and display

- Everything in Arabic with **full diacritics**; the child addressed with `[[masc|fem]]`; the book's first-person lines («أغسلُ يدَيَّ قبلَ الطّعامِ») stay first person.
- The book's own sentences and the hadith are copied with the missing vowels completed (the device's voice and a beginner both need them); no word is changed.
- Terms as printed: القرآن الكريم كلام الله عزّ وجلّ، الحديث الشّريف كلام الرّسول ﷺ، أُنصت، الكعبة المشرّفة، البادية، الكلمة الطّيّبة. Names fully vowelled (آمِنَةُ بِنْتُ وَهْبٍ، عَبْدُ الْمُطَّلِبِ، حَلِيمَةُ السَّعْدِيَّةُ، أَبُو طَالِبٍ).
- Numbers in words with an Eastern digit beside them on cards («سِتُّ سَنَوَاتٍ (٦)»). An Arabic line ends with an Arabic word (or ﷺ, ﴾, «؟», «.»).

## Pictures (approved)

Grade 2 drew none. Here a small number of **object** pictures, only where the book's exercise rests on a picture and an object carries its evidence: an open mushaf beside two school books (p. 4), eye, bread and fish, sun (p. 7), orange, apple, lemon, cherries (p. 23), an elephant beside a camel (p. 31), the desert with palms, camels, a tent and a pool (pp. 34, 42), a bin (p. 41). No people, no faces, no picture beside a verse or in the Prophet's ﷺ life except the elephant and the desert. The mushaf is drawn with no legible text. Raw svg in one file (`ig1_pics.py`), reviewed on the screenshots; library pictures (apple, fish, camel, sunny, book) where they fit. Every other pictured scene becomes a short Arabic description.

## Traps specific to this subject (each gets an independent question)

- **On starting to read** I say «أعوذ بالله…» then the basmala; **on hearing it** I listen quietly (أُنصت).
- **Al-Fatiha** is the **first** written surah, not the last (p. 13).
- **Words:** نَسۡتَعِينُ = نطلب المساعدة; يَوۡمِ ٱلدِّينِ = يوم الحساب; ٱلصِّرَٰطَ ٱلۡمُسۡتَقِيمَ = طريق الخير; إِيلَٰفِ = عادة; رِحۡلَةَ = سفر; ٱلۡبَيۡتِ = الكعبة المشرّفة; أَحَدٌ = لا إله غيره; ٱلصَّمَدُ = الّذي نحتاج إليه في كلّ الأوقات; كُفُوًا أَحَدُۢ = لا شبيه له; الطُّهور = النّظافة; شطر = نصف (not ربع, ثلث); الطّيّبة = الجيّدة; صدقة = حسنة.
- **Names of Allah in al-Fatiha:** الرّحمن، الرّحيم; «الصّمد» is a name of Allah but from al-Ikhlas (p. 12).
- **Quran / hadith:** كلام الله عزّ وجلّ ≠ كلام الرّسول ﷺ.
- **The hadith's words:** «الإيمان» is not in «خيركم من تعلّم…» (p. 16); «شطر» is not in «الكلمة الطّيّبة صدقة» (p. 53).
- **Quraysh:** food and safety are mentioned; the sea is not. **Asked as «وَرَدَتْ فِي السُّورَةِ / لَمْ تَرِدْ», never «لَيْسَتْ نِعْمَةً»**: the sea is a blessing too, and no question ever calls a thing «not a blessing».
- **Before and after eating:** «بِاسْمِ اللَّهِ» first, «الْحَمْدُ لِلَّهِ» at the end; «ممّا يليك» = from the side in front of you.
- **The birth:** Monday (not Tuesday), the 12th (not the 8th) of Rabi' al-Awwal, the Year of the Elephant (not a camel), in Makkah.
- **Family:** father عبد الله · mother آمنة بنت وهب · grandfather عبد المطّلب · uncle أبو طالب · nurse حليمة السّعديّة. **Who chose the name:** the grandfather, not the father. **Who sent him to the desert:** the grandfather, not the uncle.
- **Ages:** father died before his birth; mother when he was **six** (not four, not eight), on the way back **from Madinah**; grandfather when he was **eight**; then his uncle cared for him.
- **Kind words:** مرحباً، أعتذر، السّلام عليكم، شكراً; not كسول، مشاغب. When someone helps me: «شكراً»; when I say goodbye: «مع السّلامة», not «أعتذر» (p. 56).
- **Relatives:** عمّي، جدّي are; السّيّد منير is not (p. 54).

## Sensitive content

- **The deaths of the Prophet's ﷺ parents and grandfather** (pp. 34, 36, 54): told in the book's own sentence. Questions lean on who cared for him, his name, places and ages; no question dwells on loss, and the closing line of each lesson is about care.
- **ٱلۡمَغۡضُوبِ عَلَيۡهِمۡ / ٱلضَّآلِّينَ (p. 11):** the book's two meanings only (عرفوا الحقّ وتركوه عمداً / تركوا الحقّ عن جهل), on the card and in one `match`. No group is named: the book names none. The maze's two entrances meet, so the pairs are taken from the printed alignment.

## Fixed people and scenes

None registered and none drawn. Only أويس (p. 38) has a name.

## Excluded, with reasons (starting set)

- **Colouring, tracing, copying** («ألوّن العبارة»، «أصل بين النّقاط»، «أمرّر قلمي»): manual; the meanings and words they carry are kept as questions.
- **Reciting aloud** («أردّد مع معلّمي»، «أقرأ بإتقان»، «أردّد الكلمات»): the engine cannot hear the child; the verses are on cards and ordered.
- **Personal and open questions with no printed answer:** «ماذا ترى في الصّورة؟»، «لماذا أسمّي الله…؟» (p. 27), «لماذا نتعلّم أسماء الله؟» (p. 49), «دور الأمّ في الأسرة» (p. 35), «ما الّذي أعجبك؟»، «اذكر قصّة» (p. 39), «أعدّد ثلاثة من أقاربي» (p. 54), «ما دور الأسرة…؟» (p. 55) beyond what the paragraphs state.
- **The family matching (p. 37, activity 1):** more than one right pairing.
- **Manual and yard activities:** أنا إنسان (pp. 19–20), المقلمة (pp. 43–44), الفانوس (pp. 57–58). Kept from the last: its one sentence «ينيرُ اللهُ تعالى قلوبَ المؤمنينَ», in u4-x.
- **The place of «أنظّف يديّ وفمي» in the order of p. 32:** it could come before or after «الحمد لله»; the other four steps are ordered, and this one is asked alone (before or after eating).

## Engine features needed

1. **No recitation:** no recorded reciter, no listening to the child. Substitute: the guide tip.
2. **Tiles and card text are not read aloud in Arabic** (above). Substitute: short tiles, teaching in `row:` cells, the task in `ins:` / `prompt:`. Worth adding to the engine one day for all grade 1–2 subjects: a speaker for the card's text and the Arabic tiles.
3. **No tracing or colouring.** Substitute: `letters`, `order`, `sort`.
4. **`picture_choice` takes library pictures only.** Substitute: one drawn board with the objects side by side and `mc` naming them.

## Notes from building (v1.1)

- **Built (29 Dec 2026): the whole subject**, without stopping at the user's request: 8 units, 26 lessons, 273 questions (18 guided), production 45% overall and 40–55% in every lesson; 297 inventory items, 19 excluded with their reason. All `check.py` passes and every unit passed `ig1_vcheck.py`. No lesson had to be merged.
- **A card's row reads from the right: the second cell first, then the first (spoken) cell.** So `row: <spoken sentence> => <short label or question>` («فِي عَامِ الْفِيلِ => فِي أَيِّ عَامٍ؟»), never cause ⇒ result. Lines of a story are `row: <sentence> => ١`, `٢`… (the build script numbers them).
- **`eg:` lines are drawn under the rows:** a hadith with word meanings goes in the text line and the first row, not in `eg:`.
- **Verses are not typed in the source:** a placeholder (`<F6:2-3>` = al-Fatiha, verse 6, words 2–3; `A` = al-A'raf 204, `Q` = Quraysh, `I` = al-Ikhlas) is filled from the book file by `build.py`; `<Q1:e>` is the printed «إِيلَٰفِ» without its lam.
- **Missing-letter exercises** (pp. 18, 51): the instruction must not show the full word; it says «استمع إلى الكلمة» and `speak:` says it. Words that stand only in a verse (يلد، يولد) are not spoken.
- **Bridges for a six-year-old** name no grammar («الْآيَةُ الْأُولَى تَبْدَأُ بِحَرْفِ الْقَافِ»), and say which sentence of the card to touch («[[الْمِسِ|الْمِسِي]] الْجُمْلَةَ الرَّابِعَةَ»).
- **Kinds of cards:** verses, hadith, stories and reminders `reading`; meanings `words`; pictures, manners and lists `scene` (a card with no `kind` is headed «قاعدة جديدة»).
- **Word order:** a sentence whose adverb can move («بأمان في الحديقة») is not ordered; asked as `match`, `letters` or with fixed first tiles (`given:`).
- **Pictures drawn** (`ig1_pics.py`, working directory): three books, the blessings, four fruits, elephant and camel, the desert. The bin was not needed.
- **Key decided by elimination:** what I say when leaving a friend, «مع السّلامة», and to one who helps me, «شكراً» (p. 56): the book prints only that the other phrases are wrong; both are on the cards of u4-1l3 and u4-x.
- **Stickers used:** book, sunny, apple, fish, camel, house, bird, clock.

## Change log

- **1.1** (29 Dec 2026): the whole subject built (8 units, 26 lessons, 273 questions); hadith and book sentences fully vowelled; notes on card rows, verse placeholders, missing letters, bridges, card kinds, word order.

- **1.0** (29 Dec 2026): first version, approved as proposed, from the whole book text (`islamic-g1-book.txt`, method «أ», pp. 1–59) and its map: 8 units (a book unit each, with a test, and a one-lesson revision unit each), item ids by page, the verse and hadith rules of `islamic-g2`, rules for a beginner reader from the engine's reading-aloud behaviour, object pictures only, traps, sensitive items, exclusions, engine needs.
