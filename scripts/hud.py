# -*- coding: utf-8 -*-
"""hud: converts a lesson written in the compact format (.hud) into a Hudhud unit file (.hudhud.json).

    python3 hud.py lesson.hud [-o out.hudhud.json] [--prev course.hudhud.json]

The format is specified in references/hud-format.md. Summary:
  - one line per question:   <id> <type>: <main> | <positional> | key: value | flag
  - field separator " | " (spaces around it); list separator " / " (spaces around it), only in list fields
  - [[masc|fem]] forms are never split; a literal " | " anywhere, or " / " inside a list item, needs a raw line
  - defaults: explain = the finished sentence (fill, wbank, err, order, mc); recap = the last tell before the question;
    src = the last @src line; hint => guided
  - old <lesson> <id> | ...    reuses a published question unchanged, adding only cv, br, rc, hint, src
"""
import json, os, re, shlex, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pics  # noqa: E402

TOOLS = os.path.join(HERE, '..', 'engine', 'tools')

BUILTIN_DEFS = {
    'LOOK': '[[انْظُرْ|انْظُرِي]] إِلَى الصُّورَةِ',
    'READ_CHOOSE': '[[اقْرَأْ|اقْرَئِي]]، ثُمَّ [[اخْتَرِ|اخْتَارِي]] الْإِجَابَةَ',
    'READ_TF': '[[اقْرَأْ|اقْرَئِي]]: هَلِ الْجُمْلَةُ صَحِيحَةٌ؟',
    'READ_FILL': '[[اقْرَأْ|اقْرَئِي]]، ثُمَّ [[أَكْمِلِ|أَكْمِلِي]] الْفَرَاغَ',
    'REPLY': '[[اخْتَرِ|اخْتَارِي]] الرَّدَّ الْمُنَاسِبَ',
    'ORDER_SENT': '[[رَتِّبِ|رَتِّبِي]] الْكَلِمَاتِ لِتَكْوِينِ جُمْلَةٍ',
    'ORDER_LETTERS': '[[رَتِّبِ|رَتِّبِي]] الْحُرُوفَ لِتَكْوِينِ كَلِمَةٍ',
    'ORDER_DIALOGUE': '[[رَتِّبِ|رَتِّبِي]] الْحِوَارَ',
    'MATCH_MEANING': '[[صِلْ|صِلِي]] كُلَّ كَلِمَةٍ بِمَعْنَاهَا',
    'MATCH_QA': '[[صِلْ|صِلِي]] كُلَّ سُؤَالٍ بِجَوَابِهِ',
    'GRAMMAR_TF': 'هَلْ هَذِهِ الْجُمْلَةُ صَحِيحَةٌ لُغَوِيًّا؟',
}

TYPES = {'fill': 'fill_blank', 'mc': 'multiple_choice', 'tf': 'true_false', 'wbank': 'word_bank', 'me': 'word_bank',
         'err': 'find_error', 'order': 'order', 'letters': 'order', 'seq': 'sequence', 'sort': 'sort', 'match': 'matching',
         'listen': 'listen_choice', 'cls': 'classify', 'pic': 'picture_choice', 'num': 'number_input',
         'tell': 'tell', 'show': 'show'}
STEP_TYPES = ('tell', 'show')
PRODUCTION = ('word_bank', 'sequence', 'sort', 'order')

# short key -> JSON field
KEYS = {'ex': 'explain', 'br': 'bridge', 'hint': 'hint', 'rc': 'recap', 'src': 'src', 'cv': 'covers', 'img': 'svg',
        'ins': 'instruction', 'q': 'question', 'say': 'say', 'lang': 'lang', 'pas': 'passage', 'clock': 'clock',
        'pic': 'pic', 'speak': 'speak', 'given': 'given', 'x': 'extra', 'prompt': 'prompt', 'joiner': 'joiner',
        'count': 'count', 'pics': 'pics', 'kind': 'kind'}
