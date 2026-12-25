# The beaver story, chapters 9 and 10: a living valley, a lost film, a green line, and what is real. Runs inside beaver_full.py.


# ---------- 9. one year later, sixty-five years later, seventy years later
@shot(79)
def j79(c, t, u, d):
    a = T(79, "और जो") - .1
    if t < a:
        def go():
            x, p, g = steps(-60, 1060, T(79) - .5, a + .5, t, .66); act(c, HAR, x, 985, .66, t, SUN, **{**MOOD["calm"], **p})
        loc(c, "beaver:trail", mix(760, 980, u / 3), 600, mix(1.06, 1.14, u / 3), go)
        cap_card(c, "एक साल बाद", u, 3.4, 1200, 170, 110)
    else:
        w = t - a; loc(c, "beaver:trail", 960, 540, mix(1.12, 1.26, w / 3), lambda: man(c, HAR, 780, 1290, 1.72, t, "stun" if t > T(79, "यक़ीन") - .3 else "calm", Q.rest(t), col=SUN, look=(.6, -.1)), 0, 5)


@shot(80)
def j80(c, t, u, d):                                            # everything lives
    a = T(80, "सूखी") - .1
    P_ = lambda w: pop(t, T(80, w) - .05)
    def go():
        k = P_("मछलियाँ।")
        if k > .5:
            for i in range(3):
                q = ((t - T(80, "मछलियाँ।")) * .6 + i * .33) % 1; c.save(); c.translate(880 + 230 * i + 50 * q, 590 - 170 * math.sin(math.pi * q)); c.rotate(-.9 + 1.9 * q); thing(c, TROUT, 0, 0, .55); c.restore()
        fig(c, LODGE, 1330, 640, .62 * P_("हर"), 0, 0, sway=0); fig(c, LODGE, 760, 596, .40 * P_("जगह..."), 0, 0, sway=0)
        fig(c, DAM, 1010, 742, 1.0 * P_("बाँध।"), 0, 0, sway=0)
        if t > T(80, "तालाब।"):
            for i in range(3):
                fig(c, DUCK, 620 + 190 * i + 14 * (t - T(80)), 560 + 26 * (i % 2), .40, 0, 0, sway=0)
        fig(c, LODGE, 1330, 990, 1.25 * P_("बीवर"), 0, 0, sway=0)
        if t > a - .4:
            fig(c, JSIT, 1330, 722, 1.05 * pop(t, a - .4), t, 0, True, sway=.6)
            for i, x in enumerate((1010, 1130, 1590)):
                fig(c, YBABY, x, 1000 - 12 * abs(math.sin(t * 5 + i)), .95 * pop(t, a - .1 + .15 * i), t, i, i == 2)
        act(c, HAR, 330, 1010, .66, t, SUN, **{**MOOD["warm"], **Q.rest(t), "look": (.8, .2)})
    birds(c, t, 0, 0, 0)
    loc(c, "beaver:valley2", mix(900, 970, ez(t, a, VO.span[80][1])), mix(600, 630, u / d), mix(1.03, 1.15, ez(t, a, VO.span[80][1])), go); birds(c, t, 420, 130, 6, 1.8)
    tt(c, "ज़िंदा वादी!", 190, 960, 190, pop(t, T(80, "ज़िंदा") - .05), -2, "#8af0a8", "#0a3018")


@shot(81)
def k81(c, t, u, d):                                            # the film is gone
    a, b = T(81, "पर वो") - .1, T(81, "पूरे 65") - .1
    sky(c, (.06, .05, .06), (.17, .13, .11)); ground(c, 900, (.20, .15, .11), (.09, .07, .05))
    q = ez(t, T(81, "ग़ायब") - .1, T(81, "ग़ायब") + .6)
    if t < b:
        fl = (.86 + .14 * math.sin(t * 47)) * (1 - q)
        c.move_to(560, 560); c.line_to(980, 190); c.line_to(980, 830); c.close_path(); c.set_source_rgba(1, .96, .8, .18 * fl); c.fill()
        box(c, 980, 180, 860, 660, 8, (.93 * fl + .05, .91 * fl + .05, .84 * fl + .05), INK, 10)
        if q < .9:
            c.save(); c.rectangle(985, 185, 850, 650); c.clip(); c.push_group(); tint(c, lambda: (c.rectangle(985, 185, 850, 650), c.set_source_rgb(.78, .74, .64), c.fill(), drop_(c, 1410, 150 + 34 * ((t * .5) % 1), 1.15, t, 0, 1, (0, 0), True, 6)), (.52, .40, .24, .34)); c.pop_group_to_source(); c.paint_with_alpha(1 - q)
            for i in range(4):
                X = 985 + (i * 263 + int(t * 12) * 97) % 850; c.move_to(X, 185); c.line_to(X, 835); c.set_source_rgba(1, 1, 1, .30 * (1 - q)); c.set_line_width(2); c.stroke()
            c.restore()
        fig(c, PROJ, 420, 930, 2.3, 0, 0, sway=0, rot=.25 * math.sin(t * 40))
        if q > .2:
            tt(c, "ग़ायब!", 260, 1410, 500, pop(t, T(81, "ग़ायब") + .1), -4, "#ffffff", "#7a1010")
    else:
        w = ez(t, b, VO.span[81][1]); y = int(mix(1950, 2015, w)); tt(c, str(y), 420, 960, 440, 1 + .02 * math.sin(t * 30) * (w < 1), 0, "#ffe27a", "#3a1408"); tt(c, "65 साल", 170, 960, 760, pop(t, T(81, "65")), 0, "#ffffff", "#7a1010")


