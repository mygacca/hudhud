# Source text and contents files

> نصّ المادة يُفرَّغ أولًا في «محادثة تفريغ» خاصة: صفحات الكتاب دفعةً دفعة، بوصفٍ للصور يكفي للبناء دون رؤية الصفحة، وخريطة تدلّ على مكان كل وحدة. ثم تُبنى الوحدات في «محادثات البناء» من النص المحفوظ، بلا صور، فتتّسع المحادثة لوحدات أكثر.
> كل شيء يُحفظ في Google Drive في ملفات مجمّعة: مجلد «هُدهود» ← مجلد لكل صف ← مجلد لكل مادة، وفيه ملف المادة الكامل وملف محتوياته وكتابها المفرّغ وخريطته. يُحدَّث الملف المجمّع بعد كل وحدة أو دفعة. يبقى في المشروع الأدلة وملفات الأسلوب وخريطة المواد فقط.

**Version 5.2** · 10 Dec 2026 · Google Drive holds gathered files only: one course file, one contents file, one book text and one map per subject (or term), in «هُدهود» → grade → subject; pictures are described by their evidence only

Files saved in Google Drive (§7), **gathered**: each subject folder holds the whole subject's course file, its contents file, the book's text and its text map, one file each (per term for the book and the map). A new batch of pages is added to the book file, a new unit to the course file, and the file is replaced (§7). Per-unit files (the unit file, its preview and contents) are sent to the user and not kept in Drive. The project keeps only the guides, the style files and the subjects map.

| File | Updated when | Drive name (in «هُدهود» → «الصف …» → `<course>`) |
|---|---|---|
| book text | each batch of pages is added to it | `<course>[-s<term>]-book.txt` (`.md` for a Markdown book) |
| text map | rewritten with every batch | `<course>[-s<term>]-map.txt` |
| course file | each unit that passes `check.py` is added to it | `<course>.hudhud.json` (all units of all terms) |
| contents file | rebuilt from the course file with every unit | `<course>-contents.txt` |

`-s<term>` only when the book is one term (`arabic-g5-s2-book.txt`); a whole-year book has none (`social-g5-book.md`).

Drive has room for every subject, so there is no capacity check before writing. The project keeps the guides, the style files and `subjects/00-subjects-map.md`; if `project_info` shows the project near its limit, tell the user.

## 0. Two kinds of conversation

| | Transcription conversation | Building conversation |
|---|---|---|
| Input | the book's PDF pages, batch by batch | the book in the student-tutor skill, or the book text in Drive |
| Output | each batch added to the book file in Drive, and the text map | unit file, preview, contents file, report |
| Page images | every page is looked at | none, except a page flagged in the map or one a question needs |
| Builds units | never | one unit at a time, each delivered before the next |
| Model | Sonnet | Sonnet (Opus when `00` says so) |

**Why:** page images are what fill a conversation; a unit's text is a few KB. A building conversation that reads text only runs many more units before it grows long. The transcription is also the whole-book view: the map shows every unit and revision before the first one is built.

The user says which kind a conversation is. A PDF that arrives in a building conversation is still transcribed first (§1), then built.

## 1. The transcription conversation

**Batches:** 6–10 pages per message is comfortable. When the conversation grows long, the user opens a new transcription conversation; it reads the subject's map in Drive to know where to continue.

**Steps for each batch:**
1. Write the scripts of section 6 to disk (once per conversation): copy each code block into a file of the same name.
2. Raw skeleton, pages ordered by their **printed** number:
   `python3 src_pages.py <course> "<book title>" <page>.pdf … > p<first>-<last>.txt`
3. Look at every page image (`pdftoppm -png -r 110`), and zoom in on any small word before deciding what it says (`pdftoppm -png -r 400 -x … -y … -W … -H …`). Clean the skeleton by hand (rules below).
4. Save it in Drive: download the subject's book file (if it exists), add the batch with `python3 add_pages.py <course> "<book title>" <book file> p<first>-<last>.txt > new-book.txt` (a page sent again replaces the old one, with its book errors), and replace the book file with it (§7). A Markdown book is extended in page order the same way, by hand. The batch file itself is not kept in Drive.
5. Update the map: download `<course>[-s<term>]-map.txt` (if it exists), add this batch, and replace it whole (§7).
6. Reply in one or two lines per batch: pages saved, units they hold, any doubt (a word or a speaker not certain), any page flagged for its picture.

