"""Objects used in more than one scene. Everything that drives faces +x."""
from kit import mat  # noqa: F401  (loads the palette)


def wheels(s, spots, r):
    for x, y in spots:
        s.rod(x, y, r - 0.03, r, 0.06, 'black', tilt=90, bevel=0.012, sides=20)
        s.rod(x, y + (0.012 if y > 0 else -0.012), r - 0.03, r * 0.5, 0.06, 'steel', tilt=90, bevel=0, sides=16)


def car(s, m='cream'):
    s.box(0, 0, 0.07, 0.92, 0.44, 0.17, m, 0.06)
    s.box(-0.05, 0, 0.22, 0.52, 0.37, 0.15, 'glass', 0.06)
    s.box(-0.06, 0, 0.355, 0.36, 0.34, 0.03, m, 0.015)
    for y in (-0.15, 0.15):
        s.box(0.455, y, 0.14, 0.02, 0.08, 0.05, 'lamp', 0)
        s.box(-0.455, y, 0.14, 0.02, 0.08, 0.05, 'rust', 0)
    wheels(s, [(x, y) for x in (-0.28, 0.28) for y in (-0.2, 0.2)], 0.09)


def bus(s, m='cream', band='orange'):
    s.box(0, 0, 0.11, 1.8, 0.56, 0.6, m, 0.07)
    s.box(0, 0, 0.42, 1.66, 0.575, 0.18, 'glass', 0.02)
    for x in (-0.55, -0.27, 0.01, 0.29, 0.57):
        s.box(x, 0, 0.41, 0.035, 0.582, 0.2, m, 0)
    s.box(0, 0, 0.23, 1.806, 0.566, 0.07, band, 0)
    s.box(0.895, 0, 0.36, 0.03, 0.48, 0.27, 'glass', 0.012)
    s.box(-0.2, 0, 0.7, 0.6, 0.36, 0.05, 'steel', 0.02)
    for y in (-0.19, 0.19):
        s.box(0.9, y, 0.18, 0.02, 0.09, 0.05, 'lamp', 0)
    wheels(s, [(x, y) for x in (-0.55, 0.58) for y in (-0.26, 0.26)], 0.12)


def tuk(s, m='orange'):
    """A three-wheeler."""
    s.slab([(-0.36, -0.2), (0.1, -0.2), (0.33, -0.09), (0.37, 0), (0.33, 0.09), (0.1, 0.2), (-0.36, 0.2)], 0.08, 0.13, m, 0.04)
    s.slab([(0.13, -0.17), (0.31, -0.08), (0.34, 0), (0.31, 0.08), (0.13, 0.17)], 0.18, 0.13, m, 0.035)
    s.box(-0.25, 0, 0.19, 0.24, 0.38, 0.15, m, 0.04)
    s.box(-0.35, 0, 0.33, 0.035, 0.35, 0.2, 'graphite', 0.01)
    s.box(0.155, 0, 0.3, 0.025, 0.31, 0.22, 'glass', 0.01, lean=-14)
    s.box(-0.1, 0, 0.53, 0.6, 0.4, 0.055, 'graphite', 0.028)
    for x, y in ((-0.02, -0.18), (-0.02, 0.18)):
        s.rod(x, y, 0.2, 0.012, 0.34, 'steel', sides=8, bevel=0)
    s.box(0.365, 0, 0.17, 0.025, 0.07, 0.06, 'lamp', 0.01)
    wheels(s, [(-0.24, -0.2), (-0.24, 0.2), (0.25, 0)], 0.085)


def bike(s, m='orange'):
    wheels(s, [(-0.2, 0), (0.22, 0)], 0.09)
    s.box(0.01, 0, 0.1, 0.32, 0.09, 0.13, 'graphite', 0.03)
    s.box(-0.07, 0, 0.22, 0.24, 0.1, 0.05, 'black', 0.02)
    s.rod(0.17, 0, 0.12, 0.014, 0.25, 'steel', sides=8, lean=-18, bevel=0)
    s.box(0.13, 0, 0.36, 0.03, 0.26, 0.025, 'black', 0.01)
    s.box(-0.05, 0, 0.26, 0.16, 0.17, 0.23, 'cream', 0.05, lean=10)
    s.ball(-0.01, 0, 0.47, 0.085, m)


