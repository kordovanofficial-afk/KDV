# Armour cinematic v2: slow motion, slow push-ins, dip transitions, refined type, score+foley mux. ffmpeg only.
import subprocess, sys
SRC="/tmp/ad/src.mp4"; FONT="/home/user/KDV/ops/marketing/creative/fonts/Fraunces-500.ttf"
INTER="/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf"
# (src_start, src_end, speed)  speed<1 = slow motion
SEGS=[(2.0,3.7,0.6),(18.5,21.0,0.8),(30.5,33.5,1.0),(36.5,39.5,1.0),(63.0,67.0,0.8)]
XF=0.4
GRADE=("eq=contrast=1.12:saturation=0.9:gamma=0.95,"
       "colorbalance=rs=-0.04:gs=-0.01:bs=0.05:rm=0.03:bm=-0.03:rh=0.07:gh=0.02:bh=-0.06,"
       "curves=all='0/0.04 0.45/0.43 1/0.96',vignette=PI/4.6,unsharp=5:5:0.8")
def seg(i,a,b,sp,fmt):
    W,H=(1080,1350) if fmt=="45" else (1080,1920)
    dur=(b-a)/sp; frames=int(dur*30)
    trf=f"t_{i}.trf"
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(a),"-to",str(b),"-i",SRC,"-vf",f"vidstabdetect=shakiness=8:accuracy=15:result={trf}","-f","null","-"],check=True)
    stab=f"vidstabtransform=input={trf}:smoothing=40:zoom=4:optzoom=0:interpol=bicubic:crop=black"
    slow=f"setpts=PTS/{sp},framerate=fps=30:interp_start=0:interp_end=255:scene=100," if sp!=1.0 else "fps=30,"
    if fmt=="45":
        comp=(f"[0:v]{stab},{slow}split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=45,eq=brightness=-0.22[bg];"
              f"[b]scale=-2:{H}:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2")
    else:
        comp=f"[0:v]{stab},{slow}scale={W}:{H}:flags=lanczos"
    fc=f"{comp},{GRADE},format=yuv420p[v]"
    out=f"s{fmt}_{i}.mp4"
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(a),"-to",str(b),"-i",SRC,"-filter_complex",fc,"-map","[v]","-frames:v",str(frames),"-an","-c:v","libx264","-crf","15","-preset","veryfast",out],check=True)
    return out,frames/30
from PIL import ImageFont
def fit(s,size,font,maxw=880):
    while size>20 and ImageFont.truetype(font,size).getlength(s)>maxw: size-=2
    return size
def txt(s,t0,t1,y,size,color="F7F2EA",font=FONT,fi=0.9,fo=0.6,spacing=0):
    size=fit(s,size,font)
    s=s.replace(":","\\:").replace("'","\u2019")
    al=f"if(lt(t,{t0}),0,if(lt(t,{t0+fi}),(t-{t0})/{fi},if(lt(t,{t1-fo}),1,if(lt(t,{t1}),({t1}-t)/{fo},0))))"
    return (f"drawtext=fontfile={font}:text='{s}':fontsize={size}:fontcolor=0x{color}:x=(w-text_w)/2:y={y}:alpha='{al}':"
            f"shadowcolor=0x000000B0:shadowx=2:shadowy=4")
def rule(t0,t1,y,w,H,W=1080):
    al=f"if(lt(t,{t0}),0,if(lt(t,{t0+0.9}),(t-{t0})/0.9,if(lt(t,{t1-0.6}),1,if(lt(t,{t1}),({t1}-t)/0.6,0))))"
    return f"drawbox=x={(W-w)//2}:y={y}:w={w}:h=2:color=0xC08B5C@1:t=fill:enable='between(t,{t0},{t1})'"