**Rules for the text:**
- Keep the book's text exactly as printed, **errors included**; only layout noise goes (split letters of decorative titles such as «Fe s t i va l s» → «Festivals», stray column gaps).
- After the page header add the unit title when the page opens a unit: `الصفحة ٦٩  |  Unit 19  Festivals`. Keep the printed page number as the last line of the page.
- Exercises keep their numbers and indentation; options on one line (`a arrived    b arrive    c arriving`); a blank as the book prints it (`……` or `____`).
- `[الصندوق]: …` only for a framed box of words. Printed symbols stay as printed (✓ ×).
- Every book error is listed in the last section, one per line starting with `- ص <page>`: `- ص ٧٠: "sew" بدل "sewed"`; `- (لا شيء)` when none. **Only an error seen in the print** after zooming in; a word that is merely small or blurred is not an error. An exercise number printed inside a circle or an icon is not missing.

**Rules for pictures: describe the evidence, not the scene.** The building conversation will not see the page, so every picture an exercise or a text rests on is described in Arabic in `[ ]`. The description is written for the one who will build from it, not for a reader who never saw the picture: Arabic description costs about as much as the page image it replaces, so a long one loses what the transcription saves.

**The question rule:** describe from a picture only what an exercise could ask about or a drawing will need: who, how many, which colour, where, who said what. Anything else is left out.

**Leave out:** clothes details beyond the main colour (socks, shoes, stripes, collars), backgrounds and furniture no exercise uses, fonts, frames, torn paper edges, badge and icon colours, the colour of printed text (unless an exercise points to it, as with a highlighted letter), and names or labels that cannot be read (say «أسماء أخرى غير مقروءة» once).

**A rough ceiling:** one or two lines per picture; a speech bubble is one line with its speaker. Only a scene that several questions ask about gets more, and only for what they ask.

**Example.** Too long (from `english-g4` p. 9): `[في اليسار: بنت بشعر بنّي غامق مربوط بعقدة صغيرة في أعلى الرأس، قميص وردي (أحمر مائل للوردي)، تنورة زرقاء، جوارب مخطّطة، تحمل كتابًا أخضر.]` Enough: `[في اليسار: بنت بشعر بنّي غامق مربوط في أعلى الرأس وقميص وردي، تحمل كتابًا (Jane، من الحوار)]`.

- **People:** each person is described **once per unit**, the first time they appear, in one line: name (or role, «البنت ذات الضفيرتين»), hair, skin when it shows, main clothes colour, glasses or headband if any. After that, refer to them by that name or role only, with what they are doing. Their name when the book gives it on any page, or the speaker's name deduced from a dialogue (say «من الحوار»).
- **Objects:** what they are, how many, their colour, and where (left, right, on, under, behind, between, next to).
- **Order:** pictures in a row or grid are listed in printed order (left to right, top to bottom), one per line, with their printed number if any.
- **Text inside a picture** (a sign, a label, a word in a thought cloud) is copied as printed.
- **Speech bubbles:** panel by panel, `[لوحة ١: who is in it and what is happening]`, then each line with its speaker in brackets, read from the bubble's tail: `I'm seven.    [ماكس]`. One bubble is one speaker, even when it holds two sentences.
- **Matching and numbering exercises:** both columns in their printed order (`[الصور في الأعلى بهذا الترتيب]` / `[الكلمات تحتها]`); each answer box with what is printed in it (`[مربع فيه 1]`, `[مربع فارغ]`).
- **Highlighted letters or words:** on a line of their own (`[حرف مُبرز في دائرة صفراء: b]`, `[الحرف b في الكلمات بالأحمر]`), never inside a word.
- **Decoration** (a background, an ornament, a unit-title banner): nothing.
- **A scene too rich for a few lines** (a map, a busy picture asked about in many details): describe what the exercises ask about, and flag the page in the map under «صفحات تحتاج صورتها».
- **Before saving:** reread each `[ ]` and cut every word no exercise or drawing would use. A three-page batch should come out near 3–6 KB; well above that means description has crept back in.

**Format of a batch file and of the book file** (fixed, `add_pages.py` relies on it; the book file has the same layout, with every page):
```
تفريغ نصي لصفحات ٦٩–٧١ من كتاب الطالب، اللغة الإنكليزية، الصف الخامس
=========================================================================
النص منقول كما هو مطبوع في الكتاب، بما فيه الأخطاء (مذكورة في آخر الملف).
ما بين [ ] وصفٌ لصورة أو علامة، وليس من نص الكتاب.
المادة: english-g5

