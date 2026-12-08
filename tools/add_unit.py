"""Gather unit files of one subject into one course file, on request.
usage: python3 add_unit.py <course>.hudhud.json|- <course>-<unit>.hudhud.json [more units ...] > <course>.hudhud.json
Use - when there is no course file to start from. A unit with the same id replaces the old one; units are
ordered by `order`; the course header comes from the newest file. Written compact (one line), as the game reads it."""
import json, sys
base, adds = sys.argv[1], sys.argv[2:]
d = {'hudhud': 'units/1', 'course': None, 'units': []} if base == '-' else json.load(open(base, encoding='utf-8'))
units = {x['unit']['id']: x for x in d['units']}
for f in adds:
    p = json.load(open(f, encoding='utf-8'))
    if d['course'] and p['course']['id'] != d['course']['id']:
        sys.exit('%s is for %s, not %s' % (f, p['course']['id'], d['course']['id']))
    d['course'] = p['course']
    if p.get('notes'): d['notes'] = p['notes']
    for x in p['units']:
        print(('replaced ' if x['unit']['id'] in units else 'added ') + x['unit']['id'], file=sys.stderr)
        units[x['unit']['id']] = x
d['units'] = sorted(units.values(), key=lambda x: x.get('order', 0))
print('%d units, %d lessons' % (len(d['units']), sum(len(x['unit']['lessons']) for x in d['units'])), file=sys.stderr)
sys.stdout.write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
