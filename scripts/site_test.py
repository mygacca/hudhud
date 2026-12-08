#!/usr/bin/env python3
"""End-to-end check of the site version (engine 3.4, build.js --site) in a real browser.

    python3 scripts/site_test.py [site-dir] [--shots <dir>]

Builds the site with scripts/build_site.sh (unless a built site-dir is given), serves it on localhost,
and checks: a new child picks a grade and an extra grade and sees exactly those courses; only those
course files are downloaded; «صفوفي» adds a grade later; a lesson can be played; the parent panel has
no way to add a course; an old profile (3.3, no `more`) still works; the game opens offline after the
first visit (service worker). Uses the session's Chrome ($CHROME_PATH) like check.py.
"""
import functools
import http.server
import json
import os
import subprocess
import sys
import tempfile
import threading

from playwright.sync_api import sync_playwright

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]
shots = None
if '--shots' in args:
    i = args.index('--shots')
    shots = args[i + 1]
    del args[i:i + 2]
    os.makedirs(shots, exist_ok=True)
site = args[0] if args else None
if not site:
    site = tempfile.mkdtemp(prefix='hudhud-site-')
    subprocess.run(['bash', os.path.join(REPO, 'scripts', 'build_site.sh'), site], check=True, stdout=subprocess.DEVNULL)

catalog = json.load(open(os.path.join(site, 'courses', 'index.json'), encoding='utf-8'))['courses']
by_grade = {}
for c in catalog:
    by_grade.setdefault(c['grade'], []).append(c['id'])

fails = []
def ok(name, cond, extra=''):
    print(('✅ ' if cond else '❌ ') + name + ('' if cond else ('  — ' + extra if extra else '')))
    if not cond:
        fails.append(name)

# A stand-in for the Firebase endpoints the engine calls (04b-cloud.js), under /__mock/:
# auth (accounts:signUp, accounts:signInWithPassword), token (refresh), db (users/<uid> GET and PATCH, owner only).
MOCK = {'users': {}, 'tokens': {}, 'refresh': {}, 'docs': {}}
LOCK = threading.Lock()

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass
    def _send(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def _body(self):
        n = int(self.headers.get('Content-Length') or 0)
        return self.rfile.read(n).decode() if n else ''
    def _new_tokens(self, uid):
        idt, rt = 'id-%s-%d' % (uid, len(MOCK['tokens'])), 'rt-%s-%d' % (uid, len(MOCK['refresh']))
        MOCK['tokens'][idt] = uid
        MOCK['refresh'][rt] = uid
        return idt, rt
    def _uid(self):
        h = self.headers.get('Authorization') or ''
        return MOCK['tokens'].get(h[7:]) if h.startswith('Bearer ') else None
    def do_POST(self):
        if not self.path.startswith('/__mock/'):
            return self._send(405, {})
        with LOCK:
            if '/auth/v1/accounts:' in self.path:
                if 'key=test-key' not in self.path:
                    return self._send(400, {'error': {'message': 'API_KEY_INVALID'}})
                d = json.loads(self._body() or '{}')
                email, pw = (d.get('email') or '').lower(), d.get('password') or ''
                if 'accounts:signUp' in self.path:
                    if email in MOCK['users']:
                        return self._send(400, {'error': {'message': 'EMAIL_EXISTS'}})
                    if len(pw) < 6:
                        return self._send(400, {'error': {'message': 'WEAK_PASSWORD : Password should be at least 6 characters'}})
                    MOCK['users'][email] = {'uid': 'u%d' % (len(MOCK['users']) + 1), 'pw': pw}
                u = MOCK['users'].get(email)
                if not u or u['pw'] != pw:
                    return self._send(400, {'error': {'message': 'INVALID_LOGIN_CREDENTIALS'}})
                idt, rt = self._new_tokens(u['uid'])
                return self._send(200, {'idToken': idt, 'refreshToken': rt, 'localId': u['uid'], 'email': email, 'expiresIn': '3600'})
            if '/token/v1/token' in self.path:
                from urllib.parse import parse_qs
                rt = (parse_qs(self._body()).get('refresh_token') or [''])[0]
                uid = MOCK['refresh'].get(rt)
                if not uid:
                    return self._send(400, {'error': {'message': 'INVALID_REFRESH_TOKEN'}})
                idt, rt2 = self._new_tokens(uid)
                return self._send(200, {'id_token': idt, 'refresh_token': rt2, 'expires_in': '3600', 'user_id': uid})
        return self._send(404, {})
    def _doc(self):
        if '/__mock/db/v1/projects/demo/databases/(default)/documents/users/' not in self.path.replace('%28', '(').replace('%29', ')'):
            return None, None
        uid = self.path.rsplit('/', 1)[-1].split('?')[0]
        return uid, self._uid()
    def do_GET(self):
        if not self.path.startswith('/__mock/'):
            return super().do_GET()
        uid, who = self._doc()
        if not uid or who != uid:
            return self._send(403, {'error': {'status': 'PERMISSION_DENIED'}})
        with LOCK:
            d = MOCK['docs'].get(uid)
        return self._send(200, d) if d else self._send(404, {'error': {'status': 'NOT_FOUND'}})
    def do_PATCH(self):
        uid, who = self._doc()
        if not uid or who != uid:
            return self._send(403, {'error': {'status': 'PERMISSION_DENIED'}})
        with LOCK:
            MOCK['docs'][uid] = json.loads(self._body() or '{}')
        return self._send(200, MOCK['docs'][uid])

httpd = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=site))
threading.Thread(target=httpd.serve_forever, daemon=True).start()
URL = 'http://127.0.0.1:%d/' % httpd.server_address[1]

