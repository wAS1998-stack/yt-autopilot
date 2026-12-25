def stool(c, x, y, w, h):
    """A little wooden table for the cake."""
    for s in (-1, 1):
        c.rectangle(x + s * (w / 2 - 34) - 14, y + 20, 28, h - 20); c.set_source_rgb(.36, .19, .10); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    box(c, x - w / 2, y - 14, w, 40, 8, (.56, .32, .17), INK, 6)


# Chapters 6 to 8: the queue, who is selling his address, and the birthday. Runs inside lottery_full.py.
@shot(44)
def f44(c, t, u, d):                                            # forty, a hundred and ten, two hundred
    a, b, e = T(44, "दूसरे"), T(44, "तीसरे"), T(44, "200")
    n = 3 if t < a else (7 if t < b else 13)
    def go():
        window_boy(c, t, cake=False) if False else None
        for i in range(n):
            t0 = T(44) if i < 3 else (a if i < 7 else b)
            q = ez(t, t0 + .06 * (i % 7) - .2, t0 + .06 * (i % 7) + .45)
            fig(c, QUEUE[(i * 5) % 6], mix(2100, 1230 + 118 * i - (0 if i < 6 else 0), q) if i < 6 else mix(-260, 860 - 118 * (i - 6), q), 960 + 10 * (i % 2), 1.12, t, i, i < 6)
    loc(c, "5:lane", 960, 620, mix(1.12, 1.02, u / d), go)
    s, w, day = ("40", "40", "दिन 1") if t < a else (("110", "110", "दिन 2") if t < b else ("200", "200", "दिन 3"))
    chip(c, day, 330, 150, pop(t, T(44) if t < a else (a if t < b else b)), (.10, .07, .06), 96, "#ffe9b0", -3)
    word(c, txt(f"{s} लोग", 200, "#ffffff", "#7a1010", 18), 1130, 190, pop(t, T(44, w) - .05))


def desk(c, t, y=880):
    box(c, 1090, y, 900, 44, 8, (.55, .32, .17), INK, 7, .3); c.rectangle(1090, y + 44, 900, 400); c.set_source_rgb(.36, .20, .11); c.fill()


def asks(c, t, u, d, who, n, name, amount, w1, w2, k=2.0):
    """One face of the queue in front of him."""
    def go():
        man(c, DIN, 1560, 1200, 1.25, t, "sad", Q.rest_n(t), Q.hold_f(t, 900, 330, lambda q: (q.save(), q.scale(-1, 1), fig(q, DIARY, -10, 40, .62, 0, 0, sway=0), q.restore())), col=SUN, flip=True, tears=0, look=(.6, .1))
        line_up(c, t, 3, 60, -40, 1050, 1.2, False, 2, (.1, .1, .2, .35))
        o = lv(t); fig(c, who, 560, 1190 - 6 * o, k * (1 + .012 * o), t, 1, rot=2.0 * o * math.sin(t * 7))
    loc(c, "5:lane", 960, 560, mix(1.03, 1.12, u / d), go, 0, 4)
    chip(c, name, 980, 170, pop(t, T(n, w1)), BLUE, 84, "#ffffff", -2); tag(c, amount, 1010, 330, pop(t, T(n, w2)))


@shot(45)
def f45(c, t, u, d):
    asks(c, t, u, d, QUEUE[3], 45, "बेटी की शादी", "₹2 लाख", "बेटी", "2")


@shot(46)
def f46(c, t, u, d):
    asks(c, t, u, d, QUEUE[0], 46, "Operation", "₹3 लाख", "operation", "कुछ", 1.8)


@shot(47)
def f47(c, t, u, d):                                            # and somebody who needs nothing
    def go():
        man(c, DIN, 340, 1200, 1.25, t, "doubt", Q.rest(t), col=SUN)
        man(c, MUK, 1550, 1200, 1.36, t, "greed", Q.chest_n(MUK, t), Q.give_f(t, lv(t)), say=47, col=SUN, flip=True, lean=3)
    loc(c, "5:lane", 960, 560, mix(1.03, 1.12, u / d), go, 0, 4)
    chip(c, "छोटा सा business", 930, 170, pop(t, T(47, "छोटा")), BLUE, 80, "#ffffff", -2); word(c, txt("₹50 लाख!", 150, "#ffffff", "#7a1010", 15), 860, 340, pop(t, T(47, "50")), -3)


@shot(48)
def f48(c, t, u, d):
    loc(c, "5:lane", 960, 560, 1.25, None, 0, 12, .7)
    a = T(48)
    page(c, 960, 570, mix(1.02, 1.12, u / d), (("बेटी की शादी", "₹2 लाख", a), ("Operation", "₹3 लाख", a + .5), ("छत टूटी है", "₹1 लाख", a + 1.0), ("कॉलेज की फ़ीस", "₹4 लाख", a + 1.5), ("Mukesh", "₹50 लाख", a + 2.0), ("बैल मर गया", "₹60 हज़ार", a + 2.5)), t, -2 + math.sin(t * .8), wr=.45)


