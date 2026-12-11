"""Render the whole Kordovan brand film on a laptop with Blender installed. Resumable.
usage:  python render_local.py [--blender PATH] [--out DIR] [--res 854 480] [--samples 20]
Then:   python assemble_film.py OUT_DIR kordovan_film.mp4   (needs ffmpeg + pillow)"""
import argparse, os, subprocess, sys, glob, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = [('01_street', 60), ('02_friends', 72), ('03_kodo', 72), ('04_cottage', 84), ('05_store', 96),
         ('06_rain', 96), ('07_jacket', 84), ('08_map', 84), ('09_hero', 72)]
p = argparse.ArgumentParser()
p.add_argument('--blender'); p.add_argument('--out', default=os.path.join(HERE, 'film_frames'))
p.add_argument('--res', nargs=2, default=['854', '480']); p.add_argument('--samples', default='20')
a = p.parse_args()
cands = [a.blender, os.environ.get('BLENDER'), shutil.which('blender'),
         '/Applications/Blender.app/Contents/MacOS/Blender'] + sorted(glob.glob(r'C:\Program Files\Blender Foundation\Blender *\blender.exe'), reverse=True)
exe = next((c for c in cands if c and os.path.exists(c)), None)
if not exe: sys.exit('Blender not found: pass --blender "path/to/blender"')
print('Using', exe)
for name, n in SHOTS:
    d = os.path.join(a.out, name); os.makedirs(d, exist_ok=True)
    f = 1
    while f <= n:
        if os.path.exists(os.path.join(d, '%04d.png' % f)): f += 1; continue
        # render a contiguous missing block in one Blender launch
        g = f
        while g < n and not os.path.exists(os.path.join(d, '%04d.png' % (g + 1))): g += 1
        script = glob.glob(os.path.join(HERE, 'shot' + name.split('_')[0] + '_*.py'))[0]
        print(name, f, '-', g, flush=True)
        subprocess.run([exe, '-b', '-P', script, '--', '--range', str(f), str(g), '--res', *a.res, '--samples', a.samples, '--out', d], check=False)
        f = g + 1
print('ALL DONE ->', a.out)
