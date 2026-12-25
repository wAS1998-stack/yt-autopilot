"""The scammer story, whole film. Same stage as the aeroplane film. Usage: scammer_full.py <cut recordings> <out folder> [list | part a b file]"""
import re as _re
from pathlib import Path as _P

_dir = _P(__file__).parent
_src = (_dir / "plane_full.py").read_text()
_src = _src.replace("from plane_words import", "from scammer_words import").replace("OUTRO = 9.5", "OUTRO = 10.5")
_gap = {1: .35, 2: .3, 3: .25, 4: 1.75, 5: .35, 6: .35, 7: .6, 8: .3, 9: .7, 10: .5, 11: 3.4, 12: .5, 13: .4, 14: .7, 15: .5, 16: .9, 17: .9, 18: .5, 19: .7, 20: 1.1, 21: .5, 22: .5, 23: .35, 24: .3, 25: .5, 26: .5, 27: .8, 28: .7,
        29: 1.2, 30: .5, 31: .7, 32: .25, 33: .3, 34: .7, 35: 1.2, 36: .5, 37: .3, 38: .9, 39: .3, 40: .3, 41: .25, 42: .5, 43: .35, 44: .9, 45: .5, 46: .5, 47: .7, 48: .6, 49: .9, 50: .8, 51: .9, 52: 1.0, 53: .9, 54: 1.0, 55: 1.5, 56: .7, 57: .6,
        58: 1.2, 59: .6, 60: .5, 61: .4, 62: .9, 63: 1.3, 64: .5, 65: .8, 66: .5, 67: .5, 68: .35, 69: .6, 70: .5, 71: 1.0, 72: .7, 73: .6, 74: 1.4, 75: .6, 76: .6, 77: .9, 78: .7, 79: .8, 80: .5, 81: .7, 82: 1.0, 83: 1.1, 84: 1.6, 85: .5, 86: .5, 87: .6, 88: .7, 89: .8, 90: .6}
_src = _re.sub(r"GAP = \{.*?\}", "GAP = " + repr(_gap), _src, count=1, flags=_re.S)
_src = _re.sub(r"SLOW = \{.*?\}", "SLOW = {4, 10, 19, 46, 48, 53, 54, 55, 70, 88}", _src, count=1)
_a, _b = _src.split("\nSHOTS.sort(", 1)
_a = _a.split('\nfor _f in ("plane_ch2.py"')[0]
_b = _b.replace('if t < T(70) + 6.6:', 'hud(c, t, SHOTS[k][1].__name__)\n    if t < END - 10:').replace('"i": "#ffd0a0"', '"i": "#ffd0a0", "p": "#ff9d8a", "t": "#d8f0c0", "b": "#ff8a5c", "v": "#ffc4dd"')
exec(compile(_a, "plane_full.py", "exec"))

import poses as Q                                              # noqa
from plane_cast import _figs                                  # noqa
from plane_gfx import letter as sletter, rr                    # noqa
from scammer_cast import MASTER, PINTU, V4                     # noqa

PIN, MAS = AC.Actor(str(V4 / "pintu.png"), PINTU), AC.Actor(str(V4 / "master.png"), MASTER)
SEED[id(PIN)], SEED[id(MAS)] = 5, 2
SRC.update({n: (V3, 1) for n in ("p_room", "g_room", "m_home", "thana", "stage", "school", "door", "dooro")})
COLD, WARM_, GREY, MOON, LAMP = (.05, .16, .22, .20), (.45, .22, .05, .10), (.10, .12, .18, .14), (.03, .06, .20, .42), (.9, .5, .2, .14)
MEERA, MEERA_RUN, MEERA_SAD, CROWD, SCALE, CHAIN = _figs("school_kids", [(640, 55, 257, 505), (1108, 69, 322, 483), (157, 96, 237, 464), (30, 607, 930, 331), (1250, 633, 266, 288), (991, 652, 230, 274)])
_g2 = np.clip(1 - np.hypot(*np.mgrid[-1:1:200j, -1:1:200j]), 0, 1) ** 1.6
RED_L = P.surf(np.dstack([np.full((200, 200), 30, np.uint8), np.full((200, 200), 30, np.uint8), np.full((200, 200), 255, np.uint8), (_g2 * 255).astype(np.uint8)]))
TREM = lambda t, a=1.0: a * math.sin(t * 47)

