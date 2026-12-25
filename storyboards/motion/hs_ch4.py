# Chapters 4 to 6: the sum, the cut from the ground, the first ten feet. Runs inside house_full.py.
# ---------- 4. one crore saved
@shot(29)
def d29(c, t, u, d):
    paper(c, t, ((.20, .14, .10), (.42, .28, .18)))
    slate(c, 960, 540, mix(1.22, 1.30, u / d) * pop(u, 0), t, (("नया घर", "₹1.5 करोड़", T(29, "डेढ़"), "#ff8a7a"), ("समय", "2 साल", T(29, "पूरे"), "#ff8a7a")), "हिसाब")


@shot(30)
def d30(c, t, u, d):
    paper(c, t, ((.20, .14, .10), (.42, .28, .18)))
    slate(c, 960, 540, mix(1.22, 1.30, u / d), t, (("यही घर खिसकाओ", "₹50 लाख", T(30, "50"), "#7ae89a"), ("समय", "4 महीने", T(30, "चार"), "#7ae89a")), "हिसाब")


@shot(31)
def d31(c, t, u, d):
    a = T(31, "एक")
    loc(c, "6:village", 960, 560, mix(1.05, 1.15, u / d), lambda: man(c, GOLU, 520, 1230, 1.45, t, "happy", Q.rest_n(t), Q.finger_f(t, lv(t)), say=31, col=SUN), 0, 5)
    chip(c, "Golu", 230, 190, pop(u, .05), BLUE, 80, "#ffffff", -3)
    word(c, txt("₹1 करोड़ की बचत!", 150, "#6be08a", "#0a2010", 15), 1300, 300, pop(t, a), -3)
    if t > a:
        money(c, (900, 1180), (1500, 520), t - a, 14, arc=420, r=34)


@shot(32)
def d32(c, t, u, d):                                            # five hundred feet, ten thousand each
    a = T(32, "यानी")
    q = ez(t, T(32, "500") - .3, a - .2)
    def go():
        base_(c, 330, 940, 420, 30); home(c, 1560, 940, .24, t, wheels=False)
        ruler(c, 1300, 1300 - 770 * q, 985, 0, 500 * q, t)
    loc(c, "6:field", 960, mix(600, 640, u / d), mix(1.03, 1.10, u / d), go)
    word(c, txt(f"{int(500 * q)} फीट", 170, "#ffffff", "#0c2016", 17), 940, 480, pop(t, T(32, "500") - .3) * (t < a) or .001) if t < a else None
    if t > a:
        word(c, txt("1 फीट", 150, "#ffffff", "#140a06", 15), 430, 330, pop(t, T(32, "एक-एक"))); word(c, txt("= ₹10,000", 180, "#ffe27a", "#7a1010", 17), 1120, 330, pop(t, T(32, "10,000") - .05))
        if t > T(32, "10,000"):
            money(c, (1300, 960), (530, 960), t - T(32, "10,000"), 18, arc=260, r=30)


def fare(c, x, y, k, v):
    """The meter of a taxi, only bigger."""
    c.save(); c.translate(x, y); c.scale(k, k); box(c, -280, -160, 560, 320, 26, (.13, .13, .16), INK, 8); box(c, -280, -160, 560, 84, 26, (.98, .78, .16), INK, 8, 0)
    word(c, txt("किराया", 62, "#1b0d08", "#ffffff", 0), 0, -118); box(c, -236, -46, 472, 160, 12, (.03, .05, .04), INK, 5, 0); word(c, txt(f"₹{v:,}", 120, "#ff5a3c", "#200404", 4), 0, 36); c.restore()


@shot(33)
def d33(c, t, u, d):
    a = T(33, "taxi")
    loc(c, "6:village", 960, 560, mix(1.05, 1.13, u / d), lambda: man(c, GOLU, 560, 1230, 1.45, t, "stun", *((Q.head_both(GOLU, t),) if t < a else (Q.rest_n(t), Q.give_f(t, lv(t), 12))), say=33, col=SUN), 0, 5)
    k = pop(t, a - .1)
    if k > .03:
        fare(c, 1390, 420, 1.5 * k, int(99999 * min(1, (t - a) / 1.6)))


