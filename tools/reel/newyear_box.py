#!/usr/bin/env python3
"""New Year 'box flash' reel: product photos flash inside a centred box, KORDOVAN centred. Silent (add trending audio in Instagram)."""
import sys, subprocess, math, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
W,H,FPS=1080,1920,30
ESP=(36,28,22); CREAM=(247,242,234); COG=(201,132,88); COGD=(160,98,58)
FD='tools/reel/assets/fonts/'
SRC=sys.argv[1]; OUT=sys.argv[2]
FR=lambda s: ImageFont.truetype(FD+'f1.ttf',s)
FRI=lambda s: ImageFont.truetype(FD+'f0.ttf',s)
IN=lambda s: ImageFont.truetype(FD+'f3.ttf',s)
imgs=[Image.open(f'{SRC}/p{i}.img').convert('RGB') for i in (1,2,3,4,5,6,7,8,9)]
BX=840; X0=(W-BX)//2; Y0=(H-BX)//2
def fit(im,s,zoom=1.0):
    r=max(s/im.width,s/im.height)*zoom
    im2=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    l=(im2.width-s)//2; t=(im2.height-s)//2; return im2.crop((l,t,l+s,t+s))
def spaced(d,txt,font,cx,cy,fill,sp):
    ws=[d.textlength(ch,font=font) for ch in txt]; tot=sum(ws)+sp*(len(txt)-1); x=cx-tot/2
    asc,desc=font.getmetrics()
    for ch,w in zip(txt,ws):
        d.text((x,cy-(asc+desc)/2),ch,font=font,fill=fill); x+=w+sp
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def box_frame(img_idx,t_in,zoom=1.0):
    f=Image.new('RGB',(W,H),ESP); s=BX
    ph=fit(imgs[img_idx],s,zoom)
    ph=ImageEnhance.Brightness(ph).enhance(0.55)
    p=1.045-0.045*ease(t_in*4)
    ss=int(s*p); ph=ph.resize((ss,ss),Image.LANCZOS)
    f.paste(ph,((W-ss)//2,(H-ss)//2))
    d=ImageDraw.Draw(f)
    d.rectangle([X0,Y0,X0+BX,Y0+BX],outline=COG,width=6)
    spaced(d,'KORDOVAN',FR(92),W/2,H/2-14,CREAM,12)
    spaced(d,'HAPPY NEW YEAR',IN(30),W/2,H/2+84,CREAM,12)
    return f
def end_frame(t):
    f=Image.new('RGB',(W,H),ESP); d=ImageDraw.Draw(f)
    d.rectangle([X0,Y0,X0+BX,Y0+BX],outline=COG,width=6)
    a=lambda c,k: tuple(int(ESP[i]+(c[i]-ESP[i])*max(0,min(1,k))) for i in range(3))
    spaced(d,'KORDOVAN',FR(92),W/2,H/2-96,a(CREAM,t*3),12)
    d.line([W/2-110,H/2-18,W/2+110,H/2-18],fill=a(COG,(t-.15)*3),width=3)
    d.text((W/2,H/2+96),'2027',font=FRI(190),fill=a(COG,(t-.3)*2.5),anchor='mm')
    spaced(d,'HANDCRAFTED IN PAKISTAN',IN(28),W/2,H/2+250,a(CREAM,(t-.6)*3),9)
    return f
frames=[]
# 0.0-0.8s box draws itself
n=int(.8*FPS)
for i in range(n):
    f=Image.new('RGB',(W,H),ESP); d=ImageDraw.Draw(f); k=ease(i/(n-1)); h=int(BX*k)
    d.rectangle([W//2-h//2,H//2-h//2,W//2+h//2,H//2+h//2],outline=COG,width=6); frames.append(f)
order=[0,1,2,3,4,5,6,7,8]; per=[9]*9
for idx,n_ in zip(order,per):
    for j in range(n_): frames.append(box_frame(idx,j/n_))
for idx in (0,3,4,5):               # fast burst
    for j in range(4): frames.append(box_frame(idx,j/4,1.12))
for j in range(int(3.2*FPS)): frames.append(end_frame(j/(2.2*FPS)))
os.makedirs(os.path.dirname(OUT),exist_ok=True)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','16','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for f in frames: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print(len(frames)/FPS,'s',OUT)
