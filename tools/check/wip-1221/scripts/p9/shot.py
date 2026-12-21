import asyncio,sys
from playwright.async_api import async_playwright
async def main(rite,d,h,out):
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':900,'height':1400})
        await ctx.route('**/fonts.googleapis.com/**', lambda r: r.abort()); await ctx.route('**/fonts.gstatic.com/**', lambda r: r.abort())
        await ctx.add_init_script("localStorage.setItem('officeRite', '%s')" % rite)
        pg=await ctx.new_page(); await pg.goto('http://127.0.0.1:8791/office.html#%s&d=%s'%(h,d)); await pg.wait_for_timeout(1500)
        await pg.screenshot(path=out, full_page=False); await b.close()
asyncio.run(main(*sys.argv[1:]))
