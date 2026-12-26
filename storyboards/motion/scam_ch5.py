# Chapters 5 to 7: Seth becomes a jeweller, the midnight message, the last trick. Runs inside scammer_full.py.
def samosa(c, x, y, k=1.0):
    """A steel plate of samosas."""
    c.save(); c.translate(x, y); c.scale(k, k)
    c.save(); c.scale(1, .22); c.arc(0, 0, 170, 0, 7); c.restore(); c.set_source_rgb(.72, .75, .80); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    for i, (a, b) in enumerate(((-86, -8), (0, -4), (86, -8), (-44, -52), (44, -52))):
        c.move_to(a - 52, b); c.curve_to(a - 40, b - 30, a - 14, b - 76, a, b - 84); c.curve_to(a + 14, b - 76, a + 40, b - 30, a + 52, b); c.curve_to(a + 20, b + 12, a - 20, b + 12, a - 52, b); c.close_path()
        c.set_source_rgb(.86, .56, .20); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.move_to(a - 34, b - 8); c.curve_to(a - 20, b - 16, a + 10, b - 16, a + 34, b - 8); c.set_source_rgba(.45, .22, .06, .7); c.set_line_width(3); c.stroke()
    c.restore()


def table(c, x0=-60, x1=1980, y=850):
    """A dining table in front of the people."""
    box(c, x0, y, x1 - x0, 60, 10, (.55, .30, .16), INK, 7, .3); c.rectangle(x0, y + 60, x1 - x0, 400); c.set_source_rgb(.36, .18, .10); c.fill()


@shot(35)
def e35(c, t, u, d):                                            # the aeroplane restaurant again
    def go():
        x, p, g = walk_in(330, 930, T(35) - .1, T(35) + 1.9, t, .52, 26)
        act(c, GOLU, x, 1015, .52, t, LAMP, (.5, 0), (6, -4), smile=.5, **p)
    loc(c, "rest", mix(850, 960, u / d), 600, mix(1.04, 1.12, u / d), go)
    cap_card(c, "अगले दिन", u, d, 960, 170, 96)


@shot(35, "सेठ")
def e35b(c, t, u, d):
    def go():
        man(c, SETH, 760, 1210, 1.32, t, "warm", Q.belly_n(SETH, t), Q.rest_f(t), col=LAMP)
        table(c)
        fig(c, BIRYANI, 1380, 890, 1.35, 0, 0, sway=0); steam(c, 1380, 640, t, 5, 1.2, .25)
    loc(c, "cabin", 960, 560, mix(1.04, 1.10, u / d), go, 0, 4)
    chip(c, "सेठ दीनानाथ", 430, 210, pop(u, .05), (.10, .33, .62), 88, "#ffffff", -3)


@shot(36)
def e36(c, t, u, d):
    def go():
        man(c, SETH, 1510, 1200, 1.25, t, "calm", Q.rest(t), col=LAMP, flip=True)
        man(c, GOLU, 470, 1200, 1.22, t, "sly", Q.hip_n(GOLU, t), Q.give_f(t, lv(t)), say=36, col=LAMP, lean=3)
    loc(c, "cabin", 960, 560, mix(1.03, 1.10, u / d), go, 0, 3)
    think(c, 960, 250, .86 * pop(t, T(36, "जौहरी")), lambda: in_cloud(c, SCALE, .85), 640, 330)


@shot(37)
def e37(c, t, u, d):                                            # rice all his life, gold today
    g = t >= T(37, "आज")
    def go():
        man(c, SETH, 660, 1210, 1.32, t, "happy" if g else "warm", Q.belly_n(SETH, t, .4), Q.rest_f(t), say=37, col=LAMP)
        table(c); fig(c, SCALE, 1330, 890, 1.5, t, 0, sway=1.5)
        if g:
            c.save(); c.translate(1330, 240); k = .55 * pop(t, T(37, "सोना")); c.scale(k + .01, k + .01); in_cloud(c, CHAIN, 1); c.restore()
    loc(c, "cabin", 960, 560, mix(1.03, 1.10, u / d), go, 0, 4)


