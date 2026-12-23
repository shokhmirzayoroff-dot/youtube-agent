import numpy as np, scipy.io.wavfile as wf, scipy.signal as sg, subprocess
SR = 44100; r = np.random.RandomState(3)
def load(p):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-ar', str(SR), '-ac', '2', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2).copy(); return x
import os
TOT = float(os.environ.get('TOT', '49.0')); N = int(TOT * SR)
fx = np.zeros((N, 2))
def put(t, x, g=1.0, pan=0.0):
    if x.ndim == 1: x = np.stack([x * (1 - max(0, pan)), x * (1 + min(0, pan))], 1)
    i = int(t * SR); k = min(len(x), N - i)
    if k > 0 and i >= 0: fx[i:i + k] += x[:k] * g
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def bp(x, lo, hi, o=2): b, a = sg.butter(o, [lo / (SR / 2), min(hi, SR / 2 - 100) / (SR / 2)], 'band'); return sg.lfilter(b, a, x)
def lp(x, f, o=2): b, a = sg.butter(o, f / (SR / 2)); return sg.lfilter(b, a, x)
def noise(sec): return r.randn(int(sec * SR))
def norm(x): return x / (np.abs(x).max() + 1e-9)
def tone(f, sec, kind='sin'):
    t = np.arange(int(sec * SR)) / SR; ph = 2 * np.pi * np.cumsum(np.broadcast_to(f, t.shape)) / SR
    return np.sin(ph) if kind == 'sin' else np.sign(np.sin(ph)) * 0.6 + 0.4 * np.sin(3 * ph) / 3
# ---- sound designs ----
def whoosh(sec=0.45):
    n = int(sec * SR); x = noise(sec); t = np.arange(n) / SR; f = 300 + 3500 * np.sin(np.pi * t / sec) ** 2
    y = np.zeros(n); b = 0
    for i in range(0, n, 512):
        seg = bp(x[i:i + 512 + 256], max(150, f[i] * 0.6), f[i] * 1.4, 1)[:512]; y[i:i + len(seg)] = seg
    return norm(y * np.sin(np.pi * t / sec) ** 1.5)
def thump(): n = int(0.35 * SR); t = np.arange(n) / SR; return norm(np.sin(2 * np.pi * (90 * np.exp(-t * 9) + 40) * t) * np.exp(-t * 11))
def horn(sec=0.42):
    x = tone(415, sec, 'sq') + 0.8 * tone(522, sec, 'sq'); x = bp(x, 250, 3500); n = len(x); e = np.ones(n); a = int(0.01 * SR); e[:a] = np.linspace(0, 1, a); e[-int(0.04 * SR):] = np.linspace(1, 0, int(0.04 * SR)); return norm(x * e)
def whistle(sec=0.5):
    t = np.arange(int(sec * SR)) / SR; f = 2900 + 180 * np.sign(np.sin(2 * np.pi * 28 * t)); x = tone(f, sec) + 0.15 * bp(noise(sec), 2500, 4000)
    e = np.minimum(1, t / 0.02) * np.minimum(1, (sec - t) / 0.05); return norm(x * e)
def screech(sec=0.9):
    t = np.arange(int(sec * SR)) / SR; f = 1800 + 400 * np.sin(2 * np.pi * 7 * t) - 500 * t; x = 0.6 * tone(f, sec) + 0.4 * tone(f * 1.5, sec) + 0.5 * bp(noise(sec), 1500, 5000)
    return norm(x * np.minimum(1, t / 0.03) * np.minimum(1, (sec - t) / 0.2))
def engine(sec=1.8, f0=55, f1=140):
    t = np.arange(int(sec * SR)) / SR; f = f0 + (f1 - f0) * (t / sec) ** 0.7; x = tone(f, sec, 'sq') + 0.5 * tone(f * 2, sec, 'sq') + 0.3 * bp(noise(sec), 100, 900)
    return norm(lp(x, 1800) * np.minimum(1, t / 0.1) * np.minimum(1, (sec - t) / 0.4))
def bang():
    n = int(1.2 * SR); t = np.arange(n) / SR; x = noise(1.2) * np.exp(-t * 18) + 1.2 * np.sin(2 * np.pi * (70 * np.exp(-t * 4) + 30) * t) * np.exp(-t * 7)
    hiss = bp(noise(1.2), 3000, 9000) * np.minimum(1, t / 0.15) * np.exp(-t * 1.6) * 0.35
    return norm(lp(x, 6000) + hiss)
