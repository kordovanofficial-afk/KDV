import json,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920
FR='/home/user/KDV/ops/marketing/creative/fonts/Fraunces-500.ttf'
INTER='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
ALAB=(0xF7,0xF2,0xEA);ESP=(0x24,0x1C,0x16);BRASS=(0xB0,0x89,0x4F)
def cutout(path,thresh=38):
    im=Image.open(path).convert('RGB');w,h=im.size
    if max(w,h)>1500:
        s=1400/max(w,h);im=im.resize((int(w*s),int(h*s)),Image.LANCZOS)
    m=im.copy();bg=(255,0,255)
    for pt in [(0,0),(m.width-1,0),(0,m.height-1),(m.width-1,m.height-1),(m.width//2,0),(m.width//2,m.height-1),(0,m.height//2),(m.width-1,m.height//2)]:
        if m.getpixel(pt)!=bg: ImageDraw.floodfill(m,pt,bg,thresh=thresh)
    a=np.array(m);mask=~((a[:,:,0]==255)&(a[:,:,1]==0)&(a[:,:,2]==255))
    mk=Image.fromarray((mask*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.4))
    out=im.convert('RGBA');out.putalpha(mk);return out.crop(out.getbbox())
def bgfit(path):
    im=Image.open(path).convert('RGB').resize((1920,1920),Image.LANCZOS).crop((420,0,1500,1920))
    n=np.random.normal(0,5,(H,W,1));a=np.clip(np.array(im).astype(float)+n,0,255).astype('uint8')
    return Image.fromarray(a)
def shadow(canvas,prod,x,y):
    sh=Image.new('RGBA',canvas.size,(0,0,0,0))
    a=prod.split()[3].point(lambda v:int(v*0.55))
    blob=Image.new('RGBA',prod.size,(0,0,0,255));blob.putalpha(a)
    sh.paste(blob,(x+10,y+int(prod.height*0.03)),blob)
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
def place(canvas,prod,cx,cy,wpct,hmax=None,angle=0):
    if angle: prod=prod.rotate(angle,expand=True,resample=Image.BICUBIC)
    sc=(W*wpct)/prod.width
    if hmax and prod.height*sc>hmax: sc=hmax/prod.height
    p=prod.resize((int(prod.width*sc),int(prod.height*sc)),Image.LANCZOS)
    x=int(cx-p.width/2);y=int(cy-p.height/2)
    shadow(canvas,p,x,y);canvas.alpha_composite(p,(x,y))
def text(canvas,lines,grad=True,amax=150,gcol=(0,0,0)):
    if grad:
        ys=[l[3] for l in lines];top=min(ys)-230;bot=max(ys)+180
        g=Image.new('RGBA',canvas.size,(0,0,0,0));gd=ImageDraw.Draw(g)
        for yy in range(int(top),int(bot)):
            t=1-abs((yy-(top+bot)/2)/((bot-top)/2));gd.line([(0,yy),(W,yy)],fill=gcol+(int(amax*np.sin(t*1.5708)),))
        canvas.alpha_composite(g)
    d=ImageDraw.Draw(canvas)
    for s,font,col,y in lines:
        sz=font[1]
        f=ImageFont.truetype(font[0],sz)
        while d.textlength(s,font=f)>W-110: sz-=2;f=ImageFont.truetype(font[0],sz)
        sw=2 if font[0]==FR else 0
        d.text((W/2,y),s,font=f,fill=col,anchor='mm',stroke_width=sw,stroke_fill=col)
def logo(canvas,col,y=320,w=100):
    l=Image.open('/home/user/KDV/ops/marketing/video/film_assets/kordovan_horse_logo.png').convert('L').resize((w,w),Image.LANCZOS)
    lg=Image.new('RGBA',(w,w),col+(255,));lg.putalpha(l.point(lambda v:255-v));canvas.alpha_composite(lg,(W//2-w//2,y-w//2))
