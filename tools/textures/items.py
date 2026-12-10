"""World Forge item sprites. Each function returns a 16x16 RGBA image."""
import math, random
from PIL import Image
from pixel import P, Sprite, outline_pass, polish, mix, darker

def sp(rows, legend, seed=1):
    return Sprite(rows, legend, seed).render()

def sphere(img, cx, cy, r, rname, glow=False, rough=0.0, seed=3, bias=0.0):
    rnd = random.Random(seed)
    px = img.load()
    R = P[rname]
    for y in range(16):
        for x in range(16):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            d = math.hypot(dx, dy)
            if d > r:
                continue
            nz = math.sqrt(max(0.0, 1 - (d / r) ** 2))
            light = (-dx * 0.55 - dy * 0.65) / r + nz * 0.8
            if glow:
                light = 1.2 - d / r * 1.3
            t = 1 + bias + light * 1.6 + (rnd.uniform(-rough, rough))
            px[x, y] = R[max(0, min(4, int(round(t))))]
    return img

def put(img, pts, col):
    px = img.load()
    for x, y in pts:
        if 0 <= x < 16 and 0 <= y < 16:
            px[x, y] = col
    return img

def finish(img):
    return polish(img)

# ---------------------------------------------------------------- Flux line
def void_mote():
    img = Image.new('RGBA', (16, 16))
    sphere(img, 8, 8, 4.6, 'void', glow=True)
    img = finish(img)
    put(img, [(3, 3), (13, 4), (12, 13), (2, 11)], P['void'][4])
    put(img, [(4, 3), (3, 4), (12, 12)], P['void'][3])
    return img

ISO_CUBE = [
    '................',
    '.......TT.......',
    '.....TTTTTT.....',
    '...TTTTTTTTTT...',
    '..TTTTTTTTTTTT..',
    '..LLTTTTTTTTRR..',
    '..LLLLTTTTRRRR..',
    '..LLLLLLRRRRRR..',
    '..LLLLLLRRRRRR..',
    '..LLLLLLRRRRRR..',
    '..LLLLLLRRRRRR..',
    '..LLLLLLRRRRRR..',
    '...LLLLLRRRRR...',
    '....LLLLRRRR....',
    '......LLRR......',
    '................',
]

def iso_cube(rname, rough='fr', seed=1, marks=None):
    rows = list(ISO_CUBE)
    if marks:
        for (x, y, ch) in marks:
            r = list(rows[y]); r[x] = ch; rows[y] = ''.join(r)
    leg = {'T': (rname, 3, rough), 'L': (rname, 2, rough), 'R': (rname, 1, rough),
           'k': (rname, 0, 'f'), 'h': (rname, 4, 'f')}
    return finish(sp(rows, leg, seed))

from handmade import draw as _draw

INERT = [
    '................',
    '.......DD.......',
    '.....DDEDDD.....',
    '...DDDDDDDDDD...',
    '..DDEDDDDDCDDD..',
    '..CCDDDDDDDDBB..',
    '..CCCCDDDDBBBB..',
    '..CCACCCBBBBBB..',
    '..CCAACCBBBABB..',
    '..CCCCCCBBBAAB..',
    '..CDCCCCBBBBBB..',
    '..CCCCCCBBBBBB..',
    '...CCCCCBBBBB...',
    '....CCCCBBBB....',
    '......CCBB......',
    '................',
]

DROSS = [
    '................',
    '................',
    '................',
    '................',
    '................',
    '................',
    '.......DD.......',
    '.....DDCDD......',
    '....DCCCCBD.D...',
    '...DCCKCCCBDCC..',
    '..DCCCCCBCCCCBB.',
    '..CCBCCCCCKCCCB.',
    '.CCCCCKBCCCCBCB.',
    '.CBCCCCCCCBCCBB.',
    '................',
    '................',
]

