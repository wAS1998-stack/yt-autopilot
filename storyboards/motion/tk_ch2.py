# Chapters 4 to 6 of the station story: the last train, forty thousand a month, a box under a tree. Runs inside ticket_full.py.
PAST = .30


def people_(c, t, y=1010, k=1.0, run_=0.0, x=0.0):
    """The village, some of it in motion."""
    for i, (s, px, q) in enumerate(((CHEER5, 520, 1.36), (OLDMAN, 940, 1.62), (COUPLE, 1230, 1.55), (CHEER5, 1600, 1.30))):
        fig(c, s, px + x, y - 14 * run_ * abs(math.sin(t * 8 + i * 1.4)), q * k, t, i, s is COUPLE, rot=run_ * 3)


# ---------- 4. the day the train stopped coming
@shot(26)
def d26(c, t, u, d):
    a, b, e = T(26, "रेलवे") - .1, T(26, "तो एक") - .1, T(26, "स्टेशन बंद।") - .1
    if t < a:
        old_(c, lambda: stn(c, t, u, 4, lambda: line_(c, t, 900, 6, 960, 1.05, 130, 2), (1.05, 1.12), 960, 590, back=lambda: train_(c, 1560, 706, 1.22, t)), .42); cap_card(c, "साल 2005 के आसपास", u, 3.2, 960, 150, 96)
    elif t < b:
        def go():
            paper(c, t, ((.40, .28, .16), (.66, .50, .32))); tt(c, "रेलवे का हिसाब", 130, 960, 150, pop(t, a), 0, "#ffffff", NOTEXT)
            for x, s, h, w, col in ((620, "ख़र्च", 520, "हिसाब", (.76, .24, .18)), (1300, "कमाई", 120, "कमाई", (.16, .52, .30))):
                q = ez(t, T(26, w) - .1, T(26, w) + .5); box(c, x - 150, 850 - h * q, 300, h * q + 2, 10, col, INK, 8) if q > .02 else None; tt(c, s, 110, x, 925, pop(t, T(26, w) - .1), 0, "#ffffff", NOTEXT)
            tt(c, "बहुत कम!", 130, 1300, 640, pop(t, T(26, "बहुत") - .1), -3, "#ffe27a", "#7a1010")
        old_(c, go, .20)
    else:
        w = t - b
        def go():
            stn(c, t, w, 3, None, (1.08, 1.16), 1000, 560, 5); q = ez(t, b, b + .5)
            sheet_(c, 960, mix(-400, 480, q), 1.05, mix(-16, -3, q), 760, 700, lambda s: (word(s, txt("सूचना", 120, "#1b1410", "#ffffff", 0), 0, -250), lines_(s, -300, -150, 600, 5, 56)))
        old_(c, go, .36); stamp(c, "स्टेशन बंद", 970, 620, t - e, -9, RED, 170)


@shot(27)
def d27(c, t, u, d):                                            # they run behind it as far as the platform goes
    a = T(27, "और उसके") - .15
    def go():
        x = 1500 + 26 * u * u * 6 + 90 * u
        def f():
            q = max(0, t - a); e = VO.span[27][1]
            for i, (w, x0, y, kk) in enumerate(((MUK, -140, 950, .43), (SAV, -420, 1000, .47), (SHA, 60, 985, .46), (GOLU, 330, 1010, .47))):
                X, p, g = run(x0, x0 + 1050, a - .2, e + .2, t, kk, 34.0); act(c, w, X, y, kk, t, OUTD, **{**MOOD["sad"], "tears": 0, **p, "arm_n": {"up": -8 + 13 * g * math.sin(t * 8 + i), "bend": 24}, "arm_f": {"up": 10 - 13 * g * math.sin(t * 8 + i), "bend": 26}, "lean": 5 * g})
            fig(c, KIDS_, 640 + 210 * q, 1020 - 22 * abs(math.sin(t * 9)), 1.18, t, 0, rot=2 * math.sin(t * 9))
        stn(c, t, u, d, f if t > a - .25 else None, (1.04, 1.12), 1000, 590, back=lambda: train_(c, x, 706, 1.22, t, 2, 1))
    old_(c, go, .40)


