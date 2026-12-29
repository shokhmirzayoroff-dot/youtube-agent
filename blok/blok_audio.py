"""Sound of a block-style Short: voice.mp3 on top, music written from scratch, effects on the events of plan.json.
Event names decide the effect: hook/b* = the house drops, g* = it grows, p* = a small pop, r* = an alarm clock rings, o* = power goes off, t* = thunder. "rain": [[from, to, 0..1], ...] in story.json (seconds or event names) = rain. story.json may give "moods": [[from second, "fun"|"wonder"|"east"], ...]."""
import json, subprocess, zlib
import numpy as np, scipy.io.wavfile as wf
from cartoon_audio import SR, tt, nz, filt, hz, whoosh, pop, boing, hit, ding, swish, ambience, music

def crush(R):  # wood and stone squeezing together, before the blow
    t = tt(.34); return nz(sum(np.sin(2 * np.pi * np.cumsum(f * (1 - .55 * t / .34)) / SR) for f in (520, 690)) * np.sin(np.pi * t / .34) + 1.1 * filt(R.standard_normal(len(t)), 300, 1800) * (R.random(len(t)) > .6) * t / .34)
def rubble(R):
    t = tt(.8); x = np.zeros(len(t))
    for _ in range(26): i = int(R.random() ** 1.6 * .62 * SR); q = tt(.06); x[i:i + len(q)] += filt(R.standard_normal(len(q)), 500, 3200) * np.exp(-q * 85) * (1 - i / len(t))
    return nz(x)
def rise(k): t = tt(.55); return nz(np.sin(2 * np.pi * np.cumsum(240 * (1 + .18 * k) * (1 + 1.6 * (t / .55) ** 1.5) * (1 + .02 * np.sin(2 * np.pi * 14 * t))) / SR) * np.sin(np.pi * t / .55) ** .6)

def mix(S, P, out):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(S / "voice.mp3"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    v = np.frombuffer(raw, np.float32).astype(float); n = int(P["total"] * SR); assert len(v) <= n + SR // 10, (len(v) / SR, P["total"]); v = np.pad(v, (0, max(0, n - len(v))))[:n]
    st = json.loads((S / "story.json").read_text()); seed = zlib.crc32(S.name.encode()); R = np.random.default_rng(seed); F = np.zeros((n, 2))
    def put(t, x, g, p=0.):
        i = max(0, int(t * SR)); m = min(len(x), n - i)
        if m > 0: F[i:i + m, 0] += x[:m] * g * (1 - max(0, p)); F[i:i + m, 1] += x[:m] * g * (1 + min(0, p))
    v = v / np.sqrt(np.mean(v[np.abs(v) > .01] ** 2)) * .16; k = 0; drops = []
    for name, t in P["E"].items():
        if name[0] == "g": [put(t - .05, rise(k), .055), put(t + .1, ding(84 + 3 * k), .09, .2), put(t + .22, ding(91 + 2 * k), .06, -.2)]; k += 1
        elif name[0] == "p": put(t, pop(), .16); put(t + .03, boing(), .05, .2)
        elif name[0] == "r": [put(t + i * .085, ding(88 + 5 * (i % 2)), .07, -.1) for i in range(14)]
        elif name[0] == "o": q = tt(.7); put(t, nz(np.sin(2 * np.pi * np.cumsum(620 * np.exp(-q * 3.4)) / SR) * np.exp(-q * 3)), .12)
        elif name[0] == "t": q = tt(1.9); put(t, nz(filt(R.standard_normal(len(q)), 30, 420) * np.exp(-q * 1.9) * (1 + .7 * np.sin(q * 21) * np.exp(-q))), .34)
        else: drops.append(t); put(t - .3, crush(R), .07); put(t, hit(R), .40); put(t + .05, rubble(R), .12, .15); put(t + .06, boing(), .06, -.2)
    for l in P["lines"][1:]: put(l["t0"] - .17, swish(R), .03, R.uniform(-.4, .4))
    for t, kind in st.get("fx", []): put(t, dict(pop=pop, boing=boing, ding=ding)[kind](), .1)
    ev = lambda q: P["E"][q] if isinstance(q, str) else q
    for x0, x1, g in st.get("rain", []):
        x0, x1 = ev(x0), ev(x1); q = tt(x1 - x0); put(x0, filt(R.standard_normal(len(q)), 900, 7000) * (.75 + .25 * np.sin(q * 2.1)) * np.clip(np.minimum(q / .5, (x1 - x0 - q) / .6), 0, 1), .05 * g, R.uniform(-.1, .1))
    moods = st.get("moods") or [[0, "fun"]]; M = np.zeros((n, 2))
    for j, (a, m) in enumerate(moods):
        b = moods[j + 1][0] if j + 1 < len(moods) else P["total"]; q = music(b - a, seed, m); i = int(a * SR); c = min(len(q), n - i); M[i:i + c] += q[:c]
    d = np.ones(n)
    for t in drops: i = int((t - .3) * SR); j = min(n, i + int(1.0 * SR)); u = np.linspace(0, 1, j - i); d[i:j] = np.minimum(d[i:j], np.clip(np.maximum(1 - u * 8, (u - .7) / .3), 0, 1))
    h = 441; e = np.repeat(np.sqrt(np.convolve(np.add.reduceat(v ** 2, np.arange(0, n, h)) / h, np.ones(18) / 18, "same")), h)[:n]; duck = 1 / (1 + (np.maximum(e, 0) / .045) ** 1.4 * 1.5); duck = np.convolve(duck[::h], np.ones(9) / 9, "same"); duck = np.interp(np.arange(n), np.arange(len(duck)) * h, duck)
    A = ambience("street", P["total"], np.random.default_rng(3))[:n]; A = np.pad(A, (0, n - len(A)))
    y = v[:, None] + F * (.62 + .38 * duck[:, None]) + M * .075 * (.30 + .70 * duck[:, None]) * d[:, None] + A[:, None] * .014
    y = np.tanh(y * 1.5) / 1.5; wf.write(str(out), SR, (np.clip(y / np.abs(y).max() * .92, -1, 1) * 32767).astype(np.int16))
    on = np.abs(v) > .02; print(f"voice {20 * np.log10(np.sqrt(np.mean(v[on] ** 2)) / np.sqrt(np.mean((y[:, 0] - v)[on] ** 2))):.1f} dB above the rest")