@shot(34)
def d34(c, t, u, d):                                            # the master
    a, b = T(34, "बंसी") - .15, T(34, "40") - .2
    if t < b:
        loc(c, "6:village", mix(1020, 940, u / d), 560, mix(1.12, 1.2, u / d), lambda: man(c, BAN, 960, mix(1700, 1250, over(ez(t, a - .3, a + .3))), 1.5, t, "warm", Q.rest_n(t), Q.fist_f(t, 0), col=SUN), 0, 4)
        chip(c, "बंसी काका", 1480, 260, pop(t, a), GREEN, 110, "#ffffff", 3)
    else:
        lift = 90 * ez(t, b + .3, b + 2.2)
        def go():
            home(c, 1180, 940, .38, t, wheels=False, lift=lift); base_(c, 1180, 944, 730, 24)
            for i in range(6):
                fig(c, JACK, 860 + 128 * i, 930, .22 + .25 * lift / 90, 0, 0, sway=0)
            act(c, BAN, 470, 1060, .60, t, SUN, **{**MOOD["firm"], **Q.rest_n(t), **Q.point_f(t, .5, 96)})
        loc(c, "6:field", 960, 590, mix(1.04, 1.12, (t - b) / 2.6), go)
        chip(c, "40 साल से यही काम", 480, 170, pop(t, T(34, "40")), GREEN, 84, "#ffffff", -3)


@shot(35)
def d35(c, t, u, d):
    a = T(35, "चलाया...")
    loc(c, "6:village", 960, 550, mix(1.08, 1.2, u / d), lambda: man(c, BAN, 760, 1280, 1.65, t, "warm", Q.belly_n(BAN, t), Q.give_f(t, lv(t)), say=35, col=SUN), 0, 7)
    chip(c, "उठाए: बहुत", 1440, 230, pop(t, T(35, "बहुत")), GREEN, 92, "#ffffff", -2); chip(c, "चलाए: 0", 1440, 400, pop(t, T(35, "एक")), RED, 110, "#ffffff", 3)


@shot(36)
def d36(c, t, u, d):
    loc(c, "6:village", 960, 550, mix(1.05, 1.14, u / d), lambda: (man(c, BAN, 1500, 1210, 1.3, t, "calm", Q.rest(t), col=SUN, flip=True), man(c, DAY, 520, 1240, 1.42, t, "warm", Q.chest_n(DAY, t), Q.rest_f(t), say=36, col=SUN)), 0, 5)


@shot(37)
def d37(c, t, u, d):                                            # a finger's width
    a = T(37, "एक", ) if False else T(37, "टेढ़ा")
    q = ez(t, a, a + .5)
    loc(c, "6:village", 960, 550, mix(1.08, 1.2, u / d), lambda: man(c, BAN, 520, 1260, 1.55, t, "firm", Q.rest_n(t), Q.finger_f(t, lv(t)), say=37, col=SUN), 0, 8)
    c.save(); c.translate(1420, 330); c.rotate(.10 * q + .01 * math.sin(t * 9) * q)          # the bubble of a spirit level runs away
    k = pop(t, T(37, "एक") - .1); c.scale(max(.03, k), max(.03, k)); box(c, -330, -70, 660, 140, 20, (.93, .66, .14), INK, 8); box(c, -170, -40, 340, 80, 38, (.70, .92, .40), INK, 6, 0)
    c.save(); c.scale(1.5, 1); c.arc(-88 * q, 0, 27, 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, .92); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for s in (-1, 1):
        c.move_to(60 * s, -40); c.line_to(60 * s, 40); c.stroke()
    c.restore()
    if t > T(37, "मलबा") - .1:
        stamp(c, "मलबा!", 1420, 640, t - T(37, "मलबा") + .05, -6, RED, 150)


