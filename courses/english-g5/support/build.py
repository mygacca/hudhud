#!/usr/bin/env python3
"""Build english-g5 with its support layer (engine 3.3: support mode per child) from the english-g5 course without the layer.
usage: build.py BASE.json OUT.json [--units u1,u2] [--need]
Data: support/data/*.txt (dictionary, glossary, per-lesson edits); compact.json (help level per screen, for screen fit)."""
import json, re, sys, glob, copy, os

HERE = os.path.dirname(os.path.abspath(__file__))
STEP = ('tell', 'show')
AR = re.compile(r'[؀-ۿ]')

def norm(s):
    return re.sub(r'\s+', ' ', str(s).replace('**', '')).strip()

# ------------------------------------------------------------ data
D = {}            # english -> arabic
GL = []           # (unit, [forms], ar, pron)
ED = {}           # (lesson, id) -> dict of fields
LW = {}           # lesson -> explicit card word list
TELL = {}
PRON = {}       # words-card cell -> pronunciation         # (lesson, id) -> {'text':..., 'eg':[...], 'pron':{}}

def load():
    for f in sorted(glob.glob(os.path.join(HERE, 'data', '*.txt'))):
        unit = os.path.basename(f)[:-4]
        sec = None; cur = None
        for ln in open(f, encoding='utf-8'):
            ln = ln.rstrip('\n')
            if not ln.strip() or ln.lstrip().startswith('#'):
                continue
            if ln.startswith('@dict'):
                sec = 'dict'; continue
            if ln.startswith('@gloss'):
                sec = 'gloss'; continue
            if ln.startswith('@pron'):
                sec = 'pron'; continue
            if ln.startswith('@lesson'):
                sec = 'lesson'; lesson = ln.split()[1]; continue
            if ln.startswith('@q '):
                p = ln.split()
                cur = ED.setdefault((lesson, p[1]), {})
                for flag in p[2:]:
                    cur[flag] = True
                sec = 'q'; continue
            if ln.startswith('@tell '):
                cur = {'eg': [], 'pron': {}, 'row': []}
                for tid in ln.split()[1:]:
                    key = tuple(tid.split('/')) if '/' in tid else (lesson, tid)
                    TELL[key] = cur
                sec = 'tell'; continue
            if sec == 'dict':
                en, ar = ln.split(' => ', 1)
                D[norm(en)] = ar.strip()
            elif sec == 'pron':
                en, pr = ln.split(' = ', 1)
                PRON[norm(en).lower()] = pr.strip()
            elif sec == 'gloss':
                parts = [x.strip() for x in re.split(r'\s\|\s', ln)]
                forms, ar = parts[0], parts[1]
                pron = parts[2] if len(parts) > 2 else '-'
                GL.append((unit, [x.strip() for x in forms.split('/')], ar, pron))
            elif sec == 'lesson':
                k, v = ln.split(':', 1)
                if k.strip() == 'words':
                    LW[lesson] = [x.strip() for x in v.split(',') if x.strip()]
            elif sec == 'q':
                k, v = ln.split(':', 1)
                cur[k.strip()] = v.strip()
            elif sec == 'tell':
                k, v = ln.split(':', 1); k = k.strip(); v = v.strip()
                if k == '+eg':
                    en, ar = v.split(' => ', 1); cur['eg'].append([en.strip(), ar.strip()])
                elif k == 'fixeg':
                    en, ar = v.split(' => ', 1); cur.setdefault('fixeg', {})[norm(en)] = ar.strip()
                elif k == 'set':
                    en, ar = v.split(' => ', 1); cur.setdefault('set', {})[norm(en)] = ar.strip()
                elif k == '+row':
                    en, ar = v.split(' => ', 1); cur['row'].append([en.strip(), ar.strip()])
                elif k == 'pron':
                    en, pr = v.split(' = ', 1); cur['pron'][norm(en)] = pr.strip()
                else:
                    cur[k] = v

COMPACT = json.load(open(os.path.join(HERE, 'compact.json'))) if os.path.exists(os.path.join(HERE, 'compact.json')) else {}
MISSING = []
SHOWN = set()
D2 = {}
def key2(s):
    return re.sub(r'[.?!]+$', '', norm(s)).lower()

