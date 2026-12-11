"""Shot 1 (60 f): 2020, dusk, an empty street, shutters down; one lamp; a lone walker passes."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kvlib import *
OPTS = cli('shot01')
reset()
sc = setup_render(res=OPTS['res'], samples=OPTS['samples'], frames=60)
world((0.05, 0.06, 0.12), 0.35)
m = materials()
rounded_box('road', (1.2, 0.5, 0.02), (0, 0, -0.01), bevel=0.003, mat=m['ground'], lumpy=0.0015)
rounded_box('pavement', (1.2, 0.08, 0.012), (0, 0.17, 0.004), bevel=0.003, mat=m['plaster'], lumpy=0.001)
shutter = clay('shutter', (0.10, 0.10, 0.11), rough=0.5, sss=0.03, bump=0.3, scale=0.3)
for i, x in enumerate((-0.30, -0.10, 0.10, 0.30)):
    h = 0.20 + 0.03 * (i % 2)
    rounded_box(f'bld{i}', (0.18, 0.12, h), (x, 0.26, h / 2), bevel=0.004, mat=m['plaster'], lumpy=0.002)
    rounded_box(f'door{i}', (0.12, 0.006, 0.10), (x, 0.197, 0.06), bevel=0.001, mat=shutter)
    for k in range(7):
        rounded_box(f'sl{i}_{k}', (0.12, 0.008, 0.004), (x, 0.192, 0.015 + k * 0.014), bevel=0.0008, mat=shutter)
    em = emissive(f'upwin{i}', (1.0, 0.7, 0.35), 2.0 if i % 2 == 0 else 0.0)
    rounded_box(f'uw{i}', (0.05, 0.006, 0.05), (x, 0.196, h - 0.06), bevel=0.001, mat=em if i % 2 == 0 else shutter)
cylinder('post', 0.004, 0.17, (0.0, 0.12, 0.085), mat=m['metal'])
sphere('lampb', 0.014, (0.0, 0.10, 0.18), scale=(1, 1, 0.9), mat=m['glow'], segs=24, rings=12)
lamp = point_light('lamp', (0.0, 0.10, 0.18), 3.0, radius=0.012, color=(1.0, 0.6, 0.28))
moon = sphere('moon', 0.03, (-0.35, 0.45, 0.42), mat=emissive('moonglow', (0.7, 0.8, 1.0), 3.0), segs=24, rings=12)
S = empty('street_root', (0, 0, 0))
S.scale = (1.9, 1.9, 1.9)
for o in list(bpy.data.objects):
    if o is not S:
        o.parent = S
k, fl, rm = standard_lights(4, 1.4, 3, warm=(0.6, 0.7, 1.0), target=(0, 0.25, 0.1), dist=1.8)
p = Person('walker', (0.28, 0.1, 0), 'red', 'darkhair', skin='skin2', standing=True, scale=1.0)
cam = camera((0.0, -0.85, 0.20), (0.0, 0.2, 0.14), lens=45, fstop=7.0, focus=1.0)
boil = Boil(2, amp=0.00014, rot=0.002)
for f in range(1, 61):
    j, je = boil.v(), boil.e()
    t = seg(f, 6, 54)
    x = 0.28 - 0.56 * t
    cam.location = (0.0 + 0.02 * ease(seg(f, 1, 60)), -0.85 + 0.10 * ease(seg(f, 1, 60)), 0.20)
    look_at(cam, Vector((0, 0.2, 0.14)))
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
    p.key_pose(f, head=(0.12, 0, 0.5 * math.sin(f * 0.12)), walk=0.8, blink=f in (24, 25),
               loc=(x + j.x, 0.1 + j.y, 0.0), rot=(je.x, je.y, math.radians(90) + je.z))
    lamp.data.energy = 3.0 * (1 + 0.08 * math.sin(f * 1.7) * boil.r.uniform(0.5, 1))
    lamp.data.keyframe_insert('energy', frame=f)
finish(boil, sc, OPTS)