# ---------- 5. cut from the ground
@shot(38)
def e38(c, t, u, d):                                            # the house is emptied
    def go():
        home(c, 1330, 930, .38, t, wheels=False); fig(c, TENT, 430, 1000, 1.45, t, 0, sway=.3)
        for i, (f, a) in enumerate(((BRICK2, 0), (QUEUE[2], 1.1))):
            X = 1150 - ((u * 190 + 330 * i) % 620); fig(c, f if i else SAV_FIG, X, 1050, 1.15, 0, 0, True, rot=2 * math.sin(t * 7 + i), sway=0)
        fig(c, SIDE[0], 700, 1040, 1.0, t, 1, True)
    loc(c, "6:field", mix(1030, 900, u / d), 610, mix(1.14, 1.04, u / d), go)
    for i, (s, w) in enumerate((("बिस्तर", "बिस्तर,"), ("बर्तन", "बर्तन,"), ("चूल्हा", "चूल्हा..."))):
        chip(c, s, 330 + 330 * i, 150, pop(t, T(38, w)), (BLUE, GREEN, RED)[i], 80, "#ffffff", -2 + 2 * i)


def under(c, t, lift, n=7, lag=None, men=True, on=None, y=930, k=1.05):
    """The foot of the house, seen from close: jacks in a row, and a man at each."""
    home(c, 960, y - 170, k, t, wheels=False, lift=lift, sh=0); base_(c, 960, y + 40, 2100, 46)
    c.rectangle(-60, y + 30, 2040, 300); c.set_source_rgb(.44, .29, .19); c.fill(); c.move_to(-60, y + 30); c.line_to(1980, y + 30); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    g = cairo.LinearGradient(0, y - 170, 0, y + 30); g.add_color_stop_rgba(0, .05, .03, .03, .80); g.add_color_stop_rgba(1, .20, .12, .08, .55); c.rectangle(-60, y - 172 - lift, 2040, 205 + lift); c.set_source(g); c.fill()
    for i in range(n):
        a = pop(t, on + .11 * i, .22) if on is not None else 1
        if a > .03:
            hh = 1.0 + (lift - (30 if lag == i else 0)) / 200
            fig(c, JACK, 150 + 270 * i, y + 34, 1.0 * a, 0, 0, sway=0, sy=hh * (1 + .012 * math.sin(t * 9 + i)))
            if men and i % 2 == 0:
                fig(c, JACKMAN, 150 + 270 * i - 150, y + 118, 1.05 * a, t * 1.6, i, rot=1.5 * math.sin(t * 9 + i))


@shot(39)
def e39(c, t, u, d):                                            # jack after jack
    a = T(39, "जैक") - .1
    loc(c, "6:field", 960, mix(560, 600, u / d), mix(1.18, 1.03, u / d), lambda: under(c, t, 0, on=T(39, "घर") - .1))
    word(c, txt("जैक ही जैक!", 180, "#ffe27a", "#7a1010", 17), 960, 210, pop(t, T(39, "ही")), -2)


@shot(40)
def e40(c, t, u, d):                                            # all together, or it tears
    a, b = T(40, "सब"), T(40, "एक", ) if False else T(40, "पीछे") - .1
    paper(c, t, ((.10, .16, .22), (.22, .34, .44)))
    up = 60 * (.5 - .5 * math.cos(max(0, min(t, b) - a) * 3.2)) if t > a else 0
    tl = 3.4 * ez(t, b, b + .8)
    home(c, 960, 800 - up, .36, t, wheels=False, tilt=tl, sh=.2)
    for i in range(7):
        bad = i == 5 and t > b
        X = 660 + 100 * i; fig(c, JACK, X, 930, .62, 0, 0, sway=0, sy=1 + (up * (0 if bad else 1)) / 130)
        if bad:
            c.arc(X, 870, 82 * pop(t, b), 0, 7); c.set_source_rgb(.95, .15, .1); c.set_line_width(10); c.stroke()
    if t > T(40, "फट") - .2:
        q = ez(t, T(40, "फट") - .2, T(40, "फट") + .4); crack(c, [(1190, 780), (1160, 700), (1196, 640), (1150, 560), (1180, 480), (1130, 400), (1150, 320)], q, 12)
    chip(c, "सब एक साथ", 380, 230, pop(t, T(40, "एक", ) if False else a), GREEN, 92, "#ffffff", -3)
    chip(c, "एक पीछे?", 1580, 230, pop(t, b), RED, 100, "#ffffff", 3); stamp(c, "दीवार फटी!", 1540, 480, t - T(40, "फट"), -6, RED, 100) if t > T(40, "फट") else None


