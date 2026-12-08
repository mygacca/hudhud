# -*- coding: utf-8 -*-
"""selftest: the quality gate for the compact format. Run after any change to hud.py or pics.py:
    python3 selftest.py
1. the model lesson .hud gives the approved english-g4-model.hudhud.json byte for byte, and passes the validator
2. separators: " | ", " / ", [[masc|fem]], {a/b}, {name}, quoted values and raw lines give the exact JSON expected
3. old lines: a published question comes back unchanged; anything else is refused; a dropped question is caught
4. the person registry: a changed feature is refused
"""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hud, check  # noqa
ROOT = os.path.join(HERE, '..')
MODEL = os.path.join(ROOT, 'examples', 'model-lesson')
fails = []


def ok(cond, msg):
    print(('✅ ' if cond else '❌ ') + msg)
    if not cond:
        fails.append(msg)


def tmpfile(text, suffix='.hud'):
    f = tempfile.NamedTemporaryFile('w', suffix=suffix, delete=False, encoding='utf-8')
    f.write(text); f.close()
    return f.name


def refused(text, words, prev=None):
    try:
        hud.convert(tmpfile(text), prev)
    except hud.HudError as e:
        return all(w in str(e) for w in words)
    return False


# 1. model lesson
pkg, meta = hud.convert(os.path.join(MODEL, 'english-g4-model.hud'))
out = hud.save(pkg, os.path.join(tempfile.mkdtemp(), 'model.hudhud.json'))
ref = os.path.join(MODEL, 'english-g4-model.hudhud.json')
same_bytes = open(out, 'rb').read() == open(ref, 'rb').read()
ref_pkg = json.load(open(ref, encoding='utf-8'))
ok(same_bytes, 'model lesson: byte-identical to the approved english-g4-model.hudhud.json (%d bytes)' % os.path.getsize(ref))
ok(pkg == ref_pkg, 'model lesson: same questions, answers, pictures, guide and inventory (deep compare)')
ex = [e for e in pkg['units'][0]['unit']['lessons'][0]['exercises']]
ok(sum(1 for e in ex if 'svg' in e) == 13 and len({e['svg'] for e in ex if 'svg' in e}) == 10,
   'model lesson: 13 screens with pictures, 10 distinct pictures')
r = subprocess.run(['node', os.path.join(ROOT, 'engine', 'tools', 'validate.js'), out], capture_output=True, text=True)
ok(r.returncode == 0, 'model lesson: validator passes (%s)' % r.stdout.strip().split('\n')[0])

# 2. separators
sp, _ = hud.convert(os.path.join(ROOT, 'tests', 'separators.hud'))
e = {x['id']: x for x in sp['units'][0]['unit']['lessons'][0]['exercises']}
ok(e['t1']['title'] == '[[انْظُرْ|انْظُرِي]]' and e['t1']['text'] == 'نَصٌّ فِيهِ he / she حَرْفِيًّا.',
   'separators: [[masc|fem]] untouched in a title; " / " literal in free text')
ok(e['z1']['question'] == 'Who is [[he|she]]?' and e['z1']['options'] == ['his father', 'his mother', '[[his|her]] sister']
   and e['z1']['answer'] == 0 and e['z1']['explain'] == 'his father',
   'separators: " / " splits options; [[his|her]] inside an option is one option')
ok(e['z1']['instruction'] == '[[اسْتَمِعْ|اسْتَمِعِي]]، ثُمَّ [[اخْتَرْ|اخْتَارِي]]' and e['z1']['bridge'] == 'he / she لَيْسَتْ خِيَارًا هُنَا.'
   and e['z1']['recap'] == 't1', 'separators: " | " splits fields, never inside [[ ]]; recap = last tell')
ok(e['z2']['answer'] == ['My', 'name', 'is', '{name}', 'and', "I'm", ['nine', 'ten'], 'years', 'old.']
   and e['z2']['extra'] == ['have', 'has'] and e['z2']['personal'] is True and e['z2']['given'] == 3
   and e['z2']['explain'] == ' نَبْنِي الْجُمْلَةَ.',
   'separators: {a/b} alternatives, {name} kept, " / " in x:, quoted value keeps its leading space')
