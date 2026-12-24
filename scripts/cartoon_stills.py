"""One still per shot of a planned cartoon Short: python scripts/cartoon_stills.py out/c/uz-2026-12-25.work sheet.jpg [t1,t2,...]"""
import asyncio, io, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cartoon import serve, ARGS
from PIL import Image
async def go(work, out, ts, w=300, cols=7):
    from playwright.async_api import async_playwright
    s = serve(work / "site"); ims = []
    async with async_playwright() as p:
        kw = {"executable_path": os.environ["CARTOON_BROWSER"]} if os.environ.get("CARTOON_BROWSER") else {}
        br = await p.chromium.launch(args=ARGS, **kw); pg = await br.new_page(viewport={"width": 540, "height": 960}, device_scale_factor=2); pg.on("pageerror", lambda e: print("ERR", str(e)[:300]))
        await pg.goto(f"http://127.0.0.1:{s.server_address[1]}/dk.html", wait_until="commit"); await pg.wait_for_function("window.ready===true", timeout=100000); await pg.wait_for_timeout(400)
        for t in ts: await pg.evaluate(f"R({t})"); ims.append(Image.open(io.BytesIO(await pg.screenshot(type="jpeg", quality=90))).resize((w, w * 16 // 9), Image.LANCZOS))
        await br.close()
    h = w * 16 // 9; S = Image.new("RGB", (cols * (w + 6), ((len(ims) + cols - 1) // cols) * (h + 6)), "white")
    for i, im in enumerate(ims): S.paste(im, (i % cols * (w + 6), i // cols * (h + 6)))
    S.save(out, quality=88)
work = Path(sys.argv[1]).resolve(); D = json.loads((work / "plan.json").read_text())["DK"]; sh = [h["t"] for s in D["scenes"] for h in s["shots"]] + [D["TOTAL"]]
asyncio.run(go(work, sys.argv[2], [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [round(a + (b - a) * 0.72, 2) for a, b in zip(sh, sh[1:])]))
