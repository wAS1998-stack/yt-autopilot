"""Thumbnails of the petrol story. Usage: thumbs_petrol.py <out folder>"""
import sys

from thumb_core import HERE, source

exec(source("petrol", HERE / "assets/voices/17-petrol-cut", sys.argv[1]), globals())


def ring_(c, x, y, rx, ry, rot=0, w=22):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, ry / rx); c.arc(0, 0, rx, 0, 7); c.restore()
    c.set_source_rgb(1, 1, 1); c.set_line_width(w + 12); c.stroke_preserve(); c.set_source_rgb(.93, .08, .06); c.set_line_width(w); c.stroke()


def bucket(c, x, y, k, burn=1.0):
    """The bucket with its golden water, on fire."""
    pail(c, x, y, k, .4, 1, .7)
    if burn:
        flame(c, x + 36 * k, water(x, y, k)[1] + 12, burn, 1.35)


def P1(c):                                                      # why does he always want this stick
    loc(c, "petrol:stage", 960, 560, 1.10, None, 0, 7, .62)
    light(c, GLOW, 1010, 560, 11, .75)
    bx, by, bk = 1000, 1010, 2.15; wx, wy = water(bx, by, bk)
    rim(c, lambda q: face(q, MDN, 330, 1390, 1.72, look=(.7, .25), brow=(12, -9), wide=1.2, mouth={"open": .55, "wide": 1.15, "smile": 1}, head=2), w=9)
    rim(c, lambda q: bucket(q, bx, by, bk, 1.75), w=9)
    q_ = lambda q: rod(q, wx - 210, wy - 470, wx - 70, wy + 14, bk * 1.02)
    rim(c, q_, w=9); ring_(c, wx - 160, wy - 250, 118, 330, -.27)
    rim(c, lambda q: face(q, CHA, 1610, 1390, 1.62, True, look=(.75, .15), brow=(-9, 13), wide=.92, mouth={"open": 0, "smile": -.4}, head=4), w=9)
    big(c, "पानी से PETROL?", 960, 965, 205, "#ffe027", "#7a0a08", -1)


def P2(c):                                                      # the same moment without words, close
    loc(c, "petrol:lab", 960, 560, 1.12, None, 0, 7, .52); light(c, GLOW, 1050, 520, 12, .8)
    bx, by, bk = 1080, 1150, 2.75; wx, wy = water(bx, by, bk)
    rim(c, lambda q: fig(q, HEADM2[0], 1640, 1500, 3.1, 0, 0, sway=0), w=9)
    rim(c, lambda q: face(q, CHA, 400, 1440, 1.95, look=(.8, .25), brow=(-9, 13), wide=1.0, mouth={"open": 0, "smile": -.4}, head=4), w=10)
    rim(c, lambda q: bucket(q, bx, by, bk, 2.3), w=10); rim(c, lambda q: rod(q, wx - 250, wy - 640, wx - 100, wy + 16, bk * 1.05), w=10); ring_(c, wx - 205, wy - 330, 140, 400, -.22, 26)


def P3(c):                                                      # the wood that lost its weight
    paper(c, .3, ((.05, .11, .18), (.12, .34, .50))); light(c, GLOW, 640, 420, 9, .45)
    rim(c, lambda q: dial(q, 610, 1040, 2.75, 675, lying(None, 1.02)), w=10)
    rim(c, lambda q: face(q, CHA, 1500, 1430, 1.95, True, look=(.75, .1), brow=(20, -14), wide=1.5, mouth={"open": .75, "wide": .9, "smile": -.2}, head=-3), w=10)
    big(c, "हल्का कैसे?!", 1210, 955, 190, "#ffe027", "#7a0a08", -2)
    big(c, "900", 1165, 120, 200, "#ffffff", "#22120c", -3); c.move_to(1005, 156); c.line_to(1330, 86); c.set_source_rgb(.93, .08, .06); c.set_line_width(26); c.set_line_cap(RND); c.stroke()


for n, f in (("thumbnail_1", P1), ("thumbnail_2", P2), ("thumbnail_3", P3)):
    one(n, f)
