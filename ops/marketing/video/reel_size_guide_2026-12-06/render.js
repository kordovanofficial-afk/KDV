const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const tl=JSON.parse(fs.readFileSync('tl.json'));
const b=await chromium.launch({args:['--no-sandbox']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///tmp/claude-0/reel/reel.html');await p.evaluate(t=>{window.TL=t},tl);await p.waitForTimeout(800);
fs.mkdirSync('frames',{recursive:true});const FPS=30,N=30*FPS;
for(let i=0;i<N;i++){await p.evaluate(t=>setT(t),i/FPS);await p.screenshot({path:`frames/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});if(i%90==0)console.log(i);}
await b.close();console.log('done');})();
