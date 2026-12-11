"""Shared clay puppet + set helpers for the Kordovan brand film (builds on claylib, MIT).
Units ~ metres on a tabletop model. Every shot script imports this."""
import bpy, sys, os, math, random
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *

M = {}


def materials():
    if M:
        return M
    M['wood'] = clay('wood', (0.20, 0.10, 0.05), rough=0.55, sss=0.05, bump=0.5, thumb=0.3, scale=0.4)
    M['wall'] = clay('wall', (0.13, 0.08, 0.055), rough=0.7, sss=0.05, bump=0.3, thumb=0.2, scale=0.5)
    M['plaster'] = clay('plaster', (0.55, 0.47, 0.38), rough=0.75, sss=0.06, bump=0.35, thumb=0.2, scale=0.5)
    M['ground'] = clay('ground', (0.16, 0.12, 0.09), rough=0.8, sss=0.04, bump=0.5, thumb=0.3, scale=0.6)
    M['cognac'] = clay('cognac', (0.42, 0.19, 0.06), rough=0.4, sss=0.05, bump=0.25, thumb=0.15, scale=0.3, coat=0.35)
    M['dark'] = clay('dark_leather', (0.10, 0.05, 0.03), rough=0.45, sss=0.05, bump=0.2, scale=0.3, coat=0.25)
    M['black'] = clay('black_leather', (0.03, 0.03, 0.035), rough=0.45, sss=0.03, bump=0.3, scale=0.3, coat=0.2)
    M['cream'] = clay('cream', (0.93, 0.88, 0.76), rough=0.6, sss=0.08, bump=0.1)
    M['skin'] = clay('skin', (0.62, 0.38, 0.27), rough=0.6, sss=0.12, bump=0.4, thumb=0.3, scale=0.2)
    M['skin2'] = clay('skin2', (0.50, 0.30, 0.20), rough=0.6, sss=0.12, bump=0.4, thumb=0.3, scale=0.2)
    M['blue'] = clay('blue', (0.08, 0.17, 0.32), rough=0.65, sss=0.08, bump=0.45, thumb=0.35, scale=0.2)
    M['green'] = clay('green', (0.12, 0.25, 0.16), rough=0.65, sss=0.08, bump=0.45, thumb=0.35, scale=0.2)
    M['red'] = clay('red', (0.40, 0.10, 0.08), rough=0.65, sss=0.08, bump=0.45, thumb=0.35, scale=0.2)
    M['grey'] = clay('hair_grey', (0.55, 0.55, 0.57), rough=0.6, sss=0.06, bump=0.6, thumb=0.4, scale=0.15)
    M['darkhair'] = clay('hair_dark', (0.04, 0.03, 0.03), rough=0.6, sss=0.04, bump=0.6, thumb=0.4, scale=0.15)
    M['pink'] = clay('pink', (0.85, 0.40, 0.38), rough=0.7, sss=0.1)
    M['mouth'] = clay('mouth', (0.35, 0.08, 0.08), rough=0.6, sss=0.05)
    M['metal'] = clay('metal', (0.75, 0.75, 0.78), rough=0.25, sss=0.0, bump=0.02)
    M['brass'] = clay('brass', (0.70, 0.50, 0.15), rough=0.3, sss=0.0, bump=0.02)
    M['glow'] = emissive('glow', (1.0, 0.62, 0.28), 14.0)
    M['window'] = emissive('window', (1.0, 0.70, 0.35), 5.0)
    M['eye'] = glossy_black()
    return M


def arc_curve(name, cx, cy, cz, half_w, sag, depth, mat, par, bevel=0.0009):
    cd = bpy.data.curves.new(name, 'CURVE')
    cd.dimensions = '3D'
    cd.bevel_depth = bevel
    cd.bevel_resolution = 3
    cd.use_fill_caps = True
    sp = cd.splines.new('NURBS')
    pts = [(cx + (t - 0.5) * 2 * half_w, cy + depth * abs(t - 0.5), cz + sag * math.sin(math.pi * t)) for t in [i / 8 for i in range(9)]]
    sp.points.add(len(pts) - 1)
    for pt, co in zip(sp.points, pts):
        pt.co = (*co, 1)
    sp.use_endpoint_u = True
    ob = bpy.data.objects.new(name, cd)
    bpy.context.collection.objects.link(ob)
    ob.data.materials.append(mat)
    ob.parent = par
    return ob