@shot(38)
def e38(c, t, u, d):
    def go():
        man(c, SETH, 660, 1210, 1.32, t, "firm", ph(SETH, t), Q.rest_f(t), say=38, col=LAMP)
        table(c); fig(c, SCALE, 1230, 890, 1.05, t, 0, sway=.6); c.save(); c.translate(1560, 800); in_cloud(c, CHAIN, .52); c.restore()
    loc(c, "cabin", 960, 560, mix(1.03, 1.10, u / d), go, 0, 4)
    chip(c, "जौहरी जी", 420, 190, pop(u, .1) * (t < T(38, "पुराना")) or .001, (.70, .48, .06), 88, "#ffffff", -3)
    tag(c, "पुराना ब्याज ₹4,480", 1330, 250, pop(t, T(38, "ब्याज")))


@shot(39)
def e39(c, t, u, d):
    loc(c, "p_room", 960, 550, mix(1.05, 1.16, u / d), lambda: man(c, PIN, 1050, 1270, 1.5, t, "doubt", ph(PIN, t), Q.give_f(t, lv(t)), say=39, col=COLD, flip=True), 0, 4)
    chip(c, "ब्याज??", 440, 260, pop(u, .05), RED, 120, "#ffffff", -5)


@shot(40)
def e40(c, t, u, d):
    def go():
        man(c, SETH, 760, 1210, 1.32, t, "calm", ph(SETH, t), Q.give_f(t, lv(t), 26), say=40, col=LAMP, smile=.3, look=(.2, -.3), head=-4)
        table(c)
    loc(c, "cabin", 960, 560, mix(1.12, 1.04, u / d), go, 0, 4)
    think(c, 1480, 330, .95 * pop(t, T(40, "किसी")), lambda: (in_cloud(c, CHAIN, .72), word(c, txt("Bye!", 70, "#b01c1c", "#ffffff", 8), 0, 118)), 900, 300)


@shot(41)
def e41(c, t, u, d):
    loc(c, "p_room", 960, 550, 1.1 + .04 * lv(t), lambda: man(c, PIN, 1050 + 3 * TREM(t), 1270, 1.5, t, "fear", ph(PIN, t), Q.give_f(t * 1.6, lv(t)), say=41, col=COLD, flip=True), 0, 4)
    stamp(c, "रुको!", 480, 300, t - T(41, "रुको"), -8, RED, 170)


@shot(42)
def e42(c, t, u, d):                                            # and then the door
    b = T(42, "धड़ाम")
    j = 16 * math.exp(-6 * max(0, t - b)) * (t >= b)
    c.save(); c.translate(j * math.sin(t * 80), j * math.cos(t * 67))
    def go():
        sc = t > b
        man(c, SETH, 370, 1210, 1.2, t, "stun" if sc else "calm", ph(SETH, t), Q.rest_f(t), col=LAMP)
        man(c, GOLU, 960, 1210, 1.16, t, "stun" if sc else "sly", Q.rest(t), col=LAMP, lean=-5 * ez(t, b, b + .2))
        if sc:
            man(c, MUK, mix(2150, 1560, over(ez(t, b, b + .45))), 1210, 1.24, t, "sly", Q.rest(t), col=LAMP, flip=True)
    loc(c, "cabin", 960, 560, 1.05 + .06 * ez(t, b, b + .15), go, 0, 3)
    c.restore()
    if t > b:
        flash(c, t - b, .6); word(c, txt("धड़ाम!", 200, "#ffffff", "#7a1010", 17), 1480, 210, pop(t, b) * (1 - ez(t, b + .8, b + 1)), 6)


@shot(43)
def e43(c, t, u, d):
    def go():
        man(c, GOLU, 420, 1210, 1.22, t, "fear", Q.rest(t), col=LAMP)
        man(c, MUK, 1420, 1210, 1.34, t, "sly", Q.hip_n(MUK, t), Q.finger_f(t, lv(t)), say=43, col=LAMP, flip=True)
    loc(c, "cabin", 960, 560, mix(1.03, 1.10, u / d), go, 0, 3)
    if t > T(43, "नाटक"):
        stamp(c, "नाटक!!", 960, 180, t - T(43, "नाटक"), -5, RED, 130)