BIOFUEL = [
    '................',
    '................',
    '......EEDD......',
    '....EEEDDDDD....',
    '...DEEDDDDDDD...',
    '...CCDDDDDDBB...',
    '...CCCCDDBBBB...',
    '...CCCCCBBBBB...',
    '...GGGGGGGGGG...',
    '...CCCCCBBBBB...',
    '...CDCCCBBABB...',
    '...GGGGGGGGGG...',
    '...CCCCCBBBBB...',
    '....CCCCBBBB....',
    '......CCBB......',
    '................',
]

def inert_matter():
    return finish(_draw(INERT, 'inert'))

def dross():
    return finish(_draw(DROSS, 'slag', m3='ember'))

def biofuel():
    return finish(_draw(BIOFUEL, 'fuel', 'bio'))

def _old_inert_matter():
    return iso_cube('inert', marks=[(5, 8, 'k'), (6, 9, 'k'), (6, 10, 'k'), (10, 9, 'k'), (11, 10, 'k'),
                                    (7, 3, 'h'), (6, 4, 'h')], seed=4)

def flux_coil():
    rows = [
        '................',
        '................',
        '....BBBBBBBB....',
        '...BBBBBBBBBB...',
        '....CCCCCCCC....',
        '....cccccccc....',
        '....vvvvvvvv....',
        '....CCCCCCCC....',
        '....cccccccc....',
        '....vvvvvvvv....',
        '....CCCCCCCC....',
        '....cccccccc....',
        '...BBBBBBBBBB...',
        '....BBBBBBBB....',
        '................',
        '................',
    ]
    leg = {'B': ('brass', 2, 'c'), 'C': ('copper', 3, 'c'), 'c': ('copper', 1, 'c'), 'v': ('void', 3, 'c')}
    return finish(sp(rows, leg))

# ---------------------------------------------------------------- Crust seed
def _old_dross():
    rows = [
        '................',
        '................',
        '................',
        '................',
        '................',
        '................',
        '.......SS.......',
        '.....SSSSS......',
        '....SSSSSSS.S...',
        '...SSSSSSSSSSS..',
        '..SSSSSSSSSSSSS.',
        '..SSSSSSSSSSSSS.',
        '.SSSSSSSSSSSSSS.',
        '.SSSSSSSSSSSSSS.',
        '................',
        '................',
    ]
    img = sp(rows, {'S': ('slag', 2, 'ar')}, seed=7)
    put(img, [(6, 9), (10, 11), (4, 12), (12, 10)], P['ember'][1])
    return finish(img)

LODE = [
    '................',
    '................',
    '.....RR.........',
    '....RRRRR.RR....',
    '...RRMMRRRRRR...',
    '..RRMMMRRRMMR...',
    '..RRRMRRRRMMMR..',
    '.RRRRRRRRRRMRR..',
    '.RRMMRRRRRRRRRR.',
    '..RMMMRRRMMRRRR.',
    '..RRMRRRRMMMRR..',
    '...RRRRRRRRMRR..',
    '...RRRRRRRRRR...',
    '.....RRR.RRR....',
    '................',
    '................',
]

LODE_MAP = [
    '................',
    '................',
    '.....DDDD.......',
    '....DCCCCDDD....',
    '...DCJIGCCCCD...',
    '..DCCIHGBCCCCB..',
    '..CCCGGBCCDDCB..',
    '.DCCCCBCCDCCCBB.',
    '.CCBCCCCCCJIGCB.',
    '.CCCCCDCCCIHHGB.',
    '.CCJIGCCCCGHGBB.',
    '..CIGBCCBCCGBB..',
    '..BCBBCCCCBBBB..',
    '...BBBBCCBBBA...',
    '.....AABBAA.....',
    '................',
]

def lode(metal, rock='rock', seed=2):
    """Lode: a rock chunk (A-E rock) with three hand-placed metal nuggets (F-J metal), each with a lit tip."""
    return finish(_draw(LODE_MAP, rock, metal))

