"""Thumbnails of the time machine story. Usage: thumbs_machine.py <recordings> <out folder>"""
import sys

from thumb_core import HERE, source

exec(source("machine", sys.argv[1], sys.argv[2]), globals())


def ring_(c, x, y, rx, ry, rot=0, w=22):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, ry / rx); c.arc(0, 0, rx, 0, 7); c.restore()
    c.set_source_rgb(1, 1, 1); c.set_line_width(w + 12); c.stroke_preserve(); c.set_source_rgb(.93, .08, .06); c.set_line_width(w); c.stroke()


def side_(c, x0, x1, y, w=58, col=(.93, .08, .06)):
    """A fat arrow to the right with a white rim."""
    for g_, cc in ((16, (1, 1, 1)), (0, col)):
        c.move_to(x0 - g_, y - w / 2 - g_); c.line_to(x1 - w, y - w / 2 - g_); c.line_to(x1 - w, y - w - 1.5 * g_); c.line_to(x1 + w * .55 + 1.6 * g_, y); c.line_to(x1 - w, y + w + 1.5 * g_); c.line_to(x1 - w, y + w / 2 + g_); c.line_to(x0 - g_, y + w / 2 + g_); c.close_path(); c.set_source_rgb(*cc); c.fill()


def M1(c):                                                      # old goes in, young comes out
    paper(c, .2, ((.04, .08, .20), (.08, .26, .52))); light(c, BLUE_L, 960, 560, 16, .9)
    rim(c, lambda q: mach(q, 960, 800, 1.62, .4), w=8, col=(.80, .95, 1))
    OSETH = AC.Actor(str(VM / "seth_old.png"), {**AC.SETH, "white": True, "fade": 40}); rim(c, lambda q: face(q, OSETH, 330, 1470, 1.80, look=(.7, .05), brow=(16, -12), wide=1.35, mouth={"open": .55, "wide": .9, "smile": -.1}, head=2), w=10)
    rim(c, lambda q: face(q, YSETH, 1600, 1470, 1.80, True, look=(.6, .05), brow=(16, -10), wide=1.3, mouth={"open": .75, "wide": 1.2, "smile": 1}, head=-2), w=10)
    big(c, "60", 560, 165, 300, "#ffffff", "#22120c", -4); side_(c, 800, 1010, 160, 64); big(c, "25?!", 1390, 165, 300, "#ffe027", "#7a0a08", 3)
    big(c, "टाइम मशीन?", 800, 960, 196, "#ffe027", "#7a0a08", -1)


def M2(c):                                                      # without words: the hand finds a star under the paint
    under(c, .5, 1.0, .9); light(c, GLOW, 1085, 566, 8, .55); ring_(c, 1085, 566, 185, 185, 0, 30)
    rim(c, lambda q: face(q, BIR, 330, 1420, 1.95, look=(.85, -.05), brow=(20, -14), wide=1.45, mouth={"open": .8, "wide": .9, "smile": -.3}, head=2, sweat=2), w=11)
    rim(c, lambda q: face(q, PRO, 1690, 1450, 1.85, True, look=(.75, .05), brow=(-6, 12), wide=1.0, mouth={"open": 0, "smile": -.5}, head=4, sweat=3), w=11)


def M3(c):                                                      # it is mine
    loc(c, "machine:mohalla", 960, 560, 1.12, None, 0, 7, .60); rim(c, lambda q: mach(q, 1130, 860, 1.95, .4), w=9, col=(.80, .95, 1))
    rim(c, lambda q: face(q, BIR, 380, 1440, 1.98, look=(.8, -.05), brow=(20, -14), wide=1.45, mouth={"open": .95, "wide": 1.0, "smile": -.2}, head=2), w=11)
    c.save(); c.translate(1520, 330); c.arc(0, 0, 215, 0, 7); c.clip(); c.set_source_rgb(.30, .23, .20); c.paint(); seam(c, -260, 60, 260, 20, 84, 1, (.47, .42, .40)); star_(c, 0, 10, 118, 1, -86, (1, .84, .36), (.30, .18, .04), .8); c.restore(); ring_(c, 1520, 330, 215, 215, 0, 26)
    big(c, "ये तो मेरी है!", 1130, 965, 215, "#ffe027", "#7a0a08", -1)


for n, f in (("thumbnail_1", M1), ("thumbnail_2", M2), ("thumbnail_3", M3)):
    one(n, f)
