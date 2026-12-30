"""Block-style Short: page, stills, frames, sound, finished file.
  python blok/build.py 001-yolgon-uy --stills 1.0,2.9,12      pictures only (out/blok/<id>/stills)
  python blok/build.py 001-yolgon-uy                          the whole video (out/blok/<id>.mp4)
Needs node, ffmpeg, playwright, numpy, scipy. The voice and all times are already in the story folder, so no AI is needed."""
import asyncio, json, os, shutil, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(ROOT / "scripts"))
import cartoon as C

def site(sid):
    S = HERE / "stories" / sid; long = not S.exists() and (ROOT / "longform/blok" / sid).exists(); S = ROOT / "longform/blok" / sid if long else S; out = ROOT / "out" / "blok" / sid; W = out / "site"; W.mkdir(parents=True, exist_ok=True); P = json.loads((S / "plan.json").read_text()); st = json.loads((S / "story.json").read_text()); P.update({k: st[k] for k in ("map", "who", "tx", "language", "wide") if k in st}); base = st.get("base", sid)
    if not (HERE / "node_modules").exists(): subprocess.run(["npm", "install", "--no-audit", "--no-fund", "--silent"], cwd=HERE, check=True)
    home = "../longform/blok" if long else "./stories"; entry = HERE / f".entry-{sid}.ts"; entry.write_text(f"import story from '{home}/{base}/story';import {{start}} from './src/main';start(story as any);")
    try: subprocess.run(["npx", "esbuild", entry.name, "--bundle", "--format=iife", f"--outfile={W / 'story.js'}", "--log-level=warning"], cwd=HERE, check=True)
    finally: entry.unlink()
    for f in ("lib2d.js", "DK_ui.js"): shutil.copy(ROOT / "cartoon/page" / f, W / f)
    shutil.copytree(ROOT / "cartoon/page/fonts", W / "fonts", dirs_exist_ok=True); shutil.copy(HERE / "page.html", W / "dk.html")
    (W / "data.js").write_text('window.D={"S":[],"TOTAL":30,"END_N":999,"subs":[]};window.PLAN=' + json.dumps(P, ensure_ascii=False) + ";window.DK={TOTAL:PLAN.total,bigs:PLAN.bigs,caps:PLAN.caps,wipes:[],cta:null};")
    return S, out, W, P

async def stills(W, ts, folder):
    from playwright.async_api import async_playwright
    folder.mkdir(parents=True, exist_ok=True); s = C.serve(W)
    async with async_playwright() as p:
        kw = {"executable_path": os.environ["CARTOON_BROWSER"]} if os.environ.get("CARTOON_BROWSER") else {}; b = await p.chromium.launch(args=C.ARGS, **kw); pg = await b.new_page(viewport=C.VIEW, device_scale_factor=1)
        pg.on("pageerror", lambda e: print("PAGE ERROR", str(e)[:600])); pg.on("console", lambda m: m.type in ("error",) and print("console:", m.text[:300]))
        await pg.goto(f"http://127.0.0.1:{s.server_address[1]}/dk.html"); await pg.wait_for_function("window.ready===true", timeout=100000)
        if not ts: ts = [round(a + (b2 - a) * .62, 2) for a, b2 in await pg.evaluate("SHOTS.map(q=>[q[0],Math.min(q[1],PLAN.total)])")]
        for t in ts: q = time.time(); await pg.evaluate(f"R({t})"); await pg.screenshot(path=str(folder / f"{t:06.2f}.jpg"), type="jpeg", quality=90); print(t, f"{time.time() - q:.1f}s", flush=True)
        await b.close()
    s.shutdown()

def main(sid, args):
    S, out, W, P = site(sid)
    if P.get("wide"): C.VIEW = {"width": 960, "height": 540}  # regular 16:9 film
    if "--stills" in args:
        v = args[args.index("--stills") + 1] if len(args) > args.index("--stills") + 1 else ""; f = out / "stills"; shutil.rmtree(f, ignore_errors=True); asyncio.run(stills(W, [float(x) for x in v.split(",") if x], f)); return
    import blok_audio; blok_audio.mix(S, P, out / "mix.wav")
    n = C.render(W, P["total"], out / "fr", int(os.environ.get("CARTOON_WORKERS", max(2, os.cpu_count() or 2)))); st = json.loads((S / "story.json").read_text()); final = ROOT / "out" / "blok" / f"{sid}.mp4"
    C.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(C.FPS), "-i", str(out / "fr/f%05d.jpg"), "-i", str(out / "mix.wav"), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
           "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.82:level=false", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{n / C.FPS:.3f}", "-movflags", "+faststart", str(final)])
    (final.with_suffix(".meta.json")).write_text(json.dumps({k: st[k] for k in ("channel", "language", "madeForKids", "category", "title", "description", "tags")} | {"video": final.name}, ensure_ascii=False, indent=1)); print("DONE", final)

if __name__ == "__main__": sys.path.insert(0, str(HERE)); main(sys.argv[1], sys.argv[2:])
