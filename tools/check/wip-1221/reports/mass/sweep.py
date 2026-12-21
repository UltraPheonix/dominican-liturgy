import sys, json, datetime
from playwright.sync_api import sync_playwright
cal=sys.argv[1]; a=sys.argv[2]; b=sys.argv[3]; out=sys.argv[4]
JS = r"""async (arg)=>{const P=ProprOP,S=P.state(),res=[];
 for(const ds of arg.dates){
  const [y,m,dd]=ds.split('-').map(Number); const d=new Date(y,m-1,dd,12); const r={date:ds,dow:d.getDay()};
  try{
   const rr=P.massesOf(d); const k=rr.win; r.key=k; r.alts=(rr.alts||[]).map(x=>[x.key,x.label||'']); r.lack=rr.lack?rr.lack.key:null;
   r.missing=(rr.missing||[]).map(x=>x.key||'');
   const day=rr.day; r.office=day.office&&{k:day.office.kind,key:day.office.key,t:day.office.title,rank:day.office.rank,cls:day.office.cls};
   r.temp=day.temporal&&{k:day.temporal.kind,key:day.temporal.key,season:day.temporal.season,cls:day.temporal.cls,pv:day.temporal.pv};
   r.commems=(day.commems||[]).map(c=>typeof c==='string'?c:(c.key||c.title||JSON.stringify(c)).toString().slice(0,60));
   r.memo=(day.ordo&&day.ordo.memoriae||[]).map(c=>typeof c==='string'?c:JSON.stringify(c).slice(0,80));
   r.notes=(day.notes||[]).concat(day.ordo&&day.ordo.notes||[]).map(x=>String(x).slice(0,160));
   r.twoMasses=day.twoMasses; r.resumed=day.resumed&&JSON.stringify(day.resumed).slice(0,80);
   if(k){
    S.key=k;S.date=d; await P.ensureData(k,d);
    const info=P.dayInfo(d); r.la=info.la; r.en=info.en; r.rank=info.rank; r.color=info.color;
    const R=P.rubricsOf(k,d); r.gloria=!!R.gloria; r.credo=!!R.credo; r.dismiss=R.dismiss||''; r.requiem=!!R.requiem;
    r.pref=P.prefaceOf(k,d);
    const pa=P.partsOf(k,d); r.parts={}; for(const p in pa) r.parts[p]=pa[p].length;
    const mm=P.D.masses[k]; let rs=null; try{rs=P.seasonalReadings(k,d)}catch(e){}
    if(!rs) try{rs=P.m33Readings(k,mm.readings)}catch(e){r.rerr=String(e)}
    r.reads=(rs||[]).map(x=>[x.type,x.ref,(x.la||x.text||'').length,(x.en||'').length,Object.keys(x).join(',')]);
    try{const lg=P.lastGospelOf39(k,d); r.lg=lg?(lg.r||'').slice(0,120):''}catch(e){r.lg='ERR'+e}
    r.mkeys=Object.keys(mm).join(',');
   } else { const lk=rr.lack; r.la=lk&&lk.title; }
  }catch(e){r.err=String(e)}
  res.push(r);
 } return res;}"""
dates=[]; d=datetime.date.fromisoformat(a); e=datetime.date.fromisoformat(b)
while d<=e: dates.append(d.isoformat()); d+=datetime.timedelta(days=1)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=br.new_context(timezone_id='Europe/Lisbon'); pg=ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script("try{localStorage.setItem('calendar','%s')}catch(e){}"%cal)
    pg.goto('http://localhost:8794/index.html#Adv1'); pg.wait_for_timeout(2000); pg.wait_for_function('window.PREFACES && ProprOP.D.masses', timeout=30000)
    allr=[]
    for i in range(0,len(dates),60):
        allr+=pg.evaluate(JS,{'dates':dates[i:i+60]})
    json.dump({'res':allr,'errs':errs},open(out,'w'))
    print(cal,len(allr),errs[:3])
