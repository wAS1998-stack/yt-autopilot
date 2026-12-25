# Chapters 1 and 2 of the scammer story: the call, and a week before. Runs inside scammer_full.py.
@shot(None)
def a1(c, t, u, d):                                             # 16,000 or jail
    j = 10 * VO.loud(t)
    c.save(); c.translate(j * math.sin(t * 60) * .6, 0)
    two(c, t, u / d, lambda: man(c, GOLU, 930 + 3 * TREM(t), 1180, 1.25, t, "fear", ph(GOLU, t), Q.rest_f(t)), lambda: man(c, PIN, 1000, 1180, 1.25, t, "angry", ph(PIN, t), Q.finger_f(t, lv(t)), say=1, col=COLD, flip=True))
    c.restore()
    tag(c, "₹16,000", 1440, 170, pop(t, T(1) + .1) * (1 + .03 * math.sin(t * 8)))
    stamp(c, "जेल!", 480, 190, t - T(1, "जेल"), -8, RED, 170)


@shot(2)
def a2(c, t, u, d):                                             # he shakes
    loc(c, "g_room", 960, 560, mix(1.05, 1.18, u / d), lambda: man(c, GOLU, 900 + 3 * TREM(t), 1330, 1.7, t, "fear", ph(GOLU, t), Q.rest_f(t * 2)), 0, 5)


@shot(2, "ठग को")
def a2b(c, t, u, d):                                            # the caller is sure of himself
    loc(c, "p_room", 960, 540, mix(1.02, 1.14, u / d), lambda: man(c, PIN, 860, 1330, 1.7, t, "sly", ph(PIN, t), Q.fist_f(t, .25), col=COLD, head=-5), 0, 4)
    chip(c, "नकली अफ़सर", 1500, 210, pop(t, T(2, "पूरा")), RED, 84, "#ffffff", 4)


@shot(3)
def a3(c, t, u, d):                                             # and then the wink
    e = VO.span[3][1] - .05
    w = ez(t, e, e + .12) * (1 - ez(t, e + .75, e + .9))
    def go():
        if t < e:
            man(c, GOLU, 900 + 3 * TREM(t), 1330, 1.7, t, "fear", ph(GOLU, t), Q.rest_f(t), say=3)
        else:
            man(c, GOLU, 900, 1330, 1.7, t, "sly", Q.near(GOLU, Q.phone_arm(GOLU, t), Q.chest_n(GOLU, t), ez(t, e, e + .24)), Q.rest_f(t), head=7, lid=.9 * w, look=(.1, 0), hold_n=lambda q: (q.save(), q.translate(6, -20), q.rotate(.3), cell(q, 1.15, back_=True), q.restore()))
    loc(c, "g_room", 960, 560, 1.18 + .12 * ez(t, e, e + .3), go, 0, 5)


@shot(4, None, -.7)
def a4(c, t, u, d):                                             # three days later, someone sobs in the dark
    q = T(4, "phone")
    s = abs(math.sin(t * 5))
    loc(c, "p_room", 960, 560, mix(1.3, 1.1, u / d), lambda: act(c, PIN, 960, 1210 + 12 * s, 1.35, t, (.01, .02, .05, .97), (0, .5), lid=1, legs=False, **{**ph(PIN, t), **Q.rest_f(t), "head": 14 + 5 * s, "lean": 5}), 0, 5, .62)
    if t < q:
        word(c, txt("3 दिन बाद", 190, "#ffe27a", "#140a06", 16), 960, 400, pop(t, T(4, "तीन") - .05))
    else:
        word(c, txt("???", 260, "#ffffff", "#7a1010", 18), 1480, 340, pop(t, T(4, "कौन")))


@shot(5)
def a5(c, t, u, d):                                             # it is the thief
    s = abs(math.sin(t * 6))
    loc(c, "p_room", 960, 540, mix(1.02, 1.12, u / d), lambda: man(c, PIN, 900, 1330 + 8 * s, 1.7, t, "cry", ph(PIN, t), Q.give_f(t, lv(t)), say=5, col=COLD, sweat=2, head=5 * math.sin(t * 6)), 0, 4)
    flash(c, u)