@shot(82)
def k82(c, t, u, d):                                            # who would believe it
    a = T(82, "बिलकुल") - .1
    if t < a:
        def go():
            for s, x, k, i in ((LADYL, 460, 2.0, 0), (CLERK, 1420, 2.0, 1)):
                fig(c, s[0], x, 1050 - 12 * abs(math.sin(t * 9 + i)), k, 0, 0, i == 0, rot=2.4 * math.sin(t * 10 + i), sway=0)
            fig(c, HIST[1], 960, 1060, 1.70, t, 2)
        loc(c, "beaver:archive", 960, 580, mix(1.04, 1.12, u / 3), go, 0, 3)
        bubble(c, "बीवर? पैराशूट?!", 960, 120, pop(t, T(82, "हँसते")), -1, 84)
    else:
        tea(c, t, u, d, lambda: man(c, SETH, 980, 1290, 1.72, t, "doubt", Q.belly_n(SETH, t), Q.rest_f(t), col=SUN), (1.10, 1.16), 960, 560, 6); stamp(c, "झूठ!", 1450, 330, t - a - .1, -10, RED, 170)


@shot(83)
def k83(c, t, u, d):                                            # wrong label
    a = T(83, "कहीं") - .1; b = T(83, "ग़लत") - .1
    if t < b - .3:
        def go():
            fig(c, HIST[0], 960, 1050, mix(2.0, 2.15, u / d), t, 1, sway=.7)
        loc(c, "beaver:archive", 960, 570, mix(1.04, 1.22, u / d), go)
        cap_card(c, "2015", u, 2.4, 420, 180, 130); tt(c, "मिल गई!", 180, 1480, 230, pop(t, T(83, "मिली।") - .05) * (1 - ez(t, a, a + .2)), -3, "#8af0a8", "#0a3018")
        k = pop(t, T(83, "मिली।") - .1)
        if k > .03 and t < a:
            confetti(c, t, 40)
    else:
        w = t - b + .3; loc(c, "beaver:archive", 1000, 520, 1.5, None, 0, 7, .8)
        c.save(); c.translate(960, 500); c.scale(3.6 + .1 * w, 3.6 + .1 * w); c.rotate(.02 * math.sin(t * 2)); thing(c, CAN, 0, 0, 1); c.save(); c.scale(.62, .62); c.set_source_rgb(.22, .16, .12); c.set_line_width(5); c.set_line_cap(RND)
        for y, a0, a1 in ((-24, -44, 40), (0, -52, 50), (24, -40, 34)):
            c.move_to(a0, y)
            for q in range(1, 9):
                c.line_to(mix(a0, a1, q / 8), y + (5 if q % 2 else -5))
            c.stroke()
        c.restore(); c.restore()
        stamp(c, "ग़लत नाम!", 1500, 300, t - T(83, "ग़लत"), 9, RED, 130)


@shot(84)
def k84(c, t, u, d):
    a = T(84, "और film") - .1
    stall(c, t, u, d, "stun", "happy", (Q.belly_n(SETH, t), Q.rest_f(t)), (Q.rest_n(t), Q.give_f(t, lv(t))), None, 84)
    k = pop(t, T(84, "बीवर") - .1); thing(c, YSIT, 800, 300, 1.1 * k) if k > .03 else None
    k = pop(t, a); thing(c, CAN, 1110, 300, 1.25 * k, 6 * math.sin(t * 3)) if k > .03 else None
    chip(c, "दोनों ग़लत पते पर", 960, 130, pop(t, T(84, "भी!")), GOLD, 90)


@shot(85)
def k85(c, t, u, d):
    a = T(85, "पर मुझे") - .1
    tea(c, t, u, d, lambda: man(c, SETH, 1000, 1290, 1.70, t, "calm" if t < a else "firm", Q.belly_n(SETH, t), Q.give_f(t, lv(t)), say=85, col=SUN, flip=True), (1.08, 1.2), 960, 560, 6)


@shot(86)
def k86(c, t, u, d):
    tea(c, t, u, d, lambda: man(c, GOLU, 860, 1290, 1.70, t, "firm", Q.rest_n(t), Q.finger_f(t, lv(t)), say=86, col=(.2, .1, .1, .12), brow=(6, -4), smile=0), (1.12, 1.24), 960, 560, 6, .82)


def embers(c, t, n=46, a=1.0):
    for i in range(n):
        v = (t * (.10 + .05 * (i % 4)) + i * .137) % 1; X = (i * 211 + 60 * math.sin(t * 1.3 + i)) % 1960; c.arc(X, 1100 - 1150 * v, 2 + 4 * (i % 3), 0, 7); c.set_source_rgba(1, .55 + .3 * (i % 2), .15, a * (1 - v) * .9); c.fill()


@shot(87)
def l87(c, t, u, d):                                            # the fire
    a = T(87, "65,000") - .15
    loc(c, "beaver:fire", 960, mix(560, 460, u / d), mix(1.04, 1.18, u / d)); c.set_source_rgba(1, .30, .05, .08 + .06 * math.sin(t * 7) + .04 * math.sin(t * 17)); c.paint(); embers(c, t)
    cap_card(c, "2018, एक दूसरी वादी", u, 3.6, 960, 160, 96)
    if t > a:
        n = int(65 * ez(t, a, a + .9)); tt(c, f"{n},000 एकड़", 210, 960, 420, pop(t, a), 0, "#ffffff", "#3a0a04"); q = ez(t, T(87, "राख।") - .1, T(87, "राख।") + 1.2); tt(c, "राख", 190, 960, 700, pop(t, T(87, "राख।") - .05), 0, "#b8b0a8", "#1a1614"); dark(c, .55 * ez(t, VO.span[87][1] - .1, VO.span[87][1] + .6))


