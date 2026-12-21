import sys,json,time,datetime
from playwright.sync_api import sync_playwright
JS=r"""(arg)=>{const P=ProprOP,out=[];
 for(const ds of arg.dates){const [y,m,dd]=ds.split('-').map(Number);const d=new Date(y,m-1,dd,12);const r={date:ds};
  try{const rr=P.massesOf(d);r.key=rr.win;r.alts=(rr.alts||[]).map(x=>x.key);r.lack=rr.lack?(rr.lack.key||rr.lack.title||1):null;r.missing=(rr.missing||[]).map(x=>x.key||'');
   const o=P.ordoOf(d);r.oalts=(o.alts||[]).length;r.title=(P.dayInfo(d)||{}).la}catch(e){r.err=String(e)}
  out.push(r)}return out}"""
dates=[];d=datetime.date(2026,1,1)
while d<=datetime.date(2028,12,31): dates.append(d.isoformat()); d+=datetime.timedelta(days=1)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for cal in ('1939','1960'):
        pg=br.new_context(timezone_id='Europe/Lisbon').new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.add_init_script("try{localStorage.setItem('calendar','%s')}catch(e){}"%cal)
        pg.goto('http://localhost:8792/index.html?m'); pg.wait_for_timeout(4000)
        res=[]
        for i in range(0,len(dates),100): res+=pg.evaluate(JS,{'dates':dates[i:i+100]})
        json.dump({'res':res,'errs':errs},open('mfast_%s.json'%cal,'w'))
        print(cal or '1939',len(res),errs[:2],flush=True)