=========================================================================
الصفحة ٦٩  |  Unit 19  Festivals
=========================================================================
<the page text>

69

=========================================================================
أخطاء الكتاب في هذه الصفحات
=========================================================================
- ص ٧٠: "sew" بدل "sewed" في الماضي
```
Separator lines are exactly 73 `=`; page numbers in headers in Arabic digits.

**Format of the map** `<course>[-s<term>]-map.txt` in Drive (replaced whole with every batch):
```
خريطة نص المادة english-g4 (English for Kids 4)
آخر تحديث: ١٩ أكتوبر ٢٠٢٦

الوحدة          | العنوان             | الصفحات | ملف النص    | صفحات تحتاج صورتها
Unit 1          | Welcome Back        | ٩–١١    | p9-11.txt   | —
Unit 2          | Our New Classroom   | ١٢–١٤   | p12-14.txt  | —

صفحات لم تُفرَّغ بعد: ١٥–٩٦
```
One line per unit, revision, project or song section of the book, in book order. The «ملف النص» column names the batch the pages came from (all batches are now inside the book file). The map is an index of the text; unit ids and `order` stay in the subject's style file.

`english-g5-book.txt` holds only pages 57–77 (the earlier pages were never saved). A subject with no map yet gets one with its next batch.

## 2. Reading the text in a building conversation

1. The book in the student-tutor skill comes first (project instructions). If it is not there: download the subject's map and book file from Drive, and read the unit's pages from the book file.
2. The saved text **is** the book for this conversation: the inventory, the reading cards and the pictures come from it. «Draw it as in the book picture» (`03` P04) means as the text describes it.
3. Ask the user for one page only (by its printed number) when the page is flagged in the map, or a question's evidence needs a detail the description lacks. Never guess a picture.
4. The unit's pages are not transcribed yet: ask for them, transcribe them first (§1), then build.
5. A doubt about the text (a word, a speaker): the book file is the reference; if the file itself marks a doubt, ask for the page.

## 3. The unit file (after each unit passes)

**After `check.py` passes** (and the keys are re-read): download the course file `<course>.hudhud.json` from the subject folder (if it exists), add the unit with `python3 add_unit.py <course>.hudhud.json deliver/<course>-<unit>.hudhud.json > new-course.hudhud.json` (or `add_unit.py - …` for the first unit), validate it with `node "$SKILL/engine/tools/validate.js"`, check that it holds every earlier unit unchanged, and replace the course file in Drive with it (§7). A unit rebuilt replaces its own unit inside the course file (same id). The unit file itself is sent to the user, not kept in Drive. One line in the report. Only one building conversation per subject at a time: two would overwrite each other's course file.

The course file in Drive is the same file the user can add to the game (parent panel «المناهج» → «اختيار ملف»): the whole subject in one file.

- **A unit already published** (a change, or `--prev` for `check.py`): download the course file from the subject folder; it is the `--prev` file and the source of `old` lines. If the subject has no course file in Drive, ask the user for the course file from the parent panel («المناهج» ← «تنزيل ملفها»), and upload it to the subject folder as its course file. Never guess published content.
- **The whole course file** is always in Drive; send it to the user when asked.
- A subject with a **support layer** (`english-g5`): a changed unit must keep its layer (its subject file says how it is built); `check.py --prev` refuses a unit that drops it.

## 4. The contents file (with every unit, and for the whole subject on request)

**What:** every card, question, option (✓ on the key), explanation, hint and excluded item with its reason, under Arabic headings.

**With every unit:** `python3 hud_contents.py deliver/<course>-<unit>.hudhud.json > <course>-<unit>-contents.txt`, sent to the user with the unit file. Then the whole subject's contents is rebuilt from the new course file (`python3 hud_contents.py new-course.hudhud.json > <course>-contents.txt`) and replaces `<course>-contents.txt` in Drive (§7).

**The whole subject:** `<course>-contents.txt` in the subject folder, kept up to date with every unit; sent to the user when asked.
`python3 hud_contents.py <course>.hudhud.json > <course>-contents.txt`
`python3 hud_contents.py <course>-u1.hudhud.json <course>-u2.hudhud.json … > <course>-contents.txt`

## 5. Notes

- `src_pages.py` reads the printed number from the first or last two lines of each page; a page without one is put last as `الصفحة ؟` with its file name; fix it by hand before saving.
- The source text is the book's, so it is the reference when a later conversation doubts an inventory line.
- Knowledge size: a three-page batch is about 3–6 KB; a whole book about 100–150 KB; a unit file 20–70 KB.
- A contents file shows a gender form `[[a|b]]` as «a / b», in every question type.
- Transcription by another AI (Gemini, 19 Oct 2026, `english-g4` pp. 9–14) was tried and dropped: it copied printed text well but misread pictures, invented book errors and a speech bubble, dropped pictures and misassigned speakers. The printed text is free with `pdftotext`; the work is reading the pictures, so it stays here.

## 6. Scripts

### src_pages.py
```python
"""Raw source-text skeleton from the book pages a lesson arrives with.
usage: python3 src_pages.py <course-id> "<book title in Arabic>" page1.pdf [page2.pdf ...] > raw.txt
Each PDF may hold one page or several. The printed page number (not the PDF index) names the page:
it is the number standing alone on the first or last text line. The output is the file layout of
the new pages of a batch, which Claude cleans by hand and adds to the book file in Drive (see 08)."""
import subprocess, sys, re
AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
course, title, files = sys.argv[1], sys.argv[2], sys.argv[3:]
pages = []
for f in files:
    info = subprocess.run(['pdfinfo', f], capture_output=True, text=True)
    m = re.search(r'Pages:\s+(\d+)', info.stdout)
    if not m: sys.exit('cannot read ' + f + ': ' + info.stderr.strip())
    n = int(m.group(1))
    for i in range(1, n + 1):
        t = subprocess.run(['pdftotext', '-layout', '-f', str(i), '-l', str(i), f, '-'], capture_output=True, text=True).stdout
        lines = [l.rstrip() for l in t.replace('\f', '').split('\n')]
        while lines and not lines[0].strip(): lines.pop(0)
        while lines and not lines[-1].strip(): lines.pop()
        num = None
        for cand in (lines[:2] + lines[-2:]):
            m = re.fullmatch(r'\s*(\d{1,3})\s*', cand)
            if m: num = int(m.group(1))
        pages.append((num if num is not None else 10**6, f, i, lines))
