# Chapters 10 to 12 of the station story: the line that is struck out, an empty line of stones, a whistle; then what is real. Runs inside ticket_full.py.


# ---------- 10. five years, then no rails
@shot(73)
def j73(c, t, u, d):                                            # the diary is put right
    a, b, e = T(73, "काटी।") - .35, T(73, "यहाँ कोई") - .1, T(73, "यहाँ पूरा") - .1; g = T(73, "station") - .1
    loc(c, "ticket:station_n", 960, 700, 1.3, None, 0, 9, .8); light(c, GLOW, 1500, 200, 14, .35); z = 1.0 + .05 * u / d
    page(c, t, z, -20, [("गाँव झूठ बोल रहा है।", -250, T(73) - 9, a), ("यहाँ कोई चोर नहीं।", -60, b, None), ("यहाँ पूरा गाँव", 110, e, None), ("STATION MASTER है।", 262, g, None)])


@shot(74)
def j74(c, t, u, d):
    a = T(74, "40,000") - .1; b = T(74, "24") - .1
    if t < T(74, "महीने के") - .1:
        stn(c, t, u, 3, lambda: (act(c, GOLU, 470, 930, .44, t, OUTD, **{**MOOD["happy"], **Q.rest(t)}), tbl(c, 640, 965, .74, t), line_(c, t, 830, 9, 975, 1.08, 120, int(u * 2.2))), (1.05, 1.12), 960, 600)
        n = min(4, int(max(0, u - .1) / .42)); chip(c, ("2010", "2011", "2012", "2013", "2014")[n], 1340, 200, 1, (.10, .08, .07), 170)
    else:
        loc(c, "ticket:village", 960, 560, 1.1, None, 0, 7, .6); slate(c, 960, 500, 1.24, t, (("₹40,000 × 60 महीने", "", a, "#ffffff"), ("कुल", "₹24,00,000", b, "#ffe27a")), "5 साल का हिसाब"); confetti(c, t - b, 60) if t > b else None


@shot(75)
def j75(c, t, u, d):
    a = T(75, "नई,") - .1; b = T(75, "दो साल") - .1
    loc(c, "ticket:dug", 860, 600, mix(1.03, 1.20, u / d)); cap_card(c, "2015", u, 2.6, 960, 160, 170); chip(c, "पुरानी पटरी हटी, चौड़ी पटरी आएगी", 960, 170, pop(t, a) * (1 - ez(t, b - .2, b)), BLUE, 84); tt(c, "2 साल... एक भी TRAIN नहीं", 150, 960, 220, pop(t, b), 0, "#ffffff", NOTEXT)


def dug(c, t, u, d, f=None, z=(1.04, 1.12), cx=960, cy=570, blur=0, k=1.0):
    loc(c, "ticket:dug", cx, cy, mix(z[0], z[1], u / d), f, 0, blur, k)


@shot(76)
def j76(c, t, u, d):                                            # he comes all the same
    a, b = T(76, "सीटी") - .15, T(76, "और वापस") - .1
    if t < a:
        w = t - T(76); dug(c, t, u, 4, lambda: (fig(c, SWEEP, 900 + 50 * math.sin(w * 3.2), 1000, 1.52, 0, 0, sway=0, rot=3 * math.sin(w * 6.4)), [(c.save(), c.translate(1070 + 50 * math.sin(w * 3.2) + 80 * ((w * 1.3 + i * .2) % 1), 980 - 60 * ((w * 1.3 + i * .2) % 1)), c.scale(.35, .25), c.translate(-100, -100), P.put(c, PUFF, 1, .4 * (1 - (w * 1.3 + i * .2) % 1)), c.restore()) for i in range(5)]), (1.05, 1.14), 960, 600)
    else:
        q = ez(t, b, b + .8); v = 26 * math.sin(t * 7) * (1 - q)
        dug(c, t, t - a, 5, lambda: man(c, GOLU, 760, 1260, 1.54, t, "warm" if t < b + .4 else "sad", Q.rest_n(t), {"arm_f": {"hand": (mix(1000, 900, q), mix(180, 470, q)), "shape": "fist"}, "hold_f": lambda s: thing(s, WHIS, 44, -30, .62 * (1 - .9 * q), v * .3)}, col=(.12, .14, .18, .08), look=(.45, mix(.35, .6, q)), tears=0, smile=.3), (1.10, 1.20), 930, 560, 5)


@shot(77)
def j77(c, t, u, d):
    dug(c, t, u, d, lambda: (man(c, GOLU, 1670, 1240, 1.36, t, "calm", Q.rest(t), col=(.12, .14, .18, .08), flip=True, look=(.6, .3)), man(c, MUK, 470, 1240, 1.40, t, "sly", Q.hip_n(MUK, t), Q.give_f(t, lv(t), -6), say=77, col=(.12, .14, .18, .08), look=(.6, 0), smile=.7)), (1.05, 1.13), 960, 570, 4)


@shot(78)
def j78(c, t, u, d):
    a = T(78, "तो") - .1
    dug(c, t, u, d, lambda: man(c, GOLU, 800, 1300, 1.68, t, "warm", Q.rest(t), say=78, col=(.12, .14, .18, .08), look=(.45, 0) if t > a else (.6, -.2), smile=.6), (1.12, 1.24), 920, 550, 6)


