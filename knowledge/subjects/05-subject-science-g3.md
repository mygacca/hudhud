# Subject style: Science, grade 3 (`science-g3`)

> أسلوب مادة العلوم للصف الثالث وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر كتاب الفصل الأول مفرَّغاً بالطريقة «أ» في Drive (`science-g3-s1-book.txt`، ص ١–٩٦، بوصف الصور). الكتاب قائم على تجارب تنتهي بعبارات «أحوّط» ثم «أستنتج»؛ فالمفهوم يُبنى من «أستنتج»، ونتائج التجربة أسئلة، وما لا جواب مطبوعاً له يُستبعد أو يُشتقّ بقاعدة مكتوبة هنا.

**Version 1.1** · 10 Dec 2026 · the whole first semester built (12 units). 1.0 approved by the user the same day: the 12-unit map; light **excluded** as a germination condition; the usual cotyledon classification of the seeds the book names; the zebra and penguin keys used

This file is for this subject only. General rules: `01`, `03`, `04`. Closest precedents: `science-g4` (topic grouping into units of 2–3 book lessons, experiment → conclusion, unit test, worksheet unit with cumulative review, units in Arabic inside sentences) and `social-g2` (a young reader: full diacritics, short cards, keys only printed or forced).

## Course header (copied as is after `@course` in every unit)

```json
{"id": "science-g3", "subject": "science", "grade": 3, "title": "العلوم", "source": "كتاب العلوم، الصف الثالث الأساسي، الفصل الأول (المركز الوطني لتطوير المناهج التربوية، ٢٠٢٥–٢٠٢٦): الوحدتان ١–٢ (ص ٤–٩٤)."}
```

- No `digits` field: Eastern digits (١٢٣) everywhere (engine 3.3.3 still drops `digits` from a course added through the parent panel).
- Lesson source `science-g3-<unit>.hud`; delivered `deliver/science-g3-<unit>.hudhud.json`.
- The second-semester book (PDF in the project files, not transcribed yet) continues this course with its own unit numbers and `order` from 3000 on; the header's `source` then names both semesters.

## Lesson map (approved 10 Dec 2026)

The book: «كيف تصبح عالماً؟» (pp. 4–5), then two units of 7 and 8 lessons (3 periods each, 3–8 pages), each unit closed by a worksheet («ورقة عمل») and projects. As in `science-g4`, a single book lesson rarely carries 9–13 honest questions plus a test, so **book lessons are grouped by topic, in book order, into Hudhud units of 1–2 book lessons**; each book lesson gives one Hudhud lesson (two when it holds two topics), and each Hudhud unit ends with a unit test (`<uid>lt`). Each worksheet is a revision unit ending with a cumulative review (`<uid>lr`).

- Unit id `u<book unit>-<group>`; the worksheet unit `u<book unit>-x`; the introduction `u0`. Lesson ids `u1-1l1`, `u1-1l2`…, `u1-1lt`, `u1-xlr`.
- `order` = 1000 × book unit + 10 × group; the worksheet 1000 × unit + 900; `u0` = 100.
- `label` = «الْوَحْدَةُ الْأُولَى: الدَّرْسَانِ ١–٢» (one lesson: «الْوَحْدَةُ الْأُولَى: الدَّرْسُ الثَّالِثُ»); worksheet «الْوَحْدَةُ الْأُولَى: وَرَقَةُ الْعَمَلِ». `title` = the book lessons' names as printed, fully vowelled, joined by «، ».

