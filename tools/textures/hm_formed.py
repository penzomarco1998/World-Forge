"""Hand-authored textures for the formed (IE-style) multiblock models. Legend: handmade.py.
Many are used on boxes smaller than 16 px, which show only the matching part of the map (the model's UV
defaults to the box's own coordinates), so details sit where small boxes still catch them."""
from handmade import draw

PLAT_TOP = [
    '4333333333333330',
    '3222222222222210',
    '3232222322223210',
    '3221222212222110',
    '3222222222222210',
    '3222322223222210',
    '3222212222122210',
    '3222222222222210',
    '3232222322223210',
    '3221222212222110',
    '3222222222222210',
    '3222322223222210',
    '3222212222122210',
    '3222222222222210',
    '3111111111111110',
    '0000000000000000',
]

PLAT_SIDE = [
    'tttttttttttttttt',
    'ssssssssssssssss',
    'qqqqqqqqqqqqqqqq',
    '1111111111111111',
    '2222222222222222',
    '0000000000000000',
    'DD11DD11DD11DD11',
    'C11CC11CC11CC11C',
    '11CC11CC11CC11CC',
    '3333333333333333',
    '2222222222222222',
    '2243222222224322',
    '2231222222223122',
    '2222222222222222',
    '1111111111111111',
    '0000000000000000',
]

BRASS = [
    'tttttttttttttttq',
    'tssssssssssssssq',
    'tsssssssssssssrq',
    'tstttsssssssssrq',
    'tssssssssssssrrq',
    'tssssssssttssrrq',
    'tssssssssssssrrq',
    'tsssssssssssrrrq',
    'tssttssssssssrrq',
    'tssssssssssssrrq',
    'tssssssssssttrrq',
    'tsssssssssssrrrq',
    'tssssssssssssrrq',
    'tsrrrrrrrrrrrrrq',
    'trrrrrrrrrrrrrrq',
    'qqqqqqqqqqqqqqqp',
]

POST = [
    'tttttttttttttttq',
    'ssssssssssssssrq',
    'qqqqqqqqqqqqqqqp',
    '1111111111111111',
    'decccbbbbbbaaa00',
    'decccbbbbbbaaa00',
    'decccbbbbbbaaa00',
    'decccbbbbbbaaa00',
    'decccbbbbbbaaa00',
    'decccbbbbbbaaa00',
    'decccbbbbbbaaa00',
    'decccbbbbbbaaa00',
    'decccbbbbbbaaa00',
    'tttttttttttttttq',
    'ssssssssssssssrq',
    'qqqqqqqqqqqqqqqp',
]

COIL = [
    'oooooooooooooooo',
    'nnnnnnnnnnnnnnnn',
    'mmmmmmmmmmmmmmmm',
    'yxxxxyxxxxyxxxxy',
    'oooooooooooooooo',
    'nnnnnnnnnnnnnnnn',
    'mmmmmmmmmmmmmmmm',
    'yxxxxyxxxxyxxxxy',
    'oooooooooooooooo',
    'nnnnnnnnnnnnnnnn',
    'mmmmmmmmmmmmmmmm',
    'yxxxxyxxxxyxxxxy',
    'oooooooooooooooo',
    'nnnnnnnnnnnnnnnn',
    'mmmmmmmmmmmmmmmm',
    'yxxxxyxxxxyxxxxy',
]

GLOW = [
    'BBBBBBBBBBBBBBBB',
    'BCCCCCCCCCCCCCCB',
    'BCCCDDDDDDDDCCCB',
    'BCCDDDDDDDDDDCCB',
    'BCDDDEEEEEDDDDCB',
    'BCDDEWWEEEEDDDCB',
    'BCDDEWEEEEEDDDCB',
    'BCDDEEEEEEEDDDCB',
    'BCDDEEEEEEEDDDCB',
    'BCDDEEEEEEEDDDCB',
    'BCDDDEEEEEDDDDCB',
    'BCCDDDDDDDDDDCCB',
    'BCCCDDDDDDDDCCCB',
    'BCCCCCCCCCCCCCCB',
    'BCCCCCCCCCCCCCCB',
    'BBBBBBBBBBBBBBBB',
]

GLASS = [
    'ddddddddddddddda',
    'dCCCCCCDDCCCCCCa',
    'dCCCCCDDCCCCCCBa',
    'dCCCCDDCCCCCCCBa',
    'dCCCDDCCCCCCCDBa',
    'dCCDDCCCCCCCDCBa',
    'dCDDCCCCCCCDCCBa',
    'dDDCCCCCCCDCCCBa',
    'dDCCCCCCCDCCCCBa',
    'dCCCCCCCDCCCCCBa',
    'dCCCCCCDCCCCCCBa',
    'dCCCCCCCCCCCCCBa',
    'dCCCCCCCCCCCCCBa',
    'dCCCCCCCCCCCCBBa',
    'dBBBBBBBBBBBBBBa',
    'aaaaaaaaaaaaaaaa',
]

