"""Assemble the Kordovan brand film: shots + end card + Hyperion narration + CC0 piano nocturne.
usage: python3 assemble_film.py [FRAMES_DIR] [OUT.mp4]"""
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
FR = sys.argv[1] if len(sys.argv) > 1 else '/tmp/samples/film'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/tmp/samples/kordovan_film.mp4'
NARR = os.environ.get('NARR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../ops/marketing/video/film_assets/narr'))
MUSIC = os.environ.get('MUSIC', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../ops/marketing/video/film_assets/nocturne_70s_CC0.mp3'))
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../ops/marketing/video/film_assets/kordovan_horse_logo.png')
SHOTS = ['01_street', '02_friends', '03_kodo', '04_cottage', '05_store', '06_rain', '07_jacket', '08_map', '09_hero']
W, H = 854, 480
tmp = os.path.join(os.path.expanduser('~'), 'kordovan_asm') if os.name == 'nt' else '/tmp/samples/asm'; os.makedirs(tmp, exist_ok=True)
sh = lambda c: subprocess.run(c, shell=True, check=True)
# end card
bg = (0x24, 0x1C, 0x16); fg = (0xF7, 0xF2, 0xEA)
card = Image.new('RGB', (W, H), bg)
logo = Image.open(LOGO).convert('L')
logo = Image.eval(logo, lambda p: 255 - p)  # black horse on white -> white horse mask
mask = logo.resize((170, 170))
col = Image.new('RGB', mask.size, fg)
card.paste(col, (W // 2 - 85, 70), mask)
d = ImageDraw.Draw(card)
def font(sz):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf']:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
f1, f2 = font(46), font(20)
t1 = 'KORDOVAN'; w1 = d.textlength(t1, font=f1) + 6 * (len(t1) - 1)
x = (W - w1) / 2
for ch in t1:
    d.text((x, 270), ch, font=f1, fill=fg); x += d.textlength(ch, font=f1) + 6
t2 = 'Handcrafted in Pakistan'
d.text(((W - d.textlength(t2, font=f2)) / 2, 340), t2, font=f2, fill=(0xA0, 0x62, 0x3A))
card.save(f'{tmp}/card.png')
# shots -> clips
clips = []
for s in SHOTS:
    out = f'{tmp}/{s}.mp4'
    sh(f'ffmpeg -y -loglevel error -framerate 12 -start_number 1 -i {FR}/{s}/%04d.png -vf "noise=alls=3:allf=t,vignette=angle=PI/6,fps=24,scale={W}:{H},format=yuv420p" -c:v libx264 -crf 18 {out}')
    clips.append(out)
sh(f'ffmpeg -y -loglevel error -loop 1 -framerate 24 -t 5 -i {tmp}/card.png -vf "fade=in:0:30,format=yuv420p" -c:v libx264 -crf 18 {tmp}/card.mp4')
clips.append(f'{tmp}/card.mp4')
with open(f'{tmp}/list.txt', 'w') as fh:
    for c in clips: fh.write(f"file '{c}'\n")
sh(f'ffmpeg -y -loglevel error -f concat -safe 0 -i {tmp}/list.txt -c copy {tmp}/video.mp4')
# audio: narration cues (seconds)
cues = [0.8, 5.3, 11.3, 17.5, 24.5, 32.5, 40.3, 47.5, 55.0]
ins = ' '.join(f'-i {NARR}/l{i+1}.mp3' for i in range(9))
parts = ';'.join(f'[{i}:a]adelay={int(c*1000)}|{int(c*1000)},aresample=44100,volume=1.0[n{i}]' for i, c in enumerate(cues))
mix = ''.join(f'[n{i}]' for i in range(9))
fc = f'{parts};{mix}amix=inputs=9:normalize=0,loudnorm=I=-16:TP=-1.5[nar];[nar]asplit=2[nar1][nar2];[9:a]atrim=0:65,afade=t=in:d=3,afade=t=out:st=58:d=6,volume=0.55[mus];[mus][nar2]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=600[duck];[nar1][duck]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]'
sh(f'ffmpeg -y -loglevel error {ins} -i {MUSIC} -filter_complex "{fc}" -map "[a]" -t 65 -ac 2 {tmp}/audio.m4a')
sh(f'ffmpeg -y -loglevel error -i {tmp}/video.mp4 -i {tmp}/audio.m4a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {OUT}')
print('WROTE', OUT)
