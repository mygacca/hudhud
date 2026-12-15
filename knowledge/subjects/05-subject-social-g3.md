# Subject style: Social studies, grade 3 (`social-g3`)

> أسلوب مادة الدراسات الاجتماعية للصف الثالث وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر كتاب العام مفرَّغاً بالطريقة «أ» في Drive (`social-g3-book.txt`، ص ١–١١٢، بوصف الصور)، وهو نفسه `grade-3/social.md` الذي أُرسل للمعلّم الخاص. كتاب «نشاط» كأخيه للصف الثاني: تُبنى المادة من الجمل المطبوعة والصور الموصوفة، ويُستبعد ما لا جواب واحداً له.

**Version 1.1** · 11 Dec 2026 · the whole subject built (12 units, 39 lessons, 433 exercises). 1.0 approved by the user the same day («اكمل»): every point marked (ask) takes the proposal written here (grouping and order as in the map; only the two forced pictures of p. 7 asked; «القرن مئة سنة» stated on the card; on the Hama plan «الأعلى شمال» as the book's rose; the old tools of p. 21 and the feast ⇔ symbol matching of p. 110 excluded)

This file is for this subject only. General rules: `01`, `03`, `04`. Closest precedent: `social-g2` (the same book series one year earlier: activity book, topic grouping, keys only printed or forced, unit test, no revision units, full diacritics, rare raw-svg pictures). Most of its rules are taken over here unchanged.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "social-g3", "subject": "social", "grade": 3, "title": "الدراسات الاجتماعية", "source": "كتاب الدراسات الاجتماعية، الصف الثالث الأساسي، كتاب العام (وزارة التربية والتعليم، ٢٠٢٥–٢٠٢٦): الوحدات ١–٦ (ص ٥–١١١)."}
```

- No `digits` field: Eastern digits (١٢٣) everywhere.
- Lesson source `social-g3-<unit>.hud`; delivered `deliver/social-g3-<unit>.hudhud.json`.

## Lesson map **(ask: grouping and order)**

The book: six units, 24 short lessons (2–6 pages each), no unit exercises, no revision pages, one projects page (p. 112). Lesson 1 of unit 6, «رموزٌ لوطنٍ يجمعُنا», is listed on p. 95 and in the plan but is **not in the book**; the other lessons of unit 6 print numbers one lower in their headers. The distribution plan (hidden text under p. 4) does not follow the page order: **term 1** = units 1, 2, 4 and the first two lessons of unit 5 (pp. 63–72); **term 2** = unit 3, lessons 3–7 of unit 5, unit 6.

As in `social-g2`: book lessons grouped by topic into Hudhud units of 1–3 book lessons; each book lesson gives one Hudhud lesson (a long one, 5–6 pages, may give two); each unit ends with a unit test (`<uid>lt`, P19 in its `social-g2` form). No revision units, no cumulative review (the book has no revision pages).

- Unit id `u<book unit>-<group>`; lesson ids `u1-1l1`…, `u1-1lt`.
- **`order` follows the distribution plan** (as `social-g2`): unit 4 and unit 5's first two lessons come before unit 3. Ids keep the book's unit number.
- `label` = «الْوَحْدَةُ الْأُولَى: الدُّرُوسُ ١–٣» (one lesson: «الْوَحْدَةُ الرَّابِعَةُ: الدَّرْسُ الثَّالِثُ»); unit 6 uses the lessons' **positions on p. 95** (٢–٣, ٤–٥), not the header numbers. `title` = the book lessons' names as printed, fully vowelled, joined by «، ».

| Unit id | order | Book lessons (as printed) | Pages | Term | Hudhud lessons (estimate) |
|---|---|---|---|---|---|
| u1-1 | 1010 | الوحدة الأولى «أنا»: ١ التشابه والاختلاف · ٢ أعبّر عن مشاعري · ٣ أهدافي | ٥–١٦ | ١ | 3 (physical and personal traits; four feelings and how to show them; shared and personal goals, Razan's plan) + test |
| u2-1 | 2010 | الوحدة الثانية «أنا وأنت»: ١ شجرة أسرتي · ٢ ذاكرة وطن | ١٨–٢٣ | ١ | 2 (the family tree; year, century, timeline, then and now) + test |
| u2-2 | 2020 | ٣ مهاراتي الجديدة · ٤ ألتزم مواعيدي | ٢٤–٣١ | ١ | 2 (manners of dialogue, persuasion, voting; solving a problem, the sundial, organising time) + test |
| u4-1 | 2510 | الوحدة الرابعة «مجتمعي»: ١ حقّ يقابله واجب · ٢ المجتمع الذي نريد | ٤٢–٤٩ | ١ | 2 (rights and duties; services and people with special needs) + test |
| u4-2 | 2520 | ٣ صُنع في سورية | ٥٠–٥٥ | ١ | 2 (the bread story, producer and consumer; raw materials, reading a product label) + test |
| u4-3 | 2530 | ٤ أنماط معيشتنا | ٥٦–٦١ | ١ | 2 (city, countryside, badia; the 14 governorates and the value of work) + test |
| u5-1 | 2610 | الوحدة الخامسة «بيئتي»: ١ قناديل السماء · ٢ أحدّد موقعي | ٦٣–٧٢ | ١ | 2 (stars and planets, the stars' ages; main and sub-directions) + test |
| u3-1 | 3010 | الوحدة الثالثة «سلامتي»: ١ كيف أتصرّف؟ · ٢ سلامتي في الطريق · ٣ أحمي صداقتي | ٣٣–٤٠ | ٢ | 2–3 (emergency numbers; safe and unsafe behaviour on the road; keeping a friendship; road and emergency likely merged) + test |
| u5-2 | 5020 | ٣ أكتشف وطني سورية · ٤ النشرة الجوية | ٧٣–٨٢ | ٢ | 2 (landforms of the south; air pressure, weather symbols, weather and climate) + test |
| u5-3 | 5030 | ٥ أصدقاء البيئة · ٦ رحلة مائية · ٧ الباحث الصغير | ٨٣–٩٤ | ٢ | 3 (the natural environment; the sea and Arwad; the five soils) + test |
| u6-1 | 6010 | الوحدة السادسة «وطني»: بصمات سورية · من كنوزنا الأثرية | ٩٦–١٠٣ | ٢ | 2 (Nazik al-Abid and Jules Jammal; Palmyra and Aleppo citadel) + test |
| u6-2 | 6020 | بيت الآثار · مناسبات وأعياد | ١٠٤–١١١ | ٢ | 2 (the National Museum; feasts and their dates) + test |

12 Hudhud units, about 26 lessons and 12 tests. No unit: cover, icons, contents (pp. 1–3), the unit openers (pp. 4, 17, 32, 41, 62, 95), the projects page (p. 112, manual).

## Source and inventory

- **The text:** `social-g3-book.txt` in the subject's Drive folder (`1ffbubQnZKc-O797oK7SrlddA9E3z9pxf`), with `social-g3-map.txt`; the same text as `grade-3/social.md` (not yet in the tutor skill; once it is, build from the skill). Pages separated by 73 `=` with the printed number; `#` a unit, `##` a lesson; pictures in `[ ]`, speech bubbles with their speaker in `[ ]`.
- **Flagged pages need no asking** if the proposals below are approved: p. 40 (the maze becomes a `sort` of its six words), p. 48 (the hand shapes are not asked), p. 57 (the 14 names are listed; no position asked), p. 76 (no position asked).
- **What an item is:** each sentence of a story, dialogue or reading box; each printed card, frame or «هل تعلم»; each item of an activity (a row of a table, a picture to name, an option to tick, a word to place); each picture an activity rests on; each squirrel line («السنجاب»).
- **Item id** `<page>.<box><n>.<item>` with the item's own page (the converter adds `p`): `A` an activity in page order · `s` a story or dialogue sentence · `K` a card, frame or box · `Q` a squirrel line · `P` a project. Examples: `13.s1` (Majd), `15.A3.4` (Razan's Sunday), `29.K1.1` (the sundial frame), `35.K1.2` (110), `92.A1.3`.
- **Question reference:** `@src ص ١٥، أهدافي، خطة رزان` · `@src ص ٣٥، كيف أتصرّف؟، أرقام الطوارئ`.
- **Keys (ask: the same rule as `social-g2`).** A key is used only when it is (a) printed (a text line, a card, a word in a picture, a table cell), or (b) forced by the printed words or the described picture with no other reading (Razan's days; 1946 before 1960; the odd one out of p. 60 whose reason is plain; the box that expired before 24/3/2025; the soil puzzle «تربة»), or (c) a safety or manners behaviour where the lesson states the principle and the wrong options are plainly wrong (the four «طريقة التعبير» items of pp. 10–11; crossing on the green man; calling 110 for the grandfather). Anything personal or opinion-based is excluded with its reason.

## Usual unit structure

As `social-g2`:
1. **Guide card:** «مَاذَا سَنَتَعَلَّمُ؟», one short line per book lesson (from the unit opener's «سنتعلّم»), key frames as tips, «[[تَحَدَّثْ|تَحَدَّثِي]] مَعَ أَهْلِكَ عَمَّا تَعَلَّمْتَ».
2. **A story or dialogue** (Majd's class p. 13, grandfather Salim p. 20, the factory p. 28, Rama p. 33, the two boys p. 39, Mazen p. 44, the three friends p. 56, Samer's family p. 78, Walaa's family p. 100, Hanaa and Hassan p. 104) → P03 in Arabic: a `tx` card (one `row: speaker => line` per sentence, at most 6 rows; longer → `tx2`), `mc` on who said what, `order` with `joiner: " ← "` for events, `seq` for 3–4 lines.
3. **A frame or definition** (المزولة، الضغط الجوي، الطقس، المناخ، النجوم، آداب الحوار، the five soils) → `tell`, a `show` on a case not asked, a guided `mc`, then `fill` on the definition, `order` of its chunks, `cls`/`sort` into the book's categories.
4. **A picture to judge or name** → a one-line Arabic description in the question, then `cls` or `sort` (آمن / غير آمن، منتج / مستهلك، ماضٍ / حاضر، صديق للبيئة / غير صديق، حقّ / واجب).
5. **Pairs** (place ⇔ feature, day ⇔ step, right ⇔ duty, service centre ⇔ service, raw material ⇔ product, number ⇔ emergency, symbol ⇔ weather, star ⇔ stage of life, person ⇔ trace, feast ⇔ date) → `tell | kind: words` with a `row:` per pair, `match`, `mc`, `fill`, `letters` on a short key word (تَلٌّ، هَضَبَةٌ، مُنْتِجٌ، قَرْنٌ، تُرْبَةٌ).
6. **Numbers the book prints** (1946, 1960, 1973, 1987; 113/110/112; Mazen's hours; temperatures on p. 81; Nazik's 1887 and 1959) → `mc`, `order` of events on the timeline, `num` only where the number is read straight from the text (it does not count as production here).
7. **The squirrel's line** (one per lesson): a «هَلْ تَعْلَمُ؟» row on the lesson's card; no question unless it carries the lesson's word (هدف، واجب، مهارات، طقس بارد).
8. **Unit test** (P19 as in `social-g2`): reminder cards `k1…`, 9–11 questions, ~45% production (a `sort`, an `order`, a `match`, a `letters`, two `tf` on the unit's traps, the rest `mc`/`fill`); `err` only for one clear wrong word (a wrong year, a wrong number, a wrong governorate).

## Language and display

- Everything in Arabic; the child addressed with `[[masc|fem]]`; the book's first-person lines stay first person.
- **Full diacritics** on everything we write and on book sentences quoted in cards (as `social-g2`).
- **An eight-year-old reader:** cards one or two short sentences; options one to five words; `tx` cards at most 6 rows.
- Names and terms exactly as printed (زيد، غيث، رزان، مازن، راما، يامن، كرم، ولاء، هضبة الجولان، سهل حوران، وادي اليرموك، جبل العرب، تل شيحان، نجم الشّعرى، قلب العقرب، أرواد، نازك العابد، جول جمّال، قصر الحير الغربيّ). Syrian month names as printed (نيسان، آب، آذار، تشرين الثاني).
- **Book errors are written correctly in the game and reported** (list at the end of the book file: «اطّلاعي»، «مكانُ التلفازِ»، «توجّه»، «الانتهاء»، «الشّمسُ»، «بسبب»، «الهطولاتُ»، «الجوِّ»، «الشاطئ»، «أراه»، «عيّنات»، «نازكَ»). p. 24 «طلبت المعلمة» with a male teacher in the picture: we write «الْمُعَلِّمُ» (the picture and p. 25–26 bubbles are his). p. 104 the stray line «جمال: إلى أين سنذهب هذا العام؟» is left out of the dialogue card.
- Numbers in Eastern digits; years with «م» as printed («١٩٤٦م»); money «٤٠٠٠ لِيرَةٍ سُورِيَّةٍ» in a sentence. Dates of the juice boxes written «١ / ٥ / ٢٠٢٥» in one table row, never inside an Arabic sentence (RTL order). An Arabic line ends with an Arabic word.
- Two-category items are `sort` or `cls`; every `mc` has a third, plainly wrong option.
- **Pictures:** rare, raw svg in one Python file per unit (`social-g3-<unit>_pics.py`, as `social-g2`), English-only or no text inside, only where the picture is the evidence and unmistakable in simple shapes: four feeling faces; the eight planets as coloured circles (Saturn ringed); three stars by colour (blue-white small, yellow, big red-orange); the eight-direction rose (arrows only, the directions named on the card); the weather symbols of p. 79 (snow cloud, rain cloud, thermometer, wind lines, H/L); a pedestrian light (green / red man). Everything else (photos, maps, the tree, the plan of Hama) becomes a short Arabic description.

## Sensitive content

- **Wars and the occupation as printed:** the French occupation and Evacuation Day (pp. 13, 20, 109), the 1973 war (the grandfather drove a tank, p. 20), Maysalun (p. 96), the 1956 aggression and the French battleship (p. 97), «القنيطرة المحرّرة» (p. 74). Kept in the cards as printed, asked only as dates, places and the person's trace («أسعفت الجرحى»، «ضابط في البحرية»). No war pictures, no question that praises or condemns.
- **p. 9 Bassam afraid of a shouting man with a raised fist; p. 60 the old man begging:** asked only as the feeling (خوف) and as the book's own idea (work protects dignity). No picture.
- **Religious and national feasts (p. 110):** named as printed, no judgement; see the matching exclusion below.

## Traps specific to this subject (each gets an independent question when its unit comes)

- **Physical vs personal traits (pp. 5–7):** skin, eyes, hair are physical; متعاون، هادئ، مرح، صبور are personal. Zaid and Ghaith share brown eyes and curly hair (a shared feature on purpose): Zaid is brown-skinned with black hair, Ghaith white with blond hair. Zaid laughs aloud (مرح), Ghaith sits calm (هادئ); both carry the food (متعاونان).
- **p. 7 four pictures ⇔ four traits (ask):** the helping boys → متعاون and the funny gesture → مرح are forced; the careful pourer in the lab and the boy gluing mosaic one piece at a time could each be هادئ or صبور. Proposed: ask only the two forced pictures, and teach صبور with the mosaic on the card (no question on the lab).
- **The four feelings (p. 9):** Lin happy (running to the arriving guests), Ghiyath sad (his father leaving at the airport), Bassam afraid, Sara angry (the baby broke her bear). Lara (p. 10) is afraid of loud sounds; Haya belittles her feeling (wrong).
- **Shared vs personal goal (pp. 13–14):** shared = نجاح الحفل (Samer's line); Razan's personal = عرض موهبتي ومهارتي للجميع. Razan's plan lasts a week: Thursday understand the character → … → Wednesday in costume; two days repeat «أتدرّب على النصّ» (Saturday, Sunday), so an `order` of the steps gives the repeated line once.
- **The family tree (p. 18):** founder = الجدّ سليم; four sons and daughters; eight grandchildren. The child is among «الأحفاد».
- **Timeline and century (pp. 20–23):** 1946 (Evacuation, 17 Nisan) → 1960 (Syrian TV from Qasioun) → 1973 (the war) → 1987 (Mediterranean Games in Latakia); all in القرن العشرين; 2006 (مهرجان القلعة والوادي) and 2008 (دمشق عاصمة الثقافة العربيّة) in القرن الحادي والعشرين, «القرن الحالي». The grandfather's hobby = تدوين الأحداث (printed p. 23), not شعر or مقالة. **«الْقَرْنُ مِئَةُ سَنَةٍ» is not printed (ask):** proposed to state it on the card, since the unit opener promises «تمييز السنة والقرن» and the timeline of 1900–2000 shows it.
- **Then and now (pp. 21–22):** reed pen and black board = الماضي; ballpoint pen and white board = الحاضر.
- **Dialogue (pp. 24–27):** no agreement because they interrupted («أنشطة ريا…») and belittled others («لم تعجبني مقترحاتكم»). The four printed manners; the three steps: manners → persuasion → voting; the proposal with the most votes wins.
- **The factory (pp. 28–29):** steps: name the problem → look for its causes → solutions; printed row: عدم وضع برنامج → نسيان وقت العمل; تنظيم الوقت → التزام وقت العمل. The sundial tells time by **a stick's shadow** that moves with the sun (مزولة الجامع الأمويّ، مئذنة العروس).
- **Mazen's table (p. 30):** Mazen sleeps 9 hours, his parents 7; both parents work 8 hours; Mazen is 6 hours at school and 2 on homework. Read only, no sums beyond one column.
- **Emergency numbers (p. 35):** الإطفاء ١١٣، الإسعاف ١١٠، النجدة ١١٢ (close numbers: always all three as options). The caller gives الحالة and العنوان.
- **The road (pp. 37–38):** safe = waiting at the crossing for the light, walking calmly on the pavement; unsafe = a ball in the street, pushing. Cross on the **green man** with the cars stopped; the red-man picture is the wrong one.
- **The two boys (pp. 39–40):** the names are not tied to the pictures (doubt): never named, called «الصَّبِيُّ الَّذِي رَكَلَ الْكُرَةَ» and «الصَّبِيُّ الَّذِي أَصَابَتْهُ الْكُرَةُ». The cause of anger: the ball hit his face. The maze words split: التفكير، الهدوء قليلاً، الحوار الهادئ، تقبّل الرأي الآخر (keep the friend) vs التمسّك بالرأي، الصراخ.
- **Right ⇔ duty (pp. 43–45):** a right comes with a duty (health care ⇔ caring for my health and cleanliness). The right Mazen lost (p. 44): expressing his opinion. Children's rights day: ٢٠ تشرين الثاني.
- **Services (pp. 46–49):** «مركز الشلل الدماغي» gives care suited to the disability (printed); the ATM gives money; Braille for the blind; sign language for the deaf.
- **Producer and consumer (pp. 52–55):** the farmer of wheat and the baker are producers, the buyer a consumer. The same person changes role: in the soap picture the farmer is the consumer, in the apple picture the producer. Raw materials: الشمندر السكري → السكر؛ الحليب → الجبن واللبنة؛ القطن → الكنزة وكرات القطن.
- **The juice boxes (p. 53), doubt:** which is «الأول» is not printed; called «الْعُلْبَةُ الْكَبِيرَةُ» (ends 1/5/2025, 4000) and «الْعُلْبَةُ الصَّغِيرَةُ الزَّرْقَاءُ» (ends 4/3/2025, 2000). On 24/3/2025 the small one has expired: buy the big one. The cheaper one is the wrong choice.
- **Ways of living (pp. 56–60):** Reem's green land = الريف, Saeed's sand = البادية (tents; Palmyra and al-Badi'), Amer's tall buildings = المدينة. Odd ones out: الصناعة (not rural work), الإسمنت (not a tent material), محميّة غزلان (not a city place), معلولا (not a governorate centre). Fourteen governorates (the list on p. 57). Work is «حقّ وواجب», for living with «كرامة».
- **Stars and planets (pp. 63–67):** eight planets; Earth the third, «كوكب الحياة»; planets take light and heat from the Sun; the Sun is a star, the nearest to Earth; Sirius is bigger and brighter **but far**, so not seen by day. Ages: الشّعرى = childhood, white-blue; الشمس = youth, yellow; قلب العقرب = old age, red-orange.
- **Directions (pp. 69–72), doubt (ask):** sub-directions are named from north and south (printed: الشمال الشرقي، never الشرق الشمالي). The Hama plan has no north arrow; proposed: the card states the book's own rose (p. 70: north up, east right) and every plan question says «فِي الْمُخَطَّطِ، الْأَعْلَى شَمَالٌ». Then: النواعير north, المطاعم south, الجامعة east, السينما west, المتحف north-west, السوق south-west.
- **Landforms (pp. 74–75):** plateau = high, wide, no peak (هضبة الجولان); plain (سهول حوران); valley = low between two highs (وادي اليرموك, by the Yarmouk river); mountain = high with a peak (جبل العرب, volcanic, cold at the top); hill = lower than a mountain (تل شيحان in Shahba). The only difference plateau ⇔ mountain: the peak.
- **Air pressure (p. 78):** the weight of the air; lighter on mountains, less oxygen → dizziness; climbers carry oxygen. Weather = short (about a week), climate = long (years); both are temperature, rain, wind, pressure.
- **Weather map (p. 81):** Deir ez-Zor 21 and sunny (warmest); Hama and Homs 12 (coldest); Latakia a dark cloud.
- **Environment (pp. 83–86):** five components: التربة، المناخ، النبات، الماء، الحيوان (climate printed). Cutting trees → plant trees; throwing paper in a lake → in the bin; the smoking factory is not a friend. The new environment = الصحراوية (camel, cactus, palms, dunes).
- **Sea (pp. 87–90):** Arwad is an island in the Mediterranean, west of Tartus; to it by boat; the sea gives salt, fish, transport. The red route leads to المحيط الأطلسي. Tartus corniche has the shape of the Phoenician ship made in Arwad.
- **Soils (pp. 91–94):** the puzzle gives «تربة» (2 ت، 4 ر، 6 ب، 8 ة). Chalk-like grey = كلسية; organic brown = لحقية; iron red = متوسطية; volcanic blackish brown = بركانية; coasts and deserts, yellowish white = رملية. Soil grows oranges and cotton and keeps antiquities (printed).
- **Syrian traces (pp. 96–99):** Nazik al-Abid: «سيف دمشق», nursed the wounded at Maysalun («ملائكة الرحمة»), founded مدرسة بنات الشهداء, the first woman officer (ملازم), 1887–1959. Jules Jammal: from Latakia, a naval officer, sank the French battleship shelling Port Said in 1956.
- **Antiquities (pp. 100–107):** Palmyra «لؤلؤة الصحراء» (the long street with two rows of columns, the theatre, Zenobia's procession, camel races); Aleppo citadel, the biggest in the world (records), قاعة العرش. The National Museum in Damascus: its façade is قصر الحير الغربي; it holds the clay tablets, a ceramic jar, a medical manuscript, gold earrings, the Ugarit alphabet. Not every monument is in a museum (قلعة صلاح الدين، مسرح جبلة).
- **Feasts (pp. 108–109):** عيد المعلّم = the third Thursday of آذار (forced by «يا معلمتي»); الجلاء ١٧ نيسان; الجيش ١ آب; الشجرة = آخر خميس من السنة (as printed).

## Fixed people and scenes

None registered. The book's people are text only, named with what the book says of them; no person is drawn.

## Excluded, with reasons (starting set)

- **Writing or talking about oneself and the notebook** («أكتب في مفكّرتي», my traits, my goal, my family tree, my day, my city, my favourite weather, the place I prefer, my feelings, a situation I lived): the answer depends on the child. Where the book gives a model (Zaid and Ghaith, Razan's plan, Mazen's day, the grandfather's events), the model is asked instead.
- **Opinion** («ما رأيك»، «برأيك أمنخفضة هي أم مرتفعة» on the water bill, «ما الذي أعجبك»، «هل هو مناسب للخروج» p. 77).
- **Role play, games, drawing, colouring, designing a card or a tree, the maze tracing (p. 40), the sign-language alphabet's hand shapes (p. 48), the trip drawn on a map (p. 76), research tasks («أبحث»), the projects (p. 112):** manual, oral or open.
- **Map positions** (pp. 57, 71, 76, 90): no map in the engine; the names and facts printed in the text are kept.
- **Answers not printed:** «كيف تقضي معظم وقتها؟» (p. 31, whose time is not said), the rule for crossing where there is no light (p. 38), what the museum keeps antiquities for (p. 106), how the ocean differs from the sea (p. 89), Nazik al-Abid's governorate (p. 98), «اسم قرية» and «اسم مدينة» of p. 58–59 (any answer), the Syrian coastal cities (p. 90, positions not described).
- **Old tools ⇔ modern ones (p. 21) (ask):** the cart, the lantern, the water pump and the washing tub have no printed modern counterpart. Proposed: exclude (nothing from memory); alternative: allow the four plain counterparts (سيارة، مصباح كهربائي، صنبور، غسّالة) as general knowledge.
- **Feast ⇔ symbol (p. 110) (ask):** the crescent fits both the Hijri new year and Eid al-Fitr, and the midnight clock with fireworks fits both new years; two answers. Proposed: exclude, the three feasts named on a card only.

## Engine features needed

1. **No map question:** map work excluded; directions on a drawn rose with the places described in words.
2. **No drawing, colouring or maze:** excluded; their categories become `sort`.
3. **No speech input:** oral activities excluded.
4. **An Arabic voice on the device** for tapping a card row; without it the text shows written.

## Notes from building (v1.1)

- **Built (10–11 Dec 2026), the user's order «اكمل جميع الوحدات دون توقف»:** all 12 units, 39 lessons (27 + 12 tests), 433 exercises, 462 inventory items of which 114 excluded with their reason. Drive course file `social-g3.hudhud.json` and `social-g3-contents.txt` replaced after each unit. No pictures at all: every picture the book prints became a one-line Arabic description in the card or the question.
- **Lessons as built:** u1-1 (3 + test), u2-1 (2), u2-2 (2), u4-1 (2), u4-2 (2: the bread story; producer and consumer), u4-3 (2: ways of living; governorates and the value of work), u5-1 (2), u3-1 (3: emergency, road, friendship), u5-2 (2), u5-3 (3), u6-1 (2), u6-2 (2).
- **Production:** most lessons sit at 20–33%, tests at 33–44% (above the 20% minimum, under the 40% target). An activity book with few printed sentences leaves few word banks; production comes from `letters` on the lesson's key word, `order` of events with `joiner: " ← "`, `sort` by the book's own categories, one `seq` per dialogue at most, and a `wbank` with one wrong-fact distractor under a `prompt:`.
- **Cards:** a dialogue goes in `row: speaker => line`; the transcription's picture descriptions are quoted in the question («بِنْتٌ تَحْمِلُ حَقِيبَةً مَدْرَسِيَّةً») and keyed to the card.
- **Format traps met:** an `err` word may not carry punctuation (`*آذَارَ*.` is refused: drop the full stop); an Arabic card line may not end with `H وَ L` (end with an Arabic word); a `sort` with two long bins and five items overflows 390×844 (u2-2: four short items).
- **Decisions taken while building (reported):** the hide-under-the-desk option of p. 11 left out of the question (it can be right in a real alarm); the stray line «جمال: إلى أين سنذهب هذا العام؟» on p. 104 excluded; Nazik al-Abid's governorate, the museum's purpose, the ocean–sea difference, crossing without lights, the hotel-to-shore vehicle: not printed, excluded; the 14 governorates come from the map's list on p. 57; the produce/consume key for the pharmacy picture: «المرأة تستهلك الدواء»; temperatures and weather read only from the p. 80 table and the p. 81 map separately (they show different days).
- **Stickers used:** u1-1 sunny, u2-1 clock, u2-2 clock, u4-1 house, u4-2 house, u4-3 camel, u5-1 sunny, u3-1 arrow_up, u5-2 cloudy, u5-3 fish, u6-1 book, u6-2 bird.

## Change log

- **1.0** (10 Dec 2026): first version, approved by the user («اكمل»), from the whole book text (`social-g3-book.txt`, method «أ», pp. 1–112) and its map: 12 units grouped by topic, ordered by the distribution plan; keys only printed, forced, or safety and manners behaviours stated by the lesson; full diacritics; traps; exclusions; the four doubts of the map resolved (pp. 31, 39, 53, 69).
- **1.1** (11 Dec 2026): the whole subject built (12 units, 39 lessons, 433 exercises); notes from building; lesson map unchanged.
