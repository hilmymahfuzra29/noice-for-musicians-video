"""Upbeat 120 BPM instrumental + UI sound effects, synthesised (no samples)."""
import numpy as np, wave, json, sys
from scipy.signal import lfilter

SR = 44100
EV = json.load(open(sys.argv[2]))
DUR = EV["total"]
SEC = EV["sections"]
DROP = SEC[0]
END = EV["end"]
BPM = 120
BEAT = 60 / BPM
BAR = BEAT * 4
STEP = BEAT / 4
rng = np.random.default_rng(11)
N = int(DUR * SR)

def write(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())
def t_(d): return np.arange(int(d * SR)) / SR
def env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r)
def lp(x, a): return lfilter([a], [1, -(1 - a)], x)
def hp(x, a): return x - lp(x, a)
def note(m): return 440 * 2 ** ((m - 69) / 12)
def saw(f, tt, det=0.0): return 2 * ((tt * f * (1 + det)) % 1) - 1

M = np.zeros((N, 2))
def add(t, sig, g=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N: return
    j = min(N, i + len(sig))
    M[i:j, 0] += sig[: j - i] * g * (1 - pan)
    M[i:j, 1] += sig[: j - i] * g * (1 + pan)

# I–V–vi–IV in C, bright voicings
CH = [[60, 64, 67, 72], [59, 62, 67, 71], [57, 60, 64, 69], [57, 60, 65, 69]]
BASS = [36, 43, 45, 41]

def energy(t):
    # sections: A 0-8, B 8-14 (adds claps/arp), drop 14-25 (full), outro 25-29
    if t < 3.5: return dict(kick=0, hat=0, bass=0, stab=0, clap=0, arp=0, open=0)
    for s in SEC:
        if s - 0.5 <= t < s: return dict(kick=0, hat=0.4, bass=0, stab=0, clap=0, arp=0, open=0)
    if t < SEC[0]: return dict(kick=1, hat=0.6, bass=1, stab=0.8, clap=0, arp=0, open=0.4)
    if t < SEC[1]: return dict(kick=1, hat=1, bass=1, stab=1, clap=1, arp=0.5, open=0.8)
    if t < SEC[2]: return dict(kick=1, hat=0.8, bass=1, stab=0.7, clap=1, arp=1, open=0.6)
    if t < SEC[3]: return dict(kick=1, hat=1, bass=1, stab=1, clap=1, arp=1, open=1)
    if t < END: return dict(kick=1, hat=0.8, bass=1, stab=0.8, clap=1, arp=0.6, open=0.7)
    return dict(kick=0, hat=0, bass=0, stab=0, clap=0, arp=0, open=0)

kt = t_(0.32)
kick = np.sin(2 * np.pi * (48 * kt + 110 * (1 - np.exp(-kt * 35)) / 35)) * env(len(kt), 0.001, 0.11)
kick += hp(rng.standard_normal(len(kt)), 0.5) * env(len(kt), 0.0005, 0.004) * 0.4
hat = hp(rng.standard_normal(int(0.04 * SR)), 0.6) * env(int(0.04 * SR), 0.0005, 0.01)
ohat = hp(rng.standard_normal(int(0.2 * SR)), 0.6) * env(int(0.2 * SR), 0.001, 0.07)
clap = np.zeros(int(0.25 * SR))
for k in range(3):
    n = hp(lp(rng.standard_normal(int(0.25 * SR)), 0.45), 0.08) * env(int(0.25 * SR), 0.001, 0.05 if k == 2 else 0.008)
    o = int(k * 0.011 * SR); clap[o:] += n[: len(clap) - o]

n_steps = int(DUR / STEP)
for k in range(n_steps):
    st = k * STEP; e = energy(st + 1e-4); s16 = k % 16; bar = int(st // BAR)
    if e["kick"] and s16 % 4 == 0: add(st, kick, 0.75)
    if e["hat"] and s16 % 2 == 1: add(st, hat, 0.12 * e["hat"], 0.25)
    if e["hat"] and s16 % 2 == 0 and s16 % 4 != 0: add(st, hat, 0.06 * e["hat"], -0.25)
    if e["open"] and s16 % 4 == 2: add(st, ohat, 0.07 * e["open"], 0.15)
    if e["clap"] and s16 in (4, 12): add(st, clap, 0.32 * e["clap"])
    if e["bass"] and s16 % 2 == 0:
        m = BASS[bar % 4] + (12 if s16 % 4 == 2 else 0)
        bt = t_(STEP * 1.8)
        b = lp(saw(note(m), bt), 0.12) * 0.7 + np.sin(2 * np.pi * note(m) * bt) * 0.6
        add(st, b * env(len(bt), 0.003, 0.14), 0.30 * e["bass"])
    if e["stab"] and s16 in (2, 6, 10, 14, 7):
        ct = t_(0.22); sig = np.zeros_like(ct)
        for m in CH[bar % 4]:
            sig += saw(note(m + 12), ct, -0.003) + saw(note(m + 12), ct, 0.003)
        sig = lp(sig / 8, 0.35) * env(len(ct), 0.002, 0.07)
        add(st, sig, 0.30 * e["stab"], 0.1 if s16 % 4 == 2 else -0.1)
    if e["arp"] and True:
        m = CH[bar % 4][k % 4] + 24
        at = t_(0.16)
        p = np.sin(2 * np.pi * note(m) * at) + 0.4 * np.sin(4 * np.pi * note(m) * at)
        add(st, p * env(len(at), 0.001, 0.05), 0.07 * e["arp"], 0.35 if k % 2 else -0.35)

# warm pad underneath the whole thing
for b in range(int(np.ceil(DUR / BAR))):
    st = b * BAR; tt = t_(BAR + 0.3); sig = np.zeros_like(tt)
    for m in CH[b % 4]:
        sig += saw(note(m), tt, -0.002) + saw(note(m), tt, 0.002)
    sig = lp(sig / 8, 0.03) * np.minimum(1, tt / 0.2) * np.minimum(1, (BAR + 0.3 - tt) / 0.3)
    add(st, sig, 0.16 if st < END else 0.24)

# riser before the drop, crash on the drop and the end
rt = t_(1.5); rn = rng.standard_normal(len(rt))
riser = (lp(rn, 0.03) * (1 - rt / 1.5) + hp(rn, 0.3) * (rt / 1.5)) * (rt / 1.5) ** 2
[add(s - 1.5, riser, 0.25) for s in SEC]
crash = hp(rng.standard_normal(int(1.8 * SR)), 0.4) * env(int(1.8 * SR), 0.001, 0.5)
for t in SEC + [END]: add(t, crash, 0.13); add(t, kick, 0.9)
# final chord ring-out
tt = t_(3.6); fin = np.zeros_like(tt)
for m in [48, 60, 64, 67, 72]: fin += saw(note(m), tt, 0.002) + np.sin(2 * np.pi * note(m) * tt)
add(END, lp(fin / 10, 0.08) * env(len(tt), 0.01, 1.2), 0.5)

fade = np.minimum(1, np.arange(N) / (SR * 0.05)) * np.minimum(1, (N - np.arange(N)) / (SR * 1.2))
M *= fade[:, None]
M *= 0.72 / np.max(np.abs(M))
write(sys.argv[1] + "/music.wav", M)

# ---------- sound effects ----------
S = np.zeros((N, 2))
def put(t, sig, g, pan=0.0):
    i = int(t * SR); j = min(N, i + len(sig))
    S[i:j, 0] += sig[: j - i] * g * (1 - pan); S[i:j, 1] += sig[: j - i] * g * (1 + pan)

def mouse_click():
    out = np.zeros(int(0.12 * SR))
    for k, (d, g) in enumerate([(0.0, 1.0), (0.055, 0.55)]):  # press + release
        n = int(0.02 * SR); tt = t_(0.02)
        c = hp(rng.standard_normal(n), 0.35) * env(n, 0.0002, 0.0025)
        c += np.sin(2 * np.pi * (3200 - 800 * k) * tt) * env(n, 0.0002, 0.003) * 0.6
        o = int(d * SR); out[o:o + n] += c * g
    return out
def key_tick():
    n = int(0.035 * SR); tt = t_(0.035)
    c = hp(lp(rng.standard_normal(n), 0.5), 0.15) * env(n, 0.0003, 0.006)
    c += np.sin(2 * np.pi * rng.uniform(1600, 2400) * tt) * env(n, 0.0003, 0.004) * 0.3
    return c
def pop():
    tt = t_(0.1); f = 700 + 900 * np.exp(-tt * 45)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(tt), 0.001, 0.025)
def whoosh(d=0.45):
    tt = t_(d); n = rng.standard_normal(len(tt))
    a = 0.02 + 0.25 * np.sin(np.pi * tt / d)
    y = np.zeros_like(n); acc = 0.0
    y = lp(n, 0.12) * 0.6 + hp(lp(n, 0.35), 0.1) * 0.4
    return y * np.sin(np.pi * tt / d) ** 2
def chime():
    out = np.zeros(int(1.4 * SR))
    for i, m in enumerate([72, 76, 79, 84]):
        tt = t_(1.0); s = (np.sin(2 * np.pi * note(m) * tt) + 0.3 * np.sin(4 * np.pi * note(m) * tt)) * env(len(tt), 0.002, 0.3)
        k = int(i * 0.06 * SR); out[k:k + len(s)] += s
    return out

ev = EV
def slam_hit():
    n = int(0.35 * SR); tt = t_(0.35)
    s = np.sin(2 * np.pi * (55 * tt + 90 * (1 - np.exp(-tt * 28)) / 28)) * env(n, 0.001, 0.09)
    s += lp(rng.standard_normal(n), 0.25) * env(n, 0.001, 0.03) * 0.6
    return s
def buzz():
    tt = t_(0.32)
    return lp(np.sign(np.sin(2 * np.pi * 110 * tt)) * 0.6 + np.sign(np.sin(2 * np.pi * 116 * tt)) * 0.4, 0.2) * env(len(tt), 0.005, 0.18)
for t in ev["slam"]: put(t, slam_hit(), 0.55)
for t in ev["buzz"]: put(t, buzz(), 0.22)
for t in ev["click"]: put(t, mouse_click(), 0.55)
for t in ev["tick"]: put(t, key_tick(), 0.32, rng.uniform(-0.2, 0.2))
for t in ev["pop"]: put(t, pop(), 0.22, 0.25)
for t in ev["whoosh"]: put(t - 0.15, whoosh(), 0.3)
for t in ev["swoosh"]: put(t, whoosh(0.35), 0.3, -0.1)
for i, t in enumerate(ev["chime"]): put(t, chime(), 0.24 if i == 0 else 0.15)
write(sys.argv[1] + "/sfx.wav", S)
print("ok", round(float(np.max(np.abs(S))), 3))
