"""Shapes, materials, animation, baking and export shared by every scene in scenes.py. Runs inside Blender."""
import json
import math
import os
import time

import bmesh
import bpy
from mathutils import Matrix, Vector

FPS = 24

# name: (colour, roughness, metal, glow)
PALETTE = {
    'board': ('#39332f', 0.75, 0, 0),
    'inlay': ('#2a2521', 0.7, 0, 0),
    'road': ('#2c2a29', 0.9, 0, 0),
    'line': ('#e9dccb', 0.8, 0, 0),
    'cream': ('#efe2d0', 0.6, 0, 0),
    'paper': ('#fbf3e6', 0.8, 0, 0),
    'sand': ('#c9ad8d', 0.7, 0, 0),
    'clay': ('#9a5f3c', 0.7, 0, 0),
    'wood': ('#7a4f33', 0.6, 0, 0),
    'steel': ('#8d8781', 0.45, 0, 0),
    'graphite': ('#4b4743', 0.5, 0, 0),
    'black': ('#1b1817', 0.4, 0, 0),
    'glass': ('#33424a', 0.2, 0, 0),
    'leaf': ('#5d6b46', 0.8, 0, 0),
    'orange': ('#ff7d1f', 0.5, 0, 0),
    'rust': ('#b9480f', 0.6, 0, 0),
    'ink': ('#4a3a2e', 0.8, 0, 0),
    'glow': ('#ff7d1f', 0.5, 0, 3.4),
    'lamp': ('#ffe0b5', 0.5, 0, 6.0),
    'soft': ('#ffa057', 0.5, 0, 1.5),
}
FONT = os.environ.get('LABEL_FONT', '')


