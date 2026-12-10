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

# ---------------------------------------------------------------- station shell
def plating(seed=1, rname='steel', rivets=True):
    R = P[rname]
    c = Canvas().noise(rname, 2, 0.45, seed, blob=4)
    c.bevel(0, 0, 16, 16, R[3], R[0])
    c.bevel(1, 1, 15, 15, R[2], R[1])
    if rivets:
        for (x, y) in ((2, 2), (12, 2), (2, 12), (12, 12)):
            c.rivet(x, y, 'steel_l' if rname == 'steel' else rname)
    return c.img

def station_plating():
    return plating(1)

def station_trim():
    c = Canvas()
    c.img.paste(plating(2, rivets=False))
    c.px = c.img.load()
    # brass band with dark chevrons
    for x in range(16):
        c.set(x, 6, B[4]); c.set(x, 10, B[1])
        for y in (7, 8, 9):
            c.set(x, y, B[1] if (x + y) % 4 == 0 else B[3] if y == 7 else B[2])
    return c.img

def dais_plating():
    c = Canvas().noise('steel', 1, 0.4, 3, blob=4)
    c.bevel(0, 0, 16, 16, S[2], S[0])
    # violet inlay: ring of circuit lines meeting at the centre
    for i in range(3, 13):
        c.set(i, 3, V[2]); c.set(i, 12, V[2]); c.set(3, i, V[2]); c.set(12, i, V[2])
    for i in range(0, 3):
        c.set(7, i, V[1]); c.set(8, 15 - i, V[1]); c.set(i, 8, V[1]); c.set(15 - i, 7, V[1])
    c.set(7, 7, V[4]); c.set(8, 8, V[4]); c.set(7, 8, V[3]); c.set(8, 7, V[3])
    for (x, y) in ((3, 3), (12, 3), (3, 12), (12, 12)):
        c.set(x, y, V[3])
    return c.img

def bay_frame():
    c = Canvas().noise('steel', 2, 0.4, 4, blob=4)
    c.bevel(0, 0, 16, 16, S[3], S[0])
    c.fill(S[0], 3, 3, 13, 13)
    c.bevel(3, 3, 13, 13, S[0], S[3])
    for y in range(4, 12, 2):
        c.hline(y, 4, 12, S[1])
    # amber "offline" indicator
    for x in range(5, 11):
        c.set(x, 1, P['crust'][1] if x % 2 else P['crust'][2])
    return c.img

def station_railing():
    c = Canvas().noise('steel_l', 2, 0.35, 5, blob=8)
    for y in range(16):
        if y % 4 == 0:
            c.hline(y, 0, 16, SL[3])
        if y % 4 == 3:
            c.hline(y, 0, 16, SL[1])
    return c.img

def station_light(on):
    c = Canvas()
    c.img.paste(plating(6, rivets=False)); c.px = c.img.load()
    c.fill(S[0], 3, 3, 13, 13)
    for y in range(4, 12):
        for x in range(4, 12):
            d = math.hypot(x - 7.5, y - 7.5)
            if on:
                c.set(x, y, mix(P['void'][4], (255, 255, 255, 255), max(0, 0.6 - d / 8)) if d < 3 else mix(V[3], V[4], 1 - d / 6))
            else:
                c.set(x, y, mix(S[1], V[0], 0.5) if d > 2 else S[2])
    c.bevel(3, 3, 13, 13, S[0], S[3])
    return c.img

# ---------------------------------------------------------------- terrain / materials
def rock(rname, seed, cracks=3, base=2, amp=0.9, blob=2):
    c = Canvas().noise(rname, base, amp, seed, blob=blob)
    rnd = random.Random(seed * 7)
    R = P[rname]
    for _ in range(cracks):
        x, y = rnd.randrange(16), rnd.randrange(16)
        for _ in range(rnd.randrange(3, 7)):
            c.set(x, y, R[0]); c.set(x + 1, y, R[max(0, base - 1)])
            x += rnd.choice((-1, 0, 1)); y += 1
    return c.img

def barren_rock():
    return rock('rock', 21, cracks=4)

