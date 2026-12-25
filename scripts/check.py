# -*- coding: utf-8 -*-
"""check: every check a lesson needs, in one command, without npm.

    python3 check.py lesson.hud [--prev course.hudhud.json]      (or a .hudhud.json instead of .hud)
    python3 check.py --engine                                     (only after the engine itself changed)

Steps (any ❌ means: do not deliver):
  1. convert the .hud (hud.py) -> deliver/<course>-<unit>.hudhud.json
  2. the validator (answer keys, coverage of the inventory, field rules)
  3. published questions unchanged (compare_packages.js on this unit), when a course file is given or old lines are used
  4. lint: Arabic lines that end with an English word, missing bridge/covers/src, lesson size, production share
  5. Chromium at 390x844: the file is added through the parent panel of an empty engine (as the parent does),
     then every lesson is played with the correct answers (each key must be accepted), and on every question
     the options, cards and the check button must be visible without scrolling, also in the worst shuffle of the tiles; a course with a support layer
     (engine 3.3) is played a second time in support mode
  6. screenshots only of screens that need a human eye: new question layouts, new or composite pictures,
     raw lines, and any screen that failed a check
"""
import json, os, re, shutil, subprocess, sys, tempfile, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hud  # noqa: E402

TOOLS = os.path.abspath(os.path.join(HERE, '..', 'engine', 'tools'))
STEP_TYPES = ('tell', 'show')


def has_support(pkg):
    return any(e.get('support') or e.get('supportOnly') for x in pkg['units'] for l in x['unit']['lessons'] for e in l['exercises'])


def lesson_view(les, sup):
    """the lesson as a child sees it: without support (sup=False) or in support mode (engine 3.3)"""
    out = []
    for e in les['exercises']:
        if e.get('supportOnly') and not sup:
            continue
        v = {k: w for k, w in e.items() if k not in ('support', 'supportOnly')}
        if sup:
            v.update(e.get('support') or {})
        out.append(v)
    return out

# Layouts a human has already approved (model lesson + English G4 units 1-11 + engine tests).
# key = (type, *features); features: svg, passage, clock, pics, count
REVIEWED = {(t,) for t in ('multiple_choice', 'true_false', 'fill_blank', 'matching', 'order', 'listen_choice', 'classify',
                           'find_error', 'picture_choice', 'number_input', 'word_bank', 'sequence', 'sort', 'tell', 'show')}
REVIEWED |= {(t, 'svg') for t in ('tell', 'show', 'fill_blank', 'word_bank', 'find_error', 'order', 'multiple_choice', 'listen_choice')}
REVIEWED |= {(t, 'passage') for t in ('multiple_choice', 'true_false', 'fill_blank', 'word_bank', 'order', 'sequence')}
REVIEWED |= {('multiple_choice', 'clock'), ('matching', 'pics'), ('number_input', 'count')}

STUB = """Object.defineProperty(window,'SpeechSynthesisUtterance',{value:function(t){this.text=t;},configurable:true,writable:true});
Object.defineProperty(window,'speechSynthesis',{value:{getVoices:()=>[{name:'Ar',lang:'ar-SA',localService:true},{name:'En',lang:'en-US',localService:true}],
speak(){},cancel(){},addEventListener(){}},configurable:true,writable:true});"""

