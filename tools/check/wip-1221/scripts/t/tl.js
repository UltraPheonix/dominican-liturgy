const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const S=process.env.SITE||'http://127.0.0.1:8791';
for(const rite of (process.env.RITES||'1954,1909').split(',')){const c=await b.newContext({viewport:{width:390,height:844},serviceWorkers:'block'});
await c.addInitScript(r=>{try{localStorage.setItem('officeRite',r);localStorage.setItem('officeChant','1');localStorage.setItem('seenNew','1');localStorage.setItem('tourDone','1')}catch(e){}},rite);
const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
for(const d of process.argv.slice(2)){await p.goto(S+'/office.html#Completorium&d='+d,{waitUntil:'load',timeout:60000});await p.reload({waitUntil:'load'});
await p.waitForTimeout(Number(process.env.W||3500));
const r=await p.evaluate(()=>({t:(document.querySelector('.o-title,h1,h2')||{}).innerText,ids:[...document.querySelectorAll('.o-chant')].map(x=>x.dataset.id||'(g)').filter(x=>/telucis|579|manus|696|C49/i.test(x)),n:document.querySelectorAll('.o-chant').length}));
console.log(rite,d,JSON.stringify(r).slice(0,300));}
await c.close();}await b.close();})();
