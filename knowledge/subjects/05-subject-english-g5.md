# Subject style: English, grade 5 (`english-g5`)

> أسلوب مادة الإنكليزية للصف الخامس وحدها: رأس المادة، وخريطة الدروس، والجرد، والفخاخ المتوقَّعة من صفحة المحتويات.
> المادة مكتملة: ٢٤ وحدة (ص ٦–٧٧) منشورة في `english-g5.hudhud.json`، ومعها «المرحلة أ»: نصوص كاملة داخل اللعبة، وبطاقات قواعد حقيقية، واختبار لكل وحدة، ومراجعة تراكمية في كل مراجعة.

**Version 3.5** · updated 13 Oct 2026

This file is for this subject only. General rules: `01`, `03`, `04`. A separate subject from `english-g4`: nothing is shared except the general rules and the picture templates.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "english-g5", "subject": "english", "grade": 5, "title": "الإنكليزية", "source": "كتاب الطالب، اللغة الإنكليزية، الصف الخامس: الوحدات ١–٢٠ والمراجعات ١–٤ (ص ٦–٧٧)."}
```

Lesson source `english-g5-<unit>.hud`; the check writes `deliver/english-g5-<unit>.hudhud.json`, e.g. `english-g5-u1.hudhud.json`.

**Support layer (engine 3.3):** the published course carries a support mode for weaker pupils, turned on per child by the parent (`support` texts and `supportOnly` words cards; questions unchanged). It is built by its own tools, described in `subjects/05-subject-english-g5s.md`. A unit rebuilt from `.hud` loses its layer: `check.py --prev` refuses it until the layer is rebuilt.

## Lesson map

| Unit id | order | In the book | Pages | Language focus (from the contents) |
|---|---|---|---|---|
| u1 | 10 | Unit 1 At School | 6–8 | have to / has to; Do…have to? Does…have to? |
| u2 | 20 | Unit 2 Family | 9–11 | possessive 's (Hani's house, Anna's dogs) |
| u3 | 30 | Unit 3 Daily Routines | 12–14 | present simple + / − / ?; frequency adverbs |
| u4 | 40 | Unit 4 The Five Senses | 15–17 | present simple; Wh- questions |
| u5 | 50 | Unit 5 Clothes | 18–20 | present continuous; adjectives (striped) |
| u6 | 60 | Revision 1 (+ Project) | 21–23 (confirmed) | revision |
| u7 | 70 | Unit 6 Healthy Lifestyle | 24–26 (confirmed) | should / shouldn't; Why don't you…? |
| u8 | 80 | Unit 7 Hobbies | 27–29 (confirmed) | like + -ing; can |
| u9 | 90 | Unit 8 Inventions | 30–32 (confirmed) | past simple + / − / When did…? |
| u10 | 100 | Unit 9 Music | 33–35 (confirmed) | going to; good at + -ing; interested in |
| u11 | 110 | Unit 10 Technology | 36–38 (confirmed) | imperatives; Don't… before… |
| u12 | 120 | Revision 2 | 39–41 (confirmed) | revision |
| u13 | 130 | Unit 11 Nature | 42–44 (confirmed) | What do you do at the weekend? Who do you go with? |
| u14 | 140 | Unit 12 Jobs | 45–47 (confirmed) | question words |
| u15 | 150 | Unit 13 Houses | 48–50 (confirmed) | comparatives and superlatives |
| u16 | 160 | Unit 14 At the Sports Centre | 51–53 (confirmed) | past continuous; was …ing when … |
| u17 | 170 | Unit 15 Sports Equipment | 54–56 (confirmed) | Whose…? possessive adjectives and pronouns |
| u18 | 180 | Revision 3 | 57–59 (confirmed) | revision |
| u19 | 190 | Unit 16 Food and Drinks | 60–62 (confirmed) | how much / how many; some / any |
| u20 | 200 | Unit 17 Farming | 63–65 (confirmed) | in order to, capital letters |
| u21 | 210 | Unit 18 At the Airport | 66–68 (confirmed) | somebody / anybody / nobody |
| u22 | 220 | Unit 19 Festivals | 69–71 (confirmed) | past simple vs nowadays, -ed sounds |
| u23 | 230 | Unit 20 Places Around the World | 72–74 (confirmed) | will / won't |
| u24 | 240 | Revision 4 | 75–77 (confirmed) | revision |

All pages are confirmed from the uploads. (The contents page's own page numbers are 3 too high from Unit 6 on, because Revision 1 runs pp. 21–23, not 21–26: go by the printed page, never by the contents page.)

Every unit also ends with a lesson the book does not have (Phase A, see below): `<uid>lt` «Unit Test» in each book unit, `<uid>lr` «Cumulative Review» in each revision unit.

- `label` follows the book's numbering: «الوحدة الأولى» … «الوحدة العشرون», «المراجعة الأولى» … «الرابعة». Unit ids differ from book numbers from Revision 1 (`u6`) on, as in `english-g4`.
- **The whole course is published** (`english-g5.hudhud.json`, u1–u24, 96 lessons). Any later change keeps every lesson id and question id. Changing a published question's content needs the user's explicit approval, as Phase A had, and is reported with `compare_packages.js` (0 removed is required).

## Source and inventory

- The book comes as PDF pages. **The printed page number** is the page id, not the PDF page index (the contents page is printed as p. 5). **Confirmed on u1:** in the PDF text the number comes at the **start** of each page's text («6», «7», «8»); the unit's first page also carries the unit title («1 At School»).
- Item id `<page>.<exercise>.<item>` (the converter adds `p`), as in `english-g4`:
  - `s1…` reading-text sentences; `a.1`, `b.2` sub-tasks; `L.1…` Language Focus / rule-box lines; `P.1…` pronunciation words; `0` the answered example.
- The book's own text is in `texts/english-g5/english-g5-pages.txt` (`08` §1): pp. 57–77 so far; new pages go to new batch files `texts/english-g5/p<first>-<last>.txt`; pp. 6–56 were received before that step existed and can be transcribed from the uploads on request.
- The subject is finished, so its course file is **no longer in the project** (`08` §2): the whole published course, with its support layer, is in the user's archive `english-g5-archive.zip` (Google Drive). For any later change the user gives back `english-g5.hudhud.json` from it (or downloads it from the parent panel); it is the `--prev` file; a unit changed later is saved as its own files in `courses/english-g5/` (`08` 3.1).
- Question reference: `@src ص 6، تمرين 2`, `@src ص 8، LET'S LEARN` (the rule box is printed «LET'S LEARN», as in `english-g4`), `@src ص 6، Pronunciation`.

