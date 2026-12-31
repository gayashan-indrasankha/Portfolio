"""One function for each project. Each builds a Scene, then says what moves and when."""
from kit import Scene, along, curve
from things import *  # noqa: F403


def traffictwin(img):
    s = Scene('traffictwin')
    s.length, s.marks, s.still = 14, [0, 3.4, 7, 10], 12.4
    s.base()
    # The filmed road. Traffic keeps left.
    top, low = -0.92, -1.86
    s.box(0, -1.39, 0, 10.36, 2.0, 0.03, 'road', 0)
    s.box(0, -0.3, 0, 10.36, 0.2, 0.09, 'steel', 0.02)
    s.box(0, -2.48, 0, 10.36, 0.2, 0.09, 'steel', 0.02)
    for i in range(12):
        s.box(-4.7 + i * 0.86, -1.39, 0.03, 0.44, 0.06, 0.008, 'line', 0)
    for i in range(7):
        s.box(3.5, -2.2 + i * 0.27, 0.03, 0.7, 0.14, 0.008, 'line', 0)
    # Camera on its pole, and what it sees
    s.rod(-2.5, -0.02, 0, 0.16, 0.1, 'graphite')
    s.rod(-2.5, -0.02, 0, 0.055, 2.5, 'steel')
    s.box(-2.16, -0.2, 2.42, 0.78, 0.07, 0.07, 'steel', 0.02, turn=-28)
    with s.at(-1.76, -0.42, 2.32, -28):
        s.box(0, 0, -0.1, 0.52, 0.26, 0.24, 'cream', 0.05, lean=24)
        s.rod(0.24, 0, -0.16, 0.085, 0.1, 'black', lean=114)
        s.rod(0.28, 0, -0.175, 0.05, 0.1, 'glow', lean=114, bevel=0)
    eye = (-1.52, -0.55, 2.2)
    area = [(-0.75, -0.42), (2.35, -0.42), (2.35, -2.36), (-0.75, -2.36)]
    for x, y in area:
        s.tube([eye, (x, y, 0.05)], 0.011, 'soft')
    for a, b in zip(area, area[1:] + area[:1]):
        s.tube([(*a, 0.05), (*b, 0.05)], 0.016, 'glow')
    s.box(1.0, -1.39, 0.032, 0.09, 1.94, 0.012, 'glow', 0)

    # Vehicles, each with the box the model draws round it
    def drive(name, make, size, lane, t0, t1, right):
        with s.moving(name, shadow=(size[0] * 1.15, size[1] * 1.3)):
            make()
        a, b = (-4.55, 4.55) if right else (4.55, -4.55)
        s.ride(name, [(a, lane), (b, lane)], t0, t1, 0.03, ease=False)
        s.key(name, 0, size=0)
        s.key(name, t0, size=0)
        s.key(name, t0 + 0.3, size=1)
        s.key(name, t1 - 0.3, size=1)
        s.key(name, t1, size=0)
        w, d, h = size
        with s.moving(name + 'box'):
            for z in (0, h):
                for x1, y1, x2, y2 in ((-w, -d, w, -d), (w, -d, w, d), (w, d, -w, d), (-w, d, -w, -d)):
                    s.tube([(x1 / 2, y1 / 2, z), (x2 / 2, y2 / 2, z)], 0.017, 'glow')
            for x, y in ((-w, -d), (w, -d), (w, d), (-w, d)):
                s.tube([(x / 2, y / 2, 0), (x / 2, y / 2, h)], 0.017, 'glow')
        s.ride(name + 'box', [(a, lane), (b, lane)], t0, t1, 0.04, ease=False)
        speed = 9.1 / (t1 - t0)
        enter, leave = (t0 + 3.9 / speed, t0 + 6.8 / speed) if right else (t0 + 2.3 / speed, t0 + 5.2 / speed)
        for t, k in ((0, 0), (enter, 0), (enter + 0.18, 1), (leave, 1), (leave + 0.18, 0)):
            s.key(name + 'box', t, size=k)

    drive('tuk1', lambda: tuk(s), (0.95, 0.56, 0.68), top, 0.0, 5.6, True)
    drive('bus1', lambda: bus(s, 'cream', 'rust'), (2.0, 0.74, 0.86), low, 0.6, 7.4, False)
    drive('bike1', lambda: bike(s), (0.68, 0.42, 0.72), top, 1.9, 6.7, True)
    drive('car1', lambda: car(s, 'steel'), (1.1, 0.6, 0.5), top, 4.6, 10.6, True)
    drive('tuk2', lambda: tuk(s, 'rust'), (0.95, 0.56, 0.68), low, 4.4, 10.2, False)
    drive('tuk3', lambda: tuk(s), (0.95, 0.56, 0.68), low, 7.4, 13.4, False)
    drive('car2', lambda: car(s), (1.1, 0.6, 0.5), top, 8.0, 13.6, True)

    # Counts by type
    monitor(s, -3.05, 2.72, 3.3, 1.55)
    kinds = [('tukbar', 1.9, lambda: tuk(s)), ('carbar', 0.95, lambda: car(s, 'orange')), ('bikebar', 0.95, lambda: bike(s)), ('busbar', 0.65, lambda: bus(s, 'orange', 'rust'))]
    for i, (name, full, icon) in enumerate(kinds):
        z = 1.55 - i * 0.355
        with s.at(-4.33, 2.62, z, 0, 0.3 if i == 3 else 0.42):
            icon()
        with s.moving(name, (-3.9, 2.63, z + 0.03)):
            s.box(-3.9 + full / 2, 2.63, z + 0.03, full, 0.05, 0.15, 'glow' if i == 0 else 'soft', 0.01)
        for t, k in ((0, 0.04), (3.4, 0.04), (4.6, 0.35), (5.8, 0.7), (7, 1), (13.4, 1), (13.9, 0.04)):
            s.key(name, t, size=(k, 1, 1))
    # Forecast 15, 30 and 60 minutes ahead
    monitor(s, 2.05, 2.72, 5.3, 1.55)
    for i, h in enumerate((0.5, 0.66, 0.6, 0.78, 0.92)):
        s.box(-0.2 + i * 0.4, 2.63, 0.62, 0.24, 0.05, h, 'steel', 0.01)
    s.box(1.72, 2.65, 0.5, 0.03, 0.03, 1.3, 'cream', 0)
    for i, (h, label) in enumerate(((1.02, '15'), (1.14, '30'), (0.84, '60'))):
        x = 2.25 + i * 0.95
        with s.moving(f'fc{i}', (x, 2.62, 0.62)):
            s.box(x, 2.62, 0.62, 0.52, 0.06, h, 'glow', 0.01)
        for t, k in ((0, 0.01), (7 + i * 0.6, 0.01), (7.7 + i * 0.6, 1), (13.4, 1), (13.9, 0.01)):
            s.key(f'fc{i}', t, size=(1, 1, k))
        s.text(label, x, 2.6, 0.48, 0.2, 'cream', stand=True)

    # The twin: the same roads as a small network, where a road can be closed
    s.rounded(1.55, 1.08, 0, 6.5, 2.0, 0.16, 0.22, 'graphite', 0.04)
    s.rounded(1.55, 1.08, 0.16, 6.26, 1.76, 0.02, 0.16, 'black', 0)
    n = [(-1.2, 1.08), (0.5, 1.08), (2.6, 1.08), (4.3, 1.08), (0.95, 1.72), (2.15, 1.72)]
    detour = curve([n[0], n[1], n[4], n[5], n[2], n[3]], 0.18)
    for path in ([n[0], n[3]], [n[1], n[4], n[5], n[2]], ):
        s.ribbon(curve(path, 0.12), 0.17, 0.18, 0.012, 'steel')
    for x, y in n:
        s.rod(x, y, 0.18, 0.15, 0.09, 'cream')
        s.rod(x, y, 0.27, 0.08, 0.02, 'glow', bevel=0)
    with s.moving('barrier', (1.55, 1.08, 0.19), shadow=(0.7, 0.4)):
        for dy in (-0.2, 0.2):
            s.box(1.55, 1.08 + dy, 0.19, 0.1, 0.06, 0.42, 'cream', 0.01)
        for i in range(5):
            s.box(1.55, 0.8 + i * 0.14, 0.42, 0.08, 0.14, 0.17, 'glow' if i % 2 == 0 else 'paper', 0)
    for t, z, k in ((0, 1.2, 0), (10, 1.2, 0), (10.1, 1.2, 1), (10.55, 0.19, 1), (13.4, 0.19, 1), (13.7, 0.19, 0)):
        s.key('barrier', t, loc=(1.55, 1.08, z), size=k)
    for i in range(4):
        name = f'dot{i}'
        with s.moving(name):
            s.ball(0, 0, 0, 0.085, 'glow', detail=2)
        t0 = i * 2.4
        s.key(name, 0, size=0)
        s.key(name, t0, size=0)
        s.key(name, t0 + 0.15, size=1)
        if i < 3:
            s.ride(name, [n[0], n[3]], t0, t0 + 2.6, 0.2, ease=False)
            s.key(name, t0 + 2.45, size=1)
            s.key(name, t0 + 2.6, size=0)
    for i in range(3):
        name = f'way{i}'
        with s.moving(name):
            s.ball(0, 0, 0, 0.085, 'glow', detail=2)
        t0 = 10.7 + i * 0.55
        s.key(name, 0, size=0)
        s.key(name, t0, size=0)
        s.key(name, t0 + 0.12, size=1)
        s.ride(name, detour, t0, t0 + 2.0, 0.2, ease=False)
        s.key(name, t0 + 1.9, size=1)
        s.key(name, t0 + 2.0, size=0)
    del s.movers['dot3']
    # Street life
    for x in (-4.6, -3.7):
        palm(s, x, 0.9 if x < -4 else 0.35, 1.1, x * 40)
    house(s, -4.15, 1.75, 0, 0.75)
    for x in (-4.3, -1.4, 1.7, 4.4):
        tree(s, x, -2.95, 0.85)
    for x, turn in ((-2.9, 0), (0.15, 0), (3.0, 0)):
        s.box(x, -2.92, 0, 0.7, 0.24, 0.16, 'wood', 0.03)
    return s


