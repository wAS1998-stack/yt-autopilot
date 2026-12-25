"""Sound design: a background place for every picture, real recorded effects on the action, and hits on the twists.
All recordings are CC0 (free for commercial use, no credit needed); a few sounds are made here from plain waves."""
import glob
import os
import subprocess

import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
ROOTS = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "sfx")]
_files, _mem = {}, {}


def _index():
    for r in ROOTS:
        for f in sorted(glob.glob(r + "/**/*.*", recursive=True)):
            if f.rsplit(".", 1)[-1].lower() in ("ogg", "wav", "flac", "mp3"):
                _files.setdefault(os.path.basename(f).rsplit(".", 1)[0], f)


def flt(x, lo=None, hi=None, o=2):
    if lo and hi:
        return sosfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x).astype(np.float32)
    return sosfilt(butter(o, lo or hi, "high" if lo else "low", fs=SR, output="sos"), x).astype(np.float32)


def env(n, a=.01, r=.1):
    e = np.ones(n, np.float32)
    A, R = min(n, int(a * SR)), min(n, int(r * SR))
    e[:A] *= np.linspace(0, 1, A)
    e[n - R:] *= np.linspace(1, 0, R)
    return e


def norm(x, peak=.8):
    return np.float32(x / max(1e-6, np.abs(x).max()) * peak)


def noise(n, seed=0):
    return np.random.default_rng(seed).standard_normal(n).astype(np.float32)


def room(x, wet=.25, sec=.7, seed=1):
    k = int(sec * SR)
    ir = noise(k, seed) * np.exp(-np.arange(k) / SR * 6.5 / sec)
    ir = flt(ir, 250, 5200)
    n = len(x) + k
    f = np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n).astype(np.float32)
    out = np.zeros(n, np.float32)
    out[:len(x)] = x
    return out + norm(f, np.abs(x).max()) * wet


def T(s):
    return np.arange(int(s * SR), dtype=np.float32) / SR


def load(name):
    if name in _mem:
        return _mem[name]
    if not _files:
        _index()
    x = MADE[name]() if name in MADE else None
    if x is None:
        if name not in _files:
            raise KeyError(name)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", _files[name], "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).copy()
        a = np.abs(x) > .004 * max(1e-6, np.abs(x).max())
        if a.any():
            x = x[max(0, int(np.argmax(a)) - 200):]
    _mem[name] = norm(x)
    return _mem[name]


# ---------------------------------------------------------------- made here
def _horn(f1, f2, blips):
    out = []
    for d, gap in blips:
        t = T(d)
        w = sum(np.sin(2 * np.pi * f * k * t + k) / k ** .9 for f in (f1, f2) for k in range(1, 9))
        out += [flt(np.tanh(w * .9), 280, 3600) * env(len(t), .012, .05), np.zeros(int(gap * SR), np.float32)]
    return flt(room(np.concatenate(out), .5, .9), hi=3000)


def _shiphorn():
    t = T(2.6)
    w = sum(np.sin(2 * np.pi * f * k * t * (1 + .0008 * np.sin(5 * t)) + k) / k for f in (87, 110, 131) for k in range(1, 8))
    return room(flt(np.tanh(w * .7), 70, 1400) * env(len(t), .25, .6), .7, 2.4)


def _carpass():
    t = T(3.0)
    p = np.exp(-((t - 1.3) / .55) ** 2)
    f = 92 * (1.06 - .12 / (1 + np.exp(-(t - 1.3) * 5)))
    ph = 2 * np.pi * np.cumsum(f) / SR
    e = sum(np.sin(ph * k + k * k) / k ** .8 for k in range(1, 12)) * .25
    return (flt(noise(len(t), 3), 180, 3800) * .8 + flt(np.tanh(e), hi=1400)) * p


def _engine(d=8.0):                                # an old four-cylinder at idle
    t = T(d)
    f = 23.5 * (1 + .012 * np.sin(2 * np.pi * .7 * t) + .008 * np.sin(2 * np.pi * 2.3 * t))
    ph = np.cumsum(f) / SR
    q = ph % 1
    j = (np.floor(ph).astype(int) * 7919 % 13) / 13
    puff = np.exp(-q * 7) * (.75 + .5 * j)
    a = flt(puff * np.sin(2 * np.pi * 74 * t) + puff * flt(noise(len(t), 5), 60, 900) * 2.2, 45, 1500)
    tick = flt(np.exp(-((ph * 2) % 1) * 40) * noise(len(t), 6), 2200, 6000) * .12
    return a + tick


def _snore():
    t = T(2.6)
    a = np.exp(-((t - .7) / .42) ** 2)
    r = flt(noise(len(t), 8), 90, 900) * (.35 + .65 * (np.sin(2 * np.pi * 31 * t) > .1)) * a
    return room(r + flt(noise(len(t), 9), 900, 3500) * np.exp(-((t - 1.8) / .35) ** 2) * .16, .2, .4)


def _heart():
    t = T(3.4)
    x = np.zeros(len(t), np.float32)
    for b in (0, .85, 1.7, 2.55):
        for o, g in ((0, 1), (.2, .7)):
            q = t - b - o
            x += np.where(q > 0, np.sin(2 * np.pi * (58 * q - 14 * q * q)) * np.exp(-np.maximum(q, 0) * 17), 0) * g
    return x + flt(np.tanh(x * 3), 100, 420) * .5


