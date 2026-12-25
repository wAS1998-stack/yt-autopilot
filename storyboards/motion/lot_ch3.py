# Chapters 3 to 5: the last digit, everybody's brother-in-law, and twenty-five cups of tea. Runs inside lottery_full.py.
DIG = "482917"
DIG_T = [(20, "चार"), (20, "आठ"), (20, "दो"), (22, "नौ"), (22, "एक"), (24, None)]


def digits(c, t, x, y, k, hide=False):
    """His ticket on top, the result below; every digit is ticked when she reads it."""
    c.save(); c.translate(x, y); c.scale(k, k)
    for r, (s, yy) in enumerate((("हमारा ticket", -150), ("पहला इनाम", 150))):
        w = txt(s, 54, "#ffe9b0", "#140a06", 6); word(c, w, -560 + w.get_width() / 2, yy - 118)
        for i in range(6):
            a = T(*DIG_T[i]); on = t >= a
            X = -470 + 188 * i
            box(c, X - 78, yy - 80, 156, 160, 18, (.99, .95, .84) if r == 0 else ((.80, .95, .80) if on else (.30, .30, .36)), INK, 7)
            if r == 0 or on:
                word(c, txt(DIG[i], 130, "#1b0d08" if r == 0 else "#0f6a34", "#ffffff", 0), X, yy + 4, 1 if r == 0 else pop(t, a, .2))
            else:
                word(c, txt("?", 110, "#8a8a96", "#1a1a20", 0), X, yy + 4)
            if on and r == 1:
                q = ez(t, a, a + .2); c.move_to(X - 40, 284); c.line_to(X - 8, 284 + 26 * q); c.line_to(X + 44 * q, 284 - 34 * q); c.set_source_rgb(.16, .74, .36); c.set_line_width(17); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()


READ = lambda t: Q.hold_f(t, 940, 170, lambda q: (q.save(), q.rotate(.1), cell(q, 1.2), q.restore()))


@shot(19)
def c19(c, t, u, d):
    def go():
        act(c, SUM, 470, 1210, 1.25, t, EVE, (.75, .4), (9, -7), smile=-.1, legs=False, **{**Q.rest_n(t), **READ(t)})
        man(c, DIN, 1560, 1210, 1.3, t, "worry", Q.rest_n(t), Q.hold_f(t, 930, 210, lambda q: (q.save(), q.scale(-1, 1), ticket_(q, -10, -36, .36, DIG, 6), q.restore())), col=EVE, flip=True, look=(.6, .3))
    loc(c, "5:kitchen", 960, 560, mix(1.03, 1.13, u / d), go, 0, 3)
    cap_card(c, "अगले दिन", u, 2.2, 960, 170, 96)


def reading(c, t, u, d, z0=1.05, z1=1.12):
    loc(c, "5:kitchen", 960, 560, mix(z0, z1, u / d), lambda: act(c, SUM, 370, 1230, 1.3, t, EVE, (.75, .4), (10, -8), say=20 if t < T(22) - .2 else 22, smile=-.1, wide=1.1, legs=False, **{**Q.rest_n(t), **READ(t)}), 0, 8, .75)
    digits(c, t, 1290, 470, .92)


@shot(20)
def c20(c, t, u, d):
    reading(c, t, u, d)


@shot(21)
def c21(c, t, u, d):
    loc(c, "5:kitchen", 960, 540, mix(1.25, 1.4, u / d), lambda: man(c, DIN, 930, 1330, 1.8, t, "stun", Q.rest(t), say=21, col=EVE, flip=True, sweat=2), 0, 8, .8)


@shot(22)
def c22(c, t, u, d):
    reading(c, t, u, d, 1.12, 1.2)


@shot(23)
def c23(c, t, u, d):                                            # one box is still empty
    sky(c, (.03, .03, .08), (.10, .07, .16))
    q = ez(t, T(23, "आख़िरी") - .1, T(23, "आख़िरी") + 1.2); z = mix(1.0, 2.5, q)
    c.save(); c.translate(mix(960, 960, q), 540); c.scale(z, z); c.translate(-mix(960, 1430, q), -mix(540, 590, q)); digits(c, t, 960, 540, 1.0); c.restore()
    c.set_source_rgba(1, .1, .1, .05 + .05 * math.sin(t * 7)); c.paint()


