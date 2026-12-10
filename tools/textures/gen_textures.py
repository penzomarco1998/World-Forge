"""Generates every World Forge texture + machine/formed models into the KubeJS assets folder.

Run from anywhere: python3 tools/textures/gen_textures.py [pack_dir] [preview_dir]
  pack_dir    default slice-01/pack           (writes kubejs/assets/worldforge/...)
  preview_dir default docs/textures           (preview sheets, PNG)
Style guide: docs/texture-style.md. Regenerate, don't hand-edit outputs.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from PIL import Image
from items import ITEMS
from blocks import BLOCKS, ANIMATED, FLUIDS, fluid_frames, bucket_fluid
VARIANTS = {'station_plating': 3}
from machines import MACHINES, front, casing_side, casing_top, casing_bottom, ICON_SHAPE
import formed
import gui
from sheet import sheet

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
PACK = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'slice-01', 'pack')
PREV = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, 'docs', 'textures')
A = os.path.join(PACK, 'kubejs', 'assets', 'worldforge')

def save(img, rel):
    p = os.path.join(A, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)

def jdump(obj, rel):
    p = os.path.join(A, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f:
        json.dump(obj, f, indent=1 if 'models/block/formed' not in rel else None)

def main():
    item_imgs, block_imgs, mach_imgs = {}, {}, {}
    for k, f in ITEMS.items():
        item_imgs[k] = f(); save(item_imgs[k], f'textures/item/{k}.png')
    for k, f in BLOCKS.items():
        block_imgs[k] = f(); save(block_imgs[k], f'textures/block/{k}.png')
    # random texture variants (+ random rotation) so big floors never read as tile
    for blk, n in VARIANTS.items():
        models = []
        for i in range(n):
            name = blk if i == 0 else f'{blk}_{i}'
            if True:   # write the base model too, not relying on KubeJS' generated one
                jdump({'parent': 'minecraft:block/cube_all', 'textures': {'all': f'worldforge:block/{name}'}},
                      f'models/block/{name}.json')
            for rot in (0, 90, 180, 270):
                v = {'model': f'worldforge:block/{name}'}
                if rot: v['y'] = rot
                models.append(v)
        jdump({'variants': {'': models}}, f'blockstates/{blk}.json')
    for k, (f, frametime) in ANIMATED.items():
        strip = f(); save(strip, f'textures/block/{k}.png')
        jdump({'animation': {'frametime': frametime, 'interpolate': True}}, f'textures/block/{k}.png.mcmeta')
        block_imgs[k] = strip.crop((0, 0, 16, 16))

    # fluids: greyscale, tinted by KubeJS (.tint in the registry). Still + flow, both spellings KubeJS may ask for.
    for i, fl in enumerate(FLUIDS):
        for suf, flow in (('_still', False), ('_flow', True), ('_flowing', True)):
            save(fluid_frames(flow=flow, seed=i), f'textures/block/{fl}{suf}.png')
            jdump({'animation': {'frametime': 2, 'interpolate': True}}, f'textures/block/{fl}{suf}.png.mcmeta')
        save(bucket_fluid(), f'textures/item/generated/{fl}_bucket_fluid.png')

    # machine controllers: shared casing + per-machine front, idle and running models
    for k, img in (('casing_side', casing_side()), ('casing_top', casing_top()), ('casing_bottom', casing_bottom())):
        save(img, f'textures/block/machine/{k}.png'); mach_imgs[k] = img
    for fam in ('port', 'screen', 'hatch'):
        img = casing_side(fam); save(img, f'textures/block/machine/casing_side_{fam}.png'); mach_imgs['casing_side_' + fam] = img
    for m, (icon, accent) in MACHINES.items():
        for on in (False, True):
            suf = '_on' if on else ''
            img = front(icon, accent, on)
            save(img, f'textures/block/machine/{m}_front{suf}.png'); mach_imgs[m + suf] = img
            jdump({'parent': 'minecraft:block/orientable_with_bottom', 'textures': {
                'top': 'worldforge:block/machine/casing_top', 'bottom': 'worldforge:block/machine/casing_bottom',
                'side': 'worldforge:block/machine/casing_side' + ('' if ICON_SHAPE.get(icon, 'port') == 'grille' else '_' + ICON_SHAPE.get(icon, 'port')), 'front': f'worldforge:block/machine/{m}_front{suf}',
                'particle': 'worldforge:block/machine/casing_side'}}, f'models/machine/{m}{suf}.json')

    formed_imgs = formed.write_all(save, jdump, block_imgs, mach_imgs)

    os.makedirs(PREV, exist_ok=True)
    # machine GUIs: panels follow the layouts in the machine JSONs (run slice-01/tools/gen_machines.py first)
    gui_panels = gui.write_all(save, os.path.join(PACK, 'kubejs', 'data', 'worldforge', 'machine'),
                               os.path.join(PREV, 'gui.png'))
    sheet(list(item_imgs.values()), list(item_imgs), cols=9, out=os.path.join(PREV, 'items.png'))
    sheet(list(block_imgs.values()), list(block_imgs), cols=9, out=os.path.join(PREV, 'blocks.png'))
    sheet(list(mach_imgs.values()), list(mach_imgs), cols=9, k=5, out=os.path.join(PREV, 'machines.png'))
    print(f'{len(item_imgs)} items, {len(block_imgs)} blocks, {len(mach_imgs)} machine textures, '
          f'{formed_imgs} formed-model textures, {gui_panels} machine GUIs -> {A}')

if __name__ == '__main__':
    main()
