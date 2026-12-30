"""Cover of a block film: python3 longform/blok/cover.py NAME "LINE 1|LINE 2" (or "LEFT||RIGHT") [top in percent]. Takes the picture the story draws 24 s after its end."""
import base64, json, subprocess, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parents[2]; n, words = sys.argv[1:3]; top = sys.argv[3] if len(sys.argv) > 3 else "4"; t = json.loads((R / f"longform/blok/{n}/plan.json").read_text())["total"] + 24.4
o = R / f"out/blok/{n}/stills"; before = set(o.glob("*")); subprocess.run([sys.executable, str(R / "blok/build.py"), n, "--stills", f"{t:.2f}"], check=True, stdout=subprocess.DEVNULL); f = max(o.glob("*.jpg"), key=lambda p: p.stat().st_mtime)
font = next((R / f"out/blok/{n}/site").rglob("*900*.woff2")); b = lambda p: base64.b64encode(Path(p).read_bytes()).decode()
rows = "".join(f'<div style="font-size:{s}px;color:{c};transform:rotate(-2deg)">{w}</div>' for w, c, s in zip(words.split("|"), ("#ffd447", "#ffffff"), (150, 104)))
if '||' in words: rows = '<div style="display:flex;justify-content:space-between;padding:0 45px;font-size:138px;color:#ffd447">' + ''.join(f'<div style="width:480px">{w}</div>' for w in words.split('||')) + '</div>'
html = f'''<style>@font-face{{font-family:M;src:url(data:font/woff2;base64,{b(font)})}}body{{margin:0;width:1280px;height:720px;background:url(data:image/jpeg;base64,{b(f)}) center/cover}}div.t{{position:absolute;top:{top}%;width:100%;text-align:center;font:900 100px/1.02 M;letter-spacing:-2px;-webkit-text-stroke:26px #231a2e;paint-order:stroke fill;filter:drop-shadow(0 8px 0 #231a2e)}}</style><div class=t>{rows}</div>'''
with sync_playwright() as p:
    g = p.chromium.launch(executable_path="/opt/pw-browsers/chromium"); q = g.new_page(viewport=dict(width=1280, height=720)); q.set_content(html); q.evaluate("document.fonts.ready"); q.wait_for_timeout(500); q.screenshot(path=str(R / f"longform/thumbs/{n}.jpg"), type="jpeg", quality=92); g.close()