@shot(79)
def j79(c, t, u, d):                                            # a sound from far away
    a = T(79, "दूर") - .1
    if t < T(79, "सुबह-सुबह...") - .1:
        paper(c, t, ((.10, .14, .22), (.30, .36, .50))); cal(c, 960, 540, 1.50 * pop(u, .02), "December 2017", "9", (.14, .34, .60), 300)
    else:
        w = t - T(79, "सुबह-सुबह...") + .1; dug(c, t, w, 4, lambda: man(c, GOLU, 900, 1290, 1.64, t, "stun" if t > a else "calm", Q.rest(t), col=(.20, .18, .16, .06), flip=True, look=(.6, -.1)), (1.08, 1.22), 960, 555, 4)
        if t > a:
            for i in range(4):
                v = (t - a) * .8 - i * .22
                if 0 < v < 1:
                    c.arc(-60, 470, 140 + 800 * v, -.9, .9); c.set_source_rgba(1, .95, .75, .6 * (1 - v)); c.set_line_width(14); c.stroke()


# ---------- 11. the new station
def newst(c, t, u, d, f=None, z=(1.04, 1.12), cx=960, cy=570, blur=0, k=1.0):
    loc(c, "ticket:newst", cx, cy, mix(z[0], z[1], u / d), f, 0, blur, k)


@shot(80)
def k80(c, t, u, d):
    a = T(80, "और लकड़ी") - .15
    if t < a:
        newst(c, t, u, 7, None, (1.03, 1.14), 960, 560)
        for i, (s, w, col, x, y) in enumerate((("क़रीब ₹20 करोड़", "20", RED, 1340, 200), ("9 कर्मचारी", "नौ", BLUE, 1340, 380), ("चमकती खिड़की", "चमकती", GREEN, 1340, 560))):
            chip(c, s, x, y, pop(t, T(80, w) - .1), col, 116, "#ffffff", (-3, 2, -2)[i])
    else:
        w = t - a; newst(c, t, w, 4, lambda: (tbl(c, 640, 1000, .92, t, .25)), (1.10, 1.34), mix(800, 660, w / 4), mix(660, 780, w / 4), 0, .86)


@shot(81)
def k81(c, t, u, d):                                            # at the very back
    a = T(81, "हाथ") - .1
    if t < a:
        newst(c, t, u, 5, lambda: (fig(c, CHEER5, 560, 930, 1.15, t, 0), fig(c, KIDS_, 830, 930, .85, t, 1), fig(c, COUPLE, 1010, 940, 1.05, t, 2, True), act(c, GOLU, 1420, 1010, .50, t, OUTD, **{**MOOD["sad"], "tears": 0, **Q.rest(t), "flip": True})), (1.05, 1.16), 1010, 620)
    else:
        newst(c, t, t - a, 3, lambda: (man(c, GOLU, 900, 1210, 1.52, t, "warm", {"arm_n": {"hand": (640, 285), "shape": "fist", "short": .9}}, {"arm_f": {"hand": (925, 285), "shape": "fist"}}, col=OUTD, look=(.2, .55), lid=.25, smile=.1), thing(c, BOXO, 1030, 850 + 3 * math.sin(t * 1.9), 2.55, 0)), (1.08, 1.20), 950, 560, 5)


@shot(82)
def k82(c, t, u, d):                                            # an old man with a flag
    a, b = T(82, "वर्मा") - .1, T(82, "उन्होंने") - .1; g = T(82, "और गोलू") - .1; q = ez(t, g, g + .8)
    if t < b:
        x = mix(1700, 900, ez(u, 0, 2.6)); st = x > 905
        newst(c, t, u, 4, lambda: (fig(c, CHEER5, 470, 920, 1.15, t, 0), fig(c, COUPLE, 1400, 940, 1.1, t, 2, True), act(c, OVER, x, 1020, .56, t, OUTD, **{**MOOD["warm"], **Q.rest(t), "flip": True, "near": (10 * math.sin(t * 6) * st, 6), "far": (-10 * math.sin(t * 6) * st, 6)})), (1.05, 1.14), 960, 610); chip(c, "वर्मा जी", 1400, 190, pop(t, a), BLUE, 150, "#ffffff", -3)
    else:
        def go():
            man(c, GOLU, 1540, 1240, 1.36, t, "stun", Q.rest_n(t), {"arm_f": {"up": mix(12, 42, q), "bend": mix(16, 84, q), "shape": "fist" if q > .85 else "open"}, "hold_f": (lambda s: thing(s, FLAG_, -30, -120, .70, 6)) if q > .85 else None}, col=OUTD, flip=True, look=(.55, .3))
            man(c, OVER, 470, 1240, 1.42, t, "warm", Q.rest_n(t), {"arm_f": {"up": mix(30, 56, q), "bend": mix(96, 40, q), "shape": "open" if q > .85 else "fist"}, "hold_f": (lambda s: thing(s, FLAG_, 60, -120, .74, 8 + 4 * math.sin(t * 3))) if q <= .85 else None}, col=OUTD, look=(.6, 0), smile=.8)
        newst(c, t, t - b, 4, go, (1.05, 1.14), 960, 570, 4)


@shot(83)
def k83(c, t, u, d):
    a = T(83, "Station") - .1
    newst(c, t, u, d, lambda: man(c, OVER, 800, 1330, 1.76, t, "warm", Q.chest_n(OVER, t) if t > a else Q.rest_n(t), Q.give_f(t, lv(t), -4) if t < a else Q.rest_f(t), say=83, col=OUTD, look=(.45, 0), smile=.9, tears=2 if t > a else 0), (1.12, 1.26), 920, 545, 7); tt(c, "Station master साहब", 86, 1450, 170, pop(t, a), -2, "#ffe27a", "#7a1010")


