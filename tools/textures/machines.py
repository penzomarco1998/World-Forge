"""Custom Machinery controller textures: one shared casing + a front per machine (idle / running)."""
from PIL import Image
from pixel import P, mix
from blocks import Canvas, plating, S, SL, B, V

from paint import surface, rim, recess, shade, bolt, screw, scratches, glow, glass, disc, ring, tone_at, tone_mix

def _frame(c, seed):
    """Shared machine frame (Create-casing feel): bevelled light-steel border, recessed inner panel, brass corner
    caps with a bolt. Every controller face starts from this so machines read as one family next to Create's."""
    surface(c, 'steel_l', 0, 0, 16, 16, 2.6, 1.6, seed=seed)
    for i in range(16):
        c.set(i, 0, SL[4]); c.set(0, i, SL[3]); c.set(i, 15, S[0]); c.set(15, i, S[0])
        c.set(i, 14, SL[1]); c.set(14, i, SL[1])
    c.set(15, 0, SL[1]); c.set(0, 15, SL[1])
    surface(c, 'steel', 2, 2, 14, 14, 2.1, 1.3, seed=seed)
    for i in range(2, 14):                 # inner panel sits 1px below the frame: shadow under the top/left lip
        c.set(i, 2, S[0]); c.set(2, i, S[0])
        c.set(i, 13, S[3]); c.set(13, i, S[3])
    for (x, y) in ((0, 0), (14, 0), (0, 14), (14, 14)):   # brass corner bolts
        c.set(x, y, B[4] if (x, y) == (0, 0) else B[3]); c.set(x + 1, y, B[2]); c.set(x, y + 1, B[2]); c.set(x + 1, y + 1, B[0])
    return c

def casing_side():
    c = _frame(Canvas(), 50)
    for y in (5, 8, 11):                    # vent louvres
        for x in range(4, 12):
            c.set(x, y - 1, S[0]); c.set(x, y, S[3] if x < 11 else S[2])
        for x in range(4, 12):
            shade(c, x, y + 1, 0.8)
    scratches(c, 'steel', 1, 50, box=(3, 3, 13, 13), tone=3)
    return c.img

def casing_top():
    c = _frame(Canvas(), 51)
    ring(c, 8, 8, 4.6, 3.4, 'brass', 4, 0)   # kinetic socket (Create shaft collar)
    disc(c, 8, 8, 3.4, 'steel', t_hi=0.4, t_lo=0.0)
    W = P['wood']
    for i in range(6, 10):                   # andesite shaft end, seen from above
        for j in range(7, 9):
            c.set(i, j, W[3] if j == 7 else W[1]); c.set(j, i, W[3] if j == 7 else W[1])
    c.set(7, 7, W[4])
    return c.img

def casing_bottom():
    c = _frame(Canvas(), 52)
    for (x, y) in ((5, 5), (9, 5), (5, 9), (9, 9)):
        screw(c, x + 1, y + 1)
    return c.img