@shot(49)
def f49(c, t, u, d):                                            # the two numbers
    paper(c, t, ((.07, .06, .10), (.20, .13, .16)))
    act(c, DIN, 1560, 1230, 1.3, t, DUSKY, **{**MOOD["stun" if t > T(49, "27") else "worry"], **Q.rest(t), "legs": False, "flip": True, "look": (.6, .1)})
    a, b = T(49, "27"), T(49, "0")
    chip(c, "दिन 4", 330, 130, pop(u, .05), (.10, .07, .06), 90, "#ffe9b0", -3)
    word(c, txt("लोगों की माँग", 80, "#ffffff", "#140a06", 9), 700, 215, pop(t, T(49, "माँग"))); word(c, txt(f"₹{int(27 * ez(t, a - .4, a + .5))} करोड़", 230, "#ffe27a", "#7a1010", 20), 700, 420, pop(t, a - .4))
    word(c, txt("खाते में", 80, "#ffffff", "#140a06", 9), 700, 620, pop(t, T(49, "खाते"))); word(c, txt("₹0", 270, "#ff6a5c", "#140a06", 22), 700, 800, pop(t, b))


@shot(50)
def f50(c, t, u, d):                                            # nobody asks him
    q = T(50, "किसी")
    def go():
        fig(c, BABA[0], 960, 1000, 1.32, t, 2)
    loc(c, "5:lane", mix(930, 980, u / d), 620, mix(1.10, 1.3, u / d), go, 0, 2)
    for i in range(5):                                          # everybody else pushes past
        x = (-300 + ((t - T(50)) * (420 + 60 * i) + 460 * i) % 2700)
        tint(c, lambda: carry(c, QUEUE[(i * 2 + 1) % 6], x, 1290 + 30 * (i % 2), 1.5, t, i, 7), (.08, .07, .14, .55))
    think(c, 1470, 290, .9 * pop(t, T(50, "कि")), lambda: word(c, txt("आपको क्या चाहिए?", 60, "#1b0d08", "#ffffff", 0), 0, 0, 1), 1170, 400) if t > q else None


@shot(51)
def f51(c, t, u, d):                                            # the neighbour
    j = 6 * lv(t)
    def go():
        man(c, DIN, 1450, 1200, 1.28, t, "fear", Q.rest(t), col=EVE, flip=True)
        fig(c, POINTER, 560, 1180 + j * math.sin(t * 40), 1.95, t, 1, rot=1.6 * lv(t) * math.sin(t * 9), sway=.5)
        for i in range(3):                                      # angry steam
            w = (t * 1.4 + i / 3) % 1; c.arc(470 + 60 * i, 330 - 90 * w, 16 + 20 * w, 0, 7); c.set_source_rgba(1, .35, .25, .5 * (1 - w)); c.fill()
    loc(c, "5:lane", 960, 560, 1.05 + .06 * lv(t), go, 0, 4)
    chip(c, "पड़ोसी", 380, 170, pop(u, .05), BLUE, 84, "#ffffff", -3)
    if t > T(51, "हटाओ"):
        stamp(c, "या घर छोड़ो!", 1250, 200, t - T(51, "या", ) - .9, -5, RED, 120) if t > T(51, "छोड़ो") else None


@shot(52)
def f52(c, t, u, d):
    def go():
        act(c, SUM, 520, 1210, 1.28, t, EVE, (.6, 0), (15, -9), say=52, smile=-.5, tears=1, legs=False, **{**Q.belly_n(SUM, t), **Q.give_f(t, .4 * lv(t))})
        man(c, DIN, 1450, 1210, 1.3, t, "sad", Q.rest(t), col=EVE, flip=True, tears=0)
        fig(c, SADC[0], 960, 1180, 1.25, t, 1)
    loc(c, "5:kitchen", 960, 560, mix(1.04, 1.14, u / d), go, 0, 3)


@shot(53)
def f53(c, t, u, d):                                            # like a thief from his own house
    x = mix(1240, 330, ez(u, .6, d))
    def go():
        window_boy(c, t, cake=False)
        p = t * 4.2; s = math.sin(p)
        act(c, DIN, x, 985, .47, t, (.03, .05, .18, .52), (.8 * math.sin(t * 2.2), 0), (14, -9), wide=1.2, smile=-.4, flip=True, lean=8, near=(24 * s, 14 + 20 * max(0, -s)), far=(-24 * s, 14 + 20 * max(0, s)), arm_n={"up": -26 * s, "bend": 26}, arm_f={"up": 26 * s, "bend": 26})
    loc(c, "5:lane_n", mix(1080, 640, ez(u, .6, d)), 640, mix(1.3, 1.42, u / d), go)
    word(c, txt("₹25 करोड़ का मालिक", 110, "#ffe27a", "#140a06", 13), 1360, 150, pop(t, T(53, "25")) * (t < T(53, "आधी")) or .001)
    chip(c, "रात 12 बजे", 1480, 200, pop(t, T(53, "आधी")), (.10, .07, .06), 88, "#ffe9b0", 3)