FIT_JS = """() => {
  const body = document.querySelector('.lesson-body'); if (!body) return {ok: false, bad: ['no lesson body']};
  body.scrollTop = 0;
  const b = body.getBoundingClientRect(), H = window.innerHeight, W = window.innerWidth, bad = [];
  const sel = '.lesson-body [data-act]:not([data-act=recap]):not([data-act=speak]), .order-answer, .order-bank, .seq-list, .seq-bank, .sort-pool, .sort-bins';
  document.querySelectorAll(sel).forEach((e) => {
    const r = e.getBoundingClientRect(); if (!r.height) return;
    if (r.bottom > b.bottom + 0.5 || r.top < b.top - 0.5 || r.right > W + 0.5 || r.left < -0.5)
      bad.push((e.getAttribute('data-act') || e.className) + ' ' + Math.round(r.top) + '-' + Math.round(r.bottom));
  });
  const chk = document.querySelector('[data-act=check]');
  if (chk) { const r = chk.getBoundingClientRect(); if (r.bottom > H + 0.5 || r.top < 0) bad.push('check button ' + Math.round(r.top)); }
  /* the tiles are shuffled: another order can wrap into one more row, so predict the worst of 300 orders */
  document.querySelectorAll('.order-bank, .sort-pool, .seq-bank').forEach((bank) => {
    const tiles = Array.from(bank.querySelectorAll('[data-act]')).filter((t) => t.getBoundingClientRect().height);
    if (tiles.length < 2) return;
    const cs = getComputedStyle(bank);
    const W = bank.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight), gap = parseFloat(cs.columnGap) || 0;
    const ws = tiles.map((t) => { const s = getComputedStyle(t); return t.getBoundingClientRect().width + parseFloat(s.marginLeft) + parseFloat(s.marginRight); });
    const tops = Array.from(new Set(tiles.map((t) => Math.round(t.getBoundingClientRect().top)))).sort((a, c) => a - c);
    const pitch = tops.length > 1 ? tops[1] - tops[0] : tiles[0].getBoundingClientRect().height + (parseFloat(cs.rowGap) || 0);
    const rows = (o) => { let n = 1, x = 0; o.forEach((w) => { if (x && x + gap + w > W + 0.5) { n++; x = w; } else x = x ? x + gap + w : w; }); return n; };
    let mx = tops.length;
    for (let i = 0; i < 300; i++) mx = Math.max(mx, rows(ws.slice().sort(() => Math.random() - 0.5)));
    const worst = Math.max(...tiles.map((t) => t.getBoundingClientRect().bottom)) + (mx - tops.length) * pitch;
    if (mx > tops.length && worst > b.bottom + 0.5) bad.push('tiles in another order wrap to ' + mx + ' rows (bottom ' + Math.round(worst) + ')');
  });
  return {ok: bad.length === 0, bad: bad.slice(0, 4), scrolls: body.scrollHeight > body.clientHeight + 1};
}"""


class Report(object):
    def __init__(self):
        self.errors, self.warnings, self.lines = 0, 0, []

    def ok(self, msg):
        print('✅ ' + msg)

    def bad(self, msg):
        self.errors += 1
        print('❌ ' + msg)

    def warn(self, msg):
        self.warnings += 1
        print('⚠️  ' + msg)

    def info(self, msg):
        print('   ' + msg)


def node(*args):
    r = subprocess.run(['node'] + list(args), capture_output=True, text=True, cwd=TOOLS)
    return r.returncode, (r.stdout + r.stderr).strip()


# ---------------------------------------------------------------- lint
AR = re.compile(r'[\u0600-\u06FF]')
GENDER = re.compile(r'\[\[([^\[\]|]*)\|([^\[\]|]*)\]\]')


def last_strong(s):
    for ch in reversed(s):
        d = unicodedata.bidirectional(ch)
        if d in ('L', 'R', 'AL'):
            return d
    return None


def ends_english(s):
    """True if an Arabic line ends with an English word (it flips on screen). 'Arabic ← is' table cells are allowed."""
    s = s.replace('**', '')
    for variant in (GENDER.sub(r'\1', s), GENDER.sub(r'\2', s)):
        if not AR.search(variant) or last_strong(variant) != 'L':
            continue
        letters = [i for i, ch in enumerate(variant) if unicodedata.bidirectional(ch) in ('R', 'AL')]
        if not letters:
            continue   # Latin letters joined by an Arabic comma («K، A، R»): no Arabic word, so not an Arabic line
        idx = letters[-1]
        tail = ''.join(ch for ch in variant[idx + 1:] if unicodedata.bidirectional(ch) != 'NSM').strip()
        if tail[:1] in ('←', '→'):
            continue
        return True
    return False