ok(e['z3']['question'] == 'Choose a | b' and e['z3']['options'] == ['he / she', 'it'],
   'separators: a raw line carries a literal " | " and an option with " / "')

# 3. old lines
course = dict(ref_pkg)
prev = tmpfile(json.dumps(course, ensure_ascii=False), '.hudhud.json')
head = ('@course %s\n@unit u2 | order: 20 | title: My Family\n' % json.dumps(course['course'], ensure_ascii=False)
        + 'inv:\n' + ''.join('  %s x\n' % i['id'] for i in course['units'][0]['unit']['inventory'])
        + '@lesson u2l1 | What Do They Look Like?\n')
all_old = ''.join('old u2l1 %s\n' % x['id'] for x in course['units'][0]['unit']['lessons'][0]['exercises'])
txt = head + all_old.replace('old u2l1 q3\n', 'old u2l1 q3 | br: جِسْرٌ جَدِيدٌ. | cv: 12.3.1 | rc: t1 | src: ص 12\n')
op, om = hud.convert(tmpfile(txt), prev)
q3 = [x for x in op['units'][0]['unit']['lessons'][0]['exercises'] if x['id'] == 'q3'][0]
orig = [x for x in course['units'][0]['unit']['lessons'][0]['exercises'] if x['id'] == 'q3'][0]
ok({k: v for k, v in q3.items() if k not in hud.OLD_ALLOWED + ('bridge', 'covers', 'recap')} ==
   {k: v for k, v in orig.items() if k not in hud.OLD_ALLOWED + ('bridge', 'covers', 'recap')}
   and q3['bridge'] == 'جِسْرٌ جَدِيدٌ.' and q3['covers'] == ['p12.3.1'] and q3['src'] == 'ص 12',
   'old: the published question comes back unchanged, with only the allowed fields added')
o = hud.save(op, os.path.join(tempfile.mkdtemp(), 'o.hudhud.json'))
good, msg = hud.scoped_compare(prev, o)
ok(good, 'old: compare_packages.js runs on this unit and passes (%s)' % msg.split('\n')[0])
ok(refused(head + 'old u2l1 q3 | ex: something else\n', ['only', 'ex'], prev), 'old: changing explain is refused')
ok(refused(head + 'old u2l1 q3 | x: is\n', ['only'], prev), 'old: changing the distractors is refused')
ok(refused(head + 'old u2l1 q99\n', ['no question q99'], prev), 'old: an unknown question is refused')
ok(refused(head.replace('@lesson u2l1', '@lesson u2l2') + 'old u2l1 q3\n', ['must stay in lesson u2l1'], prev),
   'old: a published question cannot move to another lesson')
dropped = head + all_old.replace('old u2l1 q5\n', '')
dp, _ = hud.convert(tmpfile(dropped), prev)
d = hud.save(dp, os.path.join(tempfile.mkdtemp(), 'd.hudhud.json'))
good, msg = hud.scoped_compare(prev, d)
ok(not good and 'q5' in msg, 'old: a published question left out of the unit is caught by compare_packages.js')
ok(refused(head + 'n1 fill: A ___ b. | x / y\nold u2l1 q3\n', ['--prev'], None), 'old: without the course file it stops and asks for it')

# 4. person registry
src = open(os.path.join(MODEL, 'english-g4-model.hud'), encoding='utf-8').read()
ok(refused(src.replace('hair: black short | eyes: green', 'hair: black short | eyes: blue'), ['father', 'registry']),
   'people: changing a registered feature (father\'s eyes) is refused')

# 5. lint
ok(check.ends_english('ثُمَّ hair.') and check.ends_english('[[انْظُرْ|انْظُرِي]] إِلَى hair')
   and not check.ends_english('صِفَاتٌ فِي الْجِسْمِ ← is') and not check.ends_english('is أَمْ has got؟')
   and not check.ends_english('He is tall.') and not check.ends_english('short هُنَا صِفَةٌ.'),
   'lint: finds Arabic lines ending in English; allows "Arabic ← word" cells, ؟ endings and pure English')

print('')
print('❌ %d failed' % len(fails) if fails else '🎉 quality gate passed')
sys.exit(1 if fails else 0)
