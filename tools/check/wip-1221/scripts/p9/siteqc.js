const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const out=[];
for (const vp of [{width:390,height:844},{width:1280,height:900}]){
 const ctx=await b.newContext({viewport:vp}); await ctx.addInitScript(()=>{try{localStorage.setItem('seenNew','2026-12-06')}catch(e){}});
 for (const pg of ['about.html','booklet.html','breviary-rubrics.html','caeremoniale.html','holyweek-set.html','holyweek.html','index.html','library.html','office.html','ordo.html','prayers.html','processions.html','propers.html','psalms.html','rubrics.html','settings.html','status.html','today.html']){
  const p=await ctx.newPage();const errs=[];const bad=[];
  p.on('pageerror',e=>errs.push(String(e).slice(0,150)));
  p.on('console',m=>{if(m.type()==='error')errs.push('console: '+m.text().slice(0,150))});
  p.on('response',r=>{if(r.status()>=400)bad.push(r.status()+' '+r.url().replace('http://127.0.0.1:8791/',''))});
  try{await p.goto('http://127.0.0.1:8791/'+pg,{waitUntil:'networkidle',timeout:30000});await p.waitForTimeout(1200);}catch(e){errs.push('load: '+String(e).slice(0,100))}
  const info=await p.evaluate(()=>{const m=document.querySelector('main')||document.body;const t=m.innerText||'';
    return {len:t.length,hscroll:document.documentElement.scrollWidth>window.innerWidth+2,prep:(t.match(/in præparatione|English in preparation|in preparation/gi)||[]).length,
      und:(t.match(/undefined|NaN|\[object Object\]/g)||[]).length}});
  out.push({vp:vp.width,pg,...info,errs,bad:bad.slice(0,5)});await p.close();}
 await ctx.close();}
console.log(JSON.stringify(out,null,0));await b.close();})();