@shot(84)
def k84(c, t, u, d):                                            # the whistle he never blew
    a = T(84, "वही") - .1; b = T(84, "नहीं") - .1; q = ez(t, T(84, "सीटी") - .5, T(84, "सीटी") + .2)
    if t < a:
        newst(c, t, u, 3, lambda: man(c, GOLU, 760, 1260, 1.54, t, "warm", Q.rest_n(t), {"arm_f": {"hand": (mix(880, 1000, q), mix(480, 170, q)), "shape": "fist"}, "hold_f": lambda s: thing(s, WHIS, 44, -30, .66 * q, 5 * math.sin(t * 2)) if q > .1 else None}, col=OUTD, look=(.45, .3), smile=.4, tears=1), (1.08, 1.16), 930, 560, 5)
    else:
        w = t - a; newst(c, t, w, 5, None, (1.1, 1.2), 960, 560, 12, .75); light(c, GLOW, 960, 500, 12, .6); thing(c, WHIS, 960, 500 + 8 * math.sin(t * 1.6), mix(3.0, 3.6, min(1, w / 4)), 6 * math.sin(t * 1.3)); tt(c, "कभी नहीं बजाई...", 150, 960, 170, pop(t, b), 0, "#ffffff", NOTEXT)


@shot(85, None, -1.45)
def k85(c, t, u, d):                                            # he blows it, and the train goes
    a = T(85, "और वर्मा") - .15; s0 = T(85) - 1.45
    if t < a:
        loc(c, "ticket:newst", 700, 470, 1.16, None, 0, 4); x = 2050 + 170 * max(0, t - T(85) + .4) ** 1.7
        train_(c, x, 890, 2.15, t, 3, 1 if t > T(85) - .4 else 0); ground(c, 890, (.72, .66, .60), (.56, .50, .46)); c.rectangle(-10, 890, 1940, 16); c.set_source_rgb(.88, .72, .28); c.fill()
        for i in range(8):
            c.move_to(960 + (i - 3.5) * 300, 906); c.line_to(960 + (i - 3.5) * 520, 1090); c.set_source_rgba(.30, .24, .20, .20); c.set_line_width(4); c.stroke()
        fig(c, FLAGGER, 620, 1040, 1.62, t, 0, sway=.6, rot=1.2 * math.sin(t * 5)); act(c, OVER, 1420, 1050, .54, t, OUTD, **{**MOOD["happy"], **Q.rest(t), "flip": True, "tears": 1}); confetti(c, t - T(85) + .3, 80) if t > T(85) - .3 else None
        for i in range(4):                                      # the whistle at last
            v = (t - s0) * 1.1 - i * .2
            if 0 < v < 1:
                c.arc(740, 520, 40 + 380 * v, -1.0, .7); c.set_source_rgba(1, 1, 1, .85 * (1 - v)); c.set_line_width(12); c.stroke()
    else:
        w = t - a; newst(c, t, w, 5, lambda: man(c, OVER, 620, 1270, 1.56, t, "warm", Q.rest_n(t), Q.rest_f(t), col=OUTD, look=(.4, .3), smile=.9), (1.10, 1.22), 910, 560, 6); k = pop(t, T(85, "वही") - .1); tkt(c, 1330, 430, 1.10 * k, 4 + 2 * math.sin(t * 1.3), glow=.8, col=(.80, .64, .42)); tt(c, "वही पुराना ticket", 110, 1330, 730, k, 0, "#ffffff", NOTEXT)


# ---------- 12. what is real
@shot(86)
def l86(c, t, u, d):
    a = T(86, "राजस्थान") - .1; loc(c, "ticket:station", 960, 560, mix(1.04, 1.14, u / d), None, 0, 6, .46)
    if t < a:
        tt(c, "अब सच क्या है?", 210, 960, 500, pop(t, T(86) + .05), -2, "#ffe27a", NOTEXT)
    else:
        facts(c, t, 86, (("सीकर ज़िला, राजस्थान", "राजस्थान"), ("रशीदपुरा खोरी स्टेशन", "रशीदपुरा"), ("कम कमाई, 2004-05 में बंद", "2004-05")), None, 960, 300, 210, 96, 1360)


@shot(87)
def l87(c, t, u, d):
    loc(c, "ticket:station", 960, 560, mix(1.14, 1.05, u / d), None, 0, 6, .46); tt(c, "2009", 160, 960, 100, pop(t, T(87) + .05), 0, "#ffe27a", NOTEXT)
    facts(c, t, 87, (("चलाएँगे गाँव वाले", "गाँव वाले"), ("हर महीने ₹40,000", "40,000"), ("₹5 लाख चंदा*", "पाँच लाख"), ("क़रीब 5 साल चलाया", "क़रीब")), None, 960, 280, 172, 92, 1240); chip(c, "*ख़बरों के मुताबिक़", 1560, 930, pop(t, T(87, "ख़बरों") - .1), BLUE, 56)


@shot(88)
def l88(c, t, u, d):
    b = T(88, "और जिनके") - .1
    stn(c, t, u, d, lambda: (tbl(c, 700, 985, .95, t), line_(c, t, 980, 7, 985, 1.12, 140, 1)), (1.06, 1.16), 960, 610, 0, .80); chip(c, "एक अख़बार के मुताबिक़", 960, 110, pop(t, T(88) + .05), BLUE, 76); tkt(c, 520, 380, .82 * pop(t, T(88, "ticket सच") - .05), -5, glow=.5); pass_(c, 1440, 370, .84 * pop(t, b), 4, glow=.5); tt(c, "+", 260, 985, 370, pop(t, TN(88, "ticket", 2) - .1), 0, "#ffffff", "#7a1010")


