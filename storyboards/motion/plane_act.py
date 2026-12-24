"""The plane's suspense opening played by the second generation actors, about 43 seconds. Usage: plane_act.py <recordings> <out folder> [times to look at]"""
import json
import math
import sys
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import actor as AC
import puppet as P
import score
from plane_props import *                                      # noqa
from plane_kit import night                                    # noqa
from stage import *                                            # noqa

REC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
V2 = A / "v2"
ALL = [s["narration"] for s in json.load(open(ROOT / "storyboards/09-plane-open.json"))["scenes"]]
START = [.45, 6.30, 9.00, 12.75, 17.60, 21.15, 26.80, 30.05, 34.60, 39.15]
VO = Voice(REC, list(zip(["00_2", "01_2"] + [f"0{i}_0" for i in range(2, 10)], START)), ALL, 43.2, json.load(open(REC / "words.json")) if (REC / "words.json").exists() else None)
END, OFF = 43.2, 42.35
w_ = lambda n, k: VO.caps[n][k][0]
COL = {3: "#ffe27a", 4: "#ffb59a", 6: "#ffe27a"}
SETH, GOLU, COP = AC.Actor(str(V2 / "seth.png"), AC.SETH), AC.Actor(str(V2 / "golu.png"), AC.GOLU), AC.Actor(str(V2 / "cop.png"), AC.COP)


def plate(n, y0=None, y1=None, blur=0):
    a = cv2.imread(str(V2 / f"{n}.png"))[y0:y1, :, :3]
    a = cv2.resize(a, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_CUBIC)
    a = cv2.addWeighted(a, 1.5, cv2.GaussianBlur(a, (0, 0), 2), -.5, 0)
    a = night(a, .80 if n == "gap" else .92)
    if blur:
        a = cv2.GaussianBlur(a, (0, 0), blur)
    return P.surf(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]))


UNDER, JAM, STALL = plate("under"), plate("jam"), plate("stall")
UNDER_B, STALL_B = plate("under", blur=3), plate("stall", blur=3)
G_TOP, G_SKY, G_LOW = plate("gap", 0, 411), plate("gap", 416, 520), plate("gap", 525, None)
_c = [(22, 157, 609, 286), (677, 243, 422, 199), (1154, 197, 355, 251), (10, 569, 478, 350), (558, 609, 367, 304), (982, 592, 547, 319)]
_v = cv2.imread(str(V2 / "cars.png"), -1)
CARS = [P.surf(P.grow(_v[y - 4:y + h + 4, x - 4:x + w + 4])) for x, y, w, h in _c]
BUS, CAR, AUTO, TRACTOR, BIKE, LORRY = range(6)
DUSK = (.10, .04, .20, .13)
pt = lambda c, s: P.put(c, s, 1 / 1.5)


def scene(c, s, cx, cy, z, rot=0, draw=None):
    z = max(z, 1.012)
    cx, cy = min(max(cx, 960 / z), 1911 - 960 / z), min(max(cy, 540 / z), 1071 - 540 / z)
    c.save()
    cam(c, cx, cy, z, rot)
    pt(c, s)
    if draw:
        draw()
    c.restore()


def cast(c, who, x, y, k, p, sh=.45, col=DUSK, shw=230):
    if p.get("legs", True):
        shadow(c, x + 10 * k, y - 6, shw * k * 1.5, sh)
    tint(c, lambda: who.draw(c, x, y, k, p), col)


def run(x0, x1, t0, t1, t, k, A_=27.0, leg=640):
    """Walks from x0 to x1 without sliding feet. Returns place, pose and how much he still walks."""
    u = min(1, max(0, (t - t0) / (t1 - t0)))
    x = mix(x0, x1, u)
    ph = abs(x - x0) / (4 * leg * math.sin(math.radians(A_)) * k) * 2 * math.pi
    go = ez(t, t0, t0 + .15) * (1 - ez(t, t1 - .12, t1 + .10))
    q = P.walk(ph, A_)
    rest = {"near": (2, 4), "far": (-3, 4), "arm_n": {"up": -4, "bend": 14}, "arm_f": {"up": 4, "bend": 14}}
    out = {}
    for n in rest:
        a, b = rest[n], q[n]
        out[n] = tuple(mix(a[i], b[i], go) for i in (0, 1)) if isinstance(a, tuple) else {j: mix(a[j], b[j], go) for j in a}
    return x, out, go


def life(t, seed=0, a=1.0):
    """Nobody is ever quite still."""
    return dict(breath=.010 * a * math.sin(t * 2.6 + seed), lean=.9 * a * math.sin(t * 1.3 + seed), head=1.8 * a * math.sin(t * 1.7 + seed * 2), neck=(1.5 * a * math.sin(t * 1.1 + seed), 0))


def arms(a, b, u):
    """From one arm angle to another."""
    return {**b, "up": mix(a["up"], b["up"], u), "bend": mix(a["bend"], b["bend"], u)}


def over(u, a=1.7):
    """0 to 1 with a small swing past the mark."""
    u = min(1, max(0, u))
    return 1 + (a + 1) * (u - 1) ** 3 + a * (u - 1) ** 2


# ---------- photograph and phone
def photo(c, k=1.0, shine=None):
    c.save()
    c.scale(k, k)
    c.rectangle(-150, -108, 300, 216)
    c.set_source_rgb(.93, .87, .74); c.fill_preserve(); c.set_line_width(5); c.set_source_rgb(.16, .09, .06); c.stroke()
    c.rectangle(-134, -92, 268, 176)
    c.save(); c.clip()
    g = cairo.LinearGradient(0, -92, 0, 84)
    g.add_color_stop_rgb(0, .80, .66, .46); g.add_color_stop_rgb(1, .62, .47, .30)
    c.set_source(g); c.paint()
    c.set_source_rgb(.45, .32, .20); c.rectangle(-134, 42, 268, 50); c.fill()
    c.set_source_rgb(.36, .24, .15)                                              # an aeroplane passes over a man and a boy
    c.save(); c.translate(52, -50); c.rotate(-.16)
    c.save(); c.scale(62, 9); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
    c.move_to(-6, 0); c.line_to(-34, 30); c.line_to(-20, 30); c.line_to(20, 2); c.fill()
    c.move_to(-60, -2); c.line_to(-76, -24); c.line_to(-62, -24); c.line_to(-42, -4); c.fill()
    c.restore()
    c.set_source_rgb(.22, .13, .08)
    for x, y, q in ((-66, 72, 1.0), (-14, 74, .62)):
        c.save(); c.translate(x, y); c.scale(q, q)
        c.arc(0, -108, 15, 0, 7); c.fill()
        c.move_to(-20, -88); c.curve_to(-12, -96, 12, -96, 20, -88); c.line_to(16, -36); c.line_to(13, 4); c.line_to(2, 4); c.line_to(0, -34); c.line_to(-4, 4); c.line_to(-15, 4); c.line_to(-16, -36); c.close_path(); c.fill()
        c.restore()
    c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-50, -10); c.line_to(-28, 32); c.stroke()
    c.move_to(-3, 22); c.line_to(16, -14); c.set_line_width(8); c.stroke()
    c.restore()
    c.set_line_width(2); c.set_source_rgba(.95, .9, .8, .7)
    for a in (((-150, -30), (-90, -44), (-40, -20)), ((150, 40), (110, 52), (96, 84)), ((40, -108), (30, -70))):
        c.move_to(*a[0]); [c.line_to(*z) for z in a[1:]]; c.stroke()
    if shine is not None and 0 < shine < 1:
        c.rectangle(-150, -108, 300, 216); c.clip()
        x = mix(-300, 300, shine)
        c.move_to(x, -108); c.line_to(x + 60, -108); c.line_to(x - 20, 108); c.line_to(x - 80, 108); c.close_path(); c.set_source_rgba(1, 1, 1, .35); c.fill()
    c.restore()