def _crack():
    x = np.zeros(int(1.3 * SR), np.float32)
    for i, (a, g) in enumerate(((0, 1), (.035, .6), (.09, .8), (.17, .35), (.3, .3), (.42, .15))):
        n = noise(int(.09 * SR), 20 + i) * np.exp(-np.arange(int(.09 * SR)) / SR * 75)
        k = int(a * SR)
        x[k:k + len(n)] += flt(n, 500 + 300 * i, 7000) * g
    return room(x, .4, .9)


def _gavel():
    w, b = load("wood_hit_03"), load("impact-heavy-hard")
    x = np.zeros(int(1.0 * SR), np.float32)
    x[:min(len(w), len(x))] += w[:len(x)]
    x[:len(b)] += b[:len(x)] * .9
    return room(x, .6, 1.3)


def _steam():
    t = T(2.4)
    return flt(noise(len(t), 12), 1800, 9000) * (np.exp(-t * 1.3) + .15) * env(len(t), .03, .7)


def _weld():
    t = T(1.8)
    rng = np.random.default_rng(3)
    g = np.repeat((rng.random(int(1.8 * 90)) > .35).astype(np.float32), int(SR / 90))[:len(t)]
    g = np.pad(g, (0, len(t) - len(g)))
    return (flt(noise(len(t), 13), 1500, 9000) * flt(g, hi=300) + np.sign(np.sin(2 * np.pi * 100 * t)) * .05 * g) * env(len(t), .02, .2)


def _whistle():
    out = []
    for d in (.22, .75):
        t = T(d)
        f = 2850 + 90 * np.sin(2 * np.pi * 42 * t)
        out += [(np.sin(2 * np.pi * np.cumsum(f) / SR) * (.7 + .3 * np.sin(2 * np.pi * 42 * t)) + flt(noise(len(t), 14), 2300, 4500) * .25) * env(len(t), .015, .05), np.zeros(int(.09 * SR), np.float32)]
    return room(np.concatenate(out), .4, .8)


def _brake():
    t = T(.95)
    f = 1450 - 420 * t
    return room((np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) + .7 * np.sin(2 * np.pi * np.cumsum(f * 1.51) / SR)) * .35 + flt(noise(len(t), 15), 700, 4200) * .7) * env(len(t), .02, .3), .3, .6)


def _bicycle():
    x = np.zeros(int(1.3 * SR), np.float32)
    for i in range(9):
        a = int((i * .042 + (.3 if i > 4 else 0)) * SR)
        t = T(.6)
        n = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) * g for f, k, g in ((2350, 9, 1), (3870, 12, .6), (5630, 18, .3)))
        m = min(len(n), len(x) - a)
        x[a:a + m] += n[:m] * .4
    return room(x, .3, .6)


def _tram():
    x = np.zeros(int(1.9 * SR), np.float32)
    for a in (0, .32):
        t = T(1.5)
        n = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) * g for f, k, g in ((880, 3.2, 1), (1410, 4.5, .55), (2270, 7, .4), (3300, 10, .2)))
        k = int(a * SR)
        x[k:k + len(n)] += n[:len(x) - k]
    return room(x, .45, .9)


def _power(up=False):
    t = T(1.9)
    f = 210 * np.exp(-t * 1.5) + 22
    f = f[::-1] if up else f
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (sum(np.sin(ph * k) / k for k in range(1, 9)) * .4 + flt(noise(len(t), 16), 200, 2600) * .3 * f / 230) * env(len(t), .03, .4)


def _ac():
    t = T(2.8)
    return flt(noise(len(t), 17), 350, 3200) * env(len(t), .6, 1.0)


def _roller():
    t = T(1.2)
    return flt(noise(len(t), 18), 700, 4200) * (.6 + .4 * np.sin(2 * np.pi * 13 * t)) * np.sin(np.pi * t / 1.2) ** .7


def _crow():
    out = []
    for i in range(3):
        t = T(.3)
        f = 620 - 160 * (t / .3) + 45 * np.sin(np.pi * t / .3)
        w = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f) / SR) + 1.5 * np.sin(2 * np.pi * np.cumsum(f * .5) / SR))
        out += [flt(w + noise(len(t), 30 + i) * .5, 800, 3600) * np.sin(np.pi * t / .3) ** .6, np.zeros(int(.2 * SR), np.float32)]
    return room(np.concatenate(out), .9, 1.6)


def _cloth():
    t = T(.5)
    return flt(noise(len(t), 19), 300, 4500) * np.exp(-((t - .16) / .09) ** 2) + flt(noise(len(t), 21), 120, 900) * np.exp(-((t - .22) / .12) ** 2)


def _wind(d=9.0):                                   # mountain wind that swells and falls
    t = T(d)
    a = .55 + .28 * np.sin(2 * np.pi * .17 * t + 1) + .17 * np.sin(2 * np.pi * .41 * t)
    lo, hi = flt(noise(len(t), 41), 150, 520), flt(noise(len(t), 42), 520, 1500)
    return (lo * a + hi * .45 * a ** 3) * env(len(t), .8, 1.2)


