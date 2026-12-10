"""Hand-authored block textures (see handmade.py for the legend). Light from the top-left everywhere."""
from handmade import draw, overlay, frames_strip

# ---------------------------------------------------------------- station shell
STATION_PLATING = [
    '4333333333333330',
    '3222222222222210',
    '3243222222224310',
    '3231222222223110',
    '3222222222222210',
    '3222222222222210',
    '3222222322222210',
    '3222223122222210',
    '3222222222222210',
    '3222222222222210',
    '3222222222232210',
    '3222222222322210',
    '3243222222224310',
    '3231222222223110',
    '3111111111111110',
    '0000000000000000',
]

STATION_TRIM = [
    '4333333333333330',
    '3222222222222210',
    '3222222222222210',
    '1111111111111111',
    'tttttttttttttttt',
    'ss11ss11ss11ss11',
    'r00rr00rr00rr00r',
    '00rr00rr00rr00rr',
    '0rr00rr00rr00rr0',
    'qqqqqqqqqqqqqqqq',
    'pppppppppppppppp',
    '1111111111111110',
    '3222222222222210',
    '3222222222222210',
    '3111111111111110',
    '0000000000000000',
]

DAIS_PLATING = [
    '2111111x11111110',
    '1000000x00000000',
    '1000000x00000000',
    '100xxxxxxxxxx000',
    '100x000000wx0000',
    '100x0ssssqwx0000',
    '100x0szyyqwx0000',
    'xxxx0syWzqwxxxxx',
    '100x0syzyqwx0000',
    '100x0qqqqpwx0000',
    '100x0wwwwwwx0000',
    '100x00000000x000',
    '100xxxxxxxxxx000',
    '10000000x0000000',
    '10000000x0000000',
    '00000000x0000000',
]

BAY_FRAME = [
    '4333333333333330',
    '32222mnmnmn22210',
    '3222222222222210',
    '3200000000000210',
    '3201111111111310',
    '3200000000000310',
    '3201111111111310',
    '3200000000000310',
    '3201111111111310',
    '3200000000000310',
    '3201111111111310',
    '3200000000000310',
    '3233333333333310',
    '3222222222222210',
    '3111111111111110',
    '0000000000000000',
]

STATION_RAILING = [
    '1111111111111111',
    '0000s000000s0000',
    'ddddtdddddddtddd',
    'ccccscccccccsccc',
    'bbbbrbbbbbbbrbbb',
    'aaaaqaaaaaaaqaaa',
    '0000p000000p0000',
    '1111q111111q1111',
    '1111q111111q1111',
    'ddddtdddddddtddd',
    'ccccscccccccsccc',
    'bbbbrbbbbbbbrbbb',
    'aaaaqaaaaaaaqaaa',
    '0000p000000p0000',
    '1111111111111111',
    '1111111111111111',
]

STATION_LIGHT_OFF = [
    '4333333333333330',
    '3222222222222210',
    '32222tsssssr2210',
    '3222tqvvvvvqr210',
    '322tqvwwwvvvqr10',
    '322svwxwwvvvvq10',
    '322svwwwvvvvvq10',
    '322svwvvvvvvvq10',
    '322svvvvvvvvvq10',
    '322svvvvvvvvvp10',
    '322rqvvvvvvvqp10',
    '3222rqvvvvvqp210',
    '32222rqqqqqp2210',
    '3222222222222210',
    '3111111111111110',
    '0000000000000000',
]

STATION_LIGHT_ON = [
    '4333333333333330',
    '3222222222222210',
    '32222tsssssr2210',
    '3222tqyyyyyqr210',
    '322tqyWWzzyyqr10',
    '322syWzzzzzyyq10',
    '322syzzzzzzyyq10',
    '322syzzzzzyyyq10',
    '322syyzzzyyyyq10',
    '322syyyyyyyyxp10',
    '322rqyyyyyyxqp10',
    '3222rqxyyyxqp210',
    '32222rqqqqqp2210',
    '3222222222222210',
    '3111111111111110',
    '0000000000000000',
]

# ---------------------------------------------------------------- multiblock parts
MACHINE_FRAME = [
    'tsssssssssssssr0',
    'sddddddddddddcq0',
    'sdccccccccccccb0',
    'sdc0000000000ab0',
    'sdc0r100000002b0',
    'sdc01r10000001b0',
    'sdc001r1000001b0',
    'sdc0001r100001b0',
    'sdc00001r10001b0',
    'sdc000001r1001b0',
    'sdc0000001r101b0',
    'sdc00000001r11b0',
    'sdc2111111111ab0',
    'scbbbbbbbbbbbbb0',
    'rqaaaaaaaaaaaaap',
    '0000000000000000',
]

