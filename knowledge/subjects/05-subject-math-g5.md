# Subject style: Mathematics, grade 5 (`math-g5`)

> أسلوب مادة الرياضيات للصف الخامس وحدها: رأس المادة، وخريطة الدروس، والجرد، والعرض، والفخاخ، والمستبعَد، وحدود المحرّك، وأدوات البناء.
> المصدر كتاب العام كاملاً (١٧٢ صفحة، ٥ وحدات) مفرَّغاً بالطريقة «أ» في Drive (`math-g5-book.txt`). الأرقام مشرقية في النص والصور معاً (قرار ١٥ ديسمبر)، والوحدة الأولى كلها مبنية من جديد.

**Version 2.0** · 15 Dec 2026 (1.0–1.1 approved 4 Oct 2026; 2.0 from the rebuild of unit 1, the user's decisions of 15 Dec 2026)

This file is for this subject only. General rules: `01`, `03`, `04`. The nearest precedents are `math-g4` (Eastern digits, numbers above 9999, geometry) and `math-g3` (drawn pictures, tools in the working directory).

## Course header (copied as is after `@course` in every unit)

```json
{"id": "math-g5", "subject": "math", "grade": 5, "title": "الرياضيات", "source": "كتاب التلميذ، الرياضيات، الصف الخامس (المركز الوطني لتطوير المناهج التربوية، ٢٠٢٥–٢٠٢٦): الوحدات ١–٥ (ص ٣–١٧٢)."}
```

- **No `digits` field** (changed 15 Dec 2026). The book prints Latin digits, but engine 3.3.3 still drops `digits` from a course added through the parent panel (`HEAD_KEYS` in `01-core.js`), so the text would show ١٢٣ and the pictures 123. Every number is therefore written in Eastern digits in the `.hud` **and** in the pictures, as in `math-g2`…`math-g4`. If the engine is fixed and the user wants Latin digits, every unit must be rebuilt (pictures included); the generators make that one switch in `mg5.py` (`E()`).
- Lesson source `math-g5-<unit>.hud`, written by `gen_<unit>.py`; the check writes `deliver/math-g5-<unit>.hudhud.json`.
- One course for the whole year (the book is the whole year: units 1–5, pp. 3–172).

## Lesson map

**One book lesson = one Hudhud unit**; «تمرينات الوحدة» is a revision unit (`03` P12). Each Hudhud unit has 2–4 lessons (one per concept or «تعلّم» part, 9–13 independent questions each) and ends with a unit test `<uid>lt` (P19); a revision unit ends with a cumulative review `<uid>lr` (P20).

- Unit id `u<book unit>-<book lesson>`; the exercises `u<book unit>-x`. Lesson ids `u1-3l1`…, `u1-3lt`, `u1-xlr`.
- `order` = 1000 × book unit + 10 × book lesson; the exercises 1000 × unit + 900.
- `label` = «الوحدة الأولى: الدرس الأول» …; exercises «تمرينات الوحدة الأولى». `title` = the lesson name as printed.

| Unit id | order | Book lesson | Pages | Built (15 Dec 2026): lessons, cards + questions |
|---|---|---|---|---|
| u1-1 | 1010 | الوحدة الأولى ١: شبكة الإحداثيات | 3–6 | 2 + test, 37 |
| u1-2 | 1020 | ٢: التمثيلات البيانية بالخطوط | 7–9 | 2 + test, 39 |
| u1-3 | 1030 | ٣: الأعداد الطبيعية | 10–14 | 4 + test, 61 |
| u1-4 | 1040 | ٤: تقريب الأعداد الطبيعية | 15–18 | 3 + test, 50 |
| u1-5 | 1050 | ٥: جمع الأعداد الطبيعية وطرحها | 19–22 | 2 + test, 43 |
| u1-6 | 1060 | ٦: قياس الزوايا | 23–30 | 4 + test, 63 |
| u1-7 | 1070 | ٧: متوازي الأضلاع | 31–35 | 3 + test, 50 |
| u1-8 | 1080 | ٨: المعيّن | 36–39 | 2 + test, 37 |
| u1-x | 1900 | تمرينات الوحدة الأولى | 40–43 | 3 + cumulative review, 50 |
| u2-1 | 2010 | الوحدة الثانية ١: مقارنة الأعداد وترتيبها | 44–47 | |
| u2-2 | 2020 | ٢: ضرب الأعداد الطبيعية | 48–51 | |
| u2-3 | 2030 | ٣: المضاعف المشترك الأصغر | 52–53 | |
| u2-4 | 2040 | ٤: الكسور (1) | 54–57 | |
| u2-5 | 2050 | ٥: الكسور (2) | 58–61 | |
| u2-6 | 2060 | ٦: الأجزاء العشرية (1) | 62–65 | |
| u2-7 | 2070 | ٧: الأجزاء العشرية (2) | 66–71 | |
| u2-8 | 2080 | ٨: الأجزاء العشرية (3) | 72–76 | |
| u2-9 | 2090 | ٩: المستطيل | 77–80 | |
| u2-10 | 2100 | ١٠: المربع | 81–84 | |
| u2-x | 2900 | تمرينات الوحدة الثانية | 85–86 | |
| u3-1 | 3010 | الوحدة الثالثة ١: جمع الكسور وطرحها | 87–91 | |
| u3-2 | 3020 | ٢: قراءة الأعداد العشرية وكتابتها | 92–97 | |
| u3-3 | 3030 | ٣: ترتيب الأعداد العشرية | 98–103 | |
| u3-4 | 3040 | ٤: المثلث | 104–107 | |
| u3-5 | 3050 | ٥: الدائرة | 108–112 | |
| u3-6 | 3060 | ٦: المجسمات | 113–118 | |
| u3-x | 3900 | تمرينات الوحدة الثالثة | 119–121 | |
| u4-1 | 4010 | الوحدة الرابعة ١: جمع الأعداد العشرية وطرحها | 122–126 | |
| u4-2 | 4020 | ٢: ضرب عدد عشري بعدد طبيعي | 127–130 | |
| u4-3 | 4030 | ٣: مساحة المثلث | 131–135 | |
| u4-4 | 4040 | ٤: التشابه والتطابق | 136–138 | |
| u4-5 | 4050 | ٥: حركة الأشكال المتطابقة | 139–142 | |
| u4-x | 4900 | تمرينات الوحدة الرابعة | 143–145 | |
| u5-1 | 5010 | الوحدة الخامسة ١: أنماط قسمة عدد عشري | 146–147 | |
| u5-2 | 5020 | ٢: القسمة (1) | 148–149 | |
| u5-3 | 5030 | ٣: القسمة (2) | 150–152 | |
| u5-4 | 5040 | ٤: تحليل العدد | 153–154 | |
| u5-5 | 5050 | ٥: الطول | 155–158 | |
| u5-6 | 5060 | ٦: الكتلة | 159–161 | |
| u5-7 | 5070 | ٧: الحجم | 162–166 | |
| u5-8 | 5080 | ٨: الزمن | 167–169 | |
| u5-x | 5900 | تمرينات الوحدة الخامسة | 170–172 | |

42 Hudhud units. Page ranges are checked against the Drive map for unit 1 only; check each later unit's range against `math-g5-map.txt` before building it. Unit 3's lessons are printed as 5, 6, 7 in the text (the contents page numbers them 4, 5, 6): ids follow the lesson name and this table.

The three units built in October 2026 (u1-1 … u1-3, method «ج», never in the game, no file in Drive) were **rebuilt** from the transcription on 15 Dec 2026 at the user's request; nothing of them is kept.

## Source and inventory

- **The text:** `math-g5-book.txt` in the subject's Drive folder (method «أ», 11 Dec 2026), with its map `math-g5-map.txt`. **The user's decision (15 Dec 2026): build from the Drive text**, not from the older «ب+» copy still in the student-tutor skill, until the new `grade-5/math.md` is added to the skill. The notes file `grade-5/math-notes.md` in the skill checks answer keys only.
- **Reading the text:** pages separated by 73 `=` with the printed number; operations written as printed (Latin, left to right); pictures in `[ ]`; the book's errors listed at the end of the file.
- **Item id** `<page>.<box><exercise>.<item>` (the converter adds `p`): `0` introduction and «سنتعلّم» (status *present*, in the guide) · `N` انطلاقة نشطة · `L` تعلّم lines · `E1, E2` worked examples · `C` تحقّق من فهمك · `S` تعبير شفهي · `M` اصنع نموذجاً · `W` لنعمل معاً · `T` تدرّب · in a revision unit the exercise number alone (`40.1.a`, `41.5.3`). Examples: `12.T2.c`, `18.T8.g`, `28.T2.4`, `35.T1.f`.
- **Question reference** (short): `@src ص ١٢، تدرّب ٢` · `@src ص ٢٥، تعلّم ٣` · `@src ص ٤١، ٥`.
- **Every key is computed** in the generator (Python) and re-read before delivery; missing-digit columns are solved by brute force (each had exactly one solution in unit 1).

## Usual unit structure

1. Each «تعلّم» part is a concept: `tell` (the rule in the book's words, a picture, rows, `ok:`/`no:`) → `show` of the book's worked example (3–5 steps; its sentence is never a question's) → one guided question (`hint:`) → independent questions in the book's order (انطلاقة، تحقّق، تدرّب).
2. «انطلاقة نشطة» items become the guided question or the first independent ones; «تعبير شفهي» becomes an `order` of the book's own steps or a `sort` of true and false statements.
3. Measuring and drawing tasks («قس»، «ارسم»، «اصنع نموذجاً») are not dropped where a rule stands behind them: the **steps** become an `order`, the **result** becomes a question on our own drawn figure (a protractor reading, a type of angle, a length from a property). Only the drawing itself is excluded.
4. Unit test (P19 adapted for maths, as in `math-g3`): reminder cards `k1`, `k2` («تذكرة: …»), 9 questions: two `err` (the book's own error where there is one: ص ٢١ «2216», ص ٣٨ «A، C»), `sort`, `order`, `mc`, `num`. Revision unit: one lesson per strand with a real rules card (`r1`…) and a cumulative review `<uid>lr` of ~12 items.

## Language and display

- Instructions and explanations in Arabic, diacritics only where ambiguous (grade 5), the child addressed with `[[masc|fem]]`. Terms exactly as in the book (الحلقة، الخانة، الصيغة اللفظيّة، الصيغة التفصيليّة، مستقيم الأعداد، المطروح منه، نصف المستقيم، المنقلة، متوازي الأضلاع، القطر، المعيّن…).
- **Numbers of five digits or more** are grouped in rings of three with a no-break space U+00A0 (`G(n)` in `mg5.py`): `٢ ٤١٣ ١٥٥`. Measured in Chromium: the groups stay in order (the first ring on the left) inside Arabic sentences, parentheses and expressions. The `err` type splits on spaces, so a grouped number never goes into an `err` sentence (write it ungrouped there, or rephrase).
- **Expressions** never inside an Arabic sentence: they go in `pas:` (after the options), an option, a row, a picture. A string made only of numbers and signs starts with U+200F (RLM), so it reads from the right (`٢ ٠٠٠ ٠٠٠ + ٤٠٠ ٠٠٠ + …`, largest on the right). Comparison signs written in reading order (`٤ ٣١٥ ٠٠٠ < ٤ ٣٨٢ ٠٠٠`).
- **Coordinate pairs** `P(x, y)` = `(٧,١)`, no space: rendered as one left-to-right run, x on the left as in the book. A point letter is never glued to a pair inside Arabic, and never ends an Arabic line.
- **Angle and segment names inside Arabic text** get U+200E (LRM) before them, or the sign jumps to the wrong side: `ANG('BAC')` = `‎∠BAC`, `RAY('AB')` = `‎[AB)‎`, `seg('A','D')` = `‎[AD]‎`. Alone (options, sort items) they need nothing.
- **Units:** «سم» in text and pictures (the book's «cm» next to an Eastern digit is a Latin word ending the line, and `check.py`'s lint crashes on a string of Latin letters and Eastern digits with no Arabic letter: `٤cm`, `∠C = ٦٠°`). Degrees `٣٥°`.
- **Lint workarounds:** an Arabic line must end with an Arabic word, so bridges that end with a point letter get «في الشكل»; two names joined by «و» end in Latin, so join them with « · » (`AB ∥ DC · AD ∥ BC`) or add an Arabic word after them.
- Sort bins: at most 3 (the validator refuses 4); 3–10 items.
- Pictures: raw svg from `mg5.py`, `direction='ltr'`, Eastern digits, short Arabic labels allowed. Guided questions need small pictures (hint box): 150–215 px wide; a `num` with its keypad as well.

## Traps (each gets an independent question when its unit comes)

Done in unit 1: swapped coordinates and zero on an axis; reading a value between grid lines (asked as «تقريباً» with distractors 5 apart); grouping from the right; a zero in a place (value 0, not written in the expanded form); a ring of zeros not read; «مئتا ألف» vs «مئتان»; the digit 5 rounds up; rounding across 9s (٢ ٩٩٩ ٧٠٠ → ٣ ٠٠٠ ٠٠٠); rounding when the place holds 0 (٧٠٥ ٦٠٠ → ١ ٠٠٠ ٠٠٠); carry forgotten; borrowing across zeros (٨ ٠٠٠ ٠٠٠ − ٤ ١١٧ ٥٠٠); different lengths aligned at the ones; the vertex in the middle of an angle's name; inner vs outer protractor scale; acute/obtuse by comparing with 90; opposite vs adjacent sides and angles; every rhombus is a parallelogram, not the reverse; a rhombus's angles are not all equal.

Still to come: 0.5 > 0.45; 0.3 = 0.30; lining up decimal points; decimal places in a product; dividing by 10, 100; common denominators (1/2 + 1/3 ≠ 2/5); LCM of 4 and 6 is 12; every square is a rectangle and a rhombus; triangle area uses the perpendicular height; diameter = 2 × radius; similar vs congruent; 60 minutes in an hour; unit conversions before comparing.

## Fixed people and scenes

None. Names in problems (مازن، فؤاد، مراد، عبير، كمال، طارق، خالد…) are text only.

## Excluded, with reasons (unit 1)

- Drawing with ruler and protractor (ص ٢٧ تحقّق، ٣٥ تدرّب ٤، ٣٩ تحقّق used as steps, ٤٢ ٩–١٠), cutting a card (ص ٣٣ اصنع نموذجاً): manual; their rule is kept.
- ص ٣٠ تدرّب ١٠ (bicycle angles): the map flags the page; the types are not in the text.
- ص ٣١ الشكل ٤: the mark on the side facing RO is not described.
- ص ٣٥ تدرّب ٣ ج–د: no lengths in the figure.
- Estimated measures (ص ٢٦، ٢٩، ٣٠): the type of angle is asked, never the measure.
- **Book errors corrected and reported:** ص ١١ «ثلاث سبعين»؛ ص ١٧ «أقرب مئة ألف» for a million; ص ٢١ «2216» (2215); ص ٣٥ ④ب incomplete data; ص ٣٨ «نصل A، C» (A وD).

## Engine features needed (told to the user 4 Oct 2026; still open in 3.3.3)

1. **Bug: `digits` dropped from a course file** (`HEAD_KEYS` lacks `'digits'`). Substitute: Eastern digits everywhere (above).
2. **Number input 0–9999 only, whole numbers** (`num:`). Substitute: `mc` with error-based distractors for big numbers; decimals and fractions will need `mc`/`fill`.
3. **`num` and `fill` not counted as production** (`hud.py` `PRODUCTION`). Production comes from `sort`, `order` (steps forced by «ثمّ»، «من هناك»، whole-number tiles), `match` does not count. Unit 1 lessons: 20–44%.
4. **No stacked fractions or fraction input.** Substitute: `٣/٤` as text alone; stacked fractions drawn.
5. **No tap-on-grid question.** Substitute: three candidate points K, R, S + `mc` (P16).
6. **`check.py` lint crashes** (`max()` of an empty list) on a string with Latin letters and Eastern digits but no Arabic letter. Avoid such strings (above).
7. **`seq` requires a speaker on every line**; step sequences use `order`.

## Tools (working directory; rebuild from this note if lost)

- `mg5.py`: `E` Eastern digits, `G` rings with U+00A0, `P` pairs, `RLM`/`LRM`, `ANG`, `RAY`, `DEG`; pictures `grid` (coordinate grid, candidate points, arrows, segments, place labels), `linegraph`, `table` (RTL), `placetable` (rings and places, values row), `numline`, `column` (vertical + / − with carry boxes and empty boxes), `angfig`, `protractor` (two scales, rays, highlighted arc), `shapefig`, `polybody` / `polyfig` / `cells` (polygons with parallel chevrons, equal ticks, right-angle squares, side and angle labels, composite figure sheets), `shrink`.
- `common.py` (course header), `gen_<unit>.py` per unit, `deliver.sh <unit>` (adds the unit to `course/math-g5.hudhud.json`, validates, checks earlier units unchanged, builds both contents files), `tools/add_unit.py`, `tools/hud_contents.py` (`08`), `sheet.py` (screenshot contact sheet).
- Size: 37–63 cards and questions and 45–145 KB per unit; unit 1 = 9 units, 34 lessons, 430 cards and questions, 348 inventory items (8 excluded); the course file was 782 KB.

## Change log

- **2.0** (15 Dec 2026): unit 1 rebuilt and completed (9 units) from the Drive transcription, at the user's request («أعيد بناءها»، «نسخة Drive»، «الوحدة الأولى كلها دون توقف»). Eastern digits everywhere and no `digits` field; rings with U+00A0; LRM for angle and segment names; «سم»; item ids by box; unit structure with tests; measuring and drawing turned into steps and own figures; traps done; exclusions and book errors; engine features updated (lint crash, `seq` speakers); tools.
- **1.1** (4 Oct 2026): from u1-1 (شبكة الإحداثيات): lesson structure and box names, item ids, coordinate display rules, Arabic labels in pictures, engine bug `digits`, no grid-tap question, `num` not counted as production, `grid` template proposal.
- **1.0** (4 Oct 2026): first version, from the contents page (units 1–5, pp. 3–170); mapping, digits and page marks to confirm.