@shot(89)
def l89(c, t, u, d):
    a = T(89, "पर 40,000") - .1
    if t < a:
        def go():
            for w, who, x in (("गोलू,", GOLU, 400), ("सेठ", SETH, 780), ("वर्मा", VER, 1160)):
                k = pop(t, T(89, w) - .05); act(c, who, x, 1000, .60 * k, t, STN_N, **{**MOOD["warm"], **Q.rest(t)}) if k > .05 else None
            k = pop(t, T(89, "लालटेन") - .05); lanterns(c, t, [(LANT_M, 1530, 1000, 1.55 * k)], 0, STN_N) if k > .05 else None
        nstn(c, t, u, 6, go, (1.03, 1.09), 960, 590, 2); stamp(c, "कल्पना", 960, 270, t - T(89, "कल्पना") + .05, -8, RED, 200)
    else:
        paper(c, t, ((.10, .14, .22), (.22, .32, .50))); tt(c, "₹40,000 की शर्त", 200, 960, 400, pop(t, a), -2, "#ffe27a", "#7a1010"); stamp(c, "असली", 960, 760, t - T(89, "असली") + .05, -7, (.10, .60, .30), 230)


@shot(90)
def l90(c, t, u, d):
    vil(c, t, u, d, lambda: (man(c, GOLU, 430, 1240, 1.42, t, "happy", Q.rest_n(t), Q.give_f(t, .5), col=OUTD, look=(.7, 0), smile=1)), (1.04, 1.12), 960, 575, 5); ask_(c, t, 90, "महीने के ₹1.60", "एक", (("हाँ", "हाँ", GREEN), ("ना", "ना।", RED)), size=170)


@shot(91)
def l91(c, t, u, d):                                            # some tickets are not for a journey
    a = T(91, "घर") - .1
    loc(c, "ticket:station_n", mix(760, 700, u / d), mix(700, 780, u / d), mix(1.35, 1.75, u / d), lambda: (tbl(c, 716, 940, .74, t, .9), lamp_(c, 900, 950, .52, t))); tt(c, "घर बचाने के TICKET", 150, 960, 210, pop(t, a), -2, "#ffe27a", "#7a1010")


@shot(None)
def l99e(c, t, u, d):
    end_card(c, t, u); tkt(c, 960, 456, .27 * pop(u, .4), -6 + 3 * math.sin(t), glow=.5)


SHOTS[-1] = (VO.span[91][1] + .5, l99e)
_e = lambda n: VO.span[n][1] - VO.span[n][0]                    # how long a line lasts
BL = "pop-medium-in"
_TN = [T(53, "टन।"), TN(53, "टन।", 2), TN(53, "टन।", 3)]
_s = lambda n, a, k=4, d=.42, g=.45: tuple((f"footstep_concrete_00{1 + i % 3}", n, a, d * i, g) for i in range(k))

for a_ in (("wind", 1, None, 0, .35, 0, 6), ("cricket", 1, None, 0, .35, 0, 6), ("bass-sub-drop-medium", 1, None, 0, .7), ("wood_hit_03", 1, "बक्सा।", 0, .7), ("creak1", 1, "और उस", 0, .6), ("shimmer-long-bright", 1, "असली", -.1, .9), ("foley-card-slide", 1, "ticket!", 0, .8), ("foley-card-slide", 2, "जेब", 0, .8), ("data-number-land", 2, "पास", 0, .6), ("cinematic-slam-big", 2, "ticket", 0, .7), ("foley-card-slide", 2, "ticket", 0, .8), ("foley-card-slide", 3, "पास भी", 0, .8), ("foley-card-slide", 3, "ख़रीदा!", 0, .8), ("boom-hit-medium", 3, "ख़रीदा!", .3, .8), ("cinematic-drum-big", 4, "झूठ", 0, .9), ("cinematic-slam-big", 5, "घोटाला", 0, .8), ("whoosh-slow-medium", 5, "राज़", 0, .7), ("shimmer-medium-soft", 5, "तो checker", 0, .7), ("stationbell", 5, None, _e(5) + .7, .8), ("cinematic-slam-big", 5, None, _e(5) + .85, .8),
           ("birdsong", 6, None, 0, .5, 0, 4), ("trainrun", 6, None, -1.4, .9, 0, 4.6), ("trainhorn", 6, None, -.6, .45), ("brake", 6, "रुकी,", -.9, .5), ("steam", 6, "रुकी,", .1, .4, 0, 1.4), ("sting-bold-short", 6, "वर्मा", 0, .7), ("data-number-land", 6, "22", 0, .7), ("cinematic-slam-big", 6, "बचा", 0, .8), ("wind", 7, None, 0, .5, 0, 5), ("chain_01", 7, "ताला।", -.1, .8), ("creak2", 7, "अंदर", .1, .6), ("digital-denied", 7, "कोई station", 0, .6), ("digital-denied", 7, "कोई कुली", 0, .6), ("digital-denied", 7, "कोई भी", 0, .7), ("celebration-applause-small", 8, None, .2, .3, 0, 2.6), ("sting-bold-short", 8, "लंबी", 0, .8), ("money-coin-drop", 9, "छुट्टा", 0, .7), (BL, 10, "गोलू", 0, .7), (BL, 10, "26", 0, .6), ("cinematic-slam-big", 10, "तीन", 0, .7), ("cinematic-slam-big", 10, "तीन", .28, .7), ("cinematic-slam-big", 10, "तीन", .56, .8)) + tuple(("data-number-land", 11, "time", .16 * i, .5) for i in range(5)) + (("shimmer-medium-sparkle", 11, "सीटी", 0, .7), ("digital-power-down", 11, "कभी", 0, .5), ("shimmer-medium-soft", 11, "station", 0, .7), ("celebration-applause-small", 12, None, 0, .4, 0, 2.2), ("spring_03", 12, "Station", 0, .6),
           ("cinematic-drum-big", 13, "नक़ली", 0, .8), ("foley-card-slide", 14, "ticket", 0, .8), ("shimmer-long-bright", 14, "रोशनी", -.1, .8), ("whoosh-medium-medium", 14, "नंबर", 0, .6), ("wood_hit_03", 14, "मोहर", 0, .9)) + tuple(("notification-success-clear", 14, w, .3, .45) for w in ("रोशनी", "नंबर", "मोहर")) + (("cinematic-slam-big", 15, "असली", 0, .9), *_s(16, None), ("foley-fabric-slide", 16, "उसने", 0, .6), ("foley-card-slide", 16, "वापस", .1, .7), ("foley-card-slide", 16, "और ticket", .1, .8), ("sting-tech-short", 16, "ख़रीद", 0, .8), ("spring_03", 17, "क्यों?", 0, .5), ("props-page-turn", 19, "diary", 0, .8), ("Pen Writing 3", 19, "गाँव", -.1, .9, 0, 1.6),
           (BL, 20, "सेठ", 0, .7), (BL, 20, "सबसे", 0, .6), ("loop_water_01", 20, "इतने", 0, .3, 0, 2)) + tuple(("Ceramic Bowl 1", 20, "चीनी", .32 + .55 * i, .5) for i in range(4)) + (("Ceramic Bowl 1", 21, "छह...", .1, .6), ("Ceramic Bowl 1", 21, "सात...", .1, .6), ("sting-tech-short", 21, "बस!", 0, .7), ("Ceramic Bowl 1", 21, "एक दाना", 0, .7), ("props-page-turn", 23, "काग़ज़", 0, .6), ("cinematic-slam-big", 23, "पूरा", 0, .7), ("celebration-applause-small", 24, None, .2, .25, 0, 1.4), ("bass-sub-drop-medium", 25, "पहले", 0, .7), ("trainfar", 25, "आख़िरी", 0, .5, 0, 2.6), ("reverse-whoosh-medium-strong", 25, None, _e(25) + .1, .7)):
    fx(*a_)