FLUX_CONDUIT = [
    '3220tssssssr0210',
    '3220rqqqqqqp0210',
    '3221pppppppp1210',
    '322dwxyzWyxw0210',
    '322cwxyzzyxw0210',
    '322cwxyzzyxw0210',
    '322cwxyzzyxw0210',
    '322cwxyzzyxw0210',
    '322cwxyzzyxw0210',
    '322cwxyzzyxw0210',
    '322cwxyzzyxw0210',
    '322cwxyzzyxw0210',
    '3221pppppppp1210',
    '3220tssssssr0210',
    '3220rqqqqqqp0210',
    '3220pppppppp0210',
]

GROW_LAMP = [
    '4333333333333330',
    '3222222222222210',
    '3200000000000310',
    '320JIIH1JIIH1310',
    '320IJIH1IJIH1310',
    '320IIHH1IIHH1310',
    '320HHHG1HHHG1310',
    '3201111111111310',
    '320JIIH1JIIH1310',
    '320IJIH1IJIH1310',
    '320IIHH1IIHH1310',
    '320HHHG1HHHG1310',
    '3201111111111310',
    '3233333333333310',
    '3111111111111110',
    '0000000000000000',
]

FORGE_PYLON = [
    'ts2220xy0222rq10',
    'ts2220xz0222rq10',
    'ts3330xy0333rq10',
    'ts1110xy0111rq10',
    'ts2220xy0222rq10',
    'ts2220xz0222rq10',
    'ts2220xy0222rq10',
    'ts2220xy0222rq10',
    'ts3330xy0333rq10',
    'ts1110xy0111rq10',
    'ts2220xz0222rq10',
    'ts2220xy0222rq10',
    'ts2220xy0222rq10',
    'ts2220xy0222rq10',
    'ts2220xz0222rq10',
    'ts2220xy0222rq10',
]

COLLECTOR_VANE = [
    'tssssssssssssssr',
    'sxwwwwwqsxwwwwwq',
    'sxyxwwwqsxyxwwwq',
    'swxywwwqswxywwwq',
    'swwxwwvqswwxwwvq',
    'swwwwwvqswwwwwvq',
    'swwwwvvqswwwwvvq',
    'sqqqqqqtsqqqqqqp',
    'tssssssWtssssssr',
    'sxwwwwwqsxwwwwwq',
    'sxyxwwwqsxyxwwwq',
    'swxywwwqswxywwwq',
    'swwxwwvqswwxwwvq',
    'swwwwwvqswwwwwvq',
    'swwwwvvqswwwwvvq',
    'rqqqqqqprqqqqqqp',
]

VOID_GRATING = [
    'saaaabaaaabaaaas',
    'a1...a1...a1...0',
    'a1...a1...a1...0',
    'a1...a1...a1...0',
    'a1...a1...a1...0',
    'bbbbbyaaaayaaaa0',
    'a1...a1...a1...0',
    'a1...a1...a1...0',
    'a1...a1...a1...0',
    'a1...a1...a1...0',
    'bbbbbyaaaayaaaa0',
    'a1...a1...a1...0',
    'a1...a1...a1...0',
    'a1...a1...a1...0',
    'a1...a1...a1...0',
    's000000000000000',
]

TOWER_SECTION = [
    'nmmonmlmonmlmonl',
    'nmlonmlkonmlkonk',
    'nmlonmlkonmlkonk',
    'nmlonmlkonmlkonk',
    'nmlonmlkonmlkonk',
    'kkkkkkkkkkkkkkkk',
    'tqllltqllltqllqt',
    'qpkkkqpkkkqpkkpq',
    'nmlonmlkonmlkonk',
    'nmlonmlkonGlkonk',
    'nmlonmlkonmlkonk',
    'nmlonGlkonmlkonk',
    'nmlonmlkonmlkonk',
    'nmlonmlkonmlkGnk',
    'nmlonmlkonmlkonk',
    'kkkkkkkkkkkkkkkk',
]

SEED_VAULT = [
    'tssssssssssssssr',
    'sDDDDDDCDDDDDDCq',
    'sCCCCCCCCCCBCCCq',
    'sBBBBBBBBBBBBBBq',
    'sAAAAAAAAAAAAAAq',
    'sDDDDCDDDDDDDDDq',
    'sCCCCCCCBCCCCCCq',
    'tssssssssssssssr',
    'pqrqtppppppqrqtp',
    'sDDDDDDDCDDDDDDq',
    'sCCCBCCCCCCCCCCq',
    'sBBBBBBBBBBBBBBq',
    'sAAAAAAAAAAAAAAq',
    'sDDDDDDDDDDCDDDq',
    'sCCCCCCCCCCCCCCq',
    'rqqqqqqqqqqqqqqp',
]

