"""لقطات شاشة للمراجعة البصرية فقط (لا تُسلَّم). تشغّل اللعبة في Chromium حقيقي."""
import json, os, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML = 'file://' + os.path.join(ROOT, 'dist', 'hudhud.html')
OUT = os.path.join(ROOT, 'shots')
os.makedirs(OUT, exist_ok=True)

STUB = """
Object.defineProperty(window, 'SpeechSynthesisUtterance', { value: function (t) { this.text = t; }, configurable: true, writable: true });
Object.defineProperty(window, 'speechSynthesis', { value: { getVoices: () => [{name:'Ar', lang:'ar-SA', localService:true},{name:'En', lang:'en-US', localService:true}],
  speak(){}, cancel(){}, addEventListener(){} }, configurable: true, writable: true });
"""

def run(dark=False, only=None):
    with sync_playwright() as p:
        b = p.chromium.launch(**({'executable_path': os.environ['CHROME_PATH']} if os.environ.get('CHROME_PATH') else {}))
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1.5,
                            color_scheme='dark' if dark else 'light', locale='ar')
        ctx.add_init_script(STUB)
        pg = ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(HTML)
        pg.wait_for_timeout(300)
        sfx = '-dark' if dark else ''
        def shot(name):
            if only and name not in only:
                return
            pg.wait_for_timeout(250)
            pg.screenshot(path=os.path.join(OUT, name + sfx + '.png'))
        def c(sel):
            pg.click(sel)
            pg.wait_for_timeout(120)
        def cur():
            return pg.evaluate('() => { const c = window.__hudhud.current(); return c ? {ex: c.ex, phase: c.phase} : null; }')

        shot('01-welcome')
        c('[data-act="add-profile"]')
        pg.fill('#f-name', 'سارة')
        c('[data-act="form-set"][data-f="gender"][data-v="f"]')
        c('[data-act="form-set"][data-f="grade"][data-v="2"]')
        c('[data-act="form-set"][data-f="avatar"][data-v="rabbit"]')
        shot('02-form')
        c('[data-act="save-profile"]')
        shot('03-subjects')
        c('[data-act="open-course"][data-id="sample-science-g2"]')
        shot('04-path')
        c('[data-act="guide"]')
        shot('05-guide')
        c('[data-act="close-modal"]')
        c('.node[data-kind="lesson"][data-id="u1l1"]')
        # e1 picture choice
        ex = cur()['ex']
        c('[data-act="pick"][data-i="%d"]' % ex['answer'])
        shot('06-picture-selected')
        c('[data-act="check"]')
        shot('07-feedback-ok')
        c('[data-act="next"]')
        # e2 true/false -> answer wrong on purpose
        ex = cur()['ex']
        shot('08-truefalse')
        c('[data-act="pick"][data-i="%d"]' % (0 if ex['answer'] else 1))
        c('[data-act="check"]')
        shot('09-feedback-wrong')
        c('[data-act="next"]')
        # e3 number
        ex = cur()['ex']
        for d in str(ex['answer']):
            c('[data-act="key"][data-d="%s"]' % d)
        shot('10-number')
        c('[data-act="check"]')
        c('[data-act="next"]')
        # e4 matching: one pair done, one selected
        ex = cur()['ex']
        c('[data-act="m-left"][data-i="0"]'); c('[data-act="m-right"][data-i="0"]')
        c('[data-act="m-left"][data-i="1"]')
        shot('11-matching')
        c('[data-act="m-right"][data-i="1"]')
        for i in range(2, len(ex['pairs'])):
            c('[data-act="m-left"][data-i="%d"]' % i); c('[data-act="m-right"][data-i="%d"]' % i)
        c('[data-act="next"]')
        # e5 classify
        ex = cur()['ex']
        shot('12-classify')
        c('[data-act="pick"][data-i="%d"]' % ex['categories'].index(ex['answer'])); c('[data-act="check"]'); c('[data-act="next"]')
        # e6 fill blank
        ex = cur()['ex']
        c('[data-act="pick"][data-i="%d"]' % ex['options'].index(ex['answer']))
        shot('13-fill')
        c('[data-act="check"]'); c('[data-act="next"]')
        # then the re-queued true/false
        ex = cur()['ex']
        c('[data-act="pick"][data-i="%d"]' % (1 if ex['answer'] else 0)); c('[data-act="check"]'); c('[data-act="next"]')
        shot('14-done')
        c('[data-act="done-continue"]')
        c('.node[data-kind="lesson"][data-id="u1l2"]')
        c('[data-act="pick"][data-i="0"]'); 
        ex = cur()['ex']
        c('[data-act="pick"][data-i="%d"]' % ex['answer']); c('[data-act="check"]'); c('[data-act="next"]')
        # order
        ex = cur()['ex']
        c('[data-act="tile-add"][data-i="0"]'); c('[data-act="tile-add"][data-i="1"]')
        shot('15-order')
        for i in range(2, len(ex['items'])):
            c('[data-act="tile-add"][data-i="%d"]' % i)
        c('[data-act="check"]'); c('[data-act="next"]')
        # listen
        ex = cur()['ex']
        shot('16-listen')
        c('[data-act="pick"][data-i="%d"]' % ex['answer']); c('[data-act="check"]'); c('[data-act="next"]')
        ex = cur()['ex']
        c('[data-act="pick"][data-i="%d"]' % ex['errorIndex'])
        shot('17-find-error')
        c('[data-act="check"]'); c('[data-act="next"]')
        ex = cur()['ex']
        c('[data-act="pick"][data-i="%d"]' % (1 if ex['answer'] else 0)); c('[data-act="check"]'); c('[data-act="next"]')
        c('[data-act="done-continue"]')
        shot('18-path-progress')
        c('[data-act="to-subjects"]')
        c('[data-act="open-course"][data-id="sample-math-g1"]')
        c('.node[data-kind="lesson"][data-id="u1l1"]')
        shot('19-math-count')
        ex = cur()['ex']
        for d in str(ex['answer']):
            c('[data-act="key"][data-d="%s"]' % d)
        c('[data-act="check"]'); c('[data-act="next"]')
        ex = cur()['ex']
        c('[data-act="pick"][data-i="%d"]' % ex['options'].index(ex['answer']))
        shot('20-math-fill')
        c('[data-act="ask-exit"]')
        shot('21-exit-modal')
        c('[data-act="exit-lesson"]')
        c('[data-act="to-subjects"]')
        c('[data-act="open-course"][data-id="sample-english-g1"]')
        c('.node[data-kind="lesson"][data-id="u1l1"]')
        shot('22-english-listen-pic')
        ex = cur()['ex']
        c('[data-act="pick"][data-i="%d"]' % ex['answer']); c('[data-act="check"]'); c('[data-act="next"]')
        shot('23-english-matching')
        ex = cur()['ex']
        for i in range(len(ex['pairs'])):
            c('[data-act="m-left"][data-i="%d"]' % i); c('[data-act="m-right"][data-i="%d"]' % i)
        c('[data-act="next"]')
        ex = cur()['ex']
        c('[data-act="pick"][data-i="%d"]' % ex['answer']); c('[data-act="check"]'); c('[data-act="next"]')
        ex = cur()['ex']
        c('[data-act="pick"][data-i="%d"]' % ex['options'].index(ex['answer']))
        shot('24-english-fill')
        c('[data-act="check"]'); c('[data-act="next"]')
        ex = cur()['ex']
        c('[data-act="tile-add"][data-i="0"]'); c('[data-act="tile-add"][data-i="1"]')
        shot('25-english-order')
        c('[data-act="ask-exit"]'); c('[data-act="exit-lesson"]')
        c('[data-act="nav"][data-to="stickers"]')
        shot('26-stickers')
        c('[data-act="nav"][data-to="me"]')
        shot('27-me')
        c('[data-act="nav"][data-to="practice"]')
        shot('28-practice')
        c('[data-act="nav"][data-to="me"]')
        c('[data-act="parent"]')
        g = pg.evaluate('() => window.__hudhud.gate()')
        pg.fill('#gate-in', str(g['a'] * g['b']))
        shot('29-gate')
        c('[data-act="gate-submit"]')
        shot('30-parent')
        b.close()
        if errs:
            print('PAGE ERRORS:', errs)
        print('done', 'dark' if dark else 'light')

if __name__ == '__main__':
    dark = 'dark' in sys.argv
    only = [a for a in sys.argv[1:] if a != 'dark'] or None
    run(dark, only)