# ---------------------------------------------------------------- Life seed
BIOMASS = [
    '................',
    '................',
    '....DDD...DD....',
    '...DEDCD.DEDC...',
    '...DDCCBDDCCB...',
    '...CCCBDDDDCB...',
    '....BBDEDDDCCB..',
    '..DDCDDDCCCCCB..',
    '.DEDCCDCCCJCBB..',
    '.DDCCCCCCCCCCB..',
    '.CCCJCCCCBCCBB..',
    '.CCCCCCBCCCCBA..',
    '..BCCCCCCCJBBA..',
    '...BBCCCCBBBA...',
    '....AABBBBAA....',
    '................',
]

def biomass():
    return finish(_draw(BIOMASS, 'bio', 'life'))

def _old_biofuel():
    rows = [
        '................',
        '................',
        '......TTTT......',
        '....TTTTTTTT....',
        '...TTTTTTTTTT...',
        '...LLTTTTTTRR...',
        '...LLLLTTRRRR...',
        '...LLLLLRRRRR...',
        '...kkkkkkkkkk...',
        '...LLLLLRRRRR...',
        '...LLLLLRRRRR...',
        '...kkkkkkkkkk...',
        '...LLLLLRRRRR...',
        '....LLLLRRRR....',
        '......LLRR......',
        '................',
    ]
    leg = {'T': ('fuel', 3, 'fr'), 'L': ('fuel', 2, 'fr'), 'R': ('fuel', 1, 'fr'), 'k': ('bio', 1, 'f')}
    return finish(sp(rows, leg, 3))

SLIDE = [
    '................',
    '................',
    '................',
    '................',
    '.GGGGGGGGGGGGGG.',
    '.GLLLGGGGGGGGGG.',
    '.GLLLGGgSSgGGGG.',
    '.GLLLGgSSSSgGGG.',
    '.GLLLGSSSSSSGGG.',
    '.GLLLGgSSSSgGGG.',
    '.GLLLGGgSSgGGGG.',
    '.GLLLGGGGGGGGGG.',
    '.GGGGGGGGGGGGGG.',
    '................',
    '................',
    '................',
]

def slide(sample):
    """Culture Slide: glass slide with a paper label and a domed culture drop (meniscus highlight)."""
    leg = {'G': ('glass', 3, 'a'), 'g': ('glass', 3, 'f'), 'L': ('paper', 3, 'f'), 'S': (sample, 2, 'a')}
    img = sp(SLIDE, leg)
    px = img.load()
    for x in range(6, 15):                  # reflection streak across the glass
        y = 12 - (x - 6)
        if 5 <= y <= 11 and px[x, y][3] and SLIDE[y][x] == 'G':
            px[x, y] = P['glass'][4]
    for y in (6, 8, 10):                     # label lines
        px[3, y] = P['paper'][1]; px[4, y] = P['paper'][1] if y != 10 else P['paper'][3]
    R = P[sample]
    for (x, y) in ((8, 6), (9, 6), (7, 7), (7, 8)):
        px[x, y] = R[4]
    px[8, 7] = (255, 255, 255, 255)
    for (x, y) in ((10, 10), (11, 9), (11, 8)):
        px[x, y] = R[1]
    return finish(img)

# ---------------------------------------------------------------- Upgrades
def ring_sprite(r_out, r_in, rname, tone=2):
    img = Image.new('RGBA', (16, 16))
    px = img.load()
    R = P[rname]
    for y in range(16):
        for x in range(16):
            dx, dy = x + 0.5 - 8, y + 0.5 - 8
            d = math.hypot(dx, dy)
            if r_in <= d <= r_out:
                # light from top-left on the outer rim, inverse on the inner rim
                ang = (-dx - dy) / max(d, 0.1)
                outer = (d - r_in) / max(0.01, r_out - r_in)
                t = tone + (ang * 0.9 if outer > 0.5 else -ang * 0.9)
                px[x, y] = R[max(0, min(4, int(round(t))))]
    return img

