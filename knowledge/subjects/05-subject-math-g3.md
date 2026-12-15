# Subject style: Mathematics, grade 3 (`math-g3`)

> أسلوب مادة الرياضيات للصف الثالث وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط المتوقَّعة، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر كتاب العام كاملاً (١٦٠ صفحة، ٨ فصول) مفرَّغاً بالطريقة «أ» في Drive (`math-g3-book.txt`)، الصور موصوفة، والعمليات وإشارات المقارنة بترتيب القراءة من اليمين. الأقرب سابقةً: `math-g2` (التجميع، والجرد بالصفحة، والعرض بتشكيل كامل، وأدوات الرسم)، و`math-g4` (الكسور، والهندسة، والقياس، والأعداد فوق ٩٩٩٩).

**Version 1.2** · 10 Dec 2026 (1.0 approved 10 Dec 2026: «اكمل كافة الوحدات دون توقف»)

This file is for this subject only. General rules: `01`, `03`, `04`. Unit grouping, item ids and display follow `math-g2` (the same book series, one year younger); fractions, geometry and measurement follow `math-g4`. What differs for an eight-year-old is said here.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "math-g3", "subject": "math", "grade": 3, "title": "الرياضيات", "source": "كتاب التلميذ، الرياضيات، الصف الثالث الأساسي (المركز الوطني لتطوير المناهج التربوية، ٢٠٢٥–٢٠٢٦): الفصول ١–٨ (ص ٣–١٦٠)."}
```

- No `digits` field: the book prints Eastern digits (١٢٣), the engine's default for a non-English course.
- Lesson source `math-g3-<unit>.hud`; the check writes `deliver/math-g3-<unit>.hudhud.json`, e.g. `math-g3-u2-1.hudhud.json`.
- One course for the whole year, in book order (the split between the two school terms is not printed in the book).

## Lesson map **(ask: grouping and order)**

The book: eight chapters («الفصل» = the unit) of 3–14 lessons, each lesson 1–4 pages, with «تعلّم» (or «استكشف / اربط»), «تحقّق», «تحدّث», «تمرّن», «أنشطة وتدريبات», and in chapter 5 the multiplication table «اربط». Chapters 2, 3, 4, 6, 7, 8 end with «مراجعة الفصل»; chapters 1 and 5 have none. Two fun pages: «مرح الرياضيات» p. 59 (the sweets grid) and p. 76 (spot ten differences). As in `math-g2`: **book lessons grouped by topic into Hudhud units of 1–3 book lessons**; each book lesson gives one Hudhud lesson (two when it holds two concepts, never splitting one); each Hudhud unit ends with a unit test (`<uid>lt`); each chapter review is a revision unit ending with a cumulative review (`<uid>lr`). Chapters 1 and 5 have no `-x` unit.

- Unit id `u<chapter>-<group>`; the review `u<chapter>-x`. Lesson ids `u2-1l1`, `u2-1l2`…, `u2-1lt`, `u2-xlr`.
- `order` = 1000 × chapter + 10 × group; the review 1000 × chapter + 900.
- `label` = «الْفَصْلُ الثَّانِي: الدُّرُوسُ ١–٣» (or «الدَّرْسَانِ ٤–٥»، «الدَّرْسُ ٣»); review «الْفَصْلُ الثَّانِي: الْمُرَاجَعَةُ». `title` = the book lessons' names as printed, joined by «، ».

| Unit id | order | Book lessons (as printed) | Pages | Hudhud lessons (estimate) |
|---|---|---|---|---|
| u1-1 | 1010 | الفصل ١ التمثيلات البيانية: ١ التمثيل البياني بالصور · ٢ التمثيل البياني بالأعمدة | ٣–١١ | 2–3 + test |
| u1-2 | 1020 | ٣ علامات العدّ · ٤ التمثيل البياني (إنشاء) | ١٢–١٧ | 2 + test |
| u2-1 | 2010 | الفصل ٢ الأعداد حتى ٩٩٩٩: ١ العدد ١٠٠٠ · ٢ العدّ بالآلاف حتى ١٠٠٠٠ · ٣ كتابة عدد بأربع منازل | ١٨–٢٥ | 3 + test |
| u2-2 | 2020 | ٤ الموازنة بين عددين حتى أربع منازل · ٥ ترتيب الأعداد حتى ٩٩٩٩ | ٢٦–٣١ | 2 + test |
| u2-x | 2900 | مراجعة الفصل (المسافرون إلى مطار دمشق) | ٣٢ | 1 + cumulative review |
| u3-1 | 3010 | الفصل ٣ الجمع والطرح حتى ٩٩٩٩: ١ جمع المئات والألوف وطرحها · ٢ الجمع البسيط · ٣ الجمع مع الحمل | ٣٣–٤٢ | 3 + test |
| u3-2 | 3020 | ٤ الطرح البسيط · ٥ الطرح مع الاستلاف (١) | ٤٣–٤٨ | 2 + test |
| u3-3 | 3030 | ٦ الطرح مع الاستلاف (٢) · ٧ طرح أعداد تتضمّن أصفاراً · ٨ حلّ المسائل | ٤٩–٥٦ | 3 + test |
| u3-x | 3900 | مراجعة الفصل ومرح الرياضيات (شبكة الحلوى) | ٥٧–٥٩ | 2 + cumulative review |
| u4-1 | 4010 | الفصل ٤ الهندسة: ١ مفاهيم في عالم الهندسة · ٢ المستقيمات المتقاطعة والمتوازية | ٦٠–٦٦ | 2 + test |
| u4-2 | 4020 | ٣ سطوح المجسّمات ورؤوسها وأحرفها · ٤ الأشكال الهندسيّة · ٥ خطّ التناظر | ٦٧–٧٣ | 3 + test |
| u4-x | 4900 | مراجعة الفصل (مرح الرياضيات ص ٧٦ مستبعد) | ٧٤–٧٦ | 1 + cumulative review |
| u5-1 | 5010 | الفصل ٥ الضرب: ١ الاستعداد للضرب · ٢ الضرب بالعدد ٢ · ٣ الضرب بالعدد ٣ | ٧٧–٨٤ | 3 + test |
| u5-2 | 5020 | ٤ الضرب بالعدد ٤ · ٥ الضرب بالعدد ٥ · ٦ الضرب بالعدد ٦ | ٨٥–٩٠ | 3 + test |
| u5-3 | 5030 | ٧ الضرب بالعدد ٧ · ٨ الضرب بالعدد ٨ · ٩ الضرب بالعدد ٩ | ٩١–٩٦ | 3 + test |
| u5-4 | 5040 | ١٠ الضرب بالعددين ١ و٠ · ١١ أنماط الضرب بالعددين ٢ و٥ · ١٢ أنماط الضرب بالعدد ٩ | ٩٧–١٠٢ | 3 + test |
| u5-5 | 5050 | ١٣ ضرب عدد من منزلة بعدد من منزلتين · ١٤ حلّ المسائل | ١٠٣–١٠٦ | 2 + test |
| u6-1 | 6010 | الفصل ٦ القسمة: ١ القسمة (تكوين مجموعات متساوية) · ٢ علاقة القسمة بالضرب | ١٠٧–١١٤ | 2–3 + test |
| u6-2 | 6020 | ٣ الأعداد الزوجية والأعداد الفردية | ١١٥–١١٧ | 1–2 + test |
| u6-x | 6900 | مراجعة الفصل | ١١٨ | 1 + cumulative review |
| u7-1 | 7010 | الفصل ٧ الكسور: ١ الكسور · ٢ موازنة الكسور وترتيبها | ١١٩–١٢٥ | 2 + test |
| u7-2 | 7020 | ٣ جمع كسرين لهما المقام نفسه · ٤ طرح كسرين لهما المقام نفسه | ١٢٦–١٣١ | 2 + test |
| u7-x | 7900 | مراجعة الفصل | ١٣٢–١٣٣ | 1 + cumulative review |
| u8-1 | 8010 | الفصل ٨ القياس: ١ الطول · ٢ الكتلة · ٣ السعة | ١٣٤–١٤٣ | 3 + test |
| u8-2 | 8020 | ٤ استكشاف المحيط · ٥ استكشاف المساحة | ١٤٤–١٤٨ | 2 + test |
| u8-3 | 8030 | ٦ قراءة الوقت بربع الساعة · ٧ قراءة الوقت بعشرات الدقائق | ١٤٩–١٥٤ | 2 + test |
| u8-4 | 8040 | ٨ قراءة الوقت بخمسات الدقائق · ٩ النشاط والمدّة | ١٥٥–١٥٨ | 2 + test |
| u8-x | 8900 | مراجعة الفصل | ١٥٩–١٦٠ | 1–2 + cumulative review |

28 Hudhud units. Alternatives: u6-2 joined to u6-1 (three book lessons, 7 pages, too heavy for one delivery) or to u6-x; chapter 5's table lessons one per unit (14 units, each too thin for 9–13 honest questions plus a test).

## Source and inventory

- **The text:** `math-g3-book.txt` in the subject's Drive folder (method «أ», 10 Dec 2026), with its map `math-g3-map.txt`; the same text was sent to the user as `grade-3/math.md` for the student-tutor skill (not added yet). When it is in the skill, the skill's copy is read first (project instructions).
- **Reading the text:** pages separated by 73 `=` with the printed number (PDF page = printed page). Operations and comparison signs **in reading order from the right**: «أ > ب» = a is bigger; «٤ × ٢ = ٨»; column work written on one line with «[عمودياً]»; «[ ]» inside an operation = an empty box or circle; fraction «أ/ب» = numerator a over denominator b; time «س:د». Pictures in `[ ]` with counts, colours and order «من اليمين».
- **What an item is:** a rule line of «تعلّم» / «اربط» (or a speech bubble that states the rule); a worked example (status *example*, shown in a `show`); each calculation, comparison, blank or row of «تحقّق», «تمرّن», «أنشطة وتدريبات», «حساب ذهني», a review or a fun page; a word problem as one item (its two questions as two items); a «تحدّث» question; each row of a multiplication-facts table («اربط») as one item, shown in a card (status *example* when no question asks it).
- **Item id** `<page>.<box><exercise>.<item>` (the converter adds `p`), with the item's own page:
  `0` chapter page · `X` استكشف · `R` اربط · `L` تعلّم (lines and worked examples) · `C` تحقّق · `S` تحدّث · `T` تمرّن · `A` أنشطة وتدريبات · `K` حساب ذهني · `V` مراجعة الفصل · `F` مرح الرياضيات · `M` حلّ المسائل (lessons 3-8 and 5-14).
  Examples: `27.T3.1` (أكبر عدد من ٣، ٩، ٤، ٥), `36.K2.3`, `55.M3.1`, `81.R.7` (٧ × ٢ = ١٤), `118.V4.1`.
- **Question reference** (short, so the options stay on the phone screen): `@src ص ٢٧، تمرّن ٣` · `@src ص ٤٠، تعلّم` · `@src ص ٥٧، مراجعة ١`.
- **Every answer is computed** from the book's own numbers by Python before delivery (`mg3calc.py`, item → key); units heavy in computation are written by a `gen_<unit>.py`, as in `math-g4`.

## Usual unit structure

1. Each rule of «تعلّم» (or «استكشف» + «اربط») is a concept: `tell` with the rule in the book's words (at most two short sentences) and a picture (blocks, column table, array, shape, fraction bar, clock), then a `show` of the book's worked example step by step (its steps as printed: «أجمع الآحاد / ثم أجمع العشرات / …»), then a guided question on a **different** number, then the independent questions in the book's order (تحقّق، تمرّن، أنشطة).
2. **The worked example's numbers are never a question's numbers** (`01` 3-2). The book often has one worked example and its «تحدّث» uses fresh numbers (٤٠٢٣ + ١٣٧٠، ٤٩٥٧ − ٤٤٢٣): those serve as the guided question.
3. «تحدّث» questions with one answer become `mc` («فِي أَيِّ مَنْزِلَةٍ احْتَجْتَ إِلَى الْحَمْلِ؟»، «كَمْ مِئَةً فِي الْأَلْفِ؟»، «مَا الْعَامِلُ الَّذِي…؟»); those asking to explain in words become `order` of the book's own steps, else excluded.
4. Each Hudhud unit ends with its test (P19 adapted as in `math-g2`: reminder cards `k1…`, 9–11 questions, two `err` on the unit's real errors, `sort`, `order`, `num`); each review unit ends with the cumulative review (P20, ~12 items).

**Patterns from `math-g2` / `math-g4` reused:** picture graph and bar graph (read, compare, total); base-ten blocks (now with the thousand cube); place value and expanded form (`fill` of one missing addend, `mc` of the place name); compare (`mc` of `>` / `<` / `=`); order whole numbers as tiles (smallest on the right); column arithmetic as a drawn table with carry and borrow circles + `num`; «اكتب العدد الناقص» in a column → one `num` per box; word problem → `pas:` + guided «أَيُّ عَمَلِيَّةٍ؟» + the answer; open boxes («اكتب عدداً مناسباً») → «أَيُّ عَدَدٍ يَصْلُحُ؟» or `sort` «يَصْلُحُ / لَا يَصْلُحُ»; colouring that stands for a category → `sort`; fractions as text alone and drawn bars/circles; clocks with the engine's `clock:`.

**New patterns expected** (proposed for `03` with the first unit that uses them):
- **Tally marks** (chapter 1): a drawn tally (strokes, a bundle of five crossed); `num` for the count; «كَمْ حُزْمَةً تَحْتَاجُ لِـ ٢٥؟»; the right tally among three drawn ones (`mc`) for «ارسم علامات العدّ».
- **Multiplication as equal groups and arrays** (chapter 5): drawn groups and a rows × columns array; repeated addition ⇄ multiplication (`match`, `mc`); the commutative property shown by one array read two ways; each table lesson: a `tell` with the book's facts table (`row:`), skip counting as `order` of the multiples (forced by «تَصَاعُدِيًّا»), facts as `num`, «العامل الناقص» as `num`, «لوّن العبارتين المتساويتين» → `sort`.
- **Multiplication patterns** (5-11, 5-12): the units digit of multiples of ٢ and ٥ → `sort` «مِنْ مُضَاعَفَاتِ ٢ / ٥ / كِلَيْهِمَا / لَيْسَ مِنْهَا»; the ٩s rule (tens = factor − ١، digits add to ٩) as a `show` and `num` per digit.
- **Division as sharing and the fact family** (chapter 6): a drawn sharing into equal groups; the long-division frame drawn in a picture (dividend inside, quotient above); from one product two divisions (`match`, `sort` «تَرْتَبِطُ / لَا تَرْتَبِطُ»).
- **Geometry vocabulary** (chapter 4): drawn line, ray, segment, angle, curves (open / closed), broken line → `mc` of the name, `sort`, `letters` on the terms; parallel / intersecting / perpendicular pairs; solids with faces, vertices, edges counted in a `tell` table (cube ٦ / ٨ / ١٢، متوازي المستطيلات ٦ / ٨ / ١٢، الهرم الثلاثي ٤ / ٤ / ٦، الهرم الرباعي ٥ / ٥ / ٨، الموشور الثلاثي ٥ / ٦ / ٩) — only what the book prints or its pictures show; symmetry: a shape with a drawn line, «هَلْ هُوَ خَطُّ تَنَاظُرٍ؟» (`tf` / `sort`).
- **Perimeter and area on a grid** (8-4, 8-5): a drawn grid shape; perimeter by counting unit sides, area by counting unit squares (half squares as the book draws them); `num`, and compare (`mc` of signs).
- **Clock to five minutes** (8-6 … 8-8): `clock:` with `mc` of three times (hands swapped; the current vs the coming hour for «إلا ربعاً»، «إلا عشر دقائق»، «إلا ثلثاً»); «ارسم العقرب» becomes «إِلَى أَيِّ عَدَدٍ يُشِيرُ عَقْرَبُ الدَّقَائِقِ؟» or the right clock among three; durations as `num` in minutes.

## Language and display

- Everything in Arabic. Addressing the child with `[[masc|fem]]`. **Full diacritics** on every card, instruction, option, bridge and explanation (grade 3, `01` §6), on the plain Standard Arabic of the book.
- **An eight-year-old reader:** card text one or two short sentences; options of one to four words or a number; short bridges.
- Terms exactly as in the book: الآحاد (= الواحدات)، العشرات، المئات، الألوف، المنزلة، الصيغة التفصيلية، الحمل، الاستلاف، تصاعدياً، تنازلياً، علامات العدّ، المفتاح، المستقيم، نصف المستقيم، القطعة المستقيمة، الزاوية، متوازيان، متقاطعان، متعامدان، السطوح، الرؤوس، الأحرف، خط التناظر، العامل، ناتج الضرب، الخاصة التبديلية، المضاعفات، المقسوم، المقسوم عليه، ناتج القسمة، زوجي، فردي، البسط، المقام، خط الكسر، المحيط، المساحة، الوحدة المربعة، السعة، الكتلة، عقرب الدقائق، عقرب الساعات، المدة. Units as printed: سم، م، غ، كغ، ل، ل.س.
- **Expressions never inside an Arabic sentence** (`math-g4`): `٤٣٦٨ − ١٨٣٤ = ٢٥٣٤`, `٣/٤`, `٢:١٥` stand alone in a `row:` cell, an option, a `fill:` sentence or a picture. An Arabic line ends with an Arabic word, never a digit.
- **Direction:** the `.hud` writes expressions and signs in reading order, as the Drive text does; the engine mirrors them so the sign opens towards the bigger number as in the book (`math-g2` 1.2). A question made only of numbers and signs starts with U+200F (RLM), or a subtraction reads backwards (`math-g2` 1.2).
- **Fractions:** `٣/٤` written alone, no spaces; cards draw the stacked fraction in the picture (numerator above, as the book), and the guide card says once how the text form reads. Never brackets around a fraction's parts (`math-g4` 1.3).
- **Digital time** hour RLM : RLM minutes (`٢‏:‏١٥`), so the hour shows on the right; `clock:` keeps Latin `2:15` (`math-g2` 1.3).
- **Never digit tiles to build one number** (`03` P16); whole-number tiles are fine.
- **Column work** is always a picture (ones on the right: آحاد · عشرات · مئات · ألوف), carry circles and borrow crossings as the book draws them; `direction="ltr"` on every raw svg root (`04`).
- Two-option book items get a third option (`01` §8). Small book errors are written correctly and reported (below).

## Traps specific to this subject (each gets an independent question when its unit comes)

- **Zeros in places:** ٩٠٠٢ (the ٩ is الألوف); ٣٠٠٢ = ٣٠٠٠ + ٠ + ٠ + ٢; ١٠٠٠ = ١٠ مئات; the word form «ألفاً ومئتان وخمسة وثلاثون» = ١٢٣٥.
- **Comparing:** more places is bigger (١٠٣٢ > ١٣٢، ١٠٠٠ > ١٠٠، ٩٩٩ < ١٠٠٠); else from the thousands down (٤٢١٣ > ٤١٥٤ although ٣ < ٤ in the ones); equal numbers take `=`.
- **Ordering:** تصاعدياً vs تنازلياً; a number with three places among four-place ones.
- **Biggest and smallest number from four digits** (٩٥٤٣ / ٣٤٥٩).
- **Carry forgotten** (١٩٣٢ + ٢٣٢١ = ٣٢٥٣ instead of ٤٢٥٣); **borrowing**: subtracting the small digit from the big one, borrowing without lowering the next place, borrowing across zeros (٤٠٠٨ − ١٦٣٤: the hundreds become ١٠ then ٩).
- **Choosing the operation:** «كم يزيد / ينقص / الفرق / أبطأ» → subtraction; «في اليومين / ثمن التذكرتين / مجموع / أصبح» → addition; «كل … في كل …» → multiplication; «وزّع بالتساوي» → division; p. 56 (6) «ينقص بـ ١٣٠٠ عن» → ٧١١٥ − ١٣٠٠.
- **Picture graph key:** each picture stands for ٣، ٥ or ٢ (not ١); a bar or a tally is read to its exact value.
- **Multiplication:** ٤ × ٢ (4 groups of 2) vs repeated addition ٢ + ٢ + ٢ + ٢; the commutative property; × ٠ = ٠ and × ١ = the number; ٤ × ٦ = ٣ × ٨ = ٢٤ in one matching set.
- **Multiples by the ones digit** (٢: ٠ ٢ ٤ ٦ ٨ — ٥: ٠ ٥ — both: ٠); ٩s: digits sum to ٩ (٣٥ is not a multiple).
- **Division:** ÷ is not commutative (١٢ ÷ ٦ ≠ ١٢ ÷ ٢); each division reads back to one product; the dividend is the whole.
- **Even and odd** by the ones digit, also for big numbers (١٠٠٧ odd، ٣٣٧٢ even).
- **Fractions:** the denominator counts all equal parts, the numerator the coloured ones; same denominator → bigger numerator is bigger; add or subtract the numerators only, the denominator stays (٤/٨ + ٣/٨ = ٧/٨، not ٧/١٦).
- **Geometry:** a ray has a start and no end, a segment both, a line neither; every perpendicular pair is intersecting; a square is a rectangle with equal sides; a fold line is not always a line of symmetry; the circle has no sides or angles.
- **Units:** ١ م = ١٠٠ سم، ١ كغ = ١٠٠٠ غ، about ٤ cups = ١ ل; the right unit for the object (a ring in غ، a sheep in كغ).
- **Perimeter vs area** on the same grid shape.
- **Clocks:** the long red hand is the minutes; «الثالثة إلا ربعاً» = ٢:٤٥ (the coming hour); «الخامسة وثلث» = ٥:٢٠، «الثانية إلا ثلثاً» = ١:٤٠; ١٠:٦٠ does not exist; durations across the hour (٨:٣٠ → ٩:١٥ = ٤٥ دقيقة).

## Fixed people and scenes

None registered. Names in problems (سعيد، زيد، أمير، حسام، زيّاد، جُمان، لانا، شهد، صلاح، سامي، علا، هنادي، عمّار، وعد، سحر، يحيى، يوسف، يزن، سامر، مازن، ميساء، رامي، فراس) are text only. The book's children appear only as speakers of a rule bubble: the rule goes into the card, the child is not drawn.

**Pictures:** no template fits. Each unit draws them as raw svg in one shared Python file in the working directory (`mg3pics.py`, rebuilt from `math-g2`'s `mg2pics.py` notes and `math-g4`'s `mg4pics.py`: `picgraph`, `vbar` / `hbar`, `tally`, `blocks(th, h, t, o)`, `column(a, b, op, res, carry, cross)` with four places, `groups` / `array`, `facts_table`, `line_kinds`, `angle_fig`, `lines_pair`, `solid(kind)`, `shape`, `sym(shape, line)`, `frac_bar` / `frac_circle`, `grid_shape(cells, halves)`, `ruler`, `clock_face`, `division_frame`), compact (~1–2 KB each), reviewed on each screenshot. Library pictures with `count:` for simple counting.

## Excluded, with reasons (starting set)

- Drawing, measuring and colouring for its own sake (ارسم زاوية على الشبكة، ارسم مستقيمين، قِس بالمسطرة أو بالميزورة في منزلك، اطوِ الشكل، ارسم قطعة طولها ٦ سم): manual; the property they lead to is kept, and a colouring that stands for a category becomes `sort`.
- Personal or open answers (ما فصلك المفضّل؟، ما هوايتك؟، ما الحيوان الذي تفضّله؟، الأداة التي تفضّلها، مدة الحصة والاستراحة، «اختر لعبتين» p. 33 — asked instead as a few pairs computed from the price list).
- p. 76 «جد الفروق العشرة»: a whole picture, not built from the text.
- A matching exercise with a spare item (p. 21 the flower ١٠٠ and the butterfly ٣٠٠, a book error; p. 23 «سبعة آلاف»; p. 36 the result ٣٠٠٠; p. 92 the result ٢١; p. 150 «٣:١٥»; p. 154 «٢:٥٠»). Many-to-one matchings (p. 93 two products of ٢٤; p. 114 ٢٠ ÷ ٥ and ٢٠ ÷ ٤ both to ٥ × ٤ = ٢٠) become `sort` or one `mc` per item, not `match`: the real pairs as `match`, a spare item asked on its own when it has an answer.
- An item with two valid answers: p. 104 (٢) «١[ ] × ٤ = [ ]٠» (١٠ × ٤ = ٤٠ and ١٥ × ٤ = ٦٠; the lesson is without carrying) → asked with one valid option; p. 63 (٤) «اكتب زاوية» (several) → «أَيُّ زَاوِيَةٍ فِي الشَّكْلِ؟» with one valid option.
- **Pages flagged in the map** (71, 73, 75, 76, 99, 109, 136, 147, 148, 156, 159) **(ask)**: the page is asked for when its unit comes; if it does not come (or the user asks to build without stopping), the item is excluded with its reason, or the book's rule is drawn on a figure of our own and asked (`01` 2-2).
- **Book errors** (from the Drive text's list; corrected and reported): p. 21 no flower completes ٣٠٠; p. 27 تمرّن ١ repeats the coloured number ٥٥٣٠ among its options (still one answer: ٥٥٣٥); p. 123 the two bubbles print «العدد ٣ < العدد ١» and «٣/٤ < ١/٤» (signs reversed; the card uses the correct sign); numbering slips on pp. 118, 132, 133, 160 (ignored). Language slips (p. 24 «ألفاً و مئتان»، p. 26 «منزلتي … متساوي»، p. 6 «٢ تلميذاً»، p. 7 «٢ وجبة») are written correctly in any card that uses them.
- **Doubts in the map**, used as read unless the page is asked: p. 21 the butterfly ٢٠٠; p. 80 five eggs per basket; p. 109 about nine balls per basket (ask or exclude); p. 136 pencil ≈ ١٦ سم, eraser ≈ ٥ سم (ask or exclude); p. 156 wrist-watch hands (ask or exclude); p. 71 the robot's eyes (ask or exclude the circles count).

## Engine features needed (to tell the user)

Engine changes happen outside this project. Until then, the substitute in brackets.

1. **Number input is 0–9999** (`num:`): a few results pass it (٩٩٩٩ + ١ = ١٠٠٠٠، ٨٠٠٦ + ٢١٢٥ = ١٠١٣١، ٨٧٦٥ + ٤٤٤٤ = ١٣٢٠٩، ٢٤٣٦ + ٧٨٤٥ = ١٠٢٨١، counting by thousands to ١٠٠٠٠). (Substitute: `mc` with the forgotten-carry and ±١٠٠٠ distractors; `order` for counting.)
2. **`num` and `fill` are not counted as production** (`hud.py` `PRODUCTION`), though `01` §7 counts `num` in maths. (Until then production comes from `sort`, `order` of numbers and of steps, `seq`, `letters`; expected 25–40%.)
3. **No column-arithmetic layout** and no digit-by-digit answer with a carry box. (Substitute: a drawn column table and a `num` per box.)
4. **No stacked fractions and no fraction input.** (Substitute: `٣/٤` as text alone; stacked fractions drawn in pictures; `mc` for fraction answers.)
5. **No "draw the hands", "tap to colour" or "tap on the grid" question.** (Substitute: `mc` on the hand's number or the right clock among three; `sort` for colouring; `mc` of three drawn candidates.)

## Notes from building (v1.1–1.2)

- **The user's decision (10 Dec 2026):** build every unit without stopping. Flagged pages are not asked for: their items are excluded with a reason, or the book's rule is drawn on a figure of our own (`01` 2-2).
- **Built:** chapters 1–3 (u1-1, u1-2, u2-1, u2-2, u2-x, u3-1, u3-2, u3-3, u3-x): 9 units, all checks passed; production 21–40% per lesson.
- **Tools in the working directory** (rebuild from this note if lost): `mg3.py` (Eastern digits `a()`, `ex()` = RLM + expression, `tm()` digital time; raw svg with one `<g>` holding the text defaults, numbers rounded to one decimal; `picgraph` with the icon in `<defs>`/`<use>`, `vbar` (axis on the right, categories from the right), `hbar` (bars grow left from the labels), `tally_table`, `tally_table2`, `tally_choices` (candidates أ ب ج), `numtable`, `blocks(th, h, t, o)` (ones on the right), `placetable`, `column(x, y, op, res, carry, cross, boxes)` with `sub_cross`, `carries`, `borrows`, `candy_grid`; `qcol()` writes a column question with its bridge; results above 9999 become `mc`), `gen_<unit>.py` per unit, `deliver.sh <unit>` (adds the unit to `course/math-g3.hudhud.json`, validates, builds both contents files), `tools/add_unit.py`, `tools/hud_contents.py`.
- **Table rows:** the engine shows a row's second cell on the right, so a row is written `row: value => label` (the label is read first).
- **Picture-graph key:** «الْمِفْتَاحُ» + icon + «تُمَثِّلُ ٣ نِقَاطٍ» (no «=»: an RTL line moves it).
- **Guided questions with a tall picture** do not fit 390×844 (hint box): shrink the picture (`shrink(svg, 230)`), or ask the guided question without one.
- **Size:** about 80–110 KB per unit; the course file was 734 KB after 9 units.
- **Book items handled:** p. 21 the butterfly ٣٠٠ asked alone (book error); p. 27 تمرّن ٢ «أصغر من ٩٦١٥» has two answers (٩٥١٢، ٩٦١١) → `sort`; p. 28 open boxes → `sort` «يَصْلُحُ / لَا يَصْلُحُ»; p. 36 the spare result ٣٠٠٠ excluded; missing-digit columns ask for one whole number (or a `mc` of whole operations); p. 59 the sweets grid: rows ٦٠٠٠، ٥٠٠٠، ٤٠٠٠، ١٠٠٠٠، ٧٠٠٠ and every column ٨٠٠٠; a key card «شَبَكَةُ الْحَلْوَى» because the small picture's key is unreadable.
- **Personal answers excluded:** p. 11 (8), p. 13 (6), p. 14 (6).
- **Built (1.2):** all 28 units (chapters 1–8): 94 lessons, about 1100 questions, 1184 inventory items (35 excluded with a reason); every unit passed `check.py`; production 20–44% per lesson. Course file about 1.66 MB in Drive.
- **More tools (1.2):** `mul.py` (`MX/MQ/ME` products, `M` / `MISS` num questions, `facts_rows(n)`, `skip`, `CMP` comparison `fill`, `DX/DQ/DE/D` division, `vases`, `plates_pic`, `board50`, `ptab`, `mulcol`), `frac.py` (`FR` text fraction, `sfrac` stacked in pictures, `fbar` from the right with `cross`, `fcircle`, `fgrid`, `fshape` para/hex/tri/rhombi3/fan/star6/star5, `FCMP`, `FMC`, `FA/FAQ`, `eqbars`), `meas.py` (`ruler` with 0 on the left, `weights`, `cups_bottle`, `gridshape(cells, halves, polys, outline)`, `clockface` / `clocks`, `TQ` = `mc` on the engine `clock:`).
- **`rc:` points to a `tell` card only** (not a `show`). A `sort` needs 3–10 items; single-item bins are fine. Importing one generator from another reruns its check: keep shared helpers in the tool files.
- **Fractions:** text `٣/٤` displays numerator first, as in the book; wrong answers are the classic slips (denominators added, numerators swapped); «صَحِيحَةٌ / خَاطِئَةٌ» `sort` of whole statements gives production.
- **Clocks:** digital time `tm()` in `mc` options; the trap distractors are the hands swapped and the next hour (p. 149 ١٠:٤٥ vs ١١:٤٥). p. 157 «الأحمر على ٤ والأزرق قرب ١١» read as ١١:٢٠ (the engine draws it so).
- **Flagged pages, decisions:** p. 109 the balls excluded; p. 136 pencil ١٦ سم and eraser ٥ سم on our own ruler; p. 147 the two clear shapes drawn as described (٦ and ٨), the three complex ones excluded; p. 148 the three shapes drawn from their vertices (house ١٢، butterfly ٩، fish ١٧), the house photo excluded; p. 156 the wrist watches excluded; p. 159 the comb and the toothbrush excluded, the 6 cm segment asked as «where does it end?». p. 160 figure (1) has a closed hole: its perimeter excluded, its area ١٥ kept; figures (2)+(3): perimeter ٣٢، area ١٦.
- **Other exclusions (1.2):** p. 136 (S) and p. 150 (S) opinion/school-specific; pp. 136–137 measuring at home; p. 145 تمرّن (no sizes); spare cards p. 92 (٢١)، p. 128 (٧/١٠)، p. 131 (١١/١٢)، p. 150 (٣:١٥)، p. 154 (٢:٥٠).

## Change log

- **1.2** (10 Dec 2026): all 28 units built; notes from chapters 4–8 (tools, rc rule, fractions, clocks, flagged pages decided, exclusions).
- **1.1** (10 Dec 2026): notes from building chapters 1–3 (tools, row order, picture-graph key, guided fit, sizes, book items).
- **1.0** (10 Dec 2026): first version, from the whole book text (`math-g3-book.txt`, method «أ», pp. 1–160) and its map: grouping into 28 units, item ids by page, display for grade 3 (full diacritics), patterns, traps, exclusions, book errors, engine needs.
