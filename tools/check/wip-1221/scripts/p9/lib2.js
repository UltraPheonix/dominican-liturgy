const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for (const vp of [{width:390,height:844},{width:1280,height:900}]){const p=await b.newPage({viewport:vp});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
for (const pg of ['breviary-rubrics.html','caeremoniale.html','rubrics.html','office.html']){await p.goto('http://127.0.0.1:8791/'+pg,{waitUntil:'networkidle'});await p.waitForTimeout(1000);
const r=await p.evaluate(()=>({h:document.documentElement.scrollWidth>innerWidth+2,len:document.body.innerText.length}));console.log(vp.width,pg,JSON.stringify(r));}
console.log('errors',errs.slice(0,3));await p.close();}await b.close();})();
