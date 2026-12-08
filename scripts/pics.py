# -*- coding: utf-8 -*-
"""pics: purposeful SVG picture templates for Hudhud lessons.

The drawing primitives (head, person, pill, text, svg) are the model lesson's functions, unchanged,
so the templates reproduce the model lesson's pictures byte for byte.
Templates are called by name from the compact lesson format (hud.py):

    closeup  P                      close-up face (width 196): eye colour, hair
    person   P [ruler]              full body (width 216), optional height ruler
    scene    P1 P2 ...              everyone full body with name tags (width 404)
    faces_row P1 P2 ...             row of faces with tags, half a scene's height (width 404)
    heads    P1 "cap1" P2 "cap2"    big heads with an English caption under each (width 404)
    two_sides P left: is right: "has got" word: tall hair: "black hair" eyes: "green eyes"
                                    rule board: body word (left) vs things you have (right)
    split    left: is right: "has got" L: "tall / short" R: "hair / eyes"
                                    text-only two-sided rule board
    steps    w1 w2 w3 [icons: height,colours,hair]
                                    numbered cards with arrows (an order rule)

Persons come from @person lines (see references/hud-format.md); their features never change.
"""
import hashlib
import math

INK = '#25304F'
BG = '#FFF8EE'
HAIR = {'black': ('#23232B', '#23232B'), 'brown': ('#7B4A2B', '#5E361E'), 'blond': ('#F4C542', '#C99A1C'), 'white': ('#F7F7F7', '#9AA3B5')}
EYE = {'green': '#2FA35A', 'blue': '#3B82F6', 'brown': '#7B4A2B'}
BLUE, BLUE_BG, ORANGE, ORANGE_BG = '#2E5BD7', '#DCE8FF', '#C2570B', '#FFE7D1'
F = lambda v: ('%.1f' % v).rstrip('0').rstrip('.')


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def svg(w, h, body, label, disp=None):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" role="img" aria-label="%s">'
            '<rect x="1" y="1" width="%d" height="%d" rx="18" fill="%s"/>%s</svg>') % (
        w, h, disp or w, esc(label).replace('"', '&quot;'), w - 2, h - 2, BG, body)


def text(x, y, s, size=15, color=INK, weight=700, anchor='middle'):
    return '<text x="%s" y="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s" font-family="inherit">%s</text>' % (
        F(x), F(y), size, weight, color, anchor, esc(s))


