"""Tiny pixel-art engine for World Forge textures (16x16, vanilla/Create scale).

Style rules (the "Forgeworks" look, see docs/texture-style.md):
- 5-tone ramps per material, light from the top-left.
- Items: shaded silhouettes with a coloured outline (darkest tone of the touching material), no pure black.
- Blocks: low-contrast noise base, bevelled panels, a few crisp details. Void violet is the only glow colour
  apart from each stage's signature hue.
"""
import random
from PIL import Image

def hx(s):
    s = s.lstrip('#')
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)) + (255,)

def ramp(*hexes):
    return [hx(h) for h in hexes]

# ---------------------------------------------------------------- palette (dark -> light)
P = {
    'steel':   ramp('#15171f', '#232633', '#343849', '#4c5367', '#737c94'),
    'steel_l': ramp('#2a2e3b', '#3e4456', '#58607a', '#7b849e', '#a6aec4'),
    'brass':   ramp('#3e260e', '#6e4519', '#a8722a', '#d9a646', '#f7de8c'),
    'copper':  ramp('#3f1b12', '#77341f', '#b35c37', '#de8c59', '#f6c39b'),
    'iron':    ramp('#33363d', '#585d68', '#868c98', '#b6bcc7', '#e8ebf0'),
    'void':    ramp('#1c0e3a', '#3b1d78', '#6838cc', '#9b6dff', '#dccbff'),
    'rock':    ramp('#29252a', '#3f3a3e', '#57504f', '#716865', '#8f8580'),
    'slag':    ramp('#1d1712', '#30261d', '#46382a', '#5f4c38', '#7a6650'),
    'inert':   ramp('#2c2c35', '#45454f', '#5f5f6b', '#7d7d8a', '#a0a0ad'),
    'crust':   ramp('#4a220c', '#83401a', '#c27530', '#e9a65a', '#ffd99a'),
    'flow':    ramp('#0c2534', '#174a64', '#2683a6', '#4dbcd6', '#a6ecf4'),
    'air':     ramp('#34465a', '#62809e', '#9fbcd6', '#d3e5f3', '#ffffff'),
    'life':    ramp('#15330f', '#295d1d', '#46962f', '#7bcc4b', '#c3ee88'),
    'genesis': ramp('#4f3207', '#91630e', '#d39f1d', '#ffd748', '#fff6c2'),
    'reso':    ramp('#09332f', '#12645b', '#21a594', '#4fe0ca', '#b8fff1'),
    'bio':     ramp('#1f2c0f', '#3a5418', '#5d8226', '#86ad3a', '#b8d66a'),
    'fuel':    ramp('#2b2a0c', '#545214', '#8a861f', '#c2bb35', '#ece17a'),
    'pale':    ramp('#4a4636', '#7a7458', '#aba584', '#d6d2b4', '#f6f4e2'),
    'glass':   ramp('#2b3a48', '#47607a', '#7d9cb8', '#b9d2e6', '#eef7ff'),
    'paper':   ramp('#5a5246', '#8a7f6c', '#b8ad96', '#ddd4bf', '#f6f1e3'),
    'flesh':   ramp('#3a1414', '#6a2620', '#a34636', '#d07a5c', '#f0b496'),
    'bone':    ramp('#5a5444', '#8c856c', '#bdb697', '#e2dcc0', '#fbf8ea'),
    'red':     ramp('#3a0c10', '#6e1a1e', '#b0302c', '#e0604a', '#ffa88a'),
    'ember':   ramp('#3a0e05', '#7a2208', '#c94a10', '#f08a2a', '#ffd270'),
    'ash':     ramp('#1e1d1f', '#323034', '#4a474b', '#666266', '#8a8589'),
    'wood':    ramp('#2e1f12', '#4e3520', '#73512f', '#9a7444', '#c49e66'),
    'clay':    ramp('#3a2a22', '#5e4436', '#866250', '#ab8670', '#d0ad98'),
    'soil':    ramp('#1f160f', '#35261a', '#4f3a27', '#6b5136', '#8a6c4a'),
    'brick':   ramp('#3a1a12', '#62301f', '#8c4a30', '#b06a48', '#d29270'),
    'storm':   ramp('#2a3050', '#4a5a92', '#8098d8', '#c0d0ff', '#ffffff'),
    'sea':     ramp('#0a1e3a', '#123866', '#1d5a94', '#2f86bc', '#6ab8e0'),
    'sand':    ramp('#7a6a4a', '#a08e64', '#c4b282', '#dccca0', '#f0e6c4'),
    'moss':    ramp('#1d300f', '#2f4d18', '#466e24', '#5f8f30', '#86b448'),
    'leaf':    ramp('#12300f', '#1e4c18', '#2f6e24', '#47963a', '#78c25c'),
    'petri':   ramp('#3a3530', '#5a524a', '#7f766a', '#a49a8a', '#c8bfae'),
    'shelf':   ramp('#0c2226', '#163a40', '#22565c', '#33747a', '#58a0a0'),
}

