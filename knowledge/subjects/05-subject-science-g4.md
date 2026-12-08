# Subject style: Science, grade 4 (`science-g4`)

> أسلوب مادة العلوم للصف الرابع وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط المتوقَّعة، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر نصٌّ مكتوب للكتاب كله بلا فواصل صفحات وبوصفٍ قليل للصور؛ فالصفحة من الفهرس، والتمرين القائم على صورة غير موصوفة تُطلب صفحته أو يُستبعد بسبب مكتوب.

**Version 1.5** · 9 Nov 2026 (1.0 approved 1 Nov 2026)

This file is for this subject only. General rules: `01`, `03`, `04`. It is the first Arabic-content science subject: nothing is shared with the English subjects except the general rules; the closest precedent for display rules is `math-g5`.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "science-g4", "subject": "science", "grade": 4, "title": "العلوم", "source": "كتاب العلوم، الصف الرابع الأساسي، الفصلان الأول والثاني (المركز الوطني لتطوير المناهج التربوية، ٢٠٢٥–٢٠٢٦): الوحدات ١–٦."}
```

- No `digits` field: the engine (3.3.2) still drops it from a course added through the parent panel (`math-g5` engine feature 4), so digits show Eastern Arabic (١٢٣) everywhere (approved 1 Nov 2026).
- Lesson source `science-g4-<unit>.hud`; the check writes `deliver/science-g4-<unit>.hudhud.json`, e.g. `science-g4-u1-1.hudhud.json`.
- The second-semester book continues this course (`science-g4`) with its own unit numbers (4–6) and `order` from 4000 on. From u4-1 the header's `source` names both semesters; the first-semester units keep their old header (the game takes the header of the newest file added).

## Lesson map (approved 1 Nov 2026; semester 2 added 9 Nov 2026)

The book: an introduction («ما العلوم؟»), then three units of 4–8 short lessons (1–3 periods, about 4–6 pages each), each unit closed by a worksheet («ورقة عمل») and projects. A single book lesson is too thin for 9–13 independent questions plus a unit test (e.g. «عالمي الصغير» has about ten items), and a whole book unit (8 lessons) is too large for one delivery. So **book lessons are grouped by topic into Hudhud units of 2–3 book lessons**; each book lesson gives one or two Hudhud lessons (by concepts, never splitting one), and each Hudhud unit ends with a unit test (`<uid>lt`, P19 adapted, below). Each worksheet is a revision unit ending with a cumulative review (`<uid>lr`, P20).

- Unit id `u<book unit>-<group>`; the worksheet unit `u<book unit>-x`; the introduction `u0`. Lesson ids `u1-1l1`, `u1-1l2`…, `u1-1lt`, `u1-xlr`.
- `order` = 1000 × book unit + 10 × group; the worksheet 1000 × unit + 900; `u0` = 100.
- `label` = «الْوَحْدَةُ الْأُولَى: الدَّرْسَانِ ١–٢» (or «الدُّرُوسُ ٣–٥»); worksheet «الْوَحْدَةُ الْأُولَى: وَرَقَةُ الْعَمَلِ». `title` = the book lessons' names as printed, joined by «، ».
- Hudhud lessons per book lesson below are estimates; the count is fixed when the unit is built.

| Unit id | order | Book lessons (as printed) | Pages | Hudhud lessons (estimate) |
|---|---|---|---|---|
| u0 | 100 | مقدمة: ما العلوم؟ (أطرح سؤالاً، أستكشف، أتوقع، أجري بحثاً، خطوات البحث الخمس، تجربة ديمة، المتغير) | قبل ١١ | 2 (built), no unit test |
| u1-1 | 1010 | الوحدة الأولى ١ بنى تتحرك · ٢ عظامي تدعمني | ١١–٢٢ | 3 (skeletons; bones and limbs; joints and protection) + test |
| u1-2 | 1020 | ٣ أصبحت أكبر · ٤ ألعب وأتحرك · ٥ جسمي السليم | ٢٣–٣٤ | 3 + test |
| u1-3 | 1030 | ٦ طاقتي الخفية · ٧ أصبحت أسرع · ٨ ألعب بالكرة | ٣٥–٤٨ | 4 (potential energy; acceleration; slowing and turning; kinetic energy) + test |
| u1-x | 1900 | ورقة عمل ١ (ومشاريع الوحدة ١: مستبعدة) | ٤٩–٥٢ | 1 + cumulative review |
| u2-1 | 2010 | الوحدة الثانية ١ مركز القيادة · ٢ منبه وحركة | ٥٣–٦٢ | 3 (the brain; spinal cord; nerves and health) + test |
| u2-2 | 2020 | ٣ عالمي الصغير · ٤ أشياء لا أراها | ٦٣–٧١ | 3 (elements; the atom; charge and molecules) + test |
| u2-3 | 2030 | ٥ أمزج ألواني · ٦ مشروبي المفضّل | ٧٢–٨١ | 3 (mixtures and separating; solutions; dissolving speed) + test |
| u2-x | 2900 | ورقة عمل ٢ (ومشاريع الوحدة ٢: مستبعدة) | ٨٢–٨٤ | 1 + cumulative review |
| u3-1 | 3010 | الوحدة الثالثة ١ استمرار الحياة · ٢ لم نعد نراها | ٨٥–٩٣ | 3 (reproduction; young and feeding; extinction and reserves) + test |
| u3-2 | 3020 | ٣ تضيء الكون · ٤ دولاب الهواء | ٩٤–١٠٥ | 3 (sun's heat and light; wind; water cycle) + test |
| u3-x | 3900 | ورقة عمل ٣ (ومشاريع الوحدة ٣: مستبعدة) | ١٠٦– | 1 + cumulative review |
| **Semester 2** (`s2-book.md`) | | | | |
| u4-1 | 4010 | الوحدة الرابعة ١ نبتتي تتغذى · ٢ طاقة الحياة · ٣ رحلة المواد | ٤–٢١ | 3 (photosynthesis; respiration; sap) + test (built) |
| u4-2 | 4020 | ٤ التغيرات الفيزيائية · ٥ التغيرات الكيميائية | ٢٢–٣٢ | 2 + test (built) |
| u4-x | 4900 | ورقة عمل ٤ (ومشاريع الوحدة ٤: مستبعدة) | ٣٣–٣٧ | 1 + cumulative review (built) |
| u5-1 | 5010 | الوحدة الخامسة ١ الصخور من حولنا · ٢ كيف تتغير الصخور؟ | ٣٨–٥٠ | 2 + test (built) |
| u5-2 | 5020 | ٣ قوة الطفو | ٥١–٥٥ | 1 (three concepts, 13 questions) + test (built) |
| u5-x | 5900 | ورقة عمل ٥ (ومشاريع الوحدة ٥: مستبعدة) | ٥٦–٥٩ | 1 + cumulative review (built) |
| u6-1 | 6010 | الوحدة السادسة ١ مصادر الطاقة · ٢ تحولات الطاقة | ٦٠–٧١ | 2 + test (built) |
| u6-2 | 6020 | ٣ تكيف الكائنات مع بيئاتها · ٤ التلوث وإعادة التدوير | ٧٢–٨١ | 2 + test (built) |
| u6-x | 6900 | ورقة عمل ٦ (ومشاريع الوحدة ٦: مستبعدة) | ٨٢– | 1 + cumulative review (built) |

21 Hudhud units in all (12 + 9). Alternative, as in `math-g5`: one book lesson = one Hudhud unit; rejected here because most lessons cannot carry 9–13 honest questions alone.

## Source and inventory

- **The text:** `texts/science-g4/s1-book.md` (semester 1, sent by the user in the first building conversation, 1 Nov 2026) and `texts/science-g4/s2-book.md` (semester 2, taken from the user's student-tutor skill library, 9 Nov 2026), both saved as they came; map `texts/science-g4/00-map.txt`. They have **no page breaks**: a lesson's pages are its range in the book's contents table (the map). They name pictures only briefly in `( )`; exercises resting on an undescribed picture are listed in the map under «صفحات تحتاج صورتها»: ask the user for that page (by its printed number) or exclude the item with its reason. Never draw or answer from memory what the text does not give.
- **What an item is:** a line of «تعلمت» or «أستنتج» (a rule or definition); a result line of «أجرب» (each «أحوط الإجابة الصحيحة» choice); a «هل تعلم» fact; each item of «أنشطة» and of «أختبر معلوماتي»; each sentence of a dialogue; the key words.
- **Item id** `<lesson's first page>.<box><n>.<item>` (the converter adds `p`); the introduction (no page numbers) uses its three sections `i1` «ما العلوم؟», `i2` «أحصل على إجابات», `i3` «أبحث عن الإجابات» in place of the page:
  `0` key words and opening questions · `A` ألاحظ · `E` أجرب · `C` أستنتج · `F` أفكر / أتفكر · `K` هل تعلم · `T` أنشطة / نشاط · `L` تعلمت · `Q` أختبر معلوماتي (Q1 = أولاً, Q2 = ثانياً…) · `R` أبحث أكثر · `D` a dialogue line · `W` worksheet (W1 = أولاً…) · `P` project.
  Examples: `15.C2.1` (عظامي تدعمني, second «أستنتج», line 1), `35.E2.4` (طاقتي الخفية, experiment 2, result 4), `76.Q1.3`, `49.W3.1`. Boxes are numbered in their printed order within the lesson. Semester-2 pages restart at 4; ids are unique within a unit, so the same page number in both books is harmless.
