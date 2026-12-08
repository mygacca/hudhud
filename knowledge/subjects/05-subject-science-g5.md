# Subject style: Science, grade 5 (`science-g5`)

> أسلوب مادة العلوم للصف الخامس وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط المتوقَّعة، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر نصٌّ مكتوب لكتاب الفصل الثاني كله (الوحدات ٥–٧) بلا فواصل صفحات وبوصفٍ قليل للصور؛ فالصفحة من الفهرس، والتمرين القائم على صورة غير موصوفة يُستبعد بسبب مكتوب أو تُطلب صفحته. في الكتاب مواضع مبسّطة أو غير مثبتة علمياً أكثر من المعتاد، ولها قسم خاص.

**Version 1.1** · 9 Nov 2026 (1.0 approved 9 Nov 2026)

This file is for this subject only. General rules: `01`, `03`, `04`. The closest precedent is `science-g4` (same series, same lesson steps, same kind of source text): its unit grouping, inventory marks, patterns, display rules and exclusions are reused here unless this file says otherwise.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "science-g5", "subject": "science", "grade": 5, "title": "العلوم", "source": "كتاب العلوم، الصف الخامس الأساسي، الفصل الثاني (وزارة التربية والتعليم، ٢٠٢٥–٢٠٢٦): الوحدات ٥–٧."}
```

- No `digits` field: Eastern Arabic digits (١٢٣) everywhere, as in `science-g4` (the engine drops the field from a course added through the parent panel).
- Lesson source `science-g5-<unit>.hud`; delivered `deliver/science-g5-<unit>.hudhud.json`.
- Only the second-semester book exists so far. When the first-semester book (units 1–4) arrives, it joins this course with `order` 1000–4999 and the header's `source` names both semesters, as `science-g4` did.

## Lesson map **(ask: is the grouping right?)**

The book: three units of 5–6 short lessons (2–3 periods, 4–8 pages each), each unit closed by a worksheet («ورقة العمل») and projects. As in `science-g4`, **book lessons are grouped by topic into Hudhud units of 1–2 book lessons**; each book lesson gives one or two Hudhud lessons (by concepts, never splitting one), and each Hudhud unit ends with a unit test (`<uid>lt`). Each worksheet is a revision unit ending with a cumulative review (`<uid>lr`, P20).

- Unit id `u<book unit>-<group>`; the worksheet unit `u<book unit>-x`. Lesson ids `u5-1l1`, `u5-1l2`…, `u5-1lt`, `u5-xl1`, `u5-xlr`.
- `order` = 1000 × book unit + 10 × group; the worksheet 1000 × unit + 900 (room is left for the first-semester units 1–4).
- `label` = «الْوَحْدَةُ الْخَامِسَةُ: الدَّرْسَانِ ١–٢» (or «الدَّرْسُ الْخَامِسُ»); worksheet «الْوَحْدَةُ الْخَامِسَةُ: وَرَقَةُ الْعَمَلِ». `title` = the book lessons' names as printed, joined by «، ».

| Unit id | order | Book lessons (as printed) | Pages | Hudhud lessons (estimate) |
|---|---|---|---|---|
| u5-1 | 5010 | الوحدة الخامسة ١ موجب وسالب · ٢ ناقل وعازل | ٥–١٤ | 3 (current and the cell; safety; circuit parts, conductors and insulators, open and closed) + test |
| u5-2 | 5020 | ٣ تسلسل ... تفرع · ٤ كهرباء تتحول | ١٥–٢٣ | 2–3 (series and parallel; energy changes; the filament lamp) + test |
| u5-3 | 5030 | ٥ ساكنة أم متحركة! | ٢٤–٢٨ | 1–2 (rubbing; induction and contact; like and unlike charges) + test |
| u5-x | 5900 | ورقة عمل الوحدة ٥ (ومشروعاها: مستبعدان) | ٢٩–٣٣ | 1 + cumulative review |
| u6-1 | 6010 | الوحدة السادسة ١ بوابة الهواء · ٢ نعطي ونأخذ | ٣٤–٤٣ | 2–3 (parts and the nose; inhaling and exhaling; exhaled air and the alveoli) + test |
| u6-2 | 6020 | ٣ سر الوجود · ٤ صحة تنفسي | ٤٤–٥٥ | 2 (oxygen; respiratory health and diseases) + test |
| u6-3 | 6030 | ٥ أسمع بها · ٦ رحلة الصوت | ٥٦–٦٥ | 2 (parts of the ear; the path of sound and ear care) + test |
| u6-x | 6900 | ورقة عمل الوحدة ٦ (والمشروع: مستبعد) | ٦٦–٦٩ | 1 + cumulative review |
| u7-1 | 7010 | الوحدة السابعة ١ تهب وتشتد · ٢ المخروط الملتهب | ٧٠–٨٣ | 2 (wind's effects and protection; volcanoes and hot springs) + test |
| u7-2 | 7020 | ٣ أحس بها · ٤ عجائب المياه | ٨٤–٩٥ | 2 (heat energy, conductors and insulators; tides) + test |
| u7-3 | 7030 | ٥ مصدر الحياة · ٦ معاً لمستقبل مشرق | ٩٦–١٠٤ | 1–2 (uses of water and saving it; pollution and its treatment) + test |
| u7-x | 7900 | ورقة عمل الوحدة ٧ (والمشروع: مستبعد) | ١٠٥– | 1 + cumulative review |

12 Hudhud units. The topic grouping follows the book's order; «أحس بها» (heat) sits with the tides only because the book places them side by side. Alternative: «ساكنة أم متحركة!» joined to u5-2 (three book lessons, about 4 Hudhud lessons): rejected because the unit would be too large for one delivery.

## Source and inventory

- **The text:** `texts/science-g5/s2-book.md`, copied as it is from the user's student-tutor library (`grade-5/science-s2.md`, 9 Nov 2026); map `texts/science-g5/00-map.txt`. It has **no page breaks**: a lesson's pages are its range in the book's contents table. Pictures are named only briefly in `( )`; exercises resting on an undescribed picture are listed in the map under «صفحات تحتاج صورتها». Never draw or answer from memory what the text does not give. The tutor's `science-s2-notes.md` is used to cross-check keys, never as a source of content.
- **What an item is** (as `science-g4`): a line of «أستنتج» or «تعلمت»; each choice of «أقارن النتائج، ثم أختار الإجابة الصحيحة»; a «هل تعلم» / «أضيف إلى معلوماتي» / «إضاءة» fact; each item of «نشاط» and «أختبر معلوماتي»; each «من أنا؟» riddle; each dialogue line; the key words.
- **Item id** `<lesson's first page>.<box><n>.<item>` with the `science-g4` marks: `0` key words and opening · `A` ألاحظ · `E` أجرب · `C` أستنتج · `F` أفكر / أتفكر / أتساءل · `K` هل تعلم / أضيف إلى معلوماتي / إضاءة / أتذكر · `T` نشاط · `L` تعلمت · `Q` أختبر معلوماتي (Q1 = أولاً…) · `R` أبحث أكثر · `D` dialogue line · `M` «من أنا؟» · `W` worksheet (W1 = أولاً…) · `P` project · `V` cumulative-review lines.
- **Question reference:** `@def S1 = الدرس ١ موجب وسالب (ص ٥–٨)` per book lesson, then `@src S1، أجرب` · `@src S1، أختبر معلوماتي ثانياً` · `@src ورقة عمل الوحدة ٥ (ص ٢٩–٣٣)، سادساً`.
- Every key comes from the book's own statement (its «أستنتج» or «تعلمت» line, or an answer printed in an exercise). **Keys the book does not print** follow the approved `science-g4` rule: used only when they follow from the lesson's own definition and no teacher could argue them; the card shows the definition; anything debatable is excluded with that reason.

