"""Hand-authored pixel maps (Forgeworks v3).

Every texture here is drawn pixel by pixel as a 16x16 character map, like a pixel artist would in an editor:
hand-placed clusters, one light direction (top-left), a strict palette (only the 5 tones of each material ramp,
no blended colours, no noise, no gradients). The generator only converts the maps to PNG.

Legend (shared, see LEGEND):
  0-4  station steel, dark -> light        a-e  light steel (frames)
  p-t  brass                               k-o  copper
  v-z  void violet (the only glow)         W    white glint (glow cores only)
  A-E  material ramp 1 of the texture      F-J  material ramp 2      K-O  material ramp 3
  .    transparent
"""
from PIL import Image
from pixel import P

def _ramp_chars(chars, ramp):
    return {ch: ramp[i] for i, ch in enumerate(chars)}

def legend(m1=None, m2=None, m3=None):
    L = {}
    L.update(_ramp_chars('01234', P['steel']))
    L.update(_ramp_chars('abcde', P['steel_l']))
    L.update(_ramp_chars('pqrst', P['brass']))
    L.update(_ramp_chars('klmno', P['copper']))
    L.update(_ramp_chars('vwxyz', P['void']))
    L['W'] = (255, 248, 255, 255)
    for chars, m in (('ABCDE', m1), ('FGHIJ', m2), ('KLMNO', m3)):
        if m:
            L.update(_ramp_chars(chars, P[m] if isinstance(m, str) else m))
    return L

def draw(rows, m1=None, m2=None, m3=None, extra=None):
    rows = [r.replace(' ', '') for r in rows]
    h = len(rows); w = len(rows[0])
    assert all(len(r) == w for r in rows), [len(r) for r in rows]
    L = legend(m1, m2, m3)
    if extra: L.update(extra)
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = img.load()
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch != '.':
                px[x, y] = L[ch]
    return img

def overlay(base, rows, m1=None, m2=None, m3=None, x0=0, y0=0):
    """Draw a (smaller) map over an image; '.' keeps what is below."""
    top = draw(rows, m1, m2, m3)
    out = base.copy()
    out.alpha_composite(top, (x0, y0))
    return out

def frames_strip(frames):
    strip = Image.new('RGBA', (16, 16 * len(frames)))
    for i, f in enumerate(frames):
        strip.paste(f, (0, 16 * i))
    return strip