FLAGS = {'personal': 'personal', 'hide': 'hideLabels', 'quran': 'quran', 'guided': 'guided'}
# position of optional fields after a question's core fields (keeps the key order of the model lesson)
KW_ORDER = ['question', 'joiner', 'prompt', 'personal', 'given', 'pics', 'count', 'clock', 'pic', 'passage', 'svg', 'kind',
            'quran', 'instruction', 'speak', 'say', 'lang', 'hideLabels', 'guided', 'hint', 'bridge', 'recap', 'covers']
OLD_ALLOWED = ('cv', 'br', 'rc', 'hint', 'src')


class HudError(Exception):
    pass


# ---------------------------------------------------------------- splitting
def split_outside(s, sep):
    """Split s on sep, never inside [[ ... ]]."""
    out, depth, i, start = [], 0, 0, 0
    while i < len(s):
        if s.startswith('[[', i):
            depth += 1; i += 2; continue
        if s.startswith(']]', i) and depth:
            depth -= 1; i += 2; continue
        if depth == 0 and s.startswith(sep, i):
            out.append(s[start:i]); i += len(sep); start = i; continue
        i += 1
    out.append(s[start:])
    return out


def fields(s):
    return [f.strip() for f in split_outside(s, ' | ')]


def items(s):
    return [x.strip() for x in split_outside(s, ' / ')]


KEY_RE = re.compile(r'^(\+?[a-z][a-z0-9_]*):(?:\s(.*))?$', re.S)


