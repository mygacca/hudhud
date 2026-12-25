# Subject style: Mathematics, grade 6 (`math-g6`)

> أسلوب مادة الرياضيات للصف السادس وحدها: رأس المادة، وخريطة الدروس، والجرد، والعرض، والفخاخ، وأخطاء الكتاب، والمستبعَد، وحدود المحرّك.
> المصدر كتاب العام كاملاً (١٧٢ صفحة، ٦ وحدات، ٤٥ درساً) مفرَّغاً بالطريقة «أ» في Drive (`math-g6-book.txt`).
> اعتمده المستخدم في ٢٤ ديسمبر ٢٠٢٦ كما اقتُرح: أرقام لاتينية كالكتاب (بالمحرّك 3.3.4)، ووحدة لكل درس، وتصحيح أخطاء الكتاب.

**Version 1.2** · 24 Dec 2026 (1.0 approved by the user the same day; 1.1 adds the building notes of u1-1; 1.2 those of the whole course)

This file is for this subject only. General rules: `01`, `03`, `04`. The nearest precedents are `math-g5` (unit structure, pictures, tools) and `math-g4` (fractions, time).

## Course header (copied as is after `@course` in every unit)

```json
{"id": "math-g6", "subject": "math", "grade": 6, "title": "الرياضيات", "digits": "latin", "source": "كتاب التلميذ، الرياضيات، الصف السادس (المركز الوطني لتطوير المناهج التربوية، 2025–2026): الوحدات 1–6 (ص 3–172)."}
```

- `digits: latin` needs engine 3.3.4 or later (below).
- Lesson source `math-g6-<unit>.hud`, written by `gen_<unit>.py`; the check writes `deliver/math-g6-<unit>.hudhud.json`.
- One course for the whole year. The book does not say how it is split into two terms, so the units keep the book's order.

## Digits: Latin, as the book (the user's decision, 24 Dec 2026)

The book prints Latin digits, `x`, `2^5` as a superscript, `GCD`, `LCM`, `cm²`, `dam³`, `1h:20m:35s`. The course shows them as printed, in the text and in the pictures, with `"digits": "latin"` in the course header.

- **Engine 3.3.4 is required** (made in this conversation, 24 Dec 2026, sent to the user as `hudhud.html` with the updated skill): `digits` is kept for a course added through the parent panel, in the file downloaded from it and in the standalone game; `²` and `³` belong to the unit before them; an option's text is one piece. On 3.3.3 the course opens, but its text shows Eastern digits.
- **The checks need it too:** if the skill in a later conversation still says 3.3.3 (`APP_VERSION` in `engine/src/js/01-core.js`), ask the user to add the updated skill before building.
- No other course has the field; none of them changes. `math-g5` stays Eastern.

## Lesson map

**One book lesson = one Hudhud unit** (as in `math-g5`). Each has 1–4 lessons (one per concept or «تعلّم» part, 9–13 independent questions each) and ends with a unit test `<uid>lt` (`03` P19). The book has no revision pages, so there are no `u<n>-x` units.

- Unit id `u<book unit>-<book lesson>`; lesson ids `u1-3l1`…, `u1-3lt`.
- `order` = 1000 × book unit + 10 × book lesson.
- `label` = «الوحدة الأولى: الدرس الأول» …; `title` = the lesson name as printed. Lesson numbers follow the contents page (the printed numbers of «تصنيف المثلث»، «الانسحاب»، «الدوران» are wrong).