def _propplane(d=9.0):                              # two old piston engines, a little out of step
    t = T(d)
    w = np.zeros(len(t), np.float32)
    for f, g, q in ((41.0, 1, 0), (42.3, .8, 1.3)):
        ph = np.cumsum(f * (1 + .004 * np.sin(2 * np.pi * .6 * t + q))) / SR
        w += g * sum(np.sin(2 * np.pi * ph * k + k * q) / k ** .75 for k in range(1, 14)).astype(np.float32)
    return (flt(np.tanh(w * .55), 60, 1300) + flt(noise(len(t), 43), 300, 2600) * .10) * env(len(t), .35, .8)


def _chew():                                        # teeth on wood: quick dry bites
    x = np.zeros(int(3.2 * SR), np.float32)
    r = np.random.default_rng(44)
    a = .02
    while a < 3.05:
        n = int(.055 * SR); k = int(a * SR); q = np.arange(n) / SR
        b = flt(noise(n, int(a * 1000)), 900, 5200) * np.exp(-q * 85) + flt(noise(n, int(a * 1000) + 1), 260, 900) * np.exp(-q * 60) * .9
        for j in range(3):
            i = k + int(j * .013 * SR)
            x[i:i + n] += b[:max(0, len(x) - i)] * (1 - .25 * j) * r.uniform(.7, 1)
        a += r.uniform(.115, .165)
    return room(x, .10, .25)


def _snapbox():                                     # a wooden box that springs open
    x = np.zeros(int(1.0 * SR), np.float32)
    for a, f, g, d in ((0, 310, 1, 34), (.045, 190, .8, 22), (.075, 240, .5, 26)):
        n = int(.28 * SR); q = np.arange(n) / SR; k = int(a * SR)
        x[k:k + n] += (np.sin(2 * np.pi * f * q) * np.exp(-q * d) * .8 + np.sin(2 * np.pi * f * 2.7 * q) * np.exp(-q * d * 1.8) * .4 + flt(noise(n, 45 + int(f)), 500, 5000) * np.exp(-q * 90) * .8) * g
    t = T(.5); k = int(.05 * SR)                    # the rubber still hums
    x[k:k + len(t)] += np.sin(2 * np.pi * (150 + 22 * np.sin(2 * np.pi * 24 * t)) * t) * np.exp(-t * 9) * .28
    return room(x, .3, .5)


def _donkey():
    out = []
    for i, (f0, f1, d) in enumerate(((520, 780, .34), (330, 260, .42), (560, 800, .30), (320, 240, .50))):
        t = T(d); f = f0 + (f1 - f0) * (t / d) ** .7 + 26 * np.sin(2 * np.pi * 27 * t); ph = np.cumsum(f) / SR
        w = np.tanh(2.6 * sum(np.sin(2 * np.pi * ph * k) / k ** .6 for k in range(1, 7)))
        out += [flt(w + noise(len(t), 60 + i) * .35, 380, 3400) * env(len(t), .03, .09), np.zeros(int(.03 * SR), np.float32)]
    return room(np.concatenate(out), .35, .7)


def _cricket():
    x = np.zeros(int(2.4 * SR), np.float32)
    for b in (.05, .85, 1.65):
        for j in range(5):
            n = int(.034 * SR); q = np.arange(n) / SR; k = int((b + j * .062) * SR); x[k:k + n] += np.sin(2 * np.pi * 4350 * q) * np.sin(np.pi * q / .034) ** 2
    return room(x, .5, .8)


def _birdsong(d=8.0):
    x = np.zeros(int(d * SR), np.float32); r = np.random.default_rng(46); a = .1
    while a < d - .6:
        f0, n = r.uniform(2400, 4200), int(r.integers(2, 6))
        for j in range(n):
            m = r.uniform(.05, .11); q = np.arange(int(m * SR)) / SR; f = f0 * (1 + r.uniform(-.18, .22) * q / m + .05 * np.sin(2 * np.pi * 31 * q)); k = int(a * SR)
            w = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * q / m) ** 1.4 * r.uniform(.4, 1); x[k:k + len(w)] += w[:max(0, len(x) - k)]; a += m + r.uniform(.02, .06)
            if a > d - .4:
                break
        a += r.uniform(.25, .9)
    return room(x, .7, 1.4)


def _exhale():                                      # one long tired breath
    t = T(1.5)
    return flt(noise(len(t), 47), 420, 2100) * np.sin(np.pi * (t / 1.5) ** .55) ** 1.5 + flt(noise(len(t), 48), 160, 420) * np.exp(-((t - .5) / .35) ** 2) * .5


def _firebed(d=9.0):
    t = T(d); x = flt(noise(len(t), 49), 70, 420) * (.8 + .2 * np.sin(2 * np.pi * .5 * t)); r = np.random.default_rng(50)
    for a in r.uniform(0, d - .1, 170):
        n = int(.03 * SR); k = int(a * SR); x[k:k + n] += flt(noise(n, int(a * 9999)), 1500, 7000) * np.exp(-np.arange(n) / SR * 160) * r.uniform(.5, 2.6)
    return x * env(len(t), .5, 1.0)


