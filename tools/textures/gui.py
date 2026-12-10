"""Machine GUI art (Custom Machinery), Forgeworks style.

Shared element textures (slot, output slot, tank, progress arrow, status lamps, gauges, player inventory) and one
background panel per machine. The panel is painted from the machine JSON's own "gui" list (written by
slice-01/tools/gen_machines.py + gui_layout.py), so bays always sit exactly under the elements.

Look: dark station-steel panel, brass frame and rivets, recessed input/output bays, a violet Flux conduit
running under the progress arrow (void violet is the only glow), and the machine's accent hue on the title rule.
"""
import glob, json, os, zlib
from PIL import Image
from pixel import P, mix
from blocks import Canvas
from machines import MACHINES, front

S, SL, B, V, C = P['steel'], P['steel_l'], P['brass'], P['void'], P['copper']
TOP, BOT, PAD, EDGE = 18, 80, 5, 7   # keep in sync with slice-01/tools/gui_layout.py


def _canvas(w, h, transparent=True):
    c = Canvas(w, h)
    if transparent:
        c.img = Image.new('RGBA', (w, h), (0, 0, 0, 0)); c.px = c.img.load()
    return c


# ------------------------------------------------------------------ small elements
from paint import surface, rim, recess, shade, bolt, screw, glow as bloom, disc, ring, tone_mix

def slot(output=False):
    """Recessed slot: shadowed top/left lip, lit bottom/right lip, soft inner gradient. Output slots get a brass
    lip and a faint warm floor so products stand out."""
    c = _canvas(18, 18, False)
    for y in range(18):
        for x in range(18):
            c.set(x, y, tone_mix('steel', 0.55 + (x + y) / 34 * 0.6, 4))
    if output:
        rim(c, 'brass', 0, 0, 18, 18, hi=1, lo=3, mid=2)
        rim(c, 'steel', 1, 1, 17, 17, hi=0, lo=2, mid=1)
        for y in range(2, 16):
            for x in range(2, 16):
                c.set(x, y, mix(c.px[x, y], B[1], 0.12))
    else:
        rim(c, 'steel', 0, 0, 18, 18, hi=0, lo=3, mid=1)
        for x in range(1, 17): shade(c, x, 1, 0.8)
    return c.img


def tank(h=52):
    """Fluid tank window: dark violet-tinted glass, gauge ticks, two reflection streaks."""
    c = _canvas(18, h, False)
    for y in range(h):
        for x in range(18):
            c.set(x, y, mix(tone_mix('steel', 0.4 + x / 17 * 0.5, 4), V[0], 0.35))
    rim(c, 'steel', 0, 0, 18, h, hi=0, lo=3, mid=1)
    for y in range(h - 6, 2, -10):          # gauge ticks (right edge), long every other
        for x in range(13 if (h - y) % 20 else 10, 17):
            c.set(x, y, SL[2]); c.set(x, y + 1, S[0])
    for y in range(2, h - 2):                # glass glints
        c.set(2, y, mix(c.px[2, y], SL[3], 0.45)); c.set(4, y, mix(c.px[4, y], SL[3], 0.18))
    return c.img


ARROW = [
    '................###.....',
    '................#oo#....',
    '................#ooo#...',
    '#################oooo#..',
    '#ooooooooooooooooooooo#.',
    '#oooooooooooooooooooooo#',
    '#oooooooooooooooooooooo#',
    '#ooooooooooooooooooooo#.',
    '#################oooo#..',
    '................#ooo#...',
    '................#oo#....',
    '................###.....',
]


def progress(filled):
    """Progress arrow. Empty: a recessed steel channel. Filled: glowing Flux with a bright core line."""
    c = _canvas(24, 16)
    for y, row in enumerate(ARROW):
        for x, ch in enumerate(row):
            if ch == '#':
                c.set(x, y + 2, V[1] if filled else S[0])
            elif ch == 'o':
                if filled:
                    t = 4.4 if y in (5, 6) else 3.3 if y in (4, 7) else 2.4
                    col = tone_mix(V, t - x * 0.02, 3)
                    if y == 5 and x % 4 == 1: col = (255, 250, 255, 255)
                    c.set(x, y + 2, col)
                else:
                    c.set(x, y + 2, S[1] if y < 5 else S[2] if y < 8 else S[3])
    return c.img