for a_ in (("birdsong", 26, None, 0, .3, 0, 3), ("Pen Writing 3", 26, "हिसाब", 0, .5, 0, 1), ("data-number-land", 26, "कमाई", 0, .6), ("notification-failure-fall", 26, "बहुत", 0, .6), ("foley-paper-slide", 26, "तो एक", 0, .9), ("cinematic-slam-big", 26, "स्टेशन बंद।", 0, 1.0), ("trainhorn", 27, None, -.4, .4), ("trainrun", 27, None, -.3, .9, 0, 5.4), *_s(27, "और उसके", 9, .19, .5), ("wind", 28, None, 0, .6, 0, 6), ("metal_hit_04", 28, "डिब्बे", 0, .5), ("Good Thunk 1", 28, "बोरियाँ", 0, .6), ("digital-power-down", 28, "घर", 0, .5), ("bass-sub-drop-long", 29, "हमारा", 0, .7), ("props-page-turn", 30, "चिट्ठियाँ", 0, .8), ("foley-paper-slide", 30, "चिट्ठियाँ", .5, .7), ("foley-paper-slide", 30, "अर्ज़ियाँ", 0, .8), ("time-clock-fast", 30, "चार", 0, .6, 0, 2), ("shimmer-long-bright", 30, "जवाब", -.4, .9), ("foley-paper-slide", 31, None, 0, .8), ("shimmer-medium-sparkle", 31, "सकता", 0, .7), ("cinematic-drum-big", 31, "पर एक", 0, .9), (BL, 32, None, .05, .7), (BL, 32, "और हर", 0, .7), ("riser-2s-soft", 32, "40,000", -1.5, .6), ("boom-hit-strong", 32, "40,000", 0, 1.0),
           ("wind", 33, None, 0, .5, 0, 5), ("bass-rumble-medium", 33, None, 0, .5), ("spring_03", 34, "कोई हँसा।", 0, .7), ("sting-bold-short", 35, None, 0, .7), ("celebration-applause-small", 35, "जिन्हें", 0, .3, 0, 2), ("wood_hit_03", 36, None, .1, .6), ("Pen Writing 3", 36, "25,000", 0, .5, 0, .8), ("Pen Writing 3", 36, "40,000", 0, .5, 0, .8), ("time-clock", 36, "कितना", 0, .7, 0, 1.4), ("cinematic-slam-big", 37, "साठ", 0, .9), ("celebration-popper", 37, "साठ", .1, .7), ("celebration-applause-small", 38, "मैं", 0, .4, 0, 2.4), ("money-coins-pour", 39, "चंदा", 0, .8), ("money-coins-pour", 39, "चंदा", .8, .7), ("money-register", 39, "जुटे।", 0, .9), ("writing-wipe", 39, "किसी ने platform", .1, .9), ("writing-wipe", 39, "किसी ने platform", .7, .9), ("foley-paper-slide", 39, "किसी ने दीवारों", .15, .8), ("foley-paper-slide", 39, "किसी ने दीवारों", .5, .8), ("hammer_02", 39, "timetable", 0, .5), ("hammer_01", 40, None, -.35, .7), ("hammer_01", 40, None, -.12, .7), ("digital-denied", 40, "नहीं,", 0, .6), ("notification-success-clear", 40, "train", 0, .6), ("cinematic-slam-big", 40, "बिलकुल", 0, .7),
           *_s(41, None, 6, .36, .4), ("digital-denied", 41, "नहीं", 0, .7), ("wood_hit_03", 41, "बक्सा", 0, 1.0), ("shimmer-medium-sparkle", 41, "बक्सा", .1, .7), ("celebration-popper", 42, "station", 0, .7), ("trainrun", 43, None, 0, .55, 0, 9), ("sting-tech-short", 43, "कौन", 0, .7), ("spring_03", 43, "मुकेश!", 0, .8), ("trainrun", 44, None, 0, .4, 0, 4), ("cinematic-slam-big", 45, "double!", 0, .8), ("money-register", 45, "double!", .1, .8), ("creak1", 46, "बक्सा", 0, .6), ("data-countup-medium", 46, "गिनती", 0, .8), ("money-register", 46, "43,000", 0, 1.0), ("celebration-applause-big", 46, "43,000", .1, .6, 0, 2), ("celebration-popper", 46, "43,000", 0, .8), ("dhol4", 47, None, -.1, .9, 0, 4), ("celebration-applause-big", 47, None, 0, .5, 0, 3), ("Ceramic Bowl 3", 47, "जलेबी", 0, .7), ("sting-tech-short", 47, "एक।", 0, .8)):
    fx(*a_)

