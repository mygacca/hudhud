# fitall.py [rounds]: check every unit in parallel (both modes); raise the compact level of screens that do not fit; stop after 2 clean rounds
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
units = ['u%d' % i for i in range(1, 25)]
clean = 0
for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 6):
    with ThreadPoolExecutor(6) as ex:
        outs = list(ex.map(lambda u: subprocess.run(['./check.sh', u], capture_output=True, text=True).stdout, units))
    bad, other = [], []
    for u, out in zip(units, outs):
        bad += re.findall(r'❌ (\S+) (\S+)(?: \(support mode\))?: not all on screen', out)
        other += ['%s: %s' % (u, l) for l in out.split('\n') if l.startswith('❌') and 'not all on screen' not in l]
    print('round', it + 1, 'unfit:', bad, 'other:', other, flush=True)
    if not bad:
        clean += 1
        if clean == 2: break
        continue
    clean = 0
    c = json.load(open('compact.json'))
    for l, q in set(bad):
        k = l + '/' + q; c[k] = min(3, c.get(k, 0) + 1); print('compact', k, c[k], flush=True)
    json.dump(c, open('compact.json', 'w'), indent=0)