def vatmatch(img):
    s = Scene('vatmatch')
    s.length, s.marks, s.still = 14, [0, 2.2, 6.4, 10], 7.4
    s.base(10.4, 5.9)
    # Two piles: the company's own books, and what its suppliers reported
    for y, head, words in ((1.42, 'ink', 'OUR BOOKS'), (-1.42, 'orange', 'SUPPLIERS')):
        s.rounded(-3.95, y, 0, 1.75, 2.15, 0.1, 0.12, 'graphite', 0.03)
        for i in range(9):
            with s.at(-3.95 + (i * 7 % 5 - 2) * 0.018, y + 0.08 + (i * 3 % 5 - 2) * 0.014, 0.1 + i * 0.034, (i * 11 % 7 - 3) * 0.8):
                sheet(s, head, title='VAT' if head == 'orange' else '') if i == 8 else s.box(0, 0, 0, 1.0, 1.3, 0.03, 'paper', 0.006)
        s.text(words, -3.95, y - 0.87, 0.105, 0.2, 'cream', depth=0.006)
    # The light table where a pair is compared
    s.rounded(-0.75, 0, 0, 3.15, 2.5, 0.26, 0.2, 'graphite', 0.05)
    s.rounded(-0.75, 0, 0.26, 2.9, 2.25, 0.012, 0.14, 'glow', 0)
    s.rounded(-0.75, 0, 0.262, 2.78, 2.13, 0.02, 0.12, 'black', 0)
    # Approved pile and the stamp
    s.rounded(3.25, 1.42, 0, 2.35, 2.15, 0.1, 0.12, 'graphite', 0.03)
    for i in range(7):
        with s.at(2.95 + (i * 7 % 5 - 2) * 0.018, 1.5 + (i * 3 % 5 - 2) * 0.014, 0.1 + i * 0.034, (i * 11 % 7 - 3) * 0.9):
            sheet(s, 'ink') if i == 6 else s.box(0, 0, 0, 1.0, 1.3, 0.03, 'paper', 0.006)
    s.text('APPROVED', 3.25, 0.55, 0.105, 0.2, 'cream', depth=0.006)
    s.rounded(4.1, 1.5, 0.1, 0.5, 0.72, 0.1, 0.08, 'black', 0.02)
    s.rounded(4.1, 1.5, 0.2, 0.4, 0.6, 0.012, 0.05, 'rust', 0)
    # A person decides the doubtful ones
    s.box(3.35, -1.35, 0.52, 1.9, 1.25, 0.08, 'wood', 0.03)
    for x in (2.52, 4.18):
        for y in (-1.85, -0.85):
            s.box(x, y, 0, 0.1, 0.1, 0.53, 'wood', 0.015)
    with s.at(3.45, -0.3):
        s.rod(0, 0, 0, 0.19, 0.95, 'orange', top=0.15, bevel=0.05)
        s.ball(0, 0, 0.93, 0.17, 'sand')
    s.rod(4.1, -1.0, 0.6, 0.11, 0.03, 'graphite')
    s.rod(4.1, -1.0, 0.6, 0.016, 0.55, 'steel', bevel=0)
    s.rod(3.98, -1.06, 1.08, 0.17, 0.16, 'orange', top=0.06, lean=-24)
    s.rod(3.95, -1.07, 1.06, 0.12, 0.02, 'lamp', lean=-24, bevel=0)
    s.text('A PERSON DECIDES', 3.35, -2.35, 0.004, 0.2, 'cream', depth=0.006)

    # Pairs move from the piles to the table, and on to where they belong
    a, b, table = (-3.95, 1.5, 0.42), (-3.95, -1.34, 0.42), 0.3

    def hop(name, t0, t1, p, q, lift=0.75, n=8):
        for i in range(n + 1):
            k = i / n
            e = k * k * (3 - 2 * k)
            s.key(name, t0 + (t1 - t0) * k, loc=(p[0] + (q[0] - p[0]) * e, p[1] + (q[1] - p[1]) * e, p[2] + (q[2] - p[2]) * e + lift * 4 * k * (1 - k)), ease=False)

    for i, (t, end) in enumerate(((0.4, (2.95, 1.5, 0.36)), (4.6, (3.0, -1.35, 0.62)))):
        for side, start, x in (('book', a, -1.4), ('bill', b, -0.1)):
            name = f'{side}{i}'
            with s.moving(name, shadow=(1.15, 1.45)):
                sheet(s, 'ink' if side == 'book' else 'orange', title='' if side == 'book' else 'VAT')
            s.key(name, 0, loc=start, size=0)
            s.key(name, t, loc=start, size=0)
            s.key(name, t + 0.15, size=1)
            hop(name, t, t + 1.3, start, (x, 0, table))
            go = t + 3.6
            shift = 0 if side == 'book' else (0.0 if i == 0 else 0.42)
            hop(name, go, go + 1.2, (x, 0, table), (end[0] + shift - (0.42 if i else 0) + (0.21 if i else 0), end[1], end[2] + (0.035 if side == 'bill' else 0)), 0.9)
            s.key(name, 13.5, size=1)
            s.key(name, 13.8, size=0)
        # Number, amount and VAT are checked one by one. On the second pair the amount doesn't agree.
        for j, y in enumerate((0.26, -0.04, -0.47)):
            name = f'link{i}{j}'
            wrong = i == 1 and j == 1
            with s.moving(name, (-0.75, y, 0.36)):
                if wrong:
                    for turn in (45, -45):
                        s.box(-0.75, y, 0.36, 0.34, 0.09, 0.05, 'glow', 0.012, turn=turn)
                else:
                    s.box(-0.75, y, 0.36, 0.5, 0.085, 0.05, 'cream' if i == 1 else 'glow', 0.012)
            for q, k in ((0, 0), (t + 1.6 + j * 0.45, 0), (t + 1.8 + j * 0.45, 1), (t + 3.45, 1), (t + 3.6, 0)):
                s.key(name, q, size=k)
    with s.moving('doubt', (3.0, -1.35, 1.35)):
        s.text('?', 3.0, -1.35, 1.35, 0.95, 'glow', stand=True, depth=0.06)
    for q, k in ((0, 0), (9.4, 0), (9.7, 1), (13.5, 1), (13.8, 0)):
        s.key('doubt', q, size=k)
    # The stamp comes down on the approved pile
    with s.moving('stamp', (4.1, 1.5, 0.21), shadow=(0.8, 0.8)):
        s.box(4.1, 1.5, 0.21, 0.46, 0.68, 0.07, 'rust', 0.01)
        s.box(4.1, 1.5, 0.28, 0.56, 0.78, 0.17, 'graphite', 0.04)
        s.rod(4.1, 1.5, 0.44, 0.1, 0.55, 'wood', top=0.075, bevel=0.02)
        s.ball(4.1, 1.5, 0.88, 0.2, 'orange', squash=0.9)
    for q, p in ((0, (4.1, 1.5, 0.21)), (10, (4.1, 1.5, 0.21)), (10.5, (3.3, 1.45, 1.7)), (10.75, (2.95, 1.45, 1.6)), (11.0, (2.95, 1.45, 0.44)), (11.2, (2.95, 1.45, 0.44)), (11.6, (3.4, 1.5, 1.6)), (12.0, (4.1, 1.5, 0.21))):
        s.key('stamp', q, loc=p)
    with s.moving('mark', (2.95, 1.45, 0.42)):
        with s.at(2.95, 1.47, 0.425, 8):
            tick(s, 'glow', 1.35, stand=False)
    for q, k in ((0, 0), (11.0, 0), (11.15, 1), (13.5, 1), (13.8, 0)):
        s.key('mark', q, size=k)
    return s


