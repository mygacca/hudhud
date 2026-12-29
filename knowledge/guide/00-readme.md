# Hudhud unit factory: map of the project knowledge

> خريطة معرفة المشروع: ما في كل ملف، ومتى يُقرأ، وما الأولى عند التعارض، وكيف تُقترح التعديلات.
> لكل مادة نوعان من المحادثات: «محادثة تفريغ» تحوّل صفحات الكتاب كله إلى نص محفوظ في Google Drive، بوصفٍ للصور يكفي للبناء؛ ثم «محادثات بناء» تقرأ ذلك النص (من مهارة المعلّم الخاص إن أُضيف إليها) وتبني الوحدات وحدةً وحدة بلا صور، وتفحص كل وحدة بأمر واحد، وتحفظ ملف كل وحدة ونتائجها في Drive ملفًّا مستقلًّا.
> ملف أسلوب المادة يتطوّر داخل محادثة البناء، ويُكتب في المشروع كل بضع وحدات وفي آخرها.

**Version 4.7** · updated 29 Dec 2026

## The project

One job: turn a school book's lessons (PDF or text) into Hudhud units, on the model lesson's pattern. Each subject goes through **two kinds of conversation** (`08` §0):
- **Transcription conversation:** the book's pages arrive batch by batch and become the subject's book text in Google Drive (`08` §7), with pictures described well enough to build without the page, and a text map. Nothing is built.
- **Building conversation:** the units are built **one at a time** from the saved text, each delivered before the next, without page images (a single page is asked for only when a picture needs it).

- The engine (`hudhud.html`, 3.3) is fixed and outside the project; never edit it here unless the user explicitly asks (3.2 and 3.3 were made that way: every English word is spoken when touched; a support mode per child).
- The tools are in the `hudhud-curriculum` skill: the compact format and its converter (`hud.py`), the picture templates (`pics.py`), the one-command check (`check.py`), and the exact field formats.
- Four small scripts of this project (source text and contents files) are in `guide/08`.

## Files

The knowledge is in four folders. Files keep their numbers, so `01`, `03`, `08` name the same files everywhere.

**`guide/`: how every unit is built**

| File | Contents | Read |
|---|---|---|
| `guide/00-readme.md` | this map, priorities, the knowledge-expansion protocol | always, first |
| `guide/08-source-text-and-contents.md` | the two kinds of conversation, transcribing the pages, reading the text, unit and contents files; four scripts | always |
| `guide/01-unit-building-guide.md` | the unit-building guide: the highest teaching reference | building |
| `guide/02-golden-lesson.md` | the model lesson explained, and why each decision | building |
| `guide/07-model-lesson.hud.txt` | the model lesson in the compact format: the example to copy | building |
| `guide/03-patterns.md` | pattern library: each book activity and what it becomes; **grows** | building |
| `guide/04-pictures.md` | purposeful pictures, templates, the people registry | building; in a transcription conversation, its people registry (to name registered people) |