class Ctx(object):
    def __init__(self, path, prev=None):
        self.path = path
        self.defs = dict(BUILTIN_DEFS)
        self.people = {}
        self.imgs = {}
        self.img_meta = {}
        self.prev_path = prev
        self.prev = None
        self.course = None
        self.status = ''
        self.unit = None
        self.order = None
        self.inventory = []
        self.guide = []
        self.lessons = []
        self.lesson = None
        self.src = None
        self.last_tell = None
        self.meta = {'exercises': {}, 'guide_images': [], 'people_new': [], 'old': []}
        self.line_no = 0

    def err(self, msg):
        raise HudError('%s:%d: %s' % (os.path.basename(self.path), self.line_no, msg))

    # ---- values
    def text(self, v):
        v = v.strip()
        if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
            try:
                return json.loads(v)
            except ValueError as e:
                self.err('bad quoted value %s (%s)' % (v, e))

        def sub(m):
            if m.group(0) == '$$':
                return '$'
            name = m.group(1)
            if name not in self.defs:
                self.err('unknown macro $%s (define it with @def %s = ...)' % (name, name))
            return self.defs[name]
        return re.sub(r'\$\$|\$([A-Z][A-Z0-9_]*)', sub, v)

    def covers(self, v):
        return [t if t.startswith('p') else 'p' + t for t in v.split()]

    def parse_fields(self, segs):
        """-> (positional list, keyed dict, flags set), in written order."""
        pos, kv, flags = [], {}, []
        for s in segs:
            m = KEY_RE.match(s)
            if m:
                k = m.group(1)
                if k in kv:
                    self.err('field "%s:" given twice' % k)
                kv[k] = m.group(2) or ''
            elif s in FLAGS:
                flags.append(s)
            else:
                if kv or flags:
                    self.err('unkeyed field "%s" after keyed fields (options come right after the main text)' % s[:40])
                pos.append(s)
        return pos, kv, flags

    # ---- pictures
    def picture(self, value, where):
        value = value.strip()
        if value in self.imgs:
            return self.imgs[value], self.img_meta[value]
        if value.startswith('"<svg'):
            return self.text(value), {'template': 'raw', 'people': [], 'new': True, 'reason': 'raw svg'}
        return self.render(value, where)

    def render(self, call, where):
        lex = shlex.shlex(call, posix=True)
        lex.quotes = '"'
        lex.whitespace_split = True
        lex.commenters = ''
        try:
            toks = list(lex)
        except ValueError as e:
            self.err('picture "%s": %s' % (call, e))
        if not toks:
            self.err('empty picture in ' + where)
        name, rest = toks[0], toks[1:]
        if name not in pics.TEMPLATES:
            self.err('unknown picture "%s": not an @img name nor a template (%s)' % (name, ', '.join(sorted(pics.TEMPLATES))))
        _, npeople, takes_caps, composite = pics.TEMPLATES[name]
        people, caps, kw, i = [], [], {}, 0
        while i < len(rest):
            t = rest[i]
            if t.endswith(':') and len(t) > 1:
                if i + 1 >= len(rest):
                    self.err('picture "%s": no value after %s' % (call, t))
                kw[t[:-1]] = rest[i + 1]
                i += 2
                continue
            if t in pics.FLAGS:
                kw[t] = True
            elif npeople != 0 and t in self.people:
                people.append(self.people[t])
            elif takes_caps:
                caps.append(t)
            else:
                self.err('picture "%s": "%s" is not a defined person (@person)' % (call, t))
            i += 1
        try:
            out = pics.render(name, people, caps, kw)
        except (ValueError, KeyError) as e:
            self.err('picture "%s": %s' % (call, e))
        new_people = [p.id for p in people if p.id in self.meta['people_new']]
        meta = {'template': name, 'people': [p.id for p in people], 'call': call,
                'new': bool(composite or new_people),
                'reason': 'composite picture (%s)' % name if composite else ('new person: ' + ', '.join(new_people) if new_people else '')}
        return out, meta

    # ---- directives
    def directive(self, line, body):
        m = re.match(r'^@(\w+)\s*(.*)$', line)
        if not m:
            self.err('bad directive')
        d, rest = m.group(1), m.group(2).strip()
        if d == 'course':
            try:
                self.course = json.loads(rest)
            except ValueError as e:
                self.err('@course needs the JSON header from the subject file (%s)' % e)
        elif d == 'status':
            self.status = self.text(rest)
        elif d == 'prev':
            if not self.prev_path:
                self.prev_path = rest
        elif d == 'def':
            mm = re.match(r'^([A-Z][A-Z0-9_]*)\s*=\s*(.*)$', rest)
            if not mm:
                self.err('@def NAME = text  (NAME in CAPITALS)')
            self.defs[mm.group(1)] = self.text(mm.group(2))
        elif d == 'person':
            segs = fields(rest)
            pid = segs[0]
            f = {}
            for s in segs[1:]:
                km = KEY_RE.match(s)
                if km:
                    f[km.group(1)] = km.group(2) or ''
                else:
                    f[s] = True
            try:
                p = pics.Person(pid, f)
            except ValueError as e:
                self.err(str(e))
            if f.get('ok'):
                if f['ok'] != p.fingerprint():
                    self.err('person %s differs from the registry in 04-pictures.md (ok: %s, features give %s). '
                             'People keep the same features in every picture.' % (pid, f['ok'], p.fingerprint()))
            else:
                self.meta['people_new'].append(pid)
                self.meta.setdefault('people_fp', {})[pid] = p.fingerprint()
            self.people[pid] = p
        elif d == 'img':
            mm = re.match(r'^([A-Za-z0-9_]+)\s*=\s*(.+)$', rest)
            if not mm:
                self.err('@img name = template args')
            out, meta = self.render(mm.group(2), '@img ' + mm.group(1))
            meta['name'] = mm.group(1)
            self.imgs[mm.group(1)] = out
            self.img_meta[mm.group(1)] = meta
        elif d == 'unit':
            segs = fields(rest)
            pos, kv, flags = self.parse_fields(segs[1:])
            if self.unit is not None:
                self.err('one @unit per file')
            u = {'id': segs[0]}
            if 'label' in kv:
                u['label'] = self.text(kv.pop('label'))
            u['title'] = self.text(kv.pop('title', '') or (pos[0] if pos else ''))
            if not u['title']:
                self.err('@unit needs title:')
            self.order = int(kv.pop('order', '0') or 0)
            if not self.order:
                self.err('@unit needs order: (from the lesson map in the subject file)')
            sticker = {}
            if 'sticker' in kv:
                sticker['title'] = self.text(kv.pop('sticker'))
            if 'sticker_pic' in kv:
                sticker['pic'] = kv.pop('sticker_pic')
            if kv:
                self.err('unknown @unit field(s): ' + ', '.join(kv))
            self.unit, self.sticker = u, sticker
        elif d == 'lesson':
            segs = fields(rest)
            pos, kv, flags = self.parse_fields(segs[1:])
            title = self.text(kv.pop('title', '') or (pos[0] if pos else ''))
            if not title:
                self.err('@lesson <id> | <title>')
            les = {'id': segs[0], 'title': title, 'exercises': []}
            if 'src' in kv:
                les['src'] = self.text(kv.pop('src'))
            if kv:
                self.err('unknown @lesson field(s): ' + ', '.join(kv))
            self.lessons.append(les)
            self.lesson, self.src, self.last_tell = les, None, None
        elif d == 'src':
            self.src = self.text(rest) if rest else None
        else:
            self.err('unknown directive @%s' % d)
        if body and d not in ():
            self.err('@%s takes no indented lines' % d)

    # ---- blocks
    def block_inv(self, body):
        for ln, line in body:
            self.line_no = ln
            if line.startswith('raw '):
                self.inventory.append(self.raw(line[4:]))
                continue
            segs = fields(line)
            head = segs[0].split(None, 1)
            if len(head) < 2:
                self.err('inventory line: <id> <text from the book>')
            item = {'id': head[0] if head[0].startswith('p') else 'p' + head[0], 'text': head[1]}
            pos, kv, flags = self.parse_fields(segs[1:])
            for k in ('present', 'excluded'):
                if k in kv:
                    item[k] = self.text(kv.pop(k))
            if kv or pos or flags:
                self.err('inventory fields are present: or excluded: only')
            self.inventory.append(item)

    def pairs(self, s):
        out = []
        for it in items(s):
            if ' => ' in it:
                a, b = it.split(' => ', 1)
                out.append([self.text(a), self.text(b)])
            else:
                out.append(self.text(it))
        return out

    def block_guide(self, body):
        for ln, line in body:
            self.line_no = ln
            if line.startswith('raw '):
                self.guide.append(self.raw(line[4:]))
                continue
            m = KEY_RE.match(fields(line)[0])
            if not m:
                self.err('guide line: h: / p: / txt: / w: / eg: / tip: / img: (or raw {...})')
            k, v = m.group(1), m.group(2) or ''
            if k in ('h', 'p', 'tip'):
                self.guide.append({k: self.text(v)})
            elif k == 'txt':
                self.guide.append(self.text(v))
            elif k == 'w':
                self.guide.append({'words': self.pairs(v)})
            elif k == 'eg':
                self.guide.append({'ex': self.pairs(v)})
            elif k == 'img':
                segs = fields(line)
                svg_, meta = self.picture(segs[0][len('img: '):], 'guide')
                blk = {'svg': svg_}
                pos, kv, flags = self.parse_fields(segs[1:])
                if 'cap' in kv:
                    blk['cap'] = self.text(kv.pop('cap'))
                self.guide.append(blk)
                self.meta['guide_images'].append(meta)
            else:
                self.err('unknown guide line "%s:"' % k)

    def raw(self, s):
        try:
            return json.loads(s)
        except ValueError as e:
            self.err('raw JSON: %s' % e)

    # ---- exercises
    def finish(self, ex, kv, flags, extra_fields, typ, is_old=False):
        """Adds optional fields in KW_ORDER, then src."""
        opt = dict(getattr(self, '_opt', {}))
        self._opt = {}
        for k, v in kv.items():
            if k.startswith('+'):
                continue
            if k not in KEYS:
                self.err('unknown field "%s:"' % k)
            f = KEYS[k]
            if f == 'explain':
                if typ in STEP_TYPES:
                    self.err('tell/show take no ex:')
                continue
            if f == 'covers':
                opt[f] = self.covers(v)
            elif f == 'svg':
                svg_, meta = self.picture(v, ex.get('id', '?'))
                opt[f] = svg_
                self._img = meta
            elif f == 'given':
                opt[f] = int(v)
            elif f == 'extra' or f == 'pics':
                opt[f] = [self.text(x) for x in items(v)]
            elif f == 'count':
                parts = v.split()
                opt[f] = {'pic': parts[0], 'n': int(parts[1])}
            elif f == 'src':
                continue
            else:
                opt[f] = self.text(v)
        for fl in flags:
            opt[FLAGS[fl]] = True
        if 'hint' in opt:
            opt['guided'] = True
        if typ not in STEP_TYPES and 'recap' not in opt and 'recap' not in ex and self.last_tell:
            opt['recap'] = self.last_tell
        for k in KW_ORDER:
            if k in opt:
                if k in ex and not is_old:
                    self.err('%s: "%s" is already set by the main text' % (ex.get('id'), k))
                ex[k] = opt.pop(k)
        if opt:
            self.err('field(s) not valid here: ' + ', '.join(opt))
        for k, v in extra_fields:
            try:
                ex[k[1:]] = json.loads(v)
            except ValueError as e:
                self.err('+%s needs a JSON value (%s)' % (k[1:], e))
        src = self.text(kv['src']) if 'src' in kv else (None if (is_old and 'src' in ex) else self.src)
        if src:
            ex['src'] = src
        return ex

    def exercise(self, line, body):
        if self.lesson is None:
            self.err('a question before any @lesson line')
        self._img = None
        self._opt = {}
        if line.startswith('raw '):
            ex = self.raw(line[4:])
            if 'id' not in ex or 'type' not in ex:
                self.err('raw question needs "id" and "type"')
            self.add(ex, {'template': 'raw', 'new': True, 'reason': 'raw question'} if 'svg' in ex else None, raw=True)
            return
        m = re.match(r'^old\s+(\S+)\s+(\S+)\s*(.*)$', line)
        if m:
            return self.old(m.group(1), m.group(2), m.group(3))
        m = re.match(r'^([A-Za-z][A-Za-z0-9_-]*)\s+([a-z]+):(?:\s(.*))?$', line)
        if not m:
            self.err('question line: <id> <type>: <text> | ...   (or raw {...} / old <lesson> <id>)')
        qid, short, rest = m.group(1), m.group(2), m.group(3) or ''
        if short not in TYPES:
            self.err('unknown type "%s" (%s)' % (short, ', '.join(sorted(TYPES))))
        typ = TYPES[short]
        segs = fields(rest)
        main, segs = segs[0], segs[1:]
        pos, kv, flags = self.parse_fields(segs)
        extra_fields = [(k, v) for k, v in kv.items() if k.startswith('+')]
        if typ in STEP_TYPES:
            ex = self.step(qid, typ, main, pos, kv, flags, body)
        else:
            if body:
                self.err('only tell and show take indented lines')
            ex = self.question(qid, short, typ, main, pos, kv)
        ex = self.finish(ex, kv, flags, extra_fields, typ)
        if typ == 'tell':
            self.last_tell = qid
        self.add(ex, self._img)

    def add(self, ex, img, raw=False, old=False):
        if any(e['id'] == ex['id'] for e in self.lesson['exercises']):
            self.err('id %s used twice in lesson %s' % (ex['id'], self.lesson['id']))
        if raw and ex['type'] == 'tell':
            self.last_tell = ex['id']
        self.lesson['exercises'].append(ex)
        self.meta['exercises'][(self.lesson['id'], ex['id'])] = {'img': img, 'raw': raw, 'old': old, 'line': self.line_no}

    def step(self, sid, typ, title, pos, kv, flags, body):
        if pos:
            self.err('%s: unexpected field "%s"' % (typ, pos[0]))
        ex = {'id': sid, 'type': typ, 'title': self.text(title)}
        text, table, examples, steps, warn = None, [], [], [], {}
        for ln, line in body:
            self.line_no = ln
            m = KEY_RE.match(line)
            if not m or m.group(1) not in ('row', 'eg', 'step', 'ok', 'no', 'note'):
                if text is not None:
                    self.err('%s: one text line only (rows use row:, examples eg:, steps step:)' % sid)
                text = self.text(line)
                continue
            k, v = m.group(1), m.group(2) or ''
            if k in ('row', 'eg', 'step'):
                if ' => ' not in v:
                    self.err('%s: "%s:" needs "English => Arabic"' % (sid, k))
                a, b = v.split(' => ', 1)
                {'row': table, 'eg': examples, 'step': steps}[k].append([self.text(a), self.text(b)])
            else:
                warn[{'ok': 'right', 'no': 'wrong', 'note': 'note'}[k]] = self.text(v)
        if warn and ('right' not in warn or 'wrong' not in warn):
            self.err('%s: a warning needs both ok: and no:' % sid)
        if typ == 'tell':
            if steps:
                self.err('tell takes no step: lines')
            if text:
                ex['text'] = text
            if table:
                ex['table'] = table
            if examples:
                ex['examples'] = examples
        else:
            if text or table or examples:
                self.err('show takes step: lines (and ok:/no:/note:) only')
            if not 3 <= len(steps) <= 5:
                self.err('show: a worked example has 3-5 steps')
            ex['steps'] = steps
        if warn:
            ex['warn'] = {k: warn[k] for k in ('right', 'wrong', 'note') if k in warn}
        return ex

    def question(self, qid, short, typ, main, pos, kv):
        T = self.text
        ex = {'id': qid, 'type': typ}
        self._opt = {}
        explain = T(kv['ex']) if 'ex' in kv else None
        if short in ('fill', 'mc', 'listen'):
            if not pos:
                self.err('%s: the options come right after the text, correct one first' % qid)
            opts = [T(o) for o in items(pos[0])]
            if short == 'fill':
                s = T(main)
                if s.count('___') != 1:
                    self.err('%s: the sentence needs exactly one ___' % qid)
                ex.update(sentence=s, options=opts, answer=opts[0])
                default = s.replace('___', opts[0])
            elif short == 'mc':
                ex.update(question=T(main), options=opts, answer=0)
                default = opts[0]
            else:
                ex.update(say=T(main), lang=kv.pop('lang', 'en'), options=opts, answer=0)
                default = None
        elif short == 'tf':
            if not pos or pos[0] not in ('true', 'false'):
                self.err('%s: tf: <statement> | true|false' % qid)
            ex.update(statement=T(main), answer=pos[0] == 'true')
            default = None
        elif short in ('wbank', 'me'):
            ans = []
            for w in T(main).split():
                if w.startswith('{') and w.endswith('}') and '/' in w:
                    if short != 'me':
                        self.err('%s: alternatives {a/b} are for personal sentences (me:) only' % qid)
                    ans.append(w[1:-1].split('/'))
                else:
                    ans.append(w)
            ex['answer'] = ans
            if 'x' in kv:
                ex['extra'] = [T(x) for x in items(kv.pop('x'))]
            default = ' '.join(ans) if short == 'wbank' else None
            if short == 'me':
                self._opt['personal'] = True
        elif short == 'err':
            mm = re.match(r'^(.*?)\s=>\s(.+)$', main)
            if not mm:
                self.err('%s: err: <sentence with *wrong* word> => <correction>' % qid)
            words = T(mm.group(1)).split()
            marked = [i for i, w in enumerate(words) if len(w) > 2 and w.startswith('*') and w.endswith('*')]
            if len(marked) != 1:
                self.err('%s: mark exactly one wrong word as *word*' % qid)
            i = marked[0]
            words[i] = words[i][1:-1]
            corr = T(mm.group(2))
            ex.update(words=words, errorIndex=i, correction=corr)
            fixed = list(words); fixed[i] = corr
            default = ' '.join(fixed)
        elif short in ('order', 'letters'):
            its = [T(x) for x in (items(main) if short == 'order' else main.split())]
            ex['items'] = its
            joiner = T(kv.pop('joiner')) if 'joiner' in kv else (' ' if short == 'order' else '')
            self._opt['joiner'] = joiner
            prompt = T(kv['prompt']) if 'prompt' in kv else None
            default = prompt.replace('___', joiner.join(its)) if prompt and '___' in prompt else joiner.join(its)
        elif short == 'seq':
            lines = []
            for it in items(main):
                if ': ' not in it:
                    self.err('%s: each line is "Speaker: text"' % qid)
                sp, tx = it.split(': ', 1)
                lines.append({'speaker': T(sp), 'text': T(tx)})
            ex['lines'] = lines
            if 'given' in kv:
                ex['given'] = int(kv.pop('given'))
            default = None
        elif short == 'sort':
            bins = [T(b) for b in items(main)]
            if len(pos) != len(bins):
                self.err('%s: sort: <bin 1> / <bin 2> | <items of bin 1> | <items of bin 2>' % qid)
            ex['bins'] = bins
            ex['items'] = [{'text': T(t), 'bin': b} for b, grp in zip(bins, pos) for t in items(grp)]
            default = None
        elif short == 'match':
            prs = []
            for it in items(main):
                if ' => ' not in it:
                    self.err('%s: match: a => b / c => d' % qid)
                a, b = it.split(' => ', 1)
                prs.append([T(a), T(b)])
            ex['pairs'] = prs
            default = None
        elif short == 'cls':
            cats = items(pos[0]) if pos else []
            star = [c for c in cats if c.startswith('*')]
            if len(star) != 1:
                self.err('%s: cls: <item> | a / *correct / c' % qid)
            cats = [T(c.lstrip('*')) for c in cats]
            ex.update(item=T(main), categories=cats, answer=T(star[0][1:]))
            default = None
        elif short == 'pic':
            opts = []
            for o in items(pos[0]) if pos else []:
                pn, _, lab = o.partition('=')
                opts.append({'pic': pn.strip(), 'label': T(lab) if lab else pn.strip()})
            if main.strip():
                ex['question'] = T(main)
            ex.update(options=opts, answer=0)
            default = None
        elif short == 'num':
            if not pos:
                self.err('%s: num: <question> | <answer>' % qid)
            ex.update(question=T(main))
            if 'count' in kv:
                parts = kv.pop('count').split()
                ex['count'] = {'pic': parts[0], 'n': int(parts[1])}
            ex['answer'] = int(pos[0])
            default = None
        else:
            self.err('unsupported type ' + short)
        if explain is None and default is not None:
            explain = default
        if explain is not None:
            ex['explain'] = explain
        return ex

    def old(self, lid, eid, rest):
        if self.prev is None:
            self.load_prev()
        if lid != self.lesson['id']:
            self.err('published question %s %s must stay in lesson %s (progress is kept by lesson id + question id); '
                     'put this line under @lesson %s' % (lid, eid, lid, lid))
        found = None
        for x in self.prev['units']:
            for les in x['unit']['lessons']:
                if les['id'] == lid:
                    for e in les['exercises']:
                        if e['id'] == eid:
                            found = e
        if found is None:
            self.err('no question %s in lesson %s of %s' % (eid, lid, os.path.basename(self.prev_path)))
        ex = json.loads(json.dumps(found, ensure_ascii=False))
        segs = fields(rest.lstrip('|').strip()) if rest.strip() else []
        pos, kv, flags = self.parse_fields(segs)
        bad = [k for k in kv if k not in OLD_ALLOWED] + list(flags) + pos
        if bad:
            self.err('old %s %s: only %s may be added to a published question (got: %s)' % (
                lid, eid, ', '.join(x + ':' for x in OLD_ALLOWED), ', '.join(bad)))
        ex = self.finish(ex, kv, [], [], ex['type'], is_old=True)
        self.meta['old'].append((lid, eid))
        self.add(ex, None, old=True)
        if ex['type'] == 'tell':
            self.last_tell = eid

    def load_prev(self):
        if not self.prev_path:
            self.err('old lines need the current course file: --prev <file> or @prev <file>')
        cands = [self.prev_path, os.path.join(os.path.dirname(self.path), self.prev_path),
                 os.path.join('/mnt/user-data/uploads', os.path.basename(self.prev_path))]
        for c in cands:
            if os.path.exists(c):
                self.prev_path = c
                break
        else:
            self.err('course file not found: %s (ask the user to attach it: Parent panel > Subjects > download its file)' % self.prev_path)
        with open(self.prev_path, encoding='utf-8') as f:
            self.prev = json.load(f)


