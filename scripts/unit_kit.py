# -*- coding: utf-8 -*-
"""unit_kit: مكتبة كتابة وحدات «هُدهود» فوق حزمة المنهاج الحالية (JSON).

الاستعمال:
    import sys; sys.path.insert(0, "<مسار المهارة>/scripts")
    from unit_kit import *
    pack = load_pack("packs/english-g4.json")
    ... ابنِ الوحدة بالدوال أدناه، وخذ الأسئلة المنشورة كما هي بـ old(pack, "u12l1", "e3", covers=[...]) ...
    set_unit(pack, {"id": "u12", ..., "inventory": [...], "lessons": [...]})
    save_pack(pack, "packs/english-g4.json")

قواعد ثابتة: لا يتغيّر معرّف سؤال منشور ولا محتواه (old يأخذه كما هو ويضيف حقولًا فقط)،
والأسئلة الجديدة بمعرّفات صريحة (n1، n2…)، وخطوات التعليم بمعرّفات صريحة (t1، s1…).
"""
"""يولّد حزمة: الإنكليزية، الصف الرابع (كتاب الطالب: الوحدات ١–٩ والمراجعة ١).
الإجابة الصحيحة تُكتب أولًا دائمًا (answer = 0 أو options[0])، والمحرّك يخلط الخيارات عند العرض.
"""

# ---------- تعليمات مخصّصة (بصيغة [[مذكر|مؤنث]]) ----------
READ_CHOOSE = '[[اقْرَأْ|اقْرَئِي]]، ثُمَّ [[اخْتَرِ|اخْتَارِي]] الْإِجَابَةَ'
READ_TF = '[[اقْرَأْ|اقْرَئِي]]: هَلِ الْجُمْلَةُ صَحِيحَةٌ؟'
READ_FILL = '[[اقْرَأْ|اقْرَئِي]]، ثُمَّ [[أَكْمِلِ|أَكْمِلِي]] الْفَرَاغَ'
READ_MATCH = '[[اقْرَأْ|اقْرَئِي]]، ثُمَّ [[صِلْ|صِلِي]] بِدَايَةَ كُلِّ جُمْلَةٍ بِنِهَايَتِهَا'
REPLY = '[[اخْتَرِ|اخْتَارِي]] الرَّدَّ الْمُنَاسِبَ'
ORDER_SENT = '[[رَتِّبِ|رَتِّبِي]] الْكَلِمَاتِ لِتَكْوِينِ جُمْلَةٍ'
ORDER_LETTERS = '[[رَتِّبِ|رَتِّبِي]] الْحُرُوفَ لِتَكْوِينِ كَلِمَةٍ'
MATCH_MEANING = '[[صِلْ|صِلِي]] كُلَّ كَلِمَةٍ بِمَعْنَاهَا'
MATCH_QA = '[[صِلْ|صِلِي]] كُلَّ سُؤَالٍ بِجَوَابِهِ'
MATCH_SHORT = '[[صِلْ|صِلِي]] كُلَّ اخْتِصَارٍ بِأَصْلِهِ'
MATCH_TIME = '[[صِلْ|صِلِي]] كُلَّ جُمْلَةٍ بِالْوَقْتِ الْمُنَاسِبِ'
ODD = '[[اخْتَرِ|اخْتَارِي]] الْكَلِمَةَ الْمُخْتَلِفَةَ'
WHERE_HOME = 'أَيْنَ [[تَجِدُ|تَجِدِينَ]] هَذَا فِي الْبَيْتِ؟'
FREQ = '[[رَتِّبْ|رَتِّبِي]] مِنَ الْأَكْثَرِ إِلَى الْأَقَلِّ'
GRAMMAR_TF = 'هَلْ هَذِهِ الْجُمْلَةُ صَحِيحَةٌ لُغَوِيًّا؟'


def mc(q, options, explain=None, **kw):
    ex = {'type': 'multiple_choice', 'question': q, 'options': options, 'answer': 0}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def tf(statement, answer, explain=None, **kw):
    ex = {'type': 'true_false', 'statement': statement, 'answer': answer}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def fill(sentence, options, explain=None, **kw):
    ex = {'type': 'fill_blank', 'sentence': sentence, 'options': options, 'answer': options[0]}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def match(pairs, explain=None, **kw):
    ex = {'type': 'matching', 'pairs': pairs}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def order(items, explain=None, **kw):
    ex = {'type': 'order', 'items': items}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def listen(say, options, explain=None, **kw):
    ex = {'type': 'listen_choice', 'say': say, 'lang': 'en', 'options': options, 'answer': 0}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def classify(item, categories, answer, explain=None, **kw):
    ex = {'type': 'classify', 'item': item, 'categories': categories, 'answer': answer}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def find_error(words, idx, correction, explain=None, **kw):
    ex = {'type': 'find_error', 'words': words, 'errorIndex': idx, 'correction': correction}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