pages.sort(key=lambda p: p[0])
nums = [p[0] for p in pages if p[0] < 10**6]
rng = '%s–%s' % (str(min(nums)).translate(AR), str(max(nums)).translate(AR)) if nums else '؟'
bar = '=' * 73
out = ['تفريغ نصي لصفحات %s من %s' % (rng, title), bar,
       'النص منقول كما هو مطبوع في الكتاب، بما فيه الأخطاء (مذكورة في آخر الملف).',
       'ما بين [ ] وصفٌ لصورة أو علامة، وليس من نص الكتاب.', 'المادة: %s' % course, '']
for num, f, i, lines in pages:
    head = 'الصفحة %s' % (str(num).translate(AR) if num < 10**6 else '؟ (%s ص%d)' % (f, i))
    out += [bar, head, bar] + lines + ['']
out += [bar, 'أخطاء الكتاب في هذه الصفحات', bar, '- (لا شيء)', '']
print('\n'.join(out))
```

### add_pages.py
```python
"""Join a subject's saved page-text files into one file, on request.
usage: python3 add_pages.py <course-id> "<book title in Arabic>" <file1>.txt [<file2>.txt ...] > <course>-pages.txt
Files are read in order and a later file wins: a page sent again replaces the old one, with its book errors.
Pages come out in printed order under one header, with a line listing the pages not yet transcribed."""
import sys, re
AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'); EN = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
course, title, files = sys.argv[1], sys.argv[2], sys.argv[3:]
bar = '=' * 73
ERR = bar + '\nأخطاء الكتاب في هذه الصفحات\n' + bar
blocks, errors = {}, []
first_page = lambda s: (lambda m: int(m.group(1).translate(EN)) if m else None)(re.search(r'ص\s*([\d٠-٩]+)', s))
for f in files:
    txt = open(f, encoding='utf-8').read()
    body, _, errs = txt.partition(ERR)
    new = {}
    for m in re.finditer(bar + r'\n(الصفحة [^\n]+)\n' + bar + r'\n(.*?)(?=\n' + bar + r'\n|\Z)', body, re.S):
        n = re.search(r'[\d٠-٩]+', m.group(1))
        k = int(n.group(0).translate(EN)) if n else 10**6 + len(blocks) + len(new)
        new[k] = (m.group(1), m.group(2).rstrip())
    errors = [e for e in errors if first_page(e) not in new]        # a page sent again brings its own errors
    errors += [e for e in errs.strip().splitlines() if e.strip() and 'لا شيء' not in e and e not in errors]
    blocks.update(new)