@shot(88)
def l88(c, t, u, d):                                            # black, and one green line
    a = T(88, "बस") - .15; q = ez(t, a + .2, T(88, "लकीर।") + .2)
    V = (960, mix(880, 560, ez(u, 0, d)), mix(1.35, 1.04, ez(u, 0, d)))
    loc(c, "beaver:burnt0", *V)
    if q > 0:                                                   # the green runs up from the ponds
        c.save(); g = cairo.LinearGradient(0, 1080, 0, 0); g.add_color_stop_rgba(max(0, q * 1.25 - .25), 0, 0, 0, 1); g.add_color_stop_rgba(min(1, q * 1.25), 0, 0, 0, 0 if q < 1 else 1); c.push_group(); loc(c, "beaver:burnt", *V); k = c.pop_group(); c.set_source(k); c.mask(g); c.restore()
    for i in range(26):
        v = (t * .07 + i * .131) % 1; c.arc((i * 173 + 50 * math.sin(t + i)) % 1940, 1100 * v, 2.5, 0, 7); c.set_source_rgba(.8, .78, .75, .5); c.fill()
    light(c, GLOW, 960, 560, 11 * q, .20 * q)


@shot(89)
def l89(c, t, u, d):
    q = ez(u, 0, d)
    loc(c, "beaver:burnt", mix(960, 1010, q), mix(620, 900, q), mix(1.15, 2.1, q), lambda: (fig(c, YSWIM, mix(960, 1040, q), 938, .32, t, 0, sway=.5), None))
    tt(c, "बीवर के तालाब", 150, 960, 190, pop(t, T(89, "बीवर") - .1), 0, "#8af0a8", "#0a3018")


@shot(90)
def l90(c, t, u, d):                                            # they knew how to save a home
    a = T(90, "वही") - .1
    def go():
        fig(c, LODGE, 1130, 640, .75, 0, 0, sway=0); fig(c, JSWIM, mix(560, 820, u / d), 600, .62, t, 0, sway=.7)
        fig(c, YSIT, 620, 1000, 1.55, t, 1, sway=.6); fig(c, JSIT, 1010, 1005, 1.65, t + 1, 0, True, sway=.6)
        for i, x in enumerate((790, 880)):
            fig(c, YBABY, x, 1010, .95, t + i, i, i == 1)
    loc(c, "beaver:evening", mix(960, 880, ez(u, 0, d)), mix(560, 720, ez(u, 0, d)), mix(1.04, 1.42, ez(u, 0, d)), go)
    c.set_source_rgba(1, .72, .34, .08); c.paint(); light(c, GLOW, 1400, 330, 11, .22)


@shot(91)
def l91(c, t, u, d):                                            # two teas
    a = T(91, "पैसे...") - .15
    def go():
        man(c, SETH, 1080, 1290, 1.66, t, "cry", Q.belly_n(SETH, t), Q.rest_f(t) if t < a else Q.give_f(t, lv(t)), say=91, col=SUN, flip=True, tears=2, smile=.25 if t > a else -.3)
        if t > a:
            k = pop(t, a); box(c, 300, 872, 470 * max(.05, k), 44, 8, (.45, .27, .15), INK, 7); glass(c, 430, 770, 1.42 * k, t); glass(c, 640, 770, 1.42 * pop(t, a + .15), t + 1)
    tea(c, t, u, d, go, (1.06, 1.18), 900, 580, 5)


# ---------- 10. what is real
CARDS = ((.09, .11, .16), (.17, .22, .33))


@shot(92)
def m92(c, t, u, d):
    a = T(92, "76") - .15
    paper(c, t, CARDS)
    if t < a:
        tt(c, "असली कहानी", 200, 960, 230, pop(t, T(92) - .4), 0, "#ffe27a", NOTEXT); chip(c, "1948", 500, 520, pop(t, T(92, "1948,") - .1), RED, 130, "#ffffff", -3); chip(c, "Idaho, America", 1300, 520, pop(t, T(92, "Idaho") - .2), BLUE, 120, "#ffffff", 3); fig(c, YSIT, 960, 1000, 1.5, t, 0)
    else:
        facts(c, t, 92, (("76 बीवर, पैराशूट से", "76"), ("टहनियों का डिब्बा", "टहनियों"), ("Truck की tube", "truck"), ("75 सही सलामत", "75"), ("65 साल बाद मिली film", "65")), ("दर्ज है", "दर्ज", 1600, 480), 700, 130, 170, 82, 1120)


@shot(93)
def m93(c, t, u, d):                                            # his real name
    a = T(93, "और हाँ,") - .1
    paper(c, t, ((.16, .12, .09), (.34, .26, .18)))
    c.save(); c.translate(560, 520); c.rotate(math.radians(-4 + .6 * math.sin(t))); k = pop(t, T(93) - .1); c.scale(max(.03, k), max(.03, k)); box(c, -330, -390, 660, 800, 8, (.96, .94, .88), INK, 7); c.rectangle(-290, -350, 580, 600); c.set_source_rgb(.62, .58, .50); c.fill_preserve(); c.save(); c.clip(); tint(c, lambda: fig(c, JSIT, 0, 250, 2.4, t, 0, sway=.5), (.45, .36, .24, .40)); c.restore(); c.set_source_rgb(*INK); c.set_line_width(5); c.rectangle(-290, -350, 580, 600); c.stroke(); tt(c, "Geronimo" if t > T(93, "Geronimo।") - .1 else "?", 88, 0, 326, 1, 0, "#2a1a10", "#ffffff", 1, 0); c.restore()
    if t < a:
        tt(c, "बूढ़ा बीवर: सच्चा!", 120, 1340, 330, pop(t, T(93, "सच्चा")), 0, "#8af0a8", "#0a3018")
    else:
        fig(c, OPENED, 1360, 900, 1.2, 0, 0, sway=0); q = ez(t, a, T(93, "बैठने") - .1); waddle(c, (JW1, JW2), mix(1900, 1400, q), 905, 1.3, t, True, 1.8) if q < 1 else fig(c, JCURL, 1365, 895, 1.32, t, 0); tt(c, "ये भी सच!", 150, 1360, 300, pop(t, T(93, "सच में") - .1), -3, "#ffe27a", "#7a1010")


