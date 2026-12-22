import sys,re,itertools
from playwright.sync_api import sync_playwright
U='http://127.0.0.1:8811/rites.html'; n=0; bad=0
O={'viaticum':dict(era=['old','new'],sex=['f'],num=['more'],via=['viat','ord'],rub=['short','full']),
 'commendation':dict(era=['old','new'],sex=['f'],prot=['no','yes'],rub=['short','full']),
 'burial':dict(era=['old','new'],dead=['rel','ext','extf','chi'],sex=['f'],rub=['short','full'])}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_context(viewport={'width':390,'height':900}).new_page(); errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)))
    def load(tab,st):
        global n
        n+=1; g.goto(U+'?x=1'); g.evaluate("s=>localStorage.setItem('rites2',JSON.stringify(s))",st); g.goto(U+'?y=%d#%s'%(n,tab)); g.wait_for_selector('.rt-text .rt-part',timeout=20000)
    for tab,opts in O.items():
        ks=list(opts)
        for v in itertools.product(*opts.values()):
            st=dict(zip(ks,v))
            if tab=='viaticum' and st['era']=='old' and st['via']=='ord': continue
            load(tab,st); t=g.evaluate("()=>document.querySelector('.rt-text').textContent"); h=g.evaluate("()=>[document.querySelectorAll('.rt-text .rt-l').length,document.querySelectorAll('.rt-text p:empty').length,document.documentElement.scrollWidth]")
            m=re.findall(r'.{0,20}(?:[{}\[\]|‹›¦]|undefined|⁎|\*\*).{0,20}',t)
            if m or h[1] or h[2]>390: bad+=1; print('BAD',tab,v,h,m[:3])
        print(tab,'done',n)
    print('pages',n,'bad',bad,'errors',errs[:5])
    for tab,st,sec,name in (('viaticum',dict(era='new',rub='short'),'ad','v'),('burial',dict(era='old',dead='rel',sex='m',rub='short'),'del','b')):
        load(tab,st); g.evaluate("id=>document.getElementById(id).scrollIntoView()",tab+'-'+sec); g.wait_for_timeout(300); g.screenshot(path='img/s_%s.png'%name)
    b.close()