| Unit id | order | Book lesson | Pages |
|---|---|---|---|
| u1-1 | 1010 | الوحدة الأولى 1: التمثيل البياني بالخطوط | 3–5 |
| u1-2 | 1020 | 2: الأعداد الطبيعية (1) | 6–7 |
| u1-3 | 1030 | 3: الأعداد الطبيعية (2) | 8–12 |
| u1-4 | 1040 | 4: الأعداد الطبيعية (3) | 13–15 |
| u1-5 | 1050 | 5: المستقيم | 16–18 |
| u1-6 | 1060 | 6: التعامد والتوازي | 19–23 |
| u1-7 | 1070 | 7: الزوايا | 24–27 |
| u1-8 | 1080 | 8: تصنيف المثلث | 28–31 |
| u2-1 | 2010 | الوحدة الثانية 1: جمع الأعداد الطبيعية وطرحها | 32–34 |
| u2-2 | 2020 | 2: ضرب الأعداد الطبيعية | 35–38 |
| u2-3 | 2030 | 3: قسمة الأعداد الطبيعية | 39–41 |
| u2-4 | 2040 | 4: القوى | 42–44 |
| u2-5 | 2050 | 5: ترتيب العمليات الحسابية | 45–48 |
| u2-6 | 2060 | 6: متوازي الأضلاع | 49–52 |
| u2-7 | 2070 | 7: رسم متوازي الأضلاع | 53–56 |
| u3-1 | 3010 | الوحدة الثالثة 1: تحليل عدد إلى جداء عوامل | 57–59 |
| u3-2 | 3020 | 2: القاسم المشترك الأكبر | 60–63 |
| u3-3 | 3030 | 3: المضاعف المشترك الأصغر | 64–66 |
| u3-4 | 3040 | 4: المتوسط الحسابي | 67–68 |
| u3-5 | 3050 | 5: حالات خاصة: مستطيل، معين، مربع | 69–73 |
| u3-6 | 3060 | 6: التناظر المحوري | 74–78 |
| u3-7 | 3070 | 7: شبه المنحرف | 79–82 |
| u4-1 | 4010 | الوحدة الرابعة 1: جمع الكسور المركبة وطرحها | 83–86 |
| u4-2 | 4020 | 2: ضرب الكسور | 87–89 |
| u4-3 | 4030 | 3: قسمة كسرين | 90–92 |
| u4-4 | 4040 | 4: العبارات الجبرية | 93–96 |
| u4-5 | 4050 | 5: المعادلات | 97–99 |
| u4-6 | 4060 | 6: الانسحاب | 100–104 |
| u4-7 | 4070 | 7: الدوران | 105–109 |
| u5-1 | 5010 | الوحدة الخامسة 1: جمع الأعداد العشرية وطرحها | 110–113 |
| u5-2 | 5020 | 2: ضرب الأعداد العشرية (1) | 114–116 |
| u5-3 | 5030 | 3: ضرب الأعداد العشرية (2) | 117–121 |
| u5-4 | 5040 | 4: قسمة الأعداد العشرية | 122–124 |
| u5-5 | 5050 | 5: وحدات قياس الطول | 125–128 |
| u5-6 | 5060 | 6: حساب المحيط | 129–132 |
| u5-7 | 5070 | 7: حساب المساحة | 133–137 |
| u5-8 | 5080 | 8: التشابه | 138–141 |
| u6-1 | 6010 | الوحدة السادسة 1: النسبة والتناسب | 142–145 |
| u6-2 | 6020 | 2: النسبة المئوية | 146–149 |
| u6-3 | 6030 | 3: وحدات قياس المساحة والحجم | 150–155 |
| u6-4 | 6040 | 4: مساحة متوازي الأضلاع | 156–158 |
| u6-5 | 6050 | 5: مساحة الدائرة | 159–160 |
| u6-6 | 6060 | 6: المساحة والمحيط | 161–163 |
| u6-7 | 6070 | 7: الزمن | 164–167 |
| u6-8 | 6080 | 8: الموشور القائم والأسطوانة | 168–172 |

45 Hudhud units. Page ranges are those of the Drive map `math-g6-map.txt`.

## Source and inventory

