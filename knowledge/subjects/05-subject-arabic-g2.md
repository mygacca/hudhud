# Subject style: Arabic language «العربية لغتي», grade 2 (`arabic-g2`)

> أسلوب مادة العربية لغتي للصف الثاني (الفصل الأول) وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر كتاب الفصل الأول مفرَّغاً بالطريقة «أ» في Drive (`arabic-g2-s1-book.txt`، ص ١–٩٦، بالتشكيل وبوصف الصور، وأخطاء الكتاب في آخره). الأقرب سابقةً: `arabic-g4` (الأنماط P25–P29 ووحدة لكل درس)، و`math-g2` (تشكيل كامل لطفل في السابعة، ومعرّف البند برقم صفحته).

**Version 1.1** · 27 Nov 2026 (1.0 approved by the user the same day («ابن المادة كلها وحدة وحدة دون توقف»); the six points marked (ask) were left unanswered, so each takes the proposal written here); 1.1 adds what building the whole subject showed

This file is for this subject only. General rules: `01`, `03`, `04`. Patterns P25–P29 are defined in `05-subject-arabic-g4.md` (not yet in `03`); they are reused here with the grade-2 changes said below.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "arabic-g2", "subject": "arabic", "grade": 2, "title": "العربية لغتي", "source": "كتاب العربية لغتي، الصف الثاني الأساسي، الفصل الأول (المركز الوطني لتطوير المناهج التربوية، ٢٠٢٥–٢٠٢٦): الوحدات ١–٣ (ص ٣–٩٤)."}
```

- No `digits` field: Eastern digits are the default for a non-English course.
- Lesson source `arabic-g2-<unit>.hud`; delivered `deliver/arabic-g2-<unit>.hudhud.json`.
- Term 2 (a later book, pages numbered from ١ again) continues the same course id; its unit ids are decided before its first unit (the book's unit numbering, probably `u4-…`).

## Lesson map (approved as proposed)

The book: three units («وحدة المواطنة والانتماء»، «الرياضة والفنون»، «دنيا العلوم»), each opened by a page of objectives, with four lessons and a worksheet («ورقة عمل»); the book ends with a home Ruqaa practice («تدريب منزلي», pp. 95–96). A lesson is 6–8 pages in a fixed order: أتأمّل وأتحدّث → أستمع وأناقش → أقرأ (the text, «كلماتي الجديدة») → أقرأ وأفهم → أتواصل شفويّاً → **أتعرّف كلماتي** (a pair of letters that sound or look alike) → **أكتب كلماتي** (a spelling point, letter shapes, a Ruqaa sentence) → **أنمّي لغتي** (a grammar pattern) → ألعب وأتعلّم → (أنشد أنشودتي) → التواصل مع الأهل. Unit 3 lesson 1 «جرّة الفخّار وجرّة الحديد» is a listening lesson (pp. 68–70): its story is not in the pupil's book, only its questions.

As in `arabic-g4`, **one book lesson is one Hudhud unit**: it holds a text, a letter pair, a spelling point and a grammar pattern. Proposed Hudhud lessons in each unit:

1. `l1` النّصّ والفهم: the text, its words, «أقرأ وأفهم», and the «أستمع وأناقش» items the printed text answers.
2. `l2` الحروف: «أتعرّف كلماتي» (the letter pair) and the letter-shape items of «أكتب كلماتي».
3. `l3` الإملاء: the spelling point of «أكتب كلماتي».
4. `l4` القاعدة: «أنمّي لغتي» and «ألعب وأتعلّم».
5. `lt` the unit test.

`l2` and `l3` are merged into one lesson when together they hold 13 independent questions or fewer (`01` 2-3). Each worksheet is a revision unit: its own items, then a cumulative review (P20). The listening lesson of unit 3 has too few items for a unit (below): **its kept items go into `u3-x`, and unit 3 keeps the book's lesson numbers (u3-2, u3-3, u3-4, no u3-1)**.

- Unit id `u<book unit>-<lesson>`; revision `u<book unit>-x`. Lesson ids `u1-1l1` … `u1-1l4`, `u1-1lt`; `u1-xl1`, `u1-xl2`, `u1-xlr`.
- `order` = 1000 × book unit + 10 × lesson; revision 1000 × unit + 900.
- `label` = «الْوَحْدَةُ الْأُولَى: الدَّرْسُ الْأَوَّلُ»; revision «الْوَحْدَةُ الْأُولَى: وَرَقَةُ الْعَمَلِ». `title` = the lesson's name as printed, fully vowelled («الْيَوْمُ الْأَوَّلُ فِي الْمَدْرَسَةِ»).

| Unit id | order | Book lesson (as printed) | Pages | Letters · spelling · grammar |
|---|---|---|---|---|
| u1-1 | 1010 | ١ اليومُ الأوّلُ في المدرسة (نثر) | ٤–١١ | ض–ظ (ض–ص shape) · الهمزة في أوّل الكلمة (أَ أُ إ) · from «لَعِبَ» to «يَلْعَبُ», the parallel sentences |
| u1-2 | 1020 | ٢ من حقّي أن أتعلّم (شعر) | ١٢–١٩ | ق–ك (ف–ق shape) · «ال» التعريف: إدخالها وحذفها · the damma at the end of a verb happening now (تَفْتَحُ، يَسْتَيْقِظُ) |
| u1-3 | 1030 | ٣ وطني (شعر) | ٢٠–٢٦ | و–ت (ب–ت shape) · «ال» الشمسيّة والقمريّة · أنْ – لنْ – كيْ and the fatha |
| u1-4 | 1040 | ٤ الزّيتونة والرّيح (نثر، حوار) | ٢٧–٣٢ | س–ث (س–ش shape) · الفاصلة والنقطة · أنْ – لنْ – كيْ (again) |
| u1-x | 1900 | ورقة عمل الوحدة الأولى | ٣٣–٣٤ | the worksheet's items · cumulative review |
| u2-1 | 2010 | ١ هيّا نسبحْ (شعر) | ٣٦–٤٣ | ل–ر (ز–ر shape) · التاء في آخر الفعل: تُ تَ تِ · أنْ – لنْ – كيْ (practice) |
| u2-2 | 2020 | ٢ تحدّي الأذكياء (شعر) | ٤٤–٥٠ | ح–هـ (هـ shape) · تنوين النصب (ـاً، ـةً) · «لم» and the sukun |
| u2-3 | 2030 | ٣ عشّاق الأغاني (شعر) | ٥١–٥٦ | د–ض · التاء المربوطة (ة، ـة) · «لم» and the sukun (again) |
| u2-4 | 2040 | ٤ العالِمُ الطّبيب (مشهد مسرحيّ) | ٥٧–٦٤ | ح–خ · النقطتان والنقطة · «لم»; «لم» or «لن» (the fish game) |
| u2-x | 2900 | ورقة عمل الوحدة الثانية | ٦٥–٦٦ | the worksheet's items · cumulative review |
| u3-2 | 3020 | ٢ رحلة الفضاء (شعر) | ٧١–٧٧ | ا–ء; three dots (نسرح ← نشرح); «الـ» after «لِـ» (الغيوم ← للغيوم) · question marks (؟ or .) · the doer word after the verb (رَوَتْ هِنْدُ) |
| u3-3 | 3030 | ٣ متحف دمشق التربويّ (نثر) | ٧٨–٨٤ | التاء المربوطة said as هاء when stopping · النقطتان، النقطة، علامة التعجّب · the damma on the doer word (هَبَّتِ الْعَاصِفَةُ) |
| u3-4 | 3040 | ٤ هل تعلمُ؟ (شعر) | ٨٥–٩٢ | هـ–غ (ع–غ shape) · التاء المربوطة (ة، ـة) (again) · the word the action falls on and its fatha (أَطْعَمَ عَامِرٌ الدَّجَاجَةَ) |
| u3-x | 3900 | ١ جرّة الفخّار وجرّة الحديد (استماع) · ورقة عمل الوحدة الثالثة | ٦٨–٧٠، ٩٣–٩٤ | listening items · the worksheet (with «لِـ / إلى» and «لا» before the verb, first met here) · cumulative review |

14 Hudhud units, about 65 lessons. No unit: the unit openers (pp. 3, 35, 67), the home Ruqaa practice (pp. 95–96).

**The listening lesson (u3-1, pp. 68–70):** every question on the story is excluded (the story is not in the book). Kept in `u3-xl1`, only what needs no story and has one answer: the singular–plural tree (جِرار ← جَرّة, القُصور ← القَصر, صِفات ← صِفة, p. 69 ex. 2), and the two pictures matched to where we keep them (old jars, «آثار الأجداد» → the museum; new jars, «أدوات منزليّة» → the kitchen, p. 70), with the museum card of u3-3 as evidence. The wisdom to reorder (p. 69 ex. 3) is excluded: its six printed words do not build one sure sentence without the story.

## Source and inventory

- **The text:** `arabic-g2-s1-book.txt` in the subject's Drive folder, with its map `arabic-g2-s1-map.txt`. A copy for the tutor skill (`grade-2/arabic-s1.md`) was sent to the user on 27 Nov 2026 but is not in the skill yet (`index.md`: «لم يُضف»); once it is, build from the skill (project instructions, step 4). No notes file: keys are checked against the text only.
- **Reading the text:** pages separated by 73 `=` with the printed number; `#` a unit, `##` a lesson; pictures and colours in `[ ]` («[«ومُهذَّبة» بالأحمر]» = the coloured word an exercise points to). The poems are printed with tatweel and wide gaps (`مِـنْ   حَقِّـي`): both are dropped when copying.
- **What an item is:** each sentence of a prose text or each verse (two hemistichs) of a poem; each word of «كلماتي الجديدة»; each item of each activity; a banner riddle (the lesson's top-left «لافتة»: «فيهِ وُلِدتُ… فَما هو؟»); each item of a worksheet.
- **Item id** `<page>.<box><n>.<item>` with the item's **own page** (the text has page breaks, as in `math-g2`; the converter adds `p`):
  `B` the banner riddle · `0` أتأمّل وأتحدّث · `L` أستمع وأناقش · `R` the text (`R.3` verse 3; prose `R2.1` = section 2, sentence 1) · `M` كلماتي الجديدة · `C` أقرأ وأفهم · `O` أتواصل شفويّاً · `W` أتعرّف كلماتي · `D` أكتب كلماتي · `G` أنمّي لغتي · `P` ألعب وأتعلّم · `N` أنشد أنشودتي · `F` التواصل مع الأهل · `V` a worksheet (`V3.2` = ثالثاً, item 2) · `S` the listening lesson (pp. 68–70) · `U` a unit opener · `H` the home practice.
  Examples: `6.C1.2` (اللّون ← …), `9.D3.4` (….زهار), `25.G3.1`, `37.R.2`, `33.V5.1`.
- **Question reference** (short): `@src ص ٦، أقرأ وأفهم ١` · `@src ص ٩، أكتب كلماتي ٣` · `@src ص ٣٣، ورقة العمل ٥`.
- **Keys the book does not print** (nearly all): a key is used only when the lesson's own text decides it and no teacher could argue it; the card shows that text. Open answers become a `mc` whose right option is the text's words and whose wrong options are plainly wrong, or are excluded.

## Usual unit structure (patterns)

1. **Guide card:** «مَاذَا سَنَتَعَلَّمُ؟», two short lines on the text in our own words, the letter pair, the spelling point and the grammar pattern with one example each, and the tip «[[اقْرَأِ|اقْرَئِي]] النَّصَّ بِصَوْتٍ مَسْمُوعٍ مَعَ أَهْلِكَ».
2. **`l1`, the text (P25, grade 2):** `t1` words card (كلماتي الجديدة, plus the words the questions ask about); `tx` the whole text, one `row:` per verse or sentence group, at most 6 rows a card (a longer text takes `tx2`); then the book's questions in order: singular ⇔ plural and word ⇔ opposite → `match` (the book's own pairs) or `fill` with the verse in `pas:`; «أختار…» → `mc`; «أرقّم وفق ورودها» and «أكمل المخطّط» (the ideas of the sections) → `order` with `joiner: " ← "`; «أصل الجملة بما يناسبها» → `match`; «أرتّب الكلمات لأكوّن جملة / سطراً شعريّاً» → `order` or `wbank` (production); «أستبعد…» → `mc` with the odd word first; «حقيقة / رأي» → `sort`. A question for each verse or sentence the book leaves uncovered, and one verse `order` for a poem («أنشد أنشودتي»).
3. **«أستمع وأناقش» (new for this book):** the teacher reads the same lesson's text, so most of these items are answered by the printed text: they join `l1` as text questions. An item the printed text does not answer (the anthem «حماةَ…» p. 4, «من واجباتي تجاه مدرستي» p. 12, «عدد طوابق المتحف» p. 78, the «ظاهرة» of p. 85) is excluded with that reason.
4. **`l2`, the letters (new pattern P30, below).**
5. **`l3`, spelling (P27, grade 2):** `tell` from what the exercise shows (the book has no rule boxes: the rule is said from its examples), `show` on a word not asked, guided `mc`, then `sort` (أَ – أُ – إ; شمسيّة / قمريّة; ة / ـة), `fill` of the missing letter or ending, `mc` «أَيُّ كِتَابَةٍ صَحِيحَةٌ؟», `letters`, one heard spelling (`listen` `lang: ar`). **Punctuation** (u1-4, u2-4, u3-2, u3-3): `fill` with the marks as options (`، / . / :`), `mc` of the right mark at the end, `order` of the book's sentences into its paragraph («أرتّب الجمل لأكوّن فقرة»), the book's dictation sentence («أكتب ما يمليه عليّ المعلّم», printed) as listen and build (`wbank` + `speak:`).
6. **`l4`, the grammar pattern (P26, grade 2):** the four stages on the book's «أقرأ منتبهاً إلى الكلمة الملوّنة» examples: `tell` with the pattern in one sentence and the book's pairs as rows («يَفُوزُ ← لَنْ يَفُوزَ»), `show` on a sentence not asked, guided `fill` with vowel options, then «أحاكي المثال» → `fill`, «أختار الحركة / الكلمة المضبوطة» → `fill` or `mc` with three vowel forms, «أرتّب» → `order`, the game → `match`, `sort` or `wbank`.
7. **«ألعب وأتعلّم» (P29):** letter puzzles → `letters` (الرَّقَّةُ، الْحَسَكَةُ p. 16; الْوَرْدَةُ الدِّمَشْقِيَّةُ p. 33; الْفُرُوسِيَّةُ، السِّبَاحَةُ p. 66; رَائِدًا p. 93); «كوّن كلمات من حروف…» → `sort` «مِنْ حُرُوفِ (يَعْمَلُ) / لَيْسَتْ مِنْهَا»; word trees and cards to build sentences → `wbank` or `match` (verb ⇔ the word that completes it); the road and fish games → `mc` or `match`.
8. **Unit test `lt` (P19 as in `arabic-g4`):** reminder cards `k1…`, 9–11 questions, ~45% production: two `err` (a wrong vowel: «لَنْ *أُقَصِّرُ* فِي وَاجِبَاتِي» → أُقَصِّرَ), a `sort`, a verse `order`, a `match`, a `letters`, one heard spelling, two `tf` asked with `$GRAMMAR_TF`, the rest `fill` / `mc`.
9. **Revision units (worksheets):** `xl1` words and spelling, `xl2` grammar and punctuation (each with its rule card copied in), `xlr` cumulative review (~12 items). A rule first met in a worksheet (u3-x: «لِـ / إلى» before a noun, «لا» before a verb) gets its own `tell`, `show` and guided question there.