@shot(28)
def d28(c, t, u, d):                                            # milk, onions, children
    a, b = T(28, "प्याज़") - .15, T(28, "और college") - .15
    def go():
        if t < a:
            stn(c, t, u, 3.4, lambda: [fig(c, MCAN, 720 + 190 * i, 985 + 16 * (i % 2), 1.05, 0, 0, sway=0) for i in range(4)], (1.10, 1.22), 960, 640)
        elif t < b:
            stn(c, t, t - a, 3, lambda: [fig(c, ONION, 760 + 270 * i, 1000 + 22 * (i % 2), 1.18, 0, 0, sway=0) for i in range(3)], (1.10, 1.22), 1040, 640)
        else:
            vil(c, t, t - b, 3.4, lambda: (fig(c, MEERA_SAD, 830, 1010, 1.55, t, 0), fig(c, SADC[0], 1190, 1010, 1.18, t, 2, True) if False else None), (1.12, 1.26), 880, 600); tt(c, "पढ़ाई बंद", 160, 1400, 230, pop(t, b + .2), 3, "#ffffff", NOTEXT)
    old_(c, go, .44)
    if t < b:
        for i in range(8):                                      # an empty wind
            v = (t * .20 + i / 8) % 1; c.save(); c.translate(-80 + 2100 * v, 900 + 60 * math.sin(i * 2) - 26 * abs(math.sin(t * 3 + i))); c.rotate(t * 2 + i); c.scale(1, .5); c.arc(0, 0, 11, 0, 7); c.restore(); c.set_source_rgba(.42, .32, .14, .7); c.fill()


@shot(29)
def d29(c, t, u, d):
    a = T(29, "हमारा") - .1
    stn(c, t, u, d, lambda: man(c, GOLU, 740, 1290, 1.62, t, "sad", Q.rest(t) if t < a else Q.chest_n(GOLU, t), Q.rest_f(t), say=29, col=OUTD, tears=0 if t < a else 1, look=(.45, .2)), (1.12, 1.24), 920, 550, 6, .92); tt(c, "गाँव रुक गया", 170, 1370, 240, pop(t, T(29, "गाँव") - .1), -3, "#ffffff", NOTEXT)


@shot(30)
def d30(c, t, u, d):                                            # four years of letters, one answer
    a, b = T(30, "अर्ज़ियाँ") - .1, T(30, "और फिर") - .1; vil(c, t, u, d, None, (1.05, 1.12), 960, 600, 4, .72)
    if t < b:
        for i in range(12):
            v = (t - T(30, "चिट्ठियाँ") + .3) * .55 - i * .11
            if 0 < v < 1:
                x, y = mix(560, 1760, v), 860 - 520 * math.sin(math.pi * v * .85) + 40 * (i % 3); envelope(c, x, y, .62, "अर्ज़ी" if i % 2 else "चिट्ठी", 14 * math.sin(i * 2 + t * 3))
        y_ = min(3, int(max(0, (t - T(30) - .1) / .75))); tt(c, ("2005", "2006", "2007", "2008")[y_], 240, 440, 260, 1, -4, "#ffe27a", "#7a1010")
    else:
        q = ez(t, T(30, "जवाब") - .5, T(30, "जवाब") + .1); tt(c, "2009", 260, 480, 300, pop(t, T(30, "2009") - .1), -4, "#ffe27a", "#7a1010"); light(c, GLOW, 1060, 600, 8 * q, .6); envelope(c, mix(2200, 1060, q), mix(200, 600, q), 1.7, "जवाब!", mix(30, -4, q), True) if q > .01 else None


@shot(31)
def d31(c, t, u, d):
    a = T(31, "पर एक") - .1; vil(c, t, u, d, None, (1.05, 1.12), 960, 600, 6, .62)
    sheet_(c, 960, 520, 1.12 + .02 * u, -2, 900, 720, lambda s: (word(s, txt("स्टेशन खुल", 130, "#1f6a34", "#ffffff", 0), 0, -200, pop(t, T(31) - .05)), word(s, txt("सकता है!", 130, "#1f6a34", "#ffffff", 0), 0, -50, pop(t, T(31, "सकता") - .1)), lines_(s, -330, 60, 660, 4, 56)))
    chip(c, "पर एक शर्त", 1130, 830, pop(t, a), RED, 150, "#ffffff", -4)


