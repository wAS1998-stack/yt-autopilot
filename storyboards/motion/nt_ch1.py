# Helpers of the story of the twenty rupee note, then chapters 1 and 2: a stranger gives and is gone, a crowd runs, an inspector cries. Runs inside note_full.py.
from lottery_cast import QUEUE                                 # noqa
from machine_cast import OLDMAN, OLDWOMAN, COUPLE              # noqa
from petrol_cast import LAUGHB, LAUGHG                         # noqa
from ticket_cast import GRANNY                                 # noqa
from note_cast import *                                        # noqa

BAD, KAK, KAO = AC.Actor(str(VN / "bade.png"), BADE), AC.Actor(str(VN / "kaka.png"), KAKA), AC.Actor(str(VN / "kaka.png"), KAKAO)
DID = Lady(str(A / "v5/suman.png"), SAVITRI)
for i_, w_ in enumerate((BAD, KAK, KAO, DID)):
    SEED[id(w_)] = 4 + 2 * i_
NITE, LAMP, OLDN, FOGC, OFFC, ROOMY = (.04, .06, .22, .26), (.70, .34, .06, .12), (.06, .08, .24, .26), (.55, .60, .70, .14), (1, .95, .85, .04), (.45, .30, .10, .10)
PINK = (.94, .66, .56)


def pl(c, n, t, u, d, f=None, z=(1.04, 1.12), cx=960, cy=560, blur=0, k=1.0):
    loc(c, n if ":" in n else "note:" + n, cx, cy, mix(z[0], z[1], min(1.25, u / max(.1, d))), f, 0, blur, k)


def _foggy():
    y, x = np.mgrid[-1:1:200j, -1:1:200j]; a = np.clip(1 - np.sqrt(x ** 2 + y ** 2), 0, 1) ** 1.6
    return P.surf(np.dstack([np.full((200, 200), 236, np.uint8), np.full((200, 200), 226, np.uint8), np.full((200, 200), 214, np.uint8), (a * 255).astype(np.uint8)]))


FOG_ = _foggy()


def fog(c, t, a=.30, y=760, n=9, v=26):
    """Cold mist that drifts through the picture."""
    for i in range(n):
        x = (i * 331 + t * v * (1 + .3 * (i % 3))) % 2700 - 400; c.save(); c.translate(x, y + 90 * math.sin(i * 2.1) + 14 * math.sin(t * .6 + i)); c.scale(5.2 + 1.6 * math.sin(i), 1.5 + .5 * math.sin(i * 1.7)); c.translate(-100, -100); P.put(c, FOG_, 1, a); c.restore()


def breath(c, t, x, y, k=1.0, every=1.7):
    """Warm breath in the cold."""
    v = (t % every) / every
    if v < .75:
        q = v / .75; c.save(); c.translate(x + 120 * k * q, y - 26 * k * q); c.scale(k * (.25 + .75 * q), k * (.18 + .5 * q)); c.translate(-100, -100); P.put(c, FOG_, 1, .55 * math.sin(math.pi * q)); c.restore()


def n20(c, x, y, k=1.0, rot=0, s="₹20", col=PINK, glow=0.0):
    """The bank note of the story: plain, with only its worth."""
    if k < .03:
        return
    if glow:
        light(c, GLOW, x, y, 4.4 * k, glow)
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k); box(c, -170, -78, 340, 156, 9, col, INK, 6, .3); rr(c, -152, -60, 304, 120, 6); c.set_source_rgba(.45, .16, .10, .55); c.set_line_width(4); c.stroke(); c.arc(0, 0, 54, 0, 7); c.set_source_rgba(1, 1, .95, .55); c.fill()
    for sx in (-1, 1):
        for sy in (-1, 1):
            c.arc(130 * sx, 40 * sy, 9, 0, 7); c.set_source_rgba(.45, .16, .10, .45); c.fill()
    word(c, txt(s, 80, "#6a1a12", "#ffffff", 0), 0, 2); c.restore()


