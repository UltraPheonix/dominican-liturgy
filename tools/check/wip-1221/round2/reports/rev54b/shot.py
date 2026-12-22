import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1000,'height':900})
        for u in ('**/fonts.googleapis.com/**','**/fonts.gstatic.com/**','**/cloudflareinsights.com/**'): await ctx.route(u,lambda r:r.abort())
        await ctx.add_init_script("localStorage.setItem('officeRite','1954')")
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:8791/office.html?d=2027-04-25&h=Prima#2027-04-25/Prima'); await pg.wait_for_timeout(3500)
        t=await pg.evaluate("document.body.innerText"); print(await pg.title(), len(t)); i=t.find('Litaniæ'); print(i, t[max(0,i-400):i+700]); print(errs[:5])
        h=await pg.evaluate("(()=>{for(const e of document.querySelectorAll('h2,h3,h4,.o-h')) if(/Litaniæ/.test(e.textContent)){e.scrollIntoView();return e.outerHTML.slice(0,200)}})()"); print(h)
        await pg.wait_for_timeout(300); await pg.screenshot(path='/tmp/qc/out/rev54b/img/litany.png')
        await b.close()
asyncio.run(main())