for a_ in (("wind", 48, "सब खेतों", 0, .4, 0, 3), ("trainrun", 48, "Train", 0, .5, 0, 3), ("bass-sub-drop-medium", 48, "ख़ाली", 0, .7), ("cinematic-drum-big", 49, None, 0, .7), ("time-clock-fast", 49, "आख़िरी", 0, .8, 0, 2), ("time-clock", 50, None, 0, .8, 0, 4), ("money-coins-pour", 50, "बक्सा", 0, .5), ("data-number-land", 50, "तीन", 0, .6), ("data-number-land", 50, "तीन", .55, .6), ("data-number-land", 50, "तीन", 1.1, .7), (BL, 51, "38,760", 0, .6), ("cinematic-slam-big", 51, "1,240", 0, .9), ("time-clock-fast", 52, None, 0, .7, 0, 4), ("bass-rumble-long", 52, "तब तक", 0, .6), ("chain_02", 52, "और स्टेशन...", .1, .7), ("boom-hit-strong", 52, "फिर", 0, .9), *_s(53, None, 4, .3, .5), ("wind", 54, None, -.8, .6, 0, 5), ("cricket", 54, None, 0, .4, 0, 4), ("digital-power-down", 54, "कोई", 0, .4),
           ("cricket", 55, None, 0, .5, 0, 9), ("shimmer-medium-soft", 55, "एक", -.05, .8), ("shimmer-medium-soft", 55, "फिर दूसरी।", 0, .8), ("shimmer-medium-sparkle", 55, "फिर दस।", 0, .8), ("shimmer-long-bright", 55, "फिर सौ!", 0, 1.0), ("celebration-applause-small", 55, "फिर सौ!", .3, .4, 0, 3), *_s(56, None, 12, .26, .4), ("celebration-applause-small", 56, None, 0, .35, 0, 4), ("foley-fabric-slide", 57, None, 0, .5), ("foley-card-slide", 57, "वही पास", 0, .8), ("cinematic-drum-big", 58, None, 0, .7), ("shimmer-medium-soft", 59, "पास", 0, .6), ("shimmer-long-soft", 59, "ये", 0, .9), ("bass-sub-drop-medium", 60, None, 0, .5), ("foley-paper-slide", 62, "सौ", 0, .8), ("sting-bold-short", 62, "सौ", 0, .6), ("money-coin-drop", 63, "छुट्टा...", 0, .7), ("boom-hit-medium", 64, None, 0, .8), ("spring_03", 64, "छुट्टा", 0, .8), ("money-register", 65, "39,000।", 0, .8), ("money-register", 65, "39,500।", 0, .8), ("money-register", 65, "39,900।", 0, .9), ("heartbeat", 65, "और अब", 0, 1.0, 0, 5), ("digital-power-down", 65, "ख़त्म", 0, .6),
           ("trainfar", 66, None, -.3, .9, 0, 5), ("trainhorn", 66, "रोशनी", .2, .35), ("riser-2s-soft", 67, "आगे", -1.0, .6), ("foley-fabric-slide", 67, "आगे", -.1, .7), ("bass-sub-drop-long", 67, "काले", 0, .8), ("shimmer-medium-soft", 70, "आज", 0, .7), ("money-register", 71, None, 0, 1.0), ("boom-hit-strong", 71, "पूरे!", 0, 1.0), ("celebration-applause-big", 71, "पूरे!", 0, .8, 0, 2.4), ("celebration-popper", 71, "पूरे!", .1, .8), ("trainhorn", 72, "उसी", 0, .5), ("trainrun", 72, "चढ़ा।", -.4, .9, 0, 5), ("celebration-applause-small", 72, None, 0, .4, 0, 4), ("dhol4", 72, "गाते", -.2, .55, 0, 5), ("cricket", 72, "और लालटेन", 0, .4, 0, 5)):
    fx(*a_)
for q in _TN:                                                   # the three strokes themselves
    FX.append(("stationbell", max(0, q - .04), 1.0, 0))

