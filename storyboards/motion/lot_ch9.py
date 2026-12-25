# Chapters 9 and 10: who will pay the fare, the closed hand opens, and what is true. Runs inside lottery_full.py.
WARMTH = (.85, .45, .15, .16)


@shot(80)
def i80(c, t, u, d):                                            # the money is locked away
    paper(c, t, ((.05, .16, .10), (.10, .34, .20)))
    a = T(80, "bank")
    paid(c, 960, mix(-120, 260, over(ez(u, 0, .4))), 1.2, "इनाम आया", "tax कटने के बाद")
    k = pop(t, a - .1)
    if k > .03:
        c.save(); c.translate(960, 700); c.scale(k, k); box(c, -300, -190, 600, 420, 24, (.42, .48, .54), INK, 10); box(c, -262, -152, 524, 344, 14, (.54, .60, .66), INK, 6)
        r = 2.4 * ez(t, a, a + .6); c.arc(0, 20, 92, 0, 7); c.set_source_rgb(.80, .66, .28); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        for i in range(4):
            z = r + i * math.pi / 2; c.move_to(0, 20); c.line_to(120 * math.cos(z), 20 + 120 * math.sin(z))
        c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); word(c, txt("BANK", 60, "#ffffff", "#140a06", 7), 0, -125); c.restore()


@shot(80, "और auto")
def i80b(c, t, u, d):
    x = mix(-300, 1150, ez(u, 0, d + .3))
    loc(c, "5:bazaar", mix(900, 1000, u / d), 620, 1.08, lambda: auto(c, x, 1000, 1.08, t, DIN, "happy", v=1))
    cap_card(c, "कुछ हफ़्ते बाद", u, d, 960, 170, 96)


@shot(81)
def i81(c, t, u, d):                                            # why would you need it?
    o = lv(t)
    def go():
        auto(c, 1500, 1010, 1.15, t)
        man(c, DIN, 1330, 1200, 1.24, t, "worry", Q.rest_n(t), Q.give_f(t, .2), col=SUN, flip=True, look=(.6, .1))
        fig(c, SELFIE, 520, 1170 - 8 * o, 1.85, t, 1, rot=2 * o * math.sin(t * 8), flip=False)
    loc(c, "5:bazaar", 960, 560, mix(1.03, 1.12, u / d), go, 0, 3)
    word(c, txt("किराया?!", 150, "#ffffff", "#7a1010", 15), 900, 170, pop(t, T(81, "किराया")), -4)
    if t > T(81, "करोड़पति"):
        chip(c, "आप तो करोड़पति हो!", 900, 340, pop(t, T(81, "करोड़पति")), GOLD, 80, "#ffffff", 2)


@shot(82)
def i82(c, t, u, d):                                            # one, two, three walk away
    A = (T(82, "पहली"), T(82, "दूसरी"), T(82, "तीसरी"))
    def go():
        auto(c, 640, 1000, 1.12, t, DIN, "sad", sweat=0)
        for i, (a, f) in enumerate(zip(A, (QUEUE[2], QUEUE[1], QUEUE[4]))):
            if t > a:
                q = (t - a) * 520; carry(c, f, 640 + q, 1010, 1.15, t, i, 8)
    loc(c, "5:bazaar", mix(900, 1000, u / d), 620, mix(1.06, 1.12, u / d), go)
    for i, a in enumerate(A):
        k = pop(t, a + .1)
        if k > .03:
            chip(c, f"सवारी {i + 1}: ₹0", 560 + 420 * i, 170, k, RED, 76, "#ffffff", -3 + 3 * i)


@shot(82, "शाम को")
def i82b(c, t, u, d):
    loc(c, "5:bazaar", 960, 560, 1.25, None, 0, 12, .55)
    a = T(82, "कमाई,")
    page(c, 960, 570, mix(1.04, 1.15, u / d), (("पहली सवारी", "₹0", 0), ("दूसरी सवारी", "₹0", 0), ("तीसरी सवारी", "₹0", 0), ("आज की कमाई", "₹0", a - .1)), t, -2 + math.sin(t * .8))