MOOD = dict(
    fear=dict(look=(.55, .1), brow=(14, -9), wide=1.28, smile=-.35, sweat=3), calm=dict(look=(.5, 0), brow=(2, -2), smile=.05, lid=.10), sly=dict(look=(.55, 0), brow=(-5, -5), smile=1.0, lid=.24), angry=dict(look=(.55, 0), brow=(-6, 11), smile=-.25),
    cry=dict(look=(.4, .1), brow=(18, -9), lid=.28, smile=-.95, tears=3), greed=dict(look=(.55, -.05), brow=(10, -11), wide=1.32, smile=.85), sad=dict(look=(.5, .5), brow=(14, -8), lid=.30, smile=-.6, tears=2), happy=dict(look=(.5, -.05), brow=(10, -7), wide=1.08, smile=1.0),
    worry=dict(look=(.55, 0), brow=(12, -9), lid=.12, smile=-.45), firm=dict(look=(.5, 0), brow=(-3, 7), smile=-.1, lid=.12), doubt=dict(look=(.55, 0), brow=(-8, 12), lid=.32, smile=-.3), stun=dict(look=(.5, 0), brow=(16, -13), wide=1.36, smile=-.1), warm=dict(look=(.5, 0), brow=(6, -5), smile=.7, lid=.10))
EAR = hold_phone(-4)


def lv(t):
    """How loud the voice is, without shaking: for the arms."""
    i = int(t * FPS)
    q = VO.e[max(0, i - 8):i + 9]
    return float(q.mean()) if len(q) else 0.0


def man(c, who, x, y, k, t, mood, *arms, say=None, col=WARM_, legs=False, **q):
    p = {}
    for a in arms or (Q.rest(t),):
        p.update(a)
    if mood in ("happy", "greed") and not say:
        q.setdefault("mouth", {"open": .30 + .05 * math.sin(t * 5), "wide": 1.12, "smile": 1})
    act(c, who, x, y, k, t, col, say=say, legs=legs, **{**MOOD[mood], **p, **q})


def ph(who, t):
    return Q.phone_arm(who, t, EAR)


def half(c, left, f):
    c.save(); c.rectangle(-60 if left else 962, -60, 1018, 1200); c.clip(); f(); c.restore()


def crackline(c, t, k=1.0):
    pts = [(960 + (-1) ** i * (14 + 9 * math.sin(i * 2.7 + t * 9)), 1080 * i / 14) for i in range(15)]
    for w, col in ((26, (.10, .02, .02)), (15, (.86, .10, .10)), (5, (1, .75, .6))):
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgb(*col); c.set_line_width(w * k); c.stroke()


def two(c, t, u, left, right, a="g_room", b="p_room", ka=1.0):
    """Both ends of the call side by side."""
    half(c, True, lambda: (c.translate(-480, 0), loc(c, a, 960, 560, 1.05 + .05 * u, left, 0, 4, ka)))
    half(c, False, lambda: (c.translate(480, 0), loc(c, b, 960, 560, 1.05 + .05 * u, right, 0, 4)))
    crackline(c, t)


