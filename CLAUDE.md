# هُدهود في Claude Code

> هذا المستودع يحلّ محلّ ثلاثة أماكن معاً: مشروع «مصنع وحدات هُدهود» (الأدلة وملفات الأسلوب وخريطة المواد)، ومجلد «هُدهود» في Google Drive (ملفات المواد والكتب المفرّغة)، ومهارتي hudhud-curriculum وstudent-tutor. نُقلت كلها إليه في ٨ ديسمبر ٢٠٢٦، وبقيت الأصول في أماكنها نسخةَ أرشيف لا يُكتب فيها.
> القواعد لم تتغيّر: هي تعليمات المشروع نفسها في `knowledge/guide/project-instructions.md`. هذا الملف يقول فقط أين صار كل شيء.

## 1. The rules

The user's project instructions are `knowledge/guide/project-instructions.md`, with the authority they had in the project. Follow them exactly as written, reading every place they name through the table in section 2. In particular:

- At the start of every session, read `knowledge/guide/project-instructions.md` in full and name its version in your first reply («تعليمات المشروع، الإصدار …»); then the start-of-conversation steps it lists.
- That file and the guides change only by the protocol in `knowledge/guide/00-readme.md`, with the user's explicit go-ahead in the session (whole file, new version, change-log line). This `CLAUDE.md` follows the same rule.
- Replies in Arabic and short. Build directly, then let the user review.
- **Always give the game's link** in the final reply (the user's request, 23 Dec 2026): https://mygacca.github.io/hudhud/

## 2. Where everything is now

Wherever the instructions or the guides say the left column, use the right column.

| The instructions say | In this repository |
|---|---|
| the project knowledge: `guide/…`, `subjects/…` | `knowledge/guide/…`, `knowledge/subjects/…` |
| `project_read` / `project_write` a doc | read the file / edit it in place and commit |
| Google Drive «هُدهود» → grade → subject folder `<course>` | `courses/<course>/` (the grade is in the course id) |
| download a gathered file; upload the new one, confirm its size, trash the old (`08` §7) | edit the file in `courses/<course>/` in place and commit; git keeps every earlier version. No Drive calls |
| «the Google Drive tools are required; stop if missing» | not needed: everything is in the repository |
| Drive folder ids in the subjects map | history only; the folder is `courses/<course>/` |
| «لم يُرفع إلى Drive» | never happens here: a file that is committed is saved |
| the student-tutor skill: `references/index.md`, `references/grade-<N>/…` | `tutor/references/index.md`, `tutor/references/grade-<N>/…` (read-only copy of the skill; never edit it) |
| the hudhud-curriculum skill, `$SKILL` | the repository root: `SKILL=.`; its `SKILL.md` is at the root, unchanged |
| `find /mnt/skills … hudhud-curriculum … student-tutor` (step 3) | `ls SKILL.md tutor/SKILL.md` |
| the working directory `/home/claude`, `/home/claude/<course>-<unit>.hud` | `lessons/<course>-<unit>.hud`; other scratch files under `/tmp` |
| `SendUserFile`, `present_files`, «sent to the user» | commit the file to `deliver/` and name it in the pull request |
| «the working directory is temporary» | the session's machine is temporary too: commit and push before the final reply |
| the PDF pages attached in a transcription conversation | `books/<course>/`, uploaded by the user before the session |
| the scripts of `08` §6 written to disk | `tools/src_pages.py`, `tools/add_pages.py`, `tools/add_unit.py`, `tools/hud_contents.py` (already there, identical to `08` §6) |
| «tell the user to switch to Opus» | the same; in a cloud session the user switches with `/model opus` |
| one conversation per subject at a time | one session per subject at a time: two sessions on one subject would change the same files |

If a session also has a `hudhud-curriculum` or `student-tutor` skill loaded from claude.ai, ignore those copies: the files here are the ones kept up to date.

## 3. Commands with the repository's paths

```bash
# check a unit (SKILL=.)
python3 scripts/check.py lessons/<course>-<unit>.hud --prev courses/<course>/<course>.hudhud.json --out deliver
# add the unit to the course file, validate, replace in place
python3 tools/add_unit.py courses/<course>/<course>.hudhud.json deliver/<course>-<unit>.hudhud.json > /tmp/new-course.json
node engine/tools/validate.js /tmp/new-course.json && mv /tmp/new-course.json courses/<course>/<course>.hudhud.json
# contents: the unit's (delivered) and the whole subject's (kept)
python3 tools/hud_contents.py deliver/<course>-<unit>.hudhud.json > deliver/<course>-<unit>-contents.txt
python3 tools/hud_contents.py courses/<course>/<course>.hudhud.json > courses/<course>/<course>-contents.txt
# transcription (poppler from the setup script)
python3 tools/src_pages.py <course> "<book title>" books/<course>/<pages>.pdf > /tmp/p<first>-<last>.txt
python3 tools/add_pages.py <course> "<book title>" courses/<course>/<course>[-s<term>]-book.txt /tmp/p<first>-<last>.txt > /tmp/new-book.txt
# Islamic education verse check, after check.py
python3 courses/islamic-g4/islamic-g4_check.py deliver/<unit>.hudhud.json
# full engine suite, only when engine/src changed
python3 scripts/check.py --engine
# the site (engine 3.4 --site): build it as GitHub Actions does, then check it in a browser
bash scripts/build_site.sh /tmp/site && python3 scripts/site_test.py /tmp/site
```

- **The game is the site** https://mygacca.github.io/hudhud/ (`docs/site-plan.md`). When the user merges a pull request into `main` that changes `courses/` or `engine/`, `.github/workflows/pages.yml` validates every course file, builds the site, checks it in a browser and publishes it. Courses are added only this way: the site has no adding from the parent panel. Before opening the pull request for a unit, run the two site commands above.

- The tools a session needs install themselves at the start of every cloud session (`.claude/settings.json` runs `setup/install_pkgs.sh`): Python Playwright for `check.py`, and poppler for transcription. If one is still missing (the first session, before this repository is merged): `bash setup/install_pkgs.sh` with `CLAUDE_CODE_REMOTE=true`, or `pip install --break-system-packages playwright`. `check.py` uses the session's own Chrome (`$CHROME_PATH`): never run `playwright install`.
- **The `english-g5` support layer** (`knowledge/subjects/05-subject-english-g5s.md`): its tools and translations are in `courses/english-g5/support/`, with the base file `english-g5-base.hudhud.json` beside them (the style file's `../step4.json`). The scripts still carry their old paths (`/home/claude/phaseA/support`, `/home/claude/skillwork/…`), and `need.sh` calls a `render.py` the archive does not hold. Before the first change to this layer, propose the path fixes to the user and wait.

## 4. Delivering a unit

One pull request per session, holding everything the instructions say to deliver and to save:

1. `lessons/<course>-<unit>.hud`.
2. `deliver/<course>-<unit>.hudhud.json`, `deliver/<course>-<unit>-preview.html`, `deliver/<course>-<unit>-contents.txt`.
3. The updated `courses/<course>/<course>.hudhud.json` and `courses/<course>/<course>-contents.txt`.
4. The subject's style file and the subjects map in `knowledge/subjects/`, updated as the instructions say.
5. The report in the pull request's description: coverage, what was transformed, what was excluded and why, the course file updated, the subjects map updated.

The user downloads the unit file from GitHub on the phone and adds it in the game (parent panel → «المناهج» → «اختيار ملف»). Delivering a unit does not mean it is in the game: «في اللعبة» in the subjects map still comes only from what the user shows or says.