def tr(en, where=''):
    k = norm(en)
    if k in D:
        return None if D[k] == '-' else D[k].lstrip('!')
    if not D2:
        for kk, vv in D.items(): D2[key2(kk)] = vv
    if key2(k) in D2:
        return None if D2[key2(k)] == '-' else D2[key2(k)].lstrip('!')
    MISSING.append((where, k))
    return None

# ------------------------------------------------------------ text helpers
def X(n):
    return {1: 'كَلِمَةٌ زَائِدَةٌ', 2: 'كَلِمَتَانِ زَائِدَتَانِ', 3: 'ثَلَاثُ كَلِمَاتٍ زَائِدَةٍ'}[n]

def q(s):
    return '«' + s.rstrip('.') + '»'

PRON_SEP = ' · تُلْفَظُ: '

def gloss_index(upto_units):
    out = []
    for unit, forms, ar, pron in GL:
        for fm in forms:
            out.append((fm, ar, pron, unit))
    out.sort(key=lambda x: -len(x[0]))
    return out

def find_glosses(text, avoid, gidx, limit=3):
    text = norm(text)
    found = []; taken = []
    av = ' '.join(norm(a).lower() for a in avoid)
    for fm, ar, pron, unit in gidx:
        for m in re.finditer(r'(?<![A-Za-z\'])' + re.escape(fm) + r'(?![A-Za-z])', text, re.I):
            a, b = m.span()
            if any(not (b <= x or a >= y) for x, y in taken):
                continue
            if re.search(r'(?<![a-z])' + re.escape(fm.lower()) + r'(?![a-z])', av):
                continue
            taken.append((a, b)); found.append((a, m.group(0), ar))
            break
    found.sort()
    seen = set(); res = []
    for _, w, ar in found:
        if ar in seen: continue
        seen.add(ar); res.append('%s = %s' % (w, ar))
    return res[:limit]

def gl_str(gs):
    return ('كَلِمَاتٌ: ' + '، '.join(gs)) if gs else ''

def join(*parts):
    return ' '.join(p for p in parts if p)

def passage_meaning(ex, where):
    pas = ex.get('passage')
    if not pas: return ''
    out = []
    for line in pas.split('\n'):
        line = norm(line.replace('…', ' '))
        if not line: continue
        t = D.get(line)
        if t is None:
            # sentence by sentence
            parts = re.findall(r'[^.?!]+[.?!]?', re.sub(r'^\w+: ', '', line))
            ts = []
            lab = re.match(r'^(\w+): ', line)
            for p in parts:
                p = norm(p)
                if not p: continue
                tp = tr(p, where + ' passage')
                if tp: ts.append(tp)
            t = ' '.join(ts)
            if lab:
                lt = tr(lab.group(1), where + ' passage label')
                t = (lt or lab.group(1)) + ': ' + t
        out.append(t)
    return 'مَعْنَى النَّصِّ: ' + ' / '.join(out)

def is_en(s):
    return s and not AR.search(s)

def sentence_of(ex):
    t = ex['type']
    if t == 'word_bank':
        return ' '.join(w if isinstance(w, str) else '___' for w in ex['answer'])
    if t == 'find_error':
        w = list(ex['words']); w[ex['errorIndex']] = ex['correction']; return ' '.join(w)
    if t == 'order':
        return (ex.get('joiner', ' ') or '').join(ex['items'])
    return None

