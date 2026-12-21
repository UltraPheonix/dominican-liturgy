const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
for (const pg of ['library.html','breviary-rubrics.html','caeremoniale.html','rubrics.html','propers.html','booklet.html']){
 await p.goto('http://127.0.0.1:8791/'+pg,{waitUntil:'networkidle'});await p.waitForTimeout(1500);
 const r=await p.evaluate(()=>{const m=document.querySelector('main')||document.body;
   const t=m.innerText; return {head:t.slice(0,500).replace(/\n+/g,' | '), links:[...m.querySelectorAll('a')].slice(0,15).map(a=>a.textContent.trim().slice(0,30)+'→'+a.getAttribute('href')),
   cls:[...new Set([...m.querySelectorAll('[class]')].map(e=>e.className).filter(c=>typeof c==='string'))].slice(0,25)}});
 console.log('=== '+pg+'\n'+JSON.stringify(r,null,0));}
await b.close();})();
