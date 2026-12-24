"""The aeroplane story, chapters 2 to 10. Usage: plane_full.py <cut recordings> <out folder> [times to look at | part a b file]"""
import json
import math
import re
import subprocess as sp
import sys
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import actor as AC
import poses as Q
import assemble_voice as AV
import engine as E
import puppet as P
import score
from plane_kit import *                                        # noqa
from plane_cast import *                                       # noqa
from plane_gfx import *                                        # noqa
from plane_gfx import box

REC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(ROOT / "storyboards/motion"))
from plane_words import CAP, WHO, LATE                         # noqa
import word_times as WT

WORDS = json.load(open(REC / "words.json"))
GAP = {10: .9, 13: .4, 14: 1.1, 16: .5, 17: .15, 18: .8, 19: 1.0, 20: .5, 21: .7, 22: 1.1, 23: .5, 24: .8, 25: .5, 26: .30, 27: 1.6, 28: .35, 29: .3, 30: .7, 31: .8, 32: .8, 33: .45, 34: .5, 35: .9, 36: .4, 37: .6, 38: .7, 39: 1.1, 40: .5,
       41: .7, 42: .5, 43: .9, 44: .7, 45: .8, 46: 1.1, 47: .4, 48: .5, 49: .6, 50: .7, 51: .6, 52: .15, 53: .5, 54: .8, 55: .7, 56: 2.0, 57: .6, 58: .8, 59: 1.0, 60: .5, 61: .7, 62: 1.1, 63: .6, 64: 1.6, 65: .6, 66: .8, 67: 3.9, 68: .4, 69: .7, 70: .8}
SLOW = {21, 34, 39, 40, 43, 62, 64, 65, 70, 26}
OUTRO = 9.5


