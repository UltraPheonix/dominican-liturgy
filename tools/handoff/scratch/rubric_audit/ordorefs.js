// For each rubric id: the ORDO lines that cite it (section, m, if, rubric/latin text). Usage: node ordorefs.js > ordorefs.txt
global.window=global; require('/home/claude/dominican-liturgy/data/ordo.js');
const by={};
function walk(o,path){ if(Array.isArray(o)){o.forEach((x,i)=>walk(x,path+'['+i+']'));return;}
 if(o&&typeof o==='object'){ if(o.ref){for(const r of o.ref)(by[r]=by[r]||[]).push(path+' m='+(o.m||'')+' if='+(o.if||'')+' | '+(o.r||o.la||'').slice(0,160));}
  for(const k in o) if(k!=='ref') walk(o[k],path+'.'+k);} }
walk(ORDO,'ORDO');
for(const k of Object.keys(by).sort()) { console.log('## '+k); for(const l of by[k]) console.log('  '+l); }
