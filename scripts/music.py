"""Original background music, synthesized from scratch (no copyright issues).
A cheerful pluck arpeggio + soft pad + light percussion over a I-V-vi-IV loop."""
import sys, wave
import numpy as np

SR = 44100

def note(m):  # midi -> Hz
    return 440.0 * 2 ** ((m - 69) / 12)

def pluck(freq, dur, amp=0.25):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 6.0) * np.minimum(1, t * 400)
    w = np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(4 * np.pi * freq * t) + 0.12 * np.sin(6 * np.pi * freq * t)
    return amp * env * w

def pad(freqs, dur, amp=0.06):
    t = np.arange(int(SR * dur)) / SR
    env = np.minimum(1, t * 3) * np.minimum(1, (dur - t) * 3)
    w = sum(np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.003 * t) for f in freqs)
    return amp * env * w / len(freqs)

def shaker(dur, amp=0.05, rng=None):
    n = int(SR * dur)
    t = np.arange(n) / SR
    return amp * rng.standard_normal(n) * np.exp(-t * 60)

def kick(amp=0.35):
    t = np.arange(int(SR * 0.25)) / SR
    f = 110 * np.exp(-t * 20) + 45
    return amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)

def make(seconds, seed=0, out="music.wav"):
    rng = np.random.default_rng(seed)
    key = int(rng.choice([0, 2, 5, 7, -3]))  # C, D, F, G, A
    bpm = float(rng.choice([96, 100, 104, 110]))
    beat = 60 / bpm
    prog = [[0, 4, 7], [7, 11, 14], [9, 12, 16], [5, 9, 12]]  # I V vi IV
    if rng.random() < 0.5:
        prog = [[0, 4, 7], [9, 12, 16], [5, 9, 12], [7, 11, 14]]  # I vi IV V
    total = int(SR * (seconds + 2))
    mix = np.zeros(total)
    bar = 4 * beat
    b = 0
    pattern = [0, 1, 2, 1, 2, 1, 0, 2]
    while b * bar < seconds + 1:
        ch = [60 + key + x for x in prog[b % 4]]
        s = int(b * bar * SR)
        p = pad([note(m - 12) for m in ch], bar)
        mix[s:s + len(p)] += p[: max(0, total - s)]
        for k in range(8):
            m = ch[pattern[k]] + (12 if k in (3, 5) else 0)
            x = pluck(note(m), beat * 1.5)
            i = int((b * bar + k * beat / 2) * SR)
            if i < total:
                mix[i:i + len(x)] += x[: total - i]
        bass = pluck(note(ch[0] - 24), bar, 0.3)
        mix[s:s + len(bass)] += bass[: max(0, total - s)]
        for k in range(4):
            i = int((b * bar + k * beat) * SR)
            if b > 0 and i < total:
                kk = kick() if k % 2 == 0 else shaker(0.2, 0.08, rng)
                mix[i:i + len(kk)] += kk[: total - i]
            j = int((b * bar + k * beat + beat / 2) * SR)
            if b > 0 and j < total:
                sh = shaker(0.1, 0.04, rng)
                mix[j:j + len(sh)] += sh[: total - j]
        b += 1
    mix = mix[: int(SR * seconds)]
    fade = int(SR * 1.5)
    mix[-fade:] *= np.linspace(1, 0, fade)
    mix /= max(1e-9, np.abs(mix).max()) / 0.8
    # stereo with slight width
    st = np.stack([mix, np.roll(mix, 220)], axis=1)
    data = (st * 32767).astype(np.int16)
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(data.tobytes())

if __name__ == "__main__":
    make(float(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