def head(cx, cy, r, skin, hair, style, eye, glasses=False):
    """A face from the front. style: short | long | curly"""
    hf, hs = HAIR[hair]
    sw = max(1.6, r * 0.05)
    out = []
    if style == 'long':
        out.append('<path d="M%s,%s Q%s,%s %s,%s L%s,%s Q%s,%s %s,%s Z" fill="%s" stroke="%s" stroke-width="%s"/>' % (
            F(cx - r * 1.08), F(cy - r * 0.1), F(cx - r * 1.22), F(cy + r * 1.75), F(cx - r * 0.55), F(cy + r * 1.7),
            F(cx + r * 0.55), F(cy + r * 1.7), F(cx + r * 1.22), F(cy + r * 1.75), F(cx + r * 1.08), F(cy - r * 0.1), hf, hs, F(sw)))
    for sx in (-1, 1):
        out.append('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (F(cx + sx * r * 0.98), F(cy + r * 0.12), F(r * 0.2), skin, INK, F(sw)))
    out.append('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (F(cx), F(cy), F(r), skin, INK, F(sw)))
    if style == 'curly':
        for i in range(9):
            ang = 3.1416 * (0.05 + 0.9 * i / 8)
            px, py = cx - math.cos(ang) * r * 0.9, cy - math.sin(ang) * r * 0.78 - r * 0.12
            out.append('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (F(px), F(py), F(r * 0.3), hf, hs, F(sw * 0.8)))
    else:
        out.append('<path d="M%s,%s C%s,%s %s,%s %s,%s C%s,%s %s,%s %s,%s Z" fill="%s" stroke="%s" stroke-width="%s"/>' % (
            F(cx - r * 1.03), F(cy - r * 0.02), F(cx - r * 1.08), F(cy - r * 1.32), F(cx + r * 1.08), F(cy - r * 1.32),
            F(cx + r * 1.03), F(cy - r * 0.02), F(cx + r * 0.55), F(cy - r * 0.62), F(cx - r * 0.55), F(cy - r * 0.62),
            F(cx - r * 1.03), F(cy - r * 0.02), hf, hs, F(sw)))
    for sx in (-1, 1):
        ex, ey = cx + sx * r * 0.36, cy + r * 0.08
        out.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#FFFFFF" stroke="%s" stroke-width="%s"/>' % (F(ex), F(ey), F(r * 0.19), F(r * 0.16), INK, F(sw * 0.7)))
        out.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (F(ex), F(ey + r * 0.01), F(r * 0.115), EYE[eye]))
        out.append('<circle cx="%s" cy="%s" r="%s" fill="#1B1B1F"/>' % (F(ex), F(ey + r * 0.01), F(r * 0.05)))
        out.append('<circle cx="%s" cy="%s" r="%s" fill="#FFFFFF"/>' % (F(ex + r * 0.04), F(ey - r * 0.03), F(r * 0.03)))
        out.append('<path d="M%s,%s Q%s,%s %s,%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (
            F(ex - r * 0.17), F(ey - r * 0.25), F(ex), F(ey - r * 0.34), F(ex + r * 0.17), F(ey - r * 0.25), INK, F(sw * 0.8)))
        if glasses:
            out.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (F(ex), F(ey), F(r * 0.27), INK, F(sw * 0.9)))
    if glasses:
        out.append('<path d="M%s,%s L%s,%s" stroke="%s" stroke-width="%s"/>' % (F(cx - r * 0.09), F(cy + r * 0.06), F(cx + r * 0.09), F(cy + r * 0.06), INK, F(sw * 0.9)))
    for sx in (-1, 1):
        out.append('<circle cx="%s" cy="%s" r="%s" fill="#F28B8B" opacity="0.35"/>' % (F(cx + sx * r * 0.55), F(cy + r * 0.42), F(r * 0.14)))
    out.append('<path d="M%s,%s Q%s,%s %s,%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (
        F(cx - r * 0.24), F(cy + r * 0.48), F(cx), F(cy + r * 0.68), F(cx + r * 0.24), F(cy + r * 0.48), INK, F(sw)))
    return ''.join(out)


def person(cx, floor, height, skin, hair, style, eye, cloth, dress=False, glasses=False, thin=False):
    """A full body: the real height shows (evidence for tall / short)."""
    r = height * 0.14
    hy = floor - height + r
    top = hy + r * 0.95
    hip = floor - height * 0.36
    bw = r * (1.45 if thin else 1.9)
    out = []
    for sx in (-1, 1):
        out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="#3A4466" stroke="%s" stroke-width="2"/>' % (
            F(cx + sx * bw * 0.28 - r * 0.22), F(hip - 2), F(r * 0.44), F(floor - hip + 2), F(r * 0.18), INK))
    for sx in (-1, 1):
        out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="2"/>' % (
            F(cx + sx * (bw / 2 + r * 0.12) - r * 0.18), F(top + r * 0.1), F(r * 0.36), F((hip - top) * 0.92), F(r * 0.18), cloth, INK))
    if dress:
        out.append('<path d="M%s,%s L%s,%s L%s,%s L%s,%s Z" fill="%s" stroke="%s" stroke-width="2" stroke-linejoin="round"/>' % (
            F(cx - bw / 2), F(top), F(cx + bw / 2), F(top), F(cx + bw * 0.72), F(hip + height * 0.1), F(cx - bw * 0.72), F(hip + height * 0.1), cloth, INK))
    else:
        out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="2"/>' % (
            F(cx - bw / 2), F(top), F(bw), F(hip - top + 4), F(r * 0.35), cloth, INK))
    out.append(head(cx, hy, r, skin, hair, style, eye, glasses))
    return ''.join(out)


def pill(x, y, label, fill, color):
    w = 16 + len(label) * 9.5
    return '<rect x="%s" y="%s" width="%s" height="30" rx="15" fill="%s"/>%s' % (F(x - w / 2), F(y - 21), F(w), fill, text(x, y, label, 17, color, 800))