# 8x8 motifs: chars -> (ramp, tone); 'A'..'D' use the machine accent ramp at tones 1..4
ICON = {
    'vortex':  ['..DDDD..', '.D....C.', 'D..CC..C', 'D.C..B.C', 'C.B..C.D', 'C..CC..D', '.C....D.', '..DDDD..'],
    'coil':    ['bbbbbbbb', '.cccccc.', '.CCCCCC.', '.cccccc.', '.CCCCCC.', '.cccccc.', '...DD...', 'bbbbbbbb'],
    'fan':     ['...D....', '...DC...', 'B..CC...', 'BBCDDCC.', '.CCDDCBB', '...CC..B', '...CD...', '....D...'],
    'press':   ['bbbbbbbb', 'bbbbbbbb', '...bb...', '........', 'AAAAAAAA', 'BBBBBBBB', 'CCCCCCCC', 'AAAAAAAA'],
    'sprout':  ['........', '...D....', '..DCD...', '...C.D..', '.D.C.C..', '..CCC...', 'ssssssss', 'ssssssss'],
    'crop':    ['.D..D..D', '.C.DC..C', 'DC.C.DC.', 'C..C.C..', 'C.CC.C.C', 'CC.C.CC.', 'ssssssss', 'ssssssss'],
    'drop':    ['bbbbbbbb', '...bb...', '...DD...', '..DCCD..', '.DCCCCD.', '.CCBBCC.', '..CBBC..', '...CC...'],
    'core':    ['..CCCC..', '.CBBBBC.', 'CBDDDDBC', 'CBDDDDBC', 'CBDDDDBC', 'CBDDDDBC', '.CBBBBC.', '..CCCC..'],
    'swirl':   ['........', '.CCCCC..', 'C.....C.', '..DDD..C', '.D...D.C', '.D.C..D.', '..D..D..', '...DD...'],
    'bolt':    ['....DD..', '...DD...', '..DD....', '.DDDDDD.', '....DD..', '...DD...', '..DD....', '.D......'],
    'capsule': ['...bb...', '..bbbb..', '..BDDB..', '..BDDB..', '..BCCB..', '..BCCB..', '..bbbb..', '...bb...'],
    'bubbles': ['.D...C..', '...B...D', '.C..D...', 'D..B..C.', 'AAAAAAAA', 'BBBBBBBB', 'BBCBBBCB', 'AAAAAAAA'],
    'well':    ['bbbbbbbb', 'b......b', 'b.AAAA.b', 'b.ABBA.b', 'b.ABDA.b', 'b.ABBA.b', 'b.AAAA.b', 'bbbbbbbb'],
    'tower':   ['.bbbbbb.', '.CCCCCC.', '.bbbbbb.', '.CCCCCC.', '.bbbbbb.', '.DDDDDD.', '.bbbbbb.', '.DDDDDD.'],
    'flame':   ['...D....', '..DD..D.', '..DCD.D.', '.DCCCDD.', '.DCBBCD.', 'DCBAABCD', 'bbbbbbbb', 'bbbbbbbb'],
    'rings':   ['..DDDD..', '.D....D.', 'D.CCCC.D', 'D.C..C.D', 'D.C..C.D', 'D.CCCC.D', '.D....D.', '..DDDD..'],
    'rift':    ['...CC...', '..CDDC..', '.CDBBDC.', 'CDB..BDC', 'CDB..BDC', '.CDBBDC.', '..CDDC..', '...CC...'],
    'out':     ['...DD...', '..DDDD..', '.DDDDDD.', '...DD...', '...DD...', '..CCCC..', '.CBBBBC.', 'CBAAAABC'],
    'in':      ['CBAAAABC', '.CBBBBC.', '..CCCC..', '...DD...', '...DD...', '.DDDDDD.', '..DDDD..', '...DD...'],
    'tank':    ['bbbbbbbb', 'b.BBBB.b', 'b.BDDB.b', 'b.BDDB.b', 'b.BCCB.b', 'b.CCCC.b', 'b.CCCC.b', 'bbbbbbbb'],
    'spores':  ['.D..C...', '...D..D.', 'C.D.D...', '..DCD.C.', '.D.D..D.', '..C.D...', 'ssssssss', 'ssssssss'],
    'blade':   ['.D..C..D', '..D..D..', 'bbbbbbbb', '.bb..bb.', '..bbbb..', '...bb...', 'ssssssss', 'ssssssss'],
    'cloud':   ['..CCC...', '.CDDDCC.', 'CDDDDDDC', '.CCCCCC.', '........', '..B..B..', '.B..B..B', '..B..B..'],
}

SHAPES = ('port', 'screen', 'grille', 'hatch')

def _window(c, shape, running, accent):
    """Draws the window recess for a front and returns the set of interior pixels the motif may use."""
    A = P[accent]
    inside = set()
    if shape == 'port':        # round porthole, brass bezel
        for y in range(16):
            for x in range(16):
                if ((x + 0.5 - 8) ** 2 + (y + 0.5 - 8) ** 2) ** 0.5 < 4.7: inside.add((x, y))
        ring(c, 8, 8, 6.0, 4.6, 'brass', 4, 0)
    elif shape == 'screen':    # rectangular glass tank, steel bezel with brass corner pins
        inside = {(x, y) for x in range(4, 12) for y in range(4, 12)}
        rim(c, 'steel', 3, 3, 13, 13, hi=0, lo=3)
    elif shape == 'grille':    # louvred intake: motif seen between slats
        inside = {(x, y) for x in range(4, 12) for y in range(4, 12)}
        rim(c, 'steel', 3, 3, 13, 13, hi=0, lo=3)
    else:                      # 'hatch': arched furnace mouth with a brass lintel
        inside = {(x, y) for x in range(4, 12) for y in range(5, 12)} - {(4, 5), (11, 5)}
        for x in range(3, 13):
            c.set(x, 3, B[4] if x < 12 else B[2]); c.set(x, 4, B[1])
        for y in range(5, 13):
            c.set(3, y, S[0]); c.set(12, y, S[3])
        for x in range(3, 13): c.set(x, 12, S[3])
    # interior: dark, slightly lit from below by whatever runs inside
    W = P['void'] if accent == 'void' else P['steel']
    for (x, y) in inside:
        t = 0.35 + (y - 4) * 0.05
        if running: t += 0.35
        c.set(x, y, tone_mix(W, t, 4) if accent == 'void' else mix(tone_mix('steel', t * 0.8, 4), A[0], 0.45 if running else 0.25))
    return inside