def aim(ob, p0, p1, r):
    d = p1 - p0
    ob.location = (p0 + p1) / 2
    ob.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    ob.scale = (r, r, d.length / 2 + r * 0.6)


class Person:
    """Clay person. loc = ground point. standing=True adds legs (height ~0.30), else seated torso from z=0."""

    def __init__(self, name, loc, shirt='blue', hair='grey', skin='skin', apron=None, standing=True, scale=1.0, bald=False, kid=False):
        m = materials()
        self.name, self.standing, self.kid = name, standing, kid
        s = scale * (0.62 if kid else 1.0)
        self.s = s
        up = 0.085 if standing else 0.0
        self.up = up
        self.root = empty(f'{name}_root', loc)
        self.root.scale = (s, s, s)
        R = self.root

        def sp(n, r, l, sc, mat, lump=0.0):
            o = sphere(f'{name}_{n}', r, l, scale=sc, mat=mat, segs=40, rings=20, lumpy=lump)
            o.parent = R
            return o

        sp('torso', 1.0, (0, 0, 0.065 + up), (0.052, 0.032, 0.062), m[shirt], 0.02)
        if apron:
            ap = rounded_box(f'{name}_apron', (0.058, 0.010, 0.060), (0, -0.026, 0.030 + up), bevel=0.005, mat=m[apron], lumpy=0.0015)
            ap.parent = R
        self.head = empty(f'{name}_head', (0, 0, 0.135 + up), R)
        h = sphere(f'{name}_h', 1.0, (0, 0, 0), scale=(0.034, 0.032, 0.036), mat=m[skin], segs=40, rings=20, lumpy=0.015)
        h.parent = self.head
        if not bald:
            hr = sphere(f'{name}_hair', 1.0, (0, 0.004, 0.015), scale=(0.037, 0.033, 0.030), mat=m[hair], segs=40, rings=20, lumpy=0.03)
            hr.parent = self.head
        n = sphere(f'{name}_nose', 1.0, (0, -0.031, -0.004), scale=(0.0075, 0.007, 0.0085), mat=m[skin], segs=20, rings=10, lumpy=0.01)
        n.parent = self.head
        for side in (-1, 1):
            e = sphere(f'{name}_ear{side}', 1.0, (side * 0.034, 0, -0.002), scale=(0.005, 0.0055, 0.0095), mat=m[skin], segs=20, rings=10)
            e.parent = self.head
            c = sphere(f'{name}_ch{side}', 1.0, (side * 0.017, -0.027, -0.012), scale=(0.0065, 0.003, 0.0045), mat=m['pink'], segs=14, rings=8, lumpy=0)
            c.parent = self.head
            b = sphere(f'{name}_br{side}', 1.0, (side * 0.0125, -0.0295, 0.0135), scale=(0.0085, 0.0028, 0.0028), mat=m[hair], segs=14, rings=8, lumpy=0)
            b.parent = self.head
        self.ES = (0.0038, 0.0026, 0.0048)
        self.open, self.shut, self.happy = [], [], []
        for side in (-1, 1):
            e = sphere(f'{name}_eye{side}', 1.0, (side * 0.0125, -0.0295, 0.0035), scale=self.ES, mat=m['eye'], segs=20, rings=10, lumpy=0)
            e.parent = self.head
            self.open.append(e)
            self.shut.append(arc_curve(f'{name}_lid{side}', side * 0.0125, -0.0302, 0.0030, 0.0042, -0.0014, 0.0008, m['eye'], self.head))
            self.happy.append(arc_curve(f'{name}_hap{side}', side * 0.0125, -0.0302, 0.0030, 0.0046, 0.0030, 0.0008, m['eye'], self.head, 0.0011))
        self.m_flat = arc_curve(f'{name}_mf', 0, -0.0300, -0.0165, 0.0075, -0.0004, 0.0012, m['mouth'], self.head, 0.0010)
        self.m_smile = arc_curve(f'{name}_ms', 0, -0.0300, -0.0150, 0.0095, -0.0060, 0.0014, m['mouth'], self.head, 0.0012)
        self.SH = [Vector((-0.056, 0.0, 0.090 + up)), Vector((0.056, 0.0, 0.090 + up))]
        self.upper = [sphere(f'{name}_up{i}', 1.0, (0, 0, 0), scale=(0.011,) * 3, mat=m[shirt], segs=20, rings=10, lumpy=0.01) for i in range(2)]
        self.fore = [sphere(f'{name}_fo{i}', 1.0, (0, 0, 0), scale=(0.0095,) * 3, mat=m[shirt], segs=20, rings=10, lumpy=0.01) for i in range(2)]
        self.hands = [sphere(f'{name}_ha{i}', 0.0105, (0, 0, 0), scale=(1, 0.9, 0.8), mat=m[skin], segs=20, rings=10, lumpy=0.004) for i in range(2)]
        for o in self.upper + self.fore + self.hands:
            o.parent = None
        self.legs = []
        if standing:
            for i, side in enumerate((-1, 1)):
                lg = sphere(f'{name}_leg{i}', 1.0, (0, 0, 0), scale=(0.011, 0.011, 0.011), mat=m['dark'], segs=20, rings=10, lumpy=0.01)
                ft = sphere(f'{name}_ft{i}', 1.0, (0, 0, 0), scale=(0.012, 0.018, 0.006), mat=m['black'], segs=20, rings=10, lumpy=0.005)
                self.legs.append((lg, ft, side))

    # world-space helpers (person root may be scaled/rotated; arms are keyed in world space)
    def world(self, p):
        return self.root.matrix_world @ Vector(p)

    def key_pose(self, f, hands=(None, None), head=(0, 0, 0), blink=False, happy=False, loc=None, rot=None, walk=0.0, sway=0.0):
        R = self.root
        if loc is not None:
            R.location = loc
        if rot is not None:
            R.rotation_euler = rot
        R.keyframe_insert('location', frame=f)
        R.keyframe_insert('rotation_euler', frame=f)
        R.keyframe_insert('scale', frame=f)
        self.head.rotation_euler = head
        self.head.keyframe_insert('rotation_euler', frame=f)
        bpy.context.view_layer.update()
        for i in range(2):
            sh = self.world(self.SH[i])
            hp = hands[i]
            if hp is None:
                hp = self.world(self.SH[i] + Vector((0.02 * (-1 if i == 0 else 1), -0.012, -0.075 + 0.003 * math.sin(f * 0.5 + i))))
            else:
                hp = Vector(hp)
            outward = self.root.matrix_world.to_3x3() @ Vector(((-1 if i == 0 else 1) * 0.028, -0.01, -0.035))
            elbow = (sh + hp) / 2 + outward
            aim(self.upper[i], sh, elbow, 0.011 * self.s)
            aim(self.fore[i], elbow, hp, 0.0095 * self.s)
            for o in (self.upper[i], self.fore[i]):
                o.keyframe_insert('location', frame=f)
                o.keyframe_insert('rotation_euler', frame=f)
                o.keyframe_insert('scale', frame=f)
            self.hands[i].location = hp
            self.hands[i].scale = (self.s,) * 3
            self.hands[i].keyframe_insert('location', frame=f)
            self.hands[i].keyframe_insert('scale', frame=f)
        for lg, ft, side in self.legs:
            hip = self.world((side * 0.022, 0, 0.088))
            step = walk * (1 if (side > 0) == (int(f / 3) % 2 == 0) else -1)
            foot = self.world((side * 0.022, -0.004 - 0.016 * step, 0.004 + (0.006 if step > 0 else 0)))
            aim(lg, hip, foot + Vector((0, 0, 0.006 * self.s)), 0.011 * self.s)
            ft.location = foot + self.root.matrix_world.to_3x3() @ Vector((0, -0.008, 0))
            ft.rotation_euler = self.root.rotation_euler
            ft.scale = (0.012 * self.s, 0.018 * self.s, 0.006 * self.s)
            for o in (lg, ft):
                o.keyframe_insert('location', frame=f)
                o.keyframe_insert('rotation_euler', frame=f)
                o.keyframe_insert('scale', frame=f)
        K = (1e-5,) * 3
        for e in self.open:
            key(e, f, scale=self.ES if not (blink or happy) else K)
        for e in self.shut:
            key(e, f, scale=(1, 1, 1) if (blink and not happy) else (1e-4,) * 3)
        for e in self.happy:
            key(e, f, scale=(1, 1, 1) if happy else (1e-4,) * 3)
        key(self.m_flat, f, scale=(1, 1, 1) if not happy else (1e-4,) * 3)
        key(self.m_smile, f, scale=(1, 1, 1) if happy else (1e-4,) * 3)


