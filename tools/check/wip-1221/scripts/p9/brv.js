const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for (const w of [390,1280]){const p=await b.newPage({viewport:{width:w,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{try{localStorage.setItem('seenNew','2026-12-06')}catch(e){}});
for (const h of ['1924-XXVIII','1924-TAB','1924-MOD','1924-XLIII']){
await p.goto('http://127.0.0.1:8791/breviary-rubrics.html#'+h);await p.waitForTimeout(800);
const r=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,vis:[...document.querySelectorAll('.rb-pair')].filter(e=>e.offsetParent).length,prep:[...document.querySelectorAll('.br-prep')].filter(e=>e.offsetParent).length,h:([...document.querySelectorAll('.rb-tt')].find(e=>e.offsetParent)||{}).innerText}));
console.log(w,h,JSON.stringify(r));
if(w==390&&h=='1924-TAB') await p.screenshot({path:'/tmp/p9/tab390.png'});
if(w==1280&&h=='1924-TAB') await p.screenshot({path:'/tmp/p9/tab1280.png'});}
console.log('errors',errs);await p.close();}
await b.close();})();