@shot(32)
def d32(c, t, u, d):
    a = T(32, "और हर") - .1; b = T(32, "40,000") - .1; paper(c, t, ((.10, .14, .22), (.22, .32, .50)))
    chip(c, "शर्त 1:  गाँव ख़ुद चलाएगा", 960, 180, pop(t, T(32) + .05), GREEN, 110); chip(c, "शर्त 2:  हर महीने कमाई", 960, 380, pop(t, a), RED, 110)
    k = pop(t, b); light(c, GLOW, 960, 720, 12 * k, .5); tt(c, "₹40,000", 380, 960, 720, k * (1 + .02 * math.sin(t * 7)), -2, "#ffe27a", "#7a1010")


@shot(33)
def d33(c, t, u, d):
    a = T(33, "40,000") - .1
    vil(c, t, u, d, lambda: (people_line(c, t, 1010)), (1.03, 1.12), 960, 590); k = pop(t, a); tt(c, "₹40,000? हर महीने?!", 170, 960, 170, k, -2, "#ffe27a", "#7a1010")


def people_line(c, t, y=1010, k=1.0, col=None):
    """The meeting place: they stand and say nothing."""
    crowd_(c, t, (230, 470, 720, 980, 1230, 1480, 1720), y, 1.36 * k, 1, col, 1.2)


@shot(34)
def d34(c, t, u, d):                                            # and somebody laughs
    a = T(34, "कोई हँसा।") - .1
    vil(c, t, u, d, lambda: people_line(c, t, 1010), (1.10, 1.20), 960, 600, 3 if t > a else 0, .72)
    if t > a:
        for i, (x, y, s) in enumerate(((1560, 240, 150), (1330, 420, 120), (1680, 480, 100))):
            tt(c, "हा हा!", s, x, y - 14 * abs(math.sin(t * 6 + i)), pop(t, a + .16 * i), (6, -5, 8)[i], "#ffe27a", "#7a1010")


@shot(35)
def d35(c, t, u, d):
    a = T(35, "जिन्हें") - .1; h = 14 * abs(math.sin(t * 9))
    vil(c, t, u, d, lambda: (fig(c, SLAUGH, 800, 1040 - h * .4, 2.15, t, 0, sway=2.4, rot=2 * math.sin(t * 9)), fig(c, QUEUE[1], 1400, 1010, 1.45, t, 1, True), fig(c, QUEUE[4], 1640, 1010, 1.45, t, 2, True)), (1.05, 1.16), 940, 590, 2)
    for i, (x, y, s) in enumerate(((310, 230, 150), (270, 430, 120), (1170, 230, 140))):
        tt(c, "हा हा!", s, x, y - 14 * abs(math.sin(t * 6 + i)), pop(t, T(35) + .16 * i), (-8, 5, 6)[i], "#ffe27a", "#7a1010")


@shot(36)
def d36(c, t, u, d):                                            # a sum
    vil(c, t, u, d, lambda: man(c, SETH, 420, 1250, 1.40, t, "greed", Q.rest_n(t), Q.finger_f(t, lv(t)), say=36, col=OUTD, look=(.5, 0), smile=.9), (1.05, 1.12), 960, 570, 6, .9)
    slate(c, 1260, 480, .98 * pop(u, .05), t, (("लोग", "25,000", T(36, "25,000") - .1, "#8fd0ff"), ("चाहिए", "₹40,000", T(36, "40,000") - .1, "#ffe27a"), ("एक के हिस्से", "?", T(36, "कितना") - .1, "#ff9d7a")), "सेठ जी का हिसाब", 125)


@shot(37)
def d37(c, t, u, d):
    vil(c, t, u, d, lambda: man(c, GOLU, 560, 1250 - 12 * abs(math.sin(t * 9)), 1.48, t, "stun", Q.rest_n(t), Q.fist_f(t, lv(t)) if t > T(37, "साठ") - .1 else Q.rest_f(t), say=37, col=OUTD, look=(.5, 0), smile=1), (1.08, 1.16), 930, 560, 5); k = pop(t, T(37, "साठ") - .1); light(c, GLOW, 1380, 420, 8 * k, .5); tt(c, "₹1.60", 360, 1380, 420, k, 3, "#ffe27a", "#7a1010")


