# Subject style: English, grade 2 (`english-g2`)

> أسلوب مادة الإنكليزية للصف الثاني وحدها: رأس المادة، وخريطة الدروس، والجرد، والفخاخ المتوقَّعة من صفحة المحتويات.
> ثُبِّتت بنية الوحدة وعلامات الصفحات على الوحدات ١–٥ (لم تُنشر، فتُبنى من جديد بالطريقة الحالية). طفل في السابعة: صور أكثر، وصوت أكثر، وجمل أقصر.

**Version 1.9** · updated 18 Oct 2026 (after u1–u27: the subject is complete)

This file is for this subject only. General rules: `01`, `03`, `04`. A separate subject from `english-g4` and `english-g5`: nothing is shared except the general rules and the picture templates. The detailed build notes of every unit (notes 1–224) are at the end of this file.

## Course header (copied as is after `@course` in every unit)

```json
{"id": "english-g2", "subject": "english", "grade": 2, "title": "الإنكليزية", "source": "كتاب الطالب، اللغة الإنكليزية، الصف الثاني: الوحدات ١–٢٥ وأركان الأصوات ١–٥ وقصتا Story time (ص ٩–٩٨)."}
```

Lesson source `english-g2-<unit>.hud`; the check writes `deliver/english-g2-<unit>.hudhud.json`, e.g. `english-g2-u1.hudhud.json`.

## Lesson map (approved 5 Oct 2026)

The book numbers its revisions as units (Unit 5 = Revision 1), so **unit ids equal book unit numbers** (`u5` = Unit 5), unlike `english-g4`. Pages after each unit's start page are inferred (three pages a unit).

| Unit id | order | In the book | Pages | Language target (from the contents) | Phonics |
|---|---|---|---|---|---|
| u1 | 10 | Unit 1 Welcome Back | 9–11 | Hello, I'm…; How old are you? Where do you live? | a |
| u2 | 20 | Unit 2 Our New Classroom | 12–14 | There are books; What are these? These are…; Where are…? They're on… | b |
| u3 | 30 | Unit 3 New Friends | 15–17 | This/That is…; These/Those are…; She is clever | e |
| u4 | 40 | Unit 4 Follow the Rules | 18–20 | imperatives: Listen…; Don't shout! | l |
| u5 | 50 | Phonics corner 1 + Unit 5 Revision 1 | 21–24 | short and long a, rhyme; revision | a (short / long) |
| u6 | 60 | Unit 6 In the Park | 25–27 | What can you see? I can see…; Where's Sally? She's on the swing | o |
| u7 | 70 | Unit 7 At the Toy Shop | 28–30 | numbers 11–20; How many…? There is one… / There are two… | c |
| u8 | 80 | Unit 8 I Like Food | 31–33 | Can we have some…, please? Here you are; Would you like an apple? | u |
| u9 | 90 | Unit 9 Computer Games | 34–36 | Whose…is this? It's my…; It's Zeina's CD; her/his | d |
| u10 | 100 | Phonics corner 2 + Unit 10 Revision 2 | 37–40 | short and long e; revision | e (short / long) |
| u11 | 110 | Unit 11 Baby Animals | 41–43 | What can a monkey do? It can jump; Yes, it can / No, it can't | i, h |
| u12 | 120 | Unit 12 Helping at Home | 44–46 | What are you doing? I'm/We're making…; He's/She's cleaning | g, j |
| u13 | 130 | Unit 13 On Holiday | 47–49 | What's your sister doing? Is she swimming? Yes, she is / No, she isn't | m, n |
| u14 | 140 | Unit 14 Happy New Year | 50–52 | Here is some juice…; Here are some cakes…; Where are the glasses? | s, p |
| u15 | 150 | Phonics corner 3 + Unit 15 Revision 3 | 53–56 | short and long i, final sound; revision | i (short / long) |
| u16 | 160 | Unit 16 Daily Routines | 57–59 | days of the week; What do you do on Monday? I visit… | k, q |
| u17 | 170 | Unit 17 Telling the Time | 60–62 | What time is it? It's three o'clock; I get up at six o'clock | r, f |
| u18 | 180 | Unit 18 Meet My Family | 63–65 | Where does your father work? In a bank; He goes to… | x, y |
| u19 | 190 | Unit 19 At the Weekend | 66–68 | What does Salma do at the weekend? She visits… | t, z |
| u20 | 200 | Phonics corner 4 + Unit 20 Revision 4 | 69–72 | short and long o (p. 69: pot, socks / boat, rope; rhyme); revision | o (short / long) |
| u21 | 210 | Unit 21 Fun Time | 73–75 | He's got a green dress…; Who's got black hair? Moni has (the book spells the clown Moni) | v, w |
| u22 | 220 | Unit 22 Get Well Soon | 76–78 | What's the matter? I've got a toothache; Has he/she got…? Yes, he has / No, he hasn't; Have you got a cough? Yes, I have (the unit pages never print «No, I haven't.») | p + e + n = pen (blend, joined to the song lesson) |
| u23 | 230 | Unit 23 What's the Weather Like? | 79–81 | What's the weather like? It's rainy | revision |
| u24 | 240 | Unit 24 Hobbies | 82–84 | What's your hobby? I like swimming; Do you like…? Yes, I do / No, I don't | revision |
| u25 | 250 | Phonics corner 5 + Unit 25 Revision 5 | 85–88 | revision: There is / There are, I can see; has got (aches); It's windy / rainy / snowy / sunny; I like / I don't like | u: duck, mug (short) vs cube, cute (long) |
| u26 | 260 | Story time: The farmer and the well | 89–94 (p. 89 cover, p. 90 contents, story pp. 91–94) | story: Andrew is a farmer; I want to buy your well; I will buy it; What are you doing?; I'm sorry | — |
| u27 | 270 | Story time: The tortoise and the rabbit (the title as printed on p. 90) | 95–98 | story: Look at me! I can run very fast; Who wants to race me?; You are too scared to even try; I want to race you; I'll speed up; The rabbit fell asleep; I'm the winner; It's not fair | — |

