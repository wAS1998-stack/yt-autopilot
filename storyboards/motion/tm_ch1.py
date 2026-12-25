# Helpers of the time machine story, then chapters 1 and 2: the machine arrives, the first ride is free. Runs inside machine_full.py.
HOMEY = (.45, .30, .10, .08)
from lottery_cast import QUEUE
from machine_cast import *                                     # noqa
from house_cast import DAYAL                                   # noqa
from petrol_cast import LAUGHB, LAUGHG                         # noqa

BIR, PRO = AC.Actor(str(VM / "birju.png"), BIRJU), AC.Actor(str(VM / "prof.png"), PROF)
YSETH, DAY, YDAY = AC.Actor(str(VM / "seth_young.png"), AC.SETH), AC.Actor(str(V6 / "dayal.png") if "V6" in globals() else str(A / "v6/dayal.png"), DAYAL), AC.Actor(str(VM / "dayal_young.png"), DAYAL)
SUMY = Lady(str(A / "v5/suman.png"), AC_SAV) if "AC_SAV" in globals() else Lady(str(A / "v5/suman.png"), SAVITRI)
for i_, w_ in enumerate((BIR, PRO, YSETH, DAY, YDAY, SUMY)):
    SEED[id(w_)] = 3 + 2 * i_
SILVER, RUSTY = (.76, .79, .84), (.34, .26, .22)
OLDIES = [OLDMAN, OLDWOMAN, COUPLE, QUEUE_[2], OLDWOMAN, OLDMAN] if "QUEUE_" in globals() else [OLDMAN, OLDWOMAN, COUPLE]
WIN = ((-.335, -.534), (-.194, -.534), (.211, -.534), (.342, -.534))


def mach(c, x, y, k, t, on=1.0, raw=0.0, wash=None):
    """The machine, its feet at x, y. on: blue light; raw: how much of the silver is gone (0..1, from the left)."""
    W_, H_ = MACH.get_width() / 2 * k, MACH.get_height() / 2 * k; shadow(c, x, y - 4, W_ * .46, .4)
    if raw < 1:
        c.save(); c.translate(x - W_ / 2, y - H_); c.scale(k, k); P.put(c, MACH, .5); c.restore()
    if raw > 0:
        c.save(); c.rectangle(x - W_ * .55, y - H_ * 1.2, W_ * 1.1 * raw, H_ * 1.4); c.clip(); c.translate(x - MACH_R.get_width() / 4 * k, y - H_); c.scale(k, k); P.put(c, MACH_R, .5); c.restore()
    if on:
        for i, (u_, v_) in enumerate(WIN):
            if (u_ + .5) > raw:
                light(c, BLUE_L, x + u_ * W_, y + v_ * H_, 1.5 * k * (1 + .06 * math.sin(t * 5 + i)), .75 * on)


def seam(c, x0, y0, x1, y1, w=60, u=1.0, col=(.56, .55, .56), seed=0):
    """A bead of weld, one scale over the other, as a careful hand leaves it; u: how much of it is done."""
    L_ = math.hypot(x1 - x0, y1 - y0); n = max(2, int(L_ / (w * .30))); a = math.atan2(y1 - y0, x1 - x0); c.save(); c.translate(x0, y0); c.rotate(a)
    c.rectangle(-w * .2, -w * .62, L_ * u + w * .3, w * 1.24); c.set_source_rgba(.12, .10, .14, .22); c.fill()
    for i in range(int(n * u) + 1):
        X = L_ * i / n; q = w * (.52 + .035 * math.sin(i * 1.7 + seed) + .02 * math.sin(i * 3.1)); c.save(); c.translate(X, 1.5 * math.sin(i * 2.3)); c.scale(.80, 1); c.arc(0, 0, q, 0, 7); c.restore()
        v = 1 + .10 * math.sin(i * 1.3 + seed); c.set_source_rgb(*[min(1, z * v) for z in col]); c.fill_preserve(); c.set_source_rgba(.13, .11, .13, .80); c.set_line_width(max(2.5, w * .055)); c.stroke()
        c.save(); c.translate(X + q * .30, -q * .30); c.scale(.30, .62); c.arc(0, 0, q * .5, 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, .34); c.fill()
    c.restore()


