import sys;sys.path.insert(0,'/tmp/stories')
from build import *
import numpy as np
P=lambda k:'/tmp/stories/prod/%s.img'%k
def cut(k,**kw):
    c=cutout(P(k),**kw);a=np.array(c)
    if k.startswith('gloves'): return c
    cream=(a[:,:,0]>175)&(a[:,:,1]>155)&(a[:,:,2]>135)&(a[:,:,0]-a[:,:,2]<60)&(a[:,:,3]>0)
    a[cream,3]=0
    al=Image.fromarray(a[:,:,3]).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1))
    a[:,:,3]=np.array(al);c=Image.fromarray(a);return c.crop(c.getbbox())
def fr(sz):return (FR,sz)
def it(sz):return (INTER,sz)
def base(k):
    return bgfit('/tmp/stories/bg%02d.jpg'%k).convert('RGBA')
def grad(c1,c2):
    a=np.zeros((H,W,3),'float');
    for i in range(3):a[:,:,i]=np.linspace(c1[i],c2[i],H)[:,None]
    a+=np.random.normal(0,3,(H,W,1));return Image.fromarray(np.clip(a,0,255).astype('uint8')).convert('RGBA')
def day(n):
    L=[];lg=ALAB;cv=None
    if n==1: cv=base(1);place(cv,cut('mocha'),540,1050,.5);L=[("Warm December. Real leather.",fr(72),ALAB,520)]
    if n==4: cv=base(4);L=[("Jummah Mubarak.",fr(76),ALAB,520)]
    if n==6: cv=base(6);place(cv,cut('glovesbrown'),540,1000,.45);L=[("Cold hands, sorted.",fr(76),ALAB,520)]
    if n==7: cv=base(7);place(cv,cut('executive'),540,1000,.55,hmax=900);L=[("Carry your Monday.",fr(76),ESP,480)];lg=ESP
    if n==9: cv=base(9);place(cv,cut('moneyclip'),440,1000,.55,hmax=900);L=[("Zero bulk.",fr(76),ESP,480)];lg=ESP
    if n==12: cv=base(12);place(cv,cut('plainbifold'),540,1150,.55);L=[("Shaadi season, sorted.",fr(72),ALAB,480)]
    if n==14: cv=base(14);place(cv,cut('ceo'),420,1330,.45,hmax=620);L=[("Commute-ready.",fr(76),ESP,470)];lg=ESP
    if n==16: cv=base(16);place(cv,cut('iconic'),540,1080,.6,hmax=820);L=[("Made to your size.",fr(70),ALAB,470),("Cut for you. About 3 weeks to your door.",it(34),ALAB,580)]
    if n==17: cv=base(17);place(cv,cut('luke'),540,1050,.5,angle=-6);L=[("Slim. Vertical. Sorted.",fr(72),ALAB,480)]
    if n==18: cv=base(18);place(cv,cut('mocha'),500,1180,.45);L=[("Friday, slowed down.",fr(70),ALAB,480)]
    if n==20: cv=base(20);place(cv,cut('aristocrat'),540,1100,.5);L=[("Abbu ke liye.",fr(76),ALAB,480)]
    if n==21: cv=base(21);place(cv,cut('truckkr'),540,1150,.5);L=[("Road-ready.",fr(76),ALAB,480)]
    if n==22:
        c=cut('spy');c=c.crop((0,0,c.width,int(c.height*.55)));cv=base(22);place(cv,c,540,1050,.75,angle=18);L=[("Why 3 weeks?",fr(76),ALAB,470),("Because each jacket is cut for you.",it(34),ALAB,590)]
    if n==23: cv=base(23);place(cv,cut('beyond'),540,1050,.55,hmax=900);L=[("Weekend, sorted.",fr(76),ESP,480)];lg=ESP
    if n==25: cv=grad((0x1F,0x4D,0x3A),(0xF4,0xF1,0xEC));place(cv,cut('plainbifold'),540,1200,.45);L=[("Made in Pakistan. Carried with pride.",fr(64),ALAB,480)]
    if n==26:
        cv=grad((0xF4,0xF1,0xEC),(0xE6,0xE1,0xD8))
        b=cut('plainbifold').filter(ImageFilter.GaussianBlur(7));place(cv,b,780,1150,.5,angle=8)
        place(cv,cut('razor'),400,1100,.42,hmax=800);L=[("One upgrade for 2027.",fr(70),ESP,470)];lg=ESP
    if n==28: cv=base(28);place(cv,cut('clifford'),540,1000,.55);L=[("Make an entrance.",fr(76),ALAB,480)]
    if n==29: cv=base(29);place(cv,cut('glovesblack'),540,1150,.55);L=[("Soft where it counts.",fr(72),ALAB,480)]
    if n==30:
        cv=base(30)
        place(cv,cut('belt'),380,1180,.34,hmax=560,angle=-10);place(cv,cut('glovesbrown'),700,1120,.36)
        place(cv,cut('aristocrat'),400,1020,.3);place(cv,cut('fanny'),690,1330,.38)
        L=[("Thank you, Pakistan.",fr(76),ALAB,470),("See you in 2027.",it(36),BRASS,590)]
    light=L[0][2]==ESP
    text(cv,L,grad=True,amax=(125 if n==4 else 190 if n in (1,12,20,21,30) else 150),gcol=((247,242,234) if light else (0,0,0)));logo(cv,lg,320,100)
    import os;os.makedirs('/tmp/stories/out',exist_ok=True)
    cv.convert('RGB').save('/tmp/stories/out/DEC_story%02d.jpg'%n,quality=93)
if __name__=="__main__":
    for n in map(int,sys.argv[1:]):day(n)
