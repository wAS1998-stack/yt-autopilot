"""The plane's opening told in many full scenes, about 43 seconds. Usage: plane_story.py <recordings> <out folder> [times to look at]"""
import json
import math
import sys
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import puppet as P
import score
from living import View
from stage import *                                            # noqa

REC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
F = ROOT / "assets/film/plane2"
ALL = [s["narration"] for s in json.load(open(ROOT / "storyboards/09-plane-open.json"))["scenes"]]
START = [.45, 6.30, 9.00, 12.65, 17.55, 21.10, 26.70, 30.85, 35.30, 39.75]
LINES = list(zip(["00_2", "01_2"] + [f"0{i}_0" for i in range(2, 10)], START))
END, OFF = 43.8, 42.95
VO = Voice(REC, LINES, ALL, END)
w_ = lambda n, k: VO.caps[n][k][0]                             # the second a spoken group of words begins
COL = {3: "#ffe27a", 4: "#ffb59a", 6: "#ffe27a"}
CRACK = [(1000, 128), (978, 112), (962, 118), (940, 98), (926, 103), (902, 80), (886, 86), (858, 60), (846, 64), (822, 40)]
CR2 = [(940, 98), (930, 78), (934, 62), (918, 42), (920, 24)]
SPK = ("spark", 1.0, .455, .195, 1.0)
A1_WARP = [("slide", .50, .56, .10, .004, .010, 1.9), ("slide", .60, .66, .07, .003, .012, 1.4), ("slide", .75, .60, .05, .002, .010, 1.7), ("slide", .86, .62, .08, .003, .006, 2.3), ("breathe", .22, .80, .22, .02)]
A1_LAMP = [("flick", .055, .545, .10, .35), ("flick", .125, .56, .08, .3)]
SETH1 = [("blink", 300, 454, 468, 14), ("blink", 342, 455, 467, 10)]
GOLU1 = [("talk", 659, 549, 12, 34, -.12, 7, -7), ("blink", 628, 494, 509, 14, 13.5), ("blink", 660, 485, 499, 8, 13.5)]
b_ = lambda acts, *t: [(*a, *t) for a in acts]