# ---------- 7. who is selling the address
def suspect(c, who, name, x, y, k, t, mood="calm", col=SUN, q=0.0):
    if k < .03:
        return
    c.save(); c.translate(x, y); c.scale(k, k)
    box(c, -215, -270, 430, 560, 16, (.95, .92, .84), INK, 8)
    c.save(); c.rectangle(-190, -245, 380, 420); c.clip(); c.set_source_rgb(.36, .44, .54); c.paint(); act(c, who, 0, 330, .92, t, col, **{**MOOD[mood], "sweat": 0, "tears": 0, **Q.rest(t), "legs": False}); c.restore()
    word(c, txt(name, 80, "#7a1010", "#ffffff", 0), 0, 230)
    if q:
        c.arc(0, -40, 190 * q, 0, 7); c.set_source_rgb(.88, .1, .1); c.set_line_width(20); c.stroke()
    c.restore()


@shot(54)
def g54(c, t, u, d):
    loc(c, "door", 960, 560, mix(1.03, 1.12, u / d), lambda: man(c, DIN, 760, 1200, 1.28, t, "worry", Q.rest(t), col=(.03, .06, .20, .30), lid=.3), 0, 3)
    chip(c, "बहन का घर", 1420, 210, pop(u, .15), BLUE, 96, "#ffffff", 3)


@shot(54, "बाहर")
def g54b(c, t, u, d):                                           # only three people knew
    paper(c, t, ((.08, .05, .06), (.25, .11, .10)))
    word(c, txt("सिर्फ़ 3 को पता था", 110, "#ffffff", "#140a06", 13), 960, 140, pop(t, T(54, "सिर्फ़")))
    for who, n, x, w, col in ((SETH, "सेठ", 420, "सेठ,", SUN), (GOLU, "Golu", 960, "Golu", SUN), (MUK, "Mukesh", 1500, "Mukesh", SUN)):
        if t < T(54, w):
            suspect(c, who, "?", x, 610, 1.18 * pop(t, T(54, "सिर्फ़") + .1 + x / 4000), t, "calm", (.02, .02, .05, .95))
        else:
            suspect(c, who, n, x, 610, 1.18 * (1 + .12 * max(0, 1 - 4 * (t - T(54, w)))), t, "calm", col)


def winview(c, t, u, d, n=9, z=1.0):
    """What he sees when the curtain opens."""
    loc(c, "street", 960, 640, 1.12, lambda: line_up(c, t, n, 1700, -165, 1000, 1.18, True, 2, SUN, 6), 0, 2)
    for x, w in ((0, 330), (1590, 330)):
        c.rectangle(x, 0, w, 1080); c.set_source_rgb(.30, .24, .30); c.fill()
    c.rectangle(0, 0, 1920, 150); c.fill(); c.rectangle(0, 930, 1920, 150); c.fill()
    c.rectangle(330, 150, 1260, 780); c.set_source_rgb(.30, .16, .09); c.set_line_width(46); c.stroke_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); bars(c, 330, 150, 1260, 780, 8, (.24, .13, .08))


@shot(55)
def g55(c, t, u, d):
    e = T(55, "खुली")
    loc(c, "door", 760, 560, mix(1.2, 1.3, u / d), lambda: man(c, DIN, 860, 1320, 1.7, t, "calm" if t < e else "stun", Q.rest(t), col=(.10, .10, .20, .14), lid=1 if t < e - .1 else .02), 0, 7, 1.0)


@shot(55, "खिड़की")
def g55b(c, t, u, d):
    winview(c, t, u, d)
    q = ez(u, .05, .45)                                         # the curtain
    for s in (-1, 1):
        x0 = 960 if s > 0 else 330; w = 630
        c.save(); c.rectangle(330, 128, 1260, 830); c.clip()
        X = x0 + s * w * q
        for i in range(7):
            c.rectangle(X + i * w / 7, 128, w / 7 + 1, 830); g = .62 + .16 * (i % 2); c.set_source_rgb(g * .9, g * .30, g * .30); c.fill()
        c.restore()
    if t > T(55, "वही"):
        stamp(c, "वही LINE!", 960, 330, t - T(55, "वही"), -6, RED, 180)