@shot(83)
def i83(c, t, u, d):                                            # a stand of his own
    a = T(83, "lottery")
    if t < a - .1:
        loc(c, "5:bazaar", mix(960, 1040, u / d), 620, 1.12, lambda: auto(c, mix(700, 1750, ez(u, .5, 2.0)), 1000, 1.08, t, SETH if False else DIN, "calm", v=ez(u, .3, .8))) if False else loc(c, "5:bazaar", 960, 560, 1.08, lambda: (auto(c, 1380, 1000, 1.12, t), man(c, DIN, 560, 1210, 1.3, t, "warm", Q.rest_n(t), Q.hold_f(t, 960, 160, lambda q: (q.save(), q.translate(20, -20), coin(q, 0, -20, 34, "•"), q.restore())), col=SUN)), 0, 3)
        chip(c, "auto अब भाई का", 960, 190, pop(t, T(83, "भाई")), BLUE, 92, "#ffffff", -2)
    else:
        b = T(83, "फिर")
        def go():
            kiosk(c, 1420, 990, 1.35, t, lambda: act(c, DIN, 0, 60, .80, t, SUN, **{**MOOD["warm"], **Q.rest(t), "legs": False, "flip": True}))
            for i in range(9):
                q = ez(t, b - .2 + .07 * i, b + .5 + .07 * i); fig(c, QUEUE[(i * 5) % 6], mix(-300 - 140 * i, 980 - 128 * i, q), 1000 + 8 * (i % 2), 1.14, t, i)
        loc(c, "5:bazaar", mix(1150, 960, ez(t, b - .3, b + .7)), 610, mix(1.35, 1.04, ez(t, b - .3, b + .7)), go)
        if t > T(83, "वही"):
            stamp(c, "वही LINE!", 560, 200, t - T(83, "वही"), -5, RED, 130)


@shot(84)
def i84_(c, t, u, d):                                           # the line has turned round
    a = T(84, "दे")
    def go():
        kiosk(c, 1420, 990, 1.35, t, lambda: act(c, DIN, 0, 60, .80, t, SUN, **{**MOOD["happy"], **Q.rest(t), "legs": False, "flip": True, "mouth": {"open": .35, "wide": 1.1, "smile": 1}}))
        line_up(c, t, 9, 980, -128, 1000, 1.14, False, 0, None, 5)
    loc(c, "5:bazaar", 980, 610, mix(1.05, 1.14, u / d), go)
    if t > a - .1:
        money(c, (300, 620), (1330, 600), t - a + .1, 18, arc=300, r=32); word(c, txt("अब line दे रही है!", 150, "#6be08a", "#0a2010", 16), 960, 180, pop(t, a))


def evening_stand(c, t, extra=None, din="calm", say=None, bx=700):
    kiosk(c, 1420, 990, 1.35, t, lambda: act(c, DIN, 0, 60, .80, t, WARMTH, say=say, **{**MOOD[din], **Q.rest(t), "legs": False, "flip": True, "sweat": 0}))
    if extra:
        extra()
    light(c, GLOW, 1420, 420, 4.2, .55)


@shot(85)
def i85_(c, t, u, d):                                           # the last one in the line
    a = T(85, "वही")
    q = ez(t, a - .5, a + .4)
    def go():
        evening_stand(c, t, lambda: (line_up(c, t, 3, 1010, -128, 1000, 1.12, False, 0, WARMTH), fig(c, BABA[1], 480, 1002, 1.10, t, 2)))
    loc(c, "5:bazaar", mix(1120, 560, q), mix(610, 660, q), mix(1.15, 1.75, q), go, 0, 0, .78)
    c.set_source_rgba(.9, .35, .05, .16); c.paint()
    chip(c, "मुट्ठी अब भी बंद", 1400, 210, pop(t, T(85, "मुट्ठी")), RED, 92, "#ffffff", 3)


@shot(86)
def i86_(c, t, u, d):
    def go():
        kiosk(c, 1390, 1250, 2.2, t, lambda: act(c, DIN, 0, 40, .84, t, WARMTH, say=86, **{**MOOD["warm"], **Q.rest(t), "legs": False, "flip": True}))
        fig(c, BABA[1], 480, 1290, 1.95, t, 2)
    loc(c, "5:bazaar", 960, 560, mix(1.03, 1.10, u / d), go, 0, 4, .78); c.set_source_rgba(.9, .35, .05, .14); c.paint()


