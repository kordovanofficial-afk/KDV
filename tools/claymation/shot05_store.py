"""Shot 5 (96 f): the first store opens; customers walk in."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kvlib import *
OPTS = cli('shot05')
reset()
sc = setup_render(res=OPTS['res'], samples=OPTS['samples'], frames=96)
world((0.06, 0.07, 0.13), 0.30)
m = materials()
rounded_box('road', (1.4, 0.6, 0.02), (0, 0, -0.01), bevel=0.003, mat=m['ground'], lumpy=0.0015)
rounded_box('pave', (1.4, 0.12, 0.012), (0, 0.10, 0.004), bevel=0.003, mat=m['plaster'], lumpy=0.001)
rounded_box('shop', (0.62, 0.20, 0.40), (0, 0.26, 0.20), bevel=0.004, mat=m['plaster'], lumpy=0.002)
glow = emissive('shopglow', (1.0, 0.75, 0.4), 6.0)
rounded_box('doorway', (0.15, 0.01, 0.27), (-0.05, 0.153, 0.14), bevel=0.002, mat=glow)
rounded_box('win', (0.22, 0.01, 0.17), (0.17, 0.153, 0.16), bevel=0.002, mat=glow)
rounded_box('sign', (0.34, 0.02, 0.07), (0.0, 0.15, 0.34), bevel=0.003, mat=m['dark'])
lg = horse_emboss(None, (0.0, 0.138, 0.34), size=0.058)
lg.rotation_euler = (math.pi / 2, 0, 0)
hinge = empty('hinge', (-0.125, 0.150, 0.14))
door = rounded_box('door', (0.075, 0.008, 0.27), (0.0375, 0, 0), bevel=0.002, mat=m['wood'])
door.parent = hinge
glowL = point_light('shoplight', (-0.05, 0.05, 0.14), 2.0, radius=0.05, color=(1.0, 0.65, 0.3))
k, fl, rm = standard_lights(7, 2.5, 3, warm=(0.9, 0.88, 1.0), target=(0.15, 0.05, 0.1), dist=2.0)
cols = [('blue', 'grey', 'skin'), ('green', 'darkhair', 'skin2'), ('red', 'darkhair', 'skin')]
ppl = [Person(f'c{i}', (0.55 + i * 0.28, 0.05, 0), c[0], c[1], skin=c[2]) for i, c in enumerate(cols)]
cam = camera((0.0, -0.95, 0.26), (0.0, 0.1, 0.16), lens=40, fstop=8.0, focus=1.1)
boil = Boil(4, amp=0.00014, rot=0.002)
for f in range(1, 97):
    j, je = boil.v(), boil.e()
    key(hinge, f, rot=(0, 0, -1.25 * ease(seg(f, 8, 22))))
    cam.location = (0.04 * ease(seg(f, 1, 96)), -0.95 + 0.12 * ease(seg(f, 1, 96)), 0.26)
    look_at(cam, Vector((0, 0.1, 0.16)))
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
    for i, p in enumerate(ppl):
        t0 = 14 + i * 14
        t = seg(f, t0, t0 + 40)
        x = 0.55 + i * 0.28 - (0.55 + i * 0.28 + 0.05) * ease(t) if t < 1 else None
        if t >= 1:
            p.key_pose(f, loc=(0, 0.2, -1.0), rot=(0, 0, 0))
            continue
        yaw = math.radians(90) if t < 0.8 else math.radians(90) + (math.radians(-90)) * ease(seg(t, 0.8, 1.0)) * 1.0
        y = 0.05 + 0.10 * ease(seg(t, 0.8, 1.0))
        p.key_pose(f, head=(0.0, 0, 0.3 * math.sin(f * 0.1 + i)), walk=0.8 if 0 < t < 0.8 else 0.0, blink=f in (30 + i, 60),
                   loc=(x + j.x, y, 0.0), rot=(je.x, je.y, yaw + je.z), happy=t > 0.5)
    glowL.data.energy = 2.0 * (1 + 0.06 * math.sin(f * 1.7) * boil.r.uniform(0.5, 1))
    glowL.data.keyframe_insert('energy', frame=f)
finish(boil, sc, OPTS)
