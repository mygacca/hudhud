"""islamic-g4 check: verses verbatim from the book, never in spoken places, always flagged quran.
usage: python3 islamic_check.py <unit>.hudhud.json"""
import json, re, sys, glob, unicodedata
BOOK = sorted(glob.glob('/mnt/skills/*/student-tutor/references/grade-4/islamic.md'))[0]
AR = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = s.translate(AR)
    s = re.sub(r'\(\s*\d+\s*\)', ' ', s)
    s = s.replace('﴿', ' ').replace('﴾', ' ').replace('*', ' ')
    return re.sub(r'\s+', ' ', s).strip()
corpus = []
for l in open(BOOK, encoding='utf-8'):
    if l.startswith('> ﴿') or re.search(r'قَ?الَ?\s*تَ?عَ?الَ?ى', l):
        corpus += re.findall(r'﴿([^﴾]*)﴾', l)
C = ' | '.join(norm(c) for c in corpus)
def inbook(t): return norm(t) and norm(t) in C
bad = []; n = 0
def segs(t): return re.findall(r'﴿([^﴾]*)﴾', t or '')
def chk(where, t):
    global n
    for s in segs(t):
        if '___' in s: continue
        n += 1
        if not inbook(s): bad.append('%s: ليس في الكتاب حرفيًّا: ﴿%s﴾' % (where, s))
d = json.load(open(sys.argv[1], encoding='utf-8'))
for u in d['units']:
    x = u['unit']
    for g in x.get('guide', []):
        for k in ('words', 'ex'):
            for r in g.get(k, []):
                first = r[0] if isinstance(r, list) else r
                if '﴿' in first: bad.append('guide %s: آية في خانة تُنطق' % k)
        for k in ('p', 'txt', 'h', 'tip'):
            if isinstance(g.get(k), str): chk('guide', g[k])
    for les in x['lessons']:
        for e in les['exercises']:
            w = '%s/%s' % (les['id'], e['id'])
            blob = json.dumps(e, ensure_ascii=False)
            has = '﴿' in blob
            if has and not e.get('quran'): bad.append(w + ': فيه آية بلا quran')
            spoken = [r[0] for r in e.get('table', [])] + [r[0] if isinstance(r, list) else r for r in e.get('examples', [])]
            if e.get('warn'): spoken += [e['warn'].get('right', ''), e['warn'].get('wrong', '')]
            if e['type'] == 'show': spoken += [s[0] for s in e['steps']]
            if any('﴿' in s for s in spoken): bad.append(w + ': آية في خانة تُنطق عند اللمس')
            for k in ('text', 'title', 'question', 'sentence', 'passage', 'instruction', 'bridge', 'hint', 'explain'):
                chk(w + ' ' + k, e.get(k))
            for r in e.get('table', []): chk(w + ' row', r[1])
            for o in e.get('options', []) if isinstance(e.get('options'), list) else []:
                if isinstance(o, str): chk(w + ' option', o)
            for p in e.get('pairs', []): chk(w + ' pair', p[0]); chk(w + ' pair', p[1])
            if e.get('quran') and e['type'] == 'order':
                n += 1
                if not inbook(' '.join(e['items'])): bad.append(w + ': ترتيب القطع ليس نص الآية: ' + ' '.join(e['items']))
            if e.get('quran') and e['type'] == 'fill_blank':
                n += 1
                full = e['sentence'].replace('___', e['answer'])
                if not inbook(full): bad.append(w + ': الفراغ بجوابه ليس نص الآية')
                for o in e['options']:
                    if not inbook(o): bad.append(w + ': مشتِّت ليس من كلمات الآيات: ' + o)
            if e.get('quran') and e['type'] in ('true_false', 'find_error', 'word_bank'):
                bad.append(w + ': نوع ممنوع مع الآيات')
print('فحص الآيات: %d مقطعًا' % n)
for b in bad: print('❌', b)
if not bad: print('✅ كل الآيات حرفية، ومعلَّمة quran، ولا شيء منها في خانة تُنطق')
sys.exit(1 if bad else 0)