def gradient(W,H,fmt):
    from PIL import Image
    im=Image.new("RGBA",(W,H),(0,0,0,0)); px=im.load()
    for y in range(H):
        a=0
        if y<H*0.30: a=max(a,int(200*(1-y/(H*0.30))**1.7))
        if y>H*0.62: a=max(a,int(238*((y-H*0.62)/(H*0.38))**1.25))
        for x in range(W): px[x,y]=(0,0,0,min(a,238))
    im.save(f"grad_{fmt}.png")
def build(fmt):
    H=1350 if fmt=="45" else 1920; W=1080
    gradient(W,H,fmt)
    files=[seg(i,*s,fmt) for i,s in enumerate(SEGS)]
    inputs=[]
    for f,_ in files: inputs+=["-i",f]
    inputs+=["-i",f"grad_{fmt}.png"]; n=len(files)
    chain="";prev="[0:v]";t=files[0][1];st=[0.0]
    for i in range(1,n):
        off=t-XF; chain+=f"{prev}[{i}:v]xfade=transition=fadeblack:duration={XF}:offset={off:.2f}[x{i}];"; prev=f"[x{i}]"; st.append(off); t=off+files[i][1]
    total=t; chain+=f"{prev}[{n}:v]overlay=0:0[g];"
    s=lambda f:int(H*f)
    z=lambda f:int(1350*f)   # font sizes: same pixels in both formats
    price=("drawbox=x=90:y="+str(s(.885))+":w=900:h="+str(s(.058))+":color=0x000000@0.55:t=fill:enable='gte(t,3.4)',"
           "drawbox=x=90:y="+str(s(.885))+":w=900:h="+str(s(.058))+":color=0xC08B5C@0.9:t=2:enable='gte(t,3.4)'")
    tx=[txt("Two phones.",0.0,4.6,s(.07),z(.072),fi=0.01),
        txt("One pocket.",0.0,4.6,s(.145),z(.072),"E0A874",fi=0.01),
        txt("Still carrying two phones in two pockets?",1.6,4.8,s(.235),z(.034),"F7F2EA",FONT,fi=0.7),
        price,
        txt("Rs 5,850   \u00b7   Cash on delivery   \u00b7   Free delivery",3.4,total-0.3,s(.899),z(.03),"F7F2EA",INTER,fi=0.6),
        txt("Fits up to iPhone 17 Pro Max",st[1]+0.6,st[1]+2.7,s(.83),z(.038),"E0A874",INTER),
        txt("Notepad  \u00b7  Pen",st[2]+0.4,st[2]+2.8,s(.83),z(.04),font=INTER),
        txt("Cards  \u00b7  Cash",st[3]+0.4,st[3]+2.8,s(.83),z(.04),font=INTER),
        txt("THE ARMOUR",st[4]+0.4,total-0.3,s(.675),z(.088),fi=1.0),
        rule(st[4]+0.9,total-0.3,s(.775),260,H),
        txt("Genuine cow leather",st[4]+1.0,total-0.3,s(.79),z(.036),"E0A874",INTER),
        txt("Order now. Pay at your door.",st[4]+1.5,total-0.3,s(.83),z(.04),"F7F2EA",INTER),
        txt("K O R D O V A N",st[4]+2.0,total-0.3,s(.955),z(.028),"E0A874",INTER)]
    fc=chain+"[g]"+",".join(tx)+",noise=alls=7:allf=t,fade=t=in:st=0:d=0.25,fade=t=out:st="+f"{total-0.9:.2f}:d=0.9,format=yuv420p[v]"
    silent=f"silent_{fmt}.mp4"
    subprocess.run(["ffmpeg","-loglevel","error","-y",*inputs,"-filter_complex",fc,"-map","[v]","-an","-c:v","libx264","-crf","22","-preset","medium",silent],check=True)
    out=f"Armour_cinematic_v4_{'4x5' if fmt=='45' else '9x16'}.mp4"
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",silent,"-c:v","copy","-an","-movflags","+faststart",out],check=True)
    print(out,round(total,2),"s"); return total
tot=build(sys.argv[1] if len(sys.argv)>1 else "45")