@shot(94)
def m94(c, t, u, d):                                            # and what we made up
    a = T(94, "असली") - .1
    def go():
        act(c, HAR, 480, 1010, .64, t, SUN, **{**MOOD["warm"], **Q.rest(t)}); fig(c, JSIT, 800, 1010, 1.2, t, 1); fig(c, FARM[0], 1130, 1020, 1.45, t, 2); fig(c, YREACH, 1500, 1010, 1.35, t, 3); pilotcap(c, 1530, 1010 - 309 * 1.35 + 44, .62)
    loc(c, "beaver:airfield", 960, 600, mix(1.03, 1.10, u / d), go, 0, 2)
    stamp(c, "हमारी कल्पना", 960, 170, t - T(94, "कल्पना"), -3, RED, 130) if t < a else chip(c, "असली team ने ख़तरा पहले ही पकड़ा", 1060, 96, pop(t, a + .1), GREEN, 72)


@shot(95)
def m95(c, t, u, d):
    paper(c, t, CARDS)
    for x, h, s, w, col in ((520, "1948", "पैराशूट वाले बीवर", None, (.16, .40, .66)), (1400, "2018", "दूसरी वादी के बीवर", "2018", (.72, .24, .10))):
        k = pop(t, T(95, w) - .1)
        if k > .03:
            c.save(); c.translate(x, 480); c.scale(k, k); box(c, -390, -330, 780, 660, 24, (.96, .94, .87), INK, 8); box(c, -390, -330, 780, 150, 24, col, INK, 8, 0); tt(c, h, 120, 0, -254, 1, 0, "#ffffff", NOTEXT, 1, 5); tt(c, s, 72, 0, 262, 1, 0, "#1b2a5a", "#ffffff", 1, 0)
            c.save(); c.rectangle(-380, -176, 760, 380); c.clip(); drop_(c, 0, -168, .62, t, 0, 1, (0, 0), True, 5) if x < 900 else (fig(c, LODGE, 90, 180, .95, 0, 0, sway=0), fig(c, YSIT, -210, 190, 1.2, t, 0)); c.restore(); c.restore()
    k = pop(t, T(95, "नहीं") - .1); tt(c, "अलग!", 130, 960, 480, k, -6, "#ffffff", "#7a1010")


@shot(96)
def m96(c, t, u, d):
    loc(c, "beaver:airfield", 960, 560, 1.10, lambda: man(c, HAR, 400, 1230, 1.34, t, "warm", Q.rest_n(t), Q.give_f(t, .3), col=SUN), 0, 5, .95)
    ask_(c, t, 96, "आप क्या चुनते?", "क्या", (("खच्चर", "खच्चर...", GOLD), ("पैराशूट", "पैराशूट?", GREEN)))
    k = pop(t, T(96, "खच्चर...") + .1); fig(c, MULE, 1660, 500, .55 * k, t, 0, True, sway=.3) if k > .03 else None
    k = pop(t, T(96, "पैराशूट?") + .1); drop_(c, 1690, 500, .46 * k, t, 0, 1, (0, 0), True, 7) if k > .03 else None


@shot(97)
def m97(c, t, u, d):                                            # tea for three
    def go():
        man(c, GOLU, 330, 1235, 1.24, t, "happy", Q.rest(t), col=SUN, look=(.6, 0), smile=.9); man(c, SETH, 1610, 1235, 1.26, t, "happy", Q.belly_n(SETH, t), Q.rest_f(t), col=SUN, flip=True, look=(.6, .1))
        fig(c, JCURL, 960, 1000, 1.75, t, 0, sway=.6); glass(c, 960, 880, .95, t)
    tea(c, t, u, d, go, (1.02, 1.12), 960, 580)


@shot(None)
def m99e(c, t, u, d):
    end_card(c, t, u)
    drop_(c, 960, 250, .60, t, 0, 1, (0, 0), True, 6)


SHOTS[-1] = (VO.span[97][1] + .5, m99e)