@shot(44)
def e44(c, t, u, d):                                            # the phone was on
    a = T(44, "Phone")
    if t < a:
        def go():
            for w, x, k, f in ((SETH, 420, 1.15, 0), (GOLU, 930, 1.12, 0), (MUK, 1500, 1.2, 1)):
                man(c, w, x, 1210, k, t, "stun", Q.rest(t), col=LAMP, flip=bool(f), look=(.1, .6))
        loc(c, "cabin", 960, 560, mix(1.05, 1.14, u / d), go, 0, 3, .85); dark(c, .25 * ez(u, 0, 1))
    else:
        loc(c, "cabin", 960, 560, 1.4, None, 0, 12, .45)
        s = int(t - a) + 21
        bigphone(c, 960, 550, 1.08 + .05 * u / d, lambda: (ringing(c, t, "Call चालू है", f"04:{s:02d}", "Speaker ON", True)), -4)
        c.arc(1290, 250, 26, 0, 7); c.set_source_rgba(1, .1, .1, .5 + .5 * math.sin(t * 8)); c.fill()


@shot(44, "Pintu")
def e44b(c, t, u, d):
    loc(c, "p_room", 960, 540, mix(1.1, 1.36, u / d), lambda: man(c, PIN, 1000, 1330, 1.7, t, "doubt", ph(PIN, t), Q.rest_f(t), col=COLD, flip=True), 0, 6, .8)


@shot(45)
def e45(c, t, u, d):
    loc(c, "p_room", 960, 540, mix(1.3, 1.46, u / d), lambda: man(c, PIN, 1000, 1330, 1.75, t, "doubt", ph(PIN, t), Q.rest_f(t), say=45, col=(.05, .10, .20, .34), flip=True, lean=5), 0, 7, .65)
    light(c, RED_L, 300, 300, 7, .22)


@shot(46)
def e46(c, t, u, d):                                            # one wrong word
    e = T(46, "एक")
    loc(c, "cabin", 960, 540, mix(1.12, 1.42, u / d), lambda: man(c, GOLU, 940 + 2 * TREM(t), 1330, 1.75, t, "fear", Q.rest(t), col=(.12, .10, .22, .30), still=.2), 0, 7, .55)
    word(c, txt("एक ग़लत शब्द...", 110, "#ffffff", "#140a06", 12), 960, 150, pop(t, e) * (t < T(46, "और पूरा")) or .001)
    if t > T(46, "और पूरा"):
        stamp(c, "खेल ख़त्म?", 1500, 250, t - T(46, "ख़त्म"), 5, RED, 132)


@shot(47)
def e47(c, t, u, d):                                            # quick thinking
    def go():
        man(c, MUK, 1500, 1210, 1.2, t, "stun", Q.rest(t), col=LAMP, flip=True)
        man(c, GOLU, 560, 1220, 1.35, t, "cry", ph(GOLU, t), Q.rest_f(t), say=47, col=LAMP, look=(.75, 0), tears=3)
    loc(c, "cabin", 960, 560, mix(1.04, 1.12, u / d), go, 0, 4)
    chip(c, "मेरे मामा हैं!", 1470, 200, pop(t, T(47, "मामा")), (.10, .33, .62), 92, "#ffffff", 4)


@shot(48)
def d48(c, t, u, d):                                            # three seconds of nothing
    two(c, t, u / d, lambda: man(c, GOLU, 930, 1240, 1.45, t, "fear", ph(GOLU, t), Q.rest_f(t), col=LAMP), lambda: man(c, PIN, 1000, 1240, 1.45, t, "doubt", ph(PIN, t), Q.rest_f(t), col=COLD, flip=True), "cabin", ka=.8)
    dark(c, .28)
    for s, w in (("1", "एक"), ("2", "दो"), ("3", "तीन")):
        a = T(48, w); q = t - a
        if 0 <= q < 1.15:
            word(c, txt(s, 420, "#ffffff", "#7a1010", 24), 960, 480, 1.5 - .5 * ez(q, 0, .2), 0, 1 - ez(q, .8, 1.15))


