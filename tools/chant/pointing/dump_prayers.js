// the prayers which the page sets to the tone, of every day of both Offices, and the prayers of the Missal with their marks: for pointing.py
const fs=require('fs'),path=require('path');const {cells,O,T}=require('./cells.js');const R=path.join(__dirname,'../../../');
const seen={},old=T.orationProc;let cur;
T.orationProc=function(t,o){const k=cur.off+'|'+t;(seen[k]=seen[k]||{off:cur.off,text:t,first:cur.date+' '+cur.hour,n:0}).n++;return old(t,o)};
for(const off of ['office1909','office'])for(const y of fs.readdirSync(R+'data/'+off).filter(x=>/^20/.test(x)))for(const c of cells(off,y)){cur={off,date:c.date,hour:c.hour};O.segments(c.lines,c.head,c.ctx)}
const w={},M=[],had=new Set();for(const f of ['orations','memoriae','addiv'])(new Function('window',fs.readFileSync(R+'data/'+f+'.js','utf8')))(w);
const walk=(o,p)=>{if(typeof o==='string'){if(o.length>60&&/[áéíóúǽ]/.test(o)&&/[;:]/.test(o)&&/(Per |Qui |sæculórum|Dóminum nostrum|Amen)/.test(o)&&!had.has(o)){had.add(o);M.push([p,o])}}else if(o&&typeof o==='object')for(const k in o)walk(o[k],p+'/'+k)};
walk(w.ORATIONS,'or');walk(w.MEMORIAE,'mem');walk(w.ADDIV,'add');
process.stdout.write(JSON.stringify({prayers:Object.values(seen),missal:M}));