def _boil(d=6.0):                                   # water that begins to bubble
    t = T(d); x = np.zeros(len(t), np.float32); r = np.random.default_rng(51)
    for a in r.uniform(0, d - .2, 260):
        m = r.uniform(.03, .08); q = np.arange(int(m * SR)) / SR; f = r.uniform(260, 700) * (1 + 1.2 * q / m); k = int(a * SR); x[k:k + len(q)] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * q / m) ** 2 * r.uniform(.3, 1)
    return x * env(len(t), .4, .8)


def _kickstart():                                   # an old scooter: one dead kick, then it lives
    t = T(3.4); f = np.where(t < 1.0, 30, 38 + 16 * np.exp(-((t - 1.6) / .5) ** 2)); ph = np.cumsum(f) / SR; q = ph % 1
    e = flt(np.exp(-q * 6) * (np.sin(2 * np.pi * 96 * t) + .9 * flt(noise(len(t), 52), 90, 1500)), 60, 2600)
    a = np.where(t < .35, np.sin(np.pi * np.minimum(t / .35, 1)) * .5, np.where(t < 1.0, 0, 1))
    return (e * a + flt(noise(len(t), 53), 700, 3500) * np.exp(-((t - .12) / .07) ** 2) * .4 + flt(noise(len(t), 54), 700, 3500) * np.exp(-((t - .95) / .06) ** 2) * .4) * env(len(t), .01, .6)


def _ting():                                         # a needle on stone
    t = T(1.1)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((5230, 1, 7), (7870, .5, 11), (3110, .25, 9)))
    return norm(x * env(len(t), .001, .2), .6)


def _shatter():                                      # a window pane breaks
    n = int(1.7 * SR)
    r = np.random.default_rng(3)
    x = flt(noise(n, 5), 1800) * np.exp(-np.arange(n) / SR * 14)
    for i in range(70):
        a = int((.01 + .95 * r.random() ** 2.2) * SR)
        k = int((.05 + .16 * r.random()) * SR)
        t = np.arange(k) / SR
        x[a:a + k] += (np.sin(2 * np.pi * (2300 + 6200 * r.random()) * t) * np.exp(-t * (24 + 40 * r.random())) * (.12 + .4 * r.random() * (1 - a / n)))[:max(0, n - a)]
    return norm(room(np.float32(x), .2, .5), .85)


def _tear():                                         # paper torn in two
    n = int(.85 * SR)
    r = np.random.default_rng(8)
    x = flt(noise(n, 9), 1100, 7500)
    g = np.interp(np.arange(n), np.linspace(0, n, 60), .25 + .75 * r.random(60)) * np.interp(np.arange(n), [0, .1 * n, .75 * n, n], [0, .7, 1, 0])
    ck = np.zeros(n, np.float32)
    ck[r.integers(0, int(.9 * n), 240)] = r.random(240)
    return norm((x * .6 + flt(ck, 900, 6000) * 9) * g, .8)


def _lit():                                         # something catches fire
    t = T(1.2)
    return flt(noise(len(t), 55), 90, 900) * np.exp(-((t - .16) / .13) ** 2) * 1.6 + flt(noise(len(t), 56), 900, 4200) * np.exp(-t * 5) * .22


def _trainrun(d=10.0):                               # a train rolls past: iron, wind and the double knock of the rail joints
    n = int(d * SR)
    t = np.arange(n, dtype=np.float32) / SR
    x = flt(noise(n, 71), 34, 190) * (.85 + .15 * np.sin(2 * np.pi * 3.2 * t)) + flt(noise(n, 72), 700, 3200) * .10
    k = int(.09 * SR)
    q = np.arange(k) / SR
    knock = flt(noise(k, 73), 160, 1500) * np.exp(-q * 52) * 1.5 + np.sin(2 * np.pi * 78 * q) * np.exp(-q * 30) * 1.6
    for i in range(int(d / .74)):
        for o, g in ((0, 1.0), (.14, .8)):
            a = int((.1 + i * .74 + o) * SR)
            if a + k < n:
                x[a:a + k] += knock * g
    return norm(x * env(n, 1.2, 2.2), .8)


def _trainhorn():                                    # the two-tone horn of a diesel engine
    out = []
    for f, d in (((311, 392, 466), 1.15), ((277, 349, 415), 1.5)):
        t = T(d)
        w = sum(np.tanh(1.8 * np.sin(2 * np.pi * v * (1 + .002 * np.sin(2 * np.pi * 5 * t)) * t)) for v in f)
        out.append(np.float32(w * env(len(t), .06, .28)))
    return norm(room(flt(np.concatenate(out), 180, 2600), .55, 1.6), .7)


def _stationbell():                                  # a heavy brass bell, struck once
    t = T(3.4)
    x = sum(a * np.sin(2 * np.pi * f * t + p) * np.exp(-t * d) for f, a, d, p in ((523, 1, 1.0, 0), (627, .6, 1.4, 1), (784, .5, 1.7, 2), (1046, .55, 2.2, .5), (1568, .3, 3.4, 1.5), (2210, .18, 5.0, .2), (262, .5, .9, 0)))
    return norm(x * env(len(t), .002, .5) + flt(noise(len(t), 77), 1500, 6000) * np.exp(-t * 60) * .5, .8)