for a_ in (("wind", 1, None, 0, .5, 0, 8), ("propplane", 1, None, 0, .55, 0, 7), ("creak1", 1, "दरवाज़ा", 0, .8), ("whoosh-fast-medium", 1, "गिरा", -.2, .9), ("clothflap", 2, None, .1, .9), ("boom-hit-medium", 2, "खुलता", 0, .7), ("bass-sub-drop-medium", 2, "दो", 0, .8), ("pop-medium-in", 2, "झाँकती", -.1, .7), ("digital-denied", 3, "नहीं", 0, .5), ("cinematic-drum-big", 3, "दो", 0, .8), ("data-countup-medium", 4, None, 0, .6), ("boom-hit-medium", 4, "जानवर...", .3, .7), ("footstep_concrete_001", 5, None, .3, .5), ("footstep_concrete_002", 5, None, .9, .5), ("Good Thunk 1", 5, "बैठने", .1, .8), ("cinematic-slam-big", 5, None, VO.span[5][1] + .85 - VO.span[5][0], .8),
           ("impact-heavy-hard", 6, None, 0, .7), ("props-page-turn", 7, "report", -.2, .7), ("Ceramic Bowl 1", 8, "चाय", 0, .6), ("cinematic-slam-big", 8, "चाय", .2, .5), ("shimmer-medium-soft", 9, "रोए...", 0, .5), ("birdsong", 10, None, 0, .5, 0, 6), ("sting-warm-short", 10, "बीवर।", 0, .8), ("data-number-land", 11, "एक", 0, .7), ("chew", 11, "और", 0, .9, 0, 3.0), ("creak2", 11, "गिरा", -.3, .8), ("impact-heavy-hard", 11, "गिरा", .75, .9), ("hammer_01", 12, None, .4, .6), ("hammer_03", 12, None, .9, .6), ("loop_water_01", 12, None, 0, .5, 0, 6), ("pop-medium-in", 12, "अपना", 0, .7),
           ("hammer_01", 13, "घर", -.4, .6), ("hammer_03", 13, "घर", 0, .6), ("hammer_01", 13, "घर", .4, .6), ("chew", 13, "और", 0, .7, 0, 1.6), ("creak1", 13, "और", .4, .7), ("impact-heavy-hard", 13, "और", 1.0, .7), ("impact-heavy-hard", 13, "और", 1.5, .7), ("boom-hit-medium", 14, None, 0, .6), ("sting-tech-short", 15, "अफ़सर", -.1, .6), ("foley-fabric-slide", 15, "जेब", 0, .6), ("engine", 15, "गाड़ी", 0, .4, 0, 2), ("shimmer-medium-sparkle", 15, "कबाड़ी", 0, .7), ("wind", 17, "पहली...", 0, .5, 0, 4), ("loop_water_01", 18, None, 0, .7, 0, 6), ("splash_01", 18, "मछलियाँ", 0, .6), ("splash_02", 18, "मछलियाँ", .7, .6), ("birdsong", 18, "चिड़ियाँ", -.2, .7, 0, 4), ("foley-paper-slide", 19, "ग़लत", 0, .7), ("bass-sub-drop-medium", 20, "दूर...", 0, .7), ("wind", 20, "दूर...", 0, .5, 0, 6), ("Pen Writing 3", 20, "पर", 0, .7, 0, 1.2), ("digital-denied", 20, "सड़क", 0, .8)):
    fx(*a_)

for a_ in (("engine", 21, "truck,", -.2, .5, 0, 1.6), ("footstep_concrete_000", 21, "घोड़े", 0, .5), ("footstep_concrete_002", 21, "घोड़े", .3, .5), ("time-clock-fast", 21, "और कई", 0, .6, 0, 2), ("splash_01", 22, None, .1, .5), ("steam", 22, "धूप", 0, .3, 0, 3), ("notification-failure-low", 22, "बीमार", 0, .7), ("donkey", 23, "खच्चर!", .1, .5), ("lock_01", 23, "अंदर", 0, .8), ("impact-heavy-hard", 23, "अजीब", 0, .6), ("donkey", 23, "बिदक", 0, .8), ("whoosh-medium-hard", 23, "बिदक", .1, .8), ("Good Thunk 1", 24, None, .1, .9), ("Good Thunk 1", 24, None, .5, .8), ("spring_03", 24, "झाड़ी", 0, .8), ("bass-sub-drop-long", 25, None, 0, .7), ("wind", 25, None, 0, .45, 0, 7), ("crow", 26, "कोई", .3, .25),
           ("wind", 27, "सर्दी", 0, .6, 0, 4), ("bell_01", 27, "सर्दी", 0, .5), ("creak2", 28, "और तभी...", 0, .8), ("Good Thunk 1", 28, "सिर", 0, 1.0), ("spring_03", 28, "सिर", .1, .7), ("foley-fabric-slide", 29, None, .2, .8), ("clothflap", 29, "पैराशूट।", -.1, 1.0), ("shimmer-long-bright", 29, "पैराशूट।", .1, .8), ("shimmer-medium-sparkle", 30, "बीवर", 0, .7),
           ("time-clock", 31, "पूरे", 0, .9, 0, 3), ("cricket", 31, "सन्नाटा।", -.2, .6, 0, 1.6), ("spring_03", 32, "पायलट", 0, .6), ("celebration-applause-small", 33, None, 0, .3, 0, 2), ("foley-paper-slide", 33, "काग़ज़", 0, .8), ("data-number-land", 34, "2", 0, .7), ("data-number-land", 34, "16", 0, .7), ("data-number-land", 34, "12", 0, .7), ("money-register", 34, "30", 0, .8), ("props-page-turn", 35, None, 0, .7), ("money-register", 35, "साढ़े", 0, .7), ("notification-success-warm", 36, None, 0, .6), ("boom-hit-medium", 36, "साबित", 0, .6),
           ("Good Thunk 1", 37, None, .3, .7), ("wind", 37, "वहाँ", 0, .6, 0, 4), ("sting-tech-short", 38, "ज़बरदस्त", 0, .8), ("foley-fabric-slide", 38, "टहनियों", -.2, .8), ("pop-medium-in", 39, None, 0, .7), ("pop-medium-in", 39, "भूख", 0, .7), ("chew", 39, "दीवार", 0, .8, 0, 1.2), ("celebration-popper", 39, "डिब्बा", 0, .7), ("celebration-applause-big", 40, None, 0, .5, 0, 3), ("cinematic-slam-big", 40, "मसला", 0, .6), ("propplane", 40, "जहाज़", -.2, .8, 0, 3), ("propplane", 41, None, 0, .45, 0, 6), ("chew", 41, "कुतर।", 0, 1.0, 0, .5), ("chew", 41, "कुतर।", TN(41, "कुतर।", 2) - T(41, "कुतर।"), 1.0, 0, .5), ("chew", 41, "कुतर।", TN(41, "कुतर।", 3) - T(41, "कुतर।"), 1.0, 0, .9), ("propplane", 42, None, 0, .35, 0, 4), ("chew", 42, "ये", 0, .6, 0, 1.4), ("chew", 43, "नाश्ता...", 0, .9, 0, 2.4), ("boom-hit-medium", 43, "उड़ान", 0, .6),
           ("heartbeat", 44, None, 0, .8, 0, 4), ("creak1", 44, "खड़ा", 0, .5), ("riser-2s-strong", 44, "लकड़ी", -1.0, .8), ("chew", 45, None, 0, .9, 0, 2.2), ("whoosh-medium-hard", 45, None, .2, .8), ("alarm_01", 45, None, 0, .4, 0, 2), ("propplane", 46, None, 0, .7, 0, 2), ("brake", 46, None, 1.0, .5), ("cinematic-slam-big", 46, "फ़ेल।", 0, .8), ("wind", 46, "सर्दी...", 0, .6, 0, 4)):
    fx(*a_)

