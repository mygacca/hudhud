# Subject style: Mathematics, grade 4 (`math-g4`)

> أسلوب مادة الرياضيات للصف الرابع وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط المتوقَّعة، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر نصٌّ مكتوب للكتاب كله بلا فواصل صفحات؛ فالصفحة من الفهرس، والتمرين القائم على شكل غير موصوف تُطلب صفحته أو يُستبعد بسبب مكتوب. الأقرب سابقةً: `math-g5` لقواعد العرض، و`science-g4` لتجميع الدروس.

**Version 1.3** · 3 Nov 2026 (1.0 approved 3 Nov 2026)

This file is for this subject only. General rules: `01`, `03`, `04`. Display rules follow `math-g5` (expressions alone, an Arabic line ends with an Arabic word); unit grouping follows `science-g4`.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "math-g4", "subject": "math", "grade": 4, "title": "الرياضيات", "source": "كتاب التلميذ، الرياضيات، الصف الرابع الأساسي (المركز الوطني لتطوير المناهج التربوية، ٢٠٢٥–٢٠٢٦): الفصول ١–٩ (ص ٨–١٧٥)."}
```

- No `digits` field: the book prints Eastern digits (١٢٣), which is the engine's default for a non-English course.
- Lesson source `math-g4-<unit>.hud`; the check writes `deliver/math-g4-<unit>.hudhud.json`, e.g. `math-g4-u2-1.hudhud.json`.

## Lesson map (approved 3 Nov 2026)

The book: nine chapters («الفصل») of 3–11 lessons, each lesson 1–4 pages; reviews («مراجعة الفصل») after chapters 2–7 only. One book lesson alone is often too thin for 9–13 independent questions plus a test (المضاعفات is one page), and a whole chapter (up to 11 lessons) too large for one delivery. So, as in `science-g4`: **book lessons grouped by topic into Hudhud units of 1–3 book lessons**; each book lesson gives one Hudhud lesson (two when it holds two concepts, never splitting one); each Hudhud unit ends with a unit test (`<uid>lt`); each chapter review is a revision unit ending with a cumulative review (`<uid>lr`). Chapters 1, 8, 9 print no review: no `-x` unit; their units' tests stand.

- Unit id `u<chapter>-<group>`; the review `u<chapter>-x`. Lesson ids `u2-1l1`, `u2-1l2`…, `u2-1lt`, `u2-xlr`.
- `order` = 1000 × chapter + 10 × group; the review 1000 × chapter + 900.
- `label` = «الْفَصْلُ الثَّانِي: الدَّرْسَانِ ١–٢» (or «الدُّرُوسُ ١–٣», «الدَّرْسُ ٤»); review «الْفَصْلُ الثَّانِي: الْمُرَاجَعَةُ». `title` = the book lessons' names as printed, joined by «، ».

| Unit id | order | Book lessons (as printed) | Pages |
|---|---|---|---|
| u1-1 | 1010 | الفصل ١ التمثيلات البيانية: ١ التمثيل البياني بالأعمدة · ٢ إنشاء تمثيل بياني بالأعمدة | ٨–١٣ |
| u1-2 | 1020 | ٣ شبكة الإحداثيات · ٤ حل المسائل: ابحث عن نمط | ١٤–٢٠ |
| u2-1 | 2010 | الفصل ٢ الأعداد حتى ٩٩٩٩٩: ١ الأعداد حتى ٩٩٩٩٩ · ٢ موازنة الأعداد وترتيبها | ٢١–٢٦ |
| u2-2 | 2020 | ٣ التقريب إلى أقرب عشرة · ٤ التقريب إلى أقرب مئة | ٢٧–٣١ |
| u2-x | 2900 | مراجعة الفصل الثاني ومرح الرياضيات | ٣٢–٣٣ |
| u3-1 | 3010 | الفصل ٣ جمع الأعداد وطرحها: ١ الجمع · ٢ الطرح · ٣ حل المسائل | ٣٤–؟ |
| u3-x | 3900 | مراجعة الفصل الثالث ومرح الرياضيات | ؟–٤٨ |
| u4-1 | 4010 | الفصل ٤ الضرب والقسمة (١): ١ معنى القسمة · ٢ الربط بين الضرب والقسمة · ٣ الحقائق المترابطة | ٤٩–٥٥ |
| u4-2 | 4020 | ٤ المضاعفات · ٥ توزيع الضرب على الجمع · ٦ ضرب العشرات | ٥٦–٦٢ |
| u4-3 | 4030 | ٧ أنماط الضرب · ٨ أنماط القسمة · ٩ حل المسائل | ٦٣–؟ |
| u4-x | 4900 | مراجعة الفصل الرابع ومرح الرياضيات | ؟–٧١ |
| u5-1 | 5010 | الفصل ٥ الهندسة: ١ الزوايا · ٢ المستطيل | ٧٢–٧٧ |
| u5-2 | 5020 | ٣ المربع · ٤ تصميم أشكال متناظرة | ٧٨–؟ |
| u5-x | 5900 | مراجعة الفصل الخامس ومرح الرياضيات | ؟–٨٧ |
| u6-1 | 6010 | الفصل ٦ الضرب والقسمة (٢): ١ الضرب دون حمل · ٢ الضرب مع الحمل (١) · ٣ الضرب مع الحمل (٢) | ٨٨–٩٦ |
| u6-2 | 6020 | ٤ ضرب ثلاثة أعداد · ٥ القسمة دون باقٍ (١) · ٦ القسمة دون باقٍ (٢) | ٩٧–١٠٥ |
| u6-3 | 6030 | ٧ القسمة مع إعادة التجميع · ٨ أصفار في ناتج القسمة · ٩ القسمة والباقي | ١٠٦–١١٤ |
| u6-4 | 6040 | ١٠ الأعداد الزوجية والفردية · ١١ حل المسائل | ١١٥–؟ |
| u6-x | 6900 | مراجعة الوحدة (الفصل السادس) | ؟–١٢٠ |
| u7-1 | 7010 | الفصل ٧ القياس: ١ محيط المستطيل · ٢ محيط المربع | ١٢١–١٢٦ |
| u7-2 | 7020 | ٣ مساحة المستطيل والمربع · ٤ حل المسائل | ١٢٧–١٣٢ |
| u7-3 | 7030 | ٥ المسافة والطول · ٦ الكتلة · ٧ السعة | ١٣٣–؟ |
| u7-x | 7900 | مراجعة الفصل السابع ومرح الرياضيات | ؟–١٤٤ |
| u8-1 | 8010 | الفصل ٨ الكسور: ١ تمثيل الكسور على مستقيم الأعداد · ٢ الكسور المتكافئة | ١٤٥–١٥٠ |
| u8-2 | 8020 | ٣ موازنة الكسور (١) · ٤ موازنة الكسور (٢) · ٥ موازنة كسر مع العدد ١ | ١٥١–١٥٧ |
| u8-3 | 8030 | ٦ ترتيب الكسور · ٧ الاستعداد لجمع الكسور وطرحها | ١٥٨–١٦١ |
| u8-4 | 8040 | ٨ جمع الكسور · ٩ طرح الكسور (ومرح الرياضيات) | ١٦٢–١٦٧ |
| u9-1 | 9010 | الفصل ٩ الوقت: ١ قراءة الوقت إلى دقيقة · ٢ قراءة الوقت (و، إلا) · ٣ النشاط والمدة | ١٦٨–١٧٥ |

28 Hudhud units. Alternative, as in `math-g5`: one book lesson = one Hudhud unit (50 units + 6 reviews), each with its own test; rejected because several lessons cannot carry 9–13 honest questions alone.

## Source and inventory

- **The text:** `texts/math-g4/book.md`, sent by the user in the first building conversation (3 Nov 2026) and saved as it came; map `texts/math-g4/00-map.txt`. **No page breaks:** a lesson's pages are its range in the contents table. Numbers, tables and the data of graphs and shapes are written out (enough to draw); figures that are only named (grids with trees, angle figures, symmetry shapes, scales, containers, clocks) are listed in the map under «صفحات تحتاج صورتها»: ask the user for that page or exclude the item with its reason.
- **What an item is:** a rule or definition line of «تعلم» / «اربط»; a worked example (status *example*, shown in a `show`); each calculation, comparison or blank of «تحقق», «تمرن», «أنشطة وتدريبات», a review; a word problem as one item, its sub-questions as items; a «تحدث» question.
- **Item id** `<lesson's first page>.<box><exercise>.<item>` (the converter adds `p`):
  `0` «ستتعلم» objectives · `X` استكشف · `L` تعلم / اربط / تعلمت سابقاً (lines and worked examples) · `C` تحقق · `S` تحدث · `T` تمرن · `A` أنشطة وتدريبات · `M` مسألة (lessons «حل المسائل») · `V` مراجعة · `F` مرح الرياضيات.
  Examples: `21.T3.2` (الأعداد حتى ٩٩٩٩٩، تمرن ٣، البند ٢), `27.L.2`, `49.X.1`, `32.V4.1`, `68.M2.1`. A review uses its first page (`32`, or the chapter's last lesson page plus `V` when the first page is unknown).
- **Question reference** (short: a long one takes two lines on the phone and pushes the options off the screen): `@src ص ٢١–٢٣، تمرن ٣` · `@src ص ٨–١١، تعلم` · `@src ص ٣٢–٣٣، مراجعة ٤`.
- **Every answer is computed** from the book's own numbers and checked by a Python calculation before delivery (a list of item → key in the working directory): a wrong key teaches a wrong fact. A puzzle with two valid answers (الفصل ٤ الدرس ٤ «لغز»: ٢١ و٦٣ و١٠٥ كلها تحقق الشروط) is excluded with that reason.

## Usual unit structure

A book lesson: «ستتعلم», «استكشف» or «تعلم» (rule and worked example), «تحقق», «تحدث», «تمرن», «أنشطة وتدريبات».

1. Each rule of «تعلم» / «اربط» is a concept: `tell` with the rule in the book's words and a table, then a `show` of the book's worked example step by step (P02), then a guided question on a **different** number, then the independent questions in the book's order (تحقق, تمرن, أنشطة).
2. «استكشف» questions become the guided questions of the first concept (they precede the rule).
3. «تحدث» questions: asked when they have one answer («هل تحتاج للحمل…؟»، «ما المضاعف الثامن للعدد ٩؟»), as `mc`; excluded when they ask the child to explain in words.
4. Each Hudhud unit ends with its test; each review unit ends with the cumulative review (shapes as in `science-g4`: `k` reminder cards, about 12 hand-picked items, ~60% production).

**New patterns expected** (proposed for `03` with the first unit that uses them):
- **Computation drill:** the book's calculations as `num:` when the result is at most 9999, otherwise `fill`/`mc` with the key and distractors built from the usual errors (carry forgotten, borrow forgotten, a digit in the wrong place). A `show` of the column method uses a place-value table drawn in a picture.
- **Place value:** «اسم المنزلة» → `mc` with the place names; expanded form → `fill` of one missing addend; word form → `mc` of three word forms; a «حصالات» table → `match` place ⇢ value.
- **Compare and order:** `mc` of `>` / `<` / `=` for a comparison; `order` of three or four whole numbers (tiles of whole numbers are fine; never digits building one number, see display); `sort` (needs carrying / does not; even / odd; rounds to ٧٥٠ / to ٦٠٠).
- **Rounding:** `mc` with the book's four options; «اختر كل عدد يُقرَّب إلى…» → `sort` into two bins.
- **Fact families and patterns:** missing number in a triangle or a pattern → `num:`; a fact family → `match` or `sort`.
- **Bar graph reading:** a bar chart drawn from the text's data (template proposed, below), then `mc` / `num:`, and `order` for «رتّب».
- **Word problem:** `pas:` with the problem, a guided step (which operation: `mc` of + − × ÷), then the answer.
- **Shapes and angles:** a drawn figure + `mc` (angle type), `cls`, `tf` on properties; `letters` on terms (قائمة، حادة، منفرجة).
- **Fractions:** a drawn shape or number line + `mc`; fraction text `٣/٤` alone in an option or cell.
- **Time:** the engine's `clock:` with `mc` (three times, one with hands swapped).

## Language and display

- Everything in Arabic. Addressing the child with `[[masc|fem]]`. Diacritics only where ambiguous (grade 4), and on each term the first time a card presents it (الْمَقْسُومُ، الْمَقْسُومُ عَلَيْهِ، الْمُضَاعَفُ، الْكُوسُ، الْبَسْطُ، الْمَقَامُ).
- Terms and place names exactly as in the book (آحاد الألوف، عشرات الألوف، الاستلاف، الحمل، الكوس، شاقولي، الخاصة التجميعية، الكسور المتكافئة).
- **Expressions never inside an Arabic sentence** (`math-g5`): `٤٣٥٣٧ + ٢٤١٢١`, `٣/٤`, `٧:١٦` stand alone in a `row:` cell, an option, a `fill:` sentence or a picture. An Arabic line ends with an Arabic word, never a digit («النَّاتِجُ فِي الْجَدْوَلِ»).
- **Direction of expressions:** with Eastern digits the engine lays `٨٠ − ٦٠ = ٢٠` out right to left, read from the right as in Arabic books (checked in u1-1); keep expressions alone in their line.
- **Never digit tiles to build one number:** tiles of pure numbers run right to left (`03` P16). Ordering whole numbers as tiles is fine (smallest on the right, as the child reads).
- **Units** in Arabic as the book prints them (سم، م، كم، كغ، غ، طن، ل، مل، سا، د، ل.س); `م²` / `سم²` alone in a cell or option.
- **Pictures may carry short Arabic labels** (axis titles, place names, vertex letters ب ج د هـ); `direction="ltr"` on every raw svg root (`04`); a label never names the answer of its own question.
- Two-option items get a third option (`01` §8). Small book errors are written correctly and reported.

## Traps specific to this subject (each gets an independent question when its unit comes, in the book's wording)

- **Place value with zeros:** ٧٠٤٢١ has ٧ in عشرات الألوف and ٠ in آحاد الألوف; the expanded form skips zero places; «عشرون ألفاً وأربعون» = ٢٠٠٤٠, not ٢٠٤٠.
- **Comparing:** more places = bigger (١٦٣٨٢ > ٨٣٦٢), else compare from the largest place.
- **Rounding:** the digit ٥ rounds up; to the nearest ten look at the ones, to the nearest hundred at the tens (١٣٨٩ → ١٣٩٠ and → ١٤٠٠); ٨٥٢ to the nearest hundred is ٩٠٠.
- **Carrying and borrowing:** a forgotten carry (٤٦٢٦١ vs ٤١٢٦١), borrowing across a zero.
- **Division:** ÷ is not commutative; dividend, divisor, quotient named as in the book; check by quotient × divisor (+ remainder) = dividend; a zero in the quotient (٤٢٨ ÷ ٤ = ١٠٧, not ١٧); the remainder is smaller than the divisor.
- **Multiples:** the first multiple of a number is the number itself; ٢١ is the 7th multiple of ٣ and the 3rd of ٧.
- **Patterns with tens, hundreds, thousands:** the number of zeros, including the zero of the fact itself (٤ × ٥٠٠٠ = ٢٠٠٠٠, four zeros).
- **Zero in a product:** anything × ٠ = ٠ (٨ × ٣ × ٠).
- **Coordinates:** horizontal first, then vertical: (٥ ، ٣) ≠ (٣ ، ٥).
- **Angles:** obtuse is bigger than a right angle, acute smaller; a straight angle is a line.
- **Rectangle and square:** every square is a rectangle, not the reverse; opposite sides equal and parallel.
- **Perimeter vs area:** perimeter = sum of the sides (or (length + width) × ٢), area = length × width, unit `سم²`; the same shape has a different perimeter and area.
- **Units:** ١ كم = ١٠٠٠ م، ١ م = ١٠٠ سم، ١ طن = ١٠٠٠ كغ، ١ كغ = ١٠٠٠ غ، ١ ل = ١٠٠٠ مل; convert before comparing (٤ كم > ٤٠٠ م).
- **Capacity vs volume** as the book defines them (سعة الإناء ٦ ل، حجم الماء فيه ٤ ل).
- **Fractions:** same denominator → bigger numerator is bigger; same numerator → **smaller** denominator is bigger (٣/٤ > ٣/٧); add or subtract only the numerators, never the denominators; a fraction equals ١ when numerator = denominator.
- **Time:** an hour has ٦٠ minutes; «الثامنة إلا خمس دقائق» is 7:55; adding durations: minutes with minutes, hours with hours.

## Fixed people and scenes

None registered. Names in problems (رامي، سلوى، جمانة، نور، فرح، صلاح…) are text only; drawn only if a question needs them, then registered by proposal. Most pictures are charts, grids, shapes, fraction models and clocks.

**Pictures:** no template fits (bar chart, coordinate grid, place-value table, angle, rectangle and square with vertex letters, number line with fractions, fraction circle or bar, balance, container). Each unit draws them as raw svg in one Python file beside the `.hud` (`math-g4-<unit>_pics.py`), reviewed on each screenshot. Templates proposed when a drawing recurs (likely: **bar chart** in u1-1, **number line** in u8-1, **fraction model** in u8).

## Excluded, with reasons (starting set)

- Drawing, folding, cutting and measuring tasks (ارسم مستطيلاً، اطوِ الورقة وقصّ، قس بالمسطرة طول الملعقة، النشاط المنزلي): manual; the property they lead to is kept.
- Writing your own problem (الدرس ٤-٩ مسألة ٤), «اذكر أشياء في بيئتك»، «المادة المفضلة لديك»، «اذكر ثلاثة أشياء في منزلك»: personal or open.
- Explaining in words («وضّح السبب»، «اشرح»): kept only when it has one short answer to choose from.
- A puzzle or question with two valid answers.
- Colouring activities («لوّن الأعداد…»): turned into `sort` when the colours stand for categories, else excluded.
- An exercise on a figure the text does not describe, when its page is not sent.

## Engine features needed (told to the user 3 Nov 2026)

Engine changes happen outside this project. Until then, the substitute in brackets.

1. **Number input is a whole number from 0 to 9999** (`num:`): chapters 2–3 work with five-digit numbers (and a sum reaches ١٦٦٦٩٦). Proposed: up to 999999. (Substitute: `fill`/`mc` with error-based distractors.)
2. **`num` is not counted as production** (`hud.py` `PRODUCTION`), though `01` §7 counts it in maths. Proposed: add `number_input`. (Until then production comes from `order`, `sort`, `seq`, `letters`, `wbank`.)
3. ~~Pure-number expressions may show right to left~~: with Eastern digits this is the Arabic reading order (u1-1); no change needed.
4. **No stacked fractions and no fraction input.** (Substitute: `٣/٤` as text alone; stacked fractions drawn in pictures.)
5. **No "tap a point on the grid" question** (`math-g5` feature 5). (Substitute: P16, three candidate points + `mc`.)
6. **No column-arithmetic layout** (numbers stacked by place). (Substitute: a drawn place-value table in the `show`.)

## Notes from building (v1.1)

- **u1-1** (bar graphs, pp. 8–13): 5 lessons (reading and ordering; difference; the flowers chart and the sum; drawing vertical and horizontal graphs; unit test), 63 questions, 54 inventory items (48 practised, 4 examples, 2 excluded). Item ids: the horizontal-graph part of p. 12 uses `12.H`; each chart's data line is `<page>.<box>.0`.
- **Charts** are drawn in `math-g4-<unit>_pics.py` (`vbar`, `hbar`): compact svg (one `path` per grid kind, shared attributes in `<g>`), plain Arabic `aria-label` without diacritics, ~1.7 KB each. Height 172 (+18 with a title); a guided question's hint box needs the small copy (`width='280'`). Labels: at most about 7 per axis (every 20 for 0–120, every 200 for 0–1200, with grid lines in between); every 5 for 0–50 is the tightest that still reads.
- **Size:** a unit with a chart on every question is ~180 KB (the svg is repeated in each question, the format has no shared image). Units without charts will be far smaller; watch the project's capacity.
- **Cards in later lessons:** `rc:` must point to a card in the same lesson, so a later lesson opens with a reminder card (`r<lesson><n>`, «تَذْكِرَةٌ: …», rows only, no picture) placed **before** the lesson's own new card, so the new card stays the default recap.
- **Expressions with Eastern digits** (`٨٠ − ٦٠ = ٢٠`) are laid out right to left by the engine, so the child reads them from the right as in Arabic books; no picture needed (seen in u1-1's worked examples).
- **Production** stays at 27–38% while `num` is not counted (engine feature 2): sources used are `order` of names by value, `sort` by a threshold («أَكْثَرُ مِنْ ثَلَاثِينَ»، written in words so the bin label ends with a word), `sort` of questions by operation, and `letters` on terms (المقياس، الطرح، الشاقولي، عنوان).
- **Book items with two answers or none:** «ما النبات الذي يزيد عدده على ٣٠ ويقل عن ٥٠؟» has two (النرجس، الفل) → a `sort`; «رتب الأشهر» has a tie (نيسان = آب) → ordered without آب; «أي العمودين متساويان» in the apple table has none → excluded as a book error. The book's «عن سطح الأرض» in تمرن ٦ (the chart says سطح البحر) is written «سطح البحر».

## Notes from building (v1.2)

- **Built so far (3 Nov 2026):** u1-1, u1-2, u2-1, u2-2, u2-x, u3-1, u3-x, u4-1, u4-2, u4-3, u4-x, u5-1, u5-2, u5-x. The user asked to build the whole subject without stopping for questions: undescribed figures are not asked for; their items are excluded with a reason, or the book's definition is drawn on a figure of our own and asked (guide `01` 2-2).
- **Shared tools in the working directory** (rebuild if lost): `mg4pics.py` (vbar, hbar, grid, grid_poly, numline, tri, groups, array, angle_fig, quad, row_of; `build(unit, P)` fills `{{name}}`), `mg4calc.py` (Eastern digits `a()`, `add_opts` / `sub_opts` with no-carry / no-borrow distractors), `run.sh <unit>` (pictures, check, contents). Computation-heavy units are written by a `gen_<unit>.py` so every key comes from Python.
- **Answers above 9999** (`num` limit) are `mc` whose distractors are the forgotten-carry, forgotten-borrow and ±1000 results.
- **Production without `num`:** (1) `order` of place-by-place steps (`٢ + ٩ = ١١ / ١ + ٣ + ٢ = ٦ / …`), forced by «من الآحاد»; (2) `order` of solving steps with verbs that force the order («نُجَزِّئُ / نَضْرِبُ / نَجْمَعُ», «المعطيات / المطلوب / الحساب / الجواب»); (3) `sort` by result, by operation, by number of zeros, by threshold; (4) `letters` on terms. An `order` of an equation's own tiles has a second valid order (`١٠ ÷ ٥ = ٢` / `١٠ ÷ ٢ = ٥`; `a + b` / `b + a`; a chain of equalities read backwards): use chunks whose order is forced (`١٠ / ÷ ٥ / = ٢`) or verb-led steps.
- **Display:** Eastern-digit expressions, comparison signs (`<` `>` mirrored by the RTL layout, as Arabic books print them) and arrows (`٦٤ ← ٦٠`) read correctly from the right; a lone sign in an option is mirrored the same way as in its sentence.
- **Rows of small pictures** (`row_of`) are laid out right to left, so «أ» is on the right.
- **`rc:` may not point to a `show`;** put the needed line in the lesson's `tell`.
- **Book items excluded as book errors or many answers:** u2-x «١٠٣٣٠ = … + ٥٠ + ٨٠٠ + ١٠٠٠٠» (impossible); u2-1 «تمرن ٣» (9 numbers, 5 blanks) and «أنشطة ٤» (blanks missing); u4-2 «٨ ، … ، ٢٠» (one blank for two multiples), the multiples puzzle, the word «سراوي»; u4-1 «١٨ ÷ ٧» taken as its printed alternative ١٤ ÷ ٧.

## Notes from building (v1.3)

- **Subject complete (3 Nov 2026):** all 28 units built and saved in `courses/math-g4/` (u1-1 … u9-1). Chapters 8 and 9 have no printed review, so no u8-x or u9-x; each of their units ends with its own test.
- **Fractions:** written inline `٣/٤` (no spaces); the engine shows the numerator on the left, and the guide card says so. A fraction alone, a chain `١/٢ = ٢/٤ = ٤/٨` and an expression `٧/٩ − ١/٣ = ٤/٩` read correctly from the right. **Never `(٢ × ٢)/(٣ × ٢)`:** the RTL layout swaps the two brackets, so the denominator shows on the left and `(٩ ÷ ٣)` reads `٣ ÷ ٩`. Write the work as separate lines instead: `٢ × ٢ = ٤ ، ٣ × ٢ = ٦`.
- **Fraction pictures** (`mg4pics.py`): `frac_bar(n, k, label)`, `frac_line(n, labels, cands)` (number line 0–1 with candidate points أ ب ج), `column(svgs)` and `bars(spec)` (a column of equal bars with stacked labels, ~1–2 KB).
- **`fill` is not production** (`hud.PRODUCTION` = `word_bank`, `sequence`, `sort`, `order`): comparison signs (`< / > / =`) and fraction results in `fill` are practice; production comes from `order` of verb-led steps («نُوَحِّدُ الْمَقَامَيْنِ / نَجْمَعُ الْبَسْطَيْنِ / النَّاتِجُ»), `sort` by result or threshold (أصغر من ١ / يساوي ١ / أكبر من ١; equivalent / not), and `letters` (مقام، بسط، بسطين، مقامين، مضاعف، واحد، تصاعدي، تنازلي، النصف، دقائق، نوحد).
- **Open boxes** («اكتب العدد المناسب في المربع»، «اذكر كسراً مكافئاً») become «أَيُّ عَدَدٍ يَصْلُحُ؟» with one valid option, or a `sort` into «يصلح / لا يصلح».
- **Book results are kept unsimplified** (`٦/٦`، `٤٠/٢٥`، `٢٨/٦٤`): no option is an equivalent of the key.
- **Time:** the engine draws an analogue clock (`clock: 7:16`, `h:mm`, 1:00–12:59, Eastern digits); digital times are written `٠٧:١٦` and durations `٤:٣٥`. «ارسم عقرب الدقائق» becomes reading a drawn clock; the book's undescribed clocks in «تحقق» (lesson 2) are replaced by clocks of our own for the same phrases.
- **Excluded in chapters 8–9:** points, boxes and shaded shapes not described (8-1 تحقق ١، تمرن ٢، أنشطة ٣؛ 8-5 تحقق؛ 8-7 استكشف); 8-9 «خزان الوقود» («٢/٣ من هذا الوقود» means multiplying fractions, not taught); 9-1 تحقق and أنشطة ١ and 9-2 تحدث (clocks not described).

## Change log

- **1.0** (3 Nov 2026): first version, from the whole book text (`texts/math-g4/book.md`) and its contents table: grouping into 28 units, item ids, display rules, traps, exclusions, engine needs; approved by the user (grouping, engine list; a page whose figure is not described is asked for when its unit comes, else the item is excluded).
- **1.1** (3 Nov 2026): notes from building u1-1 (short `@src`, compact chart svg and its sizes, reminder cards, expression direction, production sources, book items with two answers or none).
- **1.2** (3 Nov 2026): notes from building chapters 2–5 (shared tools, large answers, production patterns for computation, display of signs, row order, excluded book items).
- **1.3** (3 Nov 2026): notes from building chapters 8–9; all 28 units built (u6-1 … u7-x too) (fraction display and the bracket trap, fraction pictures, `fill` not production, open boxes, clocks, exclusions).