@shot(6)
def a6(c, t, u, d):                                             # the money went the other way
    a, b, e = T(6, "जो"), T(6, "वो"), T(6, "10,480")
    s = abs(math.sin(t * 6))
    two(c, t, u / d, lambda: man(c, GOLU, 930, 1180, 1.12, t, "happy", Q.mixp(Q.rest(t), Q.cheer(t), ez(t, b - .05, b + .22)), head=4 * math.sin(t * 3)), lambda: man(c, PIN, 1000, 1180 + 6 * s, 1.12, t, "cry", Q.head_both(PIN, t), col=COLD, flip=True, head=6))
    if t < a:
        stamp(c, "ठग!", 1440, 260, t - T(6), -8, RED, 210)
    elif t < b:
        tag(c, "चाहिए था ₹16,000", 1440, 150, pop(t, T(6, "16,000")))
    else:
        money(c, (1440, 760), (560, 760), t - b)
        v = 10480 * ez(t, e, e + 1.0)
        word(c, txt(f"+₹{int(v):,}", 130, "#6be08a", "#0a2010", 13), 480, 130, pop(t, e)); word(c, txt(f"−₹{int(v):,}", 130, "#ff6a5c", "#2a0505", 13), 1440, 130, pop(t, e))


@shot(7)
def a7(c, t, u, d):                                             # not police, not a hacker
    a = T(7, "मोहल्ले")
    def go():
        for i, (f, x) in enumerate(((LAUGH1, 300), (LAUGH2, 560), (LAUGH2, 1500), (CLAP, 1740))):
            if t > a - .1:
                fig(c, f, x, 1010, 1.1 * pop(t, a - .1 + .1 * i), t * 1.6, i, flip=x > 960)
        s = math.sin(t * 3.2)
        man(c, GOLU, 1000 + 40 * math.sin(t * 1.2), 1020 - 12 * abs(s), .66, t, "happy", Q.mixp({**Q.rest_n(t), **Q.point_f(t, .5 + .5 * s, 84)}, Q.cheer(t), .5 - .5 * math.cos(math.pi * min(1, max(0, 2.6 * abs(((t - a) / 2.6) % 1 - .5) * 2 - .8)))) , col=DAY, legs=True, mouth={"open": .4 + .4 * abs(s), "wide": 1, "smile": .6})
    loc(c, "street", mix(900, 1010, u / d), 640, mix(1.06, 1.2, u / d), go)
    if t < a:
        for s, x, q in (("Police", 500, "police"), ("Hacker", 1440, "hacker")):
            k = pop(t, T(7, q)); chip(c, s, x, 250, k, (.10, .33, .62), 96)
            if k > .5:
                c.move_to(x - 210, 330); c.line_to(x + 210, 170); c.set_source_rgb(.86, .1, .1); c.set_line_width(22); c.stroke()
    else:
        chip(c, "Golu  •  नुक्कड़ नाटक", 470, 300, pop(t, T(7, "नुक्कड़")), (.10, .33, .62), 80, "#ffffff", -2)


@shot(8)
def a8(c, t, u, d):                                             # acting does not run a house
    def go():
        man(c, GOLU, 370, 1190, 1.25, t, "sad", Q.rest(t), col=DAY, tears=0, head=7)
        man(c, MUK, 1510, 1200, 1.32, t, "sly", Q.belly_n(MUK, t), Q.give_f(t, lv(t)), say=8, col=DAY, flip=True, lean=3)
    loc(c, "street", 960, 560, mix(1.05, 1.14, u / d), go, 0, 5)


@shot(9)
def a9(c, t, u, d):                                             # the letter
    loc(c, "g_room", mix(960, 1010, u / d), 560, mix(1.05, 1.2, u / d), lambda: man(c, GOLU, 780, 1200, 1.3, t, "calm", Q.rest_n(t), Q.hold_f(t, 960, 190, sheet(.36, 0, 4)), look=(.8, .3), head=5), 0, 3)