- **Built so far** (18 Oct 2026): u1–u27, **the whole subject** (u23 from pp. 79–81, u24 from pp. 82–85, u25 from pp. 85–88, u26 from pp. 89–94, u27 from pp. 95–98). The stories u26–u27 have no test. Each book unit has 4–5 lessons of 14 items (a guided `g1` + 13 questions) and a unit test of 12; each revision unit has the corner, 3–4 revision lessons and a cumulative review of 12.
- **Phonics corner = the first lesson of the revision unit that follows it** (user's decision): `u5` covers pp. 21–24, its first lesson the phonics corner, then the revision lessons. Corner 4 (p. 69) was built with u20; its text is in `texts/english-g2/p66-69.txt`.
- **A phonics corner is not a review of the four letters before it** (confirmed on p. 21, 6 Oct 2026). It takes **one letter and its two vowel sounds** — short (cat, mat) against long (cake, lake) — and adds **rhyme**, or (corner 3) **the same final sound**. Pattern **P18** in `03`. Confirmed: corner 1 a, corner 2 e, corner 3 i, corner 4 o.
- **Each story is its own unit** (user's decision): `u26`, `u27`. Story 1 «The farmer and the well» fills pp. 91–94 (pp. 89–90 are the cover and the contents of the stories); one lesson per story page. Story 2 «The tortoise and the rabbit» fills pp. 95–98 (confirmed), one lesson per page. The story's lines are printed inside the pictures' speech bubbles (the PDF has no text layer), so they are read from the page images and the speaker is added in the Arabic meaning of each reading line.
- **Lesson size:** 9–13 independent questions, as in every subject (user's decision, 5 Oct 2026); the shorter attention span is met by short items, not fewer questions.
- `label` follows the book's numbering: «الْوَحْدَةُ الْأُولَى» … «الْوَحْدَةُ الْخَامِسَةُ وَالْعِشْرُونَ» (revisions too: `u5` label «الْوَحْدَةُ الْخَامِسَةُ», title «Revision 1»); the phonics lesson title «Phonics corner 1»; stories label «وَقْتُ الْقِصَّةِ», title the story's name.
- Picture dictionary (pp. 99–105, 84 words, 12 per page; text saved in `texts/english-g2/p99-105.txt`): excluded (below).
- **Where the built units are** (17 Oct 2026): u1–u19 were gathered into one course file `english-g2.hudhud.json`, which **the user keeps** (with the gathered page text and contents); the single files of u1–u14, u16, u17 were then removed from the project. The project keeps what was saved after that: `courses/english-g2/` u15, u18, u19, u20, u21, u22 and `texts/english-g2/` p54-56, p63-65, p66-69, p70-72, p73-75, p76-78. The gathered file does **not** contain u20–u22, so for these there are no `old` lines in the `--prev` check; for a later change to a unit not in the project, ask the user for the gathered course file.
- **Saving rule** (the user, 17 Oct 2026): the project gets each batch's page text and each unit file only. The contents file is sent to the user but **not saved in the project**: it is rebuilt from the unit file with `hud_contents.py`. The working directory can be wiped without warning, so nothing is kept only there.
- **Closing lessons** (`01` 10-7, `03` P19–P20): every book unit ends with a unit test `<uid>lt`; every revision unit (u5, u10, u15, u20, u25) ends with a cumulative review `<uid>lr` instead. The stories (u26, u27) have **no** test (the user, 12 Oct 2026). For this grade the test's sentences are the unit's own short ones (2–6 words), and its «listen and choose the meaning» items use the unit's pictured words.

## Source and inventory

- The book comes as PDF pages, one page a file (`e2k_<printed page>.pdf`). **The printed page number** is the page id, and it matches the file name.
- On receipt the pages' text is saved as a new batch file `texts/english-g2/p<first>-<last>.txt` before the inventory (`08` §1). Pages 4–69 are all transcribed (the user holds the gathered file).
- Item id `<page>.<exercise>.<item>` (the converter adds `p`), as in `english-g4`:
  - `s1…` story or text sentences; `a.1`, `b.2` sub-tasks; `L.1…` language-target box lines; `P.1…` phonics words; `0` the answered example; `.0` / `.00` the phonics letters.
- At this grade most items are **a word with its picture** or **a short dialogue line**: each is its own item. A picture in an exercise is an item too, even when no word is printed under it.
- Question reference: `@src ص 21، تمرين 1` (the exercises are numbered in the book, so the number is enough; «Phonics Corner» pages number their exercises the same way).

## Usual unit structure (confirmed on u1–u22)

Three pages around one topic and one language target, ending with a phonics page.
1. Topic vocabulary with pictures (P01): mostly concrete nouns, so mostly picture questions.
2. The language target in four stages (P02); some units have **two concepts** (statement, then question and short answer), each with its own four stages.
3. Dialogue (P06) or song/chant (P10).
4. A picture to describe (P04) where the book has one.
5. Phonics: the unit's letter sound (P17); on a corner page, the letter's two sounds and rhyme (P18).
6. Personal sentences last (P09).

A three-page unit makes four or five lessons plus the test; a four-page revision unit makes the phonics corner, then the revision split by concept, not by page, then the cumulative review.

## Language and display

- Instructions and explanations in Arabic with **full diacritics** (grade 2), addressing the child with `[[masc|fem]]`.
- A seven-year-old reads Arabic slowly: an instruction is at most five or six words; a `tell` text is **one** short sentence, the rest in spoken `eg:` and pictures. Recommend to the parent: turn on **reading aloud** in the child's profile (the engine then reads instructions and questions).
- **Engine 3.2 speaks every English word the child touches** (in the question, the options, the tiles, the cards) and puts a speaker badge on the sentence cards. So **no English pronunciation is written in Arabic letters** anywhere (`01` 10-4, the user's decision 12 Oct 2026); a phonics card names what to listen for in Arabic and lets the words be heard.
- Question content and options in English as in the book; digits Latin automatically. English sentences of 2–6 words; word banks of at most six word tiles plus **two** distractors (the low end of `01` §8), each an error form a seven-year-old makes, with the count in `ins:`. A longer book sentence keeps its leading words with `given: N`.
- **At least three options in every `mc`, `fill` and `listen`** (`01` §8): a yes/no short answer gets a third, plainly wrong form (*Yes, I do.* / *No, I don't.* / *Yes, I am.*, or the wrong pronoun *No, she isn't.* for a boy), never a second valid answer.
- A `tell` card holds at most six `row:` or `eg:` lines on a phone screen; a dialogue card with more belongs in two cards.
- **Every Arabic line ends with an Arabic word** (the lint refuses a line ending in English): add a short tail such as «هُنَا» or «مُبَاشَرَةً» or «فَقَطْ» or «دَائِمًا», or reword.
- Small book errors are written correctly and reported. Seen so far: «Have you got headache?» → Have you got a headache? and «Don`t» → Don't (contents pages); «There are one book and three pencils.» → There is one book… (p. 24, ex. 5); «T.V.» (p. 67) → TV as on p. 68; the repeated item number «3.» (p. 67, ex. 3). Further errors are listed at the end of each page-text file.

## Traps specific to this subject (from the contents; each gets a question when its unit comes)

- **this / that** with one thing, **these / those** with many; *These are books*, not *These is books*.
- **One correct answer:** *These are books.* and *They're books.* are both right answers to *What are these?*; never use one as the other's distractor.
- **There is one** doll / **There are two** toys; a plural **-s** after a number (*two toys*, not *two toy*); *How many toys*.
- **a / an:** *an apple*.
- **is / are:** *Where's the glass?* / *Where are the glasses?*; *Here is some juice* / *Here are some cakes*.
- **he / she** for a boy or a girl; **his / her** likewise (*It's her game* for Zeina); **Zeina's** CD.
- **Imperatives** have no subject: *Listen to the teacher.*; *Don't shout!*
- **can + base:** *It can jump* (not *jumps*); short answer *Yes, it can* (not *Yes, it does*).
- **Present continuous:** am / is / are + -ing (*I'm making*, *She's cleaning*); *Is she swimming? Yes, she is.*; spelling *making*, *swimming*.
- **He's** has two meanings in this book: *He's cleaning* (He is, unit 12) vs *He's got a hat* (He has got, unit 21): a warning card in unit 21.
- **Present simple:** *He goes*, *She visits*, *She watches* (with -s / -es); *Where does your father work?*, *What does your brother do?* (no -s after *does*); *What do you do on Monday?*, *I go…* (no -s with I).
- **on Monday**, **at six o'clock**, **at the weekend**, **in the morning / afternoon / evening**; days with a capital letter.
- **Distractors that make a valid sentence:** never *read* (past), *worked*, *at* or *in* where either fits, *is* in *He ___ in…*, *he's* for *I'm a teacher*; a word bank never holds a pronoun tile that builds a second true sentence (*he* beside *she*).
- **Who's got black hair? Mona has.** (the book prints Moni for the clown in u21) (has, not is or have); *Have you got a headache? Yes, I have.* (not *Yes, I do*).
- **u22:** *a toothache / a sore throat / a cold / a fever / a cough / a headache* but *an earache* (a / an by the first sound); *What's the matter?* is answered with *I've got…* (own illness), *He's got…* / *She's got…* (another person); *Has he got…? Yes, he has. / No, he hasn't.*; *Have you got…? Yes, I have.* only (the pages never print *No, I haven't.*); the third option of a short answer is a wrong pronoun or a wrong form (*Yes, I has.*).
- **Do you like playing tennis? Yes, I do.**; like + -ing.
- **It's rainy** (the adjective), not *It's rain*.
- **Phonics:** positional only (first letter, letter inside, last letter), no sound claim except on the corner pages, where the book itself says short and long; *x* is heard at the end of words (box), not the start; *c* and *k* share a sound (cat, kite): never put them as rival answers to "which sound". One letter may carry **two** vowel sounds (cat / cake), and a third that is neither (car): never force a word into one of the two bins.

## Fixed people and scenes

The `english-g4` registry (Adam's family) is not reused. Registered so far: **Alex** (black short hair, brown eyes, blue shirt; u1 on) and, in u10, **Tom** (blond, glasses, orange shirt): never draw an unnamed blond boy with glasses. Every other person is a plain, **unnamed** figure (the `stand()` and `fig()` kits); the book's names (Judy, Alan, Carla, Fred, Sara, Mark, Suzy…) live only in the sentences and the Arabic instructions. The people of unit 21 (Laura, Mark, Rick the penguin, Rony the clown, the clowns Moni, Koni, Luli and Jack) have fixed features recorded in note 163; never put two people who share a feature (both wear a red mask) in one question picture. Unit 22 draws no named person: its children are the plain busts BOYR, BOYD, GIRLY, GIRLP (note 171).

**Object pictures:** every unit keeps its raw svgs in `u<n>_pics.py` beside the `.hud`, and `build_u<n>.py` fills the `{{name}}` placeholders from it (convention and technical rules in `04-pictures.md`); later units import the drawing functions of earlier ones (`g_*` objects in a 100×80 box, scene bodies in a 200×180 box, boards with words). These files live in the working directory only: if it is wiped, the pictures are drawn again from the published units' svgs or from scratch.

## Excluded, with reasons (the project's allowed categories)

- Colouring, drawing, tracing letters, cutting, projects and other manual tasks: «نَشَاطٌ يَدَوِيٌّ لَا يُنْقَلُ إِلَى اللُّعْبَةِ» (tracing becomes `letters:` where a spelling can be practised); a board game with a die likewise, but its written sentences are kept.
- Predicting before reading, oral activities on missing pictures, anything with two possible answers, inaccurate or contradictory book sentences.
- **A picture whose word the book never writes**, when more than one word fits it (a cap or a hat; a seated girl): «الْكَلِمَةُ غَيْرُ مَكْتُوبَةٍ، وَالصُّورَةُ تَحْتَمِلُ أَكْثَرَ مِنْ كَلِمَةٍ».
- A "Listen and number" or "Listen and tick" whose answer is given nowhere on the page (it is in the recording only); with the first box filled in, it becomes a `seq` (P07) or keeps its answered example, and its printed words or sentences are still practised.
- The picture dictionary (p. 99 on): «تُكَرِّرُ كَلِمَاتِ الْوَحَدَاتِ، وَقَدْ تَدَرَّبَ عَلَيْهَا الطِّفْلُ فِي وَحَدَاتِهَا».

## Engine features needed

Told to the user on 5 Oct 2026; changes happen outside this project. The substitute in brackets.

1. **A picture for almost every word.** Grade 2 vocabulary is concrete (classroom objects, park, toys, food, baby animals, rooms, clothes, illnesses, hobbies) and the child cannot rely on reading; the `pic:` library has only 20 pictures. Needed: a larger object library or an `object` template in `pics.py`. (Substitute: raw `img:` svgs kept per unit in `u<n>_pics.py`, always shown for review; library pictures where they exist: apple, cat, bird, fish, book, clock, house, weather.)
2. **No isolated sounds.** Speech synthesis says letter names or whole words, not /b/. (Substitute: whole words only, P17 and P18; since engine 3.2 the child can touch any word to hear it.)
3. **Counting 11–20** (u7): `num:` with `count:` checked on that lesson.
4. Existing features that cover needs: `clock:` (used in u17), weather library pictures (u23), reading aloud in the child's profile (instructions for a beginner reader), tap to hear every English word (engine 3.2).
5. **Engine limits met:** `letters:` takes 2–8 tiles; a word bank 6 answer tiles + 2 distractors (`given:` for longer sentences); `err:` needs a space after the marked word; `tf:` needs `ex:`; a question must fit a 390×844 screen (a smaller picture copy and a shorter prompt when it does not).

## Change log

- **1.0** (5 Oct 2026): first version, from the book's contents pages (pp. 4–7); unit ids follow book numbers; phonics corner = first lesson of the next revision unit; one unit per story; 9–13 independent questions per lesson (user's decisions); structure and page marks to confirm on u1.
- **1.1** (6 Oct 2026): after u1–u5. Page files are named by the printed page; the unit structure and `@src` form confirmed; a phonics corner teaches one letter's **two** sounds and rhyme (P18), not the four letters before it, and u5 split into three lessons by concept; a `tell` card holds at most six rows; the book error on p. 24 recorded; two new exclusion categories (an unnamed picture that fits more than one word, a third vowel sound); the object-picture file convention and the list of pictures already drawn.
- **1.2** (12 Oct 2026): brought in line with the guide after `english-g5` (`01` 2.3, `03` 2.5): u1–u5 unpublished, so rebuilt; unit test per book unit, cumulative review per revision unit, none for the stories; page texts saved in `texts/english-g2/`; at least three options everywhere; word banks with two distractors; no Arabic-letter pronunciation (engine 3.2 speaks touched words); the first build's pictures to be redrawn.
- **1.3** (13 Oct 2026): page text in one growing file `texts/english-g2/english-g2-pages.txt`, built units in `courses/english-g2.hudhud.json` (`08` 2.0).
- **1.4** (13 Oct 2026): back to one page-text file per batch; units are not added to a course file in the project, the user keeps them (`08` 3.0).
- **1.5** (13 Oct 2026): each unit file and its contents file saved in `courses/english-g2/`, one file each (`08` 3.1).
- **1.6** (17 Oct 2026): after u1–u19 (u15 built after u19, when its pages came). Corners 2–4 confirmed (e, i, o); lesson size settled at a guided item + 13 questions, 4–5 lessons a book unit; registered people (Alex, Tom) and the unnamed-figure rule; the Arabic-ending lint, the `given:` word bank and the other engine limits; recording-only "listen and tick" exclusion; new book errors (p. 67); the valid-sentence distractor traps; where the built units are (gathered course file kept by the user) and the new saving rule (page text and unit file only; no contents file in the project; nothing kept only in the working directory). The detailed notes 1–152 appended below.
- **1.7** (17 Oct 2026): after u1–u22. Corner 4 and the revision u20 built; u21 (Fun Time, v and w) and u22 (Get Well Soon, p + e + n = pen) built; units u20–u22 saved in `courses/english-g2/` with their page texts; new traps (he/she by the picture, valid-sentence distractors in the song, a / an, the missing «No, I haven't.»); registered people of unit 21; the lint rule for Arabic-plus-English titles and sort bins; notes 153–176 appended below.
- **1.8** (18 Oct 2026): after u1–u26. u23 (weather), u24 (hobbies), u25 (corner 5 + Revision 5) and u26 (story 1, four lessons, no test) built and saved in `courses/english-g2/` with their page texts; new notes 177–213: weather and hobby picture kits, the `bubble`/`badge` yes-no system, true/false on a picture, `seq` for story bubbles with speaker tags, the story cast (Andrew, Mike, emperor), page ids `91.0.s1`, 5 long `match` pairs overflow the screen, and the correction of note 196 (p. 85 ex. 3's intruders are the exercise, not a book mix-up).
- **1.9** (18 Oct 2026): after u1–u27, the subject is complete. u27 (story 2, pp. 95–98, four lessons, no test) built and saved in `courses/english-g2/` with its page text; the story's title corrected to «The tortoise and the rabbit» as printed on p. 90; new notes 214–224: animal cast and speakers from the bubble tails, feminine tortoise in the Arabic glosses, `Story:` tag for narration in `seq`, normalised book quirks, distractors avoided, 140 px pictures and 3-pair `match` for screen fit.

---

## Build notes by unit (notes 1–224, as written during the builds)

These notes are the working record of each build: lesson maps, picture helpers, exclusions, traps and decisions. Where a note contradicts the sections above, the sections above win (they are later). Notes 1–7 were written for v1.4 and are already folded into the sections above.


**Next version: 1.4** (from u1 and u2, 13 Oct 2026). Change-log line to add:
- **1.4** (13 Oct 2026): rebuilt u1 and u2 (pp. 9–14): phonics lesson framing, personal slots as raw lines, picture file convention and size budget, spatial lessons tied to pictures, tile limits, unnamed-speaker dialogues.

New sections / lines to merge into the file:
1. *Lesson map*: u1 = 3 lessons (dialogue; pictures + letter a; test), u2 = 4 lessons (what are these; where are they; missing things + letter b; test). A phonics page that is only a few words joins the lesson of the page's picture exercise (u1l2, u2l3) and is framed «الْحَرْفُ x فِي الْكَلِمَاتِ» (never «…x» at the end of an Arabic line); unit words that start with the letter (bag, bed) may join as `letters:` questions to reach the production share.
2. *Traps*: between needs two things (`sort` on the card's own wording); never offer *between* and *next to* together when one picture could fit both (Sara in the middle is also «next to» both boys: options between / behind / in); with a cat hidden behind a trunk avoid *next to* and *under* as distractors; prepositions as `x:` distractors only on a question whose picture settles the answer; `Look!` is left out of a word bank (the order could be swapped: «There are posters. Look!»).
3. *Engine limits met*: `letters:` takes 2–8 tiles (butterfly has 9, so it is answered with `mc`); a word bank of a 7-word sentence (The teacher is next to the desk.) is built as `fill` instead; a `me:` slot that ends with a full stop must be a `raw` line (`["classroom.", "school."]`); the contents script printed `[[a|b]]` raw in `listen` questions: fixed in the working copy (`c(e['question'])`), to propose to guide 08.
4. *Pictures*: `u<n>_pics.py` helpers: `tg()` translate-scale groups, `label()`, object groups drawn in a 100×80 box (`g_*` full, `m_*` mini for small scales). **Size budget:** every use of a picture is embedded again in the course file, so keep pictures slim (single path for rulers' ticks, dotted path for rings, mini versions for tiny scales): u2 went from 150 KB to 100 KB source. Labels inside a picture only on rule boards and word cards (`words4`), never on question pictures. A picture of a pair (before / after) is two panels numbered 1 and 2.
5. *Dialogue without speaker names* (u2 p. 12: the bubbles carry no names): no `seq`; the lines become a reading card pair (`tx`, `tx2`) and reply-choice, word-bank, fill and listen questions on the pictures.
6. *Exclusions used in u2*: «Listen and number» whose order is in the recording only (ex. 2, p. 13); a house picture whose word is not written (ex. 4).
7. *People*: u1 children (registry lines for `04`, fingerprints from `check.py`): alex 7be7bf, max 43ad2c, emma b14119, julia c0cad3. u2 draws no people except an unnamed teacher and Sam / Sara / Adam as simple figures in `kids3` (not registry people).

---
### Added after u3 (New Friends, pp. 15-17), 13 Oct 2026
Change-log line to extend (v1.4): u3 added: demonstratives, he/she/it/they, song, letter e.
8. *Lesson map*: u3 = 3 lessons + test (l1 this/that and these/those with dialogue half 1; l2 describing friends with dialogue half 2 and the adjective words; l3 song + phonics e).
9. *Dialogue without speaker names again* (p. 15: the boy has no name, Dad speaks once): two `tx` cards of six lines (the first half in l1, the second in l2); recall and reply-choice questions (`mc: Who's this?` with a reply that names a person).
10. *Pictures*: `u3_pics.py` helpers `room(near, obj)` (a near object big on a near table; a far object small on a far table with a pointing hand) and `board()` rule boards; `child(cx, base, girl)` plain children (no registry person; Emma of p. 15 is orange-haired, the registered u1 Emma is blond, so no named person is drawn, genders come from the picture and the card says Mary is a girl). Words not written in the book (bus, house, birds on the p. 16 window) are not drawn or asked; a red dashed ring on the window marks which object «that» or «those» points to.
11. *Traps*: this/that and these/those are told by near/far from a picture; `is` as the distractor with plural (`x: is / ruler.`); he/she settled by a child's picture, never by a name; one-thing sentences with `cat` are built from the lesson noun (`This is a cat.`) as transformations; 'kind' = طَيِّبٌ and 'cute' = لَطِيفٌ (both are «لطيف» in everyday Arabic: never ask them as rival meanings in one `listen`).
12. *Song* (P10): a `tx`-style reading card with four lines, a guided `fill` whose distractors (to / on) cannot complete the sentence, an `order` of one / two / three with `joiner: ", "`, a `wbank` (`x: is / am`, never *friend.*), a `listen` and a next-line `mc`.
13. *Engine limits met*: `letters:` of 8 tiles (elephant) is accepted; a note ending in an English word is refused by the lint (rewrite: «كَلِمَةُ is لَا تَأْتِي مَعَ these وَ those أَبَدًا»).
14. *Exclusions*: none in u3 (28 items: 27 practised, 1 example).
15. *Saving (guide 08 v3.1, 13 Oct 2026)*: page text per batch (`texts/english-g2/p15-17.txt`), one unit file and one contents file per unit in `courses/english-g2/`; the earlier whole-subject files (`english-g2-pages.txt` pp. 4-17, `courses/english-g2.hudhud.json` u1-u3) were extended earlier today under the previous rule and are left as they are; the next batch is `p18-20.txt`, never merged.

---
### Added after u4 (Follow the Rules, pp. 18-20), 13 Oct 2026
Change-log line to extend (v1.4): u4 added: instructions (imperatives), Don't + verb, rules song, letter l.
16. *Lesson map*: u4 = 3 lessons + test (l1 do-instructions + words card; l2 Don't; l3 song + phonics l). p. 21 (Phonics Corner 1) belongs to u5.
17. *Imperatives*: the verb comes first with no subject and no s (`Put`, not `Puts`; `x: Puts / to`); the warning is `ok: Put the rubbish in the bin.` / `no: Puts the rubbish in the bin.`; `Don't` + base verb (`no: Don't runs...`); distractors `Doesn't` / `Not` in the guided fill; word-bank distractors copy capitals and end punctuation (`Puts`, `cleans.`).
18. *Pictures*: `u4_pics.py`: prohibition ring (`nosign`) over a shouting or running child as evidence of a ban; `do_board` / `dont_board` rule boards with the instruction words as text; `words_l4` (rubbish, bin, corridor, classroom); object pictures `rubbish1`, `bin1`, `lamp`, `ball`, `black`. Plain children and an unnamed teacher; no registry people.
19. *Worked-example leak*: the only p. 4 sentences are `Listen to the teacher.` and `Don't shout!`, which are also the book's own instructions. So the shows use them (`@src ص 4`), and the lesson's questions avoid them as production or as fill: the Listen sentence is never built in l1 (it is covered by the shown example and the unit test) and the shout sentence is only recognised (mc, listen, sort) in l2; production in l2 is on the run sentence.
20. *Engine limits met*: `err` needs the marked word with no punctuation (`*Doesn't* shout, please.`; `*shouts*,` is refused); several notes and bridges that ended with `s` or `Don't` were reworded to end with an Arabic word.
21. *Exclusions*: p. 19 ex. 2 (listen and number: order only in the recording) and ex. 3 (guess the suitable instructions: oral, no single answer); 18 items: 15 practised, 1 example, 2 excluded.
22. *Song*: six lines as six inventory items; `wbank` uses `I listen to my teacher.` (full stop in place of the line's comma, as in u3).

---
### Added after u5 (Revision 1 = Phonics Corner 1 p. 21 + pp. 22-24), 13 Oct 2026
Change-log line to extend (v1.4): u5 added: phonics corner (a: short/long, rhyme), revision of u1-u4 by concept, cumulative review.
23. *Lesson map*: u5 = 4 lessons + review (l1 phonics corner a and rhyme; l2 greetings/ask-answer and How many / Where; l3 counting things There is / There are; l4 rules and My Card). Unit id 5 = Revision 1 (no unit test; ends with the cumulative review `u5lr`).
24. *Dialogue (p. 22 ex. 1)*: question-answer pairs on two cards in pair order, then reply `mc` and two four-line `seq` (`given: 1`), so the printed order of the eight lines is never asked as one eight-step sequence.
25. *Ex. 3 and ex. 5 pictures*: the book's pictures are ambiguous to count, so scenes were redrawn with clear counts (`u5_pics.py`); ex. 3 became `mc` / `wbank` on the drawn pictures. Ex. 4 (the wheel game) is excluded and its six sentences are kept on a reading card and a rule card.
26. *Book error*: p. 24 ex. 5 sentence 2 prints «There are one book and three pencils.»; shown corrected («There is one book and three pencils.») with a one-book-two-pencils scene (false).
27. *Screen fit*: a picture over ~230 wide with a 3-option `mc` or a word bank with extras does not fit 390x844; use `disp` ≤ 180 for rubbers/balloons scenes; a `sort` with 5 items in one bin and no picture does not fit either (4 + 1).
28. *Lint*: titles and `h:` lines with English at the end are refused too («There is وَ There are» became «الْوَاحِدُ وَالْكَثِيرُ»).
29. *Exclusions*: 7 of 47 items (the wheel game; ex. 1 order of eight lines as a single sequence; items covered only as examples: 3).

---
### Added after u6 (In the Park, pp. 25-27), 13 Oct 2026
Change-log line to extend (v1.4): u6 added: What can you see? / Can you see…? / Is there…?, Where's…? with on/up, comes down / goes up, park song, letter o.
30. *Lesson map*: u6 = 4 lessons + test (l1 park words + I can see; l2 Can you see…? and Is there…? (two concepts, answer with the question's own verb); l3 Where's…? and up/down (comes/goes); l4 song + phonics o).
31. *Names without pictures*: the book's p. 25 scenes bind Alex and Mike to children, but the drawn scenes are unnamed (`u6_pics.py`: `boy_seesaw`, `boy_climb`, `boy_slide`, plain children, no registry person); the name-to-place link lives on the dialogue card (`r2`) and on the `where_board`, and picture questions use «Which sentence matches the picture?» with He's… sentences whose options differ by place.
32. *Shows from p. 4 and earlier pages*: `Can you see a duck? Yes. It's in the river.` (p. 4) is near-identical to the p. 25 sentence, so the duck question is recognition only (mc / letters), and production uses the swing sentences; `Where's Sally? She's on the swing.` (p. 4) is only a distractor in recognition (never a key); `There is one green car.` (p. 23) shows how a question is formed; `He goes to the bank.` (p. 4) shows the verb with -s; `I can see three red cars.` (p. 9) shows I can see.
33. *Answer matches the question's verb*: Can you…? → Yes, I can.; Is there…? → Yes, there is.; distractors are the other form and an unrelated reply, never a second valid answer (the duck question has no `Yes, I can.` among its options since it would also be right).
34. *Word-bank distractors*: swapping `comes` for `is` gives a valid sentence (*Mike is down the slide.*): use `come / going`; swapping `can` for `am`/`do` in a short answer is avoided (`cans / a`).
35. *Screen fit*: `park_all` shown at width 200 (not 290) and one-line hints under the picture on `mc`/`wbank` questions; a seven-tile bank (`He's up the climbing frame.` + two) fits only with a picture ≤150 wide.
36. *Phonics o*: the page gives only the letter and doll / okra / crayon (no sound contrast, no rhyme): P17 on the letter's place in the word (start / not at the start), no sound claim; the three pictures are drawn again (`okra1`, `crayon1`, `doll1`).
37. *Exclusions*: none in u6 (31 items: 30 practised, 1 example). The book prints the park song with two repeated lines (`park, park, park.` and `We enjoy a lot,` twice): kept as separate inventory items, one question covers both.
38. *Lint*: bridges and steps that ended with the letter `s` or with `Is` were reworded to end with an Arabic word («حَرْفًا زَائِدًا فِي آخِرِهِ»).
39. *u7 lesson map*: u7 = At the Toy Shop (pp. 28–30): l1 toys + How many…? (There are two scooters.), l2 numbers 11–15, l3 numbers 16–20, l4 counting song + phonics c, lt unit test (12 q, production 42%).
40. *Counting to 20*: the library `count:` is limited to library pictures, so u7 draws its own ball rows (`balls11`…`balls20`: 10 per row, row 1 blue, row 2 orange, groups of 5) for `num:` questions, and shelf pictures (`dolls11`, `robots12`, `spinners13`, `robots16`, `robots20`, no text) for sentence questions. A 7-tile bank under `spinners13` needs disp ≤ 210.
41. *Long number words*: `seventeen` (9 letters) exceeds the `letters:` limit of 8 tiles, so it is practised by `num:`, `listen:` and `match:`, never by `letters:`; `fourteen` (8) is the longest allowed.
42. *Song cards*: the 8-line counting song is split into two cards (5 + 3 lines); song questions use each line once, with distractors `sixty / seven` and `six / ten`.
43. *Phonics c*: positional only (c at the start / in the middle: car, cup, octopus), no sound claim, as for o in u6.
44. *Shows from earlier pages*: u7 shows come from p. 10 (There are four monkeys.), p. 24 (There are seven balls.) and p. 4 (How many toys are there? There are two toys.), never from a sentence used in a question of the same lesson.
45. *Lint*: steps ending in `There are` were reworded («بَعْدَ There are يَأْتِي الْعَدَدُ.»).

---
### Added after u8 (I Like Food, pp. 31-33), 14 Oct 2026
Change-log line to extend (v1.4): u8 added: Would you like…? / What would you like…?, Can I/we have…, please, Here you are., There is… on / under / next to, Is it…? guessing game, letter u.
46. *u8 lesson map*: u8 = 5 lessons + test (l1 table words from ex. 2; l2 food words + Would you like / What would you like; l3 Can I/we have…, Here is / Here you are / Thank you + a personal request; l4 on / under / next to (ex. 3); l5 Is it…? game + phonics u).
47. *Food words not in a word box*: fish, rice, orange juice, pears, menu come from the dialogue (p. 31) and the menu, so they get a words card of their own (l2) with pictures; apple is only recognised through the game (l5).
48. *Answer-from-the-question traps*: `Here you are.` is also a valid reply to `Can I have a spoon, please?` (both printed in the book), so the request question never offers it; `Here you are.` is asked on its own with a picture of a hand giving a spoon (`hand_spoon`). `Yes, I can.` is never used for Can I have… (it is not a reply to a request). `Is it…?` answers are settled by the picture (apple red / pears not red; juice is a drink / apple is not).
49. *Word-bank distractors*: `likes / are` after `would you like`; `has / are` after `Can I have` (never `we` / `you`, which build a valid question); `off / courses.` for `Yes, of course.`; `aren't. / not.` for `No, it isn't.` (never `is`: `No, it is.` is valid); a 3-tile bank for `Is it red?` uses `are / was` (never another colour).
50. *Long sentences*: `Can we have some fish and rice, please?` has 8 words, so it is an `order` (not a bank); the 7- and 8-word table sentences are `order` too.
51. *Shows from earlier pages*: p. 4 (`Would you like an apple?`, `Can we have some bread, please?`), p. 13 (`They are on the bed.`) and p. 22 (`Is he kind?`), never a sentence used in the lesson's own questions (apple / bread differ from pears / fish and rice).
52. *Screen fit*: single object pictures shown at width 120; the table scenes cropped to the tabletop (300x134, width 150) except the cat scene (130); a `sort` of three long sentences does not fit (use `match` of on / under / next to with the meanings); a bank with `oranges.` as a distractor wraps to three rows (use `a`).
53. *Pictures*: `u8_pics.py`: cutlery (`g_spoon`, `g_fork`, `g_knife`, `g_glass`, `g_plate`), food (`g_fish`, `g_rice`, `g_pears`, `g_apple`, `g_juice`, `g_menu`), u words (`g_umbrella`, `g_bus`, `g_sun`), table scenes with a flat spoon / fork, rule boards `would_board`, `request_board`, `isit_board`, `on_board` (reuses u2 helpers). No text inside question pictures.
54. *Phonics u*: positional only (u at the start of umbrella, in the middle of bus and sun), no sound claim, as for o and c.
55. *Personal sentence*: `Can I have a {spoon, / fork, / knife, / plate, / glass,} please?` as the last raw question of l3.
56. *Exclusions*: none in u8 (32 items: 31 practised, 1 example). The book prints `Yes, it is.` twice on p. 33 (after Is it fruit? and Is it red?): kept as one inventory item (33.5.4).
57. *Lint*: bridges and steps ending in `the`, `it` or `a` were reworded to end with an Arabic word.
58. *u9 lesson map*: u9 = 4 lessons + test (l1 computer words + Whose…? and 's; l2 his / her; l3 the holiday story: Let's play, Where's my flash memory?, I can't find it; l4 the shadow guessing game (ex. 4) + phonics d). Phonics Corner 2 (p. 37, letter e) is built with u10.
59. *Names in sentences*: drawn children are plain and unnamed; Tom, Peter and Mary live only in the sentences and on the cards. Questions with a name give it in Arabic in `ins` («لِقُرْصِ تُومَ»); the choices test the form (`Peter's` / `Peter` / `Peters`), never other names that could also be right.
60. *his / her*: settled by the child's gender in the picture; banks never hold both `his` and `her` as tiles; distractors are `is / are`; recognition options use `he`, `she`, `hers` (wrong forms), never `Peter's` / `Mary's` for a picture without a name.
61. *Shadow picture (ex. 4)*: `sil_all`, a magnifier with three black shapes numbered 1 (tablet, rectangle), 2 (CD, disc), 3 (flash memory, stick); the numbers are white inside the shapes. The shape-to-word link is stated on the rule card. Only `It's a tablet.` is printed in the book; `It's a CD.` and `It's a flash memory.` are pattern transformations.
62. *Shows*: p. 4 (`It's Zeina's CD.`, `It's her game.`, `It's a game.`) and p. 25 (`Where's Alex?`), none a question sentence of its own lesson. `Oh! It's here. Let's play now.` is never one bank (the two sentences could swap): `Oh! It's here.` is a choice only, `Let's play now.` its own bank.
63. *Lint*: titles and explanations that ended in `her`, `is`, `my`, `d`, `bed` were reworded to end with an Arabic word.
64. *Pictures*: `u9_pics.py`: objects (`g_cd`, `g_tablet`, `g_playstation`, `g_flash`, `g_computer`, `g_dolphin`, `g_duckling`, `g_bed`), children holding things (`boy_tablet`, `boy_cd`, `girl_cd`, `girl_comp`), boards `whose_board`, `hisher_board`, `d_board`, words card `words_comp`. Phonics d is positional only (start of dolphin and duck, end of bed).
65. *Exclusions*: none in u9 (19 items: 18 practised, 1 example).
66. *u10 lesson map*: u10 = 5 lessons + cumulative review (l1 Phonics Corner 2 = two sounds of e + first sound of a word, p. 37; l2 who is where / who has what (p. 38 ex. 1, items 1–3, plus the answered example of p. 39 ex. 2); l3 There is / There are + how many (p. 38 items 4–5, p. 39 ex. 3 item 3); l4 Whose / Where (p. 39 ex. 3 items 1–2) + favourites (p. 40 ex. 5); l5 first letters (p. 40 ex. 4); `u10lr` review with seven cards).
67. *The park scene (p. 38) is split into small pictures*, one per sentence, because the book's scene is crowded and the names are printed inside it. The four people of the unit are fixed in `u10_pics.py` and shown with their names on a words card (`people_card`): Tom = yellow hair, glasses, orange shirt; Sally = long black hair, red shirt; Rose = small, curly red hair, yellow dress; Mary = brown hair with a red bow, pink top. Questions about them point to that card with `rc`.
68. *p. 38 item 2* `Tom is down the climbing frame.` is false on the redrawn picture (Tom sits at the top); the true sentence is built from the pattern of u6: `Tom is up the climbing frame.` The book's Arabic meaning is written «فِي أَسْفَلِ هَيْكَلِ التَّسَلُّقِ».
69. *Counts*: `balloons14` is a bunch of 14 in rows 3-4-4-3, evenly spaced; `glasses10` is two rows of five; both asked as `tf`, `mc`, `wbank`. The wbank with balloons has no `prompt` (three-row tiles do not fit with it).
70. *p. 39 ex. 2 excluded* except the answered example (Alex has 2 sisters.): the other three numbers exist only in the recording. p. 39 ex. 3 item 1 (whose tablet) is redrawn so the owner is clear: Tom holds the tablet, Mary has empty hands; the answer is chosen from the picture and the names card.
71. *p. 40 ex. 4 pictures have no printed words*: cup, umbrella, dolphin and octopus are named on the words card `first_board` (first letters red), words already taught in u7–u9; the triples of letters (o-c-m, u-c-o, b-p-d, u-o-s) are the book's.
72. *p. 40 ex. 5*: the question frame `What's your favourite ___?` with the three headings game in the park / food / toy is built as three questions (a reading card, banks, one order); `My friend ___` (real friends) and the sun project are excluded.
73. *Phonics e*: same pattern as u5 (P18): short e (net, bed) against long e (feet, bee) with a board; ex. 2's four unwritten pictures are excluded; ex. 3 (same first sound) becomes `mc`, `sort`, `letters`, with a board of red first letters. No isolated sound is named, only whole words and positions.
74. *Lint*: lines ending in `down`, `favourite`, `e`, `net`, `bed`, `b` were reworded to end with an Arabic word.

---
### Added after u11 (Baby Animals, pp. 41-43), 15 Oct 2026
Change-log line to extend (v1.6): u11 added: What is this? It's a…; It can + verb; Can it…? Yes, it can / No, it can't; What can you see? I can see…; the baby dog / baby cat song (his / her name); letters h and i.
75. *u11 lesson map*: u11 = 5 lessons + test (l1 baby animal names + What is this? + small; l2 It can run / jump / climb the wall; l3 Can it…? Yes, it can / No, it can't + What can you see? (p. 41 ex. 1 and p. 42 ex. 2–3); l4 the song (his / her name, spelling puppy and kitten); l5 phonics h and i; `u11lt` test of 12).
76. *Verbs card*: `words_can` (run, swim, jump, climb, walk, fly) is drawn as six action pictures with labels; it is repeated as a card in l2 and l3 so that `rc` points inside each lesson. No text in question pictures; the action itself is the evidence (`puppy_run`, `duck_swim`, `bunny_jump`, `kitten_climb`, `chicks3`).
77. *Short answers settled by the picture or the card*: `Yes, it can.` / `No, it can't.` only for pictured actions (duckling swims, puppy runs, chicks walk) or for the book's own pair `Can it fly? No, it can't.` (card r4); the wrong options are the opposite short answer and a plainly wrong form (`Yes, it is.`, `No, they aren't.`, `Yes, it can.` for chicks).
78. *Word-bank distractors*: `do / am` for the short answers (never `does`, which builds `Yes, it does.`; never `is`, which builds `Yes, it is.`; never `can` for `No, it can't.`); `runs / is`, `jumps / am`, `sees / is` after can; `were / am` for the song lines (never `is`, which builds a valid line).
79. *err needs the wrong word inside the sentence*: `*word*` must be followed by a space, never by `.` or `?`; errors written as `It *cans* run.`, `It can *climbs* the wall.`, `Yes, *it* can.` (with three chicks pictured).
80. *Shows from earlier pages*: p. 36 (`It's a tablet.`), p. 25 (`I can see a slide.`), p. 4 (`Can a monkey climb a tree?`), p. 35 (`It's her computer.`), p. 36 (`bed ends with d.`), none a question sentence of its own lesson.
81. *Song (p. 43 ex. 4)*: repeated lines merged into one inventory item each (`and puppy was his name.` once, each spelling line once); two reading cards of three lines, a name board (`name_board`: puppy his name, kitten her name); questions built as fill, mc, tf, banks, order, letters, listen, cls; no `seq` (it needs speaker names).
82. *Phonics h and i (p. 43 ex. 5)*: positional only (h at the start of hen and head; i inside fridge and six), no sound claim; the book has no picture for hen, so it is drawn (its word is printed); six has no question picture (the book shows the numeral): it is asked by `letters`, `listen`, `sort`; his (song word) used for one `letters` item; ids `43.5.0` (h) and `43.5.00` (i).
83. *Exclusion*: 42.3.0 (the guessing game with two blank sheets): oral activity with hidden pictures; its two written lines (Can it fly? No, it can't.) are kept.
84. *Lint*: bridges and explanations that ended in What, Can, There, h, i were reworded to end with an Arabic word («الَّتِي تَعْنِي مَا»).
85. *Pictures*: `u11_pics.py`: animals `g_puppy`, `g_kitten`, `g_chick(s)`, `g_bunny`, `g_hen`, `g_fridge`, `g_head`, `g_bird_fly`; scenes with actions; boards `can_board`, `cant_board`, `name_board`, `hi_board`; cards `words_baby`, `words_can`.
86. *u12 Helping at Home (pp. 44–46)*: five lessons + test. l1 = what are you doing / I am + ing (names, chores words); l2 = He is / She is; l3 = They are; l4 = mixed am/is/are; l5 = phonics g (inside eagle, end of swing) and j (start of juice, jacket), positional only, no sound claim.
87. *People*: Mum (purple shirt, apron, girl=True) and Ted (little boy, green shirt, sc=0.78) registered in `u12_pics.py`; the `names12` card is repeated in each lesson with `rc` inside the lesson.
88. *Pictures*: eagle and jacket drawn (words printed, not pictured); juice from u8, swing from u6 reused; boards `am_board`, `is_board`, `are_board`, `gj_board`; `words_chores` card.
89. *Exclusions*: 45.2.2–45.2.5 (ex. 2 pictures with no written words) and 46.4.0 (the wheel game: oral/physical).
90. *Book error*: «thay» (p. 46 ex. 4) corrected to they.
91. *Lint*: lines ending with I, He, They, What, g, am/is/are were given an Arabic tail («مُبَاشَرَةً», «لِأَنَّ الْوَلَدَ وَاحِدٌ»); the k3 card title became «مَاذَا يَفْعَلُ الْآنَ؟».
92. *Distractors*: for `I am …` use is/are; for `She is …` use are/am; never his/her or he/she as each other's tiles.
93. *u13 On Holiday (pp. 47–49)*: five lessons + test. l1 = We are + -ing (It is a nice day, We're playing beach ball, They are playing beach ball); l2 = He is / He's (father fishing, sunbath, He's got a shoe, football example); l3 = She is / She's (That is my mother, juice, sand castle); l4 = Is…? Are…? Yes, I am / No, I'm not / No, she isn't; l5 = phonics m and n (start of the word only, no sound claim).
94. *People*: Dan (orange hair, blue shirt, yellow shorts), father (red cap, red shirt, tall), mother (orange hair, pink dress, green sun hat), sister (small, blond, green hat, green top) registered in `u13_pics.py`; the `family13` card is repeated in l1–l4 (`n1`–`n4`) with `rc` inside the lesson. The book's unnamed boy friend is not drawn as a named person.
95. *We / They on one picture*: a picture of children playing or swimming fits both `We are` and `They are`, so no question offers both in its options; `We` is asked with fill options We / He / She (only We fits `___ are`), and `They are playing beach ball` is a word bank whose tiles hold no `We`.
96. *Short answers*: yes/no answers (`Yes, I am.`, `No, I'm not.`, `No, she isn't.`) are settled by the picture (the pictured boy is fishing, the pictured sister builds a castle); word-bank distractors are `is / are / am` and `aren't / am` (never `he`, which would build `No, he isn't.`); the question stays as `prompt:` above the picture (fits at 390×844).
97. *Shows from earlier pages*: p. 45 They are setting the table; p. 25 Mike is up the climbing frame; p. 44 She is setting the table; p. 33 Is it fruit?; p. 33 umbrella starts with u.
98. *Exclusions*: 48.3.2–48.3.5 (four unwritten pictures of ex. 3: playground, pool, running girl, drinking children) and 49.4.0 (the guessing game: oral, its written lines are practised).
99. *Pictures*: `u13_pics.py`: beach scenes (`sea_band`, `sand_bottom`, `sun`), people via `stand` with hold overlays (`cap`, `hat`), objects `g_bball`, `g_swim`, `g_rod`, `g_towel_sun`, `g_castle`, `g_shoe`, `g_mud`, `g_moon`, `g_nose`, `g_nuts`; boards `we_board`, `he_board`, `she_board`, `yn_board`, `mn_board`; cards `words_hol`, `family13`; `u4` ball picture reused for `ball`; `mother_juice_s` is the smaller copy (disp 118) used where a three-option `mc` with long sentences overflowed.
100. *Lint*: rule-card sentences that ended with `ing`, and an explanation ending with `m`, were given Arabic tails («هَكَذَا», «فِي أَوَّلِهَا»).

101. u14 (Happy New Year، ص 50–52): أربعة دروس + اختبار: l1 «Here are some…» (بطاقة here_board: are للمعدود وis لغير المعدود كالعصير)، l2 «I can see / on-in» (لوحة on/in)، l3 «Let's» + أغنية السنة الجديدة (5 أسطر)، l4 صوتيات p وs (موضعيًّا في أول الكلمة بلا ادّعاء نطق). لا بنود مستبعدة.
102. ص 53 (Phonics Corner 3) حُفظت ضمن `texts/english-g2/p50-53.txt` وتدخل في u15 مع المراجعة 3 (ص 53–56).
103. أطفال عاديّون بلا أسماء: KID1–KID3 تُستورد من u13_pics.
104. عرض «show» من ص 23 وص 22 وص 27 وص 33، ولا تساوي جملة سؤال في الدرس نفسه.
105. صورة g1 في u14l1 بنسخة صغيرة (biscuits_cakes_s، عرض 100) وسؤالها «Which one matches?» حتى تظهر على الشاشة.
106. موزِّع ملتبس: «time of the day» جملة صحيحة أيضًا، فصارت مشتتات q8: loud / cheer.
107. إعادة صياغة السطور العربية المنتهية بالإنجليزية بذيل عربي (فحص lint نظيف).

108. u16 (Daily Routine، ص 57–59): أربعة دروس + اختبار: l1 «I Go to the Park» (I go to the park / to the library / shopping / swimming + on + اليوم)، l2 «What Do You Do?» (What do you do on Tuesday؟ + I play + We visit)، l3 «Days of the Week» (أغنية الأيام السبعة + What day is it today)، l4 حرفا k وq (موضعيًّا في أول الكلمة بلا ادّعاء نطق). الوحدة 15 (ص 53–56) لم تصل بعد فبُنيت u16 قبلها؛ الأرقام تتبع أرقام الكتاب.
109. ص 58 تمرين 3 (عجلة الأيام والنرد): مستبعد (نشاط شفهي بعجلة صغيرة الصور)، وسؤاله «What do you do?» مُمارَس في التمرين 2.
110. «What do you do on Monday?» له جوابان في الكتاب (I go shopping on Monday ص 57، وI play football ص 58): كل سؤال Q&A تُحسَم إجابته بفقاعة التفكير في الصورة (bub_swim / bub_lib / bub_foot)، ولا تظهر جملة التسوّق بين خيارات سؤال الاثنين.
111. أيام الأسبوع: بطاقتان قراءة (4 + 5 أسطر لأن بطاقة الشرح ≤ 6 أسطر)، لوحة week_board (الحرف الأول أحمر)؛ تُكتب بحرف كبير، وletters بحرف أول كبير (S u n d a y) قُبلت من المحرّك؛ Wednesday (9 حروف) خارج letters.
112. ما قبل الاختبار: مشتتات fill/wbank: to / at / of، on / in / at، do / does / are، plays / am، goes / at (لا تبني جملة صحيحة)؛ «What day is it ___؟» بخيارات today / to / day (لا tomorrow لأنها صحيحة أيضًا).
113. عرض «show» من ص 6 (He goes to the bank. وI visit my grandmother on Monday.)، ص 10 (Where do you live؟)، ص 4 (Hi, I'm Mary.)، ص 36 (dolphin starts with d)؛ العرض يحتاج 3–5 خطوات.
114. صور: `u16_pics.py`: مشاهد park_go، shop_go، swim_pool، library_go، grand_visit (الجدّان بشعر رمادي: GRANNY، GRANDPA)، فقاعات التفكير bub_* (b_bubble)، كائنات g_parktree / g_books / g_fball / g_bagshop / g_grands / g_kite / g_key / g_queen / g_duck، لوحات words_go / words_do / week_board / go_board / what_board / playvisit_board / kq_board. صورة quack هي بطة وكلمتها تُسمَع بـ speak (لا سؤال «أول حرف» عليها لأن الصورة تحتمل duck).
115. Lint: خطوات وجمل شرح كانت تنتهي بـ to / you أُعطيت ذيلًا عربيًّا («مُبَاشَرَةً»).
116. u17 (ص 60–62، Telling the Time): خمسة دروس + اختبار: What Time Is It? / My Day / Read and Match / Get Up, Rix! / Phonics f and r. الوحدة مبنية من الصفحات الواصلة؛ u15 (ص 54–56) ما زالت بانتظار الصفحات.
117. الساعات: مفتاح المحرّك `clock: h:mm` بدل `img:` (mc وfill وwbank وorder وletters)؛ التخطيطات غير mc تظهر في قائمة اللقطات «new layout» وقد فُحصت كلها. مشاهد الأنشطة (breakfast وdinner وhomework وcartoons وbed وplay) بلا ساعة داخلها؛ مشهد فيه ساعة يحتاج قالبًا جديدًا (Opus).
118. تمرين ص 61 رقم 2 (أربع ساعات بلا جمل): مستبعد من الجرد؛ ومثاله المُجاب `61.2.0` مُمارَس عبر بطاقة الشرح. تمرين رقم 3 (مطابقة جملة بساعة) صار mc مع `clock:`.
119. تناقض ص 61: cartoons at five وsister at 5 وTV at 6 — لا يُعرض سؤال فيه جملتان تصلحان لساعة أو صورة واحدة؛ ولا تُعرض جملة التلفاز على الساعة 6 مع مشهد الرسوم، ولا جملة الرسوم مع ساعة 5.
120. خطأ مطبعي في ص 62 (فاصلة) لم يُنقل كما هو.
121. مصادر عروض u17: ص 6 (It's three o'clock) وص 57 (What do you do on Tuesday?) وص 4 (Listen to the teacher.) وص 52 (star starts with s).
122. صوتيات f وr: موضعيّ فقط (أول الكلمة، وruler تنتهي بـ r)، بلا ادّعاء صوت.
123. شاشة 390×844: g1 في الدرس 2 و3 ضاقت؛ حُلّت بنسخة صغيرة `breakfast1_s` (disp 100) وبسؤال قصير «Which one matches?». Lint: خطوة تنتهي بـ you أُعطيت «مُبَاشَرَةً». `rc` لا يشير لبطاقة درس آخر.
124. u18 (ص 63–65، Meet My Family): خمسة دروس + اختبار: My Family / What Do They Do? / Where Does He Work? / Where Do You Work? (الأغنية) / Phonics y and x. الوحدة مبنية من الصفحات الواصلة؛ u15 ما زالت بانتظار ص 54–56.
125. الأشخاص: كلهم مرسومون بلا أسماء (`fig()` في `u18_pics.py`: doctor وcook أنثيان، وpoliceman وteacher وbanker وpupil ذكور، مع ملابس وأدوات تدلّ على المهنة)؛ أسماء الكتاب (Tom وJack وMark وSteve وJoe وSuzy) في الجمل والتعليمات العربية فقط، ولا يُرسم ولد أشقر بنظّارة كي لا يشبه Tom المسجّل في u10.
126. ص 64 تمرين 2 (استمع ورقّم): بقي مثاله المُجاب `64.2.0` (الطبيب رقم 1)، واستُبعد `64.2.1` لأن الترتيب في التسجيل فقط. تمرين 3 (اسأل وأجب): الجملة المطبوعة Where does Mark work? In a bank. مثال، وجمل Steve وJoe وSuzy تحويل بنمط المثال (الصورة تعطي المكان، وكلمات الأماكن مطبوعة في ص 63 و65)؛ الاسم يُذكر بالعربية في `ins` والصورة مكان العمل بلا نصّ.
127. الأغنية (ص 65) فيها تسعة أسطر بتكرار Where do you work?؛ الجرد بالأسطر المختلفة (7)، وبطاقتا قراءة: الأولى المقطعان الأول والثاني (6 أسطر)، والثانية المقطع الثالث.
128. المراجع: `He's a ...` للذكور فقط، و`I'm a ...` مع صور الأغنية (طبيبة أمام المستشفى، طبّاخة أمام المطعم، معلّم أمام المدرسة)؛ مشتّتات word bank: لا `father` مع My mother is a doctor ولا `he's` مع I'm a teacher، ولا `at` مع works in لأنها تبني جملة صحيحة ثانية.
129. صوتيات y وx: بالموضع داخل الكلمة (eye وسطها، yolk أولها، box آخرها، axe وسطها) بصيغة «has» لا «starts with»، وبلا ادّعاء صوت؛ في أسئلة الحرف بالصورة تخلو الخيارات من حروف أخرى في الكلمة (axe فيها a وx فلا يُعرض a).
130. عروض u18: ص 15 (This is Dan.) وص 16 (This is a bag.) وص 10 (Where do you live?) وص 9 (Hello, I'm Alex.) وص 36 (bed has d، الحرف في آخر الكلمة).
131. Lint: أسطر عربية انتهت بـ my / uncle / works / does... أُعطيت ذيلًا عربيًّا («هُنَا» أو «مُبَاشَرَةً» أو «فَقَطْ» أو «دَائِمًا»).
132. المشروع امتلأ عند حفظ ملف محتويات u17 ونصّ ص 63–65؛ أُرسلت الملفات للمستخدم ليحذف من المشروع ما لا يحتاجه ثم تُكتب.
133. خريطة دروس u19: l1 الأنشطة (ص 68 تمرين 4 + ص 66)، l2 الأوقات morning/afternoon/evening، l3 He/She + s (ص 66 + ص 67 تمرين 2)، l4 «Sara's Weekend» (ص 67 تمرين 3)، l5 صوتيات z وt، ثم اختبار الوحدة (12 سؤالًا).
134. صور المشاهد (u19_pics) بنسختين للجنس (ولد/بنت) حيث تلزم؛ الأشخاص بلا أسماء، وأسماء الكتاب (Judy, Alan, Carla, Fred, Sara) في الجمل فقط.
135. ص 67 تمرين 3: الاختيار a/b في التسجيل الصوتي فقط، فاستُبعد (67.3.7)، وتُمارَس الجمل الست مكتوبة بصيغة She ...، من غير ظروف الزمان حتى لا تُنسَب لسارا أفعال لم يثبتها الكتاب.
136. ألان وكارلا وفريد (ص 67 تمرين 2): صورٌ فقط في الكتاب؛ أُخذت أجوبتها من الصورة (تحويل نمطيّ) مع بقاء 67.2.0 (جودي) مثالًا مُجابًا.
137. أخطاء الكتاب: ترقيم «3.» مكرّر في ص 67 تمرين 3، و«T.V.» في ص 67 مقابل «TV» في ص 68؛ كُتبت TV.
138. عروض u19: ص 57 (I go swimming.)، ص 60 (I go to bed at eight o'clock.)، ص 26 (Jack goes up the climbing frame.)، ص 63 (She goes to the hospital.)، ص 36 (bed has d.).
139. `given: 2` في wbank لجملة من ثماني كلمات (I go to the gym in the morning.) لأن الحدّ ست بطاقات جواب.
140. صوتيات z وt بالموضع فقط (أول الكلمة؛ وt يتكرّر داخل tomato وtooth) ولا ادّعاء صوتيًّا.
141. ركن الأصوات ٤ (ص 69) مؤجَّل إلى u20 مع المراجعة ٤؛ نصّه في ملف ص 66–69 (لم يُحفظ في المشروع لامتلائه).
142. المشروع ممتلئ: لم يُحفظ ملف u19 ولا محتوياته ولا نصّ ص 66–69؛ أُرسلت إلى المستخدم.
143. u15 = ركن الأصوات ٣ (ص 53) + مراجعة ٣ (ص 54–56): خمسة دروس: l1 الركن (i قصير/طويل + الصوت الأخير)، l2 What's he doing? (ص 55 تمرين 3–4)، l3 صغار الحيوانات وcan swim/run/jump/fly (ص 56 تمرين 6 + ص 54 تمرين 2)، l4 الحرف الناقص (ص 56 تمرين 5)، ثم المراجعة التراكمية u15lr (12 سؤالًا).
144. المستبعد في u15: ص 54 تمرين 1 (ترقيم الصور بحسب التسجيل ولا كلمات)، ص 54 تمرين 2 علامات الجدول (في التسجيل وحده؛ بقي المثال can swim)، ص 53 تمرين 2 (كلمات غير مكتوبة)، ص 55 تمرين 3 للصور الثلاث الأخرى (جملها غير مكتوبة)، ص 56 تمرين 7 (مشروع يدوي).
145. ص 55 تمرين 4 (نعم/لا) جوابه من الصورة: ولد يسبح ← No, he isn't؛ بنت تشرب ← Yes, she is؛ أطفال على مائدة ← No, they aren't. مخارج الخيارات الخاطئة بضمير مخالف (No, she isn't للولد).
146. ص 56 تمرين 6: الصغير وحده في صورة السؤال (kitten1, duckling1, chick1 جديدة، bunny1)، وخيارات الكتاب فقط لا تجمع كتكوتًا مع فرخ بط معًا حتى لا يلتبس الأصفران.
147. صور u15 أعيد استعمال ما رُسم سابقًا (kitten/duckling/bunny/puppy/hen/swing/moon/star/kite/fish ومشاهد run/swim/jump) ورُسم الجديد: ship, ice, lips, pin, in, ten (عشر كرات), ant, chick, bird_fly, p_boy_swim, p_girl_juice, p_kids_eat, p_boy_car، ولوحات i_board, final_board, baby_board, abil_board, ml_board.
148. الصوت الأخير (ص 53 تمرين 3): ship·lip بـ p وin·pin بـ n؛ ten وant دخيلتان في الكتاب فصارتا خيارين خاطئين، والفرز بالحرف الأخير الأحمر.
149. الحرف الناقص: سؤال fill بالصورة (swin___ → g)، وhem وsoon كلمتان حقيقيتان لكن الصورة تحسم، والخيارات هي خيارات الكتاب نفسها.
150. عروض u15: ص 37 (net = short e)، ص 48 (He is playing football.)، ص 36 (bed has d.)، ص 41 (It can jump.)، ص 46 (swing has g.).
151. بعد أن حمّل المستخدم الملفات المجمّعة (نصوص ص 4–69، ملف المادة، المحتويات) حُذفت من المشروع ملفات english-g2 المنفردة السابقة (u1–u14 وu16 وu17 وصفحاتها ومحتوياتها)، ثم حُفظ ما كان معلّقًا: u15 وu17-contents وu18 وu19 ونصوص ص 54–56 وص 63–65 وص 66–69. الباقي في المشروع الآن: u15 وu17-contents وu18 وu19 فقط من ملفات الوحدات. الملف المجمّع (english-g2.hudhud.json) يخدم --prev عند الحاجة.
152. قرار المستخدم (2026-10-17): يُحفظ في المشروع نصّ كل دفعة صفحات وملف كل وحدة فقط؛ ملف المحتويات لا يُحفظ في المشروع لأنه يُستخرج من ملف الوحدة بـ hud_contents.py عند الطلب، ويُرسَل إلى المستخدم مع كل وحدة كالعادة. السبب: مساحة العمل تُمسح بلا تنبيه، فلا يُعتمد عليها في الحفظ.

---
### Added after u20 (Revision 4, pp. 69-72), u21 (Fun Time, pp. 73-75) and u22 (Get Well Soon, pp. 76-78), 17 Oct 2026
153. u20 (Revision 4): ركن الصوتيات 4 (ص69) يتبع وحدة المراجعة u20. الصوت القصير/الطويل لـ o مسموح هنا فقط لأن الكتاب نفسه ذكرهما؛ كلمتا box وlog للصوت القصير مقابل bag وbike.
154. استُبعدت ص69 تمرين 2 و3 (الكلمات غير مكتوبة، والكلب قد يكون dog أو puppy) وص71 تمرين 4 (يويو/مطر غير مكتوبتين، والملكة/الأميرة تحتمل q وp)؛ عُوّضت بكلمات مكتوبة في الكتاب: queen وruler وyolk (ids 71.4.6–71.4.8).
155. درس «First Letters» محوَّل من تمرين الحرف الأول: kite وyolk وruler وbike وqueen، وأسئلته لا تعرض صورة فيها نص.
156. مشتِّتات على/في/عند: «She visits her grandmother ___ the weekend.» الخيارات at/in/to ولا يُعرض on (صحيحة في الإنجليزية الأمريكية).
157. تصنيف on/at في l3 مع عنوان وخطوات تنتهي بكلمة عربية (مثل «حُرُوفُ الْجَرِّ مَعَ الْوَقْتِ»).
158. رفع نسبة الإنتاج بتحويل أسئلة إلى wbank/order/sort/letters (l2 57%، l3 43%، l4 43%، l5 43%، lr 42%).
159. الأقارب: aunt = «عَمَّةٌ أَوْ خَالَةٌ»، uncle = «عَمٌّ أَوْ خَالٌ».
160. الأداة hud_contents.py ليست في مجلد المهارة؛ تُشغَّل من scripts/hud_contents.py في مجلد العمل.

161. u21 Fun Time (pp. 73-75): five lessons + unit test (l1 party things crown/dress/mask/trousers/shoes/hat + colours, p. 73 ex. 1 and p. 74 ex. 2; l2 She's got / He's got with a warning card «He's = He is or He has» (t2); l3 long nose / big ears / big shoes / small hat, Rick and Rony; l4 Who's got ...? Name has. (p. 73, p. 74 ex. 3, p. 75 ex. 4); l5 phonics v and w (p. 75 ex. 5); lt unit test with four cards k1-k4 and 13 questions).
162. The book spells the clown **Moni** (the contents page said Mona): use Moni. Koni and Luli live only on the names card; the book's oral pair work about them has no written answers and is excluded (74.3.4); the memory game (hide the picture) is excluded (75.4.1) and its written Q/A is practised from a picture.
163. People registered in `u21_pics.py` (fixed features): Laura (long pink hair, yellow crown, purple dress), Mark (brown hair, red mask, orange-brown shirt, black trousers), Rick (penguin, long orange beak, big red shoes), Rony (orange wig, big ears, small blue hat), Moni (curly yellow wig, red mask, yellow top, purple trousers), Koni (blue wig, small green hat, green suit), Luli (red-and-white pointed party hat, big ears, red dress), Jack (black hair, green shirt). Other children are unnamed (blond girl with pink dress, girl with black hair and a small blue hat in a magenta dress, boy with black mask in a red shirt, an unnamed clown with pink wig and purple trousers for p. 74 ex. 2 no. 4).
164. Traps: he / she settled by the picture (never by the name); «He's has» / «Moni have» as error items; **two figures wear a red mask** (Mark on p. 73 and Moni on p. 74), so the two questions never share a picture; «a small hat» is never asked among the clowns (Koni and Luli both wear one); the black-hair question never offers Mark (brown hair) as a distractor; «He's got purple trousers» for the p. 74 clown never offers «She's».
165. Shows come from earlier pages: «a blue dress» (p. 10), «Look, he's got a shoe!» (p. 47), «a nice day» (p. 47), «visit» (p. 68); the Who's-got show uses Laura's purple dress from p. 73 (a derived sentence, not asked).
166. Dialogue lines for `seq` use the speaker tags `A:` and `B:` (or `A:` and `Rony:`) because the book's speakers are unnamed boys; `given: 1`.
167. Question pictures with people are shown at 180 px (the first 130 px hid the mask and the small hat); the three-clown picture is 310 px wide.
168. Lint: sentences ending with an English word got a tail («مُبَاشَرَةً», «دَائِمًا», «هُنَا», «بَعْدَهُ»); the card title «تَذْكِرَةٌ: She's got وَ He's got» became «تَذْكِرَةٌ: مَاذَا عِنْدَ الْبِنْتِ وَالْوَلَدِ؟».

### u22 — Get Well Soon (pp. 76-78)
169. *Lesson map of u22*: l1 Aches and Pains (7 illness words, a/an, 2 boards), l2 What's the Matter? (I've/He's/She's got), l3 Have You Got...? (Has he/she got, Yes/No short answers, Have you got), l4 Wash Your Hands (song + the p + e + n = pen blend page joined, following u1l2/u2l3), u22lt unit test (13 questions, 46% production).
170. *Excluded*: p.77 ex.2 (words unwritten, three ambiguous pictures; only the written example 77.2.0 stays, marked `present:`), p.78 ex.5 machine (only «pen» written). Ex.3 answers exist only in the recording, so its written question sentences are practised with pictures.
171. *Registered people*: none drawn. The unit's children are plain unnamed busts: BOYR (red hair, green shirt), BOYD (brown hair, red shirt), GIRLY (dark hair, yellow hairband, lime dress), GIRLP (long black hair, pink shirt). Never Alex or Tom.
172. *Picture evidence*: each illness has one unique sign (tooth + hand on cheek; hand on neck; hand on ear; tissue + red nose; thermometer + red cheeks; fist at the mouth; hands on head + lightning). Healthy children (s_ok_b, s_ok_g) carry the "No, he/she hasn't." answers by absence. The hand of the sore-throat picture sits low (y=146) so it never looks like it covers the mouth.
173. *Traps*: he/she by the picture (never a name); a third option for Yes/No is a wrong pronoun («Yes, she has.» for a boy) or a wrong form («Yes, I has.»); «No, I haven't.» is NOT in the unit pages (it appears only in the intro language list), so it is never taught or offered.
174. *wbank*: distractors never build a second valid sentence (no `he` against `she`, no `soap`/`water` swap in the song: «with soap and water» would be valid, so the song line is practised with `fill` and `order`, never `wbank`). «a earache» is ungrammatical, so `a` is a safe distractor for «an earache».
175. *Shows from earlier pages*: «I can see a kitten.» (p.42), «Look, he's got a shoe!» (p.47), «Are you swimming? Yes, I am.» (p.49), «Get up Rix.» (p.62).
176. *Lint tails*: notes/bridges/steps that ended with an English word were reworded to end with an Arabic word; the sort bins use «ache فِي آخِرِهَا» / «بِلَا ache فِي آخِرِهَا»; a tell title that mixes Arabic with English («تَذْكِرَةٌ: p + e + n = pen») is refused, so the test card is titled «تَذْكِرَةٌ: نَجْمَعُ الْأَصْوَاتَ».

177. *Lesson map of u23*: l1 Weather Words (sunny / cloudy / rainy / windy / snowy, p.80 ex.2), l2 What's the Weather Like? (question + It's…, p.79 and the p.80 example), l3 Let's Go! (the story: Let's + verb, I can't catch the ball), l4 The Weather Song (comes down / comes up), l5 First Letters (cup, zebra, frog, nine; k-c / z-s / f-v / m-n), u23lt unit test (13 questions, 46% production). Every lesson 12–13 questions + a guided item.
178. *Excluded*: p.80 ex.3 wheel (oral game; its example «What's the weather like? It's rainy.» stays practised in l2). p.80 ex.2 has no match lines (answers in the recording), so its five words are practised on five drawn landscapes. The p.81 ex.5 pictures carry no written words: cup (p.28), frog (p.60), zebra (p.69) and nine (p.28) were already written in earlier pages, so the pictures are named on the board `first_board` (first letters red).
179. *Weather pictures* (`u23_pics.py`, each with one unique sign, no text): sunny = big sun; cloudy = white clouds only; rainy = dark clouds + slanted rain; windy = bent tree + swirls + flying leaves; snowy = flakes + white ground + snowy pines. `board_weather` (5 cells, displayed at 300 px so the 5-row card fits the phone) is the words card.
180. *People*: the story boys are unnamed in the book and are not drawn as a story; the only person is the plain BOYD bust of u22 in `cant1` (the can't-catch picture). Never Alex or Tom.
181. *Order traps*: a two-sentence `order` is refused in practice, because the two sentences can swap («It's rainy. Let's go home.» and «Hooray! Let's make a snowman.» both read well in either order); use one sentence per `order`. A `wbank` with `is` in place of `comes` builds a valid sentence («The sun is up.»): the distractors are `come / coming`.
182. *Book errors written correctly*: «Oh! it's windy.» → Oh! It's windy.; «Horray!» → Hooray!; «It 's rainy.» → It's rainy.; «K - c» → k - c (listed at the end of `p79-81.txt`).
183. *Traps*: `c` and `k` are never rival answers to «which sound»; here they are rival answers to «which letter does cup start with», which the card answers by spelling (red c); it is the book's own pair. A third option for the `can't` question is a wrong form («I can't catches the ball.»). Seq of the story uses `A:` and `B:`, with the first line given.
184. *Shows from earlier pages*: «It is a nice day!» (p.47), «What time is it? It's three o'clock.» (p.6), «Oh! It's here. Let's play now.» (p.35), «Mike comes down the slide.» (p.26), «ruler starts with r.» (p.62).
185. *Lint tails*: a title ending with «Let's» and a note ending with «s» were reworded to end with an Arabic word.

## u24 — Hobbies (pp. 82-84; p. 85 = Phonics Corner 5, belongs to u25)
186. *Lesson map of u24*: l1 Hobby Words (two boards of four: swimming, drawing, reading books, taking photos / collecting shells, playing tennis, playing chess, playing basketball), l2 What's Your Hobby? (question + I like + hobby), l3 Do You Like…? (Yes, we do. / No, I don't. + We / They / I like…, p.83 ex.3), l4 The Hobby Song (What do you like to do? Ride a bike, play chess), unit test (13). No phonics lesson: the corner on p.85 is saved with this batch (`p82-85.txt`) and is built in u25.
187. *Inventory ids*: song = 84.5.x (the book prints «4» twice on p.84; listed as a book error); 83.2.0 and 84.4.0 are `present:` (the printed examples «What's your hobby, Judy? I like playing chess.» and «You like swimming. Right?»); 83.2.1 (free ask-and-answer) and 84.4.1 (guessing game) are `excluded:`. Repeated song lines are merged (ride a bike, / ride a bike. stay two items).
188. *Pictures* (`u24_pics.py`): eight hobby objects with no people (swim = u13 swimmer with yellow ring; read = open red book; camera; shells on sand; draw = paper with house + pencil; tennis = racket + ball; chess = board with king and pawn; basketball = hoop + orange ball) plus the green bike of u20. Mark and Judy of the book are never drawn; their names live only in sentences and Arabic instructions.
189. *Yes / no pictures*: a plain u22 bust (or two) under a thinking bubble that holds the hobby object and a badge: green tick = likes it, red cross = does not. The meaning of the badge is printed in every question's `ins` («الْأَخْضَرُ نَعَمْ وَالْأَحْمَرُ لَا») and in a note of the t2 card. These pictures are displayed at 150 px so the hint plus three long options still fit 390x844.
190. *Answer design*: «Yes, I do.» is not in the unit text, so a single child always shows a cross (answer «No, I don't.») and a pair always shows a tick (answer «Yes, we do.»); the wrong options are wrong forms («No, I do.», «Yes, we are.») or the opposite answer. The long answer «No, I don't. I like playing tennis.» is chosen by the second bubble (tick on tennis).
191. *Pronoun trap*: We / They cannot be told apart by a picture (ex.3 pictures show two children either way), so the question is `fill: ___ like …` with the Arabic cue «نَحْنُ» / «هُمْ» in `ins` and options We / They / He / She (He and She also fail by form); no option pair offers We and They together for the same hobby.
192. *wbank traps*: distractors never build another valid sentence: «a / my» (What's a hobby? / What's my hobby?), «like» (What's your hobby like?), «riding / the» (Riding a bike. / Ride the bike.) are avoided; used x: likes / are, do / are, does / are, rides / bikes, plays / ride.
193. *Shows from earlier pages*: «I play football.» (p.58), «I like my new classroom.» (p.12), «We like our new school.» (p.9), «What do you do after dinner?» (p.60).
194. *Lint tails*: show steps that ended with I / We / What, two bridges ending with ing and a title ending with English were reworded to end with an Arabic word; sort bins «كَلِمَةُ playing فِي أَوَّلِهَا» / «بِلَا كَلِمَةِ playing فِي أَوَّلِهَا».
195. *Production*: l1 46%, l2 50%, l3 43%, l4 46%, test 46%; letters are used for swimming, tennis, drawing, chess, bike.
196. *Book notes for u25* (corrected): p.85 ex.3 is not a book error. Each flower holds intruders (girl, book, sit, mug) that do not match the vase word; spotting them is the exercise. ex.2's circles are answered only in the recording, so they are excluded.
197. *u25 structure*: l1 Phonics Corner 5 (two sounds of u; duck/mug short, cube/cute long; sun/run vs mute) 12 questions + g1,g2; l2 shop window; l3 aches (Andy, Matt, John, Emma, has got); l4 weather (board_w4); l5 mask; u25lr 12 questions. No unit test beyond the cumulative review.
198. *True/false*: the tick/cross exercise on p.86 becomes `cls` with bins صَحِيحَةٌ / خَطَأٌ on the shop picture `shop1` (one pink hat, two green hats, so «two pink hats» is false).
199. *Sound words as bins*: sort bins name the vase word, «مِثْلُ صَوْتِ duck الْقَصِيرِ», so the English word sits inside the sentence and the line still ends in Arabic. Rows in the sound-board card say «صَوْتُهَا قَصِيرٌ / طَوِيلٌ / مُخْتَلِفٌ» instead of ending with u.
200. *Mask pictures*: smiling mask + green tick = I like, sad mask + red cross = I don't like (m_fb_yes/no, m_dr_yes/no); the card note explains the signs. Shows: p.69 boat, p.53 kite, p.32 There is, p.76 I've got a cold, p.6 It's, p.82 No, I don't.
201. *Lint tails*: titles «الْقَاعِدَةُ: الْمُفْرَدُ وَالْجَمْعُ» / «مَنْ لَدَيْهِ أَلَمٌ» / «مَا نُحِبُّ وَمَا لَا نُحِبُّ»; bridges «…نَكْتُبُ كَلِمَةَ got دَائِمًا.» and «…ثُمَّ نَكْتُبُ has got بَعْدَهُ.»
202. *Production*: l1–l5 43% each, u25lr 50%.
203. *u26 = pp. 89–94*: p. 89 is the cover («Story time»), p. 90 the contents of the stories (both stories' titles and pictures, no inventory); **The farmer and the well fills pp. 91–94** (4 pages, 4 lessons: l1 p. 91, l2 p. 92, l3 p. 93, l4 p. 94). **The second story «The tortoise and the rabbit» starts after p. 94** (title on p. 90 reads «The tortoise and the rabbit»; u27 follows when its pages arrive). No test (stories).
204. *Story text lives inside the pictures' speech bubbles*: `src_pages.py` returns almost nothing for pp. 91–94, so every line was read from the page images at 110 dpi and written into `texts/english-g2/p89-94.txt`, ordered panel by panel, with a speaker note in [ ].
205. *Item ids for story pages*: `91.0.s1` … `94.0.s5` (page.0.sN), and the printed exercise statements `94.1.1`–`94.1.4`. The validator accepts them.
206. *Speaker names* are not printed in the book; they come from the story: Andrew (farmer, yellow straw hat, brown moustache, white shirt, orange vest, red sash), Mike (neighbour, orange hat with red band, brown beard, yellow shirt, red vest, blue sash), the emperor (gold crown, white beard, green robe). Registered in `u26_pics.py` (`ANDREW`, `MIKE`, `emperor()`); the reading cards carry the speaker in the Arabic meaning («أَنْدرُو يَقُولُ: …», «مَايْك يُجِيبُ: …»), and the `cast` board names the three faces.
207. *p. 94 «Listen then tick or cross»*: the four statements are printed but the answers are in the recording; they are answerable from the story (1 ✗ Andrew is a teacher, 2 ✓ well on the neighbour's farm, 3 ✗ Mike bought the well (Andrew bought it), 4 ✓ sorry), so they stay as `cls` صَحِيحَةٌ / خَطَأٌ questions on pictures with the recap card `r5`; the book's «neighbor» (American spelling) on the last bubble is kept as printed and noted on rule card `t4`.
208. *Shows from earlier pages*: «My mother is a doctor.» (p. 63), «Here is the menu.» (p. 31), «What are you doing, Mum?» (p. 44), «Sorry Ted! I am cooking.» (p. 44).
209. *Story question kinds*: sentence ↔ scene mc, «Who says …?» mc (answer from the speaker in the reading card), `seq` of the page's bubbles with names as tags (`given: 1`), word banks/orders for the short lines (≤ 6 tiles; orders up to 8 words work), letters for farmer, water, money, angry, take, emperor. Long lines (9–11 words) appear only in mc, match and seq.
210. *Distractors avoided*: listens (builds a valid sentence for listened), goes, my (for your), bought (for will buy), night (for next day); fill options day / days / daily.
211. *Screen fit*: a `match` of five long pairs overflows 390×844 (l3 q13); four pairs fit.
212. *Pictures*: `u26_pics.py` — `man(c, mood, la, ra)` half-length figure (local box x −34..34, y −110..0), `emperor()`, `throne()`, `palace()`, `well()`, `pail()`, `sack()`, `coins()`, `tbubble()` thought bubble, `badge()` from u24; scenes farm1, need1, well1, water1, morning1, want1, pay1, ok1, give1, money1, take1, ask1, sold1, angry1, emp1, went1, pay2, sorry1; boards bd1 (farmer, neighbour, farm, well, water) and cast (Andrew, Mike, emperor). Evidence rules: a scene must tell its sentence from the other two options (bubble with coins = pay, bag between hands = give, tick + raised hand = ok, bubble with sack + pointing = want).
213. *Production*: l1–l4 43% each (6 of 14 counted types per lesson including seq and orders).

## u27 — Story 2: The tortoise and the rabbit (pp. 95–98)

214. *u27 = pp. 95–98* (confirmed): story 2 **«The tortoise and the rabbit»**, title as printed on p. 90 (the older file said «The rabbit and the tortoise», wrong). 4 pages = 4 lessons (l1 p. 95, l2 p. 96, l3 p. 97, l4 p. 98), no test. Page text in `texts/english-g2/p95-98.txt`.
215. *Item ids*: `95.0.s1` … `98.0.s5`, one id per bubble (17 in all); a bubble with two sentences is one id (97.0.s1 «What's the matter? Scared I might beat you?», 98.0.s1, 98.0.s5).
216. *Speakers* are not printed; they come from the bubble tail: rabbit (95 s1, s3; 96 s1, s3, s4; 98 s1, s4), fox (95 s2, s4), tortoise (96 s2; 97 s1, s3; 98 s3); narration (97 s2, s4; 98 s2, s5). Reading cards carry the speaker in the Arabic meaning; narration has none. In `seq` the narration lines carry the tag `Story:`.
217. *Gender in Arabic glosses*: the tortoise is feminine (أَنْتِ خَائِفَةٌ، أَنْتِ أَبْطَأُ حَيَوَانٍ، أَنَا الْفَائِزَةُ، سَعِدَتِ السُّلَحْفَاةُ), the rabbit masculine.
218. *Book quirks normalised*: «don`t» (backtick) → «don't»; the spaces before `?` and `.` on p. 98 removed; «Scared I might beat you?» kept as printed.
219. *Shows from earlier pages*: «I can see a kitten.» (p. 42), «I'm cleaning my desk.» (p. 45), «Ok, I will buy it.» (p. 92), «I'm a doctor.» (p. 65 ex. 1; first found in the p. 63–65 file).
220. *Distractors avoided*: me / you (race me), runs, laugh (present), laughing + are, sleeps, is asleep, slept, a for «the winner», no for «not fair», listens, goes, bought, night. Fill options used: run/runs/running, is/are/am, laughed/laughing/to laugh, ran/run/running, winner/winners/win, asleep/sleep/sleeping, race/races/racing. Word-bank x-tiles: want/are, doesn't/are, are/an, races/of, wills/sees, run/are, laughing/a, is/are, fall/an.
221. *Screen fit*: two g1 pictures (scared1, rest1) and a `match` of 4 long pairs overflowed 390×844; pictures shown at 140 px (`sc(body, aria, 140)`) and the match cut to 3 pairs (l2 q13). Lint: `will`/`can`/English words must not end an Arabic step or bridge, so the English word goes first («بَعْدَ can نَكْتُبُ الْفِعْلَ كَمَا هُوَ.»).
222. *Pictures*: `u27_pics.py` — animals `rabbit(mood, la, ra, tilt)`, `tortoise(mood, up, flip)`, `fox`, `elephant`, `monkey` with moods; props `speed`, `sweat`, `carrot`, `flag_finish`, `finish_banner`, `start_arch`, `globe`, `clock`, `zed`, `ha`, `qm`, `bg_track`; scenes look1, fast1, race1, no1, scared1, trace1, slow1, waste1, matter1, laugh1, start1, ran1, rest1, asleep1, win1, fair1, happy1, carrot1; board cast2 (rabbit, tortoise, fox, elephant, monkey, shown at 300 px). Imports u1/u2/u24/u26 kits.
223. *Question kinds*: sentence ↔ scene mc (4–5 per lesson), «Who says …?» mc, two fills, word banks/orders (≤ 8 words), `seq` of the page's bubbles with tags (`given: 1`), letters (rabbit, fast, race, scared, laughed, ran, carrot), one `match` (l2). Each lesson: g1 + 13 questions.
224. *Production*: l1 50%, l2 43%, l3 50%, l4 43%.
225. *pp. 99–105 = Picture dictionary* (received 18 Oct 2026): 84 labelled pictures (axe … zero), alphabetical, 12 a page; no sentences, no exercises. Text saved as `texts/english-g2/p99-105.txt`; no unit built, as already decided in the lesson map (the words repeat the units' own vocabulary). If the user later asks for a dictionary unit, it is a new pattern: tell them to switch to Opus first.
