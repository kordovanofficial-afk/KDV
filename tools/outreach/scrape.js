const { chromium } = require('playwright');
const fs = require('fs');
const EM=/[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,}/g;
const PATHS=["/","/contact","/contact-us","/contactus","/contact-us/","/about-us","/about","/contact-us.html","/en/contact-us","/get-in-touch","/media","/csr"];
const BAD=/(\.png|\.jpg|\.jpeg|\.gif|\.webp|\.svg|\.css|\.js)$|sentry|wixpress|example\.|domain\.com|email\.com|yourname|^name@|^user@|@2x/i;
const cf=h=>{const r=parseInt(h.slice(0,2),16);let s='';for(let i=2;i<h.length;i+=2)s+=String.fromCharCode(parseInt(h.slice(i,i+2),16)^r);return s;};
const seeds=fs.readFileSync('seeds.txt','utf8').split('\n').filter(Boolean).map(l=>l.split('|'));
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({userAgent:'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36',ignoreHTTPSErrors:true});
 const out=[];let idx=0;
 async function one([cat,name,dom]){
  const found={};
  for(const host of ['https://www.'+dom,'https://'+dom]){
   let ok=false;
   for(const p of PATHS){
    const url=host+p;const pg=await ctx.newPage();
    try{
     const r=await pg.goto(url,{timeout:14000,waitUntil:'domcontentloaded'});
     if(!r||r.status()>=400){ if(p==='/'){await pg.close();break;} await pg.close();continue;}
     ok=true;await pg.waitForTimeout(1000);
     let html=await pg.content();let txt=html;
     for(const m of html.matchAll(/data-cfemail="([0-9a-f]+)"/g))txt+=' '+cf(m[1]);
     txt=txt.replace(/\s*\[at\]\s*|\s*\(at\)\s*/g,'@');
     for(let e of (txt.match(EM)||[])){e=e.replace(/^\.+|\.+$/g,'').toLowerCase();if(BAD.test(e))continue;(found[e]=found[e]||new Set()).add(url);}
    }catch(e){ if(p==='/'){await pg.close().catch(()=>{});break;} }
    await pg.close().catch(()=>{});
   }
   if(ok||Object.keys(found).length)break;
  }
  out.push({cat,name,dom,emails:Object.fromEntries(Object.entries(found).map(([k,v])=>[k,[...v].slice(0,2)]))});
  console.log(name,Object.keys(found).length);
 }
 async function worker(){while(idx<seeds.length){const s=seeds[idx++];await one(s);}}
 await Promise.all(Array.from({length:6},worker));
 fs.writeFileSync('raw.json',JSON.stringify(out,null,1));
 await b.close();
})();