@shot(41)
def e41(c, t, u, d):                                            # the whistle
    loc(c, "6:field", 960, 560, mix(1.05, 1.15, u / d), lambda: (man(c, GOLU, 1500, 1220, 1.32, t, "stun", Q.rest(t), col=SUN, flip=True), man(c, BAN, 480, 1230, 1.42, t, "firm", Q.rest_n(t), Q.hold_f(t, 940, 170, lambda q: tool(q, WHISTLE, .95, .45, 1.15, 200 + 8 * math.sin(t * 3))), say=41, col=SUN)), 0, 6)


@shot(42)
def e42(c, t, u, d):
    s = 3 * math.sin(t * 41)
    loc(c, "6:field", 960, 550, mix(1.1, 1.24, u / d), lambda: man(c, GOLU, 860 + .4 * s, 1290, 1.7, t, "fear", Q.rest_n(t), Q.hold_f(t, 930 + s, 130 + .7 * s, lambda q: tool(q, WHISTLE, .95, .45, 1.15, 200 + 8 * math.sin(t * 3))), say=42, col=SUN), 0, 8)


def whistling(who, t):
    """The near hand holds the whistle at his mouth."""
    J = who.c["J"]
    return {"arm_n": {"hand": (J["neck_b"][0] + 78, J["neck_b"][1] - 52 + 2 * math.sin(t * 30)), "shape": "fist"}, "hold_n": lambda q: tool(q, WHISTLE, .45, .5, .62, 12)}


def blow(c, t, x, y, k, a, left=False):
    """Rings of sound from the whistle."""
    for i in range(3):
        u = (t - a - .13 * i) / .6
        if 0 < u < 1:
            c.arc(x, y, k * (60 + 230 * u), *((math.pi - .9, math.pi + .9) if left else (-.9, .9))); c.set_source_rgba(1, .92, .4, .9 * (1 - u)); c.set_line_width(16 * (1 - .5 * u)); c.stroke()


@shot(43)
def e43(c, t, u, d):                                            # one finger
    a, b = T(43) + .1, T(43, "एक")
    if t < a + .9:
        loc(c, "6:field", 960, 540, 1.22, lambda: man(c, GOLU, 820, 1290, 1.7, t, "firm", whistling(GOLU, t), Q.rest_f(t), col=SUN, mouth={"open": 0, "wide": .7, "smile": 0}), 0, 8)
        blow(c, t, 1040, 440, 1.3, a)
    else:
        L = 16 * ez(t, b - .3, b + .7)
        loc(c, "6:field", 960, 640, mix(1.10, 1.22, (t - a - .9) / 2), lambda: under(c, t, L), .10 * math.sin(t * 21) * (t < b + .7))
        word(c, txt("1 उँगली ऊपर", 170, "#ffe27a", "#7a1010", 17), 960, 200, pop(t, b))


@shot(44)
def e44(c, t, u, d):                                            # and the house is in the air
    a = T(44, "पहली") - .2
    if t < a:
        L = 16 + 16 * ez(t, T(44, "दो") - .3, T(44, "दो") + .6)
        loc(c, "6:field", 960, 640, mix(1.14, 1.2, u / 2), lambda: under(c, t, L), .10 * math.sin(t * 21) * (t < T(44, "दो") + .6)); blow(c, t, 200, 300, 1.2, T(44)); word(c, txt("2 उँगली", 190, "#ffe27a", "#7a1010", 18), 960, 200, pop(t, T(44, "दो")))
    else:
        L = mix(26, 64, ez(t, a, a + 3.0))
        def go():
            light(c, GLOW, 960, 900, 7, .30); home(c, 960, 925, .42, t, wheels=False, lift=L, sh=.35); base_(c, 960, 948, 800, 26)
            for i in range(7):
                fig(c, JACK, 640 + 107 * i, 926, .24 + .28 * L / 64, 0, 0, sway=0)
            crowd_(c, t, (190, 350, 1580, 1740), 1040, 1.1, 1)
        loc(c, "6:field", 960, 600, mix(1.05, 1.22, ez(t, a, a + 3.6)), go)
        word(c, txt("हवा में!", 200, "#ffffff", "#1a2c6a", 19), 1560, 170, pop(t, T(44, "हवा")), 4)