STEP_TYPES = ('tell', 'show')

def lesson(lid, title, exercises):
    # الأسئلة بلا معرّف تُرقَّم e1، e2… بترتيبها؛ خطوات التعليم والبنود الجديدة لها معرّفات صريحة،
    # فلا تتغيّر أرقام الأسئلة القديمة عند إدراج خطوات بينها (التقدّم محفوظ بها).
    n = 0
    for i, ex in enumerate(exercises):
        if ex['type'] in STEP_TYPES:
            assert 'id' in ex, 'خطوة تعليم بلا معرّف في ' + lid
        elif 'id' not in ex:
            n += 1
            ex['id'] = 'e%d' % n
        exercises[i] = dict([('id', ex.pop('id')), ('type', ex.pop('type'))] + list(ex.items()))
    return {'id': lid, 'title': title, 'exercises': exercises}

def tell(sid, title, text=None, table=None, examples=None, warn=None, **kw):
    st = {'id': sid, 'type': 'tell', 'title': title}
    if text: st['text'] = text
    if table: st['table'] = table
    if examples: st['examples'] = examples
    if warn: st['warn'] = warn
    st.update(kw)
    return st

def show(sid, title, steps, warn=None, **kw):
    st = {'id': sid, 'type': 'show', 'title': title, 'steps': steps}
    if warn: st['warn'] = warn
    st.update(kw)
    return st

def inv(iid, text, present=None, excluded=None):
    it = {'id': iid, 'text': text}
    if present: it['present'] = present
    if excluded: it['excluded'] = excluded
    return it

def wbank(answer, extra=None, explain=None, **kw):
    ex = {'type': 'word_bank', 'answer': answer}
    if extra: ex['extra'] = extra
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def seq(lines, given=None, explain=None, **kw):
    ex = {'type': 'sequence', 'lines': [{'speaker': sp, 'text': tx} for sp, tx in lines]}
    if given: ex['given'] = given
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def sortx(bins, items, explain=None, **kw):
    ex = {'type': 'sort', 'bins': bins, 'items': [{'text': tx, 'bin': b} for tx, b in items]}
    if explain: ex['explain'] = explain
    ex.update(kw)
    return ex

def with_src(les, src, per_item=None):
    # مرجع الكتاب: للدرس كله، ولبنود بعينها إن اختلف
    les['src'] = src
    for ex in les['exercises']:
        if per_item and ex['id'] in per_item:
            ex['src'] = per_item[ex['id']]
    return les

def warn(right, wrong, note=None):
    w = {'right': right, 'wrong': wrong}
    if note: w['note'] = note
    return w


import json, os

CLS_HEALTH = 'هَلْ هَذِهِ عَادَةٌ صِحِّيَّةٌ أَمْ غَيْرُ صِحِّيَّةٍ؟'
CLS_VERB = '[[صَنِّفِ|صَنِّفِي]] الْفِعْلَ الْمَاضِيَ: Regular أَمْ Irregular؟'
CLS_ANIMAL = 'هَلْ هَذَا الْحَيَوَانُ أَلِيفٌ أَمْ بَرِّيٌّ؟'
CLS_MENU = 'فِي أَيِّ قِسْمٍ مِنْ قَائِمَةِ الطَّعَامِ يَكُونُ؟'
CLS_LIST = '[[اقْرَأْ|اقْرَئِي]]: هَلْ يَشْتَرِيهِ أَحْمَدُ أَمْ هُوَ فِي الْبَيْتِ؟'
MATCH_ADVICE = '[[صِلْ|صِلِي]] كُلَّ مُشْكِلَةٍ بِالنَّصِيحَةِ الْمُنَاسِبَةِ'
MATCH_PAST = '[[صِلْ|صِلِي]] كُلَّ فِعْلٍ بِصِيغَةِ الْمَاضِي'
MATCH_COMP = '[[صِلْ|صِلِي]] كُلَّ صِفَةٍ بِصِيغَةِ الْمُقَارَنَةِ'
MATCH_SUP = '[[صِلْ|صِلِي]] كُلَّ صِفَةٍ بِصِيغَةِ التَّفْضِيلِ'
ORDER_DIALOGUE = '[[رَتِّبِ|رَتِّبِي]] الْحِوَارَ'
ORDER_CYCLE = '[[رَتِّبْ|رَتِّبِي]] مَرَاحِلَ حَيَاةِ الْفَرَاشَةِ'
MORAL = '[[اخْتَرِ|اخْتَارِي]] الْعِبْرَةَ مِنَ الْقِصَّةِ'

def pc(options, answer, say=None, question=None):
    ex = {'type': 'picture_choice', 'options': [{'pic': o, 'label': o} for o in options], 'answer': answer, 'hideLabels': True}
    if say: ex['say'] = say; ex['lang'] = 'en'
    if question: ex['question'] = question
    return ex