@shot(49)
def e49(c, t, u, d):
    loc(c, "p_room", 960, 550, mix(1.05, 1.14, u / d), lambda: man(c, PIN, 1050, 1270, 1.5, t, "greed", ph(PIN, t), Q.give_f(t, lv(t)), say=49, col=COLD, flip=True, head=5 * math.sin(t * 5) * (t < T(49, "ले"))), 0, 4)
    chip(c, "Sent ✓".replace(" ✓", "!"), 460, 280, pop(t, T(49, "भेज")), (.08, .42, .22), 120, "#ffffff", -5)


@shot(50)
def d50(c, t, u, d):
    k = T(50, "7,480")
    def go():
        man(c, SETH, 1560, 1210, 1.2, t, "happy", Q.rest(t), col=LAMP, flip=True)
        man(c, GOLU, 360, 1210 - 26 * abs(math.sin(t * 5)), 1.18, t, "happy", Q.cheer(t), col=LAMP)
    loc(c, "cabin", 960, 560, mix(1.04, 1.12, u / d), go, 0, 4)
    paid(c, 1200, mix(0, 190, over(ez(u, 0, .35))), 1.0, "+₹4,480", "आपके खाते में जमा")
    if t > k - .3:
        v = int(mix(3000, 7480, ez(t, k - .3, k + .9))); word(c, txt(f"कुल ₹{v:,}", 150, "#6be08a", "#0a2010", 14), 1010, 600, pop(t, k - .3))


# ---------- who is at the door
@shot(51)
def e51(c, t, u, d):
    def go():
        for w, x, k, f in ((SETH, 420, 1.12, 0), (GOLU, 960, 1.10, 0), (MUK, 1510, 1.18, 1)):
            man(c, w, x, 1130 - 12 * abs(math.sin(t * 4 + x)), k, t, "happy", Q.rest_n(t), Q.rest_f(t), col=LAMP, flip=bool(f))
        table(c, y=860); samosa(c, 560, 846, 1.05); samosa(c, 1330, 846, 1.05); steam(c, 560, 750, t, 4, .8, .22)
    loc(c, "cabin", 960, 560, mix(1.12, 1.03, u / d), go, 0, 4)
    chip(c, "समोसा party", 960, 180, pop(t, T(51, "समोसे")), (.70, .48, .06), 92, "#ffffff", -2)
    if t > T(51, "खेल"):
        stamp(c, "जीत गए?", 1570, 175, t - T(51, "पूरा"), 6, (.08, .42, .22), 96)


@shot(52)
def c52(c, t, u, d):
    loc(c, "door", 960, 560, mix(1.03, 1.14, u / d), lambda: man(c, GOLU, 520, 1200, 1.2, t, "calm", Q.rest(t), col=MOON, lid=.4), 0, 3)
    clock(c, 1420, 330, 190, 11 * 60 + 660 % 720 * 0, pop(t, T(52, "ग्यारह")))


@shot(52, "एक message")
def c52b(c, t, u, d):
    loc(c, "door", 960, 560, 1.3, None, 0, 12, .7)
    bigphone(c, 960 + 5 * math.sin(t * 60) * (u < .7), 540, 1.12 * pop(u, 0), lambda: (word(c, txt("11:00", 120, "#ffffff", "#0a1020", 4), 0, -270), box(c, -185, -110, 370, 170, 26, (.95, .96, .98), INK, 4), word(c, txt("Unknown Number", 38, "#7a1010", "#ffffff", 0), 0, -62), word(c, txt("नया message", 46, "#1b0d08", "#ffffff", 0), 0, 8)))


@shot(53)
def c53(c, t, u, d):                                            # four words on a screen
    loc(c, "door", 960, 560, 1.4, None, 0, 14, .4)
    def scr():
        word(c, txt("Unknown Number", 40, "#ff9d8a", "#0a1020", 3), 0, -330); box(c, -192, -170, 384, 330, 34, (.95, .96, .98), INK, 4)
        for s, y, w in (("मैं तुम्हारे", -95, "मैं"), ("दरवाज़े", -5, "दरवाज़े"), ("पर हूँ।", 85, "पर")):
            if t >= T(53, w) - .02:
                word(c, txt(s, 76, "#7a1010" if w == "दरवाज़े" else "#1b0d08", "#ffffff", 0), 0, y)
    bigphone(c, 960, 540, mix(1.15, 1.5, u / d), scr, -2)


