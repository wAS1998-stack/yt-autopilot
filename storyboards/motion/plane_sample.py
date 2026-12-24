"""The biryani seller's aeroplane, 35 second sample. Usage: plane_sample.py <recordings> <out folder> [times to look at]"""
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
from stage import *                                           # noqa: the stage is this film's language
from stage import _g

REC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
END = 35.4
TEXT = [s["narration"] for s in json.load(open(ROOT / "storyboards/09-plane-sample.json"))["scenes"]]
T0 = [.45, 6.45, 9.0, 12.45, 16.95, 20.75, 25.75, 30.65]
CUT = [0, 6.15, 8.8, 12.25, 16.8, 20.6, 25.55, 30.45, 33.35, END]
HITS = 7.62                                                   # the moment the nose meets the bridge
VO = Voice(REC, [(f"{i:02d}_0", t) for i, t in enumerate(T0)], TEXT, END)
WHO = {2: "#ffd84a", 4: "#ffd84a", 5: "#ff9a7a"}

ROAD, FIELD, FIELD_B, FRONT, FRONT_B = bg("plane/road"), bg("plane/field"), bg("plane/field", 12, .92), bg("plane/front"), bg("plane/front", 13, .9)
TRUCK = cut("plane/plane")
_tr = cv2.imread(str(A / "plane/plane.png"), -1)
WHEELS = [(216, 716, 34), (294, 716, 34), (373, 716, 34), (452, 716, 34), (534, 716, 34), (1167, 712, 39), (1254, 712, 39), (1422, 712, 37)]
TYRE = []
for x_, y_, r_ in WHEELS:
    q_ = _tr[y_ - r_:y_ + r_, x_ - r_:x_ + r_].copy()
    yy_, xx_ = np.mgrid[-r_:r_, -r_:r_] + .5
    q_[..., 3] = (np.clip(r_ - 1 - np.hypot(xx_, yy_), 0, 1) * 255).astype(np.uint8)
    TYRE.append(P.surf(P.grow(q_)))
