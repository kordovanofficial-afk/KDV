# Cinematic Armour ad edit (free: ffmpeg only). Source = Founder's silent walkthrough clip.
import subprocess, os, sys
SRC="/tmp/ad/src.mp4"; FONT="/home/user/KDV/ops/marketing/creative/fonts/Fraunces-500.ttf"
INTER="/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf"
SEGS=[(0.5,4.5),(17.5,21.5),(30,34.5),(35.5,40),(55,59),(63,68)]   # (start,end) in source seconds
XF=0.4
GRADE=("eq=contrast=1.10:saturation=0.92:gamma=0.96,"
       "colorbalance=rs=-0.03:gs=-0.01:bs=0.04:rm=0.02:bm=-0.02:rh=0.06:gh=0.02:bh=-0.05,"
       "curves=all='0/0.03 0.5/0.48 1/0.97',vignette=PI/5,unsharp=5:5:0.7")
def seg(i,a,b,fmt):
    W,H=(1080,1350) if fmt=="45" else (1080,1920)
    if fmt=="45":
        fc=(f"[0:v]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=40,eq=brightness=-0.18[bg];"
            f"[b]scale=-2:{H}:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,fps=30,{GRADE},format=yuv420p[v]")
    else:
        fc=f"[0:v]scale={W}:{H}:flags=lanczos,fps=30,{GRADE},format=yuv420p[v]"
    out=f"seg{fmt}_{i}.mp4"
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(a),"-to",str(b),"-i",SRC,"-filter_complex",fc,"-map","[v]","-an","-c:v","libx264","-crf","15","-preset","veryfast",out],check=True)
    return out,b-a
def txt(s,t0,t1,y,size,color="F7F2EA",font=FONT,fi=0.5,fo=0.4):
    s=s.replace(":","\\:").replace("'","\u2019")
    al=f"if(lt(t,{t0}),0,if(lt(t,{t0+fi}),(t-{t0})/{fi},if(lt(t,{t1-fo}),1,if(lt(t,{t1}),({t1}-t)/{fo},0))))"
    return (f"drawtext=fontfile={font}:text='{s}':fontsize={size}:fontcolor=0x{color}:x=(w-text_w)/2:y={y}:alpha='{al}':"
            f"shadowcolor=0x000000AA:shadowx=2:shadowy=3")
def gradient(W,H,fmt):
    from PIL import Image
    im=Image.new("RGBA",(W,H),(0,0,0,0)); px=im.load()
    for y in range(H):
        a=0
        if y<H*0.30: a=max(a,int(210*(1-y/(H*0.30))**1.6))
        if y>H*0.64: a=max(a,int(235*((y-H*0.64)/(H*0.36))**1.3))
        for x in range(W): px[x,y]=(0,0,0,min(a,235))
    im.save(f"grad_{fmt}.png")
def build(fmt):
    H=1350 if fmt=="45" else 1920; W=1080
    gradient(W,H,fmt)
    files=[seg(i,a,b,fmt) for i,(a,b) in enumerate(SEGS)]
    inputs=[]
    for f,_ in files: inputs+=["-i",f]
    inputs+=["-i",f"grad_{fmt}.png"]
    n=len(files)
    chain="";prev="[0:v]";t=files[0][1];starts=[0.0]
    for i in range(1,n):
        off=t-XF; chain+=f"{prev}[{i}:v]xfade=transition=fade:duration={XF}:offset={off:.2f}[x{i}];"; prev=f"[x{i}]"; starts.append(off); t=off+files[i][1]
    total=t
    chain+=f"{prev}[{n}:v]overlay=0:0[g];"
    s=lambda f:int(H*f)
    st=starts
    tx=[txt("Two phones.",0.4,3.6,s(.07),s(.075)),
        txt("One pocket.",1.3,3.6,s(.15),s(.075),"E0A874"),
        txt("Two phone slots.",st[1]+0.5,st[1]+3.5,s(.08),s(.062)),
        txt("Glasses. Notepad. Pen.",st[2]+0.4,st[2]+4.0,s(.08),s(.052)),
        txt("Cards. Cash. Notes.",st[3]+0.4,st[3]+4.0,s(.08),s(.052)),
        txt("Everything in its place.",st[4]+0.4,st[4]+3.6,s(.08),s(.052)),
        txt("THE ARMOUR",st[5]+0.4,total-0.2,s(.775),s(.085)),
        txt("Genuine cow leather",st[5]+0.9,total-0.2,s(.862),s(.04),"E0A874",INTER),
        txt("Rs 5,850  \u00b7  Cash on delivery",st[5]+1.3,total-0.2,s(.905),s(.04),"F7F2EA",INTER),
        txt("K O R D O V A N",st[5]+1.7,total-0.2,s(.948),s(.034),"E0A874",INTER)]
    fc=chain+"[g]"+",".join(tx)+",noise=alls=6:allf=t,fade=t=in:st=0:d=0.5,fade=t=out:st="+f"{total-0.6:.2f}:d=0.6,format=yuv420p[v]"
    out=f"Armour_cinematic_{'4x5' if fmt=='45' else '9x16'}.mp4"
    subprocess.run(["ffmpeg","-loglevel","error","-y",*inputs,"-filter_complex",fc,"-map","[v]","-an","-c:v","libx264","-crf","23","-preset","medium","-movflags","+faststart",out],check=True)
    print(out,round(total,1),"s"); return out
for f in sys.argv[1:] or ["45","916"]: build(f)
