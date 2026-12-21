import sys,json
from playwright.sync_api import sync_playwright
O='/tmp/qc/out/rites/img/'
def run(jobs):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-dev-shm-usage'])
        for j in jobs:
            w,h=j.get('size',(390,844)); c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=j.get('dpr',2 if w<800 else 1),color_scheme=j.get('scheme','light'),is_mobile=w<800,has_touch=w<800,service_workers='block')
            st={'seenNew':'x','welcomed':'1','ritesLang':j.get('lang','both')+'@tap'}; st.update(j.get('ls',{}))
            c.add_init_script('try{var s=%s;Object.keys(s).forEach(function(k){localStorage.setItem(k,s[k])});sessionStorage.setItem("fbAsked","1")}catch(e){}'%json.dumps(st))
            pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); pg.on('console',lambda m:er.append(m.text) if m.type=='error' else None)
            pg.goto('http://127.0.0.1:8796/'+j['url']); pg.wait_for_timeout(j.get('wait',1200))
            for s in j.get('do',[]): pg.evaluate(s); pg.wait_for_timeout(250)
            pg.add_style_tag(content='.new-dlg,.fb-card,.wel,.tour{display:none!important}')
            sw=pg.evaluate('[document.documentElement.scrollWidth,innerWidth]')
            pg.screenshot(path=O+j['out']+'.png',full_page=j.get('full',False)); print(j['out'],'scrollW',sw,'errors',er[:4]); c.close()
        b.close()
if __name__=='__main__': run(json.load(open(sys.argv[1])))