@shot(54)
def c54(c, t, u, d):                                            # heart, then the knock
    loc(c, "door", mix(760, 900, u / d), 560, mix(1.2, 1.3, u / d), lambda: man(c, GOLU, 640 + 4 * TREM(t), 1250, 1.4, t, "fear", Q.chest_n(GOLU, t), Q.rest_f(t), col=MOON, look=(.75, 0)), 0, 2, .85)
    for i in range(2):
        q = (t * 1.6 + i * .5) % 1; c.arc(760, 760, 60 + 240 * q, 0, 7); c.set_source_rgba(.9, .1, .1, .22 * (1 - q)); c.set_line_width(14); c.stroke()


@shot(54, "और फिर")
def c54b(c, t, u, d):
    b = T(54, "दस्तक")
    j = sum(12 * math.exp(-14 * (t - b - .32 * i)) * (t >= b + .32 * i) for i in range(3))
    c.save(); c.translate(j * math.sin(t * 95), j * .5)
    loc(c, "door", 960, 600, mix(1.35, 1.75, u / d), None, 0, 0, .9); c.restore()
    for i in range(3):
        q = t - b - .32 * i
        if 0 < q < 1.6:
            word(c, txt("ठक!", 170, "#ffffff", "#7a1010", 15), (560, 1390, 960)[i], (330, 420, 230)[i], pop(q, 0), (-8, 7, 0)[i], 1 - ez(q, 1.2, 1.6))


@shot(55)
def c55(c, t, u, d):                                            # a shaking hand on the latch
    q = ez(t, T(55, "काँपते"), T(55, "कुंडी") + .1)
    loc(c, "door", mix(900, 1000, u / d), 600, mix(1.35, 1.6, u / d), lambda: man(c, GOLU, 560 + 2 * TREM(t), 1330, 1.45, t, "fear", Q.rest_n(t), {"arm_f": {"up": mix(20, 86, q) + 2 * TREM(t), "bend": mix(40, 6, q)}}, col=MOON, look=(.8, 0)), 0, 0, .85)
    dark(c, .35 * ez(t, T(55, "खोली"), T(55, "खोली") + .5))


@shot(56)
def c56(c, t, u, d):                                            # it is aunty with dinner
    def go():
        light(c, GLOW, 960, 600, 6, .5)
        act(c, SAV, 1000, 1075, .74, t, (.35, .25, .30, .12), (-.4, 0), (-6, 9), say=56, smile=-.1, flip=True, **{**Q.hip_n(SAV, t), **Q.hold_f(t, 860, 250, lambda q: (q.save(), q.translate(30, -34), fig(q, BIRYANI, 0, 40, .62, 0, 0, sway=0), q.restore()))})
        man(c, GOLU, 330, 1210, 1.2, t, "stun", Q.rest(t), col=MOON, look=(.7, 0))
    loc(c, "dooro", 940, 570, 1.04 + .08 * ez(u, 0, .25), go); flash(c, u)


@shot(57)
def c57(c, t, u, d):
    def go():
        light(c, GLOW, 960, 600, 6, .6)
        act(c, SAV, 1240, 1200, 1.2, t, (.35, .25, .30, .10), (.4, 0), (4, -4), smile=.8, flip=True, legs=False, **{**Q.belly_n(SAV, t), **Q.rest_f(t)})
        man(c, GOLU, 560, 1210, 1.25, t, "happy", Q.chest_n(GOLU, t), Q.rest_f(t), col=(.1, .12, .24, .20), sweat=2, head=5 * math.sin(t * 6))
    loc(c, "dooro", 960, 560, mix(1.04, 1.12, u / d), go, 0, 2)
    chip(c, "सावित्री चाची", 1380, 190, pop(u, .02), (.10, .33, .62), 92, "#ffffff", 3)
    chip(c, "नया number", 500, 200, pop(t, T(57, "नया")), RED, 80, "#ffffff", -3)


# ---------- the last trick
@shot(58)
def e58(c, t, u, d):
    loc(c, "g_room", 960, 560, mix(1.05, 1.18, u / d), lambda: man(c, GOLU, 700, 1230, 1.4, t, "firm", Q.fist_f(t, .4) if t > T(58, "बस") else Q.rest_f(t), Q.rest_n(t)), 0, 4)