RETURN_ANCHOR = [
    'vvwvvvvvvvvvwvvv',
    'vvvvvwxxxxwvvvvv',
    'vvvvxwvvvvwxvvwv',
    'vvvxvvvvvvvvxvvv',
    'vvxvvvvwwvvvvxvv',
    'vwwvvvwxxwvvvwwv',
    'vxvvvwxyyxwvvvxv',
    'vxvvwxyWzyxwvvxv',
    'vxvvwxyzzyxwvvxv',
    'vxvvvwxyyxwvvvxv',
    'vwwvvvwxxwvvvwwv',
    'vvxvvvvwwvvvvxvv',
    'vvvxvvvvvvvvxvvv',
    'vwvvxwvvvvwxvvvv',
    'vvvvvwxxxxwvvvvv',
    'vvvvvvvvvvvvvwvv',
]

# ---------------------------------------------------------------- terrain (A-E = the block's material ramp)
# Natural blocks follow vanilla's way: two or three base tones in irregular hand-placed patches, darker patches
# get a light pixel on their upper-left edge and the darkest tone only on their lower-right edge.
BARREN_ROCK = [
    'CCCCDCCCCBBCCCCC',
    'CCCDDCCCBBBACCCC',
    'CBCCCCCCCBACCCDC',
    'BBACCCCDCCCCCDDC',
    'CBACCCDDCCBBCCCC',
    'CCCCCCCCCBBBACCC',
    'CCDDCCCCCCBACCCC',
    'CDDCCBBCCCCCCCBB',
    'CCCCBBBACCCDCCCB',
    'CCCCCBACCCDDCCCC',
    'BCCCCCCCCCCCCBBC',
    'BBCCDCCCBBCCBBAC',
    'CBACDDCBBBACCBAC',
    'CCCCCCCCBACCCCCC',
    'CCCBBCCCCCCCDCCC',
    'CCBBACCCCCDDCCCC',
]

FORGED_STONE = [
    'DDDDDDDCDDDDDDDD',
    'DCCCCCCCCCCCCCCD',
    'CCCCBCCCCCCCCCCC',
    'BBBBBBBBBBBBBBBB',
    'AAAAAAAAAAAAAAAA',
    'DDDDDDDDDDDDCDDD',
    'CCCCCCCCDCCCCCCC',
    'CCCBCCCCCCCCCBCC',
    'CCCCCCCCCCCCCCCC',
    'BBBBBBBBBBBBBBBB',
    'AAAAAAAAAAAAAAAA',
    'DDDDDCDDDDDDDDDD',
    'CCCCCCCCCCCCDCCC',
    'CCCCCCCCCBCCCCCC',
    'BBBBBBBBBBBBBBBB',
    'AAAAAAAAAAAAAAAA',
]

FORGED_STONE_DECO = [
    'EDDDDDDCEDDDDDDC',
    'DCCCCCCBDCCCCCCB',
    'DCCCCCCBDCCCCCCB',
    'DCCBCCCBDCCCCCCB',
    'DCCCCCCBDCCCCBCB',
    'DCCCCCCBDCCCCCCB',
    'DCCCCCCBDCCCCCCB',
    'CBBBBBBACBBBBBBA',
    'DDDCEDDDDDDCEDDD',
    'CCCBDCCCCCCBDCCC',
    'CCCBDCCCBCCBDCCC',
    'CCCBDCCCCCCBDCCC',
    'CBCBDCCCCCCBDCCB',
    'CCCBDCCCCCCBDCCC',
    'CCCBDCCCCCCBDCCC',
    'BBBACBBBBBBACBBB',
]

SHELF_ROCK = [
    'CCCCCCDDDCCCCCCC',
    'CCCCCCCCCCCCBCCC',
    'BBBBCCCCCCBBBBBB',
    'AAABBBBBBBBAAAAA',
    'CCDDDCCCCCCCCDDD',
    'CCCCCCCBCCCCCCCC',
    'CCCBCCCCCCCDCCCC',
    'BBBBBBCCCCBBBBBB',
    'AAAAABBBBBBAAAAA',
    'DDCCCCCCDDDDCCCC',
    'CCCCCBCCCCCCCCCC',
    'CCCCCCCCCCCCCBCC',
    'CBBBBBBCCCCCBBBB',
    'BBAAAABBBBBBBAAA',
    'CCCCCDDDCCCCCCCC',
    'CCCCCCCCCCCCDCCC',
]

