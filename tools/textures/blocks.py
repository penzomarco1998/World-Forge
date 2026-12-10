"""World Forge block textures (16x16, tileable)."""
import math, random
from PIL import Image
from pixel import P, mix, darker

class Canvas:
    def __init__(self, w=16, h=16):
        self.w, self.h = w, h
        self.img = Image.new('RGBA', (w, h), (0, 0, 0, 255))
        self.px = self.img.load()

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[x, y] = c

    def get(self, x, y):
        return self.px[x % self.w, y % self.h]

    def noise(self, rname, base=2, amp=1.0, seed=1, x0=0, y0=0, x1=None, y1=None, blob=2):
        """Clustered, tileable value noise picking tones around base."""
        rnd = random.Random(seed)
        x1 = self.w if x1 is None else x1
        y1 = self.h if y1 is None else y1
        R = P[rname] if isinstance(rname, str) else rname
        g = max(1, blob)
        gw, gh = self.w // g + 1, self.h // g + 1
        grid = [[rnd.uniform(-1, 1) for _ in range(gw)] for _ in range(gh)]
        for y in range(y0, y1):
            for x in range(x0, x1):
                gx, gy = x / g, y / g
                ix, iy = int(gx), int(gy)
                fx, fy = gx - ix, gy - iy
                def G(a, b): return grid[b % (self.h // g)][a % (self.w // g)]
                v = (G(ix, iy) * (1 - fx) * (1 - fy) + G(ix + 1, iy) * fx * (1 - fy) +
                     G(ix, iy + 1) * (1 - fx) * fy + G(ix + 1, iy + 1) * fx * fy)
                v += rnd.uniform(-0.5, 0.5)
                t = base + v * amp
                self.set(x, y, R[max(0, min(4, int(round(t))))])
        return self

    def fill(self, c, x0, y0, x1, y1):
        for y in range(y0, y1):
            for x in range(x0, x1):
                self.set(x, y, c)
        return self

    def bevel(self, x0, y0, x1, y1, light, dark, corner=None):
        """1px frame: light on top/left, dark on bottom/right (x1,y1 exclusive)."""
        for x in range(x0, x1):
            self.set(x, y0, light); self.set(x, y1 - 1, dark)
        for y in range(y0, y1):
            self.set(x0, y, light); self.set(x1 - 1, y, dark)
        if corner:
            self.set(x1 - 1, y0, corner); self.set(x0, y1 - 1, corner)
        return self

    def rivet(self, x, y, rname='steel_l'):
        R = P[rname]
        self.set(x, y, R[4]); self.set(x + 1, y, R[2]); self.set(x, y + 1, R[2]); self.set(x + 1, y + 1, R[0])
        return self

    def hline(self, y, x0, x1, c):
        for x in range(x0, x1): self.set(x, y, c)
        return self

    def vline(self, x, y0, y1, c):
        for y in range(y0, y1): self.set(x, y, c)
        return self

    def tone_shift(self, x0, y0, x1, y1, f):
        for y in range(y0, y1):
            for x in range(x0, x1):
                c = self.px[x, y]
                self.px[x, y] = tuple(min(255, int(c[i] * f)) for i in range(3)) + (255,)
        return self

S, SL, B, V = P['steel'], P['steel_l'], P['brass'], P['void']
C = P['copper']

from paint import (surface, rim, recess, shade, drop_shadow, bolt, screw, scratches, chips, glow, glass,
                   disc, ring, stone, tone_at, tone_mix, cells, leaves)

def _c(img=None):
    c = Canvas()
    if img is not None:
        c.img.paste(img); c.px = c.img.load()
    return c

# ---------------------------------------------------------------- station shell
def plating(seed=1, rname='steel', rivets=True):
    """Deck plate. Tiles as a grid of plates: 1px seam on the right/bottom edge, light lip on the top/left.
    Smooth dithered face (light from the top-left), a few scratches, corner bolts sunk into the plate."""
    Rm = P[rname]
    c = Canvas()
    surface(c, rname, 0, 0, 16, 16, 2.3, 1.8, seed=seed)
    for i in range(16):
        c.set(i, 15, Rm[0]); c.set(15, i, Rm[0])
        c.set(i, 0, Rm[3]); c.set(0, i, Rm[3])
        c.set(i, 14, mix(c.px[i, 14], Rm[1], 0.5)); c.set(14, i, mix(c.px[14, i], Rm[1], 0.5))
    c.set(15, 0, Rm[1]); c.set(0, 15, Rm[1]); c.set(0, 0, Rm[4])
    scratches(c, rname, 3, seed, box=(3, 3, 13, 13), tone=3)
    if rivets:
        for (x, y) in ((2, 2), (12, 2), (2, 12), (12, 12)):
            bolt(c, x, y, 'steel_l')
    return c.img

def station_plating():
    return plating(1)

def station_trim():
    """Plate with a brass hazard band: diagonal brass/dark stripes between two raised brass rails."""
    c = _c(plating(2, rivets=False))
    for x in range(16):
        c.set(x, 5, B[4]); c.set(x, 6, B[2])
        c.set(x, 10, B[3]); c.set(x, 11, B[0])
        for y in (7, 8, 9):
            stripe = ((x - y) // 3) % 2 == 0
            c.set(x, y, (B[3] if y == 7 else B[2]) if stripe else (S[1] if y == 7 else S[0]))
    for x in range(16):
        shade(c, x, 12, 0.7)
    for x in (2, 13):
        screw(c, x, 5, 'brass')
    return c.img

def dais_plating():
    """Forge dais: dark plate with a violet circuit inlay that glows (Flux runs through it)."""
    c = Canvas()
    surface(c, 'steel', 0, 0, 16, 16, 1.6, 0.9, seed=3)
    rim(c, 'steel', 0, 0, 16, 16, hi=2, lo=0)
    path = set()
    for i in range(3, 13):
        path |= {(i, 3), (i, 12), (3, i), (12, i)}
    for i in range(0, 3):
        path |= {(7, i), (8, 15 - i), (i, 8), (15 - i, 7)}
    for (x, y) in path:
        recess_px = (x, y)
        c.set(x, y, V[2])
    for (x, y) in path:  # inlay groove: dark lip above/left
        for (dx, dy) in ((0, -1), (-1, 0)):
            if (x + dx, y + dy) not in path: shade(c, x + dx, y + dy, 0.75)
    for (x, y) in ((3, 3), (12, 3), (3, 12), (12, 12)):
        c.set(x, y, V[4])
    c.fill(V[3], 6, 6, 10, 10)
    c.fill(V[4], 7, 7, 9, 9)
    c.set(7, 7, (255, 245, 255, 255))
    rim(c, 'brass', 5, 5, 11, 11, hi=4, lo=1)
    glow(c, 8, 8, 6.5, 'void', 0.35, core=3)
    return c.img

def bay_frame():
    """Empty machine bay: recessed dark slot with a louvred back plate and an amber 'offline' strip."""
    c = _c(plating(4, rivets=False))
    surface(c, 'steel', 3, 3, 13, 13, 0.7, 0.2)
    recess(c, 'steel_l', 2, 2, 14, 14, lo=0, hi=3)
    for y in range(4, 12, 2):
        for x in range(4, 12):
            c.set(x, y, S[2] if x < 11 else S[1]); c.set(x, y + 1, S[0])
    for x in range(4, 12):
        shade(c, x, 3, 0.6)
    for x in range(5, 11):
        c.set(x, 1, P['crust'][3] if x % 2 else P['crust'][1])
    c.set(4, 1, S[0]); c.set(11, 1, S[0])
    return c.img

def station_railing():
    """Horizontal guard rails: two round brass-capped steel tubes on a dark backing."""
    c = Canvas()
    surface(c, 'steel', 0, 0, 16, 16, 1.4, 0.8, seed=5)
    for y0 in (2, 9):
        tube = [3.8, 3.2, 2.4, 1.5, 0.8]
        for i, t in enumerate(tube):
            for x in range(16):
                c.set(x, y0 + i, tone_at('steel_l', t, x, y0 + i))
        for x in range(16):
            shade(c, x, y0 + 5, 0.65)
    for x in (4, 12):  # brass clamps
        for y in list(range(2, 7)) + list(range(9, 14)):
            c.set(x, y, B[3] if y in (2, 9) else B[2] if y in (3, 4, 10, 11) else B[1])
            c.set(x + 1, y, B[1] if y not in (2, 9) else B[2])
    return c.img

def station_light(on):
    """Deck lamp: brass bezel around a domed lens. Off = smoky violet glass, on = bright Flux light with bloom."""
    c = _c(plating(6, rivets=False))
    ring(c, 8, 8, 6.0, 4.6, 'brass', 4, 1)
    if on:
        disc(c, 8, 8, 4.6, 'void', t_hi=4.4, t_lo=3.0)
        c.set(6, 5, (255, 255, 255, 255)); c.set(5, 6, (250, 240, 255, 255))
        glow(c, 8, 8, 8.5, 'void', 0.32, core=4)
    else:
        disc(c, 8, 8, 4.6, 'void', t_hi=1.6, t_lo=0.1)
        c.set(6, 5, V[3]); c.set(5, 6, V[2])
    for (x, y) in ((1, 1), (13, 1), (1, 13), (13, 13)):
        screw(c, x + 1, y + 1)
    return c.img

# ---------------------------------------------------------------- terrain / materials
def barren_rock():
    c = Canvas()
    stone(c, 'rock', 9, 21, base=2.0, spread=0.55, crevice=0.2)
    return c.img

def forged_stone():
    """The pack's own stone: dense, flat-cut strata (wide pebbles), cleaner and lighter than barren rock."""
    c = Canvas()
    stone(c, 'inert', 10, 22, base=2.4, spread=0.45, sx=0.55, sy=1.6)
    return c.img

def collector_vane():
    """Collector vane: brass cross-frame holding four violet glass panes (catch Void Motes)."""
    c = Canvas()
    for (x0, y0) in ((1, 1), (8, 1), (1, 8), (8, 8)):
        glass(c, x0, y0, x0 + 7, y0 + 7, 'void', base=1.6)
    for i in range(16):
        for k, t in ((0, 4), (15, 0), (7, 3), (8, 1)):
            c.set(i, k, B[t]); c.set(k, i, B[t])
    rim(c, 'brass', 0, 0, 16, 16, hi=4, lo=0)
    for (x, y) in ((7, 7),):
        bolt(c, x, y, 'brass', shadow=False)
    return c.img

def void_grating():
    """Open steel grid with void showing through (cutout): Collectors read it as open void."""
    c = Canvas()
    for y in range(16):
        for x in range(16):
            c.set(x, y, (0, 0, 0, 0))
    bars = {}
    for k in (0, 5, 10, 15):
        for i in range(16):
            bars[i, k] = 'h'; bars[k, i] = 'v'
    for (x, y), d in bars.items():
        on_h = y in (0, 5, 10, 15); on_v = x in (0, 5, 10, 15)
        t = 3 if (on_h and not on_v and y != 15) else 2 if on_v and x != 15 else 1
        if on_h and on_v: t = 3
        if x == 15 or y == 15: t = 1
        c.set(x, y, SL[t] if t >= 2 else S[2])
    for k in (1, 6, 11):  # bar thickness / shadow side
        for i in range(16):
            if c.get(i, k)[3] == 0: c.set(i, k, S[1])
            if c.get(k, i)[3] == 0: c.set(k, i, S[1])
    for (x, y) in ((0, 0), (15, 0), (0, 15), (15, 15)):
        c.set(x, y, B[3])
    for (x, y) in ((5, 5), (10, 10), (5, 10), (10, 5)):
        c.set(x, y, V[3])
    return c.img

def tower_section():
    """Fractional tower shell: riveted copper with three raised standing seams and a darker band."""
    c = Canvas()
    surface(c, 'copper', 0, 0, 16, 16, 2.8, 1.6, seed=23)
    for x in (2, 7, 12):
        for y in range(16):
            c.set(x, y, C[4] if y % 6 else C[3]); c.set(x + 1, y, C[2]); c.set(x + 2, y, C[1])
    for x in range(16):
        c.set(x, 0, C[3]); c.set(x, 15, C[0]); c.set(x, 14, C[1])
    for x in range(16):
        for y in (6, 7):
            c.set(x, y, mix(c.px[x, y], P['copper'][0], 0.35))
    for x in (0, 5, 10, 15):
        bolt(c, x, 6, 'brass', shadow=False)
    # verdigris spots (old copper)
    for (x, y) in ((5, 3), (9, 11), (15, 9), (0, 12)):
        c.set(x, y, P['reso'][1])
    return c.img

def brine_vent():
    """Deep-shelf rock with three bubbling brine vents."""
    c = Canvas()
    stone(c, 'shelf', 8, 24, base=1.9, spread=0.5, crevice=0.2)
    F = P['flow']
    for (cx, cy) in ((4, 4), (11, 7), (6, 12)):
        ring(c, cx + 0.5, cy + 0.5, 2.3, 1.2, 'shelf', 4, 0)
        c.set(cx, cy, F[4]); c.set(cx - 1, cy, F[2]); c.set(cx + 1, cy, F[2]); c.set(cx, cy - 1, F[3]); c.set(cx, cy + 1, F[1])
        glow(c, cx + 0.5, cy + 0.5, 3.2, 'flow', 0.25, core=3)
    return c.img

def seed_vault():
    """Seed vault: dark wood crate with brass bands and golden seed glints through the slats."""
    W = P['wood']
    c = Canvas()
    for y in range(16):
        plank = y // 4
        for x in range(16):
            t = 2.4 - (y % 4) * 0.35 + (0.3 if plank % 2 else 0) - x * 0.03
            c.set(x, y, tone_at('wood', t, x + plank * 3, y))
        if y % 4 == 3:
            for x in range(16): c.set(x, y, W[0])
    for (x, y) in ((4, 1), (11, 5), (5, 9), (13, 13), (2, 13)):  # wood grain
        c.set(x, y, W[1]); c.set(x + 1, y, W[1])
    rim(c, 'brass', 0, 0, 16, 16, hi=4, lo=0)
    for x in range(16):
        c.set(x, 7, B[3]); c.set(x, 8, B[1])
    for (x, y) in ((2, 7), (13, 7)):
        bolt(c, x, y, 'brass')
    for (x, y) in ((6, 3), (9, 11), (12, 2)):
        c.set(x, y, P['genesis'][4]); c.set(x + 1, y, P['genesis'][2])
    return c.img

def return_anchor():
    """Return anchor: dark void stone with a rune ring and a bright violet heart."""
    c = Canvas()
    stone(c, 'void', 7, 26, base=0.8, spread=0.35)
    ring(c, 8, 8, 6.3, 5.3, 'void', 4, 2)
    for a in range(0, 360, 45):
        x = int(round(7.5 + 6.6 * math.cos(math.radians(a + 22))))
        y = int(round(7.5 + 6.6 * math.sin(math.radians(a + 22))))
        c.set(x, y, V[4])
    disc(c, 8, 8, 2.6, 'void', t_hi=4.5, t_lo=3)
    c.set(7, 7, (255, 255, 255, 255))
    glow(c, 8, 8, 7, 'void', 0.3)
    return c.img

def shelf_rock():
    c = Canvas()
    stone(c, 'shelf', 9, 27, base=2.0, spread=0.55, sx=0.7, sy=1.3)
    return c.img

def ash_drift():
    """Soft ash: wind-laid ripples, fine and low contrast."""
    c = Canvas()
    for y in range(16):
        for x in range(16):
            v = math.sin((y * 1.0 + math.sin(x * math.pi / 8 + y * 0.4) * 2.2 + math.sin(x * math.pi / 4) * 0.6) * math.pi / 4)
            t = 2.5 + (0.9 if v > 0.75 else -0.9 if v < -0.85 else 0)
            c.set(x, y, P['ash'][int(t)] if (x * 7 + y * 3) % 11 else P['ash'][int(t) - 1])
    return c.img

def scorched_rock():
    c = Canvas()
    stone(c, 'ash', 8, 29, base=1.6, spread=0.5, crevice=0.4)
    E = P['ember']
    for (x, y) in ((3, 5), (11, 10), (7, 13), (12, 2)):  # embers glowing in the cracks
        c.set(x, y, E[3]); shade(c, x + 1, y, 1.0)
        c.set(x + 1, y, E[1])
    return c.img

def bark(rname, seed, knot=True):
    """Bark: vertical ridges that wander, with deep dark furrows between them."""
    Rm = P[rname]
    rnd = random.Random(seed)
    c = Canvas()
    off = [rnd.uniform(0, 6.28) for _ in range(4)]
    for y in range(16):
        for x in range(16):
            u = (x + math.sin(y * math.pi / 8 + off[0]) * 0.9) % 4
            t = [1.0, 3.2, 2.6, 1.9][int(u)]
            c.set(x, y, tone_at(rname, t + rnd.uniform(-0.25, 0.25), x, y))
    for _ in range(6):  # furrow breaks
        x, y = rnd.randrange(16), rnd.randrange(16)
        c.set(x, y, Rm[0]); c.set(x, (y + 1) % 16, Rm[1])
    if knot:
        ring(c, 10.5, 9.5, 2.0, 0.8, rname, 3, 0)
        c.set(10, 9, Rm[0])
    return c.img

def foliage(rname, seed, gaps=True):
    """Leaves: overlapping leaf clusters, each lit top-left, with dark gaps between them."""
    c = Canvas()
    leaves(c, rname, seed)
    return c.img

def petrified_wood(): return bark('petri', 30, knot=False)
def petrified_leaves(): return foliage('petri', 31)

def forged_sea_frames(n=8):
    """Animated vertical strip, 16 x 16n (mcmeta frametime 4): rolling swells with foam crests."""
    frames = Image.new('RGBA', (16, 16 * n))
    for f in range(n):
        ph = f / n * 2 * math.pi
        for y in range(16):
            for x in range(16):
                v = math.sin(x * math.pi / 8 + ph + math.sin(y * math.pi / 8 + ph) * 1.4) * 0.55 + \
                    math.sin(y * math.pi / 8 - ph + math.cos(x * math.pi / 8) * 1.2) * 0.45
                t = 2.0 + v * 1.1
                col = P['sea'][max(0, min(4, int(round(t))))]   # flat bands, strict palette
                frames.putpixel((x, y + 16 * f), col)
    return frames

def forged_soil():
    c = Canvas()
    stone(c, 'soil', 18, 32, base=2.0, spread=0.6)
    rnd = random.Random(32)
    for _ in range(4):  # pebbles
        x, y = rnd.randrange(16), rnd.randrange(16)
        c.set(x, y, P['rock'][3]); c.set(x, (y + 1) % 16, P['rock'][1])
    return c.img

def forged_moss():
    c = Canvas()
    stone(c, 'moss', 16, 33, base=2.3, spread=0.7, crevice=0.2)
    rnd = random.Random(33)
    for _ in range(7):
        x, y = rnd.randrange(16), rnd.randrange(16)
        c.set(x, y, P['moss'][4])
    return c.img

def forged_stone_deco():
    """Cut forged stone bricks: two courses, offset joints, bevelled faces."""
    c = Canvas()
    surface(c, 'inert', 0, 0, 16, 16, 2.8, 2.1, wobble=0.15, seed=34)
    I = P['inert']
    for (x0, y0, x1, y1) in ((0, 0, 8, 8), (8, 0, 16, 8), (-4, 8, 4, 16), (4, 8, 12, 16), (12, 8, 20, 16)):
        for x in range(x0, x1):
            c.set(x % 16, y0, I[4] if x % 16 != (x1 - 1) % 16 else I[2])
            c.set(x % 16, y1 - 1, I[0])
        for y in range(y0, y1 - 1):
            c.set(x0 % 16, y, I[3]); c.set((x1 - 1) % 16, y, I[1])
    scratches(c, 'inert', 2, 34, tone=1)
    return c.img

def forged_log(): return bark('wood', 35)
def forged_leaves(): return foliage('leaf', 36)
def forged_sand():
    c = Canvas()
    rnd = random.Random(37)
    for y in range(16):
        for x in range(16):
            v = math.sin((x + y * 0.4) * math.pi / 5) * 0.25
            c.set(x, y, tone_at('sand', 2.4 + v + rnd.uniform(-0.6, 0.6), x, y))
    for _ in range(5):
        x, y = rnd.randrange(16), rnd.randrange(16)
        c.set(x, y, P['sand'][4]); c.set(x, (y + 1) % 16, P['sand'][1])
    return c.img

# ---------------------------------------------------------------- multiblock parts
def machine_frame():
    """Create-casing-like frame: thick bevelled steel border, brass corner caps, braced dark centre."""
    c = Canvas()
    surface(c, 'steel', 0, 0, 16, 16, 2.8, 2.0, seed=40)
    surface(c, 'steel', 3, 3, 13, 13, 0.9, 0.4)
    rim(c, 'steel_l', 0, 0, 16, 16, hi=3, lo=0)
    recess(c, 'steel', 3, 3, 13, 13, lo=0, hi=3)
    for i in range(4, 12):  # brace
        c.set(i, i, B[3]); c.set(i + 1, i, B[1]) if i < 11 else None
        shade(c, i, i + 1, 0.7)
    for (x, y) in ((0, 0), (13, 0), (0, 13), (13, 13)):
        c.fill(B[2], x, y, x + 3, y + 3)
        c.set(x, y, B[4]); c.set(x + 1, y, B[3]); c.set(x, y + 1, B[3])
        c.set(x + 2, y + 2, B[0]); c.set(x + 1, y + 2, B[1]); c.set(x + 2, y + 1, B[1])
        c.set(x + 1, y + 1, B[4])
    return c.img

def flux_conduit():
    """Glass tube with a bright Flux core, held by brass clamps on a steel backing."""
    c = Canvas()
    surface(c, 'steel', 0, 0, 16, 16, 2.2, 1.4, seed=41)
    for y in range(16):
        for x in range(4, 12):
            d = abs(x - 7.5)
            c.set(x, y, V[4] if d < 1 else V[3] if d < 2 else V[2] if d < 3 else V[1])
        c.set(5, y, mix(c.px[5, y], (255, 255, 255, 255), 0.35))  # glass highlight
        c.set(3, y, S[0]); c.set(12, y, S[0])
    for y0 in (2, 11):
        for x in range(3, 13):
            for dy, t in ((0, 4), (1, 2), (2, 1)):
                c.set(x, y0 + dy, B[t] if x not in (3, 12) else B[max(0, t - 1)])
        for x in range(3, 13):
            shade(c, x, y0 + 3, 0.75)
    return c.img

def grow_lamp():
    """Grow lamp: four bright green lenses behind a steel cross-grille, soft green bloom."""
    c = _c(plating(42, rivets=False))
    L = P['life']
    for (x0, y0) in ((3, 3), (8, 3), (3, 8), (8, 8)):
        for y in range(y0, y0 + 5):
            for x in range(x0, x0 + 5):
                d = math.hypot(x - x0 - 2, y - y0 - 2)
                c.set(x, y, L[4] if d < 1.2 else L[3] if d < 2.3 else L[2])
        c.set(x0, y0, (240, 255, 220, 255))
    recess(c, 'steel', 2, 2, 14, 14, lo=0, hi=3)
    for i in range(3, 13):
        c.set(i, 7, S[2]); c.set(7, i, S[2])
    glow(c, 8, 8, 8, 'life', 0.18, core=4)
    return c.img

def forge_pylon():
    """Forge pylon: steel column with brass edge rails and a pulsing violet core line."""
    c = Canvas()
    surface(c, 'steel', 0, 0, 16, 16, 2.4, 1.4, seed=43)
    for x, t in ((1, 4), (2, 2), (13, 3), (14, 1)):
        for y in range(16): c.set(x, y, B[t])
    for y in range(16):
        c.set(6, y, S[0]); c.set(9, y, S[0])
        c.set(7, y, V[4] if y % 4 == 0 else V[3]); c.set(8, y, V[2])
    glow(c, 8, 8, 5, 'void', 0.15, core=3)
    for y in (0, 8):
        for x in range(3, 13):
            if x in (6, 7, 8, 9): continue
            c.set(x, y, S[3]); c.set(x, y + 1, S[1])
    return c.img

BLOCKS = {
    'station_plating': station_plating,
    'station_trim': station_trim,
    'dais_plating': dais_plating,
    'bay_frame': bay_frame,
    'station_railing': station_railing,
    'station_light_off': lambda: station_light(False),
    'station_light_on': lambda: station_light(True),
    'barren_rock': barren_rock,
    'collector_vane': collector_vane,
    'void_grating': void_grating,
    'forged_stone': forged_stone,
    'tower_section': tower_section,
    'brine_vent': brine_vent,
    'seed_vault': seed_vault,
    'return_anchor': return_anchor,
    'shelf_rock': shelf_rock,
    'ash_drift': ash_drift,
    'scorched_rock': scorched_rock,
    'petrified_wood': petrified_wood,
    'petrified_leaves': petrified_leaves,
    'forged_soil': forged_soil,
    'forged_moss': forged_moss,
    'forged_stone_deco': forged_stone_deco,
    'forged_log': forged_log,
    'forged_leaves': forged_leaves,
    'forged_sand': forged_sand,
    'machine_frame': machine_frame,
    'flux_conduit': flux_conduit,
    'grow_lamp': grow_lamp,
    'forge_pylon': forge_pylon,
}
# Forgeworks v3: every block above is replaced by its hand-authored pixel map (hm_blocks.py). The procedural
# versions stay only as helpers (plating() etc. are used by other modules' previews).
import hm_blocks as _hm
BLOCKS.update({k: getattr(_hm, k) for k in BLOCKS if hasattr(_hm, k)})
BLOCKS['station_plating'] = lambda: _hm.station_plating(0)
BLOCKS['station_plating_1'] = lambda: _hm.station_plating(1)   # random variants, see gen_textures VARIANTS
BLOCKS['station_plating_2'] = lambda: _hm.station_plating(2)
BLOCKS['station_light_off'] = lambda: _hm.station_light(False)
BLOCKS['station_light_on'] = lambda: _hm.station_light(True)
ANIMATED = {'forged_sea': (_hm.forged_sea_frames, 5)}

# ---------------------------------------------------------------- fluids (greyscale: KubeJS tints them per fluid)
FLUIDS = ['void_flux', 'residual_heat', 'brine', 'deep_brine', 'vapor', 'breath', 'cold_vapor', 'spore_acid']

def fluid_frames(n=16, flow=False, seed=0):
    strip = Image.new('RGBA', (16, 16 * n))
    for f in range(n):
        ph = f / n * 2 * math.pi
        for y in range(16):
            for x in range(16):
                if flow:
                    v = math.sin((y + f) * math.pi / 8 * 2 / 2 + math.sin(x * math.pi / 8) * 0.8) * 0.6 + \
                        math.sin(x * math.pi / 4 + ph) * 0.25
                else:
                    v = math.sin(x * math.pi / 8 + ph + math.sin(y * math.pi / 8 + seed)) * 0.5 + \
                        math.sin(y * math.pi / 8 - ph + math.cos(x * math.pi / 8)) * 0.5
                g = int(205 + v * 38)
                strip.putpixel((x, y + 16 * f), (g, g, g, 230))
    return strip

# liquid surface inside the vanilla bucket's mouth (drawn over KubeJS' bucket base, then tinted)
BUCKET_FLUID = [
    '................', '................', '................',
    '....######......'.replace('#', '.'),
    '.....######.....', '....########....', '.....######.....',
] + ['................'] * 9

def bucket_fluid():
    img = Image.new('RGBA', (16, 16))
    for y, row in enumerate(BUCKET_FLUID):
        for x, ch in enumerate(row):
            if ch == '#':
                g = 255 if (x + y) % 5 == 0 else 220
                img.putpixel((x, y), (g, g, g, 255))
    return img
# Derelict Forges (fragment ruins)
for _k in ('derelict_plating', 'derelict_casing', 'derelict_core', 'operator_terminal'):
    BLOCKS[_k] = getattr(_hm, _k)
