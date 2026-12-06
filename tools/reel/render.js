const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const [,,specf,tlf,outdir]=process.argv;
(async()=>{const spec=JSON.parse(fs.readFileSync(specf)),tl=JSON.parse(fs.readFileSync(tlf));
spec.end.imageFile='file://'+path.resolve(outdir,'endimage.jpg');
const b=await chromium.launch({args:['--no-sandbox','--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'reel.html'));await p.evaluate(([s,t])=>{window.SPEC=s;window.TL=t},[spec,tl]);await p.waitForTimeout(1000);
const fr=path.resolve(outdir,'frames');fs.mkdirSync(fr,{recursive:true});
for(let i=0;i<900;i++){await p.evaluate(t=>setT(t),i/30);await p.screenshot({path:`${fr}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await b.close();console.log('rendered');})();