@shot(45)
def e45(c, t, u, d):                                            # a sound nobody wants to hear
    a = T(45, "टक!")
    s = 16 * math.exp(-5 * max(0, t - a)) * math.sin(t * 90) if t > a else 0
    if t < a:
        loc(c, "6:field", 960, 550, 1.24, lambda: man(c, BAN, 760, 1290, 1.6, t, "calm", Q.rest(t), col=SUN), 0, 8); dark(c, .25 * ez(u, 0, .8))
    else:
        c.save(); c.translate(s, .6 * s); loc(c, "6:field", 960, 540, 1.30, lambda: man(c, BAN, 760, 1290, 1.6, t, "stun", Q.rest(t), col=SUN, sweat=2), 0, 8); c.restore(); word(c, txt("टक!", 290, "#ffffff", "#7a1010", 25), 1500 + s, 250, pop(t, a, .15), 8); flash(c, t - a, .7)


CRK = [(250, 730), (300, 640), (262, 590), (350, 520), (330, 455), (440, 420), (470, 350), (580, 370), (640, 300), (735, 330), (800, 270)]


@shot(46)
def e46(c, t, u, d):                                            # it climbs towards that wall
    a, b = T(46, "एक") - .1, T(46, "सीधा")
    q = .30 * ez(t, a, a + .5) + .42 * ez(t, T(46, "ऊपर"), b) + .28 * ez(t, b, b + 1.6)
    def go():
        cloth(c, *WALL, t); crack(c, CRK, max(.01, q), 13)
        i = min(len(CRK) - 1, int(q * (len(CRK) - 1))); light(c, RED_L, *CRK[i], 1.6, .25)
        for j in range(8):                                      # plaster falls
            w = (t * .9 + j / 8) % 1; X, Y = CRK[max(0, i - j % 4)]; c.rectangle(X + 9 * j - 30, Y + 420 * w * w, 9, 7); c.set_source_rgba(.75, .66, .50, 1 - w); c.fill()
    loc(c, "6:hall", mix(520, 880, ez(t, a, b + 1.2)), mix(600, 470, ez(t, a, b + 1.2)), mix(1.5, 1.42, u / d), go, .35 * math.sin(t * 37) * (.4 + .6 * (t < b + 1.6)), 0, .86)


@shot(47)
def e47(c, t, u, d):
    loc(c, "6:field", 960, 550, 1.12 + .07 * lv(t), lambda: man(c, BAN, 860, 1270, 1.65, t, "angry", Q.rest_n(t), {"arm_f": {"up": 118, "bend": 26}}, say=47, col=SUN, wide=1.25), .5 * lv(t) * math.sin(t * 29), 6)
    word(c, txt("रुको!", 260, "#ffffff", "#7a1010", 23), 1440, 790, pop(t, T(47) + .02), 5)


def tumbler_arm(who, t):
    """The steel tumbler between his ear and the wall."""
    return Q.phone_arm(who, t, lambda q: tool(q, TUMBLER, .5, .30, 1.05, 90))


def listens(c, t, u, d, z, say=None, mood="calm", cr=True, br=.88, **q):
    def go():
        cloth(c, *WALL, t); crack(c, CRK, 1.0, 13) if cr else None
        man(c, BAN, 520, 1240, 1.5, t, mood, tumbler_arm(BAN, t), Q.rest_f(t), say=say, col=SUN, flip=True, lean=-4, **q)
    loc(c, "6:hall", mix(700, 640, u / d), 540, mix(z[0], z[1], u / d), go, 0, 0, br)