DECK, PIER = cut("plane/bridge", 8, 158, 1530, 306), cut("plane/bridge", 30, 306, 296, 866)
CROWD = [cut("plane/crowd", x - 4, y - 4, x + w + 4, y + h + 4) for x, y, w, h in ((25, 286, 201, 542), (264, 198, 266, 632), (512, 328, 242, 501), (783, 288, 240, 541), (1032, 334, 184, 496), (1263, 252, 257, 578))]
OLD, YOUNG, LADY, TEA, BOY, COP = range(6)
GOLU, OWNER = P.Puppet(str(A / "golu.png"), P.GOLU), P.Puppet(str(A / "owner.png"), P.OWNER)
_f = cv2.imread(str(A / "plane/field.png"))[60:640, 180:1330]
_f = cv2.convertScaleAbs(cv2.multiply(_f, np.array([[[1.0, .72, .55]]]).repeat(580, 0).repeat(1150, 1), scale=.62, dtype=cv2.CV_8U), alpha=1.0)
DREAM = P.surf(np.dstack([cv2.resize(_f, None, fx=1.2, fy=1.2, interpolation=cv2.INTER_CUBIC), np.full((696, 1380), 255, np.uint8)]))
def _biryani():
    """The bowl of plain rice becomes biryani: saffron, white and brown grains, mint, and a leg piece on top."""
    from stage import _pr
    x, y, w, h = BOX[RICE]
    a = P.grow(_pr[y - 4:y + h + 4, x - 4:x + w + 4])
    m = ((a[..., :3].min(2) > 135) & (np.arange(len(a))[:, None] < len(a) * .60)).astype(np.float32)
    m = cv2.GaussianBlur(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9))), (0, 0), 1.5)[..., None]
    n = cv2.resize(np.random.default_rng(3).random((len(a) // 13, a.shape[1] // 20), np.float32), (a.shape[1], len(a)), interpolation=cv2.INTER_CUBIC)[..., None]
    col = np.where(n > .62, (190, 225, 250), np.where(n > .22, (40, 160, 250), (40, 95, 190))) / 255.
    a = a.copy()
    a[..., :3] = np.clip(a[..., :3] * (1 - m + m * col), 0, 255)
    g = np.random.default_rng(5)
    for _ in range(15):
        px, py = int(g.uniform(.2, .8) * a.shape[1]), int(g.uniform(.16, .5) * len(a))
        if m[py, px, 0] > .9:
            cv2.ellipse(a, (px, py), (13, 7), float(g.uniform(0, 180)), 0, 360, (50, 140, 60, 255), -1, cv2.LINE_AA)
    return P.surf(a)


BIR = _biryani()


def biryani(c, x, y, k, rot=0):
    if k < .01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(rot))
    c.scale(k, k)
    prop(c, LEG, 30, -118, .62, -24)
    c.translate(-BIR.get_width() / 4, -BIR.get_height() / 4)
    P.put(c, BIR, .5)
    c.restore()


_bl = np.zeros((200, 200, 4), np.uint8)
_bl[..., 0], _bl[..., 1], _bl[..., 2], _bl[..., 3] = 255, 90, 20, (_g * 255).astype(np.uint8)
BLUE = P.surf(_bl)
NIGHT = (.03, .05, .20, .40)
PH = [-60, 205]
HD = [-140, 290]


def glow(c, s, x, y, k, a):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.translate(-100, -100)
    c.set_operator(cairo.OPERATOR_ADD)
    P.put(c, s, 1, a)
    c.restore()


def truck(c, roll, lamps=1.0, bump=0.0, tilt=0.0):
    """In the drawing's own coordinates: ground at y 752, front of the cab at x 1510. roll: metres of road the wheels have turned."""
    c.save()
    c.translate(700, 752)
    c.rotate(math.radians(tilt))
    c.translate(-700, -752 + bump)
    P.put(c, TRUCK, .5)
    c.restore()
    for (x, y, r), s in zip(WHEELS, TYRE):
        c.save()
        c.translate(x, y)
        c.rotate(roll / r)
        c.translate(-r, -r)
        P.put(c, s, .5)
        c.restore()


def lamps(c, a, t):
    """Light of the headlamps on the road."""
    a *= .92 + .08 * math.sin(t * 31)
    c.save()
    g = cairo.LinearGradient(1500, 0, 2250, 0)
    g.add_color_stop_rgba(0, 1, .86, .45, .55 * a)
    g.add_color_stop_rgba(1, 1, .8, .4, 0)
    c.move_to(1500, 668)
    c.line_to(2250, 560)
    c.line_to(2250, 800)
    c.line_to(1500, 696)
    c.close_path()
    c.set_source(g)
    c.fill()
    c.restore()
    glow(c, GLOW, 1504, 682, .9, a)


def person(c, i, x, y, k, t, seed=0):
    s = CROWD[i]
    w, h = s.get_width() / 2, s.get_height() / 2
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(.8 * math.sin(t * 1.7 + seed)))
    c.scale(k, k * (1 + .006 * math.sin(t * 3 + seed)))
    c.translate(-w / 2, -h)
    P.put(c, s, .5)
    c.restore()


def dust(c, x, y, u, n=14, size=1.6, seed=0):
    """A burst that starts at u = 0."""
    if u <= 0:
        return
    for i in range(n):
        q = min(1, u / (1.1 + .5 * ((i * 37) % 10) / 10))
        a = i * 2.4 + seed
        r = 30 + (60 + 230 * ((i * 53) % 10) / 10) * (1 - (1 - q) ** 2)
        c.save()
        c.translate(x + math.cos(a) * r, y + math.sin(a) * r * .5 + 60 * q * q)
        k = size * (.4 + 1.1 * q)
        c.scale(k, k)
        c.translate(-100, -100)
        P.put(c, PUFF, 1, .34 * (1 - q) * min(1, q * 7))
        c.restore()


def stones(c, x, y, u, n=16, seed=0):
    if u <= 0:
        return
    for i in range(n):
        vx, vy = (((i * 71 + seed) % 100) / 100 - .62) * 620, -(((i * 37 + seed) % 100) / 100) * 330 + 60
        yy = y + vy * u + 900 * u * u
        if yy > 752:
            continue
        r = 6 + (i * 29) % 15
        c.save()
        c.translate(x + vx * u, yy)
        c.rotate(u * (6 + i % 5) * (1 if i % 2 else -1))
        c.move_to(-r, -r * .4)
        c.line_to(r * .2, -r)
        c.line_to(r, r * .2)
        c.line_to(r * .1, r * .9)
        c.close_path()
        c.set_source_rgba(.55, .52, .47, 1)
        c.fill_preserve()
        c.set_source_rgba(.13, .09, .07, 1)
        c.set_line_width(3.5)
        c.stroke()
        c.restore()


def bulbs(c, pts, t, k=1.0):
    c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.set_source_rgba(.1, .06, .04, 1)
    c.set_line_width(4)
    c.stroke()
    for i, (x, y) in enumerate(pts):
        on = .65 + .35 * math.sin(t * 6 + i * 2.1)
        glow(c, GLOW, x, y + 8, .42 * k, on)
        c.arc(x, y + 8, 8, 0, 7)
        c.set_source_rgba(*P.hexc(("#ffd84a", "#ff7a4a", "#7ae08a")[i % 3]))
        c.fill()


def phone(q):
    """In the hand's own coordinates."""
    q.save()
    q.translate(34, -26)
    q.rotate(math.radians(16))
    q.rectangle(-31, -110, 62, 128)
    q.set_source_rgba(.12, .13, .17, 1)
    q.fill_preserve()
    q.set_source_rgba(.03, .02, .02, 1)
    q.set_line_width(7)
    q.stroke()
    q.restore()


# ---------- the shots; t is film time
def shot_road(c, t):
    z = mix(1.12, 1.0, ez(t, 0, 5.8))
    cx = mix(860, 960, ez(t, 0, 5.8))
    back(c, ROAD, cx, 560, z, 1.0, -90)
    c.save()
    cam(c, cx, 560, z)
    u = min(1, max(0, (t - 1.2) / 4.95))
    x = mix(-1720, 270, u)                                        # it needs a long time to come in, it is that big
    k = 1.06
    glow(c, GLOW, x + 1500 * k, 905, 3.4, .55 * ez(t, .8, 1.8))
    c.save()
    c.translate(x, 958 - 752 * k)
    c.scale(k, k)
    b = 2.2 * math.sin(t * 13) + 1.5 * math.sin(t * 21)
    lamps(c, ez(t, .8, 1.8), t)
    shadow(c, 860, 752, 720, .55)
    tint(c, lambda: truck(c, x / k, bump=b), NIGHT)
    glow(c, GLOW, 1504, 682, .8, 1)
    c.restore()
    for i, px, s in ((OLD, 120, .74), (BOY, 285, .70)):             # people by the road stop and stare
        tint(c, lambda i=i, s=s, px=px: person(c, i, px, 1150, s, t, i), (.02, .03, .14, .50))
    c.restore()


def shot_crash(c, t):
    u = t - CUT[1]
    h = t - HITS
    dx = -760 * (1 - min(1, (u + .02) / (HITS - CUT[1]))) if h < 0 else -26 * math.exp(-h * 5) * math.sin(h * 16)
    sh = 0 if h < 0 else 26 * math.exp(-h * 5.5)
    z = mix(1.20, 1.42, ez(u, 0, 1.45)) + (0 if h < 0 else .16 * math.exp(-h * 6) + .10 * ez(h, .2, 1.2))
    cx, cy = mix(1050, 1180, ez(u, 0, 1.4)) + sh * math.sin(t * 95), mix(560, 540, ez(u, 0, 1.4)) + sh * math.cos(t * 83)
    back(c, ROAD, cx - dx * .12 - 220, 560, z, .8, -60)
    c.save()
    cam(c, cx, cy, z, 0 if h < 0 else 1.1 * math.exp(-h * 6) * math.sin(h * 40))
    c.save()                                                          # the far pillar stands behind the truck
    c.translate(1330, 470)
    c.scale(1.2, .51)
    tint(c, lambda: P.put(c, PIER, .5), (.02, .03, .14, .55))
    c.restore()
    c.save()
    c.translate(dx, 0)
    lamps(c, 1, t)
    shadow(c, 860, 752, 720, .5)
    tilt = 0 if h < 0 else -1.2 * math.exp(-h * 4) * math.cos(h * 15)
    tint(c, lambda: truck(c, dx * (1 if h < 0 else .3), bump=2 * math.sin(t * 15) * (h < 0), tilt=tilt), NIGHT)
    glow(c, GLOW, 1504, 682, .8, 1)
    c.restore()
    c.save()                                                          # and the bridge lies across its way
    c.translate(1226, 297 + (3 * math.sin(h * 60) * math.exp(-h * 7) if h > 0 else 0))
    c.scale(1.25, 1.25)
    tint(c, lambda: P.put(c, DECK, .5), (.02, .03, .12, .38))
    c.restore()
    if h > 0:
        cr = ez(h, 0, .25)
        c.set_source_rgba(.08, .05, .04, 1)
        c.set_line_width(5)
        for pts in (((1236, 474), (1262, 448), (1254, 424), (1284, 396)), ((1262, 448), (1312, 440), (1330, 412))):
            c.move_to(*pts[0])
            for a in pts[1:]:
                c.line_to(mix(pts[0][0], a[0], cr), mix(pts[0][1], a[1], cr))
            c.stroke()
        for i in range(14):                                          # sparks
            a, v = 2.2 + i * .25, 300 + (i * 67) % 260
            if h < .45:
                x, y = 1236 + math.cos(a) * v * h, 474 - math.sin(a) * v * h + 500 * h * h
                c.move_to(x, y)
                c.line_to(x - math.cos(a) * 26, y + math.sin(a) * 26)
                c.set_source_rgba(1, .85, .35, 1 - h / .45)
                c.set_line_width(5)
                c.stroke()
        stones(c, 1240, 474, h)
        dust(c, 1236, 470, h)
    c.restore()
    if 0 <= h < .07:
        c.set_source_rgba(1, .95, .8, .75 * (1 - h / .07))
        c.paint()
    word(c, txt("धड़ाम!", 250, "#ffd02e", "#7a1408", 22), 560, 300, pop(h, .04) * (1 - ez(h, .95, 1.1)), -7 + 2 * math.sin(t * 30) * math.exp(-max(0, h) * 4))


def shot_call(c, t):
    u = t - CUT[2]
    z = mix(1.02, 1.12, u / 3.4)
    back(c, FRONT_B, 860, 520, z * 1.1, .7, -80)
    glow(c, BLUE, 330, 640, 6, .5 * max(0, math.sin(t * 9)))
    c.save()
    cam(c, 960, 540, z, .8 * math.sin(u * 2.4))
    j = abs(math.sin(u * 8.5)) * 16
    m = VO.lips(t, -.5)
    g = VO.loud(t)
    wave = math.sin(u * 11)
    if t > VO.span[2][1]:
        m = {"open": .25, "smile": -.8, "wide": .8}
    tint(c, lambda: GOLU.draw(c, 960, 1090 - j, 1.18, {
        "legs": False, "lean": 3 * math.sin(u * 4.3), "head": -4 + 5 * math.sin(u * 5.1) + 5 * g, "breath": .02 * math.sin(u * 11),
        "arm_n": {"up": PH[0], "bend": PH[1]}, "hold_n": phone,
        "arm_f": {"up": 96 + 26 * wave, "bend": 40 - 20 * wave},
        "face": {"look": (.5 * math.sin(u * 3.7), -.1), "lid": blink(u, 1.5, 2.7), "brow": (18, -8), "pupil": .72, "mouth": m}}), (.03, .05, .22, .16))
    for i in range(3):                                                # sweat flies off
        q = (u * 1.5 + i / 3) % 1
        c.arc(1215 + 110 * q + i * 16, 350 - 90 * q + 190 * q * q + i * 40, 11 * (1 - q * .5), 0, 7)
        c.set_source_rgba(.62, .88, 1, .95 * (1 - q))
        c.fill()
    c.restore()


def shot_field(c, t):
    u = t - CUT[3]
    z = mix(1.0, 1.10, u / 4.5)
    cx = mix(900, 1000, ez(u, 0, 4.2))
    back(c, FIELD, cx, 540, z, 1.0, -50)
    c.save()
    cam(c, cx, 540, z)
    no = VO.caps[3][2][0] if len(VO.caps[3]) > 2 else 14.6
    q = pop(t, 13.75)
    if t < 15.0:
        word(c, txt("AIRLINE?", 130, "#ffffff", "#1a3a66", 14), 760, 250, q * (1 - ez(t, 14.85, 15.0)), -3)
        k = ez(t, 14.25, 14.45)
        if k > 0:
            c.set_source_rgba(.84, .10, .09, 1 - ez(t, 14.85, 15.0))
            c.set_line_width(26)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(480, 330)
            c.line_to(mix(480, 1040, k), mix(330, 170, k))
            c.stroke()
    come = ez(t, 14.75, 15.25)
    if come > 0:
        ph = u * 9
        x = mix(2150, 1470, come)
        shadow(c, x, 1050, 150, .35 * come)
        OWNER.draw(c, x, 1046 - 8 * abs(math.sin(ph)) * (1 - come), .73, {
            "flip": True, "near": (4, 4), "far": (-4, 4), "lean": 2 + 1.4 * math.sin(u * 2), "head": -2 + 3 * math.sin(u * 2.7), "breath": .008 * math.sin(u * 3),
            "arm_n": {"hand": (1030, 210 + 6 * math.sin(u * 5))}, "arm_f": {"hand": (1075, 235 + 6 * math.sin(u * 5))}, "hold_n": lambda g: biryani(g, 10, -72, .78),
            "face": {"look": (.8, -.05), "lid": max(.22, blink(u, 3.3)), "brow": (10, -5), "mouth": {"open": 0, "smile": 1.35, "wide": 1.15}}})
        steam(c, x - 190, 640, t, 4, .6, .5)
    word(c, txt("बिरयानी वाला!", 150, "#ffd02e", "#7a1408", 18), 640, 270, pop(t, 15.35), -4)
    c.restore()


def shot_shock(c, t):
    u = t - CUT[4]
    a = VO.caps[4]
    two = next((q[0] for q in a if "बिरयानी" in q[2]), t)
    z = mix(1.0, 1.16, ez(u, 0, 3.6)) + .08 * math.exp(-u * 9)
    back(c, FIELD_B, 700, 500, z * 1.15, .7, -60)
    c.save()
    cam(c, 930, 540, z)
    m = VO.lips(t, .1)
    g = VO.loud(t)
    if t > VO.span[4][1]:
        m = {"open": .8, "smile": -.2, "wide": .8}
    b = ez(t, two - .15, two + .15)
    hop = 60 * abs(math.sin(min(1, u / .38) * math.pi)) if u < .38 else 0
    GOLU.draw(c, 640, 1060 - hop, 1.16, {
        "legs": False, "lean": mix(-7, 6, b) + 1.5 * math.sin(u * 6), "head": mix(-7, 5, b) + 6 * g, "breath": .02 * math.sin(u * 9),
        "arm_n": {"up": mix(HD[0], 58, b) + 5 * math.sin(u * 14), "bend": mix(HD[1], 72, b)},
        "arm_f": {"up": mix(166, 82, b) + 7 * math.sin(u * 14 + 1), "bend": mix(70, 34, b)},
        "face": {"look": (mix(.3, .9, b), mix(-.4, 0, b)), "lid": blink(u, 1.9), "brow": (22, -10), "pupil": .58, "mouth": m}})
    k = pop(t, VO.span[4][0] + .15)
    word(c, txt("₹75 लाख", 180, "#ffd02e", "#7a1408", 20), 1375, 360, k * (1 + .04 * math.sin(u * 8)), -5)
    word(c, txt("का plane?!", 120, "#ffffff", "#c4161c", 16), 1390, 530, pop(t, VO.span[4][0] + .75), -5)
    biryani(c, 1390, 810, 1.05 * pop(t, two), 4 * math.sin(u * 6))
    c.restore()


def shot_dream(c, t):
    u = t - CUT[5]
    z = mix(1.0, 1.08, u / 5)
    back(c, FIELD_B, 620, 500, z * 1.15, .7, -60)
    c.set_source_rgba(.10, .04, .02, .30)
    c.paint()
    c.save()
    cam(c, 960, 540, z)
    m = VO.lips(t, .75)
    talk = VO.span[5][0] - .1 < t < VO.span[5][1]
    if not talk or VO.loud(t) < .08:
        m = {"open": 0, "smile": 1.25, "wide": 1.1}
    pt = ez(t, 23.1, 23.5)
    OWNER.draw(c, 430, 1210, 1.36, {
        "legs": False, "lean": 2 + 2 * math.sin(u * 1.7), "head": 3 * math.sin(u * 2.6) + 4 * VO.loud(t) - 4 * pt, "breath": .008 * math.sin(u * 3),
        "arm_n": {"hand": (mix(850, 900, pt), mix(370, 340, pt))}, "arm_f": {"up": mix(36, 96, pt) + 5 * math.sin(u * 5), "bend": mix(66, 30, pt)},
        "face": {"look": (.8, mix(.05, -.35, pt)), "lid": max(.26, blink(u, 1.4, 3.9)), "brow": (8 + 6 * math.sin(u * 4), -5), "mouth": m}})
    k = pop(t, 22.95, .4)                                              # his dream: the plane at night, full of light
    if k > .02:
        for x, y, r in ((800, 560, 20), (858, 505, 32)):
            c.arc(x, y, r * k, 0, 7)
            c.set_source_rgba(1, .97, .88, 1)
            c.fill_preserve()
            c.set_source_rgba(.17, .09, .05, 1)
            c.set_line_width(7)
            c.stroke()
        c.save()
        c.translate(1370, 385)
        c.scale(k, k)
        c.save()
        c.scale(466, 318)
        c.arc(0, 0, 1, 0, 7)
        c.restore()
        c.set_source_rgba(1, .97, .88, 1)
        c.fill_preserve()
        c.set_source_rgba(.17, .09, .05, 1)
        c.set_line_width(9)
        c.stroke()
        c.save()
        c.scale(444, 296)
        c.arc(0, 0, 1, 0, 7)
        c.restore()
        c.clip()
        c.translate(-560 - 12 * (u - 2.3), -318)
        c.save()
        c.scale(.93, .93)
        P.put(c, DREAM, 1)
        c.restore()
        on = ez(t, 23.5, 24.1)
        if on > 0:
            bulbs(c, [(175 + i * 80, 150 + 26 * math.sin(i * math.pi / 2) ** 2 + i * 4) for i in range(11)], t, on)
            glow(c, GLOW, 480, 330, 3.6, .35 * on)
            word(c, txt("RESTAURANT", 74, "#ffd84a", "#7a1408", 10), 570, 520, pop(t, 23.75), -2)
        c.restore()
        for i, it in enumerate((RICE, CURRY, LEG)):
            q = (1010 + i * 330, 770 + 10 * math.sin(t * 3 + i), (.62, .55, .62)[i] * pop(t, 24.0 + i * .12), 5 * math.sin(t * 2 + i))
            biryani(c, *q) if it == RICE else prop(c, it, *q)
    c.restore()


def shot_stuck(c, t):
    u = t - CUT[6]
    up = ez(t, 28.1, 28.9)
    z = mix(1.0, 1.12, ez(u, 0, 2.4)) + .55 * up + .05 * ez(t, 28.9, 30.45)
    rum = 5 * up * math.sin(t * 47)
    cx, cy = mix(960, 975, up) + rum, mix(590, 250, up) + rum * .6
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-cx, -cy - 90)
    P.put(c, FRONT, 1)
    bl = max(0, math.sin(t * 8.5))
    glow(c, BLUE, 340, 850, 4.6, .75 * bl)
    glow(c, BLUE, 340, 1120, 3.0, .35 * bl)
    fl = .75 + .25 * math.sin(t * 27) * math.sin(t * 5)
    for x in (797, 1162):
        glow(c, GLOW, x, 870, 2.0, .7 * fl)
    for i in range(16):                                                # dust keeps falling from the crack
        q = (t * (.35 + (i % 5) * .06) + i * .37) % 1
        x = 700 + (i * 97) % 580
        c.save()
        c.translate(x + 10 * math.sin(t + i), 130 + 560 * q)
        s = .10 + .10 * (i % 3) + .18 * up * (i % 4 == 0)
        c.scale(s, s)
        c.translate(-100, -100)
        P.put(c, PUFF, 1, .26 * math.sin(math.pi * q))
        c.restore()
    if up > 0:
        for i in range(9):
            q = ((t - 28.2) * .9 + i * .21) % 1.0
            r = 5 + (i * 7) % 10
            c.rectangle(730 + (i * 83) % 520, 120 + 700 * q * q, r, r)
            c.set_source_rgba(.55, .5, .44, 1)
            c.fill()
    c.restore()
    dy = 700 * up
    c.save()
    cam(c, 960, 540, 1 + .10 * ez(u, 0, 2.4))
    for i, x, s, f in ((COP, 210, 1.02, 0), (YOUNG, 470, .95, 0), (LADY, 1480, .98, 1), (BOY, 1690, .95, 1), (OLD, 1850, .98, 1)):
        c.save()
        c.translate(x, 1190 + dy)
        c.scale(-1 if f else 1, 1)
        tint(c, lambda: person(c, i, 0, 0, s, t, i), (.03, .04, .20, .45))
        c.restore()
    c.restore()
    word(c, txt("लाखों रुपये", 120, "#ffd02e", "#7a1408", 16), 400, 190, pop(t, VO.caps[6][0][0] + .5) * (1 - ez(t, 27.8, 28.0)), -3)
    word(c, txt("हज़ारों किलो!", 130, "#ffffff", "#c4161c", 18), 420, 215, pop(t, 29.15), -3)


