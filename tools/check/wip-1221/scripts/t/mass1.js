const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});p.on('pageerror',e=>console.log('ERR',e.message));
const S='http://127.0.0.1:8791/';
for(const [k,d,c] of [['Dec25_3','2026-12-25','1960'],['Dec25_3','2026-12-29','1960'],['Dec25_3','2026-12-31','1960'],['Dec25_3','2026-12-25','1939'],['S1228','2027-01-04','1939'],['S1228','2026-12-28','1939'],['S1228','2026-12-28','1960']]){
await p.goto('about:blank');await p.goto(S+'index.html#'+k+'&d='+d+'&ordo=low&cal='+c,{waitUntil:'load'});await p.waitForTimeout(2500);
const r=await p.evaluate(([k,d])=>{const D=new Date(+d.slice(0,4),+d.slice(5,7)-1,+d.slice(8));const x=window.ProprOP&&ProprOP.lastGospelOf39(k,D);const t=document.body.innerText;
return {lg:x&&x.key||null,al:/(^|\n)\s*Allel[uú]ia\b[^\n]{0,60}/i.exec(t)?.[0]?.trim().slice(0,60),h:[...document.querySelectorAll('h2,h3')].map(e=>e.innerText.trim()).filter(x=>/allel|grad|tract|gospel|evang/i.test(x)).slice(0,8)}},[k,d]);
console.log(c,d,k,JSON.stringify(r).slice(0,330));}
await b.close();})();