@shot(87)
def i87_(c, t, u, d):                                           # the hand opens
    a, b = T(87, "खोली") - .15, T(87, "20")
    z = mix(1.0, 1.18, u / d)
    sky(c, (.12, .07, .06), (.42, .20, .10))
    light(c, GLOW, 960, 560, 11, .25 + .45 * ez(t, a, a + .8))
    c.save(); c.translate(960, 560); c.scale(z, z); c.translate(-960, -560)
    if t < a:
        fig(c, BABA[1], 640, 1640, 3.4, t, 2)
    else:
        fig(c, BABA2[1], 420, 1500, 3.4, t, 2)
    c.restore(); flash(c, t - a, .35) if t > a else None
    if t > b - .1:
        word(c, txt("₹20", 300, "#ffe27a", "#7a1010", 24), 1380, 250, pop(t, b - .1))


@shot(88)
def i88_(c, t, u, d):                                           # the fare of that day
    loc(c, "5:bazaar", 960, 560, mix(1.05, 1.15, u / d), lambda: talk_fig(c, BABA2, 88, 700, 1400, 2.6, t, 2), 0, 7, .78); c.set_source_rgba(.9, .35, .05, .14); c.paint()
    k = pop(t, T(88, "किराया"))
    if k > .03:
        page(c, 1500, 330, .52 * k, (("एक सवारी", "₹20 बाक़ी", 0),), t, 5)


@shot(89)
def i89_(c, t, u, d):
    loc(c, "5:bazaar", 960, 540, mix(1.1, 1.22, u / d), lambda: man(c, DIN, 960, 1330, 1.75, t, "cry", Q.rest(t), say=89, col=WARMTH, flip=True, smile=-.2, lid=.12), 0, 8, .75)


@shot(90)
def i90_(c, t, u, d):                                           # luck, and work
    a = T(90, "ये...")
    z = mix(1.06, 1.24, ez(u, 0, d))
    loc(c, "5:bazaar", 960, 560, z, lambda: (light(c, GLOW, 900, 700, 6, .3), talk_fig(c, BABA2, 90, 640, 1400, 2.6, t, 2)), 0, 8, .72); c.set_source_rgba(.9, .35, .05, .16); c.paint()
    k = pop(t, T(90, "क़िस्मत")); chip(c, "₹25 करोड़ = क़िस्मत", 1370, 230, k, (.30, .32, .38), 84)
    if t > T(90, "मेहनत") - .1:
        word(c, txt("₹20 = मेहनत", 150, "#ffe27a", "#7a1010", 16), 1330, 430, pop(t, T(90, "मेहनत") - .1))


@shot(91)
def i91_(c, t, u, d):                                           # one of hundreds
    a = T(91, "सिर्फ़")
    q = ez(t, a - .2, a + .8)
    def go():
        for r, (y, k, n, dx) in enumerate(((700, .62, 17, 118), (800, .82, 13, 156))):
            line_up(c, t, n, -120 + 40 * r, dx, y, k, False, r, (.03, .03, .09, mix(.35, .86, q)))
        light(c, GLOW, 960, 720, 5.5, .7 * q); fig(c, BABA2[1], 940, 985, 1.15, t, 2)
        line_up(c, t, 5, -60, 190, 1010, 1.1, False, 3, (.03, .03, .09, mix(.35, .86, q)), skip=(4,)); line_up(c, t, 4, 1330, 190, 1010, 1.1, False, 1, (.03, .03, .09, mix(.35, .86, q)))
    loc(c, "5:mela", 960, mix(580, 640, q), mix(1.03, 1.32, q), go, 0, 0, mix(1, 1, q)); dark(c, .22 * q)
    if t > T(91, "लौटाने") - .05:
        word(c, txt("लौटाने आया था", 170, "#ffe27a", "#140a06", 17), 960, 190, pop(t, T(91, "लौटाने")))


@shot(92)
def i92_(c, t, u, d):                                           # the line is struck out
    loc(c, "5:bazaar", 960, 560, 1.25, None, 0, 12, .5)
    page(c, 960, 570, mix(1.05, 1.2, u / d), (("Petrol", "₹200", 0), ("टायर में हवा", "₹5", 0), ("सवारी, station", "+₹60", 0), ("एक सवारी", "₹20 बाक़ी", 0)), t, -2 + math.sin(t * .8), (3, T(92, "काट") - .15))
    if t > T(92, "काट") + .5:
        light(c, GLOW, 960, 560, 7, .3)


