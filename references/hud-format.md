# The compact lesson format (`.hud`)

> صيغة نصية مختصرة لكتابة وحدة هُدهود: سطر لكل سؤال، والصور بأسماء قوالبها.
> المحوّل `scripts/hud.py` يحوّلها إلى ملف `.hudhud.json`، و`scripts/check.py` يفحصها بأمر واحد.

The full example is `examples/model-lesson/english-g4-model.hud` (the approved model lesson; `selftest.py` proves it converts to the approved JSON byte for byte). Read it before writing a lesson.

## 1. Separators (exact)

| Separator | Meaning | Where |
|---|---|---|
| ` \| ` (space, bar, space) | next field | everywhere |
| ` / ` (space, slash, space) | next item | **list fields only**: options, `x:`, `order` items, `seq` lines, `sort` bins and items, `match` pairs, `pics:`, guide `w:`/`eg:` |
| ` => ` | English => Arabic (or left => right) | `row:`, `eg:`, `step:`, `w:`, `match`, `err` |
| `[[masc\|fem]]` | gender form | never split: its bar has no spaces, and the splitter skips `[[ ]]` |
| `{a/b}` | alternatives in a personal sentence | `me:` only; `{name}` (no slash) stays as the child's name |

- In a free-text field (`br:`, `ins:`, a tell's text, inventory text) ` / ` is literal.
- A literal ` | ` anywhere, or ` / ` inside a list item, cannot be written: use a `raw` line (section 6).
- A value wrapped in `"…"` is a JSON string: use it for leading/trailing spaces (`joiner: "، ثُمَّ "`). Quotes do not protect separators.
- Lines starting with `#` are comments. Indented lines (2 spaces) belong to the line above.

## 2. Header

```
@course {"id": "english-g4", "subject": "english", "grade": 4, "title": "…", "source": "…"}   ← copied from 05-subject-*.md
@status <notes.status text>                                   (optional)
@prev english-g4.hudhud.json                                  (when old lines are used; or check.py --prev)
@unit u12 | order: 120 | label: المراجعة الثانية | title: Revision 2 | sticker: [[نجم|نجمة]] … | sticker_pic: paw
@def NAME = text                                              macro, used as $NAME in any value
@person <id> | …                                              see section 5
@img <name> = <template call>                                 a picture used more than once
```

Built-in macros: `$LOOK` (انْظُرْ إِلَى الصُّورَةِ), `$READ_CHOOSE`, `$READ_TF`, `$READ_FILL`, `$REPLY`, `$ORDER_SENT`, `$ORDER_LETTERS`, `$ORDER_DIALOGUE`, `$MATCH_MEANING`, `$MATCH_QA`, `$GRAMMAR_TF` (texts in `hud.py`). `$$` is a literal `$`.

## 3. Blocks

```
guide:
  h: مَاذَا سَنَتَعَلَّمُ؟
  p: <paragraph>
  img: family | cap: <caption>
  w: tall => طَوِيلٌ / short => قَصِيرٌ           one words table
  eg: He **is** tall. => هُوَ طَوِيلٌ. / …        one examples block
  tip: <warning>
  txt: <bare string block>
inv:
  12.3.1 His father is tall. He's got green eyes.          id without "p" (added), then the book text
  11.7.0 Lana and Zein are at the supermarket. | present: مِثَالٌ مُجَابٌ فِي الْكِتَابِ
  10.6.s1 Hello my friends. | excluded: تَحِيَّةٌ مُكَرَّرَةٌ
@lesson u12l1 | <title> | src: ص 42–44
@src ص 42، تمرين 3                                         applies to every following step and question until the next @src
```

## 4. Lines: steps and questions

`<id> <type>: <main> | <positional> | key: value | flag`

| type | JSON | main | positional | default `explain` |
|---|---|---|---|---|
| `fill` | fill_blank | sentence with one `___` | options, correct first | the sentence with the answer |
| `mc` | multiple_choice | question | options, correct first | the correct option |
| `listen` | listen_choice | what is said (`say`) | options, correct first | — (`q:` question, `lang:` default en) |
| `tf` | true_false | statement | `true` or `false` | — |
| `wbank` | word_bank | the sentence (split on spaces) | — (`x:` distractors, `given:`) | the sentence |
| `me` | word_bank + personal | sentence with `{a/b}` | — (`x:`, `given:`) | — (write `ex:`) |
| `err` | find_error | sentence with `*wrong*` word `=> correction` | — | the corrected sentence |
| `order` | order | items ` / ` in the right order | — (`prompt:`, `joiner:` default space) | prompt with `___` filled, or the joined items |
| `letters` | order, joiner "" | letters separated by spaces | — (`prompt:`) | same as order |
| `seq` | sequence | `A: line / B: line / …` | — (`given:`) | — |
| `sort` | sort | bins ` / ` | items of bin 1 \| items of bin 2 … | — |
| `match` | matching | `a => b / c => d` | — (`pics:`) | — |
| `cls` | classify | the item | categories, correct one marked `*` | — |
| `pic` | picture_choice | question (may be empty) | `fish=سَمَكَةٌ / camel=جَمَلٌ`, correct first | — (`say:`, `hide`) |
| `num` | number_input | question | the number | — (`count: apple 7`) |
| `tell` | tell | title | — (`kind: rule\|words\|scene\|reading`) | — |
| `show` | show | title | — | — |

**Keys:** `ex` explain · `br` bridge · `hint` (makes it guided) · `rc` recap · `src` · `cv` covers (ids without `p`, space-separated) · `img` picture · `ins` instruction · `q` question · `say` · `lang` · `pas` passage · `clock` · `pic` library picture · `speak` · `given` · `x` distractors · `prompt` · `joiner` · `count` · `pics` · `kind` · `+field: <JSON>` any other field, as raw JSON.
**Flags:** `personal` · `hide` · `quran` · `guided`.

**Defaults you do not write:**
- `explain`: see the table; write `ex:` only when it should differ.
- `recap`: the last `tell` before the question. **When a question belongs to an earlier concept, write `rc:` explicitly** (in the model lesson, q8 is about `is` from t1 though t3 comes before it: `rc: t1`).
- `src`: the last `@src`. `guided: true` whenever `hint:` is given.

**tell / show bodies** (indented under the header line):
```
t1 tell: <title> | img: be_have | kind: rule | cv: 14.L.2
  <one text line: the rule in at most two sentences>
  row: tall · short · thin => صِفَاتٌ فِي الْجِسْمِ ← is
  eg: He **is** tall. => هُوَ طَوِيلٌ.
  ok: He's got = He has got
  no: He's got = He is got
  note: <Arabic warning note>
s1 show: <title> | cv: …
  step: My sister ___ brown eyes. => نَنْظُرُ إِلَى مَا بَعْدَ الْفَرَاغِ.        (3-5 steps)
  ok: … / no: …
```

## 5. Pictures

`img:` takes an `@img` name or a template call. Templates (`scripts/pics.py`), smallest that carries the evidence:

| Template | Draws | Width |
|---|---|---|
| `closeup P` | close-up face: eye colour, hair (aria from the person's `ar:` and `looks:`) | 196 |
| `person P [ruler]` | full body, optional height ruler | 216 |
| `scene P1 P2 … [at: "x1 x2 …"]` | everyone full body, tags under each | 404 |
| `faces_row P1 P2 … [at:]` | faces only, half a scene's height | 404 |
| `heads P1 "caption" P2 "caption"` | big heads with an English caption each | 404 |
| `two_sides P left: is right: "has got" word: tall hair: "…" eyes: "…"` | rule board: a body word vs things one has | 404 |
| `split left: is right: "has got" L: "tall / short" R: "hair / eyes"` | text-only two-sided rule board | 404 |
| `steps w1 w2 w3 [icons: height,colours,hair]` | numbered cards with arrows: an order rule | 404 |

Every template except `closeup` needs `aria: "<Arabic description>"`. Template arguments are space-separated; quote values with spaces.

**People** (fixed features, the registry is in `04-pictures.md`):
```
@person father | name: Adam's father | tag: father | h: 172 | skin: #E5B48E | hair: black short | eyes: green | cloth: #4A7BD0 | ar: أَبِي آدَمَ | looks: شَعْرٌ أَسْوَدُ قَصِيرٌ، وَعَيْنَانِ خَضْرَاوَانِ | ok: b62edf
```
`hair: <black|brown|blond|white> <short|long|curly>`, `eyes: <green|blue|brown>`, flags `dress` `glasses` `thin`. Copy registry lines exactly: `ok:` is a fingerprint, and the converter refuses a person whose features changed. A new person has no `ok:`: `check.py` shows its pictures for review and prints its fingerprint. Once the user approves, propose the line with `| ok: <fingerprint>` for the registry in `04-pictures.md` (knowledge-expansion protocol).

## 6. Raw lines and published questions

```
raw {"id": "n7", "type": "multiple_choice", "question": "a | b", "options": ["he / she", "it"], "answer": 0}
old u12l1 e3 | br: … | cv: 42.3.1 | rc: t1 | hint: … | src: …
```
- `raw` takes a whole question (or an inventory/guide item inside those blocks) as JSON; no defaults are added.
- `old <lesson> <id>` copies a published question from the course file unchanged. Only `cv`, `br`, `rc`, `hint`, `src` may be added; anything else is refused. It must stay in its own lesson. `recap` and `src` are filled from the defaults if missing. `compare_packages.js` then runs on the unit automatically: a published question that is changed **or left out** stops delivery.
- Steps (`tell`, `show`) are not published questions: rewrite them freely.
