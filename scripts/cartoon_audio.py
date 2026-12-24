"""Sound for the cartoon Shorts: music written from scratch in three moods, effects on every cut, pop and big word,
soft room tone for each place. Voice always on top."""
import hashlib, zlib
import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf
SR = 44100
tt = lambda s: np.arange(int(s * SR)) / SR
nz = lambda x: x / (np.abs(x).max() + 1e-9)
def filt(x, lo, hi, o=2):
    if lo is None: b = sg.butter(o, hi / (SR / 2), output="sos")
    else: b = sg.butter(o, [lo / (SR / 2), min(hi, SR / 2 - 200) / (SR / 2)], "band", output="sos")
    return sg.sosfilt(b, x)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

# ---------------------------------------------------------------- effects
def whoosh(R, s=0.42):
    t = tt(s); x = R.standard_normal(len(t)); y = sum(filt(x, f, f * 1.7) * np.exp(-((t / s - c) / 0.17) ** 2) for f, c in ((350, .22), (800, .38), (1700, .52), (3200, .68))); return nz(y)
def pop(f=1.0): t = tt(0.16); return nz(np.sin(2 * np.pi * np.cumsum(f * (320 + 620 * (1 - np.exp(-t * 38)))) / SR) * np.exp(-t * 26) * np.minimum(1, t * 900))
def boing(): t = tt(0.42); return nz(np.sin(2 * np.pi * np.cumsum(260 + 120 * np.sin(2 * np.pi * 11 * t) * np.exp(-t * 5) + 160 * t) / SR) * np.exp(-t * 8) * np.minimum(1, t * 300))
def hit(R): t = tt(0.9); return nz(np.sin(2 * np.pi * np.cumsum(46 + 90 * np.exp(-t * 16)) / SR) * np.exp(-t * 5.5) + 0.35 * filt(R.standard_normal(len(t)), None, 2600) * np.exp(-t * 22))
def ding(m=88): t = tt(1.1); return nz(sum(np.sin(2 * np.pi * hz(m) * k * t) * np.exp(-t * (3.2 + 2 * k)) / k for k in (1, 2.0, 3.01, 4.2)) * np.minimum(1, t * 600))
def click(R): t = tt(0.05); return nz(filt(R.standard_normal(len(t)), 1500, 6000) * np.exp(-t * 120))
def swish(R): t = tt(0.24); return nz(filt(R.standard_normal(len(t)), 1200, 5200) * np.sin(np.pi * t / 0.24) ** 2)