# ---------------------------------------------------------------- persons
PERSON_KEYS = ('name', 'tag', 'tag2', 'h', 'skin', 'hair', 'eyes', 'cloth', 'dress', 'glasses', 'thin', 'ar', 'looks')


class Person(object):
    def __init__(self, pid, f):
        self.id = pid
        self.f = dict(f)
        hair = f.get('hair', '').split()
        if len(hair) != 2 or hair[0] not in HAIR or hair[1] not in ('short', 'long', 'curly'):
            raise ValueError('person %s: hair must be "<%s> <short|long|curly>"' % (pid, '|'.join(HAIR)))
        if f.get('eyes') not in EYE:
            raise ValueError('person %s: eyes must be one of %s' % (pid, ', '.join(EYE)))
        if not f.get('skin'):
            raise ValueError('person %s: skin colour is missing' % pid)
        for k in f:
            if k not in PERSON_KEYS + ('ok',):
                raise ValueError('person %s: unknown field "%s"' % (pid, k))
        self.hair_color, self.style = hair
        self.eyes, self.skin = f['eyes'], f['skin']
        self.cloth = f.get('cloth', '#4A7BD0')
        self.h = float(f['h']) if f.get('h') else 150.0
        if self.h == int(self.h):
            self.h = int(self.h)
        self.dress = 'dress' in f
        self.glasses = 'glasses' in f
        self.thin = 'thin' in f
        self.name = f.get('name', pid)
        self.tag = f.get('tag', self.name)
        self.tag2 = f.get('tag2', '')
        self.ar = f.get('ar', '')
        self.looks = f.get('looks', '')

    def fingerprint(self):
        """6 hex digits over the fixed features. The registry in 04-pictures.md stores it as `ok:`."""
        canon = '|'.join('%s=%s' % (k, self.f[k]) for k in sorted(self.f) if k != 'ok')
        return hashlib.sha1(('%s|%s' % (self.id, canon)).encode('utf-8')).hexdigest()[:6]

    def head(self, cx, cy, r, glasses=True):
        return head(cx, cy, r, self.skin, self.hair_color, self.style, self.eyes, self.glasses and glasses)

    def body(self, cx, floor, height=None):
        return person(cx, floor, self.h if height is None else height, self.skin, self.hair_color, self.style,
                      self.eyes, self.cloth, self.dress, self.glasses, self.thin)


# ---------------------------------------------------------------- templates
def _xs(n, at, lo=48, hi=356):
    if at:
        xs = [float(v) for v in at.replace(',', ' ').split()]
        if len(xs) != n:
            raise ValueError('at: needs %d positions' % n)
        return [int(v) if v == int(v) else v for v in xs]
    if n == 1:
        return [202]
    return [lo + i * (hi - lo) / (n - 1) for i in range(n)]


def _need(kw, key, tpl):
    if not kw.get(key):
        raise ValueError('%s: "%s:" is required (an Arabic description of what the child sees)' % (tpl, key))
    return kw[key]


def t_closeup(people, caps, kw):
    (p,) = people
    body = ['<path d="M78,196 Q80,150 150,146 Q220,150 222,196 Z" fill="%s" stroke="%s" stroke-width="2.5"/>' % (p.cloth, INK)]
    body.append(head(150, 88, 56, p.skin, p.hair_color, p.style, p.eyes, p.glasses))
    body.append(text(150, 222, kw.get('name') or p.name, 16))
    aria = kw.get('aria') or ('وَجْهُ %s مُقَرَّبًا: %s' % (p.ar, p.looks) if p.ar and p.looks else None)
    if not aria:
        raise ValueError('closeup %s: give the person ar: and looks:, or pass aria:' % p.id)
    return svg(300, 236, ''.join(body), aria, disp=196)


def t_person(people, caps, kw):
    (p,) = people
    floor = 226
    body = ['<path d="M24,%d L276,%d" stroke="#E2D6C2" stroke-width="3" stroke-linecap="round"/>' % (floor + 2, floor + 2)]
    body.append(p.body(150, floor, p.h * 196 / 172))
    if 'ruler' in kw:
        body.append('<path d="M232,%d L232,%d" stroke="%s" stroke-width="3"/>' % (floor, floor - 196, ORANGE))
        for i in range(0, 197, 28):
            body.append('<path d="M226,%d L238,%d" stroke="%s" stroke-width="2"/>' % (floor - i, floor - i, ORANGE))
    body.append(text(150, floor + 24, kw.get('name') or p.name, 15))
    return svg(300, 262, ''.join(body), _need(kw, 'aria', 'person'), disp=216)


