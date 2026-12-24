"""Unlimited buffet, 33 second sample. Every person is a jointed puppet. Usage: buffet_sample.py <recordings> <out folder> [frame numbers to look at]"""
import math
import os
import subprocess as sp
import sys
from functools import lru_cache
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import assemble_voice as AV
import puppet as P
import score
import sound as S

W, H, FPS, SR = 1920, 1080, 30, 48000
REC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
A = ROOT / "assets/puppets"
END = 33.2
LINES = [("00_0", .35), ("01_0", 5.55), ("02_1", 9.5), ("03_0", 13.3), ("04_0", 17.6), ("05_0", 20.3), ("06_0", 28.7)]
CUT = [0, 3.45, 5.45, 9.3, 12.9, 17.3, 20.0, 28.1, 31.15, END]


# ---------- voice
def line(n):
    x, _ = sf.read(REC / f"{n}.flac", dtype="float32")
    raw = sp.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-af", AV.EQ, "-f", "f32le", "-"], input=x.tobytes(), capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).copy()
    x[:300] *= np.linspace(0, 1, 300)
    x[-2400:] *= np.linspace(1, 0, 2400)
    return x * .15 / np.sqrt(np.mean(x[np.abs(x) > .02] ** 2))


def voice():
    y = np.zeros(int(END * SR), np.float32)
    for n, t in LINES:
        x = line(n)
        k = int(t * SR)
        y[k:k + len(x)] += x[:len(y) - k]
    return y


