# usage: shots.py preview.html outdir lesson:ex:mode ...   mode = q | recap | wrong | after
import sys, os
sys.path.insert(0, '/home/claude/skillwork/hudhud-curriculum/scripts')
from check import answer, STUB
from playwright.sync_api import sync_playwright
prev, outd = sys.argv[1:3]
want = {}
for s in sys.argv[3:]:
    l, e, m = s.split(':'); want.setdefault((l, e), []).append(m)
os.makedirs(outd, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(STUB)
    pg = ctx.new_page(); pg.goto('file://' + os.path.abspath(prev)); pg.wait_for_timeout(250)
    def c(sel): pg.click(sel); pg.wait_for_timeout(60)
    c('[data-act="add-profile"]'); pg.fill('#f-name', 'سارة'); c('[data-act="form-set"][data-f="gender"][data-v="f"]'); c('[data-act="form-set"][data-f="grade"][data-v="5"]'); c('[data-act="save-profile"]')
    c('[data-act="open-course"]')
    cur = lambda: pg.evaluate('() => window.__hudhud.current()')
    lessons = pg.evaluate('() => window.__hudhud.courses()[0].lessonsFlat.map(l=>l.id)')
    done = set()
    for L in lessons:
        if all(k in done for k in want): break
        c('.node[data-act="node"][data-kind="lesson"][data-id="%s"]' % L)
        for _ in range(300):
            k = cur()
            if not k: break
            ex = k['ex']; key = (L, ex['id'])
            if key in want and key not in done:
                done.add(key)
                if ex['type'] == 'show':
                    for _ in range(len(ex['steps']) - 1): c('[data-act="step-next"]')
                for m in want[key]:
                    fn = os.path.join(outd, '%s-%s-%s.png' % (L, ex['id'], m))
                    if m == 'q':
                        pg.wait_for_timeout(150); pg.screenshot(path=fn, full_page=True)
                    elif m == 'recap':
                        c('[data-act="recap"]'); pg.wait_for_timeout(150); pg.screenshot(path=fn, full_page=True); c('[data-act="close-modal"]')
                    elif m == 'wrong':
                        n = len(ex.get('options', [])) or 2
                        a = ex.get('answer'); ai = a if isinstance(a, int) else (ex['options'].index(a) if 'options' in ex else 0)
                        if ex['type'] == 'true_false': c('[data-act="pick"][data-i="%d"]' % (0 if ex['answer'] else 1))
                        elif ex['type'] == 'find_error': c('[data-act="pick"][data-i="%d"]' % ((ex['errorIndex'] + 1) % len(ex['words'])))
                        else: c('[data-act="pick"][data-i="%d"]' % ((ai + 1) % n))
                        c('[data-act="check"]'); pg.wait_for_timeout(150); pg.screenshot(path=fn, full_page=True)
                        if pg.query_selector("[data-act=\"retry-ex\"]"): c("[data-act=\"retry-ex\"]")
                    elif m == 'after':
                        answer(pg, c, cur()); pg.wait_for_timeout(150); pg.screenshot(path=fn, full_page=True); c('[data-act="next"]')
                        continue
                if 'after' in want[key]: continue
            k = cur()
            if not k or k['ex']['id'] != ex['id']: continue
            if k['ex']['type'] in ('tell', 'show'):
                if k['ex']['type'] == 'show':
                    for _ in range(len(k['ex']['steps']) - 1): c('[data-act="step-next"]')
                c('[data-act="step-next"]'); continue
            answer(pg, c, k); c('[data-act="next"]')
        if pg.query_selector('[data-act="done-continue"]'): c('[data-act="done-continue"]')
    b.close()
print('done', sorted(done))