# ------------------------------------------------------------ per-question transform
def transform_q(ex, L, gidx, tested):
    les = L['id']; where = '%s %s' % (les, ex['id'])
    ed = ED.get((les, ex['id']), {})
    t = ex['type']; oi = ex.get('instruction', ''); ob = ex.get('bridge', '')
    listening = oi.startswith('[[اسْتَمِعْ')
    ins = ''; pre = []; extra_i = ''
    pm = passage_meaning(ex, where)
    if pm: pre.append(pm)
    if t == 'fill_blank':
        ins = '[[اخْتَرِ|اخْتَارِي]] الْكَلِمَةَ الَّتِي تَمْلَأُ الْفَرَاغَ.'
        if 'noi' not in ed:
            extra_i = gl_str(find_glosses(ex['sentence'], ex['options'], gidx))
        m = tr(ex['sentence'], where)
        if m: pre.append('مَعْنَى الْجُمْلَةِ: ' + m)
    elif t in ('multiple_choice', 'listen_choice'):
        qq = ex.get('question', '')
        if t == 'listen_choice':
            ins = '[[اسْتَمِعْ|اسْتَمِعِي]] جَيِّدًا، ثُمَّ [[اخْتَرِ|اخْتَارِي]] الْجَوَابَ.'
        elif oi:
            ins = '[[اخْتَرِ|اخْتَارِي]] الرَّدَّ الصَّحِيحَ عَلَى السُّؤَالِ.'
        else:
            ins = '[[اخْتَرِ|اخْتَارِي]] الْجَوَابَ الصَّحِيحَ.'
        if is_en(qq):
            m = tr(qq, where)
            if m and D.get(norm(qq), '').startswith('!'):
                ins = m; m = None
            if m:
                if 'noi' in ed: pre.append('مَعْنَى السُّؤَالِ: ' + m)
                else: extra_i = 'مَعْنَى السُّؤَالِ: ' + m
    elif t == 'true_false':
        ins = '[[اقْرَأِ|اقْرَئِي]] الْجُمْلَةَ، ثُمَّ [[قَرِّرْ|قَرِّرِي]]: صَحِيحَةٌ أَمْ خَطَأٌ؟'
        if 'noi' not in ed:
            extra_i = gl_str(find_glosses(ex['statement'], [], gidx))
        m = tr(ex['statement'], where)
        if m: pre.append('مَعْنَى الْجُمْلَةِ: ' + m)
    elif t == 'find_error':
        ins = 'فِي الْجُمْلَةِ كَلِمَةٌ وَاحِدَةٌ خَاطِئَةٌ: [[اضْغَطْ|اضْغَطِي]] عَلَيْهَا.'
        m = tr(sentence_of(ex), where)
        if m:
            if 'noi' in ed: pre.append('الْمَعْنَى الْمَقْصُودُ: ' + m)
            else: extra_i = 'الْمَعْنَى الْمَقْصُودُ: ' + m
    elif t == 'word_bank':
        n = len(ex.get('extra', []))
        if ex.get('personal'):
            ins = '[[اكْتُبْ عَنْ نَفْسِكَ|اكْتُبِي عَنْ نَفْسِكِ]]: [[اضْغَطِ|اضْغَطِي]] الْبِطَاقَاتِ بِالتَّرْتِيبِ' + ('، وَبَيْنَهَا ' + X(n) if n else '') + '.'
        elif listening:
            ins = oi
            m = tr(sentence_of(ex), where)
            if m: pre.append('مَعْنَى الْجُمْلَةِ: ' + m)
        elif ex.get('passage') and 'I' not in ed:
            m = tr(sentence_of(ex), where) if 'noi' not in ed else None
            if m: pre.append('مَعْنَى الْجُمْلَةِ الْمَطْلُوبَةِ: ' + q(m) + '.')
            ins = '[[ابْنِ|ابْنِي]] جُمْلَةً عَنِ النَّصِّ' + ('، وَبَيْنَ الْبِطَاقَاتِ ' + X(n) if n else '') + '.'
        else:
            m = tr(sentence_of(ex), where) if 'noi' not in ed else None
            if m:
                ins = '[[ابْنِ|ابْنِي]] بِالْإِنْكِلِيزِيَّةِ: ' + q(m) + ('، وَبَيْنَ الْبِطَاقَاتِ ' + X(n) if n else '') + '.'
            else:
                ins = '[[ابْنِ|ابْنِي]] الْجُمْلَةَ' + ('، وَبَيْنَ الْبِطَاقَاتِ ' + X(n) if n else '') + '.'
    elif t == 'order':
        if listening:
            ins = oi
            m = tr(sentence_of(ex), where)
            if m: pre.append('مَعْنَى الْجُمْلَةِ: ' + m)
        elif ex.get('joiner', ' ') == '':
            ins = '[[اضْغَطِ|اضْغَطِي]] الْقِطَعَ بِالتَّرْتِيبِ لِتَكْتُبَ الْكَلِمَةَ النَّاقِصَةَ.'.replace('لِتَكْتُبَ', '[[لِتَكْتُبَ|لِتَكْتُبِي]]')
            if ex.get('prompt'):
                m = tr(ex['prompt'], where)
                if m: extra_i = 'الْجُمْلَةُ: ' + q(m)
        else:
            ins = '[[رَتِّبِ|رَتِّبِي]] الْبِطَاقَاتِ بِالتَّرْتِيبِ الصَّحِيحِ.'
            if ex.get('prompt'):
                m = tr(ex['prompt'], where)
                if m: extra_i = 'الْجُمْلَةُ: ' + q(m)
    elif t == 'matching':
        ins = oi or '[[صِلْ|صِلِي]] كُلَّ بِطَاقَةٍ بِمَا يُنَاسِبُهَا.'
        ins = ins.rstrip('.') + ': [[اضْغَطْ|اضْغَطِي]] بِطَاقَةً، ثُمَّ مَا يُنَاسِبُهَا.'
    elif t == 'sort':
        ins = '[[ضَعْ|ضَعِي]] كُلَّ بِطَاقَةٍ فِي صُنْدُوقِهَا: [[اضْغَطِ|اضْغَطِي]] الْبِطَاقَةَ، ثُمَّ الصُّنْدُوقَ.'
    elif t == 'sequence':
        ins = '[[رَتِّبْ|رَتِّبِي]] أَسْطُرَ الْحِوَارِ: [[اضْغَطْهَا|اضْغَطِيهَا]] بِالتَّرْتِيبِ.'
        ms = []
        for ln in ex['lines']:
            m = tr(ln['text'], where)
            if m: ms.append(m)
        if ms: pre.append('مَعْنَى الْحِوَارِ: ' + ' / '.join(ms))
    # overrides
    if 'I' in ed: ins = ed['I']
    if 'i' in ed: extra_i = ed['i'] if ed['i'] != '-' else ''
    if 'p' in ed: pre = [x for x in pre if not x.startswith('مَعْنَى النَّصِّ')]; pre.insert(0, 'مَعْنَى النَّصِّ: ' + ed['p'])
    if 'b' in ed: pre.append(ed['b'])
    if 'nob' in ed: pre = []
    lvl = COMPACT.get('%s/%s' % (les, ex['id']), 0)
    if (ex.get('passage') or ex.get('clock') or ex.get('svg') or ex.get('pic')) and lvl < 1: lvl = 1
    if lvl >= 1 and extra_i and 'keepi' not in ed:
        pre.insert(0, extra_i); extra_i = ''
    if lvl >= 3:
        ins = oi or ''
    ex['instruction'] = join(ins, extra_i)
    if not ex['instruction']: del ex['instruction']
    prefix = ' '.join(x.rstrip('.') + '.' if not x.endswith(('.', '؟', '!', '»')) else x for x in pre)
    newb = join(prefix, ob)
    if 'B' in ed: newb = ed['B']
    if newb: ex['bridge'] = newb
    # guided
    hp = '' if lvl >= 1 else prefix
    if ex.get('guided'):
        ex['hint'] = join(hp, ex.get('hint', ''))
    if 'G' in ed and not tested:
        ex['guided'] = True
        ex['hint'] = join(hp, ed.get('h', ob))
    if 'h' in ed and ex.get('guided') and 'G' not in ed:
        ex['hint'] = join(hp, ed['h'])
    # explain
    e = ex.get('explain')
    if 'E' in ed:
        ex['explain'] = ed['E']
    else:
        m = None
        if 'e' in ed: m = ed['e']
        elif e and is_en(e): m = tr(e, where + ' explain')
        if m and e and is_en(e):
            ex['explain'] = e + ' · مَعْنَاهَا: ' + m
        elif m and not e:
            ex['explain'] = m

