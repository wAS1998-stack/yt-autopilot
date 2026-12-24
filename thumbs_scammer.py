"""Thumbnails of the scammer story. Usage: thumbs_scammer.py <out folder>"""
import sys
from pathlib import Path

_s = (Path(__file__).parent / "thumbs_plane.py").read_text().split("\ndef scene_(")
exec(compile(_s[0], "thumbs_plane.py", "exec"))
exec(compile("def big(" + _s[1].split("\ndef big(")[1].split("\ndef A1(")[0], "thumbs_plane.py", "exec"))
import poses as Q                                              # noqa
from scammer_cast import *                                     # noqa
from plane_cast import _figs                                   # noqa

PIN, MAS = AC.Actor(str(V4 / "pintu.png"), PINTU), AC.Actor(str(V4 / "master.png"), MASTER)
MEERA_SAD = _figs("school_kids", [(157, 96, 237, 464)])[0]


def bgd(c, n, x0, x1, dx=0, col=None, blur=6):
    s = place(n, blur)
    c.save(); c.rectangle(x0, 0, x1 - x0, H); c.clip(); c.translate(dx, 0); c.save(); c.scale(1 / 1.235, 1 / 1.235); c.set_source_surface(s, 0, 0); c.paint(); c.restore(); c.restore()
    if col:
        c.rectangle(x0, 0, x1 - x0, H); c.set_source_rgba(*col); c.fill()


def rays(c, x, y, col, a=.20):
    for i in range(18):
        b = i * math.pi / 9
        c.move_to(x, y); c.line_to(x + 2400 * math.cos(b), y + 2400 * math.sin(b)); c.line_to(x + 2400 * math.cos(b + .17), y + 2400 * math.sin(b + .17)); c.close_path(); c.set_source_rgba(*col, a); c.fill()


def bolt(c, x=960):
    p = [(x + (-1) ** i * 22, H * i / 12) for i in range(13)]
    for w, col in ((40, (.10, .02, .02)), (24, (.90, .10, .10)), (8, (1, .85, .7))):
        c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.set_source_rgb(*col); c.set_line_width(w); c.stroke()


def crying(q, x, y, k, flip=True, arms=None):
    PIN.draw(q, x, y, k, {"legs": False, "flip": flip, "head": 4, **(arms or Q.head_both(PIN, 0)), "face": {"look": (.4, .1), "brow": (18, -11), "lid": .08, "wide": 1.25, "iris": .9, "mouth": {"open": .95, "wide": 1.0, "smile": -.9}, "tears": 3, "t": 1.2}})


def grin(q, x, y, k, arms):
    GOLU.draw(q, x, y, k, {"legs": False, "head": -3, **arms, "face": {"look": (.5, -.05), "brow": (2, -9), "lid": .05, "wide": 1.05, "mouth": {"open": .55, "wide": 1.2, "smile": 1}, "t": 1}})


def notes_(c, x, y, k, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    for i in range(6):
        c.save(); c.translate(i * 7, -i * 16); c.rotate(.03 * math.sin(i * 2)); box(c, -170, -76, 340, 152, 10, (.60, .80, .56) if i % 2 else (.70, .88, .64), (.08, .20, .08), 6, .2); word(c, txt("₹", 90, "#14602c", "#ffffff", 0), 0, 0); c.restore()
    c.restore()


def B1(c):                                                      # the thief cries, Golu holds the money
    bgd(c, "g_room", 0, 960, -300, (1, .72, .10, .30)); rays(c, 480, 640, (1, .95, .5)); bgd(c, "p_room", 960, 1920, 300, (.05, .28, .60, .25)); bolt(c)
    rim(c, lambda q: grin(q, 330, 1330, 1.66, {**Q.phone_arm(GOLU, 0, hold_phone(-4)), "arm_f": {"up": 34, "bend": 122, "shape": "fist"}, "hold_f": lambda z: notes_(z, 20, -60, .72, .1)}))
    rim(c, lambda q: crying(q, 1500, 1330, 1.56))
    big(c, "ठग ही लुट गया!", 960, 945, 235, "#ffe027", "#7a0a08", -2)
    big(c, "₹10,480", 1500, 130, 170, "#ffffff", "#c1120e", 3)


def B2(c):                                                      # one phone call, one crying thief
    bgd(c, "p_room", 0, 1920, 0, (.04, .20, .50, .20)); rays(c, 600, 600, (.4, .7, 1), .10)
    rim(c, lambda q: crying(q, 500, 1420, 2.0, False, {**Q.phone_arm(PIN, 0, hold_phone(-4)), **Q.rest_f(0)}))
    big(c, "ठग रो पड़ा!", 1390, 200, 225, "#ffe027", "#7a0a08", -3)
    big(c, "माँगे ₹16,000", 1400, 560, 150, "#ffffff", "#1a4a86", 0); big(c, "गए ₹10,480", 1400, 790, 180, "#ffffff", "#c1120e", 0)


def B3(c):                                                      # what it was about
    bgd(c, "m_home", 0, 1920, 0, (.05, .06, .14, .30))
    rim(c, lambda q: fig(q, MEERA_SAD, 960, 930, 1.30, 0, 0, sway=0, flip=True), w=7)
    rim(c, lambda q: grin(q, 330, 1330, 1.5, {**Q.rest_n(0), **Q.rest_f(0)}))
    rim(c, lambda q: crying(q, 1590, 1330, 1.42))
    big(c, "फ़ीस खाने वाला...", 960, 130, 185, "#ffffff", "#c1120e", -2); big(c, "ख़ुद लुट गया!", 960, 955, 225, "#ffe027", "#7a0a08", -2)


for n, f in (("thumbnail_1", B1), ("thumbnail_2", B2), ("thumbnail_3", B3)):
    one(n, f)