def clank(f=900):
    n = int(0.6 * SR); t = np.arange(n) / SR; x = sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (6 + 4 * k)) / k for k in [1, 2.76, 5.4, 8.9]); x[:200] += noise(200 / SR) * 0.6
    return norm(x)
def tick(): n = int(0.03 * SR); return norm(bp(noise(0.03), 2500, 7000) * np.exp(-np.arange(n) / SR * 220))
def pop():
    n = int(0.14 * SR); t = np.arange(n) / SR; return norm(np.sin(2 * np.pi * (900 * np.exp(-t * 30) + 250) * t) * np.exp(-t * 30))
def chime(f=1318):
    n = int(1.0 * SR); t = np.arange(n) / SR; return norm(sum(np.sin(2 * np.pi * f * m * t) * np.exp(-t * (3 + m * 2)) / m for m in [1, 2, 3.01]))
def buzz():
    n = int(0.55 * SR); t = np.arange(n) / SR; x = (np.sign(np.sin(2 * np.pi * 110 * t)) + 0.6 * np.sign(np.sin(2 * np.pi * 116 * t))) * np.minimum(1, t / 0.01) * np.minimum(1, (0.55 - t) / 0.08)
    return norm(lp(x, 2500)) * 0.8 + 0.6 * np.pad(thump(), (0, max(0, n - int(0.35 * SR))))[:n]
def breath(sec=1.7):
    t = np.arange(int(sec * SR)) / SR; return norm(bp(noise(sec), 500, 3000) * (np.sin(np.pi * t / sec) ** 2))
def rustle(sec=0.6): t = np.arange(int(sec * SR)) / SR; return norm(bp(noise(sec), 2000, 8000) * (0.4 + 0.6 * np.abs(np.sin(t * 40))) * np.sin(np.pi * t / sec))
def creak(sec=0.9):
    t = np.arange(int(sec * SR)) / SR; f = 300 + 180 * np.sin(2 * np.pi * 1.3 * t)
    clicks = np.zeros(len(t)); clicks[::90] = 1.0
    return norm(bp(clicks, 250, 2400) * np.sin(np.pi * t / sec) + 0.4 * tone(f, sec) * np.sin(np.pi * t / sec))
def door(): return norm(thump() * 1.0 + np.pad(clank(1400) * 0.25, (0, 0))[:int(0.35 * SR)])
def crickets(sec):
    t = np.arange(int(sec * SR)) / SR; x = np.zeros(len(t))
    for c in range(3):
        f = 4200 + c * 350; rate = 2.2 + c * 0.7; gate = (np.sin(2 * np.pi * rate * t + c) > 0.6) * (np.sin(2 * np.pi * 30 * t) > 0)
        x += np.sin(2 * np.pi * f * t) * gate
    return norm(x)
def city(sec):
    x = lp(noise(sec), 400) * 2 + 0.4 * bp(noise(sec), 400, 1500); x = norm(x)
    for k in range(int(sec / 3)):
        tt = r.rand() * (sec - 0.6); h = horn(0.25 + r.rand() * 0.3) * 0.12; i = int(tt * SR); x[i:i + len(h)] += lp(h, 1200)
    return x
def clink():
    n = int(0.4 * SR); t = np.arange(n) / SR; return norm(np.sin(2 * np.pi * 3100 * t) * np.exp(-t * 18) + 0.6 * np.sin(2 * np.pi * 4700 * t) * np.exp(-t * 25))
def pour(sec=1.4): t = np.arange(int(sec * SR)) / SR; return norm(bp(noise(sec), 600, 2600) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t)) * np.sin(np.pi * t / sec) ** 0.5)
def impact():
    n = int(1.4 * SR); t = np.arange(n) / SR; return norm(np.sin(2 * np.pi * (60 * np.exp(-t * 3) + 32) * t) * np.exp(-t * 2.6) + 0.35 * lp(noise(1.4), 900) * np.exp(-t * 8))
def riser(sec=0.8): t = np.arange(int(sec * SR)) / SR; return norm(bp(noise(sec), 800, 7000) * (t / sec) ** 2.5)
def chirp(): t = np.arange(int(0.12 * SR)) / SR; return np.sin(2 * np.pi * np.cumsum(3000 + 2000 * t / 0.12) / SR) * np.sin(np.pi * t / 0.12) ** 2