@shot(9, "और उस पर")
def a9b(c, t, u, d):
    loc(c, "g_room", 960, 540, 1.1, None, 0, 9, .5)
    k = mix(1.0, 1.55, ez(t, T(9, "number") - .3, T(9, "number") + .5))
    case_letter(c, 960, 540 + 210 * (k - 1), k, ez(t, T(9, "number"), T(9, "number") + .6), -2 + math.sin(t))


@shot(10)
def a10(c, t, u, d):                                            # Master ji's cold stove
    loc(c, "m_home", mix(930, 1000, u / d), 560, mix(1.03, 1.16, u / d), lambda: man(c, MAS, 830, 1180, 1.25, t, "sad", Q.rest_n(t), Q.hold_f(t, 940, 235, sheet(.36, 1, 3)), col=GREY, head=8, look=(.6, .6)), 0, 3)
    chip(c, "मास्टर जी", 470, 210, pop(t, T(10, "मास्टर")), (.10, .33, .62), 84, "#ffffff", -3)
    tag(c, "फ़ीस ₹16,000", 1470, 230, pop(t, T(10, "फ़ीस")))


@shot(10, "यही ठग")
def a10b(c, t, u, d):                                           # the same number, then the name of the film
    e = VO.span[10][1]
    paper(c, t, ((.07, .03, .04), (.24, .07, .08)))
    for x, r in ((520, -4), (1400, 4)):
        case_letter(c, x, 560, .95 * pop(u, .02 if x < 900 else .18), 1, r)
    if t > e - .1:
        stamp(c, "एक ही ठग!", 960, 560, t - e + .1, -6, RED, 190)
    dark(c, ez(t, e + .9, e + 1.1))


@shot(11, None, -2.35)
def a11t(c, t, u, d):                                           # title
    paper(c, t, ((.20, .05, .04), (.45, .12, .07)))
    q = u / d
    act(c, GOLU, mix(300, 360, q), 1230, 1.25, t, WARM_, **{**MOOD["sly"], **Q.rest(t), "legs": False}); act(c, PIN, mix(1640, 1570, q), 1230, 1.25, t, COLD, **{**MOOD["cry"], **Q.rest(t), "legs": False, "flip": True})
    word(c, txt("ठग को किसने ठगा?", 176, "#ffe27a", "#140a06", 17), 960, 400, pop(u, .05)); word(c, txt("सच्ची घटना से प्रेरित", 70, "#ffffff", "#140a06", 9), 960, 570, pop(u, .5))


# ---------- a week before
@shot(11)
def b11(c, t, u, d):
    def go():
        man(c, MAS, 1010, 1040, .63, t, "calm", Q.rest_n(t), Q.hold_f(t, 930, 200, lambda q: (q.save(), q.rotate(-.12), box(q, -70, -100, 140, 170, 6, (.55, .20, .16), INK, 5), q.restore())), col=(.6, .45, .25, .08), legs=True, look=(.6, .5), head=5, smile=.3)
    loc(c, "m_home", mix(900, 980, u / d), 600, mix(1.04, 1.14, u / d), go)
    cap_card(c, "एक हफ़्ता पहले", u, d, 470, 190, 96)


@shot(11, "यही number")
def b11b(c, t, u, d):
    loc(c, "m_home", 960, 560, 1.3, None, 0, 12, .55)
    bigphone(c, 960 + 7 * math.sin(t * 52), 540, 1.12 * pop(u, 0), lambda: ringing(c, t, "Unknown Number", "98••• ••471"), 2 * math.sin(t * 41))
    if t > T(11, "number") + .05:
        c.save(); c.translate(960, 590); c.scale(1, .30); c.arc(0, 0, 230, -1.2, -1.2 + 6.6 * ez(t, T(11, "number") + .05, T(11, "number") + .5)); c.restore(); c.set_source_rgb(.95, .15, .12); c.set_line_width(12); c.stroke()


