from playwright.sync_api import sync_playwright
B="http://127.0.0.1:8795/"
def st(pg): return pg.evaluate("()=>({h:location.hash,title:(document.getElementById('dayTitle')||{}).innerText,meta:(document.getElementById('dayMeta')||{}).innerText,len:document.getElementById('office').innerText.length,first:document.getElementById('office').innerText.slice(0,80).replace(/\\n/g,' / ')})")
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
    ctx.add_init_script("try{localStorage.setItem('seenNew','2026-12-13');localStorage.setItem('tourDone','1');localStorage.setItem('welDone','1');localStorage.setItem('plcDone','1')}catch(e){}")
    pg=ctx.new_page();errs=[];fails=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:200]));pg.on('console',lambda m:errs.append('c:'+m.text[:150]) if m.type=='error' else None)
    pg.on('response',lambda r:fails.append((r.status,r.url[-70:])) if r.status>=400 else None)
    pg.goto(B+'office.html');pg.wait_for_timeout(3000);print('load',st(pg))
    for h in ['Matins','Lauds','Prime','Terce','Sext','None','Vespers','Compline']:
        pg.click(f'button.ph-oc:text-is("{h}")');pg.wait_for_timeout(700);s=st(pg);print(h,s['h'],s['len'],s['first'][:60])
    pg.click('.ph-app #nextDay, #nextDay');pg.wait_for_timeout(800);print('next',st(pg))
    pg.click('#prevDay');pg.click('#prevDay');pg.wait_for_timeout(800);print('prev2',st(pg))
    pg.go_back();pg.wait_for_timeout(800);print('back->',pg.url)
    # share link
    pg.goto(B+'office.html#Vesperae&d=2027-03-25');pg.wait_for_timeout(2500);print('share',st(pg))
    pg.goto(B+'office.html#Completorium&d=2027-12-31');pg.wait_for_timeout(2500);print('last',st(pg))
    pg.goto(B+'office.html#Matutinum&d=2028-01-02');pg.wait_for_timeout(2500);print('beyond',st(pg))
    pg.goto(B+'office.html#Matutinum&d=2026-10-30');pg.wait_for_timeout(2500);print('before',st(pg))
    pg.goto(B+'office.html#Foo&d=zzz');pg.wait_for_timeout(2500);print('garbage',st(pg))
    pg.screenshot(path='/tmp/qc/out/ui/s/off_garbage.png')
    print('errs',errs[:6],'fails',fails[:6])