class Story:
    """All lines one after another; at(n, 'words') says when those words are spoken."""

    def __init__(self):
        t, self.caps, self.span, self.map, y = 0.0, {}, {}, {}, []
        for n in sorted(CAP):
            x, _ = sf.read(REC / f"{n:02d}.flac", dtype="float32")
            said = WT.snap(x, WORDS[str(n)])                     # a word after a pause starts where the voice really returns
            for i, v in LATE.get(n, {}).items():
                said[i] = v
            on = np.nonzero(np.abs(x) > .012)[0]
            x = x[max(0, on[0] - 500):on[-1] + 3000]
            rate = "" if WHO[n] != "n" or n in SLOW else "atempo=1.05,"
            raw = sp.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-af", rate + AV.EQ, "-f", "f32le", "-"], input=x.tobytes(), capture_output=True, check=True).stdout
            x = np.frombuffer(raw, np.float32).copy()
            x[:300] *= np.linspace(0, 1, 300)
            x[-2400:] *= np.linspace(1, 0, 2400)
            x *= .15 / np.sqrt(np.mean(x[np.abs(x) > .02] ** 2))
            t += GAP.get(n, .35)
            d, r0, sp_ = len(x) / SR, max(0, on[0] - 500) / SR, 1.05 if rate else 1.0
            w = [max(0, (q - r0) / sp_) for q in said]
            self.map[n] = (t, w)
            i, q = 0, []
            for _, _, s in E.caption_chunks(CAP[n], 0, 1):
                q.append((i, s))
                i += len(s.split())
            assert i == len(w), (n, i, len(w))
            self.caps[n] = [(t + max(0, w[a] - .04), t + (w[q[j + 1][0]] - .04 if j + 1 < len(q) else d + .12), s) for j, (a, s) in enumerate(q)]
            self.span[n] = (t, t + d)
            y.append((t, x))
            t += d
        self.end = t + OUTRO
        self.y = np.zeros(int(self.end * SR) + SR, np.float32)
        for a, x in y:
            k = int(a * SR)
            self.y[k:k + len(x)] += x
        h = SR // FPS
        q = self.y[:len(self.y) // h * h].reshape(-1, h)
        e = np.sqrt(np.mean(q ** 2, 1))
        self.e = np.clip(e / np.percentile(e[e > .02], 88), 0, 1.15)
        d = np.sqrt(np.mean(np.diff(self.y, prepend=0)[:q.size].reshape(-1, h) ** 2, 1))
        b = np.where(self.e > .1, d / (self.e + .05), 0)
        self.b = np.clip(b / (np.percentile(b[b > 0], 85) + 1e-6), 0, 1)

    def at(self, n, s=None):
        t, w = self.map[n]
        return t + w[len((CAP[n][:CAP[n].index(s)] + "x").split()) - 1] if s else t

    def loud(self, t):
        return self.e[min(len(self.e) - 1, max(0, int(t * FPS)))]


VO = Story()
END = VO.end
T = VO.at
SHOTS, FX = [], []


def shot(n, s=None, off=0.0):
    """Marks a function as the picture from the moment these words are said."""
    def deco(f):
        SHOTS.append(((T(n, s) if n is not None else 0) + off, f))
        return f
    return deco


def fx(name, n, s=None, off=0.0, g=.7, pan=0, cut=None):
    FX.append((name, max(0, T(n, s) + off), g, pan) + ((cut,) if cut else ()))


# ---------- places
PL_ = {}
SRC = {**{n: (V3, 1) for n in ("shop", "inside", "auction", "home", "street", "cabin", "rest", "window", "under26", "fork", "canteen", "dawn")}}


def pic(n, blur=0, k=1.0):
    q = (n, blur, k)
    if q not in PL_:
        if len(PL_) > 7:
            PL_.pop(next(iter(PL_)))
        if n in SRC:
            PL_[q] = (place(n, blur, k), 1.25)
        else:                                                    # night and dawn views of the evening plates: "jam@n"
            b, _, m = n.partition("@")
            PL_[q] = (plate(b, blur=blur, dark={"n": .92, "h": .45, "": 0}[m]), 1.5)
    return PL_[q]


def loc(c, n, cx, cy, z, draw=None, rot=0, blur=0, k=1.0):
    s, f = pic(n, blur, k)
    z = max(z, 1.012)
    cx, cy = min(max(cx, 960 / z), 1910 - 960 / z), min(max(cy, 540 / z), 1073 - 540 / z)
    c.save(); cam(c, cx, cy, z, rot)
    c.set_source_rgb(0, 0, 0)
    c.save(); c.scale(1 / f, 1 / f); c.set_source_surface(s, 0, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); c.restore()
    if draw:
        draw()
    c.restore()


def bridge(c, t, cx, cy, z, x=-330, sky=None, right=False, img=None, low=0.0, moving=False, shake=0, draw=None, front=None, quake_=0, bgx=None, broken=True):
    s = {"n": ROAD_N, "h": ROAD_H, None: ROAD_N, "d": ROAD_L}[sky]
    evening(c, cx if bgx is None else bgx, max(z, 1.02), 20, .8 if bgx is None else .3, s)
    qx, qy = quake_ * math.sin(t * 91), quake_ * math.cos(t * 77)
    c.save(); cam(c, cx + qx, cy + qy, z)
    if draw:
        draw()
    bridge_(c, x, t, moving, shake, 0, img, low, right, (.05, .04, .18, .16) if sky in (None, "n") else (.12, .06, .10, .08))
    if not right and broken:
        crack(c, [(930, 682), (914, 656), (934, 632), (912, 606), (930, 580)], 1, 6)
        crack(c, [(934, 632), (970, 622), (984, 598), (1030, 590)], 1, 4)
    if front:
        front()
    c.restore()


# ---------- people
SETH, GOLU, COP = AC.Actor(str(V2 / "seth.png"), AC.SETH), AC.Actor(str(V2 / "golu.png"), AC.GOLU), AC.Actor(str(V2 / "cop.png"), AC.COP)
MUK, SAV = AC.Actor(str(V3 / "mukesh.png"), MUKESH), Lady(str(V3 / "savitri.png"), SAVITRI)
DAY, NIGHT_, WARM, MEM, DAWN = (1, .9, .7, .05), (.05, .06, .24, .24), (.30, .13, .02, .10), (.45, .26, .08, .30), (.95, .45, .20, .10)
SEED = {id(SETH): 6, id(GOLU): 1, id(COP): 4, id(MUK): 2, id(SAV): 3}


def talk(n, t, s=-.2):
    a, b = VO.span[n]
    if not a <= t <= b + .05:
        return {"open": 0, "smile": s}
    i = min(len(VO.e) - 2, max(1, int(t * FPS)))
    o = .25 * VO.e[i - 1] + .75 * VO.e[i]
    return {"open": min(1, max(0, o - .1) * 1.1), "wide": .78 + .34 * VO.b[i], "smile": s}


def act(c, who, x, y, k, t, col=NIGHT_, look=(.4, 0), brow=(0, -4), lid=.06, say=None, smile=-.15, wide=1.0, tears=0, sweat=0, mouth=None, glad=False, bl=0.0, still=1.0, sh=.4, **p):
    """An actor with a living face. say = the line this person speaks."""
    sd = SEED[id(who)]
    b = blink((t * 1 + sd * .7) % 3.7, 1.1, 1.32 if sd % 2 else 1.1) if not bl else blink(t, bl)
    L = life(t, sd, still)
    o = VO.loud(t) if say else 0
    f = {"look": look, "brow": (brow[0] + 4 * o, brow[1]), "lid": max(lid, b), "wide": wide, "mouth": mouth if mouth is not None else (talk(say, t, smile) if say else {"open": 0, "smile": smile}), "tears": tears, "sweat": sweat, "t": t, "glad": glad}
    q = {**L, **p, "face": f}
    q["head"] = p.get("head", 0) + L["head"] + 2.2 * o * math.sin(t * 7)
    q["lean"] = p.get("lean", 0) + L["lean"]
    if p.get("legs", True) and sh:
        shadow(c, x + 10 * k, y - 6, 345 * k, sh)
    tint(c, lambda: who.draw(c, x, y, k, q), col)


def mob(c, items, col=NIGHT_):
    tint(c, items, col)


def walk_in(x0, x1, t0, t1, t, k, A_=26.0):
    return run(x0, x1, t0, t1, t, k, A_)


def cap_card(c, s, u, d, x=960, y=170, size=74, fill=(.10, .07, .06)):
    """Place and time in the corner of a new chapter."""
    a = min(1, u / .3) * min(1, max(0, (d - u) / .3))
    chip(c, s, x, y - 20 * (1 - min(1, u / .3)), 1, fill, size, "#ffe9b0", 0, a)


def torch(c, x, y, k, t):
    fig(c, DRIVER, x, y, k, t, 1)


def flash(c, u, a=.8, w=.10):
    if 0 <= u < w:
        c.set_source_rgba(1, .97, .9, a * (1 - u / w)); c.paint()


for _f in ("plane_ch2.py", "plane_ch5.py", "plane_ch8.py"):
    exec(compile((ROOT / "storyboards/motion" / _f).read_text(), _f, "exec"))

SHOTS.sort(key=lambda q: q[0])
CUTS = [s for s, _ in SHOTS] + [END]
COL = {"n": "#ffffff", "s": "#ffb59a", "g": "#ffe27a", "w": "#ffc4dd", "m": "#a9dcff", "i": "#ffd0a0"}
LOGO = txt("KISSA FILES", 34, "#ffffff", "#140a06", 5)
CAPS = [(a, b, w, COL[WHO[n]]) for n, q in VO.caps.items() for a, b, w in q]


def frame(i):
    t = i / FPS
    a = np.zeros((H, W, 4), np.uint8)
    s = cairo.ImageSurface.create_for_data(memoryview(a).cast('B'), cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s)
    k = max([j for j in range(len(SHOTS)) if t >= CUTS[j] - 1e-6] or [0])
    c.save(); SHOTS[k][1](c, t, max(0, t - CUTS[k]), CUTS[k + 1] - CUTS[k]); c.restore()
    P.put(c, VIG, 1, .5)
    if t < T(70) + 6.6:
        word(c, LOGO, W - 40 - LOGO.get_width() / 2, 58, 1, 0, .75)
    for g0, g1, w, col in CAPS:
        if g0 <= t < g1:
            u = min(1, (t - g0) / .12)
            word(c, txt(w, 60, col, "#120805", 9), W / 2, 1000 + 12 * (1 - u), .94 + .06 * u, 0, u)
    s.flush()
    return a[..., :3]


if __name__ == "__main__":
    if sys.argv[3:4] == ["list"]:
        for (s, f), e in zip(SHOTS, CUTS[1:]):
            print(f"{s:7.2f} {e - s:5.2f} {f.__name__}")
        print("shots", len(SHOTS), "end", round(END, 2))
    else:
        film(frame, OUT, END, mix_film)
