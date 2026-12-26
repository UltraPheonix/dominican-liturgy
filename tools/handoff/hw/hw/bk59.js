// the booklets of the 1959 days: every booklet drawn, errors, empty scores
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const k of process.argv.slice(2)){for(const kind of ['choir','congregation','readings','priest']){const c=await b.newContext({viewport:{width:1300,height:1000}});const er=[];
await c.addInitScript(()=>{localStorage.setItem('seenNew','2026-12-21');localStorage.setItem('placeAsked','1');localStorage.setItem('tourDone','1');localStorage.setItem('welDone','1');localStorage.setItem('hwRite','1959');sessionStorage.setItem('fbAsked','1')});
const p=await c.newPage();p.on('pageerror',e=>er.push(String(e).slice(0,150)));
await p.goto('http://127.0.0.1:8791/booklet.html?b='+({congregation:'cong',readings:'read'}[kind]||kind)+'#'+k+'&hw=1959',{waitUntil:'load'});await p.waitForTimeout(16000);
const r=await p.evaluate(()=>{const P=[...document.querySelectorAll('.b-page,.page')];return {pages:P.length,len:document.body.innerText.length,svg:document.querySelectorAll('.b-chant svg').length,empty:[...document.querySelectorAll('.b-chant')].filter(x=>!x.querySelector('svg')).length,p7:/\[object|undefined/.test(document.body.innerText),head:document.body.innerText.replace(/\s+/g,' ').slice(0,120)}});
console.log(k,kind,JSON.stringify(r),'err',er.join('|')||0);await c.close()}}await b.close()})();
