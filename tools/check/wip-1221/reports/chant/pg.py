import json,sys,datetime,time
from playwright.sync_api import sync_playwright
JS='''()=>[...document.querySelectorAll('.o-chant')].map(b=>({id:b.dataset.id||null,mode:b.dataset.mode,kind:b.dataset.kind,g:(b.dataset.g||'').slice(0,70),lines:b.querySelectorAll('svg').length,err:/error|Error/.test(b.textContent)?b.textContent.slice(0,80):'',prev:(b.previousElementSibling?b.previousElementSibling.textContent:'').slice(0,50),next:(b.nextElementSibling?b.nextElementSibling.textContent:'').slice(0,50)}))'''
hours=sys.argv[1].split(','); out={}
dates=[datetime.date(2026,12,21)+datetime.timedelta(n) for n in range(17) if n in (0,3,4,6,12,15,16)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for rite in ('1954','1909'):
        ctx=b.new_context(viewport={'width':800,'height':900}); pg=ctx.new_page()
        pg.add_init_script("localStorage.setItem('officeChant','1');localStorage.setItem('officeRite','%s');"%rite)
        pg.goto('http://127.0.0.1:8793/office.html#Completorium&d=2026-12-21'); time.sleep(2)
        for d in dates:
            for h in hours:
                pg.evaluate("h=>{location.hash=h}",'#%s&d=%s'%(h,d.isoformat()))
                time.sleep(0.4)
                for _ in range(40):
                    w=pg.evaluate("()=>(window.OPChant?OPChant.waiting():0)+document.querySelectorAll('.chant-wait').length")
                    if w==0: break
                    time.sleep(0.5)
                # force drawing of far ones
                pg.evaluate("()=>window.scrollTo(0,document.body.scrollHeight)"); time.sleep(0.6)
                for _ in range(30):
                    w=pg.evaluate("()=>document.querySelectorAll('.chant-wait').length")
                    if w==0: break
                    time.sleep(0.5)
                out['%s|%s|%s'%(rite,d,h)]=pg.evaluate(JS)
        ctx.close()
    b.close()
json.dump(out,open('pg_%s.json'%sys.argv[2],'w'),ensure_ascii=False)
print('done',len(out))