def lifeos(img):
    s = Scene('lifeos')
    s.length, s.marks, s.still = 14, [0, 2.0, 5.2, 10.6], 12.6
    s.base()
    # Seven days as steps up to the goal
    w, day = 0.92, 'MTWTFSS'
    left = -4.45
    for i in range(7):
        h = 0.26 * (i + 1)
        x = left + w * (i + 0.5)
        s.box(x, 1.55, 0, w - 0.03, 2.3, h, 'cream' if i % 2 == 0 else 'sand', 0.03)
        s.text(day[i], x, 0.395, max(0.13, h - 0.19), 0.24 if i == 0 else 0.32, 'ink', stand=True, depth=0.008)
    s.box(3.2, 1.55, 0, 2.05, 2.3, 2.12, 'graphite', 0.05)
    s.rounded(3.2, 1.55, 2.12, 1.75, 2.0, 0.03, 0.2, 'glow', 0)
    s.rounded(3.2, 1.55, 2.13, 1.65, 1.9, 0.04, 0.16, 'graphite', 0)
    s.rod(3.45, 1.9, 2.16, 0.045, 1.6, 'cream', bevel=0)
    s.ball(3.45, 1.9, 3.74, 0.08, 'orange', detail=2)
    s.text('GOAL', 3.2, 0.395, 1.8, 0.32, 'cream', stand=True, depth=0.01)
    with s.moving('flag', (3.5, 1.9, 2.3)):
        s.slab([(3.5, 1.9), (3.5, 1.87), (4.35, 1.87), (4.35, 1.9)], 3.05, 0.55, 'glow', 0)
    for t, z in ((0, 3.05), (1.2, 3.05), (10.6, 3.05), (13.9, 3.05)):
        s.key('flag', t, size=1)
    for t, k in ((0, 1), (0.9, 1.18), (1.8, 1)):
        s.key('flag', t, size=k)
    # Tasks land on each day, then get ticked off
    for i in range(7):
        h = 0.26 * (i + 1)
        x = left + w * (i + 0.5)
        name = f'task{i}'
        with s.moving(name, (x, 1.9, h)):
            s.box(x, 2.3, h, 0.62, 0.42, 0.16, 'steel', 0.03)
            s.box(x, 1.72, h, 0.62, 0.42, 0.16, 'steel', 0.03)
        t = 2.0 + i * 0.36
        for q, z, k in ((0, 2.2, 0), (t, 2.2, 0), (t + 0.05, 2.2, 1), (t + 0.5, 0, 1), (13.4, 0, 1), (13.8, 0, 0)):
            s.key(name, q, loc=(x, 1.9, h + z), size=k)
        done = 5.5 + i * 0.66
        with s.moving(f'done{i}', (x, 2.0, h + 0.16)):
            for y in (2.3, 1.72):
                s.box(x, y, h + 0.162, 0.6, 0.4, 0.035, 'glow', 0.01)
                with s.at(x, y - 0.03, h + 0.215):
                    tick(s, 'paper', 0.42, stand=False)
        for q, k in ((0, 0), (done, 0), (done + 0.2, 1), (13.4, 1), (13.6, 0)):
            s.key(f'done{i}', q, size=k)
    with s.moving('me', (0, 0, 0), shadow=(0.5, 0.5)):
        person(s, 'orange', 1.25)
    path = [(left + w * (i + 0.5), 0.98, 0.26 * (i + 1)) for i in range(7)] + [(2.75, 1.2, 2.17)]
    s.key('me', 0, loc=path[0], size=1)
    for i in range(7):
        t0 = 5.6 + i * 0.66
        (ax, ay, az), (bx, by, bz) = path[i], path[i + 1]
        for k in range(6):
            f = k / 5
            s.key('me', t0 + 0.42 * f, loc=(ax + (bx - ax) * f, ay + (by - ay) * f, az + (bz - az) * f + 1.3 * f * (1 - f)), ease=False)
    s.key('me', 13.4, loc=path[-1], size=1)
    s.key('me', 13.7, loc=path[-1], size=0)
    s.key('me', 13.75, loc=path[0], size=0)
    s.key('me', 14, loc=path[0], size=1)
    # The real app
    laptop(s, -2.55, -1.75, img('lifeos-week.png'), 8, w=2.3, ratio=1.6)
    phone(s, -0.45, -2.1, img('lifeos-phone.png'), -4, ratio=0.5, h=1.3)
    # Progress ring
    import math
    s.rod(2.9, -1.6, 0, 1.12, 0.12, 'graphite', sides=48)
    s.rod(2.9, -1.6, 0.12, 0.42, 0.06, 'black', sides=36, bevel=0.01)
    s.text('%', 2.9, -1.6, 0.185, 0.5, 'cream', depth=0.008)
    for i in range(12):
        a = math.radians(90 - i * 30)
        x, y = 2.9 + 0.78 * math.cos(a), -1.6 + 0.78 * math.sin(a)
        s.box(x, y, 0.12, 0.32, 0.27, 0.05, 'black', 0.01, turn=math.degrees(a))
        name = f'seg{i}'
        with s.moving(name, (x, y, 0.13)):
            s.box(x, y, 0.13, 0.32, 0.27, 0.26, 'glow', 0.02, turn=math.degrees(a))
        t = 5.7 + i * 0.4
        for q, k in ((0, 0), (t, 0), (t + 0.25, 1), (13.4, 1), (13.7, 0)):
            s.key(name, q, size=(1, 1, k) if k else 0)
    tree(s, 4.55, 0.1, 0.9)
    tree(s, 0.75, -2.75, 0.75)
    return s


