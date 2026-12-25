# Subject style: Science, grade 6 (`science-g6`)

> أسلوب مادة العلوم للصف السادس وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط، والفخاخ، ومعالجة أخطاء الكتاب العلمية، والمستبعَد، وحدود المحرّك.
> المصدر كتابا الفصلين مفرَّغين بالطريقة «أ» في Drive (`science-g6-s1-book.txt`، ص ١–١٢٠؛ و`science-g6-s2-book.txt`، ص ١–١٣٢؛ بالتشكيل والصور موصوفة). الفصل الثاني له قسم خاص قبل «Engine features needed». الكتاب قائم على تجارب تنتهي بعبارات «أختار الإجابة الصحيحة» ثم «أستنتج»؛ فالمفهوم يُبنى من «أستنتج»، ونتائج التجربة أسئلة.
> فيه مواضع علمية خاطئة أو مختلف فيها، ولها قسم خاص اعتمده المستخدم.

**Version 1.2** · 24 Dec 2026 · 1.2 adds the second semester (19 units, approved by the user); 1.0 approved by the user the same day («ابدأ»): the 16-unit grouping, the treatment of the book's scientific errors and the scissors as written here. All 16 units were then built without stopping («اكمل المادة وحدة وحدة حتى الانتهاء»); 1.1 adds the building notes