# ---------------- حزمة المنهاج: قراءة وكتابة ----------------
def load_pack(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)

def save_pack(pack, path):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    n_l = sum(len(u['lessons']) for u in pack['units'])
    n_q = sum(1 for u in pack['units'] for l in u['lessons'] for e in l['exercises'] if e['type'] not in STEP_TYPES)
    print('wrote', path, len(pack['units']), 'units,', n_l, 'lessons,', n_q, 'questions')

def old(pack, lesson_id, ex_id, **extra):
    """نسخة من سؤال منشور كما هو، مع حقول إضافية فقط (covers، bridge، guided، hint، src، recap)."""
    for u in pack['units']:
        for l in u['lessons']:
            if l['id'] == lesson_id:
                for e in l['exercises']:
                    if e['id'] == ex_id:
                        ex = json.loads(json.dumps(e, ensure_ascii=False))
                        ex.update(extra)
                        return ex
    raise KeyError('no exercise %s in lesson %s' % (ex_id, lesson_id))

def get_unit(pack, unit_id):
    return next(u for u in pack['units'] if u['id'] == unit_id)

def set_unit(pack, unit):
    """يستبدل الوحدة ذات المعرّف نفسه في مكانها، أو يضيفها في آخر الحزمة."""
    for i, u in enumerate(pack['units']):
        if u['id'] == unit['id']:
            keep = {k: u[k] for k in ('guide', 'sticker', 'label', 'title') if k in u and k not in unit}
            unit = dict(keep, **unit)
            pack['units'][i] = unit
            return unit
    pack['units'].append(unit)
    return unit

def pc(options, answer, say=None, question=None):
    ex = {'type': 'picture_choice', 'options': [{'pic': o, 'label': o} for o in options], 'answer': answer, 'hideLabels': True}
    if say:
        ex['say'] = say
        ex['lang'] = 'en'
    if question:
        ex['question'] = question
    return ex


# ---------------- ملف المادة (hudhud units/1) ----------------
# ملف واحد لكل مادة، يضيفه وليّ الأمر إلى اللعبة من لوحته («المناهج» ← «اختيار ملف»):
#   {"hudhud": "units/1",
#    "course": {"id": "english-g4", "subject": "english", "grade": 4, "title": "…", "source": "…"},
#    "notes":  {"status": "<حالة المادة بـ Markdown>"},
#    "units":  [{"order": 10, "unit": {…}}, …]}
# order يحدّد مكان الوحدة في الدرب (مسافات ١٠ لتُدرج وحدة بين اثنتين). المعرّفات لا تتغيّر أبدًا.
PACKAGE_FORMAT = 'units/1'

def new_package(course, status=''):
    """ملف مادة جديدة بلا وحدات: course = {id, subject, grade, title, source}."""
    return {'hudhud': PACKAGE_FORMAT, 'course': dict(course), 'notes': {'status': status}, 'units': []}

def load_package(path):
    with open(path, encoding='utf-8') as f:
        pkg = json.load(f)
    if pkg.get('hudhud') != PACKAGE_FORMAT:
        raise ValueError('ليس ملف مادة لهُدهود: ' + path)
    return pkg

def package_pack(pkg):
    """الحزمة كما يراها المحرّك (للأداة old() ولقراءة الوحدات القديمة)."""
    pack = {'format': 1}
    pack.update(pkg['course'])
    pack['units'] = [x['unit'] for x in sorted(pkg['units'], key=lambda x: x['order'])]
    return pack

def put_unit(pkg, unit, order=None):
    """يضع الوحدة في ملف المادة: تحلّ محلّ الوحدة ذات المعرّف نفسه (ويبقى ترتيبها إن لم يُعطَ order)،
    أو تُضاف جديدة بالترتيب المعطى (إلزامي للجديدة)."""
    for x in pkg['units']:
        if x['unit']['id'] == unit['id']:
            x['unit'] = unit
            if order is not None:
                x['order'] = order
            return x
    if order is None:
        raise ValueError('وحدة جديدة بلا order: ' + unit['id'])
    x = {'order': order, 'unit': unit}
    pkg['units'].append(x)
    return x

def set_status(pkg, markdown):
    pkg.setdefault('notes', {})['status'] = markdown

def save_package(pkg, path):
    pkg['units'].sort(key=lambda x: x['order'])
    orders = [x['order'] for x in pkg['units']]
    ids = [x['unit']['id'] for x in pkg['units']]
    if len(set(orders)) != len(orders) or len(set(ids)) != len(ids):
        raise ValueError('ترتيب أو معرّف وحدة مكرّر في ملف المادة')
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(pkg, f, ensure_ascii=False, separators=(',', ':'))
    n_l = sum(len(x['unit']['lessons']) for x in pkg['units'])
    print('wrote', path, len(pkg['units']), 'units,', n_l, 'lessons')

def write_json(obj, path):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    return path
