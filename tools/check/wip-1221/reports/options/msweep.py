import sys,json,time,datetime
from playwright.sync_api import sync_playwright
cal,a,b,outf=sys.argv[1:5]
JS=r"""async (arg)=>{const P=ProprOP,out=[];const wait=ms=>new Promise(x=>setTimeout(x,ms));
 const di=document.querySelector('#date');
 for(const ds of arg.dates){const r={date:ds,forms:{}};
  di.value=ds;di.dispatchEvent(new Event('change',{bubbles:true}));await wait(60);
  const [y,m,dd]=ds.split('-').map(Number);const rr=P.massesOf(new Date(y,m-1,dd,12));
  r.key=rr.win;r.alts=(rr.alts||[]).length;r.lack=!!rr.lack;r.votive=!document.querySelector('#votField').hidden;
  r.altBtns=document.querySelectorAll('#dayAlts button, #dayAlts a').length;
  r.massOpts=document.querySelector('#selMass').options.length;
  for(const f of ['','low','sung','solemn','conv']){const bt=document.querySelector('#segForm [data-v="'+f+'"]');
    if(!bt){r.forms[f]='nobtn';continue}
    bt.click();await wait(40);
    const mm=document.querySelector('#mass');const t=mm.innerText;
    r.forms[f]=[t.length,mm.querySelectorAll('h2,h3,.sec').length,/could not be|undefined|NaN|\[object|in preparation|in præparatione/i.test(t)?1:0, bt.getAttribute('aria-checked')==='true'?1:0];}
  out.push(r)} return out}"""
dates=[];d=datetime.date.fromisoformat(a);e=datetime.date.fromisoformat(b)
while d<=e: dates.append(d.isoformat()); d+=datetime.timedelta(days=1)
t=time.time()
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=br.new_context(timezone_id='Europe/Lisbon').new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script("try{localStorage.setItem('calendar','%s')}catch(e){}"%cal)
    pg.goto('http://localhost:8792/index.html?m'); pg.wait_for_timeout(4000)
    res=[]
    for i in range(0,len(dates),20): res+=pg.evaluate(JS,{'dates':dates[i:i+20]})
    json.dump({'res':res,'errs':errs},open(outf,'w'))
    print(cal,len(res),errs[:3],time.time()-t)
