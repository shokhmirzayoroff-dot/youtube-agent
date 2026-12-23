import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"],executable_path="/opt/pw-browsers/chromium"); pg=await br.new_page(viewport={"width":960,"height":540})
        await pg.goto("http://localhost:8766/en.html"); await pg.wait_for_function("window.ready===true",timeout=30000)
        json.dump(dict(shots=await pg.evaluate("SHOTS"),title=await pg.evaluate("TITLE")),open('en/shots.json','w'))
        sv=await pg.evaluate("""({d:W2D(),a:0})""") if False else None
        await br.close()
asyncio.run(main())