| Unit id | order | Book lessons (as printed) | Pages | Hudhud lessons (estimate) |
|---|---|---|---|---|
| u0 | 100 | كيف تصبح عالماً؟ (طرح الأسئلة، التوقّع، التخطيط والمتغيّرات، الملاحظة، تسجيل النتائج، فهمها) | ٤–٥ | 1, no unit test |
| u1-1 | 1010 | الوحدة الأولى ١ بيئتي تدعمني · ٢ تتكيّف لتعيش | ٧–١٤ | 2 (kinds of adaptation and the environment; adaptation for food and camouflage) + test |
| u1-2 | 1020 | ٣ السلسلة الغذائيّة | ١٥–٢٠ | 1–2 (producer and consumers; land and water chains) + test |
| u1-3 | 1030 | ٤ طبيب نفسه · ٥ الحضن الدافئ | ٢١–٣١ | 2 (wild and farm animals: shelter, protection, treatment; who cares for the young) + test |
| u1-4 | 1040 | ٦ قوّةٌ وجذبٌ وتأثيرٌ · ٧ حقل يحمل أسراراً | ٣٢–٤٦ | 3 (attraction through air and paper, distance, poles and uses; the field and the needle; filings and like/unlike poles) + test |
| u1-x | 1900 | ورقة عمل ١ (ومشروعا الوحدة ١: مستبعدان) | ٤٧–٥٠ | 1 + cumulative review |
| u2-1 | 2010 | الوحدة الثانية ١ تنتشر لتعيش · ٢ إنتاش البذور | ٥٢–٦١ | 2 (four ways seeds spread; germination and the embryo's parts) + test |
| u2-2 | 2020 | ٣ أنمو لكن بشروط · ٤ مراحل نمو النبات | ٦٢–٦٩ | 2 (conditions of germination; stages, seed parts, one/two cotyledons) + test |
| u2-3 | 2030 | ٥ أقيس بأدواتي | ٧٠–٧٦ | 2 (temperature; mass, weight and volume) + test |
| u2-4 | 2040 | ٦ مناطق النّموّ عند النبات · ٧ خيرات بلادي | ٧٧–٨٦ | 2 (growth and its zones; the fruit, its parts, simple and compound) + test |
| u2-5 | 2050 | ٨ ساكنةٌ ومتحرّكةٌ | ٨٧–٩١ | 1–2 (static electricity; attraction and repulsion) + test |
| u2-x | 2900 | ورقة عمل ٢ (ومشروع الوحدة ٢: مستبعد) | ٩٢–٩٦ | 1 + cumulative review |

12 Hudhud units, about 20 lessons, 10 tests, 2 reviews. Not a unit: the cover, contents and teacher page (pp. 1–3), the unit openers (pp. 6, 51; their «سنتعلّم» lines go into the unit guides).

## Source and inventory

- **The text:** `science-g3-s1-book.txt` in the subject's Drive folder (id in the subjects map), with `science-g3-s1-map.txt`. Sent to the user as `grade-3/science-s1.md` for the tutor skill (not in the skill yet); once it is, build from the skill. Pages separated by 73 `=` with the printed number; `#` a unit, `##` a lesson; every picture described in `[ ]`, speech bubbles with their speaker.
- **No page needs asking before building:** p. 29 (pipe maze) is answered by the cards' text; p. 94 (crossword) is transformed (below).
- **What an item is:** each key word; each «أستنتج» line; each «تعلّمت» line; each «هل تعلم» fact; each «أحوّط» result line after an experiment; each item of «نشاط», «عمل مجموعات» and «أختبر معلوماتي»; each speech bubble or picture caption a question rests on; each worksheet item.
- **Item id** `<page>.<box><n>.<item>` with the item's own page (the converter adds `p`):
  `0` key words · `A` ألاحظ وأتأمّل (captions, bubbles) · `O` أتواصل شفويّاً (`O2.3` = the page's second such box, line 3; the «أحوّط» results live here in this book) · `E` أجرّب (materials and steps) · `C` أستنتج · `F` أتفكّر · `K` هل تعلم · `T` نشاط / عمل مجموعات · `L` تعلّمت · `H` التواصل مع الأهل · `Q` أختبر معلوماتي (`Q1.2` = exercise ١, item 2) · `W` worksheet · `P` project · `s` a sentence of a story, intro question or bubble.
  Examples: `8.C1.1` (تتكيّف الحيوانات بأشكال مختلفة…), `33.O1.3` (تأثير المغناطيس ينتقل عبر الهواء), `61.Q1.2`, `47.W1.3`.
- **Question reference:** `@src ص ٣٣، قوّةٌ وجذبٌ وتأثيرٌ، أتواصل شفويّاً` · `@src ص ٤٥، حقل يحمل أسراراً، أختبر معلوماتي ١` · `@src ص ٤٧، ورقة عمل ١، ٢`.
- **Keys the book does not print (approved 10 Dec 2026).** The rule, as in `social-g2` and `science-g4`: a key is used only when it is (a) **printed** (a «أستنتج»/«تعلّمت» line, a caption, a bubble, a worksheet option that the lesson states); (b) **forced** by the printed words, by elimination, or by a described picture (the four sentences of p. 11 Q2, the two given cells of the p. 17 table, the p. 29 cards, the riddle of p. 84); or (c) a **direct application of the lesson's own rule** to a case the book shows, that no grade-3 teacher could argue (the chameleon's colour change = التخفّي; boiled seeds are not alive). The card shows the line it rests on. Anything that needs outside knowledge is excluded with its reason (who is the frog and the whale in p. 11 Q1, the Venus flytrap's name, fish and cat care in p. 31, the date's cotyledons, the black magnetic stone).

## Usual unit structure

A book lesson: key words, «ألاحظ وأتأمّل» or an opening question, one to three «أجرّب» each followed by «أتواصل شفويّاً» (circle the right result) and «أستنتج», «نشاط», «أتفكّر», «تعلّمت», «هل تعلم», «التواصل مع الأهل», «أختبر معلوماتي».

1. **Guide card:** «مَاذَا سَنَتَعَلَّمُ؟» (one short line per book lesson, from the unit opener), the «تعلّمت» lines explained, one warning tip, «[[تَحَدَّثْ|تَحَدَّثِي]] مَعَ أَهْلِكَ عَمَّا تَعَلَّمْتَ».
2. **Each «أستنتج» is a concept** (P02 adapted, as `science-g4`): `tell` with the conclusion in the book's words (two short sentences at most) and a `row:` table; a `show` on a case **not** asked later (another result line, another animal or seed); a guided question; then independent questions in the book's order. «تعلّمت» repeats the conclusions: its lines are covered by the cards, not asked twice.
3. **Experiment and its circled results** («أجرّب ← أتواصل شفويّاً ← أستنتج»): a `tell | kind: scene` with the materials and the steps in one or two lines (no manual step is asked); each result line a `fill` with the book's two choices and a third plainly wrong one of the same kind (تَجْذِبُ / لَا تَجْذِبُ / تُذِيبُ); where cause leads to effect, an `order` of chunks.
4. **Classification table** (kinds of adaptation, who cares for the young, producer/consumer, simple/compound fruit, tool ⇔ what it measures ⇔ unit) → `sort` with the book's columns as bins (short tiles), `match`, `cls`.
5. **Food chain, stages, cycle** (السلسلة الغذائية، مراحل الإنتاش، مراحل نمو النبات، خطوات البحث العلمي) → `order` with `joiner: " ← "` (production); a chain with one empty box → `mc` whose distractors cannot fill that box (a carnivore where a herbivore is needed).
6. **True/false and correct it** («أضع ✓ أو ✗ ثم أصحّح») → `tf` for the true lines; `err` for a false line with one wrong word and one correction (try every other word as the one to change, `science-g4` 1.4); or a `sort` «صَحِيحٌ / غَلَطٌ» when the lines are short.
7. **Fill the blank / complete the diagram** («أملأ الفراغات»، «أكمل المخطّط») → `fill`, `letters` on the key term (تَكَيُّفٌ، تَخَفٍّ، مُنْتِجٌ، جُذَيْرٌ، رُشَيْمٌ، بَادِرَةٌ), `match`.
8. **Label a figure** (seed parts p. 59/61/66, fruit parts p. 82) → a small drawn figure with numbered parts + `match: ١ => جُذَيْرٌ / …`, or `mc` per part (the label never on the asked part).
9. **«هل تعلم» and «أتفكّر» with a printed or derivable answer** → a row on a card and at most one question; otherwise excluded.
10. **Unit test (P19 adapted as in `science-g4`):** reminder cards `k1…` («تَذْكِرَةٌ: …»), 9–11 questions, about 45% production: an `order` (a chain or stages), a `sort`, a `match`, a `letters`, one `err`, two `tf` on the unit's traps, the rest `mc`/`fill`. No English listening forms.
11. **Worksheet unit:** `<uid>l1` (reference cards `r1…` + the worksheet items with a key), then `<uid>lr` (about 12 items from the block in groups, each opened by a `k` card).

## Language and display

- Everything in Arabic: instructions, cards, options; the child addressed with `[[masc|fem]]`; the book's first-person lines («أُلاحِظُ»، «أُجَرِّبُ») stay first person in cards.
- **Full diacritics on everything we write, and on book sentences quoted in cards** (grade 3, as `social-g2`; the book itself is partly vowelled). Terms exactly as printed: التكيّف، التخفّي، التمويه، المنتِج، المستهلِك الأوّليّ / الثانويّ / الثالثيّ، جراب الكنغر، المغناطيس النضويّ، برادة الحديد، الإبرة المغناطيسيّة، الحقل المغناطيسيّ، الرشيم، الجذير، السويقة، البريعم، الفلقة، البادرة، النبات الفتيّ، الربيعة ذات النابض، الميزان ذو الكفّتين، الكأس المدرّجة، الكهرباء الساكنة، الشحنة السالبة / الموجبة، التجاذب / التنافر.
- **An eight-year-old reader:** card text one or two short sentences; options one to five words; bridges one short sentence; a `tx` or scene card at most 6 rows.
- **Units and symbols:** the book prints °C, N, kg, g, L, mL beside Arabic names. Latin symbols inside an Arabic sentence break its order, so sentences use the Arabic names (دَرَجَةٌ مِئَوِيَّةٌ «سِيلْزْيُوس»، نْيُوتُن، كِيلُوغْرَام، غْرَام، لِتْر، مِيلِّيلِتْر); the symbol stands alone in a table cell or a picture (approved in `science-g4`). Numbers with units in words: «٣٧ دَرَجَةً مِئَوِيَّةً»، «٣ لِتْرَاتٍ».
- **Magnet poles** N and S only in pictures and table cells; in sentences «الْقُطْبُ الشَّمَالِيُّ» / «الْقُطْبُ الْجَنُوبِيُّ». Charges + and − only in pictures; in sentences «سَالِبَةٌ / مُوجَبَةٌ».
- **An Arabic line ends with an Arabic word**, never a digit or a symbol.
- **The book's simplified statements are taught as printed** (the seed «داخل الثمرة»، growth = «زيادة في الطول والوزن»، weight = «قوّة جذب الأرض للمادّة»). A distractor is never a statement more precise than the book. A statement that is plainly wrong is reported, not taught (light as a germination condition, below).
- Two-option «أحوّط» items always get a third option (`01` §8); a `sort` with two bins needs no third.
- Arabic word banks: `order` with 2–4 phrase chunks whose order is forced (من … / إلى …، ثُمَّ), or `letters` (2–8 tiles, no hamza on a carrier except أ).
- Small book errors are written correctly and reported (list at the end of the book file: «متل»، «دقيّقة»، «أشدُّ»…).

## Traps specific to this subject (each gets an independent question when its unit comes)

- **Kinds of adaptation (p. 7–10):** colour (polar bear, printed), breathing (fish, printed), shape (fish, printed; the camel's hoof and the monkey's limbs, «تعلّمت»), movement. The tadpole breathes dissolved oxygen when young and air when grown (the only animal in the pictures that fits, derived, reported).
- **Adaptation depends on the environment** (p. 9), and has many reasons (p. 10): food (the tiger's sharp fangs vs the giraffe's flat wide teeth, p. 12), protection by camouflage and resemblance (hedgehog, locust, chameleon, p. 13).
- **التخفّي vs التكيّف** (p. 14 Q2): hiding from enemies = التخفّي; living with the changes of the environment = التكيّف. Colour change = التخفّي, not الحركة.
- **Odd one out (p. 14):** group 1 (mantis, chameleon, camel) → the camel (the others hide). Group 2 (tiger, wolf, zebra) asked only in p. 12's frame of teeth and food → the zebra eats plants (approved; reported in the unit).
- **p. 14 Q3 «يساعد النمر على الإمساك بالفريسة»:** «الجري بسرعة» and «التلوّن» both defensible → excluded.
- **Food chain (pp. 15–20):** it starts with a producer (worksheet p. 47); producers make their own food (green plants, green algae); primary consumers eat plants only; secondary eat the plant-eaters; tertiary on top. Chain 1 (p. 17): ورق التوت ← دود القزّ ← عصفور ← أفعى; chain 2: طحالب ← أسماك صغيرة ← أسماك كبيرة ← قرش. The same animal can change rank (the mouse, p. 20): only the chain where the mouse eats a plant is asked.
- **Wild vs farm animals (pp. 21–24):** wild animals secure their own shelter, protection (muscles, fangs, claws) and treatment (dust, wild herbs; wild dogs roll the wound in dust); the human protects farm animals, and the vet treats pets. A good shelter: suitable light, good ventilation, clean feeders and drinkers. Al-Jahiz (born 163 AH, died 255 AH) — a fact line only.
- **Who cares for the young (pp. 27–31):** sparrow both parents (the father brings food); kangaroo the mother (pouch, seven months); sea turtle the young alone; ostrich both (the male incubates about two months, then they alternate for two years); penguin the father (p. 29 «يرقد الأب على البيوض»; worksheet p. 47 key «الأب», approved, reported); frog: the tadpole alone; rabbit: the mother fifteen days; cheetah: the mother two years, teaches hunting.
- **Magnet attraction (pp. 32–38):** attracts iron things; the effect passes through air and paper (cardboard); weaker as the distance grows; equal in all directions at the same distance; strongest at the two poles, weak at the middle (the p. 38 match says «معدومة» at the middle: asked as printed by elimination, with p. 36's picture, reported). «تكون أشدَّ» in the p. 38 diagram is the book's «أشدُّ» corrected. The thick plastic box (p. 38) has no printed key → excluded.
- **Magnetic field (pp. 39–46):** every magnet has an invisible field around it; the needle shakes (deflects) **more** as the magnet comes **nearer** (the child expects the reverse); iron filings show it as neighbouring lines; the lines change when two poles attract or repel; filings spread apart between like poles and join between unlike ones.
- **Seeds spread (pp. 52–56):** wind (pine, winged seeds; dandelion, light with parachutes), running water (coconut, water lily), animals (hair of sheep and dogs; birds eat mulberries), the plant itself (إبرة العجوز tears its fruit). Coconut by water, **not** air. The plant called «زهيرات الأمل» in the intro is drawn and labelled «الهندباء البرّي»; we use «الهندباء البرّيّ» (printed on the picture and in the worksheet) and report it.
- **Germination (pp. 57–61):** the seed is inside the fruit; the embryo (رشيم) = جذير + سويقة + بريعم + cotyledons; the radicle grows **down** first, the stem **up**, the leaves come from the plumule; السويقة becomes the stem (not the root).
- **Conditions (pp. 62–64):** the seed alive and whole (crushed and boiled seeds do not germinate; boiled = not alive); moisture and suitable heat. **Light is excluded (the user's decision, 10 Dec 2026):** the book lists light as a germination condition (pp. 62–64, dish 4 in the dark), which is not accurate. Cards state the conditions without light («سَلِيمَةً وَحَيَّةً، وَرُطُوبَةٌ وَحَرَارَةٌ مُنَاسِبَةٌ»); dish 4, the word «الضوء» in «أستنتج»/«تعلّمت» and the third blank of p. 64 Q2 are excluded with that reason; no question or distractor says light is or is not needed; reported to the parent in the unit report.
- **Stages (pp. 65–69):** بذرة ← بادرة ← نبات فتيّ ← نبات مزهر ← نبات مثمر (the fruit holds the seeds again). The fava seed = غلاف + فلقتان + رشيم. **One or two cotyledons (approved):** the book never prints which seed is which (the reader opens them); the worksheet's key «الذرة أحادية الفلقة» is implied. We use the undisputed classification of the seeds the book names (فول، فاصولياء، حمّص، بازلاء، لوز ثنائية؛ قمح، ذرة وحيدة), stated on the card, and exclude the date (not in the lesson).
- **Measuring (pp. 70–76):** thermometer → temperature, °C, normal body 37; two-pan balance → mass, kg and g; spring scale → weight, N, the Earth's pull; graduated cylinder → volume of liquids, L and mL. The hand feels heat but cannot measure it exactly. **Mass vs weight:** the spring scale gives weight, not mass; on the Moon the weight changes and the mass stays the same. The cylinder does **not** measure temperature; temperature is **not** in newtons.
- **Growth (pp. 77–80):** growth = more length and weight; the tomato grows 10 cm a month (0, 10, 20, 30, 40 from آذار to تموز; weight 100 g on day 63, 400 g on day 91); growth zones = the tip of the root and the tip of the stem (the plant sprayed there died).
- **Fruit (pp. 81–86):** the flower becomes the fruit; the fruit surrounds and protects the seed; cherry one seed, watermelon many; peel + pulp + seed; simple from one flower (apricot, walnut, peach, orange, apple), compound from several (fig, mulberry); the fava fruit has peel and seeds but **no pulp** (from the riddle, p. 84); the grapes' riddle: red, green, yellow, sugars, energy.
- **Static electricity (pp. 87–91):** rubbing moves the **negative** charges from one body to the other: the balloon gains them (negative), the wool loses them (positive) — the child expects the reverse; unlike charges attract, like charges repel; the electric force is attraction **or** repulsion (not attraction only); two positive bodies repel.

## Fixed people and scenes

None registered. The book's people (سامي، لينا، the unnamed boys and girls of the experiments, the vet) are text only; no person is drawn.

**Pictures:** rare, raw svg in one Python file per unit in the working directory (`science-g3-<unit>_pics.py`, as `science-g4`), only where the picture is the evidence and is unmistakable in simple shapes: a bar magnet and a horseshoe magnet with N/S and pins at the poles; filings between like and unlike poles; the bean seed and the fava seed with numbered parts; the peach cut in half with numbered parts; the four measuring tools; two hanging balloons with − and + signs (attract / repel); the tomato growth chart as a simple bar chart (or a table card). Everything else (animals, plants, fruits) becomes a short Arabic description in the question. Library pictures (`bird`, `fish`, `camel`, `bee`, `apple`) only where they carry evidence.

## Excluded, with reasons (starting set)

- **Manual or oral:** colouring the chameleon (p. 13), drawing (p. 31, p. 42 field lines, p. 64, p. 80, p. 86, p. 91 charges, p. 59 recording drawings), the group cards' written answers where unprinted (p. 9), «التواصل مع الأهل», the projects (pp. 49–50, 95–96), the teacher page (p. 3).
- **Opinion or prediction:** «في رأيك» (p. 12, 13, 22, 55), «أتخيّل» (p. 55, 85), the ring magnet prediction (p. 36), «أيّها الأسرع» (p. 55), «ماذا يحدث لو لم تُنتش البذور» (p. 63), the pruned olive tree (p. 79).
- **Answers not printed and not forced:** «من هو؟» (p. 11 Q1), the unnamed table cells of p. 7, the flytrap's name (p. 18), the mouse as a secondary consumer (p. 20), the monkeys grooming and the poultry worker (p. 25), the fish and the cats (p. 31), why the key in water is not attracted (p. 39), the black stones (p. 44), the needle «من الفولاذ» and «شكل خطوط الحقل … متشابه» (p. 45), the spread of cotton, corn and apple seeds and «للنمل دور» (p. 56), «ينقص البذور المهشّمة» (p. 64), the seeds' colours and sizes beyond «الرمّان أحمر» and «الذرة صغير» and the sunflower's black seeds (p. 68), the date's cotyledons (p. 69), the fruit parts we eat (p. 86 Q1), pear and olive as simple fruits and the cucumber's seeds (pp. 92–93), the doorknob shock (p. 91).
- **The crossword grid (p. 94):** its last cells of 1 and 5 cross with different letters (a design error, reported); the five clues are kept as `letters` and `mc`, without the grid.

## Engine features needed

1. **No "label the figure" question:** numbered parts in a drawn figure + `match` or `mc`.
2. **No drawing or colouring:** excluded; what they practise becomes `sort`, `order` or `mc`.
3. **No chart input or reading by tap:** the growth chart is drawn or tabled, and read with `mc`/`fill`.
4. **`digits` dropped from a course added through the parent panel:** Eastern digits everywhere.
5. **P19's listening forms are English-only in practice:** the science unit test above.

## Notes from building (v1.1)

- **All 12 units built** (10 Dec 2026, at the user's order «اكمل جميع الوحدات دون توقف»): 32 lessons, 352 questions; Drive `science-g3.hudhud.json` and `science-g3-contents.txt`. Final shape: u0 1 lesson; u1-2 and u2-3… one or two lessons as planned (u1-2 one lesson + test; u1-4 three lessons + test; u2-3 two lessons + test; u2-5 two lessons + test); each worksheet unit `l1` + `lr`. No pictures were needed: every question rests on the text, the cards and the described results.
- **Production** reached 40–62% per lesson with `letters` on key terms (تكيف، تخفي، منتج، رشيم، جذير، بادرة، تهوية، برادة، مغناطيسي، متجاورة، ثالثي، كيلوغرام…), `order` of a chain, stages or a conclusion in 3 chunks whose order is forced (كلما…/ثم…/فـ…), and two-bin `sort`. A `sort` needs 3–10 tiles (u2-5 had 2 and the engine refused it).
- **`err`:** the starred word must be a whole token, not after a joined «وَ» (`وَ*لُبٍّ*` and `وَ*وَسَطُ*` were refused): insert a word before it («وَمِنْ *لُبٍّ*»، «وَأَيْضًا *وَسَطُ*»); one starred token only (`*دَرَجَةِ حَرَارَةِ*` was refused). A deleted «لا» cannot be an `err`: use `tf`.
- **First-person forms** need no `[[a|b]]` (أَفْعَلُ، تَوَقَّعْتُ are the same for both genders).
- **Light (the user's decision):** dish 4, the key word «ضوء» and the third blank of p. 64 are excluded with that reason; cards state the conditions without light; no question mentions light.
- **Derived keys used (reported here):** tall green plants are the healthier (p. 5); the tadpole as the animal that breathes in water young (p. 8); polar-bear fur for the cold (p. 9); hedgehog ≠ chameleon in camouflage (p. 13); zebra the odd one by food (p. 14, approved); land chain «أعشاب ← جرادة» and «نبات ← أرنب ← صقر», mouse chain ending with the owl (pp. 19–20); the tiger eating grass treats itself (p. 24); the bee hive ↔ propolis by elimination (p. 26); penguin by the father (approved); «معدومة» at the middle of the magnet by elimination (p. 38); the doctor's syrup dose with a graduated cylinder (p. 70); the 3 L / 2 L puzzle (p. 75); units of milk, syrup, oranges, ring, watermelon (p. 76); peach one seed, apple many (p. 82); the cotyledon classification (approved); the falcon and the goose features by elimination (p. 47); the hidden animals' adaptation = camouflage by colour (p. 48).
- **Excluded besides the starting set:** «البريعم من أقسام النبات» (two readings), «تنمو البادرة فتبدأ البراعم…» (p. 69, the book puts the young plant between), the 5-letter «ثنائي الفلقة» riddle is asked as an `mc` (فول or حمص fit the count), the crossword grid (its clues kept as `letters`/`sort`), pear and olive (p. 92), cucumber (p. 93).
- **Stickers:** u0 book, u1-1 paw, u1-2 bird, u1-3 cat, u1-4 arrow_right, u1-x sunny, u2-1 apple, u2-2 sunny, u2-3 clock, u2-4 apple, u2-5 stormy, u2-x sunny.

## Change log

- **1.0** (10 Dec 2026): first version, approved by the user, from the whole first-semester text (`science-g3-s1-book.txt`, method «أ», pp. 1–96) and its map: 12 units grouped by topic in book order, the introduction as `u0`; keys printed, forced or a direct application of the lesson's rule; full diacritics; Arabic unit names inside sentences; traps; exclusions. The user's decisions: light excluded as a germination condition; the usual cotyledon classification; the zebra and penguin keys used.
- **1.1** (10 Dec 2026): the whole first semester built (12 units, 32 lessons, 352 questions); notes on production, `sort`/`err` limits, the light exclusion in practice, derived keys and further exclusions; lesson map unchanged.
