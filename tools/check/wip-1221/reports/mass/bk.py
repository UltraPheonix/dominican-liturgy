import json,time,sys
from playwright.sync_api import sync_playwright
src=open('/tmp/wt-qc/tools/check/year_check.py').read()
BOOK=src.split('BOOK = r"""')[1].split('"""')[0]
dates=['2026-12-24','2026-12-25','2027-01-01','2027-01-06','2027-02-02','2027-02-10','2027-03-25','2027-03-28','2027-05-16']
keys={}
for cal in ('60','39'):
    for x in json.load(open('m%s.json'%cal))['res']: keys[(cal,x['date'])]=x.get('key') or 'day'
out=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=br.new_context(timezone_id='Europe/Lisbon'); pg=ctx.new_page(); be=[]
    pg.on('pageerror',lambda e:be.append(str(e)[:150]))
    pg.on('console',lambda m:be.append('console: '+m.text[:150]) if m.type=='error' else None)
    pg.on('response',lambda r:be.append('http %d %s'%(r.status,r.url[-60:])) if r.status>=400 else None)
    t00=time.time()
    for cal in ('60','39'):
      for iso in dates:
        for kind in (('choir','priest','cong') if cal=='60' else ('choir','cong')):
            if time.time()-t00>230: break
            del be[:]; t0=time.time()
            url='http://localhost:8794/booklet.html?b=%s#%s&d=%s&ordo=sung&cal=19%s'%(kind,keys[(cal,iso)],iso,cal)
            rec={'cal':cal,'date':iso,'kind':kind,'key':keys[(cal,iso)]}
            try:
                pg.goto(url,wait_until='load',timeout=60000)
                try: pg.wait_for_function("()=>document.body.classList.contains('b-ready')",timeout=40000)
                except Exception: pass
                pg.wait_for_timeout(800); r=pg.evaluate(BOOK); r.pop('heads',None); rec.update(r)
            except Exception as e: rec['fatal']=str(e)[:200]
            rec['errs']=list(be)[:4]; rec['secs']=round(time.time()-t0,1); out.append(rec)
            print(cal,iso,kind,rec.get('pages'),rec.get('ready'),rec.get('chants'),rec.get('chantsEmpty'),rec.get('bad'),rec['errs'][:1],rec.get('fatal'),flush=True)
    json.dump(out,open('bk.json','w'))
