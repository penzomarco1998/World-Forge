"""Isometric preview of formed models (software, painter's algorithm). Viewer at north-west, above,
so the front (north), west and top faces show. Only for preview sheets; the game is the real check."""
from PIL import Image, ImageDraw

SHADE = {'up': 1.0, 'north': 0.8, 'west': 0.62}

def _proj(x, y, z, s, ox, oy):
    return (ox + (x - z) * 0.866 * s, oy - y * s - (x + z) * 0.5 * s * -1 * -1)

def render(boxes, textures, span=(), size=420, scale=3.2, extra=None):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    ox, oy = size / 2, size * 0.62
    def P(x, y, z):
        # x east, y up, z south; viewer at north-west above -> farther = larger x+z
        return (ox + (x - z) * 0.866 * scale * -1, oy - y * scale + (x + z) * 0.5 * scale * -1)
    allb = list(boxes) + list(extra or [])
    # sort: far first (large x+z), low first
    allb.sort(key=lambda b: (-(b['from'][0] + b['to'][0] + b['from'][2] + b['to'][2]), b['from'][1]))
    for b in allb:
        (x1, y1, z1), (x2, y2, z2) = b['from'], b['to']
        for face in ('north', 'west', 'up'):
            tn = b['faces'].get(face)
            if not tn: continue
            tex = textures[tn].convert('RGBA'); tw, th = tex.size; tp = tex.load()
            sh = SHADE[face]
            sp = tn in span
            if face == 'up':
                rng = [(u, v) for u in range(int(x1), int(x2)) for v in range(int(z1), int(z2))]
                for (x, z) in rng:
                    if sp: tu, tv = (x - x1) / (x2 - x1), (z - z1) / (z2 - z1)
                    else: tu, tv = (x % 16) / 16, (z % 16) / 16
                    c = tp[min(tw - 1, int(tu * tw)), min(th - 1, int(tv * th))]
                    quad = [P(x, y2, z), P(x + 1, y2, z), P(x + 1, y2, z + 1), P(x, y2, z + 1)]
                    d.polygon(quad, fill=tuple(int(ch * sh) for ch in c[:3]) + (255,))
            elif face == 'north':
                for x in range(int(x1), int(x2)):
                    for y in range(int(y1), int(y2)):
                        if sp: tu, tv = 1 - (x + 1 - x1) / (x2 - x1), 1 - (y + 1 - y1) / (y2 - y1)
                        else: tu, tv = (15 - x % 16) / 16, (15 - y % 16) / 16
                        c = tp[min(tw - 1, int(tu * tw)), min(th - 1, int(tv * th))]
                        quad = [P(x, y, z1), P(x + 1, y, z1), P(x + 1, y + 1, z1), P(x, y + 1, z1)]
                        d.polygon(quad, fill=tuple(int(ch * sh) for ch in c[:3]) + (255,))
            else:  # west
                for z in range(int(z1), int(z2)):
                    for y in range(int(y1), int(y2)):
                        tu, tv = (z % 16) / 16, (15 - y % 16) / 16
                        c = tp[min(tw - 1, int(tu * tw)), min(th - 1, int(tv * th))]
                        quad = [P(x1, y, z), P(x1, y, z + 1), P(x1, y + 1, z + 1), P(x1, y + 1, z)]
                        d.polygon(quad, fill=tuple(int(ch * sh) for ch in c[:3]) + (255,))
    return img