def page_(c, x, y, k, rows, head=None, w=820, h=900, rot=-2, col=(.98, .95, .86)):
    """A page of the red notebook; rows = (words, how far written 0..1, colour)."""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k); box(c, -w / 2 - 26, -h / 2 - 22, w + 52, h + 44, 20, (.62, .12, .12), INK, 9); box(c, -w / 2, -h / 2, w, h, 8, col, INK, 5, 0)
    for i in range(int(h / 92)):
        c.rectangle(-w / 2 + 18, -h / 2 + 108 + 92 * i, w - 36, 2.4); c.set_source_rgba(.25, .40, .70, .38); c.fill()
    c.rectangle(-w / 2 + 96, -h / 2 + 8, 3.4, h - 16); c.set_source_rgba(.85, .20, .20, .5); c.fill()
    if head:
        word(c, txt(head, 74, "#7a1010", "#ffffff", 0), 0, -h / 2 + 62)
    for i, (s, q, cc) in enumerate(rows):
        if q > 0:
            g = txt(s, 118, cc, "#ffffff", 0); W_ = g.get_width(); yy = -h / 2 + 250 + 184 * i; c.save(); c.rectangle(-w / 2 + 120, yy - 130, W_ * q + 10, 260); c.clip(); word(c, g, -w / 2 + 126 + W_ / 2, yy); c.restore()
            if q < 1:                                           # the pen
                px, py = -w / 2 + 126 + W_ * q, yy + 30 + 10 * math.sin(q * 60); c.save(); c.translate(px, py); c.rotate(.62); rr(c, -9, -190, 18, 176, 8); c.set_source_rgb(.10, .22, .52); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(4); c.stroke(); c.move_to(-9, -16); c.line_to(0, 6); c.line_to(9, -16); c.close_path(); c.set_source_rgb(.8, .8, .82); c.fill_preserve(); c.stroke(); c.restore()
    c.restore()


def giver(c, x, y, k, t, flip=False, go=0.0, col=NITE, back=False, seed=0):
    """The man with the hat and the scarf over his face. go: he walks."""
    b = go * 12 * abs(math.sin(t * 6.4)); tint(c, lambda: fig(c, B_BACK if back else B_GIVE, x, y - b, k, t, seed, flip, rot=go * 1.6 * math.sin(t * 6.4), sway=.5), col)


def sedan(c, x, y, k, t, go=0.0, flip=False, lamp=0.0, col=None):
    """The old round car, wheels on the road at y."""
    j = go * 3 * math.sin(t * 34); f_ = lambda: thing(c, SEDAN, x, y - SEDAN.get_height() / 4 * k + j, k, 0, flip)
    shadow(c, x, y - 4, SEDAN.get_width() / 4 * k * .92, .4); tint(c, f_, col) if col else f_()
    if lamp:
        s = -1 if flip else 1; lx, ly = x + s * 300 * k, y - 126 * k; light(c, GLOW, lx, ly, 2.6 * k * lamp, .95); c.move_to(lx, ly - 8); c.line_to(lx + s * 760 * k, ly - 120 * k); c.line_to(lx + s * 760 * k, ly + 170 * k); c.close_path(); g = cairo.LinearGradient(lx, 0, lx + s * 760 * k, 0); g.add_color_stop_rgba(0, 1, .94, .70, .40 * lamp); g.add_color_stop_rgba(1, 1, .94, .70, 0); c.set_source(g); c.fill()


# ---------- 1. a stranger in December
@shot(1)
def a1(c, t, u, d):
    b, e = T(1, "आपके") - .25, T(1, "और ग़ायब") - .05; q = ez(u, .1, b - T(1) + .1 if b - T(1) > .4 else 1.2); x = mix(-420, 560, q); g = ez(t, e, e + .55); w = ez(t, b, b + 1.0); h = ez(t, b + .2, b + .9)
    def go():
        fog(c, t, .26, 700)
        if g < 1:
            c.push_group(); giver(c, x, 1040, 1.72, t, go=1 - ez(t, b - .4, b)); c.pop_group_to_source(); c.paint_with_alpha(1 - g)
        breath(c, t, x + 60, 1040 - 730, 1.2) if g < .2 else None
        arm_(c, mix(1700, 985, h), mix(1500, 425, h), 1.85, 152, GOLU, "fore_open", 1200, (.80, .53, .34)); n20(c, 965, 296, .46 * ez(t, b + .75, b + .95), -8, "₹100", (.72, .80, .90), .7 * h)
        if g > 0:
            for i in range(9):
                a = i * .7; r = 330 * g; c.save(); c.translate(560 + r * math.cos(a), 640 + r * .8 * math.sin(a)); c.scale(2.2, 1.8); c.translate(-100, -100); P.put(c, FOG_, 1, .6 * (1 - g)); c.restore()
        fog(c, t + 40, .30, 960)
    pl(c, "bazaar", t, u, d, go, (1.04, 1.24), 860, 500, 2, .62); tt(c, "ग़ायब!", 230, 480, 520, pop(t, e + .1), -3, "#ffffff", "#0c1a38")