@shot(48)
def e48(c, t, u, d):                                            # a steel tumbler
    a = T(48, "दीवार")
    if t < a - .1:
        loc(c, "6:hall", 760, 560, mix(1.1, 1.2, u / 2), lambda: (cloth(c, *WALL, t), crack(c, CRK, 1.0, 13), man(c, BAN, 700, 1240, 1.5, t, "firm", Q.rest_n(t), Q.hold_f(t, 930, 90, lambda q: tool(q, TUMBLER, .5, .86, 1.35, 6)), col=SUN)), 0, 0, .9)
    else:
        listens(c, t, t - a, d, (1.2, 1.42), lid=.9 if t > T(48, "कान") else .2)
        if t > T(48, "कान"):
            for i in range(3):
                w = (t * .8 + i / 3) % 1; c.arc(700, 430, 40 + 170 * w, 2.4, 3.9); c.set_source_rgba(.3, .5, .9, .7 * (1 - w)); c.set_line_width(7); c.stroke()


@shot(49)
def e49(c, t, u, d):
    loc(c, "6:hall", 1100, 560, mix(1.08, 1.16, u / d), lambda: (cloth(c, 760, 230, 330, 440, t), man(c, GOLU, 1240, 1250, 1.5, t, "worry", Q.chest_n(GOLU, t), Q.rest_f(t), say=49, col=SUN, flip=True)), 0, 4, .9)


@shot(50)
def e50(c, t, u, d):                                            # the pulse of a wall
    listens(c, t, u, d, (1.42, 1.6), 50, lid=.55)
    p = (t * 1.25) % 1
    c.save(); c.translate(1420, 640); c.scale(.8, 1); c.set_source_rgba(.95, .20, .16, .95); c.set_line_width(12); c.set_line_join(cairo.LINE_JOIN_ROUND)
    pts = [(-560, 0), (-250, 0), (-200, -46), (-150, 60), (-95, -130), (-40, 100), (10, -20), (60, 0), (560, 0)]; c.rectangle(-560, -200, 1120 * min(1, p * 1.5), 400); c.clip()
    c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.stroke(); c.restore()
    chip(c, "दीवार की नब्ज़", 1400, 200, pop(t, T(50, "नब्ज़") - .1), RED, 100, "#ffffff", 3)


@shot(51)
def e51(c, t, u, d):                                            # one jack was behind
    a, b = T(51, "काका") - .1, T(51, "दरार,") - .15
    if t < b:
        g = 1 - ez(t, a + .3, a + 1.5)
        def go():
            under(c, t, 32, lag=4 if g > .05 else None, men=False)
            c.arc(1230, 880, 190 * pop(t, T(51) + .2), 0, 7); c.set_source_rgb(*((.95, .15, .1) if g > .05 else (.15, .75, .3))); c.set_line_width(16); c.stroke()
            if t > a - .3:
                fig(c, JACKMAN, 1060, 1050, 1.05, t, 1, rot=2 * math.sin(t * 12) * (g > .05))
        loc(c, "6:field", mix(960, 1180, ez(u, 0, 1.2)), 760, mix(1.05, 1.45, ez(u, 0, 1.6)), go)
        chip(c, "ये पीछे था!" if g > .05 else "अब बराबर", 520, 230, pop(t, T(51, "पीछे")), RED if g > .05 else GREEN, 104, "#ffffff", -3)
    else:
        def go():
            cloth(c, *WALL, t); crack(c, CRK, 1.0, 13); light(c, GLOW, 800, 270, 2.2, .4 * ez(t, b, b + .5))
        loc(c, "6:hall", 800, 420, mix(1.7, 1.9, (t - b) / 2), go, 0, 0, .95); stamp(c, "रुक गई!", 1360, 800, t - T(51, "रुक"), -5, GREEN, 150) if t > T(51, "रुक") else None