def truck(s, m='orange', load='cream'):
    s.box(-0.02, 0, 0.09, 1.4, 0.44, 0.07, 'graphite', 0.02)
    s.box(-0.24, 0, 0.16, 0.92, 0.54, 0.58, load, 0.04)
    s.box(0.48, 0, 0.13, 0.4, 0.5, 0.42, m, 0.07)
    s.box(0.665, 0, 0.32, 0.03, 0.42, 0.18, 'glass', 0.01)
    s.box(0.52, 0, 0.33, 0.2, 0.506, 0.15, 'glass', 0.01)
    for y in (-0.16, 0.16):
        s.box(0.685, y, 0.19, 0.02, 0.08, 0.05, 'lamp', 0)
    wheels(s, [(x, y) for x in (-0.45, 0.45) for y in (-0.23, 0.23)], 0.12)


def person(s, m='orange', size=1):
    with s.at(size=size):
        s.rod(0, 0, 0, 0.13, 0.4, m, top=0.085, bevel=0.03)
        s.ball(0, 0, 0.4, 0.105, 'sand')


def tree(s, x, y, size=1):
    with s.at(x, y, 0, size=size):
        s.rod(0, 0, 0, 0.045, 0.35, 'wood', sides=10, bevel=0)
        s.ball(0, 0, 0.26, 0.26, 'leaf', squash=1.05)
        s.ball(0.1, -0.08, 0.5, 0.17, 'leaf')


def palm(s, x, y, size=1, turn=0):
    with s.at(x, y, 0, turn, size):
        s.rod(0, 0, 0, 0.05, 0.95, 'wood', top=0.032, sides=10, bevel=0)
        for i in range(7):
            with s.at(0, 0, 0.94, i * 360 / 7):
                s.box(0.2, 0, -0.01, 0.4, 0.1, 0.025, 'leaf', 0.01, lean=16)
                s.box(0.45, 0, -0.13, 0.22, 0.075, 0.022, 'leaf', 0.01, lean=42)


def house(s, x, y, turn=0, size=1, wall='cream', roof='clay'):
    with s.at(x, y, 0, turn, size):
        s.box(0, 0, 0, 1.1, 0.8, 0.52, wall, 0.02)
        for side in (-1, 1):
            s.box(0, side * 0.24, 0.6, 1.26, 0.62, 0.055, roof, 0.015, tilt=side * -33)

        s.box(0, 0, 0.5, 1.04, 0.46, 0.17, wall, 0)
        s.box(-0.2, -0.405, 0, 0.2, 0.03, 0.36, 'wood', 0.008)
        s.box(0.2, -0.405, 0.18, 0.26, 0.03, 0.2, 'lamp', 0.008)


def block(s, x, y, w, d, floors, wall='cream', turn=0, lit=()):
    """An office block. `lit` lists the windows with a light on, counted from the bottom left of the front."""
    h = 0.36
    with s.at(x, y, 0, turn):
        s.box(0, 0, 0, w, d, floors * h + 0.12, wall, 0.025)
        s.box(0, 0, floors * h + 0.12, w - 0.16, d - 0.16, 0.05, 'graphite', 0.015)
        cols, deep = max(2, round(w / 0.32)), max(2, round(d / 0.32))
        n = 0
        for f in range(floors):
            z = f * h + 0.13
            for c in range(cols):
                m = 'lamp' if n in lit else 'glass'
                n += 1
                s.box(-w / 2 + w * (c + 0.5) / cols, -d / 2, z, w / cols * 0.62, 0.03, 0.2, m, 0)
            for c in range(deep):
                s.box(-w / 2, -d / 2 + d * (c + 0.5) / deep, z, 0.03, d / deep * 0.62, 0.2, 'glass', 0)


