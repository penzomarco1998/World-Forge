"""Auto layout for World Forge machine GUIs (Custom Machinery "gui" list).

Every machine gets the same reading order, so players learn it once:
  title + status lamp (top)  |  INPUT bay -> progress arrow -> OUTPUT bay  |  player inventory (bottom)
The status lamp's tooltip is where Custom Machinery shows why a machine is idle (errored recipe message).
Art for every element is drawn by tools/textures/gui.py, which reads these JSONs to paint the panel
(bays, conduit, frame) under the elements, so geometry lives only here.
"""

T = 'worldforge:textures/gui/'
TANK_W, TANK_H, SLOT, BAR_W = 18, 52, 18, 10
TOP, BOT = 18, 80           # work area (bays) y range
CY = (TOP + BOT) // 2       # 49: vertical centre of the bays
INV_Y = 88                  # player inventory (162x76)
MIN_W = 176
PAD = 5                     # bay inner padding
EDGE = 7                    # panel border
ARROW_W, ARROW_GAP = 24, 7
ICON_W = 32                 # source/sink badge when a side has nothing (e.g. "from the void")


def _grid(n):
    """(cols, rows) for n slots: a row up to 3, then 2x2, 3x2, 3x3."""
    if n <= 3: return (n, 1 if n else 0)
    if n == 4: return (2, 2)
    if n <= 6: return (3, 2)
    return (3, 3)