def shot_both(c, t):
    u = t - CUT[7]
    z = mix(1.0, 1.14, ez(u, 0, 2.9))
    back(c, FRONT_B, 960, 460, z * 1.12, .6, -40)
    glow(c, BLUE, 330, 640, 6, .5 * max(0, math.sin(t * 9)))
    c.save()
    cam(c, 960, mix(540, 560, u / 2.9), z)
    see = ez(u, 1.35, 1.6)
    lit = (.03, .05, .22, .20)
    tint(c, lambda: OWNER.draw(c, 1400, 1110, 1.16, {
        "legs": False, "flip": True, "lean": 2, "head": mix(-7, 4, see) + 1.2 * math.sin(u * 2), "breath": .010 * math.sin(u * 3), "arm_n": {"hand": (850, 330)}, "arm_f": {"hand": (905, 350)},
        "face": {"look": (mix(.2, .95, see), mix(-.7, .05, see)), "lid": blink(u, .7, 2.3), "brow": (mix(16, 20, see), -8), "pupil": mix(.46, .36, see), "mouth": {"open": .12 * see, "smile": -.75, "wide": .8}}}), lit)
    scr = math.sin(u * 15) * 10
    tint(c, lambda: GOLU.draw(c, 610, 1100, 1.16, {
        "legs": False, "lean": mix(-3, 3, see), "head": mix(-9, 2, see), "breath": .010 * math.sin(u * 4),
        "arm_n": {"hand": (868 + scr, 300)}, "arm_f": {"up": 150 + scr * .5, "bend": 88},
        "face": {"look": (mix(.6, 1, see), mix(-.8, 0, see)), "lid": blink(u, 1.0, 2.1), "brow": (16, -8), "pupil": .75, "mouth": {"open": mix(.35, .12, see), "smile": -.6, "wide": .75}}}), lit)
    c.restore()