def forged_stone():
    # dense, compressed stone: tight strata with forge seams (reads as "the pack's stone")
    c = Canvas().noise('inert', 2, 0.5, 22, blob=2)
    I = P['inert']
    for y in (4, 11):
        c.hline(y, 0, 16, I[1]); c.hline(y + 1, 0, 16, I[3])
    for (x, y) in ((5, 0), (12, 6), (2, 12)):
        c.vline(x, y, y + 4, I[1])
    return c.img

def collector_vane():
    c = Canvas()
    for y in range(16):
        for x in range(16):
            c.set(x, y, mix(V[1], V[2], ((x + y) % 8) / 10))
    for i in range(16):
        for f in (0, 15):
            c.set(i, f, B[2]); c.set(f, i, B[2])
        c.set(i, 7, B[3]); c.set(i, 8, B[1]); c.set(7, i, B[3]); c.set(8, i, B[1])
    c.bevel(0, 0, 16, 16, B[4], B[0])
    for (x, y) in ((2, 2), (10, 2), (2, 10), (10, 10)):
        c.set(x, y, V[4]); c.set(x + 1, y, V[3])
    return c.img

def void_grating():
    """Open steel grid with void showing through (cutout): Collectors read it as open void."""
    c = Canvas()
    for y in range(16):
        for x in range(16):
            c.set(x, y, (0, 0, 0, 0))
    for k in (0, 5, 10, 15):
        for i in range(16):
            c.set(i, k, S[3] if k in (0, 5) else S[2]); c.set(k, i, S[3] if k in (0, 5) else S[2])
    for k in (1, 6, 11):
        for i in range(16):
            if c.get(i, k)[3] == 0: c.set(i, k, S[1])
            if c.get(k, i)[3] == 0: c.set(k, i, S[1])
    c.bevel(0, 0, 16, 16, SL[3], S[0])
    for (x, y) in ((0, 0), (15, 0), (0, 15), (15, 15)):
        c.set(x, y, B[3])
    for (x, y) in ((5, 5), (10, 10), (5, 10), (10, 5)):
        c.set(x, y, V[3])
    return c.img

def tower_section():
    C = P['copper']
    c = Canvas().noise('copper', 1, 0.4, 23, blob=4)
    c.bevel(0, 0, 16, 16, C[3], C[0])
    for x in (3, 7, 11):
        for y in range(1, 15):
            c.set(x, y, C[4] if y % 5 else C[2]); c.set(x + 1, y, C[2]); c.set(x + 2, y, C[0])
    c.hline(1, 1, 15, C[3]); c.hline(14, 1, 15, C[0])
    return c.img

def brine_vent():
    img = rock('shelf', 24, cracks=1, base=2)
    c = Canvas(); c.img = img; c.px = img.load()
    F = P['flow']
    for (cx, cy) in ((4, 4), (11, 6), (6, 11)):
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                c.set(cx + dx, cy + dy, F[3] if (dx, dy) == (0, 0) else F[2] if abs(dx) + abs(dy) == 1 else P['shelf'][0])
    return c.img

def seed_vault():
    W = P['wood']
    c = Canvas().noise('wood', 2, 0.5, 25, blob=2)
    for y in range(16):
        if y % 4 == 3: c.hline(y, 0, 16, W[1])
    c.bevel(0, 0, 16, 16, B[3], B[0])
    c.hline(7, 0, 16, B[3]); c.hline(8, 0, 16, B[1])
    for (x, y) in ((3, 3), (8, 4), (12, 3), (4, 11), (10, 12)):
        c.set(x, y, P['genesis'][3]); c.set(x + 1, y, P['genesis'][1])
    return c.img

def return_anchor():
    c = Canvas().noise('void', 0, 0.6, 26, blob=2)
    for a in range(0, 360, 8):
        x = int(round(7.5 + 5 * math.cos(math.radians(a))))
        y = int(round(7.5 + 5 * math.sin(math.radians(a))))
        c.set(x, y, V[3])
    c.fill(V[2], 6, 6, 10, 10); c.fill(V[4], 7, 7, 9, 9)
    return c.img

