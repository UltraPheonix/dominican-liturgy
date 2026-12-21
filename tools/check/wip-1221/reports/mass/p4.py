from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=br.new_context().new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:print('C',m.text[:200]) if m.type=='error' else 0)
    pg.on('requestfailed',lambda r:print('FAIL',r.url))
    pg.on('response',lambda r:print(r.status,r.url) if 'prefaces' in r.url else 0)
    pg.goto('http://localhost:8794/index.html'); pg.wait_for_timeout(3000)
    print(pg.url, pg.evaluate('()=>[typeof PREFACES, typeof ProprOP, document.scripts.length]'))
