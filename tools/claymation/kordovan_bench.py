"""KORDOVAN sample: a clay craftsman hand-stitches a leather wallet, lifts it to camera, smiles.
Built on claylib from angrypenguinpng/blender-claymation-skill (MIT).
python3 kordovan_bench.py -- [--still F] [--range A B] [--res W H] [--samples N] [--out DIR]
10 s = 120 frames at 12 fps (on twos -> 24 fps in encode).
"""
import bpy, sys, os, math, random
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *

OPTS = cli('kordovan_bench')
rnd = random.Random(7)

reset()
sc = setup_render(res=OPTS['res'], samples=OPTS['samples'], frames=120)
world((0.10, 0.06, 0.04), 0.18)

# ------------------------------------------------------------------ materials
wood = clay('wood', (0.20, 0.10, 0.05), rough=0.55, sss=0.05, bump=0.5, thumb=0.3, scale=0.4)
wall = clay('wall', (0.11, 0.07, 0.05), rough=0.7, sss=0.05, bump=0.3, thumb=0.2, scale=0.5)
cognac = clay('cognac', (0.42, 0.19, 0.06), rough=0.4, sss=0.05, bump=0.25, thumb=0.15, scale=0.3, coat=0.35)
dark_leather = clay('dark_leather', (0.18, 0.09, 0.05), rough=0.45, sss=0.05, bump=0.2, scale=0.3, coat=0.25)
cream = clay('cream', (0.93, 0.88, 0.76), rough=0.6, sss=0.08, bump=0.1)
skin = clay('skin', (0.62, 0.38, 0.27), rough=0.6, sss=0.12, bump=0.4, thumb=0.3, scale=0.2)
shirt = clay('shirt', (0.08, 0.17, 0.32), rough=0.65, sss=0.08, bump=0.45, thumb=0.35, scale=0.2)
hair = clay('hair', (0.62, 0.62, 0.64), rough=0.6, sss=0.06, bump=0.6, thumb=0.4, scale=0.15)
pink = clay('pink', (0.85, 0.40, 0.38), rough=0.7, sss=0.1)
mouth_m = clay('mouth', (0.35, 0.08, 0.08), rough=0.6, sss=0.05)
metal = clay('metal', (0.75, 0.75, 0.78), rough=0.25, sss=0.0, bump=0.02)
lamp_m = emissive('lamp_glow', (1.0, 0.62, 0.28), 14.0)
eye_black = glossy_black()

# ------------------------------------------------------------------ set
rounded_box('table', (0.46, 0.20, 0.03), (0, 0.0, -0.015), bevel=0.004, mat=wood, lumpy=0.0008)
rounded_box('backwall', (0.9, 0.02, 0.4), (0, 0.16, 0.14), bevel=0.003, mat=wall, lumpy=0.001)
rounded_box('shelf', (0.30, 0.05, 0.008), (-0.20, 0.14, 0.17), bevel=0.002, mat=wood)
for i, (c, w) in enumerate([(cognac, 0.05), (dark_leather, 0.045), (cognac, 0.04)]):
    rounded_box(f'hide{i}', (w, 0.03, 0.012), (-0.28 + i * 0.065, 0.14, 0.18), bevel=0.002, mat=c, lumpy=0.001)
# spool + tools on the table
cylinder('spool', 0.008, 0.016, (0.17, -0.02, 0.008), mat=cream)
cylinder('spool_top', 0.011, 0.002, (0.17, -0.02, 0.017), mat=wood)
cylinder('spool_bot', 0.011, 0.002, (0.17, -0.02, 0.000), mat=wood)
rounded_box('offcut1', (0.05, 0.035, 0.004), (-0.17, -0.04, 0.002), bevel=0.001, mat=dark_leather, rot=(0, 0, 0.4))
rounded_box('offcut2', (0.04, 0.03, 0.004), (-0.14, -0.065, 0.006), bevel=0.001, mat=cognac, rot=(0, 0, -0.3))
# lamp
cylinder('lamp_stem', 0.004, 0.18, (0.22, 0.08, 0.09), mat=metal)
sphere('lamp_bulb', 0.018, (0.22, 0.03, 0.19), scale=(1, 1, 0.9), mat=lamp_m, segs=24, rings=12)
cylinder('lamp_base', 0.02, 0.006, (0.22, 0.08, 0.003), mat=metal)