ks = sorted(k for k in blocks if k < 10**6)
rng = '%s–%s' % (str(ks[0]).translate(AR), str(ks[-1]).translate(AR)) if ks else '؟'
out = ['تفريغ نصي لصفحات %s من %s' % (rng, title), bar,
       'النص منقول كما هو مطبوع في الكتاب، بما فيه الأخطاء (مذكورة في آخر الملف).',
       'ما بين [ ] وصفٌ لصورة أو علامة، وليس من نص الكتاب.', 'المادة: %s' % course, '']
missing = [str(k).translate(AR) for k in range(ks[0], ks[-1] + 1) if k not in blocks] if ks else []
if missing: out += ['صفحات لم تُفرَّغ بعد: ' + '، '.join(missing), '']
for k in sorted(blocks):
    h, b = blocks[k]; out += [bar, h, bar, b, '']
errors.sort(key=lambda e: first_page(e) or 10**6)
out += [ERR] + (errors or ['- (لا شيء)']) + ['']
print('\n'.join(out))
```

### add_unit.py
```python
"""Gather unit files of one subject into one course file, on request.
usage: python3 add_unit.py <course>.hudhud.json|- <course>-<unit>.hudhud.json [more units ...] > <course>.hudhud.json
Use - when there is no course file to start from. A unit with the same id replaces the old one; units are
ordered by `order`; the course header comes from the newest file. Written compact (one line), as the game reads it."""
import json, sys
base, adds = sys.argv[1], sys.argv[2:]
d = {'hudhud': 'units/1', 'course': None, 'units': []} if base == '-' else json.load(open(base, encoding='utf-8'))
units = {x['unit']['id']: x for x in d['units']}
for f in adds:
    p = json.load(open(f, encoding='utf-8'))
    if d['course'] and p['course']['id'] != d['course']['id']:
        sys.exit('%s is for %s, not %s' % (f, p['course']['id'], d['course']['id']))
    d['course'] = p['course']
    if p.get('notes'): d['notes'] = p['notes']
    for x in p['units']:
        print(('replaced ' if x['unit']['id'] in units else 'added ') + x['unit']['id'], file=sys.stderr)
        units[x['unit']['id']] = x
d['units'] = sorted(units.values(), key=lambda x: x.get('order', 0))
print('%d units, %d lessons' % (len(d['units']), sum(len(x['unit']['lessons']) for x in d['units'])), file=sys.stderr)
sys.stdout.write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
```

### hud_contents.py
```python
"""Contents file of a course: every card, question, answer key, hint and excluded item, in Arabic headings.
usage: python3 hud_contents.py <file.hudhud.json> [more unit or course files ...] > <course>-contents.txt
Several files of one course are merged by unit id (the later file wins) and ordered by `order`."""
import json,re,sys
units={}
course=None
for f in sys.argv[1:]:
    p=json.load(open(f,encoding='utf-8'))
    course=course or p['course']
    for u in p['units']: units[u['unit']['id']]=u
d={'course':course,'units':sorted(units.values(),key=lambda u:u.get('order',0))}
def c(s):
    s=re.sub(r'\[\[([^|\]]*)\|([^\]]*)\]\]',r'\1 / \2',str(s)); return s.replace('**','')