for a_ in (("props-page-turn", 73, "diary", 0, .8), ("writing-wipe", 73, "काटी।", -.35, .8), ("Pen Writing 3", 73, "यहाँ कोई", 0, .9, 0, 1.4), ("Pen Writing 3", 73, "यहाँ पूरा", 0, .9, 0, 2.2), ("time-clock-fast", 74, None, 0, .7, 0, 2.4), ("money-register", 74, "24", 0, .9), ("celebration-applause-small", 74, "24", .1, .4, 0, 1.6), ("metal_falling_01", 75, "पटरी", 0, .8), ("metal_slam_01", 75, "उखड़", 0, .7), ("wind", 75, "दो साल", -.4, .7, 0, 6), ("writing-wipe", 76, "झाड़ता।", -.6, .8), ("writing-wipe", 76, "झाड़ता।", 0, .8), ("wind", 76, None, 0, .4, 0, 6), ("cloth1", 76, "साफ़", -.1, .7), ("wind", 77, None, 0, .4, 0, 4), ("wind", 78, None, 0, .4, 0, 4), ("props-page-turn", 79, None, 0, .7), ("trainhorn", 79, "दूर", .1, .55), ("trainfar", 79, "आवाज़", -.4, .9, 0, 4),
           ("birdsong", 80, None, 0, .5, 0, 5), ("shimmer-long-bright", 80, None, -.2, .7), (BL, 80, "20", 0, .7), (BL, 80, "नौ", 0, .7), (BL, 80, "चमकती", 0, .7), ("bass-sub-drop-medium", 80, "और लकड़ी", 0, .6), ("celebration-applause-big", 81, None, 0, .4, 0, 5), ("wood_hit_03", 81, "वही", 0, .6), ("celebration-applause-small", 82, None, 0, .3, 0, 3), *_s(82, None, 6, .42, .5), ("sting-warm-short", 82, "वर्मा", 0, .8), ("clothflap", 82, "और गोलू", .1, .7), ("shimmer-long-soft", 83, "Station", 0, .8), ("foley-fabric-slide", 84, None, .2, .6), ("shimmer-medium-sparkle", 84, "वही", 0, .8), ("whistle", 85, None, -1.45, 1.0), ("trainhorn", 85, None, -.35, .7), ("trainrun", 85, None, .1, .9, 0, 6), ("celebration-applause-big", 85, None, -.2, .7, 0, 3.4), ("celebration-popper", 85, None, 0, .8), ("shimmer-long-soft", 85, "वही", 0, .9),
           ("cinematic-drum-big", 86, None, 0, .8), (BL, 86, "राजस्थान", 0, .7), (BL, 86, "रशीदपुरा", 0, .7), (BL, 86, "2004-05", 0, .7), ("data-number-land", 87, None, .05, .6), (BL, 87, "गाँव वाले", 0, .7), ("money-register", 87, "40,000", 0, .7), ("money-coins-pour", 87, "पाँच लाख", 0, .6), (BL, 87, "क़रीब", 0, .7), (BL, 88, None, .05, .6), ("foley-card-slide", 88, "ticket सच", 0, .7), ("foley-card-slide", 88, "और जिनके", 0, .7), ("shimmer-medium-sparkle", 88, "वो भी", 0, .7), (BL, 89, "गोलू,", 0, .6), (BL, 89, "सेठ", 0, .6), (BL, 89, "वर्मा", 0, .6), (BL, 89, "लालटेन", 0, .6), ("cinematic-slam-big", 89, "कल्पना", 0, .8), ("cinematic-slam-big", 89, "असली", 0, .9), (BL, 90, "एक", 0, .7), (BL, 90, "हाँ", 0, .7), (BL, 90, "ना।", 0, .7), (BL, 90, "Comment", 0, .7), ("cricket", 91, None, 0, .5, 0, 7), ("shimmer-long-bright", 91, "घर", 0, .9)):
    fx(*a_)