- **Question reference:** `@src الدرس ٢ عظامي تدعمني (ص ١٥–٢٢)، أختبر معلوماتي ثانياً` · `@src … ، أجرب ٢` · `@src … ، تعلمت` · `@src ورقة عمل ١ (ص ٤٩–٥٢)، رابعاً`. The exact page inside the range is unknown from the text. A `@def S1 = الدرس ١ … (ص …)` macro per book lesson keeps the lines short.
- Every key comes from the book's own statement (usually its «أستنتج» or «تعلمت» line): re-read against the text before delivery.
- **Keys the book does not print (approved):** many exercises apply a concept to everyday cases the book lists without answers (a rabbit has bones, an ant has none inside; kicking a ball uses the leg muscles). Such a key is used only when it follows from the lesson's own definition and no grade-4 child or teacher could argue it; the card shows the definition it rests on. Anything debatable is excluded with that reason.

## Usual unit structure

A book lesson: key words, an opening question or «ألاحظ», one or more «أجرب» experiments each closed by «أستنتج», «أفكر» / «هل تعلم», «أنشطة», «تعلمت» (the summary), «أبحث أكثر», «أختبر معلوماتي».

1. Each «أستنتج» is a concept: `tell` with the conclusion in the book's words (at most two sentences) and a table, then a `show` on a case **not** asked in the questions (another experiment result, another animal, another mixture), then a guided question, then independent ones (P02).
2. «تعلمت» repeats the conclusions: its lines are covered by the concept cards, not asked twice; the unit guide is built from it.
3. Questions follow the book: the experiment's results first, then «أنشطة», then «أختبر معلوماتي»; an exercise on an earlier concept gets `rc:` explicitly.
4. Each Hudhud unit ends with its test; each worksheet unit ends with the cumulative review.