def linear(code):
    out = []
    for i in (1, 3, 5):
        c = int(code[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (*out, 1)


def mat(name):
    m = bpy.data.materials.get(name)
    if m:
        return m
    colour, rough, metal, glow = PALETTE[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = linear(colour)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if glow:
        # Looks exactly this colour itself, but lights the things around it more strongly.
        nodes, links = m.node_tree.nodes, m.node_tree.links
        b.inputs['Base Color'].default_value = (0, 0, 0, 1)
        b.inputs['Specular IOR Level'].default_value = 0
        b.inputs['Emission Color'].default_value = linear(colour)
        ray, mix = nodes.new('ShaderNodeLightPath'), nodes.new('ShaderNodeMapRange')
        mix.inputs['To Min'].default_value, mix.inputs['To Max'].default_value = glow, 1.0
        links.new(ray.outputs['Is Camera Ray'], mix.inputs['Value'])
        links.new(mix.outputs['Result'], b.inputs['Emission Strength'])
    return m


class Scene:
    """Collects parts. Everything is fixed unless it's made inside `with scene.moving(name, pivot)`."""

    def __init__(self, name):
        self.name = name
        self.fixed, self.movers, self.screens, self.shadows = [], {}, [], []
        self._into = self.fixed
        self._at = Matrix()

    # ---- placing
    def moving(self, name, pivot=(0, 0, 0), shadow=None):
        scene = self

        class Group:
            def __enter__(self):
                self.old = scene._into
                scene._into = []

            def __exit__(self, *_):
                parts, scene._into = scene._into, self.old
                scene.movers[name] = {'parts': parts, 'pivot': Vector(pivot), 'shadow': shadow, 'keys': []}
        return Group()

    def at(self, x=0, y=0, z=0, turn=0, size=1):
        scene = self

        class Frame:
            def __enter__(self):
                self.old = scene._at
                scene._at = self.old @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(turn), 4, 'Z') @ Matrix.Scale(size, 4)

            def __exit__(self, *_):
                scene._at = self.old
        return Frame()

    def _add(self, bm, material, bevel=0.0, segments=2, smooth=35, matrix=None):
        if bevel:
            edges = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(28)]
            bmesh.ops.bevel(bm, geom=edges, offset=bevel, segments=segments, affect='EDGES', profile=0.5, clamp_overlap=True)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        mesh = bpy.data.meshes.new('part')
        bm.to_mesh(mesh)
        bm.free()
        for p in mesh.polygons:
            p.use_smooth = True
        mesh.set_sharp_from_angle(angle=math.radians(smooth))
        mesh.materials.append(mat(material))
        o = bpy.data.objects.new('part', mesh)
        o.matrix_world = self._at @ (matrix or Matrix())
        bpy.context.scene.collection.objects.link(o)
        self._into.append(o)
        return o

    # ---- shapes. x, y is the middle of the shape and z is its underside
    def box(self, x, y, z, w, d, h, m='cream', bevel=0.03, turn=0, tilt=0, lean=0):
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Diagonal((w, d, h, 1)))
        place = Matrix.Translation((x, y, z + h / 2)) @ Matrix.Rotation(math.radians(turn), 4, 'Z') @ Matrix.Rotation(math.radians(tilt), 4, 'X') @ Matrix.Rotation(math.radians(lean), 4, 'Y')
        return self._add(bm, m, min(bevel, w * 0.45, d * 0.45, h * 0.45), matrix=place)

    def rod(self, x, y, z, r, h, m='steel', top=None, sides=24, bevel=0.02, tilt=0, lean=0, turn=0):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=sides, radius1=r, radius2=r if top is None else top, depth=h)
        place = Matrix.Translation((x, y, z + h / 2)) @ Matrix.Rotation(math.radians(turn), 4, 'Z') @ Matrix.Rotation(math.radians(tilt), 4, 'X') @ Matrix.Rotation(math.radians(lean), 4, 'Y')
        return self._add(bm, m, min(bevel, r * 0.4, h * 0.4) if bevel else 0, matrix=place)

    def ball(self, x, y, z, r, m='cream', squash=1, detail=3):
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=detail, radius=r, matrix=Matrix.Diagonal((1, 1, squash, 1)))
        return self._add(bm, m, smooth=180, matrix=Matrix.Translation((x, y, z + r * squash)))

    def slab(self, points, z, h, m='board', bevel=0.03):
        """An outline pulled up to height h."""
        bm = bmesh.new()
        face = bm.faces.new([bm.verts.new((x, y, z)) for x, y in points])
        up = bmesh.ops.extrude_face_region(bm, geom=[face])
        bmesh.ops.translate(bm, vec=(0, 0, h), verts=[v for v in up['geom'] if isinstance(v, bmesh.types.BMVert)])
        return self._add(bm, m, bevel)

    def rounded(self, x, y, z, w, d, h, r, m='board', bevel=0.03, turn=0):
        with self.at(x, y, z, turn):
            return self.slab(corners(w, d, r), 0, h, m, bevel)

    def ribbon(self, path, width, z, h, m='road', bevel=0):
        left, right = [], []
        closed = (Vector(path[0]) - Vector(path[-1])).length < 1e-4
        pts = path[:-1] if closed else path
        n = len(pts)
        for i, p in enumerate(pts):
            a = Vector(pts[(i - 1) % n] if closed or i else p)
            b = Vector(pts[(i + 1) % n] if closed or i < n - 1 else p)
            t = (b - a).normalized()
            side = Vector((-t.y, t.x)) * width / 2
            left.append(Vector(p) + side)
            right.append(Vector(p) - side)
        bm = bmesh.new()
        rows = [[bm.verts.new((v.x, v.y, zz)) for v, zz in ((l, z), (l, z + h), (r, z + h), (r, z))] for l, r in zip(left, right)]
        for i in range(n if closed else n - 1):
            a, b = rows[i], rows[(i + 1) % n]
            for k in range(3):
                bm.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
        if not closed:
            bm.faces.new(rows[0])
            bm.faces.new(reversed(rows[-1]))
        return self._add(bm, m, bevel)

    def tube(self, points, r, m='steel', sides=10):
        """A round cable through 3D points."""
        c = bpy.data.curves.new('tube', 'CURVE')
        c.dimensions, c.bevel_depth, c.bevel_resolution, c.use_fill_caps = '3D', r, max(1, sides // 4), True
        s = c.splines.new('POLY')
        s.points.add(len(points) - 1)
        for p, q in zip(s.points, points):
            p.co = (*q, 1)
        o = bpy.data.objects.new('tube', c)
        bpy.context.scene.collection.objects.link(o)
        mesh = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        bpy.data.objects.remove(o)
        bm = bmesh.new()
        bm.from_mesh(mesh)
        return self._add(bm, m, smooth=60)

    def text(self, words, x, y, z, size, m='cream', turn=0, stand=False, depth=0.015, align='CENTER'):
        """Letters lying flat, or standing up and facing the front."""
        c = bpy.data.curves.new('text', 'FONT')
        if FONT:
            c.font = bpy.data.fonts.load(FONT, check_existing=True)
        c.body, c.size, c.extrude, c.align_x, c.align_y, c.resolution_u = words, size, depth, align, 'CENTER', 3
        o = bpy.data.objects.new('text', c)
        bpy.context.scene.collection.objects.link(o)
        mesh = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        bpy.data.objects.remove(o)
        bm = bmesh.new()
        bm.from_mesh(mesh)
        place = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(turn), 4, 'Z')
        if stand:
            place = place @ Matrix.Rotation(math.radians(90), 4, 'X')
        return self._add(bm, m, matrix=place)

    def picture(self, path, x, y, z, w, h, turn=0, tilt=90, glow=0.85, name='screen'):
        """A flat screen that shows an image file. It keeps its own texture, so it stays sharp."""
        bm = bmesh.new()
        vs = [bm.verts.new(v) for v in ((-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0))]
        f = bm.faces.new(vs)
        uv = bm.loops.layers.uv.new('UV')
        for loop, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
            loop[uv].uv = c
        mesh = bpy.data.meshes.new(name)
        bm.to_mesh(mesh)
        bm.free()
        m = bpy.data.materials.new('picture')
        m.use_nodes = True
        nodes, links = m.node_tree.nodes, m.node_tree.links
        b = nodes['Principled BSDF']
        t = nodes.new('ShaderNodeTexImage')
        t.image = bpy.data.images.load(path, check_existing=True)
        links.new(t.outputs['Color'], b.inputs['Base Color'])
        links.new(t.outputs['Color'], b.inputs['Emission Color'])
        b.inputs['Emission Strength'].default_value = glow
        b.inputs['Base Color'].default_value = (0, 0, 0, 1)
        b.inputs['Specular IOR Level'].default_value = 0
        mesh.materials.append(m)
        o = bpy.data.objects.new(name, mesh)
        o.matrix_world = self._at @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(turn), 4, 'Z') @ Matrix.Rotation(math.radians(tilt), 4, 'X')
        bpy.context.scene.collection.objects.link(o)
        self.screens.append(o)
        return o

    # ---- the base every scene stands on
    def base(self, w=10.4, d=6.8):
        self.rounded(0, 0, -0.42, w, d, 0.42, 0.55, 'board', 0.06)
        self.rounded(0, 0, -0.52, w - 0.35, d - 0.35, 0.12, 0.5, 'black', 0.02)
        edge = [(-w / 2 + 0.75, -d / 2 - 0.004), (w / 2 - 0.75, -d / 2 - 0.004)]
        self.box(0, edge[0][1], -0.235, w - 1.5, 0.02, 0.05, 'glow', 0)

    # ---- movement. Times are in seconds
    def key(self, name, t, loc=None, turn=None, size=None, ease=True):
        self.movers[name]['keys'].append((t, loc, turn, size, ease))

    def ride(self, name, path, t0, t1, z=0.0, step=0.125, ease=True, first=0.0, last=1.0, spin=0):
        """Moves along a line of points, facing the way it goes."""
        n = max(2, round((t1 - t0) / step))
        for i in range(n + 1):
            k = i / n
            e = k * k * (3 - 2 * k) if ease else k
            x, y, turn = along(path, first + (last - first) * e)
            self.key(name, t0 + (t1 - t0) * k, (x, y, z), turn + spin, None, False)