MADE = {"trainrun": _trainrun, "trainhorn": _trainhorn, "stationbell": _stationbell, "trainfar": lambda: flt(_trainrun(8.0), hi=420), "ting": _ting, "shatter": _shatter, "tear": _tear, "wind": _wind, "propplane": _propplane, "chew": _chew, "snapbox": _snapbox, "donkey": _donkey, "cricket": _cricket, "birdsong": _birdsong, "exhale": _exhale, "firebed": _firebed,
        "boil": _boil, "kickstart": _kickstart, "lit": _lit, "horn": lambda: _horn(415, 523, ((.38, .0),)), "horn2": lambda: _horn(392, 494, ((.13, .07), (.3, 0))), "shiphorn": _shiphorn,
        "carpass": _carpass, "engine": _engine, "snore": _snore, "heartbeat": _heart, "crack": _crack, "gavel": _gavel, "steam": _steam,
        "weld": _weld, "whistle": _whistle, "brake": _brake, "bicycle": _bicycle, "tram": _tram, "powerdown": _power,
        "machine_start": lambda: _power(True), "ac": _ac, "roller": _roller, "crow": _crow, "clothflap": _cloth,
        "dhol4": lambda: dhol(), "rainbed": lambda: loop(load("rain"), int(27 * SR)), "digger": lambda: loop(load("engine"), int(6 * SR)), "thunder": lambda: load("cinematic-thunder-big"), "cello": lambda: load("D3 - Sustain 1"),
        "Slide": lambda: load("Slow Fall Rise")}


# ---------------------------------------------------------------- places


def _diesel(d=10.0):                                 # a very heavy truck that crawls: slow deep pulses under a thin turbo
    t = T(d)
    f = 15.5 * (1 + .05 * np.sin(2 * np.pi * .13 * t) + .012 * np.sin(2 * np.pi * 1.7 * t))
    ph = np.cumsum(f) / SR
    q = ph % 1
    j = (np.floor(ph).astype(int) * 7919 % 11) / 11
    puff = np.exp(-q * 5) * (.8 + .4 * j)
    low = flt(puff * np.sin(2 * np.pi * 46 * t) * 1.3 + puff * flt(noise(len(t), 41), 50, 420) * 2.4, 32, 700)
    turbo = np.sin(2 * np.pi * np.cumsum(1450 * (1 + .03 * np.sin(2 * np.pi * .13 * t))) / SR) * .018
    tyre = flt(noise(len(t), 42), 200, 900) * .10 * (.6 + .4 * np.sin(2 * np.pi * .9 * t))
    return low + turbo + tyre


def _airbrake():                                     # the long hiss of an air brake
    t = T(1.5)
    e = np.minimum(1, t / .012) * np.exp(-t * 3.4)
    x = flt(noise(len(t), 43), 1600, 9000) * e
    k = T(.09)
    x[:len(k)] += flt(noise(len(k), 44), 120, 900) * np.exp(-k * 50) * 1.4
    return room(x, .2, .5)


def _goat():                                         # a short, shaky bleat
    t = T(.95)
    f = 520 * (1 + .05 * np.sin(2 * np.pi * 9.5 * t)) * (1 - .16 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    v = sum(np.sin(ph * k) / k ** .7 for k in range(1, 14))
    a = np.minimum(1, t / .05) * np.minimum(1, (.95 - t) / .18) * (.55 + .45 * np.abs(np.sin(2 * np.pi * 9.5 * t)))
    y = flt(v, 700, 1500) * 1.2 + flt(v, 2100, 3300) * .7 + flt(noise(len(t), 45), 1500, 4000) * .10
    return room(y * a, .15, .4)


def _cooker():                                       # the whistle of a pressure cooker
    t = T(2.3)
    u = np.clip(t / .5, 0, 1)
    e = np.where(t < .5, .25 * u, np.minimum(1, .25 + (t - .5) / .10)) * np.minimum(1, (2.3 - t) / .35)
    hiss = flt(noise(len(t), 46), 2600, 10000) * e
    f = 2350 * (1 + .05 * np.clip((t - .5) / .3, 0, 1) + .006 * np.sin(2 * np.pi * 27 * t))
    w = np.sin(2 * np.pi * np.cumsum(f) / SR) * .5 + np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR) * .12
    return room(hiss * .8 + w * np.clip((t - .55) / .15, 0, 1) * np.minimum(1, (2.3 - t) / .45), .2, .5)


def _shutterup():                                    # a rolling shutter goes up: a quick rattle of slats
    t = T(1.35)
    x = np.zeros(len(t), np.float32)
    b, k = .02, 0
    while b < 1.15:
        q = T(.07)
        s = (flt(noise(len(q), 50 + k), 700, 5200) + .5 * np.sin(2 * np.pi * (410 + 37 * (k % 5)) * q)) * np.exp(-q * 70)
        a = int(b * SR)
        x[a:a + len(s)] += s * (.6 + .4 * ((k * 7) % 5) / 5)
        b += .034 + .012 * ((k * 3) % 4) / 4
        k += 1
    x += flt(noise(len(t), 48), 180, 700) * .25 * np.minimum(1, t / .1) * np.minimum(1, (1.35 - t) / .2)
    h = T(.25)
    a = int(1.08 * SR)
    x[a:a + len(h)] += (np.sin(2 * np.pi * 150 * h) + flt(noise(len(h), 49), 300, 2400))[:len(x) - a] * np.exp(-h * 22)[:len(x) - a] * 1.2
    return room(x, .25, .6)