SH = [                                                         # (start, picture, path, options)
    (0, "g9_8", [(0, 600, 230, 700), (1.5, 610, 215, 580)], dict(gamma=.80, fx=[SPK, ("glow", .455, .19, .5, .7, (60, 150, 255))])),
    (1.45, "g9_8", [(1.45, 633, 372, 1010), (3.2, 633, 360, 1190)], dict(gamma=.74, punch=-.10, fx=[SPK, ("glow", .455, .19, .6, .6, (60, 150, 255))],
                                                                       warps=[("slide", .12, .62, .16, .005, .004, .62), ("slide", .36, .80, .10, .004, .005, .5), ("slide", .87, .60, .18, .005, .004, .7)])),
    (w_(0, 2) - .05, "a2", [(3.1, 800, 430, 1330), (5.3, 830, 560, 860)], dict(par=90, warps=[("slide", .845, .33, .16, .003, .005, 2.6), ("slide", .60, .74, .07, .006, .002, 2.2)], acts=[("blink", 1348, 236, 250, 14, 4.2)])),
    (w_(0, 3) - .1, "a1", [(5.2, 370, 500, 700), (6.2, 345, 480, 560)], dict(punch=.12, acts=b_(SETH1, 5.95), warps=[("slide", .20, .50, .16, .003, .004, .8)], fx=A1_LAMP, seed=2)),
    (6.20, "a1", [(6.2, 1290, 200, 640), (8.9, 1010, 185, 640)], dict(par=40, acts=[("line", CRACK, 6.9, 1.5, 3.0)])),
    (8.90, "a1", [(8.9, 640, 320, 560), (w_(2, 1), 1010, 300, 640)], dict(par=30, fx=[], warps=[])),
    (w_(2, 1), "a1", [(w_(2, 1), 960, 420, 1080), (w_(2, 1) + .45, 770, 432, 1480), (12.6, 768, 432, 1400)], dict(par=70, warps=A1_WARP + [("rot", .575, .505, .09, .47, .64, 2.0, 1.1)], acts=GOLU1[1:] + b_(SETH1, 11.7) + [("line", CRACK, -9, 1, 3.0)], fx=A1_LAMP)),
    (12.55, "a1", [(12.5, 700, 610, 760), (14.8, 690, 580, 620)], dict(punch=.08, par=80, acts=GOLU1 + b_(SETH1, 13.1), warps=[("slide", .425, .60, .16, .004, .006, 1.0), ("rot", .53, .52, .10, .47, .64, 2.2, .9)], fx=A1_LAMP)),
    (w_(3, 3) - .05, "g4_2", [(14.7, 860, 560, 1700), (17.4, 1240, 470, 1150)], dict(gamma=.80, punch=.10, par=120, acts=[], fx=[("flick", .772, .075, .55, 1.0), ("flick", .155, .24, .3, .7)],
                                                                                  warps=[("rot", .12, .38, .09, .115, .54, 5, .55), ("rot", .39, .36, .10, .345, .55, 5, .62), ("slide", .71, .75, .10, .004, .010, .42), ("slide", .92, .75, .11, .004, .010, .47), ("slide", .04, .72, .10, .004, .010, .40), ("rot", .62, .35, .55, .50, .75, .7, 2.4)])),
    (17.42, "g4_1", [(17.4, 640, 470, 1260), (w_(4, 1), 520, 420, 980)], dict(gamma=.78, par=110, acts=[("talk", 452, 433, 17, 58, -.20, 9, 0), ("blink", 400, 352, 374, 18, 18.3), ("blink", 443, 353, 369, 9, 18.3), ("blink", 883, 532, 552, 16, 18.9), ("blink", 926, 526, 546, 9, 18.9)],
                                                                            warps=[("slide", .49, .66, .12, .002, .008, .8), ("breathe", .15, .75, .25, .02)], fx=[("glow", .036, .15, .2, .5)])),
    (w_(4, 1) - .04, "g4_1", [(19.3, 420, 400, 700), (21, 410, 395, 580)], dict(gamma=.78, par=60, acts=[("talk", 452, 433, 17, 58, -.20, 10, 0), ("blink", 400, 352, 374, 18, 20.95), ("blink", 443, 353, 369, 9, 20.95)], warps=[("rot", .19, .33, .22, .16, .50, 1.0, 1.7)])),
    (21.0, "a4", [(21, 860, 418, 1370), (w_(5, 1), 960, 350, 1100)], dict(par=110, acts=[("blink", 757, 278, 292, 12, 22.2)], warps=[("rot", .62, .33, .10, .78, .38, 2.5, .8), ("slide", .505, .50, .09, .002, .010, .7)], fx=[("flick", .285, .575, .2, .5, (40, 40, 255)), ("flick", .69, .53, .12, .5, (40, 40, 255)), ("flick", .032, .20, .2, .4)])),
    (w_(5, 1) - .05, "a4", [(23.6, 1150, 275, 800), (24.3, 1170, 250, 700)], dict(punch=.10, warps=[("rot", .80, .55, .10, .87, .52, 3, .5)], acts=[("blink", 1206, 226, 240, 13, 24.6)], fx=[("flick", .69, .53, .12, .5, (40, 40, 255))])),
    (w_(5, 2) + .02, "a1", [(24.2, 1040, 200, 700), (26.6, 960, 175, 560)], dict(par=30, acts=[("line", CRACK, -9, 1, 3.0), ("line", CR2, w_(5, 3) - .1, .9, 2.4), ("line", [(858, 60), (838, 82), (812, 78), (790, 92)], w_(5, 3) + .3, .8, 2.2)])),
    (26.6, "g4_3", [(26.6, 1290, 395, 1010), (28.6, 1280, 385, 800)], dict(gamma=.72, par=70, seed=2, acts=[("talk", 1222, 507, 30, 78, .14, 20, 0), ("blink", 1190, 354, 378, 22, 27.6), ("blink", 1310, 386, 414, 32, 27.6)], warps=[("rot", .68, .36, .30, .68, .62, 1.0, 1.3)])),
    (w_(6, 2) - .04, "g9_2", [(28.4, 300, 300, 760), (29.6, 633, 352, 1200)], dict(gamma=.76, punch=.12, warps=[("rot", .16, .17, .16, .13, .50, 4, .9), ("slide", .57, .62, .12, .002, .008, .34), ("slide", .87, .62, .14, .002, .008, .38), ("slide", .37, .62, .07, .002, .008, .3), ("rot", .70, .24, .08, .74, .33, 7, .6)])),
    (29.62, "g9_5", [(29.6, 633, 330, 1220), (30.2, 560, 290, 940)], dict(punch=.10, warps=[("slide", .45, .42, .45, .000, .006, 1.3), ("rot", .73, .60, .08, .80, .66, 4, .7)])),
    (30.18, "g9_6", [(30.2, 633, 420, 1220), (30.8, 560, 380, 980)], dict(punch=.10, warps=[("slide", .15, .72, .08, .003, .012, .3), ("slide", .26, .74, .07, .003, .012, .27), ("slide", .46, .74, .08, .003, .012, .31), ("slide", .60, .72, .07, .003, .012, .28)])),
    (30.78, "g4_3", [(30.8, 730, 420, 1180), (w_(7, 1) + .3, 700, 400, 960), (w_(7, 2) - .1, 830, 780, 860), (35.3, 835, 800, 640)], dict(gamma=.72, par=50, acts=[("blink", 690, 294, 318, 34, 31.7), ("blink", 820, 312, 336, 26, 31.7)], warps=[("rot", .38, .82, .26, .20, 1.0, 1.0, 2.6), ("breathe", .3, .75, .3, .015)])),
    (35.22, "g4_4", [(35.2, 850, 320, 1130), (36.55, 930, 300, 960), (36.8, 1010, 300, 640), (37.5, 1010, 300, 600)], dict(gamma=.72, par=60, acts=[("blink", 998, 257, 279, 18, 36.45), ("blink", 1080, 259, 281, 18, 36.45), ("blink", 600, 190, 205, 20, 35.9)], warps=[("rot", .53, .28, .24, .53, .55, .8, .45)])),
    (w_(8, 1) - .02, "phone", None, {}),
    (39.62, "g4_3", [(39.6, 720, 350, 760), (w_(9, 1), 710, 340, 620)], dict(gamma=.72, par=50, acts=[("blink", 690, 294, 318, 34, 40.7), ("blink", 820, 312, 336, 26, 40.7)], warps=[("rot", .37, .32, .32, .30, .62, .9, 2.0)])),
    (w_(9, 1) - .05, "g4_3", [(41.5, 835, 805, 760), (43, 835, 800, 560)], dict(gamma=.72, par=40, warps=[("rot", .42, .75, .25, .20, 1.0, .8, 1.1)])),
]
CUTS = [s[0] for s in SH]
HIT = [.62, 1.45, w_(0, 3), 7.5, w_(2, 1) + .05, w_(3, 3) + .1, w_(5, 3)]
quake = lambda t: tuple(sum(14 * math.exp(-(t - h) * 7) for h in HIT if t >= h) * f(t * k) for f, k in ((math.sin, 91), (math.cos, 77)))
_made = {}


