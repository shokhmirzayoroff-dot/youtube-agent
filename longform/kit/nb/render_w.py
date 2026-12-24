# usage: python3 render.py PAGE.html FIRST_FRAME END_FRAME outdir   (30 fps; skips frames that already exist)
# run two at once (0..N/2 and N/2..N) - the box has 2 CPU cores.
import sys,asyncio,os
from playwright.async_api import async_playwright
ARGS=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]
async def main(page,a,b,out):
    os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        br=await p.chromium.launch(args=ARGS,executable_path="/opt/pw-browsers/chromium"); pg=await br.new_page(viewport={"width":960,"height":540},device_scale_factor=2)
        pg.on("pageerror",lambda e:print("ERR",e,flush=True))
        await pg.goto(f"http://localhost:8766/{page}#x"); await pg.wait_for_function("window.ready===true",timeout=120000); await pg.wait_for_timeout(600)
        for f in range(a,b):
            fn=f"{out}/f{f:05d}.jpg"
            if os.path.exists(fn): continue
            await pg.evaluate(f"R({f/30:.5f})"); await pg.screenshot(path=fn,type="jpeg",quality=92)
        await br.close()
asyncio.run(main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]))