def cell(c, k=1.0, broken=False, back_=False):
    """A mobile phone, its middle at the origin."""
    c.save()
    c.scale(k, k)

    def rr(w, h, r):
        c.new_sub_path()
        for x, y, a in ((w - r, -h + r, -90), (w - r, h - r, 0), (-w + r, h - r, 90), (-w + r, -h + r, 180)):
            c.arc(x, y, r, math.radians(a), math.radians(a + 90))
        c.close_path()
    rr(38, 74, 11); c.set_source_rgb(.16, .17, .21); c.fill_preserve(); c.set_source_rgb(.08, .04, .04); c.set_line_width(5); c.stroke()
    if back_:
        c.arc(-18, -54, 9, 0, 7); c.set_source_rgb(.35, .38, .45); c.fill()
    else:
        rr(32, 67, 7); c.set_source_rgb(.36, .66, .90); c.fill()
        c.arc(0, -26, 15, 0, 7); c.set_source_rgba(1, 1, 1, .9); c.fill()
        for x, col in ((-15, (.88, .24, .22)), (15, (.22, .72, .36))):
            c.arc(x, 42, 9, 0, 7); c.set_source_rgb(*col); c.fill()
        if broken:
            c.set_source_rgba(1, 1, 1, .95); c.set_line_width(2.2)
            for a in range(9):
                c.move_to(8, 12); x, y = 8, 12
                for j in range(4):
                    b = a * .7 + (.35 if j % 2 else -.3)
                    x, y = x + math.cos(b) * 17, y + math.sin(b) * 17
                    c.line_to(min(31, max(-31, x)), min(66, max(-66, y)))
                c.stroke()
    c.restore()


def hold_phone(wr=0):
    def f(c):
        c.save(); c.translate(2, 0); c.rotate(math.radians(wr)); cell(c, 1.15, back_=True); c.restore()
    return f


# ---------- the shots; t is film time
CUT = [0, 1.45, w_(0, 2) - .06, w_(0, 3) - .02, 6.18, 8.92, w_(2, 1), 12.55, w_(3, 3) - .06, 17.42, 20.98, w_(5, 1) - .06, w_(5, 2) - .02, w_(5, 3) - .06, 26.62, 29.98, w_(7, 2) - .25, 34.42, w_(8, 1) + .30, 38.98, w_(9, 1) - .08]
SLAM = CUT[3] + .05
HIT = [SLAM, CUT[6] + .06, CUT[13] + .62]
quake = lambda t, a=22: tuple(sum(a * math.exp(-(t - h) * 6) for h in HIT if t >= h) * f(t * k) for f, k in ((math.sin, 91), (math.cos, 77)))


def spark(c, x, y, t, a=1.0, n=26, w=1.0):
    for i in range(n):
        q = (t * 2.4 + i * .387) % 1
        j = int(t * 2.4 + i * .387)
        r = ((i * 83 + j * 47) % 100) / 100
        an = math.pi * (.12 + .76 * r)
        v = (260 + 520 * ((i * 37 + j * 71) % 100) / 100) * w
        u = q * .42
        X, Y = x + math.cos(an) * v * u, y - abs(math.sin(an)) * v * u * .55 + 900 * u * u * w
        c.move_to(X, Y)
        c.line_to(X - math.cos(an) * 30 * w, Y + 12 * w)
        c.set_source_rgba(1, .72 + .25 * r, .25 + .3 * r, a * (1 - q))
        c.set_line_width(3 + 3 * r)
        c.stroke()


def crack(c, pts, u, w=8):
    if u <= 0:
        return
    n = u * (len(pts) - 1)
    q = [pts[0]] + [pts[i] for i in range(1, int(n) + 1)]
    if n > int(n) and int(n) + 1 < len(pts):
        a, b = pts[int(n)], pts[int(n) + 1]
        q.append((mix(a[0], b[0], n - int(n)), mix(a[1], b[1], n - int(n))))
    for col, dx, k in (((.62, .55, .46, .8), 3, 1.0), ((.05, .03, .04, 1), 0, 1.0)):
        for i in range(len(q) - 1):
            c.move_to(q[i][0] + dx, q[i][1] + dx)
            c.line_to(q[i + 1][0] + dx, q[i + 1][1] + dx)
            c.set_line_width(max(2, w * (1 - .7 * i / len(pts))) * k)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.set_source_rgba(*col)
            c.stroke()


C1 = [(960, 411), (930, 372), (968, 330), (925, 296), (950, 248), (890, 214), (905, 160), (850, 128), (862, 70), (810, 20)]
C2 = [(925, 296), (870, 286), (838, 250), (780, 246), (742, 205), (690, 206)]
C3 = [(950, 248), (1010, 226), (1040, 180), (1098, 172), (1120, 120), (1180, 96)]