def view(k):
    if k not in _made:
        for j in [j for j in _made if j < k - 1]:
            del _made[j]
        _, png, path, o = SH[k]
        _made[k] = View(F / f"{png}.png", path, **o)
        _made[k].shake = quake
    return _made[k]


# ---------- the phone falls
_b = cv2.imread(str(F / "g4_4.png"))[846:1060, 1548:1914]
ROAD = cv2.LUT(cv2.resize(cv2.GaussianBlur(_b, (0, 0), 1.6), (W + 80, H + 80), interpolation=cv2.INTER_CUBIC), np.uint8(255 * (np.arange(256) / 255.) ** .85))
LAND = w_(8, 2) + .30


def phone(c, k, sq, rot, broken):
    c.save()
    c.rotate(rot)
    c.scale(k, k * sq)
    def rr(w, h, r):
        c.new_sub_path()
        for x, y, a in ((w - r, -h + r, -90), (w - r, h - r, 0), (-w + r, h - r, 90), (-w + r, -h + r, 180)):
            c.arc(x, y, r, math.radians(a), math.radians(a + 90))
        c.close_path()
    c.translate(0, 12)
    rr(128, 252, 30); c.set_source_rgb(.09, .08, .10); c.fill()
    c.translate(0, -12)
    rr(128, 252, 30); c.set_source_rgb(.20, .20, .24); c.fill_preserve(); c.set_line_width(9); c.set_source_rgb(.05, .03, .04); c.stroke()
    rr(112, 234, 20)
    g = cairo.LinearGradient(-112, -234, 112, 234)
    g.add_color_stop_rgb(0, .30, .62, .86); g.add_color_stop_rgb(1, .10, .22, .46)
    c.set_source(g); c.fill()
    c.arc(0, -90, 46, 0, 7); c.set_source_rgba(1, 1, 1, .85); c.fill()                   # a ringing call
    c.arc(0, -102, 17, 0, 7); c.set_source_rgb(.25, .45, .70); c.fill()
    c.arc(0, -52, 30, math.pi, 0); c.fill()
    for x, col in ((-52, (.88, .22, .20)), (52, (.22, .72, .34))):
        c.arc(x, 150, 27, 0, 7); c.set_source_rgb(*col); c.fill()
    c.move_to(-112, -120); c.line_to(20, -234); c.line_to(80, -234); c.line_to(-112, -50); c.close_path(); c.set_source_rgba(1, 1, 1, .13); c.fill()
    if broken:
        r = np.random.default_rng(3)
        rr(112, 234, 20); c.clip()
        for i in range(13):
            a, x, y = i * 2 * math.pi / 13 + r.random() * .3, 40, 60
            c.move_to(x, y)
            for j in range(5):
                a += (r.random() - .5) * .7
                x, y = x + math.cos(a) * 62, y + math.sin(a) * 62
                c.line_to(x, y)
            c.set_source_rgba(1, 1, 1, .9); c.set_line_width(2.6); c.stroke()
        for q in (26, 64, 118):
            c.new_path()
            for j in range(12):
                a = j * 2 * math.pi / 11
                c.line_to(40 + math.cos(a) * q * (.8 + .4 * r.random()), 60 + math.sin(a) * q * (.8 + .4 * r.random()))
            c.set_source_rgba(1, 1, 1, .7); c.set_line_width(2); c.stroke()
    c.restore()


