# Subject style: English, grade 5, support layer (support mode of `english-g5`)

> طبقة الدعم في منهاج الإنكليزية للصف الخامس، لطالب مستواه أضعف من صفّه: يشغّلها وليّ الأمر لطفل بعينه («وضع الدعم» في لوحته، المحرّك 3.3). الأسئلة والمستويات نفسها كاملة، ومعها شرح أكثر وترجمة.
> تُبنى آليًّا من ملف المادة `english-g5` مع ملفات ترجمة مكتوبة يدويًّا لكل وحدة، وتُكتب داخل الملف نفسه (`support` و`supportOnly`)؛ ولا تُكتب بالصيغة المختصرة.

**Version 2.0** · updated 12 Oct 2026

This file is for this layer only. General rules: `01`, `03`, `04`. The content (units, lessons, questions, inventory, covers, ids) is exactly the content of `english-g5` (style file `05-subject-english-g5.md`); this file only describes what support mode adds and how it is built.

## Where it lives

No separate course: the layer is inside `english-g5.hudhud.json` (engine 3.3, `references/pack-format.md` «وضع الدعم لكل طفل»):
- `support: {…}` on a question (`instruction`, `bridge`, `hint`, `explain`, `guided`) or a rule card (`title`, `text`, `table`, `examples`): what a child in support mode sees instead;
- `supportOnly: true` on the words card «كلمات الدرس» at the start of each lesson (95 cards).