# ------------------------------------------------------------------ craftsman
root = empty('c_root', (0, 0.06, 0))
sphere('torso', 1.0, (0, 0, 0.065), scale=(0.052, 0.032, 0.062), mat=shirt, segs=48, rings=24, lumpy=0.02).parent = root
apron = rounded_box('apron', (0.058, 0.010, 0.060), (0, -0.026, 0.030), bevel=0.005, mat=cognac, lumpy=0.0015)
apron.parent = root
rounded_box('apron_pocket', (0.026, 0.005, 0.016), (0, -0.033, 0.026), bevel=0.003, mat=dark_leather).parent = root
head = empty('c_head', (0, 0, 0.135), root)
sphere('head_s', 1.0, (0, 0, 0.0), scale=(0.034, 0.032, 0.036), mat=skin, segs=48, rings=24, lumpy=0.015).parent = head
sphere('hair_s', 1.0, (0, 0.004, 0.015), scale=(0.037, 0.033, 0.030), mat=hair, segs=48, rings=24, lumpy=0.03).parent = head
sphere('nose', 1.0, (0, -0.031, -0.004), scale=(0.0075, 0.007, 0.0085), mat=skin, segs=24, rings=12, lumpy=0.01).parent = head
for side in (-1, 1):
    sphere(f'ear{side}', 1.0, (side * 0.034, 0.0, -0.002), scale=(0.005, 0.0055, 0.0095), mat=skin, segs=24, rings=12).parent = head
    sphere(f'cheek{side}', 1.0, (side * 0.017, -0.027, -0.012), scale=(0.0065, 0.003, 0.0045), mat=pink, segs=16, rings=8, lumpy=0).parent = head
    sphere(f'brow{side}', 1.0, (side * 0.0125, -0.0295, 0.0135), scale=(0.0085, 0.0028, 0.0028), mat=hair, segs=16, rings=8, lumpy=0).parent = head
EYE_S = (0.0038, 0.0026, 0.0048)
eyes_open, eyes_shut, eyes_happy = [], [], []
for side in (-1, 1):
    e = sphere(f'eye{side}', 1.0, (side * 0.0125, -0.0295, 0.0035), scale=EYE_S, mat=eye_black, segs=24, rings=12, lumpy=0)
    e.parent = head
    eyes_open.append(e)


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


for side in (-1, 1):
    eyes_shut.append(arc_curve(f'lid{side}', side * 0.0125, -0.0302, 0.0030, 0.0042, -0.0014, 0.0008, eye_black, head))
    eyes_happy.append(arc_curve(f'happy{side}', side * 0.0125, -0.0302, 0.0030, 0.0046, 0.0030, 0.0008, eye_black, head, 0.0011))
mouth_flat = arc_curve('mouth_flat', 0, -0.0300, -0.0165, 0.0075, -0.0004, 0.0012, mouth_m, head, 0.0010)
mouth_smile = arc_curve('mouth_smile', 0, -0.0300, -0.0150, 0.0095, -0.0060, 0.0014, mouth_m, head, 0.0012)

# arms: two stretched spheres per arm (upper + fore), re-aimed each frame
def limb(name, mat, r):
    return sphere(name, 1.0, (0, 0, 0), scale=(r, r, r), mat=mat, segs=24, rings=12, lumpy=0.01)


def aim(ob, p0, p1, r):
    d = p1 - p0
    L = d.length
    ob.location = (p0 + p1) / 2
    ob.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    ob.scale = (r, r, L / 2 + r * 0.6)


SH = [Vector((-0.056, 0.058, 0.090)), Vector((0.056, 0.058, 0.090))]
upper = [limb('upperL', shirt, 0.011), limb('upperR', shirt, 0.011)]
fore = [limb('foreL', shirt, 0.0095), limb('foreR', shirt, 0.0095)]
hands = [sphere('handL', 0.0105, (0, 0, 0), scale=(1, 0.9, 0.8), mat=skin, segs=24, rings=12, lumpy=0.004),
         sphere('handR', 0.0105, (0, 0, 0), scale=(1, 0.9, 0.8), mat=skin, segs=24, rings=12, lumpy=0.004)]
