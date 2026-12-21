const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844}});
await ctx.addInitScript(()=>{try{localStorage.setItem('seenNew','2026-12-06')}catch(e){}});
for (const u of ['booklet.html','booklet.html#mass&d=2026-12-20','propers.html']){const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,150)));
await p.goto('http://127.0.0.1:8791/'+u,{waitUntil:'networkidle'});await p.waitForTimeout(2500);
const r=await p.evaluate(()=>({url:location.href.slice(22),body:document.body.innerText.length,main:(document.querySelector('main')||{}).innerText?.length,vis:getComputedStyle(document.querySelector('main')).display,first:document.body.innerText.slice(0,200)}));
console.log(u,JSON.stringify(r),errs);await p.close();}
await b.close();})();