def corners(w, d, r, steps=6):
    out = []
    for cx, cy, a in ((w / 2 - r, d / 2 - r, 0), (-w / 2 + r, d / 2 - r, 90), (-w / 2 + r, -d / 2 + r, 180), (w / 2 - r, -d / 2 + r, 270)):
        for i in range(steps + 1):
            t = math.radians(a + 90 * i / steps)
            out.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return out


def curve(points, r=0.6, steps=7):
    """Straight lines between the points, with rounded corners. Repeat the first point at the end for a loop."""
    closed = points[0] == points[-1]
    pts = [Vector(p) for p in (points[:-1] if closed else points)]
    n, out = len(pts), []
    for i, p in enumerate(pts):
        if not closed and i in (0, n - 1):
            out.append((p.x, p.y))
            continue
        a, b = pts[(i - 1) % n], pts[(i + 1) % n]
        u, v = (a - p), (b - p)
        cut = min(r, u.length * 0.48, v.length * 0.48)
        s, e = p + u.normalized() * cut, p + v.normalized() * cut
        for k in range(steps + 1):
            t = k / steps
            q = s * (1 - t) ** 2 + p * 2 * t * (1 - t) + e * t ** 2
            out.append((q.x, q.y))
    if closed:
        out.append(out[0])
    return out