def metal(c, col=SILVER, sh=.16):
    """A wall of metal that fills the picture."""
    g = cairo.LinearGradient(0, 0, 0, 1080)
    for p, v in ((0, 1.12), (.22, 1.0), (.5, 1.18), (.78, .88), (1, .62)):
        g.add_color_stop_rgb(p, *[min(1, q * v) for q in col])
    c.set_source(g); c.paint()
    for i in range(26):
        y = (i * 137) % 1080; c.rectangle((i * 331) % 1600 - 200, y, 300 + (i * 97) % 700, 2.5); c.set_source_rgba(1, 1, 1, sh * (.4 + .6 * (i % 3) / 2)); c.fill()
    for i in range(7):
        c.arc(140 + 280 * i, 90, 17, 0, 7); c.set_source_rgb(*[q * .72 for q in col]); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(5); c.stroke()


def moh(c, t, u, d, f, z=(1.04, 1.12), cx=960, cy=570, blur=0, k=1.0, night=False, rot=0):
    loc(c, "machine:mohalla_n" if night else "machine:mohalla", cx, cy, mix(z[0], z[1], u / d), f, rot, blur, k)


def spark(c, t, x, y, n=22, k=1.0):
    """The rain of a welding rod."""
    light(c, BLUE_L, x, y, 3.4 * k * (1 + .2 * math.sin(t * 61)), .95); light(c, GLOW, x, y, 1.6 * k, .9)
    for i in range(n):
        v = (t * 2.3 + i * .117) % 1; a = i * 2.4; X, Y = x + 230 * k * v * math.cos(a), y + 190 * k * v * math.sin(a) + 260 * k * v * v; c.move_to(X, Y); c.line_to(X - 22 * k * math.cos(a), Y - 22 * k * math.sin(a) - 12 * k * v); c.set_source_rgba(1, .85 - .4 * v, .4, 1 - v); c.set_line_width(4 * k); c.set_line_cap(RND); c.stroke()


def number_(c, s, x, y, k, col="#ffffff", edge="#0c2038", size=300, t=0.0):
    tt(c, s, size, x, y, k * (1 + .02 * math.sin(t * 8)), -3, col, edge)


# ---------- 1. sixty goes in
@shot(1)
def a1(c, t, u, d):
    spot(c, 960, 990, 900, .16); z = mix(1.0, 1.08, u / d); c.save(); c.translate(960, 640); c.scale(z, z); c.translate(-960, -640)
    mach(c, 1080, 1000, 1.45, t, ez(u, 0, 1.2)); q = ez(t, T(1, "अंदर") - .2, VO.span[1][1] + .3); x, p, g = steps(120, 760, T(1, "अंदर") - .3, VO.span[1][1] + .3, t, .70); act(c, SETH, x, 1015, .70, t, (.05, .06, .14, .14), **{**MOOD["calm"], **p, "look": (.6, -.1)}); c.restore()
    number_(c, "60", 1500, 270, pop(t, T(1, "60") - .1), t=t)


@shot(2)
def a2(c, t, u, d):                                             # and twenty-five comes out
    a = T(2, "25") - .15; q = ez(u, 0, .7)
    spot(c, 960, 990, 900, .16); mach(c, 960, 1000, 1.60, t, 1.4); light(c, BLUE_L, 965, 740, 6 * q, .9 * q)
    if t > a:
        flash(c, t - a, .9, .18); act(c, YSETH, 1000, 1020 - 26 * abs(math.sin((t - a) * 6)), .64 * pop(t, a), t, (.05, .10, .2, .08), **{**MOOD["happy"], **Q.cheer(t), "mouth": {"open": .5, "smile": 1}}); number_(c, "25!", 1540, 330, pop(t, a + .05), "#8fd0ff", t=t); number_(c, "60", 420, 330, 1, "#8a94a8", size=240)
        strike(c, 270, 580, 335, ez(t, a + .2, a + .5))


