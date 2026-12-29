"""Turn the recorded lines of a story into one voice track with a moment for every word, line and event.
  /home/claude/nb/tts/v/bin/python blok/plan.py blok/stories/001-yolgon-uy /home/claude/nb/tts/try/blok1
Writes voice.mp3 and plan.json into the story folder; everything after this step runs on GitHub without a voice model."""
import sys, json, re, subprocess, numpy as np
sys.path.insert(0, "/home/claude/nb/tts")
from voice_google import hear, F, N, load
S, O = sys.argv[1], sys.argv[2]; SR = 48000; st = json.load(open(S + "/story.json")); L = json.load(open(O + "/lines.json"))
clean = lambda s: re.sub(r"\[[^\]]+\]\s*", "", s).strip()

def words(x16, text, near=None):
    """start of every word: align the letters that are heard with the letters of the script"""
    W = text.split(); q = np.zeros(4800, np.float32); H = [(c, max(0, a - .3)) for c, a in hear(np.concatenate([q, (x16 * .9 / np.abs(x16).max()).astype(np.float32), q]))]  # silence around a line and full loudness: without them the end is heard badly
    if near is not None and len(H) < .6 * len(F(N(text)).replace(" ", "")):  # some lines are heard only next to another line
        z = lambda a: (a * .9 / np.abs(a).max()).astype(np.float32); H = [(c, max(0, a - .3)) for c, a in hear(np.concatenate([q, z(x16), q, q, z(near), q])) if a - .3 < len(x16) / 16000 + .15]
    T = [(c, i) for i, w in enumerate(W) for c in F(N(w)).replace(" ", "")]; n, m = len(T), len(H)
    D = np.zeros((n + 1, m + 1), np.int32); D[:, 0] = range(n + 1); D[0] = range(m + 1)
    for i in range(1, n + 1):
        for j in range(1, m + 1): D[i, j] = min(D[i - 1, j] + 1, D[i, j - 1] + 1, D[i - 1, j - 1] + (T[i - 1][0] != H[j - 1][0]))
    i, j, A = n, m, {}
    while i and j:
        if D[i, j] == D[i - 1, j - 1] + (T[i - 1][0] != H[j - 1][0]): A.setdefault(T[i - 1][1], []).append(H[j - 1][1]); i -= 1; j -= 1
        elif D[i, j] == D[i - 1, j] + 1: i -= 1
        else: j -= 1
    end = len(x16) / 16000; s = [min(A[k]) - 0.05 if k in A else None for k in range(len(W))]; s[0] = max(0, s[0] or 0)
    for k in range(len(W)):
        if s[k] is None: q = next((r for r in range(k, len(W)) if s[r] is not None), None); s[k] = (s[k - 1] + (s[q] if q else end)) / 2
    return [[round(max(0, a), 3), round(b, 3), w] for a, b, w in zip(s, s[1:] + [end], W)]

t = st["first"]; lines, X = [], []
for k, l in enumerate(L):
    y = load(O + "/" + l["out"].split("/")[-1], SR); a = np.nonzero(np.convolve(np.abs(y), np.ones(480) / 480, "same") > 0.006)[0]; y = y[max(0, a[0] - 1400):a[-1] + 4000]; 
    if "pause" in st and k not in st.get("keep", []):  # shorten long silences inside a line
        e = np.convolve(np.abs(y), np.ones(960) / 960, "same") < .008; keep = np.ones(len(y), bool); i = 0
        while i < len(y):
            j = i
            while j < len(y) and e[j]: j += 1
            m = int(st["pause"] * SR)
            if j - i > m and i and j < len(y): keep[i + m // 2:j - m // 2] = False
            i = max(j, i + 1)
        y = y[keep].copy()
    d = len(y) / SR
    f = min(len(y) // 4, 600); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    x16 = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ar", "16000", "-f", "f32le", "-"], input=y.astype(np.float32).tobytes(), capture_output=True).stdout, np.float32).copy()
    w = [[round(t + p, 3), round(t + q, 3), z] for p, q, z in (words(x16, clean(l["text"]), load(O + "/" + L[k + 1 if k + 1 < len(L) else 0]["out"].split("/")[-1], 16000)) if str(k) not in st.get("starts", {}) else [[a, b, z] for a, b, z in zip(st["starts"][str(k)], st["starts"][str(k)][1:] + [d], clean(l["text"]).split())])]
    lines.append(dict(who=l["who"], t0=round(t, 3), t1=round(t + d, 3), text=clean(l["text"]), w=w)); X.append((t, y)); t += d + st["gap"][k]
total = round(t, 2); v = np.zeros(int(total * SR) + SR, np.float32)
for a, y in X: i = int(a * SR); v[i:i + len(y)] += y
v = v[:int(total * SR)]; h = SR // 30; e = np.array([np.sqrt(np.mean(v[i:i + h] ** 2)) for i in range(0, len(v) - h, h)])
env = np.zeros(len(e))
for l in lines: i, j = int(l["t0"] * 30), int(l["t1"] * 30) + 1; env[i:j] = np.clip(e[i:j] / (np.percentile(e[i:j], 88) + 1e-6), 0, 1)
at = lambda q: round((lines[q["word"][0]]["w"][q["word"][1]][0] if "word" in q else lines[q["end"]]["t1"] if "end" in q else lines[q["start"]]["t0"]) + q.get("dt", 0), 3)
E = {k: at(q) for k, q in st["events"].items()}
bigs = [dict(t0=E[a] if isinstance(a, str) else at(a), s=s, d=d) for a, d, s in st["bigs"]]
bigs = [dict(t0=round(b["t0"], 3), t1=round(min(total, b["t0"] + b["d"]), 3), s=b["s"], c="#ffd447") for b in bigs]
caps = []
for l in lines:  # caption groups: up to three words, broken at punctuation
    g = []; W = l["w"]
    for i, a in enumerate(W):
        g.append(a); s = " ".join(q[2] for q in g)
        if len(g) >= 3 or len(s) >= 17 or a[2][-1] in ".,!?:" or i == len(W) - 1: caps.append(dict(t0=g[0][0], t1=round((W[i + 1][0] if i + 1 < len(W) else l["t1"] + 0.15) - 0.02, 3), w=g, who=l["who"])); g = []
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "192k", S + "/voice.mp3"], input=v.tobytes(), check=True)
json.dump(dict(total=total, lines=lines, E=E, bigs=bigs, caps=caps, env=[round(float(q), 2) for q in env]), open(S + "/plan.json", "w"), ensure_ascii=False)
print("total", total); [print(k, l["who"], l["t0"], l["t1"], " ".join(f"{q[2]}@{q[0]:.2f}" for q in l["w"])) for k, l in enumerate(lines)]; print(E)