@shot(93)
def i93_(c, t, u, d):                                           # are we rich now?
    def go():
        talk_fig(c, SITC, 93, 760, 1060, 1.6, t, 1); act(c, SUM, 340, 1220, 1.2, t, EVE, (.5, .2), (6, -5), smile=.9, legs=False, **{**Q.chest_n(SUM, t), **Q.rest_f(t)})
        man(c, DIN, 1450, 1210, 1.3, t, "warm", Q.rest(t), col=EVE, flip=True, look=(.6, .35))
    loc(c, "5:kitchen", 960, 560, mix(1.03, 1.10, u / d), go, 0, 3)
    chip(c, "अमीर?", 960, 190, pop(t, T(93, "अमीर")), GOLD, 100, "#ffffff", -3)


@shot(94)
def i94_(c, t, u, d):                                           # he is home
    a = T(94, "आज...")
    if t < a + .55:
        loc(c, "5:kitchen", 960, 540, mix(1.08, 1.18, u / d), lambda: man(c, DIN, 1000, 1310, 1.65, t, "warm", Q.rest_n(t), Q.hold_f(t, 940, 150, lambda q: (q.save(), q.rotate(.12), cell(q, 1.2, back_=t > a), q.restore())), say=94, col=EVE, flip=True, look=(.5, .3)), 0, 6)
        if t > a:
            chip(c, "Phone OFF", 480, 240, pop(t, a), (.10, .07, .06), 92, "#ffe9b0", -4)
    else:
        def go():
            window_boy(c, t, cake=False, pair=SITC, k=.62); light(c, GLOW, 1050, 640, 3.4, .5)
        loc(c, "5:lane_n", mix(900, 960, ez(t, a + .55, a + 2.5)), 560, mix(1.7, 1.12, ez(t, a + .55, a + 3.6)), go)
        dark(c, ez(t, VO.span[94][1] + .7, VO.span[94][1] + 1.3))


# ---------- 10. what is true
@shot(95, None, -.7)
def j95(c, t, u, d):
    paper(c, t, ((.08, .09, .14), (.16, .19, .30)))
    word(c, txt("असली कहानी", 190, "#ffe27a", "#140a06", 17), 960, 230, pop(t, T(95) - .5))
    chip(c, "September 2022", 600, 480, pop(t, T(95, "September")), RED, 100, "#ffffff", -3); chip(c, "Kerala", 1370, 480, pop(t, T(95, "Kerala।")), BLUE, 110, "#ffffff", 3)
    if t > T(95, "auto") - .1:
        auto(c, mix(-400, 640, ez(t, T(95, "auto") - .1, T(95, "auto") + 1.0)), 960, .78, t, v=1 - ez(t, T(95, "auto") + .5, T(95, "auto") + 1.1))
    word(c, txt("₹25 करोड़", 170, "#6be08a", "#0a2010", 16), 1400, 760, pop(t, T(95, "25")))


FACTS = (("Tax कटा", "Tax"), ("घर छोड़कर छुपना", "घर"), ("मुँह ढककर निकलना", "मुँह"), ("सवारियों ने किराया नहीं दिया", "सवारियों"), ("अपनी lottery की दुकान", "अपनी"))


@shot(96)
def j96(c, t, u, d):                                            # printed in the papers
    paper(c, t, ((.08, .09, .14), (.16, .19, .30)))
    for i, (s, w) in enumerate(FACTS):
        k = pop(t, T(96, w)); y = 170 + 165 * i
        if k > .03:
            c.save(); c.translate(960, y); c.scale(k, k); box(c, -640, -62, 1280, 124, 18, (.96, .94, .86), INK, 6); word(c, txt(s, 74, "#1b2a5a", "#ffffff", 0), -30, 0)
            c.move_to(530, 0); c.line_to(560, 30); c.line_to(610, -34); c.set_source_rgb(.10, .60, .28); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
    if t > T(96, "ख़बरों"):
        stamp(c, "ख़बरों में दर्ज", 1480, 860, t - T(96, "ख़बरों"), -7, RED, 110)