PIPE = [
    'tttttttttttttttt',
    'qqqqqqqqqqqqqqqq',
    'dcwxyzWzyyxxwwb0',
    'dcwxyzzzyyxxwwb0',
    'dcwxyzzzyyxxwwb0',
    'dcwxyzzzyyxxwwb0',
    'dcwxyzzzyyxxwwb0',
    'dcwxyzzzyyxxwwb0',
    'dcwxyzzzyyxxwwb0',
    'dcwxyzzzyyxxwwb0',
    'dcwxyzzzyyxxwwb0',
    'dcwxyzzzyyxxwwb0',
    'dcwxyzzzyyxxwwb0',
    'dcwxyzzzyyxxwwb0',
    'ssssssssssssssss',
    'pppppppppppppppp',
]

PRESS = [
    '3333333333333331',
    '3222222222222210',
    '3222222222222210',
    'tttttttttttttttt',
    'qqqqqqqqqqqqqqqq',
    '1111111111111111',
    '3222222222222210',
    '3243222432224310',
    '3231222321223110',
    '3222222222222210',
    '3222222222222210',
    '3222222222222210',
    '1111111111111110',
    'yyxyyxyyxyyxyyxy',
    'wwwwwwwwwwwwwwww',
    '0000000000000000',
]

TURBINE_SIDE = [
    'tttttttttttttttt',
    'ssssssssssssssss',
    'ssssssssssssssss',
    'rrrrrrrrrrrrrrrr',
    'q00000000000000q',
    'qsssssssssssssrq',
    'q00000000000000q',
    'qsssssssssssssrq',
    'q00000000000000q',
    'qsssssssssssssrq',
    'q00000000000000q',
    'qsssssssssssssrq',
    'rrrrrrrrrrrrrrrr',
    'ssssssssssssssss',
    'qqqqqqqqqqqqqqqq',
    'pppppppppppppppp',
]

HALO = [
    'tttttttttttttttt',
    'ssssssssssssssss',
    'stsssssssssssts.'.replace('.', 's'),
    'sqsssssssssssqss',
    'ssssssssssssssss',
    'rrrrrrrrrrrrrrrr',
    'pppppppppppppppp',
    'zyyyzyyyzyyyzyyy',
    'yxxxyxxxyxxxyxxx',
    'tttttttttttttttt',
    'ssssssssssssssss',
    'stsssssssssssts.'.replace('.', 's'),
    'sqsssssssssssqss',
    'ssssssssssssssss',
    'rrrrrrrrrrrrrrrr',
    'pppppppppppppppp',
]

OBELISK = [
    'c1111100z0111110',
    'c1111100y0111110',
    'c1111100y0111110',
    'c1111100y0111110',
    'ttttttttWtttttts',
    'qqqqqqqqyqqqqqqp',
    'c1111100y0111110',
    'c1111100z0111110',
    'c1111100y0111110',
    'c1111100y0111110',
    'c1111100y0111110',
    'c1111100z0111110',
    'ttttttttWtttttts',
    'qqqqqqqqyqqqqqqp',
    'c1111100y0111110',
    'c1111100y0111110',
]

CORE_CAGE = [
    'ttttttttttttttts',
    'tssssssssssssssq',
    'tssssssssssssrsq',
    'tsssssssssssssrq',
    'tssssssssssssssq',
    'tssssssssssssssq',
    'tssssssssssssrsq',
    'tsssssssssssssrq',
    'tssssssssssssssq',
    'tssssssssssssssq',
    'tssssssssssssrsq',
    'tsssssssssssssrq',
    'tssssssssssssssq',
    'tssssssssssssssq',
    'trrrrrrrrrrrrrrq',
    'sqqqqqqqqqqqqqqp',
]

# bed: soil rows (A-E soil), water channels (F-J flow), plants (K-O life), crop tips (crop char 'X','Y')
BED = [
    '2GHGGHGGHGGHGGH0',
    '2CCLCCCCLCCCCLC0',
    '2CLMLCCCLMLCCLM0',
    '2CXYMCCCXYMCCXY0',
    '2BCLBCBCCLCBCCL0',
    '2GGHGGGHGGGHGGG0',
    '2CCCCLCCCCLCCCC0',
    '2CCCLMLCCLMLCCC0',
    '2CCCXYMCCXYMCCC0',
    '2BCBCLCBCCLCBCB0',
    '2GHGGGHGGGHGGGH0',
    '2CLCCCCLCCCCLCC0',
    '2LMLCCLMLCCLMLC0',
    '2XYMCCXYMCCXYMC0',
    '2CLCBCBLCBCBLCB0',
    '2000000000000000',
]

def plat_top(): return draw(PLAT_TOP)
def plat_side(): return draw(PLAT_SIDE, m1='crust')
def brass(): return draw(BRASS)
def post(): return draw(POST)
def coil(): return draw(COIL)
def glow(r): return draw(GLOW, r)
def glass(r): return draw(GLASS, r)
def pipe(): return draw(PIPE)
def press(): return draw(PRESS)
def turbine_side(): return draw(TURBINE_SIDE)
def halo(): return draw(HALO)
def obelisk(): return draw(OBELISK)
def core_cage(): return draw(CORE_CAGE)

def bed(crop):
    from pixel import P
    tips = {'wheat': 'fuel', 'carrot': 'ember', 'potato': 'sand', 'sprout': 'life'}[crop]
    T = P[tips]
    return draw(BED, 'soil', 'flow', 'life', extra={'X': T[4], 'Y': T[3]})
