# Purposeful pictures

> الصورة تحمل دليلًا يحتاجه الطفل أو توضّح القاعدة، ولا صورة للزينة. تُرسم بقوالب جاهزة من المهارة.
> وفي آخر الملف سجلّ الأشخاص الثابتين: تُنسخ أسطرهم كما هي في كل درس، ولا تتغيّر ملامحهم.

**Version 2.2** · updated 13 Oct 2026

## The first rule

**A picture carries evidence the child needs to answer, or makes the rule clear. No decoration.** Before every picture ask: what will the child see in it that the text does not give? If nothing, no picture.

## Which picture for which need

| Need | Template | In the model lesson |
|---|---|---|
| a small detail (eye colour) | `closeup P` (close-up face, width 196) | q3 father's face, q4 Lina's face |
| height or size | `person P ruler` (full body beside a ruler, width 216) | q2 father beside a ruler |
| comparing people | `scene P1 P2 …` (everyone, a name under each, width 404) | t3, q7 Adam's family |
| hair or face only, across people | `faces_row P1 P2 …` (half a scene's height) | q9 listening question |
| a two-sided rule | `two_sides P …` (two colours, a badge per side); text only: `split` | t1: is (blue) vs has got (orange) |
| an order or steps | `steps w1 w2 w3 icons: …` (numbered cards and arrows) | t2: length, then colour, then the noun |
| the meaning of a phrase in a worked example | `heads P1 "caption" P2 "caption"` (draw the phrase itself) | s2: «long blond hair», «short black hair» |

Template arguments, `aria:` and `at:`: `references/hud-format.md` section 5. A picture used twice gets a name: `@img family = scene …`, then `img: family`.

**A need no template covers** (a map, a clock face with a scene, objects): propose a new template to the user (switch to Opus); until it exists, a raw `img: "<svg …>"` is allowed and always shown for review.

## Sizes: the smallest picture that carries the evidence

- Close-up face 196; full person 216; scene, faces row and rule boards 404 (they shrink to the screen width).
- **The check:** `check.py` verifies at 390×844 that options, cards and the check button show without scrolling. If not, use a smaller picture that carries the same evidence.

## Technical rules (the templates already follow them)

- `<svg xmlns=… viewBox=… width=… role="img" aria-label="Arabic description">`; the first element a light background `#FFF8EE` with `rx="18"`, so it stays clear in dark mode.
- Lines and borders `#25304F`.
- Text inside a picture is English only: people's names or lesson words, `font-family="inherit"`, size 12–17, weight 700–800. Arabic explanation belongs in the card, not the picture.
- **A raw `img:` with left-aligned text needs `direction="ltr"` on the `<svg>` root.** The game's page is RTL, so inside it `text-anchor="start"` means the *right* edge: a label written at `x="40"` runs leftwards off the canvas and is clipped, while the rest of the drawing looks right. `text-anchor="middle"` labels are unaffected, which is why the bug only shows on a card with left-aligned lines (the ID card of `english-g2` u5). Put `direction="ltr"` on every raw svg as a habit, and look at the screenshot `check.py` prints: it is the only check that catches this.
- No scripts, events or external links; at most 60,000 characters.
- A raw svg goes into the `.hud` wrapped in `"…"`, so it may contain **no double quotes, no ` | ` and no ` / `** (the format's separators): write attributes with single quotes and close tags as `/>` with no space before the slash.
- Where: `img:` on a question, a `tell` (it then shows in «ذَكِّرْنِي بِالْقَاعِدَةِ»), a `show`, or `img: … | cap: …` in the unit guide.

## Colours

| Element | Colour |
|---|---|
| hair: black / brown / blond / white | `#23232B` / `#7B4A2B` / `#F4C542` / `#F7F7F7` (edge `#9AA3B5`) |
| eyes: green / blue / brown | `#2FA35A` / `#3B82F6` / `#7B4A2B` |
| skin | `#E5B48E`, `#F1C9A5`, `#F2D0B5`, `#EDC09A` |
| "is" side | text `#2E5BD7` on `#DCE8FF` |
| "has got" side | text `#C2570B` on `#FFE7D1` |

## Registry of fixed people

A person who appears in a lesson keeps **the same features** in every picture and in later lessons of the same subject. Copy their lines **exactly** into the `.hud`: `ok:` is a fingerprint of the features, and the converter refuses a person whose features changed.

### english-g4

```
@person grandmother | name: Adam's grandmother | tag: grandmother | h: 118 | skin: #F2D0B5 | hair: white curly | eyes: brown | cloth: #8C6BC2 | dress | glasses | ar: الْجَدَّةِ | looks: شَعْرٌ أَبْيَضُ قَصِيرٌ، وَنَظَّارَةٌ | ok: 4a6059
@person father | name: Adam's father | tag: father | h: 172 | skin: #E5B48E | hair: black short | eyes: green | cloth: #4A7BD0 | ar: أَبِي آدَمَ | looks: شَعْرٌ أَسْوَدُ قَصِيرٌ، وَعَيْنَانِ خَضْرَاوَانِ | ok: b62edf
@person mother | name: Adam's mother | tag: mother | h: 138 | skin: #F1C9A5 | hair: black long | eyes: brown | cloth: #D95D7A | dress | ar: أُمِّ آدَمَ | looks: شَعْرٌ أَسْوَدُ طَوِيلٌ، وَعَيْنَانِ بُنِّيَّتَانِ | ok: 3f95a1
@person lina | name: Lina | tag: sister | tag2: Lina | h: 160 | skin: #EDC09A | hair: brown long | eyes: blue | cloth: #F08C3C | dress | thin | ar: لِينَا | looks: شَعْرٌ بُنِّيٌّ طَوِيلٌ، وَعَيْنَانِ زَرْقَاوَانِ | ok: 943a6f
@person sami | name: Sami | tag: little brother | tag2: Sami | h: 98 | skin: #F1C9A5 | hair: blond short | eyes: green | cloth: #3FAE9A | ar: سَامِي | looks: شَعْرٌ أَشْقَرُ قَصِيرٌ | ok: 2528d1
```

| Person | Height | Hair | Eyes | Other |
|---|---|---|---|---|
| father | tall | black, short | green | blue shirt |
| mother | short | black, long | brown | pink dress |
| grandmother | short | white, short, curly | brown | glasses, purple dress |
| Lina, sister | tall and thin | brown, long | blue | orange dress |
| Sami, little brother | short | blond, short | green | green shirt |

**Shared features on purpose:** father and Sami both have green eyes; father and mother both have black hair.

**Adding a person:** write their `@person` line without `ok:` in the lesson. `check.py` shows their pictures for review and prints the fingerprint. After the user approves, propose this file with the line and `| ok: <fingerprint>` added (expansion protocol, `00`).

### english-g2

The four children of unit 1 (pp. 9–11). Copy the lines exactly into any later lesson that draws them.

```
@person alex | name: Alex | tag: Alex | h: 112 | skin: #F1C9A5 | hair: black short | eyes: brown | cloth: #3B9BE8 | ar: أَلِيكْسَ | looks: شَعْرٌ أَسْوَدُ قَصِيرٌ | ok: 7be7bf
@person max | name: Max | tag: Max | h: 112 | skin: #A8683F | hair: brown short | eyes: brown | cloth: #3B9BE8 | ar: مَاكْسَ | looks: بَشَرَةٌ سَمْرَاءُ وَشَعْرٌ بُنِّيٌّ | ok: 43ad2c
@person emma | name: Emma | tag: Emma | h: 108 | skin: #F6D3B8 | hair: blond short | eyes: blue | cloth: #D6479B | dress | ar: إِيمَا | looks: شَعْرٌ أَشْقَرُ | ok: b14119
@person julia | name: Julia | tag: Julia | h: 108 | skin: #F2D0B5 | hair: brown short | eyes: blue | cloth: #D6479B | dress | ar: جُولْيَا | looks: شَعْرٌ بُنِّيٌّ | ok: c0cad3
```

| Person | Hair | Eyes | Other |
|---|---|---|---|
| Alex | black, short | brown | blue shirt |
| Max | brown, short | brown | darker skin, blue shirt |
| Emma | blond, short | blue | pink dress |
| Julia | brown, short | blue | pink dress |

**Not registered on purpose:** the plain boy and girl of unit 3 (`child()` in `u3_pics.py`) and the unnamed teacher and Sam, Sara, Adam of unit 2 are generic figures, not people. A book character who appears with different looks on different pages (Emma on p. 11 is blond, on p. 15 orange-haired) keeps the registered looks wherever she is drawn; where that would contradict the page, draw no named person and let the card state who is a boy or a girl.

**Object pictures for `english-g2`:** the library has no everyday objects (bag, cake, car, door, book, balloons…), so each lesson draws them as raw svg and keeps them in one Python file beside the `.hud` (`u<n>_pics.py`, a dict of name → svg, filled into `{{name}}` placeholders by a two-line build script). This keeps the `.hud` readable, lets one picture be reused across questions, renders a contact sheet of every picture for one look before the check, and makes the next unit's drawings copyable. Pictures proven so far: cat, mat, cake, lake, bag, snake, butterflies, lollipops, car, balloons, fruit tray, balls, door, open book, standing child, ID card, classroom table, rubbers, bin, teacher listening, no-shout sign.

## Picture check before delivery

- [ ] Does every picture carry evidence the question or the rule needs?
- [ ] Is the detail asked about clearly visible in the phone screenshot?
- [ ] Are people drawn with their registered features (copied lines, `ok:` present)?
- [ ] Does a picture that names the answer appear only where naming it is the teaching, never on a question whose answer is that word (`letters:` and `cls:` pictures carry no written word)?
- [ ] ⚙ Do cards, options and the check button show without scrolling? (`check.py`)
- [ ] ⚙ Does every picture have an Arabic `aria:`? (the templates require it)

## Change log

- **1.0** (28 Sep 2026): first version, from the model lesson.
- **2.0** (1 Oct 2026): English; drawing functions became templates in the skill (`pics.py`); the registry is in `@person` lines with fingerprints.
- **2.1** (6 Oct 2026): `direction="ltr"` on every raw svg (an RTL page clips left-aligned labels, seen on the ID card of `english-g2` u5); the separator and quoting rules for a raw svg inside the `.hud`; an `english-g2` section with the object-picture file convention; a checklist line on pictures that would give the answer away.
- **2.2** (13 Oct 2026): the four children of `english-g2` u1 (Alex, Max, Emma, Julia) registered with their fingerprints, at the user's approval; a note on generic figures that are not registry people and on a character whose looks differ between pages (`english-g2` u1, u3).