@shot(56)
def g56(c, t, u, d):                                            # one of his own
    sky(c, (.03, .02, .05), (.18, .06, .09))
    a = T(56, "बेच")
    for i, (who, x) in enumerate(((SETH, 480), (GOLU, 960), (MUK, 1440))):
        act(c, who, x, 1230, 1.22, t, (.02, .02, .05, .94), **{**MOOD["calm"], **Q.rest(t), "legs": False}); word(c, txt("?", 190, "#ff6a5c", "#140a06", 15), x, 300 + 14 * math.sin(t * 3 + i), pop(t, T(56, "अपना") + .12 * i))
    light(c, RED_L, 960, 700, 9, .16 + .06 * math.sin(t * 5))
    word(c, txt("पता बेच दिया!", 150, "#ffffff", "#7a1010", 16), 960, 130, pop(t, a), -2)


@shot(57)
def g57(c, t, u, d):
    o = lv(t)
    loc(c, "street", 960, 600, mix(1.08, 1.16, u / d), lambda: (line_up(c, t, 4, 1800, -150, 1040, 1.2, True, 1, (.1, .1, .2, .3)), fig(c, QUEUE[2], 640, 1230 - 6 * o, 2.05 * (1 + .012 * o), t, 1, rot=2.2 * o * math.sin(t * 8))), 0, 4)
    tag(c, "पता: ₹100", 1270, 280, pop(t, T(57, "100")) * (1 + .02 * math.sin(t * 8)))


@shot(58)
def g58(c, t, u, d):                                            # the man of accounts makes a plan
    a = T(58, "जाल")
    loc(c, "door", 960, 560, mix(1.08, 1.2, u / d), lambda: man(c, DIN, 700, 1230, 1.4, t, "firm" if t < a else "sly", Q.rest_n(t), Q.hold_f(t, 940, 200, lambda q: (q.save(), q.translate(30, -34), fig(q, DIARY, 0, 60, .66, 0, 0, sway=0), q.restore())), col=(.03, .06, .20, .22), look=(.6, .3)), 0, 5)
    if t > a:                                                   # a web is drawn
        q = ez(t, a, a + .8); X, Y = 1400, 420
        c.set_source_rgba(1, 1, 1, .85); c.set_line_width(5)
        for i in range(10):
            z = i * math.pi / 5; c.move_to(X, Y); c.line_to(X + 330 * q * math.cos(z), Y + 330 * q * math.sin(z))
        c.stroke()
        for r in (90, 170, 250, 320):
            for i in range(11):
                z = i * math.pi / 5; (c.move_to if i == 0 else c.line_to)(X + r * q * math.cos(z), Y + r * q * math.sin(z))
            c.stroke()
        word(c, txt("जाल!", 210, "#ffe27a", "#7a1010", 18), X, Y, pop(t, a), -5)


SPOTS = ((SETH, "सेठ", "station", 60), (GOLU, "Golu", "पुराना godown", 61), (MUK, "Mukesh", "मेले का मैदान", 62))


@shot(59)
def g59(c, t, u, d):                                            # three people, three addresses
    paper(c, t, ((.06, .09, .14), (.14, .22, .32)))
    a = T(59, "अलग-अलग")
    for i, (who, n, p, _) in enumerate(SPOTS):
        y = 250 + 290 * i; k = pop(t, T(59) + .12 * i)
        chip(c, n, 420, y, k, BLUE, 100)
        q = ez(t, a - .3 + .22 * i, a + .1 + .22 * i)
        if q > 0:
            c.move_to(680, y); c.line_to(680 + 330 * q, y); c.set_source_rgb(1, .88, .5); c.set_line_width(14); c.stroke(); c.move_to(650 + 330 * q, y - 36); c.line_to(700 + 330 * q, y); c.line_to(650 + 330 * q, y + 36); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        chip(c, p, 1430, y, pop(t, a + .05 + .22 * i), RED, 92)


def secret(c, t, u, d, n, who, place_, din_mood="firm"):
    """One phone call of the trap: he on the left, the listener on the right, the false place above."""
    two(c, t, u / d, lambda: man(c, DIN, 930, 1190, 1.24, t, din_mood, ph(DIN, t), Q.rest_f(t), say=n, col=(.03, .06, .20, .22)), lambda: man(c, who, 1000, 1190, 1.22, t, "stun" if who is not MUK else "greed", ph(who, t), Q.rest_f(t), col=SUN, flip=True), "door", "street")
    chip(c, place_, 960, 170, pop(u, .25), RED, 96, "#ffffff", -2)


@shot(60)
def g60(c, t, u, d):
    secret(c, t, u, d, 60, SETH, "Station")


@shot(61)
def g61(c, t, u, d):
    secret(c, t, u, d, 61, GOLU, "पुराना Godown")


