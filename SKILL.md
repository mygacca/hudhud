---
name: "hudhud-curriculum"
description: "يبني ملفات مواد لعبة «هُدهود» التعليمية للأطفال (نمط Duolingo بالعربية، الصفوف ١–٦) وحدةً وحدة من نص الكتاب المدرسي. المحرّك ملف HTML ثابت يضيف إليه وليّ الأمر ملف كل مادة (ملف \u200E.hudhud.json\u200E) من لوحته؛ وهذه المهارة تصنع ذلك الملف وتدقّقه وتختبره، وتصنع المحرّك الفارغ عند الحاجة. استعملها كلما طُلب: بناء وحدات مادة لهُدهود أو دفعة وحدات، أو متابعة مادة من ملفها، أو فتح مادة جديدة وكتابة أمرها المرجعي، أو إصلاح خطأ في المحرّك، أو ذُكر «هُدهود» أو ملف \u200E.hudhud.json\u200E."
---

# Hudhud curriculum skill

> مهارة بناء وحدات «هُدهود»: تُكتب الوحدة بالصيغة المختصرة (`.hud`)، ويحوّلها `hud.py` إلى ملف المادة، ويفحصها `check.py` بأمر واحد.
> المحرّك 3.3 ثابت (3.3.1: لوحة وليّ الأمر في ثلاثة أقسام، والتغطية لكل مادة؛ 3.3.2: تمرير النوافذ في حاضنات WebView القديمة، فلا تُستعمل الخاصية `inset` في الأنماط؛ 3.3.3: قسم المناهج منظّم: الإضافة في أعلاه، والمواد سطور مطويّة مجمّعة بالصف، وحجم التخزين ظاهر)، وفحوصه الكاملة لا تُشغَّل إلا حين يتغيّر.

## Parts

| Part | What | Changes when |
|---|---|---|
| Engine `hudhud.html` (3.3) | one offline HTML file; the parent adds course files from the parent panel | a serious bug, or a feature a subject needs |
| Course file `<course>.hudhud.json` | units of one subject (`references/subject-file-format.md`) | every delivery |
| Lesson source `<course>-<unit>.hud` | the unit in the compact format (`references/hud-format.md`) | written in each lesson conversation |

The audience is children: a wrong answer key teaches a wrong fact. Accuracy comes before quantity.

## Golden rules

1. Everything from the attached book text; nothing from memory. Missing pages or course file: ask for them.
2. Follow the subject's own style file only; never mix subjects.
3. Published questions never change id or content: reuse them with `old <lesson> <id>` lines (only `cv br rc hint src` may be added). New ids are explicit (`n1`, `t1`, `s1`…).
4. Quran verses verbatim with `quran`, never in `err` or `tf`.
5. Address the child with `[[masc|fem]]`; full diacritics for grades 1-3, only where ambiguous for 4-6.
6. Build by the unit-building guide (knowledge `01`): inventory every item, teach before testing (tell, show, guided), a bridge for every question, production 40%+, transform rather than drop.
7. One correct answer per question: re-read every key yourself after the automatic checks.
8. Never edit the engine in a lesson conversation. A missing feature goes to the subject file's "engine features" list and to the user.

## Paths

```bash
SKILL=$(dirname "$(ls /mnt/skills/*/hudhud-curriculum/SKILL.md 2>/dev/null | head -1)")   # empty = skill not enabled: stop and tell the user
```
No setup and no npm for lessons: `check.py` runs the tools from the skill (Node + Python Playwright/Chromium).

## One-lesson conversation (project «مصنع وحدات هُدهود»)

1. If the lesson is a PDF, read it with the `pdf-reading` skill: the text **and the page images** (they are the reference for drawn scenes).
2. Write the inventory first (guide 2-1), then the unit in `/home/claude/<course>-<unit>.hud`, following `examples/model-lesson/english-g4-model.hud` and `references/hud-format.md`. Copy `@course` and `order` from the subject file, and `@person` lines from the registry in `04-pictures.md`.
   - Unit already in the game (English u12-u25): ask for the current course file (Parent panel > المناهج > تنزيل ملفها), add `@prev <file>`, and take every published question with an `old` line.
   - A course with a **support layer** (engine 3.3, «وضع الدعم»; `english-g5` so far): a unit rebuilt from `.hud` loses its layer, and `check.py --prev` refuses it until the layer is rebuilt with the subject's support tools (its style file says how).