def pron_cell(ar, pr):
    return ar   # no Arabic-letter pronunciation (user's decision): the engine voice reads the word

def auto_guided(L):
    """Two guided questions per concept (the existing one + the next), keeping 9+ independent questions."""
    les = L['id']
    if les.endswith(('lt', 'lr')): return
    if any(k[0] == les and ('G' in v or 'noauto' in v) for k, v in ED.items()): return
    scored = [e for e in L['exercises'] if e['type'] not in STEP]
    indep = sum(1 for e in scored if not e.get('guided'))
    concepts = []; cur = None
    for e in L['exercises']:
        if e['type'] == 'tell':
            cur = []; concepts.append(cur); continue
        if e['type'] == 'show' or cur is None: continue
        cur.append(e)
    for qs in concepts:
        have = sum(1 for e in qs if e.get('guided'))
        for e in qs:
            if have >= 2 or indep <= 9: break
            if e.get('guided') or e['type'] in ('matching', 'sort', 'sequence') or e.get('passage') or e.get('personal') or not e.get('bridge') \
                    or e.get('clock') or e.get('svg') or e.get('pic'):
                continue
            if (e.get('instruction') or '').startswith('[[اسْتَمِعْ'): continue
            if COMPACT.get('%s/%s' % (les, e['id']), 0) >= 2: continue
            ED.setdefault((les, e['id']), {})['G'] = True
            have += 1; indep -= 1