def strings(obj, path=''):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            for x in strings(v, '%s[%d]' % (path, i)):
                yield x
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k in ('svg', 'say', 'speak', 'id', 'recap', 'covers', 'src', 'type'):
                continue
            for x in strings(v, '%s.%s' % (path, k) if path else k):
                yield x


def lint(pkg, rep, meta=None):
    n = 0
    for x in pkg['units']:
        u = x['unit']
        targets = [('guide', u.get('guide', [])), ('unit', {k: u[k] for k in ('label', 'title', 'sticker') if k in u})]
        for les in u['lessons']:
            targets.append((les['id'], {'title': les['title']}))
            for e in les['exercises']:
                frozen = bool(meta and meta['exercises'].get((les['id'], e['id']), {}).get('old')) and e['type'] not in STEP_TYPES
                targets.append(('%s %s' % (les['id'], e['id']) + (' (published, cannot change)' if frozen else ''), e))
        for where, obj in targets:
            for path, s in strings(obj):
                if ends_english(s):
                    n += 1
                    (rep.warn if 'published' in where else rep.bad)('Arabic line ends with an English word (%s %s): «%s» — end it with an Arabic word, or move the English to a table row' % (where, path, s[-60:]))
        for sup in ((False, True) if has_support(pkg) else (False,)):
            lint_rules(u, rep, sup)
    if not n:
        rep.ok('lint: every Arabic line ends with an Arabic word')


def lint_rules(u, rep, sup):
    """lesson rules on one view; in support mode only what the support layer can change (guided questions)"""
    tag = ' (support mode)' if sup else ''
    first_indep = True
    for les0 in u['lessons']:
        les = dict(les0, exercises=lesson_view(les0, sup))
        scored = [e for e in les['exercises'] if e['type'] not in STEP_TYPES]
        indep = [e for e in scored if not e.get('guided')]
        if not 9 <= len(indep) <= 13:
            rep.warn('%s%s: %d independent questions (rule: 9-13)' % (les['id'], tag, len(indep)))
        if not sup:
            prod = [e for e in scored if e['type'] in hud.PRODUCTION]
            share = 100.0 * len(prod) / len(scored) if scored else 0
            if share < 20:
                rep.bad('%s: production %d%% (minimum 20%%)' % (les['id'], share))
            elif share < 40:
                rep.warn('%s: production %d%% (target 40%%+)' % (les['id'], share))
        for e in scored:
            if e.get('guided') and not e.get('hint'):
                rep.bad('%s %s%s: guided question without hint' % (les['id'], e['id'], tag))
            if not sup:
                if not e.get('guided') and e['type'] != 'matching' and not e.get('bridge'):
                    rep.warn('%s %s: no bridge sentence' % (les['id'], e['id']))
                if not e.get('covers'):
                    rep.warn('%s %s: covers nothing in the inventory' % (les['id'], e['id']))
                if not e.get('src') and not les.get('src'):
                    rep.warn('%s %s: no book reference (src)' % (les['id'], e['id']))
            if first_indep and not e.get('guided'):
                first_indep = False
                if e.get('personal'):
                    rep.bad('%s %s%s: the personal sentence is the first independent question of the unit' % (les['id'], e['id'], tag))


# ---------------------------------------------------------------- browser
def layout_key(e):
    k = [e['type']]
    for f in ('svg', 'passage', 'clock', 'pics', 'count'):
        if e.get(f):
            k.append(f)
    return tuple(k)