def wallet_model(name, loc, w=0.080, d=0.052, h=0.009, mat='cognac', logo=True, stitches=True):
    m = materials()
    root = empty(name, loc)
    rounded_box(f'{name}_b', (w, d, h), (0, 0, 0), bevel=0.0022, mat=m[mat], lumpy=0.0004).parent = root
    rounded_box(f'{name}_f', (w - 0.002, d - 0.002, 0.003), (0, 0, h / 2 + 0.0008), bevel=0.0012, mat=m['dark' if mat == 'cognac' else 'black'], lumpy=0.0003).parent = root
    return root


def horse_emboss(parent, loc, size=0.022, mat=None):
    """Embossed horse mark: the real logo PNG as a displacement-ish decal (a thin plane with the logo as alpha) in dark clay."""
    path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'ops', 'marketing', 'video', 'film_assets', 'kordovan_horse_logo.png'))
    bpy.ops.mesh.primitive_plane_add(size=size, location=loc)
    pl = bpy.context.active_object
    pl.name = 'horse_logo'
    mt = bpy.data.materials.new('horse_mat')
    mt.use_nodes = True
    nt = mt.node_tree
    N, L = nt.nodes, nt.links
    p = N['Principled BSDF']
    tex = N.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(path)
    tex.image.colorspace_settings.name = 'Non-Color'
    inv = N.new('ShaderNodeInvert')
    L.new(tex.outputs['Color'], inv.inputs['Color'])
    bump = N.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.8
    bump.inputs['Distance'].default_value = 0.0006
    L.new(inv.outputs['Color'], bump.inputs['Height'])
    L.new(bump.outputs['Normal'], p.inputs['Normal'])
    p.inputs['Base Color'].default_value = (0.04, 0.03, 0.03, 1)
    p.inputs['Roughness'].default_value = 0.4
    # transparent where logo is white (outside the mark)
    mix = N.new('ShaderNodeMixShader')
    tr = N.new('ShaderNodeBsdfTransparent')
    L.new(tex.outputs['Color'], mix.inputs['Fac'])  # white (1) -> transparent shader
    L.new(p.outputs['BSDF'], mix.inputs[1])
    L.new(tr.outputs['BSDF'], mix.inputs[2])
    L.new(mix.outputs['Shader'], N['Material Output'].inputs['Surface'])
    pl.data.materials.append(mt)
    pl.parent = parent
    return pl


