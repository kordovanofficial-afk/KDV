"""Shot 2 (72 f): two friends at a table with a hide of leather; they turn to each other and smile."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kvlib import *
OPTS = cli('shot02')
reset()
sc = setup_render(res=OPTS['res'], samples=OPTS['samples'], frames=72)
world((0.10, 0.06, 0.04), 0.18)
m = materials()
table(); room(0.9, 0.4)
window(-0.25, 0.14, 0.08, 0.10)
hide = rounded_box('hide', (0.11, 0.07, 0.005), (0.0, -0.035, 0.0025), bevel=0.002, mat=m['cognac'], lumpy=0.001)
a = Person('A', (-0.10, 0.07, 0), 'blue', 'grey', standing=False)
b = Person('B', (0.10, 0.07, 0), 'green', 'darkhair', skin='skin2', standing=False)
lamp = lamp_prop(0.23, 0.10, 1.4)
k, fl, rm = standard_lights(8, 1.6, 4)
cam = camera((0.0, -0.66, 0.21), (0.0, 0.0, 0.07), lens=50, fstop=7.0, focus=0.68)
boil = Boil(5, amp=0.00018, rot=0.003)
for f in range(1, 73):
    j, je = boil.v(), boil.e()
    push = ease(seg(f, 1, 72))
    cam.location = (0, -0.66 + 0.10 * push, 0.21 - 0.03 * push)
    look_at(cam, Vector((0, 0, 0.075)))
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
    turn = ease(seg(f, 14, 26)) * (1 - ease(seg(f, 54, 62)))
    happy = f >= 50
    # hands stroke the hide
    sx = 0.012 * math.sin(f * 0.35)
    for P, base, d in ((a, Vector((-0.04, -0.035, 0.014)), 1), (b, Vector((0.04, -0.035, 0.014)), -1)):
        hl = base + Vector((sx * d, 0.004 * math.sin(f * 0.5), 0))
        hr = base + Vector((d * 0.03, 0.01, 0.0))
        P.key_pose(f, hands=(hl, hr) if d > 0 else (hr, hl),
                   head=(0.25 * (1 - ease(seg(f, 40, 50))) + 0.05, 0, (-0.5 if d > 0 else 0.5) * turn * -1 * 1 + 0.15 * (-d) * ease(seg(f, 54, 72))),
                   blink=f in (20, 21, 46), happy=happy,
                   loc=(P.root.location.x + j.x, 0.07 + j.y, 0.0012 * math.sin(f * 0.5)), rot=(je.x, je.y, je.z))
    lamp.data.energy = 1.4 * (1 + 0.1 * math.sin(f * 1.9) * boil.r.uniform(0.5, 1))
    lamp.data.keyframe_insert('energy', frame=f)
finish(boil, sc, OPTS)
