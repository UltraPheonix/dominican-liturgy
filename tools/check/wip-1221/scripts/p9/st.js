const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('http://127.0.0.1:8791/status.html',{waitUntil:'networkidle'});
const t=await p.evaluate(()=>document.body.innerText);console.log(t.slice(0,300).replace(/\n/g,' | '));
console.log('chant', /9 in 10 antiphons/.test(t), 'roadmap', /Now \(18 Dec 2026\)/.test(t));
const btn=await p.$('button[data-v=tree]'); if(btn){await btn.click(); await p.waitForTimeout(300); const tt=await p.evaluate(()=>document.getElementById('tree').innerText); console.log('tree', /Matins chant/.test(tt), tt.slice(0,200).replace(/\n/g,' | '));}
console.log('errors',errs);await b.close();})();