VO = voice()
_h = SR // FPS
_e = np.sqrt(np.mean(VO[:len(VO) // _h * _h].reshape(-1, _h) ** 2, 1))
_e = np.clip((_e / np.percentile(_e[_e > .02], 88)), 0, 1.15)
_d = np.sqrt(np.mean(np.diff(VO, prepend=0)[:len(VO) // _h * _h].reshape(-1, _h) ** 2, 1))
_b = np.where(_e > .1, _d / (_e + .05), 0)
_b = np.clip(_b / (np.percentile(_b[_b > 0], 85) + 1e-6), 0, 1)


def lips(t, smile=.5):
    """Mouth follows the sound: loud = open, hissing sounds = wide, round vowels = narrow."""
    i = min(len(_e) - 2, max(1, int(t * FPS)))
    o = .25 * _e[i - 1] + .75 * _e[i]
    return {"open": max(0, o - .1) * .95, "wide": .78 + .34 * _b[i], "smile": smile}


# ---------- pictures
def bg(n, blur=0, dark=1.0):
    a = cv2.imread(str(A / f"{n}.png"))[..., :3]
    a = cv2.resize(a, (1920, 1280), interpolation=cv2.INTER_LANCZOS4)
    a = cv2.addWeighted(a, 1.5, cv2.GaussianBlur(a, (0, 0), 1.6), -.5, 0)
    if blur:
        q = cv2.resize(a, (480, 320), interpolation=cv2.INTER_AREA)
        a = cv2.resize(cv2.GaussianBlur(q, (0, 0), blur / 4), (1920, 1280), interpolation=cv2.INTER_CUBIC)
    a = cv2.convertScaleAbs(a, alpha=dark)
    return P.surf(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]))


BOX = [(19, 81, 401, 219), (454, 147, 404, 153), (934, 29, 194, 312), (1230, 50, 280, 267), (31, 366, 339, 245), (415, 382, 336, 251), (798, 402, 325, 229), (1156, 397, 369, 209), (35, 688, 336, 267),
       (420, 684, 355, 283), (830, 748, 307, 208), (1279, 640, 144, 364)]
FULL, EMPTY, DRINK, SAMOSA, LEG, PURI, CURRY, NOODLE, RICE, PIZZA, SWEET, SPOON = range(12)
_pr = cv2.imread(str(A / "props.png"), -1)
_fr = cv2.GaussianBlur
PROP = [P.surf(P.grow(_pr[y - 4:y + h + 4, x - 4:x + w + 4])) for x, y, w, h in BOX]


def soft(a, s):
    b = cv2.copyMakeBorder(a, 40, 40, 40, 40, cv2.BORDER_CONSTANT)
    al = b[..., 3:] / 255.
    m = _fr((b[..., :3] * al).astype(np.float32), (0, 0), s)
    k = _fr(b[..., 3].astype(np.float32), (0, 0), s)
    return np.dstack([np.clip(m / np.maximum(k[..., None] / 255, 1e-3), 0, 255), k]).astype(np.uint8)


NEAR = {i: P.surf(soft(_pr[BOX[i][1] - 4:BOX[i][1] + BOX[i][3] + 4, BOX[i][0] - 4:BOX[i][0] + BOX[i][2] + 4], 5)) for i in (LEG, SWEET, CURRY, SAMOSA)}
_t = cv2.imread(str(A / "table.png"), -1)[438:760, 60:1476]
TABLE = P.surf(cv2.resize(P.grow(_t, 1), (2300, 640), interpolation=cv2.INTER_CUBIC))
HALL, HALL_B, HALL_D, KIT, KIT_B = bg("hall"), bg("hall", 14), bg("hall", 26, .34), bg("kitchen", 0, 1.15), bg("kitchen", 16, 1.25)
GOLU, OWNER = P.Puppet(str(A / "golu.png"), P.GOLU), P.Puppet(str(A / "owner.png"), P.OWNER)
_y, _x = np.mgrid[0:H, 0:W].astype(np.float32)
_v = np.clip((np.hypot((_x - W / 2) / (W * .62), (_y - H / 2) / (H * .68)) - .55) * 1.05, 0, 1) ** 1.5
VIG = P.surf(np.dstack([np.full((H, W), 16, np.uint8), np.full((H, W), 6, np.uint8), np.full((H, W), 8, np.uint8), (_v * 190).astype(np.uint8)]))
_g = np.clip(1 - np.hypot(*np.mgrid[-1:1:200j, -1:1:200j]), 0, 1) ** 1.6
PUFF = P.surf(np.dstack([np.full((200, 200, 3), 245, np.uint8), (_g * 255).astype(np.uint8)]))
GLOW = P.surf(np.dstack([np.full((200, 200), 90, np.uint8), np.full((200, 200), 190, np.uint8), np.full((200, 200), 255, np.uint8), (_g * 255).astype(np.uint8)]))


def ez(t, a, b):
    u = min(1, max(0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def pop(t, a, d=.32):
    """0 -> overshoot -> 1"""
    u = (t - a) / d
    return 0 if u <= 0 else 1 if u >= 1 else 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2


def mix(a, b, u):
    return a + (b - a) * u


def blink(t, *at):
    return max([max(0, 1 - abs(t - a) / .085) for a in at] + [0])


def back(c, s, cx, cy, z, par=.5, top=-110):
    """Far picture under the camera: it moves less than the people do."""
    zz = 1 + (z - 1) * par
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(zz, zz)
    c.translate(-W / 2 - (cx - W / 2) * par, -H / 2 - (cy - H / 2) * par + top)
    c.set_source_surface(s, 0, 0)
    c.get_source().set_filter(cairo.FILTER_GOOD)
    c.get_source().set_extend(cairo.EXTEND_PAD)
    c.paint()
    c.restore()


def cam(c, cx, cy, z, rot=0):
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.rotate(math.radians(rot))
    c.translate(-cx, -cy)


def prop(c, i, x, y, k=1.0, rot=0, base=False, lib=None):
    if k < .01:
        return
    s = (lib or PROP)[i]
    w, h = s.get_width() / (1 if lib else 2), s.get_height() / (1 if lib else 2)
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(rot))
    c.scale(k, k)
    c.translate(-w / 2, -h if base else -h / 2)
    P.put(c, s, 1 if lib else .5)
    c.restore()


def shadow(c, x, y, w, a=.35):
    c.save()
    c.translate(x, y)
    c.scale(w, w * .13)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, .1, .03, 0, a)
    g.add_color_stop_rgba(.6, .1, .03, 0, a * .7)
    g.add_color_stop_rgba(1, .1, .03, 0, 0)
    c.set_source(g)
    c.arc(0, 0, 1, 0, 7)
    c.fill()
    c.restore()


def steam(c, x, y, t, n=5, k=1.0, a=.22):
    for i in range(n):
        u = (t * .38 + i / n) % 1
        c.save()
        c.translate(x + math.sin(t * 1.3 + i * 2.1) * 14 * k + (i % 3 - 1) * 16 * k, y - u * 170 * k)
        q = (.35 + u * .8) * k
        c.scale(q, q)
        c.translate(-100, -100)
        P.put(c, PUFF, 1, a * math.sin(math.pi * u))
        c.restore()


@lru_cache(None)
def txt(s, size, col="#ffffff", edge="#1a0d08", ew=8, kind="ExtraBold"):
    f = ImageFont.truetype(str(ROOT / f"assets/fonts/Anek-{kind}.ttf"), size, layout_engine=ImageFont.Layout.RAQM)
    b = f.getbbox(s, stroke_width=ew)
    im = Image.new("RGBA", (b[2] - b[0] + 20, b[3] - b[1] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), s, font=f, fill=col, stroke_width=ew, stroke_fill=edge)
    return P.surf(cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA))


def word(c, s, x, y, k=1.0, rot=0, alpha=1.0):
    if k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(rot))
    c.scale(k, k)
    c.translate(-s.get_width() / 2, -s.get_height() / 2)
    P.put(c, s, 1, alpha)
    c.restore()


CAPS = [(.35, 1.9, "₹399..."), (1.95, 3.4, "और खाना UNLIMITED!"), (3.5, 5.35, "Golu सुबह से भूखा बैठा था।"),
        (5.55, 6.6, "पहली plate..."), (6.65, 7.75, "तीसरी plate..."), (7.8, 9.2, "सातवीं plate!"),
        (9.5, 12.75, "“आज तो मैंने पूरा restaurant ही लूट लिया!”", "#ffd84a"),
        (13.3, 15.75, "लेकिन kitchen के अंधेरे में खड़ा मालिक..."), (15.8, 17.2, "मुस्कुरा रहा है।"),
        (17.6, 18.6, "“खाओ बेटा...", "#ff9a7a"), (18.75, 19.9, "“और खाओ।”", "#ff9a7a"),
        (20.3, 23.3, "एक बड़ी buffet company के अपने हिसाब में..."), (23.35, 24.95, "₹100 के bill में से"), (25.0, 26.1, "खाने पर लगते हैं..."), (26.15, 28.0, "सिर्फ़ ₹35!", "#ffd84a"),
        (28.7, 29.75, "तो असल में..."), (29.9, 31.1, "लुटा कौन?", "#ffd84a")]


def caption(c, t):
    for q in CAPS:
        if q[0] <= t < q[1]:
            s = txt(q[2], 62, q[3] if len(q) > 3 else "#ffffff", "#140a06", 9)
            u = min(1, (t - q[0]) / .12)
            word(c, s, W / 2, 1000 + 14 * (1 - u), .92 + .08 * u, 0, u)


# ---------- the seven shots; t is film time
def table(c, y):
    c.save()
    c.translate(-190, y)
    P.put(c, TABLE, 1)
    c.restore()


def shot_walk(c, t):
    z = mix(1.0, 1.10, ez(t, 0, 3.4))
    shake = 9 * math.exp(-(t - 2.42) * 9) * math.sin(t * 90) if t > 2.42 else 0
    cx, cy = mix(930, 1000, ez(t, 0, 3)), 545 + shake
    back(c, HALL, cx, cy, z, 1.0)
    c.save()
    cam(c, cx, cy, z)
    for i in range(6):
        steam(c, 655 + i * 151, 335, t + i * 1.7, 3, .6, .28)
    stop = 1.75
    v = 1 if t < stop else 0
    ph = min(t, stop) * 9.0
    x = mix(-60, 640, min(1, t / stop))
    pose = P.walk(ph, 27)
    s = ez(t, stop, stop + .22)
    joy = ez(t, 2.35, 2.55)
    if s > 0:
        a = P.walk(stop * 9.0, 27)
        for k in ("near", "far"):
            pose[k] = (mix(a[k][0], 6 if k == "near" else -4, s), mix(a[k][1], 6, s))
        wob = math.sin(t * 17) * 8 * joy
        pose["arm_n"] = {"up": mix(a["arm_n"]["up"], 196 + wob, joy) if joy else mix(a["arm_n"]["up"], 20, s), "bend": mix(mix(a["arm_n"]["bend"], 70, s), -22, joy)}
        pose["arm_f"] = {"up": mix(mix(a["arm_f"]["up"], 30, s), 140 - wob, joy), "bend": mix(mix(a["arm_f"]["bend"], 70, s), 34, joy)}
    hop = abs(math.sin((t - 2.35) * 8.2)) * 46 * joy * (1 if t < 3.6 else 0)
    pose.update(lean=3 + 2 * math.sin(ph) * v - 5 * joy, head=-3 * math.sin(ph * 2) * v - 6 * joy, breath=.012 * math.sin(t * 6),
                face={"look": (.85, -.1 + .2 * v), "lid": blink(t, .9, 2.2), "brow": (10 * s + 6 * joy, 0), "pupil": 1 + .15 * joy,
                      "mouth": {"open": mix(.10, .95, max(joy, .45 * s)), "smile": .85, "wide": mix(.9, 1.15, joy)}})
    shadow(c, x + 6, 992, 170 - hop)
    GOLU.draw(c, x, 985 - hop, .60, pose)
    # everything he can eat bursts out of the word
    q = ez(t, 2.42, 2.9)
    if q > 0:
        for i, (it, ang) in enumerate(((LEG, 200), (SAMOSA, 238), (PIZZA, 282), (PURI, 322), (CURRY, 2), (SWEET, 150), (DRINK, 40))):
            r = mix(120, 360 + 30 * (i % 2), q) + 10 * math.sin(t * 4 + i)
            prop(c, it, 1370 + r * 1.22 * math.cos(math.radians(ang)), 500 + r * .82 * math.sin(math.radians(ang)), .52 * pop(t, 2.42 + i * .025), 14 * math.sin(t * 5 + i * 1.3))
    word(c, txt("₹399", 250, "#ffd02e", "#7a1408", 20), 1370, 425 if t < 2.42 else mix(425, 405, q), pop(t, .42) * mix(1, .86, q), -4)
    word(c, txt("UNLIMITED!", 150, "#ffffff", "#c4161c", 20), 1370, 595, mix(2.3, 1, ez(t, 2.36, 2.50)) if t > 2.36 else 0, -4)
    c.restore()


def shot_hungry(c, t):
    u = t - CUT[1]
    z = mix(1.0, 1.10, u / 2)
    back(c, HALL_B, 960, 480, z * 1.35, .8, -40)
    c.save()
    g = math.sin(u * 60) * 5 * (1 if .9 < u < 1.35 else 0)            # the empty belly shakes
    cam(c, 960 + g, 540, z)
    look = mix(-.1, 1, ez(u, .1, 1.0)) if u < 1.2 else mix(1, .3, ez(u, 1.2, 1.7))
    rub = math.sin(u * 9)
    GOLU.draw(c, 800, 1150, 1.25, {"legs": False, "lean": 5 + 2 * math.sin(u * 3), "head": 4 * math.sin(u * 3.2) + 3, "breath": .015 * math.sin(u * 8) + g * .004,
                                   "arm_n": {"hand": (868 + 34 * rub, 330 + 18 * math.cos(u * 9))}, "arm_f": {"hand": (1010 - 26 * rub, 250)},
                                   "face": {"look": (look, .35), "lid": blink(u, .75), "brow": (16, -5), "pupil": 1.25,
                                            "mouth": {"open": .30 + .12 * math.sin(u * 7), "smile": .95, "wide": 1.0}}})
    # a drop of water at the corner of the mouth
    k = GOLU.c
    d = ez(u, .3, 1.8)
    c.save()
    c.translate(800 + 1.25 * (939 - 820), 1150 + 1.25 * (42 - 470) + 60 * d)
    c.scale(1, 1 + d)
    c.move_to(0, -16)
    c.curve_to(12, 4, 10, 18, 0, 18)
    c.curve_to(-10, 18, -12, 4, 0, -16)
    c.set_source_rgba(.75, .92, 1, .9)
    c.fill_preserve()
    c.set_source_rgba(.1, .2, .35, .9)
    c.set_line_width(3)
    c.stroke()
    c.restore()
    for i, it in enumerate((SWEET, LEG, CURRY)):                       # dishes carried past, close to the lens
        x = mix(2250 + i * 620, -500 + i * 620, (u + .1) / 2.5)
        prop(c, it, x, 200 + 34 * math.sin(u * 6 + i) if i % 2 else 930 + 20 * math.sin(u * 6 + i), 1.35, 8 * math.sin(u * 3 + i), lib=NEAR)
    c.restore()


def eat(c, t, item, speed, amp=1.0, t0=0.0):
    """One hand travels plate -> mouth -> plate."""
    ph = ((t - t0) * speed) % 1
    up = ez(ph, .05, .38) - ez(ph, .60, .92)
    hx, hy = mix(985, 925, up), mix(388, 98, up) - 60 * math.sin(math.pi * up) * .4
    gone = .42 < ph < .97
    chew = .5 + .5 * math.sin(t * 26)
    near = ez(ph, .20, .36) * (1 - ez(ph, .42, .50))
    return dict(legs=False, lean=4 + 5 * up, head=6 * up - 4 + 2 * math.sin(t * 13), breath=.010 * math.sin(t * 13),
                arm_n={"hand": (hx, hy), "wrist": 0}, arm_f={"hand": (1040, 330 + 14 * math.sin(t * 8))},
                hold_n=None if gone else (lambda q: prop(q, item, 40, -34, .60, -58 if item == LEG else -20)),
                face={"look": (.55, .75 - .9 * up), "lid": max(blink(t, t0 + .5), .55 * near), "brow": (4 + 8 * near, 0),
                      "mouth": {"open": .95 * near if near > .1 else .16 * chew, "smile": .35, "wide": .95 if near > .1 else .72 + .12 * chew}})


def stack(c, x, y, n, t, falls):
    for i in range(n):
        tf = falls[i] if i < len(falls) else -9
        q = min(1, max(0, (t - tf) / .16))
        if t < tf:
            continue
        yy = y - i * 30 - (1 - q * q) * 420
        sq = 4 * math.sin((t - tf) * 34) * math.exp(-(t - tf) * 9)
        prop(c, EMPTY, x + (5, -7, 3, -4, 8, -6, 2)[i % 7] + sq, yy, .66, (0, 1, -1.5, 1, -1, 2, -1)[i % 7] + sq * .4, base=True)


def shot_eat(c, t):
    u = t - 5.55
    b = 0 if u < 1.10 else 1 if u < 2.22 else 2
    st = (CUT[2], 5.55 + 1.10, 5.55 + 2.22)[b]
    z = (1.0, 1.12, 1.26)[b] + .05 * ez(t, st, st + 1.2) + .05 * math.exp(-(t - st) * 10)
    cx, cy = (960, 900, 940)[b], (560, 550, 585)[b]
    back(c, HALL_B, cx, cy, z * 1.15, .6, -60)
    c.save()
    cam(c, cx, cy, z, (0, -1.2, 1.6)[b])
    item, sp_ = ((LEG, 1.25), (SAMOSA, 1.9), (PIZZA, 2.9))[b]
    p = eat(c, t, item, sp_, t0=st - .12)
    if b == 2:
        p["arm_f"] = {"hand": (1015 - 90 * (.5 + .5 * math.sin(t * 18)), 200 + 180 * (.5 + .5 * math.cos(t * 18)))}
        p["hold_f"] = lambda q: prop(q, PURI, 10, 10, .42, 10)
    GOLU.draw(c, 900, 985, 1.16, p)
    table(c, 880)
    prop(c, FULL, 1130, 950, 1.0, 1.2 * math.sin(t * 26), base=True)
    prop(c, CURRY, 1430, 945, .72, 0, base=True)
    prop(c, DRINK, 1610, 960, .72, 0, base=True)
    steam(c, 1130, 760, t, 4, .7, .25)
    n = (1, 3, 7)[b]
    falls = [(5.5,), (0, 5.55 + 1.12, 5.55 + 1.30), (0, 0, 0, 5.55 + 2.24, 5.55 + 2.38, 5.55 + 2.52, 5.55 + 2.66)][b]
    stack(c, 420, 965, n, t, falls)
    if b:                                                                # crumbs fly
        for i in range(9):
            v = ((t - st) * 1.6 + i * .113) % 1
            a = -2.6 + i * .27
            c.arc(1010 + math.cos(a) * 190 * v, 440 + math.sin(a) * 170 * v + 330 * v * v, 5 + i % 3 * 2, 0, 7)
            c.set_source_rgba(.93, .66 + .02 * i, .25, 1 - v)
            c.fill()
    c.restore()
    s = txt(("PLATE 1", "PLATE 3", "PLATE 7")[b], 120, "#ffd02e", "#7a1408", 16)
    word(c, s, 1560, 170, pop(t, st + .04), 4)


def shot_brag(c, t):
    u = t - CUT[3]
    z = mix(1.06, 1.2, ez(u, 0, 3.6))
    back(c, HALL_B, 900, 480, z * 1.2, .6, -60)
    c.save()
    cam(c, mix(960, 930, u / 3.6), 500, z)
    pat = max(0, math.sin(u * 10))
    m = lips(t, .75)
    if t > 12.6:
        m = {"open": 0, "smile": 1.15, "wide": 1.05}
    fing = ez(u, .9, 1.2) - ez(u, 3.0, 3.3)
    GOLU.draw(c, 900, 985, 1.16, {"legs": False, "lean": -6 - 2 * math.sin(u * 2), "head": -7 + 4 * math.sin(u * 4.4) + 5 * _e[min(len(_e) - 1, int(t * FPS))], "breath": .02 * math.sin(u * 5),
                                  "arm_n": {"hand": (mix(858, 850, pat), mix(318, 345, pat))},
                                  "arm_f": {"up": mix(40, 112, fing), "bend": mix(60, 62 + 14 * math.sin(u * 12), fing)},
                                  "face": {"look": (.2 + .3 * math.sin(u * 1.7), -.05), "lid": max(.22, blink(u, 1.3, 2.6)), "brow": (12 + 6 * math.sin(u * 5), 0), "mouth": m}})
    table(c, 880)
    stack(c, 420, 965, 7, t, [])
    prop(c, EMPTY, 1180, 950, .8, 0, base=True)
    prop(c, DRINK, 1610, 960, .72, 0, base=True)
    c.restore()


def shot_dark(c, t):
    u = t - CUT[4]
    z = mix(1.0, 1.25, ez(u, 0, 4.4))
    back(c, KIT, mix(900, 1010, ez(u, 0, 4.4)), mix(545, 470, ez(u, 0, 4.4)), z, 1.0, -120)
    lit = ez(t, 14.55, 15.45)
    c.save()
    cam(c, mix(900, 1010, ez(u, 0, 4.4)), mix(545, 470, ez(u, 0, 4.4)), z)
    steam(c, 95, 130, t, 5, 1.5, .2)
    steam(c, 330, 190, t + 2, 4, 1.0, .18)
    grin = ez(t, 15.85, 16.35)
    look = (mix(-.7, .9, ez(u, .7, 1.0)), .1)
    pose = {"near": (3, 4), "far": (-4, 4), "lean": 2 + 2 * ez(t, 15.8, 16.4), "head": mix(-4, 6, ez(t, 15.85, 16.3)) + .8 * math.sin(u * 2), "breath": .008 * math.sin(u * 3),
            "arm_n": {"hand": (850 + 6 * math.sin(t * 9) * grin, 300)}, "arm_f": {"hand": (905 - 6 * math.sin(t * 9) * grin, 320)},
            "face": {"look": look, "lid": max(blink(u, .45, 1.45), mix(.12, .42, grin)), "low": .22 * grin, "brow": (mix(0, 15, grin), mix(0, -7, grin)),
                     "mouth": {"open": 0, "smile": mix(-.05, 1.45, grin), "wide": mix(.75, 1.25, grin)}}}
    shadow(c, 1010, 1012, 170, .5 * lit)
    c.push_group()
    OWNER.draw(c, 1010, 1010, .70, pose)
    c.set_operator(cairo.OPERATOR_ATOP)
    g = cairo.LinearGradient(850, 0, 1170, 0)                            # warm light comes from the door on the right
    g.add_color_stop_rgba(0, .03, .03, .10, mix(.94, .62, lit))
    g.add_color_stop_rgba(mix(.98, .55, lit), .04, .03, .09, mix(.93, .22, lit))
    g.add_color_stop_rgba(1, 1, .55, .15, mix(.05, .20, lit))
    c.set_source(g)
    c.paint()
    c.pop_group_to_source()
    c.paint()
    if lit < 1:
        c.push_group()
        OWNER.draw(c, 1010, 1010, .70, {**pose, "eyes_only": 1})
        c.pop_group_to_source()
        c.paint_with_alpha(1 - lit)
    c.restore()
    c.set_source_rgba(.01, .01, .05, .42 * (1 - lit))
    c.rectangle(0, 0, W, H)
    if lit < 1 and False:
        c.fill()
    c.new_path()


def shot_villain(c, t):
    u = t - CUT[5]
    z = mix(1.0, 1.14, ez(u, 0, 2.7))
    back(c, KIT_B, 1180, 470, z * 1.5, .9, -100)
    c.save()
    cam(c, 960, 540, z, -1.2)
    m = lips(t, .8)
    if t > 19.55 or t < 17.6 or 18.4 < t < 18.8:
        m = {"open": 0, "smile": 1.4, "wide": 1.2}
    give = ez(u, .25, .55) - ez(u, 2.0, 2.4)
    c.push_group()
    OWNER.draw(c, 860, 1330, 1.62, {"legs": False, "lean": 3 + 2 * math.sin(u * 1.8), "head": 3 + 3.5 * math.sin(u * 3.1) + 4 * _e[min(len(_e) - 1, int(t * FPS))], "breath": .008 * math.sin(u * 3),
                                    "arm_n": {"hand": (850, 390)},
                                    "arm_f": {"up": mix(30, 74, give), "bend": mix(50, 38 + 16 * math.sin(u * 7), give)},
                                    "face": {"look": (.85, .05), "lid": max(.38, blink(u, 1.25)), "low": .2, "brow": (13 + 5 * math.sin(u * 4), -7), "mouth": m}})
    c.set_operator(cairo.OPERATOR_ATOP)
    g = cairo.LinearGradient(560, 0, 1300, 0)
    g.add_color_stop_rgba(0, .05, .04, .16, .62)
    g.add_color_stop_rgba(.5, .05, .03, .10, .12)
    g.add_color_stop_rgba(1, 1, .55, .15, .20)
    c.set_source(g)
    c.paint()
    c.pop_group_to_source()
    c.paint()
    c.restore()


def note(c, x0, x1, label, hot=0.0):
    """A plain paper bill with a sum on it, from x0 to x1 (of 0..1000), 420 high."""
    c.save()
    c.rectangle(x0, 0, x1 - x0, 420)
    c.clip()
    c.rectangle(0, 0, 1000, 420)
    c.set_source_rgba(*P.hexc("#cfe6b8"))
    c.fill()
    c.rectangle(26, 26, 948, 368)
    c.set_source_rgba(*P.hexc("#5f9a55"))
    c.set_line_width(9)
    c.stroke()
    for k in range(9):
        c.arc(500, 210, 62 + k * 15, 0, 7)
        c.set_source_rgba(.37, .6, .33, .20)
        c.set_line_width(4)
        c.stroke()
    c.restore()
    c.rectangle(x0, 0, x1 - x0, 420)
    c.set_source_rgba(*P.hexc("#1d3a17"))
    c.set_line_width(9)
    c.stroke()
    if label:
        word(c, label, (x0 + x1) / 2, 212, 1)


def shot_money(c, t):
    z = mix(1.0, 1.05, ez(t, 20, 28)) + .05 * math.exp(-max(0, t - 26.35) * 8) * (t > 26.35)
    back(c, HALL_D, 960, 540, z * 1.1, .6, -100)
    c.save()
    cam(c, 960, 540, z)
    for i in range(14):                                                  # slow dust in the light
        a = (t * .06 + i * .137) % 1
        c.save()
        c.translate((i * 397) % 1920, 1000 - a * 1000)
        c.scale(.22, .22)
        P.put(c, GLOW, 1, .35 * math.sin(math.pi * a))
        c.restore()
    cut, land = 25.05, 26.35
    # the owner stands on the left and shows the paper
    pt = ez(t, 23.2, 23.6)
    m = 1.3 if t < land else 1.45
    OWNER.draw(c, 330, 1060, .79, {"near": (4, 4), "far": (-4, 4), "lean": 2 + 1.5 * math.sin(t * 1.6), "head": 2 * math.sin(t * 2.3) + (6 * ez(t, land, land + .3)), "breath": .008 * math.sin(t * 3),
                                   "arm_n": {"hand": (mix(845, 1015, pt), mix(330, 250, pt) + 8 * math.sin(t * 5))}, "arm_f": {"up": mix(35, 82, pt) + 5 * math.sin(t * 5), "bend": 28},
                                   "hold_n": None,
                                   "face": {"look": (.9, mix(.1, -.2, pt)), "lid": max(.28, blink(t, 21.1, 23.0, 24.8, 27.1)), "low": .15, "brow": (6 + 8 * ez(t, land, land + .2), -5),
                                            "mouth": {"open": 0, "smile": m, "wide": 1.15}}})
    # the long restaurant bill rolls down
    k = ez(t, 20.35, 21.3) * (1 - ez(t, 23.15, 23.45))
    if k > 0:
        c.save()
        c.translate(1200, 110)
        c.rotate(math.radians(2 * math.sin(t * 2.2)))
        h = 760 * k
        c.move_to(-250, 0)
        c.line_to(250, 0)
        c.line_to(250, h)
        for i in range(20):
            c.line_to(250 - (i + .5) * 25, h + (16 if i % 2 == 0 else 0))
        c.line_to(-250, h)
        c.close_path()
        c.set_source_rgba(*P.hexc("#fbf5e6"))
        c.fill_preserve()
        c.set_source_rgba(*P.hexc("#2c1a10"))
        c.set_line_width(7)
        c.stroke()
        rows = (("BUFFET BILL", 62), None, (LEG, "1"), (SAMOSA, "2"), (PIZZA, "3"), (SWEET, "4"), (DRINK, "5"))
        word(c, txt("BILL", 92, "#2c1a10", "#fbf5e6", 0), 0, 70, 1 if h > 130 else 0)
        for i, it in enumerate((LEG, SAMOSA, PIZZA, CURRY, SWEET)):
            y = 190 + i * 112
            if h > y + 50:
                q = pop(t, 20.35 + .95 * (y + 50) / 760, .25)
                prop(c, it, -160, y, .30 * q, 0)
                c.move_to(-80, y)
                c.line_to(-80 + 270 * q, y)
                c.set_line_width(16)
                c.set_source_rgba(.75, .68, .58, 1)
                c.stroke()
        c.restore()
        word(c, txt("असली हिसाब?", 84, "#ffd02e", "#7a1408", 14), 1640, 250, pop(t, 21.9), 6)
    # one hundred rupees, cut in two
    if t > 23.3:
        s = mix(1.9, 1, ez(t, 23.32, 23.48))
        c.save()
        c.translate(1230, 470)
        c.scale(s, s)
        c.rotate(math.radians(-2))
        c.translate(-500, -210)
        op = ez(t, cut + .62, cut + 1.05)
        if t < cut + .60:
            note(c, 0, 1000, txt("₹100", 230, "#1d5a22", "#e9f6da", 10))
            q = ez(t, cut, cut + .6)
            if t > cut - .3:
                c.set_dash([26, 18])
                c.move_to(350, -20)
                c.line_to(350, 440)
                c.set_source_rgba(.75, .1, .08, 1)
                c.set_line_width(8)
                c.stroke()
                c.set_dash([])
            if t > cut - .1:                                             # scissors
                c.save()
                c.translate(350, 470 - 500 * q)
                o = 16 + 13 * math.sin(t * 34)
                for sg in (-1, 1):
                    c.save()
                    c.rotate(math.radians(o * sg))
                    c.move_to(-9, 0)
                    c.line_to(0, -170)
                    c.line_to(9, 0)
                    c.close_path()
                    c.set_source_rgba(.86, .89, .93, 1)
                    c.fill_preserve()
                    c.set_source_rgba(.1, .1, .14, 1)
                    c.set_line_width(6)
                    c.stroke()
                    c.arc(-sg * 26, 74, 34, 0, 7)
                    c.set_source_rgba(.80, .13, .11, 1)
                    c.set_line_width(20)
                    c.stroke()
                    c.move_to(0, 0)
                    c.line_to(-sg * 14, 44)
                    c.set_line_width(16)
                    c.stroke()
                    c.restore()
                c.restore()
        else:
            q = ez(t, land - .1, land + .16)
            c.save()                                                     # 35: the food
            c.translate(-70 * op, 30 * op + 4 * math.sin(t * 3))
            c.rotate(math.radians(-3 * op))
            note(c, 0, 350, None)
            word(c, txt("₹35", 170, "#1d5a22", "#e9f6da", 10), 175, 150, pop(t, land - .05))
            word(c, txt("खाना", 88, "#1d5a22", "#e9f6da", 6), 175, 310, pop(t, land + .1))
            c.restore()
            for i, it in enumerate((LEG, SAMOSA, SWEET)):
                prop(c, it, -60 + i * 120, 500 + 8 * math.sin(t * 4 + i), .42 * pop(t, land + .15 + i * .09), 8 * math.sin(t * 3 + i))
            c.save()                                                     # 65: nobody has explained it yet
            c.translate(70 * op, -40 * op + 12 * math.sin(t * 2.6) * op)
            c.translate(675, 210)
            c.rotate(math.radians(4 * op + 1.2 * math.sin(t * 24) * op * ez(t, 27.0, 27.6)))
            gl = ez(t, 26.9, 27.4)
            c.save()
            c.scale(5.2, 3.6)
            c.translate(-100, -100)
            P.put(c, GLOW, 1, .75 * gl)
            c.restore()
            c.translate(-675, -210)
            note(c, 350, 1000, txt("₹65 = ?", 170, "#b3141a", "#fff6df", 12) if t > land + .45 else None)
            c.restore()
        c.restore()
    c.restore()
    if t > 23.6:
        s = txt("Source: कंपनी की earnings call, Q2 FY27 (gross margin 65.5%)", 34, "#f0dfc0", "#140a06", 3, "Medium")
        word(c, s, 1395, 905, 1, 0, .9 * ez(t, 26.6, 27.0))


def shot_who(c, t):
    u = t - CUT[7]
    z = mix(1.02, 1.22, ez(u, 0, 3.05))
    back(c, HALL_B, 1000, 480, z * 1.15, .6, -60)
    c.save()
    cam(c, mix(960, 1040, ez(u, .5, 2.6)), mix(560, 570, ez(u, 0, 3)), z)
    see = ez(u, 1.5, 1.75)
    come = ez(u, .45, 1.5)
    # the owner rises behind the table, facing Golu
    c.save()
    c.push_group()
    ph = min(u, 1.5) * 8
    OWNER.draw(c, mix(2150, 1470, come), 960 + 6 * math.sin(ph * 2) * (1 - come), 1.12,
               {"legs": False, "flip": True, "lean": 5, "head": 4 + 1.5 * math.sin(u * 2.2), "breath": .008 * math.sin(u * 3), "arm_n": {"hand": (850, 300)}, "arm_f": {"hand": (905, 325)},
                "face": {"look": (.95, .1), "lid": max(.34, blink(u, 2.1)), "low": .2 * see, "brow": (mix(4, 15, see), -6), "mouth": {"open": 0, "smile": mix(.8, 1.5, see), "wide": 1.2}}})
    c.set_operator(cairo.OPERATOR_ATOP)
    c.set_source_rgba(.10, .03, .08, .22)
    c.paint()
    c.pop_group_to_source()
    c.paint()
    c.restore()
    gulp = blink(u, 2.35) * .02
    up = .62
    GOLU.draw(c, 760, 985, 1.16, {"legs": False, "lean": mix(6, 1, see), "head": mix(4, -3, see), "breath": .006 * math.sin(u * 3) + gulp,
                                  "arm_n": {"hand": (948 + 2 * math.sin(u * 38) * see, 175)}, "arm_f": {"hand": (1030, 330)},
                                  "hold_n": lambda q: prop(q, LEG, 18, 14, .52, -58),
                                  "face": {"look": (mix(.35, 1, see), mix(.5, -.12, see)), "lid": blink(u, .5, 1.42), "brow": (mix(2, 20, see), mix(0, -8, see)), "pupil": mix(1, .62, see),
                                           "mouth": {"open": mix(.62, .22, see), "smile": mix(.1, -.7, see), "wide": mix(.95, .7, see)}}})
    d = ez(u, 1.8, 2.9)
    if d > 0:                                                            # one drop of sweat
        c.save()
        c.translate(760 + 1.16 * (770 - 820), 985 + 1.16 * (-120 - 470) + 90 * d)
        c.move_to(0, -26)
        c.curve_to(18, 6, 15, 24, 0, 24)
        c.curve_to(-15, 24, -18, 6, 0, -26)
        c.set_source_rgba(.62, .88, 1, .95)
        c.fill_preserve()
        c.set_source_rgba(.08, .2, .36, 1)
        c.set_line_width(4)
        c.stroke()
        c.restore()
    table(c, 880)
    prop(c, FULL, 1010, 950, .9, 0, base=True)
    stack(c, 300, 965, 7, t, [])
    c.restore()


def shot_end(c, t):
    u = t - CUT[8]
    c.set_source_rgb(.035, .02, .03)
    c.paint()
    k = 1 + .5 * math.exp(-u * 13) + .02 * u
    word(c, txt("असल में", 130, "#ffffff", "#000000", 0), W / 2, 320, k)
    word(c, txt("लुटा कौन?", 270, "#ffd02e", "#7a1408", 18), W / 2, 600, k)
    word(c, txt("KISSA FILES", 54, "#e9d9bd", "#000000", 0), W / 2, 850, 1, 0, ez(u, .5, .9))


SHOT = [shot_walk, shot_hungry, shot_eat, shot_brag, shot_dark, shot_villain, shot_money, shot_who, shot_end]


def frame(i):
    t = i / FPS
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s)
    k = max(j for j in range(len(SHOT)) if t >= CUT[j] - 1e-6)
    c.save()
    SHOT[k](c, t)
    c.restore()
    if k != 8:
        P.put(c, VIG, 1)
        caption(c, t)
    e = t - CUT[k]
    if k in (4, 7) and e < .1:                                           # the cut into the dark is a real blackout
        c.set_source_rgba(0, 0, 0, 1 - e / .1)
        c.paint()
    if t > END - .35:
        c.set_source_rgba(0, 0, 0, (t - END + .35) / .35)
        c.paint()
    return np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4)[..., :3]