TYPE={'classify':'تصنيف بطاقة','picture_choice':'اختيار صورة','number_input':'كتابة عدد','tell':'بطاقة تعليم','listen_choice':'استماع واختيار','matching':'مطابقة','order':'ترتيب حروف أو قطع','fill_blank':'إكمال فراغ','multiple_choice':'اختيار من متعدد','word_bank':'ترتيب كلمات','sort':'تصنيف','show':'شرح خطوة خطوة','find_error':'اكتشاف الخطأ','sequence':'ترتيب سطور','true_false':'صح أو خطأ'}
L=[]
w=L.append
LINE='='*70; SUB='-'*70
w(LINE); w(f"محتويات مادة {c(d['course'].get('title',''))} - الصف {d['course'].get('grade','')} (هُدهود) - {d['course'].get('id','')}"); w(c(d['course'].get('source',''))); w(LINE)
nu=sum(1 for u in d['units']); nl=sum(len(u['unit']['lessons']) for u in d['units']); ne=sum(len(l['exercises']) for u in d['units'] for l in u['unit']['lessons'])
w(f'عدد الوحدات: {nu} | الدروس: {nl} | التمارين والبطاقات: {ne}'); w('')
w('فهرس الوحدات'); 
for u in d['units']:
    x=u['unit']; w(f"  {x['id']:>4}  {c(x['label'])}  -  {x['title']}  ({len(x['lessons'])} دروس)")
w('')
def ex(e):
    t=e['type']; out=[]
    o=out.append
    head=f"[{e['id']}] {TYPE.get(t,t)}"
    if e.get('guided'): head+=' (موجَّه)'
    if e.get('supportOnly'): head+=' (في وضع الدعم فقط)'
    o(head)
    if t=='tell':
        if e.get('title'): o(f"   العنوان: {c(e['title'])}")
        if e.get('text'): o(f"   {c(e['text'])}")
        for r in e.get('table',[]): o(f"   - {c(r[0])}  =>  {c(r[1])}")
        for r in e.get('examples',[]): o(f"   مثال: {c(' => '.join(r) if isinstance(r,list) else r)}")
        wn=e.get('warn')
        if wn:
            o(f"   صح: {c(wn.get('right',''))}"); o(f"   خطأ: {c(wn.get('wrong',''))}")
            if wn.get('note'): o(f"   ملاحظة: {c(wn['note'])}")
    elif t=='show':
        o(f"   {c(e['title'])}")
        for i,s in enumerate(e['steps'],1): o(f"   {i}. {c(s[0])}  <-  {c(s[1])}")
        wn=e.get('warn')
        if wn: o(f"   صح: {c(wn['right'])} | خطأ: {c(wn['wrong'])}")
    else:
        if e.get('passage'): o(f"   النص: {c(e['passage'])}")
        if e.get('instruction'): o(f"   التعليمة: {c(e['instruction'])}")
        if e.get('speak'): o(f"   يُسمَع: {e['speak']}")
        if t=='listen_choice':
            o(f"   يُسمَع: {e['say']}"); o(f"   السؤال: {c(e['question'])}")
            for i,op in enumerate(e['options']): o(f"   {'✓' if i==e['answer'] else ' '} {op}")
        elif t=='matching':
            for a,b in e['pairs']: o(f"   {c(a)}  <->  {c(b)}")
        elif t=='order':
            if e.get('prompt'): o(f"   الجملة: {c(e['prompt'])}")
            o(f"   القطع بالترتيب الصحيح: {e.get('joiner','') and '' }{(e.get('joiner') or ' ').join(map(str,e['items']))}")
        elif t=='fill_blank':
            o(f"   {c(e['sentence'])}")
            for op in e['options']: o(f"   {'✓' if op==e['answer'] else ' '} {op}")
        elif t=='multiple_choice':
            if e.get('clock'): o(f"   الساعة: {e['clock']}")
            o(f"   {c(e['question'])}")
            for i,op in enumerate(e['options']): o(f"   {'✓' if i==e['answer'] else ' '} {c(op)}")
        elif t=='word_bank':
            a=' '.join('{'+'/'.join(x)+'}' if isinstance(x,list) else str(x) for x in e['answer'])
            o(f"   الجملة: {a}")
            if e.get('extra'): o(f"   كلمات مشتِّتة: {', '.join(e['extra'])}")
            if e.get('personal'): o("   (جواب شخصي: كل البدائل المكتوبة صحيحة)")
        elif t=='sort':
            for b in e['bins']: o(f"   [{c(b)}]: {', '.join(i['text'] for i in e['items'] if i['bin']==b)}")
        elif t=='find_error':
            ws=list(e['words']); bad=ws[e['errorIndex']]
            o(f"   {' '.join(ws)}"); o(f"   الخطأ: {bad}  <-  الصواب: {e['correction']}")
        elif t=='sequence':
            for ln in e['lines']: o(f"   {ln.get('speaker','')+': ' if ln.get('speaker') else ''}{ln['text']}")
            if e.get('given'): o(f"   (السطور المعطاة مسبقًا: {e['given']})")
        elif t=='classify':
            o(f"   {c(e['item'])}")
            for cat in e['categories']: o(f"   {'✓' if cat==e['answer'] else ' '} {c(cat)}")
        elif t=='picture_choice':
            if e.get('question'): o(f"   {c(e['question'])}")
            if e.get('say'): o(f"   يُسمَع: {e['say']}")
            for i,op in enumerate(e['options']): o(f"   {'✓' if i==e['answer'] else ' '} {c(op.get('label','') if isinstance(op,dict) else op)}")
        elif t=='number_input':
            o(f"   {c(e.get('question',''))}"); o(f"   الجواب: {e['answer']}")
        elif t=='true_false':
            o(f"   {e['statement']}"); o(f"   الجواب: {'صح' if e['answer'] else 'خطأ'}")
    if e.get('explain') and t not in ('tell','show'): o(f"   التفسير: {c(e['explain'])}")
    if e.get('bridge'): o(f"   تلميح: {c(e['bridge'])}")
    elif e.get('hint'): o(f"   تلميح: {c(e['hint'])}")
    return out