@shot(24)
def c24(c, t, u, d):
    loc(c, "5:kitchen", 960, 540, 1.3 + .1 * ez(u, 0, .15), lambda: act(c, SUM, 350, 1250, 1.32, t, EVE, (.6, 0), (18, -14), say=24, wide=1.36, smile=.6, mouth=None if u < .8 else {"open": .7, "wide": 1.1, "smile": .7}, legs=False, **Q.head_both(SUM, t)), 0, 7)
    digits(c, t, 1350, 520, .86); flash(c, u); confetti(c, u, 80)


@shot(25)
def c25(c, t, u, d):                                            # nobody says a word
    def go():
        act(c, SUM, 620, 1210, 1.25, t, EVE, (.6, 0), (16, -13), wide=1.36, mouth={"open": .45, "wide": .8, "smile": 0}, still=.2, legs=False, **Q.rest(0))
        man(c, DIN, 1320, 1210, 1.3, t, "stun", Q.rest(0), col=EVE, flip=True, still=.2, mouth={"open": .45, "wide": .8, "smile": 0})
    loc(c, "5:kitchen", 960, 560, mix(1.05, 1.22, u / d), go, 0, 3)


_dots = None


def dots(c, t, u, z):
    """Thousands of tickets, and one that glows."""
    global _dots
    if _dots is None:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); q = cairo.Context(s)
        for j in range(36):
            for i in range(48):
                q.rectangle(8 + 40 * i, 8 + 30 * j, 31, 19); g = .42 + .16 * ((i * 7 + j * 13) % 5) / 5; q.set_source_rgb(g * .9, g * .72, g * .42); q.fill()
        _dots = s
    X, Y = 8 + 40 * 31 + 15, 8 + 30 * 14 + 9
    c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-mix(960, X, min(1, (z - 1) / 3)), -mix(540, Y, min(1, (z - 1) / 3)))
    c.set_source_rgb(.09, .06, .09); c.paint(); c.set_source_surface(_dots, 0, 0); c.paint()
    light(c, GLOW, X, Y, .55, .9); c.rectangle(X - 16, Y - 10, 31, 19); c.set_source_rgb(1, .86, .25); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(1.6); c.stroke(); c.restore()


@shot(25, "66")
def c25b(c, t, u, d):
    dots(c, t, u, (1 + .045 * u) * mix(1.0, 5.0, ez(t, T(25, "पहला") - .3, T(25, "इसी") + .2)))
    if t < T(25, "पहला"):
        word(c, txt("66,00,000+ ticket", 170, "#ffffff", "#140a06", 18), 960, 480, pop(u, .05))
    else:
        word(c, txt("पहला इनाम", 190, "#ffe27a", "#7a1010", 18), 960, 230, pop(t, T(25, "पहला")))


