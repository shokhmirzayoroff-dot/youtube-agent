import sys,asyncio,base64,json
from playwright.async_api import async_playwright
ARGS=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(args=ARGS,executable_path="/opt/pw-browsers/chromium"); pg=await br.new_page(viewport={"width":960,"height":540})
        await pg.goto("http://localhost:8766/en.html"); await pg.wait_for_function("window.ready===true",timeout=40000); await pg.wait_for_timeout(300)
        for x in sys.argv[1:]:
            m=json.loads(await pg.evaluate(f"R3({float(x)})")); open(f"enp/F{x}.jpg","wb").write(base64.b64decode(await pg.evaluate("grab(0.9)"))); print(x,m['id'],m['k'])
        await br.close()
asyncio.run(main())
