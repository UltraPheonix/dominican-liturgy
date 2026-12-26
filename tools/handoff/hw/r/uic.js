// node uic.js OUTPREFIX page=url ... : each page on a phone and a computer, light and dark: errors, sideways scroll, a picture
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const pre=process.argv[2],P=process.argv.slice(3).map(a=>{const i=a.indexOf('=');return [a.slice(0,i),a.slice(i+1)]});
for(const [w,h,dk] of [[390,844,0],[390,844,1],[1300,900,0],[1300,900,1]]){const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1,colorScheme:dk?'dark':'light',isMobile:w<500,hasTouch:w<500});
await c.addInitScript(()=>{try{localStorage.setItem('seenNew','2026-12-21');localStorage.setItem('tourDone','1');localStorage.setItem('enMode',localStorage.getItem('enMode')||'both')}catch(e){}});
for(const [n,u] of P){const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message.slice(0,140)));p.on('console',m=>{if(m.type()==='error')er.push(m.text().slice(0,140))});p.on('response',r=>{if(r.status()>=400&&r.url().includes('8791'))er.push(r.status()+' '+r.url().slice(21))});
await p.goto('http://127.0.0.1:8791/'+u,{waitUntil:'load'}).catch(e=>er.push('goto '+e.message.slice(0,80)));await p.waitForTimeout(3300);
await p.evaluate(()=>[...document.querySelectorAll('button')].filter(x=>/^Got it$/.test(x.textContent.trim())).forEach(x=>x.click()));await p.waitForTimeout(300);
const o=await p.evaluate(()=>{const W=innerWidth,out=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(!r.width||r.right<=W+1||getComputedStyle(e).position==='fixed')return;let q=e.parentElement,ok=false;while(q){const s=getComputedStyle(q);if(/(auto|scroll|hidden|clip)/.test(s.overflowX)){ok=true;break}q=q.parentElement}if(!ok)out.push(e.tagName+'.'+String(e.className.baseVal===undefined?e.className:'svg').slice(0,30)+' '+Math.round(r.right))});return {sw:document.documentElement.scrollWidth,out:out.slice(0,4)}});
await p.screenshot({path:`/tmp/qc/r/${pre}_${n}_${w}_${dk}.png`});
if(er.length||o.sw>w+1) console.log(n,w,dk?'dark':'light',er.slice(0,4),o);await p.close();}await c.close();}
console.log('done');await b.close();})();
