"""Custom Machinery controller textures: one shared casing + a front per machine (idle / running)."""
from PIL import Image
from pixel import P, mix
from blocks import Canvas, plating, S, SL, B, V

def casing_side():
    c = Canvas(); c.img.paste(plating(50, rivets=False)); c.px = c.img.load()
    for (x, y) in ((1, 1), (13, 1), (1, 13), (13, 13)):  # brass corner plates
        c.fill(B[2], x, y, x + 2, y + 2); c.set(x, y, B[4]); c.set(x + 1, y + 1, B[0])
    for y in range(5, 11, 2):  # vent slots
        c.hline(y, 4, 12, S[0]); c.hline(y + 1, 4, 12, S[3])
    return c.img

def casing_top():
    c = Canvas(); c.img.paste(plating(51, rivets=True)); c.px = c.img.load()
    # shaft collar (Create-style kinetic input look)
    for y in range(4, 12):
        for x in range(4, 12):
            d = ((x - 7.5) ** 2 + (y - 7.5) ** 2) ** 0.5
            if d < 4: c.set(x, y, B[3] if d > 3 else B[1] if d > 2 else S[0])
    c.fill(P['wood'][2], 7, 6, 9, 10); c.fill(P['wood'][2], 6, 7, 10, 9)  # andesite-shaft-ish cross
    return c.img

def casing_bottom():
    return plating(52, rivets=True)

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

def front(icon, accent, running, window='void'):
    A = P[accent]
    c = Canvas(); c.img.paste(plating(53, rivets=False)); c.px = c.img.load()
    # window
    W = P[window]
    for y in range(3, 13):
        for x in range(3, 13):
            c.set(x, y, mix(W[0], W[1], 0.25 if not running else 0.6) if window == 'void' else W[0])
    c.bevel(2, 2, 14, 14, S[0], S[3])
    rows = ICON[icon]
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == '.':
                continue
            if ch in 'ABCD':
                t = 'ABCD'.index(ch) + 1
                if not running: t = max(0, t - 2)
                col = A[t]
            elif ch == 'b': col = B[2] if running else B[1]
            elif ch == 'c': col = P['copper'][2 if running else 1]
            elif ch == 's': col = P['soil'][2]
            c.set(4 + x, 4 + y, col)
    # status lamp
    c.set(7, 1, A[4] if running else S[0]); c.set(8, 1, A[3] if running else S[1])
    return c.img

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