def turbine_stator():
    img = ring_sprite(7.0, 5.2, 'brass')
    px = img.load()
    for k in range(6):
        a = k * math.pi / 3 + 0.3
        for s in range(2, 6):
            x = int(8 + math.cos(a) * s - 0.0); y = int(8 + math.sin(a) * s)
            px[x, y] = P['iron'][3 if s < 4 else 2]
            x2 = int(8 + math.cos(a + 0.25) * s); y2 = int(8 + math.sin(a + 0.25) * s)
            px[x2, y2] = P['iron'][1]
    sphere(img, 8, 8, 2.0, 'void', glow=True)
    return finish(img)

def tuner(gem):
    rows = [
        '................',
        '...BB.....BB....',
        '...BB.....BB....',
        '...BB.....BB....',
        '...BB.....BB....',
        '...BBB...BBB....',
        '....BBBBBBB.....',
        '.....BBBBB......',
        '......GGG.......',
        '.....GGGGG......',
        '.....GGGGG......',
        '......GGG.......',
        '.......S........',
        '......SSS.......',
        '......SSS.......',
        '................',
    ]
    leg = {'B': ('brass', 2, 'a'), 'G': (gem, 3, 'a'), 'S': ('steel_l', 2, 'c')}
    img = sp(rows, leg)
    img = finish(img)
    put(img, [(6, 9)], P[gem][4])
    return img

def charge(core, cap='brass', sparkle=False):
    rows = [
        '................',
        '......BBBB......',
        '.....BBBBBB.....',
        '....bbbbbbbb....',
        '....GKKKKKKG....',
        '....GKKKKKKG....',
        '....GKKKKKKG....',
        '....GKKKKKKG....',
        '....GKKKKKKG....',
        '....GKKKKKKG....',
        '....GKKKKKKG....',
        '....bbbbbbbb....',
        '.....BBBBBB.....',
        '......BBBB......',
        '.......BB.......',
        '................',
    ]
    leg = {'B': (cap, 2, 'c'), 'b': (cap, 1, 'c'), 'G': ('glass', 2, 'f'), 'K': (core, 3, 'c')}
    img = finish(sp(rows, leg))
    put(img, [(6, 5), (6, 6)], P[core][4])
    if sparkle:
        put(img, [(1, 7), (2, 7), (14, 7), (13, 7), (8, 0), (2, 2), (13, 2), (2, 12), (13, 12)], P[core][4])
    return img

def charge_mold():
    rows = [
        '................',
        '................',
        '................',
        '.BBBBBBBBBBBBBB.',
        '.BBBBBBBBBBBBBB.',
        '.BBBBkkkkkkBBBB.',
        '.BBBkddddddkBBB.',
        '.BBkddddddddkBB.',
        '.BBkddddddddkBB.',
        '.BBBkddddddkBBB.',
        '.BBBBkkkkkkBBBB.',
        '.BBBBBBBBBBBBBB.',
        '.bbbbbbbbbbbbbb.',
        '................',
        '................',
        '................',
    ]
    leg = {'B': ('brick', 3, 'ar'), 'b': ('brick', 1, 'f'), 'k': ('brick', 0, 'f'), 'd': ('crust', 1, 'fr')}
    return finish(sp(rows, leg, 9))

# ---------------------------------------------------------------- Specimen templates
CARD = [
    '................',
    '..FFFFFFFFFFFF..',
    '..FwwwwwwwwwwF..',
    '..Fw........wF..',
    '..Fw........wF..',
    '..Fw........wF..',
    '..Fw........wF..',
    '..Fw........wF..',
    '..Fw........wF..',
    '..Fw........wF..',
    '..Fw........wF..',
    '..FwwwwwwwwwwF..',
    '..FFFFFFFFFFFF..',
    '..FhFhFhFhFhFF..',
    '..FFFFFFFFFFFF..',
    '................',
]