@shot(3)
def a3(c, t, u, d):
    a = T(3, "ये वक़्त") - .1
    def go():
        mach(c, 1250, 960, 1.05, t, 1); man(c, PRO, 620, 1240, 1.45, t, "sly" if t < a else "happy", Q.rest_n(t), Q.give_f(t, lv(t), 12), say=3, col=(.05, .10, .22, .10), look=(.6, 0), smile=1)
    loc(c, "machine:hall", 960, 560, mix(1.05, 1.18, u / d), go, 0, 5, .62); tt(c, "ये वक़्त है!", 190, 1330, 200, pop(t, a), -3, "#8fd0ff", "#0c2038")


@shot(4)
def a4(c, t, u, d):
    a = T(4, "कहते") - .1; spot(c, 960, 990, 900, .16); z = mix(1.02, 1.12, u / d); c.save(); c.translate(960, 640); c.scale(z, z); c.translate(-960, -640); mach(c, 960, 1000, 1.60, t, 1); c.restore()
    tt(c, "₹25 करोड़", 300, 960, 250, pop(t, T(4, "25") - .1), -3, "#ffe27a", "#7a1010"); chip(c, "विदेशी मशीन?", 1450, 480, pop(t, T(4, "विदेश") - .1), BLUE, 100, "#ffffff", 4)


@shot(5)
def a5(c, t, u, d):                                             # a hand stops
    a = T(5, "पर एक") - .15
    if t < a:
        def go():
            for i, (f_, x) in enumerate(((OLDMAN, 330), (COUPLE, 700), (OLDWOMAN, 1190), (MUSCLE, 1560))):
                fig(c, f_, x, 1040 - 8 * abs(math.sin(t * 5 + i)), 1.75, t, i, x > 960 and f_ is not MUSCLE); note_(c, x + 80, 560 + 14 * math.sin(t * 4 + i), .9, 14 * math.sin(t * 3 + i), "₹")
        moh(c, t, u, 3, go, (1.04, 1.14))
    else:
        s = T(5, "रुक") - .1; q = ez(t, a + .2, s); z = 1 + .18 * ez(t, s - .1, s + 1.2); c.save(); c.translate(1050, 560); c.scale(z, z); c.translate(-1050, -560); metal(c); seam(c, -40, 640, 1960, 612, 92)
        light(c, BLUE_L, 1700, 200, 9, .45); arm_(c, mix(260, 1050, q) + (3 * math.sin(t * 34) if s < t < s + .5 else 0), 590, 2.5, -78, BIR, "fore_open", 1200, (.33, .33, .24)); c.restore(); dusky(c, .34)
        if t > s:
            for i in range(2):
                v = (t - s) * 1.1 - i * .45
                if 0 < v < 1:
                    c.arc(1050, 560, 120 + 420 * v, 0, 7); c.set_source_rgba(1, .9, .6, .55 * (1 - v)); c.set_line_width(12); c.stroke()


@shot(6)
def a6(c, t, u, d):
    a = T(6, "ये तो") - .05
    moh(c, t, u, d, lambda: man(c, BIR, 780, 1330, 1.80, t, "stun", Q.rest(t), say=6, col=(.05, .08, .22, .24), look=(.6, .25)), (1.18, 1.34), 900, 540, 7, 1.0, True); tt(c, "मेरा है!", 240, 1430, 280, pop(t, T(6, "मेरा") - .05) * (1 - ez(t, VO.span[6][1] + .5, VO.span[6][1] + .7)), 4, "#ffe27a", "#7a1010"); dark(c, ez(t, VO.span[6][1] + .5, VO.span[6][1] + .85))


@shot(6, None, VO.span[6][1] + .85 - VO.span[6][0])
def a6t(c, t, u, d):                                            # title
    spot(c, 1340, 990, 640, .20); mach(c, 1340, 1000, 1.12, t, 1.3); act(c, SETH, 900, 1010, .52, t, DEEP, **{**MOOD["warm"], **Q.rest(t)}) if u > .2 else None
    tt(c, "₹25 करोड़ की", 170, 640, 200, pop(u, .05), -3, "#ffe27a", "#7a1010"); tt(c, "टाइम मशीन!", 260, 700, 430, pop(u, .25), -3, "#8fd0ff", "#0c2038"); tt(c, "एक असली मामले से प्रेरित", 70, 470, 620, pop(u, .7), 0, "#ffffff", NOTEXT)