def shot_phone(t):
    t0 = CUTS[20]
    u = min(1, (t - t0) / (LAND - t0))
    v = t - LAND
    sh = 26 * math.exp(-max(0, v) * 7) if v > 0 else 0
    x, y = int(40 + sh * math.sin(t * 90)), int(40 + sh * math.cos(t * 81))
    a = np.dstack([ROAD[y:y + H, x:x + W], np.full((H, W), 255, np.uint8)]).copy()
    s = cairo.ImageSurface.create_for_data(memoryview(a).cast('B'), cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s)
    X, Y = 960, 610
    if v < 0:                                                  # slow at first, then fast
        e = u * u
        shadow(c, X, Y + 60, 150 + 260 * u, .55 * u)
        c.translate(X + 160 * (1 - e), mix(-60, Y, e))
        phone(c, mix(1.75, 1.12, e), .35 + .65 * abs(math.cos(u * 7.2)), mix(-1.2, .42, e) + .5 * math.sin(u * 6), False)
    else:
        for i in range(4):
            q = v * 1.5 - i * .16
            if 0 < q < 1.3:
                c.save(); c.translate(X, Y + 30); c.scale(1, .42); c.arc(0, 0, 250 + 620 * q, 0, 7); c.restore()
                c.set_source_rgba(1, .90, .72, .5 * (1 - q / 1.3)); c.set_line_width(7 * (1.2 - q * .7)); c.stroke()
        hop = 70 * abs(math.sin(v * 9)) * math.exp(-v * 7)
        shadow(c, X, Y + 90, 400, .6)
        c.save(); c.translate(X, Y - hop); phone(c, 1.12 + .05 * ez(v, 0, 1.4), .80, .42 + .05 * math.exp(-v * 5), True); c.restore()
        for i in range(46):                                    # splash
            an, sp_ = math.pi * (1 + i / 45), 520 + (i * 173) % 700
            px, py = X + math.cos(an) * sp_ * v * 1.25, Y + 40 + math.sin(an) * sp_ * v * .95 + 1500 * v * v
            r = (4 + i % 7) * max(0, 1 - v * 1.5)
            if r > .3:
                c.arc(px, py, r, 0, 7); c.set_source_rgba(.95, .93, .90, .9); c.fill()
    for i in range(26):                                        # rain drops ring on the wet road
        q = (t * 1.7 + i * .371) % 1
        j = int(t * 1.7 + i * .371)
        px, py = (i * 397 + j * 211) % W, 80 + (i * 263 + j * 137) % (H - 120)
        c.save(); c.translate(px, py); c.scale(1, .42); c.arc(0, 0, 6 + 44 * q, 0, 7); c.restore()
        c.set_source_rgba(1, .95, .88, .38 * (1 - q)); c.set_line_width(2.5); c.stroke()
    s.flush()
    return a