@shot(58, "बस एक")
def e58b(c, t, u, d):
    loc(c, "g_room", mix(930, 990, u / d), 560, mix(1.16, 1.26, u / d), None, 0, 10, .7)
    p = T(58, "police") - .75
    plan(c, 960, 540, 1.14 * pop(u, 0) * mix(1, 1.06, u / d), 2, 3 if t > p else 2, ez(t, p, p + .6) if t > p else ez(u, .1, .7), -1.6 + 1.2 * u / d)


@shot(59)
def e59(c, t, u, d):
    loc(c, "g_room", 960, 560, mix(1.04, 1.12, u / d), lambda: man(c, GOLU, 640, 1220, 1.35, t, "happy", ph(GOLU, t), Q.give_f(t, lv(t)), say=59), 0, 4)
    tag(c, "Loan ₹1,10,000", 1390, 280, pop(t, T(59, "1,10,000")) * (1 + .02 * math.sin(t * 7)))
    chip(c, "file के ₹3,000", 1390, 520, pop(t, T(59, "3,000")), RED, 84)


@shot(60)
def e60(c, t, u, d):                                            # he does not even count
    q = T(60, "calculator")
    loc(c, "p_room", 960, 540, mix(1.05, 1.18, u / d), lambda: man(c, PIN, 1080, 1290, 1.55, t, "greed", ph(PIN, t), Q.rest_f(t), col=COLD, flip=True), 0, 5)
    if t < q - .3:
        word(c, txt("₹1,10,000", 180, "#ffe27a", "#140a06", 16), 540, 250, pop(u, .1), -4)
    else:
        k = pop(t, q); c.save(); c.translate(440, 560); c.rotate(-.08); c.scale(k + .01, k + .01)
        box(c, -190, -290, 380, 580, 26, (.24, .27, .32), INK, 9); box(c, -150, -250, 300, 110, 10, (.66, .78, .62), INK, 6); word(c, txt("0", 90, "#1b2a1a", "#ffffff", 0), 110, -196)
        for i in range(12):
            box(c, -150 + 104 * (i % 3), -100 + 90 * (i // 3), 88, 70, 12, (.90, .55, .20) if i % 3 == 2 else (.86, .88, .90), INK, 5, 0)
        if t > T(60, "नहीं"):
            c.move_to(-210, -300); c.line_to(210, 300); c.move_to(210, -300); c.line_to(-210, 300); c.set_source_rgb(.88, .12, .1); c.set_line_width(34); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.restore()


@shot(61)
def e61(c, t, u, d):
    two(c, t, u / d, lambda: man(c, GOLU, 930, 1200, 1.3, t, "sly", ph(GOLU, t), Q.rest_f(t)), lambda: man(c, PIN, 1000, 1200, 1.3, t, "greed", ph(PIN, t), Q.give_f(t, lv(t)), say=61, col=COLD, flip=True))
    money(c, (1440, 760), (560, 760), u, 12)


@shot(62)
def d62(c, t, u, d):                                            # the sum
    paper(c, t, ((.10, .07, .05), (.26, .15, .08)))
    k = T(62, "कुल")
    for s, w, y in (("₹3,000", None, 200), ("+ ₹4,480", "4,480", 340), ("+ ₹3,000", "फिर", 480)):
        word(c, txt(s, 130, "#ffffff", "#140a06", 13), 700, y, pop(t, T(62, w)))
    if t > k - .1:
        q = ez(t, k - .1, k + .3); c.move_to(400, 575); c.line_to(400 + 600 * q, 575); c.set_source_rgb(1, .88, .5); c.set_line_width(12); c.stroke()
    a = T(62, "10,480")
    word(c, txt(f"₹{int(10480 * ez(t, a, a + 1.1)):,}", 230, "#6be08a", "#0a2010", 18), 700, 730, pop(t, a))
    act(c, GOLU, 1500, 1230, 1.35, t, WARM_, **{**MOOD["sly"], **Q.belly_n(GOLU, t), **Q.rest_f(t), "legs": False, "flip": True})
    if t > a + 1.1:
        confetti(c, t - a - 1.1, 50)


@shot(62, "और Golu")
def d62b(c, t, u, d):                                           # and he switches off
    b = T(62, "बंद")
    loc(c, "g_room", 960, 560, 1.3, None, 0, 12, .5)
    on = 1 - ez(t, b, b + .18)
    bigphone(c, 960, 540, 1.12, lambda: ringing(c, t, "Pintu calling...", "98••• ••471") if on > .5 else None, -2, max(.02, on))
    if t > b + .1:
        word(c, txt("OFF", 190, "#ffffff", "#7a1010", 16), 960, 520, pop(t, b + .15))


for a_ in (("whoosh-slow-medium", 35, None, -.3, .6), ("props-shop-bell", 35, "सेठ", 0, .5), ("shimmer-medium-soft", 36, "जौहरी", 0, .6), ("shimmer-medium-sparkle", 37, "सोना", 0, .7), ("money-register", 38, "4,480", 0, .7), ("notification-failure-pluck", 39, None, 0, .6), ("whoosh-fast-medium", 40, "किसी", 0, .5), ("impact-heavy-hard", 41, "रुको", 0, .6),
           ("riser-2s-soft", 42, None, -.4, .7), ("doorClose_2", 42, "धड़ाम", -.02, 1.0), ("boom-hit-strong", 42, "धड़ाम", 0, 1.0), ("cinematic-slam-big", 43, "नाटक", 0, .8), ("bass-sub-drop-long", 44, None, 0, .8), ("time-clock", 44, "Phone", 0, .5, 0, 2.6), ("heartbeat", 45, None, -.2, .8, 0, 2.6), ("heartbeat", 46, None, 0, .9, 0, 5.4), ("sting-bold-short", 47, "मामा", 0, .5),
           ("time-clock", 48, None, -.4, .8, 0, 3.8), ("heartbeat", 48, None, 0, .8, 0, 3.8), ("boom-hit-medium", 48, "एक", 0, .6), ("boom-hit-medium", 48, "दो", 0, .7), ("boom-hit-strong", 48, "तीन", 0, .8), ("sting-warm-short", 49, "सही", 0, .7), ("notification-success-clear", 50, None, 0, 1.0), ("money-coins-pour", 50, None, .3, .6, 0, 2.0), ("celebration-popper", 50, "7,480", 0, .7), ("money-register", 50, "7,480", 1.0, .8),
           ("celebration-applause-small", 51, None, .1, .4, 0, 3), ("bell_01", 52, "ग्यारह", 0, .7), ("notification-attention-soft", 52, "एक message", 0, .9), ("bass-rumble-long", 53, None, 0, .8), ("cinematic-drum-big", 53, "दरवाज़े", 0, .8), ("heartbeat", 54, None, -.2, 1.0, 0, 3.4), ("Good Thunk 1", 54, "दस्तक", 0, 1.0), ("Good Thunk 1", 54, "दस्तक", .32, 1.0), ("Good Thunk 1", 54, "दस्तक", .64, 1.0),
           ("heartbeat", 55, None, -.6, .9, 0, 2.6), ("riser-2s-strong", 55, None, .2, .8), ("lock_01", 55, "कुंडी", 0, .9), ("creak2", 55, "खोली", 0, .9), ("boom-hit-strong", 56, None, -.05, .8), ("sting-warm-short", 57, None, 0, .8), ("spring_03", 57, "पुरानी", 0, .6), ("impact-heavy-hard", 58, None, 0, .5), ("Pen Writing 1", 58, "आख़िरी", 0, .8, 0, 1.0), ("Pen Writing 3", 58, "सीधा", 0, .8, 0, 1.0),
           ("shimmer-medium-sparkle", 59, "1,10,000", 0, .8), ("money-register", 59, "3,000", 0, .6), ("cinematic-drum-big", 60, None, 0, .7), ("digital-denied", 60, "नहीं", 0, .7), ("money-coins-pour", 61, None, 0, .7, 0, 2), ("data-number-land", 62, None, 0, .8), ("data-number-land", 62, "4,480", 0, .8), ("data-number-land", 62, "फिर", 0, .8), ("data-countup-medium", 62, "10,480", 0, .8), ("celebration-popper", 62, "10,480", 1.1, .9), ("digital-power-down", 62, "बंद", 0, 1.0)):
    fx(*a_)