def lamp(state):
    """Status lamp: brass bezel, domed lens with a specular point. Idle dim, running violet, errored red."""
    c = _canvas(12, 12)
    ramp = {'idle': S, 'running': V, 'errored': P['red']}[state]
    ring(c, 6, 6, 6.0, 4.4, 'brass', 4, 0)
    if state == 'idle':
        disc(c, 6, 6, 4.4, ramp, t_hi=2.4, t_lo=0.6)
    else:
        disc(c, 6, 6, 4.4, ramp, t_hi=4.6, t_lo=2.2)
    c.set(4, 4, (255, 255, 255, 255) if state != 'idle' else SL[3])
    return c.img


def bar(fill=None, h=52):
    c = _canvas(10, h, False)
    if fill is None:
        for y in range(h):
            for x in range(10):
                c.set(x, y, tone_mix('steel', 0.6 + x / 9 * 0.5, 4))
        for y in range(h - 5, 1, -5):
            for x in range(2, 8): c.set(x, y, S[0])
        rim(c, 'steel', 0, 0, 10, h, hi=0, lo=3, mid=1)
        return c.img
    R = P[fill]
    for y in range(h):
        for x in range(10):
            c.set(x, y, tone_mix(R, 4.2 - abs(x - 3.5) * 0.6, 3))
        if y % 5 == 0:
            for x in range(1, 9): c.set(x, y, R[1])
    rim(c, 'steel', 0, 0, 10, h, hi=0, lo=3, mid=1)
    return c.img


def inventory():
    c = _canvas(162, 76)
    s = slot()
    for r in range(3):
        for i in range(9):
            c.img.paste(s, (i * 18, r * 18))
    for i in range(9):
        c.img.paste(s, (i * 18, 58))
    return c.img


# ------------------------------------------------------------------ panel per machine
def _bays(gui):
    arrow = next(g for g in gui if g['type'] == 'custommachinery:progress')
    els = [g for g in gui if g['type'] in ('custommachinery:slot', 'custommachinery:fluid', 'custommachinery:bar')]
    def box(side):
        es = [g for g in els if (g['x'] < arrow['x']) == (side == 'in')]
        if not es: return None
        x0 = min(g['x'] for g in es); x1 = max(g['x'] + g.get('width', 18) for g in es)
        return (x0 - PAD, TOP, x1 + PAD, BOT)
    return arrow, box('in'), box('out')