# ---------- sound
def music(y):
    q = score.Score(END)
    q.playful(.0, 5.3, .235)
    q.playful(5.45, 9.2, .165)
    q.playful(9.5, 12.8, .30)
    q.mute(12.78, 13.0)
    q.hit(12.92, .8)
    q.mystery(13.6, 17.2)
    q.hit(15.85, .55)
    q.sneak(17.4, 20.0, .40)
    q.sneak(20.2, 23.2, .34)
    q.hit(23.4, .7)
    q.chase(23.7, 26.2, .19, .8)
    q.mute(26.22, 26.36)
    q.hit(26.38, 1.0)
    q.chase(26.8, 28.05, .19, .9)
    q.mute(28.05, 31.1)                                                  # nothing plays while he turns round
    q.play("timpani", 38, 29.72, .5)
    q.play("timpani", 38, 30.0, .3)
    q.hit(31.17, 1.15)
    q.shiver(31.3, 33.0)
    return q.done()


FX = [("footstep_concrete_00%d" % (i % 5), .10 + i * .349, .55, -.7 + i * .2) for i in range(5)] + [
    ("cinematic-drum-big", .44, .7, .2), ("whoosh-medium-medium", 2.18, .5, .2), ("cinematic-slam-big", 2.44, .9, .2), ("pop-medium-in", 2.55, .6, .5), ("pop-small-in", 2.68, .6, .6),
    ("swipe-medium-soft", 3.5, .6, .5), ("props-drip", 4.2, .8, 0), ("swipe-medium-soft", 4.4, .5, -.3),
    ("Ceramic Bowl 1", 5.55, .7, -.6), ("pop-medium-in", 5.6, .6, .5), ("swipe-medium-soft", 6.0, .5, .1),
    ("whoosh-medium-medium", 6.5, .5, 0), ("Ceramic Bowl 3", 6.83, .7, -.6), ("Ceramic Bowl 1", 7.01, .7, -.6), ("pop-medium-in", 6.7, .6, .5),
    ("whoosh-medium-medium", 7.62, .5, 0), ("Ceramic Bowl 1", 7.95, .7, -.6), ("Ceramic Bowl 3", 8.09, .7, -.6), ("Ceramic Bowl 1", 8.23, .7, -.6), ("Ceramic Bowl 3", 8.37, .8, -.6), ("pop-medium-in", 7.82, .6, .5),
    ("cinematic-slam-big", 12.92, .9, 0), ("time-clock", 13.0, .5, .3), ("riser-2s-soft", 13.55, .5, 0), ("shimmer-short-bright", 15.95, .45, .1),
    ("whoosh-medium-medium", 17.1, .5, 0), ("paper_02", 20.35, .8, .3), ("props-page-turn", 20.8, .7, .3), ("pop-medium-in", 21.9, .6, .5), ("foley-paper-slide", 23.1, .7, .3), ("Good Thunk 1", 23.44, 1.0, .2),
    ("props-scissors", 25.0, 1.0, .1), ("props-scissors", 25.35, 1.0, .1), ("data-number-land", 26.35, .9, -.1), ("money-coin-drop", 26.55, .7, -.2), ("notification-attention-soft", 26.85, .5, .5),
    ("cinematic-drum-big", 28.12, .8, 0), ("footstep_concrete_001", 28.75, .6, .7), ("footstep_concrete_003", 29.2, .6, .6), ("props-drip", 30.5, .8, -.3), ("cinematic-slam-big", 31.15, 1.1, 0)]