def along(path, k):
    """The place and direction (in degrees, 0 is +x) a share k of the way along a line."""
    seg = [math.dist(a, b) for a, b in zip(path, path[1:])]
    want = max(0.0, min(1.0, k)) * sum(seg)
    for (a, b), l in zip(zip(path, path[1:]), seg):
        if want <= l or (a, b) == (path[-2], path[-1]):
            f = min(1, want / l) if l else 0
            return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        want -= l


# ---------------------------------------------------------------- finishing: light, bake, export
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'OPTIX'
    prefs.get_devices()
    for d in prefs.devices:
        d.use = d.type == 'OPTIX'
    s.cycles.device = 'GPU'
    s.cycles.max_bounces = 6
    s.cycles.sample_clamp_indirect = 4
    s.render.fps = FPS
    s.view_settings.view_transform = 'Khronos PBR Neutral'
    s.view_settings.exposure = 0.0

    world = bpy.data.worlds.new('world')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = linear('#fff3e6')
    world.node_tree.nodes['Background'].inputs[1].default_value = 0.55
    s.world = world
    lamp('key', (-7.5, -6.5, 11), 2300, 3.2, '#fff4e8')
    lamp('rim', (8, 8, 6), 650, 4, '#ffb37d')


def lamp(name, place, watts, size, colour):
    d = bpy.data.lights.new(name, 'AREA')
    d.energy, d.size, d.color = watts, size, linear(colour)[:3]
    o = bpy.data.objects.new(name, d)
    o.location = place
    o.rotation_euler = (Vector((0, 0, 0.3)) - Vector(place)).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.collection.objects.link(o)


def join(parts, name, pivot=Vector()):
    """One mesh from many parts, with its origin at the pivot."""
    bm = bmesh.new()
    materials = []
    for o in parts:
        me = o.data
        me.transform(o.matrix_world)
        m = me.materials[0]
        if m not in materials:
            materials.append(m)
        for p in me.polygons:
            p.material_index = materials.index(m)
        bm.from_mesh(me)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    for m in materials:
        mesh.materials.append(m)
    mesh.transform(Matrix.Translation(-pivot))
    for o in parts:
        bpy.data.objects.remove(o)
    out = bpy.data.objects.new(name, mesh)
    out.location = pivot
    bpy.context.scene.collection.objects.link(out)
    return out


def assemble(s):
    s.body = join(s.fixed, 'fixed')
    for name, m in s.movers.items():
        m['object'] = join(m['parts'], name, m['pivot'])
    bpy.context.view_layer.update()