@shot(2)
def a2(c, t, u, d):                                             # no name, no address, every December
    a = T(2, "और ऐसा") - .1; m = [T(2, "हर साल...") - .1, T(2, "हर दिसंबर।") - .1]
    if t < a:
        pl(c, "busstand", t, u, 3, lambda: (fog(c, t, .25, 760), giver(c, mix(1050, 1190, u / 3), mix(985, 930, u / 3), mix(1.35, 1.10, u / 3), t, go=1, back=True), fog(c, t + 20, .3, 980)), (1.05, 1.14), 1060, 600, 0, .9); chip(c, "नाम: ?", 420, 330, pop(t, T(2, "नाम।") - .1), (.10, .08, .07), 150, "#ffffff", -3); chip(c, "पता: ?", 420, 580, pop(t, T(2, "पता।") - .1), (.10, .08, .07), 150, "#ffffff", 2)
    else:
        paper(c, t, ((.05, .07, .16), (.12, .17, .34))); w = t - a
        for i, (dd, x, r) in enumerate((("9", 380, -5), ("17", 760, 3), ("24", 1140, -3), ("30", 1520, 5))):
            k = pop(t, a + .28 * i); c.save(); c.translate(x, 420); c.rotate(math.radians(r + 1.2 * math.sin(t * 1.7 + i))); cal(c, 0, 0, .74 * k, "दिसंबर", dd, (.16, .28, .52), 230); c.restore()
        snow(c, t, .35, 60); tt(c, "हर साल!" if t < m[1] else "हर दिसंबर!", 200, 960, 815, pop(t, m[0] if t < m[1] else m[1]), -2, "#ffe27a", "#7a1010")


@shot(3)
def a3(c, t, u, d):                                             # a laundry, a barber, a bench
    a, b = T(3, "कभी नाई") - .1, T(3, "कभी... bus") - .1
    n_ = lambda x, y, w: n20(c, x, y, .34, 8, "₹100", (.72, .80, .90), .5 * ez(w, .4, .8))
    if t < a:
        pl(c, "bazaar", t, u, 3, lambda: (fig(c, IRONER, 640, 1010, 1.55, t, 0, sway=.5), giver(c, mix(1700, 1270, ez(u, 0, .9)), 1020, 1.52, t, True, 1 - ez(u, .6, .9), LAMP)), (1.05, 1.13), 940, 590)
    elif t < b:
        w = t - a; pl(c, "barber", t, w, 3, lambda: (fig(c, BARBER_, 640, 1010, 1.60, t, 1, sway=.5), giver(c, mix(1800, 1330, ez(w, 0, .9)), 1020, 1.55, t, True, 1 - ez(w, .6, .9), (.30, .30, .10, .08))), (1.05, 1.13), 980, 590)
    else:
        w = t - b; pl(c, "busstand", t, w, 3, lambda: (thing(c, LBENCH, 700, 900, .92), fog(c, t, .2, 800), fig(c, OLDWOMAN, 700, 985, 1.30, t, 2, sway=.6), giver(c, mix(1750, 1130, ez(w, 0, .9)), 1000, 1.45, t, True, 1 - ez(w, .6, .9)), fog(c, t + 30, .25, 1000)), (1.05, 1.15), 900, 610)