LOGO = txt("KISSA FILES", 34, "#ffffff", "#140a06", 5)
NOTE = txt("सच्ची घटना से प्रेरित  •  किरदार काल्पनिक", 34, "#ffffff", "#140a06", 5)
CAP = lambda s, col: txt(s, 60, col, "#120805", 9)


def tag(c, s, x, y, k, rot=-3):
    if k <= .01:
        return
    q = txt(s, 74, "#ffffff", "#7a1010", 2)
    w, h = q.get_width() + 60, q.get_height() + 34
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    c.rectangle(-w / 2 + 7, -h / 2 + 9, w, h); c.set_source_rgba(0, 0, 0, .35); c.fill()
    c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(.76, .10, .10); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke()
    c.restore()
    word(c, q, x, y, k, rot)


def frame(i):
    t = i / FPS
    if t >= OFF:
        return np.zeros((H, W, 3), np.uint8)
    k = max(j for j in range(len(CUTS)) if t >= CUTS[j] - 1e-6)
    name = SH[k][1]
    if name == "phone":
        a = shot_phone(t)
    else:
        talking = k in (7, 9, 10, 14)
        V = view(k)
        f = V.frame(t, min(1, VO.lips(t)["open"] * 1.1) if talking else 0)
        a = np.dstack([f, np.full((H, W), 255, np.uint8)]).copy()
    s = cairo.ImageSurface.create_for_data(memoryview(a).cast('B'), cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s)
    if k in (4, 5, 6, 13):                                     # the bridge crumbles
        x, y, z = V.at(990, 150, t)
        kk = {4: 1.5, 5: 1.4, 6: .7, 13: 1.8}[k]
        dustfall(c, x, y - 10, t, kk, 12, 330 * kk, .20)
        rubble(c, x, y, t, kk, 16, 300 * kk, 1300 if k != 6 else V.at(0, 560, t)[1], .6)
        for h in HIT:
            if 0 < t - h < 1.3:
                rubble(c, x, y - 8, t - h, kk * 1.3, 22, 300 * kk, 1300 if k != 6 else V.at(0, 560, t)[1], .78, int(h * 100))
    if k in (0, 1):
        x, y, z = V.at(560, 150, t)
        rubble(c, x, y, t, 1.1, 12, 380, 1300 if k == 0 else V.at(0, 560, t)[1], .6)
    P.put(c, VIG, 1, .55)
    if k == 2:
        q = pop(t, w_(0, 2) + .55)
        tag(c, "₹75,00,000", 1500, 250, q)
    if t < 3.1:
        word(c, NOTE, 40 + NOTE.get_width() / 2, 58, 1, 0, .85 * ez(t, .1, .4) * (1 - ez(t, 2.7, 3.1)))
    word(c, LOGO, W - 40 - LOGO.get_width() / 2, 58, 1, 0, .75)
    for n, q in enumerate(VO.caps):
        for g0, g1, sent in q:
            if g0 <= t < g1:
                u = min(1, (t - g0) / .12)
                word(c, CAP(sent, COL.get(n, "#ffffff")), W / 2, 990 + 12 * (1 - u), .94 + .06 * u, 0, u)
    if k == len(CUTS) - 1:
        c.set_source_rgba(0, 0, 0, .8 * ez(t, w_(9, 1) + .7, OFF)); c.paint()
    s.flush()
    return a[..., :3]