@shot(12)
def b12(c, t, u, d):                                            # the same words, on an old man
    j = 7 * VO.loud(t)
    c.save(); c.translate(j * math.sin(t * 60) * .6, 0)
    two(c, t, u / d, lambda: man(c, MAS, 930 + 2 * TREM(t), 1180, 1.2, t, "fear", ph(MAS, t), Q.rest_f(t), col=GREY, sweat=2), lambda: man(c, PIN, 1000, 1180, 1.25, t, "angry", ph(PIN, t), Q.finger_f(t, lv(t)), say=12, col=COLD, flip=True), "m_home")
    c.restore()
    if t < T(12, "दो"):
        stamp(c, "CASE!", 480, 200, t - T(12, "case"), -8, RED, 160)
    else:
        chip(c, "सिर्फ़ 2 घंटे", 480, 190, pop(t, T(12, "दो")), RED, 90, "#ffffff", -3); tag(c, "₹16,000", 1440, 170, pop(t, T(12, "16,000")))


@shot(13)
def b13(c, t, u, d):
    loc(c, "m_home", 960, 540, mix(1.04, 1.2, u / d), lambda: man(c, MAS, 880 + 2 * TREM(t), 1310, 1.6, t, "fear", ph(MAS, t), Q.rest_f(t), say=13, col=GREY, tears=2, sweat=0, lid=.12), 0, 5)


@shot(14)
def b14(c, t, u, d):                                            # forty years at the blackboard
    c.set_source_rgb(.80, .62, .42); c.paint(); c.rectangle(0, 880, 1920, 200); c.set_source_rgb(.55, .36, .22); c.fill()
    box(c, 560, 130, 1180, 600, 8, (.12, .27, .21), (.40, .24, .13), 26)
    word(c, txt("गणित", 90, "#eef4e6", "#1f3a2e", 0), 1150, 215); word(c, txt("400 × 40 = ?", 120, "#ffffff", "#1f3a2e", 0), 1150, 390, pop(t, T(14, "साल")), 0, .95)
    man(c, MAS, mix(330, 350, u / d), 1060, 1.02, t, "warm", Q.rest_n(t), Q.point_f(t, .3, 100), col=MEM)
    for i, x in enumerate((760, 1130, 1500)):
        fig(c, BOYFACE, x, 1120 + 6 * math.sin(t * 2.4 + i), .62, t, i, flip=True)
    c.set_source_rgba(.45, .26, .08, .16); c.paint()


@shot(14, "कभी थाने")
def b14b(c, t, u, d):
    loc(c, "thana", mix(900, 1000, u / d), 540, 1.12, None, 0, 1)
    c.save(); k = pop(t, T(14, "नहीं")); c.translate(960, 500); c.scale(max(k, .01), max(k, .01))
    for a in (-1, 1):
        c.move_to(-230, -230 * a); c.line_to(230, 230 * a)
    c.set_source_rgb(.86, .1, .1); c.set_line_width(46); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()


@shot(14, "वो डर")
def b14c(c, t, u, d):
    loc(c, "m_home", 960, 540, mix(1.2, 1.32, u / d), lambda: man(c, MAS, 940 + 3 * TREM(t), 1330, 1.7, t, "fear", Q.rest(t), col=GREY), 0, 6, .8)


@shot(15)
def b15(c, t, u, d):                                            # the last money of the house
    loc(c, "m_home", mix(930, 990, u / d), 560, mix(1.30, 1.42, u / d), None, 0, 9, .7)
    k = pop(u, .05) * mix(1, 1.10, u / d)
    c.save(); c.translate(960, 640); c.rotate(.012 * math.sin(t * 1.6)); c.scale(1.15 * k + .01, 1.15 * k + .01)
    box(c, -330, -40, 660, 270, 18, (.30, .40, .46), INK, 8); box(c, -350, -250, 700, 60, 18, (.36, .47, .54), INK, 8); c.rectangle(-300, -190, 600, 150); c.set_source_rgb(.12, .15, .18); c.fill()
    notes(c, -120, -50, .95, 6); notes(c, 150, -46, .95, 6); box(c, -330, -10, 660, 240, 18, (.30, .40, .46), INK, 8); box(c, -40, 60, 80, 70, 8, (.80, .64, .24), INK, 6); c.restore()
    tag(c, "घर में बस ₹16,000", 960, 210, pop(t, T(15, "16,000")))


