"""Muzik latar ceria dan lembut, dijana sendiri (tiada hak cipta pihak lain)."""
import wave
import numpy as np

SR, BPM = 48000, 100
BEAT = 60 / BPM
hz = lambda m: 440 * 2 ** ((m - 69) / 12)


def make(path, total, seed=7):
    rng, n = np.random.default_rng(seed), int((total + 1) * SR)
    dry, wet = np.zeros((n, 2)), np.zeros((n, 2))

    def add(buf, at, x, pan=0.0, vol=1.0):
        i = int(at * SR)
        x = x[:max(0, n - i)] * vol
        buf[i:i + len(x), 0] += x * np.sqrt((1 - pan) / 2)
        buf[i:i + len(x), 1] += x * np.sqrt((1 + pan) / 2)

    def pluck(m, d=0.9):                                  # marimba/kalimba
        t = np.arange(int(d * SR)) / SR
        f = hz(m)
        x = np.sin(2 * np.pi * f * t) * np.exp(-5 * t) + 0.35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-22 * t)
        return x * np.minimum(1, t / 0.004)

    def pad(m, d):
        t = np.arange(int(d * SR)) / SR
        x = sum(np.sin(2 * np.pi * hz(m) * k * c * t) / k ** 2 for k in (1, 2, 3) for c in (0.998, 1.002))
        return x * np.minimum(1, t / 0.5) * np.minimum(1, (d - t) / 0.5)

    t = np.arange(int(0.25 * SR)) / SR
    kick = np.sin(2 * np.pi * (50 * t + 6 * (1 - np.exp(-t * 30)))) * np.exp(-14 * t)
    ts = np.arange(int(0.07 * SR)) / SR
    shake = np.diff(rng.standard_normal(len(ts) + 1)) * np.exp(-60 * ts)
    chords = [(48, 60, 64, 67), (43, 59, 62, 67), (45, 60, 64, 69), (41, 57, 60, 65)]   # C G Am F
    arp = [1, 2, 3, 2, 1, 3, 2, 3]
    for bar in range(int(total / (4 * BEAT)) + 1):
        at, ch = bar * 4 * BEAT, chords[bar % 4]
        for k, m in enumerate(ch):
            add(wet, at, pad(m, 4 * BEAT + 0.4), (k - 1.5) * 0.3, 0.045)
        for q in range(8):
            add(wet, at + q * BEAT / 2, pluck(ch[arp[q]] + 12), 0.35 * (-1) ** q, 0.17 if q % 4 else 0.24)
            add(dry, at + q * BEAT / 2, shake, 0.2, 0.035 if q % 2 else 0.018)
        for q in (0, 2):
            add(dry, at + q * BEAT, kick, 0, 0.4)
            add(dry, at + q * BEAT, pluck(ch[0], 0.8), 0, 0.3)
    mix, d = dry + wet, int(BEAT * 0.75 * SR)
    for k in (1, 2, 3):                                   # gema halus berselang kiri-kanan
        mix[d * k:] += wet[:-d * k, ::(-1) ** k] * 0.28 ** k
    env = np.minimum(1, np.arange(n) / SR / 0.05) * np.clip((total - np.arange(n) / SR) / 2.0, 0, 1)
    mix *= env[:, None]
    mix *= 0.7 / np.abs(mix).max()
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes((mix * 32767).astype("<i2").tobytes())
