import sys,re,json,itertools
from playwright.sync_api import sync_playwright
U='http://127.0.0.1:8931/rites.html'
bad=[]; n=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':1200,'height':900}); g=c.new_page(); errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)))
    def load(tab,st):
        g.goto(U+'?x=1'); g.evaluate("s=>localStorage.setItem('rites2',JSON.stringify(s))",st); g.goto(U+'?y=%d#%s'%(n,tab)); g.reload(); g.wait_for_selector('.rt-text .rt-part',timeout=20000)
    print('errors',errs)
    # pictures
    def shot(tab,st,w,h,name,sec='',js=''):
        g.set_viewport_size({'width':w,'height':h}); load(tab,st)
        if sec: g.evaluate("id=>document.getElementById(id).scrollIntoView()",tab+'-'+sec)
        if js: g.evaluate(js)
        g.wait_for_timeout(300); g.screenshot(path='img/s_%s.png'%name); print(name,g.evaluate("()=>[document.documentElement.scrollWidth,innerWidth]"))
    S0=dict(era='new',sex='m',num='one',via='viat',rub='short',prot='yes',dyp='rel')
    for r in ('short','full'):
        for v in ('viat','ord'): load('viaticum',dict(S0,via=v,rub=r)); print(v,r,g.evaluate("()=>Array.from(document.querySelectorAll('.rt-text .rt-fold summary')).map(x=>x.textContent).join(' | ')"),re.findall(r'.{0,20}(?:[{}\[\]|]|undefined|⁎).{0,20}',g.evaluate("()=>document.querySelector('.rt-text').textContent"))[:3])
    g.evaluate("()=>localStorage.setItem('ritesLang','both')"); print({k:v for k,v in g.evaluate("()=>Object.fromEntries(Object.entries(localStorage))").items() if len(v)<60})
    shot('commendation',dict(S0,dyp='sec'),1200,1500,'c5','bmv',"()=>{const x=[...document.querySelectorAll('.rt-rb')].find(e=>/Here the Passions/.test(e.textContent)); x.scrollIntoView(); document.querySelector('.rt-lang [data-v=both], [data-v=both]')?.click()}")
    # the old saved "no" must not hide the prayers; the name in its case for a lay person
    load('commendation',dict(era='new',sex='m',prot='no')); print('old saved no:',g.evaluate("()=>!!document.getElementById('commendation-prot')"))
    load('commendation',dict(S0,dyp='sec',sex='f')); g.evaluate("()=>document.querySelector('.rt-setbtn').click()"); i=g.locator('.rt-side input[lang=en]').first; i.fill('Catherine'); g.wait_for_timeout(400); print('names:',g.evaluate("()=>Array.from(document.querySelectorAll('.rt-text .rt-n')).slice(0,8).map(x=>x.textContent)")); g.screenshot(path='img/s_set.png')
    print('head:',g.evaluate("()=>[document.querySelector('h1').textContent,document.querySelector('.rt-setbtn').textContent,(document.querySelector('.rt-need')||{}).textContent]"))
    b.close()
