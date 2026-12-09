import sys
from PIL import Image, ImageDraw
import formed
from formed import MODELS, TEXTURES, SPAN, CONTROLLER_MODELS, box
from machines import MACHINES, front, casing_side, casing_top
from render3d import render
import multiblocks as MB

def unformed_boxes(mid, texmap):
    """Plain part blocks, for the before/after comparison."""
    from blocks import machine_frame, flux_conduit, grow_lamp, forge_pylon, dais_plating
    imgs = {'F': machine_frame(), 'C': flux_conduit(), 'L': grow_lamp(), 'P': forge_pylon(), 'D': dais_plating()}
    out = []
    for dx, dy, dz, ch in MB.cells(mid):
        texmap['part_' + ch] = imgs[ch]
        out.append(box((dx*16, dy*16, dz*16), (dx*16+16, dy*16+16, dz*16+16), 'part_' + ch))
    return out

def controller(mid, texmap, on=True):
    if mid in CONTROLLER_MODELS:
        return CONTROLLER_MODELS[mid](on)
    icon, acc = MACHINES[mid]
    texmap['c_front'] = front(icon, acc, on); texmap['c_side'] = casing_side(); texmap['c_top'] = casing_top()
    return [box((0,0,0),(16,16,16),'c_side','c_top',north='c_front')]

def main(out, mids=None, size=360):
    mids = mids or list(MODELS)
    tex = {k: f() for k, f in TEXTURES.items()}
    tiles = []
    for mid in mids:
        t = dict(tex)
        sc = 2.4 if mid != 'forge_core' else 1.5
        before = render(unformed_boxes(mid, t), t, SPAN, size=size, scale=sc, extra=controller(mid, t, False))
        after = render(MODELS[mid](), t, SPAN, size=size, scale=sc, extra=controller(mid, t, True))
        tiles.append((mid, before, after))
    W = size * 2 + 20
    S = Image.new('RGBA', (W * 2, (size + 24) * ((len(tiles) + 1) // 2)), (40, 42, 52, 255))
    d = ImageDraw.Draw(S)
    for i, (mid, b, a) in enumerate(tiles):
        x, y = (i % 2) * W, (i // 2) * (size + 24)
        S.alpha_composite(b, (x, y + 18)); S.alpha_composite(a, (x + size, y + 18))
        d.text((x + 8, y + 4), mid + '   (parts  ->  formed)', fill=(230, 230, 240, 255))
    S.save(out)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:] or None)