def shot_gap(t, c, k):
    """One finger of sky between the aeroplane and the bridge."""
    qx, qy = quake(t, 30)
    if k == 0:
        u = ez(t, .2, 1.45)
        gap, x, z = mix(118, 34, u), mix(-170, 0, u), mix(1.06, 1.22, t / 1.45)
    elif k == 3:
        gap, x, z = mix(30, 0, ez(t, CUT[3] - .02, SLAM)), 14 * ez(t, CUT[3], SLAM), 1.32
    else:
        gap, x, z = 0, 14, mix(1.15, 1.32, ez(t, CUT[12], CUT[13]))
    c.save()
    cam(c, 940 + qx, max(430 if k != 12 else 330, 540 / z + 34) + qy, z)
    c.save(); c.translate(-300, 380); c.scale(1.35, 1.9); pt(c, G_SKY); c.restore()
    c.save(); c.translate(-170 + x, 411 + gap + 1.6 * math.sin(t * 33) * (k != 12)); c.scale(1.17, 1.17); pt(c, G_LOW); c.restore()
    c.save(); c.translate(-60, 0 + (3 * math.sin(t * 80) * math.exp(-max(0, t - SLAM) * 6) if k == 3 else 0)); c.scale(1.07, 1.0); pt(c, G_TOP); c.restore()
    if k == 0:                                                    # a hand-width that keeps closing
        a = ez(t, .15, .45)
        c.set_source_rgba(1, 1, 1, a); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        yy = 411
        if gap > 44:
            c.move_to(1240, yy + 10); c.line_to(1240, yy + gap - 10); c.stroke()
        for s_, y in ((1, yy + 6), (-1, yy + gap - 6)):
            c.move_to(1240 - 13, y + s_ * 14); c.line_to(1240, y); c.line_to(1240 + 13, y + s_ * 14); c.stroke()
        word(c, txt("सिर्फ़ 1 इंच", 84, "#ffffff", "#7a1010", 12), 1480, yy + gap / 2, pop(t, .62), -3)
    if k == 3:
        h = t - SLAM
        crack(c, C1, ez(h, 0, .28), 9)
        crack(c, C2, ez(h, .12, .45), 6)
        spark(c, 960, 416, t, 1, 40, 1.5)
        rubble(c, 940, 412, t, 1.5, 16, 700, 1300, .8)
        dust(c, 950, 420, h, 18, 1.8)
    if k == 12:
        g = ez(t, CUT[12] + .25, CUT[13])
        crack(c, C1, 1, 10 + 4 * g); crack(c, C2, 1, 7)
        crack(c, C3, ez(t, CUT[12] + .35, CUT[12] + 1.2), 8)
        crack(c, [(742, 205), (700, 160), (640, 168), (600, 110), (540, 100)], ez(t, CUT[12] + .8, CUT[13]), 7)
        rubble(c, 900, 412, t, 1.2, 18, 760, 1300, .6)
        dustfall(c, 900, 405, t, 1.6, 12, 800, .22)
    c.restore()


def truck_at(c, x, k, t, moving, tilt=0):
    c.save(); c.translate(x, 958 - 752 * k); c.scale(k, k)
    lamps(c, .9, t)
    shadow(c, 860, 752, 720, .5)
    tint(c, lambda: truck(c, x / k, bump=(2 * math.sin(t * 15) if moving else .6 * math.sin(t * 40)), tilt=tilt), (.05, .04, .18, .16))
    glow(c, GLOW, 1504, 682, .8, 1)
    c.restore()


def deck_at(c, x, y, k, shake=0):
    c.save(); c.translate(x, y + shake); c.scale(k, k)
    tint(c, lambda: P.put(c, DECK, .5), (.05, .04, .14, .18)); c.restore()


def bridge_(c, x, t, moving, shake=0, tilt=0):
    """Far pillar, truck, and the deck pressed on the roof of the aeroplane."""
    c.save(); c.translate(1020, 676); c.scale(1.2, .51)
    tint(c, lambda: P.put(c, PIER, .5), (.04, .04, .16, .45)); c.restore()
    truck_at(c, x, 1.0, t, moving, tilt)
    deck_at(c, 896, 503, 1.25, shake)


def evening(c, cx, z, dy=-90, par=.8):
    back(c, ROAD_L, cx, 560, z, par, dy)


_r = cv2.imread(str(A / "plane/road.png"))[..., :3]
_r = cv2.LUT(cv2.resize(_r, (2880, 1920), interpolation=cv2.INTER_CUBIC), np.uint8(255 * (np.arange(256) / 255.) ** .78))
_r = cv2.addWeighted(_r, 1.4, cv2.GaussianBlur(_r, (0, 0), 2), -.4, 0)
ROAD_L = P.surf(np.dstack([night(_r, .92), np.full(_r.shape[:2], 255, np.uint8)]))


def back(c, s, cx, cy, z, par=.5, top=-110):                      # the evening road is kept at one and a half size
    zz = 1 + (z - 1) * par
    c.save(); c.translate(W / 2, H / 2); c.scale(zz, zz); c.translate(-W / 2 - (cx - W / 2) * par, -H / 2 - (cy - H / 2) * par + top); c.scale(1 / 1.5, 1 / 1.5)
    c.set_source_surface(s, 0, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); c.restore()


def shot_guide(t, c, k):
    """Golu walks backwards and calls the truck on, one hand's width at a time."""
    u = t - CUT[1]
    z = mix(1.12, 1.26, u / 1.8)
    cx, cy = mix(1000, 1010, u / 1.8), 660
    evening(c, cx, z, -10)
    c.save(); cam(c, cx, cy, z)
    x = mix(-560, -345, ez(u, 0, 1.75))
    bridge_(c, x, t, True)
    dustfall(c, 930, 690, t, .6, 6, 120, .14)
    gx, p, go = run(1330, 1455, CUT[1] - .3, 3.4, t, .50, 15)
    wave = math.sin(t * 9.5)
    tint(c, lambda: GOLU.draw(c, gx, 1085, .52, {**p, **life(t, 1), "flip": True, "lean": -5, "head": -3 + 3 * wave,
         "arm_n": {"up": -118 - 10 * wave, "bend": -24 - 14 * wave}, "arm_f": {"up": 112 + 10 * wave, "bend": 28 + 16 * wave},
         "face": {"look": (.6, -.5), "brow": (6, -6), "lid": blink(t, 2.3), "mouth": {"open": .25 + .35 * max(0, wave), "smile": -.2}, "sweat": 2, "t": t}}), DUSK)
    c.restore()


def shot_price(t, c, k):
    u = t - CUT[2]
    z = mix(1.0, 1.10, u / 2.2)
    def d():
        q = over((t - CUT[2] - .15) / .35)
        rub = math.sin(t * 9)
        cast(c, SETH, 1230, 1000, 1.02, {**life(t, 3), "legs": False, "flip": True, "lean": 2 + math.sin(t * 2), "head": -2 + 2 * math.sin(t * 3.1),
             "arm_n": {"hand": (640 + 5 * rub, 235 + 8 * rub), "short": .94}, "arm_f": {"up": 8 + 2 * rub, "bend": 18 + 4 * rub},
             "face": {"look": (.55 + .1 * math.sin(t * 5), -.55), "lid": max(.10, blink(t, 4.0, 4.75)), "brow": (3, -11), "sweat": 3, "t": t}})
    scene(c, STALL, 1010, 545, z * 1.08, 0, d)
    q = pop(t, w_(0, 2) + .43)                                   # on the word 75
    if q > 0:
        tag(c, "₹75,00,000", 520, 330, q * (1 + .03 * math.sin(t * 6)))