ASH_DRIFT = [
    'DDDDCCCCCCCDDDDD',
    'CCCCCCCCDDDCCCCC',
    'CCCCCDDDCCCCCCCC',
    'CCDDDCCCCCCCBBCC',
    'BBCCCCCCCBBBCCCC',
    'CCBBBBBBBCCCCCCC',
    'CCCCCCCCCCCCCCDD',
    'DDDCCCCCCCCDDDCC',
    'CCCDDDDDDDDCCCCC',
    'CCCCCCCCCCCCCCCC',
    'CCCCCCCCCBBBBCCC',
    'BBBCCCBBBCCCCBBB',
    'CCCBBBCCCCCCCCCC',
    'CCCCCCCCCCDDDCCC',
    'CCDDDDDDDDCCCDDD',
    'DDCCCCCCCCCCCCCC',
]

SCORCHED_ROCK = [
    'CCCCDCCCCCBBCCCC',
    'CDDCCCCCCBBNCCCC',
    'CCCCCCCCCCBCCCDC',
    'BBCCCCCDCCCCCDDC',
    'CBNCCCDDCCBBCCCC',
    'CCBCCCCCCCBBNCCC',
    'CCDDCCCCCCCBCCCC',
    'CDDCCBBCCCCCCCBB',
    'CCCCBBBNCCCDCCCB',
    'CCCCCBBCCCDDCCCC',
    'BCCCCCCCCCCCCBBC',
    'BBCCDCCCBBCCBBNC',
    'CBNCDDCBBBNCCBCC',
    'CCCCCCCCBBCCCCCC',
    'CCCBBCCCCCCCDCCC',
    'CCBBNCCCCCDDCCCC',
]

FORGED_SOIL = [
    'CCCBCCCCCCDCCCCC',
    'CDCCCCBCCCCCCBCC',
    'CCCCCBBCCCCCBBCC',
    'BCCCCCCCDCCCCCCC',
    'CCCDCCCCCCCCCDCC',
    'CCCCCCCBCCKCCCCC',
    'CBCCCCBBCCLCCCCB',
    'CCCCCCCCCCCCCCCC',
    'CCCCDCCCCCCBCCCC',
    'CCCCCCCCCCBBCCDC',
    'DCCBCCCCCCCCCCCC',
    'CCBBCCCDCCCCCCCC',
    'CCCCCCCCCCCDCCBC',
    'CCKCCBCCCCCCCBBC',
    'CCLCCCCCCDCCCCCC',
    'CCCCCCCCCCCCCCCC',
]

FORGED_MOSS = [
    'CCDDCCCBCCCCCDDC',
    'CDEDDCBBCCCCDEDD',
    'BCDDCBBACCCBCDDC',
    'ABCCBBAACCBBBCCB',
    'CCCCCCCCCDDCCCCC',
    'CDDCCCCCDEDDCCCC',
    'DEDDCCCBCDDCBCCC',
    'CDDCBCBBBCCBBACC',
    'BCCBBBAABBCCAACC',
    'CCCCCCCCCCCCCCDD',
    'CCCCCDDCCCCCCDED',
    'CBCCDEDDCCCBCCDD',
    'BBCCCDDCBCBBBCCC',
    'ABBCBCCBBBAABBCC',
    'CAACCBBAACCCAACC',
    'CCCCCCCCCCCCCCCC',
]

FORGED_SAND = [
    'DDDDDDCDDDDDDDDD',
    'DDDCDDDDDDDEDDDD',
    'DDDDDDDDDCDDDDDC',
    'DEDDDDDDDDDDDDDD',
    'DDDDDCDDDDDDDCDD',
    'DDDDDDDDEDDDDDDD',
    'CDDDDDDDDDDDCDDD',
    'DDDDDDCDDDDDDDDD',
    'DDEDDDDDDDCDDDDE',
    'DDDDDDDDDDDDDDDD',
    'DDDDCDDDDEDDDCDD',
    'DDDDDDDDDDDDDDDD',
    'DCDDDDDEDDDDDDDD',
    'DDDDDDDDDDDCDDDD',
    'DDDDEDDDCDDDDDED',
    'DDDDDDDDDDDDDDDD',
]