ICONS = {
    'arachnid': (['........', '.l....l.', '..l..l..', 'l.bbbb.l', '.lbrrbl.', 'l.bbbb.l',
                  '..l..l..', '.l....l.'], {'l': ('steel_l', 3), 'b': ('steel', 3), 'r': ('red', 3)}),
    'bovine': (['h......h', 'hh....hh', '.HHHHHH.', '.HeHHeH.', '.HHHHHH.', '..HnnH..',
                '..HnnH..', '...HH...'], {'h': ('bone', 3), 'H': ('wood', 3), 'e': ('steel', 0), 'n': ('flesh', 3)}),
    'gelatinous': (['........', '.gggggg.', '.gGGGGg.', '.gGeGeg.', '.gGGGGg.', '.gGGeGg.',
                    '.gggggg.', '........'], {'g': ('life', 3), 'G': ('life', 2), 'e': ('life', 0)}),
    'osseous': (['bb......', 'bbb.....', '.bbb....', '..bbb...', '...bbb..', '....bbb.',
                 '.....bbb', '......bb'], {'b': ('bone', 3)}),
    'volatile': (['...y....', '...yy...', '..yyy...', '.yyyyyy.', '...yyy..', '...yy...',
                  '...y....', '........'], {'y': ('life', 4)}),
    'rotting': (['........', '..ffff..', '.ffFFff.', '.fFgFFf.', '.fFFFgf.', '.ffFFff.',
                 '..ffff..', '........'], {'f': ('flesh', 2), 'F': ('flesh', 3), 'g': ('life', 2)}),
}

def specimen(kind):
    img = finish(sp(CARD, {'F': ('steel', 2, 'a'), 'w': ('brass', 2, 'f'), 'h': ('steel', 0, 'f')}))
    px = img.load()
    for y in range(3, 11):
        for x in range(4, 12):
            px[x, y] = P['void'][0] if y < 7 else P['void'][1]
    rows, leg = ICONS[kind]
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != '.':
                rn, t = leg[ch]
                px[4 + x, 3 + y] = P[rn][t]
    return img

# ---------------------------------------------------------------- Rift keys
def rift_key(gem):
    rows = [
        '................',
        '.....IIIII......',
        '....IGGGGGI.....',
        '...IGGGGGGGI....',
        '...IGGGGGGGI....',
        '...IGGGGGGGI....',
        '....IGGGGGI.....',
        '.....IIIII......',
        '.......II.......',
        '.......II.......',
        '.......IIII.....',
        '.......II.......',
        '.......IIII.....',
        '.......II.......',
        '.......III......',
        '................',
    ]
    leg = {'I': ('iron', 2, 'a'), 'G': (gem, 2, 'g')}
    img = finish(sp(rows, leg))
    put(img, [(5, 3), (5, 4), (6, 3)], P[gem][4])
    return img

# ---------------------------------------------------------------- Stage II-IV materials
def flux_ember():
    rows = [
        '................',
        '.......F........',
        '.......FF.......',
        '......FFF.......',
        '......FFFF..F...',
        '.....FFFFFF.F...',
        '..F..FFFOFFFF...',
        '..FF.FFOOOFFF...',
        '..FFFFOOOOOFF...',
        '...FFFOOWOOFF...',
        '...FFOOWWWOOF...',
        '...FFOOWWWOOF...',
        '....FFOOWOOF....',
        '.....FFFFFF.....',
        '................',
        '................',
    ]
    leg = {'F': ('void', 2, 'f'), 'O': ('void', 3, 'f'), 'W': ('void', 4, 'f')}
    return finish(sp(rows, leg))

def cinder():
    rows = [
        '................',
        '................',
        '................',
        '................',
        '.........CCC....',
        '....CC..CCCCC...',
        '...CCCC.CCCCC...',
        '...CCCC..CCC....',
        '....CC..........',
        '......CCCC......',
        '.....CCCCCC.....',
        '..CC.CCCCCC.....',
        '.CCCC.CCCC......',
        '..CC............',
        '................',
        '................',
    ]
    img = sp(rows, {'C': ('ash', 2, 'ar')}, seed=11)
    put(img, [(5, 6), (10, 5), (7, 10), (8, 11), (2, 12)], P['ember'][3])
    put(img, [(11, 6), (6, 11)], P['ember'][2])
    return finish(img)

