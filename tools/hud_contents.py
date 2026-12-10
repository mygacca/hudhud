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
