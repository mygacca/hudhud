# Subject style: Mathematics, grade 1 (`math-g1`)

> أسلوب مادة الرياضيات للصف الأول وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط المتوقَّعة، والعرض لطفل لا يقرأ بعد، والفخاخ، وأخطاء الكتاب، والمستبعَد، وحدود المحرّك.
> المصدر كتابا الفصلين كاملين (الأول ٨٤ صفحة، الفصول ١–٧؛ والثاني ٨٨ صفحة، الفصول ٨–١٣) مفرَّغين بالطريقة «أ» في Drive (`math-g1-s1-book.txt` و`math-g1-s2-book.txt`). الأقرب سابقةً: `math-g2` (السلسلة نفسها، أكبر بسنة).
> اعتمد المستخدم الفصلين كليهما في ٢٩ ديسمبر ٢٠٢٦ كما اقتُرحا: «اعتمد وأكمل دون توقف». ما يخصّ الفصل الثاني مجموع في قسم «Second term».

**Version 2.0** · 29 Dec 2026 (1.0 approved by the user the same day; 1.1 building notes of term 1; 2.0 the second term, approved and built the same day)

This file is for this subject only. General rules: `01`, `03`, `04`. Unit grouping, item ids and display follow `math-g2`; what differs for a six-year-old who cannot read yet is said here.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "math-g1", "subject": "math", "grade": 1, "title": "الرياضيات", "source": "كتاب التلميذ، الرياضيات، الصف الأول الأساسي، الفصلان الأول والثاني (المركز الوطني لتطوير المناهج التربوية، ٢٠٢٥–٢٠٢٦): الفصول ١–١٣."}
```

- No `digits` field: the book prints Eastern digits (١٢٣), the engine's default.
- Lesson source `math-g1-<unit>.hud`; the check writes `deliver/math-g1-<unit>.hudhud.json`.
- One course for the whole year: the second term's book continues the numbering (chapters 8–13), so its units are `u8-1` … `u13-1`, `order` 8010 … 13010. Its page numbers restart at 1: «ص ٦» belongs to the term of its unit.

## Lesson map (approved)

The book: seven chapters of 2–7 lessons, each lesson 1–3 pages, with «أتعلّم» (or «أستكشف / أربط»), «أتحقّق», «أتحدّث», «أتمرّن», «أنشطة وتدريبات», and a parents' box. **No review pages**, so there are no `-x` units; the fun page of a chapter joins the last unit of its chapter. As in `math-g2`: book lessons grouped by topic into Hudhud units of 2–3 book lessons, one Hudhud lesson per book lesson, a unit test (`<uid>lt`) at the end of each unit.

- Unit id `u<chapter>-<group>`; lesson ids `u2-1l1`, `u2-1l2`…, `u2-1lt`.
- `order` = 1000 × chapter + 10 × group.
- `label` = «الْفَصْلُ الثَّانِي: الدُّرُوسُ ١–٣»; `title` = the book lessons' names as printed, joined by «، ».

| Unit id | order | Book lessons (as printed) | Pages | Hudhud lessons (estimate) |
|---|---|---|---|---|
| u1-1 | 1010 | الفصل ١ الأنماط: ١ أنماط من عنصرين · ٢ أنماط من ثلاثة عناصر | ٣–٦ | 2 + test |
| u2-1 | 2010 | الفصل ٢ الأعداد حتى ٩: ١ العددان ١ و٢ · ٢ العددان ٣ و٤ · ٣ العددان ٥ و٦ | ٧–١٢ | 3 + test |
| u2-2 | 2020 | ٤ الأعداد ٧ و٨ و٩ · ٥ الصفر | ١٣–١٧ | 2 + test |
| u2-3 | 2030 | ٦ الأكبر – الأصغر · ٧ المساواة | ١٨–٢٢ | 2 + test |
| u3-1 | 3010 | الفصل ٣ الاستعداد للجمع والطرح: ١ مكوّنات ٤ و٥ · ٢ مكوّنات ٦ · ٣ مكوّنات ٧ | ٢٣–٢٦ | 3 + test |
| u3-2 | 3020 | ٤ مكوّنات ٨ و٩ · ٥ الأجزاء الناقصة · مرح الرياضيات | ٢٧–٣٢ | 2–3 + test |
| u4-1 | 4010 | الفصل ٤ الأعداد حتى ١٢: ١ العدد ١٠ · ٢ مكوّنات ١٠ · ٣ العدّ التصاعدي والتنازلي | ٣٣–٣٩ | 3 + test |
| u4-2 | 4020 | ٤ العددان ١١ و١٢ · ٥ مكوّناتهما · ٦ الأكبر والأصغر · مرح الرياضيات | ٤٠–٤٧ | 3 + test |
| u5-1 | 5010 | الفصل ٥ الجمع والطرح: ١ استكشاف الجمع · ٢ الجمع الأفقي والعمودي | ٤٨–٥٣ | 2 + test |
| u5-2 | 5020 | ٣ استكشاف الطرح · ٤ الطرح الأفقي والعمودي | ٥٤–٥٨ | 2 + test |
| u5-3 | 5030 | ٥ حل المسائل باستعمال الجمع أو الطرح · مرح الرياضيات | ٥٩–٦٢ | 2 + test |
| u6-1 | 6010 | الفصل ٦ مسائل وخطط: ١ الجمع عملية تبديلية · ٢ جمع العدد إلى نفسه | ٦٣–٦٦ | 2 + test |
| u6-2 | 6020 | ٣ مستقيم الأعداد في الجمع · ٤ مستقيم الأعداد في الطرح | ٦٧–٧٠ | 2 + test |
| u6-3 | 6030 | ٥ حل مسائل · ٦ الأعداد الترتيبية · ضع الإشارة المناسبة | ٧١–٧٥ | 3 + test |
| u7-1 | 7010 | الفصل ٧ الهندسة: ١ المجسمات · ٢ الأشكال الهندسية · ٣ التطابق | ٧٦–٨٤ | 3 + test |

15 Hudhud units, 37 lessons and 15 tests (as built). The second term's map is in its own section below.

## Source and inventory

- **The text:** `math-g1-s1-book.txt` in the subject's Drive folder (method «أ», 27 Dec 2026), with its map. It was sent as `grade-1/math-s1.md` for the student-tutor skill; when it is there, the skill's copy is read first.
- **Reading the text:** pages separated by 73 `=`; pictures listed **from right to left**; operations in reading order from the right («أ − ب» = a minus b); «عمودي: أ + ب» = a column sum, a on top; the number line starts at ٠ on the **left** and grows to the right.
- **What an item is:** a rule line or a worked example of «أتعلّم»; each count, blank, pair, pattern, operation or word problem of the other boxes; a tracing row as one item; each parents' box as one item.
- **Item id** `<page>.<box><exercise>.<item>`: `X` أستكشف · `R` أربط · `L` أتعلّم · `C` أتحقّق · `S` أتحدّث · `T` أتمرّن · `A` أنشطة وتدريبات · `K` حساب ذهني / مهارات تفكير / إدراك بصري / نشاط · `F` مرح الرياضيات · `H` التواصل مع الأهل. Examples: `4.A1.2`, `23.C5.3`, `75.F.4`.
- **Question reference:** `@src ص ٢٣، أتحقّق` · `@src ص ٦١، نشاط ٤`.
- **Every key is computed** by Python from the book's own numbers before delivery.

## The child cannot read yet (approved)

This is the first grade-1 subject, and the first term. The game must work by ear and eye:

- **The question is heard.** For grades 1 and 2 the engine reads the instruction, the question and the text options aloud when the screen opens (parent panel: «قراءة الأسئلة بصوت», on by default), if the device has an Arabic voice. So a question is one short sentence of 3–7 words that makes sense when heard; when it holds signs or symbols, `speak:` says it in words («أَرْبَعَةٌ نَاقِصُ وَاحِدٍ»).
- **The answer is seen, not read:** a number, a picture, a coloured shape, or one word beside its picture («🍎 تُفَّاحَةٌ»). No option is a sentence, except the short number sentences («٢ وَ ٣ = ٥»).
- **Small coloured symbols (emoji) as tiles and options** (🔵 🔴 🌳 🌹 🐰 🥕 ⭐): they let the child build a pattern or sort things without reading. Tried on the engine (29 Dec 2026): they work in `order`, `mc`, `sort` and table rows, and run from right to left like the book. They are drawn by the phone itself: some colours (🟡 🟢 🟠 🟣 🟤) are missing on phones older than Android 10, so a tile in one of these colours always carries the colour's name too («🟡 أَصْفَرُ»). Only symbols from Unicode 9 (2016) or earlier are used otherwise.
- **A card's text is not read automatically.** So each card has at most one short sentence, a picture that says the same thing, and one `eg:` or `row:` line the child touches to hear the rule.
- **Instructions repeat:** the same few verbs in the whole course ([[عُدَّ|عُدِّي]]، [[اخْتَرِ|اخْتَارِي]]، [[رَتِّبْ|رَتِّبِي]]، [[أَكْمِلْ|أَكْمِلِي]]، [[ضَعْ|ضَعِي]]).
- **Full diacritics** everywhere, on the plain Standard Arabic of the book.
- **Lesson length:** 9–13 independent questions as in `01`, near the lower end (9–10), since each is quick.

## Usual unit structure

`tell` (one sentence + picture) → `show` of the book's worked example (3 steps; its numbers are never a question's) → one guided question → independent questions in the book's order → the unit's test (two reminder cards, 9 questions).

**Patterns reused from `math-g2`:** counting (`num`), part–whole, column sums drawn with a `num`, number order as tiles, comparing with drawn groups, word problem in `pas:` with «نَجْمَعُ أَمْ نَطْرَحُ؟» first.

**New patterns expected** (proposed for `03` with the first unit that uses them):

- **Repeating pattern** (chapter 1, p. 78): the pattern drawn with empty boxes at its end → `order` of coloured tiles to finish it (production); `mc` «مَاذَا يَنْقُصُ؟»; «أَيُّ جُزْءٍ يَتَكَرَّرُ؟». Colouring exercises become this `order`.
- **Count and match** (chapter 2): drawn objects → `num`; group ⇔ number and number ⇔ its name («خَمْسَةٌ») → `match`; «ارسم بقدر العدد» → choose among three drawn groups; «تابع العدّ» → `num` or `order`.
- **Number bonds** (chapters 3 and 4): a two-coloured strip → «٢ وَ ___ = ٥» as `num`; `match` of two parts that make the number; `sort` «تُكَوِّنُ ٩ / لَا تُكَوِّنُ ٩». Open exercises with many answers (pp. 24, 35, 44, 64) always become this `sort`.
- **Hidden part** (p. 30–31): shown discs and a covering card with «؟» → `num`.
- **Ten frame** (chapter 4): a drawn 2 × 5 frame, full = ١٠.
- **Crossing out** (chapter 5): objects with a red line over the taken ones → write or choose the subtraction.
- **Number line jumps** (chapter 6): drawn from ٠ on the left as in the book, with arcs → the operation, the missing number, or where the jump ends.
- **Ordinal row** (p. 73–74): a row that starts from the right; «أَيْنَ يَبْدَأُ الصَّفُّ؟» is shown by a flag; `mc` of a colour or a position, `order` of الأوّل … الخامس.
- **Solids and shapes** (chapter 7): each object drawn beside its solid; `match` name ⇔ object, `sort` by solid, «ما وجه المكعّب؟», congruent pairs among three drawn candidates marked أ ب جـ.

**Production** (target 40%, never under 20%): `order` of coloured tiles, of numbers up and down, `sort` by number, by operation, by shape. `num` is not counted by the tool, so 25–40% is expected in the calculation units.

## Language and display

- Terms exactly as in the book: النمط، العنصر، العدد، الصفر، أكبر من، أصغر من، يساوي، مكوّنات العدد، لوحة العشرة، العدّ التصاعدي، العدّ التنازلي، عبارة الجمع، عبارة الطرح، زائد، ناقص، الجمع الأفقي والعمودي، العبارة التبديلية، مستقيم الأعداد، المجسّم، السطح، متطابقان.
- The book compares with the words «أكبر» and «أصغر» and uses only the sign `=`. **The signs `<` and `>` are not taught** in this course.
- Expressions stand alone, never inside an Arabic sentence. A question made only of numbers and signs starts with U+200F (RLM), or a subtraction reads backwards (`math-g2` 1.2).
- An Arabic line ends with an Arabic word. A word option in a `mc` has its picture or symbol beside it.
- Never digit tiles to build one number (١٠، ١١، ١٢ are whole tiles).
- Pictures: raw svg from one Python file (`mg1pics.py`), `direction='ltr'`, objects big enough to count with a finger (at least 28 px, five in a row).

## Traps (each gets an independent question when its unit comes)

- A pattern that repeats two of the same colour (أزرق، أحمر، أحمر) finished as if it alternated; the missing item in the middle, not at the end.
- Counting every object instead of the named colour or kind; ٦ and ٩ and ٧ and ٨ confused in writing; ٢ and ٦ in the Eastern digits.
- Zero is a number: the empty plate is ٠; ٤ − ٠ = ٤؛ ٤ − ٤ = ٠; ٠ وَ ٦ = ٦.
- «أكبر» means more things, not bigger things.
- Counting down goes on to the smaller number; ١٠ comes after ٩, not ٠.
- ١٢ is «١٠ وَ ٢», not ٢١; ١١ is not «١ وَ ١».
- Adding when the story takes away («طار»، «غادرت»، «أعطى»، «باع»، «انتهى»), and the other way («انضمّ»، «أهدتها»، «أضاف»).
- «بكم يزيد» and «بكم ينقص» are subtraction, though «يزيد» sounds like adding.
- On the number line: counting the starting number as a jump (٤ + ٢ = ٥).
- The first from the right, not from the left; الثالث is a place, ٣ is a count.
- A solid is not a shape (كرة / دائرة، مكعّب / مربّع); the same shape in another size is not congruent; a turned shape of the same size is (p. 82).

## Book errors (treatment approved)

Written correctly in the game and named in the unit's report; the printed form is never taught.

| Page | Printed | In the game |
|---|---|---|
| ٦٩ | ten pupils in the bus and five get off, but the solution, the number line and the picture show ٩ − ٥ = ٤ | the problem says ٩ pupils, so it fits its own solution |
| ٢٦ | the bee ٠ has no flower that completes ٧ | the pairs ٤ و ٣ and ٧ و ٠ asked; ١ و ٦ too; the bee ٠ left out |
| ٦١ | the card ٥ + ١ has no partner; the exercise number «٢» repeated on p. ٥٥ | the three real pairs matched, ٥ + ١ asked alone |
| ٢٨ | in the matching to ٩, the group of three flowers has no partner of six in the transcribed text (٥، ٤، ٣ below) | a group of six added; the two real pairs kept |
| ٧٧ | «عدّ الأشكال»: the shuttlecock may or may not be a cone | counted without the shuttlecock (two cones) |

Small language errors (pp. 8, 14, 17, 39, 40, 61, 67, 71, 73, 74, 76, 82) are corrected silently («اثنا عشر»، «أخاه»، «ذات الأجنحة»…).

## Fixed people and scenes

None. The book's children only speak a rule: the rule goes into the card and the child is not drawn. **The yellow bear of pp. 51 and 56 is a known cartoon character and is never drawn.** Names in problems (يوسف، رند، يحيى، لين، نايا، رؤى، زينة، كرم، زين، أُبيّ) are heard as text.

## Excluded, with reasons

- Tracing and writing the digits (pp. 7–16, 33–34, 40–41): done on paper; the child still types the number, and sees it beside its name.
- Joining dots and drawing steps (pp. 22, 47, 84), and drawing or colouring with no single answer (pp. 4, 6, 50): manual. A colouring that stands for a rule is kept as `order` or `sort` (pp. 32, 47: colour by total).
- Telling a story from a scene (pp. 49, 58, 60, 72): open; where the picture gives one clear sum (one hen and six chicks), the sum is asked.
- Questions about the child's own school or taste (pp. 48, 52, 57, 60, 73).
- The parents' boxes: one excluded item each.

## Engine features needed (to tell the user)

Engine changes happen outside this project. Until then, the substitute in brackets.

1. **Card text is not read aloud** when a card opens, though questions are. For a child who cannot read, this is the most useful addition. (Substitute: a line the child touches to hear.)
2. **A sort or order tile is silent** when touched in an Arabic course. (Substitute: numbers and symbols on tiles, not words.)
3. **Pictures as options** come only from the engine's twenty library pictures. (Substitute: symbols, or one drawn picture with candidates أ ب جـ.)
4. **`num` is not counted as production** by the check. (No effect on the child.)

## Building notes and tools (v1.1)

- **Built (29 Dec 2026): the whole first term,** 15 units (u1-1 to u7-1), 52 lessons, 560 questions and 68 cards, 630 inventory items of which 53 excluded with a reason. Every unit passed `check.py`; the whole file (0.9 MB) was added to an empty engine 3.3.3 and played. 556 sums and differences re-evaluated by a second script.
- **Production** 23–64% per lesson. It comes from `order` (coloured tiles, numbers up and down, missing numbers of a row, «ابنِ العبارة» with tiles ٤ · + · ٥ · = · ٩) and `sort` (by number, by total, by result, by sign, صحيح / خطأ).
- **A story is written in the question itself, never in `pas:`**: the engine reads the question aloud and does not read a passage.
- **`speak:`** is written for every `sort` (the bins' names), every operation in signs («أَرْبَعَةٌ نَاقِصُ وَاحِدٍ، يُسَاوِي كَمْ؟», the second number in the genitive, the result in the accusative) and every `mc` whose options carry a symbol (else the symbols' names are read).
- **An `order` of steps in words** has a `speak:` that says the steps in a mixed order, never in the right one.
- **Dots as text** «●●●●● ●●●» (five, then the rest) are the tile for a number above ٦: ten emoji do not fit a bin.
- **«ابنِ العبارة»** always shows and says the sentence, because ٤ + ٥ and ٥ + ٤ are both true.
- **`find_error`** works with symbols and numbers (one tile wrong in a pattern or a counting row).
- **Drawn in place of the book's object** (no symbol for it): butterflies and shirts drawn; toothbrushes → bags, kites → balloons, seahorses → turtles, lamps → bulbs, sleeping bears → coloured discs, candle and gas bottle → battery, tissue box → book or a drawn box. The symbol 🎾 shows a racket on some phones: use ⚾.
- **Card of the ordinals** has ten rows and scrolls on the phone; the button stays in view.
- **Tools** (working directory; rebuild from this note if lost): `mg1pics.py` (`icon` codes: `d:` disc, `c:` cube, `s:` star, `t:` triangle, `l:` shirt, `o:` balloon, `b:` butterfly, `f:` flower, `a:` car, `m:` child moving the arms, `_` empty box, `?` asked box, a final `!` crosses the object out, anything else is a symbol; `items`, `row`, `rows3`, `panels`, `frames`, `frpanels`, `bond`, `column`, `cols`, `numline`, `track`, `hidden`, `plus`, `pairup`, `plates`, `stairs`, `solid`, `shape`, `figs`, `shelf`, `stack`), `mg1.py` (unit writer: `count`, `calc`, `part`, `parts`, `makes`, `join`, `totals`, `which`, `res`, `exm`, `exo`, `build`, `tfx`, `expr`, `story`, `signs`, `nums`, `fillup`, `wrong`…, keys computed), `gen_<unit>.py`, `build.sh <unit>`.

## Second term (chapters 8–13)

Everything above applies unchanged; this section holds only what the second term adds.

### Lesson map, second term (approved)

Six chapters of 2–9 lessons. No review pages, so no `-x` units; a fun page joins the last unit of its chapter (chapter 11 has none). Grouping as in the first term: 2–3 book lessons per unit, one Hudhud lesson per book lesson (two when it holds two concepts), then the unit test (`<uid>lt`).

| Unit id | order | Book lessons (as printed) | Pages | Hudhud lessons (estimate) |
|---|---|---|---|---|
| u8-1 | 8010 | الفصل ٨ الأجزاء المتساوية: ١ استكشاف الأجزاء المتساوية · ٢ النصف · ٣ الربع · مرح الرياضيات | ٤–١٠ | 3 + test |
| u9-1 | 9010 | الفصل ٩ الأعداد حتى ١٩: ١ الأعداد من ١٠ إلى ١٩ · ٢ مكوّنات الأعداد من ١٣ إلى ١٨ | ١١–١٦ | 2 + test |
| u9-2 | 9020 | ٣ مقارنة الأعداد حتى ١٩ · ٤ الجمع بالإتمام إلى عشرة | ١٧–٢١ | 2 + test |
| u9-3 | 9030 | ٥ العلاقة بين الجمع والطرح · ٦ حل مسائل · امرح معنا | ٢٢–٢٧ | 2 + test |
| u10-1 | 10010 | الفصل ١٠ الأعداد حتى ١٠٠: ١ العدّ بالعشرات · ٢ الأعداد حتى ٩٩ · ٣ آحاد وعشرات حتى ٩٩ | ٢٨–٣٤ | 3 + test |
| u10-2 | 10020 | ٤ مقارنة الأعداد حتى ٩٩ · ٥ ترتيب الأعداد حتى ٩٩ | ٣٥–٣٩ | 3 + test |
| u10-3 | 10030 | ٦ العدّ التجاوزي بالاثنينات · ٧ العدّ التجاوزي بالخمسات · مرح الرياضيات | ٤٠–٤٦ | 2 + test |
| u11-1 | 11010 | الفصل ١١ النقود: ١ النقود · ٢ القطع النقدية ومكوّناتها | ٤٧–٥٠ | 2 + test |
| u11-2 | 11020 | ٣ الأوراق النقدية ومكوّناتها · ٤ حل المسائل باستعمال معطيات الصور | ٥١–٥٥ | 2 + test |
| u12-1 | 12010 | الفصل ١٢ جمع الأعداد وطرحها حتى ٩٩: ١ جمع ثلاثة أعداد بالترتيب · ٢ جمع ثلاثة أعداد بتكوين عشرة أولاً | ٥٦–٦٠ | 2 + test |
| u12-2 | 12020 | ٣ جمع العشرات وطرحها · ٤ جمع العشرات وطرحها مع عدد من منزلتين | ٦١–٦٧ | 3 + test |
| u12-3 | 12030 | ٥ جمع عدد من منزلتين مع عدد من منزلة واحدة · ٦ جمع عددين من منزلتين | ٦٨–٧٣ | 2 + test |
| u12-4 | 12040 | ٧ طرح عدد من منزلة واحدة من عدد من منزلتين · ٨ طرح عددين من منزلتين | ٧٤–٧٩ | 2 + test |
| u12-5 | 12050 | ٩ حل مسائل · مرح الرياضيات (السلحفاة) | ٨٠–٨٢ | 2 + test |
| u13-1 | 13010 | الفصل ١٣ القياس: ١ الساعة · ٢ قياس الطول بوحدات غير نظامية | ٨٣–٨٨ | 2 + test |

15 Hudhud units, 34 lessons and 15 tests (as built). Lesson ids `u10-1l1`, …, `u10-1lt`.

### Reading the second book's text

- Place tables «٤ | ٥» = ones ٤ then tens ٥ (٥٤); pictures from right to left; column sums «عمودي: أ + ب». Number lines grow from left to right, number strips from right to left.
- «واحدات» on cubes and «آحاد» on digits are the same thing: the card says so once (`math-g2`).

### Patterns

- **Parts of a shape** (chapter 8): three divided shapes in one picture, marked أ ب جـ → `mc` «أَيُّ شَكْلٍ لُوِّنَ نِصْفُهُ؟»; one shape → `num` «كَمْ جُزْءًا؟»; the book's rows of shapes become several such pictures. «لوّن النصف» becomes the choice of the shape already coloured right. `order` and `sort` tiles carry words or numbers only, since a tile cannot hold a drawn shape.
- **Stacked fraction** only inside a picture (١ above the line, ٢ or ٤ under it), with the wrong form of p. 9 (٤ above ١) as a candidate. Options say «نِصْفٌ» and «رُبْعٌ».
- **Two ten frames** (chapter 9): filled from the right → `num`; making ten: the moved discs keep their colour in the full frame, then `num` per blank («٩ + ١ + ___»).
- **Fact family** (9-5): one drawing of two colours with a part crossed out → `num` for each sentence; `sort` «عِبَارَةُ جَمْعٍ / عِبَارَةُ طَرْحٍ»; `match` of a sum with its subtraction.
- **Tens rods and cubes** (chapters 10 and 12): ones on the right, tens on the left as in the book → `num`; `match` number ⇔ its name; the number as whole tiles only, never digit by digit.
- **Skip counting** → `order` of whole numbers (production), `num` for a gap, `err`-like `mc` for «ما الخطأ؟» (p. 42: ٨٦ should be ٨٧).
- **Money** (chapter 11): our own drawing, a plain disc with ٥, ١٠ or ٢٥ and a plain note with ٥٠ or ١٠٠; never a copy of a real coin or note → `num` for the total, `sort` by total, `sort` «يَكْفِي / لَا يَكْفِي» for the shopping rows.
- **Column sums to ٩٩**: a drawn two-column table (آحاد · عشرات) + `num`; «أكمل الآحاد» and «أكمل العشرات» ask one digit.
- **Clock, whole hours** (13-1): engine `clock:` with `mc` of three digital times (one with the hands swapped: ١٢:٠٠); «ارسم عقرب الساعات» → «إِلَى أَيِّ عَدَدٍ يُشِيرُ الْعَقْرَبُ الْقَصِيرُ؟»; digital time with the hour on the right, as in `math-g2`.
- **Measuring with an object** (13-2): the object and the units drawn end to end by us, a whole number of units → `num`; longer and shorter → `mc` of two pictures plus «مُتَسَاوِيَانِ».

Production expected 25–40%, as in the first term.

### Traps

- Four parts are not four **equal** parts; one of three equal parts is not a half; one coloured part of four is a quarter, not a half; a bigger coloured piece of two unequal parts is not a half.
- ١٣ is «١٠ وَ ٣», not ٣١; the names say ones first («أَرْبَعَةٌ وَثَلَاثُونَ» = ٣٤, not ٤٣); ٩٠ has no ones.
- Making ten forgets the rest (p. 21: ٨ + ٤ = ٨ + ٢ + ١).
- Comparing starts from the tens: ٦٠ > ٤٢, ٧٣ > ٦٣; the words «أكبر / أصغر» only, no signs.
- السابق is before, التالي is after; ٧٠ comes after ٦٩, ٥٠ after ٤٩.
- Counting by twos from an odd number stays odd; by fives from ٦١: ٦٦، ٧١.
- More coins is not more money (three coins of ٥ are less than one of ٢٥).
- Adding tens changes only the tens; ٤٢ + ٧ is ٤٩, not ١١٢; ٦٩ − ٥٩ = ١٠.
- «كم يزيد»، «ما الفرق»، «كم ينقصها»، «كم تحتاج» are subtraction.
- The long hand on ١٢ says «تَمَامًا»; the short hand says the hour.

There is no carrying or borrowing between places in chapter 12 (checked on every operation), except two mental items: ١٢ − ٥ (p. 76) and ١٨ − ٩ (p. 82), answered from what lesson 9-5 taught.

### Money (approved)

The book's coins (٥، ١٠، ٢٥) and notes (٥٠، ١٠٠) are of the old issue; the old banknotes stopped being legal tender on 31 July 2026. The game keeps every value, price and sum of the book, draws plain discs and notes that copy neither issue, says «قِطْعَةٌ» and «وَرَقَةٌ» as the book does, and never tells the child that today's money looks like this.

### Book errors (treatment approved)

Written correctly in the game and named in the unit's report.

| Page | Printed | In the game |
|---|---|---|
| ٤ | the fifth triangle has four parts that are not all equal, yet its equal parts are to be counted | asked as «الأجزاء غير متساوية» |
| ١٥ | «صل للحصول على ١٨»: only ٩ وَ ٩ makes ١٨ | that one pair asked |
| ٢٦ | a guitar with ٥ strings (a real one has ٦) | «جِيتَارُ لُعْبَةٍ لَهُ ٥ أَوْتَارٍ», so ٥ − ٤ = ١ stands |
| ٧٢ | ٤١ + ٢_ with the ones digit missing | ٤١ + ٢٠ = ٦١ |
| ٧٨ | ٣٧ − ٠٢ | ٣٧ − ٢ = ٣٥ |
| ٨٢ | ٨٨ − ٤٢ = ٤٦ is not in the turtle's colour table | asked alone, outside the colour sort |
| ٨٤ | the time ٨:٠٠ has no clock to match | asked alone with a clock of ours |
| ٨٥ | bedtime is ٨ in one exercise, ٨ or ١٠ in another | ٨ kept in the first, the second left out |

Language slips (pp. 11, 12, 15, 25, 30, 33, 44, 58, 69, 70, 75, 80) are corrected silently.

### Flagged pages: no page image was needed

- p. 58, the bananas: a basket drawn by us with ٣ bananas, one orange and ٤ apples (٣ + ١ + ٤ = ٨).
- pp. 86–87, measuring with a sharpener: our own drawings, with whole units.
- p. 88, the maze: excluded.

### Excluded

- Drawing, colouring and joining dots for their own sake (pp. 34, 36, 46, 88), and measuring a real desk with the hand (p. 86): manual. A colouring that stands for a rule becomes `mc` or `sort` (pp. 7, 9, 10, 82).
- Open answers: «مثّل عدداً أصغر / أكبر» (p. 18) becomes `sort` «أَصْغَرُ مِنْ ١٩ …»; the tables of all the parts of ١٥ and ١٦ (p. 16) become `num` for chosen rows; «ماذا تستطيع أن تشتري؟» (p. 30) becomes `sort` «يَكْفِي / لَا يَكْفِي» for ٦٠ ليرة.
- «أيّ أداة تفضّل؟» (p. 86): a matter of taste.
- The parents' boxes: one excluded item each.
- p. 85: the start of the school day and bedtime (they differ from one school or home to another).

### Building notes and tools (v2.0)

- **Built (29 Dec 2026): the whole second term,** 15 units (u8-1 to u13-1), 49 lessons, 543 questions and 61 cards, 712 inventory items of which 36 excluded with a reason. Every unit passed `check.py`; 608 sums, comparisons and orders re-evaluated by a second script. The whole course: 30 units, 101 lessons, 1103 questions, 1.9 MB.
- **Production** 21–56% per lesson: `sort` (by result, صحيح / خطأ, letters of a picture), `order` (missing numbers, letters of a picture, expressions by result, «ابنِ العبارة»).
- **Letters of a picture** (أ ب جـ د هـ) are the tiles whenever the thing to sort or order is drawn: shapes, coins, clocks, candles, blocks. Up to five shapes fit one picture.
- **Comparing two numbers** has the third option «مُتَسَاوِيَانِ».
- **One digit of a result:** the drawn column shows the other digit and asks this one («كَمْ عَشَرَةً فِي النَّاتِجِ؟»).
- **A table row's label** stays under about 30 letters, or the expression beside it breaks into two lines.
- **Isosceles right triangle** for the half cut from the right angle, so that the two parts are truly identical (p. 9).
- **Drawn in place of the book's object:** a whistle is drawn; the sandwich and the cake are named in the question only; the doll is 🐻 and the shuttlecock is ⚽ «كُرَةٌ».
- **Tools** (working directory; rebuild from this note if lost): `pics.py` (`figs` / `one` with `fig(kind, cuts, fill)`: any shape cut by lines and coloured by half-planes; `fracs`, `frames`, `frame1`, `framerow`, `blocks`, `blockrow`, `rods`, `column`, `col3`, `strip`, `numline`, `chart`, `path`, `beads`, `dots`, `emo`, `pairs`, `multi`, `money`, `mrow`, `shop`, `clock`, `clocks`, `digital`, `measure`, `lengths`, `candles`), `mg1.py` (class `Unit`: `X` registers the book's calculations and questions cover them by themselves; `calc`, `col`, `dig`, `part`, `story`, `which`, `res`, `tfx`, `exo`, `build`, `join`, `totals`, `cmp`, `among`, `gap`, `fillup`, `err`, `pick`, `letters`, `steps`, `names`; `W(n, case)` writes any number to ١٠٠ in words in its case), `gen_<unit>.py`, `run.sh <unit>`, `verify.py`.

## Change log

- **2.0** (29 Dec 2026): the second term (chapters 8–13) added after its approval and built without stopping: map, patterns, traps, money, book errors, exclusions, notes and tools; the `source` line names both terms.
- **1.1** (29 Dec 2026): all 15 units of term 1 built without stopping; notes, tools, substitutes for objects, one more matching without a partner (p. 28).
- **1.0** (29 Dec 2026): first version, from the whole book text of term 1 (pp. 1–84) and its map; symbols and reading aloud tried on the engine 3.3.3. Approved as proposed.