Without support mode the course is exactly the published `english-g5`. The parent turns support mode on per child (parent panel → the child's card → «وضع الدعم»), and can turn it off at any time: questions, keys and progress are the same in both modes. The earlier separate course `english-g5s` (v1.0) is retired: remove it from the game.

## The user's decisions (12 Oct 2026)

- First a separate subject `english-g5s` (v1.0); then, the same day, **one course with a support mode per child** (the user chose it over keeping two courses or replacing the original), because the support version is longer: it adds help, not coverage.
- **Nothing is cut**: every unit, lesson and question of `english-g5` stays.
- Translation in two places: the hard words always with the question (instruction line), and the full translation after the first mistake (bridge). Guided questions carry the translation in their hint too.
- A words card per lesson, simpler rule explanations with more translated examples, more guided questions, clearer instructions.
- **No Arabic-letter pronunciation** (like «هَاوْإِيفَر»): the voice is enough. Every English word is heard by touching it (engine 3.2, below).

## What each question gets (built by `build.py`)

| Type | Instruction (always visible) | Bridge (after a mistake, and in «ذكّرني بالقاعدة» at any time) | Explain (after answering) |
|---|---|---|---|
| fill_blank | task + up to 3 hard words `word = meaning` (never a word in the options) | meaning of the sentence with ___ kept, then the old bridge | correct sentence · meaning |
| multiple_choice, listen_choice | task + meaning of the question (an Arabic task question is used as the instruction itself) | old bridge | answer · meaning |
| true_false | task + hard words | meaning of the statement | correct sentence · meaning |
| find_error | task + intended meaning of the correct sentence | old bridge | correct sentence · meaning |
| word_bank | «ابنِ بالإنكليزية: «meaning»» + extra-word count | old bridge | sentence · meaning |
| word_bank / order heard («استمع…») | old instruction | meaning of the sentence | sentence · meaning |
| order with a prompt | task + meaning of the prompt with ___ | old bridge | sentence · meaning |
| personal word_bank | task + frame meaning + each choice's meaning (written per question) | old bridge | old explain |
| sort, matching, sequence | clear task (+ bins' or definitions' meaning when written) | dialogue meaning for sequence | — |
| any question with a passage | short task only (screen space) | passage meaning + sentence meaning | sentence · meaning |

- **The bridge doubles as the on-demand hint**: the engine shows `bridge` at the top of «ذكّرني بالقاعدة», so the child can open the full meaning before answering. The words card says so.
- **Never give the answer away**: when the blank or the choice is a meaning (a place, a word, a time, must/mustn't, a possessive, someone/something, a question word, a reading fact), the translation keeps ___ or «…». When the choice is grammar only (has/have, do/does, -s, -ing), the full meaning is fine. Listening items never translate the heard sentence before answering. Punctuation and spelling items get no translation (`-` in the dictionary).
- **Guided**: two guided questions per concept (the existing one + the next suitable one), keeping 9+ independent questions per lesson. Not for passages, pictures, clocks, sorts, matchings, sequences, personal or heard questions. Tests and reviews stay unguided.
- **Words card** «كلمات الدرس» at the start of every lesson (tests and reviews too): up to 10 words of the unit glossary met in the lesson, new words first, never a word whose meaning a question asks (words already in a words/reading card, or the `say` of an Arabic meaning question).
- **Rule cards**: simpler Arabic text starting with the meaning (have to = «يجب»…), up to 6 translated examples from the book; the unit test's reminder card gets the same text. Reading `tx` cards: every line paired with its translation.
- **Screen fit**: `fitall.py` lowers a question's help step by step until it fits 390×844 in support mode (`compact.json`): 1 = word meanings and hint prefix move to the bridge (a personal question's choices too), 2 = not auto-guided, 3 = original instruction. Now 14 screens are lowered.

## Engine 3.2: tap to hear (all English courses), 3.3: support mode

Every English word in a question's text is spoken when touched; a small speaker badge on the edge of the fill-in card, the statement card and the passage card reads that sentence alone; every English option, tile, line, sort card and matching card is spoken when chosen. Listening questions do not speak their options before the answer. Other subjects are unchanged.

Support mode (3.3): the engine shows `supportOnly` steps and swaps in `support` texts only for a child whose profile has support on, and only in courses that carry a layer (the parent-panel switch appears only then). Engine tests: 189 + 27.

## Build and check

The sources (translations and scripts) are kept in `english-g5-support-sources.zip`, delivered to the user. A conversation that changes this layer needs that zip and the `english-g5` course file **without** the layer (`english-g5-base.hudhud.json`, in the zip) uploaded; unzip it as `support/`, with the base file as `../step4.json`. `build.py` writes the whole course with its layer.

**A unit of `english-g5` rebuilt from `.hud` loses its layer:** `check.py --prev` refuses it; rebuild the layer with these tools (base file updated first) before delivery.

| File | What |
|---|---|
| `data/uN.txt` | per unit: `@gloss` (word / forms \| meaning), `@dict` (English => Arabic; `!` = the Arabic is the instruction itself; `-` = no translation), `@lesson`, `@tell t3 u3lt/k2` (`text:`, `+eg:`, `set:`, `fixeg:`), `@q id [G] [noi]` (`i:`, `I:`, `b:`, `B:`, `h:`, `e:`, `E:`) |
| `build.py` | `python3 build.py ../step4.json english-g5.hudhud.json [--units u1,u2]`: the course with its layer; lists missing translations and Arabic lines ending in English |
| `need.sh uN` | compact view of a unit + the strings still missing |
| `check.sh uN` | build that unit with its layer and run `check.py --prev` (engine 3.3: plays every lesson in both modes) |
| `fitall.py` | checks all units in parallel (both modes) and lowers the help level of any support screen that does not fit; `check.py` predicts the worst shuffle of the tiles, so one clean round is enough |
| `rev.py file [-f]` | quick review of instructions and bridges |

Arabic fully diacritized; the child addressed with `[[masc|fem]]` wherever «you» is translated.

## Traps specific to this version

- A translation that answers the question (see «never give the answer away»).
- A line that ends in English (`… نُضِيفُ not.`): end every Arabic sentence with an Arabic word.
- Passage sentences joined by «…» are looked up as one string: add that exact string to the dictionary.
- A reminder card in a test is a different card (`k1`…): give it the same `@tell` text, and check it is a rule card, not a words card.

## Change log

- **1.0** (12 Oct 2026): first version; all 24 units, engine 3.2.
- **2.0** (12 Oct 2026): the separate course becomes a support layer inside `english-g5` (engine 3.3, support mode per child), the user's choice; screen fit checked in both modes, also for the worst shuffle of the tiles (three screens lowered: u1l4 q37, q38, u3l4 m1).