def _parse(ctx, text):
    lines = text.split('\n')
    stmts, cur = [], None
    for n, raw in enumerate(lines, 1):
        line = raw.rstrip()
        if not line.strip() or line.startswith('#'):
            continue
        if line.startswith(' ') or line.startswith('\t'):
            if cur is None:
                raise HudError('%s:%d: indented line with nothing above it' % (os.path.basename(ctx.path), n))
            cur[2].append((n, line.strip()))
        else:
            cur = (n, line, [])
            stmts.append(cur)
    for n, line, body in stmts:
        ctx.line_no = n
        if line.startswith('@'):
            ctx.directive(line, body)
        elif line in ('inv:', 'guide:'):
            (ctx.block_inv if line == 'inv:' else ctx.block_guide)(body)
        else:
            ctx.exercise(line, body)


def convert(path, prev=None):
    """-> (package dict, meta). meta lists pictures, new people and reused questions for check.py."""
    ctx = Ctx(path, prev)
    with open(path, encoding='utf-8') as f:
        text = f.read()
    _parse(ctx, text)
    if not ctx.course:
        raise HudError('missing @course line')
    if not ctx.unit:
        raise HudError('missing @unit line')
    unit = dict(ctx.unit)
    if ctx.guide:
        unit['guide'] = ctx.guide
    if ctx.sticker:
        unit['sticker'] = ctx.sticker
    if ctx.inventory:
        unit['inventory'] = ctx.inventory
    unit['lessons'] = ctx.lessons
    ordered = {k: unit[k] for k in ('id', 'label', 'title', 'guide', 'sticker', 'inventory', 'lessons') if k in unit}
    pkg = {'hudhud': 'units/1', 'course': ctx.course, 'notes': {'status': ctx.status}, 'units': [{'order': ctx.order, 'unit': ordered}]}
    ctx.meta['prev'] = ctx.prev_path if ctx.prev is not None else None
    ctx.meta['course'] = ctx.course['id']
    ctx.meta['unit'] = unit['id']
    return pkg, ctx.meta