**New pattern P30, a letter pair (proposed for `03` with u1-1):** `tell` «حَرْفَا (ض – ظ)» with the book's read-aloud words as rows (`row: وَضَعَ => ض` …), the child taps each word to hear it; guided `mc` «أَيُّ حَرْفٍ يَنْقُصُ؟» on a word not asked; then the book's «أختار الحرف المناسب» items as `fill` with the two letters and a third letter that builds **no** word (never ط for مـ_ـهر: «مطهر» is a word); «أكتب اسم ما أشاهده» → the same `fill`, the picture replaced by a short Arabic description in the question («شَيْءٌ نَحْمِلُهُ فِي الْمَطَرِ: مِـ___ـلَّةٌ»), or a small drawn picture when one is unmistakable (below); «أصنّف الكلمات» and «أصل الكلمة بما يناسبها» → `sort` into the book's bins («فِيهَا وَاوٌ فَقَطْ / تَاءٌ فَقَطْ / الْحَرْفَانِ مَعًا»); «أستبدل حرفاً بحرف» → `mc` of the new word («سَمِين ← ثَمِين»); a riddle (حُوت, p. 24) → `letters`; «أكتب الكلمات منتبهاً إلى رسم حرفَي (ض – ص)» → `sort` by letter. Open items («أملأ الزهرة / السلّة بكلمات من عندي») → `sort` of the lesson's own words, or excluded when none are printed.

