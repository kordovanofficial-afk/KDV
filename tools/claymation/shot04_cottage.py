"""Shot 4 (84 f): a cottage maker stitches by a glowing window."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kvlib import *
OPTS = cli('shot04')
reset()
sc = setup_render(res=OPTS['res'], samples=OPTS['samples'], frames=84)
world((0.10, 0.06, 0.04), 0.18)
m = materials()
table(0, -0.01, 0.40, 0.18); room(0.9, 0.4, 'plaster')
window(0.0, 0.18, 0.16, 0.18, glow=9.0)
rounded_box('rug', (0.30, 0.16, 0.003), (0, -0.02, -0.06), bevel=0.001, mat=m['red'], lumpy=0.001)
p = Person('maker', (0.0, 0.07, 0), 'red', 'darkhair', skin='skin2', standing=False)
w = wallet_model('wal', (0.0, -0.03, 0.0045))
lamp = point_light('winlight', (0.0, 0.0, 0.2), 1.2, radius=0.03, color=(1.0, 0.62, 0.3))
k, fl, rm = standard_lights(5, 1.2, 4)
cam = camera((-0.12, -0.60, 0.20), (0.0, 0.0, 0.08), lens=50, fstop=7.0, focus=0.62)
boil = Boil(9, amp=0.00018, rot=0.003)
for f in range(1, 85):
    j, je = boil.v(), boil.e()
    pu = ease(seg(f, 1, 84))
    cam.location = (-0.12 + 0.12 * pu, -0.60 + 0.12 * pu, 0.20 - 0.03 * pu)
    look_at(cam, Vector((0, 0.0, 0.08)))
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
    cyc = (f // 3) % 2
    x = -0.03 + 0.06 * seg(f, 6, 78)
    hr = Vector((x, -0.04, 0.020 if cyc else 0.010))
    hl = Vector((-0.04, -0.04, 0.013))
    p.key_pose(f, hands=(hl, hr), head=(0.35 - 0.1 * ease(seg(f, 60, 84)), 0, 0.06 * math.sin(f * 0.15)), blink=f in (30, 31, 66),
               happy=f >= 74, loc=(j.x, 0.07 + j.y, 0.0012 * math.sin(f * 0.5)), rot=(je.x, je.y, je.z))
    key(w, f, loc=(j.x * 0.5, -0.03 + j.y * 0.5, 0.0045))
    lamp.data.energy = 1.2 * (1 + 0.08 * math.sin(f * 1.9) * boil.r.uniform(0.5, 1))
    lamp.data.keyframe_insert('energy', frame=f)
finish(boil, sc, OPTS)
