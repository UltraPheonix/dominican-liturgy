import sys,time
from playwright.sync_api import sync_playwright
rite,date,hour=sys.argv[1:4]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':800,'height':900})
    pg.add_init_script("localStorage.setItem('officeChant','1');localStorage.setItem('officeRite','%s');"%rite)
    pg.goto('http://127.0.0.1:8793/office.html#%s&d=%s'%(hour,date)); time.sleep(3)
    for _ in range(3):
        pg.evaluate("()=>window.scrollTo(0,document.body.scrollHeight)"); time.sleep(1.5)
    r=pg.evaluate("""()=>[...document.querySelectorAll('.o-chant[data-kind=hy]')].map(b=>({id:b.dataset.id,txt:[...b.querySelectorAll('svg')].map(s=>[...s.querySelectorAll('text')].map(t=>t.textContent).join('')).join(' / ')}))""")
    print(r)
    t=pg.evaluate("()=>document.querySelector('#office').innerText.indexOf('Gl\u00f3ria tibi')")
    print('page has Gloria tibi text:',t)
    b.close()