needle = cylinder('needle', 0.0007, 0.028, (0, 0, 0), mat=metal)
thread_m = cream

# ------------------------------------------------------------------ wallet + stitches
WX, WY, WZ = 0.0, -0.045, 0.0045
wallet = empty('wallet', (WX, WY, WZ))
rounded_box('w_body', (0.080, 0.052, 0.009), (0, 0, 0), bevel=0.0022, mat=cognac, lumpy=0.0004).parent = wallet
rounded_box('w_flap', (0.078, 0.050, 0.003), (0, 0, 0.0055), bevel=0.0012, mat=dark_leather, lumpy=0.0003).parent = wallet
stitch_pts = []
for i in range(8):      # left edge, going toward the viewer
    stitch_pts.append((-0.033, 0.021 - i * 0.0060))
for i in range(11):     # front edge, left to right
    stitch_pts.append((-0.031 + i * 0.0062, -0.0215))
for i in range(8):      # right edge, going away
    stitch_pts.append((0.033, -0.021 + i * 0.0060))
N = len(stitch_pts)
stitches = []
for k, (sx, sy) in enumerate(stitch_pts):
    st = sphere(f'st{k}', 0.0021, (sx, sy, 0.0082), scale=(1.5, 0.6, 0.6) if abs(sx) < 0.032 else (0.6, 1.5, 0.6), mat=cream, segs=12, rings=6, lumpy=0)
    st.parent = wallet
    stitches.append(st)

# ------------------------------------------------------------------ lights + camera
lamp = point_light('lamp', (0.22, 0.03, 0.19), 1.4, radius=0.012, color=(1.0, 0.58, 0.26))
key_l = area_light('key', (-0.30, -0.40, 0.42), (0, 0.02, 0.08), 8, 0.35, (1.0, 0.82, 0.62))
fill = area_light('fill', (0.40, -0.35, 0.20), (0, 0.02, 0.08), 1.6, 0.6, (0.9, 0.78, 0.65))
rim = area_light('rim', (-0.10, 0.45, 0.35), (0, 0.04, 0.10), 4, 0.4, (1.0, 0.70, 0.45))
cam = camera((0.0, -0.50, 0.19), (0.0, 0.0, 0.06), lens=50, fstop=6.0, focus=0.50)
CD = cam.data

# ------------------------------------------------------------------ animation
boil = Boil(11, amp=0.00018, rot=0.003)
F = 120
STITCH_START, STITCH_END = 8, 68
LIFT_A, LIFT_B = 72, 90
LOOKUP_A, LOOKUP_B = 80, 90


def stitch_frame(k):
    return int(STITCH_START + (STITCH_END - STITCH_START) * (k + 1) / N)


def wallet_pose(f):
    t = ease(seg(f, LIFT_A, LIFT_B))
    loc = Vector((WX, WY - 0.02 * t, WZ + 0.075 * t))
    rot = (-1.25 * t, 0, 0)
    return loc, rot


