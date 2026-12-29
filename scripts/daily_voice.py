"""Record acted Google voices (free tier) for daily Shorts ahead of time. Run where the voice tools are installed (longform/kit/setup.sh), not on GitHub:
  cd /home/claude/nb/tts && v/bin/python /home/user/youtube-agent/scripts/daily_voice.py uz 2026-12-29 2026-12-30 2026-12-31 [--take 2]
Dates of one call share requests (about two minutes of speech each, 10 requests a day), so pass three or four days at once.
Writes content/<channel>/voice/<date>/s0.mp3 ... and words.json. scripts/cartoon.py uses them when their texts still match the script; otherwise edge-tts speaks.
A scene may carry "act": "whispering" (how to say it). Listen check: every line is compared with the script; a bad day is not written."""
import sys, os, json, re, subprocess, numpy as np
from pathlib import Path
TTS = "/home/claude/nb/tts"; sys.path.insert(0, TTS); os.chdir(TTS)
from voice_google import hear, load, F, N
from untag import untag
ROOT = Path(__file__).resolve().parent.parent; SR = 48000; ROLE = dict(uz="boy", en="boy2")
a = sys.argv[1:]; take = "1"
if "--take" in a: i = a.index("--take"); take = a[i + 1]; del a[i:i + 2]
ch, days = a[0], a[1:]

def dist(h, w):
    r = list(range(len(w) + 1))
    for i, c in enumerate(h, 1):
        v = [i]
        for k, d in enumerate(w, 1): v.append(min(r[k] + 1, v[-1] + 1, r[k - 1] + (c != d)))
        r = v
    return r[-1]

def words(H, text, end):
    W = text.split(); T = [(c, i) for i, w in enumerate(W) for c in F(N(w)).replace(" ", "")]; n, m = len(T), len(H)
    D = np.zeros((n + 1, m + 1), np.int32); D[:, 0] = range(n + 1); D[0] = range(m + 1)
    for i in range(1, n + 1):
        for j in range(1, m + 1): D[i, j] = min(D[i - 1, j] + 1, D[i, j - 1] + 1, D[i - 1, j - 1] + (T[i - 1][0] != H[j - 1][0]))
    i, j, A = n, m, {}
    while i and j:
        if D[i, j] == D[i - 1, j - 1] + (T[i - 1][0] != H[j - 1][0]): A.setdefault(T[i - 1][1], []).append(H[j - 1][1]); i -= 1; j -= 1
        elif D[i, j] == D[i - 1, j] + 1: i -= 1
        else: j -= 1
    s = [min(A[k]) - .05 if k in A else None for k in range(len(W))]; s[0] = max(0, s[0] or 0)
    for k in range(len(W)):
        if s[k] is None: q = next((r for r in range(k, len(W)) if s[r] is not None), None); s[k] = (s[k - 1] + (s[q] if q else end)) / 2
    return [dict(t=round(max(0, p), 3), d=round(max(.05, q - p), 3), text=w) for p, q, w in zip(s, s[1:] + [end], W)]

S = [(d, json.loads((ROOT / f"content/{ch}/{d}.json").read_text())) for d in days]; L = []
for d, s in S:
    n = len(s["scenes"])
    for k, x in enumerate(s["scenes"]):
        act = x.get("act") or ("amazed" if k == 0 else "cheerful" if k == n - 1 else "curious" if "?" in x["say"] else ["amused", "excited", "warm"][k % 3])
        L.append(dict(who="English" if ch == "uz" and str(x.get("voice", "")).startswith("en-") else "Host", text=f"[{act}] {x['say']}", d=d, k=k))
O = f"try/daily-{ch}-{days[0]}-{take}"; os.makedirs(O, exist_ok=True); json.dump(dict(cast={"Host": ROLE[ch]} | ({"English": "man2"} if any(l["who"] == "English" for l in L) else {}), lines=[dict(who=l["who"], text=l["text"]) for l in L]), open(O + "/scene.json", "w"), ensure_ascii=False)
r = subprocess.run([sys.executable, "voice_google.py", O + "/scene.json", O, take], capture_output=True, text=True); print("\n".join(q for q in (r.stdout + r.stderr[-1500:]).splitlines() if "thickness" not in q or "still" in q))
if r.returncode: sys.exit(1)
bad = {}; done = {}; E = [int(q) for q in re.findall(r"^(?:OK|\?\?) +(\d+)% ", r.stdout, re.M)]; assert len(E) == len(L)  # heard inside the whole recording
for l, o, e0 in zip(L, json.load(open(O + "/lines.json")), E):
    y = load(o["out"], SR); x = load(o["out"], 16000); y, cut = untag(y, x, S[days.index(l["d"])][1]["scenes"][l["k"]]["say"])
    if cut: print("acting word cut", l["d"], l["k"], cut); x = y[:len(y) // 3 * 3].reshape(-1, 3).mean(1).astype(np.float32); e0 = 100
    p = np.zeros(4800, np.float32); H = [(c, max(0, t - .3)) for c, t in hear(np.concatenate([p, (x * .9 / np.abs(x).max()).astype(np.float32), p]))]
    say = S[days.index(l["d"])][1]["scenes"][l["k"]]["say"]; w = F(N(say)).replace(" ", ""); h = "".join(c for c, _ in H); e = 100 * dist(h, w) / max(1, len(w)); e = min(e, e0) if e < 40 else e; lim = 14 if ch == "uz" and l["who"] == "Host" else 24
    if e > lim: bad.setdefault(l["d"], []).append((l["k"], round(e), h))
    done.setdefault(l["d"], []).append((say, y, words(H, say, len(y) / SR)))
for d, q in done.items():
    if d in bad: print("NOT WRITTEN", d, bad[d]); continue
    f = ROOT / f"content/{ch}/voice/{d}"; f.mkdir(parents=True, exist_ok=True)
    g = np.concatenate([y for _, y, _ in q]); g = .11 / np.sqrt(np.mean(g[np.abs(g) > .01] ** 2))
    for k, (_, y, _) in enumerate(q): subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "alimiter=limit=0.9", "-b:a", "128k", str(f / f"s{k}.mp3")], input=(y * g).astype(np.float32).tobytes(), check=True)
    json.dump(dict(say=[s for s, _, _ in q], words=[w for _, _, w in q]), open(f / "words.json", "w"), ensure_ascii=False); print("written", f, f"{sum(len(y) for _, y, _ in q) / SR:.1f}s")