def bigphone(c, x, y, k, draw, rot=0, on=1.0, hand=False):
    """A phone that fills the picture; draw paints its screen, middle at the origin, 400 wide and 800 high."""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    rr(c, -236, -452, 490, 930, 62); c.set_source_rgba(0, 0, 0, .35); c.fill()
    rr(c, -240, -460, 480, 920, 60); c.set_source_rgb(.10, .11, .14); c.fill_preserve(); c.set_source_rgb(.04, .02, .02); c.set_line_width(10); c.stroke()
    c.save(); rr(c, -214, -430, 428, 860, 40); c.clip()
    g = cairo.LinearGradient(0, -430, 0, 430)
    g.add_color_stop_rgb(0, .10 * on, .16 * on, .30 * on); g.add_color_stop_rgb(1, .03 * on, .05 * on, .12 * on); c.set_source(g); c.paint()
    if on > .1:
        draw()
    c.restore()
    c.move_to(-150, -430); c.line_to(-90, -430); c.line_to(-190, 430); c.line_to(-250, 430); c.close_path(); c.set_source_rgba(1, 1, 1, .05); c.fill()
    c.restore()


def ringing(c, t, name, num, sub="Incoming call", live=False):
    """The screen of a call."""
    for i in range(3):
        q = (t * .9 + i / 3) % 1
        if not live:
            c.arc(0, -190, 88 + 120 * q, 0, 7); c.set_source_rgba(.5, .8, 1, .28 * (1 - q)); c.set_line_width(10); c.stroke()
    c.arc(0, -190, 88, 0, 7); c.set_source_rgb(.45, .16, .16); c.fill()
    c.arc(0, -212, 30, 0, 7); c.set_source_rgb(.95, .85, .8); c.fill(); c.save(); c.translate(0, -140); c.scale(1, .62); c.arc(0, 0, 54, math.pi, 0); c.restore(); c.fill()
    word(c, txt(sub, 32, "#9fc4e8", "#0a1020", 3), 0, -345); word(c, txt(name, 56 if len(name) < 12 else 46, "#ffffff", "#0a1020", 4), 0, -30); word(c, txt(num, 44, "#cfe3ff", "#0a1020", 3), 0, 46)
    for x, col, r in ((-100, (.90, .22, .20), 135), (100, (.18, .74, .36), 0)):
        if live and x > 0:
            continue
        x = 0 if live else x
        c.save(); c.translate(x, 270 + (0 if live or x < 0 else 9 * abs(math.sin(t * 9)))); c.arc(0, 0, 62, 0, 7); c.set_source_rgb(*col); c.fill()
        c.rotate(math.radians(r + 8 * math.sin(t * 30) * (x > 0))); c.arc(0, 26, 38, math.radians(205), math.radians(335)); c.set_source_rgb(1, 1, 1); c.set_line_width(17); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()


def paid(c, x, y, k, s, sub, minus=False):
    """The bank's message."""
    c.save(); c.translate(x, y); c.scale(k, k)
    box(c, -330, -92, 660, 184, 34, (.98, .98, .96), INK, 6)
    c.arc(-242, 0, 56, 0, 7); c.set_source_rgb(*((.84, .20, .18) if minus else (.14, .62, .32))); c.fill(); word(c, txt("₹", 76, "#ffffff", "#0a2010", 0), -242, 0)
    word(c, txt(s, 78, "#b01c1c" if minus else "#0f7a38", "#ffffff", 0), 74, -24); word(c, txt(sub, 36, "#5a5048", "#ffffff", 0), 74, 48)
    c.restore()


def notes(c, x, y, k, n=5):
    """A small bundle of bank notes."""
    c.save(); c.translate(x, y); c.scale(k, k)
    for i in range(n):
        c.save(); c.translate((i - n / 2) * 5, -i * 13); c.rotate(.02 * math.sin(i * 2.1)); box(c, -150, -66, 300, 132, 8, (.62, .76, .58) if i % 2 else (.70, .82, .64), (.12, .22, .12), 4, .12 if i else .35)
        c.arc(0, 0, 38, 0, 7); c.set_source_rgba(.95, .97, .9, .8); c.fill(); word(c, txt("₹", 54, "#1f5a30", "#ffffff", 0), 0, 0); c.restore()
    c.restore()