def swifttrack(img):
    s = Scene('swifttrack')
    s.length, s.marks, s.still = 14, [0, 2.4, 5.0, 9.4], 8.2
    s.base()
    # A shop sends the order
    house(s, -4.15, 1.75, 0, 1.25, 'cream', 'orange')
    s.box(-4.15, 1.08, 0.58, 1.3, 0.34, 0.05, 'rust', 0.012, tilt=16)
    s.text('SHOP', -4.15, 0.8, 0.01, 0.22, 'cream', depth=0.006)
    # The queue: a belt that keeps orders safe
    belt = [(-4.25, -0.55), (0.35, -0.55)]
    s.box(-2.05, -0.55, 0.0, 4.6, 0.9, 0.34, 'graphite', 0.05)
    s.box(-2.05, -0.55, 0.34, 4.5, 0.7, 0.025, 'black', 0)
    for y in (-0.96, -0.14):
        s.box(-2.05, y, 0.34, 4.6, 0.07, 0.09, 'steel', 0.02)
    for i in range(11):
        s.box(-4.2 + i * 0.43, -0.55, 0.363, 0.03, 0.66, 0.006, 'graphite', 0)
    s.text('MESSAGE QUEUE', -2.05, -1.012, 0.17, 0.2, 'cream', stand=True, depth=0.006)
    # The hub that speaks every system's language
    import math
    hexagon = [(1.05 * math.cos(math.radians(a)), 1.05 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    with s.at(1.2, -0.55, 0):
        s.slab(hexagon, 0, 0.5, 'graphite', 0.06)
        s.slab([(x * 0.86, y * 0.86) for x, y in hexagon], 0.5, 0.012, 'glow', 0)
        s.slab([(x * 0.79, y * 0.79) for x, y in hexagon], 0.5, 0.03, 'black', 0)
        s.rod(0, 0, 0.53, 0.36, 0.34, 'orange', sides=6, bevel=0.04)
        s.rod(0, 0, 0.87, 0.2, 0.12, 'lamp', sides=6, bevel=0.01)
    # Three older systems, each with its own kind of plug
    plugs = []
    for i, (x, label, words, side) in enumerate(((-1.2, 'SOAP', 'CUSTOMERS', 4), (1.35, 'REST', 'ROUTES', 32), (3.9, 'TCP', 'WAREHOUSE', 3))):
        with s.at(x, 2.05, 0):
            if i == 0:
                block(s, 0, 0.2, 1.7, 1.1, 4, 'cream', lit=(2, 5, 11, 16))
            elif i == 1:
                s.box(0, 0.2, 0, 1.75, 1.15, 1.05, 'cream', 0.04)
                for k in range(5):
                    s.box(-0.62 + k * 0.31, -0.385, 0.6, 0.19, 0.02, 0.26, 'glass', 0)
                s.rod(0.35, 0.25, 1.05, 0.05, 0.55, 'steel', bevel=0)
                s.rod(0.35, 0.2, 1.46, 0.08, 0.13, 'steel', top=0.34, tilt=38, bevel=0)
            else:
                s.box(0, 0.2, 0, 1.75, 1.2, 0.95, 'sand', 0.03)
                s.slab([(-0.95, -0.46), (0.95, -0.46), (0.95, 0.86), (-0.95, 0.86)], 0.95, 0.1, 'rust', 0.02)
                for k in (-0.42, 0.42):
                    s.box(k, -0.41, 0.0, 0.62, 0.03, 0.62, 'graphite', 0)
                    for r in range(4):
                        s.box(k, -0.425, 0.08 + r * 0.14, 0.62, 0.02, 0.025, 'steel', 0)
            s.text(label, 0, -0.415, (1.36 if i == 0 else 0.22 if i == 1 else 0.79), 0.01, 'ink', stand=True) if False else None
            s.rod(0, -0.62, 0.0, 0.27, 0.2, 'graphite', sides=side, bevel=0.02, turn=45 if side == 4 else 30 if side == 3 else 0)
            s.rod(0, -0.62, 0.2, 0.17, 0.03, 'glow', sides=side, bevel=0, turn=45 if side == 4 else 30 if side == 3 else 0)
        s.text(label, x + (0.62 if i else 0.62), 1.38, 0.006, 0.27, 'cream', depth=0.006)
        start = (1.2 + (x - 1.2) * 0.22, 0.42)
        way = curve([start, (start[0], 0.42 + 0.3 + 0.0 * i), (x, 0.42 + 0.32), (x, 1.36)], 0.22)
        s.ribbon(way, 0.1, 0.0, 0.05, 'steel')
        plugs.append(way)
    # Road, truck and the customer's home
    road = curve([(2.25, -1.85), (5.2, -1.85)], 0.1)
    s.box(2.15, -2.3, 0, 6.1, 1.15, 0.03, 'road', 0)
    for i in range(8):
        s.box(-0.6 + i * 0.78, -2.3, 0.03, 0.4, 0.05, 0.008, 'line', 0)
    house(s, 4.15, -0.75, 0, 1.0, 'cream', 'clay')
    s.box(4.0, -1.45, 0, 0.45, 0.55, 0.02, 'sand', 0)
    phone(s, -3.55, -2.55, img('swifttrack-phone.png'), 6, ratio=0.5, h=1.25)
    tree(s, -4.7, -2.2, 0.8)
    tree(s, -2.1, -2.6, 0.7)

    def parcel(z=0):
        s.box(0, 0, z, 0.42, 0.42, 0.34, 'sand', 0.025)
        s.box(0, 0, z + 0.002, 0.1, 0.428, 0.342, 'orange', 0)

    for i in range(4):
        name = f'parcel{i}'
        with s.moving(name, shadow=(0.6, 0.6)):
            parcel()
        t0 = i * 0.75
        stop = 0.93 - i * 0.2
        s.key(name, 0, loc=(-4.0, -0.55, 0.37), size=0)
        s.key(name, t0 + 0.01, loc=(-4.0, -0.55, 0.37), size=0)
        s.key(name, t0 + 0.25, size=1)
        s.key(name, t0 + 2.2, loc=(-4.1 + 4.4 * stop, -0.55, 0.37), ease=True)
        if i == 0:
            s.key(name, 4.4, loc=(-4.1 + 4.4 * stop, -0.55, 0.37))
            s.key(name, 5.0, loc=(0.75, -0.55, 0.55))
            s.key(name, 5.1, size=1)
            s.key(name, 5.3, loc=(1.2, -0.55, 0.6), size=0)
        else:
            s.key(name, 5.0, loc=(-4.1 + 4.4 * stop, -0.55, 0.37))
            s.key(name, 5.8, loc=(-4.1 + 4.4 * (stop + 0.2), -0.55, 0.37))
            s.key(name, 13.3, size=1)
            s.key(name, 13.7, size=0)
    # One message goes out to all three systems, in three shapes
    for i, way in enumerate(plugs):
        name = f'call{i}'
        with s.moving(name):
            if i == 0:
                s.box(0, 0, 0, 0.24, 0.24, 0.24, 'glow', 0.03)
            elif i == 1:
                s.ball(0, 0, 0, 0.14, 'glow')
            else:
                s.rod(0, 0, 0, 0.17, 0.24, 'glow', sides=3, bevel=0.02)
        t0 = 5.4 + i * 1.1
        s.key(name, 0, size=0)
        s.key(name, t0, size=0)
        s.key(name, t0 + 0.2, size=1)
        s.ride(name, way, t0, t0 + 1.0, 0.08)
        s.key(name, t0 + 1.0, size=1)
        s.key(name, 9.2, size=1)
        s.key(name, 9.4, size=0)
        with s.moving(f'ok{i}', (way[-1][0], 1.45, 0.62)):
            with s.at(way[-1][0], 1.45, 0.55):
                tick(s, 'glow', 0.85)
        for q, k in ((0, 0), (t0 + 1.0, 0), (t0 + 1.25, 1), (13.3, 1), (13.6, 0)):
            s.key(f'ok{i}', q, size=k)
    with s.moving('truck', shadow=(1.75, 0.75)):
        truck(s)
    s.key('truck', 0, loc=(0.1, -2.05, 0.03), size=1)
    s.key('truck', 9.4, loc=(0.1, -2.05, 0.03))
    s.key('truck', 11.3, loc=(3.6, -2.05, 0.03))
    s.key('truck', 13.4, loc=(3.6, -2.05, 0.03), size=1)
    s.key('truck', 13.7, size=0)
    s.key('truck', 13.75, loc=(0.1, -2.05, 0.03), size=0)
    s.key('truck', 14, loc=(0.1, -2.05, 0.03), size=1)
    with s.moving('gift', shadow=(0.6, 0.6)):
        parcel()
    for q, p, k in ((0, (3.55, -2.0, 0.6), 0), (11.4, (3.55, -2.0, 0.6), 0), (11.6, (3.55, -2.0, 0.9), 1), (12.1, (4.0, -1.45, 0.02), 1), (13.4, (4.0, -1.45, 0.02), 1), (13.7, (4.0, -1.45, 0.02), 0)):
        s.key('gift', q, loc=p, size=k)
    with s.moving('home', (4.15, -0.75, 1.15)):
        with s.at(4.15, -0.75, 1.0):
            pin(s)
    for q, z, k in ((0, 1.0, 0), (11.9, 1.4, 0), (12.3, 1.0, 1), (13.4, 1.0, 1), (13.7, 1.0, 0)):
        s.key('home', q, loc=(4.15, -0.75, z), size=k)
    return s


def pathai(img):
    s = Scene('pathai')
    s.length, s.marks, s.still = 14, [0, 3.2, 6.2, 10], 12.6
    s.base()
    # The student, and the skills they can prove
    s.rounded(-3.75, 1.25, 0, 2.3, 2.9, 0.14, 0.2, 'graphite', 0.04)
    with s.at(-4.3, 1.75, 0.14):
        person(s, 'orange', 2.0)
    laptop(s, -0.35, -2.5, img('pathai.png'), 4, w=1.95, ratio=1.6)
    levels = (0.95, 0.6, 1.2, 0.42, 0.8)
    for i, h in enumerate(levels):
        x, y = -3.95 + i * 0.36, 0.5
        s.box(x, y, 0.14, 0.27, 0.3, 0.05, 'black', 0.01)
        name = f'skill{i}'
        with s.moving(name, (x, y, 0.16)):
            s.box(x, y, 0.16, 0.25, 0.28, h, 'glow' if i != 3 else 'steel', 0.025)
        t = 0.4 + i * 0.45
        for q, k in ((0, 0), (t - 0.05, 0), (t, 0.03), (t + 0.7, 1), (13.3, 1), (13.7, 0)):
            s.key(name, q, size=(1, 1, k) if k else 0)
    # Their code: a cube of commits that is read line by line
    s.rounded(-1.15, 1.45, 0, 1.75, 1.75, 0.14, 0.2, 'graphite', 0.04)
    for a in range(5):
        for b in range(5):
            on = (a * 7 + b * 11 + a * b) % 5
            s.box(-1.75 + a * 0.3, 0.85 + b * 0.3, 0.14, 0.25, 0.25, 0.1 + 0.13 * on, ('sand', 'cream', 'steel', 'cream', 'orange')[on], 0.02)
    s.text('GITHUB', -1.15, 0.42, 0.006, 0.24, 'cream', depth=0.006)
    s.text('SKILLS', -3.75, -0.42, 0.006, 0.24, 'cream', depth=0.006)
    with s.moving('scan', (-1.15, 1.45, 0.14)):
        for z in (0.2, 0.45, 0.7, 0.95):
            s.box(-1.15, 1.45, z, 1.7, 0.03, 0.03, 'glow', 0)
        for x in (-2.0, -0.3):
            s.box(x, 1.45, 0.14, 0.08, 0.08, 0.92, 'cream', 0.01)
    for q, y, k in ((0, 0.62, 0), (3.2, 0.62, 0), (3.4, 0.62, 1), (4.5, 2.28, 1), (5.6, 0.62, 1), (5.8, 0.62, 0)):
        s.key('scan', q, loc=(-1.15, y, 0.14), size=k)
    # Careers. Each tower is the match score, built from its six parts in their real sizes.
    parts = (58, 16, 16, 5, 5, 3)
    tone = ('orange', 'cream', 'sand', 'steel', 'clay', 'paper')
    fit = ((0.92, 0.9, 0.95, 1, 1, 1), (0.62, 0.8, 0.7, 1, 0.4, 1), (0.4, 0.5, 0.9, 0.6, 0.4, 1))
    ends = []
    for c, (x, y) in enumerate(((3.85, 1.9), (3.95, -0.1), (3.6, -1.95))):
        s.rounded(x, y, 0, 1.3, 1.3, 0.16, 0.2, 'graphite', 0.04)
        s.rounded(x, y, 0.16, 1.05, 1.05, 0.02, 0.14, 'glow' if c == 0 else 'black', 0)
        s.rounded(x, y, 0.17, 0.97, 0.97, 0.03, 0.12, 'black', 0)
        z = 0.2
        for j, (p, f) in enumerate(zip(parts, fit[c])):
            h = p / 103 * 2.3 * f
            name = f'c{c}{j}'
            with s.moving(name, (x, y, z)):
                s.box(x, y, z, 0.72, 0.72, h - 0.012, tone[j], 0.03)
            t = 6.3 + j * 0.42 + c * 0.12
            for q, up, k in ((0, 1.2, 0), (t, 1.2, 0), (t + 0.06, 1.2, 1), (t + 0.45, 0, 1), (13.3, 0, 1), (13.7, 0, 0)):
                s.key(name, q, loc=(x, y, z + up), size=k)
            z += h
        if c == 0:
            with s.moving('best', (x, y, z + 0.12)):
                with s.at(x, y, z + 0.3):
                    tick(s, 'glow', 1.0)
            for q, k in ((0, 0), (9.2, 0), (9.5, 1), (13.3, 1), (13.6, 0)):
                s.key('best', q, size=k)
        ends.append((x - 0.65, y))
    # Paths. The best one has gaps, which become things to learn.
    fork = (0.6, 0.0)
    s.rod(*fork, 0, 0.34, 0.12, 'cream', sides=32)
    s.rod(*fork, 0.12, 0.2, 0.02, 'glow', sides=32, bevel=0)
    s.ribbon(curve([(-2.55, 0.0), (-1.2, 0.0), (0.3, 0.0)], 0.1), 0.42, 0, 0.05, 'steel')
    for c, (x, y) in enumerate(ends):
        way = curve([fork, (1.5, 0.0), (1.9, y), (x, y)], 0.55)
        for i in range(9):
            px, py, turn = along(way, 0.13 + i * 0.105)
            if c and px < 1.8:
                continue  # the three paths share their first stones
            if c == 0 and i in (3, 5, 6):
                s.box(px, py, 0, 0.27, 0.42, 0.012, 'black', 0, turn=turn)
                name = f'learn{i}'
                with s.moving(name, (px, py, 0.012)):
                    s.box(px, py, 0.012, 0.26, 0.42, 0.075, 'glow', 0.012, turn=turn)
                t = 10 + (0, 0, 0, 0, 0, 0.45, 0.9)[i]
                for q, up, k in ((0, 1.1, 0), (t, 1.1, 0), (t + 0.05, 1.1, 1), (t + 0.4, 0, 1), (13.3, 0, 1), (13.7, 0, 0)):
                    s.key(name, q, loc=(px, py, 0.012 + up), size=k)
            else:
                s.box(px, py, 0, 0.27, 0.42, 0.06, 'cream' if c == 0 else 'steel', 0.012, turn=turn)
        if c == 0:
            walk = way
    with s.moving('me', shadow=(0.5, 0.5)):
        person(s, 'orange', 1.1)
    s.key('me', 0, size=0)
    s.key('me', 11.2, size=0)
    s.key('me', 11.4, size=1)
    s.ride('me', walk, 11.2, 12.9, 0.08)
    s.key('me', 13.3, size=1)
    s.key('me', 13.6, size=0)
    tree(s, 0.9, 2.6, 0.9)
    tree(s, -4.4, -1.6, 0.95)
    tree(s, -3.3, -2.5, 0.75)
    tree(s, 1.9, -2.75, 0.7)
    return s


def nexbus(img):
    s = Scene('nexbus')
    s.length, s.marks, s.still = 14, [0, 3.4, 7, 10.2], 6.2
    s.base()
    # Town road, driven clockwise with traffic on the left
    loop = curve([(-4.45, -2.6), (-4.45, 0.35), (2.3, 0.35), (2.3, -2.6), (-4.45, -2.6)], 0.75)
    loop.append(loop[0]) if loop[0] != loop[-1] else None
    s.ribbon(loop, 0.95, 0, 0.03, 'road')
    for i in range(34):
        x, y, turn = along(loop, i / 34)
        s.box(x, y, 0.03, 0.26, 0.045, 0.006, 'line', 0, turn=turn)
    # The town inside the loop
    s.rounded(-1.08, -1.12, 0, 5.4, 1.75, 0.06, 0.3, 'inlay', 0.02)
    house(s, -3.1, -1.0, 0, 0.85)
    house(s, -1.95, -1.25, 0, 0.7, 'sand', 'rust')
    block(s, -0.75, -0.95, 0.95, 0.8, 3, 'cream', lit=(1, 5))
    house(s, 0.55, -1.15, 0, 0.8, 'cream', 'clay')
    tree(s, -2.5, -1.75, 0.7)
    tree(s, -0.1, -1.75, 0.6)
    tree(s, 1.3, -1.6, 0.8)
    for x, y in ((-2.6, -0.28), (0.6, -0.28)):
        s.rod(x, y, 0, 0.025, 0.62, 'steel', bevel=0, sides=10)
        s.box(x, y - 0.02, 0.5, 0.3, 0.04, 0.22, 'orange', 0.02)
    # The owner's depot, with a fence between two companies
    s.rounded(-1.7, 2.1, 0, 6.6, 2.1, 0.08, 0.2, 'graphite', 0.03)
    for i in range(6):
        s.box(-4.9 + i * 1.27, 2.05, 0.08, 0.04, 1.7, 0.006, 'line', 0)
    for i in range(9):
        s.box(-1.07, 1.2 + i * 0.22, 0.08, 0.05, 0.05, 0.62, 'cream', 0)
    for z in (0.28, 0.55):
        s.box(-1.07, 2.08, z, 0.03, 1.8, 0.04, 'cream', 0)
    for i, x in enumerate((-4.27, -3.0, -1.73)):
        if i:
            with s.at(x, 2.05, 0.08, 90, 0.95):
                bus(s, 'cream', 'orange')
    for x in (-0.46, 0.81):
        with s.at(x, 2.05, 0.08, 90, 0.95):
            bus(s, 'steel', 'graphite')
    # Workshop bay: a bus on a lift, locked until it's safe
    with s.at(-4.27, 2.05, 0.08):
        for y in (-0.5, 0.5):
            s.box(0, y, 0, 0.7, 0.12, 0.3, 'rust', 0.02)
        with s.at(0, 0, 0.3, 90, 0.95):
            bus(s, 'cream', 'orange')
    s.rod(-4.8, 0.98, 0.08, 0.06, 0.42, 'graphite')
    with s.moving('gate', (-4.8, 0.98, 0.46)):
        for i in range(6):
            s.box(-4.7 + i * 0.18, 0.98, 0.42, 0.18, 0.07, 0.09, 'glow' if i % 2 == 0 else 'paper', 0)
    s.gate = True
    for q, z, k in ((0, 1.4, 0), (10.2, 1.4, 0), (10.3, 1.4, 1), (10.8, 0.46, 1), (13.4, 0.46, 1), (13.7, 0.46, 0)):
        s.key('gate', q, loc=(-4.8, 0.98, z), size=k)
    # Buses on the road, each with a live position above it
    for i, (first, band) in enumerate(((0.98, 'orange'), (0.64, 'orange'), (0.3, 'graphite'))):
        name = f'bus{i}'
        with s.moving(name, shadow=(1.5, 0.62)):
            with s.at(size=0.78):
                bus(s, 'cream' if i < 2 else 'steel', band)
        lane = [(x, y) for x, y in loop]
        n = 56
        for j in range(n + 1):
            k = (first + j / n) % 1.0
            x, y, turn = along(lane, k)
            if j and turn < last - 180:
                turn += 360 * round((last - turn) / 360)
            if j and turn > last + 180:
                turn -= 360 * round((turn - last) / 360)
            last = turn
            import math
            a = math.radians(turn)
            s.key(name, 14 * j / n, (x - math.sin(a) * 0.22, y + math.cos(a) * 0.22, 0.03), turn, None, False)
        with s.moving(f'pin{i}'):
            pin(s, 'glow' if i < 2 else 'steel', 1.1)
        for j in range(n + 1):
            k = (first + j / n) % 1.0
            x, y, turn = along(lane, k)
            x, y = x - math.sin(math.radians(turn)) * 0.22, y + math.cos(math.radians(turn)) * 0.22
            t = 14 * j / n
            show = 0 if t < 3.3 else min(1, (t - 3.3) / 0.4) if t < 13.2 else max(0, 1 - (t - 13.2) / 0.4)
            s.key(f'pin{i}', t, (x, y, 0.72 + 0.09 * abs(math.sin(t * 2.4))), None, show * 1.0, False)
    # The owner's dashboard, and how a driver's score is made: 45, 35 and 20
    s.box(3.75, 2.0, 0.42, 2.55, 0.1, 1.62, 'graphite', 0.04, turn=-9)
    s.picture(img('nexbus.png'), 3.742, 1.943, 1.23, 2.4, 1.46, turn=-9, tilt=90)
    for k in (-0.8, 0.8):
        s.box(3.75 + k, 2.03 - k * 0.15, 0, 0.12, 0.12, 0.45, 'graphite', 0.02)
    s.rounded(4.05, -0.9, 0, 1.75, 3.2, 0.12, 0.2, 'graphite', 0.04)
    for i, (y, total) in enumerate(((0.1, 0.92), (-0.9, 0.7), (-1.9, 0.5))):
        with s.at(3.55, y, 0.12):
            person(s, 'orange' if i == 0 else 'steel', 1.25)
        z = 0.12
        for j, (share, m) in enumerate(((0.45, 'glow'), (0.35, 'cream'), (0.2, 'sand'))):
            h = share * total * 1.9 * (1 if j == 0 else 0.92)
            name = f'score{i}{j}'
            with s.moving(name, (4.3, y, z)):
                s.box(4.3, y, z, 0.5, 0.5, h - 0.012, m, 0.025)
            t = 7.1 + j * 0.6 + i * 0.15
            for q, k in ((0, 0), (t - 0.05, 0), (t, 0.02), (t + 0.5, 1), (13.4, 1), (13.7, 0)):
                s.key(name, q, size=(1, 1, k) if k else 0)
            z += h
    return s


def bizflows(img):
    s = Scene('bizflows')
    s.length, s.marks, s.still = 14, [0, 3.2, 6.4, 9.8], 12.4
    s.base()
    # The canvas with its dotted grid
    s.rounded(-1.75, 0, 0, 6.6, 6.0, 0.1, 0.3, 'graphite', 0.04)
    s.rounded(-1.75, 0, 0.1, 6.36, 5.76, 0.012, 0.24, 'inlay', 0)
    for a in range(15):
        for b in range(13):
            s.box(-4.66 + a * 0.416, -2.5 + b * 0.416, 0.112, 0.035, 0.035, 0.004, 'steel', 0)

    def card(x, y, z=0.0):
        s.rounded(x, y, z + 0.13, 1.62, 1.06, 0.17, 0.13, 'cream', 0.03)
        s.rounded(x - 0.4, y, z + 0.3, 0.62, 0.74, 0.03, 0.1, 'orange', 0.01)
        s.box(x + 0.4, y + 0.14, z + 0.3, 0.58, 0.1, 0.012, 'ink', 0)
        s.box(x + 0.32, y - 0.08, z + 0.3, 0.42, 0.065, 0.012, 'sand', 0)
        for side in (-0.81, 0.81):
            s.rod(x + side, y, z + 0.2, 0.085, 0.07, 'paper', sides=20, bevel=0)

    def play(x, y, z):
        with s.at(x, y, z):
            s.slab([(-0.14, -0.2), (0.2, 0), (-0.14, 0.2)], 0, 0.2, 'paper', 0.02)

    def globe(x, y, z):
        s.ball(x, y, z, 0.24, 'paper')
        import math
        for tilt in (0, 60, 120):
            ring = [(x + 0.246 * math.cos(a / 24 * math.tau) * math.cos(math.radians(tilt)), y + 0.246 * math.cos(a / 24 * math.tau) * math.sin(math.radians(tilt)), z + 0.24 + 0.246 * math.sin(a / 24 * math.tau)) for a in range(25)]
            s.tube(ring, 0.014, 'rust', 6)

    def table(x, y, z):
        for r in range(3):
            for c in range(2):
                s.box(x - 0.115 + c * 0.23, y + 0.2 - r * 0.2, z, 0.2, 0.17, 0.13 if r else 0.2, 'paper', 0.015)

    def chart(x, y, z):
        for i, h in enumerate((0.22, 0.42, 0.32, 0.56)):
            s.box(x - 0.2 + i * 0.135, y, z, 0.1, 0.24, h, 'paper', 0.012)

    spots = {'start': (-3.95, 0.1, play), 'get': (-1.85, 0.1, globe), 'table': (0.4, 1.7, table), 'chart': (0.4, -1.65, chart)}
    for i, (name, (x, y, icon)) in enumerate(spots.items()):
        with s.moving(name, (x, y, 0), shadow=(1.9, 1.3)):
            card(x, y)
            icon(x - 0.4, y, 0.33)
        t = 0.3 + i * 0.6
        for q, up, k in ((0, 2.0, 0), (t, 2.0, 0), (t + 0.05, 2.0, 1), (t + 0.6, 0, 1), (13.3, 0, 1), (13.7, 0, 0)):
            s.key(name, q, loc=(x, y, up), size=k)
    # Solid links carry the order of work, dashed ones carry data
    flow = [('start', 'get'), ('get', 'table')]
    data = [('get', 'chart')]
    routes = {}
    for i, (a, b) in enumerate(flow + data):
        (ax, ay, _), (bx, by, _) = spots[a], spots[b]
        ax, bx = ax + 0.81, bx - 0.81
        way = curve([(ax, ay), ((ax + bx) / 2, ay), ((ax + bx) / 2, by), (bx, by)], 0.4) if ay != by else [(ax, ay), (bx, by)]
        routes[(a, b)] = way
        name = f'link{i}'
        with s.moving(name, (0, 0, 0.115)):
            if (a, b) in data:
                for j in range(11):
                    px, py, turn = along(way, 0.045 + j * 0.091)
                    s.box(px, py, 0.115, 0.13, 0.09, 0.05, 'cream', 0.01, turn=turn)
            else:
                s.ribbon(way, 0.1, 0.115, 0.055, 'glow')
        t = 3.4 + i * 0.7
        for q, k in ((0, 0), (t, 0), (t + 0.35, 1), (13.3, 1), (13.6, 0)):
            s.key(name, q, size=(1, 1, k) if k else 0)
    # A link that would run in circles is found and taken out
    with s.moving('loop', (0, 0, 0.115)):
        s.ribbon(curve([(0.75, 1.17), (0.75, -0.55), (-1.85, -0.55), (-1.85, -0.43)], 0.35), 0.1, 0.115, 0.055, 'steel')
    for q, k in ((0, 0), (5.5, 0), (5.8, 1), (8.0, 1), (8.3, 0)):
        s.key('loop', q, size=(1, 1, k) if k else 0)
    with s.moving('wrong', (-0.5, -0.55, 0.3)):
        for turn in (45, -45):
            s.box(-0.5, -0.55, 0.3, 0.62, 0.15, 0.12, 'glow', 0.02, turn=turn)
    for q, k in ((0, 0), (7.1, 0), (7.35, 1.2), (7.5, 1), (8.0, 1), (8.3, 0)):
        s.key('wrong', q, size=k)
    with s.moving('scan', (-4.9, 0, 0.1)):
        for z in (0.2, 0.5, 0.8):
            s.box(-4.9, 0, z, 0.035, 5.7, 0.035, 'glow', 0)
        for y in (-2.9, 2.9):
            s.box(-4.9, y, 0, 0.2, 0.14, 1.2, 'graphite', 0.03)
        s.box(-4.9, 0, 1.12, 0.2, 5.94, 0.13, 'graphite', 0.03)
    for q, x, k in ((0, -4.9, 0), (6.4, -4.9, 0), (6.6, -4.9, 1), (9.2, 1.4, 1), (9.4, 1.4, 0)):
        s.key('scan', q, loc=(x, 0, 0.1), size=k)
    for i, (name, (x, y, _)) in enumerate(spots.items()):
        with s.moving('ok' + name, (x + 0.42, y, 0.4)):
            with s.at(x + 0.42, y + 0.2, 0.52):
                tick(s, 'glow', 0.62)
        t = 9.3 + i * 0.12
        for q, k in ((0, 0), (t, 0), (t + 0.25, 1), (13.3, 1), (13.6, 0)):
            s.key('ok' + name, q, size=k)
    # Work moving through the finished app
    for i, (route, t) in enumerate(((('start', 'get'), 10.4), (('get', 'table'), 11.2), (('get', 'chart'), 11.2))):
        name = f'item{i}'
        with s.moving(name):
            s.ball(0, 0, 0, 0.13, 'glow')
        s.key(name, 0, size=0)
        s.key(name, t, size=0)
        s.key(name, t + 0.1, size=1)
        s.ride(name, routes[route], t, t + 0.8, 0.15)
        s.key(name, t + 0.8, size=1)
        s.key(name, t + 0.9, size=0)
    # Every publish is kept as a locked version, and the newest one runs as an app
    s.rounded(3.5, -1.6, 0, 2.2, 1.9, 0.1, 0.18, 'graphite', 0.04)
    s.text('VERSIONS', 3.5, -2.32, 0.105, 0.22, 'cream', depth=0.006)
    for i in range(3):
        name = f'version{i}'
        z = 0.1 + i * 0.27
        with s.moving(name, (3.5, -1.45, z)):
            s.rounded(3.5, -1.45, z, 1.6, 1.1, 0.23, 0.12, 'cream' if i < 2 else 'orange', 0.03)
            for k in range(3):
                s.box(3.15 + k * 0.35, -1.45, z + 0.23, 0.22, 0.32, 0.012, 'sand' if i < 2 else 'paper', 0)
        if i < 2:
            s.key(name, 0, loc=(3.5, -1.45, z), size=1)
        else:
            for q, up, k in ((0, 1.6, 0), (9.9, 1.6, 0), (9.95, 1.6, 1), (10.5, 0, 1), (13.3, 0, 1), (13.7, 0, 0)):
                s.key(name, q, loc=(3.5, -1.45, z + up), size=k)
    with s.at(3.4, 1.65, 0, -8):
        s.box(0, 0.04, 0.5, 3.0, 0.13, 1.95, 'graphite', 0.05)
        s.box(0, -0.035, 0.57, 2.82, 0.02, 1.79, 'black', 0)
        for k in (-0.9, 0.9):
            s.box(k, 0.06, 0, 0.14, 0.14, 0.52, 'graphite', 0.02)
            s.box(k, 0.0, 0, 0.26, 0.7, 0.06, 'graphite', 0.02)
        s.picture(img('bizflows.png'), 0, -0.05, 1.465, 2.8, 1.75)
    return s


SCENES = {f.__name__: f for f in (bizflows, vatmatch, traffictwin, lifeos, swifttrack, pathai, nexbus)}