This file is for this subject only. General rules: `01`, `03`, `04`. Closest precedents: `science-g4` and `science-g5` (same series: topic grouping, experiment → conclusion, unit test, worksheet unit) and `science-g3` (same kind of source text, treatment of the book's errors, derived keys). Their patterns and checker notes are reused here unless this file says otherwise.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "science-g6", "subject": "science", "grade": 6, "title": "العلوم", "source": "كتاب العلوم، الصف السادس الأساسي (المركز الوطني لتطوير المناهج التربوية، ٢٠٢٥–٢٠٢٦): الفصل الأول، الوحدات ١–٤ (ص ٤–١١٩)؛ والفصل الثاني، الوحدات ١–٥ (ص ٤–١٣٠)."}
```

- No `digits` field: Eastern digits (١٢٣) everywhere (engine 3.3.3 drops the field from a course added through the parent panel).
- Lesson source `science-g6-<unit>.hud`; delivered `deliver/science-g6-<unit>.hudhud.json`.
- The second semester joins this course as units u5–u9, `order` from 5010 on; the header's `source` names both semesters.

## Lesson map (approved)

The book: «كيف أصبح عالماً؟» (pp. 4–6), then four units, 17 lessons of 1–2 periods (3–10 pages), each unit closed by a worksheet and projects. Book lessons are grouped by topic, in book order, into Hudhud units of 1–3 book lessons; each gives Hudhud lessons by concept, never splitting one. Each unit ends with a unit test (`<uid>lt`); each worksheet is a revision unit ending with a cumulative review (`<uid>lr`).

- Unit id `u<book unit>-<group>`; the worksheet unit `u<book unit>-x`; the introduction `u0`. Lesson ids `u1-1l1`…, `u1-1lt`, `u1-xl1`, `u1-xlr`.
- `order` = 1000 × book unit + 10 × group; the worksheet 1000 × unit + 900; `u0` = 100.
- `label` = «الْوَحْدَةُ الْأُولَى: الدَّرْسُ الْأَوَّلُ» / «الدَّرْسَانِ ٤–٥» / «الدُّرُوسُ ٢–٤»; worksheet «الْوَحْدَةُ الْأُولَى: وَرَقَةُ الْعَمَلِ». `title` = the book lessons' names as printed, joined by «، ».

| Unit id | order | Book lessons (as printed) | Pages | Hudhud lessons (estimate) |
|---|---|---|---|---|
| u0 | 100 | كيف أصبح عالماً؟ | ٤–٦ | built as 2 (asking, expecting and the six steps; planning, recording and understanding), no unit test |
| u1-1 | 1010 | الوحدة الأولى ١ العلاقات بين الأحياء | ٨–١٤ | 2 (predation and parasitism; mutualism and saprophytes) + test |
| u1-2 | 1020 | ٢ لغز الطبيعة · ٣ النظام البيئي · ٤ تأثير الإنسان في النظام البيئي | ١٥–٢٦ | 3 (food chain and web; the ecosystem and its balance; the human's effect) + test |
| u1-x | 1900 | ورقة عمل ١ (والمشروع: مستبعد) | ٢٧–٢٨ | 1 + cumulative review |
| u2-1 | 2010 | الوحدة الثانية ١ القوى في الطبيعة | ٣٠–٣٩ | 4 (contact and non-contact; balanced and unbalanced; the four elements and the spring scale; the resultant) + test |
| u2-2 | 2020 | ٢ تساعدنا أو تعيقنا | ٤٠–٤٨ | 3 (friction, its direction and the pressing force; the materials, and air resistance; useful and harmful friction) + test |
| u2-3 | 2030 | ٣ أخلص في عملي | ٤٩–٥٢ | 2 (when a force does work; calculating work and force) + test |
| u2-x | 2900 | ورقة عمل ٢ (والمشروع: مستبعد) | ٥٣–٥٤ | 1 + cumulative review |
| u3-1 | 3010 | الوحدة الثالثة ١ الإطراح · ٢ صحة جهاز البول · ٣ الإطراح لدى الفقاريات | ٥٦–٦٩ | 4 (excretion and the parts of the urinary system; the kidney and the path of urine; its diseases and health; the vertebrates) + test |
| u3-2 | 3020 | ٤ ردائي الواقي · ٥ صحة ردائي الواقي | ٧٠–٧٩ | 3 (the fingerprint, the skin and its two layers; its functions; its diseases and care) + test |
| u3-x | 3900 | ورقة عمل ٣ (والمشروعان: مستبعدان) | ٨٠–٨٣ | 1 + cumulative review |
| u4-1 | 4010 | الوحدة الرابعة ١ السطح المائل | ٨٥–٩٢ | 2 (the inclined plane; the wedge and the screw) + test |
| u4-2 | 4020 | ٢ الرافعة | ٩٣–٩٩ | 2 (the lever and its parts; the three kinds) + test |
| u4-3 | 4030 | ٣ البكرة وأنواعها | ١٠٠–١٠٧ | 2 (the pulley and the fixed one; the movable one and comparing them) + test |
| u4-4 | 4040 | ٤ العجلة والمحور · ٥ أجدادي العظماء | ١٠٨–١١٨ | 3 (the wheel and axle; the compound machine; the six simple machines around us) + test |
| u4-x | 4900 | ورقة عمل ٤ (والمشروع: مستبعد) | ١١٩–١٢٠ | 1 + cumulative review |

16 Hudhud units, 51 lessons: 36 lessons, 11 tests, 4 cumulative reviews. Not a unit: the cover, contents and teacher page (pp. 1–3), the unit openers (pp. 7, 29, 55, 84; their «لنتعلّم» lines go into the unit guides).

## Source and inventory

- **The text:** `science-g6-s1-book.txt` in the subject's Drive folder (`1fyB3n406_FZtUG9eMin4oWxC6Xt0ulwS`) with `science-g6-s1-map.txt`. Sent to the user as `grade-6/science-s1.md` for the tutor skill; not in the skill on 24 Dec 2026, so build from Drive. Pages separated by 73 `=` with the printed number; `#` a unit, `##` a lesson; pictures in `[ ]`; the book's errors at the end. No page is flagged for its picture.
- **What an item is:** each key word; each «أستنتج» line; each choice line of «أقارن النتائج، ثم أختار الإجابة الصحيحة»; each «هل تعلم» / «إضاءة» / «أضيف إلى معلوماتي» fact; each item of «نشاط» and «أختبر معلوماتي»; each caption or bubble a question rests on; each worksheet item. «تعلّمت» repeats the conclusions: its lines are covered by the concept cards, not asked twice.
- **Item id** `<page>.<box><n>.<item>` with the item's own page (the converter adds `p`): `0` key words · `S` opening story, bubble or card · `A` ألاحظ · `E` أجرّب (choice lines) · `C` أستنتج · `F` أفكّر / أتفكّر · `K` هل تعلم / إضاءة / أضيف · `T` نشاط · `O` أتواصل شفويّاً · `L` تعلّمت · `R` أبحث أكثر · `Q` أختبر معلوماتي (Q1 = أولاً) · `W` worksheet (W1 = أولاً) · `P` project · `V` added lines of a cumulative review. Examples: `31.E1.3`, `36.C1.1`, `52.Q2.1`, `119.W4.1`.
- **Question reference:** `@src ص ٣١، القوى في الطبيعة، أجرّب` · `@src ص ٥٢، أخلص في عملي، أختبر معلوماتي ثانياً` · `@src ص ١١٩، ورقة عمل ٤، رابعاً`.
- **Keys (the approved rule of `science-g3`/`g4`/`g5`):** a key is used only when it is printed, forced by the printed words or a described picture, or a direct application of the lesson's own rule that no teacher could argue. The card shows the line it rests on, and the unit report lists every derived key. Anything debatable is excluded with its reason.

## Usual unit structure

1. **Guide card:** «مَاذَا سَنَتَعَلَّمُ؟» with an explanation of the unit's ideas, one table of terms, one warning.
2. **Each «أستنتج» is a concept:** `tell` (at most two sentences and a `row:` table) → `show` on a case **not** asked → a guided question → independent ones in the book's order.
3. **Experiment and its chosen results:** a `tell | kind: scene` with the materials and steps in one or two lines (no manual step is asked); each result line a `fill`/`mc` with the book's two choices and a third plainly wrong one; a cause and its effect an `order` of chunks («كُلَّمَا… / زَادَتْ…»).
4. **Fill from a box of words** (pp. 35, 46, 88, 90, 109, 110) → `fill`, or `match` of term and definition; `letters` on the term.
5. **Classification table** (contact / non-contact p. 32; parts of the urinary system in animals p. 68; البشرة / الأدمة p. 72; the lever kinds p. 99) → `sort`, at most three bins with short tiles.
6. **Process or path** (food chain; path of urine p. 61; research steps p. 4) → `order` with `joiner: " ← "`.
7. **Calculation problem** (work, force, resultant, movable pulley) → `show` with other numbers, a guided `num`, then `num` with the book's own numbers; counts as production.
8. **«أعطي تفسيراً علمياً»** → `mc` «لِمَاذَا…؟» with the reason and two wrong ones, or an `order` of reason chunks.
9. **«✓ أو ✗ ثم أصحّح»** → `tf` for a true line; `err` for a false line with one wrong word and one possible correction (try every other word first), otherwise `mc`.
10. **Figure to label** (urinary system, skin, lever, pulley) → our own drawing with numbered parts + `match` or `mc`.
11. **Reading a bar chart** (p. 119) → the chart redrawn, `mc` per column.
12. **Letter puzzles and crosswords** (pp. 60, 107, 112) → each clue one `letters` or `fill`; the grid itself is not used.
13. **Unit test** as in `science-g4`: reminder cards `k1…`, 9–11 questions, about 45% production (`order`, `sort`, `match`, `letters`, one `err`, `tf` on traps). **Worksheet unit:** `<uid>l1` (cards `r1…` + the worksheet items with a key; may hold fewer than 9), then `<uid>lr` (about 12 items in groups, each opened by a `k` card).

**Production** 40%+ aimed at, never under 20%.

## Language and display

- Everything in Arabic; the child addressed with `[[masc|fem]]`; the book's first-person experiment lines stay first person in cards.
- **Full diacritics**, as in `science-g4` and `g5` and as the book itself prints.
- Terms as printed: الافتراس، التطفّل، التقايض، الطفيليّ، المضيف؛ الشبكة الغذائيّة؛ قوى التماسّ / عدم التماسّ، ردّ الفعل، الحالة الحركيّة، نقطة التأثير، الحامل، الجهة، الشدّة، محصّلة القوى، الربيعة، استطالة النابض؛ الإطراح، الحالب، المثانة، القناة البوليّة (الإحليل)، المقذرة، البشرة، الأدمة، المسامات، حبّة حلب (اللِّشمانيا)؛ الإسفين (الوتد)، المرتكز، المقاومة، ذراع القوّة / المقاومة، العجلة والمحور، الآلة المركّبة. «الرميّة» is printed with two vowellings; the game writes «الرِّمِّيَّةُ» throughout (the correct one).
- **Units:** in sentences the Arabic names (٤٠ نْيُوتُن، ٢٠ مِتْرًا، ٨٠٠ جُول); the symbols N, m, J and the laws W = F × d and w = w₁ + w₂ stand alone in a table cell or a picture, never inside an Arabic sentence. The law in words: «الْعَمَلُ = الْمَسَافَةُ الْمَقْطُوعَةُ × شِدَّةُ الْقُوَّةِ».
- Magnet poles N and S only in pictures. An Arabic line ends with an Arabic word, never a digit or a symbol.
- Small language and printing errors are written correctly and reported (the list at the end of the book file).
- Two-option «أختار» items always get a third option (`01` §8).

## The book's scientific errors and disputed statements (approved)

Principle, from the user's decisions in `science-g3` (15 Dec) and `social-g5` (24 Dec): **a wrong statement is neither taught nor asked, no distractor or question touches it, and it is reported to the parent in the unit report.**

**1. Left out, or replaced by what the book itself prints correctly**

| Page | In the book | Proposal |
|---|---|---|
| ٥ | what we **measure** is called «المتغيّر المستقلّ», the same name as what we change | what I change = «المتغيّر المستقلّ», what I keep = «متغيّرات التحكّم»; the measured one is named only by its content («كمّيّة السكّر»); no question on its name |
| ٥ | evaporating a liquid makes the solids in it «ستتلاشى» | left out; p. 6 is taught: the sugar **remains** after evaporation and is weighed |
| ٩ | the pitcher plant «يُطبق» on its prey (that is the flytrap; the pitcher's prey falls in) | taught: a predatory plant that feeds on insects and worms; the closing is left out |
| ٤٥، ٤٧ | the contact area is a factor of friction, from two sheets of paper falling in air | taught as what the experiment shows: a larger surface meets more **air resistance** (it also explains pp. 39, 45, 48: the parachute, the fish, the birds). «مساحة سطح التماسّ» is not taught as a factor of friction between two solids; three factors are asked: the pressing force, the body's material, the surface's material |
| ٥٣ | what moves the ball for the player: الاحتكاك / السحب / الشدّ (none is right) | options rebuilt with «القوّة العضليّة» (printed on p. 32 for the same picture) |
| ٧٧، ٧٩ | skin fungi live «على الخلايا الحيّة» (they live on the dead outer layer) | taught: they cause skin inflammation and spread by touch and the patient's things; «الخلايا الحيّة» is left out |
| ٧٩ | head lice result from neglecting the hair's cleanliness | taught: they spread from a person who has them, by contact and sharing personal things; the cleanliness cause is left out (it is not true, and it shames a child who has them) |
| ٩٩ | the fishing rod is a lever of the first kind (it is the third) | not asked |
| ١١٤ | the upper arm of the nail clipper is a lever of the first kind | the kind is not asked; «فِيهِ أَكْثَرُ مِنْ رَافِعَةٍ» and the wedge are |
| ١١٩ | the hinge of a cupboard door is a wheel and axle | not asked |

**2. The scissors (pp. 96, 99 a lever; p. 117 a compound machine).** Both are kept, without a contradiction on screen: in u4-2 they show the **place of the fulcrum** (first kind); in u4-4 they are compound **because** they join two levers with two wedge-like edges. No question or option calls them «آلة بسيطة».

**3. Taught in the book's frame, never contradicted by a distractor**
- The surface's push = «ردّ الفعل» and the car's weight = «الفعل» (p. 34); never explained as Newton's third law.
- The bird that cleans the crocodile's teeth, and mutualism in which neither can do without the other (pp. 11–12).
- **Reptiles have no bladder** (pp. 67–69): true of snakes and crocodiles, while turtles and most lizards have one. Asked only as the book's comparison of its five figures («فِي أَشْكَالِ الدَّرْسِ»); the lizard «الضبّ» of p. 68 is not asked. Reported.
- The kidney's «القشرة» (outer cover) beside «المنطقة القشريّة»: only the two regions, القشريّة and اللبّيّة, are asked.
- The lever works «بتغيير اتجاه القوّة» (p. 95): asked of the ruler and the first kind only.
- The sandfly «أنتقل قفزاً» (p. 76): asked on its night activity and the disease it carries, not on how it moves.

## Traps specific to this subject (each gets an independent question when its unit comes)

- **Research (pp. 4–6):** the order أطرح الأسئلة ← أتوقّع ← أخطّط ← ألاحظ ← أسجّل النتائج ← أفهم النتائج; the kind of drink changes, its amount and the way of heating stay the same; the best way to record is a table.
- **Relations (pp. 8–14):** predation (predator and prey) / parasitism (one gains, the host is harmed) / mutualism (both gain) / saprophytes (feed on the dead). Hyena and gazelle in the story = saprophytic, tiger and gazelle = predation. Fleas and lice = external parasites, the ascaris worm = internal. A plant can be a predator.
- **Chain and web (pp. 15–19):** the arrow goes from the eaten to the eater (the way of the energy); a chain starts with a plant or algae; a web = overlapping chains, because most animals have more than one food. Without algae even the shark is affected.
- **Ecosystem (pp. 20–22):** living things **and** non-living components; no environment is fully independent. The tent, sand, water and air are non-living, the tree is living.
- **The human's effect (pp. 23–26):** negative **or** positive; laws and sorting waste are positive.
- **Forces (pp. 30–39):** magnet and gravity without contact; friction, muscular force, buoyancy with contact. **Balanced does not mean at rest:** a car at constant speed on a straight level road is under balanced forces; slowing or turning = unbalanced. Bouncing a ball with the head = unbalanced. Force also changes a body's **shape**.
- **Elements of a force:** نقطة التأثير، الحامل، الجهة، الشدّة — الحامل (the line) is not الجهة (the way along it). The spring scale measures the intensity, in newtons. Same line, same direction → **add** (٢ + ٣ = ٥), neither subtract nor take the larger.
- **Friction (pp. 40–48):** always against the motion; pressing more → more friction → less speed; the rubber ball stops before the glass one; least on glass, most on the felt. The body slows until it stops when the push is **smaller** than the friction. Oil and grease reduce it, chains on snow increase it.
- **Work (pp. 49–53):** no movement, no work, however hard the push; more force or distance → more work (direct). Numbers: ٤٠ × ٢٠ = ٨٠٠; ٥٠ ÷ ١٠ = ٥ (divide, not multiply); ١٥٠٠ × ٨ = ١٢٠٠٠.
- **Urinary system (pp. 56–63):** ureters (kidney → bladder) vs urethra (bladder → outside); the bladder collects, the kidney purifies; the renal **artery** brings the blood in, the renal **vein** takes the clean blood out to the inferior vena cava. The cleaned blood goes back to circulation, the urine to the ureters.
- **Its health (pp. 64–66):** holding urine and drinking little water harm it; too much protein is to avoid, vegetables are not. Stones: strong pain with burning; inflammation: blood with the urine.
- **Vertebrates (pp. 67–69):** frogs have a bladder **and** a cloaca; birds a cloaca and no bladder; fish a bladder and no cloaca; only mammals have the urethra in the figures. Kidneys and ureters are common to all.
- **Skin (pp. 70–75):** the largest organ; البشرة = dead surface cells + a living basal layer + nerve endings + pigment cells; الأدمة = vessels, sweat glands, oil glands, sensory bodies. Sweat glands are in the dermis though the pores are on the surface. Activating the circulation is not one of its functions. Sweat cools the body by evaporating.
- **Skin diseases (pp. 76–79):** lice: nits stuck to the hair; leishmania («حبّة حلب»): carried by the sandfly; scabies: furrows, itching at night between the fingers; fungi: spread by touch.
- **Inclined plane (pp. 85–92):** less effort but a **longer** distance; steeper → more effort. The force goes on the wedge's **thick** end. The screw has spiral teeth and is turned; a lamp's base is a screw, the needle and the chisel are wedges.
- **Lever (pp. 93–99):** the kind is named by what is **in the middle**: ١ المرتكز (scissors, balance, seesaw, pincers), ٢ المقاومة (wheelbarrow, nutcracker), ٣ القوّة (stapler, ice tongs). ذراع القوّة and ذراع المقاومة are both measured from the fulcrum.
- **Pulley (pp. 100–107):** fixed: changes the direction, does **not** save effort, force = weight; movable: does not change the direction, saves effort, **half** the weight (٤٠ → ٢٠، ٦٠ → ٣٠). The flagpole and the well have fixed pulleys. The pulley's axis does not move with the load in the fixed one.
- **Wheel and axle (pp. 108–112):** fixed together and turn together; the larger part is the wheel; a larger wheel → more force on the axle, so the truck's big steering wheel is easier. They ease motion, transport **and** work, not motion only.
- **Compound machine (pp. 113–118):** two simple machines or more; it saves time and effort, it does not increase the amount of work. The screwdriver is three machines by its use: turning a screw = wheel and axle, splitting wood = wedge, lifting a lid = lever.

## Fixed people and scenes

None registered. The book's people (مجد, his mother and the doctor; حلا and her teacher; ريم) are text only; no person is drawn.

**Pictures:** raw svg from one `pics.py`, only where the picture is the evidence; a figure used in a question has a numbered twin without the names. Planned: a food web of our own with names; the force arrow and its four elements; the spring scale at ٢ and ٥; arrows on a sliding body and on the parachute; the urinary system; the kidney's section; the skin's section; the inclined and the vertical way to the lorry; the wedge; the lever and its two arms; the three kinds side by side; the fixed and the movable pulley; the wheel and axle; the chart of p. 119.

## Excluded, with reasons (starting set)

- **Manual, oral or open:** the steps of the experiments, drawing (pp. 22, 39 رابعاً, 53 خامساً, 63 خامساً), stories, leaflets, projects, «أبحث أكثر», «أعطي مثالاً من بيئتي», the questionnaire about oneself (p. 26; its behaviours are sorted instead), the proposed law (p. 27), the self-assessment table (p. 81), steps 9–10 of the ladder (p. 80).
- **No key, or more than one:** the empty web of p. 18 (it matches no three chains); the clock of p. 27 (its pairs are asked without the clock: fox–rabbit, bird–fish, worm–apple); the card-pollution results (p. 24); living with one kidney (p. 58); the lower right kidney, and the blood's colour in the vessels (p. 63: the drawing's blue is a convention); more urine in winter (p. 62); the gills' use (p. 69); where sweat glands are most (pp. 73, 80); the direction of the force «المؤثّرة في الكتاب» (p. 94: weight or lift); the shopping cart, the oars, the broom, the bottle opener and the selfie stick (pp. 97–99); the curtain and the crane (p. 104); «من أجزاء البكرة عدا» (p. 106: the rope is labelled on the figure of p. 100); the rod's reel as a fixed pulley (p. 107); the cotton-candy machine (p. 111); «القلاووظ» and the windscreen wiper (p. 117: not in the lessons).
- **Reasons the book does not print** for the medicines and sport (p. 66): kept only as a behaviour to sort («اسْتِشَارَةُ الطَّبِيبِ قَبْلَ الدَّوَاءِ»).
- **p. 65:** the drinks tile is shortened to the fizzy ones.

**Derived keys to use (reported per unit):** buoyancy, friction and muscular force = contact (p. 32); the pitcher plant as producer and consumer (p. 14); hawks increase → their prey decreases (p. 18); insects killed → those that eat them suffer (p. 19); the overloaded ship's weight exceeds the buoyancy, and the Earth's gravity keeps the satellite in orbit (p. 39); oil, wings and the boat on sand (p. 48); a book on a table under two balanced forces, and more friction on grass than on snow (p. 53); carbon dioxide and water vapour from breathing (p. 56, printed in the `science-g5` book); the elastic bladder widens as urine collects (p. 63); less urine in summer because of sweat (p. 80); no bladder makes the bird lighter (p. 69); the first and second kinds of p. 97; the six machines of p. 113; the bicycle, the tap handle and the crane (p. 117); the columns of p. 119 (١ fixed, ٢ movable).

## Building notes (1.1, first semester complete)

**Totals:** 16 units, 51 lessons, 556 questions (guided ones included), 729 inventory items, 98 of them excluded with their reasons. Questions per unit: u0 24 · u1-1 33 · u1-2 43 · u1-x 19 · u2-1 53 · u2-2 44 · u2-3 31 · u2-x 21 · u3-1 54 · u3-2 45 · u3-x 20 · u4-1 35 · u4-2 34 · u4-3 34 · u4-4 45 · u4-x 21. Every key accepted by the engine, every question fits the phone screen.

- **Production** by the checker: 40–56% in every lesson but u2-1l4 and u2-3l2 (36%) and u4-3l1 (38%). The checker counts only `order`, `letters`, `sort`, `wbank` and `seq`; the `num` questions of these three lessons are not counted. Aim at 5 of 12 questions, 6 of 13, 4 of 9.
- **Worksheet lessons** hold fewer than 9 independent questions (5, 7, 6, 8): only the items with a key.
- **Format limits met:** a `num` answer has at most 4 digits (the ١٢٠٠٠ of p. 53 is an `mc`); a guided `mc` with a picture has room for a one-line prompt and a one-line hint only; pictures about 190 px high at most; a three-bin `sort` needs very short tiles; `err` marks one whole word that touches no punctuation, and no other word may repair the sentence (turned into `tf` or `letters` otherwise).
- **Figures drawn** (`pics.py`; `_n` = numbered twin): the bars of u0, three food webs, the elements of a force, two spring scales, the forces on a car, a box on the ground, a sliding body, the parachute, the urinary system, the kidney, the skin, the ramp, the wedge, the lever, the three kinds side by side, the two pulleys, the wheel and axle, the chart of p. 119.
- **Further exclusions:** the clothes peg (p. 99: the force's place changes between opening and closing it); the tractor's wheels (p. 111: no printed answer, and the lesson's rule does not explain them); the shaver, the tape cutter and the grater (p. 115: no printed classification); the kinds of the nail clipper's levers as printed on its picture (p. 114).
- **Further derived keys (reported):** screws have many shapes to suit different uses (pp. 91, 119); the arm as a lever, by the elbow (pp. 99, 116); the front teeth as a wedge (p. 116); the bicycle's wheels, brake lever and seat bolt (p. 117); the parts of the hammer that pulls a nail (p. 95).
- **Kept in the text with care:** the wheelbarrow is a lever in u4-2 and the worked example of a compound machine in u4-4 (lever and wheel), like the scissors.

## Second semester (1.2, approved 24 Dec 2026)

**The user's decisions:** the grouping below; the first-semester principle for the book's scientific errors; **only a part of the book's fourth unit** (reproduction); the first unit (u5-1) delivered, then a stop for the user's review.

**Numbering:** the book counts its units from 1 again, so book unit N of the second semester is Hudhud unit `u<N+4>`. `order` = 1000 × (N+4) + 10 × group; the worksheet + 900. `label` = «الْفَصْلُ الثَّانِي، الْوَحْدَةُ الْأُولَى: الدَّرْسُ ١».

| Unit id | order | Book lessons | Pages | Hudhud lessons (estimate) |
|---|---|---|---|---|
| u5-1 | 5010 | الأولى ١ أسرار أرضنا | ٥–١٠ | **built:** 2 (what an earthquake is, animals; its effects, tsunami, volcano) + test |
| u5-2 | 5020 | ٢ فضاؤنا الجميل · ٣ شمس وأرض وقمر | ١١–٢٢ | 3 (meteorite and shooting star; eclipses; their effect on living things) + test |
| u5-3 | 5030 | ٤ رحلة عبر الزمن | ٢٣–٢٧ | 2 (the eras and the time line; fossils and the crust's slow movements) + test |
| u5-x | 5900 | ورقة عمل ١ | ٢٨–٢٩ | 1 + cumulative review |
| u6-1 | 6010 | الثانية ١ بسيط .... مركّب | ٣٢–٣٨ | 2 + test |
| u6-2 | 6020 | ٢ ثابتة لا تتغيّر | ٣٩–٤٦ | 3 (physical change; chemical change; conservation of mass) + test |
| u6-3 | 6030 | ٣ ظواهر مدهشة | ٤٧–٥١ | 2 (electric force; lightning, thunder, thunderbolt) + test |
| u6-4 | 6040 | ٤ ساكن ومتحرّك | ٥٢–٦٠ | 3–4 (reference body; average and instant speed; the graph; forces on speed) + test |
| u6-x | 6900 | ورقة عمل ٢ | ٦١–٦٢ | 1 + cumulative review |
| u7-1 | 7010 | الثالثة ١ نبتتي تتكاثر | ٦٥–٧١ | 2 + test |
| u7-2 | 7020 | ٢ حياة نبتتي | ٧٢–٧٨ | 2 + test |
| u7-3 | 7030 | ٣ ثروتي الخضراء | ٧٩–٨٣ | 2 + test |
| u7-x | 7900 | ورقة عمل ٣ | ٨٤–٨٥ | 1 + cumulative review |
| u8-1 | 8010 | الرابعة ١–٢، a part | ٨٨–٨٩، ٩٤–٩٩ | 2 (what reproduction is, the pregnant mother's health, breastfeeding; thalassemia) + test |
| u8-2 | 8020 | ٤ التكاثر لدى الفقاريات | ١٠٦–١١١ | 2 + test |
| u8-x | 8900 | ورقة عمل ٤، the items of the built part | ١١٢ | 1 + cumulative review (or merged into u8-2 if too few) |
| u9-1 | 9010 | الخامسة ١ غاز في الهواء | ١١٦–١٢١ | 2 + test |
| u9-2 | 9020 | ٢ دورة الآزوت | ١٢٢–١٢٩ | 2 + test |
| u9-x | 9900 | ورقة عمل ٥ | ١٣٠ | 1 + cumulative review |

**Left out of the fourth unit by the user's decision** (reason in the inventory: «قَرَارُ وَلِيِّ الْأَمْرِ»): the human reproductive systems (pp. 89–91, 113), fertilization and the stages of the foetus (pp. 92–93, 98–99), AIDS (pp. 100–102, 104, 112), family planning (pp. 102–105, 112), and the comparison of mammals with the human (p. 109 Q6).

**The book's errors: not taught, not asked, reported**

| Page | In the book | In the game |
|---|---|---|
| ٢٤ | «انقراض الصنوبريات» beside two dinosaurs | the dinosaurs' extinction (printed on p. 25) |
| ٤٢ | dry yeast in warm water as a chemical change | left out |
| ٤٣ | «بخار الماء» from eggshell and vinegar | gas bubbles only |
| ٦٢ | «قادر» as the active participle of «قدَّر» | the riddle's clue left out; البرق والرعد asked directly |
| ٨١ | pictures (٧–٨) for (٧–٩); founding of agronomy by ابن العوّام | the pictures by their content; the founding claim left out |
| ٩٨، ١١٢ | thalassemia = inability to make red cells | p. 97: a hereditary defect that leaves the red cells weak and unable to carry oxygen |
| ١١٩، ١٢٠ | CO₂ higher in the tropics; its share kept «ثابتة» | left out; p. 118 is taught: producing and consuming processes, and what its rise does |
| ١٢٣ | «الكربون ٠٫٠٣٪» | carbon dioxide, as on p. 116 |

**No sure key, excluded:** where the charges gather in the cloud (p. 49); the four pictures of layering (p. 74; the order of its steps is asked in words); potato as an example of a farming method (p. 77); the diagram of p. 128 (the cycle is asked from p. 124); the flower's name (p. 20).

**Building notes**
- **Raw svg:** `@img` takes templates only; a raw picture goes in `img:` itself, filled in from the picture file by a small build script.
- **Order questions:** a nominal sentence often has a second valid order («بعض الحيوانات تستشعر…» / «تستشعر بعض الحيوانات…»؛ «للزلازل على الأحياء…»). Join the first two chunks, or give the opening in `prompt:`.
- **The checker counts guided questions** in the production share: 13 questions need 6 production ones.
- **u5-1:** the volcano's definition and effects (the empty table of p. 10) are taken from the series' grade 5 book (`grade-5/science-s2.md`). Safety steps in an earthquake (pp. 7, 8, 10, 28) are printed nowhere: excluded. The reasons asked on p. 9 are not printed: their two facts are asked, not the reasons. «زيادة خصوبة التربة» is kept as an effect, as printed. Figures: the fault (with a numbered twin), the volcano.

## Engine features needed

1. **No «label the figure» question:** numbered parts in a drawn figure + `match` or `mc`.
2. **No crossword or letter-grid question:** one `letters` question per clue.
3. **No drawing** (forces as arrows): choosing the right drawing of three replaces it.
4. **`digits` dropped from a course added through the parent panel:** Eastern digits everywhere.

None stops the building.

## Change log

- **1.0** (24 Dec 2026): first version, from the whole first-semester text (`science-g6-s1-book.txt`, method «أ», pp. 1–120) and its map; `science-g3`, `g4` and `g5` as precedents. Approved by the user: the grouping into 16 units; the treatment of the book's scientific errors; the scissors.
- **1.2** (24 Dec 2026): the second semester (`science-g6-s2-book.txt`, pp. 1–132): 19 units u5–u9, the user's decisions (a part of the reproduction unit, the book's errors as in the first semester), exclusions, building notes from u5-1.
- **1.1** (24 Dec 2026): the first semester complete: all 16 units built in one building conversation; u0 built as 2 lessons; building notes added (totals, limits met, figures, further exclusions and derived keys).