def shot_end(c, t):
    u = t - CUT[8]
    c.set_source_rgb(.035, .02, .03)
    c.paint()
    k = 1 + .5 * math.exp(-u * 13) + .02 * u
    word(c, txt("₹75 लाख का plane...", 120, "#ffffff", "#000000", 0), W / 2, 330, k)
    word(c, txt("निकलेगा कैसे?", 250, "#ffd02e", "#7a1408", 18), W / 2, 590, k)
    word(c, txt("KISSA FILES", 54, "#e9d9bd", "#000000", 0), W / 2, 850, 1, 0, ez(u, .5, .9))


SHOT = [shot_road, shot_crash, shot_call, shot_field, shot_shock, shot_dream, shot_stuck, shot_both, shot_end]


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
        for n, q in enumerate(VO.caps):
            caption(c, q, t, WHO.get(n, "#ffffff"))
    if t < .5:
        c.set_source_rgba(0, 0, 0, 1 - t / .5)
        c.paint()
    if t > END - .3:
        c.set_source_rgba(0, 0, 0, (t - END + .3) / .3)
        c.paint()
    return np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4)[..., :3]


FX = [("engine", 1.0, .55, -.6, 5.3), ("horn", 3.1, .30, -.4), ("engine", 6.15, .7, -.2, 1.5), ("metal_slam_01", HITS, 1.2, .1), ("cinematic-slam-big", HITS, 1.2, 0), ("metal_falling_01", HITS + .12, .8, .2),
      ("Good Thunk 1", HITS + .35, .8, .3), ("whoosh-medium-medium", 8.62, .5, 0), ("whoosh-slow-medium", 11.95, .5, 0), ("pop-medium-in", 13.75, .6, -.2), ("swipe-medium-soft", 14.25, .8, -.1),
      ("whoosh-medium-medium", 14.75, .4, .5), ("cinematic-drum-big", 15.35, .8, 0), ("props-shop-bell", 15.45, .5, -.2), ("cinematic-slam-big", 16.9, .8, 0), ("money-register", 17.15, .7, .4), ("pop-medium-in", 19.1, .7, .3),
      ("whoosh-medium-medium", 20.4, .5, 0), ("shimmer-medium-sparkle", 22.9, .6, .4), ("shimmer-short-bright", 23.6, .5, .4), ("cinematic-drum-big", 25.6, .8, 0), ("whoosh-slow-medium", 27.9, .5, 0),
      ("metal_falling_01", 28.6, .4, .1), ("cinematic-slam-big", 29.15, .9, 0), ("wood_hit_03", 31.9, .7, 0), ("cinematic-slam-big", 33.35, 1.1, 0)]


def mix_film(out):
    q = score.Score(END)
    q.mystery(.2, 3.9)
    q.hit(4.3, .7)
    q.chase(4.6, HITS - .25, .19, .9)
    q.mute(HITS - .22, HITS - .02)                                     # one breath of silence before the crash
    q.hit(HITS, 1.2)
    q.chase(8.9, 12.1, .165, .9)
    q.playful(12.4, 15.2, .27)
    q.hit(15.35, .6)
    q.playful(15.6, 16.7, .22)
    q.playful(17.1, 20.4, .18)
    q.sneak(20.7, 22.8, .38)
    q.playful(22.95, 25.4, .24)
    q.hit(25.6, .8)
    q.chase(25.9, 28.0, .19, .8)
    q.chase(28.0, 30.3, .17, 1.2)
    q.mute(30.35, 33.3)
    q.play("timpani", 38, 31.9, .5)
    q.play("timpani", 38, 32.2, .3)
    q.hit(33.37, 1.15)
    q.shiver(33.5, 35.2)
    sound_mix(out, VO.y, FX, q.done(), END)


if __name__ == "__main__":
    print("lines", VO.span)
    film(frame, OUT, END, mix_film)