def reach(s):
    """Every corner of the scene, and of each moving part over the whole time line."""
    points = [v.co.copy() for v in s.body.data.vertices]
    for m in s.movers.values():
        c, box = channels(m), [Vector(p) for p in m['object'].bound_box]
        times = sorted({k[0] for k in m['keys']}) or [0]
        for t in times[::max(1, len(times) // 24)]:
            size = value(c['size'], t) if c['size'] else Vector((1, 1, 1))
            if max(size) < 0.01:
                continue
            place = value(c['loc'], t) if c['loc'] else m['pivot']
            turn = Matrix.Rotation(math.radians(value(c['turn'], t)) if c['turn'] else 0, 4, 'Z')
            points += [place + turn @ Vector((p.x * size.x, p.y * size.y, p.z * size.z)) for p in box]
    return points


def camera(s, width, height, yaw=-0.5, pitch=0.56, margin=1.06):
    d = bpy.data.cameras.new('camera')
    d.sensor_fit, d.angle = 'VERTICAL', math.radians(20)
    o = bpy.data.objects.new('camera', d)
    bpy.context.scene.collection.objects.link(o)
    r = bpy.context.scene.render
    r.resolution_x, r.resolution_y = width, height
    toward = Vector((math.sin(yaw) * math.cos(pitch), -math.cos(yaw) * math.cos(pitch), math.sin(pitch)))
    o.rotation_euler = toward.to_track_quat('Z', 'Y').to_euler()
    bpy.context.scene.camera = o
    bpy.context.view_layer.update()
    pts = [c for v in reach(s) for c in v]
    place, _ = o.camera_fit_coords(bpy.context.evaluated_depsgraph_get(), pts)
    mid = Vector((0, 0, 0.5))
    o.location = place + toward * ((place - mid).length * (margin - 1))


def picture_of(s, path, width=1000, height=700, samples=48):
    r = bpy.context.scene
    camera(s, width, height)
    r.cycles.samples, r.cycles.use_denoising = samples, True
    r.cycles.denoiser = 'OPTIX'
    r.render.film_transparent = True
    r.render.image_settings.file_format = 'PNG'
    r.render.filepath = path
    bpy.ops.render.render(write_still=True)


def channels(m):
    """Splits a mover's keys into one time line each for place, turn and size."""
    out = {'loc': [], 'turn': [], 'size': []}
    for t, loc, turn, size, ease in sorted(m['keys'], key=lambda k: k[0]):
        for what, v in (('loc', loc), ('turn', turn), ('size', size)):
            if v is not None:
                v = Vector(v) if what == 'loc' else Vector((v, v, v)) if what == 'size' and not isinstance(v, tuple) else Vector(v) if what == 'size' else v
                out[what].append((t, v, ease))
    return out


def value(line, t):
    if t <= line[0][0]:
        return line[0][1]
    for (t0, a, _), (t1, b, ease) in zip(line, line[1:]):
        if t <= t1:
            k = (t - t0) / (t1 - t0) if t1 > t0 else 1
            k = k * k * (3 - 2 * k) if ease else k
            return a + (b - a) * k
    return line[-1][1]


def pose(s, t):
    for m in s.movers.values():
        c, o = channels(m), m['object']
        if c['loc']:
            o.location = value(c['loc'], t)
        if c['turn']:
            o.rotation_euler = (0, 0, math.radians(value(c['turn'], t)))
        if c['size']:
            v = value(c['size'], t)
            o.scale = [max(x, 0.0001) for x in v]
            o.hide_render = max(v) < 0.001


def unwrap(objects, margin):
    """Lays every face out flat, all in one picture, after dropping faces that point down and are never seen."""
    for o in objects:
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z < -0.35], context='FACES')
        bm.to_mesh(o.data)
        bm.free()
        # One layout with the same name everywhere, or parts lose theirs when they are joined for baking
        while o.data.uv_layers:
            o.data.uv_layers.remove(o.data.uv_layers[0])
        o.data.uv_layers.new(name='UV')
    select(objects)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=margin, margin_method='FRACTION', area_weight=0.0, correct_aspect=True, scale_to_bounds=False)
    bpy.ops.object.mode_set(mode='OBJECT')


def select(objects):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objects:
        o.hide_set(False)
        o.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]


