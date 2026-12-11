"""Narration per segment. Default voice (Founder, Dec 11 2026): Deepgram Aura-2 'hyperion' via Cloudflare Workers AI (free 10k neurons/day).
Needs network access to api.cloudflare.com with the saved network secret (Authorization header is injected by the proxy; 'dummy' is a placeholder).
Fallback if the API fails: Chatterbox (old locked voice). Output wav per segment: n_<key>.wav at 44.1k. build_reel.py skips post-FX for Aura (see NARR_VOICE marker file)."""
import sys, json, os, subprocess, urllib.request
ACCOUNT = os.environ.get("CF_ACCOUNT_ID", "dc5caa01a6d9e3a87589b4a677a9454f")
SPEAKER = os.environ.get("KDV_VOICE", "hyperion")
spec = json.load(open(sys.argv[1])); out = sys.argv[2]
segs = [("hook", spec["hook"]["say"])] + [(f"p{i}", p["say"]) for i, p in enumerate(spec["points"])] + [("end", spec["end"]["say"])]


def aura(text, dst_wav):
    req = urllib.request.Request(
        f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT}/ai/run/@cf/deepgram/aura-2-en",
        data=json.dumps({"text": text, "speaker": SPEAKER, "encoding": "mp3"}).encode(),
        headers={"Authorization": "Bearer dummy", "Content-Type": "application/json"})
    data = urllib.request.urlopen(req, timeout=90).read()
    if data[:1] == b"{":
        raise RuntimeError(data[:200])
    mp3 = dst_wav[:-4] + ".mp3"
    open(mp3, "wb").write(data)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mp3, "-af", "loudnorm=I=-18:TP=-2,aresample=44100", "-ac", "1", dst_wav], check=True)
    os.remove(mp3)


ok = True
for k, t in segs:
    f = f"{out}/n_{k}.wav"
    if os.path.exists(f):
        continue
    try:
        aura(t, f); print("done aura", k, flush=True)
    except Exception as e:
        print("aura failed, falling back to chatterbox:", e, flush=True); ok = False; break
if ok:
    open(f"{out}/NARR_VOICE", "w").write("aura")
else:
    import torch, torchaudio as ta
    from chatterbox.tts import ChatterboxTTS
    m = ChatterboxTTS.from_pretrained(device="cpu")
    for k, t in segs:
        f = f"{out}/n_{k}.wav"
        if os.path.exists(f):
            continue
        torch.manual_seed(4)
        w = m.generate(t, exaggeration=0.3, cfg_weight=0.3); ta.save(f, w, m.sr); print("done cb", k, flush=True)
    open(f"{out}/NARR_VOICE", "w").write("chatterbox")