def storm_charge():
    rows = [
        '................',
        '.........SSSS...',
        '........SSSS....',
        '.......SSSS.....',
        '......SSSS......',
        '.....SSSS.......',
        '....SSSSSSSSS...',
        '.......SSSSS....',
        '.......SSSS.....',
        '......SSSS......',
        '.....SSSS.......',
        '.....SSS........',
        '....SS..........',
        '....S...........',
        '................',
        '................',
    ]
    img = sp(rows, {'S': ('storm', 3, 'a')})
    img = finish(img)
    put(img, [(2, 3), (13, 9), (2, 10), (11, 12)], P['storm'][3])
    return img

def condenser_fin():
    rows = [
        '................',
        '................',
        '..AAAAAAAAAAAA..',
        '..AaAaAaAaAaAA..',
        '..AaAaAaAaAaAA..',
        '..AaAaAaAaAaAA..',
        '..AaAaAaAaAaAA..',
        '..AaAaAaAaAaAA..',
        '..AaAaAaAaAaAA..',
        '..AaAaAaAaAaAA..',
        '..AaAaAaAaAaAA..',
        '..AAAAAAAAAAAA..',
        '..BBBBBBBBBBBB..',
        '..bbbbbbbbbbbb..',
        '................',
        '................',
    ]
    leg = {'A': ('air', 2, 'f'), 'a': ('air', 1, 'f'), 'B': ('brass', 3, 'f'), 'b': ('brass', 1, 'f')}
    img = sp(rows, leg)
    put(img, [(2, 2), (3, 2), (2, 3)], P['air'][4])
    return finish(img)

def grove_spore():
    img = Image.new('RGBA', (16, 16))
    sphere(img, 8, 8.5, 5.0, 'life', glow=True)
    px = img.load()
    for (x, y) in [(6, 7), (10, 9), (8, 11), (9, 6), (5, 10)]:
        px[x, y] = P['life'][4]
    img = finish(img)
    put(img, [(8, 2), (8, 1), (9, 1)], P['wood'][3])
    return img

def dormant_seed():
    rows = [
        '................',
        '................',
        '.......SS.......',
        '......SSSS......',
        '.....SSSSSS.....',
        '.....SSSSSS.....',
        '....SSSSSSSS....',
        '....SSSSSSSS....',
        '....SSSSSSSS....',
        '....SSSSSSSS....',
        '.....SSSSSS.....',
        '.....SSSSSS.....',
        '......SSSS......',
        '................',
        '................',
        '................',
    ]
    img = sp(rows, {'S': ('wood', 2, 'a')})
    put(img, [(8, 3), (8, 4), (7, 5), (7, 6), (8, 7), (8, 8), (7, 9), (7, 10), (8, 11)], P['genesis'][3])
    return finish(img)

def living_soil():
    rows = [
        '................',
        '.......L........',
        '......LL..L.....',
        '......L..LL.....',
        '.......L.L......',
        '.......LL.......',
        '....DDDDDDDD....',
        '..DDDDDDDDDDDD..',
        '.DDDDDDDDDDDDDD.',
        '.DDDDDDDDDDDDDD.',
        '.DDDDDDDDDDDDDD.',
        '..DDDDDDDDDDDD..',
        '...DDDDDDDDDD...',
        '................',
        '................',
        '................',
    ]
    img = sp(rows, {'D': ('soil', 2, 'ar'), 'L': ('life', 3, 'f')}, seed=12)
    put(img, [(4, 9), (10, 10), (7, 8)], P['life'][2])
    return finish(img)