def shot_over(t, c, k):
    """Everything that rolls over the bridge weighs on it."""
    u = t - CUT[4]
    d = ez(u, 0, 1.0)
    z = mix(1.34, 1.16, ez(u, 0, 2.6))
    cx, cy = mix(1640, 1730, u / 2.7), mix(700, 545, d)
    evening(c, cx - 500, z, 30, .55)
    c.save(); cam(c, cx, cy, z)
    heavy = 0
    y = 568
    for i, (v, x0, sp_, s) in enumerate(((LORRY, 900, 400, .66), (BUS, 240, 430, .74), (CAR, 1440, 500, .52), (AUTO, 60, 540, .46), (BIKE, 1880, 520, .44))):
        x = x0 + sp_ * u
        heavy += math.exp(-((x + 250 - 1500) / 420) ** 2) * (2.4 if v in (LORRY, BUS) else .6)
        w, h = CARS[v].get_width() / 2 * s, CARS[v].get_height() / 2 * s
        c.save(); c.translate(x, y - h + 1.6 * math.sin(t * 24 + i)); c.scale(s, s)
        tint(c, lambda v=v: P.put(c, CARS[v], .5), (.05, .04, .18, .22)); c.restore()
        glow(c, GLOW, x + w - 6, y - h * .30, .55, .9)
    bridge_(c, -330, t, False, 2.2 * heavy * math.sin(t * 46) * .7)
    dustfall(c, 1500, 690, t, .8, 14, 1100, .10 + .08 * min(2, heavy))
    rubble(c, 1450, 692, t, .7, 14, 1000, 950, .6)
    rubble(c, 940, 690, t, .7, 8, 160, 950, .6)
    c.restore()


def villagers(c, t, t0, y=1150, k=.62):
    """They come running, stop, stare and take pictures."""
    for i, (v, x, side, s) in enumerate(((OLD, 60, -1, 1), (YOUNG, 240, -1, 1.02), (TEA, 420, -1, 1), (LADY, 1640, 1, 1), (BOY, 1500, 1, .9), (COP_, 1790, 1, 1.05))):
        q = ez(t, t0 + .05 * i, t0 + .9 + .09 * i)
        hop = abs(math.sin(t * 13 + i)) * 26 * (1 - q) * (t > t0)
        X = x + side * 620 * (1 - q)
        tint(c, lambda v=v, X=X, s=s, hop=hop, i=i: person(c, v, X, y - hop, k * s, t * (1 + 1.2 * (q > .95)), i), (.04, .03, .16, .26))
        if v in (BOY, YOUNG, OLD) and q > .95:                     # camera flashes
            f = (t * 1.3 + i * .37) % 1
            if f < .10:
                glow(c, PUFF, X + 40, y - 330 * k * 1.3, 2.4, 1 - f / .10)


def shot_reveal(t, c, k):
    if k == 5:
        u = ez(t, CUT[5], CUT[6])
        z, cx, cy = mix(1.7, 1.75, u), mix(1240, 560, u), mix(620, 720, u)
    else:
        u = over((t - CUT[6]) / .55, 1.1)
        z, cx, cy = mix(1.75, 1.0, u) + .03 * ez(t, CUT[6] + .5, 12.6), mix(560, 860, u), mix(720, 640, u)
    qx, qy = quake(t, 16)
    evening(c, cx, z, 20, .8)
    c.save(); cam(c, cx + qx, cy + qy, z)
    bridge_(c, -330, t, False)
    crack(c, [(930, 682), (914, 656), (934, 632), (912, 606), (930, 580)], 1, 6)
    crack(c, [(934, 632), (970, 622), (984, 598), (1030, 590)], 1, 4)
    rubble(c, 935, 690, t, .8, 12, 160, 950, .6)
    dustfall(c, 935, 690, t, .7, 8, 160, .16)
    if k == 6:
        x, p, go = run(-40, 800, CUT[6] - .25, 12.35, t, .36, 34)
        cast(c, GOLU, x, 1050, .36, {**p, **life(t, 2), "lean": 7 * go, "arm_f": {"up": mix(p["arm_f"]["up"], 128, 1 - go), "bend": 25}, "face": {"look": (.6, -.7), "brow": (8, -8), "wide": 1.3, "mouth": {"open": .7, "smile": -.4}}})
        villagers(c, t, CUT[6] - .1)
    c.restore()


def talk(n, t, s=-.2):
    m = VO.lips(t, s)
    a, b = VO.span[n]
    return {"open": min(1, m["open"] * 1.15), "wide": m["wide"], "smile": s} if a <= t <= b + .05 else {"open": 0, "smile": s}


def shot_beg(t, c, k):
    """Golu runs up: forward the roof tears, backward the tail breaks."""
    u = t - CUT[7]
    z = mix(1.0, 1.14, ez(u, .5, 2.2))
    x, p, go = run(150, 800, CUT[7] - .15, CUT[7] + .85, t, .60, 33)
    f = over((t - w_(3, 1) + .05) / .30)                          # his arm shoots forward
    g = over((t - w_(3, 2) - .16) / .28)                          # and up to the roof, on that word
    j = 10 * abs(math.sin(t * 9)) * VO.loud(t) * (1 - go)
    def d():
        up = mix(mix(p["arm_f"]["up"], 92, f), 138, g)
        cast(c, SETH, 1290, 1030, .60, {**life(t, 5), "flip": True, "head": -2 - 8 * g, "neck": (0, 0), "arm_n": {"up": -6, "bend": 18}, "arm_f": {"up": 8, "bend": 20},
             "face": {"look": (.5, -.2 - .5 * g), "lid": blink(t, 13.3), "brow": (2 + 5 * g, -9), "sweat": 2, "t": t}})
        cast(c, GOLU, x, 1030 - j, .60, {**p, **life(t, 1), "lean": 8 * go + 3 * g, "head": 3 * math.sin(t * 7) - 5 * g,
             "arm_f": {"up": up, "bend": mix(p["arm_f"]["bend"], 8, f), "shape": "point" if t > w_(3, 1) else "open"}, "arm_n": {"up": mix(p["arm_n"]["up"], -10, f), "bend": mix(p["arm_n"]["bend"], 22 + 6 * math.sin(t * 8), f)},
             "face": {"look": (.7, -.1 - .5 * g), "lid": blink(t, 13.5), "brow": (8 + 5 * VO.loud(t), -10), "wide": 1.12 + .2 * g, "mouth": talk(3, t, -.3), "sweat": 3, "t": t}})
    qx, qy = quake(t, 10)
    scene(c, UNDER, mix(960, 1010, ez(u, .3, 2)) + qx, 590 + qy, z, 0, d)


def lamp_post(c, x, y, h, sw, t):
    c.save(); c.translate(x, y); c.rotate(math.radians(sw))
    c.rectangle(-9, -h, 18, h); c.set_source_rgb(.30, .31, .36); c.fill_preserve(); c.set_source_rgb(.08, .05, .06); c.set_line_width(5); c.stroke()
    c.move_to(0, -h); c.curve_to(0, -h - 60, -40, -h - 70, -100, -h - 66); c.set_line_width(20); c.set_source_rgb(.08, .05, .06); c.stroke_preserve(); c.set_line_width(11); c.set_source_rgb(.30, .31, .36); c.stroke()
    c.save(); c.translate(-118, -h - 60); c.scale(44, 15); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(1, .90, .55); c.fill_preserve(); c.set_source_rgb(.08, .05, .06); c.set_line_width(5); c.stroke()
    glow(c, GLOW, -118, -h - 50, 2.6, .8 + .1 * math.sin(t * 27)); c.restore()