@shot(97)
def j97(c, t, u, d):                                            # only a shadow: the real man is not drawn
    paper(c, t, ((.20, .26, .42), (.34, .42, .62)))
    act(c, DIN, 470, 1230, 1.35, t, (.02, .02, .05, .96), **{**Q.rest(t), "legs": False})
    word(c, txt("काश...", 210, "#ffe27a", "#140a06", 18), 1260, 330, pop(t, T(97, "काश"))); word(c, txt("पहला इनाम न मिला होता", 96, "#ffffff", "#140a06", 12), 1240, 560, pop(t, T(97, "पहला")))


@shot(98)
def j98(c, t, u, d):
    def go():
        for i, (w, x, f) in enumerate(((SUM, 560, 0), (DIN, 830, 0), (MUK, 1560, 1))):
            man(c, w, x, 1030, .58, t + i, "warm", Q.rest(t + i), col=SUN, legs=True, flip=bool(f))
        fig(c, POT[1], 1040, 1030, .72, t, 1); fig(c, BABA2[1], 1190, 1030, .98, t, 2); fig(c, DIARY, 300, 1010, .8, 0, 0, sway=0)
    loc(c, "5:lane", 960, 600, mix(1.02, 1.08, u / d), go)
    stamp(c, "ये हमारी कल्पना", 960, 180, t - T(98, "कल्पना"), -3, RED, 130)


@shot(99)
def j99(c, t, u, d):                                            # one in millions
    a, b = T(99, "पहला"), T(99, "Lottery")
    dots(c, t, u, mix(1.0, 2.6, ez(t, a - .2, a + 1.0))); dark(c, .35 + .3 * ez(t, b - .2, b))
    if t < b - .1:
        word(c, txt("लाखों ticket" if t < a else "इनाम सिर्फ़ 1", 190, "#ffffff", "#140a06", 18), 960, 230, pop(t, T(99, "लाखों") if t < a else a))
    else:
        word(c, txt("Lottery", 190, "#ffffff", "#140a06", 18), 960, 330, pop(t, b)); stamp(c, "कमाई का रास्ता नहीं", 960, 640, t - T(99, "नहीं"), -4, RED, 150)


@shot(100)
def j100(c, t, u, d):
    loc(c, "5:lane", 960, 560, 1.12, lambda: man(c, GOLU, 440, 1220, 1.35, t, "happy", Q.rest_n(t), Q.give_f(t, .3, 14), col=SUN, smile=.8), 0, 5, .9)
    word(c, txt("₹25 करोड़ निकले तो नाम...", 104, "#ffffff", "#140a06", 13), 1200, 190, pop(t, T(100, "इतना")))
    for s, y, w, col in (("बताऊँगा", 400, "बताओगे,", GREEN), ("छुपाऊँगा", 600, "छुपाओगे?", RED)):
        chip(c, s, 1250, y, pop(t, T(100, w)) * (1 + .03 * math.sin(t * 6 + y)), col, 140)
    chip(c, "Comment में लिखिए", 1250, 800, pop(t, T(100, "Comment")), BLUE, 80)


@shot(101)
def j101(c, t, u, d):                                           # and give back your twenty rupees
    loc(c, "5:bazaar", 960, 560, mix(1.05, 1.16, u / d), lambda: (light(c, GLOW, 1100, 700, 6, .35), fig(c, BABA2[0] if False else BABA2[1], 640, 1400, 2.6, t, 2)), 0, 6, .85); c.set_source_rgba(.9, .35, .05, .12); c.paint()
    word(c, txt("₹20", 230, "#ffe27a", "#7a1010", 20), 1450, 260, pop(t, T(101, "20"))); chip(c, "आज ही लौटा दीजिए", 1400, 480, pop(t, T(101, "आज")), GREEN, 88, "#ffffff", 3)


@shot(None)
def j99e(c, t, u, d):                                           # end screen
    paper(c, t, ((.13, .07, .06), (.34, .17, .09)))
    word(c, txt("अगली कहानी भी सच्ची है", 100, "#ffe27a", "#140a06", 13), 960, 130, pop(u, .1))
    for x in (500, 1420):
        box(c, x - 330, 270, 660, 372, 16, (.10, .06, .05), (.95, .78, .35), 6)
    word(c, txt("Kissa Files", 84, "#ffffff", "#140a06", 10), 960, 760, pop(u, .3)); word(c, txt("सच्ची कहानियाँ, चलती तस्वीरें", 52, "#ffd9a0", "#140a06", 7), 960, 850, pop(u, .5))


