# usage: python3 stills.py PAGE.html 1.5,4.2,9 out_prefix   -> full-size JPEG stills at those seconds
import sys,asyncio
from playwright.async_api import async_playwright
ARGS=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]
async def main(page,ts,pref):
    async with async_playwright() as p:
        br=await p.chromium.launch(args=ARGS,executable_path="/opt/pw-browsers/chromium"); pg=await br.new_page(viewport={"width":960,"height":540},device_scale_factor=2)
        pg.on("pageerror",lambda e:print("ERR",e,flush=True))
        await pg.goto(f"http://localhost:8766/{page}#x"); await pg.wait_for_function("window.ready===true",timeout=120000); await pg.wait_for_timeout(600)
        for t in ts:
            await pg.evaluate(f"R({t})"); await pg.screenshot(path=f"{pref}_{t:05.2f}.jpg",type="jpeg",quality=88)
        await br.close()
asyncio.run(main(sys.argv[1],[float(x) for x in sys.argv[2].split(",")],sys.argv[3]))