## Language and display (approved as proposed)

- Everything in Arabic; the child addressed with `[[masc|fem]]`; the book's first-person lines stay first person.
- **Full diacritics** on everything we write: cards, instructions, options, bridges, explanations, titles (grade 2, `01` §6). Every option of a vowel question carries its full final vowel.
- **The text card:** each text copied with the book's own vowelling, tatweel and wide gaps removed, the printed errors corrected and reported (عَلَمَ ← عَلَمُ p. 5; مُتحَفُ ← مُتحَفِ, جولَتَكَ ← جولتُكَ, نفوسٍ ← نفوسِ p. 79; «الأمال» ← «الآمال» p. 22). **No added vowels** in the text card (the book's text is what the child reads in class); every word a question asks about is fully vowelled in the question.
- **Grammar words:** only the words the pupil's pages use: الفعل، الكلمة، الحرف، الحركة، الضّمّة، الفتحة، الكسرة، السّكون، الشّدّة، تنوين الضّمّ، تنوين النّصب، «ال» التّعريف، الحرف الشّمسيّ والقمريّ، التّاء المربوطة، علامات التّرقيم (الفاصلة، النّقطة، النّقطتان، علامة الاستفهام، علامة التّعجّب)، أسلوب الاستفهام. **Not** the objectives' terms (المضارع، المرفوع، المنصوب، المجزوم، الفاعل، المفعول به، الهمزة الأوّليّة): the pattern is said in plain words («بَعْدَ لَنْ يَنْتَهِي الْفِعْلُ بِفَتْحَةٍ»، «مَنْ فَعَلَ الْفِعْلَ؟ آخِرُهُ ضَمَّةٌ»، «لَعِبَ أَمْسِ ← يَلْعَبُ الْآنَ»).
- **A seven-year-old reader** (as in `math-g2`): card text one or two short sentences; options one to four words; bridges short («[[انْظُرْ|انْظُرِي]] إِلَى الْكَلِمَةِ قَبْلَ الْفِعْلِ.»).
- **Letter tiles** (`letters`, «أكمل بالحرف») are bare letters, no vowels; the medial and final shapes the book prints («مَـ....ـهر», «ـة») become the whole word with a blank (`مَـ___ـهَرٌ`).
- Numbers in words and Eastern digits; an Arabic line ends with an Arabic word (or «؟» «!» after one); a question about a punctuation mark puts the mark among the options, never at the end of the line.
- **Two-option book items** («(أفوزَ – أفوزُ)», «(، .)») get a third, plainly wrong option, never a second valid one.
- **«الجملة الأجمل في رأيي»:** one of the two is always the text's own line («طارتْ رسمتْ أحلى صورة» / «طارتْ كتبتْ أجمل كلمة»). Asked as «أَيُّ الْجُمْلَتَيْنِ مِنَ النَّصِّ؟» with a third, plainly wrong option, `rc: tx`; alternative: excluded as opinion (as in `arabic-g4`).
- **Pictures:** proposed rare. The texts need none. A picture only where it carries evidence and is unmistakable in simple shapes: an umbrella, an envelope, an egg, a phone, a flower, a cloud, a drum of letters, a small chess board with the knight's «ل»-shaped move (p. 46 ex. 6, p. 50). Drawn as raw svg in one Python file in the working directory (`ag2pics.py`, as `mg2pics.py`), reviewed on each screenshot. Animals and scenes (a horse, a frog, a deer, a beach) become a short Arabic description in the question. Library pictures for stickers (book, bird, fish, sunny…).