def monitor(s, x, y, w, h, turn=0, z=0.35, legs=True):
    """An empty standing screen. Draw on it at y = -0.05, from z to z + h."""
    with s.at(x, y, 0, turn):
        s.box(0, 0.02, z - 0.07, w + 0.16, 0.09, h + 0.14, 'graphite', 0.035)
        s.box(0, -0.02, z, w, 0.03, h, 'black', 0.01)
        if legs:
            for k in (-1, 1):
                s.box(k * w * 0.32, 0.05, 0, 0.1, 0.1, z, 'graphite', 0.02)
                s.box(k * w * 0.32, 0.02, 0, 0.18, 0.5, 0.05, 'graphite', 0.02)


def laptop(s, x, y, image, turn=0, size=1, w=1.5, ratio=1.6, tilt=72):
    h = w / ratio
    with s.at(x, y, 0, turn, size):
        s.rounded(0, 0, 0, w + 0.14, h + 0.16, 0.07, 0.08, 'steel', 0.02)
        s.rounded(0, 0.12, 0.07, w - 0.1, h * 0.5, 0.008, 0.04, 'graphite', 0)
        s.rounded(0, -h * 0.3, 0.07, 0.42, h * 0.28, 0.006, 0.03, 'sand', 0)
        with s.at(0, h / 2 + 0.06, 0.07):
            import math
            from mathutils import Matrix
            old = s._at
            s._at = old @ Matrix.Rotation(math.radians(tilt), 4, 'X')
            s.rounded(0, h / 2 + 0.05, -0.03, w + 0.14, h + 0.14, 0.05, 0.07, 'steel', 0.018)
            s.picture(image, 0, h / 2 + 0.05, 0.024, w, h, tilt=0)
            s._at = old


def phone(s, x, y, image, turn=0, size=1, ratio=0.5, h=1.15, tilt=68):
    import math
    from mathutils import Matrix
    w = h * ratio
    with s.at(x, y, 0, turn, size):
        s.box(0, 0.16, 0, w * 0.6, 0.34, 0.06, 'steel', 0.02)
        old = s._at
        s._at = old @ Matrix.Translation((0, 0, 0.05)) @ Matrix.Rotation(math.radians(tilt), 4, 'X')
        s.rounded(0, h / 2 + 0.03, -0.035, w + 0.09, h + 0.09, 0.06, 0.09, 'black', 0.02)
        s.picture(image, 0, h / 2 + 0.03, 0.027, w, h, tilt=0)
        s._at = old


def pin(s, m='glow', size=1):
    """A map pin, with its point at the origin."""
    with s.at(size=size):
        s.rod(0, 0, 0, 0.002, 0.3, m, top=0.135, sides=24, bevel=0)
        s.ball(0, 0, 0.22, 0.165, m)
        s.ball(0, -0.11, 0.315, 0.068, 'paper')


def sheet(s, head='ink', lines=4, w=1.0, h=1.3, title=''):
    """A document lying flat, seen from the front."""
    s.box(0, 0, 0, w, h, 0.03, 'paper', 0.008)
    s.box(0, h * 0.37, 0.03, w * 0.8, h * 0.13, 0.008, head, 0)
    if title:
        s.text(title, 0, h * 0.37, 0.042, h * 0.1, 'paper', depth=0.003)
    for i in range(lines):
        y = h * 0.2 - i * h * 0.115
        s.box(-w * 0.17, y, 0.03, w * 0.46, h * 0.032, 0.006, 'sand', 0)
        s.box(w * 0.29, y, 0.03, w * 0.22, h * 0.032, 0.006, 'ink', 0)
    s.box(w * 0.2, -h * 0.36, 0.03, w * 0.4, h * 0.09, 0.008, head, 0)


def tick(s, m='glow', size=1, stand=True):
    """A tick standing up and facing the front."""
    from mathutils import Matrix
    import math
    with s.at(size=size):
        old = s._at
        if stand:
            s._at = old @ Matrix.Rotation(math.radians(90), 4, 'X')
        s.slab([(-0.34, 0.06), (-0.22, 0.18), (-0.08, 0.04), (0.26, 0.42), (0.38, 0.3), (-0.08, -0.2)], -0.05, 0.1, m, 0.02)
        s._at = old