def _group(tanks, slots, bars, bars_first=False):
    """Returns (width, place(x0) -> list of (kind, id, x, y, extra))."""
    cols, rows = _grid(len(slots))
    parts = []
    if bars_first: parts += [('bar', b) for b in bars]
    parts += [('tank', t) for t in tanks]
    if slots: parts.append(('grid', slots))
    if not bars_first: parts += [('bar', b) for b in bars]
    widths = {'tank': TANK_W, 'bar': BAR_W, 'grid': cols * SLOT}
    gap = lambda a, b: 2 if a == b else 4
    w = sum(widths[k] for k, _ in parts) + sum(gap(parts[i][0], parts[i + 1][0]) for i in range(len(parts) - 1))

    def place(x0):
        out, x = [], x0
        for i, (k, v) in enumerate(parts):
            if k == 'tank':
                out.append(('tank', v, x, CY - TANK_H // 2))
            elif k == 'bar':
                out.append(('bar', v, x, CY - TANK_H // 2))
            else:
                y0 = CY - rows * SLOT // 2
                for j, s in enumerate(v):
                    out.append(('slot', s, x + (j % cols) * SLOT, y0 + (j // cols) * SLOT))
            x += widths[k] + (gap(k, parts[i + 1][0]) if i + 1 < len(parts) else 0)
        return out
    return w, place


def layout(mid, name, comps, extra):
    """comps: CM components; extra: pre-built gui dicts (only bars are kept, with _fill/_side hints)."""
    ins = [c for c in comps if c.get('mode') == 'input' and c['type'] in ('custommachinery:item', 'custommachinery:fluid')]
    outs = [c for c in comps if c.get('mode') == 'output' and c['type'] in ('custommachinery:item', 'custommachinery:fluid')]
    bars = [g for g in extra if g['type'] == 'custommachinery:bar']
    t_in = [c for c in ins if c['type'] == 'custommachinery:fluid']
    s_in = [c for c in ins if c['type'] == 'custommachinery:item']
    t_out = [c for c in outs if c['type'] == 'custommachinery:fluid']
    s_out = [c for c in outs if c['type'] == 'custommachinery:item']
    b_in = [b for b in bars if b.get('_side', 'in') == 'in']
    b_out = [b for b in bars if b.get('_side') == 'out']

    w_in, place_in = _group(t_in, s_in, b_in)
    # outputs read left->right as: slots, tanks, then gauges on the far right
    w_out, place_out = _group_out(t_out, s_out, b_out)
    w_in_eff = w_in if (t_in or s_in or b_in) else ICON_W
    w_out_eff = w_out if (t_out or s_out or b_out) else ICON_W

    # title must clear the ~56 px of inventory-sorting buttons other mods put at the top-right corner
    W = max(MIN_W, int(len(name) * 5.6) + 70, EDGE + 2 * PAD + w_in_eff + 2 * ARROW_GAP + ARROW_W + 2 * PAD + w_out_eff + EDGE)
    H = INV_Y + 76 + 7
    in_x0 = EDGE + PAD
    out_x0 = W - EDGE - PAD - w_out_eff
    in_x1 = in_x0 + w_in_eff + PAD               # right edge of input bay
    out_bay0 = out_x0 - PAD                      # left edge of output bay
    ax = (in_x1 + out_bay0) // 2 - ARROW_W // 2

    gui = [
        {"type": "custommachinery:background", "texture": f"{T}machine/{mid}.png", "width": W, "height": H},
        {"type": "custommachinery:text", "x": 8, "y": 6, "text": {"text": name, "color": "#F2D79B"}},
        # status lamp under the arrow (top-right corner is taken by inventory-sorting mod buttons)
        {"type": "custommachinery:status", "x": ax + ARROW_W // 2 - 6, "y": CY + 13, "width": 12, "height": 12,
         "texture_idle": f"{T}status_idle.png", "texture_running": f"{T}status_running.png",
         "texture_errored": f"{T}status_errored.png"},
        {"type": "custommachinery:progress", "x": ax, "y": CY - 8, "width": ARROW_W, "height": 16,
         "texture_empty": f"{T}progress_empty.png", "texture_filled": f"{T}progress_filled.png"},
        {"type": "custommachinery:player_inventory", "x": (W - 162) // 2, "y": INV_Y,
         "texture": f"{T}inventory.png"},
    ]
    placed = (place_in(in_x0) if w_in_eff == w_in else []) + (place_out(out_x0) if w_out_eff == w_out else [])
    for kind, v, x, y in placed:
        if kind == 'tank':
            gui.append({"type": "custommachinery:fluid", "id": v['id'], "x": x, "y": y, "width": TANK_W,
                        "height": TANK_H, "texture": f"{T}tank.png"})
        elif kind == 'slot':
            g = {"type": "custommachinery:slot", "id": v['id'], "x": x, "y": y,
                 "texture": f"{T}slot{'_out' if v['mode'] == 'output' else ''}.png"}
            if v.get('whitelist'):
                g["ghost"] = {"items": [{"item": i} for i in v["whitelist"]]}  # NeoForge Ingredient JSON
            gui.append(g)
        else:
            g = {k: val for k, val in v.items() if not k.startswith('_')}
            g.update({"x": x, "y": y, "width": BAR_W, "height": TANK_H,
                      "texture_empty": f"{T}bar_empty.png", "texture_filled": f"{T}bar_{v.get('_fill', 'void')}.png"})
            gui.append(g)
    return gui


def _group_out(tanks, slots, bars):
    cols, rows = _grid(len(slots))
    parts = ([('grid', slots)] if slots else []) + [('tank', t) for t in tanks] + [('bar', b) for b in bars]
    widths = {'tank': TANK_W, 'bar': BAR_W, 'grid': cols * SLOT}
    gap = lambda a, b: 2 if a == b else 4
    w = sum(widths[k] for k, _ in parts) + sum(gap(parts[i][0], parts[i + 1][0]) for i in range(len(parts) - 1))

    def place(x0):
        out, x = [], x0
        for i, (k, v) in enumerate(parts):
            if k in ('tank', 'bar'):
                out.append((k, v, x, CY - TANK_H // 2))
            else:
                y0 = CY - rows * SLOT // 2
                for j, s in enumerate(v):
                    out.append(('slot', s, x + (j % cols) * SLOT, y0 + (j // cols) * SLOT))
            x += widths[k] + (gap(k, parts[i + 1][0]) if i + 1 < len(parts) else 0)
        return out
    return w, place
