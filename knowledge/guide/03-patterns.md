# Pattern library: from a book activity to Hudhud questions

> مكتبة الأنماط: لكل نشاط في الكتاب نمطٌ يقول كيف يُبنى في هُدهود، بأسطر الصيغة المختصرة.
> إن لم تجد نمطًا فابنِ بأقربها، ثم اقترح نمطًا جديدًا (بروتوكول التوسيع في 00).

**Version 2.6** · updated 9 Dec 2026

**How to use:** for each activity in the lesson, find its pattern here and apply it. If none fits, build with the closest and propose a new pattern in the same shape (`00-readme.md`, expansion protocol). Examples come from English grade 4 (`english-g4`); `u2l1` = unit 2, lesson 1. Syntax: `references/hud-format.md`.

---

## P01 New vocabulary

- **Sign in the book:** a numbered list of words or pictures; Listen and repeat; Read and match.
- **Build:**
  1. `t1 tell: … | kind: words` with `row: word => معنى` lines (English in the first cell).
  2. `match: word => معنى / …`
  3. `listen: word | word / other / other` (one word said).
  4. If the words are pictured: a picture for each word in a choice question (`pic:` for library pictures).
- **Examples:** u11l1 (computer parts), u9l1 (places in town).
- **Watch:** a spoken cell is in one language. Close words (painting / drawing) are told apart by the Arabic meaning.

## P02 A grammar rule (LET'S LEARN)

- **Sign:** a rule box, a table of forms, or shaded examples.
- **Build:** the four stages (guide 2-4):
  1. `tell`: two sentences, `row:` table, two `eg:`, a warning (`ok:` / `no:` / `note:`).
  2. `show`: 3–5 `step:` lines, with a sentence that is not in the questions.
  3. one or two guided questions (`hint:`).
  4. 4–9 independent, including a `sort:` and a `wbank:` with the rule's distractor (`x: is`).