def mix(c1, c2, t):
    return tuple(int(round(c1[i] * (1 - t) + c2[i] * t)) for i in range(3)) + (255,)

def darker(c, f=0.75):
    return tuple(int(c[i] * f) for i in range(3)) + (c[3],)

# ---------------------------------------------------------------- sprites
class Sprite:
    """ASCII sprite. legend: char -> (ramp_name, base_tone, flags).
    flags: 'a' auto shade (default), 'f' flat (no shading), 'g' glow (no outline darkening, bright core),
           'r' rough (random +-1 noise), 'n' no outline against empty pixels."""

    def __init__(self, rows, legend, seed=1, outline=True):
        assert len(rows) == 16, len(rows)
        self.rows = [r.ljust(16, '.')[:16] for r in rows]
        self.legend = legend
        self.seed = seed
        self.outline = outline

    def at(self, x, y):
        if 0 <= x < 16 and 0 <= y < 16:
            return self.rows[y][x]
        return '.'

    def render(self):
        rnd = random.Random(self.seed)
        img = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
        px = img.load()
        filled = lambda x, y: self.at(x, y) not in '. '
        for y in range(16):
            for x in range(16):
                ch = self.at(x, y)
                if ch in '. ':
                    continue
                spec = self.legend[ch]
                rname, tone = spec[0], spec[1]
                flags = spec[2] if len(spec) > 2 else 'a'
                r = P[rname] if isinstance(rname, str) else rname
                t = tone
                if 'f' not in flags and 'g' not in flags and 'c' not in flags:
                    up, left = self.at(x, y - 1), self.at(x - 1, y)
                    down, right = self.at(x, y + 1), self.at(x + 1, y)
                    if up != ch or left != ch:
                        t += 1
                    if down != ch or right != ch:
                        t -= 1
                    if (down != ch and right != ch):
                        t -= 0  # corner already darkened once
                if 'c' in flags:
                    x0 = x
                    while self.at(x0 - 1, y) == ch: x0 -= 1
                    x1 = x
                    while self.at(x1 + 1, y) == ch: x1 += 1
                    u = (x - x0) / max(1, x1 - x0)
                    t = tone + (1 if u < 0.34 else 0 if u < 0.7 else -1)
                    if x1 - x0 >= 3 and x == x0 + max(1, (x1 - x0) // 4): t += 1
                if 'g' in flags:
                    # glow: brighter towards region centre
                    same = sum(1 for dx in (-1, 0, 1) for dy in (-1, 0, 1) if self.at(x + dx, y + dy) == ch)
                    t = tone + (1 if same == 9 else 0)
                if 'r' in flags:
                    t += rnd.choice((-1, 0, 0, 0, 1))
                t = max(0, min(4, t))
                px[x, y] = r[t]
        if self.outline:
            out = img.copy()
            opx = out.load()
            for y in range(16):
                for x in range(16):
                    if filled(x, y):
                        continue
                    touching = []
                    for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
                        c = self.at(x + dx, y + dy)
                        if c not in '. ':
                            touching.append(c)
                    if not touching:
                        continue
                    # Sprites are drawn with their own outline cells; this pass only runs for outline=True
                    # sprites drawn without one (we don't use it: outlines are part of the art below).
            img = out
        return img

def outline_pass(img, strength=0.55):
    """Adds a 1px coloured outline outside the silhouette (darkened neighbour colour).
    Used for items so every sprite reads against inventory grey like vanilla items."""
    src = img.load()
    out = img.copy()
    o = out.load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            if src[x, y][3]:
                continue
            ns = [src[x + dx, y + dy] for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1))
                  if 0 <= x + dx < w and 0 <= y + dy < h and src[x + dx, y + dy][3]]
            if ns:
                c = min(ns, key=lambda c: c[0] + c[1] + c[2])
                o[x, y] = darker(c, strength)
    return out

def upscale(img, k):
    return img.resize((img.width * k, img.height * k), Image.NEAREST)
