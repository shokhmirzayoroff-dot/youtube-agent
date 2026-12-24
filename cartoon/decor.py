"""Rebuild page/decor.js: the drawn animals, plants and things that stand in the backgrounds (names used in src/dk_decor2.txt).
   python3 cartoon/decor.py      needs the picture list in engine/data and, for new names, network access"""
import base64, colorsys, json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent; sys.path.insert(0, str(R.parent / "scripts")); import cartoon
names = sorted(set(re.findall(r'\.c\("([a-z -]+)"', (R / "src/dk_decor2.txt").read_text())) | {"tropical fish", "blowfish", "fish"})
out = {}
for n in names:
    s = base64.b64decode(cartoon.svg_uri(n).split(",", 1)[1]).decode()
    if 'width="' not in s[:300]: s = s.replace("<svg", '<svg width="32" height="32"', 1)
    if n == "ferris wheel":   # purple steel -> painted blue-grey
        def calm(m):
            r, g, b = [int(m[1][i:i + 2], 16) / 255 for i in (0, 2, 4)]; H, L, S = colorsys.rgb_to_hls(r, g, b)
            return m[0] if not .62 < H < .92 else "#" + "".join(f"{round(v * 255):02X}" for v in colorsys.hls_to_rgb(.56, min(.9, L * 1.15), S * .34))
        s = re.sub(r"#([0-9A-Fa-f]{6})\b", calm, s)
    out[n] = re.sub(r"\s*\n\s*", " ", s)
(R / "page/decor.js").write_text("// pictures: Fluent Emoji by Microsoft (MIT)\nwindow.DECO=" + json.dumps(out, ensure_ascii=False) + ";\n", encoding="utf8"); print(len(out), "pictures", (R / "page/decor.js").stat().st_size // 1024, "KB")
