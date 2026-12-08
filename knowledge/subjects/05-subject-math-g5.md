# Subject style: Mathematics, grade 5 (`math-g5`)

> أسلوب مادة الرياضيات للصف الخامس وحدها: رأس المادة، وخريطة الدروس، والجرد، والفخاخ المتوقَّعة، وحدود المحرّك.
> ثُبّتت بنية الدرس وقواعد عرض الإحداثيات من أول درس (شبكة الإحداثيات)، وفيها خلل في المحرّك يمنع الأرقام اللاتينية حتى يُصلَح.

**Version 1.1** · updated 4 Oct 2026

This file is for this subject only. General rules: `01`, `03`, `04`. Nothing is shared with the English subjects except the general rules and the picture templates.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "math-g5", "subject": "math", "grade": 5, "title": "الرياضيات", "digits": "latin", "source": "كتاب الطالب، الرياضيات، الصف الخامس: الوحدات ١–٥ (ص ٣–١٧٠)."}
```

- `"digits": "latin"` (approved 4 Oct 2026): the book prints Latin digits, so the game should show the same digits. **Engine 3.1 drops this field from a course file added through the parent panel** (engine feature 4 below): until fixed, text and options show ١٢٣ while the drawn pictures show 123.
- Lesson source `math-g5-<unit>.hud`; the check writes `deliver/math-g5-<unit>.hudhud.json`, e.g. `math-g5-u1-3.hudhud.json`.

## Lesson map (approved 4 Oct 2026)

The book has five units of 5–10 lessons each (about 40 pages a unit), too large for one conversation. So **one book lesson = one Hudhud unit**, and «تمرينات الوحدة» is a Hudhud unit of its own (revision, P12). One conversation still builds one book lesson.

- Unit id `u<book unit>-<book lesson>`; the unit exercises `u<book unit>-x`. Lesson ids `u1-3l1`, `u1-3l2`…
- `order` = 1000 × book unit + 10 × book lesson (1030 = unit 1, lesson 3); the unit exercises 1000 × unit + 900. Gaps of 10 leave room for insertion.
- `label` = «الوحدة الأولى: الدرس الأول» …; exercises «تمرينات الوحدة الأولى». `title` = the lesson name as printed.
- A book lesson of 2–3 pages gives one Hudhud lesson; 6–8 pages give two or three, never splitting a concept.
- The contents image is cut on the right: lesson numbers of units 1–2 are inferred from the row order.

| Unit id | order | Book lesson | Pages |
|---|---|---|---|
| u1-1 | 1010 | الوحدة الأولى ١: شبكة الإحداثيات | 3–6 (built: 2 lessons) |
| u1-2 | 1020 | ٢: التمثيلات البيانية بالخطوط | 7–9 |
| u1-3 | 1030 | ٣: الأعداد الطبيعية | 10–14 |
| u1-4 | 1040 | ٤: تقريب الأعداد الطبيعية | 15–18 |
| u1-5 | 1050 | ٥: جمع الأعداد الطبيعية وطرحها | 19–22 |
| u1-6 | 1060 | ٦: قياس الزوايا | 23–30 |
| u1-7 | 1070 | ٧: متوازي الأضلاع | 31–35 |
| u1-8 | 1080 | ٨: المعيّن | 36–39 |
| u1-x | 1900 | تمرينات الوحدة الأولى | 40–43 |
| u2-1 | 2010 | الوحدة الثانية ١: مقارنة الأعداد وترتيبها | 44–47 |
| u2-2 | 2020 | ٢: ضرب الأعداد الطبيعية | 48–51 |
| u2-3 | 2030 | ٣: المضاعف المشترك الأصغر | 52–53 |
| u2-4 | 2040 | ٤: الكسور (1) | 54–57 |
| u2-5 | 2050 | ٥: الكسور (2) | 58–61 |
| u2-6 | 2060 | ٦: الأجزاء العشرية (1) | 62–65 |
| u2-7 | 2070 | ٧: الأجزاء العشرية (2) | 66–71 |
| u2-8 | 2080 | ٨: الأجزاء العشرية (3) | 72–76 |
| u2-9 | 2090 | ٩: المستطيل | 77–80 |
| u2-10 | 2100 | ١٠: المربع | 81–84 |
| u2-x | 2900 | تمرينات الوحدة الثانية | 85–86 |
| u3-1 | 3010 | الوحدة الثالثة ١: جمع الكسور وطرحها | 87–91 |
| u3-2 | 3020 | ٢: قراءة الأعداد العشرية وكتابتها | 92–97 |
| u3-3 | 3030 | ٣: ترتيب الأعداد العشرية | 98–103 |
| u3-4 | 3040 | ٤: المثلث | 104–107 |
| u3-5 | 3050 | ٥: الدائرة | 108–112 |
| u3-6 | 3060 | ٦: المجسمات | 113–118 |
| u3-x | 3900 | تمرينات الوحدة الثالثة | 119–121 |
| u4-1 | 4010 | الوحدة الرابعة ١: جمع الأعداد العشرية وطرحها | 122–126 |
| u4-2 | 4020 | ٢: ضرب عدد عشري بعدد طبيعي | 127–130 |
| u4-3 | 4030 | ٣: مساحة المثلث | 131–135 |
| u4-4 | 4040 | ٤: التشابه والتطابق | 136–138 |
| u4-5 | 4050 | ٥: حركة الأشكال المتطابقة | 139–142 |
| u4-x | 4900 | تمرينات الوحدة الرابعة | 143–145 |
| u5-1 | 5010 | الوحدة الخامسة ١: أنماط قسمة عدد عشري | 146–147 |
| u5-2 | 5020 | ٢: القسمة (1) | 148–149 |
| u5-3 | 5030 | ٣: القسمة (2) | 150–152 |
| u5-4 | 5040 | ٤: تحليل العدد | 153–154 |
| u5-5 | 5050 | ٥: الطول | 155–158 |
| u5-6 | 5060 | ٦: الكتلة | 159–161 |
| u5-7 | 5070 | ٧: الحجم | 162–166 |
| u5-8 | 5080 | ٨: الزمن | 167–169 |
| u5-x | 5900 | تمرينات الوحدة الخامسة (numbered 9 in the contents) | 170–? |

42 Hudhud units. **(ask)** Is this the whole year or part one of two? Where do the unit 5 exercises end?

## Source and inventory

- The book comes as page images or PDF pages; **the printed page number** is the page id. The first lesson's images showed no page number, so pages were taken from the contents page in image order: ask the user to send pages in order, or with their numbers.
- What an item is in this subject:
  - a rule or definition line of the explanation box → `L.1…`;
  - an answered example of the book → `0`, or `E1`, `E2` for several worked examples on a page (status *example*, shown in a `show`);
  - each item of an exercise (one calculation, one figure, one comparison) → `<page>.<exercise>.<item>`;
  - a word problem as one item; its sub-questions `a.1`, `b.2`.
- Item id `<page>.<exercise>.<item>` (the converter adds `p`).
- Box names as printed: «انطلاقة نشطة» (opening activity), «تعلّم» (explanation, parts ①②), «تحقّق من فهمك» (after each part), «تدرّب» (numbered exercises).
- Item ids by box: `N` opening activity (`3.N.0` its answered example, `3.N.1`, `3.N.2a`…), `L` explanation lines, `C` check-your-understanding items, the exercise number for تدرّب (`6.1.3`, `6.2.a1`, `6.2.b`); `3.0.1` the introduction text and `3.0.2` the «سنتعلّم» objectives (status *present*, shown in the unit guide).
- Question reference: `@src ص 3، انطلاقة نشطة 2أ`, `@src ص 4، تعلّم`, `@src ص 4، تحقّق من فهمك`, `@src ص 6، تدرّب 2ب`.
- Every answer is computed from the book's own numbers and checked by hand (and by a quick Python calculation) before delivery: a wrong key teaches a wrong fact.

## Usual unit structure (seen in u1-1)

A book lesson: introduction and «سنتعلّم», «انطلاقة نشطة» (questions whose answers the explanation then gives), «تعلّم» in one or two parts each followed by «تحقّق من فهمك», then «تدرّب».
1. Each «تعلّم» part is a concept: `tell` + `show` (P02); the opening activity's questions become the guided questions of the first concept (they precede the explanation in the book).
2. «تحقّق من فهمك» and «تدرّب» items are the independent questions, in the book's order; an exercise of the first concept placed after the second gets `rc:` explicitly.
3. One «تعلّم» part ≈ one Hudhud lesson: u1-1 (4 pages, 33 items) gave two lessons of 10 and 9 independent questions.

Patterns expected to be new, to propose for `03` when their first lesson comes (Opus): **computation drill** (`fill` / `num` with the book's numbers, distractors = the common wrong results), **compare and order numbers** (`order` smallest → largest, `sort` by a criterion), **word problem** (`pas:` with the problem, a guided step, then the answer), **read a figure** (grid, graph, protractor, shape).

## Language and display

- Instructions and explanations in Arabic, diacritics only where ambiguous (grade 5), addressing the child with `[[masc|fem]]`.
- Mathematical terms exactly as in the book (المعيّن، المضاعف المشترك الأصغر، الأجزاء العشرية).
- Digits Latin as in the book (header above). The decimal separator as printed in the book (`.` or `،`): **confirm on the first lesson**, then use it everywhere.
- **Coordinate pairs** (P16): no space after the comma `(7,1)`; never attached to a point letter inside an Arabic sentence; a point letter never ends an Arabic line; never ordered from bare number cards (tiles of pure numbers run right to left).
- **Pictures may carry short Arabic labels** (axis titles, place names), as the book does: anchor `middle`, or `end` for text that grows to the right of x. Axis titles only in cards and the guide; question pictures drop them to fit the screen.
- **Expressions never inside an Arabic sentence.** `3 + 4 = 7`, `1/2`, `2.75` go alone: in a `row:` cell, an option, a `fill:` sentence, or a picture. An Arabic line must still end with an Arabic word, so a number never closes it («النَّاتِجُ 15» → «النَّاتِجُ فِي الْجَدْوَلِ»).
- Units and symbols as in the book (سم، م، كغ، غ، لتر…).
- Small book errors are written correctly and reported.

## Traps specific to this subject (general maths facts; each gets a question when its unit comes, in the book's wording)

- **Rounding:** the digit 5 rounds up; rounding to the nearest ten ≠ nearest hundred.
- **Comparing decimals:** 0.5 > 0.45 (more digits is not bigger); 0.3 = 0.30.
- **Adding and subtracting decimals:** line up the decimal points, not the last digits.
- **Decimal × natural number:** as many decimal places in the result as in the decimal.
- **Dividing by 10, 100:** the point moves left.
- **Fractions:** add or subtract only with a common denominator; never add the denominators (1/2 + 1/3 ≠ 2/5).
- **LCM** of 4 and 6 is 12, not 4 × 6 = 24.
- **Coordinates:** horizontal first, then vertical: (3, 5) ≠ (5, 3).
- **Protractor:** reading the wrong scale (inner vs outer).
- **Shapes:** every square is a rectangle and a rhombus; every rhombus is a parallelogram; not the reverse.
- **Triangle area:** ½ × base × **height** (perpendicular), not the slanted side.
- **Circle:** diameter = 2 × radius.
- **Similar vs congruent:** same shape vs same shape and size.
- **Time:** an hour has 60 minutes, not 100 (1:50 + 20 minutes = 2:10).
- **Units:** 1 m = 100 cm, 1 kg = 1000 g, 1 L = 1000 mL; convert before comparing.

## Fixed people and scenes

None yet. Names that recur in word problems are added to `04-pictures.md` under `math-g5` by proposal, with the fingerprint `check.py` prints.

## Excluded, with reasons (starting set)

Manual activities (cutting, folding, measuring real objects; a drawn ruler replaces measuring where possible), drawing tasks with many right answers («ارسم مثلثًا…»), writing your own problem, group or calculator activities, anything with two possible answers, inaccurate or contradictory book statements.

## Engine features needed

Told to the user on 4 Oct 2026; engine changes happen outside this project. Until then, the substitute in brackets.

1. **Number input is a whole number from 0 to 9999** (`num:`). The book will need decimals, fractions, and possibly larger numbers. (Substitute: `fill:` / `mc:` with options; `order` to build a number from digit cards where it teaches place value.)
2. **Pure-number expressions are shown right-to-left**: a line with no letters (`3 + 4 = 7`) is laid out RTL and may appear as `7 = 3 + 4`. Proposed fix: show such lines left-to-right. (Substitute: check the first lesson's screenshots; if reversed, put the expression in a picture or ask «3 + 4» with the result as options.)
3. **No stacked fractions or fraction input.** (Substitute: `1/2` as text, alone in its cell; fraction bars drawn in a picture.)
4. **Bug: a course file's `digits` is dropped** (found 4 Oct 2026 in u1-1). `HEAD_KEYS` in `engine/src/js/01-core.js` lacks `'digits'`, so `"digits": "latin"` only works for embedded courses. Fix: add `'digits'` to `HEAD_KEYS`. Until then the child sees ١٢٣ in text and options and 123 in the pictures.
5. **No "tap a point on a grid" question.** (Substitute: three candidate points K, R, S in a picture + `mc`, P16.)
6. **`check.py` does not count `num` as production**, though guide section 7 says it counts in maths: either add `number_input` to `PRODUCTION` in `hud.py` or correct the guide. Until then production comes from `sort`, `order`, `seq`.

**Template `grid` (proposed, u1-1):** axes with arrows, dashed unit grid, numbers, O, optional Arabic axis titles; points with a Latin label; optional red arrows (right then up), a ringed number on the axis, coloured segments, a background shape, Arabic place labels; a display width. u1-1 drew it as raw SVG from a small script (`build_u1_1.py`, kept with the lesson); adding it to `pics.py` is a skill change outside lesson conversations.

Picture templates likely needed later (proposed when their lesson comes, Opus): line graph; angle with protractor; polygons with marked sides and angles (parallelogram, rhombus, rectangle, square, triangle with height); circle with radius and diameter; solids; fraction bars and the hundred square for decimals; number line; place-value table; a figure and its translation, reflection or rotation on a grid. The existing `clock:` covers time. Until a template exists: a raw `img:` shown for review.

## Change log

- **1.0** (4 Oct 2026): first version, from the contents page (units 1–5, pp. 3–170); mapping, digits and page marks to confirm.
- **1.1** (4 Oct 2026): from u1-1 (شبكة الإحداثيات): lesson structure and box names, item ids, coordinate display rules, Arabic labels in pictures, engine bug `digits`, no grid-tap question, `num` not counted as production, `grid` template proposal.