def panel(mid, gui):
    bg = gui[0]; W, H = bg['width'], bg['height']
    icon, accent = MACHINES.get(mid, ('core', 'void'))
    A = P[accent]
    c = Canvas(W, H)
    # panel face: soft light-steel gradient (light from the top-left) with faint brushed lines
    for y in range(H):
        for x in range(W):
            t = 2.55 - (x / W) * 0.35 - (y / H) * 0.55
            col = tone_mix('steel', t, 6)
            if y % 3 == 0 and (x * 7 + y) % 13 > 3:
                col = mix(col, S[3], 0.10)
            c.set(x, y, col)
    # outer frame: dark rim, two-tone brass bevel, inner shadow
    c.bevel(0, 0, W, H, S[0], S[0])
    rim(c, 'brass', 1, 1, W - 1, H - 1, hi=4, lo=1, mid=2)
    rim(c, 'brass', 2, 2, W - 2, H - 2, hi=3, lo=0, mid=1)
    rim(c, 'steel', 3, 3, W - 3, H - 3, hi=0, lo=3, mid=1)
    for x in range(4, W - 4): shade(c, x, 4, 0.85)
    for (x, y) in ((5, 5), (W - 7, H - 7), (5, H - 7), (W - 7, 5)):
        bolt(c, x, y, 'brass')
    # title rule in the machine's accent hue, brightest under the title and fading out to the right
    for x in range(7, W - 7):
        k = 1 - (x - 7) / max(1, W - 14)
        c.set(x, 15, mix(S[1], A[3], 0.25 + 0.75 * k)); c.set(x, 16, mix(S[0], A[1], 0.2 + 0.6 * k))
    arrow, bin_, bout = _bays(gui)
    ax, ay = arrow['x'], arrow['y']
    if bin_ is None:
        bin_ = (EDGE, TOP, EDGE + 32 + 2 * PAD, BOT)
    if bout is None:
        bout = (W - EDGE - 32 - 2 * PAD, TOP, W - EDGE, BOT)
    # Flux conduit from bay to bay under the arrow (drawn first, bays cover its ends)
    cy = ay + 8
    for x in range(bin_[2] - 2, bout[0] + 2):
        c.set(x, cy - 3, S[0]); c.set(x, cy + 2, S[0])
        for dy, t in ((-2, 1), (-1, 2), (0, 2), (1, 1)):
            c.set(x, cy + dy, V[t + (1 if dy == -1 else 0)] if (x // 3) % 4 else V[3 if dy in (-1, 0) else 2])
    # status lamp socket (brass ring sits in it; tooltip = why the machine is idle)
    st = next(g for g in gui if g['type'] == 'custommachinery:status')
    sx, sy = st['x'], st['y']
    c.fill(S[0], sx - 1, sy - 1, sx + 13, sy + 13); rim(c, 'steel_l', sx - 2, sy - 2, sx + 14, sy + 14, hi=0, lo=2, mid=1)
    c.vline(sx + 6, cy + 3, sy - 2, S[0]); c.vline(sx + 5, cy + 3, sy - 2, SL[0])
    for (x0, y0, x1, y1), out in ((bin_, False), (bout, True)):
        for y in range(y0, y1):
            for x in range(x0, x1):
                c.set(x, y, tone_mix('steel', 1.75 - (y - y0) / max(1, y1 - y0) * 0.4, 6))
        rim(c, 'steel_l', x0, y0, x1, y1, hi=0, lo=2, mid=1)
        for x in range(x0 + 1, x1 - 1): shade(c, x, y0 + 1, 0.8)
        for y in range(y0 + 1, y1 - 1): shade(c, x0 + 1, y, 0.85)
        if out:  # brass corner brackets mark where products come out
            for (px, py, dx, dy) in ((x0, y0, 1, 1), (x1 - 1, y0, -1, 1), (x0, y1 - 1, 1, -1), (x1 - 1, y1 - 1, -1, -1)):
                for k in range(4):
                    c.set(px + dx * k, py, B[2]); c.set(px, py + dy * k, B[2])
    # empty side: machine badge (its block front, 2x) = "comes from the machine itself / the void"
    has_in = any(g['type'] in ('custommachinery:slot', 'custommachinery:fluid', 'custommachinery:bar') and g['x'] < ax for g in gui)
    has_out = any(g['type'] in ('custommachinery:slot', 'custommachinery:fluid', 'custommachinery:bar') and g['x'] > ax for g in gui)
    badge = front(icon, accent, True).resize((32, 32), Image.NEAREST)
    for box, has in ((bin_, has_in), (bout, has_out)):
        if not has:
            bx = (box[0] + box[2]) // 2 - 16; by = (box[1] + box[3]) // 2 - 16
            c.img.paste(badge, (bx, by))
    # inventory shelf
    iy = 88 - 4
    c.hline(iy, 7, W - 7, S[0]); c.hline(iy + 1, 7, W - 7, SL[2])
    return c.img


def write_all(save, machine_dir, preview=None):
    shared = {'slot': slot(), 'slot_out': slot(True), 'tank': tank(), 'progress_empty': progress(False),
              'progress_filled': progress(True), 'status_idle': lamp('idle'), 'status_running': lamp('running'),
              'status_errored': lamp('errored'), 'bar_empty': bar(), 'inventory': inventory()}
    for f in ('void', 'genesis', 'air', 'life', 'flow', 'crust', 'reso'):
        shared['bar_' + f] = bar(f)
    for k, img in shared.items():
        save(img, f'textures/gui/{k}.png')
    panels = {}
    for p in sorted(glob.glob(os.path.join(machine_dir, '*.json'))):
        mid = os.path.basename(p)[:-5]
        gui = json.load(open(p)).get('gui')
        if not gui or gui[0]['type'] != 'custommachinery:background':
            continue
        img = panel(mid, gui); save(img, f'textures/gui/machine/{mid}.png')
        panels[mid] = compose(img, gui, shared)
    if preview:
        _sheet(panels, preview)
    return len(panels)


def compose(bg, gui, shared, running=False):
    """Approximate in-game look (no text/items) for the preview sheet."""
    img = bg.copy()
    for g in gui:
        t = g['type'].split(':')[1]
        tex = {'slot': lambda: shared['slot_out' if g['texture'].endswith('slot_out.png') else 'slot'],
               'fluid': lambda: shared['tank'], 'bar': lambda: shared['bar_empty'],
               'progress': lambda: shared['progress_empty'], 'status': lambda: shared['status_errored'],
               'player_inventory': lambda: shared['inventory']}.get(t)
        if tex:
            im = tex(); img.alpha_composite(im, (g['x'], g['y']))
    return img


def _sheet(panels, out, k=2, cols=3):
    ims = list(panels.values()); names = list(panels)
    cw = max(i.width for i in ims) * k + 8; ch = max(i.height for i in ims) * k + 8
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new('RGBA', (cw * cols, ch * rows), (24, 24, 30, 255))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((im.width * k, im.height * k), Image.NEAREST), ((i % cols) * cw + 4, (i // cols) * ch + 4))
    sheet.save(out)