# ---------- 2. it comes into the lane
@shot(7)
def b7(c, t, u, d):
    a = T(7, "सुबह-सुबह") - .2; q = ez(t, a, T(7, "रुका।")); b = T(7, "और चादर") - .1
    def go():
        x = mix(-900, 860, q); j = 4 * abs(math.sin(t * 21)) * (q < 1)
        if t > b:
            for i in range(5):
                light(c, BLUE_L, x - 660 + 200 * i, 900, 2.6 + .3 * math.sin(t * 7 + i), .75 * ez(t, b, b + .5))
        fig(c, LORRY, x, 1010 - j, 1.62, 0, 0, sway=0)
        if t > b:
            for i in range(5):
                light(c, BLUE_L, x - 700 + 220 * i, 880, 1.7 + .2 * math.sin(t * 9 + i * 2), .8 * ez(t, b, b + .5))
    moh(c, t, u, d, go, (1.03, 1.14), 960, 600); cap_card(c, "एक आम मोहल्ला", u, 2.8, 960, 150, 100)


@shot(8)
def b8(c, t, u, d):
    def go():
        fig(c, LORRY, 1500, 990, 1.35, 0, 0, sway=0); light(c, BLUE_L, 1300, 860, 5, .7); man(c, GOLU, 700, 1240 - 14 * abs(math.sin(t * 12)), 1.45, t, "stun", Q.cheer(t), say=8, col=SUN, look=(-.3, -.2), smile=1, brow=(16, -14))
    moh(c, t, u, d, go, (1.06, 1.16), 960, 570, 3); tt(c, "ROCKET!", 240, 1400, 230, pop(t, T(8, "Rocket") - .05) * (1 + .03 * math.sin(t * 17)), 4, "#ffe27a", "#7a1010")


@shot(9)
def b9(c, t, u, d):                                             # the cloth goes, the seats, the man
    a, b = T(9, "अंदर") - .15, T(9, "और सामने") - .15
    if t < a:
        q = ez(t, T(9) + .1, T(9, "हटी।") + .3)
        def go():
            mach(c, 960, 1000, 1.72, t, 1.3); c.save(); c.translate(960 + 1500 * q, 560 - 420 * q); c.rotate(.5 * q); fig(c, LORRY, 0, 440, 1.0, 0, 0, sway=0, alpha=0) if False else None; c.restore()
            if q < 1:                                           # the grey cloth flies off
                x = 1500 * q; y = -300 * q; c.move_to(120 + x, 1000 + y); c.curve_to(160 + x, 420 + y, 500 + x, 380 + y - 80 * q, 960 + x, 400 + y); c.curve_to(1400 + x, 380 + y + 60 * q, 1760 + x, 420 + y, 1800 + x, 1000 + y)
                for i in range(8):
                    c.curve_to(1760 - 210 * i + x, 960 + y - 60 * q, 1700 - 210 * i + x, 1010 + y, 1590 - 210 * i + x, 985 + y)
                c.close_path(); c.set_source_rgb(.50, .50, .52); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(9); c.stroke()
        moh(c, t, u, 3.4, go, (1.03, 1.12), 960, 600); shine = ez(t, T(9, "चमकती") - .1, T(9, "चमकती") + .3)
        for i in range(5):
            k = shine * abs(math.sin(t * 5 + i * 1.3)); star_(c, 430 + 270 * i, 560 + 90 * (i % 2), 40, k, t * 40, (1, 1, 1), (.6, .8, 1))
    elif t < b:
        loc(c, "machine:cabin", 960, 540, mix(1.03, 1.22, (t - a) / 2.4)); light(c, BLUE_L, 960, 420, 6, .5); tt(c, "10 कुर्सियाँ", 170, 960, 850, pop(t, T(9, "दस") - .1), 0, "#ffffff", "#0c2038")
    else:
        w = t - b
        def go():
            mach(c, 1300, 980, 1.2, t, 1); man(c, PRO, 640, 1240, 1.42, t, "sly", Q.hip_n(PRO, t), Q.give_f(t, .4), col=(.05, .10, .22, .06), look=(.5, 0), smile=1)
        moh(c, t, w, 3, go, (1.08, 1.18), 960, 570, 3); chip(c, "प्रोफ़ेसर यंग", 1350, 210, pop(t, T(9, "प्रोफ़ेसर") - .05), (.42, .16, .40), 130, "#ffffff", 3)


