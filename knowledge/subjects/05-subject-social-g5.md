# Subject style: Social studies, grade 5 (`social-g5`)

> أسلوب مادة الدراسات الاجتماعية للصف الخامس وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط، والفخاخ، ومعالجة أخطاء الكتاب ومعلوماته القديمة، والمحتوى الحساس، والمستبعَد، وحدود المحرّك.
> المصدر كتاب العام مفرَّغاً بالطريقة «أ» في Drive (`social-g5-book.md`، ص ١–١٤٤، بلا تشكيل، والصور موصوفة). في الكتاب أرقام خاطئة أو قديمة أكثر من المعتاد، ولها قسم خاص.

**Version 1.1** · 24 Dec 2026 · all 21 units built (see «As built») · 1.0 approved by the user the same day («اعتمد وابدأ بالبناء وحدة وحدة حتى تنتهي»): every point marked (ask) takes the proposal written here; all units are built one after another without stopping

This file is for this subject only. General rules: `01`, `03`, `04`. Closest precedent: `social-g4` (same subject, one grade earlier: units grouped by topic, revision units from the book's exercise pages, partial diacritics, Eastern digits). Its patterns and format notes are reused here unless this file says otherwise.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "social-g5", "subject": "social", "grade": 5, "title": "الدراسات الاجتماعية", "source": "كتاب الدراسات الاجتماعية، الصف الخامس الأساسي، كتاب العام (وزارة التربية والتعليم، ٢٠٢٥–٢٠٢٦): الوحدات ١–٥ (ص ٧–١٤٤)."}
```

- No `digits` field: Eastern digits (١٢٣) everywhere (the engine drops the field from a course added through the parent panel).
- Lesson source `social-g5-<unit>.hud`; delivered `deliver/social-g5-<unit>.hudhud.json`.

## Lesson map (approved)

The book: five units, 26 lessons of 3–8 pages, each closed by «التدريبات والأنشطة». Units 1–4 also have «الأسئلة التقويمية للوحدة»; unit 5 has none. No distribution plan is printed, so the order is the book's. Book lessons are grouped by topic into Hudhud units of 1–2 book lessons; a long book lesson gives two Hudhud lessons; each unit ends with a unit test (`<uid>lt`, P19 in its `social-g4` form); each «الأسئلة التقويمية» is a revision unit ending with a cumulative review (`<uid>lr`, P20).

- Unit id `u<book unit>-<group>`; revision `u<book unit>-x`. Lesson ids `u1-1l1`…, `u1-1lt`, `u1-xl1`, `u1-xlr`.
- `order` = 1000 × book unit + 10 × group; revision 1000 × unit + 900.
- `label` = «الْوَحْدَةُ الْأُولَى: الدَّرْسَانِ ١–٢» (one lesson: «الْوَحْدَةُ الْأُولَى: الدَّرْسُ الْخَامِسُ»); revision «الْوَحْدَةُ الْأُولَى: الْأَسْئِلَةُ التَّقْوِيمِيَّةُ». `title` = the book lessons' names, shortened to their topic where the printed title is a whole sentence, joined by «، ».

| Unit id | order | Book lessons | Pages | Hudhud lessons (estimate) |
|---|---|---|---|---|
| u1-1 | 1010 | الأولى ١ الأرض أحد كواكب المجموعة الشمسية · ٢ شكل الأرض وإحداثياتها وبنيتها | ٨–١٧ | 4 (galaxy, Sun and planets; why life on Earth, shape and dimensions; latitude, longitude, coordinates; Earth's layers) + test |
| u1-2 | 1020 | ٣ الأرض في حركة مستمرة · ٤ القمر | ١٨–٢٧ | 4 (rotation, day and night; revolution and seasons; the Moon, its phases and surface; eclipses) + test |
| u1-3 | 1030 | ٥ المجموعات المكانية الكبرى (اليابس والماء) | ٢٨–٣٤ | 3 (land, oceans, seven continents; Asia and Africa; the Americas and Europe) + test |
| u1-4 | 1040 | ٦ العصور التاريخية · ٧ حقوق الإنسان | ٣٥–٤٢ | 3 (prehistoric ages; writing, the two calendars; the child's rights) + test |
| u1-x | 1900 | الأسئلة التقويمية للوحدة الأولى | ٤٣–٤٤ | 1 + cumulative review |
| u2-1 | 2010 | الثانية ١ الموقع المتميز | ٤٦–٥١ | 2 (location, natural borders, the two straits; Bilad al-Sham, Iraq and the Peninsula) + test |
| u2-2 | 2020 | ٢ إبلا وماري وأوغاريت · ٣ الأنباط وتدمر | ٥٢–٦٠ | 4 (how civilisations arise, Ebla; Mari and Ugarit; the Nabataeans; Palmyra and the two scripts) + test |
| u2-3 | 2030 | ٤ حضارة العراق القديم | ٦١–٦٥ | 2 (the states and their kings; the achievements) + test |
| u2-4 | 2040 | ٥ حضارة شبه الجزيرة العربية · ٦ أنظمة الحكم | ٦٦–٧٢ | 3 (migration and Kinda; Yemen's kingdoms; systems of government) + test |
| u2-x | 2900 | الأسئلة التقويمية للوحدة الثانية | ٧٣، ٧٥ | 1 + cumulative review |
| u3-1 | 3010 | الثالثة ١ بيئات شبه الجزيرة العربية · ٢ مواردها وأنشطتها | ٧٦–٨٧ | 4 (west coast and Sarat mountains; plateaus, desert, east coast; underground wealth and population; activities and solar energy) + test |
| u3-2 | 3020 | ٣ الإسلام نقطة تحول تاريخي | ٨٨–٩٢ | 3 (before Islam, the Prophet's ﷺ birth and family; revelation and the stages of the call; the Hijra, founding the state, the timeline) + test |
| u3-3 | 3030 | ٤ منجزات الخلافة الراشدية · ٥ الإسلام قيم ونظام حياة | ٩٣–١٠٠ | 3 (the four caliphs and the conquests; administration, army, economy; Islam's values) + test |
| u3-x | 3900 | الأسئلة التقويمية للوحدة الثالثة | ١٠١ | 1 + cumulative review |
| u4-1 | 4010 | الرابعة ١ بيئات بلاد الشام | ١٠٣–١٠٧ | 2 (coast and western mountains; valleys, eastern mountains, inner plains and badia) + test |
| u4-2 | 4020 | ٢ موارد بلاد الشام وأنشطتها | ١٠٨–١١٥ | 3 (underground wealth and population; farming, industry, trade; clean energy and desertification) + test |
| u4-3 | 4030 | ٣ الخلافة الراشدية في بلاد الشام · ٤ الدولة الأموية ومنجزاتها | ١١٦–١٢٢ | 3 (Yarmouk and administration; Mu'awiya and Damascus; Abd al-Malik's arabisation, the economy) + test |
| u4-4 | 4040 | ٥ الدولة الأموية في أقاليم واسعة | ١٢٣–١٢٧ | 2 (army, fleet and conquests; thought, art, and the fall) + test |
| u4-x | 4900 | الأسئلة التقويمية للوحدة الرابعة | ١٢٨–١٢٩ | 1 + cumulative review |
| u5-1 | 5010 | الخامسة ١ بيئات العراق · ٢ موارده وأنشطته | ١٣١–١٤٠ | 4 (mountains, plains, marshes; rivers, western plateau, climate; oil and population; activities and pollution) + test |
| u5-2 | 5020 | ٣ منجزات الخلافة الراشدية والأموية في العراق | ١٤١–١٤٤ | 2 (the battles and leaders; Kufa and Basra, farming, trade, art) + test |

21 Hudhud units, about 55 lessons + 17 tests + 4 cumulative reviews. No unit: the introduction, book map, lesson map and contents (pp. 1–6), the unit openers (pp. 7, 45, 74, 102, 130; their opening sentence may serve the guide card). No `u5-x`. The lesson «الديمقراطية حكم الشعب نفسه بنفسه» named on p. 130 is not in the book.

## Source and inventory

- **The text:** `social-g5-book.md` in the subject's Drive folder (`1GQQnflfs93mi1Zbr0JOETWkts19bP8BZ`) with `social-g5-map.txt`. Markdown: `## الصفحة …` with the printed number; `> ` a framed box; pictures in `[ ]`; the book's errors at the end. Not in the tutor skill; build from Drive.
- **What an item is:** the framed main idea of a lesson; each definition; each content sentence carrying a fact; each framed note; each row of a table, line of a diagram or timeline; each item of «التدريبات والأنشطة» and of the evaluation questions; each question on a figure or map («اقرأ الشكل…»).
- **As built, the item id is `<page>.<n>`** (sentence number on the page, from an automatic list of the page's sentences) and `<page>.V<n>` for an added item of a revision unit. The scheme first planned was: `<page>.<box><n>.<item>` with the item's own page (the converter adds `p`): `0` the lesson's framed main idea · `S` content sentences · `K` a framed note · `F` a figure, chart, diagram, timeline or map and its questions · `V` questions put to the pupil in the text (برأيك، حاول…) · `T` an exercise (T1 = exercise 1) · `W` evaluation questions (W1 = question 1) · `D` a quoted document. Examples: `9.K1.1`, `14.F8.4`, `16.T1.3`, `92.F1.2`, `127.T3.1`.
- **Question reference:** `@src ص ١٤، دوائر العرض` · `@src ص ١٦، التدريبات ١` · `@src ص ٤٣، الأسئلة التقويمية ٤`.
- **Keys:** used only when printed, or forced by the printed text or the described figure with no other reading (as `social-g4`); the card shows the sentence it rests on. Anything debatable is excluded with its reason.
- **Map and picture questions:** no page needs asking. What a description or the lesson's text names is kept as text; positions are not asked.

## Usual unit structure

1. **Guide card:** «مَاذَا سَنَتَعَلَّمُ؟» with an explanation of the unit's ideas (not its text), one table of terms, one warning.
2. Each content section is a concept: `tell` (at most two sentences and a `row:` table) → `show` on a case **not** asked → a guided question → independent ones. Content first, then the lesson's «التدريبات», with `rc:` when the concept is earlier.
3. The unit test; in `-x` units, the exercise lesson (cards `r1…`) then the cumulative review (cards `k1…`).

**Patterns, all from `social-g4` / `social-g3`:**
- **Term ⇔ definition** (المجرة، القطر القطبي، الزقورات، الأسطول، التصحر، الدستور) → `match`, `mc`, `letters` on the term. «أكتب المفهوم الذي تدل عليه العبارة» → `letters` or `fill`.
- **Place, ruler or state ⇔ its feature** (إبلا ⇔ المكتبة، أوغاريت ⇔ الأبجدية، حمورابي ⇔ القانون، قتيبة ⇔ ما وراء النهر) → `tell | kind: words`, `match`, `mc`, `fill`.
- **Diagram to complete** (moon phases, the continents by area, landforms, powers of the state) → `order` with `joiner: " ← "` when it has an order, otherwise `sort` into its boxes.
- **Timeline** → `order` from the oldest; `num` on a difference between two printed years; only non-overlapping dates in one `order`.
- **«فسر / بم تفسر»** → `mc` «لِمَاذَا…؟» with the printed reason and two wrong ones, or an `order` of reason chunks.
- **«✓ أو صحح المغلوطة»** → `tf` for a true statement; for a false one, `err` with the wrong word starred and the book's correction.
- **Table or chart** (diameters, population) → `num` on a value or difference, `mc` on the biggest or smallest.
- **Classification** («أصنف الحضارات في مناطقها»، متجدد / غير متجدد، المكي / المدني) → `sort`, at most three bins with short labels.
- **Document** (Abu Bakr's advice p. 95; the Aqaba pledges p. 90; the women of Yarmouk p. 98) → a `reading` card with the printed text and its source, then `mc` on what it says.

**Production** 40%+ aimed at, never under 20%.

## Language and display

- Everything in Arabic; the child addressed with `[[masc|fem]]`.
- Diacritics as in `social-g4`: only where ambiguous, and **on every term and proper name the first time a card presents it** (إِهْلِيلَجِيّ، غِرِينِتْش، إِبْلَا، أُوغَارِيتُ، الْأَنْبَاطُ، حَمُورَابِي، الزَّقُّورَاتُ، السَّرَاةُ، الْكَرَادِيسُ، قُتَيْبَةُ، الْأَهْوَارُ).
- Terms as printed (الوطن العربي في آسيا، بلاد الرافدين، مضيق باب السلام، الحركة المحورية / الانتقالية). «باب السلام» gets one note: «يُسَمَّى أَيْضًا مَضِيقَ هُرْمُزَ» (the name on the book's map, p. 76).
- **The Prophet's name** always with «ﷺ»; the Companions with their full printed names. No picture of any of them. A religious text is quoted only as printed, never in `err:` or as word tiles.
- Numbers in Eastern digits; units in words («كِيلُومِتْرًا»); years «م»، «ق.م»، «هـ» with their word when a line would end on them. Degrees in words («٢٣٫٥ دَرَجَةً»). An Arabic line ends with an Arabic word.
- Dated figures keep their year (Syria's oil 2008, populations 2005 and 2010) and are never presented as today's.
- **Pictures:** raw svg, one Python file per unit (`social-g5-<unit>_pics.py`), only where the picture is the evidence: the Solar System in order; the circles of latitude; the half-circles of longitude; Earth's layers (numbered copy for the question); day and night; the four seasons; the moon phases; the two eclipses; the Karadis formation; the west–east section of Bilad al-Sham; bar charts. Short Arabic labels allowed on cards, as in `social-g4`; a label never names the answer of its own question.

## Book errors and outdated facts (approved)

Principle, from the user's decisions in `science-g3` (15 Dec 2026): a wrong statement is neither taught nor asked. Printing and language errors are corrected silently in the game and reported (list at the end of the book file).

**1. Corrected, because the book itself gives the right one**
- p. 11: the farthest planet has no right option (Neptune is missing, Pluto is offered). Options rebuilt with نبتون (p. 9).
- p. 34: the European plain runs from the Urals to the **western coasts** (p. 32), not to the Alps.
- p. 69: «يوسف ذو يزن» in the options is replaced by a king the lesson names (يوسف ذو نواس).

**2. Left out: not shown, not asked**
- p. 10: Jupiter 16 moons, Saturn 9 (old counts; many more are known). Taught: moons follow planets; Earth has one; Jupiter and Saturn have many.
- p. 30: Everest «٨٨٨٤ م» (digits swapped; 8848–8849). Taught: the highest peak in the world, without the number.
- p. 36: farming and houses under «العصر الحجري الوسيط» (accepted: the Neolithic, «الحديث»). Taught: الصيد والنار ← الزراعة والاستقرار ← النحاس, and farming led to settling; no question says which Stone Age knew farming.
- pp. 37–38: writing invented «٣٢٠٠» and «٣٥٠٠» BC on facing pages. Taught as the line between the two eras; the year is not asked.
- p. 40: the article numbers under the children's rights (the disabled child is article 23, not 33). The rights are taught, the numbers dropped.
- p. 77: corals live in water «لا تزيد حرارتها على ٢٠ درجة» (they need warm water). Taught: a clean sea environment, harmed by waste.
- p. 90: arrival in Yathrib on «الثاني» of Rabi' al-awwal (well known: the twelfth). Taught: ربيع الأول، عام ٦٢٢م.
- p. 92: the conquest of Mecca under 9 AH (it was 8 AH), and Mu'ta as a «غزوة» although the box defines one as a battle the Prophet ﷺ took part in. Asked in order: بدر، أحد، الخندق، الحديبية، خيبر، تبوك; Mecca on the card with ٨ هـ, Mu'ta not asked.
- p. 98: Sumayya bint Khayyat among the women known for fiqh and hadith. Only السيدة عائشة is asked.
- p. 106: the Golan «١٨٠٠٠ كم²» (about 1,860). The area is dropped.
- p. 121: the picture titled «الدينار» shows a silver-coloured coin. Not used; دينار = ذهب، درهم = فضة is asked from the text.
- p. 126: the Umayyads' end «١٣٢ هـ / ٧٤٩ م» (usually 750). Only the Hijri year is asked.
- pp. 20, 38: the time-zone map (clocks and dates disagree) and the calendar page: excluded.

**3. Outdated: p. 71, the system of government in Syria**
- The book says the president is elected by the people for **seven years**. Since the constitutional declaration of 13 March 2025 the country is in a five-year transitional period (International IDEA, Human Rights Watch).
- Proposed: teach the general ideas (constitution, authority, head of state; monarchy and republic; the three powers) and that Syria is a republic; do not ask how its president is chosen or for how long.

## Sensitive content (approved)

- **Violations of children's rights (pp. 41–42).** Proposed: teach the four rights (play and learning, health, special care, protection from harmful work) and the definition that taking them away is a violation, with one printed, non-violent example (الهجمات على المدارس ⇔ حق التعليم). The boxes on killing, torture and chemical weapons, the photos, and exercises 2 and 4 are excluded as unsuitable for ten-year-old children, not for their political position; the parent can discuss them from the book.
- **The occupied Golan and Palestine (pp. 106, 110):** the facts as printed («أرض عربية سورية»، «القدس عاصمة فلسطين»); slogans not quoted, no opinion asked.
- **The war on Iraq and radiation (pp. 136, 138–140).** Proposed: one card (polluting weapons in the 2003 war spread radioactive matter that harms people and the environment) and one or two questions on the idea of pollution. Excluded: the box on American control of oil, the caricature and its essay, the ruined-street photos, the percentages of cancer and birth defects.
- **Conquests:** in the book's words («تحرير»، «فتوحات») as places, leaders and order; no question praises or condemns.
- **Shura, democracy and hereditary rule (pp. 71, 94, 120, 126):** definitions as printed; comparisons and opinions excluded.

## Traps specific to this subject (each gets an independent question when its unit comes)

**Unit 1**
- The Sun is a **star**; planets are dark and take light from it. Biggest المشتري, smallest عطارد; Earth third; المجرة is wider than المجموعة الشمسية.
- Rotation is west → east, against the clock's hands; الزهرة turns the other way around itself.
- Equatorial diameter (12757) > polar (12714), difference 43 km: flattened at the poles. Circumference 40076 km; area 510 million km².
- Latitude: full circles, shrinking to the poles, 178, for climate zones. Longitude: equal half-circles, 360, for time. السرطان north, الجدي south (both 23.5). Damascus: 36 east, 33 north.
- Layers from outside: القشرة ← الغطاء ← النواة الخارجية ← النواة الداخلية.
- Rotation (24 hours) → day and night, time differences; revolution (365¼ days) → seasons. The **tilt** stays fixed. Summer: rays on السرطان; winter: on الجدي; spring and autumn: on the equator, equal day and night.
- The Moon reflects sunlight; 29.5 days = a lunar month. Phases: هلال ← تربيع أول ← أحدب ← بدر ← أحدب ← تربيع ثانٍ ← هلال. Dark spots = craters and basins, bright = mountains.
- كسوف الشمس: the **Moon** in the middle; خسوف القمر: the **Earth** in the middle, at full moon. Never look at the Sun directly.
- Water 71%; the Pacific is the largest ocean. Continents by area: آسيا ← إفريقيا ← أمريكا الشمالية ← أمريكا الجنوبية ← القطبية الجنوبية ← أوروبا ← أستراليا (the chart's name; the text says إقيانوسيا).
- المسيسبي is North American; الأمازون flows into the **Atlantic**; الألب in Europe, الأنديز in South America, الأطلس in Africa.
- تاريخ = what happened; تأريخ = recording it. Writing divides prehistory from history. الميلادي from the birth of Christ, الهجري from the Hijra (622).

**Unit 2**
- باب السلام: the Arabian Gulf → the Indian Ocean; باب المندب: the Red Sea ↔ the Indian Ocean. Borders: طوروس north, زاغروس and the Gulf east.
- **بلاد الشام**, not the Peninsula, is Iraq's only outlet to the Mediterranean; Iraq has one sea outlet (أم قصر).
- إبلا (تل مرديخ، إدلب: the library) / ماري (تل الحريري، الفرات: the palace of زمري ليم) / أوغاريت (رأس شمرا، اللاذقية: the alphabet, **sea** trade).
- الأنباط: البتراء cut in rock, **land** trade, الحارث الثالث. تدمر: the spring, the caravans, أذينة and زنوبيا; جوليا دومنا is from **Homs**.
- المسماري (Sumerians, reed on clay) / الآرامي (22 letters, right to left, Palmyra) / المسند (Yemen, Kinda).
- Iraq: سومر (south, writing, plough) / أكاد (شروكين) / بابل (حمورابي) / آشور (north; آشور then نينوى; سمورامات، آشور بانيبال) / الكلدانية (نبوخذ نصر، بابل). The dates of the Assyrian and Babylonian states overlap: never in one `order`.
- Yemen: معين (قرناو) / سبأ (مأرب، بلقيس) / حمير (ظفار، ذو نواس). كندة: الفاو, in the north of the Peninsula as printed.
- ملك: hereditary, long; رئيس: elected, for a set period. التشريعية ⇔ مجلس الشعب، التنفيذية ⇔ رئيس الجمهورية ومجلس الوزراء، القضائية ⇔ وزارة العدل.

**Unit 3**
- السراة north → south: الحجاز ← عسير ← اليمن (the highest peak, النبي شعيب, in Yemen's); rain decreases **towards the north** (1000 → 200 mm). تهامة widens to the south.
- Inner plateaus north → south: الحماد ← نجد ← الربع الخالي. الجبل الأخضر is green, in Oman.
- Oil: around the Gulf, land and sea fields, **not** renewable. Metals in the centre and west. Palms first among crops; coffee, grain and fruit in the mountains.
- People gather at the edges, the oases and the holy cities; the oil towns grew in spite of nature.
- Guardians in order: أمه آمنة ← جده عبد المطلب ← عمه أبو طالب. Revelation in **غار حراء**, at forty.
- First believers: أبو بكر (men), خديجة (women), علي (the young). Secret call three years, open call ten; then الدور المدني.
- First Aqaba pledge 12; second 73 men and two women. Four foundations of the state: المسجد، المؤاخاة، الصحيفة، الجيش.
- Caliphs from the timeline: أبو بكر 11 هـ, عمر 13, عثمان 23, علي 35–40.
- Registers: Greek in Bilad al-Sham, Persian in Iraq, Coptic in Egypt. ديوان الجند (عمر) vs ديوان الخراج; الكراديس (خالد). The judge settles disputes, he does not lead the state.

**Unit 4**
- رأس البسيط in **Syria**, خليج عكار in Lebanon, رأس الكرمل in Palestine. الغاب and البقاع lie in the valley zone.
- Coast: hot summer, mild winter. Western mountains: mild summer, cold winter, **the most rain**. Inner plains: the widest zone; the badia over half the area.
- القرنة السوداء the highest peak (3088 m), البحر الميت the lowest place; جبل الشيخ is in the **eastern** range.
- Oil in Syria's north-east; phosphate in Syria, Jordan and Palestine; salt in the Dead Sea. All non-renewable.
- Trade is important «ولاسيما في **لبنان**»; deficit = imports heavier; it is cut by raising **exports**.
- Desertification: overgrazing, cutting trees, moving sands.
- معاوية: Damascus the capital, the post, ديوان الخاتم; عبد الملك: arabising registers, coins and الطراز. Abd al-Malik's «تعريب النقود» and the Rashidun's first coins (p. 96) are never asked side by side.
- Leaders: عقبة ⇔ المغرب، القيروان · طارق ⇔ الأندلس · قتيبة ⇔ ما وراء النهر، مرو · محمد بن القاسم ⇔ السند. The fleet was built by معاوية as governor in **عثمان's** time.

**Unit 5**
- سهول الجزيرة north of Baghdad, السهل الفيضي (السواد) south. The rivers near each other at بغداد, meet at **كرمة علي** → شط العرب → the Gulf.
- Heat falls northwards, rain rises northwards; Mediterranean forest on the mountains, reeds and papyrus in the marshes; the western plateau continues بادية الشام.
- Oil: الموصل، كركوك، البصرة. Exports: oil and dates; imports: machines and medicines. Population 5 → 27 million (1947–2005); 1989–2001: +6 million.
- خالد under أبو بكر; سعد بن أبي وقاص under عمر, القادسية; النعمان بن مقرن, نهاوند (21 هـ), which opened Persia.

## As built (24 Dec 2026)

- **Totals:** 21 units, 76 lessons (55 lessons, 17 tests, 4 cumulative reviews), 867 exercises; 1050 inventory items: 708 practised, 133 in worked examples, 209 excluded with a reason. Production (`order`, `letters`, `sort`) is 40–55% in every lesson.
- **Exercises per unit:** u1-1 58 · u1-2 57 · u1-3 46 · u1-4 46 · u1-x 22 · u2-1 33 · u2-2 57 · u2-3 34 · u2-4 48 · u2-x 24 · u3-1 57 · u3-2 46 · u3-3 45 · u3-x 20 · u4-1 35 · u4-2 46 · u4-3 46 · u4-4 35 · u4-x 21 · u5-1 57 · u5-2 34.
- **Figures** (our own SVG, all looked at; no maps copied, no people): solar system, latitudes, longitudes, Earth's layers, day and night, seasons, moon phases, two eclipses, continents by area, a compass board of borders, areas of the three regions, sections of the Peninsula and of Bilad al-Sham west to east, plateaus north to south, the caliphs' timeline, the army's parts, population bars, the trade scale, dinar and dirham, the two rivers, Iraq's population. A figure used in a question has a numbered twin without the names.
- **Stickers used:** sunny (u1-1, u1-2), arrow_up (u1-3, u4-4), clock (u1-4, u3-3, u5-2), book (u1-x, u2-3, u2-x, u3-2, u4-x), arrow_right (u2-1), house (u2-2, u2-4, u4-3), camel (u3-1, u3-x), rainy (u4-1), bee (u4-2), fish (u5-1).
- **Decisions while building:** the Akkadians in central Iraq is taken as forced (south and north are printed for the others); Assyrian dates are never in one `order` with the Babylonian ones; a card on terraces was added in u2-4 from p. 83; the sentence that the trade balance «reached equilibrium» is left out; the radiation card (p. 139) keeps the idea and a safety rule, without percentages.
- **`order` rule learnt here:** a list of equals joined by «و» (soil, water, climate) has two right orders, so it is turned into cause → result, or its members share one chunk.

## Fixed people and scenes

None registered. Historical people are text only; no face is drawn.

## Excluded, with reasons (starting set)

- **Map work** (locating, tracing, numbered maps pp. 34, 44, 129; coordinates on the globe p. 17): no map in the engine; the facts the text prints are kept.
- **Uncertain chart figures** (p. 110, Lebanon 1950 and others marked «؟»): Syria and Jordan are used instead.
- **Manual and home activities:** drawing, clay tablets, collecting pictures, visits, acting, essays, wall magazine.
- **Opinion** («برأيك»، «ما موقفك»، «بين رأيك»), kept only where the next line of the book prints the answer.
- **Answers not printed:** the hottest and coldest planets (p. 9), other wonders of the world, Arab monarchies (pp. 70, 75), today's counterpart of ديوان الجند, mushroom rocks (p. 79), the decline of pearl fishing (p. 86), the 2010 population of Iraq (p. 137), Aramaic vs cuneiform beyond the printed features.
- **Two possible answers:** «استقرت الجيوش في الثغور فقط» (p. 127).
- **The Ugaritic alphabet table and writing one's name** (p. 56): the signs are not copied.
- Statements not contradicted by a source but too particular to test (the camel's gait p. 79, Kuwait's solar output p. 86, cloudy days p. 113): at most a «هَلْ تَعْلَمُ؟» row.

## Engine features needed

1. **No map question** (tap a place). Substitute: facts in words; simple drawn figures.
2. **No «complete the diagram» question.** Substitute: `order` or `sort`.
3. **`digits` dropped from a course added through the parent panel:** Eastern digits throughout.

## Change log

- **1.0** (24 Dec 2026): first version, from the whole book text (`social-g5-book.md`, pp. 1–144) and its map; `social-g4` and `social-g3` as precedents. Approved by the user: the grouping into 21 units, the treatment of the book's errors and outdated facts, the sensitive content.
- **1.1** (24 Dec 2026): the whole course built in the same conversation, without stopping, by the user's order; added «As built»: totals, figures, stickers, decisions, the item id used, the `order` rule.