SHOTS[-1] = (VO.span[101][1] + .5, j99e)

for a_ in (("whoosh-slow-medium", 80, None, -.4, .6), ("notification-success-clear", 80, "पैसे", 0, .8), ("lock_01", 80, "बंद", 0, .9), ("sfx100v2_loop_highway", 80, "और auto", 0, .4, 0, 2.2), ("notification-failure-knock", 81, "किराया", 0, .7), ("digital-denied", 82, None, .1, .6), ("digital-denied", 82, "दूसरी", 0, .6), ("digital-denied", 82, "तीसरी", 0, .6),
           ("Pen Writing 1", 82, "कमाई,", -.1, .9, 0, .8), ("bass-sub-drop-medium", 82, "0", 0, .7), ("keys_01", 83, "भाई", 0, .7), ("props-shop-bell", 83, "lottery", 0, .7), ("footstep_concrete_001", 83, "फिर", 0, .6), ("boom-hit-medium", 83, "वही", 0, .8), ("money-coins-pour", 84, "दे", 0, .9, 0, 2.2), ("sting-warm-short", 84, "दे", .1, .6),
           ("bass-sub-drop-long", 85, "वही", -.1, .8), ("shimmer-long-soft", 87, "खोली", -.1, .9), ("money-coin-drop", 87, "20", 0, .7), ("props-page-turn", 88, "किराया", 0, .6), ("shimmer-long-bright", 90, "मेहनत", 0, .5), ("shimmer-medium-soft", 91, "सिर्फ़", 0, .5), ("props-page-turn", 92, None, .1, .6), ("Pen Writing 3", 92, "काट", -.15, 1.0, 0, .8), ("shimmer-long-soft", 92, "दी।", 0, .7),
           ("digital-power-down", 94, "आज...", 0, .5), ("sting-warm-long", 94, "घर", 0, .6), ("cinematic-drum-big", 95, None, -.5, .8), ("data-number-land", 95, "September", 0, .6), ("data-number-land", 95, "Kerala।", 0, .6), ("money-register", 95, "25", 0, .6)) + tuple(("pop-medium-in", 96, w, 0, .8) for _, w in FACTS) + (("cinematic-slam-big", 96, "ख़बरों", 0, .7),
           ("shimmer-medium-soft", 97, "काश", 0, .5), ("cinematic-slam-big", 98, "कल्पना", 0, .6), ("data-number-land", 99, "लाखों", 0, .7), ("bass-sub-drop-medium", 99, "पहला", 0, .7), ("cinematic-slam-big", 99, "नहीं", 0, .9), ("pop-medium-in", 100, "बताओगे,", 0, .8), ("pop-medium-in", 100, "छुपाओगे?", 0, .8), ("money-coin-drop", 101, "20", 0, .8), ("sting-warm-long", 101, "आज", 0, .6)):
    fx(*a_)