3. Check, in one command (about 20 s):
   ```bash
   cd /home/claude && python3 "$SKILL/scripts/check.py" <course>-<unit>.hud [--prev <course file>]
   ```
   It converts, validates, compares published questions, lints (Arabic lines ending in English, bridges, covers, lesson size, production), adds the file through an empty engine's parent panel, plays every question with its key, checks that options, cards and the check button fit 390x844 without scrolling (also in the worst shuffle of the tiles, and in support mode when the course has a layer), builds `deliver/<course>-<unit>-preview.html`, and lists **only** the screens that need a human eye (new layouts, new or composite pictures, raw lines, failures). Fix every ❌ and rerun.
4. Look at the listed screenshots (and only those): is each picture clear, carrying its evidence, people as registered? Then re-read every answer key: one correct answer only.
5. Deliver with `present_files`: `deliver/<course>-<unit>.hudhud.json` and the preview, plus a short report (coverage, what was transformed, what was excluded and why, any book correction). If something new came up, a knowledge-expansion proposal (protocol in knowledge `00`).

**Model choice:** a lesson in an existing subject with existing patterns runs well on **Sonnet**. Tell the user to switch to **Opus** before: a new subject style file, a new pattern or picture template, a new engine feature, or a disputed teaching decision.

## Other work

- **Several units / the old batch flow:** `scripts/unit_kit.py` (examples in `examples/english-g4/`). New units should use `.hud`.
- **New subject:** read the whole book, fill `06-subject-template.md` (knowledge), propose it, wait. Name engine features the subject lacks before building.
- **New picture template:** add a `t_<name>` function and a `TEMPLATES` entry in `scripts/pics.py`, document it in `references/hud-format.md`, run `python3 scripts/selftest.py`, then repackage the skill.
- **Engine change:** edit `engine/src`, add a test to `test_harness.js` or `test_import.js`, raise `APP_VERSION` in `01-core.js`, document new fields in `references/pack-format.md`, then run the full suite (installs jsdom once): `python3 "$SKILL/scripts/check.py" --engine`. Deliver the empty engine (`node engine/tools/build.js --packs /tmp/empty --no-samples --out deliver/hudhud.html`) and a repackaged skill.
- **Changing `hud.py` or `pics.py`:** `python3 "$SKILL/scripts/selftest.py"` must pass (the model lesson must come out byte-identical).

## Files

| Path | What |
|---|---|
| `scripts/hud.py` | compact format -> `.hudhud.json`; runs `compare_packages.js` when old lines are used |
| `scripts/pics.py` | picture templates (closeup, person, scene, faces_row, heads, two_sides, split, steps) and the drawing primitives |
| `scripts/check.py` | the one-command lesson check; `--engine` for the full engine suite |
| `scripts/selftest.py` | the quality gate for the format (`tests/separators.hud`) |
| `scripts/unit_kit.py` | Python builders for course files (batch flow, old units) |
| `references/hud-format.md` | the compact format |
| `references/pack-format.md`, `subject-file-format.md` | every JSON field (the authority on field names) |
| `references/lesson-writing.md`, `subject-style-template.md` | writing lessons and guides; a new subject's style |
| `examples/model-lesson/` | the model lesson: `.hud` source and the approved `.hudhud.json` |
| `examples/english-g4/` | how English G4 units 1-11 were built (history) |
| `engine/src`, `engine/tools` | the engine; validate, compare, build, test_harness, test_import, shots |

Library pictures for `pic:`: fish, camel, bird, cat, bee, apple, paw, clock, house, book, arrow_left, arrow_right, arrow_up, sunny, cloudy, rainy, snowy, windy, stormy, foggy. Clock hands: `clock: 3:45`.