def shot_tail(t, c, k):
    """The driver tries backwards: behind the tail stands a lamp post."""
    u = t - CUT[8]
    m = ez(u, .10, 1.9)
    touch = CUT[8] + 1.95
    h = t - touch
    sw = 0 if h < 0 else -5 * math.exp(-h * 2.2) * math.cos(h * 11) - 2
    z = mix(1.35, 1.62, ez(u, .3, 2.3))
    cx, cy = mix(560, 470, ez(u, 0, 2)), mix(560, 520, u / 2.7)
    evening(c, cx + 300, z, -60, .7)
    c.save(); cam(c, cx, cy, z, 0 if h < 0 else .7 * math.exp(-h * 5) * math.sin(h * 40))
    lamp_post(c, 226, 958, 560, sw, t)
    truck_at(c, mix(360, 212, m), 1.0, t, True, .25 * math.sin(t * 9) * (h < 0))
    if h > 0:
        spark(c, 236, 470, t, math.exp(-h * 2), 24, .8)
        word(c, txt("खट्ट!", 130, "#ffd02e", "#7a1408", 14), 420, 330, pop(h, .02) * (1 - ez(h, .75, .9)), -8)
    wave = math.sin(t * 15)
    x, p, go = run(1010, 800, CUT[8] - .1, CUT[8] + .9, t, .50, 34)
    cast(c, GOLU, x, 1040, .50, {**p, **life(t, 4), "flip": True, "lean": 6 * go, "head": 4 * wave * .6,
         "arm_n": {"up": -14 - 6 * wave, "bend": 18}, "arm_f": {"up": 124 + 20 * wave, "bend": 26},
         "face": {"look": (.7, -.5), "brow": (11, -9), "wide": 1.35, "mouth": talk(3, t, -.5), "sweat": 3, "t": t}})
    c.restore()


def shot_seth(t, c, k):
    u = t - CUT[9]
    q = ez(t, w_(4, 1) - .1, w_(4, 1) + .5)
    z = mix(1.12, 1.55, .35 * u / 3.5 + .65 * q)
    hit = ez(t, w_(4, 1) + .15, w_(4, 1) + .55)
    o = VO.loud(t - .06)
    def d():
        cast(c, SETH, 900, 1215, 1.34, {**life(t, 6, .8), "legs": False, "lean": -1 + 3 * hit, "head": mix(-9, 5, hit) + 2 * o, "neck": (0, 4 * hit), "shrug": 6 * o,
             "arm_n": arms({"up": 2, "bend": 22}, {"up": 34, "bend": 118, "shape": "open"}, hit), "arm_f": {"up": 6, "bend": 16},
             "face": {"look": (mix(.45, .2, hit), mix(-.75, .35, hit)), "lid": max(mix(.05, .34, hit), blink(t, 18.4, 19.9, 20.85)), "brow": (mix(5, 0, hit) + 3 * o, -13), "mouth": talk(4, t, -.3), "sweat": 3, "t": t}})
    scene(c, UNDER_B, mix(960, 935, q), mix(560, 520, q), z, 0, d)


def honk(c, t):
    """Impatient lamps in the jam."""
    for i, (x, y, col) in enumerate(((228, 328 * 1.0, 0), (356, 330, 1), (1160, 665, 0), (1290, 668, 0), (1515, 672, 0), (1660, 672, 0), (655, 668, 1), (480, 666, 1), (960, 668, 1))):
        f = math.sin(t * (5 + i % 3) + i * 2)
        if f > .2:
            glow(c, GLOW if not col else RED, x if i > 1 else x, y if i > 1 else 640, 1.5, .8 * (f - .2))


_q = np.zeros((200, 200, 4), np.uint8)
_q[..., 2], _q[..., 1], _q[..., 0], _q[..., 3] = 255, 40, 20, (np.clip(1 - np.hypot(*np.mgrid[-1:1:200j, -1:1:200j]), 0, 1) ** 1.6 * 255).astype(np.uint8)
RED = P.surf(_q)


def shot_cop(t, c, k):
    if k == 10:
        u = t - CUT[10]
        x, p, go = run(160, 830, CUT[10] - .15, CUT[10] + 1.25, t, .60, 26)
        tap = ez(t, CUT[10] + 1.35, CUT[10] + 1.6)
        b = abs(math.sin((t - CUT[10] - 1.6) * 9)) if tap >= 1 else 0
        z = mix(1.0, 1.12, ez(u, .8, 2.4))
        def d():
            honk(c, t)
            sad = 1.5 * math.sin(t * 5)
            cast(c, GOLU, 1440, 1035, .60, {**life(t, 7), "flip": True, "lean": 5 + sad, "head": 4 + 2 * sad, "arm_n": {"up": -5 + sad, "bend": 16}, "arm_f": {"up": 32 + 2 * sad, "bend": 92 + 4 * sad},
                 "face": {"look": (.6, -.35), "brow": (7, -12), "lid": blink(t, 22.4), "mouth": {"open": .2 + .2 * abs(math.sin(t * 8)), "smile": -.5}, "sweat": 3, "t": t}})
            cast(c, COP, x, 1035, .62, {**p, **life(t, 8, .6), "lean": 3 * go + 3 * tap, "head": 3 * b * tap,
                 "arm_f": arms(p["arm_f"], {"up": 62, "bend": 66, "shape": "fist"}, tap), "arm_n": arms(p["arm_n"], {"up": 52, "bend": 62 - 14 * b, "shape": "point"}, tap),
                 "face": {"look": (.6, .1), "brow": (-3, 9), "lid": max(.12, blink(t, 22.1, 23.2)), "mouth": {"open": .55 * abs(math.sin(t * 10)) * tap, "smile": -.3}}})
        scene(c, JAM, mix(900, 1040, ez(u, .1, 1.6)), 600, z, 0, d)
    else:
        u = t - CUT[11]
        s = over((t - CUT[11] - .08) / .26)
        def d():
            honk(c, t)
            cast(c, COP, 740, 1060, 1.08, {**life(t, 8, .6), "legs": False, "lean": 4 * s, "head": -3 + 4 * abs(math.sin(t * 9)) * .6, "arm_f": arms({"up": 40, "bend": 60}, {"up": 97, "bend": 3, "shape": "point"}, s), "arm_n": {"up": -14, "bend": 78, "shape": "fist"},
                 "face": {"look": (.7, 0), "brow": (-5, 11), "wide": 1.1, "mouth": {"open": .45 + .45 * abs(math.sin(t * 11)), "smile": -.3}}})
        scene(c, JAM, 960, 560, mix(1.05, 1.15, u / .7), 0, d)


