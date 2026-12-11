"""Shot 8 (84 f): we dream of Lahore, Islamabad and the world. A clay map table; two little stores pop up, a path is drawn, a globe turns."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kvlib import *
OPTS = cli('shot08')
reset()
sc = setup_render(res=OPTS['res'], samples=OPTS['samples'], frames=84)
world((0.10, 0.06, 0.04), 0.18)
m = materials()
rounded_box('table8', (0.60, 0.34, 0.03), (0, 0.0, -0.015), bevel=0.004, mat=m['wood'], lumpy=0.0008)
rounded_box('backwall', (1.0, 0.02, 0.5), (0, 0.22, 0.2), bevel=0.003, mat=m['wall'], lumpy=0.001)
rounded_box('map', (0.34, 0.22, 0.004), (-0.04, -0.01, 0.002), bevel=0.002, mat=m['cream'], lumpy=0.0006)
rounded_box('land', (0.30, 0.12, 0.003), (-0.04, 0.00, 0.0055), bevel=0.002, mat=m['green'], lumpy=0.001, rot=(0, 0, 0.15))
def store(name, x, y):
    b = rounded_box(f'{name}_b', (0.045, 0.03, 0.035), (0, 0, 0.0175), bevel=0.003, mat=m['plaster'], lumpy=0.001)
    s = rounded_box(f'{name}_s', (0.047, 0.005, 0.010), (0, -0.0165, 0.034), bevel=0.0015, mat=m['cognac'])
    d = rounded_box(f'{name}_d', (0.012, 0.004, 0.022), (-0.008, -0.016, 0.011), bevel=0.001, mat=m['glow'])
    r = empty(f'{name}_root', (x, y, 0.006))
    for o in (b, s, d):
        o.parent = r
    return r
lhr = store('lahore', -0.02, -0.03)
isb = store('isb', -0.11, 0.03)
pins = []
for i in range(9):
    t = i / 8
    p = sphere(f'dot{i}', 0.004, (0, 0, 0.0), mat=m['cream'], segs=12, rings=8)
    pins.append((p, Vector((-0.02 - 0.09 * t - 0.01 * math.sin(t * 3), -0.03 + 0.06 * t, 0.009))))
globe = sphere('globe', 0.040, (0.18, 0.02, 0.060), mat=m['blue'], segs=32, rings=16, lumpy=0.004)
for n, d in enumerate([(0.0, -1.0, 0.2), (0.8, -0.6, 0.0), (-0.7, -0.7, 0.3), (0.2, -0.5, 0.85)]):
    dv = Vector(d).normalized() * 0.039
    c = sphere(f'cont{n}', 0.014, (0, 0, 0), scale=(1, 1, 0.45), mat=m['green'], segs=14, rings=8)
    c.parent = globe
    c.location = dv
    look_at(c, dv * 3)
rounded_box('gstand', (0.01, 0.01, 0.03), (0.18, 0.02, 0.015), bevel=0.002, mat=m['metal'])
lamp = lamp_prop(0.26, 0.14, 1.4)
k, fl, rm = standard_lights(8, 1.8, 4, target=(0, 0, 0.03))
cam = camera((0.0, -0.52, 0.30), (0.04, 0.0, 0.04), lens=45, fstop=6.0, focus=0.45)
boil = Boil(4, amp=0.00014, rot=0.002)
for f in range(1, 85):
    j, je = boil.v(), boil.e()
    a = ease(seg(f, 1, 84))
    cam.location = (-0.06 + 0.12 * a, -0.52 + 0.06 * a, 0.30 - 0.06 * a)
    look_at(cam, Vector((0.04, 0.0, 0.04)))
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
    key(lhr, f, loc=(-0.02 + j.x, -0.03 + j.y, 0.006), scale=(1,) * 3 if False else tuple([max(0.001, ease_out_back(seg(f, 8, 24)))] * 3))
    key(isb, f, loc=(-0.11 + j.x, 0.03 + j.y, 0.006), scale=tuple([max(0.001, ease_out_back(seg(f, 22, 38)))] * 3))
    for i, (p, pos) in enumerate(pins):
        sc_ = max(0.001, ease_out_back(seg(f, 34 + i * 3, 40 + i * 3)))
        key(p, f, loc=pos + Vector((j.x, j.y, 0)), scale=(sc_,) * 3)
    key(globe, f, loc=(0.18 + j.x, 0.02 + j.y, 0.060), rot=(0.4, 0, math.radians(f * 4) + je.z), scale=(max(0.001, ease_out_back(seg(f, 50, 66))),) * 3)
    lamp.data.energy = 1.4 * (1 + 0.1 * math.sin(f * 1.9) * boil.r.uniform(0.5, 1))
    lamp.data.keyframe_insert('energy', frame=f)
finish(boil, sc, OPTS)