**New patterns expected** (proposed for `03` with the first unit that uses them, Opus):
- **Experiment and conclusion** («أجرب ← أستنتج»): the materials and steps on a `tell | kind: scene` with a small drawing of the set-up; each «أحوط» choice a `mc`/`fill` with the book's two choices plus a third plainly wrong one; the conclusion a rule card; the order of steps an `order` when a cause leads to an effect. Manual steps are not asked.
- **Classification table** («أصنف في جدول»، «أحدد نوع الخليط»، «أقارن بين … كما في الجدول»): one `sort` with the book's columns (or compared things) as bins.
- **Correct the underlined word** («أصحح ما تحته خط»): `err:` with the underlined word starred and the book's correction; its bridge names the fact the word breaks.
- **Scientific explanation** («أعطي تفسيراً علمياً»): `mc` «لِمَاذَا…؟» with the reason from the text and two common wrong reasons; or an `order` of phrase chunks building the reason (production).
- **Label a figure** («أحدد على الشكل»، «أضع المسميات»، «أملأ الفراغات على الرسم»): a drawn figure with numbered parts + `match: ١ => المخ / …`, or `mc` per part; when the figure is undescribed but its labels are a known list (factors and products), a `sort` of the labels.
- **Process order** (دورة حياة الضفدع، دورة الماء، سلسلة الأحداث، طريق النسغ): `order` of phrases with `joiner: " ← "`.
- **Concept map** (الجهاز العصبي ← الدماغ…): `sort` into the map's boxes.
- **Science unit test** (P19 adapted): the English listening forms do not apply. 9–11 questions, ~45% production: two `err` from the unit's «أصحح» style, a `sort`, an `order` of a process, `cls`, `tf` on traps, `match` of terms and definitions; reminder cards first (`k1…`, «تَذْكِرَةٌ: …»).