## Usual unit structure

As `science-g4`: key words, an opening question, «أجرب» experiments closed by «أستنتج», «أفكر / أتفكر», «نشاط», «تعلمت», «أبحث أكثر», «أختبر معلوماتي». Each «أستنتج» is a concept (tell → show on a case not asked → guided → independent); «تعلمت» lines are covered by the concept cards and the unit guide; questions follow the book's order; each unit ends with its test, each worksheet with the cumulative review.

**Patterns reused from `science-g4`:** experiment and conclusion (each «أختار» choice an `mc`/`fill` with a third plainly wrong option), classification table → `sort`, correct the statement → `err`, scientific explanation → `mc` «لِمَاذَا…؟» or an `order` of reason chunks, process order → `order` with `joiner: " ← "`, concept map → `sort` into its boxes, true/false lists → `sort` «صَحِيحٌ / غَلَطٌ».

**Expected in this book, no new pattern needed:**
- **«من أنا؟» riddles** (the ear): `mc` or `letters` on the term (the riddle is the question).
- **Organ ↔ function, term ↔ definition tables** («أوفق»، «أصل»، «أكمل الجدول»): `match`.
- **«أكمل المخطط»** (the ear's three parts, electrical energy changes, pollutants): `sort` into the diagram's boxes, or `fill` per box.
- **Chains with arrows** (plant ⇄ human gases, the oxygen cycle): `order` of chunks, or `fill` on one link.
- **Word searches and crosswords** (worksheets 6 and 7): each clue becomes a `letters` question with its printed definition; the grid itself is not used (incomplete in the text).

## Language and display

As `science-g4`: everything in Arabic, `[[masc|fem]]`, diacritics on every science term the first time a card presents it (in practice full vocalisation), terms exactly as printed (الرغامي، القصبتان الهوائيتان، الحجاب الحاجز، الحويصلات الرئوية، الحنجرة، الصيوان، غشاء الطبل، المطرقة، السندان، الركاب، نفير أوستاش، الدهليز، الحلزون (القوقعة)، القنوات الهلالية، الصملاخ، التكهرب بالدلك / بالتأثير / باللمس، كرة البيلسان، الفاصمة، سلك التنغستين، الأرغون، النتح، المصدات، الحمم البركانية، المد، الجزر)، Arabic units inside sentences, chemical symbols (O₂، CO₂) only alone, an Arabic line ends with an Arabic word, Arabic word banks as `order` chunks or `letters`, two-option «أختار» items always get a third option.

- **Percentages and fractions:** «٣٪»، «خُمُسُ حَجْمِ الْهَوَاءِ» written in words inside sentences; «$\frac{1}{5}$» of the text never shown.
- **Letters A, B, C on circuit lamps** (lesson 3, أختبر رابعاً): Latin letters inside an Arabic sentence break its order; lamps are named «الْمِصْبَاحُ الْأَوَّلُ / الثَّانِي / الثَّالِثُ» or drawn with Arabic numbers.
- **Pictures:** most questions rest on text. A simple series / parallel circuit with numbered lamps, and the ear and respiratory system with numbered parts, may be drawn as raw svg per unit (`science-g5-<unit>_pics.py`), as `science-g4` did for the skeleton and the brain.

## The book's simplified or unproven statements **(ask: how to treat them)**

The book has more of these than `science-g4`. Proposal, by kind:

1. **Taught in the book's frame, never contradicted by a distractor** (the book's wording is standard school science):
   - The current's direction «خارج الخلية من القطب الموجب إلى السالب» (the conventional direction). The «أفكر» question on the electrons' direction inside the cell is **not** asked.
   - «في الزفير تتمدد عضلة الحجاب الحاجز وترتفع للأعلى»: asked on its direction (ترتفع / تنخفض) and on the lungs (تتوسع / تضيق); «تسترخي» is never a distractor.
   - «يتحول الجزء الأكبر من الطاقة إلى حرارية» only inside «المصباح الحراري», never for lamps in general.
   - «الشهيق دخول الهواء إلى الرئتين، والزفير خروجه»: the «from the mouth» detail of the breathing exercise is not asked.
   - «تحدث ظاهرتا المد والجزر بسبب جاذبية القمر»: asked; «في أقصاها عند اكتمال القمر» is not made exclusive (never «فقط»).