def mix_film(out):
    m = score.Score(END + 1); E_ = lambda n: VO.span[n][1]
    m.mystery(.05, T(2) - .3); m.sneak(T(2) - .1, T(2, "ticket") - .15, .32); m.hit(T(2, "ticket"), 1.0); m.sneak(T(3), T(3, "ख़रीदा!") - .1, .24); m.hit(T(3, "ख़रीदा!") + .3, 1.2); m.mystery(T(4) - .1, T(5) - .3); m.sneak(T(5), T(5, "पर जब") - .1, .30); m.tender(T(5, "पर जब"), E_(5) + .4); m.hit(E_(5) + .85, 1.4); m.folk(E_(5) + 1.2, T(6) - .3, .20, 1.2)
    m.folk(T(6), T(6, "22") - .2, .25, .9); m.sneak(T(6, "22") - .1, T(7) - .4, .28); m.mystery(T(7) - .2, T(8) - .3); m.folk(T(8) - .1, T(10, "Station") - .2, .23, 1.0); m.playful(T(10, "Station"), T(11) - .2, .28); m.playful(T(11), T(11, "गले") - .1, .20); m.tender(T(11, "गले"), T(12) - .3); m.playful(T(12), T(13) - .4, .22); m.sneak(T(13) - .2, T(15) - .3, .30); m.mute(T(15) - .25, T(15)); m.hit(T(15, "असली"), 1.2)
    m.folk(T(16) - .2, T(16, "और ticket") - .1, .26, .8); m.hit(T(16, "ख़रीद"), 1.0); m.sneak(T(17), T(19) - .3, .36); m.mystery(T(19) - .1, T(20) - .4); m.playful(T(20) - .2, T(20, "इतने") - .2, .28); m.sneak(T(20, "इतने"), T(21) - .2, .275); m.playful(T(21, "बस!"), T(22) - .3, .26); m.sneak(T(22), T(25) - .3, .34); m.mystery(T(25), E_(25) + .5)
    m.tender(T(26) - .6, T(26, "रेलवे") - .2, .8, .9); m.sneak(T(26, "रेलवे"), T(26, "तो एक") - .1, .36); m.mute(T(26, "तो एक"), T(26, "स्टेशन बंद।") - .1); m.hit(T(26, "स्टेशन बंद।"), 1.5); m.sad(T(27) - .3, T(28) - .4); m.sad(T(28) - .1, T(29) - .3); m.sad(T(29), T(30) - .3); m.sneak(T(30), T(30, "और फिर") - .1, .30); m.bright(T(30, "और फिर"), T(31, "पर एक") - .15, .8); m.mute(T(31, "पर एक") - .1, T(31, "पर एक")); m.hit(T(31, "पर एक"), 1.1); m.mystery(T(32), T(32, "40,000") - .2); m.hit(T(32, "40,000"), 1.6)
    m.mystery(T(33) - .1, T(34, "कोई हँसा।") - .1); m.playful(T(35) - .1, T(36) - .3, .22); m.sneak(T(36), T(37) - .3, .28); m.mute(T(37) - .2, T(37, "साठ") - .1); m.hit(T(37, "साठ"), 1.2); m.playful(T(38) - .2, T(39) - .3, .24); m.folk(T(39) - .1, T(41, "पर उसके") - .1, .20, 1.1); m.playful(T(41, "पर उसके"), T(41, "तो उसने") - .1, .30); m.folk(T(41, "तो उसने"), T(43) - .4, .22, 1.0)
    m.sneak(T(43) - .1, T(43, "मुकेश!") - .15, .26); m.hit(T(43, "मुकेश!"), 1.0); m.playful(T(44) - .1, T(46) - .3, .24); m.sneak(T(46), T(46, "43,000") - .2, .22); m.hit(T(46, "43,000"), 1.3); m.folk(T(46, "43,000") + .3, T(47, "और सेठ") - .1, .19, 1.3); m.playful(T(47, "और सेठ"), T(47, "एक।") - .1, .26); m.mute(T(47, "एक।") - .1, T(47, "एक।") + .5); m.playful(T(47, "एक।") + .5, T(48) - .8, .26)
    m.mystery(T(48) - .5, T(49) - .3); m.chase(T(49), T(50) - .2, .24, .7); m.sneak(T(50), T(51) - .4, .34); m.mute(T(51) - .3, T(51)); m.sad(T(51), T(52) - .3); m.chase(T(52), T(52, "फिर") - .15, .24, .9); m.hit(T(52, "फिर"), 1.4); m.mute(T(53) - .3, T(54) - .5); m.sad(T(54) - .3, T(55) - .5); m.mute(T(55) - .5, T(55, "एक") - .1)
    m.tender(T(55, "एक") - .05, T(55, "फिर दस।") - .1, .9, .70); m.bright(T(55, "फिर दस।"), E_(56) + .3, 1.2, .24); m.sneak(T(57) - .2, T(58) - .2, .36); m.sneak(T(58), T(59) - .5, .44); m.mute(T(59) - .5, T(59)); m.tender(T(59), T(61) - .5, 1.0, .80); m.tender(T(61) - .2, T(62) - .4, .9, .92); m.playful(T(62) - .1, T(63) - .3, .30); m.mute(T(63) - .2, T(64) - .1); m.playful(T(64), T(65) - .3, .20)
    m.sneak(T(65), T(65, "और अब") - .1, .22); m.mystery(T(65, "और अब"), T(66) - .4); m.chase(T(66) - .1, T(67) - .2, .22, .9); m.mystery(T(67), T(68) - .5); m.mute(T(68) - .5, T(69) - .1); m.tender(T(70) - .3, T(71) - .3, 1.0, .86); m.hit(T(71), 1.2); m.hit(T(71, "पूरे!"), 1.4); m.bright(T(71, "पूरे!") + .2, T(72, "और लालटेन") - .1, 1.3, .20); m.folk(T(72, "और लालटेन"), T(73) - .4, .24, 1.2)
    m.tender(T(73) - .1, T(73, "यहाँ पूरा") - .1, .9, .84); m.bright(T(73, "यहाँ पूरा"), T(74) - .4, 1.0, .26); m.folk(T(74) - .1, T(75) - .5, .21, 1.1); m.sad(T(75) - .2, T(76) - .3); m.sad(T(76), T(77) - .3); m.sneak(T(77), T(78) - .3, .44); m.tender(T(78) - .1, T(79) - .5, .8, .92); m.mystery(T(79) - .2, T(79, "दूर") - .1); m.bright(T(79, "दूर") + .6, T(80, "और लकड़ी") - .2, 1.1, .235); m.sad(T(80, "और लकड़ी"), T(81) - .3)
    m.sad(T(81), T(82) - .3); m.tender(T(82) - .1, T(83) - .3, 1.0, .80); m.mute(T(83) - .3, T(83)); m.tender(T(83), T(84) - .3, 1.1, .92); m.tender(T(84) - .1, T(85) - 1.6, 1.0, .84); m.mute(T(85) - 1.55, T(85) - .75); m.bright(T(85) - .7, T(85, "और वर्मा") - .1, 1.5, .19); m.tender(T(85, "और वर्मा"), E_(85) + 1.4, 1.1, .84)
    m.mystery(T(86) - .5, T(87) - .3); m.sneak(T(87), T(88) - .3, .34); m.folk(T(88) - .1, T(89) - .4, .27, .8); m.playful(T(89), T(89, "पर 40,000") - .1, .28); m.hit(T(89, "असली"), 1.2); m.folk(T(90) - .2, T(91) - .5, .25, .9); m.tender(T(91) - .2, E_(91) + .4, 1.0, .86); m.folk(E_(91) + .6, END - .6, .21, 1.2)
    sound_mix(out, VO.y, FX, np.tanh(2.6 * m.done()) * .60, END, .52, 2.6)