def shot_fall(t, c, k):
    """A piece of the bridge comes down between them."""
    t0 = CUT[13] + .12
    land = HIT[2]
    h = t - land
    q = min(1, max(0, (t - t0) / (land - t0)))
    y = mix(-120, 880, q * q)
    jb = over(h / .38, .8) if h > 0 else 0
    air = math.sin(math.pi * min(1, max(0, h / .38)))
    see = ez(t, t0 + .05, t0 + .25)
    qx, qy = quake(t, 26)
    def d():
        cast(c, SETH, 1350 + 60 * jb, 1040 - 26 * air, .60, {**life(t, 5), "flip": True, "lean": -8 * jb * (1 - ez(h, .5, 1.0)), "head": -10 * see * (h < 0) + 4 * jb, "near": (2 - 14 * air, 4 + 26 * air), "far": (-3 + 20 * air, 4 + 30 * air),
             "arm_n": {"up": -4 + 60 * jb, "bend": 14 + 40 * jb}, "arm_f": {"up": 4 + 100 * jb, "bend": 14 + 30 * jb}, "face": {"look": (.5, -.8 if h < 0 else .8), "brow": (4 + 6 * see, -10), "wide": 1 + .35 * see, "mouth": {"open": .45 * see, "smile": -.4}, "sweat": 2, "t": t}})
        cast(c, GOLU, 640 - 130 * jb, 1040 - 60 * air, .60, {**life(t, 1), "lean": -14 * jb * (1 - ez(h, .5, 1.0)), "head": -12 * see * (h < 0) + 8 * jb, "near": (2 + 34 * air, 4 + 40 * air), "far": (-3 - 12 * air, 4 + 44 * air),
             "arm_n": {"up": -4 - 46 * jb, "bend": 14 + 30 * jb}, "arm_f": {"up": 4 + 110 * jb, "bend": 14 + 22 * jb}, "face": {"look": (.6, -.8 if h < 0 else .8), "brow": (6 + 8 * see, -10), "wide": 1 + .4 * see, "mouth": {"open": .25 * see + .65 * jb, "smile": -.5}, "sweat": 3, "t": t}})
        shadow(c, 985, 985, 60 + 130 * q, .55 * q)
        dustfall(c, 985, 90, t, 1.6, 10, 500, .2)
        c.save(); c.translate(985, y + (0 if h < 0 else 18)); c.rotate(q * 2.2 + (.05 * math.sin(h * 30) * math.exp(-h * 8) if h > 0 else 0))
        pts = [(-96, -30), (-60, -74), (8, -62), (70, -80), (104, -22), (82, 44), (20, 74), (-52, 58), (-102, 24)]
        for i, z_ in enumerate(pts):
            (c.move_to if i == 0 else c.line_to)(*z_)
        c.close_path(); c.set_source_rgb(.47, .43, .38); c.fill_preserve(); c.set_source_rgb(.08, .05, .05); c.set_line_width(8); c.stroke()
        for a, b in (((-60, -74), (-30, -8)), ((-30, -8), (20, 74)), ((-30, -8), (82, 44)), ((8, -62), (36, -20))):
            c.move_to(*a); c.line_to(*b); c.set_line_width(4); c.stroke()
        c.restore()
        if h > 0:
            crack(c, [(985, 990), (900, 1002), (850, 990), (780, 1010)], ez(h, 0, .15), 7); crack(c, [(985, 990), (1070, 1004), (1130, 994), (1200, 1012)], ez(h, 0, .15), 7)
            stones(c, 985, 960 - 210, h, 18)
            dust(c, 985, 930, h, 18, 1.7)
    scene(c, UNDER, 990 + qx, 585 + qy, 1.06, 0, d)


def shot_why(t, c, k):
    u = t - CUT[14]
    g = over((t - w_(6, 1)) / .35)
    z = mix(1.10, 1.28, u / 3.4)
    o = VO.loud(t)
    turn = t > w_(6, 2) + .55                                      # Seth cannot look at him any more
    x, p, go = run(330, 640, CUT[14] - .1, CUT[14] + .95, t, .74, 22)
    def d():
        cast(c, SETH, 1300, 1130, .74, {**life(t, 5), "flip": not turn, "head": mix(0, 8, ez(t, w_(6, 2) + .5, w_(6, 2) + .9)), "arm_n": {"up": -4, "bend": 14}, "arm_f": {"up": 4, "bend": 14},
             "face": {"look": (.45, .1 if not turn else .6), "lid": max(.12 if not turn else .3, blink(t, 27.7, w_(6, 2) + .55)), "brow": (1, -10)}})
        cast(c, GOLU, x, 1130, .74, {**p, **life(t, 1), "lean": 3 * go + 3 * g, "head": -2 + 4 * o, "shrug": 12 * g * o,
             "arm_f": arms(p["arm_f"], {"up": 58 + 10 * math.sin(t * 6), "bend": 48}, g), "arm_n": arms(p["arm_n"], {"up": 44 + 10 * math.sin(t * 6 + 1), "bend": 66, "mirror": False}, g),
             "face": {"look": (.65, -.05), "lid": blink(t, 28.0, 29.3), "brow": (5 + 5 * o, -11), "mouth": talk(6, t, -.25), "sweat": 2, "t": t}})
    scene(c, STALL, mix(900, 980, ez(u, 0, 2.6)), mix(560, 540, u / 3.4), z, 0, d)


TAKE = w_(7, 1) + .15


def shot_pocket(t, c, k):
    """Silence; then the hand goes to the pocket over the heart."""
    q1, q2 = ez(t, TAKE, TAKE + .55), ez(t, TAKE + .75, TAKE + 1.35)
    hx, hy = mix(mix(600, 770, q1), 800, q2), mix(mix(480, 235, q1), 265, q2)
    z = mix(1.15, 1.42, ez(t, CUT[15], CUT[16]))
    def hold(cc):
        if q2 > .02 or q1 > .98:
            cc.save(); cc.translate(0, mix(60, 30, q2)); cc.rotate(-.12); cc.translate(0, -70 * q2); photo(cc, .52); cc.restore()
    def d():
        cast(c, SETH, 930, 1150, 1.30, {**life(t, 6, .7), "legs": False, "lean": 1.5 * q1, "head": mix(3, 10, q1), "arm_n": {"hand": (hx, hy), "shape": "fist" if q1 > .9 else "open"}, "arm_f": {"up": 6, "bend": 14}, "hold_n": hold,
             "face": {"look": (mix(.5, .35, q1), mix(.2, .75, q1)), "lid": max(mix(.20, .42, q1), blink(t, 30.7, 32.1)), "brow": (mix(1, 4, q1), -13), "mouth": {"open": 0}}})
    scene(c, STALL_B, 960, mix(545, 575, q1), z, 0, d)


