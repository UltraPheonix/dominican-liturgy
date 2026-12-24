// every state of the burial (both books, all switches): every score drawn, no error, no sideways scroll; the print
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let n=0,bad=0,sc=0;
for(const [w,m] of [[390,true],[1200,false]]){const c=await b.newContext({viewport:{width:w,height:900},isMobile:m,hasTouch:m});await c.addInitScript(()=>{localStorage.setItem('seenNew','2026-12-30');localStorage.setItem('tourDone','1')});
const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));await p.goto('http://127.0.0.1:8791/rites.html#burial');await p.waitForTimeout(2500);
const keys=await p.evaluate(()=>Object.keys(localStorage));if(!n)console.log(keys);
for(const era of ['new','old'])for(const dead of ['rel','ext','extf','chi'])for(const sex of ['m','f']){
 await p.evaluate(([e,d,x])=>{const k='rites2';let o={};try{o=JSON.parse(localStorage.getItem(k)||'{}')}catch(z){}o.era=e;o.dead=d;o.sex=x;localStorage.setItem(k,JSON.stringify(o))},[era,dead,sex]);
 await p.reload();await p.waitForTimeout(1500);await p.evaluate(()=>{document.querySelectorAll('dialog').forEach(x=>x.remove());document.querySelectorAll('details').forEach(d=>d.open=true)});await p.waitForTimeout(2600);
 const r=await p.evaluate(()=>{const s=[...document.querySelectorAll('.rt-score')];return {all:s.length,drawn:s.filter(x=>x.querySelector('svg')).length,nog:document.querySelectorAll('.rt-nog').length,over:document.documentElement.scrollWidth-innerWidth,h:document.querySelector('h1,h2')?.textContent,brace:/[{}]|undefined/.test(s.map(x=>[...x.querySelectorAll('svg text')].map(t=>t.textContent).join('')).join(' ')),trice:s.map(x=>[...x.querySelectorAll('svg text')].map(t=>t.textContent).join('')).filter(t=>/tr[ií]/.test(t)&&/pecc/.test(t)).length,k:[...new Set(s.map(x=>x.dataset.g.slice(0,5)))].join()}});
 n++;sc+=r.drawn;if(r.all!==r.drawn||r.nog||r.over>0||r.brace)bad++;console.log(w,era,dead,sex,JSON.stringify(r));}
 console.log('errors',er);await c.close()}
console.log('states',n,'bad',bad,'scores',sc);await b.close()})();