BARK = [
    'CDBCADBCCDBACDBC',
    'CDBCADBCCDBACDBC',
    'CDBCABBCCDBACCBC',
    'CDBCADBCCDBACDBC',
    'BDBCADBCCDBACDBC',
    'CDBCADBCBDBACDBC',
    'CDBCADDCCDBACDBA',
    'CDBCADBCCDBACDBC',
    'CDBBADBCCDBBCDBC',
    'CDBCADBCCDBACDBC',
    'CDBCADBCCDDACDBC',
    'CCBCADBCCDBACDBC',
    'CDBCADBCCDBACDBC',
    'CDBCADBCCDBACDBB',
    'CDBCABBCCCBACDBC',
    'CDBCADBCCDBACDBC',
]

LEAVES = [
    'BCDBBACDBBBCDBAB',
    'CDEDBBCCBACDEDBB',
    'BCDBACDBBBBCDBAC',
    'ABBBBCDDBACBBBBD',
    'BBCDBBCBBBCDBCDE',
    'BCDEDBBBACDEDBCD',
    'ABCDBBACBBCDBABB',
    'BBBBACDDBBBBBBCD',
    'CDBBBCDEDBACDBBC',
    'DEDBABCDBBCDEDBB',
    'BCDBBBBBACBCDBAC',
    'BBBBCDBBCDBBBBCD',
    'BACDEDBCDEDBACBC',
    'BBBCDBABCDBBBBBB',
    'CDBBBBBBBBACDBCD',
    'DEDBACDBBCDEDBBC',
]

BRINE_VENT = [
    'CCCCCCCDDDCCCCCC',
    'CCCCCCCCCCCCBCCC',
    'BBBDDDCCCCBBBBBB',
    'ABDBBBDCBBBAAAAA',
    'CDBGIGBDCCCCCDDD',
    'CDBIJIBDCCCCCCCC',
    'CCDBGBDCCCCDDDCC',
    'BBBDDDCCCCDBBBDC',
    'AAAAABBBBDBGIGBD',
    'DDCCCCCCDDBIJIBD',
    'CCCDDDCCCCDBGBDC',
    'CCDBBBDCCCCDDDCC',
    'CDBGIGBDCCCCBBBB',
    'BDBIJIBDBBBBBAAA',
    'CCDBGBDCCCCCCCCC',
    'CCCDDDCCCCCCDCCC',
]

def station_plating(): return draw(STATION_PLATING)
def station_trim(): return draw(STATION_TRIM)
def dais_plating(): return draw(DAIS_PLATING)
def bay_frame(): return draw(BAY_FRAME, extra={'m': (208, 128, 52, 255), 'n': (240, 170, 80, 255)})
def station_railing(): return draw(STATION_RAILING)
def station_light(on): return draw(STATION_LIGHT_ON if on else STATION_LIGHT_OFF)
def machine_frame(): return draw(MACHINE_FRAME)
def flux_conduit(): return draw(FLUX_CONDUIT)
def grow_lamp(): return draw(GROW_LAMP, m2='life')
def forge_pylon(): return draw(FORGE_PYLON)
def collector_vane(): return draw(COLLECTOR_VANE)
def void_grating(): return draw(VOID_GRATING)
def tower_section(): return draw(TOWER_SECTION, m2='reso')
def seed_vault(): return draw(SEED_VAULT, 'wood')
def return_anchor(): return draw(RETURN_ANCHOR)
def barren_rock(): return draw(BARREN_ROCK, 'rock')
def forged_stone(): return draw(FORGED_STONE, 'inert')
def forged_stone_deco(): return draw(FORGED_STONE_DECO, 'inert')
def shelf_rock(): return draw(SHELF_ROCK, 'shelf')
def ash_drift(): return draw(ASH_DRIFT, 'ash')
def scorched_rock(): return draw(SCORCHED_ROCK, 'ash', m3='ember')
def forged_soil(): return draw(FORGED_SOIL, 'soil', m3='rock')
def forged_moss(): return draw(FORGED_MOSS, 'moss')
def forged_sand(): return draw(FORGED_SAND, 'sand')
def forged_log(): return draw(BARK, 'wood')
def petrified_wood(): return draw(BARK, 'petri')
def forged_leaves(): return draw(LEAVES, 'leaf')
def petrified_leaves(): return draw(LEAVES, 'petri')
def brine_vent(): return draw(BRINE_VENT, 'shelf', 'flow')