for f in range(1, F + 1):
    j, je = boil.v(), boil.e()
    lt = ease(seg(f, LIFT_A, LIFT_B))

    # camera: slow push-in, then close on the wallet
    push = ease(seg(f, 1, 70)) * 0.5 + ease(seg(f, 88, 120)) * 0.5
    cx = 0.0
    cy = -0.50 + 0.17 * push
    cz = 0.20 - 0.05 * push
    cam.location = (cx, cy, cz)
    target = Vector((0, 0.0 - 0.03 * lt, 0.078 + 0.03 * lt))
    look_at(cam, target)
    cam.keyframe_insert('location', frame=f)
    cam.keyframe_insert('rotation_euler', frame=f)
    CD.dof.focus_distance = (target - Vector(cam.location)).length + (0.0 if lt < 0.5 else -0.04)
    CD.dof.keyframe_insert('focus_distance', frame=f)

    # torso breathing + sway
    key(root, f, loc=(j.x, 0.06 + j.y, 0.0012 * math.sin(f * 0.5)), rot=(je.x, je.y, je.z + 0.02 * math.sin(f * 0.15)))

    # wallet pose
    wl, wr = wallet_pose(f)
    key(wallet, f, loc=wl + j * 0.5, rot=(wr[0] + je.x, je.y, je.z))

    # stitches pop in one by one
    for k, st in enumerate(stitches):
        base = Vector((1.5, 0.6, 0.6)) if abs(stitch_pts[k][0]) < 0.032 else Vector((0.6, 1.5, 0.6))
        shown = f >= stitch_frame(k)
        pop = 1.0 + 0.5 * (1 if 0 <= f - stitch_frame(k) < 2 else 0)
        key(st, f, scale=tuple(base * pop) if shown else (1e-5,) * 3)

    # head: looks down at work, then up to camera, little nod
    hp = 0.38 * (1 - ease(seg(f, LOOKUP_A, LOOKUP_B))) + 0.02
    hp += 0.04 * math.sin(f * 0.9) * (1 - lt)
    hy = 0.10 * math.sin(f * 0.11) * (1 - lt) + (0.06 * math.sin((f - 90) * 0.12) if f > 90 else 0)
    key(head, f, rot=(hp, 0, hy))

    # wallet-hand targets
    if f < LIFT_A:
        k = min(N - 1, max(0, sum(1 for q in range(N) if f >= stitch_frame(q)) - 0))
        sx, sy = stitch_pts[k]
        cyc = (f % 3) / 3.0
        up = 0.008 * (1 if cyc < 0.34 else 0.0)
        rh = Vector((WX + sx, WY + sy, 0.020 + up))
        lh = Vector((WX - 0.040, WY + 0.012, 0.013))
        tip = rh + Vector((0, 0, -0.012 - 0.003 * (0 if up else 1)))
    else:
        rh = wl + Vector((0.046, -0.004, 0.012 + 0.002 * math.sin(f * 0.5)))
        lh = wl + Vector((-0.046, -0.004, 0.012))
        tip = rh + Vector((0, 0, -0.03)) + Vector((0, 0, -0.5)) * 0.0
    # needle only while stitching
    if f < LIFT_A:
        needle.location = rh + Vector((0, 0, -0.004))
        needle.rotation_euler = (math.radians(15), math.radians(25), 0)
        needle.scale = (1, 1, 1)
    else:
        needle.scale = (1e-5,) * 3
    needle.keyframe_insert('location', frame=f)
    needle.keyframe_insert('rotation_euler', frame=f)
    needle.keyframe_insert('scale', frame=f)

    for side, hp_ in ((0, lh), (1, rh)):
        sh = SH[side] + Vector((0, 0, 0.0012 * math.sin(f * 0.5)))
        elbow = (sh + hp_) / 2 + Vector(((-1 if side == 0 else 1) * 0.028, -0.01, -0.035))
        aim(upper[side], sh, elbow, 0.011)
        aim(fore[side], elbow, hp_, 0.0095)
        for o, r in ((upper[side], 0.011), (fore[side], 0.0095)):
            o.keyframe_insert('location', frame=f)
            o.keyframe_insert('rotation_euler', frame=f)
            o.keyframe_insert('scale', frame=f)
        hands[side].location = hp_
        hands[side].keyframe_insert('location', frame=f)

    # eyes: open, blinks, happy squint at the end
    happy = f >= 96
    blink = f in (22, 23, 58, 59, 84, 85)
    for e in eyes_open:
        key(e, f, scale=EYE_S if not (blink or happy) else (1e-5,) * 3)
    for e in eyes_shut:
        key(e, f, scale=(1, 1, 1) if (blink and not happy) else (1e-4,) * 3)
    for e in eyes_happy:
        key(e, f, scale=(1, 1, 1) if happy else (1e-4,) * 3)
    key(mouth_flat, f, scale=(1, 1, 1) if f < 94 else (1e-4,) * 3)
    key(mouth_smile, f, scale=(1, 1, 1) if f >= 94 else (1e-4,) * 3)

    lamp.data.energy = 1.4 * (1 + 0.10 * math.sin(f * 1.9) * boil.r.uniform(0.5, 1.0))
    lamp.data.keyframe_insert('energy', frame=f)
    key_l.data.energy = 8 * (1 + boil.r.uniform(-0.012, 0.012))
    key_l.data.keyframe_insert('energy', frame=f)

constant_interp()
run(sc, OPTS)
