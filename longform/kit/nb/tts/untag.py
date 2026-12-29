"""Google sometimes reads the acting word aloud ("[amazed]" is heard as "amist") before or after a line. untag() finds letters that are
not in the script at either end of a line and cuts them off at the quietest moment. Used by scripts/daily_voice.py; for a story:
  v/bin/python untag.py OUTDIR [line ...]   (checks every line of lines.json, rewrites the wav files that need a cut)"""
import sys, json, subprocess, numpy as np
from voice_google import hear, load, F, N
SR = 48000
def letters(x):
    p = np.zeros(4800, np.float32); return [(c, max(0, t - .3)) for c, t in hear(np.concatenate([p, (x * .9 / np.abs(x).max()).astype(np.float32), p]))]
def span(h, w):
    """the part h[a:b] that fits the script best; every letter left out costs .45, so real words are never dropped for nothing"""
    n, m = len(w), len(h); D = np.zeros((n + 1, m + 1)); A = np.zeros((n + 1, m + 1), int); D[0] = [.45 * j for j in range(m + 1)]; A[0] = range(m + 1); D[:, 0] = range(n + 1)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            c = [(D[i - 1, j - 1] + (w[i - 1] != h[j - 1]), A[i - 1, j - 1]), (D[i - 1, j] + 1, A[i - 1, j]), (D[i, j - 1] + 1, A[i, j - 1])]; D[i, j], A[i, j] = min(c, key=lambda q: q[0])
    b = min(range(m + 1), key=lambda j: D[n, j] + .45 * (m - j)); return A[n, b], b
def untag(y, x, say):
    """y at 48 kHz, x the same line at 16 kHz -> (y, what was cut)"""
    H = letters(x); h = "".join(c for c, _ in H); w = F(N(say)).replace(" ", ""); a, b = span(h, w); cut = []; e = np.sqrt(np.convolve(x.astype(float) ** 2, np.ones(480) / 480, "same")); s0, s1 = 0, len(y)
    def quiet(t0, t1): i, j = int(max(0, t0) * 16000), int(t1 * 16000); return (i + int(np.argmin(e[i:max(i + 1, j)]))) * 3
    if a >= 3: s0 = quiet(H[a - 1][1], H[a][1]); cut.append("start:" + h[:a])
    if len(h) - b >= 3: s1 = quiet(H[b - 1][1] + .04, H[b][1]); cut.append("end:" + h[b:])
    if not cut: return y, cut
    y = y[s0:s1].copy(); n = min(720, len(y) // 4); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); return y, cut
if __name__ == "__main__":
    import re
    O = sys.argv[1]; only = set(map(int, sys.argv[2:]))
    for k, l in enumerate(json.load(open(O + "/lines.json"))):
        if only and k not in only: continue
        say = re.sub(r"\[[^\]]+\]\s*", "", l["text"]); y, c = untag(load(l["out"], SR), load(l["out"], 16000), say)
        if c: subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", l["out"]], input=y.astype(np.float32).tobytes(), check=True); H = "".join(q for q, _ in letters(load(l["out"], 16000))); print(k, l["who"], c, "->", H)