# ================================================================ review round (in-game check, 2026-12-10)
# Deck plating: warm deck grey (A-E 'deck'), no per-block bevel. Three variants + random rotation (blockstate) so a
# floor never reads as tile. Features differ per variant: a weld seam, a rivet line, scuffs, a dent.
PLATING_V = [[
    'CCCCCCCCCCCCCCCC',
    'CCCCCCCCCCCCCCCC',
    'CCDCCCCCCCCCCCCC',
    'CCCBCCCCCCCCCCCC',
    'CCCCCCCCCCCCCCCC',
    'CCCCCCCCCCCCCCCC',
    'DDDDDDDDDDDDDDDD',
    'BBBBBBBBBBBBBBBB',
    'CCCCCCCCCCCCCCCC',
    'CCCCCCCCCCDCCCCC',
    'CDCCCCCCCCCBCCCC',
    'CBCCCCCCCCCCCCCC',
    'CCCCCCCCCCCCCCCC',
    'CCCCCCCCDDCCCCCC',
    'CCCCCCCCCBBCCCCC',
    'CCCCCCCCCCCCCCCC',
], [
    'CCCCCCCCCCCCCDBC',
    'CCCCCCCCCCCCCDBC',
    'CCCCCCCCCCCCCDBC',
    'CCCCCCCCCCCCCDBC',
    'CCCCCCCCCCCCCEBC',
    'CCDCCCCCCCCCCBAC',
    'CCCBCCCCCCCCCDBC',
    'CCCCCCCCCCCCCDBC',
    'CCCCCCCCCCCCCDBC',
    'CCCCCCCCCCCCCEBC',
    'CCCCCCCCCCCCCBAC',
    'CCCCCCDDCCCCCDBC',
    'CCCCCDCCBCCCCDBC',
    'CCCCCCBBCCCCCDBC',
    'CCCCCCCCCCCCCEBC',
    'CCCCCCCCCCCCCBAC',
], [
    'CCCCCCCCCCCCCCCC',
    'CCCCCCCCCCCCCCCC',
    'CCCCCCCCCCCCCCCC',
    'CCCEBCCCCCCEBCCC',
    'CCCBACCCCCCBACCC',
    'CCCCCCCCCCCCCCCC',
    'CCCCCCCDCCCCCCCC',
    'CCCCCCDCCCCCCCCC',
    'CCCCCCCCCCCCCCCC',
    'CCCCCCCCCCCCCCCC',
    'CCCCCCCCCCCDCCCC',
    'CCCEBCCCCCCCBCCC',
    'CCCBACCCCCCEBCCC',
    'CCCCCCCCCCCBACCC',
    'CCCCCCCCCCCCCCCC',
    'CCCCCCCCCCCCCCCC',
]]

def station_plating(v=0): return draw(PLATING_V[v], 'deck')

# Logs: three close wood tones, broken bark lines, one knot (oak_log's approach).
BARK2 = [
    'DCCDCCCDCCDCCCDC',
    'DCCDCCBDCCDCCCDC',
    'DCCCCCBDCCDCCBDC',
    'DCBCCCCDCCCCCBCC',
    'CCBCDCCCCBCCDCCC',
    'CCBCDCCCCBCCDCCD',
    'CCCCDCCBCBCCDCCD',
    'CDCCCCCBCCCCCCCD',
    'CDCCCBDDBCCDCCBC',
    'CDCBCDBBADCDCCBC',
    'CCCBCCDABCCDCCBC',
    'CCCBCCCCCCCCDCCC',
    'DCCCCDCCCBCCDCCC',
    'DCCCCDCCCBCCDCBC',
    'DCBCCDCCCCCCCCBC',
    'DCBCCCCCDCCCCCBC',
]

# Leaves: lit clumps, dark gaps, a few see-through holes (render type cutout).
LEAVES2 = [
    'CDDCB.BCDDCBBCDC',
    'DEDCBBCDEDCBCDED',
    'CDCBACCDDCBACCDC',
    'BCBA.BBCCBA.BBCB',
    'BBCDDCBBB.BCDDCB',
    'BCDEDCBCDCBDEDCB',
    'ACCDCBACDEDCDCBA',
    '.BBCBA.BCDCBCBA.',
    'CDCBBCDCBCBBBCDC',
    'DEDCBDEDCBA.CDED',
    'CDCBACDCBBBCDDCB',
    'BCBA.BCBACDEDCBA',
    'BBCDCBBA.BCDCBA.',
    'BCDEDCBBCDCBBBCD',
    'ACCDCBACDEDCBCDE',
    '.BBCBA.BCDCBA.BC',
]