def play(pkg_path, preview, engine, pkg, meta, shots, rep):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        rep.bad('browser check unavailable: run  pip install playwright --break-system-packages  (cloud sessions use Chrome at $CHROME_PATH; elsewhere also run: playwright install chromium)')
        return []
    grade = pkg['course']['grade']
    course_id = pkg['course']['id']
    need = []           # (file, reason)
    seen_layouts = set()
    os.makedirs(shots, exist_ok=True)
    for f in os.listdir(shots):
        if f.endswith('.png'):
            os.unlink(os.path.join(shots, f))
    with sync_playwright() as p:
        b = p.chromium.launch(**({'executable_path': os.environ['CHROME_PATH']} if os.environ.get('CHROME_PATH') else {}))
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1)
        ctx.add_init_script(STUB)
        errs = []

        def page(url):
            pg = ctx.new_page()
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + os.path.abspath(url))
            pg.wait_for_timeout(250)
            return pg

        def child(pg):
            pg.click('[data-act="add-profile"]'); pg.fill('#f-name', 'سارة')
            pg.click('[data-act="form-set"][data-f="gender"][data-v="f"]')
            pg.click('[data-act="form-set"][data-f="grade"][data-v="%d"]' % grade)
            pg.click('[data-act="save-profile"]'); pg.wait_for_timeout(80)

        # ---- 5a: add the file through the parent panel of an empty engine
        pg = page(engine)
        child(pg)
        if not pg.query_selector('[data-act="parent"]'):
            pg.evaluate('() => 0')
        hook = lambda js: pg.evaluate('() => { const h = window.__hudhud; return ' + js + '; }')
        try:
            if not pg.query_selector('[data-act="parent"]'):
                if pg.query_selector('[data-act="open-course"]'):
                    pg.click('[data-act="open-course"]'); pg.click('[data-act="nav"][data-to="me"]')
            pg.click('[data-act="parent"]')
            g = hook('h.gate()')
            pg.fill('#gate-in', str(g['a'] * g['b'])); pg.click('[data-act="gate-submit"]')
            if pg.query_selector('[data-act="parent-tab"][data-tab="courses"]'):    # engine 3.3: the panel has tabs
                pg.click('[data-act="parent-tab"][data-tab="courses"]')
            with open(pkg_path, encoding='utf-8') as f:
                text = f.read()
            # set the pasted text directly: typing a whole course (MBs) into the box times out
            pg.evaluate('''(t) => { const e = document.querySelector('#pkg-in'); e.value = t;
                e.dispatchEvent(new Event('input', {bubbles: true})); }''', text)
            pg.click('[data-act="pkg-check"]'); pg.wait_for_timeout(100)
            plan = hook('h.state().parent.plans')[0]
            if plan['errors']:
                rep.bad('the engine refuses the file: ' + '; '.join(plan['errors'][:3]))
            else:
                pg.click('[data-act="pkg-add"]'); pg.wait_for_timeout(100)
                c = [x for x in hook('h.courses().map(c => ({id: c.id, n: c.lessonsFlat.length}))') if x['id'] == course_id]
                nl = sum(len(x['unit']['lessons']) for x in pkg['units'])
                if c and c[0]['n'] == nl:
                    rep.ok('added through the parent panel of an empty engine (%d lessons)' % nl)
                else:
                    rep.bad('the file was not added with all its lessons')
        except Exception as e:  # noqa
            rep.bad('adding the file through the parent panel failed: %s' % str(e)[:200])
        pg.close()

        # ---- 5b: play every lesson in the preview
        pg = page(preview)
        child(pg)
        cur = lambda: pg.evaluate('() => { const c = window.__hudhud.current(); return c && {ex: c.ex, ui: c.ui, phase: c.phase, ok: !!(c.result && c.result.ok)}; }')

        def c(sel):
            pg.click(sel); pg.wait_for_timeout(45)
        n = [0]

        def shot(name, reason):
            n[0] += 1
            path = os.path.join(shots, '%02d-%s.png' % (n[0], name))
            pg.wait_for_timeout(150)
            pg.screenshot(path=path)
            need.append((path, reason))

        shown = set()       # a picture is shown for review once, at its first screen
        c('[data-act="open-course"]')
        guide_new = [m for m in meta['guide_images'] if m.get('new')] if meta else []
        if guide_new or (meta is None and any('svg' in g for x in pkg['units'] for g in x['unit'].get('guide', []) if isinstance(g, dict))):
            c('[data-act="guide"]')
            imgs = [el for el in pg.query_selector_all('svg[role="img"]')
                    if el.evaluate('e => !!e.querySelector(":scope > rect[fill=\'#FFF8EE\']")')]
            gm = meta['guide_images'] if meta else [{'new': True, 'reason': 'guide picture'} for _ in imgs]
            for i, (el, m) in enumerate(zip(imgs, gm)):
                key = el.get_attribute('aria-label') or str(i)
                if not m.get('new') or key in shown:
                    continue
                shown.add(key)
                el.scroll_into_view_if_needed()
                shot('guide-%d' % (i + 1), 'unit guide: ' + m['reason'])
            c('[data-act="guide-back"]')
        def run_pass(sup):
            """play every lesson; sup=True plays it again as a child in support mode (engine 3.3)"""
            tag = ' (support mode)' if sup else ''
            played, fit_fail, seen_sup = 0, 0, 0
            if sup:
                pg.evaluate('() => { const h = window.__hudhud; h.store().profiles.forEach((p) => { p.support = true; }); }')
            for x in pkg['units']:
                for les in x['unit']['lessons']:
                    c('.node[data-act="node"][data-kind="lesson"][data-id="%s"]' % les['id'])
                    for _ in range(200):
                        k = cur()
                        if not k:
                            break
                        ex = k['ex']
                        m = (meta or {}).get('exercises', {}).get((les['id'], ex['id']), {}) if meta else {}
                        reasons = []
                        img = m.get('img') if meta else ({'new': True, 'reason': 'picture (no .hud: cannot tell new from approved)'} if ex.get('svg') else None)
                        if img and img.get('new') and not sup:
                            mm = re.search(r'aria-label="([^"]*)"', ex['svg'])
                            key = mm.group(1) if mm else ex['svg'][:400]
                            if key not in shown:
                                shown.add(key)
                                reasons.append(img['reason'])
                        lk = layout_key(ex)
                        if lk not in REVIEWED and lk not in seen_layouts and not m.get('old') and not sup:
                            reasons.append('new layout: ' + ' + '.join(lk))
                            seen_layouts.add(lk)
                        if m.get('raw') and not sup:
                            reasons.append('raw line')
                        if ex['type'] in STEP_TYPES:
                            if ex.get('supportOnly'):
                                seen_sup += 1
                            if ex['type'] == 'show':
                                for _ in range(len(ex['steps']) - 1):
                                    c('[data-act="step-next"]')
                            if reasons:
                                shot('%s-%s' % (les['id'], ex['id']), '; '.join(reasons))
                            c('[data-act="step-next"]')
                            continue
                        fit = pg.evaluate(FIT_JS)
                        if not fit['ok']:
                            fit_fail += 1
                            rep.bad('%s %s%s: not all on screen without scrolling (%s) — use a smaller picture%s' % (
                                les['id'], ex['id'], tag, ', '.join(fit['bad']), ' or shorter support text' if sup else ''))
                            reasons.append('does not fit the screen' + tag)
                        if reasons:
                            shot('%s-%s%s' % (les['id'], ex['id'], '-support' if sup else ''), '; '.join(reasons))
                        answer(pg, c, k)
                        after = cur()
                        if not (after and after['phase'] == 'feedback' and after['ok']):
                            rep.bad('%s %s%s: the engine did not accept the answer key' % (les['id'], ex['id'], tag))
                            break
                        played += 1
                        c('[data-act="next"]')
                    if pg.query_selector('[data-act="done-continue"]'):
                        c('[data-act="done-continue"]')
                    else:
                        rep.bad('%s%s: the lesson did not reach its end' % (les['id'], tag))
            total = sum(1 for x in pkg['units'] for l in x['unit']['lessons'] for e in l['exercises'] if e['type'] not in STEP_TYPES)
            if played == total:
                rep.ok('played every lesson%s: %d/%d answer keys accepted by the engine' % (tag, played, total))
            if not fit_fail:
                rep.ok('every question fits a 390x844 screen%s: options, cards and the check button without scrolling' % tag)
            if sup:
                want = sum(1 for x in pkg['units'] for l in x['unit']['lessons'] for e in l['exercises'] if e.get('supportOnly'))
                (rep.ok if seen_sup == want else rep.bad)('support mode shows its %d support steps (seen %d)' % (want, seen_sup))

        run_pass(False)
        if has_support(pkg):
            run_pass(True)
        if errs:
            rep.bad('page errors: ' + ' | '.join(errs[:3]))
        b.close()
    return need