@shot(38)
def d38(c, t, u, d):
    vil(c, t, u, d, lambda: (man(c, SETH, 660, 1240, 1.44, t, "sly", Q.belly_n(SETH, t, 1), Q.give_f(t, lv(t), 6), say=38, col=OUTD, look=(.6, 0), smile=1), fig(c, LAUGHB[0], 1530, 1040, 1.55, t, 1, True), fig(c, LAUGHG[0], 1770, 1040, 1.50, t, 2, True)), (1.06, 1.14), 960, 570, 4); chip(c, "डाँट = इससे महँगी", 1310, 160, pop(t, T(38, "डाँटता") - .1), RED, 100, "#ffffff", 3)


# ---------- 5. a village goes to work
@shot(39)
def e39(c, t, u, d):
    a, b, e = T(39, "चंदा") - .15, T(39, "किसी ने platform") - .15, T(39, "किसी ने दीवारों") - .15
    if t < b:
        vil(c, t, u, 6, None, (1.05, 1.14), 960, 640, 5, .85); fig(c, TIN_, 960, 1010, 2.0, 0, 0, sway=0)
        money(c, (260, 300), (930, 640), t - a, 22, "₹", 260, 36) if t > a else None; money(c, (1660, 300), (990, 640), t - a - .15, 22, "₹", 260, 36) if t > a + .15 else None
        v = ez(t, T(39, "पाँच") - .6, T(39, "जुटे।") + .1); tt(c, f"₹{int(v * 50) * 10000:,}".replace("500,000", "5,00,000").replace("00,000", "00,000"), 230, 960, 210, pop(t, T(39, "पाँच") - .6), -2, "#ffe27a", "#7a1010") if t > T(39, "पाँच") - .6 else None
    elif t < e:
        w = t - b; stn(c, t, w, 3, lambda: (fig(c, SWEEP, 760 + 60 * math.sin(w * 3.2), 985, 1.55, 0, 0, sway=0, rot=3 * math.sin(w * 6.4)), [(c.save(), c.translate(930 + 60 * math.sin(w * 3.2) + 90 * ((w * 1.3 + i * .2) % 1), 960 - 70 * ((w * 1.3 + i * .2) % 1)), c.scale(.35, .25), c.translate(-100, -100), P.put(c, PUFF, 1, .5 * (1 - (w * 1.3 + i * .2) % 1)), c.restore()) for i in range(5)]), (1.12, 1.20), 900, 620)
    else:
        w = t - e
        def go():
            for i, (x, y) in enumerate(((1168, 470), (1235, 470), (1390, 470), (1490, 470))):
                k = pop(t, e + .15 + .22 * i)
                if k > .03:
                    c.save(); c.translate(x, y); c.rotate(math.radians((-3, 2, -2, 3)[i])); c.scale(k, k); box(c, -28, -38, 56, 76, 2, (.98, .97, .90), INK, 2, .3); c.rectangle(-28, -38, 56, 17); c.set_source_rgb(.14, .36, .62); c.fill()
                    for j in range(5):
                        c.rectangle(-22, -14 + 9 * j, 44, 3); c.set_source_rgba(.2, .15, .15, .5); c.fill()
                    c.restore()
        loc(c, "ticket:station", 1330, 490, mix(2.3, 2.55, w / 3), go); chip(c, "TIME TABLE", 960, 900, pop(t, T(39, "timetable") - .1), BLUE, 120)


@shot(40)
def e40(c, t, u, d):
    a = T(40, "और बिना") - .1; b = T(40, "बिलकुल") - .05
    vil(c, t, u, d, lambda: (fig(c, COUPLE, 1520, 1030, 1.36, t, 2, True), man(c, SAV, 640, 1240, 1.46, t, "firm" if t > a else "happy", Q.hip_n(SAV, t), Q.give_f(t, lv(t), 4) if t < a else Q.finger_f(t, lv(t)), say=40, col=OUTD, look=(.6, 0), smile=.7)), (1.05, 1.14), 960, 570, 4)
    chip(c, "BUS", 1090, 150, pop(t, T(40, "Bus") - .05), (.45, .42, .40), 120); cross_(c, 1090, 150, 84, ez(t, T(40, "नहीं,") - .1, T(40, "नहीं,") + .2), 26); chip(c, "TRAIN", 1560, 150, pop(t, T(40, "train") - .1), GREEN, 120); chip(c, "बिना TICKET: ना!", 1330, 330, pop(t, b), RED, 110, "#ffffff", -3)


