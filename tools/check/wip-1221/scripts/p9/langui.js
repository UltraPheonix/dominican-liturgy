const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844}});
await ctx.addInitScript(()=>{try{localStorage.setItem('seenNew','2026-12-13');localStorage.setItem('tourDone','1');localStorage.setItem('welDone','1')}catch(e){}});
const pages=['rubrics.html#generales','breviary-rubrics.html#1924-XXXII','caeremoniale.html','breviary-rubrics.html','rubrics.html','library.html'];
for (const u of pages){const p=await ctx.newPage();await p.goto('http://127.0.0.1:8791/'+u,{waitUntil:'networkidle'});await p.waitForTimeout(900);
 for (const mode of ['Latin','English']){
  const btn=p.locator('button:visible',{hasText:new RegExp('^'+mode+'$')}).first(); if(await btn.count()) {await btn.click(); await p.waitForTimeout(400);}
  const r=await p.evaluate((mode)=>{const want=mode==='Latin'?'en':'la';const out=[];
   const vis=e=>{const s=getComputedStyle(e);return e.offsetParent!==null&&s.visibility!=='hidden'&&s.display!=='none'};
   document.querySelectorAll('[lang="'+want+'"], .rb-h-'+want+', .rb-t-'+want).forEach(e=>{if(vis(e)&&e.innerText.trim()) out.push(e.className+': '+e.innerText.trim().slice(0,70))});
   return out.slice(0,6).concat(['n='+out.length]);},mode);
  console.log(u,mode,JSON.stringify(r));}
 await p.close();}
await b.close();})();