def money(c, a, b, u, n=16, s="₹", arc=420, r=40):
    """Coins fly from a to b; u: seconds since the first one left."""
    for i in range(n):
        q = u * .9 - i * .09
        if 0 < q < 1:
            coin(c, mix(a[0], b[0], q), mix(a[1], b[1], q) - arc * math.sin(math.pi * q) + 26 * (i % 3), r, s, math.cos(q * 14 + i))


def think(c, x, y, k, draw, ex, ey, r=190):
    """A thought cloud with a picture in it; ex, ey: the head it comes from."""
    if k <= .02:
        return
    for i, q in enumerate((.25, .45, .62)):
        c.arc(mix(ex, x, q), mix(ey, y, q), (12 + 9 * i) * k, 0, 7); c.set_source_rgb(1, 1, .97); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.save(); c.translate(x, y); c.scale(k, k)
    for m, col in ((9, INK), (0, (1, 1, .97))):
        for i in range(10):
            a = i * math.pi / 5
            c.arc(math.cos(a) * r * 1.12, math.sin(a) * r * .72, r * .50 + m, 0, 7); c.set_source_rgb(*col); c.fill()
        c.save(); c.scale(1.35, 1); c.arc(0, 0, r * .9, 0, 7); c.restore(); c.set_source_rgb(*col); c.fill()
    draw(); c.restore()


def case_letter(c, x, y, k, circ=0.0, rot=-2):
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    box(c, -300, -400, 600, 800, 10, (.97, .95, .89), INK, 6)
    word(c, txt("शिकायत पत्र", 70, "#7a1010", "#ffffff", 0), 0, -320)
    for i in range(7):
        c.rectangle(-230, -90 + i * 52, 460 - 90 * (i % 3 == 2), 12); c.set_source_rgb(.72, .70, .66); c.fill()
    word(c, txt("Case No. 4471", 62, "#1b0d08", "#ffffff", 0), 0, -205)
    c.arc(180, 310, 62, 0, 7); c.set_source_rgba(.75, .12, .12, .75); c.set_line_width(9); c.stroke()
    if circ > 0:
        c.save(); c.translate(0, -203); c.scale(1, .24); c.arc(0, 0, 262, -1.2, -1.2 + 6.6 * circ); c.restore(); c.set_source_rgb(.86, .08, .08); c.set_line_width(11); c.stroke()
    c.restore()


def sheet(k=.40, circ=1.0, rot=0):
    """The letter held in a hand."""
    return lambda q: (q.save(), case_letter(q, 0, -120 * k / .4, k, circ, rot), q.restore())


def boss_wall(c, t, x, y, k, a=.92, who=POINTER, flip=True):
    """The boss is only ever a shadow."""
    c.save(); c.push_group(); fig(c, who, x, y, k, t * .8, 0, flip); g = c.pop_group(); c.set_source_rgba(.03, .02, .06, a); c.mask(g); c.restore()


SUMS = ((27, "3,000", 3000), (50, "4,480", 7480), (62, "फिर 3,000", 10480))
NOHUD = {"d62", "d62b", "d48", "c52b", "c53", "c54", "c55", "c56", "c57", "c52", "b27", "d50"}


def hud(c, t, name):
    """What the thief has paid so far."""
    v, at = 0, 0
    for n, s, x in SUMS:
        if t >= T(n, s):
            v, at = x, T(n, s)
    if not v or t > T(63) or name in NOHUD:
        return
    chip(c, f"ठग से निकले  ₹{v:,}", 270, 62, 1 + .25 * max(0, 1 - (t - at) * 2), (.08, .42, .22), 44, "#ffffff")


for _f in ("scam_ch1.py", "scam_ch3.py", "scam_ch5.py", "scam_ch8.py"):
    exec(compile((_dir / _f).read_text(), _f, "exec"))
exec(compile("\nSHOTS.sort(" + _b, "plane_full.py", "exec"))
