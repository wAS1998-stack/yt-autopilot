"""Thumbnails of the truck story. Usage: thumbs_truck.py <recordings> <out folder>"""
import sys

from thumb_core import HERE, source

exec(source("truck", sys.argv[1], sys.argv[2]), globals())


def ring_(c, x, y, rx, ry, rot=0, w=22):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, ry / rx); c.arc(0, 0, rx, 0, 7); c.restore()
    c.set_source_rgb(1, 1, 1); c.set_line_width(w + 12); c.stroke_preserve(); c.set_source_rgb(.93, .08, .06); c.set_line_width(w); c.stroke()


def strike(c, x0, y0, x1, y1, w=26):
    c.move_to(x0, y0); c.line_to(x1, y1); c.set_line_cap(RND); c.set_source_rgb(1, 1, 1); c.set_line_width(w + 12); c.stroke_preserve(); c.set_source_rgb(.93, .08, .06); c.set_line_width(w); c.stroke()


def R1(c):                                                      # one week becomes one year
    loc(c, "ticket:field", 960, 560, 1.08, None, 0, 5, .92); light(c, GLOW, 900, 520, 12, .5)
    rim(c, lambda q: truck_(q, 2010, 900, .80, .4, 0), w=7)
    rim(c, lambda q: face(q, RAGB, 360, 1430, 1.96, look=(.7, -.1), brow=(10, 2), wide=1.1, mouth={"open": 0, "wide": 1.0, "smile": .5}, head=2), w=11)
    big(c, "7 दिन", 800, 135, 170, "#ffffff", "#22120c", -3); strike(c, 640, 170, 965, 100); big(c, "1 साल?!", 1440, 170, 262, "#ffe027", "#7a0a08", 2)
    big(c, "74 पहिये!", 1230, 985, 180, "#ffffff", "#0c2038", -1)


def R2(c):                                                      # what is under the cloth
    paper(c, .3, ((.06, .10, .20), (.14, .30, .54))); light(c, GLOW, 1050, 520, 13, .6)
    rim(c, lambda q: fig(q, COVER, 1080, 800, 1.95, 0, 0, sway=0), w=10); big(c, "?", 1080, 470, 560, "#ffffff", "#7a0a08", 6)
    rim(c, lambda q: face(q, GOLU, 330, 1430, 1.90, look=(.85, -.15), brow=(20, -14), wide=1.5, mouth={"open": .95, "wide": 1.0, "smile": -.1}, head=-3), w=11)
    big(c, "अंदर क्या है?!", 1130, 965, 215, "#ffe027", "#7a0a08", -1)


def R3(c):                                                      # the small shoe, without words
    cabin(c, .4, 1.0, 2.0, (1.15, 1.15), 1000, 520, 0, .3, shoe=0); light(c, GLOW, 1130, 420, 9, .75)
    rim(c, lambda q: shoe_(q, 1190, 90, 2.35, 7), w=10); ring_(c, 1135, 545, 235, 215, 0, 28)
    rim(c, lambda q: face(q, RAGB, 380, 1440, 2.0, look=(.85, -.25), brow=(16, 6), wide=1.2, mouth={"open": 0, "wide": 1.0, "smile": -.3}, head=-3, tears=2), w=11)


for n, f in (("thumbnail_1", R1), ("thumbnail_2", R2), ("thumbnail_3", R3)):
    one(n, f)