def _squeak():                                       # one step of a small squeaking shoe
    t = T(.17)
    f = 1150 + 900 * np.sin(np.pi * t / .17)
    w = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return room((w + .35 * np.sign(w) * .4) * np.sin(np.pi * t / .17) ** .6, .12, .3)


def _groan():                                        # iron and old stone complain under a load
    t = T(2.6)
    e = np.sin(np.pi * np.clip(t / 2.6, 0, 1)) ** .7
    f = 96 * (1 + .10 * np.sin(2 * np.pi * .8 * t) + .05 * np.sin(2 * np.pi * 2.3 * t + 1))
    ph = np.cumsum(f) / SR
    stick = np.exp(-(ph % 1) * 9)
    x = flt(stick, 90, 900) * .9 + flt(stick * noise(len(t), 51), 300, 2200) * .5
    return room(x * e * (.6 + .4 * np.sin(2 * np.pi * 3.1 * t) ** 2), .5, 1.2)


def _radionoise():                                   # an old radio looks for its station
    t = T(2.8)
    x = flt(noise(len(t), 52), 500, 5200) * (.45 + .3 * np.sin(2 * np.pi * 1.3 * t) ** 2)
    c = flt((np.random.default_rng(5).random(len(t)) > .9994).astype(np.float32) * 6, 700, 6000)
    f = 900 + 700 * np.sin(2 * np.pi * .55 * t) * np.exp(-t * .5)
    w = np.sin(2 * np.pi * np.cumsum(f) / SR) * .16 * np.exp(-t * 1.1)
    return (x + c + w) * np.minimum(1, t / .05) * np.minimum(1, (2.8 - t) / .5)


def _oldphone():                                     # the bell of a black telephone: two rings
    t = T(2.1)
    on = ((t % 1.05) < .72).astype(np.float32)
    on = np.convolve(on, np.ones(300, np.float32) / 300, "same")
    tr = .5 + .5 * np.sign(np.sin(2 * np.pi * 21 * t))
    a = sum(g * np.sin(2 * np.pi * f * t) for f, g in ((1180, 1), (1480, .8), (2370, .5), (2980, .35), (4400, .15)))
    return room(a * (.35 + .65 * np.convolve(tr, np.ones(260) / 260, "same")) * on, .25, .8)


def _growl():                                        # an empty stomach
    t = T(1.5)
    f = 62 + 34 * np.sin(2 * np.pi * 1.1 * t) + 22 * np.sin(2 * np.pi * 3.7 * t + 1)
    q = (np.cumsum(f) / SR) % 1
    x = flt(np.exp(-q * 6), 70, 480) + flt(noise(len(t), 61), 120, 420) * .35 * (.5 + .5 * np.sin(2 * np.pi * 9 * t))
    return x * np.sin(np.pi * t / 1.5) ** .6


def _sizzle(d=5.0):                                  # dough in hot butter
    t = T(d)
    n = len(t)
    c = (np.random.default_rng(62).random(n) > .9982).astype(np.float32) * np.random.default_rng(63).uniform(.3, 1, n).astype(np.float32) * 9
    return flt(noise(n, 64), 3200, 11000) * .5 * (.8 + .2 * np.sin(2 * np.pi * .7 * t)) + flt(c, 1500, 9000) * .9


def _walla(d=6.0, k=16, seed=65, fast=1.0):          # many people at once; no words
    rng = np.random.default_rng(seed)
    n = int(d * SR)
    y = np.zeros(n, np.float32)
    t = T(d)[:n]
    for i in range(k):
        f0 = rng.choice([rng.uniform(95, 150), rng.uniform(180, 260)]) * (1 + .10 * np.sin(2 * np.pi * rng.uniform(.3, .9) * t + rng.uniform(0, 6)) + .05 * np.sin(2 * np.pi * rng.uniform(1.5, 3) * t))
        q = (np.cumsum(f0) / SR + rng.random()) % 1
        b = np.exp(-q * 7) - .15
        gate = np.clip(np.sin(2 * np.pi * rng.uniform(3.2, 5.4) * fast * t + rng.uniform(0, 6)) + .35, 0, 1) * np.clip(np.sin(2 * np.pi * rng.uniform(.25, .6) * t + rng.uniform(0, 6)) + .55, 0, 1)
        a, c = rng.uniform(420, 820), rng.uniform(1050, 2300)
        y += (flt(b, a * .8, a * 1.25) + .55 * flt(b, c * .88, c * 1.14)) * gate * rng.uniform(.4, 1)
    r = room(y, .45, .9)[:n]
    return r * np.minimum(1, t / .25) * np.minimum(1, (d - t) / .5)



