from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter
H='/home/user/KDV/'; F=H+'tools/reel/assets/fonts/'; D=H+'ops/marketing/ads/gloves_black_2026-12-28/'
AL=(247,242,234); ES=(36,28,22); CO=(160,98,58)
fr=lambda n,s: ImageFont.truetype(F+f'f{n}.ttf',s)
W,Hh=1080,1350
im=Image.new('RGB',(W,Hh),ES); d=ImageDraw.Draw(im)
def ct(y,t,font,fill,sp=0):
    if sp:
        w=sum(d.textlength(c,font=font)+sp for c in t)-sp; x=(W-w)/2
        for c in t: d.text((x,y),c,font=font,fill=fill); x+=d.textlength(c,font=font)+sp
    else: d.text(((W-d.textlength(t,font=font))/2,y),t,font=font,fill=fill)
ct(70,'Cold hands know.',fr(1,92),AL)
ct(190,'GENUINE SHEEP LEATHER  ·  BLACK',fr(4,26),CO,sp=5)
ph=Image.open(D+'src_black_catalogue.jpg').convert('RGB')
# crop to the gloves (photo is mostly white space)
ph=ph.crop((60,740,1840,2000)); ph=ImageChops.multiply(ph,Image.new("RGB",ph.size,AL))
x0,y0,x1,y1=90,270,990,1050; w,h=x1-x0,y1-y0
r=min((w-30)/ph.width,(h-30)/ph.height)
ph=ph.resize((int(ph.width*r),int(ph.height*r)),Image.LANCZOS)
p=Image.new('RGB',(w,h),AL); p.paste(ph,((w-ph.width)//2,(h-ph.height)//2))
m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w,h),24,fill=255)
sh=Image.new('RGBA',(W,Hh),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0+12,y0+14,x1+12,y1+14),24,fill=(0,0,0,110))
sh=sh.filter(ImageFilter.GaussianBlur(14)); im.paste(sh,(0,0),sh)
im.paste(p,(x0,y0),m)
rows=['Soft leather that keeps the wind out','Adjustable wrist strap that seals the cold','Size chart on the product page']
y=1090
for t in rows:
    d.text((150,y),'✓',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',32),fill=CO)
    d.text((200,y),t,font=fr(3,32),fill=AL); y+=58
ct(1272,'KORDOVAN',fr(4,26),AL,sp=9)
im.save(D+'ad_gloves_black_coldhands_4x5.jpg',quality=93)
