"""The aeroplane truck, the bridge, the villagers and their dust, shared by the aeroplane films."""
import math

import cairocffi as cairo
import cv2
import numpy as np

import puppet as P
from stage import *                                           # noqa
from stage import _g

ROAD = bg("plane/road")
TRUCK = cut("plane/plane")
_tr = cv2.imread(str(A / "plane/plane.png"), -1)
def _nofin():
    """The same load with the tail fin taken off, as real lorries carry it."""
    a = cv2.imread(str(A / "plane/plane.png"), -1)
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    q = (xx < 330) & (yy < 437 - np.clip(xx - 262, 0, 40) * .18)
    a[q] = 0
    e = (a[..., 3] > 100) & np.roll(q, 4, 0) & (xx < 326)
    a[e, :3] = (14, 22, 42)
    return P.surf(P.grow(a))


TRUCK_NF = _nofin()
WHEELS = [(216, 716, 34), (294, 716, 34), (373, 716, 34), (452, 716, 34), (534, 716, 34), (1167, 712, 39), (1254, 712, 39), (1422, 712, 37)]
TYRE = []
for x_, y_, r_ in WHEELS:
    q_ = _tr[y_ - r_:y_ + r_, x_ - r_:x_ + r_].copy()
    yy_, xx_ = np.mgrid[-r_:r_, -r_:r_] + .5
    q_[..., 3] = (np.clip(r_ - 1 - np.hypot(xx_, yy_), 0, 1) * 255).astype(np.uint8)
    TYRE.append(P.surf(P.grow(q_)))
DECK, PIER = cut("plane/bridge", 8, 158, 1530, 306), cut("plane/bridge", 30, 306, 296, 866)
CROWD = [cut("plane/crowd", x - 4, y - 4, x + w + 4, y + h + 4) for x, y, w, h in ((25, 286, 201, 542), (264, 198, 266, 632), (512, 328, 242, 501), (783, 288, 240, 541), (1032, 334, 184, 496), (1263, 252, 257, 578))]
_cw = cv2.imread(str(A / "plane/crowd.png"), -1)
_cw[420:, 498:540] = 0                                          # the hem of the next woman does not belong to the young man
CROWD[1] = P.surf(P.grow(_cw[194:834, 260:534].copy()))
OLD, YOUNG, LADY, TEA, BOY, COP_ = range(6)
_bl = np.zeros((200, 200, 4), np.uint8)
_bl[..., 0], _bl[..., 1], _bl[..., 2], _bl[..., 3] = 255, 90, 20, (_g * 255).astype(np.uint8)
BLUE = P.surf(_bl)
NIGHT = (.03, .05, .20, .40)


def glow(c, s, x, y, k, a):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.translate(-100, -100)
    c.set_operator(cairo.OPERATOR_ADD)
    P.put(c, s, 1, a)
    c.restore()


def truck(c, roll, lamps=1.0, bump=0.0, tilt=0.0, img=None):
    """In the drawing's own coordinates: ground at y 752, front of the cab at x 1510. roll: metres of road the wheels have turned."""
    c.save()
    c.translate(700, 752)
    c.rotate(math.radians(tilt))
    c.translate(-700, -752 + bump)
    P.put(c, img or TRUCK, .5)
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
