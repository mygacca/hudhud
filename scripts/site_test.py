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

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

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
    ok('site version is on (engine 3.4)', page.evaluate('window.__hudhud.version') == '3.4.0' and page.evaluate('window.__hudhud.site().on'))
    shot(page, '01-welcome')

    # 2) new child: grade 4 plus grade 2
    k(page, 'add')
    page.fill('#f-name', 'سلمى')
    k(page, 'fs-gender-f')
    k(page, 'fs-grade-4')
    ok('the form offers the other grades that have courses', page.locator('[data-act="form-more"]').count() == len([g for g in by_grade if g != 4]))
    k(page, 'fm-2')
    shot(page, '02-form')
    k(page, 'save')
    page.wait_for_selector('[data-act="open-course"]')
    page.wait_for_timeout(300)
    shown = page.eval_on_selector_all('[data-act="open-course"]', 'els => els.map(e => e.getAttribute("data-id"))')
    want = sorted(by_grade.get(4, []) + by_grade.get(2, []))
    ok('the child sees the courses of grade 4 and grade 2', sorted(shown) == want, 'shown: %s' % shown)
    ok('only those course files were downloaded', sorted(set(packs)) == want, 'downloaded: %s' % sorted(set(packs)))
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
    browser.close()

httpd.shutdown()
print('\n' + ('🎉 site checks passed' if not fails else '❌ %d site check(s) failed' % len(fails)))
sys.exit(1 if fails else 0)