def transform_lesson(L, uid, gidx, unit_gloss):
    tested = L['id'].endswith(('lt', 'lr'))
    exs = L['exercises']
    own = set()
    for e in exs:
        if e['type'] == 'tell':
            ed = TELL.get((L['id'], e['id']))
            if ed:
                if 'text' in ed: e['text'] = ed['text']
                if 'title' in ed: e['title'] = ed['title']
                if ed['pron'] and e.get('table'):
                    for r in e['table']:
                        k = norm(r[0])
                        if k in ed['pron']: r[1] = pron_cell(r[1], ed['pron'][k])
                for r in e.get('table', []):
                    if norm(r[0]) in ed.get('set', {}): r[1] = ed['set'][norm(r[0])]
                for x in e.get('examples', []):
                    if isinstance(x, list) and norm(x[0]) in ed.get('fixeg', {}): x[1] = ed['fixeg'][norm(x[0])]
                if ed['row']: e.setdefault('table', []).extend(ed['row'])
                if ed['eg']: e.setdefault('examples', []).extend(ed['eg'])
            if e.get('examples'):
                new = []
                for x in e['examples']:
                    if isinstance(x, str):
                        m = tr(x, '%s %s example' % (L['id'], e['id']))
                        new.append([x, m] if m else x)
                    else:
                        new.append(x)
                e['examples'] = new
            if e.get('kind') in ('words', 'reading') and e.get('table'):
                for r in e['table']:
                    k = norm(r[0]).lower()
                    if False:
                        r[1] = pron_cell(r[1], PRON[k])
            if e.get('kind') in ('words', 'reading'):
                for r in e.get('table', []):
                    for w in re.split(r' · ', r[0]): own.add(norm(w).lower())
    for e in exs:
        if e['type'] == 'listen_choice' and e.get('say') and not is_en(e.get('question', 'x')):
            own.add(norm(e['say']).lower())
    auto_guided(L)
    for e in exs:
        if e['type'] not in STEP:
            transform_q(e, L, gidx, tested)
    # words card: words of this unit's glossary met in the lesson, new ones first
    def vals(o):
        if isinstance(o, str): yield o
        elif isinstance(o, list):
            for v in o: yield from vals(v)
        elif isinstance(o, dict):
            for k, v in o.items():
                if k in ('id', 'type', 'recap', 'covers', 'src', 'svg', 'kind', 'say', 'speak'): continue
                yield from vals(v)
    plain = norm(' '.join(re.sub(r'[\u0600-\u06FF]+', ' ', v) for v in vals(exs)))
    rows = []
    if L['id'] in LW:
        byf = {fm.lower(): (fs, ar, pr) for (u, fs, ar, pr) in GL for fm in fs}
        for w in LW[L['id']]:
            fs, ar, pr = byf[w.lower()]
            rows.append([fs[0], pron_cell(ar, pr)])
    else:
        hits = []
        for (u, fs, ar, pr) in unit_gloss:
            if fs[0].lower() in own: continue
            pos = [m.start() for fm in fs for m in re.finditer(r'(?<![A-Za-z_])' + re.escape(fm) + r'(?![A-Za-z_])', plain, re.I)]
            if pos: hits.append((fs[0] in SHOWN, min(pos), fs[0], pron_cell(ar, pr)))
        hits.sort()
        rows = [[w, cell] for _, _, w, cell in hits[:10]]
        for w, _ in rows: SHOWN.add(w)
    rows = rows[:10]
    if rows:
        card = {'id': 'kw', 'type': 'tell', 'kind': 'words', 'title': 'كَلِمَاتُ الدَّرْسِ',
                'text': 'كَلِمَاتٌ [[سَتَحْتَاجُهَا|سَتَحْتَاجِينَهَا]] فِي هَذَا الدَّرْسِ: [[اضْغَطْ|اضْغَطِي]] عَلَى الْكَلِمَةِ [[لِتَسْمَعَهَا|لِتَسْمَعِيهَا]]، وَبِجَانِبِهَا مَعْنَاهَا. وَإِذَا لَمْ [[تَفْهَمْ|تَفْهَمِي]] سُؤَالًا [[فَاضْغَطْ|فَاضْغَطِي]] «ذَكِّرْنِي بِالْقَاعِدَةِ»: فِيهِ مَعْنَى السُّؤَالِ.',
                'table': rows}
        if L.get('src'): pass
        exs.insert(0, card)