for a_ in (("pop-medium-in", 47, "हवा", 0, .6), ("pop-medium-in", 47, "और", 0, .6), ("metal_falling_01", 48, None, .2, .6), ("metal_falling_02", 48, None, .9, .5), ("sting-warm-short", 48, "truck", 0, .7), ("tools_04", 49, "दो", -.5, .7), ("Good Thunk 1", 49, "दो", 0, .7), ("spring_03", 49, "रबड़।", 0, .8), ("creak1", 50, "रस्सी", 0, .5), ("boom-hit-medium", 50, "बंद", 0, .6), ("whoosh-slow-medium", 50, "और ज़मीन", 0, .6), ("snapbox", 50, "खटाक!", 0, 1.0), ("clothflap", 51, None, .1, .7), ("Good Thunk 1", 51, "उतरा...", 0, .8), ("snapbox", 51, "खुल", 0, 1.0), ("celebration-popper", 52, None, 0, .7), ("celebration-applause-small", 52, None, .1, .4, 0, 2), ("cricket", 53, "नहीं", 0, .4, 0, 1.4), ("cinematic-drum-big", 53, "अब", 0, .7),
           ("riser-2s-soft", 54, None, 0, .7), ("cinematic-slam-big", 54, "जेरी।", 0, 1.0), ("footstep_concrete_001", 55, None, .2, .4), ("footstep_concrete_002", 55, None, 1.0, .4), ("footstep_concrete_001", 55, None, 1.8, .4), ("pop-medium-in", 55, "\"अब", 0, .8), ("Good Thunk 1", 56, None, .4, .7), ("propplane", 56, "जहाज़", 0, .8, 0, 1.2), ("whoosh-fast-medium", 56, "डिब्बा गिरा।", 0, .9), ("clothflap", 56, "पैराशूट", 0, .9), ("snapbox", 56, "खटाक!", 0, 1.0), ("footstep_concrete_001", 57, "दो", 0, .5), ("footstep_concrete_002", 57, "क़दम", 0, .5), ("swish-medium", 57, "उठाया...", 0, .7), ("Good Thunk 1", 57, "फिर से", .3, .9), ("whoosh-fast-medium", 58, None, 0, .7), ("clothflap", 58, "नीचे।", 0, .7), ("snapbox", 58, "खटाक।", 0, .9), ("whoosh-fast-medium", 58, "फिर", 0, .7), ("clothflap", 58, "नीचे।", TN(58, "नीचे।") - T(58, "नीचे।"), .7), ("snapbox", 58, "खटाक।", TN(58, "खटाक।") - T(58, "खटाक।"), .9),
           ("sting-warm-short", 59, "वादा", 0, .5), ("props-page-turn", 60, None, .1, .5), ("digital-denied", 60, "झूठा", 0, .6), ("clothflap", 61, "डिब्बा", -.2, .5), ("snapbox", 61, "खुला।", 0, .8), ("shimmer-medium-soft", 61, "उसने", 0, .5), ("exhale", 62, None, .3, .9), ("footstep_concrete_001", 62, "और चुपचाप...", .2, .4), ("footstep_concrete_002", 62, "और चुपचाप...", .8, .4), ("Good Thunk 1", 62, "बैठ", 0, .6), ("shimmer-long-soft", 62, "गया।", 0, .6),
           ("propplane", 65, None, .4, .6, 0, 4), ("shimmer-long-soft", 65, None, 0, .5), ("pop-medium-in", 66, "तीन", 0, .7), ("pop-medium-in", 66, "तीन", .2, .7), ("pop-medium-in", 66, "तीन", .4, .7), ("sting-warm-short", 66, "जेरी।", 0, .7), ("propplane", 67, None, 0, .3, 0, 5), ("wind", 68, None, 0, .7, 0, 6), ("data-countup-medium", 68, "पचास", 0, .6), ("boom-hit-strong", 69, None, 0, .9), ("whoosh-fast-medium", 69, None, .2, .9), ("clothflap", 70, None, 0, .8), ("snapbox", 70, "खटाक!", 0, 1.0), ("snapbox", 70, "खटाक!", TN(70, "खटाक!") - T(70, "खटाक!"), 1.0), ("splash_01", 70, "पानी", .2, .6), ("splash_02", 70, "पानी", .6, .6),
           ("bass-sub-drop-long", 71, "चुप", 0, .9), ("wind", 71, None, 0, .5, 0, 6), ("time-clock", 72, None, 0, .9, 0, 5), ("heartbeat", 72, "हैरी", 0, .9, 0, 4), ("heartbeat", 73, None, 0, .8, 0, 3), ("wind", 74, None, 0, .4, 0, 5), ("shimmer-long-bright", 74, "बूढ़ी", 0, .8), ("wind", 76, None, 0, .5, 0, 5), ("footstep_concrete_001", 77, "जेरी", .2, .3), ("sting-warm-long", 77, "दौड़", 0, .9), ("splash_05", 77, "दौड़", 1.15, 1.0), ("splash_02", 77, "दौड़", 1.4, .7), ("loop_water_01", 77, "दौड़", 1.2, .6, 0, 5), ("data-number-land", 78, None, 0, .7), ("notification-success-warm", 78, "75...", 0, .7), ("bell_01", 78, "एक...", 0, .7)):
    fx(*a_)

