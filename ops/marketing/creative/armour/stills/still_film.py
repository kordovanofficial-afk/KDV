# Cinematic film from stills (free: PIL + numpy + ffmpeg). Sub-pixel smooth camera moves (no zoompan jitter).
# usage: python3 still_film.py out.mp4 4x5|9x16 "line of text or -" img1 img2 ...
import sys, subprocess, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONT="/home/user/KDV/ops/marketing/creative/fonts/Fraunces-500.ttf"
out,fmt,line=sys.argv[1],sys.argv[2],sys.argv[3]; imgs=sys.argv[4:]
W,H=(1080,1350) if fmt=="4x5" else (1080,1920); FPS=30; SHOT=3.6; XF=0.9
rng=np.random.default_rng(3)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def load(p):
    im=Image.open(p).convert("RGB"); w,h=im.size; r=W/H
    if w/h>r: nw=int(h*r); im=im.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
    else: nh=int(w/r); im=im.crop((0,(h-nh)//2,w,(h-nh)//2+nh))
    return im.resize((int(W*1.5),int(H*1.5)),Image.LANCZOS)      # headroom for the push, still sharp
shots=[load(p) for p in imgs]
moves=[(1.0,1.085,0.0,-0.01),(1.08,1.0,0.01,0.0),(1.0,1.07,-0.012,0.006),(1.07,1.0,0.0,-0.008),(1.0,1.09,0.008,0.0)]
def frame(si,t):    # t seconds inside shot
    im=shots[si]; z0,z1,dx,dy=moves[si%len(moves)]; k=ease(t/(SHOT+XF))
    z=z0+(z1-z0)*k; iw,ih=im.size; cw,ch=iw/z,ih/z
    cx=iw/2+dx*iw*k; cy=ih/2+dy*ih*k
    cx=min(max(cx,cw/2),iw-cw/2); cy=min(max(cy,ch/2),ih-ch/2)
    box=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2)
    return np.asarray(im.resize((W,H),Image.LANCZOS,box=box),dtype=np.float32)
yy,xx=np.mgrid[0:H,0:W]; vig=1-0.38*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)**1.2; vig=np.clip(vig,0.45,1)[...,None]
particles=np.stack([rng.random(70)*W,rng.random(70)*H,rng.random(70)*0.6+0.4,rng.random(70)*1.5+0.8],1)
def dust(t):
    layer=Image.new("L",(W,H),0); d=ImageDraw.Draw(layer)
    for x,y,sp,r in particles:
        px=(x+8*math.sin(t*0.4+y))%W; py=(y-30*sp*t)%H; a=int(70+60*math.sin(t*1.3+x))
        d.ellipse((px-r,py-r,px+r,py+r),fill=a)
    return np.asarray(layer.filter(ImageFilter.GaussianBlur(1.2)),dtype=np.float32)[...,None]/255
def sweep(t,dur):   # slow soft highlight crossing the frame
    p=(t/dur)*1.6-0.3; d=(xx/W*0.8+yy/H*0.6)-p*1.4; return (np.exp(-(d/0.12)**2)*0.07)[...,None]
tfont=ImageFont.truetype(FONT,int(1350*0.046))
def text_layer(s,alpha,y):
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); tr=6
    wd=sum(d.textlength(c,font=tfont)+tr for c in s)-tr; x=(W-wd)/2
    for c in s: d.text((x,y),c,font=tfont,fill=(247,242,234,int(255*alpha))); x+=d.textlength(c,font=tfont)+tr
    return lay
def grade(a):
    a=a*vig; a=(a-128)*1.1+128-6           # contrast, deeper blacks
    lum=a.mean(2,keepdims=True); a=lum+(a-lum)*0.9   # slightly desaturated
    a[...,0]*=1.04; a[...,2]*=0.93                    # warm
    return a
n=len(shots); total=n*SHOT+XF; nf=int(total*FPS)
p=subprocess.Popen(["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-an","-c:v","libx264","-crf","17","-preset","medium","-pix_fmt","yuv420p","-movflags","+faststart",out],stdin=subprocess.PIPE)
for f in range(nf):
    t=f/FPS; si=min(int(t//SHOT),n-1); ts=t-si*SHOT
    a=frame(si,ts)
    if si<n-1 and ts>SHOT-XF:    # dissolve into next shot
        b=frame(si+1,ts-SHOT); m=ease((ts-(SHOT-XF))/XF); a=a*(1-m)+b*m
    a=grade(a)+sweep(t,total)*255+dust(t)*255*0.35
    a+=rng.normal(0,3.2,(H,W,1)).astype(np.float32)
    fade=ease(t/0.9)*ease((total-t)/1.1); a*=fade
    img=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    if line!="-" and 1.0<t<5.2:
        al=ease((t-1.0)/1.0)*ease((5.2-t)/0.8); img=Image.alpha_composite(img.convert("RGBA"),text_layer(line,al,int(H*0.09))).convert("RGB")
    p.stdin.write(img.tobytes())
p.stdin.close(); p.wait(); print(out,round(total,1),"s")