# Moss: flat, lighter, wide soft clumps (moss_block's approach).
MOSS2 = [
    'DDDCCCDDDDCCCDDD',
    'DEDDCCDDEDDCCDED',
    'DDDCCBCDDDCCBDDD',
    'CCCCBBCCCCCBBCCC',
    'CCDDDCCCCDDDCCCC',
    'CDDEDDCCDDEDDCCB',
    'CCDDDCCBCDDDCCBB',
    'BCCCCCBBCCCCCBBC',
    'DDCCCDDDCCBCDDDC',
    'DEDCCDDEDCCDDEDD',
    'DDDCBCDDDCBCDDDC',
    'CCCBBCCCCBBCCCCC',
    'CCDDDCCCDDDCCCCD',
    'CDDEDDCDDEDDCCDD',
    'BCDDDCBCDDDCBCDD',
    'BBCCCBBBCCCBBBCC',
]

# Scorched rock: quiet dark stone, embers only inside two cracks.
SCORCHED2 = [
    'CCCCDCCCCCCCCCCC',
    'CCCCCCCCCCCBCCCC',
    'CCBCCCCCCCBACCCC',
    'CCCCCCCCCBACCCCD',
    'CCCCCDCCBANCCCCC',
    'CCCCCCCBAMCCCCCC',
    'DCCCCCBANCCCCBCC',
    'CCCCCBAMCCCCCCCC',
    'CCCCCCBACCCCCCCC',
    'CCBCCCCCCCCCCDCC',
    'CCCCCCCCCCCCCCCC',
    'CCCCCCCCDCCCCCCC',
    'CCCCCCCCCCBABAAB',
    'CCDCCCCCCBANMNAC',
    'ABAACCCCCCBAABCC',
    'CNAMBCCCCCCCCCCC',
]

def forged_log(): return draw(BARK2, 'wood')
def petrified_wood(): return draw(BARK2, 'petri')
def forged_leaves(): return draw(LEAVES2, 'leaf')
def petrified_leaves(): return draw([r.replace('.', 'A') for r in LEAVES2], 'petri')
def forged_moss(): return draw(MOSS2, 'moss')
def scorched_rock(): return draw(SCORCHED2, 'ash', m3='ember')

# Sea: one hand-drawn tileable water tile; the animation rolls it (2 px right, 1 px down per frame).
SEA = [
    'CCCCCCCCCCCCCCCC',
    'CCCDDDCCCCCCCCCC',
    'CCDEEDDCCCCCBBCC',
    'CCCCCCCCCCCBBCCC',
    'BBCCCCCCCCCCCCCC',
    'CBBCCCCCCDDCCCCC',
    'CCCCCCCCDEEDDCCC',
    'CCCCCCCCCCCCCCCC',
    'CCCCCCCCCCCCCBBC',
    'CDDCCCCCCCCCBBCC',
    'DEEDDCCCCCCCCCCC',
    'CCCCCCCCCCCCCCCC',
    'CCCCCCBBCCCCCCCC',
    'CCCCCBBCCCCCDDDC',
    'CCCCCCCCCCCDEEDD',
    'CCCCCCCCCCCCCCCC',
]

def forged_sea_frames(n=8):
    from PIL import Image
    base = draw(SEA, 'sea')
    frames = []
    for f in range(n):
        im = Image.new('RGBA', (16, 16))
        dx, dy = (f * 2) % 16, f % 16
        for y in range(16):
            for x in range(16):
                im.putpixel(((x + dx) % 16, (y + dy) % 16), base.getpixel((x, y)))
        frames.append(im)
    return frames_strip(frames)

# Machine frame (multiblock part): framed louvre panel instead of the diagonal brace (no repeating diagonal).
MACHINE_FRAME2 = [
    'tsddddddddddddrq',
    'sdccccccccccccbq',
    'dc000000000000ba',
    'dc022222222223ba',
    'dc010000000013ba',
    'dc023333333323ba',
    'dc022222222223ba',
    'dc010000000013ba',
    'dc023333333323ba',
    'dc022222222223ba',
    'dc010000000013ba',
    'dc023333333323ba',
    'dc022222222223ba',
    'dc033333333333ba',
    'rbbbbbbbbbbbbbbq',
    'qaaaaaaaaaaaaaap',
]
def machine_frame(): return draw(MACHINE_FRAME2)