- **Examples:** `07-model-lesson.hud.txt` (is or has got), u3l1 (-s and -es).
- **Watch:**
  - If the rule clashes with what the child learnt, say so (He's = He is, He's got = He has got).
  - Equations go in table rows, never inside an Arabic sentence.
  - When the rule itself is spatial or relational (near/far, in/on/under, between/behind/next to, positive/negative imperative with a visible result), draw a small raw-SVG scene on the `tell` card and reuse it on the matching independent questions — text alone leaves the child guessing at something a picture settles at a glance (`english-g2` u2, u3, u4).
  - A card's warning block is all or nothing: `note:` alone is refused, it needs `ok:` **and** `no:` beside it. A rule with no natural wrong form still has one — write the error the child is about to make (`no: There are one car.`).
  - In a revision unit the rule was taught in an earlier unit, so its `show` has no free sentence left on the page: take the worked example from the earlier unit's page and give it that page's `src:` (`english-g2` u5l3 uses «Don't run in the corridor.» from p. 18). Never drop the stage to save work, and never build it from a sentence a question asks for.

## P03 Reading text

- **Sign:** Read and do the tasks; a paragraph or a letter.
- **Build:**
  1. `tell: كَلِمَاتُ النَّصِّ | kind: reading` with the text's hard words (`row:` only, no examples).
  2. **The whole text** right after it: `tx tell: <the text's English title> | kind: reading`, text line «[[اقْرَأِ|اقْرَئِي]] النَّصَّ …، وَ[[اضْغَطْ|اضْغَطِي]] عَلَى أَيِّ سَطْرٍ لِتَسْمَعَهُ. سَتَجِدُ النَّصَّ فِي زِرِّ «ذَكِّرْنِي بِالْقَاعِدَةِ» مَعَ كُلِّ سُؤَالٍ.», at most 6 `eg:` lines (a sentence or a short chunk each, no translation), `cv:` all the text's `s`/`d` items. A long dialogue takes a second card `tx2`. Every comprehension question has `rc: tx`.
  3. The first question guided.
  4. Each question carries in `pas:` the 1–3 sentences it needs, with a competing detail when the text has one (the distractor's fact), so the answer is read, not spotted; «…» skips text; dialogue lines `Name: …` joined by `\n`. About 160–200 characters, less above a word bank.
  5. The bridge points to the telling sentence and ends with an Arabic word: `br: [[ابْحَثْ|ابْحَثِي]] عَنْ years old فِي النَّصِّ.`
  6. `tf:`, `mc:`, `fill:`, `order:` on the book's tasks.
  7. A question for every sentence of the text not covered by the book's tasks.
- **Examples:** u2l2 (Sana's text), u10l2 (Sama's letter); `english-g5` u22l2 (Eid, `tx` card of 6 lines), u13l2 (`tx` + `tx2` for a long dialogue).
- **Watch:**
  - A `wbank` whose answer stands word for word in its `pas:` is a copy: drop the `pas:` (the text is one tap away).
  - A `tf` statement copied from the passage is paraphrased or made false («Nowadays, we know it's Eid from the mosque.» → false, against «from TV»).
  - Adjectives or words a meaning question uses but the text does not explain get their own `words` card before those questions («صِفَاتٌ لِلْوَصْفِ»: interesting, wonderful, delicious…).
  - Who is speaking (I = Sana, not Tina).
  - school, not class.
  - If the text contradicts its exercise, the text wins; tell the user.

## P04 Picture or "Look and describe"

- **Sign:** a question resting on a picture (Look and say, This is Adam's family).
- **Build:**
  1. Draw the scene with templates (`04-pictures.md`): `@img family = scene P1 P2 … aria: "…"`. From a PDF, draw it **as in the book picture**; from text only, invent a scene that carries the book's sentences and say so in the card.
  2. `tell: … | img: family | kind: scene`.
  3. Questions answerable only from the picture; their `rc:` defaults to the scene card.
- **Example:** model lesson t3 and q7–q9.
- **Watch:**
  - People keep fixed features (registry in `04`).
  - Eye colour on a close-up (`img: closeup P`).
  - A feature shared on purpose by two people.

## P05 Map and places

- **Sign:** Look at the map, or place prepositions (between, opposite…).
- **Build:**
  - Today: an Arabic description of the map in `pas:` («الْمَدْرَسَةُ مُقَابِلَ السِّينَمَا»), and `fill:` with the English preposition.
  - Or a simple drawn map with place names (a new template: propose it).
- **Example:** u9l3.
- **Watch:**
  - "behind the park and the museum" is grammatical, so tie the question to a line of the description.
  - between = in the middle of two places.

## P06 Dialogue

- **Sign:** Practise the conversation; Listen and order; Ask and answer.
- **Build:**
  - `seq: A: … / B: … / …` (3–8 lines) with speaker names; `given: 1` when the dialogue allows more than one order.
  - Or "choose the right reply": `mc: <line> | reply / … | ins: $REPLY`.
  - A two-line exchange (`seq` needs 3–8 lines, so two lines do not fit `seq`): build it as "choose the right reply" instead (`english-g2` u2).
  - **A dialogue of more than four lines does not fit a phone screen as one `seq`.** Eight lines pass every other check and then fail the 390×844 screen test: split them into two `seq` questions of four, each with `given: 1`, cut where the subject changes (greeting, then introducing the friend) — two production questions instead of one, and each is readable (`english-g2` u5l2).
  - Speaker names are rarely printed in the book. Assign them from the lines themselves (whoever says «Hello Peter!» is not Peter) and from the alternation; say so in the delivery report. If the alternation is not forced, use "choose the right reply" instead.
- **Examples:** u1l1, u10l3 (Ola and Shatha), model lesson q10.

## P07 Listening

- **Sign:** Listen and tick / number / circle.
- **Build:**
  - `listen:` with the book's own sentences, if known.
  - If the answer needs a picture, the smallest picture that carries the evidence (`faces_row`).
  - If the recording's script is unknown: the words themselves as vocabulary; the unknown table excluded with a written reason.
- **Examples:** u8l1 (hobbies), model lesson q9.
- **Watch:**
  - "Listen and number" with no order given anywhere on the page (no filled-in example box) cannot be rebuilt as a sequence at all; exclude the ordering, but its pictures can still become independent "what does the picture show" questions wherever a picture matches one sentence of the lesson unambiguously — drop any picture that could match more than one sentence (`english-g2` u4).
  - **With the first box filled in, the same activity becomes a full `seq`**: the given number fixes the start, and the logic of the exchange (greeting → reply → question → answer) fixes the rest. Check that no other order is defensible before building it, then split it by P06's four-line rule (`english-g2` u5l2).

## P08 Pronunciation (silent letters)

- **Sign:** Pronunciation.
- **Build:** a card with `row: hour => الْحَرْفُ h صَامِتٌ` (the child touches *hour* and hears it; no pronunciation written in Arabic letters, `01` 10-4), then `mc: Which letter is silent in hour? | h / o / r` (or `cls:`).
- **Examples:** u4l1, u7l1.

## P09 Personal writing

- **Sign:** Write about yourself; Complete; Talk about your…; Before-you-read questions with a personal answer.
- **Build:** `me: I'm {nine/ten/eleven} years old. | x: have | given: 1 | ex: …`
  - alternatives in the changing slots;
  - a distractor that tests the rule (have with age, is with hair);
  - `{name}` for the child's name;
  - always last in the lesson, never the unit's first independent question.
- **Examples:** u1l4, model lesson q11.
- **Watch:**
  - every alternative inside `{a/b/c}` must be a single word with no internal space — `wbank`-style answers are split on spaces, so a multi-word alternative (`{pencil case/book}`, or whole alternative sentences) is cut into the wrong tiles. Reword the slot down to one word, or move the choice into the fixed part of the sentence and vary something else (`english-g2` u3, u4).
  - A "design your card" project is three personal sentences, not one: name (`{name}`), age, city — each its own `me:` with its own distractor (`are`, `have`, `lives`). Three in a row at the end of the lesson is the book's own card and reads as one task (`english-g2` u5l3).

## P10 Song

- **Sign:** Let's Sing; Let's write and sing.
- **Build:** a card with its spoken lines (`eg:`), then `fill:` on its gaps. A distractor must not complete the meaning on its own.
- **Example:** u3l4.
- **Watch:** "I wash my hair" is correct, so *wash* cannot be a distractor for *brush*.

## P11 Project

- **Build:** manual → excluded with a written reason. Written → personal sentences (the ID card).
- **Example:** u6 (first revision).

## P12 Revision

- **Sign:** Revision.
- **Build:**
  - `err:` for the errors written in the book;
  - `letters:` for scrambled words;
  - `wbank:` for Read and circle sentences;
  - `match: question => answer`;
  - a unit guide with a table of rules and where they were taught;
  - **lesson cards that are real references**: a rules card stating each rule the questions use (question word → kind of answer; time word → verb form; *must / can / will / did* + base; some / any; countable / uncountable), and a words card with the meaning of every word asked about. Odd-one-out words are listed in the question's own order, word by word, without naming the groups («cottage · hut · city · villa => كُوخٌ · كُوخٌ صَغِيرٌ · مَدِينَةٌ · فِيلَّا»);
  - at the end, the cumulative review lesson (P20).
- **Example:** u6. Units u12–u25 already in the game: reuse every published question with `old <lesson> <id> | …` lines. `english-g5` u6, u12, u18, u24 (rules cards after Phase A).
- **Watch:**
  - A revision unit's pages carry several unrelated concepts, so they split into lessons by concept, not by page: a page may serve two lessons (`english-g2` u5: phonics p. 21; hello and how many pp. 22–24; rules and my card pp. 23–24).
  - A board game with a die ("Let's play. Act the rules.") is a manual activity: exclude the game with a written reason, and keep every sentence written on it — those are real items, and the new ones among them deserve their own questions.

## P13 Clock and time

- **Build:**
  - `mc: What time is it? | quarter to four / … | clock: 3:45`;
  - worked example: `step: 3:45 => الطَّوِيلُ عِنْدَ 9` → `step: quarter to => …` → `step: four => …`;
  - the trap: "quarter to" with the coming hour.
- **Example:** u3l2.

## P14 Ordering words or letters

- **Sign:** Reorder; Unscramble.
- **Build:** `order: w1 / w2 / w3` with the book's own words. For letters: `letters: o c l o c k | prompt: It's six ___.`
- **Example:** u6l2 (o'clock letter by letter).
- **Watch:** for a beginner reader, `letters:` on a three or four letter word with its picture (and no word written in the picture) is the cheapest production question there is — spelling practice that needs no reading (`english-g2` u5l1: cat, mat, cake).

## P15 Prediction or opinion question

- **Sign:** Before you read, guess…; an opinion question.
- **Build:** if it has a personal answer, it is P09. Otherwise excluded with a written reason («تَوَقُّعٌ قَبْلَ الْقِرَاءَةِ لَا جَوَابَ صَحِيحَ لَهُ»).

## P16 Coordinate grid: read and plot points (maths)

- **Sign in the book:** a grid with a horizontal and a vertical axis; «ما إحداثيات النقطة…؟», «مثّل النقاط…», «عيّن النقطة… حتى يكون الرباعي مستطيلًا».
- **Build:**
  1. `tell` with the grid drawn as in the book, a `row:` per pair, and `ok: (7,1)` / `no: (1,7)` with a note.
  2. `show`: start at O, count right, count up, write the pair (3–4 steps).
  3. Reading: `mc` with the swapped pair as a distractor; `match: A => (1,0) / …` for a whole exercise; `sort` by axis (horizontal / vertical / neither); `order` of point letters by their first or second number; `seq` of a walk («أَمْشِي… / مِنْ هُنَاكَ أَصْعَدُ… / وَصَلْتُ…») where «مِنْ هُنَاكَ» makes one order the only right one.
  4. Plotting (the engine cannot take a tap on the grid): a picture with three candidate points K, R, S, one of them at the swapped pair, and `mc: أَيُّ نُقْطَةٍ فِي الشَّبَكَةِ تُمَثِّلُ (4,1)؟ | K / R / S`; a plotting `seq` with «مِنْهُ أَصْعَدُ…».
  5. "Make a rectangle": the given points drawn with two sides, `mc` with the right pair, the swapped pair and a near miss.
- **Example:** `math-g5-u1-1` (coordinate grid), lessons u1-1l1 and u1-1l2.
- **Watch:**
  - Write pairs with no space after the comma: `(7,1)`. With a space, an RTL line shows `(1 ,7)`.
  - Never attach a pair to a point letter inside an Arabic sentence (`النقطة A(4,2)` shows `(4,2)A`). Alone, with no Arabic, `L(4,0)` is fine (sort items, table rows).
  - A point letter never ends an Arabic line: «مَا إِحْدَاثِيَّاتُ C فِي الشَّبَكَةِ؟».
  - Never ask the child to order bare number cards into a pair: tiles of pure numbers are laid out right to left.
  - The order of the moves is not unique by itself (up then right reaches the same point): only the wording («مِنْ هُنَاكَ»، «مِنْهُ») makes a sequence unique.

## P17 Phonics: one letter's sound

- **Sign in the book:** "Listen, match and say" / a phonics corner page; a letter in a coloured circle, a few words with that letter highlighted inside them (start, middle or end).
- **Build:**
  1. `t1 tell: صَوْتُ الْحَرْفِ <letter> فِي الْكَلِمَاتِ | kind: words` with a `row: word => معنى` line per word and two `eg:` lines.
  2. A guided `mc: Which word has the sound of <letter>? | <word> / <distractor> / <distractor>` — the distractors are ordinary words with no connection to the letter, not other words from the same lesson that might also carry the sound.
  3. One independent `sort: لَهَا نَفْسُ الصَّوْتِ / لَيْسَ لَهَا | <word1> / <word2> / <word3> | <distractor>` covering every word of the page in one production question.
- **Examples:** `english-g2` u1 ('a'), u2 ('b'), u3 ('e'), u4 ('l').
- **Watch:**
  - TTS cannot say an isolated sound: the child always hears **whole words**, never `/b/` alone.
  - The letter itself sits mid-sentence only; an Arabic line naming it still needs a trailing Arabic word («صَوْتُ الْحَرْفِ b فِي الْكَلِمَاتِ», not «…صَوْتُ الْحَرْفِ b»).
  - One `sort` per phonics page is enough; it already counts as production and covers every word, so added `listen:` questions on the same words are usually redundant.

## P18 Phonics corner: one letter, two sounds, and rhyme

- **Sign in the book:** a whole "Phonics Corner" page between units; a table headed **Short vowel / Long vowel** with the same letter in both columns and two words under each (cat · mat | cake · lake); then "Listen and tick the picture with the same vowel sound" and "Listen and match the same rhyming words".
- **Not P17:** P17 teaches *one* sound of a letter. Here one letter has **two** sounds that the child must tell apart, and a second idea comes with it: rhyme. Two concepts, each with its own four stages.
- **Build:**
  1. **The two sounds.** `tell | kind: rule` with a drawn two-column board (short on the `is`-blue side, long on the orange side, a small icon and the word in each cell), a `row:` per word with its group, `ok: cat = short a` / `no: cat = long a`, and a `note:` that the child listens to the **whole word**.
  2. `show` on a *new* word from the tick-the-picture exercise (bag): hear it whole → compare it with the anchor word → put it in its group. That word is then not asked again (its status is "example").
  3. Guided `mc: Which word has the same sound as cake? | lake / cat / mat`.
  4. Independent: one `sort: صَوْتٌ قَصِيرٌ / صَوْتٌ طَوِيلٌ` over the page's four words (production); `cls: <word> | صَوْتٌ قَصِيرٌ / *صَوْتٌ طَوِيلٌ` with the word's picture for each pictured word the book adds; `letters:` on the short words with a label-free picture (production, P14); one `listen:` for a word whose written form the child should recognise.
  5. **Rhyme** as its own concept: `tell` with a drawn board showing each pair with the shared ending in red (c**at** · m**at**), `show` on a **non**-rhyming pair from the page (bed · fox) so no answer is revealed, a guided `mc: Which word rhymes with cat?`, then `mc` on the other pair and a `match: cat => mat / cake => lake` (the book's own task).
  6. A `sort` that mixes the page's other pictured words (fox, bed) against the sound: «فِيهَا صَوْتُ a الْقَصِيرُ / لَا نَسْمَعُ فِيهَا هَذَا الصَّوْتَ» — production, and it proves the child is judging sounds, not guessing from a group of four known words.
- **Example:** `english-g2` u5l1 (Phonics corner 1, letter a; 9 independent questions, production 45%).
- **Watch:**
  - **An unlabelled picture whose word is not written anywhere is excluded**, with its reason: a cap could be a *hat*, a seated girl could be three words. Everything else on the page is named in the book's own print (cat, mat, cake, lake) or is unmistakable (snake, bag, fox, bed, mouse, pencil). Never name a picture to make an exercise work.
  - A third sound belongs to neither group: *car* is not short *a* and not long *a*, so it is excluded with that reason rather than forced into a bin.
  - The matching exercise's pairs are not recoverable from an unheard recording; take the pairs the book itself prints in the table (cat · mat, cake · lake) and leave the rest.
  - A phonics corner page alone does not carry 9–13 questions of substance if every question must be a sound question. The three `letters:` spelling questions and the rhyme concept are what fill it honestly; padding it with repeated `listen:` items on the same four words does not.
  - Do not teach the silent-e rule that explains cake and lake unless the book states it: it is not on the page.

## P19 Unit test (a lesson the book does not have)

- **Where:** the last lesson of every book unit, id `<uid>lt`, title `Unit Test`, `src` the unit's page range.
- **Build** (9–11 independent questions, about 45% production, all from the unit's own sentences and words):
  1. Reminder cards first: copies of the unit's main rule card (one or two) and one words card, ids `k1…`, titled «تَذْكِرَةٌ: …» (or «تَذْكِرَةٌ بِالْقَاعِدَةِ: …» for a «الْقَاعِدَةُ: …» card). Every question has `rc:` to one of them.
  2. Two **find the error** (`err:`): a sentence of a lesson's `wbank` with one of its wrong-form distractors put in (`err: Tomorrow, they will *flying* to Sydney. => fly`). Its `br:` names the rule the wrong word breaks. Only form errors (missing -s, *-ing* after *will*, *was* with *you*); never a polarity swap (*will / won't*), which leaves a valid sentence.
  3. Four **listen and build**: a lesson's `wbank` with its distractors and `speak:` the sentence; `ins:` «[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى الْجُمْلَةِ، ثُمَّ [[ابْنِهَا|ابْنِيهَا]]، وَبَيْنَ الْبِطَاقَاتِ كَلِمَتَانِ زَائِدَتَانِ».
  4. One **listen and order**: `order:` of a 4–8-word sentence from the text, `speak:` the sentence, `ins:` «[[اسْتَمِعْ|اسْتَمِعِي]] إِلَى الْجُمْلَةِ، ثُمَّ [[رَتِّبْ|رَتِّبِي]] كَلِمَاتِهَا».
  5. Two **listen and choose the sentence**: `listen:` a sentence of the unit, options three of the unit's sentences of at most 9 words / 60 characters that differ clearly in content words; `q: Which sentence do you hear?`.
  6. Two **listen and choose the meaning**: `listen:` a word from the words card, options three Arabic meanings from the same card; `q:` «مَا مَعْنَى الْكَلِمَةِ الَّتِي [[تَسْمَعُهَا|تَسْمَعِينَهَا]]؟».
- **Example:** `english-g5` u1lt … u23lt (twenty tests).
- **Watch:** no two items of the test use the same sentence; a vocabulary item needs an inventory line to cover; three long sentences as options do not fit 390×844.

## P20 Cumulative review (a revision unit's last lesson)

- **Where:** the last lesson of every revision unit, id `<uid>lr`, title `Cumulative Review`.
- **Build:** about 12 hand-picked items from the units of the block (P19's forms: find the error, listen and build, listen and choose the meaning), in groups; each group opens with a copy of the revision unit's own rules or words card (add a row for a rule of the block it lacks). `cv:` points to the revision inventory line that reviews the same rule (the validator accepts only the unit's own items).
- **Example:** `english-g5` u6lr, u12lr, u18lr, u24lr.

> **P21–P30** were written for one subject and stay in its style file until a second subject needs them: P21–P24 in `subjects/05-subject-islamic-g4.md` (Quran passage, hadith, behaviour table, «ماذا تفعل لو»), P25–P29 in `subjects/05-subject-arabic-g4.md` (the Arabic text, grammar rule, spelling, expression, «ألعب وأتعلّم»), P30 in `subjects/05-subject-arabic-g2.md`.

## P31 «أعرب» (parse a word)

- **Where:** Arabic, any grade that parses («مثال معرب»، «أعرب ما تحته خطّ»، «أعرب كلمات الجملة»، an i'rab table). The child cannot type an i'rab, so each form becomes a choice.
- **Build:**
  1. The book's **«مثال معرب»** is the rule's `show`, one step per word, in the book's words and fully vowelled: `step: التَّلَامِيذُ => فَاعِلٌ مَرْفُوعٌ، وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ` (only when its sentence is not asked elsewhere).
  2. **«أعرب ما تحته خطّ»** → `mc` «مَا إِعْرَابُ (قِصَصَ) فِي الْجُمْلَةِ؟» with three i'rab lines from the same rule (فَاعِلٌ مَرْفُوعٌ… / مَفْعُولٌ بِهِ مَنْصُوبٌ… / اسْمٌ مَجْرُورٌ…); the right one in the book's words.
  3. **The sign alone** → `fill` «وَعَلَامَةُ رَفْعِهِ ___» with three signs (الْأَلِفُ / الضَّمَّةُ / الْوَاوُ).
  4. **«أعرب كلمات الجملة»** → `match` word ⇔ its i'rab, at most four pairs (the book's own card game form).
  5. **A whole i'rab table** («أستخرج… وأعربه»، «أصمّم جدولاً») → `sort` by role (فَاعِلٌ / مَفْعُولٌ بِهِ / اسْمٌ مَجْرُورٌ) and a `fill` of the sign.
- **Example:** `arabic-g5` u4-2l2 (الفاعل والمفعول به), u5-3l2 (المضاف إليه), u6-2l2 (الجارّ والمجرور).
- **Watch:** every i'rab line fully vowelled, as the book prints it; the three lines of an `mc` come from the rule being taught, never a role the child has not met; a pronoun on a noun is مضاف إليه, on a verb مفعول به, so ask both when the unit teaches both.

## P32 A speaking or writing form with a printed model

- **Where:** «أتواصل شفويّاً» or «أعبّر كتابيّاً» when the book prints a model text and its elements (a report, a place description, a letter, a summary, character information, diaries). Without a printed model the activity is excluded (oral talk or open writing).
- **Build:**
  1. `tell` with the form's elements as rows: `row: الْمُقَدِّمَةُ => الزَّمَانُ، الْمَكَانُ، الْمُشَارِكُونَ، الْمَهَمَّةُ`.
  2. The model text as a reading card (`kind: reading`).
  3. `show` that finds one element in the model.
  4. Questions on the model: `mc` / `fill` «مَا عُنْوَانُ التَّقْرِيرِ؟»; `sort` of the model's lines into its elements (صِفَاتٌ خَارِجِيَّةٌ / دَاخِلِيَّةٌ); `order` of the elements or of a summary's steps; `mc` «أَيْنَ نَكْتُبُ مُرْفَقَاتِ التَّقْرِيرِ؟».
- **Example:** `arabic-g5` u4-2l4 (التقرير), u4-3l4 (وصف المكان), u5-1l4 (التلخيص), u5-3l4 (معلومات عن شخصيّة), u6-2l4 (اليوميّات).
- **Watch:** the writing task itself («أكتب تقريراً عن…») is excluded with its reason; every key is read off the printed model, not from what a good report "should" contain.

---

## Index of common traps

| Trap | Example | Builds |
|---|---|---|
| A feature shared by two people | black hair for father and mother | a question solved only by reading the whole sentence |
| One word, two meanings | short for body and for hair | two close questions in the same lesson |
| A contraction with two meanings | He's = He is, He's got = He has got | a warning in the card + an *is* distractor |
| Who is speaking | I in Sana's text is the mother | true/false about someone else |
| What is really described | "grandmother's hair ___ white" → is | `fill:` with `br: مَا الْمَوْصُوفُ هُنَا؟` |
| Two close words | same school / same class | true/false |
| Order of adjectives | long black hair | a distractor in reversed order |
| Subject agreement | Dana are → is | `err:` |
| The coming hour | quarter to six = 5:45 | a distractor with the current hour |
| Swapped coordinates | (7,1) ≠ (1,7) | the swapped pair as a distractor; a candidate point at the swapped place |
| Zero on an axis | (5,0) on the horizontal axis, (0,5) on the vertical | `sort` by axis; `mc` with both |
| Imperative verb takes -s by mistake | *Puts* the rubbish in the bin. | `wbank` with the `-s` form as `x:` distractor |
| Negative imperative missing Don't | *Shout*, please. (meant as a prohibition) | a warning card contrasting `Listen…` and `Don't shout…`; `x: shouts` as distractor, never `x: don't` |
| There is with one, There are with many | *There are one green car.* | `wbank: There is one green car. \| x: are`, and `ok:` / `no:` on the card |
| The same letter, two sounds | cat ≠ cake | `sort` into short and long; a `cls` on a new pictured word |
| A rhyme judged by the first sound | cat and cake both start with c | a `show` on a non-rhyming pair; `note:` «آخِرُ الْكَلِمَةِ، لَا أَوَّلُهَا» |
| A distractor that builds a second valid sentence | *We won't have…* with *don't*; *Do we have any?* with *some*; *It is hers.* with *her* | an error-form distractor (*has*, *to*), or a `prompt:` question that rules the alternative out (`01` 10-1) |
| A tile's form gives the answer away | the key *Turn* capitalised, the distractor *turns* not | the distractor copies the form: *Turns*, *smells.* |
| *a / an* decides the adjective | We had an (interesting / different) time | the *an* row on the words card; distractor *different* |
| Feeling vs event adjective | We were all (happy / exciting) | `words` card: happy = feeling, exciting = event |
| In the past vs nowadays | In the past, he (went / go); Nowadays, he (watches / watched) | a rule card with present → past pairs; a `show` on a sentence not asked |

## Change log

- **1.0** (28 Sep 2026): first version. Fifteen patterns and the trap index, from English units 1–11 and the model lesson.
- **2.0** (1 Oct 2026): English with an Arabic summary; build steps in the compact format; P04 uses picture templates; P12 notes `old` lines for u12–u25.
- **2.1** (4 Oct 2026): P16 coordinate grid (read and plot) and two traps, from `math-g5-u1-1`.
- **2.2** (6 Oct 2026): P17 phonics (one letter's sound), proven across four `english-g2` lessons (u1–u4); P02 watch note on drawing spatial/relational rules; P06 watch note on two-line exchanges; P07 watch note on "Listen and number" with no given order; P09 watch note on single-word alternatives only; two imperative traps, from `english-g2` u4.
- **2.3** (6 Oct 2026): P18 phonics corner (one letter, two sounds, and rhyme) from `english-g2` u5l1; P06 and P07 on rebuilding "Listen and number" when the first box is filled, and splitting a long dialogue into two four-line `seq` questions; P02 on warning blocks needing `ok:` and `no:`, and on taking a revision lesson's worked example from the earlier unit's page; P09 on the "design your card" project as three personal sentences; P12 on splitting a revision unit by concept and on board games; P14 on `letters:` for a beginner reader; three new traps.
- **2.4** (12 Oct 2026): from the `english-g5` course (Phase A): P03 puts the whole text in a `tx` card with widened passages and copy rules; P12 asks for real reference cards in revision lessons; new P19 unit test and P20 cumulative review; five traps (distractors building a second valid sentence, tile form giving the answer away, *a/an*, feeling vs event adjectives, in the past vs nowadays).
- **2.5** (12 Oct 2026): P08 without Arabic-letter pronunciation (the user's decision; engine 3.2 speaks every touched word).
- **2.6** (9 Dec 2026): new P31 «أعرب» and P32 a speaking or writing form with a printed model, from the `arabic-g5` course (12 units, built 9 Dec 2026), approved by the user; a note on where P21–P30 are kept.
