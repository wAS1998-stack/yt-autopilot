"""Thumbnails of the station story. Usage: thumbs_ticket.py <recordings> <out folder>"""
import sys

from thumb_core import HERE, source

exec(source("ticket", sys.argv[1], sys.argv[2]), globals())


def ring_(c, x, y, rx, ry, rot=0, w=22):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, ry / rx); c.arc(0, 0, rx, 0, 7); c.restore()
    c.set_source_rgb(1, 1, 1); c.set_line_width(w + 12); c.stroke_preserve(); c.set_source_rgb(.93, .08, .06); c.set_line_width(w); c.stroke()


def S1(c):                                                      # real tickets, under a tree
    loc(c, "ticket:station", 700, 560, 1.22, None, 0, 3, .86); light(c, GLOW, 1010, 640, 9, .75)
    rim(c, lambda q: line_(q, .4, 1330, 5, 1010, 1.55, 175), w=6)
    rim(c, lambda q: fig(q, TBOX, 1000, 1060, 1.62, 0, 0, sway=0), w=9); ring_(c, 1000, 700, 235, 175, -.05, 26)
    rim(c, lambda q: face(q, VER, 330, 1480, 1.84, look=(.85, .1), brow=(20, -14), wide=1.45, mouth={"open": .9, "wide": .95, "smile": -.2}, head=2, sweat=2), w=11)
    big(c, "पेड़ के नीचे TICKET?!", 1030, 140, 178, "#ffe027", "#7a0a08", -2)


def S2(c):                                                      # he has a pass and still buys one
    paper(c, .3, ((.10, .16, .30), (.22, .40, .62))); light(c, GLOW, 1240, 420, 10, .4)
    rim(c, lambda q: pass_(q, 1130, 330, 1.12, -7), w=9); rim(c, lambda q: tkt(q, 1430, 690, .98, 8), w=9)
    rim(c, lambda q: face(q, VER, 420, 1430, 2.02, look=(.85, -.1), brow=(20, -14), wide=1.45, mouth={"open": .9, "wide": .95, "smile": -.2}, head=2, sweat=3), w=11)
    big(c, "पास है... फिर भी?", 1180, 965, 190, "#ffe027", "#7a0a08", -1)


def S3(c):                                                      # the night of the lanterns, without words
    loc(c, "ticket:station_n", 960, 560, 1.06, None, 0, 2, .80); rim(c, lambda q: train_(q, 1560, 760, 1.25, .4, 3, 0, 1, 1), w=5, col=(1, .85, .5)); light(c, GLOW, 960, 860, 14, .45)
    rim(c, lambda q: lanterns(q, .5, [(560, 1040, 1.5), (960, 1050, 1.6), (1360, 1040, 1.5)]) if False else fig(q, LANT_G, 1120, 1055, 1.75, .4, 0), w=7, col=(1, .85, .5))
    rim(c, lambda q: face(q, VER, 340, 1430, 1.92, look=(.85, -.05), brow=(16, 4), wide=1.3, mouth={"open": .35, "wide": .8, "smile": .2}, head=-3, tears=2), w=11)


for n, f in (("thumbnail_1", S1), ("thumbnail_2", S2), ("thumbnail_3", S3)):
    one(n, f)