@shot(26)
def c26(c, t, u, d):
    loc(c, "5:kitchen", 960, 540, mix(1.08, 1.16, u / d), lambda: man(c, DIN, 1060, 1300, 1.6, t, "stun", Q.rest_n(t), Q.hold_f(t, 940, 190, lambda q: (q.save(), q.scale(-1, 1), ticket_(q, 0, -34, .36, DIG, 6), q.restore())), say=26, col=EVE, flip=True), 0, 6)
    for i in range(7):
        a = T(26, "zero") + .10 * i
        word(c, txt("0", 170, "#ffe27a", "#7a1010", 15), 210 + 105 * (i % 4), 230 + 180 * (i // 4) + 12 * math.sin(t * 5 + i), pop(t, a))


@shot(27)
def c27(c, t, u, d):                                            # no room for so many zeros
    loc(c, "5:kitchen", 960, 560, 1.25, None, 0, 12, .7)
    a = T(27, "25")
    k_ = mix(1.02, 1.12, u / d); page(c, 900, 580, k_, (("सवारी, station", "+₹60", 0), ("एक सवारी", "₹20 बाक़ी", 0), ("आज की कमाई", "", T(27, "उस") - .1)), t, -2)
    if t > a:
        c.save(); c.translate(900, 580); c.rotate(math.radians(-2)); c.scale(k_, k_)
        for i, s in enumerate("₹25,00,00,000"):
            word(c, txt(s, 96, "#0f5a30", "#ffffff", 7), 104 + 56 * i + (6 if i > 6 else 0), -120 + (0 if i < 7 else 5 * (i - 6) ** 1.35), pop(t, a + .06 * i), 0 if i < 7 else 5 * (i - 6))
        c.restore()


# ---------- 4. everybody's favourite
@shot(28)
def d28(c, t, u, d):
    k = T(28, "Selfie,")
    def go():
        for i, (f, x, fl) in enumerate(((JUMP, 330, 0), (CLAP, 560, 0), (LAUGH1, 1500, 1), (SELFIE, 1720, 1))):
            fig(c, f, x, 1000 - (26 * abs(math.sin(t * 5 + i)) if f is JUMP else 0), 1.15, t * 1.6, i, bool(fl))
        man(c, DIN, 1040, 1060, .52, t, "happy", Q.rest(t), col=SUN, legs=True)
        fig(c, GARLAND, 1040, 762, .60, t, 1, sway=2)
        fig(c, POT[0], 830, 1035, .8, t * 1.5, 2)
    loc(c, "5:lane", mix(1000, 960, u / d), 640, mix(1.22, 1.06, u / d), go)
    confetti(c, u, 60)
    for q in (k, k + .5, T(28, "camera")):
        flash(c, t - q, .45) if t > q else None
    word(c, txt("₹25 करोड़!", 170, "#ffe27a", "#7a1010", 16), 960, 170, pop(u, .1))


@shot(28, "और सबसे")
def d28b(c, t, u, d):                                           # and in front of everybody
    a = T(28, "Mukesh")
    def go():
        for i, (f, x, fl) in enumerate(((CLAP, 420, 0), (LAUGH1, 1560, 1))):
            fig(c, f, x, 1010, 1.2, t * 1.6, i, bool(fl))
        man(c, MUK, mix(2250, 1000, over(ez(t, a - .55, a + .05))), 1230, 1.45, t, "happy", Q.cheer(t) if t > a else Q.rest(t), col=SUN, flip=True)
    loc(c, "5:lane", 960, 560, 1.1 + .08 * ez(t, a, a + .2), go, 0, 3)
    chip(c, "Mukesh", 990, 850, pop(t, a), RED, 110, "#ffffff", -5)


@shot(29)
def d29(c, t, u, d):
    def go():
        man(c, DIN, 340, 1200, 1.25, t, "doubt", Q.rest(t), col=SUN); fig(c, GARLAND, 336, 1085, 1.30, t, 1, sway=1)
        man(c, MUK, 1540, 1200, 1.36, t, "happy", Q.chest_n(MUK, t), Q.give_f(t, lv(t)), say=29, col=SUN, flip=True, lean=3)
    loc(c, "5:lane", 960, 560, mix(1.03, 1.12, u / d), go, 0, 4)
    if t < T(29, "ये"):
        word(c, txt("जीजाजी?!", 150, "#ffffff", "#7a1010", 15), 900, 190, pop(t, T(29, "जीजाजी")), -4)
    else:
        chip(c, "कल: \"ऐ auto वाले!\"", 900, 170, pop(t, T(29, "ये")), BLUE, 76, "#ffffff", -2)


@shot(30)
def d30(c, t, u, d):                                            # the job abroad is refused
    loc(c, "5:kitchen", 960, 560, 1.2, None, 0, 10, .75)
    a = T(30, "मना")
    q = ez(t, a, a + .5)
    for s in (-1, 1):                                           # the letter tears in two
        c.save(); c.translate(960 + s * 150 * q, 480 + 60 * q); c.rotate(.22 * s * q)
        c.rectangle(-700 if s < 0 else 0, -500, 700, 1000); c.clip(); sletter(c, 0, 0, 1.0 * pop(u, 0), "नौकरी: Cook", ("परदेस का ticket", "अगले हफ़्ते"), BLUE, 0); c.restore()
    stamp(c, "मना!", 960, 560, t - a - .1, -10, RED, 190) if t > a else None


@shot(30, "अब क्या")
def d30b(c, t, u, d):
    loc(c, "5:kitchen", 960, 560, mix(1.05, 1.12, u / d), lambda: (act(c, SUM, 560, 1210, 1.22, t, EVE, (.5, 0), (8, -6), smile=1, legs=False, mouth={"open": .3, "wide": 1.1, "smile": 1}, **{**Q.chest_n(SUM, t), **Q.rest_f(t)}), man(c, DIN, 1380, 1210, 1.3, t, "happy", Q.rest(t), col=EVE, flip=True)), 0, 3)


@shot(31)
def d31(c, t, u, d):
    loc(c, "5:kitchen", 960, 560, mix(1.06, 1.16, u / d), lambda: talk_fig(c, POT, 31, 960, 1130, 2.05, t, 1), 0, 6)


@shot(32)
def d32(c, t, u, d):
    loc(c, "5:kitchen", 960, 540, mix(1.06, 1.14, u / d), lambda: (man(c, DIN, 1120, 1260, 1.5, t, "happy", Q.rest_n(t), Q.give_f(t, .5 * lv(t)), say=32, col=EVE, flip=True, look=(.6, .3)), fig(c, POT[0], 480, 1120, 1.3, t, 2)), 0, 4)
    chip(c, "अब कहीं नहीं जाऊँगा", 700, 170, pop(t, T(32, "अब")), GREEN, 80, "#ffffff", -2)


@shot(33)
def d33(c, t, u, d):                                            # long shadows reach for the house
    q = ez(u, .3, d - .3)
    def go():
        window_boy(c, t, cake=False)
        for i in range(9):
            tint(c, lambda: fig(c, QUEUE[(i * 5) % 6], 1912 + 120 - (260 + 90 * i) * q + 60 * i, 1000 + 12 * (i % 3), 1.25, t, i, True), (.01, .01, .05, .95))
    loc(c, "5:lane_n", mix(860, 1000, q), 620, mix(1.35, 1.1, q), go)
    word(c, txt("घर ही छिनेगा...", 150, "#ff6a5c", "#140a06", 16), 960, 190, pop(t, T(33, "छिनने") - .1))
    dark(c, .5 * ez(u, d - .5, d))


# ---------- 5. twenty-five cups
CUPS_OUT = ((36, "ढाई", 25.0, 22.5), (37, "पौने", 22.5, 15.75), (39, "क़रीब", 15.75, 12.88))


def left_(t):
    v = 25.0
    for n, s, a, b in CUPS_OUT:
        q = T(n, s) + .1
        if t > q:
            v = b
    return v


def cup(c, x, y, k, fill, t, i):
    """A glass, as full as it still is."""
    if fill > .98:
        fig(c, GLASS, x, y, k, 0, 0, sway=0)
        steam(c, x, y - 150 * k, t + i, 2, .32, .16) if i % 3 == 0 else None
    else:
        c.save(); c.rectangle(x - 80 * k, y - 160 * k, 160 * k, (160 - 118 * fill) * k); c.clip(); fig(c, GLASS, x, y, k, 0, 0, sway=0, alpha=.30); c.restore()
        c.save(); c.rectangle(x - 80 * k, y - 118 * fill * k, 160 * k, 118 * fill * k + 4); c.clip(); fig(c, GLASS, x, y, k, 0, 0, sway=0); c.restore()


def cups(c, t, x0=520, y0=800, k=.62):
    """Twenty-five of them; the ones that go away fly off with whoever takes them."""
    a0 = T(34, "25") - .15
    for i in range(25):
        r, j = (0, i) if i < 13 else (1, i - 13)
        x, y = x0 + 72 * j + 36 * r, y0 + 92 * r
        f, gone = 1.0, None
        for n, s, a, b in CUPS_OUT:
            q = T(n, s) + .1 + .07 * (a - i)
            lo = min(1, max(0, b - i))
            if a - i > 0 and lo < f and t > q:
                gone = (q, f - lo, n); f = lo
        if t > a0 + .05 * i:
            if f > 0:
                cup(c, x, y, k * pop(t, a0 + .05 * i, .2), f, t, i)
            if gone:
                w = (t - gone[0]) / .7
                if 0 < w < 1:
                    cup(c, x + 900 * w * w, y - 520 * w, k * (1 - .4 * w), gone[1], t, 1)


def tea_scene(c, t, u, d, din="calm", seth="warm", say_s=None, say_d=None, sa=None, da=None, z=(1.02, 1.07)):
    def go():
        man(c, SETH, 330, 1200, 1.24, t, seth, *(sa or (Q.belly_n(SETH, t), Q.rest_f(t))), say=say_s, col=SUN)
        man(c, DIN, 1690, 1200, 1.24, t, din, *(da or (Q.rest(t),)), say=say_d, col=SUN, flip=True, look=(.6, .35))
        box(c, 440, 780, 1070, 46, 10, (.60, .36, .20), INK, 7, .3); c.rectangle(440, 826, 1070, 400); c.set_source_rgb(.40, .22, .12); c.fill(); c.rectangle(440, 826, 1070, 400); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        cups(c, t, 505, 806, .60)
    loc(c, "5:teashop", 960, 580, mix(z[0], z[1], u / d), go, 0, 3)


def left_chip(c, t, y=170):
    v = left_(t); at = max([0] + [T(n, s) + .1 for n, s, _, _ in CUPS_OUT if t > T(n, s) + .1])
    word(c, txt("₹25 करोड़" if v == 25 else f"₹{v:.2f} करोड़".replace(".50", ".5"), 130, "#ffe27a", "#7a1010", 14), 970, y, 1 + .3 * max(0, 1 - 3 * (t - at)))


@shot(34)
def e34(c, t, u, d):
    tea_scene(c, t, u, d, "stun" if t > T(34, "25") else "calm")
    cap_card(c, "अगली सुबह", u, 2.4, 960, 170, 96)
    word(c, txt("25 कप", 150, "#ffffff", "#140a06", 15), 960, 220, pop(t, T(34, "25") + .9))


@shot(35)
def e35(c, t, u, d):
    tea_scene(c, t, u, d, "calm", "warm", 35, sa=(Q.belly_n(SETH, t), Q.point_f(t, lv(t), 106)))
    word(c, txt("1 कप = ₹1 करोड़", 120, "#ffffff", "#0f5a30", 14), 970, 200, pop(t, T(35, "हर")))


@shot(36)
def e36(c, t, u, d):
    tea_scene(c, t, u, d, "worry", "calm", 36, sa=(Q.belly_n(SETH, t), Q.point_f(t, lv(t), 106)))
    left_chip(c, t); chip(c, "ticket वाला: 2.5 कप", 970, 330, pop(t, T(36, "जिसने")), RED, 76)


@shot(37)
def e37(c, t, u, d):
    tea_scene(c, t, u, d, "stun", "calm", 37, sa=(Q.belly_n(SETH, t), Q.point_f(t, lv(t), 106)))
    left_chip(c, t); chip(c, "Tax: 6.75 कप", 970, 330, pop(t, T(37, "कप...")), RED, 76)


@shot(38)
def e38(c, t, u, d):
    loc(c, "5:teashop", 1100, 560, mix(1.1, 1.2, u / d), lambda: man(c, DIN, 1100, 1290, 1.55, t, "fear", Q.head_both(DIN, t), say=38, col=SUN, flip=True), 0, 6)


@shot(39)
def e39(c, t, u, d):
    tea_scene(c, t, u, d, "fear", "sly", 39, sa=(Q.belly_n(SETH, t), Q.point_f(t, lv(t), 106)))
    left_chip(c, t); chip(c, "अगले साल: ~3 कप और", 970, 330, pop(t, T(39, "क़रीब")), RED, 76)


@shot(40)
def e40(c, t, u, d):                                            # half a table
    tea_scene(c, t, u, d, "sad", "calm", z=(1.05, 1.16))
    a = T(40, "क़रीब")
    word(c, txt("25", 190, "#ffffff", "#140a06", 16), 600, 230, pop(u, .05))
    if t > a:
        c.move_to(490, 260); c.line_to(490 + 220 * ez(t, a, a + .2), 200); c.set_source_rgb(.9, .12, .1); c.set_line_width(22); c.stroke(); word(c, txt("बस ~13", 210, "#ffe27a", "#7a1010", 18), 1190, 230, pop(t, a + .1))


@shot(41)
def e41(c, t, u, d):
    loc(c, "5:teashop", 820, 550, mix(1.1, 1.26, u / d), lambda: man(c, SETH, 820, 1310, 1.6, t, "firm", Q.rest_n(t), Q.finger_f(t * .5, .4 * lv(t)), say=41, col=SUN), 0, 6)
    chip(c, "आज जेब में?", 1580, 190, pop(t, T(41, "जेब")), GOLD, 84, "#ffffff", 4)


@shot(42)
def e42(c, t, u, d):                                            # thirty-five rupees
    a = T(42, "35")
    def go():
        man(c, DIN, 700, 1220, 1.38, t, "calm" if t < a else "sad", Q.rest_n(t), Q.hold_f(t, mix(860, 950, ez(t, a - .5, a)), mix(420, 180, ez(t, a - .5, a)), lambda q: [coin(q, 10 + 34 * i, -66 - 14 * (i % 2), 30, "₹") for i in range(3)] if t > a - .3 else None), col=SUN, tears=0, look=(.7, .3))
    loc(c, "5:teashop", 960, 560, mix(1.05, 1.13, u / d), go, 0, 5)
    tag(c, "असली पैसे: ₹35", 1400, 300, pop(t, a)); chip(c, "इनाम: कुछ हफ़्ते बाद", 1400, 520, pop(t, T(42, "आने")), RED, 80)


@shot(43)
def e43(c, t, u, d):                                            # and nobody knows
    def go():
        line_up(c, t, 9, 1980, -140, 905, 1.05, True, 3, (.04, .05, .12, .55))
        window_boy(c, t, cake=False)
    loc(c, "5:lane_n", mix(1500, 1150, u / d), 640, mix(1.25, 1.15, u / d), go)
    word(c, txt("सब को लगा: 25 करोड़ मिल गए", 100, "#ffffff", "#7a1010", 14), 960, 180, pop(t, T(43, "बाहर")))


for a_ in (("whoosh-slow-medium", 19, None, -.3, .6), ("time-clock", 19, "साँस", -.6, .5, 0, 1.8), ("data-number-land", 20, "चार", 0, .8), ("data-number-land", 20, "आठ", 0, .8), ("data-number-land", 20, "दो", 0, .8), ("heartbeat", 21, None, -.4, .8, 0, 1.4), ("data-number-land", 22, None, 0, .9), ("data-number-land", 22, "एक", 0, .9),
           ("heartbeat", 23, None, 0, .9, 0, 5.6), ("riser-2s-strong", 23, "आख़िरी", .4, .8), ("data-number-land", 24, None, 0, 1.0), ("celebration-popper", 24, None, .02, .9), ("bass-sub-drop-long", 25, None, 0, .8), ("shimmer-long-bright", 25, "पहला", 0, .7), ("pop-medium-in", 26, "zero", 0, .6), ("pop-medium-in", 26, "zero", .3, .6),
           ("Pen Writing 1", 27, "25", 0, .9, 0, 1.0), ("spring_03", 27, "जगह", 0, .7), ("celebration-applause-big", 28, None, 0, .5, 0, 5), ("mechanical-shutter-light", 28, "Selfie,", 0, .9), ("mechanical-shutter-light", 28, "Selfie,", .5, .9), ("mechanical-shutter-light", 28, "camera", 0, .9), ("whoosh-fast-medium", 28, "Mukesh", -.45, .8), ("impact-heavy-hard", 28, "Mukesh", 0, .8),
           ("sting-warm-short", 29, "जीजाजी", 0, .6), ("foley-paper-slide", 30, None, 0, .6), ("props-scissors", 30, "मना", 0, .6), ("cinematic-slam-big", 30, "मना", .1, .7), ("bass-rumble-long", 33, None, 0, .9), ("cinematic-drum-big", 33, "छिनने", 0, .9),
           ("props-shop-bell", 34, None, -.1, .4), ("Ceramic Bowl 3", 34, "25", -.1, .6), ("Ceramic Bowl 1", 34, "25", .3, .6), ("Ceramic Bowl 3", 34, "25", .7, .6), ("whoosh-medium-medium", 36, "ढाई", .1, .8), ("data-decrease-medium", 36, "ढाई", .2, .6), ("whoosh-medium-medium", 37, "पौने", .1, .8), ("data-decrease-medium", 37, "पौने", .3, .7), ("Good Thunk 1", 38, None, 0, .5),
           ("whoosh-medium-medium", 39, "क़रीब", .1, .8), ("data-decrease-medium", 39, "क़रीब", .2, .6), ("cinematic-slam-big", 40, "क़रीब", .1, .8), ("bass-sub-drop-medium", 41, "जेब", 0, .5), ("money-coin-drop", 42, "35", 0, .9), ("notification-failure-fall", 42, "आने", .1, .6), ("bass-rumble-long", 43, None, 0, .8)):
    fx(*a_)
