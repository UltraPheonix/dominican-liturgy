import sys,re,json,itertools
from playwright.sync_api import sync_playwright
U='http://127.0.0.1:8931/rites.html'
bad=[]; n=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':1200,'height':900}); g=c.new_page(); errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)))
    def load(tab,st):
        g.goto(U+'?x=1'); g.evaluate("s=>localStorage.setItem('rites2',JSON.stringify(s))",st); g.goto(U+'?y=%d#%s'%(n,tab)); g.reload(); g.wait_for_selector('.rt-text .rt-part',timeout=20000)
    for tab,opts in (('viaticum',dict(era=['old','new'],sex=['m'],num=['one','more'],via=['viat','ord'],rub=['short','full'])),('commendation',dict(era=['old','new'],sex=['m','f'],dyp=['rel','sec'],prot=['no','yes'],rub=['short','full']))):
        ks=list(opts)
        for v in itertools.product(*opts.values()):
            st=dict(zip(ks,v)); n+=1
            if tab=='viaticum' and st['era']=='old' and st['via']=='ord': continue
            if tab=='commendation' and st['prot']=='no' and (st['dyp']=='sec' or st['sex']=='f'): continue
            load(tab,st); t=g.evaluate("()=>document.querySelector('.rt-text').textContent"); h=g.evaluate("()=>[document.querySelector('h1').textContent,Array.from(document.querySelectorAll('.rt-text .rt-part h2')).map(x=>x.textContent).join(' | '),document.querySelectorAll('.rt-text .rt-l').length,document.querySelectorAll('.rt-text p:empty').length]")
            m=re.findall(r'.{0,20}(?:[{}\[\]|]|undefined|⁎|\*\*).{0,20}',t)
            print(tab,v,h[2],h[3],h[0][:70],'BAD' if m else '',m[:3]); 
            print('   ',h[1][:420]) if st['rub']=='short' and st['sex']=='m' else None
    print('errors',errs)
    # pictures
    def shot(tab,st,w,h,name,sec='',js=''):
        g.set_viewport_size({'width':w,'height':h}); load(tab,st)
        if sec: g.evaluate("id=>document.getElementById(id).scrollIntoView()",tab+'-'+sec)
        if js: g.evaluate(js)
        g.wait_for_timeout(300); g.screenshot(path='img/s_%s.png'%name); print(name,g.evaluate("()=>[document.documentElement.scrollWidth,innerWidth]"))
    S0=dict(era='new',sex='m',num='one',via='viat',rub='short',prot='yes',dyp='rel')
    shot('viaticum',dict(S0,via='ord'),1200,1700,'v1'); shot('viaticum',S0,390,1300,'v2'); shot('viaticum',dict(S0,via='ord'),390,1300,'v3','ven')
    shot('commendation',dict(S0,dyp='sec',sex='f'),1200,1800,'c1'); shot('commendation',dict(S0,dyp='sec'),390,1300,'c2','que'); shot('commendation',S0,390,1300,'c3','lor'); shot('commendation',dict(S0,rub='full',era='old',dyp='sec'),1200,1700,'c4','que'); shot('commendation',dict(S0,dyp='sec'),1200,1500,'c5','bmv')
    # the old saved "no" must not hide the prayers; the name in its case for a lay person
    load('commendation',dict(era='new',sex='m',prot='no')); print('old saved no:',g.evaluate("()=>!!document.getElementById('commendation-prot')"))
    load('commendation',dict(S0,dyp='sec',sex='f')); g.evaluate("()=>document.querySelector('.rt-setbtn').click()"); i=g.locator('.rt-side input[lang=en]').first; i.fill('Catherine'); g.wait_for_timeout(400); print('names:',g.evaluate("()=>Array.from(document.querySelectorAll('.rt-text .rt-n')).slice(0,8).map(x=>x.textContent)")); g.screenshot(path='img/s_set.png')
    print('head:',g.evaluate("()=>[document.querySelector('h1').textContent,document.querySelector('.rt-setbtn').textContent,(document.querySelector('.rt-need')||{}).textContent]"))
    b.close()
