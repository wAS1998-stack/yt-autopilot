"""Thumbnails of the aeroplane story. Usage: thumbs_plane.py <out folder>"""
import math
import sys
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np

import actor as AC
from plane_kit import *                                        # noqa
from plane_cast import *                                       # noqa
from plane_gfx import *                                        # noqa

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SETH, GOLU = AC.Actor(str(V2 / "seth.png"), AC.SETH), AC.Actor(str(V2 / "golu.png"), AC.GOLU)
MUK = AC.Actor(str(V3 / "mukesh.png"), MUKESH)


def rim(c, draw, col=(1, .97, .85), w=9):
    """A bright outline so the person stands out at the size of a stamp."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); q = cairo.Context(s); draw(q); s.flush()
    a = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4)
    m = cv2.GaussianBlur(cv2.dilate(a[..., 3], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * w + 1, 2 * w + 1))), (0, 0), 1.2)
    o = np.zeros((H, W, 4), np.uint8)
    for i, v in enumerate(col[::-1]):
        o[..., i] = (m * v).astype(np.uint8)
    o[..., 3] = m
    g = cairo.ImageSurface.create_for_data(memoryview(o.copy()).cast("B"), cairo.FORMAT_ARGB32, W, H)
    c.set_source_surface(g, 0, 0); c.paint(); c.set_source_surface(s, 0, 0); c.paint()


def scene_(c, x, z, cx, cy, sky=ROAD_L):
    evening(c, 1000, 1.3, 90, .5, sky)
    c.save(); cam(c, cx, cy, z); bridge_(c, x, 1.0, False, col=(1, .8, .5, .04))
    for p in (C1, C2, C3):
        c.save(); c.translate(1080 - 960 * .62, 692 - 411 * .62); c.scale(.62, .62); crack(c, p, 1, 15); c.restore()
    light(c, GLOW, 985, 676, 2.7, .85); spark(c, 1010, 680, 1.23, 1, 60, 1.5); spark(c, 1000, 680, 2.41, 1, 40, 1.2); rubble(c, 1030, 692, 1.7, 1.5, 22, 500, 1000, .8)
    c.restore()


def shocked(q, x=500, y=1335, k=1.86):
    SETH.draw(q, x, y, k, {"legs": False, "head": -5, "lean": -2, "arm_n": {"hand": (644, -138), "elbow": -1}, "arm_f": {"up": 14, "bend": 26}, "face": {"look": (.55, -.35), "brow": (18, -13), "wide": 1.42, "iris": .82, "mouth": {"open": .95, "wide": .95, "smile": -.35}, "sweat": 3, "t": 1.4}})


def big(c, s, x, y, size, col, edge, rot=0, ew=22):
    q = txt(s, size, col, edge, ew); word(c, txt(s, size, "#000000", "#000000", ew + 10), x + 6, y + 10, 1, rot, .55); word(c, q, x, y, 1, rot)


def one(name, f):
    a = np.zeros((H, W, 4), np.uint8); s = cairo.ImageSurface.create_for_data(memoryview(a).cast("B"), cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); f(c); s.flush()
    b = a[..., :3].astype(np.float32); m = b.mean(2, keepdims=True); b = np.clip((m + (b - m) * 1.18 - 128) * 1.06 + 134, 0, 255).astype(np.uint8)
    cv2.imwrite(str(OUT / f"{name}.jpg"), cv2.resize(b, (1280, 720), interpolation=cv2.INTER_AREA), [1, 95])


def A1(c):
    scene_(c, -330, 1.50, 700, 690)
    rim(c, shocked)
    big(c, "₹75 लाख", 1330, 170, 250, "#ffe027", "#7a0a08", -3); big(c, "फँस गए!", 1330, 945, 190, "#ffffff", "#c1120e", -3)


def A2(c):
    scene_(c, -330, 1.58, 700, 690)
    rim(c, shocked)
    big(c, "सिर्फ़ 1 इंच!", 1330, 175, 230, "#ffe027", "#7a0a08", -3)
    c.save(); c.translate(1400, 915); c.rotate(-.05); c.scale(1.35, 1.35); tag(c, "₹75 लाख", 0, 0, 1, 0); c.restore()


def A3(c):
    scene_(c, -330, 1.42, 860, 700)
    rim(c, lambda q: MUK.draw(q, 1660, 1340, 1.56, {"legs": False, "flip": True, "head": -7, "arm_n": {"hand": (1000, 190), "shape": "point"}, "arm_f": {"up": 8, "bend": 40}, "face": {"look": (.6, .1), "brow": (11, 5), "lid": .22, "mouth": {"open": 1, "wide": 1.15, "smile": .9}}}))
    rim(c, lambda q: shocked(q, 440, 1345, 1.66))
    big(c, "घर गिरवी...", 1010, 140, 210, "#ffffff", "#c1120e", -2); big(c, "जहाज़ फँसा!", 1000, 930, 190, "#ffe027", "#7a0a08", -3)


for n, f in (("thumbnail_1", A1), ("thumbnail_2", A2), ("thumbnail_3", A3)):
    one(n, f)