MADE.update({"oldphone": _oldphone, "growl": _growl, "sizzle": _sizzle, "walla": _walla, "wallafast": lambda: _walla(5.0, 20, 66, 1.35), "radionoise": _radionoise, "diesel": _diesel, "airbrake": _airbrake, "goat": _goat, "cooker": _cooker, "shutterup": _shutterup, "squeak": _squeak, "groan": _groan})


def loop(x, n, xf=.6):
    x = np.asarray(x, np.float32)
    k = min(int(xf * SR), len(x) // 3)
    if len(x) - k < SR // 4:
        return np.resize(x, n)
    ramp = np.sin(np.linspace(0, np.pi / 2, k)).astype(np.float32)
    y = x[:len(x) - k].copy()
    y[:k] = y[:k] * ramp + x[len(x) - k:] * ramp[::-1]
    return np.resize(y, n)


class Places:
    """Continuous beds; each is made once at full length and faded in and out where needed."""

    def __init__(self, n, voice):
        self.n, self.voice, self.c = n, voice, {}

    def babble(self, k=16, lo=250, hi=2400, seed=5):
        """A murmuring crowd, layered from many pieces of the narrator at other speeds: words cannot be made out."""
        rng = np.random.default_rng(seed)
        m = int(16 * SR)
        y = np.zeros(m, np.float32)
        for i in range(k * 3):
            sp = rng.choice([.72, .8, .9, 1.12, 1.25, 1.4, 1.55])
            L = int(rng.uniform(2.5, 5) * SR)
            a = int(rng.integers(0, len(self.voice) - 2 * L))
            s = self.voice[a:a + L]
            s = np.interp(np.arange(0, L - 1, sp), np.arange(L), s).astype(np.float32)
            s /= np.sqrt(np.mean(s ** 2)) + 1e-4
            s *= env(len(s), .4, .4)
            b = int(rng.integers(0, m))
            idx = (b + np.arange(len(s))) % m
            y[idx] += s * rng.uniform(.4, 1)
        y = flt(np.concatenate([y, y]), lo, hi)[m:]
        r = room(y, .8, 1.2)
        r[:len(r) - m] += r[m:]
        return norm(r[:m], .6)

    def get(self, name):
        if name in self.c:
            return self.c[name]
        n = self.n
        L = lambda x, g=1.0, **k: loop(norm(load(x) if isinstance(x, str) else x), n, **k) * g
        nz = lambda lo, hi, seed: norm(flt(noise(20 * SR, seed), lo, hi), .8)

        def gust(x, per, lo=.35):
            t = np.arange(n, dtype=np.float32) / SR
            return x * (lo + (1 - lo) * (.5 + .3 * np.sin(2 * np.pi * t / per) + .2 * np.sin(2 * np.pi * t / per * 2.7 + 1)))

        def birds():
            rng = np.random.default_rng(2)
            m = 24 * SR
            y = np.zeros(m, np.float32)
            for _ in range(26):
                b, f0 = int(rng.integers(0, m - SR)), rng.uniform(2400, 5200)
                for c in range(int(rng.integers(2, 7))):
                    t = T(rng.uniform(.05, .13))
                    f = f0 * (1 + rng.uniform(-.25, .25) * t / t[-1] + .06 * np.sin(2 * np.pi * 28 * t))
                    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / t[-1]) * rng.uniform(.2, 1) * .5
                    a = b + int(c * rng.uniform(.1, .17) * SR)
                    y[a:a + len(s)] += s[:max(0, m - a)]
            r = room(y, .5, 1.0)[:m]
            return norm(r, .7)

        def crickets():
            t = T(12)
            a = (np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 27 * t) > 0) * (np.sin(2 * np.pi * .9 * t) > -.2)
                 + .6 * np.sin(2 * np.pi * 3650 * t) * (np.sin(2 * np.pi * 22 * t) > .1) * (np.sin(2 * np.pi * .63 * t + 1) > 0))
            return norm(flt(a.astype(np.float32), 2500, 7000), .5)

        def hits(names, per, seed, m=16):
            rng = np.random.default_rng(seed)
            y = np.zeros(m * SR, np.float32)
            t = .3
            while t < m - 2:
                s = load(names[int(rng.integers(len(names)))]) * rng.uniform(.25, .8)
                a = int(t * SR)
                k = min(len(s), len(y) - a)
                y[a:a + k] += s[:k]
                t += per * rng.uniform(.5, 1.5)
            return norm(room(flt(y, hi=3200), .9, 1.6)[:m * SR], .7)

        tr = lambda: L("sfx100v2_loop_highway", .8) + L(nz(70, 420, 1), .25)
        made = {
            "river": lambda: gust(flt(L("loop_water_02", .55), 500), 7) + L(birds(), .30),
            "street": lambda: flt(tr(), 500) * .8 + L(birds(), .30),
            "traffic": lambda: flt(tr(), 350),
            "leaves": lambda: gust(L(nz(1500, 6500, 6), .5), 6.5, .3) + L(birds(), .15),
            "drums": lambda: L(dhol(), .8),
            "steps2": lambda: L(hits(["footstep_concrete_000", "footstep_concrete_001", "footstep_concrete_002", "footstep_concrete_003", "footstep_concrete_004"], .21, 8), .6),
            "babble": lambda: L(self.babble(), .75),
            "babble_low": lambda: L(self.babble(9, 180, 900, 11), .7),
            "crowd": lambda: L(self.babble(26, 280, 3600, 9), 1.0) + gust(L(nz(500, 2500, 5), .16), 5),
            "eerie": lambda: gust(L(nz(110, 420, 3), .5), 9) + L("ambient_02", .30) + L(nz(40, 90, 4), .35),
            "wind": lambda: gust(L(nz(180, 750, 6), .75), 6.5, .2) + gust(L(nz(900, 2200, 7), .12), 4.1, .1),
            "room": lambda: L(nz(2500, 8000, 8), .10),
            "office": lambda: L(nz(60, 320, 9), .20) + L("Large Fan", .22) + L(self.babble(6, 200, 1000, 13), .10),
            "clock": lambda: L("time-clock", .3, xf=.02),
            "workshop": lambda: L("machine_03", .20) + L(hits(["hammer_01", "hammer_03", "metal_hit_01", "metal_hit_03", "tools_04"], 1.1, 3), .5) + L(nz(70, 400, 12), .15),
            "factory": lambda: L("sfx100v2_loop_machine_02", .40) + L(hits(["metal_hit_02", "metal_slam_01", "hammer_02", "metal_hit_05"], 1.3, 4), .5) + L(nz(60, 300, 13), .25),
            "factory_off": lambda: L(nz(60, 260, 14), .30) + gust(L(nz(200, 700, 15), .25), 8),
            "engine": lambda: L("engine", .55) + flt(tr(), 500) * .2,
            "rain": lambda: L("rain", .75) + L(nz(900, 7000, 17), .16) + L("loop_water_03", .15),
            "birds": lambda: L(birds(), .65) + gust(L(nz(300, 1500, 18), .10), 6),
            "dock": lambda: gust(L("loop_water_01", .5), 6) + L(hits(["metal_hit_04", "metal_sheet_03", "chain_02"], 2.6, 6), .35) + L(self.babble(6, 200, 1200, 15), .15) + L(nz(60, 300, 19), .15),
            "night": lambda: L(crickets(), .22) + L(nz(70, 350, 20), .2) + tr() * .12,
            "steps": lambda: L(hits(["footstep_concrete_000", "footstep_concrete_001", "footstep_concrete_002", "footstep_concrete_003", "footstep_concrete_004"], .21, 8), .6) + L(self.babble(6, 180, 800, 17), .25) + gust(L(nz(200, 700, 21), .2), 7),
            "band": lambda: L(self.babble(22, 280, 3200, 19), .7) + L(dhol(), .8),
            "bandfar": lambda: flt(L(dhol(), .55), hi=900) + tr() * .2 + L(birds(), .15),
        }
        self.c[name] = np.float32(made[name]())
        return self.c[name]