def front(icon, accent, running, shape=None):
    A = P[accent]
    shape = shape or ICON_SHAPE.get(icon, 'port')
    c = _frame(Canvas(), 53)
    inside = _window(c, shape, running, accent)
    rows = ICON[icon]
    lit = []
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == '.':
                continue
            px, py = 4 + x, 4 + y
            if ch in 'ABCD':
                t = 'ABCD'.index(ch) + 1
                col = A[t] if running else mix(A[max(0, t - 1)], S[2], 0.45)
                if running and t >= 3: lit.append((px, py))
            elif ch == 'b': col = B[3 if running else 1] if (x + y) % 3 else B[2 if running else 1]
            elif ch == 'c': col = P['copper'][3 if running else 1]
            elif ch == 's': col = P['soil'][2 if (x + y) % 3 else 1]
            if (px, py) in inside or shape != 'port':
                c.set(px, py, col)
    if running and lit:
        cx = sum(p[0] for p in lit) / len(lit) + 0.5; cy = sum(p[1] for p in lit) / len(lit) + 0.5
        glow(c, cx, cy, 6.5, accent, 0.28, core=4)
    if shape == 'grille':
        for y in (4, 8):
            for x in range(4, 12):
                c.set(x, y, SL[3] if x < 11 else SL[2]); shade(c, x, y + 1, 0.8)
    # glass: reflection streak across the window (top-left), stronger when dark
    for (x, y) in inside:
        s = (x - 4) + (y - 4)
        if s == 1 or s == 3:
            c.set(x, y, mix(c.px[x, y], (235, 240, 255, 255), 0.18 if s == 1 else 0.10))
    if shape == 'screen':
        for (x, y) in ((3, 3), (12, 3), (3, 12), (12, 12)):
            c.set(x, y, B[3] if (x, y) == (3, 3) else B[1])
    # status lamp in the top frame: dark when idle, the machine's hue with bloom when running
    if running:
        c.set(7, 1, A[4]); c.set(8, 1, A[3]); c.set(7, 0, mix(c.px[7, 0], A[4], 0.5)); c.set(8, 0, mix(c.px[8, 0], A[3], 0.5))
    else:
        c.set(7, 1, S[0]); c.set(8, 1, S[1])
    return c.img

# window shape per motif: void/energy machines get portholes, growing things glass tanks, air intakes grilles,
# heat machines a furnace hatch
ICON_SHAPE = {
    'vortex': 'port', 'coil': 'screen', 'fan': 'grille', 'press': 'hatch', 'sprout': 'screen', 'crop': 'screen',
    'drop': 'port', 'core': 'port', 'swirl': 'grille', 'bolt': 'port', 'capsule': 'hatch', 'bubbles': 'screen',
    'well': 'port', 'tower': 'grille', 'flame': 'hatch', 'rings': 'port', 'rift': 'port', 'out': 'port',
    'in': 'port', 'tank': 'screen', 'spores': 'screen', 'blade': 'screen', 'cloud': 'grille',
}

# machine id -> (icon, accent ramp)
MACHINES = {
    'void_collector': ('vortex', 'void'),
    'flux_condenser': ('coil', 'void'),
    'flux_turbine': ('fan', 'void'),
    'strata_press': ('press', 'crust'),
    'cultivation_planter': ('sprout', 'life'),
    'station_planter': ('sprout', 'life'),
    'hydroponic_bed_wheat': ('crop', 'fuel'),
    'hydroponic_bed_carrot': ('crop', 'ember'),
    'hydroponic_bed_potato': ('crop', 'sand'),
    'condensation_tap': ('drop', 'flow'),
    'forge_core': ('core', 'void'),
    'atmospheric_condenser': ('swirl', 'air'),
    'charge_collector': ('bolt', 'storm'),
    'charge_former': ('capsule', 'crust'),
    'cultivation_vat': ('bubbles', 'life'),
    'deep_brine_well': ('well', 'flow'),
    'fractional_tower': ('tower', 'air'),
    'leaching_vat': ('bubbles', 'crust'),
    'lode_smelter': ('flame', 'ember'),
    'resonance_chamber': ('rings', 'reso'),
    'rift_anchor': ('rift', 'void'),
    'rift_link_send': ('out', 'void'),
    'rift_link_receive': ('in', 'void'),
    'specimen_vat': ('tank', 'life'),
    'spore_culturer': ('spores', 'life'),
    'spore_harvester': ('blade', 'life'),
    'vapor_condenser': ('cloud', 'air'),
}
