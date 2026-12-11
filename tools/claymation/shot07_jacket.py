"""Shot 7 (84 f): a father hands a leather jacket to his child. Made to be passed down."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kvlib import *
OPTS = cli('shot07')
reset()
sc = setup_render(res=OPTS['res'], samples=OPTS['samples'], frames=84)
world((0.10, 0.06, 0.04), 0.18)
m = materials()
room(0.9, 0.4)
window(-0.26, 0.16, 0.08, 0.10)
dad = Person('dad', (-0.07, 0.05, 0), 'green', 'darkhair', skin='skin2')
kid = Person('kid', (0.065, 0.02, 0), 'red', 'darkhair', skin='skin2', kid=True)
jb = rounded_box('jk_body', (0.050, 0.014, 0.060), (0, 0, 0), bevel=0.005, mat=m['cognac'], lumpy=0.0015)
sl = [rounded_box(f'jk_sl{i}', (0.013, 0.013, 0.050), (0.032 * (1 if i else -1), 0, -0.004), bevel=0.004, mat=m['cognac'], lumpy=0.001) for i in range(2)]
col = rounded_box('jk_col', (0.036, 0.016, 0.008), (0, 0.001, 0.032), bevel=0.003, mat=m['dark'])
for o in sl + [col]:
    o.parent = jb
lamp = lamp_prop(0.26, 0.12, 1.4)
k, fl, rm = standard_lights(8, 1.8, 4, target=(0, 0.03, 0.10))
cam = camera((0.0, -0.72, 0.19), (0.0, 0.03, 0.135), lens=50, fstop=6.0, focus=0.58)
boil = Boil(5, amp=0.00018, rot=0.003)
for f in range(1, 85):
    j, je = boil.v(), boil.e()
    cam.location = (0.0, -0.72 + 0.08 * ease(seg(f, 1, 84)), 0.19)
    look_at(cam, Vector((0, 0.03, 0.135)))
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
    give = ease(seg(f, 22, 54))
    hug = ease(seg(f, 56, 76))
    base = Vector((-0.045, -0.035, 0.115))
    kidpos = Vector((0.052, -0.04, 0.085))
    pos = base.lerp(kidpos, give) + Vector((0, 0, 0.012 * math.sin(give * math.pi)))
    pos = pos.lerp(Vector((0.065, -0.045, 0.075)), hug)
    jb.location = pos + Vector((j.x, j.y, 0))
    jb.rotation_euler = (0.2 * hug, 0, 0.15 * give)
    jb.keyframe_insert('location', frame=f); jb.keyframe_insert('rotation_euler', frame=f)
    hd = (pos + Vector((-0.022, -0.008, 0.0)), pos + Vector((0.022, -0.008, 0.0)))
    reach = Vector((-0.02, -0.03, 0.12))
    dad_h = (hd[0] if give < 0.99 else Vector((-0.045, -0.03, 0.12)), hd[1] if give < 0.99 else Vector((-0.035, -0.03, 0.12)))
    if give >= 0.99:
        dad_h = (Vector((-0.045, -0.03, 0.115 + 0.005 * math.sin(f * 0.3))), Vector((-0.03, -0.03, 0.12)))
    dad.key_pose(f, hands=dad_h, head=(0.0, 0, 0.4 * (1 - 0.5 * ease(seg(f, 50, 70)))), blink=f in (30, 62), happy=f > 50,
                 loc=(-0.07 + j.x, 0.05 + j.y, 0), rot=(je.x, je.y, 0.45 + je.z))
    kid.key_pose(f, hands=(hd[0] + Vector((0.01, -0.01, 0)), hd[1] + Vector((0.0, -0.01, 0))) if give > 0.6 else (Vector((0.045, -0.04, 0.06)), Vector((0.08, -0.04, 0.06))),
                 head=(-0.15 * ease(seg(f, 20, 40)), 0, -0.3), blink=f in (36, 70), happy=f > 58,
                 loc=(0.065 + j.x, 0.02 + j.y, 0), rot=(je.x, je.y, -0.5 + je.z))
    lamp.data.energy = 1.4 * (1 + 0.1 * math.sin(f * 1.9) * boil.r.uniform(0.5, 1))
    lamp.data.keyframe_insert('energy', frame=f)
finish(boil, sc, OPTS)
