"""Forgeworks v2 painting toolkit: the techniques that make generated 16x art read as hand-made.

- Smooth surfaces are ordered-dithered gradients between ramp tones (light from the top-left), not random noise.
- Raised parts get a 1px highlight rim (top/left) and a shadow rim (bottom/right) plus a soft occlusion
  shadow cast down-right onto whatever is under them.
- Wear is sparse and deliberate: a few short scratches and edge chips where hands and tools would touch.
- Glows bloom: a lit pixel tints its neighbours, and glass gets a diagonal reflection streak.
All helpers draw on blocks.Canvas (px access, 16x16 or any size).
"""
import math, random
from pixel import P, mix

BAYER4 = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]

def R(r):
    return P[r] if isinstance(r, str) else r

def tone_at(ramp, t, x, y):
    """Continuous tone t (0..4) -> ramp colour, dithered with a 4x4 Bayer matrix between the two nearest tones."""
    ramp = R(ramp)
    t = max(0.0, min(len(ramp) - 1.0, t))
    lo = int(math.floor(t)); f = t - lo
    hi = min(len(ramp) - 1, lo + 1)
    # narrow dither band: mostly solid tones, dithered only around the midpoint (cleaner, Create-like)
    f = max(0.0, min(1.0, (f - 0.5) * 2.2 + 0.5))
    return ramp[hi] if f * 16 > BAYER4[y % 4][x % 4] + 0.5 else ramp[lo]

def tone_mix(ramp, t, steps=3):
    """Continuous tone -> colour, blended between ramp tones and quantised to 1/steps (soft bands, no dither)."""
    ramp = R(ramp)
    t = max(0.0, min(len(ramp) - 1.0, round(t * steps) / steps))
    lo = int(math.floor(t)); hi = min(len(ramp) - 1, lo + 1)
    return mix(ramp[lo], ramp[hi], t - lo)

def surface(c, ramp, x0, y0, x1, y1, t_tl, t_br, wobble=0.0, seed=0, dither=False):
    """Gradient over a rectangle, tone t_tl at the top-left corner to t_br at the bottom-right.
    Default: soft quantised bands (Create-like); dither=True uses ordered dithering between ramp tones."""
    rnd = random.Random(seed)
    w, h = max(1, x1 - x0 - 1), max(1, y1 - y0 - 1)
    for y in range(y0, y1):
        for x in range(x0, x1):
            u = ((x - x0) / w * 0.45 + (y - y0) / h * 0.55)
            t = t_tl + (t_br - t_tl) * u + (rnd.uniform(-wobble, wobble) if wobble else 0)
            c.set(x, y, tone_at(ramp, t, x, y) if dither else tone_mix(ramp, t))