## Traps specific to this subject (each gets an independent question when its unit comes)

- **Letter pairs:** ض / ظ (مَظْهَر، ضَوْء، ظَرِيف، أَرْض), ق / ك (قَال، قَلْب، كَبِير), س / ث (ثِقَة، سَقَطَ), ل / ر (نَمْل ← نَمِر, سَهْل ← سَهَر), ح / هـ (حِمِّص، شِفَاه، مَسْبَح، نَهْر), د / ض (مَدْرَسَة، مِضْرَب), ح / خ, هـ / غ (لُغْز، سَهْم، شِفَاه، غُرُوب). A wrong option never builds another real word.
- **Blanks that take either letter:** «....ـرس» (دَرْس / ضِرْس) and «خَـ....» (p. 54), «نـ....ـر» (نَهْر / نَحْر, p. 47), «....روب» (غُرُوب / هُرُوب, p. 89): asked with a short description that fits one word only («نَهْرٌ يَجْرِي فِيهِ الْمَاءُ»), or excluded.
- **The hamza at the start:** أَ and أُ above the alif, إ below (إِعْدَاد، إِلَى، إِنَاث، إِعْجَاب; أَلْوَان، أُمِّي، أَزْهَار).
- **«ال» الشمسيّة والقمريّة:** after a sun letter the lam is not said and the letter takes a shadda (الدَّار، الصَّفّ، النُّور، الضَّحِك); after a moon letter the lam takes a sukun (الْعَلَم، الْجَائِزَة، الْخَيَال، الْفَرَح). Removing «ال» gives tanween (الْقَلْبُ ← قَلْبٌ).
- **«ال» after «لِـ»:** the alif goes (الْغُيُوم ← لِلْغُيُوم), not «لالغيوم».
- **From past to now:** a letter is added at the front (أ، ن، ي، ت: لَعِبَ ← يَلْعَبُ، كَبُرَ ← نَكْبُرُ) and the end takes a damma.
- **After أنْ، لنْ، كيْ the verb ends with a fatha** (أَنْ أَفُوزَ، كَيْ أَتَفَوَّقَ), not a damma or a sukun: «لن أقصِّرُ» is wrong. «لن» before the verb is not «لم».
- **After «لم» the verb ends with a sukun** (لَمْ نَتَكَاسَلْ، لَمْ يُشَاهِدْ); «لم» and «لن» both come before a verb but end it differently (لَمْ تَسْبَحْ / لَنْ تَسْبَحَ, the fish game p. 64).
- **التاء in a verb:** تُ for «أنا», تَ for «أنتَ», تِ for «أنتِ» (شَارَكْتُ / شَارَكْتَ / شَارَكْتِ); never ة at the end of a verb.
- **تنوين النصب:** ـاً with an alif (كِتَاباً، نَهْراً، فِيلاً) but ـةً with no alif (شَجَرَةً، مِسْطَرَةً، جَائِزَةً).
- **التاء المربوطة:** ة after a letter that does not join (زَهْرَة، حَيَاة، صُورَة، وَرْدَة) and ـة after one that joins (حَدِيقَة، بَاحَة، مَكْتَبَة); said as هاء when we stop on it, as تاء when we go on; never ه or ت in writing.
- **The doer word after the verb takes a damma** (هَبَّتِ الْعَاصِفَةُ، رَوَتْ هِنْدُ); **the word the action falls on takes a fatha** (أَطْعَمَ عَامِرٌ الدَّجَاجَةَ). In «يرفعُ ___ العلمَ» the blank is the doer (التلميذُ), not the flag.
- **Punctuation:** «،» between parts of a sentence, «.» at its end, «:» after «قال، يُنادي، ردّد، أجاب», «؟» after a question (also one without «هل»: «مَن يُنظِّمُ السَّيرَ؟»), «!» after «ما أجملَ…». «أحبُّ وطني كثيراً» ends with «.» though it is warm.
- **Words in two senses:** «يدفعني» (pushes me on) vs «يدفع الهواء الباب» (pushes it, p. 14); «ترويها» = تحكيها, not تسقيها (p. 80).
- **Singular and plural** with a changed shape (بَلَد ← بُلْدَان، أَمَل ← آمَال، مَوْج ← أَمْوَاج، ظِلّ ← ظِلَال، مَلِك ← مُلُوك، قَلْعَة ← قِلَاع، وَسِيلَة ← وَسَائِل، هَاتِف ← هَوَاتِف); with ـات (حَبَّات، كُرَات، دَرَّاجَات) and ـون (رَسَّامُون).
- **Fact / opinion** (p. 88): «ينقرُ العصفورُ حبّاً وحصيّات» fact; «يغرّدُ أحلى الألحان» opinion; «طيورٌ جدُّ ذكيّة» to be decided from the poem when u3-4 is built (an opinion word «جِدُّ»), else excluded.
- **Names from the text:** فيحاء = دمشق; the doctor is أبو بكر الرّازيّ; «أصحاب الوتر» = the players.