# ---------- 6. the first ten feet
@shot(52)
def f52(c, t, u, d):                                            # rails, wheels, and the village
    a, b = T(52, "पहिये") - .1, T(52, "और") - .2
    if t < b:
        def go():
            for y in (948, 978):
                q = ez(t, T(52, "पटरी") - .5, T(52, "पटरी") + .5); c.rectangle(1500 - 1500 * q, y, 1500 * q, 11); c.set_source_rgb(.45, .47, .52); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
            k = ez(t, a, a + .5); home(c, 1000, 960 - 70 * (1 - k), .42, t, wheels=k > .02, lift=0)
            for i in range(7):
                fig(c, JACK, 690 + 105 * i, 960, .42 * (1 - k), 0, 0, sway=0)
        loc(c, "6:field", 960, 600, mix(1.18, 1.05, u / 4), go); chip(c, "पहिये लग गए", 430, 180, pop(t, a), GREEN, 92, "#ffffff", -3)
    else:
        w = t - b
        def go():
            home(c, 1180, 900, .36, t); crowd_(c, t, (120, 300, 480, 660), mix(1300, 1040, over(ez(w, 0, .5))), 1.25, 2, None, 5); fig(c, LAUGH1, 1560, mix(1400, 1050, over(ez(w, .3, .8))), 1.25, t * 1.7, 2, True); fig(c, LAUGH2, 1760, mix(1400, 1050, over(ez(w, .4, .9))), 1.25, t * 1.7, 3, True)
        loc(c, "6:field", 960, 600, mix(1.03, 1.10, w / 3), go)
        chip(c, "आधे देखने", 380, 200, pop(t, T(52, "देखने...")), BLUE, 90, "#ffffff", -3); chip(c, "आधे हँसने", 1560, 200, pop(t, T(52, "हँसने।")), RED, 90, "#ffffff", 3)


@shot(53)
def f53(c, t, u, d):
    loc(c, "6:field", 960, 550, 1.1 + .1 * lv(t), lambda: man(c, BAN, 760, 1270, 1.65, t, "firm", Q.rest_n(t), {"arm_f": {"up": 128, "bend": 10}}, say=53, col=SUN, wide=1.2), .6 * lv(t) * math.sin(t * 27), 6)
    word(c, txt("खींचो!", 290, "#ffffff", "#7a1010", 25), 1390, 720, pop(t, T(53) + .02), -4)


def pull(c, t, x, y, k, n=3, strain=1.0, hx=0, hy=0):
    """Men on a rope, and the rope up to the house."""
    for i in range(n):
        X = x + 210 * k * i; j = strain * 3 * math.sin(t * 23 + i * 2); fig(c, ROPER, X + j, y + 6 * i, k, 0, 0, rot=-2.5 * strain + .6 * math.sin(t * 9 + i), sway=0)
    X0, Y0 = x + 158 * k, y - 199 * k; c.move_to(X0, Y0); c.line_to(hx, hy); c.set_source_rgb(.10, .06, .04); c.set_line_width(15 * k); c.stroke(); c.move_to(X0, Y0); c.line_to(hx, hy); c.set_source_rgb(.72, .56, .34); c.set_line_width(9 * k); c.stroke()


@shot(54)
def f54(c, t, u, d):                                            # one second. two.
    a = T(54, "दो") - .1
    j = 1.4 * math.sin(t * 43)
    def go():
        pull(c, t, 190, 1010, 1.15, 3, 1.0, 830 + j, 870); home(c, 1260 + j, 950, .44, t)
    loc(c, "6:field", mix(860, 960, u / d), mix(700, 620, u / d), mix(1.30, 1.10, u / d), go)
    dark(c, .22)
    clock(c, 1640, 230, 140, 0, pop(u, .1), int(u)); word(c, txt("1..." if t < a else "2...", 230, "#ffffff", "#140a06", 21), 1320, 220, pop(t, a if t > a else T(54) + .05))


@shot(55)
def f55(c, t, u, d):                                            # it walks
    a = T(55, "घर") - .05
    q = max(0, t - a); X = 1260 - 70 * q - 26 * q * q * .5
    def go():
        pull(c, t, 190 - (1260 - X) * .9, 1010, 1.15, 3, 1.0, X - 430, 870); home(c, X, 950, .44, t, roll=1260 - X)
        for i in range(9 if q else 0):                          # dust behind the wheels
            w = (t * .9 + i / 9) % 1; c.arc(X + 420 + 160 * w, 945 - 50 * w, 16 + 44 * w, 0, 7); c.set_source_rgba(.80, .66, .48, .45 * (1 - w)); c.fill()
    loc(c, "6:field", mix(960, 900, min(1, q / 3)), 600, mix(1.18, 1.03, ez(t, a, a + 1.4)), go, .25 * math.sin(t * 23) * (q > 0))
    if q:
        flash(c, q, .6); confetti(c, q, 90); word(c, txt("घर चल पड़ा!", 250, "#ffe27a", "#7a1010", 23), 960, 210, pop(t, a), -3)