def sound_mix(out):
    import pipeline as PL
    n = int(END * SR)
    v = VO[:n].copy()
    v *= .12 / np.sqrt(np.mean(v[np.abs(v) > .02] ** 2))
    fx = np.zeros((n, 2), np.float32)
    for name, t, g, pan in FX:
        x = S.load(name)
        k = int(t * SR)
        m = min(len(x), n - k)
        r = np.sqrt(np.mean(x[:min(m, SR)] ** 2)) + 1e-4
        g = g * .30 * min(1.6, (.16 / r) ** .55)
        fx[k:k + m, 0] += x[:m] * g * math.cos((pan + 1) * math.pi / 4) * 1.41
        fx[k:k + m, 1] += x[:m] * g * math.sin((pan + 1) * math.pi / 4) * 1.41
    fx *= PL.duck(np.ones(n, np.float32), v, 2.5)[:, None]
    mu = music(v)[:n]
    mu = np.pad(mu, ((0, n - len(mu)), (0, 0))) * .30 * PL.duck(np.ones(n, np.float32), v, 4.0)[:, None]
    mx = v[:, None] + fx + mu
    mx[-int(.3 * SR):] *= np.linspace(1, 0, int(.3 * SR))[:, None]
    db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    on = np.abs(v) > .02
    print("voice %.1f, effects %.1f, music %.1f dB while someone speaks" % (db(v[on]), db(fx[on]), db(mu[on])))
    sf.write(out, mx, SR, subtype="FLOAT")