def mix_film(out):
    m = score.Score(END + 1)
    E_ = lambda n: VO.span[n][1]
    m.playful(.05, T(2) - .3, .17); m.mute(T(2) - .15, T(2)); m.hit(T(2), 1.5); m.mystery(T(2) + .4, T(3, "300") - .1); m.hit(T(3, "300"), 1.3); m.chase(T(4), T(5) - .2, .16, 1.0); m.sneak(T(5), T(5, "एक") - .2, .26); m.mute(T(5, "एक") - .2, T(5, "एक")); m.hit(T(5, "एक"), 1.4); m.mystery(T(6) - .1, T(8) - .4); m.sad(T(8) - .1, E_(8) + .3); m.chase(T(9) - 2.45, T(9) - .3, .17, 1.0)
    m.playful(T(9), T(13) - .4, .24); m.sad(T(13) - .2, T(14) - .2); m.playful(T(14), T(16) - .3, .30); m.sneak(T(16), T(18) - .2, .28); m.mystery(T(18), T(18, "टूटी") - .1); m.hit(T(18, "टूटी"), 1.1); m.chase(T(18, "और 50"), E_(18) + .4, .18, .9)
    m.sneak(T(19), T(20) - .2, .30); m.mystery(T(20) - .1, T(23) - .4); m.mute(T(23) - .4, T(24)); m.hit(T(24), 1.6); m.playful(T(24) + .3, T(25) - .4, .15); m.mystery(T(25), T(26) - .3); m.playful(T(26), T(28) - .6, .28)
    m.playful(T(28) - .4, T(31) - .3, .18); m.sad(T(31), T(32) - .1); m.playful(T(32), T(33) - .4, .24); m.mystery(T(33) - .2, T(34) - .8); m.hit(T(33, "छिनने"), 1.3)
    m.playful(T(34) - .4, T(38) - .2, .28); m.sneak(T(38), T(40) - .4, .24); m.hit(T(40, "क़रीब"), 1.2); m.mystery(T(41) - .2, T(42, "35") - .1); m.mute(T(42, "35") - .15, T(42, "35")); m.hit(T(42, "35"), .9); m.sad(T(42, "इनाम"), T(43) - .2); m.mystery(T(43), T(44) - .6)
    m.sneak(T(44) - .2, T(45) - .3, .24); m.sad(T(45), T(47) - .2); m.playful(T(47), T(48) - .3, .24); m.sad(T(48), T(49) - .4); m.chase(T(49), T(49, "और") - .2, .19, 1.0); m.mute(T(49, "और") - .1, T(49, "0")); m.hit(T(49, "0"), 1.5); m.mystery(T(50) - .2, T(51) - .4); m.chase(T(51), E_(51) + .2, .16, 1.1); m.sad(T(52), T(53) - .3); m.sneak(T(53), T(54) - .7, .36)
    m.mystery(T(54) - .3, T(55, "खिड़की") - .1); m.hit(T(55, "वही"), 1.5); m.mystery(T(56) - .1, T(57) - .2); m.sneak(T(57), T(58) - .4, .26); m.chase(T(58), T(58, "जाल") - .2, .20, .8); m.mute(T(58, "जाल") - .2, T(58, "जाल")); m.hit(T(58, "जाल"), 1.4); m.sneak(T(59), T(63) - .3, .21); m.mute(T(63) - .2, T(64) - .3); m.mystery(T(64) - .2, T(65) - .1); m.sneak(T(65), T(66) - .2, .26); m.chase(T(66), T(66, "पूरी") - .15, .15, 1.2); m.mute(T(66, "पूरी") - .15, T(66, "पूरी")); m.hit(T(66, "पूरी"), 1.7)
    m.sad(T(67) - .3, T(68) - .3); m.sneak(T(68), T(69) - .9, .23)
    m.sad(T(69) - .5, T(72) - .5); m.sneak(T(72) - .2, T(74) - .2, .20); m.mute(T(74) - .1, T(75) - .1); m.hit(T(75), 1.2); m.chase(T(75), E_(75) + .3, .14, 1.2); m.playful(T(76), T(78) - .5, .19); m.playful(T(78) - .2, T(79) - .3, .16); m.sad(T(79) - .1, T(79, "वादा...") - .1); m.hit(T(79, "पूरा"), .9); m.playful(T(79, "पूरा") + .4, T(80) - .8, .26)
    m.playful(T(80) - .5, T(82, "शाम") - .2, .22); m.sad(T(82, "शाम"), T(83) - .3); m.playful(T(83), T(85) - .7, .19); m.mystery(T(85) - .4, T(87) - .5); m.mute(T(87) - .4, T(87, "खोली")); m.sad(T(87, "खोली") + .1, T(91) - .2); m.sad(T(91), T(93) - .8); m.playful(T(93) - .5, T(94, "आज...") - .2, .34); m.sad(T(94, "आज..."), E_(94) + 1.2)
    m.mystery(T(95) - .6, T(96) - .3); m.sneak(T(96), T(97) - .3, .24); m.sad(T(97), T(98) - .3); m.playful(T(98), T(99) - .2, .28); m.sneak(T(99), T(100) - .4, .26); m.playful(T(100) - .3, END - .6, .22)
    sound_mix(out, VO.y, FX, np.tanh(2.6 * m.done()) * .60, END, .52, 2.6)