@shot(41)
def e41(c, t, u, d):                                            # no office, so a tree
    a, b = T(41, "पर उसके") - .1, T(41, "तो उसने") - .1
    if t < a:
        q = ez(t, T(41) - .2, a); stn(c, t, u, 4, lambda: (lambda x, p, g: act(c, GOLU, x, 990, .47, t, OUTD, **{**MOOD["happy"], **Q.rest(t), **p}))(*run(1900, 900, T(41) - .3, a, t, .47)[:3]) if False else act(c, GOLU, mix(1850, 980, q), 990 - 6 * abs(math.sin(t * 8)), .47, t, OUTD, **{**MOOD["happy"], **Q.rest_n(t), "arm_f": {"up": 14, "bend": 26, "shape": "fist"}, "hold_f": lambda s: tkt(s, 0, 40, .30, 8), "flip": True, "near": (12 * math.sin(t * 8), 6), "far": (-12 * math.sin(t * 8), 6)}), (1.06, 1.12), 960, 600)
    else:
        w = ez(t, T(41, "लकड़ी") - .2, T(41, "बक्सा") + .1)
        def go():
            act(c, GOLU, 470, 930, .44, t, OUTD, **{**(MOOD["worry"] if t < b else MOOD["happy"]), **Q.rest(t)}); tbl(c, 640, mix(300, 965, w), .74, t, .5 * w) if w > .02 else None
        stn(c, t, t - a, 6, go, (1.12, 1.30), mix(960, 760, ez(t, b, b + .8)), 660); k = pop(t, a + .1) * (t < b); chip(c, "दफ़्तर?", 1360, 330, k, RED, 130); cross_(c, 1360, 330, 120, ez(t, T(41, "नहीं") - .1, T(41, "नहीं") + .2) * (t < b), 28)


@shot(42)
def e42(c, t, u, d):
    a = T(42, "पेड़") - .1; h = 10 * abs(math.sin(t * 7))
    stn(c, t, u, d, lambda: (man(c, GOLU, 660, 1250 - h, 1.50, t, "happy", Q.hip_n(GOLU, t), Q.give_f(t, lv(t), 12), say=42, col=OUTD, look=(.5, 0), smile=1), desk(c, t, 1300, 1230, 1.7)), (1.06, 1.16), 940, 570, 4); tt(c, "STATION MASTER!", 142, 1310, 180, pop(t, T(42, "station") - .1), -3, "#ffe27a", "#7a1010")


# ---------- 6. the first thief, the first month
def wagon(c, t, u, d, f, z=(1.05, 1.13), cx=960, cy=560, blur=0, k=1.0, front=False, j=1.0):
    """Inside the coach, which rolls a little. front: the right bench stands before the people."""
    def go():
        f()
        if front:
            c.save(); c.scale(.8, .8); c.set_source_surface(tree_("coach", blur, k), 0, 0); c.paint(); c.restore()
    loc(c, "ticket:coach", cx + 2 * j * math.sin(t * 9), cy + 3 * j * abs(math.sin(t * 11)), mix(z[0], z[1], u / d), go, .25 * j * math.sin(t * 2.1), blur, k)


@shot(43)
def f43(c, t, u, d):
    a = T(43, "मुकेश!") - .15; q = pop(t, a, .4)
    def go():
        act(c, GOLU, 860, 985, .56, t, INDOOR, **{**MOOD["firm" if t < a else "stun"], **Q.rest_n(t), **(Q.rest_f(t) if t < a else Q.point_f(t, .4, 70)), "look": (.7, -.1)})
        if q > .02:
            man(c, MUK, 1600, mix(1500, 950, min(1, q)), .98, t, "worry", Q.rest(t), col=INDOOR, flip=True, look=(.6, 0), sweat=2)
        if t < a:
            for i in range(3):
                tt(c, "?", 150, 1430 + 130 * i, 420 - 24 * abs(math.sin(t * 5 + i)), pop(t, T(43, "कौन") - .1 + .12 * i), 6 * (i - 1), "#ffe27a", "#7a1010")
    wagon(c, t, u, d, go, (1.04, 1.18), mix(960, 1130, ez(t, a - 1.2, a + .4)), 570, front=True); tt(c, "जिगरी दोस्त!", 160, 700, 190, pop(t, T(43, "जिगरी") - .1) * (1 - ez(t, a - .1, a)), -3, "#ffffff", NOTEXT)