# second review round: log needs clear vertical bark ridges; shelf rock less plank-like
BARK3 = [
    'DCBDCCBDDCBCDCBC',
    'DCBDCCBDDCBCDCBC',
    'DCBDCBBDDCBCDCBC',
    'DCBDCBCDDCBCDCBC',
    'DCBCCBCDDCCBDCBC',
    'DCBCDBCDCCCBDCBD',
    'DCBCDBCDCBCBDCBD',
    'CCBCDBCCCBCBDCBD',
    'CDBCDBCCCBCBDCBD',
    'CDBCDCBCDBCBCCBD',
    'CDBCDCBCDBCCBCBD',
    'CDBCDCBCDBCCBDBC',
    'DDBCDCBCDBDCBDBC',
    'DCBCCCBCDBDCBDBC',
    'DCBCCDBCDCBCBDCC',
    'DCBDCDBDDCBCBDCB',
]
SHELF2 = [
    'CCCCCCDDCCCCCCCC',
    'CCCBCCCCCCCCDCCC',
    'CCBBACCCCCCCCCCC',
    'CCCAACCCCDCCCCCB',
    'DCCCCCCCDDCCCCCB',
    'CCCCCCCCCCCCBBAC',
    'CCCCDCCCCCCCBAAC',
    'CCCDDCCCCCCCCCCC',
    'CCCCCCCBBCCCCCDC',
    'BCCCCCBBAACCCCCC',
    'BACCCCCAACCCCCCC',
    'CCCCCCCCCCCDDCCC',
    'CCCCDDCCCCCCCCCC',
    'CCCCCCCCCCCCCBBC',
    'CCBBCCCCDCCCBBAC',
    'CCCAACCCCCCCCAAC',
]
def forged_log(): return draw(BARK3, 'wood')
def petrified_wood(): return draw(BARK3, 'petri')
def shelf_rock(): return draw(SHELF2, 'shelf')

# ---------------------------------------------------------------- derelict Forges (fragment ruins, 2026-12-10)
# Wrecks of the failed operators' stations: the station's own deck/casing, rusted (copper k-l as rust),
# cracked (steel 0), the void glow gone grey. Set dressing only: no drops.
DERELICT_PLATING = [
    'CCCCCCCCCCCCCCCB',
    'CDDDDDDDDDDDDDCB',
    'CDECCCCllCCCECBB',
    'CDCBCCClmlCCCBCB',
    'CDCCCCCClCCCCCCB',
    'CDCCC0CCCCCCCCCB',
    'CDCCCC0CCCClCCCB',
    'CDCCCC00CClmlCCB',
    'CDCCCCCC0CClCCCB',
    'CDClCCCCC0CCCCCB',
    'CDlmlCCCCC0CCCCB',
    'CDClCCCCCCC0CCCB',
    'CDECCCCCCCCCCECB',
    'CDCBCCCCllCCCBCB',
    'CBBBBBBBlmBBBBBB',
    'BBBBBBBBBBBBBBBA',
]

DERELICT_CASING = [
    '4333333333333330',
    '3pq2222222222qp0',
    '3q222222222222q0',
    '3222111111112220',
    '32210000000l1220',
    '3221011101lm1220',
    '3221000000l01220',
    '3221010110001220',
    '3221000000001220',
    '32210l1011101220',
    '3221lm0000001220',
    '3222111111112220',
    '3222222l22222220',
    '3q22222lm22222q0',
    '3pq222222222mqp0',
    '0000000000000000',
]

# The dead Core: the station's Forge pymon mool with the void heart burnt out to grey.
DERELICT_CORE = [
    'pqqqqqqqqqqqqqqp',
    'q11111111111111q',
    'q10000000000001q',
    'q10022222222001q',
    'q10230000003201q',
    'q10201111110201q',
    'q10201233210201q',
    'q10201340310201q',
    'q10201300210201q',
    'q10201222210201q',
    'q10201111110201q',
    'q10230000003201q',
    'q10022222222001q',
    'q10000000000001q',
    'q11111111111111q',
    'pqqqqqqqqqqqqqqp',
]

# Operator terminal: a console still holding its last log; the screen keeps a faint violet glow.
OPERATOR_TERMINAL = [
    '4333333333333330',
    '3222222222222210',
    '3200000000000010',
    '320vvvvvvvvvvv10',
    '320vxxxwvvvvvv10',
    '320vvvvvvvvvvv10',
    '320vxxwxxwvvvv10',
    '320vvvvvvvvvvv10',
    '320vxwxxvvvvvv10',
    '320vvvvvvvvvyv10',
    '3200000000000010',
    '3222222222222210',
    '32p2q2r2222kl210',
    '3222222222222210',
    '3111111111111110',
    '0000000000000000',
]

def derelict_plating(): return draw(DERELICT_PLATING, 'deck')
def derelict_casing(): return draw(DERELICT_CASING)
def derelict_core(): return draw(DERELICT_CORE)
def operator_terminal(): return draw(OPERATOR_TERMINAL)
