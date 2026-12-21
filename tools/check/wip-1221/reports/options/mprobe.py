import sys,json,time
from playwright.sync_api import sync_playwright
cal=sys.argv[1]
JS=r"""async (arg)=>{const P=ProprOP,S=P.state(),out=[];
 for(const ds of arg.dates){const [y,m,dd]=ds.split('-').map(Number);const d=new Date(y,m-1,dd,12);
  const rr=P.massesOf(d);const k=rr.win;const r={date:ds,key:k,alts:(rr.alts||[]).length,lack:!!rr.lack,forms:{}};
  if(k){ for(const f of ['','low','sung','solemn','conv']){ try{S.date=d;S.ordo=f;await P.ensureData(k,d);P.showMass(k);await new Promise(x=>setTimeout(x,0));
     const m=document.querySelector('#mass');r.forms[f]=[m.innerText.length,m.querySelectorAll('h2,h3').length,/could not|error|undefined|NaN|\[object/i.test(m.innerText)?1:0];}catch(e){r.forms[f]='ERR '+e}}}
  out.push(r)} return out}"""
t=time.time()
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=br.new_context(timezone_id='Europe/Lisbon').new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script("try{localStorage.setItem('calendar','%s')}catch(e){}"%cal)
    pg.goto('http://localhost:8792/index.html'); pg.wait_for_timeout(4000)
    r=pg.evaluate(JS,{'dates':['2026-12-25','2027-03-25','2027-04-01','2027-06-24']})
    print(json.dumps(r)[:1500],errs[:3],time.time()-t)