def shot(page, name):
    if shots:
        page.screenshot(path=os.path.join(shots, name + '.png'))

def k(page, key):
    page.click('[data-k="%s"]' % key)

with sync_playwright() as p:
    exe = os.environ.get('CHROME_PATH') or None
    browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
    ctx = browser.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2 if shots else 1)
    page = ctx.new_page()
    errors, packs = [], []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('console', lambda m: m.type == 'error' and errors.append(m.text))
    page.on('response', lambda r: r.status >= 400 and errors.append('%d %s' % (r.status, r.url)))
    page.on('request', lambda r: '/courses/' in r.url and 'index.json' not in r.url and packs.append(r.url.split('/')[-1].split('.')[0]))

    # 1) first visit: welcome, nothing downloaded but the index
    page.goto(URL)
    page.wait_for_selector('[data-k="add"]')
    ok('first visit: welcome screen, no course downloaded yet', not packs, ', '.join(packs))
    ok('site version is on (engine 3.4+)', page.evaluate('window.__hudhud.version') >= '3.4.0' and page.evaluate('window.__hudhud.site().on'))
    shot(page, '01-welcome')

    # 2) new child: grade 4 plus grade 2
    k(page, 'add')
    page.fill('#f-name', 'سلمى')
    k(page, 'fs-gender-f')
    k(page, 'fs-grade-4')
    ok('the form offers the other grades that have courses', page.locator('[data-act="form-more"]').count() == len([g for g in by_grade if g != 4]))
    k(page, 'fm-2')
    want = sorted(by_grade.get(4, []) + by_grade.get(2, []))
    ok('the form lists the courses of both grades, all chosen', sorted(page.eval_on_selector_all('[data-act="form-course"][aria-pressed="true"]',
       'els => els.map(e => e.getAttribute("data-v"))')) == want)
    # the child leaves out one grade-2 course: it is neither shown nor downloaded
    dropped = by_grade[2][-1] if by_grade.get(2) else None
    if dropped:
        k(page, 'fc-' + dropped)
        want = [c for c in want if c != dropped]
    shot(page, '02-form')
    k(page, 'save')
    page.wait_for_selector('[data-act="open-course"]')
    page.wait_for_timeout(300)
    shown = page.eval_on_selector_all('[data-act="open-course"]', 'els => els.map(e => e.getAttribute("data-id"))')
    ok('the child sees the chosen courses of grade 4 and grade 2', sorted(shown) == want, 'shown: %s' % shown)
    ok('only those course files were downloaded (the left-out one is not)', sorted(set(packs)) == want, 'downloaded: %s' % sorted(set(packs)))
    ok('home is grouped by grade', page.locator('.sec-title').count() == 2)
    shot(page, '03-home')

    # 3) play: open the first grade-4 course and answer the first question with its key
    page.click('[data-k="c-%s"]' % by_grade[4][0])
    page.wait_for_selector('.node.current')
    page.click('.node.current')
    page.wait_for_timeout(400)
    cur = page.evaluate('window.__hudhud.current()')
    ok('a lesson starts', bool(cur) and page.evaluate('window.__hudhud.state().screen') == 'lesson')
    shot(page, '04-lesson')
    k(page, 'exit')
    page.wait_for_timeout(200)
    if page.locator('[data-k="m-exit"]').count():
        k(page, 'm-exit')
    page.wait_for_selector('[data-k="nav-me"]')

    # 4) «صفوفي»: add grade 5 later
    packs.clear()
    k(page, 'nav-me')
    k(page, 'my-grades')
    k(page, 'fm-5')
    k(page, 'save')
    page.wait_for_function('window.__hudhud.state().screen !== "loading"')
    ok('«صفوفي» adds grade 5 and downloads only its courses', sorted(set(packs)) == sorted(by_grade.get(5, [])), 'downloaded: %s' % sorted(set(packs)))
    k(page, 'nav-path')
    page.wait_for_timeout(200)
    if page.locator('[data-k="chip"]').count():
        k(page, 'chip')
    page.wait_for_selector('[data-act="open-course"]')
    shown = page.eval_on_selector_all('[data-act="open-course"]', 'els => els.map(e => e.getAttribute("data-id"))')
    ok('…and its courses appear on the home screen', all(c in shown for c in by_grade.get(5, [])), 'shown: %s' % shown)

    # 5) parent panel: no adding, no full-game copy
    k(page, 'parent-subjects')
    g = page.evaluate('window.__hudhud.gate()')
    page.fill('#gate-in', str(g['a'] * g['b']))
    k(page, 'gate-submit')
    k(page, 'tab-courses')
    ok('parent panel: no «اختيار ملف», no file input', page.locator('#pkg-file').count() == 0 and page.locator('[data-k="pkg-pick"]').count() == 0)
    shot(page, '05-parent-courses')
    k(page, 'tab-copy')
    ok('parent panel: transfer code kept, «حفظ لعبة كاملة» removed',
       page.locator('[data-k="export"]').count() == 1 and page.locator('[data-k="lib-standalone"]').count() == 0)

    # 6) offline after the first visit
    page.evaluate('navigator.serviceWorker.ready')
    page.reload()
    page.wait_for_selector('[data-act="open-course"]')
    ctx.set_offline(True)
    page.reload()
    page.wait_for_selector('[data-act="open-course"]', timeout=15000)
    ok('offline: the game and the child\'s courses open from the device', page.locator('[data-act="open-course"]').count() == len(shown))
    shot(page, '06-offline')
    ctx.set_offline(False)
    ok('no script errors', not errors, '; '.join(errors[:3]))

    # 7) a profile saved by 3.3 (no `more`) loads unchanged
    ctx2 = browser.new_context(viewport={'width': 390, 'height': 844})
    pg2 = ctx2.new_page()
    old = {'v': 1, 'activeId': 'p1', 'sound': True, 'profiles': [{'id': 'p1', 'name': 'Old', 'gender': 'm', 'grade': 5, 'avatar': 'cat'}]}
    pg2.add_init_script('localStorage.setItem("hudhud:v1", %s)' % json.dumps(json.dumps(old)))
    pg2.goto(URL)
    pg2.wait_for_selector('[data-act="open-course"]')
    shown2 = pg2.eval_on_selector_all('[data-act="open-course"]', 'els => els.map(e => e.getAttribute("data-id"))')
    ok('an old 3.3 profile (grade 5) loads and sees its grade', sorted(shown2) == sorted(by_grade.get(5, [])), 'shown: %s' % shown2)
    ok('without an accounts setup: no account buttons', page.locator('[data-k="signin"]').count() == 0 and pg2.locator('[data-k="signin"]').count() == 0)
    ctx2.close()

    # 8) accounts (engine 3.5) against a local stand-in for Firebase (MOCK below), set before the page loads
    cfg = {'apiKey': 'test-key', 'projectId': 'demo', 'authBase': URL + '__mock/auth', 'tokenBase': URL + '__mock/token', 'dbBase': URL + '__mock/db'}
    def device():
        c = browser.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2 if shots else 1)
        c.add_init_script('window.__HUDHUD_CLOUD = %s;' % json.dumps(cfg))
        pg = c.new_page()
        pg.on('pageerror', lambda e: errors.append(str(e)))
        return c, pg
    def login(pg, mode, email, pw):
        if mode == 'up' and not pg.locator('[data-k="signup"]').count():
            k(pg, 'signin')            # the child picker has «دخول بحساب»; a new account is one tap further
            k(pg, 'login-mode')
        else:
            k(pg, 'signup' if mode == 'up' else 'signin')
        pg.fill('#l-email', email)
        pg.fill('#l-pw', pw)
        k(pg, 'login-submit')
    def doc(email):
        uid = MOCK['users'].get(email, {}).get('uid')
        raw = MOCK['docs'].get(uid)
        return json.loads(raw['fields']['data']['stringValue']) if raw else None

    errors.clear()
    dA, A = device()
    A.goto(URL)
    A.wait_for_selector('[data-k="signup"]')
    ok('accounts on: welcome offers «إنشاء حساب» and «تسجيل الدخول»', A.locator('[data-k="signin"]').count() == 1)
    shot(A, '07-welcome-accounts')
    login(A, 'up', 'Huda@Test.local', '12')
    A.wait_for_selector('.notice.danger')
    ok('a short password is refused before any call', 'ستة' in A.inner_text('.notice.danger') and not MOCK['users'])
    A.fill('#l-pw', 'secret1')
    k(A, 'login-submit')
    A.wait_for_selector('#f-name')
    ok('a new account goes to the child form', 'huda@test.local' in A.inner_text('main'))
    A.fill('#f-name', 'هدى')
    k(A, 'fs-gender-f')
    k(A, 'fs-grade-4')
    off = by_grade[4][-1]
    k(A, 'fc-' + off)
    shot(A, '08-account-form')
    k(A, 'save')
    A.wait_for_selector('[data-act="open-course"]')
    A.wait_for_function('window.__hudhud.store().profiles[0].acct && true')
    A.wait_for_timeout(2000)
    d = doc('huda@test.local')
    ok('the child is saved in the account (grade 4, one course left out)', bool(d) and d.get('grade') == 4 and d.get('off') == [off], str(d and {'grade': d.get('grade'), 'off': d.get('off')}))
    ok('the password is never kept on the device', 'secret1' not in A.evaluate('localStorage.getItem("hudhud:v1")'))

    # progress made on device A reaches the account
    A.evaluate("""() => { var p = window.__hudhud.store().profiles[0]; p.stars = 7;
      (p.courses['%s'] = p.courses['%s'] || {done: {}, reviews: {}, final: false}).done['x-lesson'] = 1; }""" % (by_grade[4][0], by_grade[4][0]))
    k(A, 'nav-me')
    k(A, 'my-grades')
    k(A, 'fm-2')
    k(A, 'save')
    A.wait_for_timeout(2500)
    d = doc('huda@test.local')
    ok('changes on device A are pushed to the account', bool(d) and d.get('stars') == 7 and d.get('more') == [2], str(d and {'stars': d.get('stars'), 'more': d.get('more')}))

    # device B: wrong password, then the right one, then a second account beside it
    dB, B = device()
    B.goto(URL)
    B.wait_for_selector('[data-k="signin"]')
    login(B, 'in', 'huda@test.local', 'wrong-pass')
    B.wait_for_selector('.notice.danger')
    ok('a wrong password shows a clear message', 'غير صحيحة' in B.inner_text('.notice.danger'))
    B.fill('#l-pw', 'secret1')
    k(B, 'login-submit')
    B.wait_for_selector('[data-act="open-course"]')
    pB = B.evaluate('window.__hudhud.store().profiles[0]')
    ok('device B: the same child, grades and progress come back', pB['name'] == 'هدى' and pB['more'] == [2] and pB['stars'] == 7 and pB['off'] == [off]
       and pB['courses'][by_grade[4][0]]['done'].get('x-lesson') == 1, str({k2: pB.get(k2) for k2 in ('name', 'more', 'stars', 'off')}))
    shownB = B.eval_on_selector_all('[data-act="open-course"]', 'els => els.map(e => e.getAttribute("data-id"))')
    ok('device B: the left-out course stays hidden', off not in shownB)
    k(B, 'switch')
    B.wait_for_selector('.pgrid')
    login(B, 'up', 'sami@test.local', 'secret2')
    B.wait_for_selector('#f-name')
    B.fill('#f-name', 'سامي')
    k(B, 'fs-gender-m')
    k(B, 'fs-grade-5')
    k(B, 'save')
    B.wait_for_selector('[data-act="open-course"]')
    B.wait_for_timeout(1800)
    names = B.evaluate('window.__hudhud.store().profiles.map(p => p.name + "|" + (p.acct && p.acct.email))')
    ok('two accounts signed in on one device, each with its own child', sorted(names) == sorted(['هدى|huda@test.local', 'سامي|sami@test.local']), str(names))
    ok('each account has its own document', (doc('sami@test.local') or {}).get('grade') == 5 and (doc('huda@test.local') or {}).get('grade') == 4)
    k(B, 'switch')
    B.wait_for_selector('.pgrid')
    shot(B, '09-two-accounts')

    # progress from both devices is merged, not overwritten
    B.evaluate("""() => { var p = window.__hudhud.store().profiles.find(q => q.name === 'هدى');
      p.courses['%s'].done['y-lesson'] = 1; }""" % by_grade[4][0])
    B.click('.pgrid .pcard >> nth=0')
    B.wait_for_timeout(2200)
    A.reload()
    A.wait_for_selector('[data-act="open-course"], .node')
    A.wait_for_timeout(1500)
    doneA = A.evaluate('window.__hudhud.store().profiles[0].courses["%s"].done' % by_grade[4][0])
    ok('device A, reopened, has the lessons done on both devices', doneA.get('x-lesson') == 1 and doneA.get('y-lesson') == 1, str(doneA))

    # sign out on device B: the child leaves this device, stays in the account
    B.evaluate('window.__hudhud.store().activeId = window.__hudhud.store().profiles.find(q => q.name === "سامي").id')
    k(B, 'nav-me') if B.locator('[data-k="nav-me"]').count() else None
    if not B.locator('[data-k="logout"]').count():
        B.click('.pgrid .pcard >> nth=1')
        k(B, 'nav-me')
    k(B, 'logout')
    B.wait_for_timeout(800)
    left = B.evaluate('window.__hudhud.store().profiles.map(p => p.name)')
    ok('sign out removes that child from the device only', left == ['هدى'] and doc('sami@test.local') is not None, str(left))
    # the transfer code (parent panel) must not carry the account's sign-in token
    import base64
    if B.locator('[data-k="switch"]').count():
        k(B, 'switch')
    k(B, 'parent')
    g = B.evaluate('window.__hudhud.gate()')
    B.fill('#gate-in', str(g['a'] * g['b']))
    k(B, 'gate-submit')
    k(B, 'tab-copy')
    k(B, 'export')
    code = B.input_value('#code-out')
    payload = base64.b64decode(code[5:]).decode('utf-8')
    ok('the transfer code carries the child but no account or token', 'هدى' in payload and '"acct"' not in payload and 'rt-' not in payload)
    ok('no script errors with accounts', not errors, '; '.join(errors[:3]))
    browser.close()

httpd.shutdown()
print('\n' + ('🎉 site checks passed' if not fails else '❌ %d site check(s) failed' % len(fails)))
sys.exit(1 if fails else 0)