# ---------------------------------------------------------------- room tone
def ambience(place, s, R):
    t = tt(s); n = len(t); w = R.standard_normal(n)
    if place in ("beach",): return nz(filt(w, 200, 2200, 1) * (0.35 + 0.65 * np.sin(np.pi * t / 5.2 + 0.4) ** 2))
    if place == "reef":
        x = 0.7 * nz(filt(w, None, 420))
        for _ in range(int(s * 2.4)): i = int(R.random() * max(1, n - SR // 6)); q = tt(0.11); f = 380 + 500 * R.random(); b = np.sin(2 * np.pi * np.cumsum(f * (1 + 5 * q)) / SR) * np.sin(np.pi * q / 0.11) ** 2; x[i:i + len(b)] += 0.32 * b[:n - i]
        return x
    if place == "space": return nz(np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 82.6 * t + np.sin(t)) + 0.3 * nz(filt(w, 200, 700)))
    if place in ("avenue", "stadium", "oldcity"): return nz(filt(w, 180, 900 if place == "avenue" else 1500, 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.23 * t)))
    if place in ("street", "yard", "road", "orchard", "hill"):
        x = 0.25 * nz(filt(w, 150, 600, 1))
        for _ in range(int(s * 1.1)):
            i = int(R.random() * max(1, n - SR // 2)); f0 = 2600 + 1700 * R.random()
            for k in range(R.integers(2, 5)): q = tt(0.075); b = np.sin(2 * np.pi * np.cumsum(f0 + 900 * np.sin(np.pi * q / 0.075)) / SR) * np.sin(np.pi * q / 0.075) ** 2; a = i + int(k * 0.11 * SR); m = min(len(b), n - a); x[a:a + m] += 0.3 * b[:m] if m > 0 else 0
        return x
    return 0.5 * nz(filt(w, 120, 500, 1))

# ---------------------------------------------------------------- music
def pluck(f, s, a, bright=0.4): t = tt(s); return a * (np.sin(2 * np.pi * f * t) + bright * np.sin(4 * np.pi * f * t) * np.exp(-t * 9) + 0.18 * np.sin(8 * np.pi * f * t) * np.exp(-t * 22)) * np.exp(-t * 6.5) * np.minimum(1, t * 700)
def string(f, s, a, R):  # plucked long-neck lute, Karplus-Strong
    n = int(s * SR); p = max(2, int(SR / f)); x = np.zeros(n); x[:p] = R.uniform(-1, 1, p); d = np.zeros(p + 2); d[0] = 1; d[p] = -0.4975; d[p + 1] = -0.4975; y = sg.lfilter([1.0], d, x); return a * filt(y, 90, 5200, 1) * np.minimum(1, tt(s) * 900)
def bass(f, s, a): t = tt(s); return a * (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t)) * np.minimum(1, t * 90) * np.exp(-t * 3.2)
def pad(fs, s, a): t = tt(s); return a * sum(np.sin(2 * np.pi * f * t) + 0.6 * np.sin(2 * np.pi * f * 1.004 * t) + 0.25 * np.sin(4 * np.pi * f * t) for f in fs) / len(fs) * np.minimum(1, t * 2.2) * np.minimum(1, (s - t) * 2.2)
def kick(a): t = tt(0.24); return a * np.sin(2 * np.pi * np.cumsum(48 + 95 * np.exp(-t * 30)) / SR) * np.exp(-t * 15)
def clap(R, a): t = tt(0.17); return a * filt(R.standard_normal(len(t)), 900, 4200) * (np.exp(-t * 34) + 0.5 * np.exp(-((t - 0.012) / 0.004) ** 2))
def hat(R, a): t = tt(0.05); return a * filt(R.standard_normal(len(t)), 6000, 15000) * np.exp(-t * 85)
def doira(R, a, low): t = tt(0.3 if low else 0.13); f = 95 if low else 330; return a * (np.sin(2 * np.pi * np.cumsum(f * (1 + 0.5 * np.exp(-t * 40))) / SR) * np.exp(-t * (13 if low else 34)) + (0.12 if low else 0.5) * filt(R.standard_normal(len(t)), 1800, 7000) * np.exp(-t * 48))

def music(total, seed, mood):
    R = np.random.default_rng(seed); n = int(total * SR) + 1; L = np.zeros(n + 4 * SR); Rr = np.zeros(n + 4 * SR)
    def put(t, x, p=0.0): i = int(t * SR); m = min(len(x), len(L) - i); L[i:i + m] += x[:m] * (1 - max(0, p)); Rr[i:i + m] += x[:m] * (1 + min(0, p))
    key = int(R.choice([0, 2, 4, 5, 7])); bpm = dict(fun=R.choice([108, 112, 116, 120]), wonder=R.choice([88, 92, 96]), east=R.choice([98, 104, 108]))[mood]; b = 60 / bpm; bars = int(total / (4 * b)) + 1
    P = dict(fun=[[(0, 4, 7), (5, 9, 12), (9, 12, 16), (7, 11, 14)], [(0, 4, 7), (9, 12, 16), (5, 9, 12), (7, 11, 14)], [(0, 4, 7), (4, 7, 11), (5, 9, 12), (7, 11, 14)]], wonder=[[(0, 4, 11), (9, 12, 16), (5, 9, 16), (7, 11, 14)], [(9, 12, 16), (5, 9, 12), (0, 4, 7), (7, 11, 14)]],
             east=[[(0, 7, 12), (0, 7, 12), (5, 8, 12), (0, 7, 12)], [(0, 7, 12), (1, 5, 8), (0, 7, 12), (-2, 5, 10)]])[mood]; prog = P[int(R.integers(len(P)))]
    scale = dict(fun=[0, 2, 4, 7, 9, 12, 14, 16], wonder=[0, 2, 4, 7, 9, 11, 14, 16], east=[0, 1, 4, 5, 7, 8, 10, 12, 13])[mood]
    motif = [int(x) for x in R.integers(0, len(scale), 8)]; mr = [0, 1.5, 2, 3, 4, 5.5, 6, 7] if R.random() < .5 else [0, 1, 2, 3.5, 4, 5, 6.5, 7]
    for k in range(bars):
        t0 = k * 4 * b; c = prog[k % 4]; full = k >= 1; root = 36 + key + c[0]
        if mood == "fun":
            for i in range(8): put(t0 + i * b / 2, pluck(hz(60 + key + c[[0, 1, 2, 1, 0, 2, 1, 2][i]]), 0.5, 0.12), -0.3)
            for i, st in enumerate((0, 1.5, 2, 3)): put(t0 + st * b, bass(hz(root + (7 if i == 2 else 0)), 0.42, 0.30))
            if full:
                put(t0, kick(0.5)); put(t0 + 2 * b, kick(0.5)); put(t0 + 2.5 * b, kick(0.28)); put(t0 + b, clap(R, 0.17), .1); put(t0 + 3 * b, clap(R, 0.17), .1)
                for i in range(8): put(t0 + i * b / 2 + (0.02 if i % 2 else 0), hat(R, 0.05 if i % 2 else 0.03), .3)
            if k % 2 == 0 or k % 8 >= 6:
                for i, st in enumerate(mr): put(t0 + st * b / 2 * (1 if k % 4 else 1), pluck(hz(72 + key + scale[(motif[i] + (k // 4) % 3) % len(scale)]), 0.45, 0.10, 0.7), .3)
        elif mood == "wonder":
            put(t0, pad([hz(48 + key + x) for x in c], 4 * b + 0.4, 0.16))
            for i in range(8): put(t0 + i * b / 2, pluck(hz(72 + key + c[[0, 1, 2, 1, 2, 1, 0, 2][i]]), 1.0, 0.075, 0.25), .35 * (-1) ** i)
            put(t0, bass(hz(root), 1.6, 0.26)); put(t0 + 2.5 * b, bass(hz(root), 0.8, 0.17))
            if full: put(t0, kick(0.32)); put(t0 + 2 * b, kick(0.26)); [put(t0 + (i + .5) * b, hat(R, 0.035), .3) for i in range(4)]
            if k % 2: [put(t0 + st * b / 2, pluck(hz(84 + key + scale[motif[i] % len(scale)]), 0.9, 0.05, 0.15), -.4) for i, st in enumerate(mr[:5])]
        else:
            D = 50 + key % 5
            for i, st in enumerate((0, .5, .75, 1, 1.5, 2, 2.5, 2.75, 3, 3.5)):
                m = scale[(motif[i % 8] + (k % 4)) % len(scale)] if k % 2 == 0 else c[i % 3]; put(t0 + st * b, string(hz(D + 12 + m), 0.7, 0.20, R), .15); put(t0 + st * b, string(hz(D), 0.5, 0.10, R), -.2)
            put(t0, bass(hz(D - 12 + c[0]), 1.0, 0.22))
            if full: [put(t0 + st * b, doira(R, a, lo), .1) for st, lo, a in ((0, 1, .42), (.75, 0, .13), (1, 0, .2), (1.5, 1, .3), (2, 1, .36), (2.5, 0, .15), (3, 0, .22), (3.25, 0, .1), (3.5, 0, .14))]
    x = np.stack([L[:n], Rr[:n]], 1); e = np.ones(n); f = int(0.9 * SR); e[-f:] = np.linspace(1, 0, f) ** 1.5; e[:2000] = np.linspace(0, 1, 2000); return x * e[:, None] / (np.sqrt(np.mean(x ** 2)) + 1e-9)

def mix(v, fx, DK, script, name, out):
    total = DK["TOTAL"]; n = len(v); seed = int(hashlib.md5(name.encode()).hexdigest()[:8], 16); R = np.random.default_rng(seed); F = np.zeros((n, 2))
    def put(t, x, g, p=0.0):
        i = max(0, int(t * SR)); m = min(len(x), n - i)
        if m > 0: F[i:i + m, 0] += x[:m] * g * (1 - max(0, p)); F[i:i + m, 1] += x[:m] * g * (1 + min(0, p))
    vr = np.sqrt(np.mean(v[np.abs(v) > 0.01] ** 2)) if (np.abs(v) > 0.01).any() else 0.1; v = v / vr * 0.16
    k = 0
    for t, kind in fx:
        if kind == "wipe": put(t - 0.2, whoosh(R), 0.17, R.uniform(-.4, .4))
        elif kind == "cut": put(t - 0.06, swish(R), 0.055, R.uniform(-.4, .4))
        elif kind == "big": put(t, hit(R), 0.30); put(t + 0.03, ding(int(R.choice([84, 86, 88, 91]))), 0.07)
        elif kind == "press": put(t, click(R), 0.2); put(t + 0.05, ding(91), 0.10); put(t + 0.17, ding(96), 0.09)
        elif kind == "pop:hop": put(t, boing(), 0.10, .2)
        elif kind == "pop:drive": put(t, whoosh(R, 0.6), 0.10, .3)
        elif kind.startswith("pop"): put(t, pop(1 + 0.16 * (k % 4)), 0.12, .2)
        k += 1
    A = np.zeros(n)
    for s in DK["scenes"]:
        a = ambience(s["place"], s["t1"] - s["t0"], np.random.default_rng(zlib.crc32(s["place"].encode()))); m = min(len(a), 3000); a[:m] *= np.linspace(0, 1, m); a[-m:] *= np.linspace(1, 0, m); i = int(s["t0"] * SR); q = min(len(a), n - i); A[i:i + q] += a[:q]
    P = [s["place"] for s in DK["scenes"]]; hook = (script.get("hook") or "").upper(); mood = "east" if script["channel"] == "uz" and (P.count("oldcity") >= 2 or hook in ("TARIX", "MAQOL")) else "wonder" if P.count("space") + P.count("reef") >= 3 else "fun"
    M = music(total, seed, mood)[:n]; h = 441; e = np.repeat(np.sqrt(np.convolve(np.add.reduceat(v ** 2, np.arange(0, n, h)) / h, np.ones(18) / 18, "same")), h)[:n]; duck = 1 / (1 + (e / 0.045) ** 1.4 * 1.5); duck = filt(np.concatenate([np.full(4000, duck[0]), duck]), None, 4, 1)[4000:]
    y = v[:, None] + F * (0.62 + 0.38 * duck[:, None]) + M[:n] * 0.075 * (0.30 + 0.70 * duck[:, None]) + A[:, None] * 0.022
    y = np.tanh(y * 1.5) / 1.5; wf.write(str(out), SR, (np.clip(y / np.abs(y).max() * 0.92, -1, 1) * 32767).astype(np.int16))
    vb, bb = np.sqrt(np.mean(v[np.abs(v) > .02] ** 2)), np.sqrt(np.mean((y[:, 0] - v)[np.abs(v) > .02] ** 2)); print(f"mood {mood}; voice {20 * np.log10(vb / bb):.1f} dB above the rest", flush=True)
