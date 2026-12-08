# The model lesson: «What Do They Look Like?»

> الدرس النموذجي المعتمد: تسلسله، ولماذا بُني هكذا، وما صُحّح أثناء بنائه.
> مصدره الكامل بالصيغة المختصرة في `07-model-lesson.hud.txt`؛ انسخ طريقته لا محتواه.

**Version 2.0** · updated 1 Oct 2026

Built as the example to follow and approved by the user. Its full source is `07-model-lesson.hud.txt` (compact format); the skill proves it converts to the approved `english-g4-model.hudhud.json` byte for byte.

- **Source:** English, grade 4, unit 2 My Family, pp. 12-14.
- **Header:** course `english-g4-model` · unit `u2` · lesson `u2l1`.
- **Figures:** 5 teaching steps (3 cards, 2 worked examples) · 13 questions (2 guided, 11 independent) · production 46% · 23 inventory items, all covered · 10 purposeful pictures.

## 1. The unit guide (explanation screen)

1. «مَاذَا سَنَتَعَلَّمُ؟» in two sentences.
2. The picture of Adam's family, captioned «عَائِلَةُ آدَمَ: سَنَرَاهَا فِي الدَّرْسِ، وَمِنْهَا نُجِيبُ.»
3. «الْكَلِمَاتُ»: a spoken table (tall, short, thin, long hair, the colours, the eyes).
4. «is أَمْ has got؟»: one explaining sentence; two spoken examples; two examples of the contraction («He's got green eyes. = He has got green eyes.», «She has got brown eyes.»); an Arabic warning «لَا نَقُولُ She is brown eyes، لِأَنَّ الْعُيُونَ لَيْسَتْ صِفَةً فِي الْجِسْمِ.»
5. «تَرْتِيبُ وَصْفِ الشَّعْرِ»: a 1-2-3 board captioned «الطُّولُ أَوَّلًا، ثُمَّ اللَّوْنُ، ثُمَّ الِاسْمُ.»; two examples; the warning «نَقُولُ long black hair، وَلَا نَقُولُ black long hair أَبَدًا.»

## 2. The sequence

| # | id | Type | The child | Rule applied | Picture |
|---|---|---|---|---|---|
| 1 | t1 | rule card | reads «is أم has got؟» | stage 1 + the contraction table + a warning about the conflict with earlier learning | `two_sides`: the father's tall body with *is*, his hair and eyes with *has got* |
| 2 | s1 | worked example | sees «My sister ___ brown eyes.» built in 4 steps | stage 2, with a sentence not used in the questions | — |
| 3 | g1 | guided fill | «Grandma ___ short.» | stage 3: no hearts + hint «short هُنَا صِفَةٌ فِي الْجِسْمِ.» | — |
| 4 | q1 | sort | 6 cards into is / has got | production | — |
| 5 | q2 | fill | «Adam's father ___ tall.» | evidence on screen | `person father ruler` |
| 6 | q3 | word bank | «Adam's father has got green eyes.» + distractor *is* | production + a distractor that tests the rule | `closeup father` (eye colour) |
| 7 | q4 | find the error | «Lina is blue eyes.» → has got | trap: eyes are something one has | `closeup lina` |
| 8 | t2 | rule card | «ترتيب وصف الشعر» | stage 1 of concept 2 | `steps` board: 1 length, 2 colour, 3 the noun |
| 9 | s2 | worked example | hair → blond hair → long blond hair → short black hair | the guide's own example + the trap warning | `heads`: long blond, short black |
| 10 | g2 | guided order | orders «short blond hair» for Sami | stage 3 + production | `closeup sami` |
| 11 | q5 | word bank | «Grandma has got short white hair.» + *is* | **deliberate trap:** *short* is the body in g1, the hair here | `closeup grandmother` |
| 12 | q6 | choice | «Which sentence describes Lina?» | two distractors = the two common errors (order, *is*) | `closeup lina` |
| 13 | t3 | scene card (`kind: scene`) | the whole family | the book's missing picture, drawn | `scene`: heights and hair visible |
| 14 | q7 | choice | «Who is tall and has got short black hair?» | **shared-feature trap:** father and mother both have black hair | the family scene |
| 15 | q8 | fill | «Adam's grandmother's hair ___ white.» → is | **evidence trap:** the hair itself is described; `rc: t1` written explicitly | `closeup grandmother` |
| 16 | q9 | listening | hears «She's got long black hair.», then «Who is it?» | the smallest picture that carries the evidence | `faces_row` (height is not asked) |
| 17 | q10 | dialogue order | A/B about Adam's sister, first line given | production + LET'S LEARN | — |
| 18 | q11 | personal sentence | «My mother has got {long/short} {black/brown/blond/white} hair.» + *is* | personal, last; the structure is corrected, not the fact | — |

## 3. Why: decisions the table does not show

- **Two whole concepts in one lesson**, each with its four stages; then a scene that combines them; then a personal sentence. No concept is split between lessons.
- **The «ذكّرني بالقاعدة» panel matches the question.** Each question names its card with `rc` (default: the last tell before it):
  - rule questions open t1 or t2;
  - scene questions (q7, q9) open t3, the picture itself;
  - the panel title follows the card kind: «تذكير بالقاعدة» or «تذكير بالمشهد».
  - q8 comes after t3 but practises t1, so it says `rc: t1`.
- **The bridge points to the evidence, never to the answer:** q7 «[[ابْحَثْ|ابْحَثِي]] أَوَّلًا عَنِ الشَّعْرِ الْأَسْوَدِ: لِمَنْ هُوَ؟»; q8 «مَا الْمَوْصُوفُ هُنَا: الْجَدَّةُ أَمْ شَعْرُهَا؟».
- **The explanation after the answer is a full correct English sentence** («Adam's grandmother's hair is white.», the default) or pure Arabic; never a mixed line ending in English.
- **People keep the same features in every picture** (registry in `04-pictures.md`). Eye colour is asked only on a close-up.
- **The shared feature is deliberate:** father and Sami have green eyes, father and mother black hair, so only reading the whole sentence answers.
- **Distractors are real errors:** «She's got brown long hair.» (order), «She is long brown hair.» (*is*), and *is* in every word bank.

## 4. Corrected while building it, so it does not recur

| Problem | Fix |
|---|---|
| A line mixing Arabic with an English equation («… أَنَّ He's = He is.») displayed in the wrong order | equations go in pure-English table rows, the note in pure Arabic |
| Explanations ending in an English word («… ثُمَّ hair.») flipped on screen | the Arabic sentence ends with an Arabic word («ثُمَّ الِاسْمُ نَفْسُهُ»); `check.py` now stops on it |
| Large close-ups pushed the word-bank cards under «تحقّق» | close-up width 196, full person 216; `check.py` now checks every screen fits 390x844 |
| The listening question with the whole family pushed the third option off screen | a row of faces only: the evidence (hair) in half the space |
| The scene card was titled «قاعدة جديدة» | `kind: scene` («مشهد الدرس») |
| The pictures of the listening and dialogue questions did not show | engine fix (3.1) |

**Found later by `check.py` (1 Oct 2026), not yet fixed:** two lines of this approved lesson still end with an English word: the guide paragraph «…وَمَتَى نَقُولُ has got.» (its period jumps to the line start on screen) and the t1 table cell «قَبْلَ got». They are kept so the converter's quality gate reproduces the approved file exactly. Do not copy them. Proposed fixes: «…وَنَعْرِفُ الْفَرْقَ بَيْنَ is وَ has got فِي الْوَصْفِ.» and «مَعْنَاهُ: يَمْلِكُ».

## 5. Building a new unit on this pattern

1. Inventory the whole lesson and identify the concepts (rule, vocabulary, text, scene).
2. For each rule: a card, a worked example with a sentence not in the questions, a guided question, then 4-9 independent questions with at least two production questions.
3. List the traps before writing; build a question on each.
4. Draw **a picture for every piece of evidence the child needs**, the smallest that carries it; if the book has a picture, draw it as in the book (`04-pictures.md`).
5. Give every question a bridge, covers and a reference; `rc:` only when it belongs to an earlier card.
6. The personal sentence last, its distractor testing the rule.
7. Run `check.py`; look at the screens it lists; re-read every answer key.

## Change log

- **1.0** (28 Sep 2026): first version.
- **2.0** (1 Oct 2026): English; the source is now the compact `07-model-lesson.hud.txt`; picture templates named; `rc` note for q8; two lines found by the new lint.
