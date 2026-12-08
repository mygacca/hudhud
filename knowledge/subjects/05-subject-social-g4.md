# Subject style: Social studies, grade 4 (`social-g4`)

> أسلوب مادة الدراسات الاجتماعية للصف الرابع وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط المتوقَّعة، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر نصٌّ مكتوب للكتاب كله بلا فواصل صفحات وبلا وصف للخرائط؛ فالصفحة من جدول المحتويات، وتمارين الخرائط تُستبعد ويُبقى ما يكتبه النص من حقائقها.

**Version 1.2** · 4 Nov 2026 (1.0 approved 4 Nov 2026)

This file is for this subject only. General rules: `01`, `03`, `04`. The closest precedent is `science-g4` (same grade, same kind of source text, same unit grouping); its patterns for explanation, classification, correction and order are reused here.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "social-g4", "subject": "social", "grade": 4, "title": "الدراسات الاجتماعية", "source": "كتاب الدراسات الاجتماعية، الصف الرابع الأساسي، كتاب العام (وزارة التربية والتعليم، ٢٠٢٥–٢٠٢٦): الوحدات ١–٥."}
```

- No `digits` field: Eastern Arabic digits (١٢٣) everywhere, as in `science-g4` (the engine drops the field from a course added through the parent panel).
- Lesson source `social-g4-<unit>.hud`; delivered `deliver/social-g4-<unit>.hudhud.json`.

## Lesson map (approved 4 Nov 2026)

The book: five units of 3–6 short lessons (3–5 pages each); units 1, 3, 4 and 5 close with «تدريبات وأنشطة الوحدة», unit 2 has none. As in `science-g4`, **book lessons are grouped by topic into Hudhud units of 2–3 book lessons**; each book lesson gives one Hudhud lesson (two when it holds many concepts), and each Hudhud unit ends with a unit test (`<uid>lt`). Each «تدريبات الوحدة» is a revision unit ending with a cumulative review (`<uid>lr`, P20).

- Unit id `u<book unit>-<group>`; revision unit `u<book unit>-x`. Lesson ids `u1-1l1`, `u1-1l2`…, `u1-1lt`, `u1-xlr`.
- `order` = 1000 × book unit + 10 × group; revision 1000 × unit + 900.
- `label` = «الْوَحْدَةُ الْأُولَى: الدَّرْسَانِ ١–٢»; revision «الْوَحْدَةُ الْأُولَى: تَدْرِيبَاتُ الْوَحْدَةِ». `title` = the book lessons' names as printed, joined by «، ».

| Unit id | order | Book lessons (as printed) | Pages | Hudhud lessons (estimate) |
|---|---|---|---|---|
| u1-1 | 1010 | الوحدة الأولى ١ موقع بلدي سورية · ٢ المجموعات التضاريسية في بلدي سورية | ١٠–١٨ | 3 (location and borders; landform terms; the five regions) + test |
| u1-2 | 1020 | ٣ البيئات الطبيعية · ٤ الطقس والمناخ | ١٩–٢٤ | 3 (four environments; desertification; weather, climate and its factors, with the temperature table) + test |
| u1-3 | 1030 | ٥ الموارد المتجددة وغير المتجددة · ٦ الموارد المائية | ٢٥–٣٣ | 2 (resources and keeping them; rivers, lakes, groundwater, dams) + test |
| u1-x | 1900 | تدريبات وأنشطة الوحدة الأولى | ضمن ٢٩–٣٣ | 1 + cumulative review |
| u2-1 | 2010 | الوحدة الثانية ١ سورية مهد الحضارة · ٢ مواقع تاريخية | ٣٦–٤٢ | 3 (factors and ancient cities; historic cities; castles, places of worship, palaces) + test |
| u2-2 | 2020 | ٣ وسائل النقل في سورية · ٤ وسائل الاتصال | ٤٣–٥٠ | 3 (development of transport; land, sea, air; communication old and new, phone etiquette) + test |
| u3-1 | 3010 | الوحدة الثالثة ١ السكان في بلدي سورية · ٢ الحياة في البادية | ٥٣–٦٢ | 3 (population growth; distribution factors; Bedouin life, development, customs) + test |
| u3-2 | 3020 | ٣ الحياة في الريف · ٤ الحياة في المدينة · ٥ من المدن السورية | ٦٣–٧٥ | 3 (countryside; city quarters and work; Damascus, Aleppo, city problems) + test |
| u3-x | 3900 | تدريبات وأنشطة الوحدة الثالثة | ضمن ٧١–٧٥ | 1 + cumulative review |
| u4-1 | 4010 | الوحدة الرابعة ١ العمل في الزراعة · ٢ العمل في الصناعة | ٧٨–٨٧ | 3 (importance and crops; industrial crops and development; industry old and modern, its conditions, main industries) + test |
| u4-2 | 4020 | ٣ العمل في التجارة · ٤ السياحة في سورية | ٨٨–٩٧ | 2–3 (trade, barter, supply and demand; internal and external trade; tourism) + test |
| u4-x | 4900 | تدريبات وأنشطة الوحدة الرابعة | ضمن ٩٣–٩٧ | 1 + cumulative review |
| u5-1 | 5010 | الوحدة الخامسة ١ الحقوق · ٢ الواجبات · ٣ الشهداء | ١٠٠–١١٠ | 3 (rights; duties; martyrdom) + test |
| u5-x | 5900 | تدريبات وأنشطة الوحدة الخامسة | آخر الكتاب | 1 + cumulative review |

14 Hudhud units. The «الشهداء» lesson alone is too thin for a unit (about eight items), so it closes u5-1.

**Unit 2 has no revision in the book:** no `u2-x` (approved); its two units keep their unit tests.

## Source and inventory

- **The text:** `texts/social-g4/book.md` (the whole year's book, from the user's tutor-skill conversation, saved as it came), map `texts/social-g4/00-map.txt`. It has **no page breaks**: a lesson's pages are its range in the contents table. Maps, photos and figures are named only («الخريطة (٣)»، «الصورة (١)»): an exercise resting on them is excluded with its reason, or its page is asked for when the map flags it.
- **Answers already in the text:** in «أصل» exercises (`أوغاريت ← (اختراع الأبجدية)`) and in «الكلمة غير الملائمة» (bold), the transcriber wrote the answer. Each key is checked against the lesson's own text before it is used; one not supported by a lesson (the administrative-division pairs, «قلعة جعبر») is taught on a card from the pairs themselves and reported.
- **What an item is:** the advance organiser («المنظم المتقدم»); each definition; each item of a printed list (borders, factors of civilisation, conditions of industry, of tourism); each content sentence carrying a fact (a place and what it is known for); each «إضاءة / معلومة / ملاحظة»; each item of «التدريبات والأنشطة» and of the unit exercises; each line of a table; each verse and hadith.
- **Item id** `<lesson's first page>.<box><n>.<item>` (the converter adds `p`):
  `0` المنظم المتقدم and «لنتعرف» · `A` أسئلة الصور والخرائط (map and picture questions) · `S` content section (S1 = أولاً, S2 = ثانياً…; S0 for an untitled opening paragraph) · `K` إضاءة / معلومة / ملاحظة / قصة · `H` verse or hadith · `T` التدريبات والأنشطة (T1 = exercise 1) · `W` unit exercises (W1 = first exercise; first page of the last lesson) · `U` the unit's opening page (its definition, e.g. المواطنة on p. 98).
  Examples: `14.S0.3` (السهل), `22.T1.4` (Sunday's row), `98.U.1` (تعريف المواطنة), `29.W1.2`.
- **Question reference:** `@src الدرس ٢ المجموعات التضاريسية (ص ١٤–١٨)، مفاهيم تضاريسية` · `@src … ، التدريبات والأنشطة ١` · `@src تدريبات وأنشطة الوحدة الأولى، أولاً`.
- **Keys the book does not print:** as in `science-g4`, a key is used only when it follows from the lesson's own sentence and no grade-4 teacher could argue it; the card shows that sentence. Anything debatable is excluded with its reason.

## Usual unit structure

A book lesson: the advance organiser, «لنتعرف», questions on photos and maps, content under «أولاً، ثانياً…» (definitions, lists, places), a box («إضاءة»، «معلومة»), then «التدريبات والأنشطة».

1. The advance organiser opens the unit's guide card. Each content section is a concept: `tell` with the book's definition or list (at most two sentences, plus a `row:` table of places and what they are known for), a `show` on an item **not** asked in the questions, a guided question, then independent ones (P02).
2. Questions follow the book: content first, then its «التدريبات والأنشطة»; a question on an earlier concept gets `rc:` explicitly.
3. Each Hudhud unit ends with its test; each revision unit ends with the cumulative review.

**Patterns reused from `science-g4`** (already proposed there): explanation «أفسر / أعلل / بم تفسر» → `mc` «لِمَاذَا…؟» with the book's reason and two wrong reasons, or `order` of chunks building the reason; classification («أملأ المربعات: متجددة / غير متجددة»، «أصنف حقوقي وواجباتي») → `sort`; «أصحح الغلط» → `err` with the wrong word starred and the book's correction; process order → `order` with `joiner: " ← "`.

**New patterns expected** (proposed for `03` with the first unit that uses them):
- **Place and its feature** (إبلا ← المكتبة، بصرى ← المدرج، بانياس ← تصدير النفط): `tell | kind: words` with a `row:` per place, then `match` (the book's «أصل»), `mc` «بِمَ تَمَيَّزَتْ …؟», and `fill` on a sentence of the text.
- **Definition** (السهل، الطقس، الصناعة، التجارة، المواطنة): `match` term ⇔ definition; `cls` of a described landform; `letters` on the term (production).
- **A printed list** (factors of civilisation, conditions of industry, tourism): `sort` «مِنْهَا / لَيْسَتْ مِنْهَا» with plausible non-members from the same unit; `mc` «أَيُّهَا لَيْسَ مِنْ…؟».
- **Directions** (borders, west → east cross-section): a small drawn compass board (Syria in the middle, four empty sides) for the borders, `match` direction ⇔ neighbour; the terrain order an `order` with `joiner: " ← "`.
- **A table** (temperature week, population chart, the environments table): the table drawn as a card picture; `num` on a value or a difference, `mc` on the hottest / coolest day; the environments table becomes `match` environment ⇔ rainfall and `sort` of plants and animals.
- **«صح أو غلط وأصحح»**: `tf` for the statement, then `err` for the correction of the same statement (two questions, two `cv:`).
- **The odd one out** («أرسم دائرة حول غير الملائمة»): `mc` «أَيُّهَا لَا يَنْتَمِي إِلَى الْمَجْمُوعَةِ؟».
- **Social unit test** (P19 adapted, as in `science-g4`): 9–11 questions, ~45% production: two `err`, a `sort`, an `order`, a `match` of places, `tf` on traps, `letters` on a term; reminder cards first (`k1…`, «تَذْكِرَةٌ: …»).

## Language and display (approved)

- Everything in Arabic. Addressing the child with `[[masc|fem]]`.
- Diacritics: grade 4, only where ambiguous, **and on every place name and term the first time a card presents it** (إِبْلَا، أُوغَارِيتُ، أَفَامِيَا، الرُّصَافَةُ، الْغَابُ، الْعَاصِي، السِّنُّ، الْهَضْبَةُ، الْمِقَايَضَةُ، التَّصَحُّرُ).
- Terms and place names exactly as in the book (رأس ابن هانئ، سهل العمق، الشوندر السكري، الأغباني، البروكار، الدامسكو، الشابكة).
- **Units and figures inside sentences in Arabic words and Eastern digits** (أَكْثَرُ مِنْ ١٠٠٠ مِلِّيمِتْرٍ، ٢٣ مِلْيُونَ نَسَمَةٍ، عَامَ ١٩٤٦م); a Latin `mm` or a code (011، 00963) only alone in a table cell. **An Arabic line ends with an Arabic word**.
- **Old figures with their year** (approved for `science-g4` as «teach the book»): population 23 million is always «عَامَ ٢٠١٠» as the book's chart says; the Bedouin share «أَقَلُّ مِنْ ٢٪» is «كَمَا يَذْكُرُ الْكِتَابُ». No figure is presented as today's.
- **Verses and hadith** (unit 5): verbatim from the text with the `quran` flag for verses; never in `err:` or `tf:`; on cards, not asked as answers.
- **Arabic word banks:** `order` with phrase chunks of one valid order, or `letters` (2–8 tiles), as in `science-g4`.
- Two-option items always get a third option.
- Pictures may carry short Arabic labels (directions, table headings); a label never names the answer of the question it sits on.

## Sensitive content (approved 4 Nov 2026)

- **«الشهداء» (u5-1, third lesson).** The book's lesson is: a verse, a photo of a funeral (الصورة ١٩) with reflection questions, the definitions of الشهادة and الشهيد, the martyr's standing, a long verse, an «إضاءة تاريخية» (independence 1946; the 1970 military coup by Hafez al-Assad, described in the book's strong words), exercises and out-of-class activities.
  **Approved:** teach it gently and only from its concepts: the definitions in the book's words, the martyr's standing, the duty to defend the homeland (also in «الواجبات»), the verses on a card (`quran`), and from the «إضاءة» only its two dated facts, attributed to the book («يَذْكُرُ الْكِتَابُ أَنَّ…»: independence from the French colonist in 1946; the military coup of 1970). The book's descriptive words stay in the reading card as printed, but no question asks for them. **Excluded:** the photo questions («من قتل هؤلاء…» and the rest), the funeral picture itself, any drawing of violence, «أسمي بعض الشهداء في حينا» (personal and possibly painful), the two out-of-class activities. No picture in this lesson.
- **«الأرض العربية التي اغتصبها العدو الصهيوني»** (unit 1, maps 3–4) and **«مقاومة الكيان الصهيوني»** (unit 5, opinion): excluded for their own reasons (an undescribed map; an opinion question), not for their content.
- **Pride and opinion questions** («هل تشعر بالفخر…؟»، «ماذا يعني هذا القول في رأيك؟», «رأيك في…»): excluded as opinion; the quotation itself may stand on a card.

## Traps specific to this subject (each gets an independent question when its unit comes, in the book's wording)

- **Borders:** west = البحر المتوسط + لبنان + فلسطين; south الأردن; east العراق; north تركيا. Syria is in the **northern** part of Bilad al-Sham and the **Asian** part of the Arab homeland (unit 5 ✓/× item 3).
- **Landform pairs:** السهل (low, flat) vs الهضبة (high, wide, flat); الجبل (has a summit) vs التل (slightly raised, has a summit); الخليج (water surrounded on three sides) vs الرأس (land extending into the sea); المنخفض vs الوادي (between two high areas); البحر salt vs النهر fresh.
- **Regions:** the coastal plains lie between the coast and the coastal mountains; the valleys and depressions (الغاب، العمق، العاصي) lie **between** the western and eastern ranges; the desert is about **half** of Syria.
- **Environments:** rainfall falls from west to east: رطبة > ١٠٠٠ مم، شبه رطبة ٤٥٠–١٠٠٠، شبه جافة ٣٠٠–٤٥٠، جافة ١٠٠–٣٠٠. The forests are in the humid one; المها العربي in the dry one.
- **Two desert rainfall figures:** 100–300 mm (environments, unit 1) and 50–200 mm (Bedouin life, unit 3). Each is asked only in its own lesson's frame, never side by side.
- **Weather vs climate:** short period (a day to a week) vs long period and an average. Height lowers temperature; mountains facing the sea get more rain; rain falls with distance from the sea.
- **Resources:** water, air, sun, farmland, plants renewable; oil, gas, phosphate non-renewable («ثروات باطنية»). Water is renewable but must still be saved.
- **Lakes:** مسعدة natural, الطبقة artificial (on the Euphrates); الفيجة fresh spring vs الحمة hot spring.
- **Ancient cities:** إبلا library (clay tablets), ماري royal palace, أوغاريت alphabet; Ugarit's finds in the National Museum in Damascus, Ebla's in Aleppo's museum.
- **Builders:** the Umayyad Mosque by الوليد بن عبد الملك; الرصافة chosen by هشام بن عبد الملك; the post office (ديوان البريد) by معاوية بن أبي سفيان. The three names are easily swapped.
- **Ports:** اللاذقية and طرطوس for trade ships; بانياس for oil export.
- **Transport order:** feet → riding animals → carts (wheel) → steam and oil (cars, trains) → planes.
- **Population growth** comes from many births **and** fewer deaths (not more births alone); the census is every **ten** years; independence 1946.
- **Distribution:** density rises in the west (rain, rivers, plains) and falls to the east; phosphate at خنيفيس near Tadmur draws people despite the climate.
- **Trade:** barter (goods for goods) vs money; supply up → price down, demand up → price up; exports vs imports; internal trade by land, external by the ports and by land.
- **Crops:** citrus on the coast, apples in the mountains (cold), vines in السويداء, wheat where rain > 250 mm, barley in dry areas; cotton and sugar beet are «حاصلات صناعية».
- **Industry:** old = muscle and hand skill; modern = electric machines in big factories; six conditions of modern industry.
- **Tourism:** two kinds (historical and natural); five conditions.
- **Rights:** education free before university and compulsory to the end of basic education; free health care; a clean environment (a Ministry of Environment).
- **Duties:** the citizen's duties to himself (four) vs to his homeland (six); not to be mixed.

## Fixed people and scenes

None registered. The book names Hassan and his teacher (population story, text only). Most pictures are boards: the compass of borders, the terrain order, tables (temperature, population), a timeline of transport. They are raw svg in one Python file per unit (`social-g4-<unit>_pics.py`), shown for review by `check.py`; a template is proposed when one recurs (likely the compass board and the table card).

## Excluded, with reasons (starting set)

- **Map work** («أحدد على الخريطة»، «أثبت على الخريطة الصماء»، «أتتبع مجرى العاصي»، the map questions of lesson 1): the maps are not described and the engine has no map; the facts the text writes about the places are kept.
- **Photo questions** («ما الذي تراه في الصورة؟») resting on undescribed photos.
- **Manual and home activities:** collecting pictures and flags, drawing, writing letters, essays and «أربعة أسطر», visiting a museum, the phone role-play, the class census, the wall magazine.
- **Personal and local questions** («أسمي جبلاً في منطقتي»، «في أي تضاريس تقع منطقتك؟»، «رمز النداء لمحافظتي»): the answer depends on the child.
- **Opinion and discussion** («في رأيك»، «أناقش مع رفاقي»، «أبين موقفي إذا دعيت»، «ما مقترحاتك»، «رأيك في المواقف»): no single key; the book's value they lead to is kept where the text states it.
- **Answers the text does not print** («ما اسم المعركة التي انتصر بها صلاح الدين؟»، «كم محافظة في سورية؟»، «عيد الشهداء في الخامس من أيار»، «ماذا تسمي المواقف» in unit 5, «ما النتائج المترتبة على…» where the lesson gives no result, «أعرف الوطن والمواطن»): nothing from memory.
- **The ambiguous temperature difference** (unit 1, lesson 4, exercise 3: «الفرق بين أكثر الأيام ارتفاعاً وأكثرها انخفاضاً»): rewritten unambiguously (highest day temperature, Thursday ٣٧، minus lowest night temperature, Tuesday ٢٠ = ١٧) and reported.

## Engine features needed

Told to the user with this proposal; engine changes happen outside this project.

1. **No map question** (tap a place on a map). Substitute: map work excluded; directions on a drawn compass board with `match` or `mc`.
2. **No chart or table question type.** Substitute: the table drawn as a card picture, then `num` / `mc`.
3. **`digits` dropped from a course added through the parent panel** (as in `science-g4`): Eastern digits throughout.

## Notes from building (v1.1)

- **Pictures:** raw svg cannot go through `@img` or a macro; each unit has `social-g4-<unit>_pics.py` that fills `{{NAME}}` placeholders in `social-g4-<unit>.hud.in` and writes the `.hud` (no `{{…}}` in comments). Card pictures 320 wide; a question picture shown at 170 (`width` attribute smaller than the viewBox) fits 390x844 with three options.
- **u1-1 pictures:** the compass board (Syria in the middle; N top, E right, W left with the sea in blue), the same board with one side highlighted for `mc`, the west→east cross-section with numbers ١–٦ and an arrow, a coast with a cape and a bay (labelled on the card; the cape in red, unlabelled, for the question).
- **`err`:** the starred word must not touch the final full stop (`*الْعَذْبَةِ*.` is refused): add a word after it.
- **Lesson size:** a book lesson of many definitions (lesson 2) gives two Hudhud lessons; three cards of 3–4 rows each fit the screen; a 6-row card fits.
- **`err` (more):** the starred word is a whole word with no attached prefix (`وَ*حَارَّةٌ*` is refused: write «وَهِيَ *حَارَّةٌ*»); never right before the final full stop.
- **Counts:** the check counts guided questions in a lesson's total but the rule 9–13 is on the independent ones (guided excluded); a lesson of 16 questions with 3 guided passes.
- **Sticker pictures** available: sunny، cloudy، rainy، snowy، stormy، windy، foggy، clock، house، book، arrow_left، arrow_right، arrow_up، fish، camel، bird، cat، bee، apple، paw (u1-1 house, u1-2 sunny, u1-3 rainy).
- **Units without a picture** (text-only lessons such as resources and water) are written straight as `social-g4-<unit>.hud`, with no `_pics.py`.
- **Tables as cards:** a table of the book (environments, temperatures) is a `tell` with a `row:` per line; questions then use `br:` to send the child to the row. A table with numbers: one row per day «نَهَارًا ٣٥ دَرَجَةً وَلَيْلًا ٢٧ دَرَجَةً».
- **u1-2 pictures:** the four environments strip (colours, rainfall in each box; an unlabelled copy with the second box orange for `mc`), the mountain facing the sea (wind, rain on the sea side).
- **Rewritten exercise (reported):** the temperature-difference question became «الخميس نهارًا ٣٧ − الثلاثاء ليلًا ٢٠ = ١٧».

- **Notes from u2–u3 (v1.3):**
  - `rc:` must name a card in the same lesson; a lesson without its own recap card gets a local reminder card `r1 tell`.
  - `sort`: short bin labels and 2–3 short items per bin (long labels overflow 390x844); the explanation goes in `ins:`.
  - `err`: the correction is one word that fits grammatically; starring the first word of the sentence is fine; never star the last word before the full stop.
  - `fill`/guided `mc`: at least 3 options.
  - A card row may end in digits; an Arabic line otherwise ends in an Arabic word.
  - Pattern of u2/u3: each concept = `tN` card, `sN` show, `gN` guided, then 2–4 independent questions; every unit ends with a test `<uid>lt` of cards k1–k3 and ~11 questions with `rc:`.
  - Exercise units (`-x`): exercise lesson with two cards, then a cumulative review; exercises whose answer the book does not print (e.g. «أعلل الهجرة من الريف إلى المدينة») are excluded; «أعلل توطين البدو» is taught from what the state does (water, feed, schools) and the Bedouin difficulties.
  - Sticker pictures used: u1-1 house, u1-2 sunny, u1-3 rainy, u1-x book, u2-1 clock, u2-2 arrow_right, u3-1 camel, u3-2 house, u3-x bee.

- **Notes from u4–u5 (v1.4):**
  - A `tf` key is written `| true |` or `| false |` followed by `| ex:`; `err` may star the first word.
  - A lesson whose `rc:` would point at a card from another lesson gets a local reminder card `r1 tell`.
  - Exercise units (`-x`): lesson `xl1` (cards r1–r3, q1…) + cumulative review `xlr` (cards k1–k3, a1…), no guided steps; production 40%+.
  - Exercises that name items the book does not print (a castle, a ministry name, the number of governorates, date of martyrs' day, administrative titles) are excluded or rewritten with printed items only; the reason is in the inventory.
  - Unit 5 martyrs lesson: only the definitions, the two verses (in `order` only), the martyr's standing and the printed history note; the photo and its questions, the free-writing and local-names questions are excluded.
  - Sticker pictures used (all units): u1-1 house, u1-2 sunny, u1-3 rainy, u1-x book, u2-1 clock, u2-2 arrow_right, u3-1 camel, u3-2 house, u3-x bee, u4-1 apple, u4-2 bird, u4-x fish, u5-1 arrow_up, u5-x cat.

## Change log

- **1.0** (4 Nov 2026): first version, from the whole book text (`texts/social-g4/book.md`) and its contents table; approved by the user: 14 units grouped by topic, no `u2-x`, the martyrs lesson from its concepts only, map and opinion work excluded, old figures with their year.
- **1.1** (4 Nov 2026): notes from building u1-1 (picture build, question picture size, `err` full stop, lesson size); lesson map unchanged.
- **1.2** (4 Nov 2026): notes from u1-2 and u1-3 (err prefix rule, counts, sticker pictures, text-only units, tables as cards); lesson map unchanged.
- **1.3** (4 Nov 2026): notes from u1-x to u3-x (rc rule, sort/err/fill limits, unit pattern, exercise exclusions, stickers); lesson map unchanged.
- **1.4** (4 Nov 2026): notes from u4-1 to u5-x (tf/err forms, local reminder card, exercise-unit pattern, exclusions, martyrs lesson, stickers); lesson map unchanged. All 14 units built.
