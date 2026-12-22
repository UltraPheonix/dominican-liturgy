// every rite and every blessing, four languages, phone and computer, light: errors, sideways scroll, clipped text, tiny taps, empty parts
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const er=[],bad=[];const U='http://127.0.0.1:8791/rites.html#';let n=0;
for(const [w,h] of [[360,740],[1300,860]]){const c=await b.newContext({viewport:{width:w,height:h}});const p=await c.newPage();p.on('pageerror',e=>er.push(String(e)));p.on('console',m=>{if(m.type()==='error')er.push(m.text().slice(0,120))});
await p.goto(U+'blessings',{waitUntil:'load'});await p.waitForTimeout(2200);await p.evaluate(()=>{const g=[...document.querySelectorAll('button')].find(x=>/Got it/.test(x.textContent));if(g)g.click()});await p.waitForTimeout(400);
const ids=await p.evaluate(()=>[...document.querySelectorAll('.rt-g a')].map(a=>a.getAttribute('href').slice(1)));
const all=['rites','blessings','confession','general','anointing','dying','habit','profession','veil'].concat(ids.filter(x=>/^bless/.test(x)));
for(const L of (w<500?['la','both']:['both','first'])){await p.evaluate(L=>{localStorage.setItem('ritesLang',L);},L);await p.reload();await p.waitForTimeout(900);
for(const u of all){await p.goto(U+u);await p.waitForTimeout(110);n++;const r=await p.evaluate(()=>{const o=[];const W=innerWidth;if(document.documentElement.scrollWidth>W+1)o.push('scrollW '+document.documentElement.scrollWidth);
const m=document.querySelector('#rites');if(!m||m.textContent.length<200)o.push('empty');if(/undefined|NaN|\{N|\[\[|\[\+|\|/.test(m.textContent))o.push('mark '+(m.textContent.match(/.{20}(undefined|NaN|\{N|\[\[|\[\+|\|).{20}/)||[''])[0]);
document.querySelectorAll('#rites a, #rites button').forEach(x=>{const q=x.getBoundingClientRect();if(q.width&&q.height&&q.height<34&&W<500&&!x.closest('p, li p, .rt-foot'))o.push('small '+Math.round(q.height)+' '+x.textContent.slice(0,24))});
document.querySelectorAll('#rites .rt-pair p, #rites h1, #rites h2, #rites dd').forEach(x=>{if(x.scrollWidth>x.clientWidth+2&&getComputedStyle(x).display!=='inline')o.push('clip '+x.textContent.slice(0,30))});return o.slice(0,4)});if(r.length)bad.push([w,L,u,r]);}}}
console.log('views',n,'bad',bad.length,JSON.stringify(bad.slice(0,14)),'errors',er.length,er.slice(0,3));await b.close();})();