**`subjects/`: one style file per subject (read only the conversation's subject)**

| File | Contents |
|---|---|
| `subjects/05-subject-<course>.md` | the subject's header, lesson map, inventory marks, traps, exclusions, engine needs. Now: `arabic-g2`, `arabic-g4`, `arabic-g5`, `arabic-g6`, `english-g2`, `english-g5`, `english-g5s` (the support layer inside `english-g5`: support mode per child), `islamic-g1`, `islamic-g2`, `islamic-g4`, `math-g1`, `math-g2`, `math-g3`, `math-g4`, `math-g5`, `math-g6`, `science-g3`, `science-g4`, `science-g5`, `science-g6`, `social-g1`, `social-g2`, `social-g3`, `social-g4`, `social-g5`, `social-g6`. `english-g4` has none (deleted; the user keeps a copy) |
| `subjects/06-subject-template.md` | template for a new subject's style file (first unit of a new subject) |

**In Google Drive, not in the project** (`08` §7): «هُدهود» → «الصف …» → `<course>` → gathered files, no subfolders. Folder ids are in `subjects/00-subjects-map.md`.

| Drive file | Contents |
|---|---|
| `<course>[-s<term>]-book.txt` (or `.md`) | the whole book text transcribed so far (`08` §1); each batch is added to it; it **is** the book in a building conversation until the book is added to the student-tutor skill |
| `<course>[-s<term>]-map.txt` | the subject's text map: each unit's pages, pages whose picture must be seen, pages not yet transcribed; replaced with each batch |
| `<course>.hudhud.json` | the whole subject's course file, all units; each unit that passes is added to it (`08` §3); the `--prev` file and source of `old` lines; the file the user adds to the game |
| `<course>-contents.txt` | the whole subject's contents file, rebuilt from the course file with every unit |

**In the project:** `guide/`, `subjects/05-subject-<course>.md` (style files), `subjects/06-subject-template.md`, and `subjects/00-subjects-map.md` (the state of every subject: transcribed, built, in the game, where its files are).

In the skill: `references/hud-format.md` (the compact format, read in every building conversation) and `references/pack-format.md` (every JSON field).

**Writing to the project:** only the style file (`subjects/05-subject-<course>.md`), the subjects map and, by the protocol below, the guides; a file keeps its folder and name (`project_write` to the same path replaces it); never to the project root (a bare name lands in `claude/`). **Writing to Drive:** everything else, by `08` §7.

## Priority when sources disagree

1. The user's explicit instructions in the conversation.
2. The project instructions.
3. `01` the unit-building guide.
4. `05` the subject style.
5. `03` the pattern library.
6. `02` / `07` the model lesson (an example to follow, not a rule that overrides rules).

Field names and file format: the skill's references are the authority. The book's text: the PDF, then the student-tutor skill's book file, then the book file in Drive.

## Output of a transcription conversation (each batch)

1. The batch's text, cleaned and with pictures described, added to the subject's book file in Drive (`08` §1, §7), without asking.
2. The subject's map in Drive replaced with this batch.
3. One or two lines to the user: pages saved, units they hold, doubts, flagged pages.

## Output of every unit (building conversation)

0. **The unit's text** read from the student-tutor skill, or from the book file in Drive through the map (`08` §2). Not transcribed yet: ask for the pages and transcribe them first.
1. **The unit file** `<course>-<unit>.hudhud.json` (course header + this unit only). The user adds it: Parent panel > «المناهج» > «اختيار ملف» > «إضافة إلى اللعبة». Units join their course by `order`.
2. **An isolated preview** `<course>-<unit>-preview.html`: the user plays the unit at once without touching the child's game.
3. **The contents file** `<course>-<unit>-contents.txt` (`08` §4): every card, question, key, hint and exclusion in Arabic headings, for review without the game; sent to the user, not kept.
4. **A short report:** coverage (practised / example / excluded), what was transformed, what was excluded and why, book corrections, the saved unit file.
5. **A knowledge-expansion proposal**, if needed (below).

**After each unit passes:** the unit added to the subject's course file in Drive, and the subject's contents file rebuilt (`08` §3, §4, §7), without asking; and the subject's row in the subjects map updated.

**Every few units and at the end of the subject** (or when the user asks): the subject's style file written into the project (protocol below).

On request, at any time: the course file, the contents file or the book text of a subject, downloaded from its Drive folder and sent to the user.

## Model choice

- Transcribing pages, and building a unit in an existing subject with existing patterns: **Sonnet**.
- Switch to **Opus** before: a new subject style file, a new pattern or picture template, a new engine feature, a change across many published units, or a disputed teaching decision. Say so to the user in one line and wait.

## Knowledge-expansion protocol

**Claude proposes; the user decides.** With the user's go-ahead in the conversation, Claude writes the file into the project itself (`project_write`, whole file, same path); otherwise it sends the file for the user to upload. Exception: page texts and maps in Drive are the book's own text and are saved without asking; so is the subjects map.

**The subject's style file (`05`) during building:** it grows in the working directory unit by unit (new version and change-log line each time something new comes up); each unit's report names the change in one line, and the file is **not** sent for upload after each unit. Because the working directory is temporary, it is written into the project every few units, at the end of the subject, and whenever the user asks. The general files (`01`, `03`, `04`) follow the normal protocol: proposed when the change applies beyond this subject.

**Propose when:**
- a book activity has no pattern in `03`;
- a new trap or common error worth generalising;
- a new picture type, or people who will recur (registry lines for `04`, with the fingerprint `check.py` prints);
- a new subject without a style file: write it from `06` before any building (the transcribed text and its map are its source);
- a decision the user made in the conversation that applies afterwards;
- an engine limit: a feature the subject needs and the engine lacks. Write it in the subject file under "Engine features needed" and tell the user (engine changes happen outside this project).

**How:**
- The whole file after the change, same name, ready to replace. No fragments to merge by hand.
- Raise the version (2.0 → 2.1) and add a change-log line at the end: date, what changed, which unit called for it.
- In the message, one sentence per change: what and why.

**Do not propose:** a detail of one unit that will not recur; rewording without anything new; anything the user already refused.

**After writing:** the next conversation reads the new version. Never assume a proposal was applied before finding it in the knowledge.

## Change log

- **4.7** (29 Dec 2026): `islamic-g1`, `math-g1` and `social-g1` added to the list of style files under `subjects/` (26 subjects), at the user's request.
- **4.6** (25 Dec 2026): `arabic-g6`, `math-g6`, `science-g6`, `social-g5` and `social-g6` added to the list of style files under `subjects/` (23 subjects), at the user's request.
- **4.5** (23 Dec 2026): `math-g3`, `science-g3` and `social-g3` added to the list of style files under `subjects/` (18 subjects), at the user's request.
- **4.4** (10 Dec 2026): `islamic-g2` and `social-g2` added to the list of style files under `subjects/` (15 subjects), at the user's request.
- **4.3** (9 Dec 2026): `arabic-g5` added to the list of style files under `subjects/` (13 subjects), at the user's request.
- **4.2** (8 Dec 2026): the list of style files under `subjects/` brought up to date with the files that exist (12 subjects; `english-g4` deleted), at the user's request. Reason: the list had fallen behind since 2.5.
- **4.1** (26 Nov 2026): the user's decision: Drive holds gathered files per subject (course file, contents file, book text, map) in «هُدهود» → grade → subject (`08` 5.1); per-unit files are sent only.
- **4.0** (26 Nov 2026): the user's decision: page texts, text maps, unit files and results live in Google Drive («هُدهود» → `<course>` → `texts/`, `courses/`, `deliver/`, `08` 5.0 §7); the project keeps the guides, the style files and the subjects map. Reason: project capacity; Drive cannot edit a file in place, so the files rewritten often stay in the project.
- **3.0** (19 Oct 2026): the user's decision: two kinds of conversation per subject (`08` 4.0). A transcription conversation saves the whole book as text with full picture descriptions and a text map (`texts/<course>/00-map.txt`); building conversations build unit by unit from that text, without page images. The contents file is sent, not saved, as the project instructions say. Reason: page images fill a conversation; a unit's text is a few KB.
- **2.9** (13 Oct 2026): the unit file and its contents file are saved in the project with every unit, one file each in `courses/<course>/`, like the page text (`08` 3.1).
- **2.8** (13 Oct 2026): back to the earlier way, the user's decision (`08` 3.0): one page-text file per batch; no course file or contents file in the project; the user keeps the unit files and gathers them when needed.
- **2.7** (13 Oct 2026): a finished subject's course file is deleted from the project after the user confirms a copy (`08` 2.1); the page text and style file stay.
- **2.6** (13 Oct 2026): the user's decision: one growing file per subject for the page text (`texts/<course>/<course>-pages.txt`) and for the built units (`courses/<course>.hudhud.json`, also the `--prev` file); the contents file is built on request, not stored, to spare the project's capacity (`08` 2.0).
- **2.5** (12 Oct 2026): engine 3.3, support mode per child (the user's choice): the support version is now a layer inside `english-g5`, not a second course; 3.3.1 puts the parent panel in three tabs (children, courses, copy and transfer) and the book coverage per course, with a filter by status.
- **2.4** (12 Oct 2026): engine 3.2 (tap to hear in English courses, made at the user's request); new subject file `english-g5s`, a support version of `english-g5` for weaker pupils.
- **2.3** (12 Oct 2026): the knowledge arranged in three folders, `guide/`, `subjects/`, `texts/`; file numbers kept.
- **2.2** (12 Oct 2026): one conversation per whole subject (the user's decision); the style file grows in the conversation and is written to the project at the end of the subject.
- **2.1** (12 Oct 2026): from the `english-g5` course: the book pages' text is saved in `texts/<course>/` on receipt and gathered on request; a contents file goes with every unit; new file `08` with the scripts; Claude may write approved proposals into the project itself; Opus for changes across many published units.
- **2.0** (1 Oct 2026): rewritten in English with an Arabic summary; compact format, `07` model lesson, one-command check, model choice.
- **1.0** (28 Sep 2026): first version.