- **The text:** `math-g6-book.txt` in the subject's Drive folder (method «أ», 24 Dec 2026), with its map `math-g6-map.txt`. The student-tutor skill has no grade 6 yet; once `grade-6/math.md` is added, the skill comes first (project instructions).
- **Reading the text:** pages separated by 73 `=` with the printed number; operations as printed (left to right); fractions `a/b`, mixed numbers `3 1/2`, powers `2^5`; big numbers joined (the book prints them in groups of three); pictures in `[ ]`; the book's errors at the end.
- **Item id** `<page>.<box><exercise>.<item>`, as in `math-g5`: `0` introduction and «سنتعلّم» · `N` انطلاقة نشطة · `A` نشاط · `L` تعلّم lines · `E1, E2` worked examples · `C` تحقّق من فهمك · `S` تعبير شفهي · `T` تدرّب. Examples: `12.T2.c`, `51.C2.1`.
- **Question reference:** `@src ص 12، تدرّب 2` · `@src ص 25، تعلّم`.
- **Every key is computed** in the generator (Python: `fractions`, `decimal`) and re-read before delivery.

## Usual unit structure

As in `math-g5`: each «تعلّم» part is a concept: `tell` (the book's rule, a picture, rows, `ok:`/`no:`) → `show` of a worked example (3–5 steps; its numbers are never a question's) → one guided question → independent questions in the book's order.

- **Calculation:** a whole-number answer up to 9999 is typed (`num`); bigger numbers, decimals and fractions are `mc` with distractors made from real errors.
- **Drawing and constructing** (perpendicular, parallel, parallelogram, symmetry, translation, rotation): the **steps** become an `order`, the **result** a question on our own drawn figure (three candidate points or shapes). Only the drawing itself is excluded.
- **«تعبير شفهي»** becomes an `order` of the book's own steps or a `sort` of true and false statements.
- **Production** (target 40%, never under 20%): `order` of steps and of values, `sort` by property, by result or by operation, «which step is wrong» built on `order`.
- **Unit test:** reminder cards `k1`, `k2` («تذكرة: …»), 9–11 questions, about 45% production.

## Language and display

- Instructions and explanations in Arabic, diacritics only where ambiguous (grade 6), the child addressed with `[[masc|fem]]`. Terms exactly as in the book (الحلقة، الخانة، المستقيم، نصف المستقيم، القطعة المستقيمة، الكوس، شاقولي، المتقابلتان بالرأس، المتجاورتان، الأس، الأساس، القاعدة الوسطى، الانسحاب، الدوران، طبوقان، الموشور القائم…).
- **Expressions never inside an Arabic sentence:** they stand alone in `pas:`, an option, a `row:` cell, a `step:` or a picture. An Arabic line ends with an Arabic word.
- **Direction (with Latin digits):** an expression made of digits, letters and signs is wrapped in U+202D … U+202C, so it reads left to right as the book prints it (tried on the page: right in passages, options, rows and sort cards). Never in `fill:` around a blank (the line is cut in two there): use `mc` with `☐` in the passage.
- **Big numbers** in groups of three with a no-break space U+00A0, as the book prints them.
- **Powers** with superscript characters (`4⁶`, `2³ × 3² × 5`); decimals with a point; `×`, `÷`, `−` as printed.
- **Fractions:** `3/4` and `2 3/4` as text; stacked fractions are drawn on the cards. Never brackets around a fraction's parts (`math-g4` 1.3): the work is written as separate lines.
- **Units** as symbols from the book (`cm`, `dam`, `m²`, `dm³`), each named in Arabic on the lesson's card.
- **Angles, rays and segments:** `∠BAC`, `[AB)`, `[AB]`, `(AB)`, with U+200E before them inside Arabic text.
- Pictures: raw svg with `direction='ltr'`, no picture without evidence (`04`); guided questions take the small size.
- Two-option book items get a third option (`01` §8).

## Traps (each gets an independent question when its unit comes)

