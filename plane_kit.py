"""Shots and tools shared by the aeroplane films: the camera, the bridge, the photograph, the phone, cracks, sparks and money cards."""
import math

import cairocffi as cairo
import cv2
import numpy as np

import puppet as P
from plane_props import *                                      # noqa
from stage import *                                            # noqa

V2 = A / "v2"
DUSK = (.10, .04, .20, .13)
pt = lambda c, s: P.put(c, s, 1 / 1.5)


def night(a, k=1.0):
    """Evening paintings become night: the orange sky cools down, the lamps stay warm."""
    b, g, r = [a[..., i].astype(np.float32) for i in range(3)]
    n = np.stack([.70 * b + .10 * g + .22 * r, .06 * b + .46 * g + .10 * r, .06 * b + .06 * g + .46 * r], -1)
    lamp = np.clip((g - 150) / 50, 0, 1)[..., None]
    m = k * (1 - lamp)
    return np.clip(a * (1 - m) + n * m, 0, 255).astype(np.uint8)


def plate(n, y0=None, y1=None, blur=0, dark=0.0):
    a = cv2.imread(str(V2 / f"{n}.png"))[y0:y1, :, :3]
    a = cv2.resize(a, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_CUBIC)
    a = cv2.addWeighted(a, 1.5, cv2.GaussianBlur(a, (0, 0), 2), -.5, 0)
    if dark:
        a = night(a, dark)
    if blur:
        a = cv2.GaussianBlur(a, (0, 0), blur)
    return P.surf(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]))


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


def truck_at(c, x, k, t, moving, tilt=0, img=None, low=0.0, col=(.05, .04, .18, .16)):
    c.save(); c.translate(x, 958 - 752 * k); c.scale(k, k)
    lamps(c, .9, t)
    shadow(c, 860, 752, 720, .5)
    tint(c, lambda: truck(c, x / k, bump=low + (2 * math.sin(t * 15) if moving else .6 * math.sin(t * 40)), tilt=tilt, img=img), col)
    glow(c, GLOW, 1504, 682, .8, 1)
    c.restore()


def deck_at(c, x, y, k, shake=0):
    c.save(); c.translate(x, y + shake); c.scale(k, k)
    tint(c, lambda: P.put(c, DECK, .5), (.05, .04, .14, .18)); c.restore()


_r = cv2.imread(str(A / "plane/road.png"))[..., :3]
_r = cv2.LUT(cv2.resize(_r, (2880, 1920), interpolation=cv2.INTER_CUBIC), np.uint8(255 * (np.arange(256) / 255.) ** .78))
_r = cv2.addWeighted(_r, 1.4, cv2.GaussianBlur(_r, (0, 0), 2), -.4, 0)
ROAD_L = P.surf(np.dstack([_r, np.full(_r.shape[:2], 255, np.uint8)]))
ROAD_N = P.surf(np.dstack([night(_r, .92), np.full(_r.shape[:2], 255, np.uint8)]))
ROAD_H = P.surf(np.dstack([night(_r, .45), np.full(_r.shape[:2], 255, np.uint8)]))


def back15(c, s, cx, cy, z, par=.5, top=-110):                      # the evening road is kept at one and a half size
    zz = 1 + (z - 1) * par
    c.save(); c.translate(W / 2, H / 2); c.scale(zz, zz); c.translate(-W / 2 - (cx - W / 2) * par, -H / 2 - (cy - H / 2) * par + top); c.scale(1 / 1.5, 1 / 1.5)
    c.set_source_surface(s, 0, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); c.restore()


def evening(c, cx, z, dy=-90, par=.8, s=None):
    zz = 1 + (z - 1) * par
    lim = max(0, 960 - 960 / zz - 2) / par
    cx = min(max(cx, 960 - lim), 960 + lim)
    back15(c, s or ROAD_L, cx, 560, z, par, dy)


def bridge_(c, x, t, moving, shake=0, tilt=0, img=None, low=0.0, right=False, col=(.05, .04, .18, .16)):
    """Far pillar, truck, and the deck pressed on the roof of the aeroplane."""
    for px in (1020, 2470) if right else (1020,):
        c.save(); c.translate(px, 676); c.scale(1.2, .51)
        tint(c, lambda: P.put(c, PIER, .5), (.04, .04, .16, .45)); c.restore()
    truck_at(c, x, 1.0, t, moving, tilt, img, low, col)
    deck_at(c, 896, 503, 1.25, shake)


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


def _pp(c, who, n):
    s, o = who.part[n]
    c.save(); c.translate(*o); P.put(c, s); c.restore()


P.put_part = _pp
C1 = [(960, 411), (930, 372), (968, 330), (925, 296), (950, 248), (890, 214), (905, 160), (850, 128), (862, 70), (810, 20)]
C2 = [(925, 296), (870, 286), (838, 250), (780, 246), (742, 205), (690, 206)]
C3 = [(950, 248), (1010, 226), (1040, 180), (1098, 172), (1120, 120), (1180, 96)]

_c = [(22, 157, 609, 286), (677, 243, 422, 199), (1154, 197, 355, 251), (10, 569, 478, 350), (558, 609, 367, 304), (982, 592, 547, 319)]
_v = cv2.imread(str(V2 / "cars.png"), -1)
CARS = [P.surf(P.grow(_v[y - 4:y + h + 4, x - 4:x + w + 4])) for x, y, w, h in _c]
BUS, CAR, AUTO, TRACTOR, BIKE, LORRY = range(6)
