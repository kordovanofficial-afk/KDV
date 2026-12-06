import sys,json,os,torch,torchaudio as ta
from chatterbox.tts import ChatterboxTTS
spec=json.load(open(sys.argv[1]));out=sys.argv[2]
segs=[("hook",spec["hook"]["say"])]+[(f"p{i}",p["say"]) for i,p in enumerate(spec["points"])]+[("end",spec["end"]["say"])]
m=ChatterboxTTS.from_pretrained(device="cpu")
for k,t in segs:
    f=f"{out}/n_{k}.wav"
    if os.path.exists(f): continue
    torch.manual_seed(4)
    w=m.generate(t,exaggeration=0.3,cfg_weight=0.3);ta.save(f,w,m.sr);print("done",k,flush=True)