def answer(pg, c, k):
    ex, t = k['ex'], k['ex']['type']
    pick = lambda i: c('[data-act="pick"][data-i="%d"]' % i)
    if t in ('multiple_choice', 'listen_choice', 'picture_choice'):
        pick(ex['answer'])
    elif t == 'true_false':
        pick(1 if ex['answer'] else 0)
    elif t == 'fill_blank':
        pick(ex['options'].index(ex['answer']))
    elif t == 'classify':
        pick(ex['categories'].index(ex['answer']))
    elif t == 'find_error':
        pick(ex['errorIndex'])
    elif t == 'order':
        for i in range(len(ex['items'])):
            c('[data-act="tile-add"][data-i="%d"]' % i)
    elif t == 'number_input':
        for d in str(ex['answer']):
            c('[data-act="key"][data-d="%s"]' % d)
    elif t == 'matching':
        for i in range(len(ex['pairs'])):
            c('[data-act="m-left"][data-i="%d"]' % i); c('[data-act="m-right"][data-i="%d"]' % i)
        return
    elif t == 'sequence':
        for i in range(len(k['ui']['placed']), len(ex['lines'])):
            c('[data-act="seq-add"][data-i="%d"]' % i)
    elif t == 'word_bank':
        ui = k['ui']
        used = set(ui['placed'])
        for slot in ex['answer'][len(ui['placed']):]:
            w = (slot[1] if len(slot) > 1 else slot[0]) if isinstance(slot, list) else slot   # personal: any alternative
            w = w.replace('{name}', 'سارة')
            i = [j for j, tt in enumerate(ui['tiles']) if tt == w and j not in used][0]
            used.add(i)
            c('[data-act="wb-add"][data-i="%d"]' % i)
    elif t == 'sort':
        for i, it in enumerate(ex['items']):
            c('[data-act="sort-item"][data-i="%d"]' % i); c('.sort-bin-head[data-b="%d"]' % ex['bins'].index(it['bin']))
    c('[data-act="check"]')