def shot_photo(t, c, k):
    """The photograph fills the picture."""
    last = k == 20
    u = t - CUT[k]
    z = mix(1.0, 1.12, u / 2) if not last else mix(1.12, 1.5, ez(u, 0, 1.6))
    sh = 2.2 * math.sin(t * 11) + 1.5 * math.sin(t * 17)           # his hand trembles
    c.save(); cam(c, 960, 540, z)
    c.save(); c.translate(-700, -700); c.scale(1.7, 1.7); pt(c, STALL_B); c.restore()
    c.save(); c.translate(960, 560); c.scale(4.6, 4.6); c.translate(-672, -290); tint(c, lambda: SETH._p(c, "torso", (0, 0)), (.05, .03, .12, .35)); c.restore()
    c.save(); c.translate(mix(960, 960, 0) + sh, mix(760, 500, over(u / .5, .8) if not last else 1)); c.rotate(-.05 + .004 * sh)
    shadow(c, 10, 330, 520, .3)
    photo(c, 2.55, ((t - CUT[16] - .7) / .8) if not last else None)
    c.restore()
    c.save(); c.translate(480 + sh, mix(1320, 1076, over(u / .5, .8) if not last else 1)); c.scale(2.0, 2.0); c.rotate(math.radians(205)); c.translate(-590, -700)
    tint(c, lambda: P.put_part(c, SETH, "fore_fist"), DUSK); c.restore()
    c.restore()
    if last:
        fl = 1 if t < OFF - .75 else (.15 if math.sin(t * 60) > .2 else .8)
        c.set_source_rgba(0, 0, 0, max(1 - fl, .5 * ez(t, w_(9, 1) + .5, OFF))); c.paint()


def _pp(c, who, n):
    s, o = who.part[n]
    c.save(); c.translate(*o); P.put(c, s); c.restore()


P.put_part = _pp
DROP = CUT[18] + .10
LAND = w_(8, 2) + .28


def shot_shock(t, c, k):
    see = ez(t, CUT[17] + .85, CUT[17] + 1.05)
    z = mix(1.12, 1.24, ez(t, CUT[17], CUT[17] + .8)) + .30 * see
    lookp = ez(t, CUT[17] + .1, CUT[17] + .7)
    slip = ez(t, CUT[18] - .55, CUT[18])
    def d():
        cast(c, SETH, 1430, 1160, 1.18, {**life(t, 6, .7), "legs": False, "flip": True, "head": 9, "arm_n": {"hand": (850, 300), "shape": "fist"}, "arm_f": {"up": 6, "bend": 14}, "hold_n": lambda cc: (cc.save(), cc.scale(-1, 1), cc.translate(-40, -60), photo(cc, .50), cc.restore()),
             "face": {"look": (.3, .75), "lid": max(.40, blink(t, 35.6)), "brow": (3, -13)}})
        cast(c, GOLU, mix(540, 610, lookp), 1170, 1.18, {**life(t, 1), "legs": False, "lean": mix(2, 9, lookp) - 13 * see, "head": mix(0, 9, lookp) - 12 * see + (1.6 * math.sin(t * 38) * see), "arm_f": arms({"up": 18, "bend": 40}, {"up": 46, "bend": 120}, see),
             "arm_n": {"up": mix(38, 26, see), "bend": mix(92, 74, see), "shape": "fist" if slip < .5 else "open"}, "hold_n": hold_phone(12 + 26 * slip),
             "face": {"look": (.8, mix(.0, .55, lookp)), "lid": blink(t, CUT[17] + .80), "brow": (mix(1, 15, see), -9 * see - 2), "wide": 1 + .32 * see, "iris": 1 - .12 * see, "mouth": {"open": .62 * see, "wide": .8, "smile": -.4}, "sweat": 3 * (see > .5), "t": t}})
    scene(c, STALL_B, mix(960, 760, see), mix(560, 500, see), z, .5 * see * math.sin(t * 20) * math.exp(-max(0, t - CUT[17] - 1) * 4), d)


def shot_drop(t, c, k):
    u = min(1, max(0, (t - DROP) / (LAND - DROP)))
    v = t - LAND
    e = u * u
    cy = mix(610, 900, ez(t, DROP + .05, LAND))
    sh = 18 * math.exp(-v * 7) * math.sin(v * 90) if v > 0 else 0
    def d():
        bk = ez(v, .05, .3) if v > 0 else 0
        cast(c, GOLU, 700 - 60 * bk, 925, .95, {**life(t, 1), "near": (2 - 8 * bk, 4 + 8 * bk), "arm_n": {"up": 26, "bend": 30 + 8 * math.sin(t * 20)}, "arm_f": {"up": 20, "bend": 40}, "face": {"wide": 1.5}})
        x, y = mix(905, 1010, u), mix(420, 900, e)
        if v > 0:
            hop = 46 * abs(math.sin(v * 8)) * math.exp(-v * 6)
            y = 900 - hop
            for i in range(3):
                q = v * 1.8 - i * .18
                if 0 < q < 1:
                    c.save(); c.translate(1010, 910); c.scale(1, .22); c.arc(0, 0, 60 + 230 * q, 0, 7); c.restore(); c.set_source_rgba(1, .92, .8, .6 * (1 - q)); c.set_line_width(5); c.stroke()
            for i in range(14):
                an = math.pi * (1 + (i + .5) / 14); r = 330 + (i * 97) % 300
                if v < .5:
                    c.save(); c.translate(1010 + math.cos(an) * r * v, 900 + math.sin(an) * r * v + 1100 * v * v); c.rotate(v * 14 + i); c.move_to(-7, -5); c.line_to(8, -3); c.line_to(1, 8); c.close_path(); c.set_source_rgba(.75, .9, 1, 1 - v * 2); c.fill(); c.restore()
        shadow(c, 1010, 908, 40 + 60 * u, .5 * u)
        c.save(); c.translate(x, y); c.rotate(mix(.2, 7.35, u) if v < 0 else 7.35 + .5 * math.exp(-v * 6) * math.sin(v * 16)); c.scale(1, mix(1, .62, ez(t, LAND - .1, LAND))); cell(c, .92, v > 0); c.restore()
    scene(c, STALL, 960 + sh, cy, 1.55, 0, d)


def shot_two(t, c, k):
    u = t - CUT[19]
    z = mix(1.42, 1.0, ez(u, 0, 2.4))
    def d():
        fl = 1 if math.sin(t * 21) + math.sin(t * 13.7) > -1.2 else .3
        cast(c, SETH, 1180, 1030, .62, {**life(t, 6, .7), "flip": True, "head": 9, "arm_n": {"hand": (850, 310), "shape": "fist"}, "hold_n": lambda cc: (cc.save(), cc.translate(0, -60), photo(cc, .5), cc.restore()), "face": {"look": (.3, .75), "lid": max(.40, blink(t, 40.4)), "brow": (3, -13)}})
        cast(c, GOLU, 760, 1030, .62, {**life(t, 1), "lean": -3, "head": 3 + 1.2 * math.sin(t * 30), "arm_n": {"up": 14, "bend": 26}, "arm_f": {"up": 46, "bend": 124}, "face": {"look": (.8, .35), "brow": (13, -10), "wide": 1.28, "iris": .92, "mouth": {"open": .5, "wide": .8, "smile": -.4}, "sweat": 3, "t": t}})
        glow(c, GLOW, 1600, 130, 5, .5 * fl)
    scene(c, STALL, mix(1000, 960, ez(u, 0, 2)), mix(700, 545, ez(u, 0, 2.4)), z, 0, d)