def room(width=0.9, height=0.4, wall_mat='wall', floor_mat='ground', depth=0.5):
    m = materials()
    rounded_box('floor', (width, depth, 0.02), (0, 0, -0.06), bevel=0.003, mat=m[floor_mat], lumpy=0.001)
    rounded_box('backwall', (width, 0.02, height), (0, depth / 2, height / 2), bevel=0.003, mat=m[wall_mat], lumpy=0.001)


def standard_lights(key_e=8, fill_e=1.6, rim_e=4, warm=(1.0, 0.82, 0.62), target=(0, 0.0, 0.08), dist=1.0, energy_scale=None):
    es = energy_scale if energy_scale is not None else dist * dist
    k = area_light('key', (-0.30 * dist, -0.40 * dist, 0.42 * dist), target, key_e * es, 0.35 * dist, warm)
    fl = area_light('fill', (0.40 * dist, -0.35 * dist, 0.20 * dist), target, fill_e * es, 0.6 * dist, (0.9, 0.78, 0.65))
    rm = area_light('rim', (-0.10 * dist, 0.45 * dist, 0.35 * dist), target, rim_e * es, 0.4 * dist, (1.0, 0.70, 0.45))
    for o in (k, fl, rm):
        o.visible_camera = False
    return k, fl, rm


