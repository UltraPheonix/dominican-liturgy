const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.goto('http://127.0.0.1:8791/status.html',{waitUntil:'networkidle'});await p.waitForTimeout(800);
const t=await p.evaluate(()=>document.querySelector('main').innerText);const i=t.indexOf('Martyrology at Prime');console.log(t.slice(i,i+300).replace(/\n/g,' | '));
const j=t.indexOf('Roadmap');console.log(t.slice(j,j+400).replace(/\n/g,' | '));console.log('errors',errs);await b.close();})();