def tag(c, s, x, y, k, rot=-4):
    if k <= .01:
        return
    q = txt(s, 96, "#ffffff", "#7a1010", 2)
    w, h = q.get_width() + 70, q.get_height() + 40
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    c.rectangle(-w / 2 + 9, -h / 2 + 11, w, h); c.set_source_rgba(0, 0, 0, .35); c.fill()
    c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(.80, .12, .10); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.stroke()
    c.restore()
    word(c, q, x, y, k, rot)


SHOT = [shot_gap, shot_guide, shot_price, shot_gap, shot_over, shot_reveal, shot_reveal, shot_beg, shot_tail, shot_seth, shot_cop, shot_cop, shot_gap, shot_fall, shot_why, shot_pocket, shot_photo, shot_shock, shot_drop, shot_two, shot_photo]
LOGO = txt("KISSA FILES", 34, "#ffffff", "#140a06", 5)
NOTE = txt("सच्ची घटना से प्रेरित  •  किरदार काल्पनिक", 34, "#ffffff", "#140a06", 5)


def frame(i):
    t = i / FPS
    a = np.zeros((H, W, 4), np.uint8)
    if t >= OFF:
        return a[..., :3]
    s = cairo.ImageSurface.create_for_data(memoryview(a).cast('B'), cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s)
    k = max(j for j in range(len(CUT)) if t >= CUT[j] - 1e-6)
    c.save(); SHOT[k](t, c, k); c.restore()
    if 0 <= t - SLAM < .07:
        c.set_source_rgba(1, .95, .8, .8 * (1 - (t - SLAM) / .07)); c.paint()
    P.put(c, VIG, 1, .55)
    if t < 3.1:
        word(c, NOTE, 40 + NOTE.get_width() / 2, 58, 1, 0, .85 * ez(t, .1, .4) * (1 - ez(t, 2.7, 3.1)))
    word(c, LOGO, W - 40 - LOGO.get_width() / 2, 58, 1, 0, .75)
    for n, q in enumerate(VO.caps):
        for g0, g1, sent in q:
            if g0 <= t < g1:
                u = min(1, (t - g0) / .12)
                word(c, txt(sent, 60, COL.get(n, "#ffffff"), "#120805", 9), W / 2, 1000 + 12 * (1 - u), .94 + .06 * u, 0, u)
    s.flush()
    return a[..., :3]


FX = [("creak1", .05, 1.1, 0), ("rolling", .2, .5, 0, 1.4), ("creak2", 1.3, 1.0, .2), ("whoosh-medium-medium", CUT[2] - .12, .4, 0), ("money-register", w_(0, 2) + .40, .7, -.2), ("reverse-whoosh-medium-strong", SLAM - .72, .5, 0), ("cinematic-slam-big", SLAM, 1.2, 0),
      ("impact-heavy-hard", SLAM, .9, 0), ("metal_falling_01", SLAM + .2, .5, .2), ("bass-rumble-medium", 6.2, .7, 0), ("creak3", 7.2, .9, .2), ("metal_hit_03", 7.9, .4, .3), ("whoosh-slow-medium", 8.8, .5, 0), ("reverse-whoosh-medium-strong", CUT[6] - .72, .7, 0),
      ("boom-hit-strong", CUT[6] + .05, 1.0, 0), ("digital-scan-clear", 11.6, .15, .3), ("whoosh-fast-medium", CUT[7] - .05, .5, -.3), ("swish-medium", w_(3, 1) - .02, .5, .2), ("swish-medium", w_(3, 2) + .16, .5, .3), ("whoosh-medium-hard", CUT[8] - .1, .6, -.2), ("creak2", CUT[8] + .5, 1.0, -.2),
      ("metal_hit_05", CUT[8] + 1.95, 1.1, -.3), ("bass-sub-drop-medium", CUT[9], .7, 0), ("heartbeat", 17.7, .8, 0, 3.1), ("cloth1", w_(4, 1) + .15, .6, 0)] + \
     [("footstep_concrete_00%d" % (i % 5), CUT[10] + .05 + i * .23, .7, -.3 + .1 * i) for i in range(6)] + [("time-clock", 22.4, .8, 0, 1.2), ("swish-medium", CUT[11], .6, .2), ("creak1", CUT[12], 1.2, 0), ("creak3", CUT[12] + .6, .9, 0), ("whoosh-fast-medium", CUT[13] + .2, .5, 0),
      ("impact-heavy-hard", HIT[2], 1.2, 0), ("boom-hit-strong", HIT[2], .8, 0), ("metal_falling_02", HIT[2] + .1, .4, 0), ("footstep_concrete_001", 26.9, .5, -.2), ("footstep_concrete_003", 27.3, .5, -.1), ("bass-sub-drop-medium", CUT[15], .6, 0), ("cloth2", TAKE + .1, .9, 0), ("foley-paper-slide", TAKE + .8, .9, 0),
      ("shimmer-medium-soft", CUT[16] + .3, .4, 0), ("reverse-whoosh-medium-strong", CUT[17] + .15, .6, 0), ("boom-hit-strong", CUT[17] + .92, 1.0, 0), ("whoosh-slow-medium", DROP, .6, 0), ("impact-heavy-hard", LAND, .8, 0), ("Ceramic Bowl 3", LAND, .8, 0), ("heartbeat", 39.0, .9, 0, 3.0), ("cinematic-slam-big", OFF - .03, 1.3, 0)]


def mix_film(out):
    q = score.Score(END)
    low = lambda a, b, n=26, g=.42: [q.play("contrabass", n + (0, 1)[j % 2], a + j * 1.45, g, dur=1.6) for j in range(int((b - a) / 1.45))]
    q.chase(.1, SLAM - .15, .17, .9)
    q.mute(SLAM - .12, SLAM + .1)
    low(5.6, 8.9, 26, .5)
    q.chase(8.9, CUT[6] - .1, .17, .8)
    q.hit(CUT[6] + .05, 1.2)
    q.chase(12.5, 17.2, .155, 1.2)
    q.mute(17.25, 17.5)
    low(17.6, 21, 26, .4)
    for n, t in ((62, 17.9), (65, 19.0), (61, 20.1)):
        q.play("acoustic_grand_piano", n, t, .32)
    q.chase(21.0, HIT[2] - .1, .17, 1.05)

    low(26.8, 29.8, 24, .4)
    for n, t in ((57, 30.2), (60, 31.2), (64, 32.2), (62, 33.1), (57, 34.0)):
        q.play("acoustic_grand_piano", n, t, .36)
    q.shiver(CUT[17], LAND - .1, (50, 51, 57), .16)
    q.mute(LAND - .08, LAND + .35)
    low(38.9, 42, 24, .5)
    q.shiver(40.6, OFF, (50, 51, 57), .16)
    q.hit(OFF - .02, 1.3)
    sound_mix(out, VO.y, FX, np.tanh(2.6 * q.done()) * .60, END, .42, 2.6)


if __name__ == "__main__":
    film(frame, OUT, END, mix_film)
