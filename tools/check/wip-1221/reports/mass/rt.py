import json
from playwright.sync_api import sync_playwright
refs=json.load(open('emptyrefs.json'))
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=br.new_context().new_page(); pg.goto('http://localhost:8794/index.html#Adv1'); pg.wait_for_timeout(3000)
    r=pg.evaluate("async(refs)=>{const o={};for(const x of refs){try{o[x]=[(await ProprOP.readingText('la',x)).length,(await ProprOP.readingText('en',x)).length]}catch(e){o[x]=String(e)}}return o}",refs)
    for k,v in r.items():
        if v[0]<20 or v[1]<20: print('BAD',k,v)
    print(len(r))
