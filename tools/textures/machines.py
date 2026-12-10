"""Custom Machinery controller textures: one shared casing + a front per machine (idle / running)."""
from PIL import Image
from pixel import P, mix
from blocks import Canvas, plating, S, SL, B, V

from handmade import draw, legend

# ---------------------------------------------------------------- hand-authored casing (Forgeworks v3)
# Light-steel frame with brass corner bolts around a recessed station-steel panel, like Create's casings frame
# their centre. Recess: shadow on the top/left inner edge, light on the bottom/right inner edge.
def _casing(panel):
    rows = ['t' + 'd' * 14 + 'r',
            'd' + 'c' * 14 + 'a',
            'dc' + '0' * 12 + 'ba']
    for r in panel:
        rows.append('dc0' + r + '3ba')
    rows += ['dc' + '0' + '3' * 11 + 'ba',
             'd' + 'b' * 14 + 'a',
             'r' + 'a' * 14 + 'p']
    return rows

SIDE_PANEL = ['2222222222', '1000000001', '2333333332', '2222222222', '1000000001', '2333333332',
              '2222222222', '1000000001', '2333333332', '2222222222']
TOP_PANEL = ['2222222222', '222tssr222', '22tq00rq22', '2tq0FG0rq2', '2s0FHHG0q2', '2s0GHGF0q2',
             '2rq0GF0qp2', '22rq00qp22', '222rqqp222', '2222222222']
BOTTOM_PANEL = ['2222222222', '2312222312', '2112222112', '2222222222', '2222222222', '2222222222',
                '2222222222', '2312222312', '2112222112', '2222222222']

# side panels per window family, so a row of different machines does not read as one grid
SIDE_PANELS = {
    'grille': SIDE_PANEL,                                                         # louvred vents
    'port':   ['2222222222', '2222222222', '222tssr222', '22tq00rq22', '22s0xx0q22',
               '22s0xx0q22', '22rq00qp22', '222rqqp222', '2222222222', '2222222222'],  # Flux pipe stub
    'screen': ['2222222222', '2000000002', '20FFGFFG32', '20FGFFGF32', '2033333332',
               '2222222222', '2000000002', '20FFGFFG32', '20FGFFGF32', '2033333332'],  # two glass slits
    'hatch':  ['2222222222', '2121212122', '2131313132', '2131313132', '2131313132',
               '2131313132', '2131313132', '2131313132', '2333333332', '2222222222'],  # heat fins
}
def casing_side(family='grille'):
    return draw(_casing(SIDE_PANELS[family]), m2='glass')
def casing_top(): return draw(_casing(TOP_PANEL), m2='wood')
def casing_bottom(): return draw(_casing(BOTTOM_PANEL))

# window templates, 10x10 (cols/rows 3..12 of the front). '#' = window interior, '.' = panel behind.
WINDOWS = {
    'port':   ['..tssssr..', '.ts####rq.', 'ts######rq', 's########q', 's########q',
               's########q', 's########p', 'rq######qp', '.rq####qp.', '..rqqqqp..'],
    'screen': ['t00000000r', '0########3', '0########3', '0########3', '0########3',
               '0########3', '0########3', '0########3', '0########3', 'r33333333p'],
    'grille': ['t00000000r', '0########3', '0########3', '0########3', '0########3',
               '0########3', '0########3', '0########3', '0########3', 'r33333333p'],
    'hatch':  ['tssssssssr', 'qppppppppp', '0########3', '0########3', '0########3',
               '0########3', '0########3', '0########3', '0########3', '0333333333'],
}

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

def front(icon, accent, running, shape=None):
    """Hand-authored front: casing frame + window template + the machine's 8x8 motif (ICON, drawn by hand).
    Strict palette: motif tones come from the accent ramp; idle drops every accent tone by two (same ramp),
    running lifts the window floor one tone and lights the status lamp in the top frame."""
    shape = shape or ICON_SHAPE.get(icon, 'port')
    A = P[accent]
    win = WINDOWS[shape]
    panel = []
    for y in range(10):
        row = ''
        for x in range(10):
            row += win[y][x] if win[y][x] != '.' else '2'
        panel.append(row)
    rows = _casing(panel)
    # interior + motif
    void_bg = accent == 'void'
    img = draw([r.replace('#', 'G') for r in rows], m2=('void' if void_bg else 'steel'))
    px = img.load()
    bg = P['void' if void_bg else 'steel']
    motif = ICON[icon]
    for y in range(10):
        for x in range(10):
            if win[y][x] != '#':
                continue
            X, Y = 3 + x, 3 + y
            px[X, Y] = bg[1 if running else 0]
            mx, my = x - 1, y - 1
            if 0 <= mx < 8 and 0 <= my < 8:
                ch = motif[my][mx]
                if ch == '.':
                    continue
                if ch in 'ABCD':
                    k = 'ABCD'.index(ch) + 1
                    col = A[k] if running else A[max(0, k - 2)]
                elif ch == 'b': col = P['brass'][3 if running else 1]
                elif ch == 'c': col = P['copper'][3 if running else 1]
                elif ch == 's': col = P['soil'][2]
                px[X, Y] = col
    if shape == 'grille':          # louvre slats over the window
        for X in range(4, 12):
            for Y, t in ((5, 3), (9, 3)):
                px[X, Y] = P['steel_l'][t]; px[X, Y + 1] = P['steel'][0]
    if shape == 'port' or shape == 'screen':   # one hand-placed glass glint, top-left of the window
        g = P['steel_l'][4] if not running else (255, 255, 255, 255)
        gx, gy = (5, 5) if shape == 'port' else (4, 4)
        px[gx, gy] = g; px[gx + 1, gy - 1 if shape == 'port' else gy] = P['steel_l'][3]
    # status lamp (2px, top frame)
    if running:
        px[7, 0] = A[4]; px[8, 0] = A[3]; px[7, 1] = A[3]; px[8, 1] = A[2]
    else:
        px[7, 0] = P['steel'][1]; px[8, 0] = P['steel'][0]; px[7, 1] = P['steel'][0]; px[8, 1] = P['steel'][0]
    return img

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