@shot(15, "पोती")
def b15b(c, t, u, d):
    def go():
        man(c, MAS, 660, 1040, .63, t, "warm", Q.rest(t), col=(.6, .45, .25, .08), legs=True)
        fig(c, MEERA, 1150, 1040, .86, t, 1); chip(c, "मीरा", 1150, 545, pop(t, T(15, "मीरा")), (.10, .33, .62), 72)
    loc(c, "m_home", mix(880, 960, u / d), 620, mix(1.10, 1.2, u / d), go)
    chip(c, "फ़ीस ₹16,000", 1500, 180, pop(t, T(15, "फ़ीस")), RED, 80, "#ffffff", 3)


@shot(15, "उन्होंने")
def b15c(c, t, u, d):
    loc(c, "m_home", 960, 560, 1.3, None, 0, 12, .5)
    q = ez(t, T(15, "भेज"), T(15, "भेज") + .7)
    def scr():
        word(c, txt("घर के पैसे", 40, "#9fc4e8", "#0a1020", 3), 0, -300); word(c, txt(f"₹{int(16000 * (1 - q)):,}", 104, "#ffffff" if q < 1 else "#ff6a5c", "#0a1020", 5), 0, -200)
        box(c, -170, 60, 340, 110, 50, (.80, .16, .14) if t < T(15, "भेज") else (.45, .10, .10), INK, 5); word(c, txt("भेजें" if t < T(15, "भेज") else "भेज दिए", 56, "#ffffff", "#2a0505", 3), 0, 115)
    bigphone(c, 960, 540, 1.12, scr, -3 + math.sin(t))
    money(c, (960, 330), (2050, 100), t - T(15, "भेज"), 14, arc=120)


@shot(16)
def b16(c, t, u, d):
    loc(c, "m_home", 960, 560, mix(1.05, 1.12, u / d), lambda: man(c, MAS, 640, 1200, 1.3, t, "worry", ph(MAS, t), Q.rest_f(t), col=GREY), 0, 5)
    bigphone(c, 1420, 560, .92 * pop(u, .1), lambda: (word(c, txt("98••• ••471", 52, "#ffffff", "#0a1020", 3), 0, -180), word(c, txt("यह number", 56, "#ff9d8a", "#0a1020", 3), 0, 20, pop(t, T(16, "बंद"))), word(c, txt("बंद है", 92, "#ff6a5c", "#0a1020", 4), 0, 120, pop(t, T(16, "बंद")))), 4)


@shot(16, "और school")
def b16b(c, t, u, d):
    loc(c, "school", 960, 540, 1.25, None, 0, 9, .75)
    sletter(c, 960, 480 + 700 * (1 - ez(u, 0, .35)), 1.02, "SCHOOL", ("फ़ीस बाक़ी: ₹16,000", "आख़िरी दिन: शुक्रवार"), (.10, .33, .62), -2 + math.sin(t))


@shot(16, "वरना")
def b16c(c, t, u, d):
    def go():
        man(c, MAS, 600, 1040, .63, t, "sad", Q.rest(t), col=GREY, legs=True)
        tint(c, lambda: fig(c, MEERA_SAD, 1130, 1030, .90, t, 0, True), GREY)
    loc(c, "m_home", mix(940, 1000, u / d), 640, mix(1.10, 1.22, u / d), go)
    stamp(c, "नाम कटेगा!", 1420, 260, t - T(16, "कट"), -8, RED, 130)


@shot(17)
def b17(c, t, u, d):
    def go():
        man(c, GOLU, 480, 1190, 1.22, t, "worry", Q.rest_n(t), Q.give_f(t, lv(t)), say=17, col=GREY)
        man(c, MAS, 1420, 1190, 1.22, t, "sad", Q.rest(t), col=GREY, flip=True, head=8)
    loc(c, "m_home", 960, 560, mix(1.03, 1.10, u / d), go, 0, 3)


@shot(18)
def b18(c, t, u, d):
    h = ez(t, T(18, "लोग") - .2, T(18, "लोग") + .4)
    loc(c, "m_home", 960, 540, mix(1.06, 1.24, u / d), lambda: man(c, MAS, 960, 1320, 1.65, t, "sad", {"arm_n": {**Q.arms_mix(Q.rest_n(t), Q.chest_n(MAS, t), MAS, h)}}, Q.rest_f(t), say=18, col=GREY, flip=True, head=10 - 4 * h), 0, 6)