def finish(boil, sc, OPTS):
    constant_interp()
    run(sc, OPTS)


def kodo(name, loc, scale=1.0):
    """Clay KODO smart wallet (black elastic band + leather panel + horse emboss + blank cards + snap tab). Upright, front faces -Y."""
    m = materials()
    R = empty(name, loc)
    R.scale = (scale,) * 3
    rounded_box(f'{name}_band', (0.078, 0.014, 0.046), (0, 0, 0.023), bevel=0.004, mat=m['black'], lumpy=0.0006).parent = R
    pan = rounded_box(f'{name}_panel', (0.050, 0.004, 0.044), (0, -0.0085, 0.023), bevel=0.0016, mat=m['black'], lumpy=0.0004)
    pan.parent = R
    for i, (mt, h, dz) in enumerate((('dark', 0.034, 0.064), ('cognac', 0.030, 0.058), ('cream', 0.026, 0.052))):
        rounded_box(f'{name}_card{i}', (0.058, 0.0016, h), (0, 0.0015 - i * 0.0004, dz), bevel=0.0006, mat=m[mt], lumpy=0.0002).parent = R
    tab = rounded_box(f'{name}_tab', (0.016, 0.0022, 0.016), (0, 0.0012, 0.084), bevel=0.0008, mat=m['black'], lumpy=0.0002)
    tab.parent = R
    b = cylinder(f'{name}_snap', 0.0036, 0.0016, (0, -0.0002, 0.084), mat=m['brass'], rot=(math.pi / 2, 0, 0))
    b.parent = R
    lg = horse_emboss(R, (0, -0.0112, 0.027), size=0.026)
    lg.rotation_euler = (math.pi / 2, 0, 0)
    return R


def table(x=0.0, y=0.0, w=0.46, d=0.20, z=-0.015):
    m = materials()
    return rounded_box('table', (w, d, 0.03), (x, y, z), bevel=0.004, mat=m['wood'], lumpy=0.0008)


def lamp_prop(x=0.22, y=0.08, energy=1.4):
    m = materials()
    cylinder('lamp_stem', 0.004, 0.18, (x, y, 0.09), mat=m['metal'])
    sphere('lamp_bulb', 0.018, (x, y - 0.05, 0.19), scale=(1, 1, 0.9), mat=m['glow'], segs=24, rings=12)
    cylinder('lamp_base', 0.02, 0.006, (x, y, 0.003), mat=m['metal'])
    return point_light('lamp', (x, y - 0.05, 0.19), energy, radius=0.012, color=(1.0, 0.58, 0.26))


def window(x, z, w=0.10, h=0.12, y=0.14, glow=5.0):
    m = materials()
    em = emissive('winglow', (1.0, 0.70, 0.35), glow)
    rounded_box('win_glass', (w, 0.006, h), (x, y - 0.012, z), bevel=0.001, mat=em)
    for dx in (-w / 2 - 0.004, w / 2 + 0.004):
        rounded_box('win_frame_v', (0.008, 0.01, h + 0.016), (x + dx, y - 0.014, z), bevel=0.001, mat=m['wood'])
    for dz in (-h / 2 - 0.004, h / 2 + 0.004, 0):
        rounded_box('win_frame_h', (w + 0.016, 0.01, 0.006), (x, y - 0.014, z + dz), bevel=0.001, mat=m['wood'])
    rounded_box('win_frame_v2', (0.006, 0.01, h), (x, y - 0.014, z), bevel=0.001, mat=m['wood'])
