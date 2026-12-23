const fs=require('fs');const {T,P,O,notes}=require(process.env.H||'./h.js');
const D=require('path').join(__dirname,'../../../data/');
let NAMES=null;try{global.document=undefined;}catch(e){}
function plain(s){return String(s).replace(/<[^>]+>/g,'').replace(/[✠✙]/g,'').replace(/\s+/g,' ').trim();}
function* cells(off,yr,o){o=o||{};
 const common=JSON.parse(fs.readFileSync(D+off+'/common.json'));const cb=common.b||common;
 for(const f of fs.readdirSync(D+off+'/'+yr).sort()){ if(o.step&&(cells.k=(cells.k||0)+1)%o.step)continue;
  const day=JSON.parse(fs.readFileSync(D+off+'/'+yr+'/'+f));
  for(const hour of Object.keys(day.h)){const title=((hour==='Vespera'||hour==='Completorium')&&day.tv&&day.tv.length?day.tv:day.t)[0]||'';
   for(const row of day.h[hour]){const txt=day.b[row[0]]!==undefined?day.b[row[0]]:cb[row[0]];if(!txt)continue;
    let lines=txt.split('\n').filter(l=>{const m=/^⟦(\w*)⟧/.exec(l);return !m||!/[alf]/.test(m[1]);}).map(l=>l.replace(/^⟦\w*⟧/,'').replace(/ ⟨\w+⟩/,''));
    let head='';if(lines.length&&/^<h>/.test(lines[0]))head=lines.shift().replace(/<\/?h>/g,'').trim();
    while(lines.length&&!lines[0].trim())lines.shift();while(lines.length&&!lines[lines.length-1].trim())lines.pop();
    const m=/\b(I{1,3}|IV)\. classis/.exec(title);const rank=m?{I:1,II:2,III:3,IV:4}[m[1]]:4;
    const ctx={hour,title,solemn:hour==='Laudes'||hour==='Vespera',priest:true,rank,sunday:/^Dominica/.test(title),bvm:/Mari[æa]|B\. ?M\. ?V|Beatæ Vírginis/i.test(title),bvmSat:/Sancta Maria Sabbato|Sanctæ Mariæ in Sabbato/i.test(title)};
    yield {date:yr+'-'+f.slice(0,5),hour,title,head,lines,ctx,id:row[0]};
   }}}}
module.exports={cells,plain,T,P,O,notes};
