const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844}});
await ctx.addInitScript(()=>{try{localStorage.setItem('seenNew','2026-12-06');localStorage.setItem('seenNew2','x');localStorage.setItem('tourDone','1');}catch(e){}});
const p=await ctx.newPage();
await p.goto('http://127.0.0.1:8791/breviary-rubrics.html#1924-XII',{waitUntil:'networkidle'});await p.waitForTimeout(1500);
await p.screenshot({path:'/tmp/p9/br1.png'});
await p.goto('http://127.0.0.1:8791/caeremoniale.html#caer-p1-c1-a1',{waitUntil:'networkidle'});await p.waitForTimeout(1500);await p.screenshot({path:'/tmp/p9/ca1.png'});
await b.close();})();