@shot(10)
def b10(c, t, u, d):                                            # the clock runs backwards
    a = T(10, "और मेरी") - .1
    def go():
        man(c, PRO, 560, 1250, 1.50, t, "worry" if t < a else "happy", Q.chest_n(PRO, t) if t < a else Q.rest_n(t), Q.give_f(t, lv(t)), say=10, col=(.05, .10, .22, .06), look=(.65, 0), smile=.9 if t > a else -.2)
    moh(c, t, u, d, go, (1.08, 1.18), 940, 560, 6)
    if t < a:
        for i in range(9):
            v = (t * .3 + i / 9) % 1; c.save(); c.translate(1120 + 640 * v, 700 - 420 * v + 60 * math.sin(i * 2)); c.scale(1 + 2 * v, 1 + 1.6 * v); c.translate(-100, -100); P.put(c, PUFF, 1, .5 * math.sin(math.pi * v)); c.restore()
        tt(c, "गंदी हवा", 150, 1420, 230, pop(t, T(10, "हवा") - .1), 2, "#d8d0c0", "#2a2218")
    else:
        k = pop(t, a); clock(c, 1400, 480, 250, -t * 260, k, None); light(c, BLUE_L, 1400, 480, 7 * k, .4); tt(c, "उल्टा!", 170, 1400, 860, pop(t, T(10, "उल्टा") - .1), -3, "#8fd0ff", "#0c2038")


@shot(11)
def b11(c, t, u, d):
    a = T(11, "25") - .1
    moh(c, t, u, d, lambda: (mach(c, 960, 860, 1.30, t, 1), man(c, PRO, 960, 1260, 1.30, t, "happy", {"arm_n": {"up": -72, "bend": -8}}, {"arm_f": {"up": 72, "bend": 8}}, say=11, col=(.05, .10, .22, .06), look=(.2, 0), smile=1)), (1.05, 1.14), 960, 560, 4)
    number_(c, "60", 380, 270, pop(t, T(11, "60") - .1), t=t); number_(c, "25!", 1540, 270, pop(t, a), "#8fd0ff", t=t)


@shot(12)
def b12(c, t, u, d):
    def go():
        fig(c, OLDMAN, 1480, 1000, 1.5, t, 1, True); fig(c, COUPLE, 1750, 1000, 1.45, t, 2, True); man(c, SETH, 760, 1240, 1.45, t, "greed", Q.belly_n(SETH, t), Q.rest_f(t), col=SUN, look=(.6, -.1))
    moh(c, t, u, d, go, (1.06, 1.16), 940, 570, 3); chip(c, "सेठ जी", 400, 200, pop(t, T(12, "सेठ") - .05), RED, 130, "#ffffff", -3); number_(c, "60 साल", 1330, 230, pop(t, T(12, "60") - .1), size=220, t=t)


def wed(c, x, y, k, t=0.0, aged=False, frame=False):
    """The wedding photograph: two young faces."""
    c.save(); c.translate(x, y); c.scale(k, k); c.save(); c.rectangle(-290, -216, 580, 432); c.clip(); c.set_source_rgb(.86, .74, .56); c.paint()
    act(c, SETH if aged else YSETH, -120, 560, 1.02, .4, SUN, legs=False, still=0, **{**MOOD["warm"], **Q.rest(.4), "look": (.3, 0)}); act(c, SAV if aged else SUMY, 130, 560, .98, .4, SUN, legs=False, still=0, flip=True, **{**MOOD["warm"], **Q.rest(.4), "look": (.3, 0)})
    c.set_source_rgba(.60, .40, .20, .22 if not aged else .06); c.paint(); c.restore()
    if frame:
        w, h = FRAME_.get_width() / 2, FRAME_.get_height() / 2; c.scale(2.02, 1.96); c.translate(-w / 2, -h / 2); c.rectangle(-10, -10, w + 20, h + 20); c.rectangle(w * .955, h * .075, -w * .91, h * .85); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); P.put(c, FRAME_, .5); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.restore()