for u in d['units']:
    x=u['unit']
    w(LINE); w(f"{c(x['label'])}  |  {x['title']}  |  المعرّف {x['id']}"); w(LINE)
    st=x.get('sticker',{}); 
    if st.get('title'): w(f"ملصق الإنجاز: {c(st['title'])}")
    w('')
    w('بطاقة الدليل:')
    for g in x['guide']:
        if isinstance(g, str): g = {'p': g}   # a plain-text guide block (e.g. a verse) shows as a paragraph
        k=list(g)[0]; v=g[k]
        if k=='h': w(f"  # {c(v)}")
        elif k=='p': w(f"    {c(v)}")
        elif k=='tip': w(f"    نصيحة: {c(v)}")
        elif k in('words','ex'):
            for r in v: w(f"    - {c(r[0])}  =>  {c(r[1])}")
    w('')
    for l in x['lessons']:
        w(SUB); w(f"الدرس {l['id']}: {l['title']}   ({l.get('src','')})"); w(SUB)
        for e in l['exercises']:
            for ln in ex(e): w(ln)
            w('')
    inv=x.get('inventory')
    if inv:
        exc=[i for i in inv if i.get('excluded')] if isinstance(inv,list) else []
        if exc:
            w('البنود المستبعدة من هذه الوحدة وأسبابها:')
            for i in exc: w(f"  - {i.get('id','')} {c(i.get('text',''))}  :  {c(i['excluded'])}")
            w('')