## Usual unit structure (confirmed on u1)

Each unit is three pages around one grammar focus (the contents' "Language Focus") and one topic. Order seen in u1 (pp. 6–8):
1. Topic vocabulary through «Listen and choose / number» (P01, P07) and «Ask and answer» (P06), then Pronunciation (P08) on the first page.
2. The grammar focus in four stages (P02); most units have **two concepts** (affirmative/negative, then the question form), each with its own four stages.
3. Reading text (P03) or dialogue (P06).
4. A picture to describe (P04) where the book has one.
5. Personal sentences last (P09).

In u1 the LET'S LEARN box comes on the **third** page, after a reading text that already uses the rule: the lessons are ordered places → rule → questions → reading, so the rule is taught before the reading. A unit is split into lessons of 9–13 independent questions without cutting a concept (u1: four lessons).

## Language and display

- Instructions and explanations in Arabic, diacritics only where ambiguous (grade 5), addressing the child with `[[masc|fem]]`.
- Question content and options in English as in the book; digits Latin automatically.
- Small book errors are written correctly and reported. Seen on the contents page (to correct only if they recur in the lesson text): «seeda» → seeds; «four O'clock» → four o'clock; «Sidney» → Sydney; «go on a picnic to the nature» → go on a picnic in nature; «buy sweets from the pastry» → from the pastry shop. Corrected in the lesson texts: «at age of fifteen» → at the age of fifteen; «leave to school» → leave for school; «a black big bag» → a big black bag; «Sidney» → Sydney; «sew» (past) → sewed.
- The verb's base form is called «الشَّكْلُ الْأَصْلِيُّ لِلْفِعْلِ» (never «الْفِعْلُ الْمُجَرَّدُ»); every unit that uses the term has this guide tip: «الشَّكْلُ الْأَصْلِيُّ لِلْفِعْلِ هُوَ الْفِعْلُ دُونَ زِيَادَةٍ، مِثْلُ play وَgo، فَلَا نُضِيفُ إِلَيْهِ s أَوْ ed أَوْ ing وَلَا نُغَيِّرُهُ.»
- Unit 11's function «Expressing obligation» does not match its language focus (weekend activities): follow the lesson text and report.

## Traps specific to this subject (from the contents; each gets a question when its unit comes)

- **u5, seen in the lesson:** present continuous uses `am`/`is`/`are` + verb-`ing`, with negation right after the auxiliary (*isn't putting on*, not *doesn't putting on*); `-ing` spelling has three families — add directly (*wearing*), drop a silent *e* (*having*, *taking*), double the final consonant (*putting*, *swimming*) — worth a card of its own whenever a unit's vocabulary box lists infinitive→`-ing` pairs like this one did.

- **u4, seen in the lesson:** sense verbs (*smell, feel, taste, sound, look*) conjugate exactly like any present-simple verb (*it feels*, *How does it feel?*, never *does it feels*) — same -s/do/does rule as unit 3, just on a new verb set.

- **u3, seen in the lesson:** "twenty to eight" = 7:40 (minutes counted toward the *next* hour, not the current one — same family as the known "quarter to" trap); frequency adverb position is right after the subject (*I always go*), not after the verb; a frequency adverb is chosen by counting ticks in a days-of-week chart against the chart's own legend row, not guessed.

- **u2, seen in the lesson:** possessive `'s` has three forms — singular noun (incl. names ending in *s*, e.g. *Charles's*) → `'s`; regular plural ending in *s* (*students'*) → `'` only; irregular plural not ending in *s* (*children's*) → `'s`. *cousin* is the same word for male and female (no separate pair).

- **u1, seen in the lesson:** *have* alone («Where do you have science?» = a lesson) vs *have to*; the verb after *has to* / *doesn't have to* stays base (*has to listen*, not *has to listens*); *doesn't has to* and *Does she has to* are the common errors; *Anna is 13* has two answers (Britain: secondary, Syria: basic), so it is excluded.

- **have to:** He **has to**, but **Does** he **have to**? (not *Does he has to*); *don't have to* ≠ *mustn't*.
- **'s with three meanings:** Hani's house (possession), He's (he is / he has), dogs (plural); *They are Anna's dogs* (are, not is).
- **Present simple:** he drinks / doesn't drink / Does he drink (no -s after doesn't, does); the frequency adverb before the main verb (I **usually** drink), after *is*.
- **Present continuous:** is / are + -ing with the subject; *What are they wearing?* (are with they).
- **should:** should + base (*should get*, not *should to get*); *Why don't you walk…?* (base, not *walks*).
- **like + -ing** (I like dancing), **can + base** (I can dance).
- **Past simple:** didn't + base (*didn't use*, not *didn't used*); *When did … invent?* (base).
- **going to + base**; **good at + -ing**; **interested in**.
- **Imperatives:** base form; *Don't turn off … before you save*.
- **Comparatives:** cozy → cozier (y → ier); *more expensive than*; *the most expensive*; *than* not *then*.
- **Past continuous:** was with I/he/she, were with they; *was kicking … when the referee stopped* (long action vs short one).
- **Whose:** hers / his as pronouns vs her / his before a noun (*It is hers*, not *It is her*).
- **how much** with uncountables (sugar), **how many** with countables (eggs); *some* in affirmatives, *any* in negatives and questions.
- **in order to + base**.
- **how much / how many, some / any (u19):** *how many* + countable (*eggs*, *peppers*, *apples*), *how much* + uncountable (*sugar*, *butter*, *milk*); *some* in affirmatives, *any* in negatives and questions (*There isn't any butter*, *Do we have any?*); *There is some butter* (uncountable → is), *There are two peppers* (countable → are).
- **in order to / to + base verb; capital letters (u20):** after *in order to* and purpose *to* the verb stays bare (*Bees fly to find flowers*, never *to finding*); names of people, cities and countries start with a capital (*Sana*, *Damascus*, *Syria*).
- **somebody / anybody / nobody / everybody (u21):** *some-* in affirmatives (*Somebody bought the tickets*), *any-* in questions and negatives (*Did anybody see…?*), *no-* already negative (*Nobody took the luggage*, never *didn't*), *every-* for all (*Everybody was…*, singular verb); *-body/-one* for people, *-where* for places, *something* for things. *Somebody/someone*, *nobody/no one* are synonyms.
- **in the past / nowadays (u22):** *in the past* + past verb (*made, went, sent, sewed*), *nowadays* + present verb (*buy, buys, watches*; *he/she/my mother* take -s). The -ed ending has three sounds: /d/ (*climbed, loved*), /id/ (*shouted, started*), /t/ (*stopped, looked*); only the book's six words are classified.
- **will / won't (u23):** *will* and *won't* take the bare verb with every subject (*it will be*, *they won't spend*, never *will flies* or *won't to*); questions put *will* second (*What will you do tomorrow?*, *When will you start…?*); *tomorrow*, *next*, *on Tuesday* signal the future. The two sounds of *ch*: /tʃ/ (*chicken, teacher, kitchen*) and /k/ (*school, chameleon, technology*).
- **Possessive pronouns and adverbs (u17):** *mine / yours / his / hers / ours / theirs* stand alone, *my / your / his / her / our / their* come before a noun (*Is this your racket?*, not *yours racket*); *Whose …?* asks the owner; adverbs: *quiet → quietly*, *happy → happily*, *good → well*, *fast → fast*; after *was/were* use the adjective (*were happy*), after an action verb the adverb (*ran slowly*).
- **Past continuous (u16):** *was* with I/he/she/it/singular, *were* with we/you/they/plural, then verb + ing (*They were playing*, not *They was*); the short interrupting action is past simple (*when the referee ended*, *when my mum called*, *when I saw*), never *calling* or *see*.
- **Comparatives and superlatives (u15):** short adjective + er / the + est (*smaller than*, *the biggest*), y → i (*cozier*, *the coziest*), long adjective → *more … than* / *the most …* (*more beautiful*, *the most expensive*); never *more bigger* or *most big*; the superlative needs *the*.
- **Question words (u14):** Where=place, When=time, What=thing/action, Who=person, How=way, Why=reason; the answer type decides the word (*Because…* → Why, *by bus* → How); prepositions *works in a clinic*, *work on farms*, *at the weekend*.
- **must / mustn't (u13):** no -s on *must*, base verb after it (*We must plant*, not *musts/plants*); *mustn't* = forbidden (*We mustn't cut down trees*), not "don't have to"; reading-card choices use the unit text (*keep it clean*, *the air we breathe*).
- **Imperatives (u11):** the command verb comes first, base form, no subject (*Turn on the computer*, not *Turns*); negative command is *Don't* + base (*Don't write*, not *Don't writes*); pick the verb that fits the object (turn on the computer, send the email, download files, connect to the Internet).
- **going to (u10):** am/is/are by subject (*The students are*, *Our school is*, *My friend is*); base verb after *going to* (*is going to make*, not *makes*); negative *is not going to go*; future time words (tomorrow, next week) against past/habit words (yesterday, last week, always).
- **Past simple (u9):** after *didn't* and *did* the verb stays base (*didn't use*, not *didn't used*; *When did … invent*, not *invented*); irregular forms seen: made, flew, dreamt.
- **can / can't (u8):** no -s with he/she (*She can swim*, not *cans*); the verb after can stays base (*can swim*, not *can swims*); sh vs ch pronunciation pair.
- **Indefinite pronouns take a singular verb:** *Everybody was*, *Does anybody see*.
- **In the past** + past simple vs **nowadays** + present simple.
- **will / won't + base**.

## Fixed people and scenes

None yet. The `english-g4` registry (Adam's family) belongs to that subject and is not reused. People who recur (e.g. Hani and Anna in Unit 2) are added to `04-pictures.md` under `english-g5` by proposal, with the fingerprint `check.py` prints.

## Excluded, with reasons (starting set, the project's allowed categories)

Predicting before reading (no right answer), manual projects, oral activities on missing maps or pictures, anything with two possible answers, inaccurate book definitions, sentences that contradict each other in the book.

**Seen on u7 (Healthy Lifestyle):** a "Listen and number" with no transcript is excluded as usual, but three "Listen and choose a/b/c" items were **kept**, unlike u4's arbitrary ones — their content is general-knowledge or theme-consistent ("healthy eating is easy", matching the unit's own reading text) rather than an arbitrary personal fact, so the book's intended answer is recoverable without audio. A personal "write what you eat for breakfast/lunch/dinner" table with no example at all is excluded as fully open writing.

**Seen on Revision 1:** the Project page (two hands-on choices: a mystery-box guessing game, a paper-clock craft) is excluded whole as a manual activity. A "read and complete" paragraph about winter/summer clothes is excluded like u5's picture-matching: its blanks are answered from small clothing pictures this subject has no template for, and the words are not given in the printed text. A "write sentences then draw" item is excluded as free writing plus drawing, with only its worked example kept (shown, not asked).

**Seen on u5:** "Listen and match children with their names" is audio-only (a name has no visual cue). "Practise with a partner" with literal blank dots (`........`) in the book and no sample answer is oral practice with no fixed text, excluded like u1/u2's partner activities. A "read and number" that asks the child to match four written outfit descriptions to four drawn (uncaptioned) children is **not drawn** — this subject has no clothing-with-colour-and-pattern picture template yet (see Engine features needed), and guessing the artwork's left-to-right order from the PDF text alone risks teaching a wrong fact — so it is rebuilt as plain "Who is wearing...?" questions answered straight from the book's own four caption sentences, with no picture and no left-right guess.

**Seen on u3:** a "Listen and choose a/b" between an affirmative and negative sentence about one picture — the audio script decides, not the picture alone, so it is excluded like any unknown-transcript listening task, not transformed. Likewise "Listen and circle one of two frequency adverbs" inside a printed paragraph: several of its blanks fit more than one adverb without the recording.

**Seen on u4:** a "Listen and choose a/b/c" with arbitrary personal content (car colour, music taste, perfume, hair) is audio-only and excluded, **except** an item with one factually determinable answer ("Lemons taste ___" → sour), which is kept and rebuilt as an ordinary vocabulary question, independent of the audio. A "match the adjective to its sense" table with cells the book leaves blank for the child to invent (no word given for *smell* or *hearing*) is excluded only for those blank cells; the given words are still sorted.

## Engine limits met on u1-u5 (shape questions to them)

- `wbank` / `me`: 2–10 words; a longer book sentence is shortened and the full text goes in `pas:`.
- `order` / `letters`: 2–8 cards; a long word is split in two (`order: class / room | joiner: ""`).
- `me`: alternatives in `{ }` are single words (a phrase breaks the slots).
- A `pas:` of two or more sentences above a word bank of 7+ words does not fit 390×844: give the bank only the sentence it needs.
- `wbank` / `me` sentence: **10 words max** (not just 10 characters) — a book sentence of 11+ words (u2: "My father is tall and he is a very funny person.") must be shortened for `wbank`, or asked as `fill`/`mc` instead, with the full sentence kept in `pas:`.
- `order` / `letters`: a single long word (*grandfather*, 11 letters) exceeds the 8-card limit — split it into two chunks (`order: grand / father | joiner: ""`) instead of `letters:`.
- `clock:` on `mc` works exactly as in `english-g4` (P13); the trap-rich "to/past" vocabulary (*twenty-five to*, *quarter past*…) has no dedicated engine field — taught via a `tell`'s `row:` table and `mc` questions with `clock:`.
- `err:` needs the `*wrong word*` token to end on the asterisk itself — a question mark stuck right after it (`*feels*?`) fails the single-marked-word check; keep punctuation a word away (`Does wood *feels* rough?`) or make the sentence declarative.
- A table row (or hint/bridge) ending in an English word is allowed only right after a `←`/`→` arrow (e.g. `سؤال ← Do`); this unlocked many rows in u4 that named an English word or pronoun (`it`, `do`, `they`) at the end — the lint rule checks the *tail after the last Arabic letter*, so the arrow itself must be the first thing in that tail. **u5 correction:** the arrow must be the *last* thing before the line ends, not just present somewhere earlier in the line — `نحذف الحرف الأخير ← e، ثم نضيف ing` still fails because `ing` trails after the arrow's word.
- `seq`: 6 short dialogue lines (one just one word, "medium.") overflowed the screen even though longer 5-line dialogues elsewhere fit — card count and total height matter more than word count per line; split an oversized reorder task into a shorter `seq` plus a separate `fill`/`match` for the extra pair.
- `match`: minimum 2 pairs — a single leftover pair from a split exercise needs `fill` or `mc` instead.

## Engine features needed

None known yet. Seen on u1: the school-place pictures of «Listen and choose» (classroom, science lab, computer lab, playground, library, bathroom) have no template, so the places are taught by the Arabic meaning; a picture template for school places would let the game ask them from pictures (propose when wanted; switch to Opus).

Seen on u2: no "tap a person in a family picture" diagram exists (deferred in `01` section 7, substitute is a drawn scene + `mc`); the book's two family pictures (Nina's family, John's family) were not drawn because the text gives no physical description (hair, eyes, skin) to fill a `@person` line, so the lesson stayed text-only. If a unit needs a family-tree diagram, propose the deferred substitute's drawn scene with invented appearances, and say so in the card (switch to Opus for a new template). Likely **picture templates** (not engine features), proposed when their lesson arrives (switch to Opus): clothes with patterns on a person (u5: striped, spotted…); sports objects (u17: bat, trainers); computer parts (u11); a simple map (u23, u21). Until then: raw `img:` shown for review, or an Arabic description in `pas:` (P05).

## Revision-unit pattern (seen on Revision 1)

A revision unit is much shorter than a regular one: its own exercises are mixed one-line grammar/vocabulary recall (matching, choose-the-word) rather than a full four-stage concept, so **one lesson for the whole revision is normal** even under 13 independent questions — do not pad it with invented new teaching. The unit guide may map each grammar point back to the unit that taught it, **but the lesson's cards must be real references** (Phase A): a rules card that states each rule the questions need (question word → answer type; time word → verb form; must/can/will + base; some/any; countable/uncountable…), and a words card with the meanings of every word the questions use (odd-one-out groups are listed in the question's own order, word by word, without naming the category). A card that only says "this rule is from unit 12" is not a reference.

## Phase A conventions (self-sufficiency, 11 Oct 2026)

The student must be able to answer every question from what the game shows: the question screen, its «ذَكِّرْنِي بِالْقَاعِدَةِ» card, and the bridge after a mistake. Never the book.

**Reading texts and dialogues**
- The full text is a `tell` with `kind: reading` and id `tx` (`tx2` when a dialogue needs a second card), placed right after the words card: at most 6 example lines, each a sentence or a short chunk, no translation. Text line: «[[اقْرَأِ|اقْرَئِي]] النَّصَّ …، وَ[[اضْغَطْ|اضْغَطِي]] عَلَى أَيِّ سَطْرٍ لِتَسْمَعَهُ. سَتَجِدُ النَّصَّ فِي زِرِّ «ذَكِّرْنِي بِالْقَاعِدَةِ» مَعَ كُلِّ سُؤَالٍ.» `covers` = all the text's `s`/`d` items.
- The old reading card becomes «كَلِمَاتُ النَّصِّ» (or «كَلِمَاتُ الْحِوَارِ») with its examples removed. Every comprehension question has `recap: tx`.
- A question's `passage` is 1–3 sentences around the evidence, with a competing detail when the text has one (so the answer is read, not spotted); «…» skips text; dialogue lines are `Name: …` separated by `\n`. Keep it short enough to fit (about 160–200 characters, less above a word bank).
- A word bank whose answer stands word for word in its passage loses the passage. A true/false statement copied word for word from the passage is paraphrased or made false.
- Facts that only a recording gave (listening items kept because a page states them) get the page's sentences as `passage`, never a hint like "see lesson 2".

**Options and tiles**
- `mc`/`fill` have at least 3 options; a third option is plainly wrong or ungrammatical, never a second valid answer. Distractors come from real errors (wrong tense, missing -s, *will meets*, *wills*, *musts*, *Charle's*, *students's*, *cozyer*).
- Word banks have 2–3 extra tiles, each an error form. **No extra may build another valid sentence with the same number of tiles.** Checked cases: polarity swaps (*don't/won't/shouldn't/can't*: "We don't have a meeting" is valid), *someone/something* in questions ("Do we have some?"), object pronouns after *It is* ("It is her") unless a `prompt` asks *Whose…?*, *Charles'* and *the student's books* (both valid English), a past verb where the present is also grammatical, synonyms (*Everyone/Everybody*), *the → some* is tolerated only as odd.
- An extra that replaces a capitalised first word or a word carrying end punctuation copies that form (*Turns*, *smells.*), otherwise the tile's capital letter or full stop gives the answer away.
- The engine's default word-bank instruction says «كَلِمَةٌ زَائِدَةٌ» (one); with 2 or 3 extras set `instruction` to «… كَلِمَتَانِ زَائِدَتَانِ» / «… ثَلَاثُ كَلِمَاتٍ زَائِدَةٍ».
- A word bank that answers a question (*What did people do in the past?*) carries that question as `prompt`, so an extra like *go* cannot build a valid present-tense answer.

**Cards, hints and bridges**
- A rule card gives everything its questions need: the rule, the forms (present → past pairs such as *go, went*; *buy, bought*), the meanings of the adjectives or nouns a meaning question uses (a `words` card before them), and the signal words.
- Hints and bridges point to the rule or the evidence, never to the answer, a page, a unit or another lesson.
- A `show` never uses a sentence that appears in its lesson's questions.
- A rule card's `kind` is rule (no `kind`); `kind: words` shows the kicker «كَلِمَاتٌ جَدِيدَةٌ».
- English cells of a `tell` use « · », not « / » (speech reads the slash aloud).

**Unit test (`<uid>lt`, title «Unit Test»)** — built by `tests.py` from the unit's own material, 9–11 questions, about 45% production:
- reminder cards first: copies of the unit's main rule card(s) and words card, retitled «تَذْكِرَةٌ: …» / «تَذْكِرَةٌ بِالْقَاعِدَةِ: …», ids `k1…`; every question recaps one of them;
- forms the lessons do not use: find the error (`find_error`, from an existing word bank with one wrong-form extra put in; its bridge names the broken rule, written per sentence), listen and build (`word_bank` + `speak`, the lesson's tiles), listen and order (`order` + `speak`), listen and choose the sentence (`listen_choice`, three sentences of the unit, ≤ 9 words / 60 characters each), listen and choose the meaning (`listen_choice` with Arabic options from one words card);
- no two items use the same sentence; covers point to the item's inventory line.

**Cumulative review (`<uid>lr`, «Cumulative Review»)** at the end of each revision unit (u6, u12, u18, u24): about 12 hand-picked items from the units of the block (find the error, listen and build, listen and choose the meaning), each group after a copy of the revision unit's own rules or words card; `covers` point to the revision inventory line that reviews the same rule.

**Engine and tool hazards met in Phase A**
- In `.hud` `mc`/`fill` lines the **first** option is the key: writing the odd-one-out options in book order made the wrong word the key (u18, fixed).
- Several examples on one `eg:` line joined by « / » were not split by the converter: 44 examples showed two sentences merged (fixed by splitting).
- A `recap` may point to a `tell` anywhere in the same lesson, even after the question.
- `check.py` on the whole 96-lesson file used to time out while pasting it into the parent panel (fixed in the skill with engine 3.3); unit by unit is still faster.
- Word-bank tiles are shuffled, so a bank near the bottom could wrap into one more row in some orders (u1l4 q37, q38: one pixel off in about one shuffle in four). Engine 3.3 tightened the gap between tile rows, and `check.py` now predicts the worst order.

## Change log

- **1.0** (3 Oct 2026): first version, from the book's contents page (pp. 4–5); structure and page marks to confirm on u1.
- **1.1** (3 Oct 2026): from unit 1 (pp. 6–8): page marks and `@src` forms confirmed; unit structure and lesson order; u1 traps; engine limits; school-place pictures noted.
- **1.2** (5 Oct 2026): from unit 2 (pp. 9–11): the possessive `'s` trap (three forms); `wbank`/`order` length limits (10-word sentence cap, 8-card letter cap); no family-diagram template yet, so a family lesson with no physical description in the text stays text-only (`01` §7 substitute).
- **1.3** (5 Oct 2026): from unit 3 (pp. 12–14): "twenty to eight" and frequency-adverb-position traps; a days-of-week tick chart read against its own legend (no audio needed); two listening exercises (picture a/b, circle-the-adverb) excluded as audio-decided, not transformable from text/picture alone; `clock:` reused from `english-g4` for "to/past" times.
- **1.4** (5 Oct 2026): from unit 4 (pp. 15–17): sense-verb conjugation trap (same -s/do/does rule, new verbs); a factually-determinable item kept out of an otherwise-excluded audio exercise; partial exclusion of a match table whose book leaves some cells for the child to invent; the `err:` punctuation-adjacency bug and the `←`-arrow rule for rows/hints ending in English.
- **1.5** (5 Oct 2026): from unit 5 (pp. 18–20): present continuous and the three `-ing` spelling families; a picture-matching exercise rebuilt as plain text questions because no clothing-pattern template exists yet and the artwork's order cannot be safely read from the PDF text; `seq` screen-fit and `match` minimum-pairs limits; the arrow-position correction for the English-ending-line rule.
- **1.6** (5 Oct 2026): from Revision 1 (pp. 21–23): the revision actually runs pp. 21–23 (with a Project page, excluded), not 21–26 as first guessed from the contents page — pp. 24–26 unconfirmed; a revision unit is normally a single short lesson with a rules-recap table as its only card, not padded to the usual 9–13 independent minimum by inventing new teaching; `guide:` cards use `w:` word-pairs, not `row:` tables, and each `w:` term must be a single phrase (no internal `/`).
- **1.7** (5 Oct 2026): from u7 Healthy Lifestyle (pp. 24–26, confirmed — it follows Revision 1 directly, not pp. 27–29): the contents page's numbering is 3 pages too high from here on, since Revision 1 is shorter than the contents assumed; the lesson map now marks later pages as rough until confirmed. Three "listen and choose" items kept despite being audio-labelled, because their answers are general-knowledge or theme-consistent. `me:` word-bank questions count *every word in every bracketed alternative* toward one shared tile pool (not just the chosen alternative), so keep `{a/b/c}` alternatives short and few, or the combined pool exceeds the 10-word cap.
- **1.8** (7 Oct 2026): from u8 Hobbies (pp. 27–29, confirmed): can/can't trap (no -s, base verb after it); sh/ch sound comparison; four listening choices (27.1.x, transcript unknown), personal before-reading questions (28.5.0) and a 9-picture free-writing task with no template (29.7.0) excluded; a reading-comprehension lesson (u8l2) lands at ~35% production, so add wbank/order questions there when possible.
- **1.9** (7 Oct 2026): from u9 Inventions (pp. 30–32, confirmed): past simple trap (did/didn't + base). The inventor–invention match (30.1.b) is audio-based: only Edison→light bulb and Curie→radium are kept, because the page dialogue states them; Jenner, Baird and Lamarr are excluded (answer only in the recording). The "underline the past verb" exercise became one `sort` question. The write-three-sentences exercise became three `me:` frames (positive, negative, question); the free "my invention" paragraph is kept only as one frame, its name and future-`will` items excluded. Dialogue speakers with no names on the page are labelled Boy / Girl.
- **2.0** (7 Oct 2026): from u10 Music (pp. 33–35, confirmed): going to trap (am/is/are + base verb). Excluded: the four speaker-choice listening items (recording only), the oral picture description of the band (instruments not shown per person, no template), personal before-reading questions, three free picture-writing items and the free paragraph completion. `will` sentences in the reading text are shown only on the reading card (present:), since will is not taught yet. The sentence-completion match (34.6.b) became three `mc` questions with preposition distractors. Arabic bridges cannot end in an English word, so words like *going to* go in the middle of the line.
- **2.1** (7 Oct 2026): from u11 Technology (pp. 36–38, confirmed): imperative trap (base verb, Don't + base). The seven-step email-order exercise is kept as two `seq` questions with a fixed speaker label `Step:` (a `seq` line must be `Label: text`); the order is fixed by the sequence words First/Second/Next/Then/After that/Now/Finally. Excluded: the audio letter-writing (36.1), the oral picture description of downloading a game (36.3), personal before-reading questions (37.5), the email-button screenshot matching (38.8, no template) and three open answers of 38.9 (several correct verbs possible; 38.9.2 kept as an `mc`). `could` and `will` sentences appear on the reading card only (present:). Pronunciation labels written in Arabic words (cannot end a line with a bare English sound label).
- **2.2** (7 Oct 2026): from u13 Nature (pp. 42–44, confirmed; Revision 2 is presumably pp. 39–41 and was not sent, so u12 is still free, and Nature took id u13 / order 130 by position): four lessons because p42 holds two separate concepts (vocabulary + sounds, then facts + a picnic dialogue). The 16 nature words appear only inside an audio circle exercise, so the exercise (42.2) is excluded but the words are taught as two cards with four `match` questions. The four listening T/F facts (42.1) are kept as plain `tf` questions because they are general facts consistent with the unit. Excluded: the oral five-picture description (43.4), the guess-the-topic prompt (43.5). The `ð`/`θ` sounds are labelled in Arabic letters (ذ / ث) in a `sort` since an English phonetic symbol cannot end an Arabic line. Open completion sentences 44.7 became three `me:` frames (must/mustn't), and the interview answers 44.8 became two `mc` questions taken from the reading text. Reading lesson u13l3 production is 38% (not blocking).
- **2.3** (7 Oct 2026): from u14 Jobs (pp. 45–47, confirmed; the book's unit 11 ends at p44, so u13 → u14 are consecutive and Revision 2 is still unsent): question-word trap (answer type decides the word) and preposition choice. The twenty job/place words sit inside two audio exercises, so those exercises (45.1, 45.2) are excluded and the words are taught as four five-word cards with four five-item `match` questions (a `match` can hold 5 pairs). Excluded: oral picture Q&A (46.4), personal before-reading question (46.5), free completion on two pictures (47.10). The reading's matching exercise became three `mc`; the three job riddles (46.7) became `mc` with the page's own option lists. A dialogue with no names uses `Ask:` / `Answer:` as speaker labels.
- **2.4** (7 Oct 2026): from Revision 2 (pp. 39–41, confirmed; built as u12 / order 120 after u13 and u14, ids stay by book position): two lessons (a dialogue-reading lesson, then a vocabulary + hobbies lesson), each with one recap `tell` that maps the grammar back to units 7–10. The crossword (40.2) was rebuilt without pictures: two `mc` questions by letter count (television = 10, telephone = 9) and three `letters` questions (bulb, flute, piano). The personal hobbies page (40.3) became four `me:` frames (like / prefer / good at / interested in) with alternatives all valid. **The song page (41, "Let's Sing") is excluded whole:** it is song lyrics with no exercise, and the project does not copy lyrics into questions. Book word-box mismatch: 39.1.b.2 box gives *ticket* but the sentence needs *tickets*, so the option is written *tickets*.
- **2.5** (7 Oct 2026): from u15 Houses (pp. 48–50, confirmed): comparative/superlative trap (er/est vs more/most, y→i, `the` before the superlative). Excluded: the two audio exercises (48.1, 48.2; the five house words are taught on one card and a five-pair `match`), the personal before-reading question (49.5) and the free description of the student's house (50.8). **Engine/lint notes:** in an `err:` sentence the wrongly-marked word must not be the last token of the line (`*word*.` with a trailing full stop is not recognised), so add a word after it; a bridge, hint or `note:` line about grammar must not end with an English word such as `than`, `the`, `er`, `est`, `more` — phrase the rule with Arabic nouns ("الْمُقَارَنَةِ", "نِهَايَةِ التَّفْضِيلِ") or end after a `←` arrow. Every reading sentence still needs one covering question or `present:`, so a long sentence that cannot be a `wbank` (over 10 words) gets an `mc`.
- **2.6** (8 Oct 2026): from u16 At the Sports Centre (pp. 51–53, confirmed): past-continuous trap (was/were + ing, interrupting action in the past simple). Excluded: the two audio exercises 51.1 and 51.2 (the six sport words are taught on a card and two `match` questions), the oral pair talk 51.3, the personal before-reading questions 52.5 and the picture-based free writing 53.8. The reading's "order the events" exercise has a trap: *It started to rain* is **not in the text**, so it became an `mc` ("Which event is NOT in the text?") plus a three-line `seq` with the fixed speaker label `Event:`. The definitions-to-words exercise (52.6b) is a `match` with English definitions on the left and an own Arabic `ins:` line instead of `$MATCH_MEANING`. The sound sort uses the English endings `tion` / `sion` as bin names.
- **2.7** (8 Oct 2026): from u17 Sports Equipment (pp. 54–56, confirmed): possessive-pronoun-vs-adjective trap and adverb formation; five lessons because the unit holds four concepts (words and sounds, whose-is-it dialogue, possessive rule, reading, adverbs). The "listen again and choose" exercise 54.1b prints its full dialogue with the choices, so the answers come from the page text and it is kept as five `fill` questions (the audio-only numbering 54.1a is excluded). **Book error:** 55.5a.4 says "The green team … slowly" but the text has only a red and a blue team, so it is written "The blue team" and reported. A `sort` can have three bins (iz / s / z). Gap-fill dialogue lines go into the `fill` stem as `Omar: … Yazan: … ___ .`. A `match` can pair English adjectives with English adverbs when it has its own Arabic `ins:` line.
- **2.8** (11 Oct 2026): from u19 Food and Drinks (pp. 60–62, confirmed; Revision 3 is presumably pp. 57–59 and was not sent, so u18 stays free and this unit took u19 / order 190 by book position): how much/how many and some/any trap. Excluded: the audio numbering of the five cooking pictures (60.1), the personal before-reading questions (61.5) and the free favourite-sandwich writing (62.9). **Book error:** the pizza dialogue line "Sure. We usually use them for pasta.They usually use tomato sauce for pasta." repeats itself, so only the first sentence is used; the exercise-6b item "are makeing pasta" is written "making". The "order the four steps" exercise became a three-line `seq` with the fixed speaker label `Step:` (a four-line `seq` of long sentences does not fit 390x844; the fourth step is a `wbank`). A `sort` accepts bins of different sizes (six silent-l words against four sounded-l words). A lint-safe lesson title cannot end with an English word, so the rule card is titled in Arabic.
- **2.9** (11 Oct 2026): from u20 Farming (pp. 63–65, confirmed): in order to / to + base verb and capital-letter traps. Excluded: audio T/F and choices (63.1.1–3, 63.1.5, 63.2.1–3, 63.2.5), oral picture description (63.3.0), personal question (64.4.2), free sentences (65.9.4–5); items 63.1.4 and 63.2.4 kept because p65 gives their answers. **Book error:** 64.6.b.3 "in order use" is written "in order to use". A three-pair English-definition `match` is too tall for 390x844, so definitions are short (*land for crops*). An Arabic table row must not end with an English word.
- **2.10** (11 Oct 2026): from u21 At the Airport (pp. 66–68, confirmed; id u21 because u18 is kept for Revision 3): indefinite-pronoun trap. Excluded: audio picture numbering (66.1), oral picture description (67.4), personal questions (67.5), and four reading items that do not match the text: 67.6.a.3, 67.6.a.4 (the text says airport hall, not electronic belt), 67.6.b.1, 67.6.b.3 (no scale in the text). **Ambiguous book items fixed:** 68.7.2 and 68.7.3 accept two answers in the book (*someone/anyone*, *everybody/anybody*), so the distractors were changed to clearly wrong words. Exercise 9 gives no order: the logical order was used (tickets, luggage, gate, seat belt) and the four short lines fit a `seq`. Source pictures: pilot, luggage, seat, airport only as words; no picture template.
- **2.11** (11 Oct 2026): from u22 Festivals (pp. 69–71, confirmed). Excluded: audio T/F (69.1), oral picture description (70.4), personal questions (70.5), free sentences (71.9). **Book errors:** *sew* in the text (70.6.s10) and in the rule box (71.L.3) is written *sewed*; 70.6.b.1 accepts both *interesting* and *different*, so the distractor became *easy*; 70.6.b.3 *quick food* is possible, so it is kept only as a wrong word in a bank. The Festival of Lights exercise (70.6.b) has no source text, so its answers rest on meaning. The six ed-words are not all classified by the book, so the `sort` uses only its six pronunciation words. A `sort` with bins named *d / id / t* fits the screen.
- **2.12** (11 Oct 2026): from Revision 3 (pp. 57–59, confirmed; built as u18 / order 180 after u19–u22, ids stay by book position): one lesson with one recap `tell` mapping four rules to units 11–14, 14 questions (13 independent, 43% production). The Project page (59, a recycled-materials house model) is excluded whole as a manual activity. The three picture-completion items (57.2, e.g. *She was cooking when …*) are excluded: free answers from small pictures with no template, and the past-continuous rule is practised in 58.4.4 and 58.5.1. The match of long question/answer lines (57.1) and the match of four sentence stems to box words (57.3) both fit 390x844. Odd-one-out items (58.6) became four `mc` with four options each.
- **2.13** (11 Oct 2026): from u23 Places Around the World (pp. 72–74, confirmed): will/won't trap and the ch sound pair. Excluded: audio picture-tick (72.1.a), three audio-only choices (72.1.b.1, .2, .4), free future sentences (74.7). Kept 72.1.b.3 (*The Opera House is in Australia*) because p73 states it. **Book errors:** *Sidney* is written *Sydney*. The `sort` bins for ch are named in Arabic letters (تش / ك) since the phonetic symbols cannot end an Arabic line. The free holiday writing (74.8) became four `me:` frames, one per bullet, with alternatives all taken from the unit. The last book unit (20) is complete; only Revision 4 remains for the Grade 5 course.
- **2.14** (11 Oct 2026): from Revision 4 (pp. 75–77, confirmed; u24 / order 240): two lessons, 27 questions (26 independent), 54–71% production, one recap `tell` mapping five rules to units 16–20. All 30 exercise items (75.1–76.7) are practised; every box-word fill became a `wbank` with the box word's wrong form as the extra tile, or an `mc` with options from the box. The four-line purpose match (76.5) fits 390x844 as long question stems against short answers. **The song page (77, "Let's Sing", *Food food food*) is excluded whole:** lyrics with no exercise, as on Revision 2. This completes the Grade 5 course: u1–u24, pp. 6–77.
- **3.0** (11 Oct 2026): Phase A on the whole course, at the user's request (content of published questions changed, every id kept, 0 removed): full reading texts inside the game (`tx` cards), real rule and words cards in the revision units, at least 3 options and 2–3 error-form extras everywhere, no extra that builds a second valid sentence, hints and bridges that point to the rule, «الشَّكْلُ الْأَصْلِيُّ» defined in the guides, a unit test in every book unit and a cumulative review in every revision unit (24 new lessons, 261 new questions). Bugs fixed: u18 odd-one-out keys, u17 q45 explanation, 44 merged card examples, u5 items with two answers. Reason: the student should never need the book for the game's exercises.
- **3.1** (12 Oct 2026): the support layer (support mode per child, engine 3.3) added to the published course, the user's choice; no question changed.
- **3.2** (13 Oct 2026): page text moved to `texts/english-g5/english-g5-pages.txt`; the course file kept in the project at `courses/english-g5.hudhud.json` (`08` 2.0).
- **3.3** (13 Oct 2026): the subject is finished: the course file was deleted from the project after the user saved the archive in Google Drive (`08` 2.1); page text and this file stay.
- **3.4** (13 Oct 2026): course files are no longer kept in the project at all (`08` 3.0); new page batches get their own files.
- **3.5** (13 Oct 2026): a unit changed later is saved in `courses/english-g5/` as its own unit and contents files (`08` 3.1).
