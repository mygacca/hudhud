# Subject style: Social studies, grade 6 (`social-g6`)

> أسلوب مادة الدراسات الاجتماعية للصف السادس وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط، والفخاخ، ومعالجة أخطاء الكتاب ومعلوماته القديمة، والمحتوى الحساس، والمستبعَد، وحدود المحرّك.
> المصدر كتاب العام مفرَّغاً بالطريقة «أ» في Drive (`social-g6-book.txt`، ص ١–١١٦، بتشكيل جزئي، والصور موصوفة).

**Version 1.1** · 24 Dec 2026 · 1.0 approved by the user the same day («اكمل»): every point takes the proposal written here; 1.1 adds the «As built» notes

This file is for this subject only. General rules: `01`, `03`, `04`. Closest precedent: `social-g5` (same subject, one grade earlier: units grouped by topic, a unit test in every unit, revision units from «الأسئلة التقويمية», Eastern digits, own SVG figures). Its patterns and format notes are reused unless this file says otherwise.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "social-g6", "subject": "social", "grade": 6, "title": "الدراسات الاجتماعية", "source": "كتاب الدراسات الاجتماعية، الصف السادس الأساسي، كتاب العام (وزارة التربية والتعليم، ٢٠٢٥–٢٠٢٦): الوحدات ١–٥ (ص ٧–١١٦)."}
```

- No `digits` field: Eastern digits everywhere (the engine drops the field from a course added through the parent panel).
- Lesson source `social-g6-<unit>.hud`; delivered `deliver/social-g6-<unit>.hudhud.json`.

## Lesson map (approved)

The book: five units, 22 lessons of 3–8 pages, each closed by «التدريبات والأنشطة». Units 1–4 have «الأسئلة التقويمية»; unit 5 has none. No distribution plan is printed, so the order is the book's. Book lessons are grouped by topic into Hudhud units of 1–2 book lessons; each unit ends with a unit test (`<uid>lt`); each «الأسئلة التقويمية» is a revision unit ending with a cumulative review (`<uid>lr`).

- Unit id `u<book unit>-<group>`; revision `u<book unit>-x`. Lesson ids `u1-1l1`…, `u1-1lt`, `u1-xl1`, `u1-xlr`.
- `order` = 1000 × book unit + 10 × group; revision 1000 × unit + 900.
- `label` = «الْوَحْدَةُ الْأُولَى: الدَّرْسَانِ ٢–٣» (one lesson: «الْوَحْدَةُ الْأُولَى: الدَّرْسُ الرَّابِعُ»); revision «الْوَحْدَةُ الْأُولَى: الْأَسْئِلَةُ التَّقْوِيمِيَّةُ».

| Unit id | order | Book lessons | Pages | Hudhud lessons (estimate) |
|---|---|---|---|---|
| u1-1 | 1010 | الأولى ١ الوطن العربي في أفريقيا | ٨–١٤ | 3 (location, borders, the three sea passages; Nile Valley and the Horn; Libya and the Maghreb) + test |
| u1-2 | 1020 | ٢ مصر هبة النيل · ٣ حضارة مصر القديمة | ١٥–٢٤ | 5 (the Nile, central rule, Mina; the three states; farming, seasons, industry; architecture and writing; sciences, numbers, mummification, ties with Syria) + test |
| u1-3 | 1030 | ٤ حضارة قرطاجة | ٢٥–٢٩ | 2 (founding, trade and ships; politics, art, wars) + test |
| u1-4 | 1040 | ٥ الدولة مفهومها ومقوّماتها | ٣٠–٣٤ | 2 (the state, its three pillars, Syria; authority, services, food security, the table) + test |
| u1-x | 1900 | الأسئلة التقويمية للوحدة الأولى | ٣٥ | 1 + cumulative review |
| u2-1 | 2010 | الثانية ١ تضاريس وادي النيل وبيئاته | ٣٧–٤١ | 2 (Red Sea plains, Eastern Desert, Sinai; the Nile, its climates and plants, Western Desert) + test |
| u2-2 | 2020 | ٢ موارد وادي النيل | ٤٢–٤٨ | 3 (underground wealth, population, cities; farming; industry and trade) + test |
| u2-3 | 2030 | ٣ تحرير مصر · ٤ إنجازات العرب المسلمين | ٤٩–٥٤ | 3 (Egypt before and during the conquest; Nubia; administration, economy, building) + test |
| u2-4 | 2040 | ٥ تضاريس القرن الأفريقي · ٦ موارده | ٥٥–٦٤ | 4 (coasts and plains; the two rivers, the mountains; population, cities, crops; animals, fishing, industry, trade) + test |
| u2-x | 2900 | الأسئلة التقويمية للوحدة الثانية | ٦٥ | 1 + cumulative review |
| u3-1 | 3010 | الثالثة ١ الأسرة · ٢ المؤسّسات | ٦٧–٧٥ | 3 (the family; family and school; institutions: meaning, kinds, elements) + test |
| u3-2 | 3020 | ٣ المؤسّسات الثقافية | ٧٦–٧٩ | 2 (culture and its institutions; Alexandria's library, Ukaz) + test |
| u3-x | 3900 | الأسئلة التقويمية للوحدة الثالثة | ٨٠ | 1 + cumulative review |
| u4-1 | 4010 | الرابعة ١ تضاريس ليبيا وبيئاتها | ٨٢–٨٦ | 2 (coast, plains, northern heights; inner plateaus, the south, water) + test |
| u4-2 | 4020 | ٢ موارد ليبيا | ٨٧–٩١ | 2 (oil, population, cities; farming, the Great River, industry, trade) + test |
| u4-3 | 4030 | ٣ ليبيا قبيل التحرير وبعده · ٤ شخصيّات إسلامية | ٩٢–٩٨ | 3 (Libya before; the conquest, Kairouan, culture and economy; Nur al-Din and Omar al-Mukhtar) + test |
| u4-x | 4900 | الأسئلة التقويمية للوحدة الرابعة | ٩٩–١٠٠ | 1 + cumulative review |
| u5-1 | 5010 | الخامسة ١ تضاريس المغرب العربي · ٢ موارده | ١٠٢–١٠٩ | 4 (the two coasts; climates, plants, rivers; minerals, population, cities; farming, dams, industry, fishing) + test |
| u5-2 | 5020 | ٣ المغرب قبيل التحرير وبعده · ٤ الأندلس | ١١٠–١١٦ | 4 (the Maghreb before; the conquest and its leaders; al-Andalus before; its conquest and achievements) + test |

19 Hudhud units, about 48 lessons + 15 tests + 4 cumulative reviews. No unit: cover, plan, lesson map, contents (pp. 1–6) and the unit openers (pp. 7, 36, 66, 81, 101; their sentence may serve the guide card). No `u5-x`. «الإدارة المحلّية» (named on p. 101) is not in the book.

## Source and inventory

- **The text:** `social-g6-book.txt` in the subject's Drive folder (`1sYlFFFjTJ6pY5xjMExIrcjXHheUV45DH`) with `social-g6-map.txt`. Not in the tutor skill yet; build from Drive.
- **What an item is:** the framed idea of a lesson; each definition; each content sentence carrying a fact; each framed note; each row of a table, timeline or diagram; each item of the exercises and evaluation questions.
- **Item id:** `<page>.<n>` (sentence number on the page, from an automatic list), `<page>.V<n>` for an added item of a revision unit.
- **Question reference:** `@src ص ١٦، الشكل ٥` · `@src ص ١٤، التدريبات ١` · `@src ص ٣٥، الأسئلة التقويمية ٢`.
- **Keys:** only when printed, or forced by the printed text or described figure with no other reading. Anything debatable is excluded with its reason.
- **Flagged pages** (33, 53, 115): no page needs asking; what they carry beyond the text is excluded below.

## Usual unit structure

As `social-g5`: a guide card that explains; each content section a concept (`tell` → `show` on a case not asked → guided → independent); then the lesson's «التدريبات»; the unit test. In `-x` units: the exercise lesson, then the cumulative review.

**Patterns:** term ⇔ definition (`match`, `mc`, `letters`) · place, ruler or leader ⇔ its feature (`match`, `fill`) · timeline → `order` from the oldest, `joiner: " ← "` · «علّل / فسّر» → `mc` «لِمَاذَا…؟» with the printed reason · «✓ أو صحّح المغلوطة» → `tf`, or `err` with the correction · table → `num`, `mc`, `order` · classification → `sort`, at most three bins · concept map (p. 86) → `sort` or `order`.

**New for this book** (built from existing types, no engine change):
- **Egyptian numerals** (p. 23): a drawn number of strokes, arches and coils, and `num:` «مَا الْعَدَدُ؟»; the table of signs is on the card.
- **The double crown** (p. 16): a drawn white crown + red crown → the joined crown, `mc`.
- **Natural increase** (p. 89): births minus deaths per thousand, `num`.

**Production** 40%+ aimed at, never under 20%.

**`order` rule from `social-g5`:** a list of equals joined by «و» has two right orders, so it becomes cause → result, or its members share one chunk.

## Language and display

- Everything in Arabic; the child addressed with `[[masc|fem]]`. An Arabic line ends with an Arabic word.
- Diacritics only where ambiguous, and on every term and proper name the first time a card presents it (الْهِكْسُوسُ، حَتْشَبْسُوتُ، الْهِيرُوغْلِيفِيَّةُ، أَلِيسَارُ، هَانِيبَعْلُ، الْفُسْطَاطُ، دُنْقُلَةُ، شَبِيلِي، مَقْدِيشُو، سِرْت، زَلْطَن، لَبْدَةُ، الْفَانْدَالُ، الْقُوطُ).
- Names with several spellings get one: إريتريا (the book: أرتيريا / أريتريا / أريتيريا), تيبستي, سهل جفارة, العاصمة المثلثة, شبه الجزيرة الإيبيرية.
- **«الأمازيغ»** is the name used throughout. «البربر» appears once, on the card, as the name others gave them because they did not speak Greek or Latin (exercise p. 112).
- The Companions with «رضي الله عنه» on the card that presents them; no picture of any of them.
- Numbers in Eastern digits, units in words; years «م»، «ق.م»، «هـ» followed by a word at a line's end. Dated figures keep their year (populations 2011, 2012) and are never presented as today's.
- **Pictures:** our own SVG only where the picture is the evidence (`social-g6-<unit>_pics.py`): a compass board of borders; the three sea passages; areas of the four regions; ancient Egypt's timeline; the crowns; the three seasons; the numerals; the state's three pillars; Sinai between its two gulfs; the two rivers of the Horn; the pyramid of firms; Libya from north to south; the trade scale; the peoples of al-Andalus in order. A figure used in a question has a numbered twin without the names. No people, no maps copied.

## Book errors and outdated facts (approved)

Principle, from the user's decisions in `science-g3` and `social-g5`: a wrong statement is neither taught nor asked. Printing and language errors are corrected silently and reported (list at the end of the book file).

**1. Corrected, because the book itself (or its map) gives the right one**
- p. 13: Ceuta and Melilla «جزيرتان» → two **cities** on the Moroccan coast (the map on p. 110 shows Ceuta on the mainland).
- p. 34: Egypt's population 81,492,961 (the printed commas are misplaced); shown as «نَحْوَ ٨١ مليوناً عام ٢٠١٢».
- p. 77: the tasks printed under «وزارة التربية» belong to «وزارة الثقافة» (pp. 77, 79, 80).
- p. 109: iron mines in «الغرب والشرق» is the wrong statement; the text says «الشمال والغرب» (p. 106).
- p. 110: Kairouan «على البحر المتوسّط» → an inland city (map on the same page). Taught: from Kairouan to the Atlantic.
- pp. 95, 99: who named the Libyans → «المصريون القدماء» (p. 93).

**2. Left out: not shown, not asked**
- p. 10: the Roman canal «١١٧ ق.م» (Trajan ruled 98–117 **AD**). The other dates of the old canals may be ordered without it. The Nile Valley's area «٤ ملايين» counts Sudan before the separation: only the order of the four regions by area is asked, which does not change.
- p. 16: the Hyksos in 1730 BC fall after the printed end of the Middle Kingdom (1786). Taught: they occupied Egypt and Ahmose drove them out; the year is not asked. Kadesh: the treaty's content is asked, not its year.
- p. 20: the Avenue of Rams «في معبد أبي سنبل» (it is at Luxor). p. 26: «قرت حداشت» as «القرية أو المدينة» (known as «المدينة الجديدة»): the name is shown, its meaning not asked. The ox-hide story is told as a legend («تَرْوِي الْقِصَّةُ»).
- p. 33: the number of Arab states: the map counts Eritrea, which is not a member of the Arab League (22 members).
- pp. 37–45: maps of Sudan with the south inside. Taught in words, with the 2011 separation as printed on p. 44; no question places anything in «جنوب السودان».
- p. 39: rain «أكثر من ٢٠٠٠ ملم» in the south, and p. 45 / p. 107 «نصف السكان» in farming: not asked as numbers.
- p. 53: the picture titled Abd al-Malik's dinar is a Mamluk coin; p. 54: the minaret is Ibn Tulun's, not Amr's mosque. Neither is described or asked. The first fleet «built at al-Rawda» before ذات الصواري is doubtful (other histories date that shipyard later): al-Rawda ⇔ shipbuilding, and ذات الصواري ⇔ victory over the Byzantine fleet, are taught separately.
- p. 61: Somalia first among Arabs in bananas; p. 106: Algeria first among Arabs in gas (Qatar and Saudi Arabia produce more, 2025); p. 108: Tunisia's «أكبر غابة للزيتون في العالم»: rankings dropped, the products kept.
- p. 90: the aluminium complex at Zuwara (no source found that it was built): not asked.
- p. 94: Tangier «على الأطلسي» (it lies at the strait): name only.
- p. 97: Omar al-Mukhtar's execution «١٥ أيلول» (it was 16 September 1931): only the year.
- p. 103–104: the relief of the mountains and the desert plateau is missing from the book; question 2 p. 104 is excluded.
- p. 115: the arrows of Musa ibn Nusayr and al-Samh ibn Malik in France: excluded.

**3. Outdated: Syria's food security (pp. 32, 34)**
- The book says Syria «حقّقت أمناً غذائياً». FAO (28 Aug 2026) reports that the country still needs to import about 2 million tonnes of wheat and that acute food insecurity remains a major concern.
- Taught: teach what food security is, and that wheat, loans and fair prices to farmers support it; do not state or ask that Syria has it today.

## Sensitive content (approved)

- **The occupied lands (p. 33) and Palestine (p. 34, exercise 3).** As in `social-g5`: Palestine as an occupied Arab land, stated as a fact; the exercise's essay and its slogans excluded. The map's other «مناطق مغتصبة» (عربستان، طنب، أوغادين، جزر الكناري) are disputed claims with no text about them: not shown, not asked. Ceuta and Melilla: «مدينتان على ساحل المغرب تسيطر عليهما إسبانيا».
- **The American occupation of Iraq (p. 33).** excluded (a political box and an opinion question about killing scientists).
- **Arab unity (pp. 33–34).** one line as the book's idea («التعاون والاتحاد قوّة») and its printed exercise statement; no opinion question.
- **The state's legitimacy (p. 30).** shown on the card as printed (acceptance of the people, justice; and in the Islamic system establishing the religion first); not asked.
- **Omar al-Mukhtar (p. 97).** his resistance from 1911, the Green Mountain, his capture and martyrdom in 1931, the film by مصطفى العقّاد; the manner of execution is left out. Shawqi's verses are not copied into the game: the card says he wrote an elegy for him.
- **Religions and gods** (p. 28 Carthage, p. 23 Anubis, pp. 94, 111 Christianity): facts of history only, one row at most; the persecution of Christians not detailed.
- **Mummification (p. 23):** purpose and materials (النطرون، الكتّان), no description of a body.
- **Conquests:** in the book's words («تحرير»، «فتح») as places, leaders, order and reasons; no question praises or condemns.
- **The family (pp. 67–70):** the definition as printed, with its wider form; no question assumes the child lives with both parents, and no personal question about the home.

## Traps specific to this subject (each gets an independent question when its unit comes)

**Unit 1**
- قناة السويس joins the Red Sea and the Mediterranean; جبل طارق joins the Mediterranean and the Atlantic; باب المندب faces the Horn. The Suez Canal is the Nile Valley's, جبل طارق the Maghreb's (exercise p. 14).
- Areas: المغرب العربي ← وادي النيل ← ليبيا ← القرن الأفريقي. Libya is a region of **one** state; it links the Nile Valley with the **Maghreb**, not with the Horn.
- مصر العليا is in the **south**, السفلى in the north (the Delta). White crown + red crown = one crown. Mina united, Ahmose drove out, Hatshepsut sent trade missions, Ramses II fought at Kadesh.
- الدولة القديمة = the pyramids, منف; الوسطى; الحديثة = the empire. Kadesh ended in a treaty, not a victory.
- Three seasons of four months: الفيضان ← الإنبات ← الحصاد; the shaduf **lifts** water. البردي for paper, الكتّان for clothes and mummies.
- Carthage: from **صور**, by أليسار; Phoenician roots; three powers; هانيبعل against the **Romans**, with elephants.
- The state: الأرض، الشعب، السلطة; the size of the land does not decide its existence. The tribal system came first. The land is not the **only** pillar (p. 35).

**Unit 2**
- Red Sea plains narrow **northwards**. جبل الشايب in the Red Sea heights, سان كاترينا in Sinai. Sinai lies between the gulfs of Suez and Aqaba.
- Rain: summer in the south, **winter** in the north. Forests in the south, savanna in the middle, desert plants in the west.
- Iron from أسوان, not oil. Farming in the Delta, the Valley and الجزيرة, not in the Western Desert. The trade balance loses; the canal and tourism make up part of it.
- العريش ← بابليون (seven months) ← الإسكندرية (the treaty). عقبة's campaign to Nubia **withdrew**; عبد الله بن سعد imposed the treaty at دنقلة (31 هـ).
- الفسطاط the first city, الجامع العتيق the first mosque; حلوان by عبد العزيز بن مروان. الخراج is on land. سليم التجيبي recorded his judgments.
- Horn: narrow rocky coast in the north, wide sandy plain widening **southwards**. جوبا and شبيلي rise in هضبة الحبشة and reach the **Indian Ocean** near كيسمايو, not the Red Sea near مقديشو.
- أسمرة، جيبوتي، مقديشو ⇔ their states. Extractive industry = **salt** only. Goats and sheep on the heights, cattle on the plains, camels in the desert.

**Unit 3**
- An institution need not make a profit; service institutions do not aim at it; a house of worship is not «إنتاجية».
- Elements: القوى العاملة، الإدارة، الآلات، المال. The pyramid is widest at the small unregistered firms.
- وزارة الثقافة runs the centres, libraries, museums and the book fair. The new Alexandria library 2002, the old one in the time of بطليموس الثاني. عكاظ lies between Mecca and Taif, twenty days, trade **and** poetry.

**Unit 4**
- The coast is rocky and high in the **east**, sandy and low in the middle and west. The northern heights are **two** blocks, not three; الجبل الأخضر is the rainiest.
- الهروج is volcanic, in the inner plateaus; العوينات، تاسيلي، تيبستي in the south. Poor in surface water, rich in **ground**water; the desert valleys are not permanent.
- Oil fields زلطن، انتصار، السرير ⇔ ports السدرة، البريقة، رأس لانوف. Cultivated land not more than **5%**. Libya **exports** oil; its trade balance gains. Gas liquefying at البريقة, steel at مصراتة.
- Phoenician cities: لبدة، صبراتة، طرابلس. عمرو بن العاص freed برقة and طرابلس (caliph عمر); عقبة built القيروان (50 هـ, معاوية).

**Unit 5**
- Mediterranean coast: قابس → جبل طارق, sandy in the east, rocky in the north. Atlantic coast: → the mouth of the Senegal, sandy, few bends. Rivers: short and fast on the Mediterranean, long on the Atlantic.
- The mountains get the most rain; the desert plateau is the hottest and driest.
- Iron: موريتانيا first; phosphate: المغرب first. Population low because of the desert. The Atlantic coast is rich in fish (the cold Canary current, plankton); sponge from قرقنة.
- زهير (martyred) ← حسّان بن النعمان (destroyed the Byzantine base at قرطاجة, built a naval base) ← موسى بن نصير (completed the conquest, except **سبتة**).
- Al-Andalus: الفينيقيون ← الرومان ← الفاندال ← القوط الغربيون ← العرب المسلمون. طارق led the **first** army, وادي لكة 92 هـ / 711 م; then موسى crossed. قرطاجة is in Africa, **قرطاجنة** in Iberia.

## Fixed people and scenes

None registered. Historical people are text only; no face is drawn.

## Excluded, with reasons (starting set)

- **Map work** (locating, tracing, numbered maps pp. 14, 100): no map in the engine; the facts the text prints are kept.
- **Symbols on resource maps** whose place is only approximate (pp. 42, 45, 60, 87, 105, 107): only what the text also says.
- **Manual and home activities:** collecting pictures, acting, visits, essays, wall magazine, school radio.
- **Opinion** («في رأيك»), kept only where the book prints the answer.
- **Answers not printed or debatable:** the Alexandria treaty's content (p. 51), «تزداد قوّة الدولة بازدياد عدد سكّانها» (p. 34), «البقاليّات مؤسّسات خدمية» (pp. 75, 80), the classification table's open cells (p. 73: only the forced ones are used), old Syrian means of irrigation (p. 20), unnamed photos (pp. 71, 76, 77).
- **The hieroglyphic alphabet table** (p. 21): signs with English letters; not copied.

## Engine features needed

1. No map question (tap a place). Substitute: facts in words, simple drawn figures.
2. No «complete the diagram» question. Substitute: `order` or `sort`.
3. `digits` dropped from a course added through the parent panel: Eastern digits throughout.

## As built (24 Dec 2026)

All 19 units, built in one conversation («اكمل باقي الوحدات وحدة وحدة حتى الانتهاء»): **67 lessons, 806 questions, 658 inventory items, 95 of them excluded with their reasons**.

| Unit | Lessons | Questions | Items | Excluded |
|---|---|---|---|---|
| u1-1 | 4 | 53 | 48 | 7 |
| u1-2 | 6 | 76 | 64 | 9 |
| u1-3 | 3 | 37 | 31 | 5 |
| u1-4 | 3 | 38 | 38 | 9 |
| u1-x | 2 | 23 | 15 | 1 |
| u2-1 | 3 | 35 | 29 | 5 |
| u2-2 | 4 | 48 | 40 | 5 |
| u2-3 | 4 | 49 | 46 | 9 |
| u2-4 | 5 | 61 | 43 | 6 |
| u2-x | 2 | 22 | 15 | 1 |
| u3-1 | 4 | 46 | 42 | 4 |
| u3-2 | 3 | 36 | 30 | 6 |
| u3-x | 2 | 21 | 15 | 2 |
| u4-1 | 3 | 35 | 26 | 3 |
| u4-2 | 3 | 37 | 29 | 4 |
| u4-3 | 4 | 49 | 41 | 5 |
| u4-x | 2 | 20 | 14 | 1 |
| u5-1 | 5 | 60 | 43 | 6 |
| u5-2 | 5 | 60 | 49 | 7 |

- **Production:** lessons 40–50%, unit tests 44%.
- **Unit tests** have 9 questions; each test and review question names its reminder card (`rc:`), copied from the lesson that taught it, and the card holds the evidence.
- **`order` audit, stricter than the `social-g5` rule.** About two dozen sentences had a second right order and were rewritten, some after their unit had been delivered: the course file in Drive is the current one. The usual cause is a movable phrase of place or time («في الصحراء», «عند الخرطوم», «في قرطاجة») standing alone as a piece. Fix: cut the pieces **inside** the phrases («أودية الصحراء / الجافّة طرقًا / للمواصلات»), so only one order reads. Read every `order` sentence aloud with its pieces moved before delivery.
- **Decisions taken while building:** the siege of Omar al-Mukhtar «١٩٢٦» is not dated on the card; the iron mine named is ونزة only (the map also marks iron at أكجوجت, beside copper); the Maghreb exercise on opinion («كيف نحافظ على الغابات») became a `sort`; the persecution of Christians (p. 94), Libya's successive foreign rulers in full order, and the arrows on p. 115 are not asked.
- **Figures** (`social-g6-<unit>_pics.py`, shared helpers in `pics_lib.py`): boxes in a row, a compass board, bars, a stack from north to south, and simple schemes (Libya's coast, the two coasts of the Maghreb, from the sea to the desert, the strait).
- **Stickers:** arrow_left (u1-1, u5-1), sunny (u1-2, u4-1), fish (u1-3), house (u1-4, u3-1, u5-2), book (the `-x` units, u3-2), camel (u2-1, u2-4, u4-3), bee (u2-2, u4-2), arrow_right (u2-3).

## Change log

- **1.1** (24 Dec 2026): all 19 units built; «As built» section (totals, the stricter `order` audit, decisions, figures, stickers).
- **1.0** (24 Dec 2026): first version, approved by the user, from the whole book text (`social-g6-book.txt`, pp. 1–116) and its map; `social-g5` as precedent.
