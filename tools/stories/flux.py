import sys,json,base64,urllib.request
ACC="dc5caa01a6d9e3a87589b4a677a9454f"
def gen(prompt,out,steps=8):
    req=urllib.request.Request(f"https://api.cloudflare.com/client/v4/accounts/{ACC}/ai/run/@cf/black-forest-labs/flux-1-schnell",
      data=json.dumps({"prompt":prompt,"steps":steps}).encode(),headers={"Authorization":"Bearer dummy","Content-Type":"application/json"})
    r=json.load(urllib.request.urlopen(req,timeout=120))
    open(out,"wb").write(base64.b64decode(r["result"]["image"]))
if __name__=="__main__": gen(sys.argv[1],sys.argv[2])
