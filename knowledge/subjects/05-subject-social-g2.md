# Subject style: Social studies, grade 2 (`social-g2`)

> أسلوب مادة الدراسات الاجتماعية للصف الثاني وحدها: رأس المادة، وخريطة الوحدات، والجرد، والأنماط، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر كتاب العام مفرَّغاً بالطريقة «أ» في Drive (`social-g2-book.txt`، ص ١–٩٦، بوصف الصور). كتاب «نشاط»: معظم تمارينه كتابة حرّة أو تعبير شفوي أو تلوين، فالمادة تُبنى من الجمل التي يطبعها الكتاب (القصص، والأوراق الملصقة، ورسائل المعلّم، وأسماء الصور) ومن الصور الموصوفة، ويُستبعد ما لا جواب واحداً له.

**Version 1.2** · 9 Dec 2026 · 1.0 approved by the user the same day («اكمل البناء وحدة وحدة دون توقف»); the points marked (ask) were left unanswered, so each takes the proposal written here (where two ways were offered, the more conservative one: no review units, the lake and sea blanks and «سهل الغاب» not asked, mood lines of the iris excluded)

This file is for this subject only. General rules: `01`, `03`, `04`. Closest precedents: `social-g4` (topic grouping into units of 2–3 book lessons, unit test, map work excluded, place ⇔ feature pattern) and `arabic-g2` (a seven-year-old reader: full diacritics, short cards, pictures replaced by short descriptions).

## Course header (copied as is after `@course` in every unit)

```json
{"id": "social-g2", "subject": "social", "grade": 2, "title": "الدراسات الاجتماعية", "source": "كتاب الدراسات الاجتماعية، الصف الثاني الأساسي، كتاب العام (وزارة التربية والتعليم، ٢٠٢٥–٢٠٢٦): الوحدات ١–٦ (ص ٨–٩٥)."}
```

- No `digits` field: Eastern digits (١٢٣) everywhere.
- Lesson source `social-g2-<unit>.hud`; delivered `deliver/social-g2-<unit>.hudhud.json`.

## Lesson map **(ask: grouping and order)**

The book: six units, 25 short lessons (2–4 pages each), no unit exercises and no revision pages, and one page of projects (p. 96). The distribution plan (p. 5) does not follow the page order: term 1 = units 1–3 and the first three lessons of unit 5 (pp. 60–69); term 2 = unit 4, the last three lessons of unit 5, unit 6.

As in `social-g4`, **book lessons are grouped by topic into Hudhud units of 1–3 book lessons**; each book lesson gives one Hudhud lesson (a book lesson too thin for 9 independent questions is merged with its neighbour in the same unit), and each Hudhud unit ends with a unit test (`<uid>lt`, P19 as in `social-g4`). The book has no revision pages, so **no revision units and no cumulative review** (ask: add one review unit at the end of each term?).

- Unit id `u<book unit>-<group>`; lesson ids `u1-1l1`, `u1-1l2`…, `u1-1lt`.
- **`order` follows the distribution plan, not the page order** (proposed; ask), so the game shows term 1 first: unit 5's term-1 units take 3510 and 3520 (after unit 3, before unit 4). Ids keep the book's unit number. Otherwise `order` = 1000 × book unit + 10 × group.
- `label` = «الْوَحْدَةُ الْأُولَى: الدُّرُوسُ ١–٣» (one lesson: «الْوَحْدَةُ الْخَامِسَةُ: الدَّرْسُ الثَّالِثُ»). `title` = the book lessons' names as printed, fully vowelled, joined by «، ».