@shot(4)
def a4(c, t, u, d):                                             # those who know keep quiet
    b, e = T(4, "अख़बार") - .1, T(4, "बताया") - .15
    sky(c, (.05, .07, .13), (.11, .14, .24)); light(c, GLOW, 520, 520, 8, .35); light(c, BLUE_L, 1400, 520, 9, .30)
    man(c, COP, 460, 1240, 1.46, t, "calm" if t < e else "firm", Q.rest_n(t), {"arm_f": {"up": 118, "bend": 118, "shape": "point"}} if False else Q.rest_f(t), col=(.10, .10, .20, .12), look=(.6, 0), lid=.2)
    k = pop(t, b); fig(c, REPORTER, 1500, 1060, 1.80 * k, t, 0, sway=.6) if k > .03 else None
    if t > e:
        box(c, 720, 90, 500, 290, 16, (.96, .94, .88), INK, 8); word(c, txt("नाम:", 120, "#1b1410", "#ffffff", 0), 970, 165); q = ez(t, e + .1, e + .5); c.rectangle(760, 240, 420 * q, 96); c.set_source_rgb(.06, .05, .06); c.fill()
    tt(c, "चुप!", 230, 970, 600, pop(t, e + .25), -4, "#ffe27a", "#7a1010")


@shot(5)
def a5(c, t, u, d):                                             # one note on a floor
    a = T(5, "एक ढाबे") - .2; q = ez(t, a, a + 2.2); z = mix(1.05, 1.9, q)
    pl(c, "dhaba", t, 0, 1, lambda: (thing(c, TABLE_, 620, 905, .86), thing(c, STOOL_R, 860, 945, .86), light(c, GLOW, 1180, 962, 5 * ez(t, a, a + 1), .9), c.save(), c.translate(1180, 968), c.scale(1, .42), n20(c, 0, 0, .46, -14), c.restore()), (z, z), mix(900, 1130, q), mix(540, 830, q), 0, .92)
    dark(c, ez(t, VO.span[5][1] + .25, VO.span[5][1] + .6))


@shot(5, None, VO.span[5][1] + .6 - VO.span[5][0])
def a5t(c, t, u, d):                                            # title
    pl(c, "dhaba_out", t, u, d, lambda: fog(c, t, .28, 860), (1.03, 1.10), 980, 540, 1, .86); tt(c, "ढाबे का एक ₹20...", 170, 960, 180, pop(u, .05), -2, "#ffffff", "#0c2038"); tt(c, "28 साल बाद लौटा!", 215, 960, 410, pop(u, .35), -3, "#ffe27a", "#7a1010"); tt(c, "सच्ची घटना पर आधारित", 70, 960, 960, pop(u, .8), 0, "#ffe9b0", NOTEXT)


# ---------- 2. the crowd and the inspector
@shot(6)
def b6(c, t, u, d):
    a, b = T(6, "देख") - .1, T(6, "दौड़!") - .1
    if t < b:
        def go():
            fig(c, MA_KID, 1240, 1000, 1.42, t, 0, sway=.6); giver(c, 860, 1010, 1.46, t, False, 0, LAMP)
            k = ez(t, a, a + .5); tint(c, lambda: [fig(c, QUEUE[i % 6], -60 + 118 * i + 60 * k, 1050, 1.22, t, i) for i in range(4)], (.10, .06, .10, .30)); tint(c, lambda: [fig(c, QUEUE[(i + 3) % 6], 1960 - 118 * i - 60 * k, 1050, 1.22, t, i + 7, True) for i in range(3)], (.10, .06, .10, .30))
        pl(c, "bazaar", t, u, d, go, (1.05, 1.18), 950, 590)
        for i, x in enumerate((230, 420, 1690)):
            tt(c, "!", 190, x, 330 - 12 * abs(math.sin(t * 8 + i)), pop(t, a + .12 * i), (-6, 4, 6)[i], "#ffe27a", "#7a1010")
    else:
        w = t - b; pl(c, "bazaar", t, w, 1.6, lambda: (tint(c, lambda: fig(c, B_RUN, 1440 + 60 * w, 1000 - 26 * abs(math.sin(t * 9)), 1.45, t, 0, rot=3 * math.sin(t * 9), sway=0), LAMP), fig(c, MOB, 560 + 110 * w, 1020 - 18 * abs(math.sin(t * 9 + 1)), 1.75, t, 0, rot=2 * math.sin(t * 9 + 1), sway=0)), (1.10, 1.16), 980, 600, 1.5); tt(c, "दौड़!", 300, 960, 230, pop(t, b), -4, "#ffe27a", "#7a1010")