@shot(62)
def g62(c, t, u, d):
    secret(c, t, u, d, 62, MUK, "मेले का मैदान")


@shot(63)
def g63_(c, t, u, d):                                           # waiting
    def go():
        auto(c, 1240, 1000, 1.2, t)
        man(c, DIM, 560, 1230, 1.38, t, "worry", Q.rest(t), col=(.1, .1, .25, .12), look=(.8, 0))
    loc(c, "5:bazaar", 960, 580, mix(1.05, 1.14, u / d), go, 0, 3)
    clock(c, 1560, 250, 130, 7 * 60 + 60 * ez(u, 0, d), pop(u, .2), t * 6)
    word(c, txt("भीड़ कहाँ जाएगी?", 100, "#ffffff", "#7a1010", 13), 1060, 170, pop(t, T(63, "भीड़")))


@shot(64)
def g64(c, t, u, d):
    loc(c, "5:platform", mix(820, 1080, u / d), 560, 1.12)
    if t > T(64, "ख़ाली"):
        stamp(c, "ख़ाली!", 960, 420, t - T(64, "ख़ाली"), -8, RED, 200)


def rat(c, x, y, k, t):
    c.save(); c.translate(x, y - 5 * abs(math.sin(t * 16))); c.scale(k, k)
    c.move_to(-58, -14); c.curve_to(-110, -6, -120, -46, -160, -34); c.set_source_rgb(.62, .44, .42); c.set_line_width(7); c.stroke()
    c.save(); c.scale(1, .56); c.arc(0, -34, 60, 0, 7); c.restore(); c.set_source_rgb(.36, .33, .36); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.move_to(44, -40); c.curve_to(80, -44, 98, -22, 104, -14); c.curve_to(80, -4, 60, -4, 44, -8); c.close_path(); c.set_source_rgb(.36, .33, .36); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    c.arc(52, -46, 13, 0, 7); c.set_source_rgb(.72, .50, .50); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.arc(76, -27, 5, 0, 7); c.set_source_rgb(0, 0, 0); c.fill(); c.arc(105, -15, 5, 0, 7); c.set_source_rgb(.8, .4, .4); c.fill()
    c.restore()


@shot(64, "और godown")
def g64b(c, t, u, d):
    loc(c, "5:godown", mix(900, 1000, u / d), 560, mix(1.1, 1.2, u / d))


@shot(65)
def g65(c, t, u, d):                                            # only rats
    def go():
        man(c, GOLU, 900, 1220, 1.4, t, "doubt", ph(GOLU, t), Q.give_f(t, lv(t)), say=65, col=(.08, .06, .08, .24), look=(.3, .4))
        for i in range(3):
            q = (t - T(65, "चूहे") + .5 - .28 * i) * 900
            rat(c, -200 + q, 985 + 16 * i, .95, t + i) if t > T(65, "सिर्फ़") - .3 else None
    loc(c, "5:godown", 960, 560, mix(1.05, 1.12, u / d), go, 0, 2)
    if t > T(65, "चूहे"):
        stamp(c, "ख़ाली!", 1480, 250, t - T(65, "चूहे"), 7, RED, 140)


@shot(66)
def g66_(c, t, u, d):                                           # and there they all are
    a = T(66, "पूरी")
    q = ez(t, a - .35, a + .4)
    def go():
        for r, (y, k, n, dx) in enumerate(((700, .62, 17, 118), (800, .82, 13, 156), (930, 1.05, 10, 200))):
            line_up(c, t, n, -120 + 40 * r, dx, y, k, r % 2 == 1, r, SUN if r else (.9, .5, .3, .15), 7)
    loc(c, "5:mela", mix(470 + 60 * u, 960, q), mix(470, 580, q), mix(2.0, 1.03, q), go if t > a - .4 else None)
    if t > a:
        flash(c, t - a, .5); word(c, txt("पूरी भीड़!", 230, "#ffffff", "#7a1010", 20), 960, 200, pop(t, a))


@shot(67)
def g67_(c, t, u, d):
    loc(c, "5:mela", 960, 560, mix(1.2, 1.36, u / d), lambda: man(c, DIN, 960, 1330, 1.75, t, "sad", Q.rest(t), say=67, col=(.35, .16, .10, .16), look=(.6, .05), tears=1), 0, 8, .85)