@shot(56)
def f56(c, t, u, d):
    j = 60 * abs(math.sin(t * 5.2))
    loc(c, "6:field", 960, 560, mix(1.05, 1.13, u / d), lambda: (home(c, 1450 - 30 * u, 900, .36, t, roll=30 * u), talk_fig(c, JOY, 56, 660, 1040 - j, 2.0, t, 1)), 0, 3); confetti(c, u + 1, 60)


@shot(57)
def f57(c, t, u, d):                                            # drums by evening
    def go():
        base_(c, 1500, 936, 640, 24, (.45, .28, .18)); home(c, 1180, 930, .36, t, col=EVE)
        fig(c, DHOL, 420, 1050 - 16 * abs(math.sin(t * 9)), 1.35, 0, 0, rot=3 * math.sin(t * 9), sway=0); fig(c, CLAP, 690, 1040 - 14 * abs(math.sin(t * 9 + 1)), 1.15, 0, 0, sway=0); fig(c, JUMP, 170, 1040 - 60 * abs(math.sin(t * 4.5)), 1.1, 0, 0, sway=0)
    loc(c, "6:field_e", mix(1000, 940, u / d), 600, mix(1.05, 1.12, u / d), go); confetti(c, u + .6, 60)
    word(c, txt("10 फीट!", 220, "#ffffff", "#0f5a30", 21), 960, 260, pop(t, T(57, "10")), -3)


@shot(58)
def f58(c, t, u, d):                                            # the one who mocked it
    a = T(58, "ये")
    loc(c, "6:field_e", 960, 560, mix(1.05, 1.14, u / d), lambda: (home(c, 1420, 900, .36, t, col=EVE), man(c, MUK, 700, 1240, 1.5, t, "happy", Q.belly_n(MUK, t), {"arm_f": {"up": 118, "bend": 22, "shape": "fist"}, "hold_f": lambda q: (q.save(), q.rotate(.12), cell(q, 1.2, back_=True), q.restore())}, say=58, col=EVE)), 0, 5)
    for q in (T(58) + .4, a + .2):
        flash(c, t - q, .45) if t > q else None


@shot(59)
def f59(c, t, u, d):                                            # only one man looks up
    a, b = T(59, "सिर्फ़") - .1, T(59, "आसमान।") - .3
    if t < b:
        def go():
            for i, (f, X) in enumerate(((JUMP, 300), (CLAP, 560), (DHOL, 1420), (SELFIE, 1700))):
                fig(c, f, X, 1030 - 40 * abs(math.sin(t * 5 + i)), 1.2, 0, 0, i > 1, sway=0)
            man(c, BAN, 960, 1230, mix(1.1, 1.5, ez(t, a, a + .8)), t, "warm" if t < a else "worry", Q.rest(t), col=EVE, look=(.3, -.9) if t > a else (.5, 0), head=0 if t < a else -9 * ez(t, a, a + .6))
        loc(c, "6:field_e", 960, 590, mix(1.03, 1.18, ez(t, a, b)), go); dark(c, .30 * ez(t, a, a + 1))
    else:
        w = t - b
        loc(c, "6:field_r", mix(760, 1100, min(1, w / 4)), 330, mix(1.9, 1.7, min(1, w / 4)), None, 0, 0, .95)          # the cloud that is coming
        for q in (.55, .75, 1.75):
            dark(c, .55 * max(0, 1 - abs(w - q) * 9), (.92, .95, 1))
        dark(c, ez(t, VO.span[59][1] + .5, VO.span[59][1] + 1.1))


def sky(c, a, b):
    g = cairo.LinearGradient(0, 0, 0, 1080); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b); c.set_source(g); c.paint()


NOHUD |= {"f59"}
SAV_FIG = QUEUE[1]