@shot(7)
def b7(c, t, u, d):
    X = (t * 620) % 900
    pl(c, "bazaar", t, u, d, None, (1.25, 1.30), 700 + X * .25, 620, 9, .86); fig(c, MOB, 1010, 1080 - 22 * abs(math.sin(t * 9 + 1)), 1.55, t, 0, rot=2 * math.sin(t * 9 + 1), sway=0); man(c, MUK, 640, 1240 - 30 * abs(math.sin(t * 9.5)), 1.44, t, "greed", {"arm_n": {"up": 62 + 8 * math.sin(t * 9), "bend": 20, "shape": "open"}, "arm_f": {"up": 84 + 8 * math.sin(t * 9 + 1), "bend": 14, "shape": "open"}}, say=7, col=LAMP, look=(.8, 0), sweat=3, lean=7)
    for i in range(12):
        y = 120 + 80 * i; x = (2200 - t * 2600 - i * 431) % 2600 - 300; c.rectangle(x, y, 260, 5); c.set_source_rgba(1, 1, 1, .22); c.fill()


@shot(8)
def b8(c, t, u, d):                                             # people on the roof, then the police station
    a, b = T(8, "वो किसी") - .1, T(8, "और सीधा") - .1
    if t < a:
        j = 7 * math.sin(t * 21)
        def go():
            fig(c, CLAP, 700, 700 + j, .92, t, 0); fig(c, JUMP, 960, 640 + j - 60 * abs(math.sin(t * 5)), .86, t, 1); fig(c, LAUGHB[0], 1230, 700 + j, .95, t, 2); sedan(c, 960, 1010 + j, 1.75, t, 1, col=LAMP); fig(c, MOB, 330, 1050, 1.35, t, 3); fig(c, QUEUE[2], 1640, 1040, 1.35, t, 4, True); fig(c, QUEUE[3], 1780, 1050, 1.35, t, 5, True)
        pl(c, "bazaar", t, u, 3, go, (1.05, 1.12), 960, 580)
    elif t < b:
        w = t - a; pl(c, "bazaar", t, w, 2, lambda: (fig(c, MOB, 420 + 80 * w, 1030, 1.45, t, 3), sedan(c, 900 + 900 * w * w, 1010, 1.45, t, 1, lamp=1, col=LAMP), [thing(c, PUFFY, 700 + 700 * w * w - 120 * i, 960 - 20 * i, .5 + .25 * i, 0, False, max(0, .5 - .4 * w)) for i in range(4)] if False else None), (1.05, 1.10), 1000, 580); tt(c, "बाल-बाल बचा!", 170, 960, 190, pop(t, a + .1), -2, "#ffffff", NOTEXT)
    else:
        pl(c, "v3:thana" if False else "thana", t, t - b, 3, None, (1.02, 1.12), 960, 540) if False else loc(c, "thana", 960, 540, mix(1.02, 1.12, (t - b) / 3), None); cap_card(c, "थाना", t - b, 2.6, 960, 170, 150)


def thn(c, t, u, d, f, z=(1.04, 1.12), cx=960, cy=560, blur=3):
    loc(c, "thana", cx, cy, mix(z[0], z[1], u / d), f, 0, blur)


@shot(9)
def b9(c, t, u, d):
    thn(c, t, u, d, lambda: (man(c, COP, 1620, 1240, 1.42, t, "calm", Q.rest(t), col=ROOMY, flip=True, look=(.6, 0)), man(c, BAD, 490, 1240, 1.42, t, "warm", Q.chest_n(BAD, t), Q.give_f(t, lv(t), -6), say=9, col=ROOMY, look=(.6, 0), smile=.7)), (1.05, 1.13), 960, 570, 4)