@shot(68)
def g68(c, t, u, d):                                            # what a brother-in-law costs
    b = T(68, "20,000")
    if t < b - .1:
        paper(c, t, ((.10, .07, .05), (.28, .15, .09)))
        chip(c, "1 पता = ₹100", 960, 300, pop(t, T(68, "100")), RED, 130); chip(c, "× 200 लोग", 960, 560, pop(t, T(68, "200")), BLUE, 130)
    else:
        def go():
            man(c, MUK, 660, 1210, 1.4, t, "greed", Q.belly_n(MUK, t, .5), Q.hold_f(t, 960, 200, lambda q: (q.save(), q.translate(30, -24), q.rotate(-.15), notes(q, 0, 0, .85, 6), q.restore())), col=SUN)
        loc(c, "street", 960, 560, mix(1.05, 1.16, (t - b) / max(.1, d - (b - T(68)))), go, 0, 5)
        word(c, txt("₹20,000", 220, "#6be08a", "#0a2010", 19), 1400, 250, pop(t, b)); money(c, (1900, 200), (1050, 700), t - b, 14, arc=160, r=30)
        if t > T(68, "जीजा"):
            stamp(c, "जीजा बेच दिया!", 1370, 520, t - T(68, "बेचकर"), -6, RED, 100)


# ---------- 8. the birthday
@shot(69)
def h69(c, t, u, d):
    def go():
        light(c, GLOW, 1050, 760, 4, .35); door_crowd(c, t, 9); window_boy(c, t)
    loc(c, "5:lane_n", mix(880, 930, u / d), 640, mix(1.12, 1.24, u / d), go); dark(c, .10)
    man(c, DIM, 270, 1260, 1.5, t, "sad", Q.rest(t), col=DUSKY, sweat=0, tears=1, look=(.7, -.1))
    cap_card(c, "जन्मदिन की शाम", u, d, 960, 150, 96)


@shot(70)
def h70(c, t, u, d):
    loc(c, "5:lane_n", mix(1150, 1000, u / d), 620, mix(1.35, 1.12, u / d), lambda: (light(c, GLOW, 1050, 760, 5, .4), door_crowd(c, t, 11), line_up(c, t, 3, 560, -100, 910, 1.0, False, 3, DUSKY)))
    backs(c, t, 1190, 1.0, 3)
    word(c, txt("300 लोग", 200, "#ffffff", "#7a1010", 18), 960, 190, pop(t, T(70, "300")))


@shot(70, "खिड़की")
def h70b(c, t, u, d):
    loc(c, "5:lane_n", 672, 538, mix(2.7, 3.6, u / d), lambda: window_boy(c, t))


@shot(71)
def h71(c, t, u, d):                                            # he had promised
    loc(c, "5:kitchen", 960, 560, mix(1.05, 1.18, u / d), lambda: (talk_fig(c, SADC, 71, 760, 1130, 1.85, t, 1, open0=False), stool(c, 1330, 950, 380, 300), CAKE_L(c, t, 1330, 956, 1.15)), 0, 6, .8)


@shot(72)
def h72(c, t, u, d):                                            # an idea
    a = T(72, "उसी")
    if t < a:
        loc(c, "5:lane_n", 760, 560, 1.4, None, 0, 8, .85)
        man(c, DIM, 900, 1310, 1.65, t, "firm", Q.rest_n(t), Q.hold_f(t, 940, 150, lambda q: (q.save(), q.rotate(.12), cell(q, 1.25), q.restore())), col=DUSKY, look=(.7, .3))
    else:
        loc(c, "5:lane_n", 760, 560, 1.4, None, 0, 14, .5)
        bigphone(c, 960, 540, mix(1.06, 1.2, (t - a) / max(.1, d - (a - T(72)))), lambda: ringing(c, t, "Mukesh", "Calling" + "." * (1 + int(t * 3) % 3), ""), 2 * math.sin(t * 2))


@shot(73)
def h73(c, t, u, d):                                            # he sells the seller a lie
    two(c, t, u / d, lambda: man(c, DIM, 930, 1190, 1.24, t, "sly", ph(DIM, t), Q.give_f(t, .5 * lv(t)), col=DUSKY), lambda: man(c, MUK, 1000, 1200, 1.26, t, "greed", ph(MUK, t), Q.rest_f(t), col=LAMP, flip=True), "5:lane_n", "street", 1.0)
    k = pop(t, T(73, "पैसे")); chip(c, "पैसे आ गए!", 1440, 170, k, GREEN, 96, "#ffffff", 3)
    if t > T(73, "किसी"):
        chip(c, "\"किसी को बताना मत\"", 500, 170, pop(t, T(73, "किसी")), (.10, .07, .06), 72, "#ffe9b0", -2)


@shot(74)
def h74(c, t, u, d):
    paper(c, t, ((.08, .05, .10), (.24, .12, .20)))
    clock(c, 960, 430, 270, 19 * 60 + 30 + 2 * ez(u, .1, d), pop(u, 0), t * 60); word(c, txt("2 minute", 150, "#ffe27a", "#140a06", 15), 960, 830, pop(t, T(74, "दो")))