- **Unit 1:** 8/4 is a natural number, 7/6 is not; a zero inside a ring; the digit 5 rounds up, and rounding to a place looks only at the digit to its right; more places is bigger; `(AB)`, `[AB)`, `[AB]` are three different things, and `[AB)` ≠ `[BA)`; two lines that do not meet in the drawing may still cross; two perpendiculars to one line are parallel, not perpendicular; vertically opposite angles are equal, adjacent ones on a line add up to 180°; a triangle has two names (by sides and by angles).
- **Unit 2:** borrowing across zeros; a zero in the quotient; 0 ÷ a = 0; 2³ = 8, not 6; 3² + 5² ≠ (3 + 5)²; brackets, then powers, then × ÷, then + −; × and ÷ from the left; opposite versus consecutive angles; the diagonals of a parallelogram bisect each other but are not equal in general.
- **Unit 3:** divisible by 3 looks at the sum of digits, by 4 at the last two digits; GCD takes the smallest exponent, LCM the biggest; no common factor gives GCD 1, not 0; the mean divides by the number of values, zeros included; diagonals: equal (rectangle), perpendicular (rhombus), both (square); a diagonal of a parallelogram is not an axis of symmetry; the midline is half the **sum** of the bases.
- **Unit 4:** unlike denominators are never added directly; mixed numbers are not multiplied part by part; dividing multiplies by the inverse of the **second** fraction only; «ضعفا العدد مطروحاً منه 3» is 2x − 3, not 3 − 2x; 2x with x = 15 is 30, not 215; a solution is checked in the equation; a translation keeps the direction, a rotation changes it.
- **Unit 5:** decimal points lined up (215 + 16.317; 42 − 11.81); decimal places of a product; × 10, 100, 1000 moves the point right, ÷ moves it left; ÷ 0.1 makes the number bigger; a zero in the quotient (2.613 ÷ 13 = 0.201); units converted before adding; the triangle's area is halved; similar shapes: equal angles, proportional sides; similar versus congruent.
- **Unit 6:** order in a ratio (yellow : green ≠ green : yellow), part to part versus part to whole; 0.7 = 70%, not 7%; area units move by 100, volume units by 1000; the height of a parallelogram is not its slanted side; radius versus diameter in the circle's area; a bigger perimeter does not mean a bigger area; time carries at 60, not 100; hours to days ÷ 24.

## Book errors (treatment agreed with the user)

Written correctly in the game and named in the unit's report; the printed form is never taught.

| Page | Printed | In the game |
|---|---|---|
| 39 | the gram of orange has 2.1 calories (184 ÷ 86; it is about 0.47) | not taught, not asked (an introduction only) |
| 47 ③ | (7 × 6 + 375) ÷ 5, no match in column B | 7 × 6 + 375 ÷ 5 = 117 |
| 124 ④ | `388 ÷ 1.2` among decimal quotients; it does not terminate | asked as a mixed number, 323 1/3 |
| 130 | «أيّ الأشكال الآتية هو الأكبر محيطاً؟» with two equal perimeters (20) | the key is «متساويان» |
| 136 | the rectangle 6 × 3 has area 6 cm² | 18 cm² |
| 151–152 | the two rules for area units are reversed; «0.045 dm²» | to a bigger unit ÷ 100, to a smaller one × 100; 0.045 dam² |
| 152 د | hm | hm² |
| 162 | «المساحتان متساويتان والمحيطان مختلفان» | equal perimeters (6), different areas (2 and 2.25) |

Exercises with more than one right answer (p. 12 ⑩; p. 44 ① 4096 and 1000000; p. 162 sentence 2) are asked with options of which only one is right. Small language errors (pp. 10, 25, 29, 64, 145) are corrected silently. p. 8: 299792485 is only a number to read; it is not called the speed of light (which is 299792458).

## Fixed people and scenes

None. Names in problems are text only.

## Excluded, with reasons

- Drawing, cutting, folding, tracing and measuring by hand: manual; the rule or the steps behind them are kept.
- **Four exercises on flagged pages,** unless the user sends the page when its unit comes: p. 78 ③ (points not given), p. 109 ① (measured on the drawing), p. 113 ③ ج (first digit cut off), p. 132 ⑤ (no lengths printed).
- Introductions (الفلك، البرتقال، الفن…) unless a question of the book uses them.

## Engine features needed

