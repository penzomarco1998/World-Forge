"""Formed multiblock visuals (Immersive Engineering style).

When a multiblock is complete, every part block (not the controller) is swapped to
worldforge:formed_<machine>[piece=i, facing=f]. Each piece renders its 16^3 slice of one big model, so the
whole structure looks like a single machine. The controller stays a Custom Machinery block and keeps its
own appearance (models/machine/<id>.json (CM only loads models from models/machine), or a custom one listed in CONTROLLER_MODELS).

Model space: pixels, the controller's cell is [0,16)^3, front = north (-z). Boxes may span many cells;
the slicer clips them per cell and drops faces that only exist because of the cut.
Pieces are numbered by sorted cell offset (model frame); worldforge_formed.js uses the same order.
"""
import json, math, os, sys
from PIL import Image
from pixel import P, mix
from blocks import Canvas, plating, S, SL, B, V

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'slice-01', 'tools'))
import multiblocks as MB

T = 'worldforge:block/formed/'

# ---------------------------------------------------------------- textures (Forgeworks v2: see paint.py)
from paint import surface, rim, recess, shade, bolt, screw, scratches, glow as bloom, glass, disc, ring, tone_at, tone_mix, stone
C_ = P['copper']

def tex_plat_top():
    """Machine plinth deck: tread plate (raised diamond lugs) with a light lip and dark seam."""
    c = Canvas()
    surface(c, 'steel', 0, 0, 16, 16, 2.3, 1.7, seed=60)
    for y in range(1, 15, 4):
        for x in range(1 + (y // 4 % 2) * 2, 15, 4):
            c.set(x, y, S[3]); c.set(x + 1, y + 1, S[3]); c.set(x + 1, y, S[2]); shade(c, x + 2, y + 1, 0.75); shade(c, x + 1, y + 2, 0.75)
    for i in range(16):
        c.set(i, 0, S[3]); c.set(0, i, S[3]); c.set(i, 15, S[0]); c.set(15, i, S[0])
    return c.img

def tex_plat_side():
    """Plinth side: brass cap rail, hazard band, bolted skirt."""
    c = Canvas()
    surface(c, 'steel', 0, 0, 16, 16, 2.2, 1.3, seed=61)
    for x in range(16):
        c.set(x, 0, B[4]); c.set(x, 1, B[3]); c.set(x, 2, B[1])
        shade(c, x, 3, 0.65)
        for y in (6, 7, 8):
            stripe = ((x + y) // 3) % 2 == 0
            c.set(x, y, (P['crust'][3] if y == 6 else P['crust'][2]) if stripe else (S[1] if y == 6 else S[0]))
        c.set(x, 5, S[0]); c.set(x, 9, S[3])
        c.set(x, 15, S[0])
    for x in (2, 13):
        bolt(c, x, 11, 'steel_l')
    return c.img

def tex_brass():
    """Brushed brass cap: horizontal brush lines, bright top lip, dark bottom edge."""
    c = Canvas()
    surface(c, 'brass', 0, 0, 16, 16, 3.2, 2.0, seed=62)
    for y in (3, 7, 11):
        for x in range(1, 15):
            if (x * 5 + y) % 7: c.set(x, y, mix(c.px[x, y], B[4], 0.25))
    rim(c, 'brass', 0, 0, 16, 16, hi=4, lo=0)
    return c.img

def tex_post():
    """Support column: rounded steel shaft (lit left), brass collars top and bottom."""
    c = Canvas()
    for y in range(16):
        for x in range(16):
            u = x / 15
            t = 3.4 - u * 2.8 + (0.6 if 3 <= x <= 5 else 0)
            c.set(x, y, tone_mix('steel_l', t, 3))
    for y, t in ((0, 4), (1, 3), (2, 1), (13, 4), (14, 2), (15, 0)):
        for x in range(16):
            c.set(x, y, B[t] if x not in (0, 15) else B[max(0, t - 1)])
    for x in range(16):
        shade(c, x, 3, 0.7)
    return c.img

def tex_coil():
    """Copper coil winding: rounded copper turns with a violet Flux gap every fourth row."""
    c = Canvas()
    for y in range(16):
        k = y % 4
        for x in range(16):
            if k == 3:
                c.set(x, y, V[4] if (x % 5 == 0) else V[3])
            else:
                t = (3.6, 2.6, 1.2)[k] - (x % 8) * 0.04
                c.set(x, y, tone_mix(C_, t, 3))
    return c.img

def tex_glow(rname):
    """Glowing lens: bright core, soft falloff, a dark rim so it reads as an object."""
    Rm = P[rname]
    c = Canvas()
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 7.5)
            c.set(x, y, tone_mix(Rm, 4.4 - d * 0.32, 4))
    rim(c, rname, 0, 0, 16, 16, hi=2, lo=1)
    c.set(5, 5, (255, 255, 255, 255)); c.set(6, 5, mix(Rm[4], (255, 255, 255, 255), 0.6))
    return c.img

def tex_glass(rname):
    """Tinted glass panel in a thin steel frame, two reflection streaks."""
    c = Canvas()
    glass(c, 0, 0, 16, 16, rname, base=1.9)
    rim(c, 'steel_l', 0, 0, 16, 16, hi=3, lo=0)
    return c.img

def tex_pipe():
    """Flux pipe: round glass tube with a bright violet core, brass joints at both ends."""
    c = Canvas()
    for y in range(16):
        for x in range(16):
            d = abs(x - 7.5)
            if d < 6:
                c.set(x, y, tone_mix('void', 4.3 - d * 0.55 + (0.5 if x in (4, 5) else 0), 3))
            else:
                c.set(x, y, SL[2] if x < 8 else S[1])
    for y, t in ((0, 4), (1, 2), (14, 3), (15, 0)):
        for x in range(16):
            c.set(x, y, B[t])
    return c.img

def tex_press():
    """Press platen: heavy bolted slab with a brass rail and a hot violet seam at the striking edge."""
    c = Canvas()
    surface(c, 'steel', 0, 0, 16, 16, 2.0, 1.1, seed=64)
    rim(c, 'steel', 0, 0, 16, 16, hi=3, lo=0)
    for x in range(16):
        c.set(x, 3, B[4]); c.set(x, 4, B[2]); shade(c, x, 5, 0.7)
    for x in (2, 7, 12):
        bolt(c, x, 8, 'steel_l')
    for x in range(1, 15):
        c.set(x, 13, V[3] if x % 3 else V[4]); c.set(x, 14, V[1])
    return c.img

def tex_turbine_side():
    c = Canvas()
    surface(c, 'brass', 0, 0, 16, 16, 3.0, 1.8, seed=65)
    for x in range(16):
        c.set(x, 0, B[4]); c.set(x, 15, B[0])
    for y in range(4, 12, 2):
        for x in range(1, 15):
            c.set(x, y, S[0]); c.set(x, y + 1, B[3])
    return c.img

def tex_fan(n=48):
    """Span texture for the turbine drum top."""
    c = Canvas(n, n)
    ctr = (n - 1) / 2
    for y in range(n):
        for x in range(n):
            dx, dy = x - ctr, y - ctr
            d = math.hypot(dx, dy)
            a = math.atan2(dy, dx)
            if d > n / 2 - 3:
                col = B[3] if d < n / 2 - 1 else B[0]
            elif d < 5:
                col = V[4] if d < 3 else V[3]
            else:
                blade = (math.sin(a * 6 + d * 0.18) > 0.35)
                col = SL[3] if blade and (-dx - dy) > 0 else SL[2] if blade else mix(V[0], V[1], 0.6)
            c.set(x, y, col)
    return c.img

def tex_dais(n=80):
    """Span texture for the 5x5 Forge dais top: inlaid rings meeting at the Core, glowing grooves."""
    c = Canvas(n, n)
    for y in range(n):
        for x in range(n):
            c.set(x, y, tone_mix('steel', 1.6 - (x + y) / (2 * n) * 0.8, 3))
    ctr = (n - 1) / 2
    for y in range(n):
        for x in range(n):
            d = math.hypot(x - ctr, y - ctr)
            for r in (14, 26, 36):
                if abs(d - r) < 0.75:
                    c.set(x, y, V[3] if r != 26 else B[3])
                elif abs(d - r - 1) < 0.5 and r != 26:
                    c.set(x, y, V[1])
            if (abs(x - ctr) < 0.8 or abs(y - ctr) < 0.8 or abs(abs(x - ctr) - abs(y - ctr)) < 0.6) and d > 14:
                c.set(x, y, V[2])
    bloom(c, ctr + 0.5, ctr + 0.5, 22, 'void', 0.25, core=3)
    for i in range(0, n, 16):  # tile seams every block so it still reads as 16x scale
        for j in range(n):
            c.set(j, i, mix(c.px[j, i], S[0], 0.7)); c.set(i, j, mix(c.px[i, j], S[0], 0.7))
    rim(c, 'brass', 0, 0, n, n, hi=4, lo=0)
    return c.img

def tex_halo():
    """Forge halo ring segment: brass band with a glowing Flux channel."""
    c = Canvas()
    surface(c, 'brass', 0, 0, 16, 16, 3.1, 2.0, seed=67)
    for x in range(16):
        c.set(x, 0, B[4]); c.set(x, 15, B[0])
        c.set(x, 6, B[0]); c.set(x, 9, B[4])
        c.set(x, 7, V[4] if x % 4 == 0 else V[3]); c.set(x, 8, V[3] if x % 4 == 0 else V[2])
    for x in (1, 13):
        bolt(c, x, 2, 'brass', shadow=False); bolt(c, x, 11, 'brass', shadow=False)
    return c.img

def tex_obelisk():
    """Forge obelisk: dark steel with brass edge rails and a Flux core line."""
    c = Canvas()
    surface(c, 'steel', 0, 0, 16, 16, 1.8, 0.8, seed=68)
    for y in range(16):
        c.set(0, y, SL[2]); c.set(15, y, S[0])
        c.set(6, y, S[0]); c.set(7, y, V[4] if y % 4 == 0 else V[3]); c.set(8, y, V[2]); c.set(9, y, S[2])
    for y in (4, 12):
        for x in range(16):
            c.set(x, y, B[3] if x not in (7, 8) else V[4]); c.set(x, y + 1, B[1] if x not in (7, 8) else V[2])
    bloom(c, 8, 8, 5, 'void', 0.18, core=3)
    return c.img

def tex_bed(crop):
    """Hydroponic / planter bed top: soil rows with crop tufts, water channels between them."""
    c = Canvas()
    stone(c, 'soil', 14, 70, base=2.0, spread=0.5)
    F = P['flow']
    for y in range(16):
        for x in (0, 5, 10):
            if x == 0:
                c.set(x, y, S[2])
            else:
                c.set(x, y, tone_mix(F, 2.6 + math.sin((y + x) * 0.8) * 0.8, 3))
    cols = {'wheat': P['fuel'], 'carrot': P['ember'], 'potato': P['sand'], 'sprout': P['life']}[crop]
    L = P['life']
    for y in range(1, 16, 4):
        for x0 in (2, 7, 12):
            # one plant: leaves in a V, crop colour at the tip
            c.set(x0, y + 1, L[2]); c.set(x0 + 1, y + 1, L[1])
            c.set(x0 - 1 if x0 > 1 else x0, y, L[3]); c.set(x0 + 2 if x0 < 13 else x0 + 1, y, L[2])
            c.set(x0, y, cols[4] if crop != 'sprout' else L[4]); c.set(x0 + 1, y, cols[3] if crop != 'sprout' else L[3])
            shade(c, x0 + 1, y + 2, 0.7)
    return c.img

def tex_core_cage():
    c = Canvas()
    surface(c, 'brass', 0, 0, 16, 16, 3.4, 1.6, seed=69)
    rim(c, 'brass', 0, 0, 16, 16, hi=4, lo=0)
    return c.img

TEXTURES = {
    'plat_top': tex_plat_top, 'plat_side': tex_plat_side, 'brass': tex_brass, 'post': tex_post,
    'coil': tex_coil, 'glow_void': lambda: tex_glow('void'), 'glow_life': lambda: tex_glow('life'),
    'glass_flow': lambda: tex_glass('flow'), 'glass_void': lambda: tex_glass('void'), 'pipe': tex_pipe,
    'press': tex_press, 'turbine_side': tex_turbine_side, 'fan': tex_fan, 'dais': tex_dais,
    'halo': tex_halo, 'obelisk': tex_obelisk, 'bed_wheat': lambda: tex_bed('wheat'),
    'bed_carrot': lambda: tex_bed('carrot'), 'bed_potato': lambda: tex_bed('potato'),
    'bed_sprout': lambda: tex_bed('sprout'), 'core_cage': tex_core_cage,
}
# textures that span a whole box face instead of tiling every 16 px
SPAN = {'fan', 'dais'}

# ---------------------------------------------------------------- model DSL
def box(a, b, side, top=None, bottom=None, **faces):
    f = {d: side for d in ('north', 'south', 'east', 'west')}
    f['up'] = top or side
    f['down'] = bottom or top or side
    f.update(faces)
    return {'from': list(a), 'to': list(b), 'faces': f}

def platform(x0, z0, x1, z1, top='plat_top', y0=-16, y1=0):
    return box((x0, y0, z0), (x1, y1, z1), 'plat_side', top, 'plat_top')

def corners(r=1):
    for cx in (-r, r):
        for cz in (-r, r):
            yield cx * 16, cz * 16

def M_void_collector():
    return [
        box((2, -16, 2), (14, -12, 14), 'plat_side', 'plat_top'),
        box((4, -12, 4), (12, 0, 12), 'post', 'brass'),
        box((5, 16, 5), (11, 20, 11), 'post', 'brass'),
        box((1, 20, 1), (15, 22, 15), 'brass'),
        box((0, 22, 7), (16, 28, 9), 'glass_void'),
        box((7, 22, 0), (9, 28, 16), 'glass_void'),
        box((5, 22, 5), (11, 28, 11), 'glow_void'),
        box((6, 28, 6), (10, 30, 10), 'brass'),
    ]

def coil_columns(h=16):
    out = []
    for cx, cz in corners():
        out += [box((cx + 2, 0, cz + 2), (cx + 14, 2, cz + 14), 'brass'),
                box((cx + 3, 2, cz + 3), (cx + 13, h - 2, cz + 13), 'coil', 'brass'),
                box((cx + 2, h - 2, cz + 2), (cx + 14, h, cz + 14), 'brass')]
    return out

def M_strata_press():
    out = [platform(-16, -16, 32, 32)]
    for cx, cz in corners():
        out.append(box((cx + 4, 0, cz + 4), (cx + 12, 16, cz + 12), 'post', 'brass'))
    out += [box((-16, 22, -16), (32, 32, 32), 'press', 'plat_top', 'press'),
            box((-2, 16, -2), (18, 22, 18), 'brass', 'brass', 'glow_void')]
    return out

def M_planter():
    out = [platform(-16, -16, 32, 32, top='bed_sprout')]
    for cx, cz in corners():
        out += [box((cx + 5, 0, cz + 5), (cx + 11, 16, cz + 11), 'post', 'brass')]
    out += [box((-4, 26, -4), (20, 30, 20), 'brass', 'plat_top', 'glow_life'),
            box((6, 30, 6), (10, 32, 10), 'post')]
    return out

def M_hydroponic(crop):
    def f():
        out = [platform(-16, -16, 32, 32, top='bed_' + crop)]
        for cx, cz in corners():
            out += [box((cx + 6, 0, cz + 6), (cx + 10, 10, cz + 10), 'post'),
                    box((cx + 3, 10, cz + 3), (cx + 13, 13, cz + 13), 'brass', 'brass', 'glow_life')]
        return out
    return f

def M_condensation_tap():
    out = [platform(-16, -16, 32, 32)]
    for cx, cz in corners():
        out += [box((cx + 5, 0, cz + 5), (cx + 11, 16, cz + 11), 'pipe', 'brass')]
    out += [box((2, 16, 2), (14, 24, 14), 'glass_flow'),
            box((4, 24, 4), (12, 28, 12), 'brass'),
            box((7, 28, 7), (9, 32, 9), 'pipe')]
    return out

def M_forge_core():
    out = [box((-32, -16, -32), (48, 0, 48), 'plat_side', 'dais', 'plat_top')]
    for cx, cz in corners(2):
        out += [box((cx + 2, 0, cz + 2), (cx + 14, 4, cz + 14), 'brass'),
                box((cx + 4, 4, cz + 4), (cx + 12, 28, cz + 12), 'obelisk', 'brass'),
                box((cx + 5, 28, cz + 5), (cx + 11, 32, cz + 11), 'glow_void'),
                box((cx + 6, 32, cz + 6), (cx + 10, 36, cz + 10), 'brass')]
    out += [box((-32, 36, -32), (48, 44, -24), 'halo', 'brass'),
            box((-32, 36, 40), (48, 44, 48), 'halo', 'brass'),
            box((-32, 36, -24), (-24, 44, 40), 'halo', 'brass'),
            box((40, 36, -24), (48, 44, 40), 'halo', 'brass')]
    return out

MODELS = {
    'void_collector': M_void_collector,
    'strata_press': M_strata_press,
    'cultivation_planter': M_planter,
    'station_planter': M_planter,
    'hydroponic_bed_wheat': M_hydroponic('wheat'),
    'hydroponic_bed_carrot': M_hydroponic('carrot'),
    'hydroponic_bed_potato': M_hydroponic('potato'),
    'condensation_tap': M_condensation_tap,
    'forge_core': M_forge_core,
}

# custom controller models (the CM block itself), idle + running
def controller_forge_core(on):
    glow = 'glow_void'
    return [box((0, 0, 0), (16, 3, 16), 'brass'),
            box((1, 3, 1), (3, 15, 3), 'core_cage'), box((13, 3, 1), (15, 15, 3), 'core_cage'),
            box((1, 3, 13), (3, 15, 15), 'core_cage'), box((13, 3, 13), (15, 15, 15), 'core_cage'),
            box((0, 15, 0), (16, 16, 16), 'brass'),
            box((4, 4, 4), (12, 12, 12) if on else (11, 11, 11), glow)]
CONTROLLER_MODELS = {'forge_core': controller_forge_core}

# ---------------------------------------------------------------- slicing
def model_cells(mid):
    """Cells of the machine in model frame, sorted; index = piece number. Patterns are rotation-symmetric,
    so the pattern's own cell set is the model-frame cell set."""
    return sorted((dx, dy, dz) for dx, dy, dz, _ in MB.cells(mid))

def span_uv(face, lo, hi, blo, bhi):
    """uv for a face slice [lo,hi] of a box [blo,bhi] so the texture spans the whole box face."""
    def r(a, a0, a1): return 16.0 * (a - a0) / (a1 - a0)
    x1, y1, z1 = lo; x2, y2, z2 = hi
    X1, Y1, Z1 = blo; X2, Y2, Z2 = bhi
    if face == 'up':
        return [r(x1, X1, X2), r(z1, Z1, Z2), r(x2, X1, X2), r(z2, Z1, Z2)]
    if face == 'down':
        return [r(x1, X1, X2), 16 - r(z2, Z1, Z2), r(x2, X1, X2), 16 - r(z1, Z1, Z2)]
    if face == 'north':
        return [16 - r(x2, X1, X2), 16 - r(y2, Y1, Y2), 16 - r(x1, X1, X2), 16 - r(y1, Y1, Y2)]
    if face == 'south':
        return [r(x1, X1, X2), 16 - r(y2, Y1, Y2), r(x2, X1, X2), 16 - r(y1, Y1, Y2)]
    if face == 'west':
        return [r(z1, Z1, Z2), 16 - r(y2, Y1, Y2), r(z2, Z1, Z2), 16 - r(y1, Y1, Y2)]
    if face == 'east':
        return [16 - r(z2, Z1, Z2), 16 - r(y2, Y1, Y2), 16 - r(z1, Z1, Z2), 16 - r(y1, Y1, Y2)]

FACE_AXIS = {'west': (0, 0), 'east': (0, 1), 'down': (1, 0), 'up': (1, 1), 'north': (2, 0), 'south': (2, 1)}

def slice_model(boxes, cell):
    ox, oy, oz = (c * 16 for c in cell)
    lo_c, hi_c = (ox, oy, oz), (ox + 16, oy + 16, oz + 16)
    elements = []
    for b in boxes:
        lo = [max(b['from'][i], lo_c[i]) for i in range(3)]
        hi = [min(b['to'][i], hi_c[i]) for i in range(3)]
        if any(hi[i] <= lo[i] for i in range(3)):
            continue
        faces = {}
        for face, tex in b['faces'].items():
            ax, side = FACE_AXIS[face]
            # drop faces created by the cut (inside the original box)
            if side == 0 and lo[ax] > b['from'][ax]: continue
            if side == 1 and hi[ax] < b['to'][ax]: continue
            f = {'texture': '#' + tex}
            if tex in SPAN:
                f['uv'] = [round(v, 4) for v in span_uv(face, lo, hi, b['from'], b['to'])]
            faces[face] = f
        if not faces:
            continue
        elements.append({'from': [lo[i] - lo_c[i] for i in range(3)],
                         'to': [hi[i] - lo_c[i] for i in range(3)], 'faces': faces})
    return elements

def model_json(elements):
    used = sorted({f['texture'][1:] for e in elements for f in e['faces'].values()})
    tex = {u: T + u for u in used}
    tex['particle'] = T + 'plat_side'
    return {'parent': 'minecraft:block/block', 'ambientocclusion': False, 'textures': tex, 'elements': elements}

FACING_Y = {'north': 0, 'east': 90, 'south': 180, 'west': 270}

def write_all(save, jdump, block_imgs, mach_imgs):
    for k, f in TEXTURES.items():
        save(f(), f'textures/block/formed/{k}.png')
    pieces = {}
    for mid, mf in MODELS.items():
        boxes = mf()
        cells = model_cells(mid)
        variants = {}
        for i, cell in enumerate(cells):
            els = slice_model(boxes, cell)
            jdump(model_json(els), f'models/block/formed/{mid}/{i}.json')
            for fac, y in FACING_Y.items():
                v = {'model': f'worldforge:block/formed/{mid}/{i}'}
                if y: v['y'] = y
                variants[f'facing={fac},piece={i}'] = v
        jdump({'variants': variants}, f'blockstates/formed_{mid}.json')
        # item model (never obtainable, but keeps JEI/creative search from showing a missing texture)
        jdump({'parent': 'worldforge:block/formed/' + mid + '/0'}, f'models/item/formed_{mid}.json')
        pieces[mid] = len(cells)
    for mid, cf in CONTROLLER_MODELS.items():
        for on in (False, True):
            jdump(model_json(slice_model(cf(on), (0, 0, 0))), f'models/machine/{mid}{"_on" if on else ""}.json')
    return pieces
