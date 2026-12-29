# Subject style: Social studies, grade 1 (`social-g1`)

> أسلوب مادة الدراسات الاجتماعية للصف الأول وحدها: رأس المادة، وخريطة الوحدات، والبناء لطفل لا يقرأ بعد، والجرد، والأنماط، والفخاخ، والمستبعَد، وحدود المحرّك.
> المصدر كتاب العام مفرَّغاً بالطريقة «أ» في Drive (`social-g1-book.txt`، ص ١–٧٤، والصور موصوفة). كتاب «نشاط» قائم على الصور: تُرسم الصور التي تحمل الجواب، ويُستبعد ما لا جواب واحداً له.

**Version 1.1** · 29 Dec 2026 · 1.0 approved by the user the same day («اعتمد وأكمل دون توقف»): every point marked (ask) takes the proposal written here; 1.1 adds the «As built» section

This file is for this subject only. General rules: `01`, `03`, `04`. Closest precedent: `social-g2` (same activity book, one grade later). New here: the child is six and does not read yet, so every question must work by **picture and voice**.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "social-g1", "subject": "social", "grade": 1, "title": "الدراسات الاجتماعية", "source": "كتاب الدراسات الاجتماعية، الصف الأول الأساسي، كتاب العام (وزارة التربية والتعليم، ٢٠٢٥–٢٠٢٦): الوحدات ١–٦ (ص ٤–٧٣)."}
```

- No `digits` field: Eastern digits everywhere.
- Lesson source `social-g1-<unit>.hud`; delivered `deliver/social-g1-<unit>.hudhud.json`.

## Lesson map **(ask: grouping)**

The book: six units, 28 lessons of 2–4 pages, no revision pages, no distribution plan over the two terms, one page of projects (p. 74). The order is the book's. Book lessons are grouped by topic into Hudhud units of 1–3; each unit ends with a unit test (`<uid>lt`). No revision units (the engine adds its own short review after each unit).

- Unit id `u<book unit>-<group>`; lesson ids `u1-1l1`…, `u1-1lt`. `order` = 1000 × book unit + 10 × group.
- `label` = «الْوَحْدَةُ الْأُولَى: الدَّرْسَانِ ١–٢». `title` = the book lessons' names, fully vowelled, joined by «، ».

| Unit id | order | Book lessons | Pages | Hudhud lessons (estimate) |
|---|---|---|---|---|
| u1-1 | 1010 | الأولى «أنا»: ١ من أنا؟ · ٢ نتشابه ونختلف | ٥–٨ | 2 (Samer introduces himself; alike and different) + test |
| u1-2 | 1020 | ٣ مشاعري · ٤ كيف أمضي يومي؟ | ٩–١٢ | 2 (four feelings; Samer's day in order) + test |
| u1-3 | 1030 | ٥ أنا قادر · ٦ سأحقّق هدفي | ١٣–١٦ | 2 (what each child can do; from goal to success) + test |
| u2-1 | 2010 | الثانية «أنا وأنت»: ١ صغار كبار · ٢ أنا وأسرتي | ١٨–٢١ | 2 (Karam from one to six; older and younger) + test |
| u2-2 | 2020 | ٣ أحبّ المساعدة · ٤ آداب الحوار | ٢٢–٢٥ | 2 (who needs help, how; manners of dialogue) + test |
| u3-1 | 3010 | الثالثة «سلامتي»: ١ أعبر الشارع بأمان · ٢ ألعب بأمان | ٢٧–٣٠ | 2 (the lights and the crossing; safe and unsafe places) + test |
| u3-2 | 3020 | ٣ أبقى حذراً · ٤ اللقاح حقّي | ٣١–٣٤ | 2 (dangerous things at home; the vaccine) + test |
| u4-1 | 4010 | الرابعة «مجتمعي»: ١ في مدرستي · ٢ حقوقي وواجباتي · ٣ لي دور | ٣٦–٤١ | 3 + test |
| u5-1 | 5010 | الخامسة «بيئتي»: ١ الطبيعة والمزرعة · ٢ الأصدقاء الأربعة | ٤٣–٤٨ | 3 (farm or wild; animal, plant and place; the four seasons) + test |
| u5-2 | 5020 | ٣ طبيعتنا الجميلة | ٤٩–٥٢ | 2 (mountain, plain, hill, valley; the four directions) + test |
| u5-3 | 5030 | ٤ أغلى من الذهب · ٥ كنزنا الثمين | ٥٣–٥٨ | 2 (the soil; fresh and salty water) + test |
| u5-4 | 5040 | ٦ رحلة في الفضاء | ٥٩–٦٢ | 2 (the eight planets; Syria on the Earth) + test |
| u6-1 | 6010 | السادسة «وطني»: ١ آثار من وطني · ٢ صور من وطني | ٦٤–٦٧ | 2 (four monuments; past and present) + test |
| u6-2 | 6020 | ٣ لنعمل معاً · ٤ حصّالتي · ٥ معرضنا الجميل | ٦٨–٧٣ | 2–3 (crafts and tools; saving; the flag, likely merged) + test |

14 Hudhud units, about 30 lessons and 14 tests. No unit: cover, contents, icons, unit openers, projects (p. 74, manual). «سورية القلب» (p. 63) is not in the book.

**Lesson size (ask):** 9 independent questions, the low end of the 9–13 rule (a six-year-old's attention); the unit test 9. A lesson that cannot reach 9 honest questions is merged with its neighbour, never padded.

## Building for a child who does not read yet

What engine 3.3 does (read in its code on 29 Dec 2026):
- **«قراءة الأسئلة بصوت» is on by default in grades 1–2.** It reads the instruction, the question **and the options** of `mc`, `fill`, `cls`; the statement of `tf`; the question of `listen` and its `say`.
- It does **not** read the tiles of `order`, `wbank`, `sort`, `seq` nor the pairs of `match`, and Arabic tiles are not spoken when touched (English only).
- A `tell` card is not read by itself: the child taps the first cell of a `row:`; its paragraph is silent. The lines of a `show` are read as they appear.
- All of this needs an Arabic voice on the device; without one an adult reads. The parent is told so with u1-1.

So, in every lesson:
1. **Default question = picture + `mc`** with three options of 1–3 words. A question about a scene shows numbered panels (١ ٢ ٣) and asks «فِي أَيِّ صُورَةٍ…؟» with «الصُّورَةُ ١ / الصُّورَةُ ٢ / الصُّورَةُ ٣».
2. **Card:** picture, one short sentence, 2–4 `row:` lines whose first cell is the full spoken sentence. **Every rule gets a `show`** (it is read aloud).
3. **Production types carry `speak:`** that says the instruction, then the tiles, in an order that is **not** the answer's. `sort`: 4–6 tiles of one word, two bins; `match`: 3 pairs, `pics:` when the library has them; `order`: 3–4 pieces matching numbered pictures; `letters`: 3–4 letters, with the picture.
4. `wbank` only for a sentence of at most 4 words heard first, from u4-1 on. No `err`, no `seq` (they need real reading), no `pas:`. **As built:** heard-then-built `wbank` (3–5 tiles, one distractor) was used from u1-1 on, since the sentence is spoken first.
5. **Bridges and hints** are one short sentence.
6. **Production:** 30% aimed at, never under 20% (`social-g2` reached 23–42% with readers) **(ask)**.

## Source and inventory

- **The text:** `social-g1-book.txt` in the subject's Drive folder (`1jMMvdmMbQ31I8l5L-774ftmStJ83pXsx`) with `social-g1-map.txt`. Not in the tutor skill yet; build from Drive. No page is flagged and none needs asking.
- **What an item is:** each printed sentence or bubble; each picture an activity rests on; each item of an activity; each printed label; each line of a teacher message that states a fact or a rule.
- **Item id** `<page>.<box><n>.<item>`: `s` sentence or bubble · `A` activity (page order) · `L` label · `M` teacher message · `B` a line of the bear Loz. Examples `5.s2`, `10.A1.3`, `27.M1`.
- **Reference:** `@src ص ١٠، مشاعري` · `@src ص ٤٦، الطبيعة والمزرعة، الوصل`.
- **Keys (ask).** As in `social-g2`, a key is used only when it is (a) printed; (b) forced by the described picture with no other reading; or (c) a safety or manners behaviour where the wrong options are plainly wrong. Everything else is excluded with its reason.

## Usual unit structure

1. **Guide card:** «مَاذَا سَنَتَعَلَّمُ؟», one line per book lesson, a picture, and a tip to the family (the book's home activities).
2. **A scene to look at** → the scene redrawn simply (P04), questions from the picture alone.
3. **A dialogue** (Samer and Julia, Hala, the carpenter, the money boxes) → a card with one `row:` per bubble (`the line => speaker`); then `mc` «مَنْ قَالَ…؟» or «مَاذَا نَفْعَلُ؟».
4. **Right / wrong, safe / unsafe, farm / wild, past / present** → `sort` with two bins, and `cls` for one picture.
5. **A timeline** (Samer's day, Karam's ages, Yasser's family, Julia's goal) → numbered pictures and `order`, `joiner: " ← "`; `mc` «مَاذَا بَعْدَ…؟».
6. **Word building** (إنسان، نبات، حيوان ص ٥٤؛ دمشق ص ٦٢) → `letters` with the picture.
7. **Unit test (P19):** reminder cards `k1…`, 9 questions, in the forms above.

New pattern to propose for `03` after u1-1: **P-numbered panels** (three numbered pictures in one svg, the options are their numbers), since `pic:` options take library pictures only.

## Language and display

- Everything in Arabic with **full diacritics**, book quotes included; `[[masc|fem]]`; words a six-year-old knows; options 1–3 words. An Arabic line ends with an Arabic word.
- Names and terms as printed: دَيْرُ الزَّوْرِ، بُصْرَى الشَّامِ، نِبْتُون (the book: نيبتون; as in `social-g2`).
- **Pictures: many more than in grade 2, because the picture replaces reading** **(ask)**. Our own svg in `social-g1-<unit>_pics.py` with shared helpers in `social-g1_pics_lib.py`. Planned: four feeling faces; Samer's six activities as icons; three children side by side; pedestrian and car lights; safe and unsafe places; household objects; right and wrong behaviours by simple figures; animals and plants; the four seasons; four landforms; the sun and a child with open arms; three soils; sea, river, spring, lake; the solar system; four monuments in outline; old and new tools; money boxes; the flag. Words appear in a picture only where naming is the teaching, never on a question whose answer is that word.
- **No picture shows a child in danger** (the balcony rail p. 30, running before cars p. 27, a hand at the socket p. 32): the place or the object alone, or one spoken sentence.

## Fixed people

Drawn only where their looks are asked (u1-1) and kept the same afterwards; features from p. 7:

| Person | Hair | Eyes | Skin | Height |
|---|---|---|---|---|
| سامر | dark brown, short, straight | brown | light | middle |
| لين | light brown, two ponytails | green | light | shortest |
| ليث | dark brown, short, curly | brown | dark | tallest |

- Samer's hair is black on pp. 9 and 13: p. 7 wins, reported. Julia (blond, pink headband, p. 13) is drawn only with Samer.
- All others (كرم، ياسر، رامي، حلا، يزن، حازم، زينة، ماسة، أوس، كريم، غيث) are named in text, not drawn as portraits.
- **The bear Loz** is the book's own character: never drawn; a line of his may appear in a card. His lines about himself (a year old, dancing in the circus, stealing honey) are not asked, except hibernation (p. 12).

## Traps specific to this subject (each gets an independent question)

- **p. 5:** Samer is **from** حلب and **lives in** اللاذقية.
- **p. 7–8:** alike in the school smock or the team shirt, different in skin, eyes, height, hair. Difference is presented as something good («يجمعنا الصف الأول»); no question ranks looks.
- **p. 9–10:** happy (the gift), sad (the juice spilled), afraid (the balloon burst). The angry girl's reason is unclear in the picture: her feeling is asked, not its reason. The number of candles (five, Samer is six) is not asked.
- **p. 11:** green → violet → red → pink (٤) → orange → blue: wash, breakfast, school, garden, television, sleep.
- **p. 15–16:** Julia's goal is the accordion, Samer's the big puzzle. Order: sees the band and sets her goal → trains with a teacher → plays for two people → plays with the band (٤, printed).
- **p. 20–21:** Father, Mother, Rahaf, Yasser, Marwa. The riddle's answer is **ياسر**.
- **p. 24:** Hala interrupted **twice**; Rami was speaking. Father: wait until he finishes. Mother: a low voice, listening, no interrupting.
- **p. 27–28:** the walker's light and the cars' light are two lights: green for the walker with **red for the cars** = cross. Orange for the cars = they are getting ready: wait. The policeman's sign «قف» stops the **cars**.
- **p. 29–30:** the same ball is safe on the pitch and unsafe in the street.
- **p. 33–34:** the vaccine protects from dangerous **diseases**; it is free; it is a **right**.
- **p. 44–46:** farm: hen, cow, sheep. Wild: elephant, giraffe, leopard, desert fox, snake (الصحراء), monkey (الغابة), zebra (المرج).
- **p. 47:** autumn has wind and mild heat; spring has green land and mild heat: the picture decides, not the temperature.
- **p. 51:** a hill is lower than a mountain with a round top; a plain is flat; a valley lies between two mountains.
- **p. 52:** the sun rises in the **east** (on my right), sets in the **west** (on my left); north before me, south behind me.
- **p. 57–58:** river, spring and lake fresh; the **sea** salty.
- **p. 59–60:** eight planets; عطارد the nearest to the sun; we live on **الأرض**. The sun is not one of the eight.
- **p. 65:** الجامع الأموي ⇔ دمشق; قلعة حلب ⇔ حلب; الأبجدية ⇔ اللاذقية; مدرّج بصرى ⇔ درعا.
- **p. 69:** hand saw ↔ electric saw; hand loom ↔ weaving machine; bread on the saj ↔ automatic bakery; old camera ↔ digital camera.
- **p. 70–71:** Karim saved much and is happy; Ghaith saved little and is sad.

## Sensitive, outdated or doubtful points **(ask)**

1. **Banknotes (p. 64).** The 50 and 100 lira notes of 2009 are no longer legal tender: the new lira started on 1 Jan 2026 and the old notes lost their legal value on 31 July 2026. Proposed: do not ask the value of either note; keep only the idea that old notes carried pictures of our monuments.
2. **The boy selling tissues (p. 38).** Many players may know such a child, or be one. Proposed: only the right is taught («مِنْ حَقِّ كُلِّ طِفْلٍ أَنْ يَلْعَبَ»); the boy is mentioned in one sentence, not drawn, and no question is about his poverty.
3. **The maze (p. 32): use safely / with care / dangerous.** All its paths are joined, so the book gives no answer. Proposed: the round-tipped children's scissors are safe; the cut wire is dangerous; the cooker, the plug and the sharp scissors are «لَا أَلْمِسُهَا وَحْدِي، أَطْلُبُ مُسَاعَدَةَ الْكِبَارِ».
4. **School: a right or a duty (p. 39)?** It is both. Proposed: asked only as a right; the duty is throwing the can in the bin.
5. **How to save water (p. 58)** and **how to help the mother (p. 23)** have no printed answer. Proposed: rule (c), only behaviours that are plainly good (close the tap; calm the baby, close the hose).
6. **Cactus (p. 45):** some cactus is grown for its fruit in Syria. Proposed: not used as a «not for the farm» answer; the forest tree is.
7. **«سمك السلّور لا يعيش إلّا في مياه النهر» (p. 57):** too absolute (it also lives in lakes). Proposed: asked only as «يعيش في الماء العذب».
8. **The family (pp. 6, 21, 40):** no question assumes who lives in the child's home; the roles on p. 40 are asked as this family's, not as rules for mothers and fathers.
9. **Map (pp. 61–62):** names as printed; asked: Syria is part of the Arab homeland, the sea lies to its west, its capital is Damascus.

## Excluded, with reasons (starting set)

- **About the child** (my card, what I like, my day, my family, my goal, my place to play): the answer depends on the child; the book's model (Samer, Julia, Karam, Yasser) is asked instead.
- **Opinion** («أيَّ الأماكن تفضّل؟»، «ما شعورك لو…؟»).
- **Drawing, colouring, joining dots, acting, imitating animals, games, the exhibition, the projects (p. 74):** manual or oral; the colour that carries an answer (the red light p. 28) becomes a question.
- **Map positions (p. 65):** no map in the engine; monument ⇔ governorate kept.
- **Answers not printed:** other animals and plants I know, other rights my homeland gives, old games of my family, the title of the exhibition.
- **What is missing or unclear in the picture:** the cat's bowl (p. 41), the first fruit (p. 45, apricot or peach), the baker (p. 68, no worker in the picture).

## Engine features needed (outside this project)

1. **Arabic tiles spoken when touched** in grades 1–2, and `tell` cards read aloud. Substitute: `speak:`, spoken `row:` cells, `show`.
2. **Picture options from the course's own drawings.** Substitute: numbered panels.
3. No map, no drawing, no speech input: excluded as above.

## As built (29 Dec 2026)

All 14 units, built in one conversation («اعتمد وأكمل دون توقف»): **45 lessons (31 + 14 tests), 461 questions, 373 inventory items, 68 of them excluded with their reasons**.

| Unit | Lessons | Questions | Items | Excluded |
|---|---|---|---|---|
| u1-1 | 3 | 31 | 33 | 6 |
| u1-2 | 3 | 31 | 27 | 5 |
| u1-3 | 3 | 29 | 24 | 7 |
| u2-1 | 3 | 31 | 24 | 5 |
| u2-2 | 3 | 31 | 21 | 2 |
| u3-1 | 3 | 31 | 21 | 3 |
| u3-2 | 3 | 31 | 23 | 5 |
| u4-1 | 4 | 41 | 32 | 5 |
| u5-1 | 4 | 40 | 35 | 7 |
| u5-2 | 3 | 31 | 23 | 3 |
| u5-3 | 3 | 31 | 28 | 6 |
| u5-4 | 3 | 31 | 24 | 3 |
| u6-1 | 3 | 30 | 21 | 3 |
| u6-2 | 4 | 42 | 37 | 8 |

- **Production** (`wbank`, `sort`, `order`, `letters`): lessons 27–45%, tests 33–44%. `match` and `num` are not counted by the tool.
- **Small colour symbols (emoji) on tiles and options** (from `math-g1`): the main help for a child who does not read. Only symbols of Unicode 9 or earlier (no 🦒 🦓 🥛 🟢); those shown black and white by default (❄ ☀ 🖼 🛡 ⏱…) get U+FE0F. In a `mc`, either every option has a symbol or none has, or the key is given away.
- **`speak:` written by the build script** for `sort`, `match`, `order`, `wbank`: bins, then the tiles in an order that is not the answer's. In `wbank` the sentence itself is heard, then built.
- **Numbered panels** worked on every unit: `panels([…], aria)` draws 2–8 cells, number ١ on the right; options «الصُّورَةُ ١»… Three panels are clear at 390 px; an un-numbered row of four serves as a reminder.
- **Fixed looks (pp. 7–8)** are drawn by the picture library's own face function (two ponytails, dark skin), not by `@person`; so no registry line. Generic children (family, garden, table) are drawn where the scene is the evidence.
- **Cards that come after the question** they serve are an easy mistake: `lint.py` (working directory) checks that a question's card stands before it, uneven symbols, keys much longer than the other options, and gender forms.
- **Decisions taken while building:** the denominations of the old notes (p. 64) excluded with the reason; the boy of p. 38 is one row of a card and one question on the right to play; egg, milk and wool (not in the book) left out of the farm lesson; the neighbours board (p. 61) asks only the four sides, with Lebanon and Palestine named as neighbours; p. 48's odd-one-out redrawn; «سورية جزء من الوطن العربي» asked once.
- **Stickers:** house (u1-1, u2-1, u3-2, u6-1), sunny (u1-2, u5-2), arrow_up (u1-3, u5-4), bee (u2-2, u6-2), arrow_right (u3-1), book (u4-1), camel (u5-1), fish (u5-3).

## Change log

- **1.1** (29 Dec 2026): all 14 units built; «As built» section (totals, symbols, spoken tiles, numbered panels, decisions, stickers).
- **1.0** (29 Dec 2026): first version, approved by the user, from the whole book text (`social-g1-book.txt`, pp. 1–74) and its map; `social-g2` as precedent.