## Language and display

- Everything in Arabic: instructions, cards, options. No English. Addressing the child with `[[masc|fem]]`.
- Diacritics: grade 4, only where ambiguous, **and on every science term the first time a card presents it** (الْعَضُدُ، السَّاعِدُ، الزُّنَّارُ، الْمُخَيْخُ، الْبَصَلَةُ السِّيسَائِيَّةُ، الْغُضْرُوفُ، الشُّرْغُوفُ، الْمُذَابُ، الْمُذِيبُ، الْيَخْضُورُ، النُّسْغُ، الْأَوْعِيَةُ اللِّحَائِيَّةُ). In practice every unit so far is fully vocalised.
- Terms exactly as in the book, including its spelling (الزنار الكتفي، عظما الساعد، نصف متحركة، يتسارع / يتباطأ، المحميات الطبيعية، ثنائي أكسيد الكربون، الأكسجين، اليخضور، الأوبار الماصة، النسغ الناقص / الكامل).
- **The book's simplified definitions are taught as printed** (العنصر، الذرة «أصغر جزء من المادة يحمل صفات العنصر»، الطاقة المختزنة في الطعام والبطارية طاقة كامنة). A distractor is never a statement that is more precise than the book; a statement that is plainly wrong is reported, not taught.
- **Units and symbols:** the book prints `50 cm`, `90 kg`, `20 N`. Latin symbols inside an Arabic sentence break its order on screen, so inside sentences the units are written in Arabic (٥٠ سم، ٩٠ كغ، ٢٠ نيوتن); the printed form stands alone in a table cell (approved).
- **Chemical symbols** (Na، Cl، H، O، CO₂) only alone: in a table cell or a picture, never inside an Arabic sentence; the Arabic name carries the sentence (ذَرَّةُ الصُّودْيُومِ، غَازُ ثُنَائِيِّ أُكْسِيدِ الْكَرْبُونِ). An equation the book prints with `+` and an arrow becomes a table row in words («مَاءٌ وَغَازُ ثُنَائِيِّ أُكْسِيدِ الْكَرْبُونِ => يَصِيرَانِ سُكَّرًا وَغَازَ أُكْسِجِينٍ بِالضَّوْءِ وَالْيَخْضُورِ»).
- **An Arabic line ends with an Arabic word**, never a digit or a symbol («٢٠٦ عَظْمَاتٍ»، not «عدد العظام 206»).
- **Pictures may carry short Arabic labels** (parts of the skeleton, the brain, the atom; stages of a cycle), as `math-g5` does: anchor `middle`; `direction="ltr"` on every raw svg root (`04`). A label never names the answer of the question it sits on (number the parts instead).
- **Arabic word banks:** Arabic word order is freer than English, so a `wbank` of single words often has a second valid order. Use `order` with phrase chunks, or `given:` the first chunk, and check every permutation before delivery.
- Two-option «أحوط» items always get a third option (`01` §8).
- Small book errors are written correctly and reported.

## Traps specific to this subject (each gets an independent question when its unit comes, in the book's wording)

