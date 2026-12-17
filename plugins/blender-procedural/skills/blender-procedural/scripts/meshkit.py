"""Mesh buffers for one build. finish() creates a named Blender object."""
import bpy
import math
from math import sin, cos, pi
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
from math import sqrt
C = bpy.context.collection
mats = {}

def mat(name, h, r=0.55, metal=0.05):
    m = bpy.data.materials.new(name)
    col = tuple((((int(h[i:i + 2], 16) / 255 + 0.055) / 1.055) ** 2.4 for i in (0, 2, 4))) + (1,)
    m.diffuse_color = col
    m.roughness = r
    m.metallic = metal
    m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = col
    b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = r
    mats[name] = m
vs = []
fs = []
ms = []
sm = []
meshes = []

def finish(name):
    if not fs:
        return
    me = bpy.data.meshes.new(name)
    me.from_pydata(vs, [], fs)
    used = list(dict.fromkeys(ms))
    for k in used:
        me.materials.append(mats[k])
    for p, k, s in zip(me.polygons, ms, sm):
        p.material_index = used.index(k)
        p.use_smooth = s
    if me.validate():
        raise ValueError(f'Invalid geometry in {name}')
    me.update()
    ob = bpy.data.objects.new(name, me)
    C.objects.link(ob)
    meshes.append(me)
    vs.clear()
    fs.clear()
    ms.clear()
    sm.clear()

def pts(ps):
    n = len(vs)
    vs.extend((tuple(p) for p in ps))
    return list(range(n, len(vs)))

def face(f, m, s=False):
    fs.append(tuple(f))
    ms.append(m)
    sm.append(s)

def join(a, b, m, s=False, closed=True):
    for i in range(0 if closed else 1, len(a)):
        face([a[i - 1], a[i], b[i], b[i - 1]], m, s)

def loft(layers, m, s=False, caps=True):
    if len(layers) < 2 or len(layers[0]) < 3 or len(set(map(len, layers))) != 1:
        raise ValueError('Loft requires at least two rings with equal point counts (minimum three)')
    rings = [pts(p) for p in layers]
    if caps:
        face(rings[0][::-1], m)
        face(rings[-1], m)
    for a, b in zip(rings, rings[1:]):
        join(a, b, m, s)

def outline(x, y, z, l, w, c=0):
    a = l / 2
    b = w / 2
    c = min(c, a * 0.99, b * 0.99)
    xy = [(-a, -b), (a, -b), (a, b), (-a, b)] if not c else [(-a + c, -b), (a - c, -b), (a, -b + c), (a, b - c), (a - c, b), (-a + c, b), (-a, b - c), (-a, -b + c)]
    return [(x + u, y + v, z) for u, v in xy]

def box(x, y, z, l, w, h, m, c=0):
    loft([outline(x, y, z + d * h / 2, l, w, c) for d in (-1, 1)], m)

def pole(a, b, r, m='cream', n=8, r2=None, caps=True):
    a, b = (V(a), V(b))
    d = (b - a).normalized()
    if d.length < 0.001:
        return
    v = d.orthogonal().normalized()
    w = d.cross(v)
    dirs = [v * cos(i * 2 * pi / n) + w * sin(i * 2 * pi / n) for i in range(n)]
    loft([[a + t * r for t in dirs], [b + t * (r if r2 is None else r2) for t in dirs]], m, True, caps)

def post(x, y, z, h, r, m='cream', n=10, r2=None):
    pole((x, y, z), (x, y, z + h), r, m, n, r2)

def line(points, r, m='cream', n=6, loop=False):
    for a, b in zip(points, points[1:] + (points[:1] if loop else [])):
        pole(a, b, r, m, n, caps=False)

def ball(x, y, z, r, m, w=1, h=1, n=12):
    layers = []
    for j in range(7):
        a = (j / 6 - 0.5) * 3.08
        layers.append([(x + r * cos(a) * cos(2 * pi * i / n), y + w * r * cos(a) * sin(2 * pi * i / n), z + h * r * sin(a)) for i in range(n)])
    loft(layers, m, True)

def donut(x, y, z, R, r, m, axis=1, n=24):
    rings = []
    for j in range(n):
        a = j * 2 * pi / n
        ring = []
        for i in range(8):
            b = i * pi / 4
            q = R + r * cos(b)
            u, v, t = (cos(a) * q, sin(a) * q, r * sin(b))
            ring.append([(x + t, y + u, z + v), (x + v, y + t, z + u), (x + u, y + v, z + t)][axis])
        rings.append(pts(ring))
    for j in range(n):
        join(rings[j], rings[j - 1], m, True)

def rail(points, h=1.04, m='cream', step=1.7, closed=False):
    for a, b in zip(points, points[1:] + (points[:1] if closed else [])):
        a = V(a)
        b = V(b)
        count = math.ceil((b - a).length / step)
        for j in range(count):
            x, y, z = a.lerp(b, j / count)
            post(x, y, z, h, 0.037, m, 6)
        for t in [0.38, 0.68, 1]:
            d = V((0, 0, h * t))
            pole(a + d, b + d, 0.034 if t == 1 else 0.022, m, 6, caps=False)
    if not closed:
        post(*points[-1], h, 0.037, m, 6)

def ladder(x, y, z, h, w=0.52):
    for s in (-1, 1):
        post(x, y + s * w / 2, z, h + 0.55, 0.032, 'chrome', 6)
    for j in range(int(h / 0.29) + 1):
        pole((x, y - w / 2, z + j * 0.29), (x, y + w / 2, z + j * 0.29), 0.022, 'grey', 6)

def cable(a, b, sag, r=0.021, m='rubber'):
    line([V(a).lerp(V(b), i / 10) - V((0, 0, sag * sin(pi * i / 10))) for i in range(11)], r, m, 5)

def occlude(distance):
    print('Calculating local occlusion', sum((len(m.vertices) for m in meshes)), flush=True)
    pv = []
    pf = []
    for me in meshes:
        start = len(pv)
        pv.extend((v.co.copy() for v in me.vertices))
        pf.extend(([start + i for i in p.vertices] for p in me.polygons))
    tree = BVHTree.FromPolygons(pv, pf)
    directions = []
    for i in range(20):
        u = (i + 0.5) * 0.1 - 1
        r = sqrt(1 - u * u)
        directions.append(V((r * sin(i * 2.4), r * cos(i * 2.4), u)))
    for me in meshes:
        attr = me.color_attributes.new(name='Occlusion', type='FLOAT_COLOR', domain='POINT')
        for v in me.vertices:
            o = v.co + v.normal * distance * 0.0106
            bad = 0
            tot = 0
            for d in directions:
                w = d.dot(v.normal)
                if w < -0.06:
                    continue
                w = 0.55 + 0.45 * w
                tot += w
                dist = tree.ray_cast(o, d, distance)[3]
                if dist is not None:
                    bad += w * (1 - dist / distance)
            k = max(0.24, 1 - 1.06 * bad / max(1, tot))
            attr.data[v.index].color = (k, k, k, 1)
        me.color_attributes.active_color = attr
        print(me.name, len(me.polygons), flush=True)