1. ~~`digits` dropped from a course file~~ and ~~`²` `³` separated from the unit~~: done in 3.3.4.
2. **Number input is a whole number 0–9999.** Substitute: `mc` with error-based distractors.
3. **`num` and `fill` not counted as production.** Production comes from `order`, `sort`.
4. **No stacked fractions or fraction input.** Substitute: `3/4` as text, stacked fractions drawn.
5. **No tap-on-grid question.** Substitute: three candidates + `mc` (`03` P16).

## Building notes and tools

- **Built: the whole course,** 45 units (u1-1 to u6-8), 133 lessons, 1387 questions and 279 cards, 1142 inventory items of which 9 excluded. The whole file (2 MB) was added to an empty engine 3.3.4 and kept after a reload.
- **Nine exclusions:** the four flagged exercises; the orange introduction (p. 39); two hand drawings each in u1-5 and u1-6. All other drawing exercises became an `order` of steps or a choice among drawn candidates.
- **Production in a reading or graph lesson:** `sort` by value («كان العدد ستّين»), by rise and fall («من 2013 إلى 2014»), by axis; `order` of days, months or point letters by value (no two equal values among the tiles). This reaches 40% without counting `num`.
- **`err` sentences** must have one possible repair: «أعلى نقطة تدلّ على أصغر قيمة» can be repaired in two places, so the sentence is rewritten.
- **Candidate points:** the letter of the right point changes from question to question.
- **Screen limits:** a guided question with a picture and three options needs a one-line question, a one-line hint and a picture of about 150 px high; `sort` with long tiles: three tiles and a picture of about 140 px.
- **Screen limits found later:** `sort` with bins side by side: three short tiles, numeric or one-word bins; `show` takes 3–5 steps; an `err` sentence marks exactly one word; an `order` never holds two equal values; a tile does not end in a Latin letter followed by «و» (`[AB] , [DC]`).
- **Bare signs are mirrored:** `<` or `>` alone in an option or a bin sits in a right-to-left box and shows reversed, which reverses the key. Always U+202D … U+202C around it (`dsl.py` does it); the same for `a ÷ b` inside an Arabic tile. Look at the screen, not only at the key.
- **Decimal questions:** the card with the expression appears only when the question mentions it («البطاقة»، «قدّر»); a card that shows the rule is never on the question that asks for it.
- **Mixed numbers** have a no-break space between the whole part and the fraction; their distractors come from real errors (parts multiplied separately, the wrong fraction inverted).
- **Tools added for the whole course:** `dsl.py` (unit writer: `mix` mixed-number result with stacked picture, `dec` decimal result, `dsort`, `dorder`), `geo.py` (`para`, `mid`, `meet`, `polar`, `gridfig`, `ladder` factor table, `eq` line of stacked fractions, `col` vertical decimals), `build.py <units>` (generate, check, add to the course, contents), `verify.py` (re-evaluates every equation and Arabic arithmetic sentence, and every numeric order).
- **Tools** (working directory; rebuild from this note if lost): `mg6.py`: `L` (left-to-right wrap), `P` pairs, `G` groups of three; pictures `grid` (points, a path of steps), `linegraph` (ticks, dotted reading guides, candidate points, two-line labels), `table` (right to left, heading on the right), `stack` (table above graph). `gen_<unit>.py` per unit (keys computed and asserted from the data), `tools/add_unit.py`, `tools/hud_contents.py` (`08`).

## Change log

- **1.2** (24 Dec 2026): the whole course built without stopping («اكمل دون توقف»); building notes, screen limits and tools; one more book error (p. 124).
- **1.1** (24 Dec 2026): building notes and tools, from u1-1.

- **1.0** (24 Dec 2026): first version, from the contents page, the Drive map, the book's list of errors, and a reading of unit 1 and the main pages of the other units; digit styles tried on a copy of the engine. Approved as proposed («اعتمد»): Latin digits with engine 3.3.4, one unit per book lesson, no revision units, book errors corrected, four flagged exercises excluded.