| Unit id | order | Book lessons (as printed) | Pages | Term | Hudhud lessons (estimate) |
|---|---|---|---|---|---|
| u1-1 | 1010 | الوحدة الأولى «أنا»: ١ من أنا؟ · ٢ مشاعري · ٣ أحقّق هدفي | ٨–١٥ | ١ | 3 (physical and personal traits; four feelings and how they show; goals and how to reach them) + test |
| u1-2 | 1020 | ٤ القرار المناسب · ٥ أحمي نفسي | ١٦–٢٣ | ١ | 2 (the right decision; danger in high and closed places) + test |
| u2-1 | 2010 | الوحدة الثانية «أنا وأنت»: ١ صغار كبار · ٢ الأصدقاء · ٣ الحوار | ٢٦–٣٧ | ١ | 3 (the months and the family's birthdays, age words; friendship; manners of dialogue) + test |
| u3-1 | 3010 | الوحدة الثالثة «سلامتي»: ١ سلوكي الصحيح · ٢ أكون حذراً | ٤٠–٤٣ | ١ | 2 (right, wrong and dangerous behaviour; dangerous materials and tools) + test |
| u5-1 | 3510 | الوحدة الخامسة «بيئتي»: ١ أرضنا الجميلة · ٢ أرضنا الغنية | ٦٠–٦٥ | ١ | 2 (landforms and their three kinds; the two soils) + test |
| u5-2 | 3520 | ٣ الممثل الصغير | ٦٦–٦٩ | ١ | 1–2 (the eight planets and their features; the solar system) + test |
| u4-1 | 4010 | الوحدة الرابعة «مجتمعي»: ١ لي ولكم · ٢ ساكنو الأرض | ٤٦–٥١ | ٢ | 2 (rights and duties; population, where people live, Syria's neighbours) + test |
| u4-2 | 4020 | ٣ العمران في وطني · ٤ تراثنا | ٥٢–٥٧ | ٢ | 1–2 (old and new quarters; folk costume and games, likely merged) + test |
| u5-3 | 5030 | ٤ طبيعتنا المتنوعة · ٥ قطرات الحياة · ٦ يوم ريحي | ٧٠–٧٩ | ٢ | 3 (rain, plants and animals; the journey of rain water; wind) + test |
| u6-1 | 6010 | الوحدة السادسة «وطني»: ١ علم وطني · ٢ آثارنا الوطنية | ٨٢–٨٧ | ٢ | 2 (the flag and respect for it; four monuments and their governorates) + test |
| u6-2 | 6020 | ٣ بين الماضي والحاضر · ٤ بالعمل نبني وطننا · ٥ أختار مشترياتي | ٨٨–٩٥ | ٢ | 2–3 (crafts then and now; kinds of work; buying by need, likely merged into the work lesson) + test |

11 Hudhud units, about 24 lessons and 11 tests. No unit: the cover, icons, contents and plan (pp. 1–5), the unit openers, the projects page (p. 96, manual).

## Source and inventory

- **The text:** `social-g2-book.txt` in the subject's Drive folder (id in the subjects map), with `social-g2-map.txt`. Sent to the user as `grade-2/social.md` for the tutor skill (not in the skill yet); once it is, build from the skill. Pages separated by 73 `=` with the printed number; `#` a unit, `##` a lesson; every picture described in `[ ]`, speech bubbles with their speaker in `[ ]`.
- **No page needs asking before building:** the four flagged pages are covered by their text (p. 50 and p. 62: the names on the maps are listed, and no question asks a position; p. 71: the maze is rebuilt from the animals' and places' names; p. 87: the decoded Arabic letters are printed in the description).
- **What an item is:** each sentence of a story or dialogue; each printed sticky note («ورقة ملصقة»), frame («إطار») and teacher message («رسالة للمعلّم»); each item of an activity (a row of a table, a picture to name, a statement to tick, a word to place); each picture an activity rests on; each line of the iris flower («زهرة السوسن») on a lesson's last page.
- **Item id** `<page>.<box><n>.<item>` with the item's own page (the converter adds `p`):
  `A` an activity, numbered in page order (`A2.3` = the page's second activity, item 3) · `s` a story or dialogue sentence (`27.s4` = the grandfather's riddle) · `K` a sticky note or frame · `M` a teacher message · `F` the iris flower's line · `P` a project (p. 96).
  Examples: `8.s1` (the boy's riddle), `9.K1.3` (سعيد), `35.K1.2` (التكلم بصوت هادئ), `40.A1.2` (the boy on the high branch), `85.s1`.
- **Question reference** (short): `@src ص ٨، من أنا؟` · `@src ص ٣٥، الحوار، آداب الحوار` · `@src ص ٧١، طبيعتنا المتنوعة، الجدول`.
- **Keys the book does not print (ask: this decides most of the subject).** Nearly every activity is open («أكتب…»، «لو كنتَ مكانَ…»). Proposed rule: a key is used only when it is (a) printed (a story line, a sticky note, a teacher message, a word in a picture), or (b) forced by the printed words with no other reading (the four words of p. 64 that fill two blanks each; matching by elimination; the wind rule applied to a picture), or (c) a safety or manners behaviour where the lesson's own note states the principle and the wrong options are plainly wrong (p. 41 «من الخطر لمس الأشياء…» → do not touch; p. 22 «عند إشعال المدفأة نحتاج إلى تجديد هواء الغرفة» → open the window; p. 43 the teacher message → keep away from liquids, carry a tool by its handle pointing down). The card shows that line. Anything else (feelings about oneself, «ما رأيك»، who decides what) is excluded with its reason.

## Usual unit structure

1. **Guide card:** «مَاذَا سَنَتَعَلَّمُ؟», one short line per book lesson, the lesson's sticky notes as tips, and «[[تَحَدَّثْ|تَحَدَّثِي]] مَعَ أَهْلِكَ عَمَّا تَعَلَّمْتَ».
2. **A story or dialogue** (p. 16 the shop, p. 20 the castle, p. 30 Shadi, p. 34 fruit and juice, p. 42 Ghaith, p. 46 the island, p. 76 the wind, p. 88 the tailors, p. 94 the money box) → P03 in Arabic: the whole story in a `tx` card (one `row:` or `eg:` line per sentence, speaker named), questions with `rc: tx`; who said what → `mc`; the order of events → `order` with `joiner: " ← "`; a dialogue of 3–4 lines → `seq` (P06).
3. **A sticky note or frame** (a value: «الصداقة ليست بالمظهر», آداب الحوار) → `tell` with it, a `show` on a situation not asked, a guided `mc`, then situations as `mc` «مَاذَا [[تَفْعَلُ|تَفْعَلِينَ]]؟» and `sort` «سُلُوكٌ صَحِيحٌ / سُلُوكٌ غَيْرُ صَحِيحٍ» (production).
4. **A picture to name or describe** → the picture as a one-line Arabic description in the question («بِنْتٌ تَجْمَعُ حَبَّاتِ الْإِجَّاصِ لِامْرَأَةٍ مُسِنَّةٍ»), then `cls` or `sort` into the book's own categories (صحيح / غير صحيح / خطر; مسنّ / شابّ / طفل; زراعة / صناعة / تجارة…).
5. **A definition the book builds from scrambled words** (السكان p. 48, التضاريس p. 62, الرياح p. 77, العمل p. 93) → `order` of the book's own words (production), then `mc` / `fill` on it.
6. **Place ⇔ feature, person ⇔ goal, planet ⇔ feature** (from `social-g4`) → `tell | kind: words` with a `row:` per pair, `match`, `mc` «بِمَ [[يَتَمَيَّزُ|…]]…؟», `fill` on the text's sentence, `letters` on a short name (تَلٌّ، جَبَلٌ، سَهْلٌ، وَادٍ، مُتْحَفٌ).
7. **A table to fill** (goals p. 15, the nature table p. 71, the monuments p. 86, agree / disagree p. 37) → `match` or `sort` by its columns, keys from the printed text only.
8. **The iris flower's line:** a fact line («لي ستة وثلاثون نوعاً في سورية»، «حديقة السوسن السوري بمدينة حمص»، «زهرتي البيضاء تعيش في جبل قاسيون») goes on a «هَلْ تَعْلَمُ؟» card with at most one question in the unit; a line that is only a mood («حياتي قصيرة تبدأ بالربيع») is excluded (ask).
9. **Unit test (P19 as in `social-g4`):** reminder cards `k1…` («تَذْكِرَةٌ: …»), 9–11 questions, ~45% production: a `sort`, an `order` (a definition or a sequence), a `match`, a `letters`, two `tf` on the unit's traps, the rest `mc` / `fill`. No `err` unless a sentence has one clear wrong word (a wrong month, a wrong governorate).

## Language and display

- Everything in Arabic; the child addressed with `[[masc|fem]]`; the book's first-person lines stay first person.
- **Full diacritics on everything we write** (cards, instructions, options, bridges, titles). **Book sentences quoted in cards are also fully vowelled** (proposed; ask): unlike `arabic-g2`, the text is not a reading lesson, and the child reads alone.
- **A seven-year-old reader** (as in `math-g2`, `arabic-g2`): card text one or two short sentences; options one to five words; `tx` cards at most 6 lines; bridges short.
- Names and terms exactly as printed (أفاميا، بُصرى، إيمار، قلعة الحِصن، هضبة الجولان، سهل الغاب، كانون الثاني… كانون الأول، نبتون / نيبتون: the book prints both; we use «نِبْتُون» and report it).
- The Syrian month names as printed, never the other set (يناير…).
- Numbers in Eastern digits; money as printed («٩٠٠ ل.س» only in a table cell; in a sentence «٩٠٠ لِيرَةٍ سُورِيَّةٍ»). An Arabic line ends with an Arabic word.
- Two-option items (أوافق / لا أوافق; جسديّة / شخصيّة) are `sort` or `cls`; a `mc` always has a third, plainly wrong option.
- **Pictures:** rare, raw svg in one Python file per unit in the working directory (`social-g2-<unit>_pics.py`, as `social-g4`), only where the picture is the evidence and is unmistakable in simple shapes: four feeling faces (happy, sad, afraid, angry), the flag (three equal horizontal stripes green, white, black from the top; three red five-pointed stars in the white one), a compass board with trees and a wind sock (wind direction, p. 78), the eight planets as coloured circles (Saturn with rings), three rain clouds (heavy, medium, little). Everything else (photos of places, costumes, people) becomes a short Arabic description. No drawing of danger, injury or explosives.

## Sensitive content

- **p. 41 «ربّما تكون أشياءَ متفجّرة»:** a safety line for children in Syria; kept as printed on the card, asked only as the safe behaviour («لَا أَلْمِسُ الْأَشْيَاءَ الْمَوْجُودَةَ فِي الطَّرِيقِ»), never with a picture.
- **p. 16 the shopkeeper's secret gift:** taught only as the book's question frames it (the gift and the request not to tell); the right decision proposed: tell a parent, keep no secret with a stranger (key rule (c), ask). No picture.
- **p. 73 «بحيرة مسعدة في الجولان المحتل»:** the label stays as printed on the card; no question asks about it.
- **The flag (p. 82–83):** described as the book prints it; respect items asked as printed (✓/✗).

## Traps specific to this subject (each gets an independent question when its unit comes)

- **Physical vs personal traits:** hair, eyes, skin are physical; متفائل، واثق، خجول، حذر، عنيد، سعيد، أعتمد على نفسي are personal (p. 8–9).
- **Two girls called سمر:** the girl who is afraid of fireworks (p. 13) and Karam's sister (p. 20). Never in one question.
- **The family's months (p. 27):** sister أيار, grandfather حزيران (the month after أيار and before تموز), mother تموز, Sami أيلول, father كانون الأول (the last month). Timeline order: sister → grandfather → mother → Sami → father; the grandfather is the oldest but not the first on the line.
- **Shadi's feelings:** happy at the start (his father agreed to the trip), sad at the end (the family must move). Not the other way.
- **Fruit and juice (pp. 34–36), book doubt (ask):** the juice interrupts (the fruit's lines 4 and 6 are cut off) and the fruit says «أرجوك لا تقاطعني»; so the fruit keeps the manners of dialogue (p. 35, key: الفاكهة), and the fruit is the more useful (it gives strength and protects from illness). p. 36 asks for «the phrases that show the juice kept the manners»: no line does. Proposed: exclude p. 36 as printed and report it; ask «مَا الْعِبَارَةُ الَّتِي تَدُلُّ عَلَى أَنَّ الْعَصِيرَ قَاطَعَ الْفَاكِهَةَ؟» instead.
- **Manners of dialogue (p. 35, p. 37):** «أعبّر عن رأيي بانفعال» and «أقاطع رفيقي» are «لا أوافق»; «أحاور أصدقائي في معلوماتي» is «أوافق».
- **Right / wrong / dangerous (p. 40):** helping the old woman right; two boys fighting wrong; the boy swinging on a high branch dangerous (not merely wrong).
- **Dangerous materials (p. 42–43):** مازوت، تنر، كلور are dangerous liquids (fire, poisoning); the saw and drill cause wounds; the pliers are carried by the handle, pointing down. «زيت معدني» is not asked (no printed key).
- **Landform kinds (p. 61):** مرتفعات = جبل، تلّ، هضبة; منخفضات = وادٍ; سهول = سهل. On the map (p. 62) **سهل الغاب is listed under the low lands**, not the plains: asked only in the map's frame («فِي خَرِيطَةِ الْكِتَابِ»), or not at all (ask).
- **Two soils (p. 64–65):** brown = fertile, varied crops; yellow = less fertile, limited crops, a store of groundwater, glass is made from it. The other two blanks (what is made from each soil) have no printed key: excluded.
- **Planets (p. 66–68):** عطارد صاحب القلب الحديديّ and the nearest to the sun (printed); نبتون المتجمّد (printed example); المشتري العملاق (the biggest); المريخ الأحمر; زحل صاحب الحلقات; أورانوس الأزرق الفاتح; الأرض كوكب الحياة; الزهرة نجمة الصباح (by elimination, reported). All revolve around the sun in one family, المجموعة الشمسية.
- **Rain and nature (p. 70–71):** heavy rain → forest → trees → squirrel; medium → meadow → grass → rabbit («أرنب المراعي»); little → desert → thorny plants → the Syrian gazelle (by elimination, reported).
- **Water (p. 73–74):** the river's water is fresh (printed); the lake's and the sea's blanks are not printed (ask: «عذبة» and «مالحة» as general knowledge, or exclude); a spring comes out by itself from cracks in the rock, a well is dug.
- **Wind direction (p. 78–79):** a wind is named after where it comes **from**, not where the trees lean: trees leaning west (left) → wind from the east → «رياح شرقية». The Damascus–Homs trees lean east → western winds.
- **Monuments (p. 85):** قلعة الحصن → حمص; مدرّج بصرى → درعا (مهرجان بصرى الدوليّ); أفاميا → حماة (the straight street with columns); إيمار → حلب, on the Euphrates, «مرفأ الفرات الذهبيّ», trade. The decoded word (p. 87) is «متحف».
- **Kinds of work (p. 90–91):** بستان → زراعة; معمل سجّاد → صناعة; محلّ تجاريّ → تجارة; مشفى and مقسم هاتف → خدمات; the truck unloading boxes → نقل; the tour guide → سياحة; the farmer with eggs and hens → زراعة وتربية حيوان.
- **Crafts then and now (p. 88–89):** the hand tailor is slow, the machine tailor fast; development saves time and effort and makes more («الوقت، الجهد، كمّيّة الإنتاج», printed).

## Fixed people and scenes

None registered. The book's children (نور، تيم، سمر، جابر، سالي، رائد، جنى، كرم، سعيد، أوس، سامي، شادي، هادي، غيث، مهيار، كاتيا، أيمن) are text only, named with what the book says of them; no person is drawn.

## Excluded, with reasons (starting set)

- **Writing or talking about oneself** (my card p. 11, my traits, my goal, my feelings, a situation I lived, my quarter, my region's costume, my purchases): the answer depends on the child. Where the book gives a model (Ayman's rose p. 10, Sally, Raed and Jana p. 14), the model is asked instead.
- **Opinion** («ما رأيك»، «أيّ الحيّين تفضّل»، «هل كلام الشجرة صحيح؟», p. 18 «من سيتخذ القرار» (who decides depends on the family), p. 95 the shopping table (the teacher message leaves the order to the child)).
- **Role play, games with classmates, singing, drawing, colouring, connecting dots, the map drawing (p. 50), the projects (p. 96):** manual or oral.
- **Map questions** (positions on pp. 50, 62, 85): the engine has no map; the names and facts the text prints are kept.
- **Answers not printed** (ways to stay in touch with friends p. 31, phrases for making friends p. 32, the names of the folk games p. 57, «اسم مبنى حكوميّ» p. 83, «آثار أخرى أعرفها» p. 84, what is made from each soil p. 65): nothing from memory.
- **The six costumes (p. 56):** photos with only a governorate under each; one card names them, no question.

## Engine features needed

1. **No map question:** map work excluded; neighbours by direction on a drawn compass board with `match`.
2. **No drawing or colouring:** excluded; the categories they practise become `sort`.
3. **No speech input:** oral activities excluded.
4. **An Arabic voice on the device** for tapping a card row; without it the text shows written.

## Notes from building (v1.1)

- **Built so far (9 Dec 2026):** u1-1, u1-2, u2-1, u3-1, u5-1, u5-2 (term 1 complete). Drive course file `social-g2.hudhud.json` and `social-g2-contents.txt` replaced after each unit.
- **Cards:** an Arabic quote goes in `row: speaker => line`; `eg:` needs «… => …» and is not used. A `tx` card holds at most 6 rows (a longer dialogue takes two cards, as the fruit and juice dialogue).
- **`sort` must fit 390×844:** short bin labels («صَحِيحٌ / غَيْرُ صَحِيحٍ»، «آمِنٌ / خَطِرٌ») and items of 1–3 words; five or six long items overflow (u1-2, the check shuffles the tiles).
- **Production:** `letters` on the lesson's key word (a feeling, a landform, a planet, a trait), `order` of a story's events with `joiner: " ← "`, `order` of a printed note's chunks (only where one order reads right), `sort` by the book's own categories; `num` does not count in this subject. Lessons sit at 25–45%.
- **Safety and decision keys** (rule (c)): `mc` with the safe behaviour and two plainly wrong options; the card states the principle; never a picture.
- **Planets:** the eight features are on a card; «نجمة الصباح» for الزهرة by elimination (reported).
- **Stickers used:** u1-1 sunny, u1-2 house, u2-1 bird, u3-1 arrow_up, u5-1 arrow_right, u5-2 sunny.

- **Notes from u4-1 to u6-2 (v1.2):** all 11 units built (9 Dec 2026): 35 lessons, 490 exercises. u4-2 has one merged lesson (تراثنا is too thin alone) and u6-2 merges «أختار مشترياتي» into the work lesson; u5-2 has two lessons (planets; the solar system). Excluded for no printed key: the mountains item (p. 49), the lake and sea water type (p. 73), the folk games' names (p. 57), the purchase priorities (p. 95, the teacher message leaves them free). The flag (u6-1) is the only picture: raw svg drawn from the book's description, checked on the screenshot. A `+passage:` line does not exist in the format; put the quote in the question. An inventory line may not hold « | ». Stickers: u4-1 fish, u4-2 house, u5-3 rainy, u6-1 clock, u6-2 bee.

## Change log

- **1.0** (9 Dec 2026): first version, approved by the user («اكمل البناء وحدة وحدة دون توقف»), from the whole book text (`social-g2-book.txt`, method «أ», pp. 1–96) and its map: 11 units grouped by topic, ordered by the distribution plan; keys only printed, forced, or safety behaviours stated by the lesson; full diacritics; traps; exclusions; the p. 36 doubt.
- **1.1** (9 Dec 2026): notes from building u1-1 to u5-2 (cards, sort size, production, safety keys, planets, stickers); lesson map unchanged.
- **1.2** (9 Dec 2026): the whole subject built (11 units, 35 lessons, 490 exercises); notes from u4-1 to u6-2; lesson map unchanged.