def rim(c, ramp, x0, y0, x1, y1, hi=4, lo=0, mid=None):
    """Raised 1px rim: highlight on top/left, shadow on bottom/right, mid tone on the two odd corners."""
    r = R(ramp)
    for x in range(x0, x1):
        c.set(x, y0, r[hi]); c.set(x, y1 - 1, r[lo])
    for y in range(y0, y1):
        c.set(x0, y, r[hi]); c.set(x1 - 1, y, r[lo])
    m = r[mid if mid is not None else (hi + lo) // 2]
    c.set(x1 - 1, y0, m); c.set(x0, y1 - 1, m)

def recess(c, ramp, x0, y0, x1, y1, lo=0, hi=3):
    """Sunken 1px rim (the opposite light): shadow on top/left, highlight on bottom/right."""
    rim(c, ramp, x0, y0, x1, y1, hi=lo, lo=hi, mid=(lo + hi) // 2)

def shade(c, x, y, f):
    """Occlusion (f<1) / highlight (f>1). Palette colours step one tone along their own ramp (strict palette);
    anything else is multiplied."""
    if not (0 <= x < c.w and 0 <= y < c.h):
        return
    col = c.px[x, y]
    from pixel import _ramp_of
    rt = _ramp_of(col)
    if rt:
        r, t = rt
        c.px[x, y] = r[max(0, t - 1)] if f < 1 else r[min(4, t + 1)]
        return
    if f < 1:
        cool = (40, 34, 72)
        k = (1 - f) * 0.35
        col = tuple(int(col[i] * f * (1 - k) + cool[i] * k * f) for i in range(3)) + (col[3],)
    else:
        col = tuple(min(255, int(col[i] * f + (f - 1) * 30)) for i in range(3)) + (col[3],)
    c.px[x, y] = col

def drop_shadow(c, mask, f=0.72, dx=1, dy=1):
    """Occlusion cast down-right by the pixels in mask (a set of (x,y)) onto pixels not in mask."""
    for (x, y) in mask:
        p = (x + dx, y + dy)
        if p not in mask:
            shade(c, p[0], p[1], f)

def bolt(c, x, y, ramp='brass', shadow=True):
    """2x2 bolt head: bright cap, dark rim, occlusion below-right."""
    r = R(ramp)
    c.set(x, y, r[4]); c.set(x + 1, y, r[2]); c.set(x, y + 1, r[2]); c.set(x + 1, y + 1, r[1])
    if shadow:
        shade(c, x + 2, y + 1, 0.7); shade(c, x + 1, y + 2, 0.7); shade(c, x + 2, y + 2, 0.75)

def screw(c, x, y, ramp='steel_l'):
    """1px screw with a slot glint."""
    r = R(ramp)
    c.set(x, y, r[3]); shade(c, x + 1, y + 1, 0.7)

def scratches(c, ramp, n, seed, box=(1, 1, 15, 15), tone=None, length=(2, 3)):
    """Short diagonal light scratches (wear on plate)."""
    rnd = random.Random(seed)
    r = R(ramp)
    x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = rnd.randrange(x0, x1), rnd.randrange(y0, y1)
        L = rnd.randint(*length)
        d = rnd.choice((1, -1))
        for i in range(L):
            if x0 <= x + i * d < x1 and y0 <= y + i < y1:
                cur = c.px[x + i * d, y + i]
                c.set(x + i * d, y + i, mix(cur, r[tone if tone is not None else 3], 0.6 if i else 0.85))

def chips(c, ramp, pts, tone=4):
    r = R(ramp)
    for (x, y) in pts:
        c.set(x, y, r[tone])

def glow(c, cx, cy, radius, ramp, strength=0.55, core=4):
    """Bloom: tint pixels around (cx,cy) toward the glow ramp's bright tones, falling off with distance."""
    r = R(ramp)
    for y in range(int(cy - radius - 1), int(cy + radius + 2)):
        for x in range(int(cx - radius - 1), int(cx + radius + 2)):
            if not (0 <= x < c.w and 0 <= y < c.h):
                continue
            d = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
            if d > radius:
                continue
            k = (1 - d / radius) ** 1.6 * strength
            c.px[x, y] = mix(c.px[x, y], r[core], k)

def glass(c, x0, y0, x1, y1, ramp='glass', base=1.2, streak=True, alpha=None):
    """Glass pane: cool gradient, two diagonal reflection streaks, bright top-left corner glint."""
    surface(c, ramp, x0, y0, x1, y1, base + 0.8, base - 0.6)
    r = R(ramp)
    if streak:
        w = x1 - x0
        for y in range(y0, y1):
            for x in range(x0, x1):
                s = (x - x0) + (y - y0)
                if s in (w // 2 + 1, w // 2 + 2) or s == w // 2 + 4:
                    c.set(x, y, mix(c.px[x, y], r[4], 0.55 if s != w // 2 + 4 else 0.3))
    c.set(x0, y0, r[4])

def disc(c, cx, cy, rad, ramp, t_hi=3.6, t_lo=0.8, inner=0.0):
    """Shaded disc (lit from the top-left), optional hole of radius inner."""
    for y in range(c.h):
        for x in range(c.w):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            d = math.hypot(dx, dy)
            if d > rad or d < inner:
                continue
            l = (-dx - dy) / (rad * 1.6)
            t = (t_hi + t_lo) / 2 + l * (t_hi - t_lo)
            c.set(x, y, R(ramp)[max(0, min(4, int(round(t))))])

def ring(c, cx, cy, r_out, r_in, ramp, t_hi=4, t_lo=1):
    """Lit ring (bezel): bright on the upper-left arc, dark on the lower-right."""
    for y in range(c.h):
        for x in range(c.w):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            d = math.hypot(dx, dy)
            if r_in <= d <= r_out:
                a = (-dx - dy) / max(0.01, d) / 1.414  # -1..1, +1 facing the light
                t = (t_hi + t_lo) / 2 + a * (t_hi - t_lo) / 2
                c.set(x, y, R(ramp)[max(0, min(4, int(round(t))))])

def cells(n, seed, w=16, h=16, sx=1.0, sy=1.0):
    """Tileable Voronoi: returns (id_map, edge_map). edge = d2 - d1 (small near cell borders).
    sx/sy stretch the distance metric (sx>1 makes cells tall, sy>1 makes them wide: strata)."""
    rnd = random.Random(seed)
    pts = [(rnd.uniform(0, w), rnd.uniform(0, h)) for _ in range(n)]
    ids, edge = {}, {}
    for y in range(h):
        for x in range(w):
            ds = []
            for i, (px_, py_) in enumerate(pts):
                dx = min(abs(x + 0.5 - px_), w - abs(x + 0.5 - px_)) * sx
                dy = min(abs(y + 0.5 - py_), h - abs(y + 0.5 - py_)) * sy
                ds.append((math.hypot(dx, dy), i))
            ds.sort()
            ids[x, y] = ds[0][1]
            edge[x, y] = ds[1][0] - ds[0][0]
    return ids, edge

def stone(c, ramp, n, seed, base=2.2, spread=0.7, sx=1.0, sy=1.0, crevice=0.0, rim_light=True, speck=0.18):
    """Natural stone / soil: Voronoi slabs. Each slab is one flat tone (a few speckles), with a thin dark crack on
    its bottom/right border and a 1px light lip on its top border. crevice>0 deepens the cracks."""
    rnd = random.Random(seed * 31 + 7)
    ids, edge = cells(n, seed, c.w, c.h, sx, sy)
    tone = {}
    for i in sorted(set(ids.values())):
        tone[i] = int(round(base + rnd.uniform(-spread, spread)))
    W, H = c.w, c.h
    Rm = R(ramp)
    for y in range(H):
        for x in range(W):
            i = ids[x, y]
            t = tone[i]
            up = ids[x, (y - 1) % H]
            dn, rt = ids[x, (y + 1) % H], ids[(x + 1) % W, y]
            if rnd.random() < speck:
                t += rnd.choice((-1, 1))
            if rim_light and up != i:
                t += 1
            if dn != i or rt != i:
                t = min(t, tone[i]) - 1 - int(round(crevice))
            c.set(x, y, Rm[max(0, min(len(Rm) - 1, t))])
    return ids

def leaves(c, ramp, seed, n=46):
    """Foliage: dark canopy filled with small overlapping leaves, each lit on its upper-left pixel."""
    rnd = random.Random(seed)
    Rm = R(ramp)
    for y in range(c.h):
        for x in range(c.w):
            c.set(x, y, Rm[1] if (x * 3 + y * 5) % 7 else Rm[0])
    shapes = [((0, 0), (1, 0), (0, 1), (1, 1)), ((0, 0), (1, 0), (1, 1), (2, 1)), ((1, 0), (0, 1), (1, 1), (1, 2)),
              ((0, 0), (1, 1), (0, 1))]
    for _ in range(n):
        x, y = rnd.randrange(16), rnd.randrange(16)
        sh = rnd.choice(shapes)
        t = rnd.choice((2, 2, 3, 3, 4))
        for j, (dx, dy) in enumerate(sh):
            c.set((x + dx) % 16, (y + dy) % 16, Rm[t if j else min(4, t + 1)])
        c.set((x + 1) % 16, (y + 2) % 16, Rm[0])