def t_scene(people, caps, kw):
    floor = 222
    body = ['<path d="M18,%d L386,%d" stroke="#E2D6C2" stroke-width="3" stroke-linecap="round"/>' % (floor + 2, floor + 2)]
    for p, x in zip(people, _xs(len(people), kw.get('at'))):
        body.append(p.body(x, floor))
        body.append(text(x, floor + 22, p.tag, 13))
        if p.tag2:
            body.append(text(x, floor + 38, p.tag2, 12, '#5C6785'))
    return svg(404, 272, ''.join(body), _need(kw, 'aria', 'scene'))


def t_faces_row(people, caps, kw):
    body = []
    for p, x in zip(people, _xs(len(people), kw.get('at'))):
        body.append(p.head(x, 60, 27))
        body.append(text(x, 134, p.tag, 13))
    return svg(404, 150, ''.join(body), _need(kw, 'aria', 'faces_row'))


def t_heads(people, caps, kw):
    n = len(people)
    if len(caps) != n:
        raise ValueError('heads: give a caption after every person: heads P1 "cap 1" P2 "cap 2"')
    gap = min(184, 284.0 / max(n - 1, 1))
    xs = _xs(n, kw.get('at')) if kw.get('at') else [202 + (i - (n - 1) / 2.0) * gap for i in range(n)]
    xs = [int(x) if x == int(x) else x for x in xs]
    body = []
    for p, x, c in zip(people, xs, caps):
        body.append(p.head(x, 84, 46, glasses=False))
        body.append(text(x, 196, c, 15))
    return svg(404, 214, ''.join(body), _need(kw, 'aria', 'heads'))