@shot(10)
def b10(c, t, u, d):
    a = T(10, "आपकी") - .1
    thn(c, t, u, d, lambda: man(c, COP, 760, 1290, 1.66, t, "stun" if t < a else "doubt", Q.rest_n(t), Q.give_f(t, lv(t)) if t > a else Q.shrug(t), say=10, col=ROOMY, look=(.5, 0)), (1.12, 1.24), 930, 550, 6)
    for i, (x, y) in enumerate(((1350, 260), (1560, 420), (1330, 560))):
        tt(c, "?", 190 + 30 * i, x, y - 12 * math.sin(t * 4 + i), pop(t, T(10, "बाँटने") + .15 * i), (-10, 8, 14)[i], "#ffe27a", "#7a1010")


@shot(11)
def b11(c, t, u, d):                                            # still he comes along
    a = T(11, "फिर") - .1
    if t < a:
        thn(c, t, u, 3, lambda: man(c, COP, 700, 1280, 1.62, t, "doubt", Q.chest_n(COP, t) if hasattr(Q, "chest_n") else Q.rest_n(t), Q.rest_f(t), col=ROOMY, look=(.6, .1), lid=.3), (1.12, 1.18), 930, 550, 6); think(c, 1370, 330, pop(t, T(11, "पागल") - .15), lambda: tt(c, "पागल!", 120, 0, 6, 1, -4, "#7a1010", "#ffffff"), 880, 520, 215)
    else:
        w = t - a
        def go():
            for who, x0, sd in ((BAD, 860, 0), (COP, 560, 1)):
                x, p, g = run(x0, x0 + 150 * 3.2, a, a + 3.2, t, .62, 20.0); act(c, who, x, 1010, .62, t, LAMP, **{**MOOD["warm" if who is BAD else "doubt"], **p, **Q.rest_n(t), **Q.rest_f(t), "smile": .7 if who is BAD else -.2})
        pl(c, "bazaar", t, w, 3, go, (1.06, 1.14), 960, 600)


@shot(12)
def b12(c, t, u, d):                                            # three notes, three faces
    a, b, e = T(12, "दूसरा,") - .1, T(12, "तीसरा,") - .1, T(12, "फ़ीस") - .15
    cop = lambda x, m="calm": act(c, COP, x, 985, .46, t, LAMP, **{**MOOD[m], **Q.rest(t), "flip": True})
    if t < a:
        pl(c, "bazaar", t, u, 3, lambda: (cop(1640), fig(c, OLDWOMAN, 640, 1010, 1.42, t, 1, sway=.6), giver(c, 1060, 1010, 1.45, t, True, 0, LAMP, seed=1)), (1.06, 1.14), 900, 600); chip(c, "1", 260, 210, pop(t, T(12) + .1), RED, 170); hearts(c, t, 640, 560, 4, 90, 260, 1.0)
    elif t < b:
        w = t - a; pl(c, "bazaar", t, w, 3, lambda: (cop(1720, "warm"), fig(c, RICK, 560, 1020, 1.55, t, 1, sway=.4), giver(c, 1130, 1010, 1.45, t, True, 0, LAMP, seed=2)), (1.06, 1.14), 960, 600); chip(c, "2", 260, 210, pop(t, a + .1), BLUE, 170)
    else:
        w = t - b; pl(c, "bazaar", t, w, 5, lambda: (cop(420, "sad") if False else None, act(c, COP, 380, 985, .46, t, LAMP, **{**MOOD["warm"], **Q.rest(t), "tears": 1}), giver(c, 800, 1010, 1.45, t, False, 0, LAMP, seed=3), fig(c, MA_KID, 1260, 1010, 1.50, t, 1, sway=.6)), (1.06, 1.18), 1000, 600); chip(c, "3", 260, 210, pop(t, b + .1), GREEN, 170); stamp(c, "फ़ीस जमा!", 1620, 690, t - e - .3, -7, (.10, .60, .30), 120); hearts(c, t, 1260, 560, 5, 130, 300, 1.1) if t > e else None


