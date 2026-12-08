# Template: style file for a new subject

> قالب ملف أسلوب لمادة جديدة: يُملأ من الدرس المرفق في أول درس من مادة لا ملف لها، ويُقترح كاملًا.
> لا يُبنى أي درس قبل أن يوافق المستخدم على النقاط المعلَّمة «(ask)».

**Version 2.1** · updated 12 Oct 2026

**When:** the first lesson of a subject that has no `subjects/05-subject-<course>.md` in the knowledge. The conversation fills it from the attached lesson (and the book's contents page, if attached), proposes it as a complete file, and builds nothing until the user approves the points marked **(ask)**. Once approved, it is written to `subjects/05-subject-<course>.md`. A new subject is a new decision: recommend **Opus** for this conversation.

---

# Subject style: <subject>, grade <grade> (`<subject>-g<grade>`)

**Version 1.0** · updated <date>

## Course header (copied as is after `@course` in every unit)

```json
{"id": "<subject>-g<grade>", "subject": "<arabic|english|math|science|social|islamic>", "grade": <1–6>, "title": "<subject name in Arabic>", "source": "<book, part, pages>"}
```

Lesson source `<subject>-g<grade>-<unit>.hud`; delivered file `<subject>-g<grade>-<unit>.hudhud.json`.

## Lesson map **(ask: is the order right?)**

| Unit id | order | Lesson in the book | Pages |
|---|---|---|---|
| u1 | 10 | … | … |

`label` follows the book's numbering as written («الدَّرْسُ الْأَوَّلُ», «الْوَحْدَةُ الْأُولَى»…).

## Source and inventory

- How pages are marked in the file sent (PDF or text).
- What an item is in this subject: a text sentence, a problem, a ruling, a definition, an assessment question…
- Item id `<page>.<exercise>.<item>` and the subject's abbreviations.
- Question reference format for `@src`.

## Usual unit structure

Which patterns of `03` recur in this subject and in what order, and what is new with no pattern (propose a pattern for `03`).

## Language and display **(ask when in doubt)**

- Language of instructions; language of content.
- Diacritics: full for grades 1–3; only where ambiguous for 4–6.
- Digits: Eastern Arabic automatically in Arabic subjects.
- Special rules, for example:
  - Islamic education: a verse verbatim from the book with the `quran` flag, never in `err:` or `tf:`.
  - Maths: problems with the book's own numbers; `num:` counts as production.
  - Science: units and symbols as in the book.

## Traps specific to this subject

…

## Fixed people and scenes

Added to the people registry in `04-pictures.md` by proposal (`@person` lines with the fingerprint `check.py` prints).

## Excluded, with reasons

…

## Engine features needed

What the subject needs and the engine lacks (fraction input, a chart, ordering joined Arabic letters…). Tell the user; build the lesson with the closest substitute until the feature is added outside the project.

## Change log

- **1.0** (<date>): first version, from lesson <…>.

---

## Change log of this template

- **1.0** (28 Sep 2026): first version.
- **2.0** (1 Oct 2026): English with an Arabic summary; `@course` / `@src` / `@person` from the compact format; Opus recommended for a new subject.
- **2.1** (12 Oct 2026): the subject file lives in `subjects/`.