@shot(13)
def b13(c, t, u, d):                                            # the face of the wedding photograph
    a = T(13, "और उन्हें") - .1
    if t < a:
        paper(c, t, ((.18, .08, .10), (.42, .18, .18))); cal(c, 640, 540, 1.35 * pop(u, .02), "सालगिरह", "35वीं", (.70, .12, .30), 230, "इतवार"); hearts(c, t, 1360, 820, 9, 260, 620, 1.5)
    else:
        w = t - a; loc(c, "machine:bed", 1000, mix(420, 380, w / 4), mix(1.5, 1.75, w / 4), lambda: wed(c, 797, 217, .45, t), 0, 0, 1.05); light(c, GLOW, 800, 420, 6, .25) if False else None; tt(c, "यही चेहरा!", 160, 1500, 880, pop(t, T(13, "चेहरा।") - .1), 3, "#ffe27a", NOTEXT)


def bedr(c, t, u, d, f, z=(1.05, 1.13), cx=960, cy=570, blur=3, k=1.0):
    loc(c, "machine:bed", cx, cy, mix(z[0], z[1], u / d), lambda: (wed(c, 797, 217, .45), f()), 0, blur, k)


@shot(14)
def b14(c, t, u, d):
    bedr(c, t, u, d, lambda: (man(c, SETH, 560, 1240, 1.36, t, "warm", Q.belly_n(SETH, t), Q.rest_f(t), col=HOMEY, look=(.6, 0)), man(c, SAV, 1400, 1240, 1.36, t, "warm", Q.hip_n(SAV, t), Q.give_f(t, lv(t), -8), say=14, col=HOMEY, flip=True, look=(.6, 0), smile=.9)))


@shot(15)
def b15(c, t, u, d):                                            # he is shy
    bedr(c, t, u, d, lambda: man(c, SETH, 820, 1300, 1.70, t, "warm", Q.chest_n(SETH, t), Q.rest_f(t), say=15, col=HOMEY, look=(.5, .35), smile=.9, lid=.18), (1.14, 1.28), 900, 540, 6); hearts(c, t, 1330, 760, 8, 170, 460, 1.3)


# ---------- the first ride
@shot(16)
def c16(c, t, u, d):
    def go():
        fig(c, SCHAIR, 960, 1010, 2.0 * (1 + .006 * math.sin(t * 1.5)), t, 0, sway=.2)
    loc(c, "machine:cabin", 960, 600, mix(1.04, 1.16, u / d), go, 0, 3, .85); light(c, BLUE_L, 960, 480, 9, .35)
    for i in range(6):                                          # music in the air
        v = (t * .22 + i / 6) % 1; x, y = 1300 + 420 * v + 40 * math.sin(t + i), 640 - 420 * v; c.arc(x, y, 17, 0, 7); c.set_source_rgba(1, 1, 1, .9 * math.sin(math.pi * v)); c.fill(); c.move_to(x + 15, y); c.line_to(x + 15, y - 66); c.line_to(x + 40, y - 52); c.set_line_width(7); c.stroke()
    chip(c, "पहली बैठक मुफ़्त!", 480, 170, pop(t, T(16, "मुफ़्त") - .1), GREEN, 100, "#ffffff", -3)