def crystal_cluster(rname):
    rows = [
        '................',
        '.......A........',
        '......AAa.......',
        '......AAa.......',
        '..B...AAa.......',
        '..BBb.AAa..C....',
        '..BBb.AAa.CCc...',
        '...BBbAAaCCc....',
        '...BBbAAaCCc....',
        '....BbAAaCc.....',
        '....BbAAaCc.....',
        '...SSSSSSSSS....',
        '..SSSSSSSSSSS...',
        '................',
        '................',
        '................',
    ]
    leg = {'A': (rname, 3, 'f'), 'a': (rname, 1, 'f'), 'B': (rname, 3, 'f'), 'b': (rname, 2, 'f'),
           'C': (rname, 2, 'f'), 'c': (rname, 1, 'f'), 'S': ('rock', 2, 'ar')}
    img = sp(rows, leg, 13)
    put(img, [(7, 2), (7, 3), (3, 5), (11, 6)], P[rname][4])
    return finish(img)

def genesis_charge():
    return charge('genesis', cap='brass', sparkle=True)

def deck_layer():
    rows = [
        '................',
        '.......PPPPPPP..',
        '......PPPPPPPP..',
        '.....PPPPPPPPP..',
        '.....PPPPPPPPP..',
        '.....PPPPPPPPP..',
        '.....BBBBBBBBB..',
        '.......BVVB.....',
        '......III.......',
        '.....III........',
        '....III.........',
        '...WWW..........',
        '..WWW...........',
        '.WWW............',
        '.WW.............',
        '................',
    ]
    leg = {'P': ('steel_l', 2, 'a'), 'B': ('brass', 3, 'a'), 'V': ('void', 3, 'g'), 'I': ('iron', 2, 'a'), 'W': ('wood', 2, 'a')}
    img = finish(sp(rows, leg))
    put(img, [(7, 2), (8, 2), (9, 2)], P['steel_l'][4])
    return img

ITEMS = {
    'void_mote': void_mote,
    'inert_matter': inert_matter,
    'flux_coil': flux_coil,
    'dross': dross,
    'ferrous_lode': lambda: lode('iron', seed=2),
    'cupric_lode': lambda: lode('copper', seed=3),
    'pale_lode': lambda: lode('pale', seed=4),
    'biomass': biomass,
    'biofuel': biofuel,
    'culture_slide_aquatic': lambda: slide('flow'),
    'culture_slide_fibrous': lambda: slide('paper'),
    'culture_slide_gelatinous': lambda: slide('life'),
    'culture_slide_ligneous': lambda: slide('wood'),
    'culture_slide_saccharine': lambda: slide('bio'),
    'culture_slide_hide': lambda: slide('clay'),
    'turbine_stator': turbine_stator,
    'collector_tuner': lambda: tuner('void'),
    'collector_tuner_storm': lambda: tuner('storm'),
    'collector_tuner_resonant': lambda: tuner('reso'),
    'crust_charge': lambda: charge('crust'),
    'flow_charge': lambda: charge('flow'),
    'air_charge': lambda: charge('air'),
    'life_charge': lambda: charge('life'),
    'genesis_charge': genesis_charge,
    'charge_mold': charge_mold,
    'deck_layer': deck_layer,
    'specimen_arachnid': lambda: specimen('arachnid'),
    'specimen_bovine': lambda: specimen('bovine'),
    'specimen_gelatinous': lambda: specimen('gelatinous'),
    'specimen_osseous': lambda: specimen('osseous'),
    'specimen_volatile': lambda: specimen('volatile'),
    'specimen_rotting': lambda: specimen('rotting'),
    'rift_key': lambda: rift_key('void'),
    'rift_key_shelf': lambda: rift_key('flow'),
    'rift_key_field': lambda: rift_key('crust'),
    'rift_key_grove': lambda: rift_key('life'),
    'flux_ember': flux_ember,
    'storm_charge': storm_charge,
    'cinder': cinder,
    'condenser_fin': condenser_fin,
    'grove_spore': grove_spore,
    'dormant_seed': dormant_seed,
    'living_soil': living_soil,
    'resonant_crystal': lambda: crystal_cluster('reso'),
}