@shot(75)
def h75(c, t, u, d):                                            # the whole street runs
    j = 6
    c.save(); c.translate(j * math.sin(t * 40), 0)
    def go():
        window_boy(c, t)
        for i in range(12):
            x = 1900 - 150 * i + (t - T(75) - .06 * (i % 4)) * (620 + 40 * (i % 5)) * (1 if t > T(75) + .3 else 0)
            tint(c, lambda: carry(c, QUEUE[(i * 5 + 1) % 6], x, 890 + 26 * (i % 3), 1.05 + .06 * (i % 3), t, i, 13), DUSKY)
    loc(c, "5:lane_n", mix(1000, 1080, u / d), 640, 1.14, go); c.restore()
    word(c, txt("भागो!!", 230, "#ffffff", "#7a1010", 20), 960, 200, pop(t, T(75, "भागो")), -4)


@shot(76)
def h76(c, t, u, d):                                            # an empty lane
    loc(c, "5:lane_n", 960, 600, mix(1.18, 1.05, u / d), lambda: window_boy(c, t))
    q = (t * 140) % 900
    c.save(); c.translate(500 + q, 880 + 14 * math.sin(t * 3)); c.rotate(t * 2.2); box(c, -26, -18, 52, 36, 3, (.9, .88, .8), INK, 4, 0); c.restore()
    if t > T(76, "ख़ाली"):
        stamp(c, "ख़ाली!", 960, 260, t - T(76, "ख़ाली"), -6, GREEN, 170)


def ring_of(c, t, k0=1.0):
    for r, (y, k, n, dx) in enumerate(((760, .80, 13, 150), (840, .95, 11, 178))):
        line_up(c, t, n, -40 + 60 * r, dx, y, k, False, r, (.35, .15, .10, .22), 10)


@shot(76, "और मैदान")
def h76b(c, t, u, d):
    a = T(76, "अकेला")
    def go():
        ring_of(c, t)
        man(c, MUK, 960, 1010, .52, t, "stun", Q.rest(t) if t < a else Q.head_both(MUK, t), col=(.35, .15, .10, .12), legs=True)
    loc(c, "5:mela", 960, mix(600, 640, u / d), mix(1.03, 1.3, ez(t, a - .3, a + .3)), go)
    backs(c, t, 1200, 1.0, 3, (.10, .04, .06, .72), amp=14)
    chip(c, "अकेला Mukesh", 960, 110, pop(t, T(76, "Mukesh")), RED, 92, "#ffffff", -3)


@shot(77)
def h77(c, t, u, d):
    def go():
        ring_of(c, t)
        man(c, MUK, 960, 1230, 1.45, t, "fear", Q.head_both(MUK, t), say=77, col=(.35, .15, .10, .12), sweat=3, head=5 * math.sin(t * 7))
    loc(c, "5:mela", 960, 580, 1.08 + .05 * lv(t), go, 0, 2)
    backs(c, t, 1260, .95, 3, (.10, .04, .06, .72), amp=22)
    word(c, txt("बचाओ!", 160, "#ffffff", "#7a1010", 16), 1610, 150, pop(t, T(77, "बचाओ!")), 6)


@shot(78)
def h78(c, t, u, d):                                            # papa is home
    x = mix(380, 860, ez(u, 0, .9))
    def go():
        man(c, DIN, 1330, 1060, .57, t, "happy", Q.rest_n(t), {"arm_f": {"up": 64 + 4 * math.sin(t * 4), "bend": 20}}, col=EVE, legs=True, flip=True, tears=1)
        carry(c, RUNC[0] if VO.loud(t) > .2 or u > 1.4 else RUNC[1], x, 1040, 1.1, t, 0, 9 if u < .9 else 3)
    loc(c, "5:kitchen", mix(860, 1000, u / d), 650, mix(1.12, 1.28, u / d), go)
    confetti(c, u, 40)


@shot(79)
def h79(c, t, u, d):                                            # the stove is lit again
    def go():
        for i in range(5):
            h = 26 + 10 * math.sin(t * 13 + i * 2); c.save(); c.translate(236 + 24 * i, 362); c.scale(1, h / 30); c.arc(0, 0, 9, 0, 7); c.restore(); c.set_source_rgba(.35, .6, 1, .85); c.fill()
        steam(c, 480, 300, t, 6, 1.2, .3); fig(c, BIRYANI, 520, 470, .5, 0, 0, sway=0)
        man(c, DIN, 830, 1040, .57, t, "happy", Q.rest_n(t), {"arm_f": {"hand": (900 + 26 * math.sin(t * 5), 190 + 12 * math.cos(t * 5)), "shape": "fist"}}, col=EVE, legs=True, flip=True)
        fig(c, SITC[0], 1330, 1010, 1.0, t, 1); stool(c, 1580, 800, 260, 230), CAKE_L(c, t, 1580, 804, .62)
    loc(c, "5:kitchen", mix(820, 980, u / d), 600, mix(1.25, 1.06, u / d), go)
    if t > T(79, "वादा"):
        stamp(c, "वादा पूरा!", 1420, 210, t - T(79, "पूरा"), -5, GREEN, 150)


