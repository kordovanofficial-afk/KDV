#!/usr/bin/env python3
"""New Year 'box flash' v2: macro close-ups of real product photos in a hairline box, KORDOVAN centred. Silent."""
import sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
W,H,FPS=1080,1920,30
BG=(14,12,10); CREAM=(247,242,234); COG=(201,132,88)
FD='tools/reel/assets/fonts/'
SRC,OUT=sys.argv[1],sys.argv[2]
IN=lambda s: ImageFont.truetype(FD+'f3.ttf',s); INB=lambda s: ImageFont.truetype(FD+'f4.ttf',s)
FRI=lambda s: ImageFont.truetype(FD+'f0.ttf',s)
# (file, centre x, centre y, zoom over cover fit)
SHOTS=[('mm4',.5,.5,1.0),('dv4',.5,.5,1.0),('nf4',.5,.5,1.0),('rz4',.5,.45,1.0),
       ('sr4',.5,.5,1.0),('sr4',.55,.06,1.9),('nf4',.3,.72,1.8),('mm4',.2,.85,1.9)]
BX=860; X0=(W-BX)//2; Y0=(H-BX)//2
def load(n): return Image.open(f'{SRC}/{n}.img').convert('RGB')
def crop(im,cx,cy,z,s):
    r=max(s/im.width,s/im.height)*z
    big=im.resize((int(im.width*r*1.12),int(im.height*r*1.12)),Image.LANCZOS)  # 12% headroom for push-in
    x=int(cx*big.width); y=int(cy*big.height)
    l=min(max(0,x-int(s*.56)),big.width-int(s*1.12)); t=min(max(0,y-int(s*.56)),big.height-int(s*1.12))
    return big.crop((l,t,l+int(s*1.12),t+int(s*1.12)))
def vignette(s):
    v=Image.new('L',(s,s),0); d=ImageDraw.Draw(v)
    for i in range(0,s//2,4): d.ellipse([i,i,s-i,s-i],fill=int(255*min(1,(i/(s*.5))**.6)))
    return v.filter(ImageFilter.GaussianBlur(40))
VIG=vignette(BX)
def spaced(d,txt,font,cx,cy,fill,sp):
    ws=[d.textlength(c,font=font) for c in txt]; tot=sum(ws)+sp*(len(txt)-1); x=cx-tot/2
    a,dd=font.getmetrics()
    for c,w in zip(txt,ws): d.text((x,cy-(a+dd)/2),c,font=font,fill=fill); x+=w+sp
ease=lambda t: 1-(1-max(0,min(1,t)))**3
pre=[crop(load(n),cx,cy,z,BX) for n,cx,cy,z in SHOTS]
def shot(i,t):  # t 0..1 within shot: slow push-in
    base=pre[i]; sc=1.0+0.07*t; w=int(base.width/sc*1.0)
    # centre crop of base to BX/sc*1.12 region then resize to BX
    cw=int(base.width/(1.12*sc)*1.0)*1
    cw=int(BX*1.12/sc); l=(base.width-cw)//2; tp=(base.height-cw)//2
    im=base.crop((l,tp,l+cw,tp+cw)).resize((BX,BX),Image.LANCZOS)
    im=ImageEnhance.Brightness(im).enhance(0.8)
    dark=Image.new('RGB',(BX,BX),BG); im=Image.composite(im,dark,VIG.point(lambda p:int(120+p*0.53)))
    f=Image.new('RGB',(W,H),BG); f.paste(im,(X0,Y0)); d=ImageDraw.Draw(f)
    d.rectangle([X0,Y0,X0+BX,Y0+BX],outline=CREAM,width=2)
    spaced(d,'KORDOVAN',INB(70),W/2,H/2,CREAM,30)
    return f
def end(t):
    f=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(f)
    d.rectangle([X0,Y0,X0+BX,Y0+BX],outline=CREAM,width=2)
    a=lambda c,k: tuple(int(BG[i]+(c[i]-BG[i])*max(0,min(1,k))) for i in range(3))
    spaced(d,'KORDOVAN',INB(70),W/2,H/2-60,a(CREAM,t*3),30)
    d.line([W/2-60,H/2+10,W/2+60,H/2+10],fill=a(COG,(t-.2)*3),width=2)
    spaced(d,'HAPPY NEW YEAR',IN(26),W/2,H/2+62,a(CREAM,(t-.35)*3),14)
    d.text((W/2,H/2+170),'2027',font=FRI(120),fill=a(COG,(t-.5)*2.5),anchor='mm')
    return f
frames=[]
n=int(.8*FPS)
for i in range(n):
    f=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(f); h=int(BX*ease(i/(n-1)))
    d.rectangle([W//2-h//2,H//2-h//2,W//2+h//2,H//2+h//2],outline=CREAM,width=2)
    if i>n*.5: spaced(d,'KORDOVAN',INB(70),W/2,H/2,tuple(int(BG[k]+(CREAM[k]-BG[k])*(i-n*.5)/(n*.5)) for k in range(3)),30)
    frames.append(f)
per=int(.6*FPS)
for i in range(len(SHOTS)):
    for j in range(per): frames.append(shot(i,j/per))
for j in range(int(3.0*FPS)): frames.append(end(j/(2.0*FPS)))
os.makedirs(os.path.dirname(OUT),exist_ok=True)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','15','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for f in frames: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print(len(frames)/FPS,'s')