def bake(objects, name, size, samples, folder):
    """Paints all the light onto one picture, and hands back a plain material that shows it."""
    s, began = bpy.context.scene, time.time()
    image = bpy.data.images.new(name, size, size, float_buffer=True)
    materials = {m for o in objects for m in o.data.materials}
    for m in materials:
        node = m.node_tree.nodes.new('ShaderNodeTexImage')
        node.image = image
        m.node_tree.nodes.active = node
        node.name = 'bake'
    select(objects)
    s.cycles.samples = samples
    s.render.bake.margin = max(2, size // 512)
    bpy.ops.object.bake(type='COMBINED', pass_filter={'DIRECT', 'INDIRECT', 'DIFFUSE', 'EMIT'}, margin=max(2, size // 512), margin_type='EXTEND', use_clear=True)
    for m in materials:
        m.node_tree.nodes.remove(m.node_tree.nodes['bake'])
    path = os.path.join(folder, name + '.png')
    s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGB'
    image.save_render(path, scene=s)
    print('BAKED', name, round(time.time() - began), 's')
    return painted(name, bpy.data.images.load(path))


def painted(name, image=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    if image:
        t = m.node_tree.nodes.new('ShaderNodeTexImage')
        t.image = image
        m.node_tree.links.new(t.outputs['Color'], m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    return m


def sun(name, place, strength, size, colour):
    d = bpy.data.lights.new(name, 'SUN')
    d.energy, d.angle, d.color = strength, size / Vector(place).length, linear(colour)[:3]
    o = bpy.data.objects.new(name, d)
    o.rotation_euler = (Vector((0, 0, 0.3)) - Vector(place)).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.collection.objects.link(o)


def ship(s, out, folder, size=2048, samples=160):
    """Bakes the scene, then writes one compressed file with the shapes, the pictures and the movement."""
    movers = [m['object'] for m in s.movers.values()]
    unwrap([s.body], 0.0012)
    unwrap(movers, 0.003)
    for o in movers:
        o.hide_render = True
    fixed = bake([s.body], s.name + '-fixed', size, samples, folder)

    # Moving parts are baked apart from each other, spread out on a floor under the same light
    s.body.hide_render = True
    for o in list(bpy.context.scene.objects):
        if o.type == 'LIGHT':
            bpy.data.objects.remove(o)
    for o in s.screens:
        o.hide_render = True
    sun('key', (-7.5, -6.5, 11), 3.4, 3.2, '#fff4e8')
    sun('rim', (8, 8, 6), 1.3, 4, '#ffb37d')
    bpy.ops.mesh.primitive_plane_add(size=200)
    floor = bpy.context.object
    floor.data.materials.append(mat('board'))
    copies = []
    for i, o in enumerate(movers):
        low = min(v.co.z for v in o.data.vertices)
        c = bpy.data.objects.new('copy', o.data.copy())
        c.matrix_world = Matrix.Translation(((i % 6) * 7 - 18, (i // 6) * 7 - 18, 0.03 - low))
        bpy.context.scene.collection.objects.link(c)
        copies.append(c)
    bpy.context.view_layer.update()
    select(copies)
    bpy.ops.object.join()
    together = bpy.context.view_layer.objects.active
    moving = bake([together], s.name + '-moving', size // 2, samples, folder)
    bpy.data.objects.remove(floor)
    bpy.data.objects.remove(together)

    for o, m in [(s.body, fixed)] + [(o, moving) for o in movers]:
        o.data.materials.clear()
        o.data.materials.append(m)
        for p in o.data.polygons:
            p.material_index = 0
    shade = painted('shade')
    keep = [s.body] + movers + s.screens
    for name, m in s.movers.items():
        if m['shadow']:
            w, d = m['shadow']
            bm = bmesh.new()
            f = bm.faces.new([bm.verts.new((x * w / 2, y * d / 2, 0)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
            uv = bm.loops.layers.uv.new('UV')
            for loop, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
                loop[uv].uv = c
            mesh = bpy.data.meshes.new('shade')
            bm.to_mesh(mesh)
            bm.free()
            mesh.materials.append(shade)
            o = bpy.data.objects.new('shade', mesh)
            o.parent = m['object']
            low = min(v.co.z for v in m['object'].data.vertices)
            o.location = (0, 0, low + 0.004)
            bpy.context.scene.collection.objects.link(o)
            keep.append(o)

    def flat(line):
        return [[round(t, 3), *([round(c, 3) for c in v] if isinstance(v, Vector) else [round(v, 2)]), 1 if ease else 0] for t, v, ease in line]

    moves = {}
    for name, m in s.movers.items():
        c = channels(m)
        if c['size'] and all(max(v) - min(v) < 1e-6 for _, v, _ in c['size']):
            c['size'] = [(t, v.x, e) for t, v, e in c['size']]
        moves[name] = {k: flat(v) for k, v in c.items() if v}
    s.body['scene'] = json.dumps({'length': s.length, 'marks': s.marks, 'still': s.still, 'moves': moves}, separators=(',', ':'))
    select(keep)
    bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', use_selection=True, export_apply=True, export_yup=True, export_normals=False,
                              export_animations=False, export_extras=True, export_image_format='WEBP', export_image_quality=82,
                              export_meshopt_compression_enable=True)
    print('SHIPPED', s.name, os.path.getsize(out) // 1024, 'KB')
