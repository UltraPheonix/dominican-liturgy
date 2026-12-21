import sys,json,subprocess,time,os,glob
from playwright.sync_api import sync_playwright
ids=json.load(open('/tmp/qc/out/chant/engids.json'))
JS='''async (ids)=>{
 const res={};
 const ctxt=new exsurge.ChantContext(exsurge.TextMeasuringStrategy.Canvas);ctxt.setGlyphScaling(1/16);ctxt.setFont("serif",21);
 for(const id of ids){
  try{
   const r=await fetch(id.path); if(!r.ok){res[id.k]='HTTP '+r.status;continue}
   let g=await r.text(); let src=g;
   if(g.includes('%%')) g=g.split('%%').slice(1).join('%%');
   const gg=OPChant.prepare(g,true);
   const maps=exsurge.Gabc.createMappingsFromSource(ctxt,gg);
   const sc=new exsurge.ChantScore(ctxt,maps,false); ctxt.width=600;
   sc.performLayout(ctxt); sc.layoutChantLines(ctxt,600);
   const ls=sc.createSvgNodeForEachLine(ctxt);
   const nl=ls.length; let bad=0;
   // lyric strings of the notations
   res[id.k]=nl>0?'ok':'no lines';
  }catch(e){res[id.k]='ERR '+(e&&e.message||e)}
 }
 return res}'''
out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(); pg.goto('http://127.0.0.1:8793/h.html'); 
    pg.on('console',lambda m:None)
    n=len(ids); CH=150
    for i in range(0,n,CH):
        r=pg.evaluate(JS,ids[i:i+CH]); out.update(r)
    b.close()
json.dump(out,open('/tmp/qc/out/chant/eng.json','w'),ensure_ascii=False)
import collections
print(collections.Counter(v if v in('ok','no lines') else v[:60] for v in out.values()).most_common(20))