## Fixed people and scenes

None registered. The texts' characters (آلاء، عمّار، طارق والرّازيّ، همام، هند…) are text only; dialogue lines keep their speakers as printed («قالت العاصفة»، «ردّت الزّيتونة»; the play's «الرّازي:»).

## Excluded, with reasons (starting set)

- **«أتأمّل وأتحدّث»:** describing a picture, an opinion or a story about it; kept only an item with one answer that the text also gives («اسم الشجرة» → the olive of the text, «اسم اللعبة» → chess), asked about the text.
- **«أستمع وأناقش»:** items the printed text does not answer (listed above); the listening story of u3-1.
- **Reading aloud, reciting, singing before classmates** («أقرأ منتبهاً إلى لفظ…»، «أنشد»، «أنشد أنشودتي»): the engine cannot hear the child; the read-aloud words become the letter card's rows, and «أنشد» becomes a verse `order`.
- **«أتواصل شفويّاً»:** oral talk, role play, interviews.
- **Ruqaa handwriting and copying** («أكتب الجملة بخطّ الرّقعة»، «أعيد كتابة…»، the home practice pp. 95–96): manual; the letters they practise are kept in the letter-shape `sort`.
- **Open writing and feelings** («أكوّن جملة»، «أعبّر عن الصورة بجملة»، «تعلّمت من…»، «أشعر بـ…»، «لو كنت…»، «أستبدل كلمة من عندي» when no clean option set exists, «أصمّم بطاقة»، «أرسم»): no single key.
- **«التواصل مع الأهل»:** a home activity.
- **The unit openers' objectives** (pp. 3, 35, 67): addressed to the teacher, no item to practise.
- **Book items with a doubt or two readings:** «كلماتي الجديدة» p. 5 (أبت، تذلّ: not in the text); p. 87 ex. 1 «معلومات» printed in the singular shape; p. 32 game (ح ن س ا ء: more than one name fits each sentence) unless one reading is forced; p. 34 «اسمي» of the poet (نزار قباني: the letters fit, but no lesson names him); p. 69 ex. 3 (the wisdom's order); p. 85 «الظاهرة».
- **Book errors corrected and reported** (the Drive text's list): p. 14 «حِلْمٌ» built as «حُلْمٌ»; p. 54 «أستبدل الدال بالضاد» built the other way, as its words need (رُضُوض ← رُدُود، ضِفَّة ← دِفَّة); p. 61 likewise (حُدُود ← خُدُود، نَحْلَة ← نَخْلَة، حِبْر ← خَبَر); p. 88 «ينقرُ العصفورة» written «يَنْقُرُ الْعُصْفُورُ»; p. 89 «لأساعدُ» written «لِأُسَاعِدَ»; p. 94 «الطّبيب العالم» written as the title «الْعَالِمُ الطَّبِيبُ»; p. 74 the coloured words not in the poem are kept as words to read (no claim that they are in it); p. 3 the lesson called «رياضي الحبيبة» is «وطني».

## Engine features needed

Told to the user with the proposal; engine changes happen outside this project. Until then, the substitute.

1. **No handwriting** (Ruqaa, copying): excluded; the letter shapes kept as `sort`.
2. **No speech input** (reading aloud, reciting): the letter card's words are heard by tapping; verse `order`; the guide tip.
3. **No Arabic typing** (dictation, «أكتب اسم…»): `fill` of the missing letter, `letters`, heard spelling (`listen` `lang: ar`), listen and build (`wbank` + `speak:`).
4. **An Arabic voice on the device:** tapping a card row and `listen` need one; without it the word shows written and a heard-spelling question turns into copying. So at most one or two heard questions a lesson, and the dictation sentences also work as plain ordering.
5. **No «tap a word inside a sentence»** («أضع دائرة حول…»، «أحوّط…»، «ألوّن…»): `mc` of the words, or `sort`; `err` only where there is a real wrong form to correct.

## Notes from building (v1.1)

- **Built (27 Nov 2026): the whole subject**, without stopping at the user's request: 14 units (u1-1 … u1-4, u1-x, u2-1 … u2-4, u2-x, u3-2 … u3-4, u3-x), 64 lessons, 732 questions; 843 inventory items, 199 excluded with their reason (76% practised). All `check.py` passes. Course file in Drive `arabic-g2.hudhud.json` (583 KB) and `arabic-g2-contents.txt`.
- **Lesson shape kept everywhere:** l1 text · l2 letters · l3 spelling · l4 grammar · lt test (5 lessons); a worksheet unit has xl1 · xl2 · xlr. l2 and l3 were never merged: each reached 9–13 questions on its own.
- **Production** came out 27–45% a lesson (warnings only, never under 20%). What lifts it: `letters` for every «أكتب اسم ما أشاهده» and «أستبدل حرفاً» item, `sort` for letter pairs and letter shapes, `wbank` of the text's own sentence with one error-form distractor, `order` of verses and of the book's paragraph sentences. A text lesson with many single-answer book items sits near 25–30%.
- **Engine limits met:** `sort` needs 3–10 items (two items are refused); `show` needs 3–5 steps; `err` marks one whole word (not «بِـ*…*», not a punctuation mark). Punctuation marks work as `fill` options (`، / . / : / ؟ / !`) and attached to a tile in `wbank` / `order` («الطَّبِيبُ:», «فَرَحُ؟»); a tile with the mark forces the sentence order (u3-x «بِمَاذَا تَحْلُمِينَ يَا فَرَحُ؟»).
- **Letter pairs:** the third option of «أَيُّ حَرْفٍ يَنْقُصُ؟» is chosen so that it builds no common word; pictures are replaced by a short description in the prompt, and the word is built with `letters`. No picture was drawn in the whole subject: descriptions were enough, so `ag2pics.py` was not needed.
- **التاء المربوطة ة / ـة:** typed Arabic joins the letter by itself, so «أكمل بـ ة أو ـة» is asked as «كَيْفَ تَأْتِي التَّاءُ…؟ مُنْفَصِلَةً: ة / مُتَّصِلَةً: ـة / مَفْتُوحَةً: ت» and as `sort` of whole words; check the letter before the ta (فُرْشَاةٌ ends in ا, not فَرَاشَةٌ).
- **The tool words of grammar** (أَنْ، لَنْ، كَيْ، لَمْ) are asked with the verb's vowel printed, so only one tool fits («___ يَلْعَبْ» → لَمْ; «___ يَلْعَبَ» → لَنْ), and the verb is asked with the tool printed.
- **Matching exercises with more than one right pairing** (p. 91 G3 نرسم / نسمع / نكتب…) are excluded; a matching whose pairs are forced by grammar (feminine «فَتُحَلِّقُ» with «مَرْكَبَةَ الْفَضَاءِ») is kept.
- **The unit openers' objectives** serve as the revision units' coverage lines (singular, plural and opposites; grammar; spelling and punctuation; ordering sentences into a paragraph); the others are excluded as teacher objectives.
- **Stickers used:** book, house, apple, fish, clock, bird, sunny, arrow_up.
- **Book items decided while building:** p. 54 «خَـ..» and p. 30 «عـ..ـر» excluded (two letters fit), and pictures with two names (p. 47 roses, waves; p. 54 plaits; p. 89 a deer, a white flower); p. 47 «نـ..ـر», p. 54 «..ـرس» and «مـ..ـرب», p. 89 «..روب» asked with a description that fits one word; p. 69 ex. 3 (the wisdom), p. 87 ex. 3 (order of راقب / استغرب), p. 88 «طيورٌ جدُّ ذكيّة» (fact or opinion), p. 73 «ضد ترتفع» (no opposite in the poem), p. 78 «عدد طوابق المتحف», p. 50 the knight game, p. 56 the letter grid, p. 32 the letters ح ن س ا ء, p. 34 «اسمي» of the poet, p. 65 «كـ..ة اليـ..», p. 91 G3 matching: excluded with their reasons.
- **Helpers in the working directory:** `deliver.sh` (add the unit to the course file, check earlier units unchanged, rebuild both contents files, print the Drive file references), `add_unit.py`, `hud_contents.py` (from `08` §6).

## Change log

- **1.1** (27 Nov 2026): the whole subject built (14 units, 64 lessons, 732 questions); notes on production, engine limits, letter pairs without pictures, ة / ـة, tool words, matchings, openers as revision coverage, decided book items.

- **1.0** (27 Nov 2026): first version, from the whole term-1 text (`arabic-g2-s1-book.txt`, method «أ», pp. 1–96) and its map: 14 units (one book lesson a unit, the listening lesson's items in u3-x, three worksheets as revision units), five Hudhud lessons a unit (text, letters, spelling, grammar, test; letters and spelling merged when short), item ids by page, new pattern P30 (a letter pair) and the grade-2 forms of P25–P29, full diacritics, the pupil's own grammar words, traps, exclusions, book errors, engine needs.
