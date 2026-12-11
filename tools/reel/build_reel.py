#!/usr/bin/env python3
"""Usage: python3 tools/reel/build_reel.py tools/reel/specs/<slug>.json
Builds a 30s branded reel (9:16 + 4:5) + captions from a spec. Needs tools/reel/setup.sh run once."""
import json,sys,os,subprocess,wave,contextlib,urllib.request,datetime,shutil
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
spec=json.load(open(sys.argv[1]));slug=spec["slug"]
out=os.path.join(ROOT,"ops","marketing","video","reels",f"{datetime.date.today()}_{slug}");os.makedirs(out,exist_ok=True)
sh=lambda *a,**k:subprocess.run(list(a),check=True,**k)
# end image
ei=os.path.join(out,"endimage.jpg")
if not os.path.exists(ei):
    open(ei,"wb").write(urllib.request.urlopen(urllib.request.Request(spec["end"]["image"],headers={"User-Agent":"Mozilla/5.0"})).read())
# narration
py=os.path.join(HERE,".venv","bin","python")
sh(py,os.path.join(HERE,"narr_gen.py"),sys.argv[1],out)
keys=["hook"]+[f"p{i}" for i in range(len(spec["points"]))]+["end"]
tl={};pos=1.9;vf=[]
for k in keys:
    o=os.path.join(out,f"v_{k}.wav")
    af=("aresample=44100" if open(os.path.join(out,"NARR_VOICE")).read().strip()=="aura" else "asetrate=24000*0.90,aresample=44100,atempo=0.94,highpass=f=60,bass=g=3")
    sh("ffmpeg","-loglevel","error","-y","-i",os.path.join(out,f"n_{k}.wav"),"-af",af,"-ar","44100",o)
    with contextlib.closing(wave.open(o)) as w:d=w.getnframes()/w.getframerate()
    tl[k]=[round(pos,2),round(pos+d,2)];vf.append((k,pos,o));pos+=d+0.3
end_s=tl["end"][0]
if tl["end"][1]>28.6:print("WARNING: narration too long ("+str(tl['end'][1])+"s). Shorten the spec 'say' lines.")
TL={"hook":tl["hook"],"pts":[tl[f"p{i}"] for i in range(len(spec["points"]))],"end":tl["end"]}
json.dump(TL,open(os.path.join(out,"tl.json"),"w"))
# audio mix
inp=[];fc=[];lab=[]
for i,(k,s,o) in enumerate(vf):
    inp+=["-i",o];ms=int(s*1000);fc.append(f"[{i}:a]adelay={ms}|{ms},volume=1.6[a{i}]");lab.append(f"[a{i}]")
n=len(vf);inp+=["-i",os.path.join(HERE,"assets","music","sappheiros_perspective_CC-BY-3.0.ogg")]
fc.append("".join(lab)+f"amix=inputs={n}:normalize=0,asplit=2[vo1][vo2]")
fc.append(f"[{n}:a]atrim=0:30,asetpts=PTS-STARTPTS,afade=t=in:d=0.8,afade=t=out:st=28:d=2,volume=0.55[mu]")
fc.append("[mu][vo1]sidechaincompress=threshold=0.02:ratio=6:attack=20:release=400[mud]")
fc.append("[mud][vo2]amix=inputs=2:normalize=0,alimiter=limit=0.95,apad=whole_dur=30,atrim=0:30[out]")
aud=os.path.join(out,"audio.wav")
sh("ffmpeg","-loglevel","error","-y",*inp,"-filter_complex",";".join(fc),"-map","[out]","-ar","44100",aud)
# render
env=dict(os.environ,NODE_PATH=subprocess.check_output(["npm","root","-g"],text=True).strip())
sh("node",os.path.join(HERE,"render.js"),sys.argv[1],os.path.join(out,"tl.json"),out,env=env)
v9=os.path.join(out,f"kordovan_{slug}_9x16.mp4");v4=os.path.join(out,f"kordovan_{slug}_4x5.mp4")
sh("ffmpeg","-loglevel","error","-y","-framerate","30","-i",os.path.join(out,"frames","f%04d.jpg"),"-i",aud,"-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-c:a","aac","-b:a","160k","-t","30","-movflags","+faststart",v9)
sh("ffmpeg","-loglevel","error","-y","-i",v9,"-vf","crop=1080:1350:0:285","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-c:a","copy","-movflags","+faststart",v4)
shutil.rmtree(os.path.join(out,"frames"))
for f in os.listdir(out):
    if f.startswith("v_") or f=="audio.wav":os.remove(os.path.join(out,f))
# captions
u=spec["article_url"]; ig=spec["caption"]
credit='Music: "Perspective (Lofi Hip Hop)" by Sappheiros, via Wikimedia Commons, CC BY 3.0.'
txt=f"""=== INSTAGRAM REEL ===
{ig['instagram']}

{credit}

Pinned comment: {u}?utm_source=ig_reel&utm_medium=social&utm_campaign={slug}
(also set as bio link for 48h)

=== YOUTUBE SHORTS ===
Title: {ig['youtube_title']}

Description:
{ig['youtube_desc']}

Full article: {u}?utm_source=yt_shorts&utm_medium=social&utm_campaign={slug}
Handcrafted in Pakistan. Kordovan Leather.
{credit} (https://creativecommons.org/licenses/by/3.0/)

Tags: {ig['youtube_tags']}

=== FACEBOOK REEL ===
Instagram caption with link: {u}?utm_source=fb_reel&utm_medium=social&utm_campaign={slug}
"""
open(os.path.join(out,"CAPTIONS.txt"),"w").write(txt)
print("DONE",out)