def stats(pkg):
    out = []
    for x in pkg['units']:
        for les in x['unit']['lessons']:
            exs = les['exercises']
            scored = [e for e in exs if e['type'] not in STEP_TYPES]
            prod = [e for e in scored if e['type'] in PRODUCTION]
            guided = [e for e in scored if e.get('guided')]
            out.append({'lesson': les['id'], 'steps': len(exs) - len(scored), 'scored': len(scored), 'guided': len(guided),
                        'independent': len(scored) - len(guided),
                        'production': round(100.0 * len(prod) / len(scored)) if scored else 0,
                        'pictures': sum(1 for e in exs if 'svg' in e)})
    return out


def save(pkg, path):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(pkg, f, ensure_ascii=False, separators=(',', ':'))
    return path


def scoped_compare(prev_path, new_path):
    """compare_packages.js on the units this file carries: every published question of those units must survive unchanged."""
    with open(prev_path, encoding='utf-8') as f:
        prev = json.load(f)
    with open(new_path, encoding='utf-8') as f:
        new = json.load(f)
    ids = {x['unit']['id'] for x in new['units']}
    scoped = dict(prev, units=[x for x in prev['units'] if x['unit']['id'] in ids])
    tmp = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8')
    json.dump(scoped, tmp, ensure_ascii=False)
    tmp.close()
    r = subprocess.run(['node', os.path.join(TOOLS, 'compare_packages.js'), tmp.name, new_path], capture_output=True, text=True)
    os.unlink(tmp.name)
    return r.returncode == 0, (r.stdout + r.stderr).strip()


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description='compact lesson (.hud) -> Hudhud unit file')
    ap.add_argument('hud')
    ap.add_argument('-o', '--out')
    ap.add_argument('--prev')
    a = ap.parse_args(argv)
    try:
        pkg, meta = convert(a.hud, a.prev)
    except HudError as e:
        print('❌ ' + str(e))
        return 1
    out = a.out or os.path.join('deliver', '%s-%s.hudhud.json' % (meta['course'], meta['unit']))
    save(pkg, out)
    print('✅ wrote ' + out)
    for s in stats(pkg):
        print('   %(lesson)s: %(steps)d steps, %(scored)d questions (%(guided)d guided, %(independent)d independent), '
              'production %(production)d%%, %(pictures)d pictures' % s)
    if meta['prev']:
        ok, msg = scoped_compare(meta['prev'], out)
        print(('   ' if ok else '❌ ') + msg)
        if not ok:
            return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