for a_ in (("footstep_concrete_000", 79, "पैदल।", -.2, .4), ("footstep_concrete_002", 79, "पैदल।", .3, .4), ("shimmer-long-soft", 79, "यक़ीन", 0, .7), ("loop_water_01", 80, None, 0, .7, 0, 10), ("birdsong", 80, None, 0, .7, 0, 10), ("splash_01", 80, "मछलियाँ।", .1, .6), ("sting-warm-long", 80, "सूखी", 0, .8), ("sfx100v2_loop_machine_02", 81, None, 0, .5, 0, 3.4), ("digital-power-down", 81, "ग़ायब", 0, .9), ("data-countup-medium", 81, "पूरे 65", 0, .8), ("celebration-applause-small", 82, "हँसते", 0, .3, 0, 1.6), ("cinematic-slam-big", 82, "बिलकुल", .1, .8), ("sting-tech-short", 83, "मिली।", 0, .8), ("celebration-popper", 83, "मिली।", 0, .6), ("cinematic-slam-big", 83, "ग़लत", 0, .9), ("pop-medium-in", 84, "बीवर", 0, .7), ("pop-medium-in", 84, "और film", 0, .7),
           ("bass-rumble-long", 87, None, 0, .9), ("firebed", 87, None, 0, .7, 0, 9), ("boom-hit-strong", 87, "65,000", 0, .8), ("wind", 88, None, 0, .5, 0, 8), ("shimmer-long-bright", 88, "एक", 0, .9), ("loop_water_01", 89, None, 0, .5, 0, 9), ("birdsong", 90, None, 0, .5, 0, 9), ("Ceramic Bowl 1", 91, "पैसे...", 0, .6), ("Ceramic Bowl 3", 91, "पैसे...", .2, .5),
           ("cinematic-drum-big", 92, None, -.4, .8), ("data-number-land", 92, "1948,", 0, .6), ("data-number-land", 92, "Idaho", 0, .6)) + tuple(("pop-medium-in", 92, w, 0, .8) for w in ("76", "टहनियों", "truck", "75", "65")) + (("cinematic-slam-big", 92, "दर्ज", 0, .7), ("foley-paper-slide", 93, None, 0, .7), ("notification-success-warm", 93, "सच्चा", 0, .6), ("shimmer-medium-sparkle", 93, "Geronimo।", 0, .7), ("Good Thunk 1", 93, "बैठने", 0, .6), ("cinematic-slam-big", 94, "कल्पना", 0, .7), ("pop-medium-in", 95, None, 0, .6), ("pop-medium-in", 95, "2018", 0, .6), ("notification-failure-low", 95, "नहीं", 0, .6), ("pop-medium-in", 96, "खच्चर...", 0, .8), ("pop-medium-in", 96, "पैराशूट?", 0, .8), ("Ceramic Bowl 1", 97, None, .2, .5), ("sting-warm-long", 97, "सुना", 0, .6)):
    fx(*a_)


