"""Thumbnails of the beaver story. Usage: thumbs_beaver.py <out folder>"""
import sys

from thumb_core import HERE, source

exec(source("beaver", HERE / "assets/voices/16-beaver-cut", sys.argv[1]), globals())


def jbox(q, x, y, k, who=None, wk=1.3):
    """The box under its cloth, open at the top, and the old one looks out."""
    q.save(); q.translate(x, y); q.rotate(-.05); q.scale(k, k)
    w = CHUTE.get_width() / 2; q.save(); q.translate(0, -560); q.scale(1.32, 1.32); q.translate(-w * .494, 0); P.put(q, CHUTE, .5); q.restore()
    lowbox(q, 0, 250, 1.12, who or JPEEK, 1, wk); q.restore()


def B1(c):                                                      # why is he flying
    loc(c, "beaver:high", 960, 560, 1.05, None, 0, 0, 1.10)
    c.save(); c.scale(1, 1); plane_(c, 330, 170, .55, 0, -4); c.restore()
    rim(c, lambda q: jbox(q, 1290, 560, 1.36), w=9)
    rim(c, lambda q: face(q, HAR, 330, 1390, 1.62, look=(.7, -.5), brow=(20, -14), head=-8))
    big(c, "ये उड़ा क्यों?", 930, 960, 220, "#ffe027", "#7a0a08", -2)


def B2(c):                                                      # the same face, without words
    loc(c, "beaver:high", 960, 590, 1.18, None, 0, 0, 1.12)
    for x, y, k in ((230, 60, .62), (1660, 40, .70), (150, 560, .50)):
        drop_(c, x, y, k, .3, x, 1, (0, 0), False, 5)
    rim(c, lambda q: jbox(q, 930, 620, 1.62, JPEEK, 1.32), w=10)


def B3(c):                                                      # a beaver behind the pilot
    loc(c, "beaver:cabin", 960, 590, 1.08, None, -4, 0, 1.12)
    rim(c, lambda q: fig(q, YREACH, 560, 900, 2.75, 0, 0, sway=0), w=9); rim(c, lambda q: fig(q, PILOT2[0], 1360, 1080, 2.55, 0, 0, sway=0), w=9)
    big(c, "पायलट कौन?!", 960, 950, 230, "#ffe027", "#7a0a08", -2)


for n, f in (("thumbnail_1", B1), ("thumbnail_2", B2), ("thumbnail_3", B3)):
    one(n, f)
