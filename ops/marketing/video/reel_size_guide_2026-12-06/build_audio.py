import subprocess,json,wave,contextlib
keys="ABCDEFGH"
GAP=0.28; START=1.9
tl={};pos=START;files=[]
for k in keys:
    out=f"v_{k}.wav"
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",f"n_{k}.wav","-af","asetrate=24000*0.90,aresample=44100,atempo=0.94,highpass=f=60,bass=g=3","-ar","44100",out],check=True)
    with contextlib.closing(wave.open(out)) as w: d=w.getnframes()/w.getframerate()
    tl[k]=[round(pos,2),round(pos+d,2)];files.append((k,pos,out));pos+=d+GAP
print(tl,"end",pos)
json.dump(tl,open("tl.json","w"))