def mix_film(out):
    m = score.Score(END + 1)
    E_ = lambda n: VO.span[n][1]
    m.mystery(.05, T(1, "गिरा") - .3); m.chase(T(1, "गिरा") - .2, T(2, "खुलता") - .1, .16, 1.0); m.hit(T(2, "खुलता"), 1.1); m.mystery(T(2, "और"), T(3) - .1); m.sneak(T(3), T(3, "दो") - .1, .26); m.hit(T(3, "दो"), 1.3); m.playful(T(4) - .1, T(5) - .2, .16); m.sneak(T(5), T(5, "बैठने") - .1, .30); m.hit(T(5, "बैठने") + .1, 1.0); m.playful(E_(5) + .8, T(6) - .2, .15)
    m.playful(T(6), T(9) - .2, .24); m.mystery(T(9), T(10) - .4); m.playful(T(10) - .1, T(11, "और") - .1, .20); m.chase(T(11, "और"), T(11, "गिरा") - .1, .18, .8); m.hit(T(11, "गिरा") + .7, 1.2); m.sad(T(12) - .2, T(13) - .3); m.playful(T(13), T(13, "और") - .1, .22); m.chase(T(13, "और"), T(14) - .1, .15, 1.0); m.sneak(T(14), T(15) - .2, .2); m.playful(T(15), T(16) - .3, .22); m.mystery(T(16), T(17, "पहली...") - .2); m.sad(T(17, "पहली..."), T(18) - .3); m.playful(T(18), T(19) - .2, .34); m.sad(T(19), T(20) - .5); m.mystery(T(20) - .2, E_(20) + .4)
    m.sneak(T(21) - .3, T(22) - .2, .22); m.playful(T(22), T(22, "धूप") - .2, .3); m.mystery(T(22, "धूप") - .1, T(23) - .2); m.chase(T(23), T(23, "खच्चर बिदक") - .1, .20, .9); m.chase(T(23, "खच्चर बिदक"), T(24) - .2, .14, 1.2); m.mute(T(24, "और") - .1, T(24, "झाड़ी") - .05); m.hit(T(24, "झाड़ी"), 1.0); m.sad(T(25) - .5, T(26) - .2); m.sad(T(26), T(27) - .5); m.mystery(T(27) - .2, T(28) - .5); m.sneak(T(28) - .2, T(28, "गिरा।") - .1, .32); m.mute(T(28, "गिरा।") - .1, T(28, "सिर")); m.hit(T(28, "सिर"), 1.5); m.mystery(T(29) - .3, T(29, "पैराशूट।") - .1); m.hit(T(29, "पैराशूट।"), 1.3); m.sneak(T(30) - .2, E_(30) + .5, .28)
    m.sneak(T(31) - .4, T(31, "पूरे") - .2, .24); m.mute(T(31, "पूरे") - .1, T(32) - .1); m.playful(T(32), T(33) - .1, .28); m.playful(T(33), T(33, "हैरी") - .2, .15); m.sneak(T(33, "हैरी"), T(34) - .2, .26); m.sneak(T(34), T(35) - .2, .20); m.playful(T(35), T(36) - .2, .17); m.mystery(T(36), T(37) - .4); m.mystery(T(37) - .1, T(38) - .2); m.playful(T(38), T(39) - .1, .22); m.playful(T(39), T(40) - .2, .16); m.playful(T(40), T(41) - .2, .14); m.mute(T(41) - .1, T(41, "कुतर।") - .1); m.sneak(T(41, "कुतर।"), T(43) - .2, .34); m.playful(T(43), T(44) - .2, .18); m.sneak(T(44), T(44, "और") - .1, .28); m.chase(T(44, "और"), T(45) - .1, .20, .9); m.chase(T(45), T(46) - .2, .125, 1.35); m.chase(T(46), T(46, "फ़ेल।") - .1, .16, 1.0); m.hit(T(46, "फ़ेल।"), 1.4); m.mystery(T(46, "और"), E_(46) + .5)
    m.sneak(T(47) - .3, T(48) - .2, .24); m.playful(T(48), T(49) - .2, .20); m.sneak(T(49), T(50) - .2, .22); m.mystery(T(50), T(50, "खटाक!") - .1); m.hit(T(50, "खटाक!"), 1.5); m.chase(T(51), T(51, "खुल") - .1, .20, .9); m.hit(T(51, "खुल"), 1.4); m.playful(T(52) - .1, T(53) - .3, .15); m.mystery(T(53), T(54) - .5); m.mute(T(54) - .4, T(54) - .1); m.mystery(T(54), T(54, "जेरी।") - .1); m.hit(T(54, "जेरी।"), 1.7); m.sneak(T(55) - .2, T(55, "और चेहरे") - .1, .40); m.playful(T(55, "\"अब") - .1, T(56) - .2, .26)
    m.chase(T(56), T(56, "खटाक!") - .05, .17, 1.0); m.hit(T(56, "खटाक!"), 1.3); m.playful(T(57), T(58) - .2, .26); m.playful(T(58), T(59) - .2, .17); m.sad(T(59), T(60) - .2); m.sneak(T(60), T(61) - .5, .28); m.mystery(T(61) - .3, T(61, "उसने") - .2); m.mute(T(61, "उसने") - .1, T(62) - .1); m.sad(T(62), E_(62) + 1.7); m.playful(T(63), T(64) - .2, .22); m.sad(T(64), T(65) - .7)
    m.mystery(T(65) - .5, T(66) - .2); m.playful(T(66), T(67) - .3, .26); m.sad(T(67) - .1, T(68) - .3); m.mystery(T(68), T(69) - .2); m.hit(T(69), 1.5); m.chase(T(70) - .4, T(70, "खटाक!") - .1, .16, 1.1); m.hit(T(70, "खटाक!"), 1.3); m.playful(T(70, "तीनों"), T(71) - .5, .16); m.mute(T(71) - .4, T(71, "चुप")); m.mystery(T(71, "चुप"), T(72) - .3); m.sneak(T(72), T(73) - .3, .42); m.mute(T(73) - .2, T(74) - .6); m.mystery(T(74) - .4, T(74, "एक") - .2); m.sad(T(74, "एक"), T(75) - .4); m.sneak(T(75), T(75, "उसे") - .1, .44); m.sad(T(75, "उसे"), T(76) - .4); m.sad(T(76) - .1, T(77, "दौड़") - .4); m.hit(T(77, "दौड़"), 1.2); m.playful(T(77, "दौड़") + .1, T(78) - .3, .16); m.sad(T(78) - .1, E_(78) + .8)
    m.mystery(T(79) - .5, T(80) - .3); m.sad(T(80) - .1, T(80, "हर") - .1); m.playful(T(80, "हर"), E_(80) + .8, .20); m.sneak(T(81) - .3, T(81, "ग़ायब") - .1, .26); m.mute(T(81, "ग़ायब") - .1, T(81, "ग़ायब") + .4); m.mystery(T(81, "पूरे 65") - .1, T(82) - .2); m.playful(T(82), T(83) - .2, .24); m.sneak(T(83), T(83, "ग़लत") - .1, .22); m.hit(T(83, "ग़लत"), 1.4); m.playful(T(84) - .1, T(86) - .2, .20); m.mystery(T(86), T(87) - .4); m.mystery(T(87) - .1, T(87, "65,000") - .1); m.hit(T(87, "65,000"), 1.4); m.sad(T(87, "राख।"), T(88) - .3); m.mystery(T(88), T(88, "बस") - .1); m.sad(T(88, "बस"), T(89) - .3); m.sad(T(89), T(90) - .3); m.sad(T(90), E_(90) + 1.0); m.sad(T(91) - .3, E_(91) + 1.2)
    m.mystery(T(92) - .4, T(92, "76") - .2); m.sneak(T(92, "76"), T(93) - .3, .24); m.playful(T(93), T(94) - .2, .26); m.sneak(T(94), T(95) - .2, .26); m.mystery(T(95), T(96) - .4); m.sneak(T(96), T(97) - .3, .24); m.playful(T(97) - .1, END - .6, .20)
    sound_mix(out, VO.y, FX, np.tanh(2.6 * m.done()) * .60, END, .52, 2.6)