@shot(44)
def f44(c, t, u, d):
    wagon(c, t, u, d, lambda: man(c, MUK, 940, 1290, 1.56, t, "worry", Q.chest_n(MUK, t), Q.give_f(t, lv(t)), say=44, col=INDOOR, look=(.5, 0), smile=.7, sweat=2), (1.12, 1.20), 960, 550, 5)


@shot(45)
def f45(c, t, u, d):
    a = T(45, "इसीलिए") - .1
    wagon(c, t, u, d, lambda: (man(c, MUK, 1540, 1240, 1.30, t, "sad", Q.rest(t), col=INDOOR, flip=True, look=(.6, .2), tears=0), man(c, GOLU, 600, 1240, 1.42, t, "sly", Q.rest_n(t), Q.finger_f(t, lv(t)), say=45, col=INDOOR, look=(.6, 0), smile=1)), (1.06, 1.14), 960, 570, 4); tt(c, "DOUBLE!", 240, 1080, 220, pop(t, T(45, "double") - .1), 5, "#ffe27a", "#7a1010")


@shot(46)
def f46(c, t, u, d):
    a, b = T(46, "गिनती") - .1, T(46, "43,000") - .15
    stn(c, t, u, d, lambda: (man(c, GOLU, 400, 1240, 1.36, t, "happy" if t > b else "worry", {**Q.rest_n(t), **Q.fist_f(t, .5)} if t > b else Q.rest(t), col=OUTD, look=(.6, .2 if t < b else 0)), man(c, SETH, 1560, 1240, 1.34, t, "happy" if t > b else "firm", Q.rest(t), col=OUTD, flip=True, look=(.6, .2))), (1.05, 1.13), 960, 570, 5); fig(c, TIN_, 960, 1035, 1.75 * pop(t, T(46, "बक्सा") - .1), 0, 0, sway=0)
    v = ez(t, a, b); tt(c, f"₹{int(v * 43) * 1000:,}", 270 if t > b else 190, 960, 230, 1 if t < b else pop(t, b) * (1 + .02 * math.sin(t * 7)), -2, "#ffe27a" if t > b else "#ffffff", "#7a1010") if t > a else None
    chip(c, "चाहिए था ₹40,000", 980, 420, pop(t, b + .5), GREEN, 84); confetti(c, t - b, 90) if t > b else None


@shot(47)
def f47(c, t, u, d):                                            # one jalebi for a whole village
    a = T(47, "और सेठ") - .15; b = T(47, "एक।") - .1; e = TN(47, "एक।", 2) - .1
    if t < a:
        vil(c, t, u, 3, lambda: (fig(c, CHEER5, 1180, 1010 - 18 * abs(math.sin(t * 7)), 1.70, t, 0), fig(c, DRUMMER, 480, 1020 - 10 * abs(math.sin(t * 12)), 1.75, t, 1, rot=2 * math.sin(t * 12))), (1.05, 1.13), 960, 590); confetti(c, u + .6, 80)
    else:
        w = t - a; vil(c, t, w, 5, lambda: (fig(c, CHEER5, 1470, 1010, 1.35, t, 0) if t < b else people_faces(c, t), man(c, SETH, 520, 1240, 1.40, t, "greed", Q.belly_n(SETH, t), Q.hold_f(t, 1010, 250, lambda s: thing(s, JALEBI, 60, -40, .92, 0)), col=OUTD, look=(.6, .1), smile=1)), (1.06, 1.16), 940, 570, 3)
        tt(c, "1", 320, 1010, 190, pop(t, b), -4, "#ffe27a", "#7a1010"); chip(c, "जलेबी, पूरा गाँव", 1450, 180, pop(t, e - .5), RED, 100, "#ffffff", 3)


def people_faces(c, t):
    for i, (s, x) in enumerate(((QUEUE[1], 1290), (QUEUE[4], 1510), (QUEUE[0], 1730))):
        fig(c, s, x, 1010, 1.42, t, i, True)
