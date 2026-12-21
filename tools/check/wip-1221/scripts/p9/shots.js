const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1});
await ctx.addInitScript(()=>{try{localStorage.setItem('seenNew','2026-12-13');localStorage.setItem('tourDone','1');localStorage.setItem('welDone','1')}catch(e){}});
const P=process.argv.slice(2);
for (const u of P){const p=await ctx.newPage();await p.goto('http://127.0.0.1:8791/'+u,{waitUntil:'networkidle'});await p.waitForTimeout(1200);
await p.screenshot({path:'/tmp/p9/s_'+u.replace(/[^a-z0-9]/gi,'_')+'.png',fullPage:false});await p.close();}
await b.close();})();