def music(n):
    """Quiet plucked notes with short tails over a soft low pulse. No held tones: held tones hum under a voice."""
    beat = 60 / 84
    bars = [(50, 57, 62, 65), (46, 53, 58, 62), (43, 50, 58, 62), (45, 52, 57, 61)]     # D minor, B flat, G minor, A
    L = int(16 * beat * SR)
    y = np.zeros(L + 2 * SR, np.float32)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    t = T(1.1)

    def pluck(m, g):
        f = hz(m)
        w = sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (5.5 + 3.5 * k)) / k ** 1.1 for k in range(1, 7))
        return np.float32(w * g * np.minimum(1, t / .003))

    low = lambda m, g: np.float32(np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * 5) * np.minimum(1, t / .008) * g)
    for b, ch in enumerate(bars):
        for s, (i, g) in enumerate(((0, 1), (2, .5), (3, .7), (1, .5), (2, .8), (3, .5), (1, .6), (2, .4))):
            a = int((b * 4 + s * .5) * beat * SR)
            y[a:a + len(t)] += pluck(ch[i] + 12, g * .5)
        for s in (0, 2):
            a = int((b * 4 + s) * beat * SR)
            y[a:a + len(t)] += low(ch[0] - 12 if ch[0] > 45 else ch[0], .5 if s == 0 else .3)
    y[:2 * SR] += y[L:]
    return norm(np.resize(y[:L], n), .8)


def dhol():
    """A wedding drum beat."""
    m = int(4 * 4 * 60 / 128 * SR)
    y = np.zeros(m + SR, np.float32)
    t = T(.35)
    low = np.sin(2 * np.pi * (70 * t + 26 * (1 - np.exp(-t * 28)) / 28 * 10)) * np.exp(-t * 11)
    hi_ = flt(noise(len(t), 40), 900, 4200) * np.exp(-t * 48) * .8 + np.sin(2 * np.pi * 330 * t) * np.exp(-t * 32) * .4
    st = 60 / 128 / 4
    for b in range(4):
        for s, k, g in ((0, 0, 1), (3, 1, .7), (4, 1, .8), (6, 0, .8), (7, 1, .6), (8, 0, 1), (10, 1, .8), (11, 1, .5), (12, 0, .9), (14, 1, .8), (15, 1, .6)):
            a = int((b * 16 + s) * st * SR)
            y[a:a + len(t)] += (hi_ if k else low) * g
    y[:SR] += y[m:]
    return norm(room(y[:m], .4, .8)[:m], .7)