def shelf_rock(): return rock('shelf', 27, 2)
def ash_drift():
    c = Canvas().noise('ash', 3, 0.7, 28, blob=4)
    for y in range(0, 16, 5):
        c.hline(y, 0, 16, P['ash'][2])
    return c.img
def scorched_rock():
    img = rock('ash', 29, 4, base=1)
    c = Canvas(); c.img = img; c.px = img.load()
    for (x, y) in ((3, 5), (11, 10), (7, 13)):
        c.set(x, y, P['ember'][1])
    return c.img

def bark(rname, seed):
    R = P[rname]
    c = Canvas().noise(rname, 2, 0.5, seed, blob=2)
    rnd = random.Random(seed)
    for x in range(0, 16, 3):
        xx = x + rnd.choice((0, 1))
        for y in range(16):
            if rnd.random() < 0.8: c.set(xx, y, R[1])
    return c.img

def petrified_wood(): return bark('petri', 30)
def petrified_leaves():
    return rock('petri', 31, 0, base=2, amp=1.3, blob=1)

def forged_sea_frames(n=8):
    """Animated vertical strip, 16 x 16n (mcmeta frametime 4)."""
    frames = Image.new('RGBA', (16, 16 * n))
    SE = P['sea']
    for f in range(n):
        for y in range(16):
            for x in range(16):
                v = math.sin((x + f * 2) * math.pi / 8 + math.sin(y * math.pi / 8) * 1.5) + \
                    math.sin((y - f * 2) * math.pi / 8 + x * 0.3) * 0.6
                t = 2 + v * 0.8
                frames.putpixel((x, y + 16 * f), SE[max(0, min(4, int(round(t))))])
    return frames

def forged_soil(): return rock('soil', 32, 0, amp=1.0, blob=2)
def forged_moss():
    c = Canvas().noise('moss', 2, 1.0, 33, blob=2)
    return c.img
def forged_stone_deco(): return rock('rock', 34, 2, base=3, amp=0.8)
def forged_log(): return bark('wood', 35)
def forged_leaves(): return rock('leaf', 36, 0, base=2, amp=1.4, blob=1)
def forged_sand(): return Canvas().noise('sand', 2, 0.7, 37, blob=1).img

# ---------------------------------------------------------------- multiblock parts (station thread)
def machine_frame():
    c = Canvas()
    c.img.paste(plating(40, rivets=False)); c.px = c.img.load()
    for i in range(2, 14):  # diagonal brace, Create-casing feel
        c.set(i, i, B[3]); c.set(i + 1, i, B[1]) if i < 13 else None
    c.bevel(0, 0, 16, 16, B[3], B[0])
    return c.img

def flux_conduit():
    c = Canvas().noise('steel', 1, 0.4, 41, blob=4)
    c.bevel(0, 0, 16, 16, S[3], S[0])
    for y in range(16):
        for x in range(5, 11):
            d = abs(x - 7.5)
            c.set(x, y, V[4] if d < 1 else V[3] if d < 2 else V[2])
    c.vline(4, 0, 16, B[3]); c.vline(11, 0, 16, B[1])
    for y in (3, 12):
        c.hline(y, 4, 12, B[2])
    return c.img

def grow_lamp():
    c = Canvas()
    c.img.paste(plating(42, rivets=False)); c.px = c.img.load()
    L = P['life']
    for y in range(3, 13):
        for x in range(3, 13):
            c.set(x, y, L[4] if (x + y) % 4 else L[3])
    c.bevel(3, 3, 13, 13, S[0], S[3])
    c.hline(7, 3, 13, S[1]); c.vline(7, 3, 13, S[1])
    return c.img

def forge_pylon():
    c = Canvas().noise('steel', 2, 0.4, 43, blob=4)
    c.bevel(0, 0, 16, 16, S[3], S[0])
    for x in (2, 13):
        c.vline(x, 0, 16, B[3]); c.vline(x + 1 if x == 2 else x - 1, 0, 16, B[1])
    for y in range(16):
        c.set(7, y, V[3] if y % 4 else V[4]); c.set(8, y, V[2])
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
ANIMATED = {'forged_sea': (forged_sea_frames, 4)}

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