2. **Not taught, excluded with a written reason** (not established science, or not printed as a fact):
   - The moon's phases and the tides acting on plants and on sowing, harvesting and weeding (lesson 7-4 «أستنتج» on plant growth, أختبر ثالثاً ٢, worksheet 7 ثانياً ٣), and the Venice «القمر العملاق» note.
   - Hot springs treating «نقص فيتامين (د)»: the card keeps the book's general «فوائد علاجية لكثير من الأمراض».
   - The household voltage «120 V».
3. **The smell ranking** (lesson 6-1 أتفكر) and «المغنزيوم» left without a partner (worksheet 7 رابعاً): excluded, no key is printed.

## Traps specific to this subject (each gets an independent question when its unit comes, in the book's wording)

- **The cell organizes the electrons, it does not make them** («تنظم ولا تولّد»); the regulator is the cell, not the lamp; reversing the poles reverses the current.
- **Sources of electrical energy:** battery, solar cell, generator — not the lamp or the heater (the book's activity list).
- **Conductors vs insulators:** metals and the aluminium wire conduct; wood, plastic, glass, cork insulate; the wires conduct and are covered with an insulator; switches are not made of metal.
- **Open vs closed circuit:** one insulating part opens it; all parts conducting closes it; the switch controls the current.
- **Series vs parallel:** series = one path, removing a lamp turns the others off; parallel = several paths, the others stay lit; houses and garden lighting are parallel.
- **Energy changes:** the fridge does **not** turn heat into electricity (the book's false item); heater → heat, blender and fan → motion, car battery chemical → electric, lamp → light and heat; the filament lamp glows by its **tungsten** wire and is filled with an inert gas (argon), never oxygen; gas lamps light advertising boards.
- **Static electricity:** charges **accumulate** on the surface (the book's «شحنات تغادر الجسم» is false); rubbing = two neutral bodies of different materials; induction = a charged and a neutral body, no contact (the book's «مشحونين» is false); contact = the second ball takes the **same** charge and they repel; like charges repel, unlike attract; glass rubbed with silk is positive, plastic rubbed with wool negative (the book's item 1 is false); electrons move from the wool to the ebonite (worksheet 5).
- **Respiratory parts in order:** الأنف ← البلعوم ← الحنجرة ← الرغامي ← القصبتان الهوائيتان ← الرئتان; the voice organ is the larynx; the nose smells, moistens, warms and cleans the air; the trachea branches into two bronchi.
- **Inhaling:** the diaphragm contracts and moves **down**, the chest widens, the lungs expand, air with oxygen enters; exhaling the reverse, air leaves with carbon dioxide and water vapour.
- **Exhaled air:** limewater turns cloudy because of **carbon dioxide** (not water vapour); the mirror mists from water vapour; gas exchange happens in the **alveoli in the lungs** (not the trachea or the diaphragm), oxygen to the blood, carbon dioxide out.
- **Oxygen:** the green plant is its source; it is **one fifth** of the air and stays fixed; it is used in breathing, burning and rocks; it helps burning. Air oxygen vs dissolved oxygen: the sea turtle and the seal breathe **air** although they live in water; fish and octopus use dissolved oxygen (the snail and the diver of «ثانياً» are excluded: either answer is arguable from the text).
- **Health:** a closed room unhealthy; cough is **not** common to all respiratory diseases; sneezing is involuntary (from «بفعل لا إرادي»); asthma's causes, symptoms and treatment as printed; no doses ever.
- **Ear parts:** outer = الصيوان، القناة السمعية الخارجية، غشاء الطبل; middle = المطرقة، السندان، الركاب، نفير أوستاش; inner = القنوات الهلالية، الدهليز، الحلزون (القوقعة)، العصب السمعي. The ossicles are the **smallest** bones (the book's «أكبر» is false); the semicircular canals are in the **inner** ear; the eardrum separates the outer and middle ear; the Eustachian tube joins the middle ear to the **pharynx** and equalizes pressure.
- **Path of sound:** مصدر الصوت ← الصيوان ← غشاء الطبل ← عظيمات الأذن الوسطى ← الحلزون ← العصب السمعي ← المخ.
- **Wind:** strong winds harm health (nose, chest, eye allergies) and life (accidents, flights stopped); bend and uproot trees (the Damascus–Homs road); transpiration = removal of **excess** water from the leaves, increased by wind (the book's «زيادة طرح كمية المياه» is to correct); positive effects (turbines, pollination, sailing ships) vs means of protection (windbreaks, masks).
- **Volcano:** cracks in the crust letting the lava out; positive effects (fertile soil, lakes, basalt and granite, diamonds, minerals, hot springs) vs negative (polluted seas, poisonous gases, fires, animals' death). The only Syrian hot spring printed is «نبع الحياة» in Jabab, Daraa.
- **Heat:** flows from the **hot** body to the cold one (the book's reverse item is false); molecules move faster when hotter, so their kinetic energy **grows** (worksheet 7's «تتناقص» is false); conductors (aluminium, copper, iron) vs insulators (wood, porcelain, plastic, cloth, cork, cardboard); lead conducts well but is not used for pots (harmful).
- **Tides:** المد = temporary gradual **rise**, الجزر = temporary gradual **fall**; benefits: navigation, electricity, fishing, irrigation; positive: cleaning seas, oxygen for marine life; negative: marine life dying, coral breaking.
- **Water:** 71% water / 29% land; 97% salt / 3% fresh; water is needed for living things, industry, energy and shipping; pollution from sewage, factory waste and oil tankers; reeds absorb pollutants (biological treatment); domestic wastewater is recycled to water trees.

## Fixed people and scenes

None registered. The book names Layla and her friend (dialogue in «المخروط الملتهب»): drawn only if a question needs them, then registered by proposal. Most pictures are objects and diagrams.

## Excluded, with reasons (starting set, as `science-g4`)

- Manual steps of experiments and activities (building circuits, the balloon lungs, the volcano model, desalination, the oxygen-cycle plates): the result the book states is kept and asked; the doing is not.
- «أبحث أكثر», projects, posters, essays, drawing a circuit or a line graph (the TB statistics), «أعبر عن رأيي», «أعبر بسطرين»: manual, open writing or opinion.
- Personal and situation questions with no fact to correct («أي مكان تفضّل؟»، helping people after a volcano warning, the behaviour self-check table, which authority to inform).
- A question whose answer the text does not print (the smell ranking, the cause of the lamp failure in lesson 2 رابعاً, yawning, the snail and the diver, coral reefs being animals, melting ice, other Syrian hot springs, the word-grid words not printed in the clues).
- An exercise on an undescribed picture whose page the user does not send (the safety picture, lamp-type pictures, action-classification pictures, tide-effect pictures).
- The statements in «The book's simplified or unproven statements» §2–3.

## Engine features needed

Told to the user with this proposal; engine changes happen outside this project.

1. **No "label the figure" question** (respiratory system, ear, alveoli). Substitute: numbered parts in a drawn figure + `match` or `mc`, as `science-g4`.
2. **No crossword or word-search question.** Substitute: one `letters` question per clue.
3. **No line-graph drawing.** The TB table can still be read (`mc` on «تتناقص / تتزايد»).
4. **`digits` dropped from a course added through the parent panel** (still in 3.3.3): matters only if Latin digits are wanted.

## Notes from building (v1.1, semester 2 finished)

- **All 12 units built** (u5-1 … u7-x): 41 lessons, 460 questions, no pictures. Lesson counts: u5-1 four + test; u5-2, u6-1, u6-2, u6-3, u7-1, u7-2 three + test; u5-3, u7-3 two + test; each worksheet unit one lesson + cumulative review. Production 40–67% per lesson.
- **The user's decision (9 Nov 2026):** unit files and contents are not saved in the project; the gathered course file and its contents file are sent once the subject is finished.
- **Syntax met:** `cls` marks the key with a leading `*` (`*correct / b / c`); an `err` star must cover a whole token (not «وَ*كلمة*» nor a word glued to «،»); a `letters` word may hold «ى» and «ء».
- **Keys the book does not print, used with the derived-key rule (reported):** cork and wires in the conductor sort; the pilot lamp shows current; the heater and the lamp are not sources; series/parallel results when a lamp is removed; garden and house lighting on parallel; the fridge consumes electricity; wool positive after the balloon (from attraction); the hair in the plastic slide (rubbing + like charges); land animals breathe air oxygen, aquatic ones dissolved oxygen (tadpole, starfish, octopus); the heater in a closed room consumes oxygen; firefighters' CO₂ cuts oxygen; garden air richer in oxygen; the mask stops infection; sneezing involuntary; the pharynx joined to the middle ear, so its inflammation is treated; the Damascus–Homs trees bent by wind; basalt → paving roads (by elimination in the book's matching); the flood brings ships near the shore; cold compresses (heat leaves the hot body); closing and reporting taps; the TB table read as «تناقص».
- **Excluded besides §2–3 of the simplified statements:** the sea turtle, the tree, the snail, the diver and the seal (air vs dissolved oxygen not derivable from the lesson's land/water rule); the type of charge on the glass and plastic rods (not printed); the cough-in-all-diseases item; the earwax function; the reasons for the smaller left lung, yawning, dizziness, opening the mouth at loud sounds, wool clothes and the air layer in windows (unprinted; the nose hairs were kept, derived from the nose cleaning the air); Horan and southern basalt (need unprinted geography); hot-spring elements (worksheet 7 رابعاً); the electricity tile in worksheet 7 خامساً (fits all three phenomena).
- **Crosswords and word searches:** each clue became one question (`letters` or `mc`); a clue with more than one answer without the grid became an `mc` whose options hold only one fitting answer, or was excluded.

## Change log

- **1.0** (9 Nov 2026): first version, from the whole second-semester text (`texts/science-g5/s2-book.md`) and its contents table; `science-g4` as precedent. To approve: the grouping into 12 units, and the treatment of the book's simplified or unproven statements.
- **1.1** (9 Nov 2026): approved; semester 2 finished (12 units): notes on syntax, derived keys used, further exclusions, crossword clues; the user's decision not to keep unit files in the project.