def transform_guide(u):
    byf = dict(PRON)
    for (un, fs, ar, pr) in GL:
        for fm in fs: byf.setdefault(fm.lower(), pr)
    for b in u.get('guide', []):
        if 'words' in b:
            for r in b['words']:
                k = r[0].lower()
                if False:
                    r[1] = pron_cell(r[1], byf[k])

SUP_Q = ('instruction', 'bridge', 'hint', 'explain', 'guided')
SUP_TELL = ('title', 'text', 'table', 'examples')


def layer(base, sup, units):
    """engine 3.3: the course itself (english-g5) carrying the support version as a layer:
    support = the fields the support version changes, supportOnly = steps only support mode shows.
    Every question keeps its id, content and position."""
    S = {x['unit']['id']: x['unit'] for x in sup['units']}
    keep = []
    for x in base['units']:
        u = x['unit']
        if units and u['id'] not in units: continue
        su = S[u['id']]
        for L, SL in zip(u['lessons'], su['lessons']):
            assert L['id'] == SL['id']
            B = {e['id']: e for e in L['exercises']}
            out, i = [], 0
            for e in SL['exercises']:
                if e['id'] not in B:
                    assert e['type'] in ('tell', 'show') and 'covers' not in e, (L['id'], e['id'])
                    out.append(dict(e, supportOnly=True))
                    continue
                o = dict(B[e['id']])
                assert o is not None and L['exercises'][i]['id'] == e['id'], (L['id'], e['id'], 'order')
                i += 1
                allowed = SUP_TELL if o['type'] == 'tell' else () if o['type'] == 'show' else SUP_Q
                diff = {}
                for k in set(o) | set(e):
                    if o.get(k) == e.get(k): continue
                    assert k in allowed and k in e, (L['id'], e['id'], k)
                    diff[k] = e[k]
                if diff:
                    o['support'] = {k: diff[k] for k in allowed if k in diff}
                out.append(o)
            assert i == len(L['exercises'])
            L['exercises'] = out
        keep.append(x)
    base['units'] = keep
    return base


def main():
    a = sys.argv[1:]
    src, out = a[0], a[1]
    units = None
    if '--units' in a: units = a[a.index('--units') + 1].split(',')
    load()
    d = json.load(open(src, encoding='utf-8'))
    gidx = gloss_index(None)
    keep = []
    for x in d['units']:
        u = x['unit']
        if units and u['id'] not in units: continue
        ug = [g for g in GL if g[0] == u['id']]
        for L in u['lessons']:
            transform_lesson(L, u['id'], gidx, ug)
        transform_guide(u)
        keep.append(x)
    d['units'] = keep
    d = layer(json.load(open(src, encoding='utf-8')), d, units)
    json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    try:
        sys.path.insert(0, (glob.glob('/home/claude/skillwork/hudhud-curriculum/scripts') + glob.glob('/mnt/skills/*/hudhud-curriculum/scripts'))[0])
        from check import ends_english, strings
        for x in d['units']:
            for L in x['unit']['lessons']:
                for e in L['exercises']:
                    for path, st in strings(e):
                        if ends_english(st): print('LINT %s %s %s: %s' % (L['id'], e['id'], path, st[-50:]), file=sys.stderr)
    except ImportError:
        pass
    if MISSING:
        seen = set()
        print('MISSING %d:' % len(MISSING), file=sys.stderr)
        for w, k in MISSING:
            if k in seen: continue
            seen.add(k); print('%s => ' % k, '   #', w, file=sys.stderr)

main()