sys.stdout.write('\n'.join(L)+'\n')
```

## 7. Google Drive

All of a subject's files outside the project live in the user's Google Drive:
«هُدهود» (id `19teQe7mGfp4_eFrTlswejyIDJjWwI6Hh`) → one folder per grade («الصف الأول»، «الصف الثاني»، «الصف الرابع»، «الصف الخامس») → one folder per subject (`<course>`) → the gathered files of §0's table, directly inside, no subfolders.
The grade and subject folder ids are listed in `subjects/00-subjects-map.md`; use them, and search only for a folder the map does not list.

- **The connector is required.** No Google Drive tools in the conversation (even after a tool search): stop before any work, and tell the user in simple Arabic to turn on the Google Drive connector for this chat. Never fall back to writing these files to the project.
- **Find a file:** `search_files` with `parentId = '<subject folder id>' and title = '<name>'`. Two files with one name: use the newest (`modifiedTime`), tell the user, and trash the older only if it is one Claude made.
- **Read a file:** `download_file_content`; the file is saved locally and the result gives its path. Read that path (or pass it to a script). Do not use `read_file_content` for these files: it can cut a large file short.
- **Write a file:** `create_file` with `parentId` = the subject folder id, `title` = the file name, `contentMimeType` (`text/plain`, `text/markdown`, `application/json`), `disableConversionToGoogleType: true`, and `base64Content` set to a file reference `sha256:<64 hex>:<absolute path>` (`sha256sum <file>` gives the hash). Never type a file's contents into the call. Check that the reply's `fileSize` equals the local size.
- **Replace a gathered file** (after every batch or unit): Drive cannot edit a file's content. Build the new file locally from the downloaded old one, upload it with the same name, confirm its size, then `trash_file` the old one (only when its `canTrash` is true). Never trash first. If the trash is refused, leave the old file, tell the user its name and link, and go on: the newest file by `modifiedTime` is the current one.
- **A new grade or subject:** create the folder under its parent (search first, so as not to make a second one), and add its id to the subjects map.
- **If an upload is refused** (the file reference does not work on this surface, or Drive fails twice): send the file to the user with `SendUserFile`, mark it in the subjects map as «لم يُرفع إلى Drive», and go on. Never fall back to the project.

## Change log

- **5.2** (10 Dec 2026): `hud_contents.py` (§6) reads a guide block written as plain text (a verse in `islamic-g2`'s unit guides) as a paragraph; it stopped with an error before. Every other course's contents file is unchanged by it. At the user's request.
- **5.1** (26 Nov 2026): the user's decision: Drive holds gathered files, not per-unit or per-batch files: per subject one course file, one contents file, one book text and one map (per term for the book and map), updated after each unit or batch by replacing the file; folders by grade, then subject, no subfolders. Per-unit files are sent to the user only. Reason: the user wants each subject as one file, as the game reads it.
- **5.0** (26 Nov 2026): the user's decision: page texts, text maps, unit files and results move from the project to Google Drive («هُدهود» → `<course>` → `texts/`, `courses/`, `deliver/`); new §7 says how to find, read, write and replace files there; the gathered files and the contents file are also kept in `deliver/`. Reason: the project was at 70% of its capacity, and the user can open unit files on the phone from Drive. The guides, the style files and the subjects map stay in the project, because they are rewritten often and Drive cannot edit a file in place.
- **4.1** (19 Oct 2026): the user's decision: pictures are described by their evidence only (the question rule, a list of what to leave out, a rough ceiling, an example, each person once per unit, a size check before saving). Reason: the first `english-g4` batch (pp. 8–10) came out four to five times longer than earlier batches, mostly decoration (socks, shoes, fonts, paper edges, unreadable map labels), costing about as much as the page images it replaces. That file stays as it is; the rule applies from the next batch.
- **4.0** (19 Oct 2026): the user's decision: two kinds of conversation. A transcription conversation turns the whole book into saved page text first, with pictures described well enough to build without the page, and a text map `texts/<course>/00-map.txt` (rewritten whole with each batch); building conversations then read the text from the project and build without page images, asking for a single page only when needed (§0–§2). The contents file is no longer saved in the project, as the project instructions already say (§4). Reason: page images fill a conversation; a unit's text is a few KB. Transcription by another AI was tested and dropped (§5).
- **3.2** (13 Oct 2026): `hud_contents.py` passes the question of a listening exercise through `c()`, so its gender form shows as «a / b» and not as raw `[[a|b]]` brackets (found on `english-g2` u1; the user's approval).
- **3.1** (13 Oct 2026): the user's decision: the unit file and its contents file are saved in the project like the page text, one file each per unit under `courses/<course>/`, never merged; gathered only on request.
- **3.0** (13 Oct 2026): back to the earlier way, the user's decision: one page-text file per batch (`texts/<course>/p<first>-<last>.txt`), never merged into an earlier one; no course file and no contents file in the project; the user keeps the unit files and gathers them when needed (`add_pages.py`, `add_unit.py`, `hud_contents.py` on request). The per-subject files already saved stay as earlier batches.
- **2.1** (13 Oct 2026): the user's decision, after the `english-g5` archive was saved in Google Drive: when a subject is finished its course file is deleted from the project (only after the user confirms a copy); the page text and the style file stay. Reason: project capacity (the g5 course file alone was about a third of it).
- **2.0** (13 Oct 2026): the user's decision: one growing file per subject, `texts/<course>/<course>-pages.txt` (new script `add_pages.py`, replaces `merge_texts.py`) and the course file `courses/<course>.hudhud.json` (new script `add_unit.py`), which is also the `--prev` file; the contents file is built from the course file on request, not stored (project capacity).
- **1.1** (12 Oct 2026): one conversation per subject, so one text file per batch of pages and one contents file per unit.
- **1.0** (12 Oct 2026): first version, from the `english-g5` course.