def render(a, b, dst):
    f = sp.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-g", "30",
                  "-threads", "1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", dst], stdin=sp.PIPE)
    for i in range(a, b):
        f.stdin.write(cv2.cvtColor(frame(i), cv2.COLOR_BGR2RGB).tobytes())
    f.stdin.close()
    f.wait()


if __name__ == "__main__":
    n = int(END * FPS)
    if len(sys.argv) > 3 and sys.argv[3] == "part":
        render(int(sys.argv[4]), int(sys.argv[5]), sys.argv[6])
        sys.exit()
    if len(sys.argv) > 3:
        for t in sys.argv[3].split(","):
            cv2.imwrite(str(OUT / f"f_{float(t):05.2f}.jpg"), frame(int(float(t) * FPS)), [1, 90])
        sys.exit()
    sound_mix(OUT / "mix.wav")
    sp.run([sys.executable, str(ROOT / "master.py"), str(OUT / "mix.wav"), str(OUT / "a.m4a")], check=True)
    jobs = [sp.Popen([sys.executable, *sys.argv[:3], "part", str(a), str(b), str(OUT / f"v{k}.mp4")]) for k, a, b in ((1, 0, n // 2), (2, n // 2, n))]
    if any([j.wait() for j in jobs]):
        sys.exit("a part failed")
    (OUT / "l.txt").write_text("file 'v1.mp4'\nfile 'v2.mp4'\n")
    sp.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(OUT / "l.txt"), "-i", str(OUT / "a.m4a"), "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", str(OUT / "sample.mp4")], check=True)