def t_two_sides(people, caps, kw):
    (p,) = people
    left, right = kw.get('left', 'is'), kw.get('right', 'has got')
    body = ['<path d="M204,18 L204,232" stroke="#D9CFBF" stroke-width="2" stroke-dasharray="6 6"/>']
    body.append(pill(102, 40, left, BLUE_BG, BLUE))
    body.append(person(84, 228, 168, p.skin, p.hair_color, p.style, p.eyes, p.cloth, p.dress, p.glasses, p.thin))
    body.append('<path d="M150,228 L150,60" stroke="%s" stroke-width="3"/><path d="M142,70 L150,58 L158,70" fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (BLUE, BLUE))
    body.append(text(166, 150, _need(kw, 'word', 'two_sides'), 17, BLUE, 800, 'start'))
    body.append(pill(304, 40, right, ORANGE_BG, ORANGE))
    body.append(head(304, 140, 50, p.skin, p.hair_color, p.style, p.eyes))
    if kw.get('hair'):
        body.append('<path d="M268,90 L236,76" stroke="%s" stroke-width="2.5"/>' % ORANGE + text(230, 74, kw['hair'], 14, ORANGE, 800, 'end'))
    if kw.get('eyes'):
        body.append('<path d="M322,146 L352,196" stroke="%s" stroke-width="2.5"/>' % ORANGE + text(352, 214, kw['eyes'], 14, ORANGE, 800))
    return svg(404, 242, ''.join(body), _need(kw, 'aria', 'two_sides'))


def t_split(people, caps, kw):
    lw = [w.strip() for w in _need(kw, 'L', 'split').split('/') if w.strip()]
    rw = [w.strip() for w in _need(kw, 'R', 'split').split('/') if w.strip()]
    n = max(len(lw), len(rw))
    h = 72 + 34 * n
    body = ['<path d="M202,18 L202,%d" stroke="#D9CFBF" stroke-width="2" stroke-dasharray="6 6"/>' % (h - 14)]
    body.append(pill(102, 44, kw.get('left', 'is'), BLUE_BG, BLUE))
    body.append(pill(302, 44, kw.get('right', 'has got'), ORANGE_BG, ORANGE))
    for i, w in enumerate(lw):
        body.append(text(102, 94 + 34 * i, w, 17, BLUE, 800))
    for i, w in enumerate(rw):
        body.append(text(302, 94 + 34 * i, w, 17, ORANGE, 800))
    return svg(404, h, ''.join(body), _need(kw, 'aria', 'split'))


def _icon(name, cx):
    if name == 'height':
        return ('<path d="M%d,50 L%d,104 M%d,58 L%d,48 L%d,58 M%d,96 L%d,106 L%d,96" fill="none" stroke="%s" stroke-width="3" '
                'stroke-linejoin="round" stroke-linecap="round"/>') % (cx, cx, cx - 8, cx, cx + 8, cx - 8, cx, cx + 8, BLUE)
    if name == 'colours':
        return ''.join('<circle cx="%d" cy="78" r="13" fill="%s" stroke="%s" stroke-width="2"/>' % (cx - 27 + j * 27, c, INK)
                       for j, c in enumerate(('#23232B', '#7B4A2B', '#F4C542')))
    if name == 'hair':
        out = []
        for j in range(4):
            x0 = cx - 26 + j * 14
            out.append('<path d="M%d,52 C%d,64 %d,74 %d,86 C%d,96 %d,100 %d,108" fill="none" stroke="#C99A1C" stroke-width="4" stroke-linecap="round"/>' % (
                x0, x0 + 8, x0 - 6, x0 + 2, x0 + 8, x0 + 2, x0 + 4))
        return ''.join(out)
    if name in ('', 'none', '-'):
        return ''
    raise ValueError('steps: unknown icon "%s" (height, colours, hair, none)' % name)


def t_steps(people, caps, kw):
    words = caps
    n = len(words)
    if not 2 <= n <= 4:
        raise ValueError('steps: 2-4 words')
    w = min(112, int((364 - (n - 1) * 13) / n))
    icons = [s.strip() for s in kw.get('icons', '').split(',')] if kw.get('icons') else [''] * n
    cards, arrows = [], []
    for i, word in enumerate(words):
        x = 20 + i * (w + 13)
        cx = x + w // 2
        cards.append('<rect x="%d" y="26" width="%d" height="112" rx="16" fill="#FFFFFF" stroke="%s" stroke-width="2.5"/>' % (x, w, INK))
        cards.append('<circle cx="%d" cy="26" r="15" fill="%s"/>%s' % (cx, INK, text(cx, 32, str(i + 1), 16, '#FFFFFF', 800)))
        cards.append(text(cx, 128, word, 19, INK, 800))
    body = list(cards)
    for i in range(n):
        body.append(_icon(icons[i] if i < len(icons) else '', 20 + i * (w + 13) + w // 2))
    for i in range(n - 1):
        x = 20 + i * (w + 13) + w + 4
        arrows.append('<path d="M%d,82 L%d,82 M%d,76 L%d,82 L%d,88" fill="none" stroke="%s" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>' % (
            x - 2, x + 7, x + 2, x + 7, x + 2, INK))
    return svg(404, 150, ''.join(body + arrows), _need(kw, 'aria', 'steps'))


# name: (function, how many persons (None = any, 0 = none), takes captions, is a composite drawn only for this lesson)
TEMPLATES = {
    'closeup': (t_closeup, 1, False, False),
    'person': (t_person, 1, False, False),
    'scene': (t_scene, None, False, True),
    'faces_row': (t_faces_row, None, False, True),
    'heads': (t_heads, None, True, True),
    'two_sides': (t_two_sides, 1, False, True),
    'split': (t_split, 0, False, True),
    'steps': (t_steps, 0, True, True),
}
FLAGS = ('ruler',)


def render(name, people, caps, kw):
    if name not in TEMPLATES:
        raise ValueError('unknown picture template "%s" (%s)' % (name, ', '.join(sorted(TEMPLATES))))
    fn, npeople, _, _ = TEMPLATES[name]
    if npeople is not None and len(people) != npeople:
        raise ValueError('%s takes %d person(s)' % (name, npeople))
    out = fn(people, caps, kw)
    if len(out) > 60000:
        raise ValueError('%s: picture is over 60,000 characters' % name)
    return out
