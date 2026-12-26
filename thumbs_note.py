"""Thumbnails of the story of the twenty rupees. Usage: thumbs_note.py <recordings> <out folder>"""
import sys

from thumb_core import HERE, source

exec(source("note", sys.argv[1], sys.argv[2]), globals())


def arrow_big(c, x0, y, x1, h=60):
    """A fat yellow arrow with a red edge."""
    c.move_to(x0, y - h * .5); c.line_to(x1 - h * 1.5, y - h * .5); c.line_to(x1 - h * 1.5, y - h * 1.25); c.line_to(x1, y); c.line_to(x1 - h * 1.5, y + h * 1.25); c.line_to(x1 - h * 1.5, y + h * .5); c.line_to(x0, y + h * .5); c.close_path()
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(.48, .04, .03); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(1, .88, .15); c.fill()


def N1(c):                                                      # the note that nobody dropped
    loc(c, "note:dhaba", 960, 600, 1.12, None, 0, 4, .82); light(c, GLOW, 1230, 900, 9, .95)
    rim(c, lambda q: fig(q, K_BEND, 1390, 1050, 2.28, 0, 0, sway=0), w=9)
    rim(c, lambda q: n20(q, 985, 930, 1.32, -9), w=9)
    rim(c, lambda q: face(q, GOLU, 330, 1450, 1.94, look=(.85, .25), brow=(20, -14), wide=1.5, mouth={"open": .8, "wide": .9, "smile": -.3}, head=3, sweat=2), w=11)
    big(c, "पर्स गिरा ही नहीं?", 1130, 140, 205, "#ffe027", "#7a0a08", -2)


def N2(c):                                                      # what twenty becomes
    paper(c, .3, ((.12, .06, .04), (.52, .26, .10))); light(c, GLOW, 1190, 420, 13, .6)
    rim(c, lambda q: n20(q, 440, 190, 1.18, -5), w=9); arrow_big(c, 690, 190, 890, 60); big(c, "₹10,000", 1420, 185, 244, "#ffe027", "#7a0a08", 2)
    rim(c, lambda q: BAD.draw(q, 1490, 1560, 1.74, {"legs": False, "flip": True, "head": 3, **Q.rest_n(0), **Q.rest_f(0), "face": {"look": (.6, .05), "brow": (12, -8), "lid": .05, "wide": 1.1, "iris": .95, "mouth": {"open": .28, "wide": 1.0, "smile": 1}, "tears": 2, "sweat": 0, "t": 1.1}}), w=11)
    rim(c, lambda q: KAO.draw(q, 420, 1530, 1.78, {"legs": False, "head": 2, **Q.rest_n(0), **Q.rest_f(0), "face": {"look": (.8, -.05), "brow": (20, -14), "lid": 0, "wide": 1.35, "iris": .9, "mouth": {"open": .55, "wide": .9, "smile": .1}, "tears": 0, "sweat": 0, "t": 1}}), w=11)
    big(c, "28 साल बाद!", 960, 950, 200, "#ffffff", "#7a0a08", -2)


def N3(c):                                                      # the rich man in the doorway
    loc(c, "note:dhaba", 960, 580, 1.10, None, 0, 6, .60); light(c, GLOW, 1180, 520, 11, .8)
    rim(c, lambda q: n20(q, 1330, 470, 2.25, -8), w=11)
    rim(c, lambda q: face(q, BAD, 420, 1430, 2.0, look=(.8, -.05), brow=(16, -8), wide=1.15, mouth={"open": .25, "wide": .95, "smile": .5}, head=2, tears=3), w=11)
    big(c, "ये झूठ था...", 1290, 900, 240, "#ffe027", "#7a0a08", -2)


for n, f in (("thumbnail_1", N1), ("thumbnail_2", N2), ("thumbnail_3", N3)):
    one(n, f)
