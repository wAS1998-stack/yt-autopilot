"""Thumbnails of the story of the train counters. Usage: thumbs_train.py <recordings> <out folder>"""
import sys

from thumb_core import HERE, source

exec(source("train", sys.argv[1], sys.argv[2]), globals())


def ring_(c, x, y, rx, ry, rot=0, w=22):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, ry / rx); c.arc(0, 0, rx, 0, 7); c.restore()
    c.set_source_rgb(1, 1, 1); c.set_line_width(w + 12); c.stroke_preserve(); c.set_source_rgb(.93, .08, .06); c.set_line_width(w); c.stroke()


def fan5(q, k=1.0):
    """Notes spread like a fan in a hand."""
    for i in range(6):
        q.save(); q.rotate(math.radians(-62 + 20 * i)); note_(q, 0, -118 * k, 1.05 * k, 90); q.restore()


def T1(c):                                                      # he counts trains, somebody counts his money
    c.save(); c.translate(960, 560); c.scale(1.16, 1.16); c.translate(-960, -600); loc(c, "train:pf_n", 960, 538, 1.0, None, 0, 4, .80); train_(c, 3560, 716, 2.05, .4, 3, 0, 1, 0, 1, False, None); c.restore(); light(c, GLOW, 1010, 900, 9, .30)
    rim(c, lambda q: SAH.draw(q, 1610, 1470, 1.74, {"legs": False, "flip": True, "head": 4, "arm_n": {"up": -8, "bend": 16}, "arm_f": {"up": 12, "bend": 134, "shape": "fist"}, "hold_f": lambda s: (s.save(), s.scale(-1, 1), fan5(s, .82), s.restore()), "face": {"look": (.45, .35), "brow": (-4, -6), "lid": .16, "wide": 1.05, "iris": .9, "mouth": {"open": .30, "wide": 1.15, "smile": 1}, "tears": 0, "sweat": 0, "t": 1}}), w=11)
    rim(c, lambda q: SUR.draw(q, 330, 1480, 1.84, {"legs": False, "head": -3, **Q.rest_n(0), **Q.hold_f(0, 830, 150, lambda s: tool(s, DIARY, .46, .90, .66, -4)), "front": CARD, "face": {"look": (.8, -.25), "brow": (14, -10), "lid": 0, "wide": 1.35, "iris": .9, "mouth": {"open": .55, "wide": 1.05, "smile": .8}, "tears": 0, "sweat": 0, "t": 1}}), w=11)
    big(c, "नौकरी: TRAIN गिनो!", 960, 128, 205, "#ffe027", "#7a0a08", -1)


def T2(c):                                                      # the wrong letter
    paper(c, .3, ((.10, .05, .06), (.46, .12, .10))); light(c, GLOW, 1260, 480, 12, .6)
    rim(c, lambda q: idcard(q, 1270, 470, 1.84, -5), w=12); c.save(); c.translate(1270, 470); c.rotate(math.radians(-5)); ring_(c, 1.84 * 98, -1.84 * 142, 84, 88, 0, 20); c.restore()
    rim(c, lambda q: face(q, SUR, 330, 1420, 1.96, look=(.85, -.1), brow=(20, -14), wide=1.5, mouth={"open": .95, "wide": .95, "smile": -.3}, head=-3, sweat=2), w=11)
    big(c, "नौकरी थी ही नहीं!", 1040, 940, 186, "#ffe027", "#7a0a08", -1)


def T3(c):                                                      # the porter's question
    loc(c, "train:pf_d", 960, 560, 1.14, None, 0, 6, .62); light(c, GLOW, 960, 420, 11, .45)
    rim(c, lambda q: BHI.draw(q, 420, 1390, 1.88, {"legs": False, "head": 2, **Q.rest(0), "face": {"look": (.8, 0), "brow": (12, -6), "lid": 0, "wide": 1.2, "iris": .9, "mouth": {"open": .6, "wide": 1.0, "smile": -.1}, "tears": 0, "sweat": 0, "t": 1}}), w=11)
    rim(c, lambda q: SUR.draw(q, 1520, 1390, 1.80, {"legs": False, "flip": True, "head": 3, **Q.rest(0), "front": CARD, "face": {"look": (.7, 0), "brow": (20, -14), "lid": 0, "wide": 1.5, "iris": .86, "mouth": {"open": .3, "wide": .8, "smile": -.5}, "tears": 0, "sweat": 2, "t": 1}}), w=10)
    big(c, "तुम्हें रखा किसने है?!", 960, 940, 196, "#ffe027", "#7a0a08", -1)


for n, f in (("thumbnail_1", T1), ("thumbnail_2", T2), ("thumbnail_3", T3)):
    one(n, f)