@shot(13)
def b13(c, t, u, d):                                            # the hard man wipes his eyes
    a = T(13, "रूमाल") - .25; q = ez(t, a, a + .45); C = COP.c; J, k = C["J"], C["head_k"]; ex, ey = C["eyes"][0]
    x, y = J["neck_b"][0] + (ex - J["neck"][0]) * k, J["neck_b"][1] + (ey - J["neck"][1]) * k; j = math.sin(t * 7) * q
    wipe = {"arm_n": {"hand": (x + 2 + 13 * j, y + 62 + 5 * abs(j)), "elbow": -1, "shape": "fist", "short": .94, "short_f": .92}, "hold_n": lambda s: thing(s, HANKY, 6, -44, .62, 14 * j)}
    pl(c, "bazaar", t, u, d, lambda: man(c, COP, 760, 1280, 1.64, t, "cry", {**Q.near(COP, Q.rest_n(t), wipe, q), "hold_n": wipe["hold_n"]} if 0 < q < 1 else wipe if q >= 1 else Q.rest_n(t), Q.rest_f(t), col=LAMP, look=(.4, .2), tears=2, lid=.35), (1.12, 1.26), 920, 545, 7, .92)


@shot(14)
def b14(c, t, u, d):
    pl(c, "bazaar", t, u, d, lambda: (man(c, BAD, 1610, 1250, 1.42, t, "warm", Q.rest(t), col=LAMP, flip=True, look=(.6, 0)), man(c, COP, 500, 1250, 1.46, t, "sad", Q.chest_n(COP, t), Q.give_f(t, lv(t), -6), say=14, col=LAMP, look=(.6, 0), tears=1)), (1.06, 1.14), 960, 570, 6)


@shot(15)
def b15(c, t, u, d):
    a = T(15, "बीस") - .1
    pl(c, "bazaar", t, u, d, lambda: man(c, BAD, 700, 1290, 1.66, t, "warm", Q.chest_n(BAD, t), Q.rest_f(t), say=15, col=LAMP, look=(.5, -.05), smile=.8, lid=.12), (1.12, 1.26), 920, 550, 8, .85); k = pop(t, a); n20(c, 1430, 480, 1.7 * k, -7 + 2 * math.sin(t * 2), glow=.8 * min(1, k))


@shot(16)
def b16(c, t, u, d):                                            # back through the years
    a = T(16, "चलना") - .1; q = ez(t, a, VO.span[16][1] + .7)
    if t < a:
        pl(c, "bazaar", t, u, 3, lambda: (light(c, GLOW, 900, 600, 10, .4), tint(c, lambda: fig(c, B_SIT, 900, 1030, 1.75, t, 0, sway=.5), LAMP)), (1.08, 1.20), 900, 600, 5, .8)
    else:
        w = t - a; paper(c, t * 3, ((.16, .10, .05), (.52, .34, .14)))
        for i in range(12):                                     # the pages fly back
            v = (w * 1.15 - i * .09) % 1.25
            if v < 1:
                s = 1.0 - .55 * v; x = 960 + (820 if i % 2 else -820) * v * v + 40 * math.sin(i); y = 520 + 260 * math.sin(i * 1.9) * v; c.save(); c.translate(x, y); c.rotate((.9 if i % 2 else -.9) * v); c.scale(s * abs(math.cos(v * 3)) + .08, s); cal(c, 0, 0, .9, "दिसंबर", str(31 - (i * 5) % 30), (.52, .30, .12), 230); c.restore()
        c.save(); c.translate(960, 540); c.rotate(-w * 5.2); c.arc(0, 0, 190, 0, 7); c.set_source_rgba(1, .95, .80, .92); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(12); c.stroke()
        c.restore()
        for r, L_, w_ in ((-w * 9.0, 150, 12), (-w * 1.4, 100, 18)):
            c.move_to(960, 540); c.line_to(960 + L_ * math.sin(r), 540 - L_ * math.cos(r)); c.set_source_rgb(*INK[:3]); c.set_line_width(w_); c.set_line_cap(RND); c.stroke()
        tt(c, "बरसों पहले...", 190, 960, 920, pop(t, T(16, "बरसों") - .1), 0, "#ffffff", NOTEXT); c.set_source_rgba(1, .97, .88, ez(t, VO.span[16][1] + .5, VO.span[16][1] + .9)); c.paint()
