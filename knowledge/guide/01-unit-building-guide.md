# Unit-building guide

> المرجع التربوي الأعلى لبناء الوحدة: الجرد قبل الانتقاء، والتعليم قبل الاختبار، وجملة جسر لكل سؤال، وجواب صحيح واحد، ومرجع كل سؤال داخل اللعبة لا في الكتاب.
> أمثلة الأطفال تبقى بالعربية كما تظهر في اللعبة؛ وصيغة الكتابة المختصرة في `references/hud-format.md`.

**Version 2.5** · updated 26 Nov 2026 · from the user's original guide (25 Sep 2026), the decisions of 28 Sep 2026, and the `english-g5` course (Phase A, 11 Oct 2026)

Tags: **[guide]** the user's original rule · **[engine]** how it is written for the Hudhud engine · **[deferred]** in the guide, not yet in the engine, with the agreed substitute · **[later]** decided while working, with its evidence · **[user]** the user's own decision after review (28 Sep 2026, 11 Oct 2026).

## 1. Governing principles

**[guide]** The unit teaches before it tests, treats a mistake as a chance to explain, and covers everything in the book.
1. **Cover before choosing.** Inventory the book text item by item before writing any question. Nothing is dropped without a written reason.
2. **Teach before testing.** Every concept goes through four stages: presentation, worked example, guided practice without penalty, independent practice.
3. **Evidence before the question.** Never ask about something whose evidence is not on the screen or in the explanation. Guessing is not learning.
4. **A mistake does not reveal the answer at once.** The first mistake gives a second chance or a re-explanation; the second reveals the answer with its reason and brings the question back later.
5. **Production over recognition.** The child builds the answer (orders, sorts, places) more often than picking from a list.
6. **Stars for mastery, not completion.** Counted from first-try correct answers.

**[later]**
7. **The attached book text is the only source.** Nothing from memory. A missing page stops the work until the text is supplied. Evidence: an inventory of pp. 33-38 written from memory produced «I like buying food and gifts from the market»; the real text is «We usually go to the market in the east to buy food and presents».
8. **One correct answer per question.** Before delivery, check every "wrong" option and every word-bank distractor: is it acceptable grammatically or logically? (Examples in section 10.)

**[user]**
9. **The game replaces the book for its own exercises.** In the user's words: «لا ينبغي ان يحتاج الطالب للكتاب في كل تمرين بل اللعبة غنية بما يكفي للاستغناء عن الكتاب في التمارين التي تطرحها». Every question is answerable from three places only: its screen, the card that «ذَكِّرْنِي بِالْقَاعِدَةِ» opens (`rc:`), and the bridge after a mistake. So:
   - a reading text or dialogue is in the game **whole**, as its own card (`03` P03);
   - the card a question opens holds what that question needs: the rule, the forms (present → past pairs, singular → plural), the meanings of the words it asks about;
   - no hint, bridge or note sends the child to a page, a unit or another lesson.
   Evidence (`english-g5`, Phase A): reading questions showed one sentence and the text was nowhere; revision cards only said «this rule is from unit 12»; a hint said «look in lesson 2». All were rewritten across 24 units.

## 2. Unit structure

**[guide]** Unit = inventory + parts of about ten minutes + concepts; each concept passes through the four stages in order.

### 2-1. First step: the inventory
**[guide]** Before any question, record every piece of information on the unit's pages as its own item with an id:
- each sentence of a reading text: `p12.7.s3` = page 12, exercise 7, sentence 3;
- each item of each book exercise: `p13.8.2`;
- each line of rule and pronunciation boxes: `p10.L.4`.

**[later]** id extensions: `a.1`, `b.2` for sub-tasks; `P.1…` for pronunciation words; `0` for the answered example (`p11.7.0` = «Lana and Zein are at the supermarket.»).
**[later]** The inventory is taken from the book's saved text: the student-tutor skill's book file, or the subject's book file in Drive (`08` §1, §7), which are written first, as soon as the PDF arrives.

Every question lists the items it covers (`cv:` → `covers`). Each item has exactly one status:

| Status | When | In the `.hud` |
|---|---|---|
| practised | normal case: at least one question covers it | `cv:` on the question |
| example | an answered example in the book, shown in a tell/show | `cv:` on the tell/show, or `\| present: <reason>` on the item |
| excluded | truly repeated, or impossible to carry over | `\| excluded: <reason>` on the item |

The validator refuses an item without a status. Real figure: unit 1 had 64 items: 61 practised, 2 examples, 1 excluded («Hello my friends.», a repeated greeting).

### 2-2. Transform instead of dropping
**[guide]** What cannot be copied literally is transformed, not dropped:
- "Practise with your friend" becomes a dialogue the child orders.
- "Write about yourself" becomes guided personal writing.
- Where the answer lies in a missing picture, draw a new scene and write questions the new scene answers, keeping the target rule.

**[later]** Approved transformations:

| In the book | In the game |
|---|---|
| Listen and number / tick (pictures + audio) | vocabulary with matching and listening; if the transcript is known, `listen` questions with the book's own sentences |
| Listen and order / Practise / Ask and answer | `seq` with speaker names, or a "choose the right reply" question |
| Look and describe (a picture in the book) | a **drawn scene** like the book picture (`04-pictures.md`; the model lesson's family); if the picture is not available, a written scene in `pas:` with the book's own sentences, said in the tell |
| A map not available | an **Arabic description** in `pas:` from which the child picks the English word («الْمَدْرَسَةُ مُقَابِلَ السِّينَمَا» → opposite) |
| Write about yourself / Complete / Talk about | `me` (personal word bank with alternatives) and a distractor that tests the trap |
| Let's Sing | a `tell` with the sung lines, and questions on its gaps (only when the song is public domain; otherwise excluded, as in `english-g5`) |
| Project | excluded if manual (making a clock); personal sentences if written (an ID card) |
| A listening item whose answer a later page states | kept, with that page's sentences as `pas:` (never a hint like «see lesson 2») |

**[later]** Exclude only these, with a written reason: predicting before reading (no right answer); manual projects; oral activities on a missing map; anything with two possible answers («He goes early to bed»); inaccurate book definitions («great = having an effect on people's lives»); sentences that contradict each other in the book («Sports is fun» vs «sports are fun» in Ali's text); listening with an unknown recording.

### 2-3. Parts (lessons)
**[guide]** A unit is split into sessions of about ten minutes, each **9-13 independent questions**. A part carries whole concepts and never splits one. Three book pages usually make three parts. Example (unit 2 in the guide): 1. family members, hair and eyes; 2. is or has got, describe your family; 3. what does he look like? and Sanaa's text.

**[engine]** A part = a `@lesson` with a fixed id (`u2l1`). Lessons may be reordered and new ones added. **A published question never changes id or content**: progress is tied to it (reuse it with an `old` line).

**[user]** From now on every lesson keeps 9-13 independent questions; a short lesson (such as a personal one) is merged into a neighbour or enriched. Shorter lessons in units 1-11 stay as they are (u7l3: 4, u10l3: 5, u4l4: 6).

**[user, 11 Oct 2026]** Two lessons the book does not have close the unit (section 10-7): a **unit test** (`<uid>lt`) in every book unit, a **cumulative review** (`<uid>lr`) in every revision unit.

### 2-4. The four stages of a concept
**[guide]** The child never reaches a scored question before seeing the rule applied and trying it safely.

| Stage | Per concept | Penalty | Help | In the `.hud` |
|---|---|---|---|---|
| Presentation | one card | — | spoken examples | `tell` |
| Worked example | one, 3-5 steps | — | a note per step | `show` with `step:` lines |
| Guided practice | 1-2 | no hearts | visible hint + the rule | any type with `hint:` (makes it guided) |
| Independent practice | 4-9 | a heart per mistake | the rule and the bridge on request | any type with `br:` |

**[guide]** Reference size: a three-page unit = 5-6 concepts, 8 guided, 34 independent, 44-47 inventory items.
**[later]** Vocabulary and reading texts: a tell + a guided question, no worked example (worked examples are for rules). Units 1-11 have 53 tells, 16 worked examples, 34 guided questions.

## 3. Writing the explanation

**[guide]** Explanations in Arabic; English only for examples. Every teaching text is a short sentence, every English example is heard with a tap.

### 3-1. The presentation card (`tell`)
**[guide]**
- The rule in at most two sentences.
- One or more spoken examples, the key word in bold: He **has got** green eyes.
- A table or picture when needed (the family row, close-ups for eyes).
- If the rule conflicts with something learnt before, say it in a warning box: «He's got = He has got, not He is, although you learnt He's = He is».

**[engine]** `title`, one text line, `row:` (table), `eg:` (examples), `ok:` / `no:` / `note:` (warning). `**word**` highlights.
**[later]** The first cell of a row and the first part of an example are **pure English** so they are spoken in the English voice; the Arabic goes in the second cell. Inside an English cell separate words with « · », never « / »: the voice reads the slash aloud («Everybody slash Everyone»). One example per `eg:` line: several examples joined by « / » on one line were shown as one merged sentence (44 examples in `english-g5`).
**[later]** **The card is the question's reference** (principle 9): a rule card lists the forms its questions choose between (*go, went* · *buy, bought* · *make, made*), the signal words (*yesterday, last night, ago* → past), and a `words` card gives the meaning of every word a meaning question asks about (*interesting, wonderful, delicious…* before «We had an ___ time»). A card with `kind: words` shows the kicker «كَلِمَاتٌ جَدِيدَةٌ»; a rule card has no `kind`.

Real example (unit 2, in `.hud`):
```
t1 tell: الْقَاعِدَةُ: is أَمْ has got؟ | cv: 14.L.2 14.L.4
  نَسْتَعْمِلُ is مَعَ صِفَةٍ لِلْجِسْمِ، وَنَسْتَعْمِلُ has got مَعَ شَيْءٍ يَمْلِكُهُ الشَّخْصُ.
  row: tall · short · thin => صِفَاتٌ لِلْجِسْمِ ← is
  row: hair · eyes · children => أَشْيَاءُ لِلشَّخْصِ ← has got
  row: he · she · it → has got => مَعَ الْمُفْرَدِ
  row: I · you · we · they → have got => مَعَ الضَّمَائِرِ الْأُخْرَى
  eg: He **is** tall. => هُوَ طَوِيلٌ.
  eg: **He's got** green eyes. => عَيْنَاهُ خَضْرَاوَانِ.
  ok: He's got = He has got
  no: He's got = He is got
  note: [[انْتَبِهْ|انْتَبِهِي]]: 's فِي He's got اخْتِصَارُ has، لَا is.
```

### 3-2. The worked example (`show`)
**[guide]** The example is built in front of the child step by step: an English line + an Arabic note saying why; the line is spoken when it appears.

| Step | Line | Note |
|---|---|---|
| 1 | hair | نَبْدَأُ بِالِاسْمِ: الشَّعْرُ. |
| 2 | blond hair | قَبْلَهُ لَوْنُهُ: أَشْقَرُ. |
| 3 | long blond hair | وَقَبْلَ اللَّوْنِ طُولُهُ: طَوِيلٌ. |
| 4 | short black hair | وَعَلَى التَّرْتِيبِ نَفْسِهِ نَصِفُ شَعْرَ آدَمَ. |

**[guide]** It ends with a trap warning (`ok:` / `no:`): «نقول long black hair، ولا نقول black long hair».
**[later]** **The worked example's sentence is never one of the questions' sentences**, so it reveals no answer. Unit 3 used «My mum ___ breakfast», a question of the same lesson; it became «Dan ___ his teeth.» → «Dan = he» → «he → brushes» → «Dan **brushes** his teeth.». Unit 1 had «Adam and Allan ___ my brothers» next to a nearly identical question. In `english-g5` eleven units had this leak; a sentence from another lesson of the unit, or from the reading text, replaced it.

## 4. Traps: the basis of the best questions

**[guide]** Before writing, list the points where the child easily goes wrong; each gets at least one independent question.
- «Adam and Allan are in Ahmed's class» is false: the text says same school, not same class.
- «Tina has got two children» is false: «I» in the text is Sanaa, the mother.
- «My grandmother's hair ___ white» takes **is**: the hair itself is described.
- A deliberately shared feature: the father and the little brother both have green eyes, so «He is tall and he's got green eyes» is only answered by reading the whole sentence.

**[later]** Traps added in units 3-11: «I'm ten years old» with the distractor *have*; 5:45 = «quarter to six» vs «quarter to five»; s/es with he, she, it; «on a farm» not «in a farm»; «Where is she going?» → «She's going to the library», not «She goes to the library every day».

## 5. The rule card and the bridge sentence

**[guide]** Every concept has a rule card that opens from «ذَكِّرْنِي بِالْقَاعِدَةِ» without costing a heart. Every independent question carries a **bridge sentence** that links the rule to this question without giving the answer.
**[engine]** The bridge is `br:`. The rule card is the `tell` itself, shown with the bridge above it. `rc:` chooses which card; the default is the last tell before the question (**write `rc:` when the question belongs to an earlier concept**, like q8 → t1 in the model lesson). `rc:` may also point to a card placed later in the same lesson. The bridge also appears after the first mistake.
**[deferred]** Highlighting one line of the card (`bridgeKey`). Substitute: the bridge names the line in words («أَبِي شَخْصٌ وَاحِدٌ»).

| Question | Good bridge | Bad bridge | Source |
|---|---|---|---|
| Zein ___ from Tunis. | زين شخص واحد. | الجواب is. | [guide] |
| He ___ tall and thin. | «طويل ونحيف» صفتان للجسم، لا شيء يُملك. | استعمل is مع الصفات. | [guide] |
| Tina has got two children. | من قالت I've got two children؟ | سناء هي الأم. | [guide] |
| Adam and Allan are in Ahmed's class. | ما الفرق بين school وclass؟ | الجواب False. | [later] |
| His sister ___ long blond hair. | الشعر شيء لها. | استعمل has got. | [later] |
| Lights were on the water. That was ___. | كَيْفَ يَبْدُو مَنْظَرُ الْأَضْوَاءِ عَلَى الْمَاءِ؟ | الْأَضْوَاءُ مَنْظَرٌ جَمِيلٌ. | [later] |
| The Opera House is in ___. | ابْحَثْ عَنْ tickets فِي النَّصِّ: إِلَى أَيِّ بَلَدٍ سَيُسَافِرَانِ؟ | ابْحَثْ فِي الدَّرْسِ الثَّانِي. | [later] |

**[guide]** A good bridge points to the evidence; a bad one gives the answer or repeats the rule without linking it.
**[later]** A bridge for every independent question except `match` (corrected pair by pair); a guided question carries `hint:` instead. A bridge never names a page, a unit or another lesson (principle 9). A "find the error" bridge names the rule the wrong word breaks (*بَعْدَ will يَأْتِي الْفِعْلُ بِشَكْلِهِ الْأَصْلِيِّ*), never the word order.

## 6. Style rules

**[guide]**
- Short sentences, words a nine-year-old knows.
- A wrong form is always shown struck through, and never spoken.
- A hint never reveals the answer; it points to where the evidence is.
- Describe the error pattern, not the child: «مع got لا نستخدم is», not «أخطأت في is».

**[later]**
- **The plain Standard Arabic of the book**, no dialect.
- **Address the child in their form:** `[[masc|fem]]`, e.g. «[[اقْرَأْ|اقْرَئِي]]», «[[أَنَا مَاهِرٌ|أَنَا مَاهِرَةٌ]]». The engine picks the form from the child's profile.
- **Diacritics:** full for grades 1-3; only where ambiguous for grades 4-6.
- **Digits:** Eastern Arabic (١ ٢ ٣) in Arabic subjects automatically, as in the children's books; Latin in English automatically.
- **Do not stuff an Arabic sentence with scattered English words**: the text direction scatters them on screen. Forms go in the table.
  - Refused: «نُضِيفُ s إِلَى الْفِعْلِ مَعَ he وَ she وَ it فَقَطْ. وَنُضِيفُ es بَعْدَ sh وَ ch وَ o.»
  - Approved: «نُضِيفُ s أَوْ es إِلَى الْفِعْلِ، كَمَا فِي الْجَدْوَلِ.»
- **An Arabic line ends with an Arabic word** (`check.py` stops on it). An English word may end it only right after a `←` arrow (`… وَفِي آخِرِهِ ← ing`).
- **The base form of the verb** is called «الشَّكْلُ الْأَصْلِيُّ لِلْفِعْلِ», never «الْفِعْلُ الْمُجَرَّدُ» (an Arabic-grammar term the child confuses). Every unit that uses it has the guide tip: «الشَّكْلُ الْأَصْلِيُّ لِلْفِعْلِ هُوَ الْفِعْلُ دُونَ زِيَادَةٍ، مِثْلُ play وَgo، فَلَا نُضِيفُ إِلَيْهِ s أَوْ ed أَوْ ing وَلَا نُغَيِّرُهُ.»
- **The explanation after the answer** (`ex:`, `why` in the guide): one positive sentence restating the right information («He lives in London.»), not «your answer is wrong because…». The default is the finished sentence (fill, wbank, err, order, mc).
- **True/false that tests a rule** is asked as «هَلْ هَذِهِ الْجُمْلَةُ صَحِيحَةٌ لُغَوِيًّا؟» (`$GRAMMAR_TF`); otherwise the child may judge «There are three bedrooms in my house» by their own home.

## 7. Question types

**[guide]** Ten types, six of them production (the child builds the answer); the unit's balance rests on them.

| Guide type | The child | Production | In the `.hud` |
|---|---|---|---|
| word_bank | orders words into a sentence, with distractors | yes | `wbank` (`x:` distractors, `given:`) |
| sequence | orders a dialogue; lines fixed, numbers in place | yes | `seq` (`A: … / B: …`, `given:`) |
| sort | sorts items into two or three boxes | yes | `sort` |
| map | taps a place on a zoomable map | yes | **[deferred]** substitute: a drawn map (`img:`) or an Arabic description in `pas:`, with `fill` or `mc` |
| diagram | taps a node in a diagram (family tree) | yes | **[deferred]** substitute: a drawn diagram + `mc` («Who has got white hair?») |
| people | taps the person matching a description | yes | **[deferred]** substitute: a drawn scene with names under people + `mc` (q7 in the model lesson) |
| choice | picks one of three options | no | `mc` (correct first; the engine shuffles); no `portrait` |
| tf | judges a sentence | no | `tf` |
| error | taps the wrong word | no | `err` (`*word*` => correction) |
| match | links two columns | no | `match` |

**[engine]** Types not in the guide: `fill` (one `___`, answer as text); `order`/`letters` (ordering words or letters, counts as **production**); `listen`; `pic`; `cls`; `num` (counts as **production** in maths); a clock with `clock:`.
**[later]** Listening forms built from existing types (used by the unit test, `03` P19): **listen and build** = `wbank` + `speak:` (the sentence is heard, the tiles are built); **listen and order** = `order` + `speak:`; **listen and choose the sentence** = `listen` with three of the unit's sentences as options; **listen and choose the meaning** = `listen` with Arabic options. `speak:` is read with the instruction when the child taps the speaker; give these an `ins:` that says to listen first.

| Guide field | In the engine / `.hud` |
|---|---|
| ask | by type: question, statement, sentence, prompt, item (the main text) |
| sayAsk | `speak:`; `say:` + `lang:` in listening questions |
| why | `ex:` (explain) |
| bridgeText | `br:` (bridge) |
| bridgeKey | `rc:` partly (the whole card, not one line) |
| covers | `cv:` |
| src | `@src` / `src:` in the form «ص 12، تمرين 7ب» |
| hint | `hint:` (guided automatically) |

**[guide]** Two optional marks:
- `personal`: a question about the child (age, country, mother's hair). The slot accepts several right alternatives: `I'm {nine/ten/eleven} years old`. **The structure is corrected, not the fact.** **[engine]** `me:`; `{name}` is the child's name.
- `variants` (voice / text versions): **[engine]** not needed; the engine turns listening questions into reading on a device without voices.

## 8. Distribution rules

**[guide]**
- **Production:** at least two production questions per concept, and never under 20% of the unit. The guide's two units reached 53-59%.
- ~~Variety: the same type never more than twice in a row.~~ **[user: cancelled]** Questions follow the book's order within the concept's stages; type repetition is not policed.
- **Evidence:** every question carries what the child answers from, without guessing. In ordering a dialogue: speaker names visible, and the first line given when the dialogue allows more than one order.
- **Shuffling:** options are shuffled for every question. Before shuffling, the right answer was first in 26 of 26 questions; after it, in 35%. **[engine]** automatic.
- **Distractors:** from the same category (am / is / are), one of them a known common error. A word bank has one distractor that tests the rule (is next to has got).
- **Reference:** every question carries its book page: «ص ١٢ تمرين ٧ب».
- **The personal question** is never the first independent question of the unit: it accepts no factual error.
- **Small details in close-ups:** eye colour is lost in a full row on a phone screen; ask about it on a close-up of the face. **[engine]** `closeup` template, width 196 (`04-pictures.md`).
- **Instructions:** a beginner gets three options; the question in English, the instruction in Arabic («اضغط على: grandmother»).

**[later]** Two-option questions reveal the answer at the first mistake (the second chance would give it away), so **every `mc`, `fill` and `listen` has at least three options** (`english-g5` had 45 two-option questions; all got a third). A book with two choices («(travel - travelled)») gets a third that is plainly wrong or ungrammatical (*travelling*, *will meets*, *wills*), never a second valid answer.
**[later]** **Word-bank distractors: 2–3**, each an error form a child really makes (wrong tense, missing or extra -s, *-ing* after *will*, *musts*, *Charle's*, *cozyer*), and:
- **no distractor may build another valid sentence with the same number of tiles** (section 10-1 lists the cases met);
- a distractor that replaces a capitalised first word or a word carrying end punctuation copies that form (*Turns*, *smells.*), or the capital letter or full stop gives the answer away;
- the engine's default instruction says «كَلِمَةٌ زَائِدَةٌ» (one), so with 2 or 3 set `ins:` to «[[ابْنِ|ابْنِي]] الْجُمْلَةَ، وَبَيْنَ الْبِطَاقَاتِ كَلِمَتَانِ زَائِدَتَانِ» / «… ثَلَاثُ كَلِمَاتٍ زَائِدَةٍ»;
- a word bank that answers a question carries the question as `prompt:` (*What did people do in the past?*), so a present-tense distractor cannot build a valid answer.

**[user]** Production: **minimum 20%** of the unit's questions, as in the guide; **target 40%+** from now on, with `wbank`, `seq`, `sort`, `order`. Units 1-11 reached 28% and stay as they are.
**[user]** Type repetition is **not policed**; variety comes from the four stages and the production share. The guide's "no more than twice in a row" is cancelled: following the book's order comes first, and policing it costs without enough teaching return.

## 9. Feedback

**[guide, principles 4 and 6]**
- **First mistake:** a second chance. **[engine]** The bridge appears and the wrong option is struck out; in sorting, right cards stay and wrong ones return.
- **Second mistake:** the answer with its reason (`ex:`), and the question returns at the end of the lesson.
- **Stars:** from first-try correct answers. **[later]** A bonus for a whole lesson without a mistake; nothing for merely finishing.
- **«ذَكِّرْنِي بِالْقَاعِدَةِ»** on every question, costing no heart.

## 10. Later decisions the guide does not cover

1. **One answer only** (principle 8). Corrected examples:

| Refused | Why | Substitute |
|---|---|---|
| «I ___ my hair» with distractor *wash* | «I wash my hair» is fine | distractors *get* and *have* |
| «The restaurant is ___ the park and the museum» with distractor *behind* | «behind the park and the museum» is fine | the question tied to a line of the map: «الْمَطْعَمُ بَيْنَ الْحَدِيقَةِ وَالْمَتْحَفِ» |
| a worked example striking out «next to the bank and the school» | the phrase is fine | the struck-out form became the real error «between the bank» |
| «It's time to wake up, I have to ___» with distractor *wash* | «I have to wash» stands alone | distractors «go to bed» and «watch TV» |
| `wbank` «We won't have a meeting this Sunday.» with distractor *don't* | «We don't have a meeting this Sunday.» is fine | distractors *has*, *to* |
| `wbank` «Have you got anything to eat?» / «Do we have any?» with *something* / *some* | *some* in a question is fine | distractors *has*, *eats* |
| `wbank` «She is Charles's mother.» / «These are the students' books.» with *Charles'* / *student's* | both are valid English | *Charle's*, *students's* |
| `wbank` «It is hers.» with *her* and no question | «It is her.» is valid alone | `prompt: Whose bat is this?` |
| `wbank` «They went to the market to shop.» with *go* and no question | «They go to the market to shop.» is valid | `prompt: What did people do in the past?` |
| `wbank` «We had an interesting time.» with *easy* | «an easy time» is fine | *different* (only *an interesting* fits) |
| `mc` odd one out «cottage / hut / city / villa» written in book order in `.hud` | the first option is the key, so *cottage* became the answer | the odd word written first |

2. **Published questions are untouchable:** id and content never change; only `cv`, `br`, `hint` (guided), `src`, `rc` may be added. The `old` line enforces it and `compare_packages.js` refuses anything else. **[user, 11 Oct 2026]** The one exception is a change the user orders explicitly across published units (Phase A of `english-g5`): every id is kept, nothing is removed, and the report states how many questions changed.
3. **Book errors:** a language error is written correctly and reported to the parent («leaves to school» → «goes to school»). If a text contradicts its exercise, follow the text and report it: Maher's text says «2 kilometers», the exercise «5». The error stays as printed in the saved page text (`texts/`), listed at its end.
4. **The unit guide (explanation screen) is an explanation, not the text.** The user's correction: «وددت لو كان يحوي دليل الوحدة على شرح لمحتوى الوحدة وليس فقط نص تلك الوحدة». It holds: «مَاذَا سَنَتَعَلَّمُ؟»; the words table; each rule with explanation and translated examples; a warning for the common error; an Arabic summary of the reading text; in revision units, where each rule was taught, and a "right ← we don't say the wrong" table. **[later]** In a revision unit the **lesson cards** are real references (each rule stated, each word's meaning given); a card that only maps rules to unit numbers is not a reference (principle 9).
   **[user, 12 Oct 2026]** **No English pronunciation written in Arabic letters** (no «نَلْفِظُهَا: آوَر», no «تُلْفَظُ: كْلَاسْرُوم») in any card, guide or row: the child hears every English word by touching it (engine 3.2). In the user's words: «لا اريد ان يحتوي الملف على اللفظ العربي … يكفي الصوت». A pronunciation card says what happens in Arabic words («الْحَرْفُ h صَامِتٌ») and lets the word be heard.
5. **Delivery in reviewable steps**, at the user's request: «ابدأ ولكن جزء العمل ليتسنى لي الاطلاع على مراحل التقدم». In this project: one conversation per subject (the user's decision, 12 Oct 2026), delivered lesson by lesson, each with a report on coverage, transformations and exclusions.
6. **[user] Earlier units are not re-audited.** Effort goes to improving the style of coming units. A finished unit is reopened only for a necessary style improvement, never for formal checks (type sequence, production share, lesson length). In the user's words: «لا اريد اعادة تدقيق في الوحدات السابقة ان ذلك مكلف جدا التركيز يجب ان يتصب على تطوير الاسلوب فقط». A whole-course pass happens only when the user orders it (as Phase A).
7. **[user, 11 Oct 2026] Unit test and cumulative review.** Every book unit ends with a lesson `<uid>lt` «Unit Test», 9–11 questions in forms its lessons did not use (find the error, the four listening forms of section 7), about 45% production, opened by copies of the unit's rule and words cards titled «تَذْكِرَةٌ: …» so «ذَكِّرْنِي» still works; every revision unit ends with `<uid>lr` «Cumulative Review», about 12 items from the block's units after copies of the revision's own cards. Only the book's material; no new content. Pattern: `03` P19–P20.

## 11. Checklist before delivering a unit

Each item is a yes/no question; any "no" means rewriting that part. For the new unit only; never applied back to finished units (10-6). Items marked ⚙ are checked by `check.py`; the rest need your own reading.

- [ ] The book's text saved (student-tutor skill, or the book file in Drive) before the inventory? (`08` §1, §7)
- [ ] Everything built from the attached book text, nothing from memory? (principle 7)
- [ ] ⚙ Every item on the unit's pages has a status: practised, example, or excluded with a written reason? (2-1)
- [ ] Everything not copyable literally transformed, every exclusion in an allowed category? (2-2)
- [ ] ⚙ Every lesson 9-13 independent questions, no concept split between lessons? (2-3)
- [ ] Every concept through the four stages in order, worked examples of 3-5 steps? (2-4)
- [ ] Cards of at most two sentences, spoken cells pure English with « · » not « / », a warning for any conflict with earlier learning? (3-1)
- [ ] **Every question answerable from its screen, its card and its bridge only?** The whole reading text in a card, the forms and meanings in the card a question opens, no reference to a page, unit or lesson? (principle 9)
- [ ] The worked example's sentence is not a question's sentence? (3-2)
- [ ] Every trap on the pages has an independent question? (4)
- [ ] ⚙ Every independent question has a bridge pointing to the evidence without revealing the answer (except match), every guided one a hint? (5)
- [ ] Masculine/feminine forms, plain Standard Arabic, wrong forms struck and silent, the pattern described not the child? ⚙ every Arabic line ends with an Arabic word? (6)
- [ ] ⚙ Production 40%+ (never under 20%), two production questions per concept? (8)
- [ ] At least three options in every `mc`/`fill`/`listen`; 2–3 word-bank distractors, error forms, copying capitals and punctuation, with the count in `ins:`? (8)
- [ ] ⚙ The personal question is not the first independent question? (8)
- [ ] ⚙ Every question has its book reference? (8)
- [ ] **Every question has exactly one correct answer, and no word-bank distractor builds a second valid sentence?** (10-1)
- [ ] ⚙ Published questions' ids and content unchanged? (10-2)
- [ ] Book language errors corrected and reported? (10-3)
- [ ] The unit guide is an explanation, not the text? (10-4)
- [ ] The unit test (or, in a revision, the cumulative review) is there? (10-7)
- [ ] ⚙ Every question fits the phone screen without scrolling, and every answer key is accepted by the engine? (check.py)
- [ ] The contents file made from the unit file? (`08` §2)

## Change log

- **1.0** (28 Sep 2026): the full version of the user's guide, the decisions of 28 Sep, purposeful pictures (engine 3.1).
- **2.0** (1 Oct 2026): rewritten in English with an Arabic summary; engine fields shown in the compact `.hud` syntax; checklist marks what `check.py` verifies; "Arabic line ends with an Arabic word" now checked automatically.
- **2.3** (12 Oct 2026): 10-4, no English pronunciation in Arabic letters anywhere; the word is heard by touching it (engine 3.2), the user's decision for every subject.
- **2.2** (12 Oct 2026): 10-5, one conversation per subject, delivered lesson by lesson.
- **2.1** (12 Oct 2026): from the `english-g5` course (Phase A): principle 9, the game replaces the book for its exercises; cards hold forms and meanings; « · » in spoken cells, one example per `eg:`; three options everywhere; 2–3 word-bank distractors that build no second valid sentence, copy capitals and punctuation, with the count in the instruction; «الشَّكْلُ الْأَصْلِيُّ لِلْفِعْلِ» replaces «الْفِعْلُ الْمُجَرَّدُ»; real reference cards in revision units; unit test and cumulative review lessons; listening forms from existing types; the page text saved before the inventory and a contents file at delivery; new one-answer cases in 10-1.
- **2.4** (26 Nov 2026): the book's saved text is read from the student-tutor skill or from Google Drive (`08` 5.0); two lines changed, no rule changed.
- **2.5** (26 Nov 2026): the book's text in Drive is one book file per subject (`08` 5.1); two lines changed.