@shot(19)
def b19(c, t, u, d):
    paper(c, t, ((.05, .04, .07), (.16, .10, .14)))
    act(c, MAS, 420, 1250, 1.3, t, (.02, .03, .08, .75), **{**MOOD["sad"], **Q.rest(t), "legs": False})
    word(c, txt("चुप्पी", 250, "#ffffff", "#140a06", 18), 1230, 330, pop(t, T(19, "चुप्पी")))
    k = pop(t, T(19, "ठग")); word(c, txt("= ठग की कमाई", 130, "#ff6a5c", "#140a06", 13), 1230, 600, k)
    for i in range(18):
        q = t - T(19, "सबसे") - i * .06
        if q > 0:
            coin(c, 760 + 56 * i, min(860 - 16 * (i % 3), -60 + 1500 * q * q), 42, "₹", math.cos(q * 9 + i) if q < .75 else 1)


for a_ in (("impact-heavy-hard", 1, None, 0, .8), ("boom-hit-strong", 1, "जेल!", 0, 1.0), ("heartbeat", 2, None, 0, .8, 0, 5.0), ("sting-bold-short", 2, "पूरा", 0, .5), ("sting-warm-short", 3, "साहब!", .55, .8), ("whoosh-slow-medium", 4, None, -.75, .7), ("time-clock-fast", 4, None, -.4, .6, 0, 1.6), ("riser-2s-soft", 4, "phone", -.3, .7),
           ("boom-hit-strong", 5, None, 0, .9), ("cinematic-slam-big", 6, None, 0, .9), ("money-coins-pour", 6, "वो", 0, .8, 0, 2.4), ("data-countup-medium", 6, "10,480", 0, .6), ("money-register", 6, "10,480", 1.0, .9), ("digital-denied", 7, "police", 0, .5), ("digital-denied", 7, "hacker", 0, .5), ("celebration-applause-small", 7, "मोहल्ले", 0, .4, 0, 2.6),
           ("notification-failure-knock", 8, None, -.1, .4), ("foley-paper-slide", 9, "काग़ज़", 0, .9), ("whoosh-medium-medium", 9, "और उस पर", -.1, .6), ("shimmer-medium-soft", 9, "number", 0, .7), ("bass-sub-drop-medium", 9, "पहले", 0, .8), ("bell_01", 10, None, 0, .4), ("bass-rumble-medium", 10, "फ़ीस", 0, .6), ("foley-paper-slide", 10, "यही", 0, .8), ("cinematic-slam-big", 10, "था।", .35, 1.0),
           ("cinematic-drum-big", 11, None, -2.3, 1.0), ("shimmer-long-bright", 11, None, -1.85, .6), ("whoosh-slow-medium", 11, None, -.3, .7), ("time-clock-fast", 11, None, .1, .5, 0, 1.3), ("notification-attention-soft", 11, "यही", 0, .8), ("notification-attention-soft", 11, "यही", .7, .8), ("impact-heavy-hard", 12, "case", 0, .8), ("time-clock-fast", 12, "दो", 0, .5, 0, 1.6),
           ("bookOpen", 14, None, 0, .5), ("digital-denied", 14, "नहीं", 0, .7), ("heartbeat", 14, "वो", 0, .7, 0, 2.0), ("metal_open_01", 15, None, 0, .5), ("shimmer-medium-soft", 15, "मीरा", 0, .5), ("riser-2s-soft", 15, "उन्होंने", -.2, .6), ("data-decrease-medium", 15, "भेज", 0, .8), ("bass-sub-drop-medium", 15, "दिए।", .3, .9),
           ("digital-power-down", 16, "बंद", 0, .7), ("foley-paper-slide", 16, "और school", 0, .8), ("cinematic-slam-big", 16, "कट", 0, .8), ("cinematic-drum-big", 19, "चुप्पी", 0, .8), ("money-coins-pour", 19, "सबसे", 0, .7, 0, 2.2)):
    fx(*a_)