FX = [("creak1", .02, 1.1, 0), ("metal_spring_01", HIT[0], .8, .1), ("impact-heavy-hard", HIT[0], .8, 0), ("creak2", 1.35, 1.2, 0), ("boom-hit-medium", 1.45, .9, 0), ("whoosh-medium-medium", CUTS[2] - .15, .4, 0), ("foley-paper-slide", 3.6, .8, 0),
      ("money-register", w_(0, 2) + .5, .7, .2), ("cinematic-slam-big", CUTS[3], .9, 0), ("bass-sub-drop-medium", 6.2, .7, 0), ("creak3", 6.8, 1.0, .2), ("boom-hit-medium", 7.5, .8, 0), ("metal_falling_01", 7.6, .4, .2),
      ("reverse-whoosh-medium-strong", w_(2, 1) - .75, .8, 0), ("cinematic-slam-big", w_(2, 1) + .03, 1.25, 0), ("whoosh-medium-medium", 12.45, .4, 0), ("creak2", w_(3, 3) - .1, 1.1, 0), ("impact-heavy-hard", w_(3, 3) + .1, .8, .3),
      ("metal_hit_03", w_(3, 4) + .3, .7, .4), ("bass-sub-drop-medium", 17.4, .7, 0), ("heartbeat", 17.6, .8, 0, 3.2), ("time-clock", 21.1, .7, 0, 2.4), ("whoosh-fast-medium", CUTS[12] - .1, .5, 0), ("creak1", w_(5, 2), 1.2, 0),
      ("riser-2s-strong", w_(5, 3) - 1.3, .4, 0, 1.3), ("boom-hit-strong", w_(5, 3), .9, 0), ("metal_falling_02", w_(5, 3) + .15, .5, .2), ("whoosh-medium-hard", CUTS[15] - .12, .6, 0), ("hammer_01", CUTS[15] + .25, .8, .3), ("whoosh-fast-medium", CUTS[16] - .08, .5, -.2),
      ("chain_01", CUTS[16] + .05, .6, 0), ("whoosh-fast-medium", CUTS[17] - .08, .5, .2), ("bass-sub-drop-medium", CUTS[18], .6, 0), ("foley-fabric-slide", w_(7, 1) + .2, .8, 0), ("foley-paper-slide", w_(7, 2) - .1, .9, 0), ("shimmer-medium-soft", w_(7, 2), .4, 0),
      ("reverse-whoosh-medium-strong", 35.95, .6, 0), ("boom-hit-strong", 36.72, 1.0, 0), ("whoosh-slow-medium", CUTS[20], .7, 0), ("impact-heavy-hard", LAND, .9, 0), ("splash_02", LAND, .9, 0), ("heartbeat", 39.7, .9, 0, 2.6), ("cinematic-slam-big", OFF - .03, 1.3, 0)]


def mix_film(out):
    q = score.Score(END)
    low = lambda a, b, n=26, g=.42: [q.play("contrabass", n + (0, 1)[j % 2], a + j * 1.45, g, dur=1.6) for j in range(int((b - a) / 1.45))]
    q.chase(.1, 5.1, .17, .8)
    q.mute(5.15, 5.45)
    low(5.5, 8.9, 26, .5)
    q.chase(8.9, w_(2, 1) - .12, .17, .8)
    q.mute(w_(2, 1) - .12, w_(2, 1) + .03)
    q.hit(w_(2, 1) + .05, 1.2)
    q.chase(12.5, 17.3, .155, 1.2)
    q.mute(17.32, 17.55)
    low(17.6, 21, 26, .4)
    for n, t in ((62, 17.9), (65, 19.0), (61, 20.1)):
        q.play("acoustic_grand_piano", n, t, .32)
    q.chase(21.0, 26.4, .17, 1.0)
    low(26.7, 28.4, 24, .4)
    q.chase(CUTS[15], CUTS[18] - .1, .125, 1.1)
    q.mute(CUTS[18] - .08, CUTS[18] + .1)
    for n, t in ((57, 31.0), (60, 32.0), (64, 33.0), (62, 34.0), (57, 34.9)):
        q.play("acoustic_grand_piano", n, t, .34)
    q.shiver(35.3, 38.4, (50, 51, 57), .16)
    q.mute(LAND - .1, LAND + .35)
    low(39.4, 42.6, 24, .5)
    q.shiver(41.3, OFF, (50, 51, 57), .16)
    q.hit(OFF - .02, 1.3)
    sound_mix(out, VO.y, FX, q.done(), END)


if __name__ == "__main__":
    film(frame, OUT, END, mix_film)