for a_ in (("whoosh-slow-medium", 44, None, -.3, .6), ("footstep_concrete_001", 44, None, .1, .7), ("footstep_concrete_003", 44, "दूसरे", .1, .7), ("cinematic-drum-big", 44, "110।", 0, .6), ("cinematic-drum-big", 44, "200", 0, .9), ("Pen Writing 1", 45, "2", 0, .6, 0, .8), ("Pen Writing 3", 46, "कुछ", 0, .6, 0, .8), ("spring_03", 47, "50", 0, .8),
           ("Pen Writing 1", 48, None, 0, .7, 0, 2.8), ("data-countup-medium", 49, "27", -.4, .8), ("cinematic-slam-big", 49, "27", .3, .7), ("digital-power-down", 49, "0", 0, 1.0), ("bass-sub-drop-long", 50, "किसी", 0, .6), ("boom-hit-medium", 51, None, 0, .8), ("cinematic-slam-big", 51, "छोड़ो", 0, .8), ("creak1", 53, None, .3, .7), ("footstep_concrete_000", 53, "चोरों", 0, .6), ("footstep_concrete_002", 53, "तरह", 0, .6), ("bell_01", 53, "आधी", 0, .5),
           ("data-number-land", 54, "सेठ,", 0, .7), ("data-number-land", 54, "Golu", 0, .7), ("data-number-land", 54, "Mukesh", 0, .9), ("foley-fabric-slide", 55, "खिड़की", 0, .9), ("boom-hit-strong", 55, "वही", 0, 1.0), ("cinematic-drum-big", 56, None, 0, .7), ("cinematic-slam-big", 56, "बेच", 0, .8), ("money-coin-drop", 57, "100", 0, .7),
           ("props-page-turn", 58, None, 0, .5), ("riser-2s-soft", 58, "सकता", -.2, .7), ("sting-tech-short", 58, "जाल", 0, .9), ("swish-medium", 59, "अलग-अलग", -.3, .6), ("swish-medium", 59, "अलग-अलग", 0, .6), ("swish-medium", 59, "अलग-अलग", .3, .6), ("notification-success-warm", 60, None, -.2, .4), ("notification-success-warm", 61, None, -.2, .4), ("notification-success-warm", 62, None, -.2, .4),
           ("time-clock", 63, None, 0, .7, 0, 3.4), ("notification-failure-low", 64, "ख़ाली", 0, .8), ("creak2", 64, "और godown", .2, .7), ("notification-failure-low", 65, "चूहे", 0, .7), ("riser-2s-strong", 66, None, -.2, .8), ("boom-hit-strong", 66, "पूरी", 0, 1.0), ("celebration-applause-small", 66, "पूरी", .1, .3, 0, 2), ("bass-sub-drop-long", 67, None, 0, .8),
           ("data-number-land", 68, "100", 0, .7), ("data-number-land", 68, "200", 0, .7), ("money-register", 68, "20,000", 0, .9), ("money-notes", 68, "20,000", .2, .8), ("cinematic-slam-big", 68, "बेचकर", 0, .7), ("shimmer-long-soft", 69, None, 0, .4), ("cinematic-drum-big", 70, "300", 0, .7), ("bell_01", 70, "खिड़की", 0, .3),
           ("sting-tech-short", 72, "phone", 0, .5), ("notification-attention-soft", 72, "उसी", .1, .7), ("notification-attention-soft", 72, "उसी", 1.0, .7), ("shimmer-medium-sparkle", 73, "पैसे", 0, .7), ("time-clock-fast", 74, None, 0, .8, 0, 1.0), ("boom-hit-medium", 75, None, 0, .7), ("rolling", 75, "भागो", -.3, .7, 0, 1.6), ("bass-rumble-medium", 75, "भागो", 0, .8),
           ("doorClose_1", 76, "ख़ाली", 0, .7), ("celebration-applause-small", 76, "और मैदान", 0, .3, 0, 3), ("cinematic-slam-big", 76, "अकेला", 0, .8), ("spring_03", 77, "बचाओ!", 0, .8), ("doorOpen_1", 78, None, -.1, .0) if False else ("sting-warm-long", 78, None, 0, .7), ("celebration-popper", 78, "आ", 0, .7), ("shimmer-medium-soft", 79, None, 0, .5), ("sting-warm-short", 79, "पूरा", 0, .7)):
    fx(*a_)
