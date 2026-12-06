from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import os
H='/home/user/KDV/'; F=H+'tools/reel/assets/fonts/'; S=H+'ops/marketing/ads/new_creatives_2026-12-06/'
AL=(247,242,234); ES=(36,28,22); CO=(160,98,58)
fr=lambda n,s: ImageFont.truetype(F+f'f{n}.ttf',s)  # 0 it,1 semi,2 xbold,3 inter,4 interbold
W,Hh=1080,1350
def canvas(bg): return Image.new('RGB',(W,Hh),bg)
def ctext(d,y,t,font,fill,sp=0):
    if sp:
        w=sum(d.textlength(c,font=font)+sp for c in t)-sp; x=(W-w)/2
        for c in t: d.text((x,y),c,font=font,fill=fill); x+=d.textlength(c,font=font)+sp
    else:
        w=d.textlength(t,font=font); d.text(((W-w)/2,y),t,font=font,fill=fill)
def wm(d,y,fill): ctext(d,y,'KORDOVAN',fr(4,26),fill,sp=9)
def panel(im,box,photo,bg=AL,fit='contain',pad=20,shadow=True):
    x0,y0,x1,y1=box; w,h=x1-x0,y1-y0
    if shadow:
        sh=Image.new('RGBA',(W,Hh),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0+14,y0+16,x1+14,y1+16),24,fill=(0,0,0,90))
        sh=sh.filter(ImageFilter.GaussianBlur(14)); im.paste(sh,(0,0),sh)
    p=Image.new('RGB',(w,h),bg); ph=photo.copy()
    if fit=='cover':
        r=max(w/ph.width,h/ph.height)
    else: r=min((w-2*pad)/ph.width,(h-2*pad)/ph.height)
    ph=ph.resize((int(ph.width*r),int(ph.height*r)),Image.LANCZOS)
    # multiply so white photo background melts into panel colour
    base=Image.new('RGB',ph.size,bg); ph=ImageChops.multiply(ph,base) if bg!=(255,255,255) else ph
    p.paste(ph,((w-ph.width)//2,(h-ph.height)//2))
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w,h),24,fill=255)
    im.paste(p,(x0,y0),m)
def trim(im,th=235,m=30):
    g=ImageChops.invert(im.convert('L')).point(lambda v:255 if v>255-th+200 else 0)
    bb=g.getbbox(); 
    return im.crop((max(bb[0]-m,0),max(bb[1]-m,0),min(bb[2]+m,im.width),min(bb[3]+m,im.height))) if bb else im
L=lambda f: Image.open(S+'src/'+f).convert('RGB')

# 1 JACKET SIZE
im=canvas(AL); d=ImageDraw.Draw(im)
ctext(d,64,'Your size in',fr(1,92),ES); ctext(d,160,'10 seconds.',fr(1,92),ES)
ctext(d,282,'THE ICONIC  ·  MADE TO YOUR SIZE',fr(4,24),CO,sp=5)
panel(im,(250,340,830,1010),L('ic2.png'),bg=(238,229,214),fit='cover',shadow=True)
steps=[('1','Measure your chest over a thin shirt'),('2','Match it to the size chart'),('3','Between sizes? Take the larger')]
y=1050
for n,t in steps:
    d.ellipse((150,y,200,y+50),outline=CO,width=3); d.text((175-d.textlength(n,font=fr(1,28))/2,y+7),n,font=fr(1,28),fill=CO)
    d.text((228,y+9),t,font=fr(3,32),fill=ES); y+=68
wm(d,1272,ES); im.save(S+'ad1_jacket_size_in_10_seconds.jpg',quality=93)

# 2 GLOVES COMPARE
im=canvas(ES); d=ImageDraw.Draw(im)
ctext(d,56,'Not all winter gloves',fr(1,70),AL); ctext(d,136,'are leather.',fr(1,70),AL)
panel(im,(80,250,1000,640),trim(L('gb1.jpg')),bg=AL,fit='contain',pad=14)
cx1,cx2=80,560
d.text((cx1+10,676),'TYPICAL KNIT GLOVES',font=fr(4,24),fill=(150,140,128))
d.text((cx2+10,676),'KORDOVAN  ·  RS 1,950',font=fr(4,24),fill=CO)
d.line((540,676,540,1050),fill=(70,58,48),width=2)
rows=[('Knit fabric','Genuine sheep leather'),('Often no grip patch','Non-slip palm patch'),('Plain stretch cuff','Adjustable wrist strap')]
y=730
for a,b in rows:
    d.text((cx1+10,y),'–  '+a,font=fr(3,31),fill=(150,140,128))
    d.text((cx2+10,y),'✓',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',32),fill=CO)
    d.text((cx2+54,y),b,font=fr(3,31),fill=AL); y+=118
ctext(d,1215,'Handcrafted in Pakistan  ·  Free delivery over Rs 5,500',fr(3,25),(190,178,160))
wm(d,1272,AL); im.save(S+'ad2_gloves_not_all_leather.jpg',quality=93)

# 3 TEXTURE
g=L('gb1.jpg'); crop=g.crop((120,380,1250,1500))
im=canvas(AL); d=ImageDraw.Draw(im)
ctext(d,60,'You can feel',fr(1,96),ES); ctext(d,160,'real leather.',fr(1,96),ES)
panel(im,(110,300,970,1090),crop,bg=AL,fit='cover')
ctext(d,1120,'Genuine sheep leather  ·  Fleece-lined  ·  Rs 1,950',fr(3,29),ES)
ctext(d,1172,'Made in Pakistan. Free delivery over Rs 5,500.',fr(3,26),CO)
wm(d,1272,ES); im.save(S+'ad3_gloves_feel_texture.jpg',quality=93)

# 4 FIRST COLD MORNING
im=canvas(ES); d=ImageDraw.Draw(im)
ctext(d,60,'First cold morning?',fr(1,86),AL); ctext(d,160,'Hands: ready.',fr(0,86),CO)
panel(im,(110,300,970,1030),trim(L('k1.jpg')),bg=AL,fit='contain',pad=24)
ctext(d,1062,'Fleece-lined sheep leather gloves.',fr(3,32),AL)
ctext(d,1112,'Non-slip palm patch for the wheel or handlebar.',fr(3,27),(205,192,174))
ctext(d,1168,'Rs 1,950  ·  Free delivery over Rs 5,500',fr(4,27),CO)
wm(d,1272,AL); im.save(S+'ad4_gloves_first_cold_morning.jpg',quality=93)
