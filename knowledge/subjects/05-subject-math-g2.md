# Subject style: Mathematics, grade 2 (`math-g2`)

> أسلوب مادة الرياضيات للصف الثاني وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط المتوقَّعة، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر كتاب الفصل الأول المفرَّغ بالطريقة «أ» في Drive (`math-g2-s1-book.txt`، ٨٤ صفحة، الصور موصوفة، العمليات وإشارات المقارنة بترتيب القراءة من اليمين). الأقرب سابقةً: `math-g4` (التجميع، والجرد، والعرض)، مع تشكيل كامل لأن الصف ثانٍ.

**Version 1.4** · 26 Nov 2026 (1.0 approved 26 Nov 2026)

This file is for this subject only. General rules: `01`, `03`, `04`. Unit grouping, item ids and display rules follow `math-g4`; what differs for a seven-year-old is said here.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "math-g2", "subject": "math", "grade": 2, "title": "الرياضيات", "source": "كتاب التلميذ، الرياضيات، الصف الثاني الأساسي، الفصل الأول (المركز الوطني لتطوير المناهج التربوية، ٢٠٢٥–٢٠٢٦): الفصول ١–٥ (ص ٣–٨٤)."}
```

- No `digits` field: the book prints Eastern digits (١٢٣), the engine's default for a non-English course.
- Lesson source `math-g2-<unit>.hud`; the check writes `deliver/math-g2-<unit>.hudhud.json`, e.g. `math-g2-u2-1.hudhud.json`.
- One course for the whole year: when the second term's book arrives, its units join this course (chapter numbering continued as in `science-g4`; if the book restarts at «الفصل الأول», decide the ids then, before its first unit). The `source` line is widened then.

## Lesson map (approved 26 Nov 2026)

The book: five chapters («الفصل» = the unit) of 2–10 lessons, each lesson 2–4 pages, with «أستكشف / أربط» (chapter 1 and two lessons), «أتعلّم», «أتحقّق», «أتحدّث», «أتمرّن», «أنشطة وتدريبات», and a parents' box «التواصل مع الأهل». Chapters 2–5 end with «مراجعة الوحدة» and a fun page («مرح الرياضيات» / «امرح معنا»); chapter 1 has none. As in `math-g4`: **book lessons grouped by topic into Hudhud units of 1–3 book lessons**; each book lesson gives one Hudhud lesson (two when it holds two concepts, never splitting one); each Hudhud unit ends with a unit test (`<uid>lt`); each chapter review is a revision unit ending with a cumulative review (`<uid>lr`).

- Unit id `u<chapter>-<group>`; the review `u<chapter>-x`. Lesson ids `u2-1l1`, `u2-1l2`…, `u2-1lt`, `u2-xlr`.
- `order` = 1000 × chapter + 10 × group; the review 1000 × chapter + 900.
- `label` = «الْفَصْلُ الثَّانِي: الدَّرْسَانِ ٢–٣» (or «الدُّرُوسُ ٢–٤»، «الدَّرْسُ ١»); review «الْفَصْلُ الثَّانِي: الْمُرَاجَعَةُ». `title` = the book lessons' names as printed, joined by «، ».

| Unit id | order | Book lessons (as printed) | Pages | Hudhud lessons (estimate) |
|---|---|---|---|---|
| u1-1 | 1010 | الفصل ١ قراءة البيانات: ١ استكشاف التمثيل البياني بالصور · ٢ قراءة التمثيل البياني بالصور | ٣–٨ | 2 (making a picture graph; reading one) + test |
| u2-1 | 2010 | الفصل ٢ جمع وطرح الأعداد حتى ٩٩: ١ الأعداد حتى ٩٩ | ٩–١٢ | 2 (ones and tens; writing numbers and the hundred chart) + test |
| u2-2 | 2020 | ٢ مقارنة الأعداد حتى ١٩ · ٣ مقارنة الأعداد حتى ٩٩ · ٤ ترتيب الأعداد حتى ٩٩ | ١٣–١٩ | 3 + test |
| u2-3 | 2030 | ٥ الجمع البسيط · ٦ الجمع مع الحمل | ٢٠–٢٦ | 2–3 + test |
| u2-4 | 2040 | ٧ الطرح البسيط · ٨ الطرح مع الاستلاف (١) | ٢٧–٣٢ | 2 + test |
| u2-5 | 2050 | ٩ الطرح مع الاستلاف (٢) · ١٠ حل المسائل | ٣٣–٣٧ | 2 + test |
| u2-x | 2900 | مراجعة الوحدة ومرح الرياضيات | ٣٨–٤٠ | 2 + cumulative review |
| u3-1 | 3010 | الفصل ٣ الأعداد حتى ٩٩٩: ١ العدد ١٠٠ · ٢ العد بالمئات · ٣ كتابة عدد بثلاث منازل | ٤١–٤٨ | 3 + test |
| u3-2 | 3020 | ٤ مقارنة عددين بثلاث منازل · ٥ ترتيب الأعداد | ٤٩–٥٣ | 2 + test |
| u3-x | 3900 | مراجعة الوحدة وامرح معنا | ٥٤–٥٥ | 1 + cumulative review |
| u4-1 | 4010 | الفصل ٤ الوقت: ١ الوقت بالساعات الكاملة وأنصافها · ٢ النشاط والمدة | ٥٦–٦٠ | 2 + test |
| u4-x | 4900 | مراجعة الوحدة (والمتاهة: مستبعدة) | ٦١–٦٢ | 1 + cumulative review |
| u5-1 | 5010 | الفصل ٥ جمع الأعداد حتى ٩٩٩ وطرحها: ١ جمع العشرات والمئات وطرحها · ٢ الجمع البسيط · ٣ الجمع مع الحمل | ٦٣–٧١ | 3 + test |
| u5-2 | 5020 | ٤ الطرح البسيط · ٥ الطرح مع الاستلاف (١) | ٧٢–٧٦ | 2 + test |
| u5-3 | 5030 | ٦ الطرح مع الاستلاف (٢) · ٧ حل المسائل (استعمال معطيات الصورة) | ٧٧–٨١ | 2 + test |
| u5-x | 5900 | مراجعة الوحدة وامرح معنا | ٨٢–٨٤ | 2 + cumulative review |

16 Hudhud units. **u4-x:** p. 61 has four time problems; each is built as two or three questions (compute the time, pick the clock, the duration), then the cumulative review of chapter 4. Alternative: no u4-x, the four problems become a last lesson of u4-1 before its test.

## Source and inventory

- **The text:** `math-g2-s1-book.txt` in the subject's Drive folder (method «أ», 18 Nov 2026), with its map `math-g2-s1-map.txt`. It is the source by the user's decision (26 Nov 2026), though an older copy (method «ب+») is in the student-tutor skill (`grade-2/math-s1.md`): the older copy's comparison signs are unreliable and its picture counts approximate. The skill's notes file (`math-s1-notes.md`) is used only to check keys and ambiguous points.
- **Reading the text:** pages are separated by 73 `=`, with the printed number. Operations and comparison signs are written **in reading order from the right**: «أ > ب» = a is bigger than b; «عمودي: أ + ب» is a column sum with a on top; «□» an empty digit box. Pictures are described in `[ ]` with counts.
- **What an item is:** a rule line of «أتعلّم» / «أربط» (or a speech bubble that states the rule); a worked example (status *example*, shown in a `show`); each calculation, comparison, blank or row of «أتحقّق», «أتمرّن», «أنشطة وتدريبات», «حساب ذهني», «مهارات تفكير», a review or a fun page; a word problem as one item (its two questions as two items); a «أتحدّث» question; each «التواصل مع الأهل» box as one item.
- **Item id** `<page>.<box><exercise>.<item>` (the converter adds `p`), with the item's **own page** (the text has page breaks, unlike `math-g4`):
  `0` chapter page · `X` أستكشف · `R` أربط · `L` أتعلّم (lines and worked examples) · `C` أتحقّق · `S` أتحدّث · `T` أتمرّن · `A` أنشطة وتدريبات · `K` حساب ذهني / مهارات تفكير / استدلال منطقي · `H` التواصل مع الأهل · `V` مراجعة الوحدة · `F` مرح الرياضيات / امرح معنا.
  Examples: `11.T1.3` (٨٠ = … آحاد و … عشرات), `14.A2.1`, `24.S.1`, `38.V3.2`, `40.F.5`.
- **Question reference** (short, so the options stay on the phone screen): `@src ص ١٤، أتمرّن` · `@src ص ٢٠، أتعلّم` · `@src ص ٣٨، مراجعة ٣`.
- **Every answer is computed** from the book's own numbers by Python before delivery (`mg2calc.py`, a list of item → key): a wrong key teaches a wrong fact.

## Usual unit structure

1. Each rule of «أتعلّم» (or «أستكشف» + «أربط») is a concept: `tell` with the rule in the book's words (at most two short sentences) and a picture of the counting blocks, then a `show` of the book's worked example step by step (أ – ب – جـ as printed), then a guided question on a **different** number, then the independent questions in the book's order (أتحقّق، أتمرّن، أنشطة).
2. **The worked example's numbers are never a question's numbers** (`01` 3-2). When the book's example is the only one, the numbers of «التواصل مع الأهل» are a ready second example (٢٨ + ١٧, ٨٩ − ٢٤, ٩١ − ٥): used for the guided question or the `show`.
3. «أتحدّث» questions with one answer become `mc` («هَلْ نَحْتَاجُ إِلَى الْحَمْلِ؟»، «كَمْ مِئَةً فِي الْأَلْفِ؟»، «الْعَدَدُ الَّذِي آحَادُهُ ٥ وَعَشَرَاتُهُ ٩»); those asking to explain in words become `order` of the steps when the steps are the book's own (أجمع الآحاد / أجمع العشرات), else excluded.
4. Each Hudhud unit ends with its test (P19 adapted as in `math-g4`: reminder cards `k1…`, 9–11 questions, two `err` on the unit's real errors, `sort`, `order`, `num`); each review unit ends with the cumulative review (P20, ~12 items).

**Patterns from `math-g4` reused:** computation drill (`num:`, all answers ≤ 999 here, so `num` fits every result); compare (`mc` of `>` / `<` / `=`); order whole numbers as tiles (smallest on the right); «اختر عدداً» with several valid answers → `sort` «يَصْلُحُ / لَا يَصْلُحُ»; a word problem → `pas:` + a guided «أَيُّ عَمَلِيَّةٍ؟» (`mc` جمع / طرح / …) + the answer; `order` of verb-led steps for production.

**New patterns expected** (proposed for `03` with the first unit that uses them):
- **Picture graph** (chapter 1): the table drawn as a raw svg (rows of small icons, one icon = one pupil, as the book's key says), then `num` (how many), `mc` (most / least), `num` (how many more / fewer), `sort` of the rows by a threshold; «لوّن العدد نفسه» and «نظّم الحيوانات» become: count in the drawn scene → `num`, then pick the right finished graph among three drawn ones (`mc`).
- **Base-ten blocks** (chapters 2, 3, 5): a drawn board of hundreds (10×10 squares), tens (rods) and ones (small squares) → `num` for the number, `fill` «… آحَادٍ وَ … عَشَرَاتٍ», `match` board ⇔ number.
- **Fish mouth** (comparing, p. 13): the `tell` draws the fish opening towards the bigger group; questions `mc` of the three signs, and «أَيُّ عَدَدٍ يَصْلُحُ؟».
- **Column arithmetic** (chapters 2 and 5): a drawn column table (مئات | عشرات | آحاد, ones on the right) with the carry or borrow circles; the `show` builds it step by step, the child answers with `num`; `sort` «يَحْتَاجُ إِلَى حَمْلٍ / لَا يَحْتَاجُ» (or استلاف) for the book's «لوّن / ضع ✓»; «اكتشف الخطأ» → `mc` of three column results or `err` on a written sentence.
- **Part–whole and number chains** (the tortoises p. 38, the chain p. 39, the stars p. 40, the butterflies p. 65): one `num` per blank, each chain step its own question; the tortoise's two sentences after its picture.
- **Clock reading** (chapter 4): the engine's `clock:` (`7:30`) with `mc` of three times (one with the hands swapped: long on ٦ read as «السَّادِسَةُ»); «ارسم العقرب» becomes «إِلَى أَيِّ عَدَدٍ يُشِيرُ عَقْرَبُ الدَّقَائِقِ؟» (`mc` ١٢ / ٦ / …) or the choice of the right clock among three.
- **Price list** (pp. 26, 44, 80–81): the list in a `tell` card as `row:` lines (item => price), every problem answerable from the card (`rc:`).

## Language and display (approved)

- Everything in Arabic. Addressing the child with `[[masc|fem]]`. **Full diacritics** on every card, instruction, option, bridge and explanation (grade 2, `01` §6), on the plain Standard Arabic of the book.
- **A seven-year-old reader:** card text one or two short sentences; options of one to four words or a number; bridges short («[[انْظُرْ|انْظُرِي]] إِلَى الْآحَادِ أَوَّلًا.»). A parent may be reading with the child; nothing assumes they are.
- Terms exactly as in the book: الآحاد (= الواحدات), العشرات، المئات، المنزلة، الحمل (المبادلة: ١٠ واحدات بعمود عشرة)، الاستلاف، الصيغة التفصيلية، السابق والتالي، تصاعدياً، تنازلياً، عقرب الدقائق، عقرب الساعات، المدة، التمثيل البياني بالصور، المفتاح. The card says once that الواحدات and الآحاد are the same.
- **Expressions never inside an Arabic sentence** (`math-g4`): `٣٨ + ٦ = ٤٤`, `٢٧ > ٢٢`, `٧:٣٠` stand alone in a `row:` cell, an option, a `fill:` sentence or a picture. An Arabic line ends with an Arabic word, never a digit.
- **Direction:** with Eastern digits the engine lays expressions and comparison signs out right to left, as the book prints them (checked in `math-g4`); the `.hud` writes them in reading order, exactly as the Drive text does («٣ > ١» = three is bigger). Checked on the first unit's screenshots, since this subject teaches the signs themselves.
- **Never digit tiles to build one number** (`03` P16): whole-number tiles are fine.
- **Column work** is always a picture (the engine has no column layout); headers آحاد · عشرات · مئات in the picture, ones on the right as in the book; `direction="ltr"` on every raw svg root (`04`).
- **Time:** digital times written `٧:٣٠` (hour first, as the Drive text does); analogue clocks by the engine's `clock:`. «السَّاعَةُ السَّابِعَةُ تَمَامًا» and «… وَالنِّصْفُ» as in the book.
- Money as printed («ليرة»، «ليرات»، «ليرة سورية»).
- Two-option book items («( ٦٤ ، ١٠٠ )») get a third option (`01` §8). Small book errors are written correctly and reported (below).

## Traps specific to this subject (each gets an independent question when its unit comes)

- **Ones are named before tens** in the book («٣ آحاد و ٨ عشرات = ٨٣»): the child writes ٣٨. The distractor is always the reversed number.
- **Zero places:** ٥٠ = ٠ آحاد و ٥ عشرات; ٢٠٦ = ٢٠٠ + ٠ + ٦ (not ٢٦); the tens of ٥٠٤ are worth ٠; ١٠٠ is ١٠ عشرات, ١٠٠٠ is ١٠ مئات.
- **The value of a digit** is not the digit: in ٥٨٣ the ٨ is worth ٨٠.
- **Comparing:** the fish's mouth opens towards the bigger number; tens first, then ones (٧٣ > ٣٧); more places is bigger (٩٩ < ١٠٠، ٥٢٣ > ٥٢، ١٠٠ > ١٠); equal numbers take `=`.
- **Ordering:** «من الأصغر إلى الأكبر» (تصاعدياً) vs «من الأكبر إلى الأصغر» (تنازلياً); a one-digit number among two-digit ones (٩ in ٢٢ ، ٩ ، ٢٩ ، ٣٣).
- **Carrying forgotten:** ٣٨ + ٦ = ٣٤ (not ٤٤); ٢٧ + ١٥ = ٣٢; ١٧٢ + ٤٥٣ = ٥٢٥.
- **Borrowing errors, from the book's own «اكتشف الخطأ»:** subtracting the small digit from the big one (٧٤ − ٦ = ٧٨); borrowing without lowering the tens (٤٣ − ١٧ = ٣٧) or the hundreds (٤٦٣ − ٣٨١ = ١٨٢).
- **A zero in front:** ١٤٢ − ١١٥ = ٠٢٧ is written ٢٧.
- **Choosing the operation:** «كم بقي»، «كم يزيد»، «كم ينقص» → subtraction; «ما مجموع»، «كلّها»، «أصبح»، «في اليومين» → addition; p. 37 ex. 3 needs both in turn.
- **Picture graph:** each picture is one pupil (the key); «كم يزيد» compares two rows.
- **Clocks:** the long hand is the minutes, the short the hours; at half past the short hand is **between** two numbers (p. 58 ex. 4: long on ٦, short between ١٢ and ١ is ١٢:٣٠, not السادسة); counting duration from ٨ to ١ is five hours.

## Fixed people and scenes

None registered. Names in problems (يحيى، يزن، صلاح، ربيع، سعيد، حسام، جمان، شادي، حسّان، أمجد، كرم، سامر، ريم، رؤى، سامي) are text only. The book's children appear only as speakers of a rule bubble: the rule goes into the card, the child is not drawn. Pictures are counting blocks, picture graphs, column tables, fish, number rulers, the hundred chart, clocks (engine) and a few counted objects.

**Pictures:** no template fits. Each unit draws them as raw svg in one shared Python file in the working directory (`mg2pics.py`, as `mg4pics.py`: `blocks(h, t, o)`, `column(a, b, op, carry)`, `picgraph(rows, key)`, `fish(a, b)`, `ruler(lo, hi, marks)`, `hundred_chart(shown)`, `chain(start, steps)`, `tortoise(whole, part)`), compact (~1–2 KB each), reviewed on each screenshot. Library pictures with `count:` (apple, fish, bird…) for simple counting.

## Excluded, with reasons (starting set)

- «التواصل مع الأهل»: a home activity for the parent; one excluded item per lesson (its numbers may serve as a worked example, then status *example*).
- Drawing and colouring for its own sake («ارسم في المجموعة الفارغة»، the maze p. 62 «ساعد الطفلة»): manual; a colouring that stands for a category becomes `sort` (`math-g4`).
- Open or personal answers with no single key: «اختر نوعين من الأزهار» (p. 26) becomes the three pairs computed, one question each; «اختر من قسم المطالعة نوعين ترغب» (p. 81) — of its three pairs only one stays within ٩٩٩ (٣٧٥ + ٤٢٥ = ٨٠٠): asked as that pair; «أيهما أطول كتابة الواجبات أم النوم؟» (p. 60), «لماذا سُمّي…؟» (p. 4), «كم من الوقت احتجت…؟» (p. 62): excluded.
- «اكتب عدداً مناسباً» with many answers (p. 17, p. 39 ex. 5 rows ٤–٦, p. 50 أتمرّن rows with two right answers): turned into «أَيُّ عَدَدٍ يَصْلُحُ؟» with one valid option, or `sort` «يَصْلُحُ / لَا يَصْلُحُ».
- A matching exercise with a spare item (p. 22: ٤٩; p. 46: سبعمئة; p. 48: ٩٤٧; p. 58: ٩:٠٠): the real pairs as `match`, the spare item asked on its own when it has an answer.
- **Book errors** (from the Drive text's list; corrected and reported): p. 34 أتحقّق «٨٣ − ٩٢» built as ٨٣ − ٢٩; p. 78 أتحدّث «٣٢٥ − ٣٥٥» excluded (no answer at this grade); p. 39 ex. 5 «٨٠ = ٩٩ _ …» read as subtraction (٩٩ − ١٩ = ٨٠) — **to confirm from the page** when u2-x is built; p. 64 the unclear sign in «التواصل مع الأهل» (excluded with the box). Language slips (صوتَ، الحمراءَ، السيركَ، مجموعةَ، الأحاد، عدد → عدداً) are written correctly in any card that uses the sentence.
- **Pictures to confirm when their unit comes** (ask for the one page, else exclude): p. 29 thermometers (night «٣٠ تقريبًا»); p. 80 the notebook (٦٠) and «علبة الألوان الخشبية» (١٥٠, not named in the picture) for p. 81 ex. 2; p. 55 the race order (described, no doubt marked: used as is).

## Engine features needed (to tell the user)

Engine changes happen outside this project. Until then, the substitute in brackets.

1. **`num` is not counted as production** (`hud.py` `PRODUCTION`), though `01` §7 counts it in maths, and here nearly every calculation is a `num`. Proposed: add `number_input`. (Until then production comes from `sort`, `order` of numbers and of steps, `seq`; expected 30–40%.)
2. **No column-arithmetic layout** and no digit-by-digit answer with a carry box. (Substitute: a drawn column table and a `num` for the result.)
3. **No "draw the hands" and no "tap to colour" question.** (Substitute: `mc` on the hand's number, or the right clock among three; `sort` for colouring.)
4. ~~Number input up to 9999 only~~: every result in this book is ≤ ٩٩٩ (and ٢٤ + ٢٤ = ٤٨ hours), so no limit is met.

## Notes from building (v1.1)

- **u1-1** (pp. 3–8): 4 lessons (organising; the key and reading; comparing rows; unit test), 43 exercises, 33 inventory items (31 practised, 2 excluded: the two parents' boxes), production 36–42%.
- **`mg2pics.py`** (working directory; rebuild from this note if lost): `picgraph(title, rows, cells, aria, key, cell, W, hi, lab_w)` draws a picture graph with the labels on the right, drawn **after** the cells (else the cells hide them), a 100 px label column, the grid as one `path`, a highlighted cell `hi={(row, col)}`; the key is «الْمِفْتَاحُ» + icon + text (no colon: an LTR svg moves it to the wrong side). Icons: tomato, cucumber, lemon, carrot, leaf, crayon, child, star, rabbit, deer, duck, bird. `build(src, dst)` fills `{{name}}` (never write `{{…}}` in a comment).
- **Size:** a picture graph ~5 KB; the unit file ~260 KB, since each picture repeats in every question.
- **A guided `num` with a picture** carries the hint box and the keypad: give it a two-row picture (`run_swim`) and a short question, or it does not fit 390×844.
- **Production without `num`:** `order` of the book's reason in three chunks («لِأَنَّهُ / يَسْتَخْدِمُ الصُّوَرَ / بَدَلًا مِنَ …»), `order` of rows by count (no ties), `sort` by a threshold written in words («أَكْثَرُ مِنْ ثَلَاثَةِ تَلَامِيذَ»), `sort` «الْعَدَدُ نَفْسُهُ مِثْلَ … / عَدَدٌ آخَرُ», `sort` of question words into نَطْرَحُ / نَجْمَعُ, `letters` on a term (صور، مفتاح).

## Notes from building (v1.2)

- **Built (26 Nov 2026):** u1-1, u2-1 … u2-5, u2-x (7 units, 27 lessons, 287 exercises). The user asked to build the whole subject without stopping: doubtful items are excluded with their reason and reported, not asked.
- **A question made only of numbers and signs** (`num` / `tf` text such as «١١ + ___ = ١٥», «٦٥ − ١٥») is laid out left to right by the engine (no strong letter), so a subtraction reads backwards from the right. Start such a text with U+200F (RLM); `fill` sentences and `err` tiles are already right to left. u2-3, u2-4, u2-5 were rebuilt with the mark before any of them was reported in the game.
- **Comparison signs:** written in reading order in the `.hud` («٣ > ١»); the engine mirrors them, so the mouth opens towards the bigger number as in the book (checked on u2-2 t1); a lone sign option is mirrored the same way.
- **`rc:`** must point to a card in the same lesson: a later lesson starts with a reminder card `r1` before its own card.
- **Guided questions:** a guided `num` with a picture does not fit 390×844 (hint box + keypad); make it a `mc`, crop the picture (`hchart(rows=…)`), or drop the picture.
- **More tools in `mg2pics.py`:** `blocks(t, o)` and `blk_key()` (tens rods, ones squares, ones on the right), `hchart(given, q, hi, rows)` (hundred chart from the right), `groups(ic, nr, nl, fishmouth)` and the fish whose mouth opens to the bigger group, `ruler(lo, hi, marks, blanks)` (grows to the right, as in the book), `column(a, b, op, res, carry, cross, over)` (column work with carry circles and borrow marks), `tortoise(whole, p1, p2)`, `chain(vals, ops)`. `build()` also draws `{{c<a>p<b>[r<res>][k<places>]}}` / `{{c<a>m<b>…}}` columns by name (`x` for a box □).
- **Excluded so far, with reasons:** p. 19 horse riddle (the Drive text gives ي ٣٨ و هـ ٣٦، which do not spell «صهيل»; the skill copy has ٢٨ و٢٦: check the page); p. 29 thermometers (night reading «٣٠ تقريبًا»); the parents' boxes; the spare items of matching exercises.
- **Book corrections used:** p. 34 «٨٣ − ٩٢» built as ٨٣ − ٢٩; p. 39 «٨٠ = ٩٩ _ …» read as subtraction (٩٩ − ١٩).

## Notes from building (v1.3)

- **Built (26 Nov 2026):** chapters 3 and 4 too (u3-1, u3-2, u3-x, u4-1, u4-x): 12 units, 41 lessons.
- **Digital times** are written hour RLM : RLM minutes (`٧‏:‏٣٠`), so the hour shows on the right as in the book's digital clock («اليمنى للساعة واليسرى للدقائق»); without the marks the engine shows the hour on the left. `clock:` keeps Latin `7:30`.
- **Clock pictures for cards:** `clock_face(h, m, aria)` in `mg2pics.py` (long red minute hand, short blue hour hand, as in the book, with a two-line key); questions use the engine's `clock:`.
- **Hundreds:** `rods_row([9, 1])`, `flats(n)`, `blocks(t, o, h=…)` with a hundreds column.
- **p. 54 triangle puzzle** has two mirror solutions: asked only what both share (the pairs that make 900 with 0; 300 in the middle of the side without 0).
- **Production in time lessons** stays near 20–30%: most items are clock readings (`mc`); `sort` (تمامًا / والنصف؛ القصير على عدد / بين عددين)، `order` of times and of durations, `letters` (نصف) carry it.

## Notes from building (v1.4)

- **Built (26 Nov 2026): the whole subject.** Chapter 5 too (u5-1, u5-2, u5-3, u5-x): 16 units, 54 lessons, all checks passed. Production 23–30% in chapter 5 (below the 40% target, above the 20% floor).
- **Transcription disagreements in chapter 5** (Drive text used, unless it leaves the lesson): p. 66 the Drive text gives ٣٣٤ + ٤٦٢ = ٧٩٦ (skill ٣٢٤ → ٧٨٦); p. 67 C1 the Drive text gives ٧٥٨ + ٣٣١, which passes ٩٩٩ and leaves simple addition, so the skill's ٧٥٨ + ٢٣١ = ٩٨٩ was used; p. 68 ٦٣٣ + ١٥٣ and ٣٠٧ + ٢٣٣ (skill ٦٣٢، ٣٠٧ + ٢٣٢); p. 71 ٤٩٥ + ١٢٣ (skill ١٢٢); p. 72 ٨٥٨ − ٨٣٣ (skill ٨٣٢); p. 74 ٤٥٧ − ٢٣٧ (skill ٢٢٧); p. 76 ٨٧٩ − ٢٣٤ (skill ٣٣٤); p. 79 ٤٩٥ − ٢٧٥ (skill ٤٩٠). **To confirm from the pages.**
- **Excluded in chapter 5:** p. 78 أتحدّث «٣٢٥ − ٣٥٥» (book error); p. 81 ex. 2 (the notebook and the wooden colours box are not named in the picture); the parents' boxes (their numbers used as worked examples).
- **p. 75** the book writes ١٤٢ − ١١٥ = ٠٢٧: the column picture keeps ٠٢٧, the card says ٠٢٧ = ٢٧.
- **Price board** for p. 80 (`board(sections, aria, rh, hh)` in `u5_3_pics.py`): three sections, names right, prices left in red; a compact two-section version for questions with long options or `sort` (the full board does not fit 390×844 with them).
- **A `tell` `note:` is a warning** and needs `ok:` and `no:`; for a plain remark use a `row:`.
- **Sticker pictures** come from the engine's library only (sunny … paw; no `star`).

## Change log

- **1.4** (26 Nov 2026): the subject is complete (16 units, 54 lessons); notes from chapter 5 (transcription disagreements, exclusions, the price board, `note:` needs ok/no, sticker pictures).
- **1.3** (26 Nov 2026): notes from chapters 3–4 (digital time direction, clock pictures, hundreds pictures, the triangle puzzle).
- **1.2** (26 Nov 2026): notes from chapter 2 (u2-1 … u2-x): the RLM fix for pure-number questions, sign direction, reminder cards, picture tools, exclusions.
- **1.1** (26 Nov 2026): notes from building u1-1 (picture tools, sizes, fit of a guided `num`, production sources).
- **1.0** (26 Nov 2026): first version, from the whole book text of term 1 (`math-g2-s1-book.txt`, method «أ», pp. 1–84) and its map: grouping into 16 units, item ids by page, display for grade 2 (full diacritics), traps, exclusions, book errors, engine needs. Approved by the user as proposed (16 units, u4-x as a small revision unit, full diacritics).