# ---------------------------------------------------------------- main
def engine_tests(rep):
    """Full engine suite (jsdom, 189 + 27 checks): only when engine/src changed."""
    r = subprocess.run(['bash', os.path.join(HERE, 'setup.sh'), '--engine'], capture_output=True, text=True)
    print((r.stdout + r.stderr).strip())
    work = os.path.abspath(os.path.join(HERE, '..', 'engine', 'tools'))
    os.makedirs('/tmp/empty', exist_ok=True)  # an empty packs folder for the blank engine
    model = os.path.abspath(os.path.join(HERE, '..', 'examples', 'model-lesson', 'english-g4-model.hudhud.json'))
    for cmd in (['node', 'build.js', '--out', '../dist/test.html'], ['node', 'test_harness.js', '../dist/test.html'],
                ['node', 'build.js', '--packs', '/tmp/empty', '--no-samples', '--out', '../dist/engine.html'],
                ['node', 'test_import.js', '../dist/engine.html', model]):
        r = subprocess.run(cmd, cwd=work, capture_output=True, text=True)
        last = [l for l in (r.stdout + r.stderr).strip().split('\n') if l.strip()]
        (rep.ok if r.returncode == 0 else rep.bad)(' '.join(cmd[1:3]) + ': ' + (last[-1] if last else ''))
    return rep


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description='check a Hudhud lesson in one command')
    ap.add_argument('lesson', nargs='?')
    ap.add_argument('--prev')
    ap.add_argument('--out', default='deliver')
    ap.add_argument('--shots', default='shots')
    ap.add_argument('--no-browser', action='store_true')
    ap.add_argument('--engine', action='store_true', help='run the full engine test suite (needs npm/jsdom)')
    a = ap.parse_args(argv)
    rep = Report()
    if a.engine:
        engine_tests(rep)
        return 1 if rep.errors else 0
    if not a.lesson:
        ap.error('give a lesson file')
    meta = None
    if a.lesson.endswith('.hud') or a.lesson.endswith('.txt'):
        try:
            pkg, meta = hud.convert(a.lesson, a.prev)
        except hud.HudError as e:
            print('❌ ' + str(e))
            return 1
        base = '%s-%s' % (meta['course'], meta['unit'])
        out = hud.save(pkg, os.path.join(a.out, base + '.hudhud.json'))
        st = hud.stats(pkg)
        rep.ok('converted -> %s (%s)' % (out, '; '.join('%(lesson)s: %(steps)d steps, %(scored)d questions, %(guided)d guided, '
                                                         'production %(production)d%%' % s for s in st)))
        if meta['people_new']:
            rep.info('new people (pictures shown for review; once approved, add the line to the registry in 04 with): '
                     + ', '.join('%s ok: %s' % (p, meta['people_fp'][p]) for p in meta['people_new']))
        prev = meta['prev'] or a.prev
    else:
        out = a.lesson
        with open(out, encoding='utf-8') as f:
            pkg = json.load(f)
        base = os.path.basename(out).replace('.hudhud.json', '').replace('.json', '')
        prev = a.prev
    code, msg = node('validate.js', os.path.abspath(out))
    (rep.ok if code == 0 else rep.bad)('validator: ' + ' / '.join(l.strip() for l in msg.split('\n') if l.strip()))
    if prev:
        ok, msg = hud.scoped_compare(prev, os.path.abspath(out))
        (rep.ok if ok else rep.bad)('published questions: ' + msg.replace('✅ ', '').replace('❌ ', ''))
        with open(prev, encoding='utf-8') as f:
            pv = {x['unit']['id']: x for x in json.load(f)['units']}
        lost = [x['unit']['id'] for x in pkg['units'] if x['unit']['id'] in pv
                and has_support({'units': [pv[x['unit']['id']]]}) and not has_support({'units': [x]})]
        if lost:
            rep.bad('%s: the course file has a support layer (support mode) for this unit and the new file drops it — '
                    'rebuild the layer with the subject\'s support tools (see its style file) before delivery' % ', '.join(lost))
    elif meta and meta['old']:
        rep.bad('old lines without a course file to compare with')
    lint(pkg, rep, meta)
    if a.no_browser:
        return 1 if rep.errors else 0
    tmp = tempfile.mkdtemp()
    shutil.copy(out, os.path.join(tmp, base + '.json'))
    title = 'هُدهود · ' + pkg['units'][0]['unit']['title']
    preview = os.path.abspath(os.path.join(a.out, base + '-preview.html'))
    code, msg = node('build.js', '--packs', tmp, '--no-samples', '--ns', 'preview', '--title', title, '--out', preview)
    if code:
        rep.bad('preview build: ' + msg); return 1
    empty = tempfile.mkdtemp()
    engine = os.path.join(tmp, 'engine.html')
    code, msg = node('build.js', '--packs', empty, '--no-samples', '--out', engine)
    if code:
        rep.bad('engine build: ' + msg); return 1
    rep.ok('preview -> ' + os.path.relpath(preview))
    need = play(os.path.abspath(out), preview, engine, pkg, meta, a.shots, rep)
    print('')
    if need:
        print('👁  screens to look at yourself (%d):' % len(need))
        for path, reason in need:
            print('   %s  — %s' % (path, reason))
    else:
        print('👁  no screen needs a human eye (no new layouts or pictures)')
    print('')
    print(('❌ %d problem(s)' % rep.errors if rep.errors else '🎉 all checks passed') + (', %d warning(s)' % rep.warnings if rep.warnings else ''))
    return 1 if rep.errors else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
