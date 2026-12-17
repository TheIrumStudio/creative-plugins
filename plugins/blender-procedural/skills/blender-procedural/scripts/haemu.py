"""Haemu 07. Metres, +X toward the bow, Z up."""
from meshkit import (box, post, line, pole, rail, ladder, cable, ball, donut,
                     loft, outline, pts, join, face, mat, finish)
from math import sin, cos, pi
from mathutils import Vector as V


def build():
    for k, h in {'coral': 'c43d21', 'verm': 'ee5228', 'lip': '852a19', 'buoy': 'ff5b11', 'ochre': 'ee991d', 'brass': '995212', 'cream': 'e5e3d8', 'white': 'fffdf6', 'grey': 'a4afaf', 'blue': '2a414c', 'deck': '496262', 'plank': '8f7053', 'dark': '162329', 'rubber': '12171c', 'cargo': '35707b', 'rust': '86432a', 'teal': '156760', 'light': 'fff1bd', 'red': 'ff2011', 'green': '00ff90', 'black': '060c10'}.items():
        mat(k, h)
    mat('steel', '849297', 0.33, 0.6)
    mat('chrome', 'bfcacf', 0.24, 0.65)
    mat('glass', '163245', 0.12, 0.32)

    # Flared bow, broad transom and raised forecastle

    stations = [(-26, 4.54, 3.1), (-25.6, 5.34, 3.1), (-24, 5.9, 3.1), (-21, 6.12, 3.1), (-14, 6.12, 3.1), (-7, 6.12, 3.1), (-4, 6.12, 3.1), (-1, 6.12, 3.1), (3, 6.1, 3.1), (7, 6.06, 3.1), (10, 5.94, 3.12), (13, 5.67, 3.23), (16, 5.15, 3.49), (18, 4.62, 3.7), (20, 3.94, 3.95), (22, 3.12, 4.22), (24, 2.09, 4.53), (26, 0.92, 4.85), (27.35, 0.06, 5.12)]

    def at(x):
        for (a, b, c), (d, e, f) in zip(stations, stations[1:]):
            if x <= d:
                return (b + (e - b) * (x - a) / (d - a), c + (f - c) * (x - a) / (d - a))
        return (0.06, 5.12)

    def shell(z, shrink, offset=0):
        half = []
        for x, w, h in stations:
            t = max(0, (x - 7) / 20.35)
            half.append((x - shrink * 4.55 * t * t + max(0, (-x - 24) / 2) * shrink * 2.3, w * (1 - shrink * (0.29 + 0.36 * t)) + offset, h + z - 3.1 if z > 2.6 else z))
        return [(x, -y, h) for x, y, h in half] + half[::-1]
    prev = None
    for z, f, o, m in [(-3.6, 1.2, 0, 'dark'), (-2.6, 0.8, 0, 'dark'), (-1.2, 0.52, 0, 'lip'), (0.72, 0.24, 0, 'dark'), (0.88, 0.21, 0, 'cream'), (1.5, 0.14, 0, 'coral'), (2.52, 0.04, 0, 'coral'), (3.1, 0, 0, 'coral'), (3.97, 0, 0, 'coral'), (3.99, 0, 0.06, 'lip'), (4.12, 0, 0.06, 'dark')]:
        cur = pts(shell(z, f, o))
        if prev:
            join(prev, cur, m, True)
        else:
            face(cur[::-1], m)
        prev = cur
    inner = pts(shell(4.12, 0, -0.05))
    join(prev, inner, 'dark')
    edge = pts(shell(3.1, 0, -0.05))
    join(inner, edge, 'grey')
    for i in range(1, len(stations)):
        face([edge[i - 1], edge[i], edge[-1 - i], edge[-i]], 'deck')
    finish('01 • Welded hull')
    for s in [-1, 1]:
        for a, b in zip(stations, stations[1:]):
            x, w, z = a
            xx, ww, zz = b
            for height, r, col in [(0.2, 0.095, 'lip'), (0.98, 0.065, 'dark')]:
                pole((x, s * w, z + height), (xx, s * ww, zz + height), r, col, 7)
        for x in [-24, -21, -18, -15, -12, -9, -6, -3, -1, 2, 5, 8, 11, 14, 17, 19, 21, 23, 25]:
            w, z = at(x)
            box(x, s * (w - 0.16), z + 0.46, 0.13, 0.22, 0.92, 'grey')
            if x < 15:
                box(x, s * (w + 0.025), z + 0.54, 0.85, 0.05, 0.25, 'lip', 0.02)
                box(x, s * (w + 0.056), z + 0.54, 0.7, 0.035, 0.15, 'black')
        for x in [-24, -20, -15, -10, -5, -1, 4, 8.5, 12]:
            w, z = at(x)
            pole((x - 0.22, s * (w - 0.16), 1.28), (x + 0.19, s * w, z + 0.84), 0.16, 'rubber', 9)
            for j in [-1, 1]:
                box(x + 0.13, s * (w + 0.08), z + 0.38 + j * 0.27, 0.44, 0.16, 0.07, 'steel')
        for x in [-22, -13, -4]:
            w, z = at(x)
            donut(x, s * (w + 0.15), 2.18, 0.61, 0.215, 'rubber')
            for j in [-1, 1]:
                pole((x + j * 0.43, s * (w + 0.21), 2.61), (x + j * 0.84, s * w, 4.12), 0.036, 'grey')
        for x in [1.4, 2.5, 3.6, 4.7, 5.8, 6.9, 8, 9.1, 10.2, 11.3, 12.4]:
            w, z = at(x)
            pole((x, s * (w - 0.24), 2.33), (x, s * w, 2.33), 0.221, 'steel', 14)
            pole((x, s * w, 2.33), (x, s * (w + 0.02), 2.33), 0.167, 'glass', 14)
        x = 21.8
        w, z = at(x)
        pole((x - 0.3, s * (w - 0.5), 3.62), (x + 0.04, s * (w + 0.1), 3.62), 0.48, 'lip', 14)
        pole((x, s * w, 3.62), (x + 0.08, s * (w + 0.14), 3.62), 0.37, 'dark', 12)
        pole((x + 0.06, s * (w + 0.18), 3.86), (x - 0.25, s * (w + 0.31), 3.1), 0.096, 'steel')
        pole((x - 0.74, s * (w + 0.53), 3.25), (x + 0.21, s * (w + 0.13), 3.02), 0.104, 'steel')
        for x in [-23.5, 14.9, 18.5]:
            w, z = at(x)
            for i in range(10):
                a = 0.86 + i * 0.19
                dy = (0.21 - (a - 0.88) * 0.104) * (0.29 + 0.36 * max(0, (x - 7) / 20.35)) * w
                box(x, s * (w - dy + 0.038), a, 0.26 if i % 2 == 0 else 0.13, 0.08, 0.045, 'cream')
        rail([(x, s * (w - 0.04), z + 1.0) for x, w, z in stations[10:]], 0.78, 'cream', 1.36)
        for x in [-24, 15.5, 20.5]:
            w, z = at(x)
            box(x, s * (w - 1.1), z + 0.18, 1.5, 0.7, 0.32, 'dark')
            for dx in [-0.39, 0.39]:
                post(x + dx, s * (w - 1.1), z + 0.24, 0.58, 0.19, 'steel')
                post(x + dx, s * (w - 1.1), z + 0.81, 0.08, 0.26, 'dark')
    finish('02 • Rubbing strakes and mooring gear')

    # interior, portholes, stacked decks and pilothouse

    def doorway(x, y, z, s):
        box(x, y, z, 1.04, 0.12, 2.08, 'grey', 0.04)
        box(x, y + s * 0.08, z, 0.89, 0.11, 1.95, 'cream', 0.04)
        pole((x, y + s * 0.13, z + 0.36), (x, y + s * 0.17, z + 0.36), 0.225, 'steel', 12)
        pole((x, y + s * 0.17, z + 0.36), (x, y + s * 0.19, z + 0.36), 0.175, 'glass', 12)
        box(x + 0.25, y + s * 0.21, z - 0.08, 0.24, 0.04, 0.06, 'dark')
    for i, (x, z, l, w, dw) in enumerate([(6, 3.1, 13.6, 10.1, 11.85), (6.45, 5.85, 11.3, 8.8, 10.92)]):
        box(x, 0, z + 1.34, l, w, 2.72, 'cream', 0.51)
        box(x, 0, z + 0.16, l + 0.12, w + 0.12, 0.32, 'blue', 0.54)
        box(x, 0, z + 2.63, l + 1.26, dw, 0.28, 'grey', 0.78)
        box(x, 0, z + 2.76, l + 1.3, dw + 0.05, 0.19, 'cream', 0.78)
        box(x, 0, z + 2.86, l + 1.07, dw - 0.16, 0.045, 'deck', 0.66)
        rail(outline(x, 0, z + 2.89, l + 0.98, dw - 0.24, 0.68), 0.96, 'cream', 1.45, True)
        for s in [-1, 1]:
            for j in range(7 - i):
                a = x + l / 2 - 1.28 - j * 1.39
                box(a, s * (w / 2 + 0.036), z + 1.53, 0.93, 0.11, 1.08, 'grey', 0.04)
                box(a, s * (w / 2 + 0.098), z + 1.53, 0.79, 0.063, 0.92, 'glass')
                box(a, s * (w / 2 + 0.16), z + 2.13, 1.09, 0.33, 0.066, 'cream')
            doorway(x - l / 2 + 1.39, s * w / 2, z + 1.16, s)
            for j in range(6):
                a = x - l / 2 + 0.63 + j * (l - 1.26) / 5
                post(a, s * (dw / 2 - 0.26), z + 0.05, 2.5, 0.069, 'cream')
                pole((a, s * (w / 2), z + 1.9), (a, s * (dw / 2 - 0.2), z + 2.53), 0.083, 'grey', 6)
            for j in range(8):
                box(x - l / 2 + 2.78, s * (w / 2 + 0.1), z + 0.66 + j * 0.127, 0.85, 0.06, 0.065, 'steel')
            donut(x + l / 2 - 1.7, s * dw / 2, z + 3.38, 0.356, 0.092, 'buoy')
            for j in [-1, 1]:
                box(x + l / 2 - 1.7 + j * 0.35, s * dw / 2, z + 3.38, 0.14, 0.2, 0.13, 'white')
        for j in range(-3, 4):
            box(x + l / 2 + 0.058, j * 1.08, z + 1.5, 0.14, 0.86, 0.91, 'blue')
            box(x + l / 2 + 0.137, j * 1.08, z + 1.5, 0.025, 0.71, 0.76, 'glass')
        ladder(x - l / 2 - 0.84, 1.7, z + 0.01, 2.91)

    # wraparound sloped windows

    loft([outline(7.54, 0, 8.67, 7.92, 9.45, 1.1), outline(7.54, 0, 9.54, 7.92, 9.45, 1.1)], 'cream')
    a = outline(7.54, 0, 9.54, 8.04, 9.59, 1.12)
    b = outline(7.54, 0, 11.27, 8.97, 10.4, 1.43)
    loft([a, b], 'glass')
    for j in range(8):
        aa, bb = (V(a[j - 1]), V(a[j]))
        cc, dd = (V(b[j - 1]), V(b[j]))
        count = round((aa - bb).length / 1.25)
        for i in range(count):
            p = aa.lerp(bb, i / count)
            q = cc.lerp(dd, i / count)
            pole(p, q, 0.094 if i == 0 else 0.057, 'cream', 6)
            if j == 3:
                u = aa.lerp(bb, (i + 0.55) / count)
                pole(u + V((0.05, 0, 0)), u + V((0.45, 0.28, 1.37)), 0.026, 'rubber', 5)
    box(7.55, 0, 9.53, 8.16, 9.79, 0.16, 'verm', 1.15)
    box(7.55, 0, 11.29, 9.54, 11.07, 0.22, 'blue', 1.51)
    box(7.55, 0, 11.53, 9.66, 11.2, 0.42, 'verm', 1.55)
    box(7.55, 0, 11.79, 9.72, 11.27, 0.12, 'white', 1.55)
    box(7.55, 0, 11.87, 9.37, 10.96, 0.06, 'deck', 1.5)
    rail(outline(7.55, 0, 11.91, 9.19, 10.74, 1.55), 0.8, 'cream', 1.55, True)
    for s in [-1, 1]:
        box(7.8, s * 5.39, 12.1, 1.68, 0.42, 0.53, 'dark')
        box(7.8, s * 5.61, 12.14, 0.71, 0.1, 0.27, 'green' if s > 0 else 'red')
        for x in [4.96, 9.95]:
            box(x, s * 5.68, 11.54, 0.63, 0.17, 0.21, 'light')
        box(1.73, s * 3.06, 8.03, 2.8, 1.96, 4.38, 'blue', 0.32)
        box(1.73, s * 3.06, 10.34, 2.92, 2.07, 0.63, 'verm', 0.32)
        for x in [1.18, 2.28]:
            post(x, s * 3.06, 10.64, 2, 0.44, 'steel', 12)
            post(x, s * 3.06, 12.18, 0.65, 0.47, 'dark', 12)
            post(x, s * 3.06, 12.83, 0.012, 0.37, 'black', 12)
        for j in range(9):
            box(1.8, s * 4.06, 8.36 + j * 0.14, 1.81, 0.1, 0.072, 'steel')
    finish('03 • Wheelhouse and accommodation')

    # antenna tree and searchlights

    for s in [-1, 1]:
        x, y = (6.29, s * 3.14)
        post(x, y, 11.9, 0.96, 0.46, 'cream', 12, 0.32)
        post(x, y, 12.8, 0.19, 0.77, 'grey')
        ball(x, y, 13.44, 0.79, 'white', h=1.12, n=20)
        for a, b, h in [(10.46, 2.92, 1.08), (4.14, 3.28, 1.36)]:
            post(a, s * b, 11.92, h, 0.09)
            pole((a - 0.33, s * b, 11.96 + h), (a + 0.41, s * b, 12.07 + h), 0.31, 'grey', 14)
            pole((a + 0.41, s * b, 12.07 + h), (a + 0.48, s * b, 12.08 + h), 0.265, 'light', 14)
        for i in range(3):
            x = 6.88 + 0.37 * i
            y = 4.62 * s
            post(x, y, 11.9, 1.2, 0.07)
            post(x, y, 13.1, 3.1 - 0.68 * i, 0.024, 'dark', 6)
        pole((4.16, s * 1.34, 11.88), (5.1, s * 0.39, 16.48), 0.18, 'cream', 8, 0.09)
        cable((5, s * 0.99, 18.14), (-12.4, s * 4.2, 8.19), 1.8, 0.021)
        cable((5.08, s * 0.6, 17.53), (11.35, s * 3.85, 11.96), 0.22)
    x = 5.1
    post(x, 0, 11.9, 6.85, 0.52, 'cream', 10, 0.165)
    post(x, 0, 18.75, 3.03, 0.11, 'blue', 9, 0.055)
    post(x, 0, 21.78, 0.21, 0.109, 'red')
    post(x, 0, 21.99, 1.06, 0.025, 'steel')
    ladder(x - 0.46, 0, 12.3, 5.9, 0.37)
    for j, (z, r) in enumerate([(14.71, 2.48), (16.54, 2.06), (18.2, 1.41), (19.72, 0.91)]):
        box(x, 0, z, 0.34, 2 * r, 0.16, 'cream' if j < 2 else 'blue')
        for s in [-1, 1]:
            pole((x, 0, z - 0.92), (x, s * r * 0.89, z), 0.052, 'grey')
            post(x, s * r, z, 0.3, 0.11, 'grey')
            post(x, s * r, z + 0.3, 0.16, 0.11, 'red' if s < 0 else 'green')
            post(x, s * r * 0.81, z, 0.79 + j * 0.18, 0.027, 'blue', 5)
        if j < 2:
            box(x + 0.74, 0, z, 1.28, 1.24, 0.17, 'grey')
            post(x + 1.11, 0, z, 0.53, 0.25)
            box(x + 1.11, 0, z + 0.55, 0.22, 3.31 - j * 0.52, 0.29, 'white')
            box(x + 1.23, 0, z + 0.56, 0.04, 1.23, 0.19, 'blue')
    post(21.62, 0, 4.12, 5.14, 0.16, 'cream', 10, 0.073)
    post(21.62, 0, 9.26, 0.28, 0.119, 'light')
    for s in [-1, 1]:
        pole((20.4, s * 1.6, 4.1), (21.62, 0, 7.18), 0.058, 'grey')
        cable((21.62, 0, 8.72), (26.78, 0, 6.03), 0.12, 0.019)
        cable((21.62, 0, 8.72), (16, s * 4.8, 4.4), 0.24)
    for y in [-1.32, 1.32]:
        box(17.56, y, 3.99, 1.96, 1.42, 0.72, 'blue', 0.18)
        post(17.56, y, 4.35, 0.69, 0.53, 'steel', 14)
        post(17.56, y, 5.04, 0.1, 0.59, 'dark', 14)
        line([(17.56, y, 4.84), (19.5, y, 4.4), (21.5, y * 1.43, 4.64)], 0.124, 'dark')
    finish('04 • Navigation and communications')

    # science deck, trawl winches and container lab

    for j in range(25):
        box(-13.4, (j - 12) * 0.4, 3.15, 22.7, 0.384, 0.105, 'plank')
    for y in [-4.65, -2.2, 2.2, 4.65]:
        box(-13.42, y, 3.23, 22.8, 0.17, 0.1, 'steel')

    def container(x, y, z, m):
        box(x, y, z + 1.26, 5.96, 2.32, 2.5, m, 0.06)
        for s in [-1, 1]:
            for k in range(22):
                box(x - 2.74 + k * 0.26, y + s * 1.17, z + 1.27, 0.105, 0.093, 2.31, m, 0.025)
            for j in [-1, 1]:
                box(x + j * 2.94, y + s * 1.18, z + 1.28, 0.14, 0.15, 2.57, 'grey')
                box(x + j * 3, y + s * 0.59, z + 1.26, 0.095, 1.13, 2.25, m)
                for k in (0.23, 0.95):
                    post(x + j * 3.08, y + s * k, z + 0.24, 2.12, 0.028, 'chrome', 6)
            for a in [0.14, 2.46]:
                box(x, y + s * 1.19, z + a, 6, 0.14, 0.16, m)
        for i in range(16):
            box(x - 2.71 + i * 0.36, y, z + 2.52, 0.2, 2.23, 0.055, m)
    container(-14.51, 2.81, 3.23, 'cargo')
    container(-14.51, -0.12, 3.23, 'grey')
    for s in [-1, 1]:
        post(-12.4, s * 4.2, 3.18, 5.26, 0.107, 'cream')
        box(-12.4, s * 4.2, 8.42, 0.66, 0.3, 0.44, 'blue')
        box(-12.4, s * 4.37, 8.42, 0.55, 0.065, 0.32, 'light')
        for i in range(3):
            x = -4.24 - i * 1.88
            y = s * 4.48
            box(x, y, 3.91, 1.51, 1.12, 1.38, 'grey', 0.12)
            pole((x - 0.73, y, 4.82), (x + 0.73, y, 4.82), 0.52, 'cream', 12)
            for j in [-1, 1]:
                ball(x + j * 0.73, y, 4.82, 0.52, 'white', n=10, w=1, h=1)
                pole((x + j * 0.42, y, 4.82), (x + j * 0.42 + 0.09, y, 4.82), 0.55, 'blue', 12)
        y = s * 2.89
        x = -20.68
        box(x, y, 3.53, 3.38, 3.05, 0.56, 'blue')
        for j in [-1, 1]:
            box(x, y + j * 1.24, 4.26, 1.3, 0.35, 1.6, 'steel')
            pole((x, y + j * 0.91, 4.92), (x, y + j * 1.13, 4.92), 1.24, 'ochre', 18)
        pole((x, y - 1, 4.92), (x, y + 1, 4.92), 0.84, 'rubber', 16)
        for j in range(12):
            pole((x, y - 0.91 + j * 0.15, 4.92), (x, y - 0.83 + j * 0.15, 4.92), 0.882, 'steel', 16)
        box(-23.83, s * 4.36, 4.09, 2, 1.1, 1.93, 'blue', 0.11)
        pole((-24.31, s * 4.36, 4.94), (-25.22, s * 4.36, 8.22), 0.276, 'ochre', 8, 0.19)
        pole((-22.07, s * 4.36, 3.25), (-24.88, s * 4.36, 7.21), 0.131, 'steel')
        pole((-22.07, s * 4.36, 3.25), (-23.83, s * 4.36, 5.72), 0.186, 'ochre')
    box(-25.19, 0, 8.26, 0.47, 9.21, 0.47, 'ochre')
    for y in [-2.65, 0, 2.65]:
        pole((-25.18, y - 0.24, 8.08), (-25.18, y + 0.24, 8.08), 0.41, 'blue', 12)
        cable((-25.18, y, 8.44), (-20.68, y, 5.73), 0.15, 0.052)
    finish('05 • Aft gantry and oceanographic equipment')

    # hydraulic crane

    x = -6.5
    y = 0.41
    post(x, y, 3.2, 2.69, 1.27, 'blue', 20, 1.01)
    for z, h, r, m in [(5.82, 0.29, 1.43, 'steel'), (6.11, 0.21, 1.41, 'dark'), (6.32, 1.15, 1.28, 'ochre')]:
        post(x, y, z, h, r, m, 20)
    box(x + 0.2, y, 7.47, 3.05, 2.57, 1.19, 'ochre', 0.27)
    box(x + 1.31, y, 8.38, 0.89, 2.31, 0.91, 'brass')
    box(x + 0.1, y + 1.06, 8.42, 1.58, 1.21, 1.89, 'ochre', 0.13)
    box(x + 0.1, y + 1.06, 8.67, 1.66, 1.28, 1.14, 'glass', 0.11)
    box(x + 0.1, y + 1.06, 9.32, 1.82, 1.4, 0.17, 'cream')
    for s in [-1, 1]:
        a = y + s * 0.48
        pole((x - 0.2, a, 8.1), (-15.21, a, 13.95), 0.52, 'ochre', 6, 0.29)
        pole((-15.21, a, 13.95), (-18.4, a, 15.91), 0.281, 'steel', 6, 0.21)
        pole((x - 1.14, a, 6.89), (-12.91, a, 12.03), 0.146, 'chrome', 10)
        pole((x - 1.14, a, 6.89), (-10.64, a, 10.18), 0.236, 'brass', 10)
        pole((x + 0.71, a, 7.69), (x + 0.12, a, 11.18), 0.132, 'ochre')
        cable((x + 0.12, a, 11.18), (-18.41, a, 16.11), 0.26, 0.049)
        cable((x + 0.12, a, 11.18), (x + 1.55, a, 7.82), 0.13, 0.042)
        cable((-18.4, a, 15.86), (-18.42, y, 10.08), 0.07, 0.029)
    pole((-18.42, y - 0.77, 15.94), (-18.42, y + 0.77, 15.94), 0.37, 'ochre')
    pole((x + 0.12, y - 0.61, 11.18), (x + 0.12, y + 0.61, 11.18), 0.26, 'steel')
    box(-18.42, y, 9.97, 0.56, 0.59, 0.81, 'ochre', 0.12)
    donut(-18.42, y, 9.4, 0.25, 0.078, 'dark')
    ladder(x + 1.28, y, 3.26, 3.42)
    rail(outline(x, y, 6.39, 3.54, 3.72, 0.52), 0.99, 'ochre', 1.6, True)
    box(x, y, 6.34, 3.65, 3.82, 0.18, 'ochre', 0.53)
    finish('06 • Research crane')

    # Raised vinyl lettering with custom vector glyphs, projected onto the curved hull

    glyphs = {'H': [(0, 0, 0, 1), (1, 0, 1, 1), (0, 0.5, 1, 0.5)], 'A': [(0, 0, 0.39, 1), (0.39, 1, 0.61, 1), (0.61, 1, 1, 0), (0.18, 0.39, 0.82, 0.39)], 'E': [(0, 0, 0, 1), (0, 1, 1, 1), (0, 0.5, 0.83, 0.5), (0, 0, 1, 0)], 'M': [(0, 0, 0, 1), (0, 1, 0.5, 0.43), (0.5, 0.43, 1, 1), (1, 1, 1, 0)], 'U': [(0, 1, 0, 0.16), (0, 0.16, 0.18, 0), (0.18, 0, 0.82, 0), (0.82, 0, 1, 0.16), (1, 0.16, 1, 1)], '0': [(0, 0.14, 0, 0.86), (0, 0.86, 0.18, 1), (0.18, 1, 0.82, 1), (0.82, 1, 1, 0.86), (1, 0.86, 1, 0.14), (1, 0.14, 0.82, 0), (0.82, 0, 0.18, 0), (0.18, 0, 0, 0.14)], '7': [(0, 1, 1, 1), (1, 1, 0.28, 0)]}
    for s in [-1, 1]:
        for word, center, H, z in [('HAEMU', 17.24, 0.93, 2.97), ('07', -18, 1.21, 1.58)]:
            for i, ch in enumerate(word):

                def proj(u, v):
                    x = center - s * (i - (len(word) - 1) / 2 + (u - 0.5) * 0.695) * H * 0.883
                    h = z + v * H
                    w, a = at(x)
                    shrink = 0.04 * max(0, min(1, (a - h) / (a - 2.52))) + 0.1 * max(0, 2.52 - h) / 1.02
                    return (x, s * (w + 0.062 - shrink * w * (0.29 + 0.36 * max(0, (x - 7) / 20.35))), h)
                for u, v, U, W in glyphs[ch]:
                    pole(proj(u, v), proj(U, W), H * 0.075, 'white', 6)
    finish('07 • Hull lettering')

    # Service doors, ventilators, utility pipework, lifeboat and navigation gear

    for x, z in [(-0.8, 3.1), (0.8, 5.85)]:
        for y in [-2.98, 0.04, 3.13]:
            box(x - 0.065, y, z + 1.22, 0.14, 1.07, 2.21, 'steel')
            box(x - 0.16, y, z + 1.22, 0.09, 0.94, 2.06, 'cream')
            pole((x - 0.19, y, z + 1.6), (x - 0.234, y, z + 1.6), 0.256, 'blue', 16)
            pole((x - 0.232, y, z + 1.6), (x - 0.25, y, z + 1.6), 0.203, 'glass', 16)
            box(x - 0.28, y + 0.29, z + 1.1, 0.07, 0.22, 0.056, 'steel')
            box(x - 0.276, y, z + 2.34, 0.49, 0.72, 0.073, 'grey')
            box(x - 0.276, y, z + 2.27, 0.18, 0.44, 0.073, 'light')
            for a in [-0.71, 0.71]:
                post(x - 0.11, y + a, z + 0.08, 2.36, 0.047, 'grey')
        for y in [-1.5, 1.5]:
            box(x - 0.068, y, z + 1.14, 0.14, 0.98, 1.68, 'blue')
            for j in range(11):
                box(x - 0.18, y, z + 0.45 + j * 0.135, 0.13, 0.95, 0.054, 'grey')
    for s in [-1, 1]:
        for j in range(2):
            x = -1.82 + j * 0.27
            y = s * 4.32
            post(x, y, 3.23, 3.47, 0.085, 'grey')
            pole((x, y, 6.69), (x + 0.45, y, 6.69), 0.089, 'grey')
            box(x, y, 4.32, 0.24, 0.23, 0.15, 'verm')
        for j in range(7):
            x = 11.95
            y = s * (0.16 + 0.45 * j)
            pole((x, y, 8.97), (x + 0.14, y, 8.97), 0.12, 'blue')
        for j in range(6):
            a = -23.21 + j * 3.68
            box(a, s * 6.125, 3.19, 1.64, 0.089, 0.29, 'dark', 0.034)
            for q in [-1, 1]:
                box(a + 0.59 * q, s * 6.18, 3.19, 0.079, 0.03, 0.28, 'coral')
        for x in [-9.68, -4.17, 6.82, 13.28]:
            w, z = at(x)
            box(x, s * (w + 0.069), z + 0.1, 0.85, 0.074, 0.185, 'cream')
            for j in [-1, 0, 1]:
                box(x + j * 0.26, s * (w + 0.111), z + 0.1, 0.128, 0.018, 0.19, 'verm')
        rail([(-24, s * 5.72, 4.11), (-18, s * 5.89, 4.11), (-10.4, s * 5.89, 4.11)], 0.78, 'steel')
        for x in [-16.2, -13.17]:
            box(x, s * 5.71, 4.39, 0.16, 0.35, 0.79, 'grey')
        for x in [4.95, 6.25, 7.55, 8.85, 10.15]:
            box(x, s * 4.64, 8.99, 0.7, 0.23, 0.18, 'grey')
            box(x, s * 4.77, 8.99, 0.57, 0.16, 0.11, 'light')
        for x in [5.09, 6.34, 7.59, 8.84, 10.09]:
            pole((x - 0.146, s * 4.955, 9.56), (x + 0.18, s * 5.252, 10.97), 0.025, 'black', 5)
            pole((x - 0.13, s * 4.97, 9.67), (x - 0.35, s * 5.058, 10.01), 0.029, 'steel', 5)
        for x in [9.68, 10.18]:
            pole((x, s * 1.85, 11.9), (x, s * 1.85, 12.49), 0.059, 'chrome')
            pole((x - 0.3, s * 1.85, 12.45), (x + 0.45, s * 1.85, 12.45), 0.088, 'white', 9, 0.213)
            pole((x + 0.451, s * 1.85, 12.45), (x + 0.47, s * 1.85, 12.45), 0.188, 'dark')
        for y in [0.81, 1.69, 2.57]:
            box(13.39, s * y, 4.15, 0.78, 0.14, 1.88, 'grey')
            pole((13.31, s * y, 4.55), (14.04, s * y, 3.29), 0.08, 'cream')
        for j in range(4):
            pole((14.15, s * (1.47 + 0.21 * j), 3.29), (16.64, s * (1.47 + 0.21 * j), 3.68), 0.062, 'dark')
        for y in [2.45, 3.26]:
            post(-23.81, s * y, 3.26, 0.77, 0.18, 'steel')
            post(-23.81, s * y, 4.03, 0.08, 0.26, 'blue')

    # Fast rescue craft cradle and outboard

    for x in [-16.55, -12.73]:
        box(x, -3.49, 3.78, 0.27, 2.81, 1.19, 'dark')
        post(x, -2.06, 3.25, 3.07, 0.13, 'cream')
        pole((x, -2.06, 6.32), (x, -3.64, 6.91), 0.126, 'cream')
        pole((x, -3.64, 6.91), (x, -3.64, 5.12), 0.026, 'rubber')
    loft([outline(-14.58, -3.61, 4.04, 4.86, 0.93, 0.41), outline(-14.58, -3.61, 4.67, 5.63, 2.04, 0.68)], 'buoy')
    for s in [-1, 1]:
        line([(-17.51, -3.62 + s * 0.93, 4.78), (-12.88, -3.62 + s * 0.93, 4.78), (-11.78, -3.62, 4.92)], 0.28, 'buoy', 10)
        for j in range(5):
            x = -17.3 + j * 0.94
            pole((x, -3.62 + s * 0.93, 4.78), (x + 0.089, -3.62 + s * 0.93, 4.78), 0.295, 'dark', 10)
    box(-14.09, -3.6, 5.09, 0.8, 0.86, 0.87, 'white', 0.06)
    box(-14.09, -3.6, 5.62, 0.79, 0.83, 0.33, 'glass', 0.06)
    box(-17.61, -3.6, 4.91, 0.75, 0.72, 0.86, 'dark', 0.15)
    finish('08 • Auxiliary systems and rescue launch')