@shot(17)
def c17(c, t, u, d):                                            # he comes out dancing
    a = T(17, "और नाचने") - .15
    def go():
        mach(c, 1060, 960, 1.55, t, 1.2); light(c, BLUE_L, 1066, 700, 4 * ez(t, T(17, "दरवाज़ा") - .1, T(17, "खुला।")), .9)
        if t < a:
            q = ez(t, T(17, "सेठ") - .1, a); act(c, SETH, mix(1066, 760, q), mix(960, 1015, q), mix(.56, .68, q), t, SUN, **{**MOOD["warm"], **Q.rest(t), "flip": True}) if t > T(17, "सेठ") - .2 else None
        else:
            w = t - a; b = w * 5.6; fig(c, SDANCE, 760 + 60 * math.sin(w * 2.8), 1030 - 46 * abs(math.sin(b)), 1.75, 0, 0, int(b / math.pi) % 2 == 1, sway=0, rot=7 * math.sin(b))
    moh(c, t, u, d, go, (1.04, 1.14), 960, 590); confetti(c, t - a, 80) if t > a else None


@shot(18)
def c18(c, t, u, d):
    a = T(18, "मैं") - .1; h = 16 * abs(math.sin(t * 9))
    moh(c, t, u, d, lambda: man(c, SETH, 700, 1260 - h, 1.50, t, "greed", Q.rest_n(t), Q.fist_f(t, lv(t)) if t > a else Q.give_f(t, lv(t)), say=18, col=SUN, smile=1, look=(.6, 0)), (1.08, 1.18), 900, 560, 5); number_(c, "40?!", 1380, 260, pop(t, T(18, "40") - .1), "#ffe27a", "#7a1010", 280, t)


@shot(19)
def c19(c, t, u, d):
    moh(c, t, u, d, lambda: (man(c, SETH, 1450, 1240, 1.34, t, "happy", Q.chest_n(SETH, t), Q.rest_f(t), col=SUN, flip=True, look=(.6, 0)), man(c, GOLU, 520, 1240, 1.42, t, "sly", Q.rest_n(t), Q.give_f(t, lv(t)), say=19, col=SUN, look=(.7, 0), smile=1)), (1.06, 1.14), 960, 570, 4)


@shot(20)
def c20(c, t, u, d):                                            # why so sweet
    a = T(20, "क्योंकि") - .1
    moh(c, t, u, d, lambda: man(c, GOLU, 620, 1250, 1.50, t, "sly", Q.chest_n(GOLU, t), Q.hold_f(t, 1010, 180, lambda q: (sheet_(q, 60, -120, 1, 5, 360, 240, lambda s: (word(s, txt("1 ग्राहक लाओ", 52, "#1b2a5a", "#ffffff", 0), 0, -54), word(s, txt("DISCOUNT!", 66, "#a01818", "#ffffff", 0), 0, 38)), (.98, .92, .62)))) if t > a else Q.rest_f(t), col=SUN, look=(-.3, 0) if t < a else (.6, 0), smile=1), (1.10, 1.20), 900, 560, 5)
    if t > a:
        money(c, (1700, 300), (1180, 620), t - T(20, "discount"), 10, "₹", 160, 34) if t > T(20, "discount") else None


@shot(21)
def c21(c, t, u, d):
    loc(c, "machine:hall", 960, 540, mix(1.04, 1.12, u / d), None, 0, 6, .60); slate(c, 960, 480, 1.18 * pop(u, .02), t, (("10 बैठक", "₹6,000", T(21, "6,000") - .1, "#ffe27a"), ("25 का बनो!", "₹90,000", T(21, "90,000") - .1, "#ff9d7a")), "महा-पैकेज" if t > T(21, "महा-पैकेज...") - .1 else "RATE LIST")
    k = pop(t, T(21, "90,000") + .1); stamp(c, "महा-पैकेज!", 1460, 860, t - T(21, "90,000") - .1, -9, RED, 120) if k > .03 else None


@shot(22)
def c22(c, t, u, d):
    paper(c, t, ((.18, .08, .08), (.40, .18, .14))); cal(c, 600, 540, 1.40 * pop(u, .02), "आख़िरी तारीख़", "इतवार", (.80, .14, .12), 160); k = pop(t, T(22, "वही") - .1); tt(c, "वही", 200, 1390, 380, k, -3, "#ffffff", "#7a1010"); tt(c, "सालगिरह!", 230, 1390, 620, k * (1 + .02 * math.sin(t * 7)), 3, "#ffe27a", "#7a1010")