- **Skeletons:** «ليس لها هيكل عظمي» (no bones inside) is not «من دون هيكل»: the louse is in the first group of the first table and has a hard **external** skeleton in the second (the book pictures it with the snail and the starfish); the jellyfish has no skeleton at all; the whale and the ostrich have a bony one.
- **Bone counts:** 270 for a small child, 206 for an adult — not more bones in taller people (the book's «ثانياً» of lesson 3).
- **Limbs:** upper = عظم العضد، عظما الساعد، عظام الكف; lower = عظم الفخذ، عظما الساق، عظام القدم; «عظام الفخذ» in the upper limb is the book's own error to correct.
- **Girdles swapped:** الزنار الكتفي for the upper limbs, الزنار الحوضي for the lower.
- **Joints:** skull fixed; between vertebrae half-movable (not fixed, not fully movable); shoulder and knee move in all directions; the lower jaw moves.
- **Cartilage** is less hard than bone (ear, nose); it stops bones rubbing; ligaments stop them separating.
- **Muscles:** heart, stomach, intestine involuntary; skeletal muscles voluntary («اللاإرادية» in the book's sentence is the error); bending the forearm: the front upper-arm muscle contracts (shorter, thicker), the back one relaxes.
- **Potential energy** grows with mass and with height; a car going down a slope loses it; on a level road it stays the same.
- **Acceleration:** more force → more acceleration; smaller mass → more acceleration at the same force; the book counts speeding up, slowing down and turning as acceleration, and calls slowing «يتباطأ»: ask each in the book's frame only.
- **Kinetic energy** grows with speed and mass — not with size or length (the book's distractors).
- **Brain:** المخ thinks, remembers, controls sensation and movement; المخيخ balance; the third part (البصلة السيسائية) has no function in the book: never asked for one.
- **Nerves:** دماغية come from the brain and spread in the head; شوكية from the spinal cord, all the body except the head; motor nerves carry commands **from** the brain **to** the muscles.
- **Reflex:** pulling the hand from a candle or a thorn goes through the spinal cord without the brain.
- **Element vs substance:** gold is one element, water two (hydrogen + oxygen).
- **Atom:** proton positive, electron negative, neutron neutral; protons and neutrons in the nucleus, electrons around it; the atom is neutral; **losing** electrons makes it positive, gaining makes it negative (the child expects the reverse); a molecule is bigger than an atom.
- **Mixtures:** oil floats and sand settles (heterogeneous), vinegar mixes fully (homogeneous); air is homogeneous; fruit juice is a solution in the book (so homogeneous).
- **Solutions:** solvent (water, milk) vs solute (sugar, salt, chocolate); dissolving (ذوبان) not melting (انصهار); faster with stirring, heat, more solvent.
- **Reproduction:** not all animals give birth; the snake does not suckle its young; the turtle lays eggs; the frog: eggs → tadpole → young frog → adult.
- **Extinction vs reproduction** definitions swapped (التزايد / التناقص, the book's own errors).
- **The sun:** heat and light; its energy is renewable, economical, friendly to the environment, the source of most energies; the plant needs light for photosynthesis.
- **Wind:** from a temperature difference; warm air rises because it is lighter; the first stage of the water cycle is evaporation.
- **Photosynthesis:** oxygen is a **product**, not a factor (the book's «ألاحظ» picture lists it among the things around the plant); the leaves absorb carbon dioxide; the roots take water and salts, never sugars (the plant makes the sugars).
- **Respiration:** day **and** night; photosynthesis by day only; respiration absorbs oxygen and releases carbon dioxide (the reverse of photosynthesis); the plant still releases more oxygen than it uses.
- **Sap:** النسغ الناقص (water and salts) from the roots in الأوعية الخشبية; النسغ الكامل (sugars) from the leaves in الأوعية اللحائية; the root hairs are on the roots. Two growth rings (thin + thick) = one year.

## Fixed people and scenes

None registered. The book names Dima (introduction), Farah (lesson «ألعب وأتحرك»), Rayyan and Hala (dialogue in «منبه وحركة»), Karam and his mother (dialogue in «نبتتي تتغذى»): drawn only if a question needs them, then registered by proposal. Most pictures are objects and diagrams.

**Pictures:** no template fits this subject (skeleton, joints, arm muscles, brain, atom, glasses of mixtures, ramp and car, frog cycle, water cycle, sailboat and turbine). Each unit draws them as raw svg in one Python file beside the `.hud` (`science-g4-<unit>_pics.py`, the `english-g2` convention), shown for review by `check.py`. Templates proposed when a drawing recurs (likely: labelled diagram with numbered parts, cycle of stages, atom).

## Excluded, with reasons (starting set)

- Manual steps of experiments and activities (moving, touching, measuring, cutting, gluing): the result the book states is kept and asked; the doing is not.
- «أبحث أكثر», projects, models, posters, essays, stories, drawing a diagram, interviewing a doctor: manual or open writing.
- Personal questions with no fact to correct («هل سبق وتناولت أدوية؟»، measuring the family, the ruler-drop reaction game, the memory game, the balance walk): the conclusion each one leads to is kept.
- A question whose answer the text does not print (colour mixing, the sugar cube vs grains, «هل يعد الرمل خليطاً متجانساً؟», «أنا … المهاجر»، names of young animals not written in the text): nothing from memory.
- Predicting before an experiment (يطفو أم يغرق): no right answer before the test.
- An exercise on an undescribed picture whose page the user does not send.
- Opinion and «what would you do» questions (the sheep numbers decision, the future of cows).

## Engine features needed

Told to the user with this proposal; engine changes happen outside this project.

1. **No "label the figure" question** (tap or drag a label onto a part). Substitute: numbered parts in a drawn figure + `match` or `mc`.
2. **`digits` dropped from a course added through the parent panel** (`math-g5` feature 4, still in 3.3.2). Matters only if the book prints 123.
3. **No picture templates for science diagrams.** Substitute: raw svg per unit, reviewed on each screenshot.
4. **P19's listening forms are English-only in practice.** Substitute: the science unit test above (no engine change needed; Arabic speech exists, `lang: ar`).

## Notes from building (v1.1)

- **Item ids** use the lesson's first page (`11`, `15`, `23`, `26`, `30`); a unit holding several book lessons keeps all their items in one `inv:`.
- **Pictures:** units whose questions rest on text alone need no picture file (u1-2 has none). Raw svg diagrams are per-unit python files (`u1_1_pics.py`: `skeleton()` draws the human skeleton with highlighted parts, numbered markers 2–9, three-region colours). Question pictures: width 96 (76 beside a hint box); a `sort` holds about 5 short tiles; 3-bin sorts need very short labels; `sort` needs 3–10 items.
- **`err:`** the starred word must not touch the final full stop, and must be a single token («لَاإِرَادِيَّةً» written joined). A warning card (`note:`) needs both `ok:` and `no:`.
- **Word banks:** `order` with 2–3 chunks of one valid order; letters tiles for key terms.
- **Keys accepted from the book's own exercise statements or undisputed anatomy** (approved rule): skull joints fixed; vertebrae half-movable; shoulder all directions; limb muscles, hand, leg, neck voluntary; stomach, intestine, heart involuntary; skeletal muscles voluntary (the book's «اللاإرادية» is the error); vitamin D sources = sunlight + milk, eggs, fish (named in the book's question); taller adults do not have more bones (adult count 206).
- **Excluded for good reasons:** starfish (external skeleton disputed); calcium and fizzy-drink explanations, «الجلسة الصحية تحمي …», «تشكل العظام والعضلات معاً …» (answers not printed); muscle-labelling figure (page not sent); six-activity muscle table (unprinted, debatable); medicine danger question (unprinted).
- «المعي» in the book is written «الأمعاء».

## Notes from building (v1.2)

- **Production is counted over all questions of a lesson, guided ones included** (e.g. 13 independent + 3 guided = 16: 7 production = 44%). A lesson short of 40% gets an `mc` turned into `letters` on a key term (`ا ل م خ ي خ`, `ا ل ن خ ا ع`), the cheapest honest production for Arabic terms.
- **Revision unit (`u1-x`):** the worksheet lesson may hold fewer than 9 questions (6 in `u1-xl1`: only what the book prints with a derivable key); the cumulative review `u1-xlr` has 12 questions in three groups, each opening with a `k` reminder card; `cv:` points to the revision unit's own inventory lines (`49.V…`).
- **Brain picture (`u2_1_pics.py`):** side view, three parts in three colours (cerebrum pink, cerebellum green, medulla brown) with colour chips for the card; a numbered version for `match` (٣ numbers on the figure); a one-part-red version for `mc`. The book's own figure was not sent: the figure is drawn, the question («أضع المسميات») is the book's.
- **`order` with two chunks** often has a second valid order in Arabic («X من Y» / «من Y X»): use three chunks whose order is forced by direction (من … / إلى …) or use `letters`.
- **`err`:** one starred token inside the sentence (not just before the final full stop); the book's two-word underlined phrases (من النخاع الشوكي، من العضلات إلى الدماغ) are turned into a single starred word or into an `order` of chunks.
- **Nerves** (derived keys, approved rule): دماغية → الرأس; شوكية → أنحاء الجسم عدا الرأس (printed only as the options of «ثانياً»); الإكثار من المنبهات يسبب القلق والتوتر العصبي (the reason is printed, the blanks are not).
- **Excluded in u2-1:** the reaction game and the memory game (personal), the balance walk, the tube model, the touch activity, «ماذا تشبه الأعصاب؟» and the «أكمل لأحافظ» blanks that rest on undescribed pictures.

## Notes from building (v1.3)

- **Unit 2 finished (u2-2, u2-3, u2-x) and unit 3 (u3-1, u3-2, u3-x):** all 12 units of the first semester are built; no pictures were needed after u2-2 (atom with numbered markers).
- **`letters`:** 2–8 tiles only (the validator refuses 9): use «مغناطيس» with the prompt «الْ___», never «المغناطيس»; avoid hamza on a carrier («الضوئية»).
- **3-bin `sort`:** a bin with long tiles overflows 390x844 (u2-3 q11 with 3 bins and 7 long items): use short labels and one to three short tiles per bin.
- **Inventory coverage:** every key-words line (`<page>.0.1`) goes into the first card's `cv`; a «هل تعلم» fact with no question (e.g. الدودو) becomes a card row plus `cv`; a true/false line of «أختبر» that is covered by a related question may be added to that question's `cv`.
- **Derived keys used (reported each time):** air/orange juice homogeneous; oil with vinegar heterogeneous; separation of fruit salad/pasta/pins; birds/cows/turtles reproduction; tiger cubs suckle, snake does not; chess trains thinking and memory (the brain); the atom is neutral when it neither lost nor gained electrons; smelling a rose and thinking belong to the cerebrum, walking on a rope to the cerebellum; living animals (الكنار، النعامة، الزرافة) are «غير منقرضة»; the endangered list is the one printed in lesson 2's «ثالثاً».
- **Excluded in unit 3 / worksheets:** animal-young matching and the maze (pictures undescribed, young names unprinted), cat-picture ordering, wind-form pictures, the water-cycle diagram positions (replaced by the printed order of stages), pollination picture, the experiment steps of the water cycle, essays/stories/projects/«أبحث أكثر», the sheep-numbers decision question, «الخلايا الشمسية تولّد طاقة حركية» (key unprinted and arguable).
- **Worksheet unit shape confirmed:** `<uid>l1` (cards `r1…` + 9 questions) then `<uid>lr` (3 `k` cards, 4 hand-picked items each, ~60% production); the `V` inventory lines cover the review.

## Notes from building (v1.4, semester 2)

- **u4-1** (photosynthesis, respiration, sap): 3 lessons + test, 9 concepts, 37 lesson questions + 11 test questions, no pictures; production 43–45%.
- **`err` and a second valid fix:** before delivery, try every other word of an `err` sentence as the one to change. A verb with an opposite (يطرح / يمتص), a subject with a twin (النسغ الناقص / الكامل), a time word next to «فقط» (نهاراً … فقط), or a second true object (الضوء / الأكسجين after «يحتاج») each made a second valid correction in the first draft (five items). Fix by fixing the rest of the sentence with content («يَمْتَصُّ … الْأُكْسِجِينَ، وَيَطْرَحُ *الْأُكْسِجِينَ*», «يَنْتَقِلُ الْمَاءُ وَالْأَمْلَاحُ فِي الْأَوْعِيَةِ *اللِّحَائِيَّةِ*»), or turn it into an `mc`.
- **A multi-word correction** is accepted by `err` (one starred token → «ثُنَائِيِّ أُكْسِيدِ الْكَرْبُونِ»); write it in the case the sentence needs.
- **Hamza on alef** (أ) in `letters` works (أ و ر ا ق، أ ك س ج ي ن، أ و ب ا ر).
- **A book exercise that is true in a later lesson's frame** («تطرح النباتات نهاراً غاز ثنائي أكسيد الكربون» is the error in lesson 1, but respiration does it by day in lesson 2): ask it inside its own process («فِي عَمَلِيَّةِ التَّرْكِيبِ الضَّوْئِيِّ تَطْرَحُ …»). Likewise «المسام في ساق النبات» (the book also says the pores are all over the surface): asked as «وَبِخَاصَّةٍ عَلَى الْ___» → الأوراق.
- **Derived keys used in u4-1 (reported):** the leaf takes the light (from lesson 3's «الورقة ← التركيب الضوئي»); the candle went out because the plant released carbon dioxide, which does not help burning; no photosynthesis at night because light is one of its factors; oxygen's use = the living things breathe it; green spaces raise the oxygen; photosynthesis matters because it makes oxygen and food; water level fell because the root hairs absorbed the water; a ten-ring section (5 thin + 5 thick) = 5 years (the book's own figure is undescribed).
- **Excluded in u4-1:** the tape experiment's result (unprinted), the food table (answers unprinted), tree-planting, forest-cutting and city questions (opinion), «أبحث أكثر» (both), the potato-sap picture (undescribed), drawing the sap paths.

## Notes from building (v1.5, semester 2 finished)

- **All 9 semester-2 units built** (u4-1 … u6-x); the course now has 21 units. No pictures were needed in semester 2.
- **A one-book-lesson unit** (u5-2 قوة الطفو) is one Hudhud lesson of three concepts (13 questions) + test: two thin lessons would have been padding.
- **`rc:` must point to a card in the same lesson** (the validator refuses `rc: t3` from lesson 2); give the card a row that carries the evidence instead.
- **More `err` second fixes met:** a purpose clause («لِنَحُدَّ مِنَ التَّلَوُّثِ» → «لِنَزِيدَ»), a heading word («إِجْرَاءَاتِ الْحَدِّ» → «زِيَادَةِ»), a subject with a twin (الحجر → الفلين makes «يطفو» true). Use an `mc`/`fill` for such items, or an `err` whose other words are plain facts.
- **Worksheet true/false lists** (ورقة عمل ٦ أولاً): one `sort` with bins «صَحِيحٌ / غَلَطٌ» and short tiles covers all five lines as production.
- **Conflicts with semester 1 avoided:** S1 teaches food and battery energy as «كامنة»; S2 calls fuel and wood energy «كيميائية». A distractor is never «كامنة» where S2's key is «كيميائية» (u6-1 q20 uses «صوتية / مغناطيسية»).
- **Derived keys used in semester 2 (reported per unit):** physical changes from the tick list (dissolving sugar, melting ice cream…); mould, rust, fireworks, cooking chemical; the sandstone is sedimentary; granite counters (coloured, strong, beautiful); basalt statue (hard; sandstone weathers); lake: 15 cm in 5 years, about 33 years to fill 100 cm; the sedimentary rock from the model; soil anchors plants and gives water and salts; glass sinks, wood and footballs float; sea swimming easier (salty, denser); the gas stove stops because gas runs out; the sun does not run out; oil, gas and coal non-renewable; wind turbines → electric → light; a waterfall turbine kinetic → electric; light → chemical in photosynthesis; the camel's water store suits the dry desert; elodea cannot live out of water; البلان's spines reduce water loss.
- **Excluded in semester 2 (reasons in each unit file):** «الكهرباء» in the source table (not a primary source, either answer arguable); «الحجر الكلسي» (not in the book); the solar-panel lamp chain and «نستخدم في التدفئة الطاقة …» (more than one answer); every «لماذا» whose reason the book does not print (roots of elodea and cypress, the fish's shape, pine trees for bare land, water pollution's effects, fossils absent from igneous rock, flint); research, projects, open lists and drawings.

## Change log

- **1.0** (1 Nov 2026): first version, from the whole first-semester text (`texts/science-g4/s1-book.md`) and its contents table; approved by the user: topic grouping (12 units), the introduction built as `u0`, Eastern digits, Arabic units inside sentences, obvious keys the book does not print, semester 2 in the same course.
- **1.1** (2 Nov 2026): notes from building u0, u1-1, u1-2 (ids, pictures, layout limits, `err`/warning syntax, accepted keys, exclusions); lesson map unchanged.
- **1.2** (2 Nov 2026): notes from building u1-3, u1-x, u2-1 (production counting, revision unit shape, brain picture, `order`/`err` limits, nerve keys); lesson map unchanged.
- **1.3** (2 Nov 2026): notes from building u2-2, u2-3, u2-x, u3-1, u3-2, u3-x (all 12 units done): `letters`/`sort` limits, coverage habits, derived keys used, unit-3 exclusions; lesson map unchanged.
- **1.4** (9 Nov 2026): semester 2 begins (u4-1): its text saved as `s2-book.md`; the lesson map gets units 4–6 by the same topic grouping (9 units); the header's `source` names both semesters; three trap groups (photosynthesis, respiration, sap); notes on `err` second fixes, multi-word corrections, hamza in `letters`, exercises true in a later lesson's frame, u4-1 derived keys and exclusions.
- **1.5** (9 Nov 2026): semester 2 finished (u4-2 … u6-x): lesson map marked built with final lesson counts; notes on single-lesson units, same-lesson `rc:`, further `err` second fixes, true/false sorts, semester-1 vs 2 energy names, derived keys and exclusions.
