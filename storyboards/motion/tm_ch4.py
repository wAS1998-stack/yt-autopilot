# Chapters 9 to 11 of the machine story: thirty-five years, a photograph with a star, and what is real. Runs inside machine_full.py.
DUSK_ = (.60, .30, .10, .12)


def empty(c, t, u, d, f, z=(1.04, 1.12), cx=960, cy=570, blur=0, k=.82):
    gr(c, t, u, d, f, z, cx, cy, blur, k); c.set_source_rgba(.85, .36, .10, .16); c.paint()


@shot(80)
def j80(c, t, u, d):
    empty(c, t, u, d, lambda: (mach(c, 1430, 930, 1.05, t, .25), fig(c, SSAD, 760, 1020, 1.75, t, 0, sway=.4)), (1.03, 1.20), 900, 590)
    for i in range(7):                                          # paper blows over the ground
        v = (t * .16 + i / 7) % 1; c.save(); c.translate(-100 + 2200 * v, 960 + 50 * math.sin(i * 2) - 30 * abs(math.sin(t * 3 + i))); c.rotate(t * 2 + i); c.rectangle(-15, -10, 30, 20); c.restore(); c.set_source_rgba(.96, .92, .80, .85); c.fill()


@shot(81)
def j81(c, t, u, d):
    empty(c, t, u, d, lambda: man(c, SETH, 820, 1300, 1.66, t, "cry", Q.rest(t), say=81, col=DUSK_, look=(.1, .8), tears=1), (1.12, 1.24), 900, 550, 5)


@shot(82)
def j82(c, t, u, d):
    empty(c, t, u, d, lambda: man(c, SAV, 860, 1290, 1.62, t, "warm", Q.rest(t), say=82, col=DUSK_, look=(.4, .3), smile=.5), (1.14, 1.24), 920, 550, 5)


@shot(83)
def j83(c, t, u, d):
    empty(c, t, u, d, lambda: (man(c, SAV, 1420, 1240, 1.34, t, "warm", Q.rest(t), col=DUSK_, flip=True, look=(.6, .1), smile=.3), man(c, SETH, 560, 1240, 1.40, t, "cry", Q.chest_n(SETH, t), Q.rest_f(t), say=83, col=DUSK_, look=(.5, .5), tears=2)), (1.05, 1.15), 960, 570, 3)


@shot(84)
def j84(c, t, u, d):                                            # and with whom were they
    a = T(84, "किसके") - .1; z = ez(u, 0, d)
    empty(c, t, u, d, lambda: man(c, SAV, 640, 1330, 1.78, t, "warm", Q.rest(t), say=84, col=DUSK_, look=(.6, .1), smile=.4, tears=1 if t > a else 0), (1.12, 1.24), 920, 540, 6)
    for i, (x, y, r) in enumerate(((1310, 330, -4), (1600, 560, 5))):   # two photographs, thirty-five years apart
        k = pop(t, T(84, "वो 35") - .1 if i == 0 else a)
        if k > .03:
            c.save(); c.translate(x, y + 5 * math.sin(t + i)); c.rotate(math.radians(r)); c.scale(k, k); box(c, -210, -170, 420, 350, 8, (.98, .97, .93), INK, 6); wed(c, 0, -26, .64, t, i == 1); word(c, txt(("शादी", "आज")[i], 44, "#5a1a1a", "#ffffff", 0), 0, 142); c.restore()


@shot(85)
def j85(c, t, u, d):                                            # the one who grew old with me
    a = T(85, "जो मेरे") - .1
    empty(c, t, u, d, lambda: (man(c, SETH, 560, 1240, 1.38, t, "cry" if t < a else "warm", Q.rest(t), col=DUSK_, look=(.6, 0), tears=2, smile=.3 if t > a else -.6), man(c, SAV, 1380, 1240, 1.36, t, "warm", Q.rest_n(t), {"arm_f": {"hand": (1015, 200 + 3 * math.sin(t * 2)), "shape": "open"}} if t > a else Q.give_f(t, lv(t), -6), say=85, col=DUSK_, flip=True, look=(.6, 0), smile=.7, tears=1)), (1.06, 1.20), 960, 560, 4); hearts(c, t, 960, 560, 7, 150, 420, 1.2) if t > a else None


@shot(86)
def j86(c, t, u, d):                                            # the photograph of the anniversary
    a = T(86, "कलाई") - .1; b = T(86, "और पीछे,") - .1; s = T(86, "छोटा") - .1; f = T(86, "खिंची।") - .1; q = ez(t, b, s)
    def go():
        mach(c, 960, 930, 1.45, t, 0); act(c, SETH, 790, 1010, .66, t, DUSK_, **{**MOOD["warm"], **Q.rest(t), "look": (.1, 0)}); act(c, SAV, 1130, 1010, .66, t, DUSK_, **{**MOOD["warm"], **Q.rest(t), "flip": True, "look": (.1, 0)}); k = pop(t, s); X, Y = 960 + .24 * 1348, 930 - .86 * 484
        if k > .03:
            c.save(); c.translate(X, Y); c.scale(1.4, 1); c.arc(0, 0, 40 * k, 0, 7); c.restore(); c.set_source_rgb(*RUSTY); c.fill_preserve(); c.set_source_rgb(.92, .94, .98); c.set_line_width(5); c.stroke(); star_(c, X, Y, 30, k * (1 + .08 * math.sin(t * 5)), -90, glow=1.0)
    empty(c, t, u, d, go, (1.04, 1.04), 960, 590) if q == 0 else (loc(c, "machine:ground", mix(960, 1240, q), mix(590, 540, q), mix(1.04, 2.3, q), go, 0, 0, .82), c.set_source_rgba(.85, .36, .10, .16), c.paint())
    if t < b:                                                   # inside a white frame
        for x, y, w, h in ((0, 0, 1920, 46), (0, 1034, 1920, 46), (0, 0, 46, 1080), (1874, 0, 46, 1080)):
            c.rectangle(x, y, w, h); c.set_source_rgb(.98, .97, .93); c.fill()
    flash(c, t - f, 1.0, .22) if t > f else None; k = pop(t, a) * (1 - ez(t, b, b + .3)); light(c, GLOW, 960, 330, 4 * k, .7) if k > .03 else None; thing(c, BANGLES, 960, 330, 1.0 * k)


@shot(87)
def j87(c, t, u, d):
    a = T(87, "तारा") - .1
    shop(c, t, u, d, lambda: man(c, BIR, 960, 1260, 1.42, t, "happy" if t > a else "warm", Q.hip_n(BIR, t), Q.rest_f(t), col=SUN, look=(.2, -.2), smile=.9), (1.03, 1.16), 980, mix(560, 500, u / d), 0, 1.05, "तारा Welding" if t > a else None); star_(c, 640, 150, 54, pop(t, a), -90 + 5 * math.sin(t * 2), glow=.8) if False else None; confetti(c, t - a, 60) if t > a else None


# ---------- what is real
@shot(88)
def k88(c, t, u, d):
    a = T(88, "October") - .1; loc(c, "machine:hall", 960, 540, mix(1.04, 1.14, u / d), None, 0, 6, .42)
    if t < a:
        tt(c, "अब सच क्या है?", 210, 960, 500, pop(t, T(88) + .05), -2, "#ffe27a", NOTEXT)
    else:
        tt(c, "October 2024, कानपुर", 110, 960, 130, pop(t, a), 0, "#ffffff", NOTEXT); chip(c, "आरोप", 960, 280, pop(t, T(88, "आरोप") - .1), RED, 84)
        facts(c, t, 88, (("पुलिस को शिकायत मिली", "शिकायत"), ("मशीन से उम्र घटाने का दावा", "मशीन"), ("60-65 साल से 25 जैसा?", "60-65")), None, 960, 450, 180, 90, 1360)


@shot(89)
def k89(c, t, u, d):
    a = T(89, "पर ख़बरों") - .1; loc(c, "machine:factory", 960, 540, mix(1.04, 1.14, u / d), None, 0, 6, .50); mach(c, 960, 1010, .95, t, .8, ez(t, a, a + 1.2))
    for x, hd, w1, v, w2, col in ((500, "लोगों को बताया गया", "लोगों", "₹25 करोड़, विदेशी", "25", (.16, .40, .66)), (1420, "ख़बरों के मुताबिक़", "ख़बरों", "₹40 लाख, शहर के पास", "40", (.72, .24, .10))):
        k = pop(t, T(89, w1) - .1)
        if k > .03:
            c.save(); c.translate(x, 330); c.scale(k, k); box(c, -430, -190, 860, 380, 22, (.96, .94, .87), INK, 8); box(c, -430, -190, 860, 120, 22, col, INK, 8, 0); word(c, txt(hd, 70, "#ffffff", NOTEXT, 4), 0, -130); word(c, txt(v, 78, "#1b1410", "#ffffff", 0), 0, 50, pop(t, T(89, w2) - .1)); c.restore()


@shot(90)
def k90(c, t, u, d):
    a = T(90, "असली") - .1; loc(c, "machine:hall", 960, 540, mix(1.04, 1.12, u / d), None, 0, 7, .42)
    tt(c, "₹35 करोड़", 270, 960, 330, pop(t, T(90, "35") - .1), -2, "#ffe27a", "#7a1010"); chip(c, "सिर्फ़ आरोप", 960, 540, pop(t, T(90, "ठगी") - .1), RED, 100); chip(c, "असली रक़म: जाँच का सवाल", 960, 770, pop(t, a), BLUE, 92)


@shot(91)
def k91(c, t, u, d):
    a = T(91, "और ये") - .1; loc(c, "machine:hall", 960, 540, mix(1.04, 1.14, u / d), None, 0, 7, .42)
    if t < a:
        chip(c, "आरोपी का जवाब", 960, 150, pop(t, T(91) + .05), BLUE, 92); facts(c, t, 91, (("सारे आरोपों से इनकार", "इनकार"), ("“कभी विदेशी नहीं बताया”", "विदेशी")), None, 960, 390, 220, 110, 1420)
    else:
        tt(c, "6 खाते", 170, 960, 230, pop(t, T(91, "छह") - .1), 0, "#ffffff", NOTEXT); tt(c, "₹640", 460, 960, 560, pop(t, T(91, "640") - .1), -2, "#ffe27a", "#7a1010"); chip(c, "ये आरोपी का दावा है", 960, 850, pop(t, T(91, "640") + .4), BLUE, 72)


@shot(92)
def k92(c, t, u, d):
    a = T(92, "फ़ैसला...") - .1; loc(c, "petrol:law", 960, 540, mix(1.04, 1.14, u / d), None, 0, 4, .52)
    if t < a:
        tt(c, "February 2025", 120, 960, 150, pop(t, T(92) + .05), 0, "#ffffff", NOTEXT); k = pop(t, T(92, "400") - .1)
        for i in range(10):
            c.save(); c.translate(960 + 3 * i, 640 - 15 * i * k); c.rotate(.02 * math.sin(i * 2)); box(c, -230, -150, 460, 300, 5, (.97, .95, .88), INK, 4, .08); c.restore()
        word(c, txt("400 पन्ने", 104, "#a01818", "#ffffff", 0), 990, 505, k) if k > .03 else None
    else:
        k = pop(t, a); c.save(); c.translate(960, 480); c.scale(k, k); box(c, -640, -200, 1280, 400, 40, (.98, .97, .93), INK, 9); word(c, txt("फ़ैसला अदालत करेगी", 140, "#1b1410", "#ffffff", 0), 0, -30); word(c, txt("तब तक ये सिर्फ़ आरोप हैं", 70, "#7a1010", "#ffffff", 0), 0, 110); c.restore()


@shot(93)
def l93(c, t, u, d):
    a = T(93, "और हाँ,") - .1; b = T(93, "सेहत") - .1
    if t < a:
        def go():
            for w, who, x in (("बिरजू,", BIR, 400), ("सावित्री,", SAV, 800), ("प्रोफ़ेसर", PRO, 1200)):
                k = pop(t, T(93, w) - .05); act(c, who, x, 1000, .68 * k, t, SUN, **{**MOOD["warm"], **Q.rest(t)}) if k > .05 else None
            star_(c, 1590, 700, 130, pop(t, T(93, "तारा...") - .05), -90, glow=.7)
        moh(c, t, u, 6, go, (1.03, 1.09), 960, 590, 2); stamp(c, "कल्पना", 960, 270, t - T(93, "कल्पना") + .05, -8, RED, 200)
    elif t < b:
        paper(c, t, ((.10, .08, .20), (.26, .18, .46))); mach(c, 960, 800, 1.2, t, .8); cross_(c, 960, 600, 260, ez(t, T(93, "नहीं") - .1, T(93, "नहीं") + .25), 44); tt(c, "उम्र नहीं घटती!", 170, 960, 170, pop(t, T(93, "उम्र") - .1), -2, "#ffe27a", "#7a1010")
    else:
        paper(c, t, ((.04, .16, .18), (.10, .38, .42))); k = pop(t, b); c.save(); c.translate(960, 420); c.scale(k, k); box(c, -170, -170, 340, 340, 60, (1, 1, 1), INK, 9); c.rectangle(-46, -120, 92, 240); c.rectangle(-120, -46, 240, 92); c.set_source_rgb(.10, .60, .35); c.fill(); c.restore(); tt(c, "डॉक्टर से पूछिए", 180, 960, 780, pop(t, T(93, "डॉक्टर") - .1), 0, "#ffffff", "#0c2038")


@shot(94)
def l94(c, t, u, d):
    moh(c, t, u, d, lambda: mach(c, 960, 1000, 1.45, t, 1.2), (1.04, 1.12), 960, 590, 4, .8); tt(c, "किस उम्र में लौटते?", 150, 960, 150, pop(t, T(94, "किस") - .1), 0, "#ffffff", NOTEXT)
    for i, (s, col, x) in enumerate((("16", GREEN, 400), ("21", BLUE, 770), ("25", GOLD, 1150), ("?", (.42, .16, .40), 1520))):
        chip(c, s, x, 360, pop(t, T(94, "उम्र") + .2 * i) * (1 + .03 * math.sin(t * 6 + i * 2)), col, 150)
    chip(c, "Comment में बस एक number", 960, 880, pop(t, T(94, "Comment") - .1), BLUE, 88)


@shot(95)
def l95(c, t, u, d):                                            # look at the weld
    a = T(95, "तो पहले") - .1
    if t < a:
        moh(c, t, u, 4, lambda: (mach(c, 1300, 960, 1.25, t, 1.2), man(c, PRO, 560, 1240, 1.42, t, "sly", Q.hip_n(PRO, t), Q.give_f(t, .4, 8), col=SUN, look=(.5, 0), smile=1)), (1.05, 1.12), 960, 570, 3); tt(c, "₹25 करोड़!", 190, 1330, 190, pop(t, T(95, "25") - .1), 3, "#ffe27a", "#7a1010")
    else:
        w = t - a; c.save(); z = mix(1.05, 1.35, ez(w, 0, 2.4)); c.translate(1085, 566); c.scale(z, z); c.translate(-1085, -566); under(c, t, 1.0, 1); c.restore(); light(c, GLOW, 1085, 566, 8, .5); tt(c, "टाँका देखिए!", 200, 960, 170, pop(t, T(95, "टाँका") - .05), -2, "#ffe27a", "#7a1010")


@shot(None)
def l99e(c, t, u, d):
    end_card(c, t, u); star_(c, 960, 456, 70, pop(u, .4), -90 + 5 * math.sin(t), glow=.6)


SHOTS[-1] = (VO.span[95][1] + .5, l99e)
_e = lambda n: VO.span[n][1] - VO.span[n][0]                    # how long a line lasts
BL = "pop-medium-in"

for a_ in (("bass-sub-drop-medium", 1, None, 0, .8), ("machine_start", 1, None, .2, .5, 0, 2), ("footstep_concrete_001", 1, "अंदर", 0, .5), ("footstep_concrete_002", 1, "अंदर", .6, .5), ("data-number-land", 1, "60", 0, .8), ("riser-2s-strong", 2, "25", -1.4, .7), ("cinematic-slam-big", 2, "25", -.1, .9), ("shimmer-long-bright", 2, "25", 0, .8), ("celebration-popper", 2, "25", .1, .7), ("sfx100v2_loop_machine_02", 3, None, 0, .3, 0, 4), ("cinematic-drum-big", 3, "ये वक़्त", 0, .9), ("money-register", 4, "25", 0, .9), ("cinematic-slam-big", 4, "25", 0, .7), (BL, 4, "विदेश", 0, .7), ("celebration-applause-small", 5, None, 0, .35, 0, 1.6), ("bass-sub-drop-medium", 5, "पर एक", 0, .8), ("foley-fabric-slide", 5, "हाथ", 0, .6), ("bass-sub-drop-long", 5, "रुक", 0, 1.0), ("heartbeat", 5, "रुक", .1, 1.0, 0, 2.4), ("cinematic-drum-big", 6, "मेरा", 0, 1.0), ("cinematic-slam-big", 6, None, _e(6) + .95, .9), ("machine_start", 6, None, _e(6) + 1.0, .5, 0, 2),
           ("birdsong", 7, None, 0, .5, 0, 4), ("engine", 7, "सुबह-सुबह", 0, .5, 0, 3), ("brake", 7, "रुका।", -.4, .6), ("machine_start", 7, "और चादर", 0, .5, 0, 2), ("shimmer-medium-sparkle", 7, "नीली", 0, .7), ("horn", 8, None, .2, .3), ("whoosh-fast-medium", 8, "Rocket", 0, .7), ("clothflap", 9, None, .05, 1.0), ("whoosh-slow-medium", 9, "चाँदी", -.2, .7), ("shimmer-long-bright", 9, "चमकती", -.1, .8), ("ac", 9, "अंदर", 0, .4, 0, 2.4), (BL, 9, "दस", 0, .7), ("sting-bold-short", 9, "प्रोफ़ेसर", -.1, .8), ("wind", 10, None, 0, .4, 0, 3), ("Slow Fall Rise", 10, "और मेरी", 0, .5), ("time-clock-fast", 10, "घड़ी", 0, .8, 0, 2.4), ("data-number-land", 11, "60", 0, .8), ("cinematic-slam-big", 11, "25", 0, .8), ("celebration-applause-big", 11, "25", .6, .5, 0, 1.6), (BL, 12, "सेठ", 0, .7), ("data-number-land", 12, "60", 0, .7), ("props-page-turn", 13, None, 0, .7), ("shimmer-medium-soft", 13, "और उन्हें", 0, .7), ("sting-warm-short", 13, "चेहरा।", 0, .7), ("shimmer-medium-sparkle", 15, "पहली", 0, .7),
           ("ac", 16, None, 0, .5, 0, 6), ("steam", 16, "mask...", 0, .3, 0, 1.6), ("shimmer-long-soft", 16, "संगीत।", -.4, .6), ("metal_open_01", 17, "दरवाज़ा", 0, .8), ("dhol4", 17, "नाचने", -.1, .8, 0, 2.4), ("celebration-popper", 17, "नाचने", 0, .8), ("data-number-land", 18, "40", 0, .7), ("spring_03", 19, "छोटे", 0, .6), ("foley-card-slide", 20, "क्योंकि", 0, .8), ("money-coins-pour", 20, "discount", 0, .7), ("Pen Writing 3", 21, None, 0, .6, 0, 1), ("money-register", 21, "6,000", 0, .7), ("money-register", 21, "90,000", 0, 1.0), ("cinematic-drum-big", 22, None, 0, .8), ("time-clock-fast", 22, "वही", -.2, .8, 0, 1.8)):
    fx(*a_)

for a_ in (("hammer_02", 23, None, .2, .5), ("weld", 23, "वो लोहे", 0, .7, 0, 2.6), ("weld", 24, "हर जोड़", 0, .8, 0, 3), ("shimmer-long-bright", 24, "एक तारा।", -.1, .9), ("metal_hit_02", 24, "एक तारा।", 0, .5), ("metal_hit_03", 25, "हाथ", 0, .4), (BL, 26, "राजू", 0, .7), ("sting-tech-short", 26, "बीवी", 0, .8), ("spring_03", 27, "जासूस?", 0, .6), ("celebration-applause-small", 28, None, 0, .3, 0, 2), ("cinematic-slam-big", 28, "टाँके", 0, .8), ("footstep_concrete_001", 29, "वो पास", 0, .6), ("footstep_concrete_002", 29, "वो पास", .5, .6), ("riser-2s-strong", 29, "हाथ", -.6, .7), ("boom-hit-strong", 29, "कि तभी!", 0, 1.0), ("cinematic-drum-big", 30, None, 0, .8), ("wood_hit_03", 31, "board", 0, .9), ("money-register", 31, "500", 0, .8), ("bass-rumble-long", 32, None, 0, .6), ("whoosh-slow-medium", 32, "वो एक", 0, .7), ("cinematic-drum-big", 32, "क्यों", 0, .9),
           ("mechanical-shutter-heavy", 33, "पहले...", 0, .8), ("mechanical-shutter-heavy", 33, "और बाद", 0, .8), ("shimmer-long-bright", 33, "पूरे दस", 0, .8), ("celebration-applause-big", 34, None, 0, .5, 0, 3.4), ("money-notes", 34, "24", 0, .8), ("digital-power-down", 35, "फँसा", 0, .5), ("creak1", 35, "अलमारी", 0, .8), ("Ceramic Bowl 3", 35, "और सावित्री", 0, .6), ("ting", 35, "कंगन", 0, .5), ("shimmer-long-soft", 36, None, 0, .8), ("ting", 36, "कंगन...", 0, .5), ("money-notes", 37, None, .1, .9), ("money-register", 37, "पूरे", 0, .8), ("creak2", 38, None, .1, .6), ("bass-sub-drop-long", 38, "पर उसने...", 0, .7), ("cricket", 39, None, 0, .6, 0, 4), ("steam", 39, "सीईईई।", 0, .9, 0, 2.6), ("steam", 40, None, 0, .9, 0, 3.4), ("metal_spring_01", 40, "जोड़", 0, .7), ("time-clock-fast", 40, "और सुबह...", 0, .9, 0, 1.8), ("alarm_01", 41, None, 0, .3, 0, 1.6), ("hammer_01", 42, "दस्तक", -.2, 1.0), ("hammer_01", 42, "दस्तक", .08, 1.0), ("hammer_01", 42, "दस्तक", .36, 1.0), ("foley-paper-slide", 43, "500", 0, .7), ("bass-rumble-long", 43, "और किसी", 0, .7),
           ("steam", 44, "oxygen", 0, .6, 0, 1.6), ("digital-denied", 44, "कभी", 0, .7), ("metal_sheet_02", 45, "रंग...", 0, .7), ("metal_sheet_03", 45, "थोड़ा", 0, .7), ("heartbeat", 46, None, 0, 1.0, 0, 5), ("foley-fabric-slide", 46, "अँगूठे", 0, .6), ("boom-hit-strong", 47, None, -.05, 1.0), ("shimmer-long-bright", 47, None, 0, 1.0), ("bass-rumble-long", 48, None, 0, .7), ("cinematic-drum-big", 48, "मेरा", 0, 1.0), ("time-clock-fast", 49, None, 0, 1.0, 0, 2), ("reverse-whoosh-medium-strong", 49, None, _e(49) - .4, .9)):
    fx(*a_)

for a_ in (("weld", 50, None, 0, .5, 0, 2.4), ("rolling", 50, None, 0, .3, 0, 3), ("footstep_concrete_001", 50, "वहाँ", .2, .8), ("footstep_concrete_002", 50, "वहाँ", .8, .8), ("sting-bold-short", 50, "काले", 0, .8), ("bass-rumble-long", 51, None, 0, .8), (BL, 51, "tank", 0, .7), ("cinematic-drum-big", 51, "पता", 0, .8), ("money-register", 52, "40", 0, .8), ("metal_slam_01", 52, "Tank बना।", 0, .8), ("steam", 52, "उस पर", 0, .5, 0, 2), ("cinematic-slam-big", 53, "25", 0, 1.0), ("boom-hit-strong", 53, "62", 0, 1.0), ("birdsong", 54, None, 0, .4, 0, 3), ("footstep_concrete_001", 54, None, .2, .6), ("footstep_concrete_002", 54, None, .6, .6), ("footstep_concrete_001", 54, None, 1.0, .6), ("footstep_concrete_002", 54, None, 1.4, .6), ("cinematic-drum-big", 55, None, 0, .6), ("spring_03", 56, "गेट", 0, .5), ("foley-paper-slide", 57, None, .1, .8), ("shimmer-medium-sparkle", 57, "मोहर", 0, .7), ("whoosh-medium-hard", 58, "धक्के", -.05, 1.0), ("Good Thunk 1", 58, "धक्के", .6, 1.0), ("celebration-applause-small", 58, None, .2, .3, 0, 2), ("cinematic-slam-big", 59, "मोहर", 0, .6), ("whoosh-slow-medium", 59, "नीचे", 0, .7), ("sting-tech-short", 59, "phone", 0, .8), ("sting-bold-short", 60, "code", 0, .8), ("keys_01", 61, "phone", 0, .6), ("props-shop-bell", 61, "phone", .4, .6), ("sting-warm-short", 61, "उठा", 0, .7),
           ("celebration-applause-big", 62, None, 0, .5, 0, 5), ("money-notes", 62, "90-90", 0, .9), ("money-register", 63, "21", 0, 1.0), ("cinematic-slam-big", 64, "25", 0, .8), ("celebration-applause-big", 64, "कौन", .4, .5, 0, 1.6), ("whoosh-medium-medium", 65, "और तभी", 0, .8), ("boom-hit-medium", 65, "बिरजू।", 0, .9), ("splash_08", 65, "गीला", 0, .5), ("foley-paper-slide", 66, "ये लीजिए", 0, .8), ("cinematic-drum-big", 66, "छू लूँ?", 0, .9), ("celebration-applause-small", 67, None, 0, .4, 0, 1.6), ("writing-wipe", 67, "रगड़ना", 0, .9), ("writing-wipe", 67, "चाँदी", 0, .9), ("heartbeat", 67, "और नीचे", -.2, 1.0, 0, 1.8), ("shimmer-long-bright", 67, "एक तारा।", -.1, 1.0), ("boom-hit-strong", 67, "एक तारा।", -.1, .9), ("ting", 68, None, .05, .8), ("ting", 68, "फिर तीसरा।", 0, .8), ("ting", 68, "हर", 0, .8), ("ting", 68, "हर", .2, .8), ("shimmer-long-bright", 68, "वही", 0, .8), ("digital-denied", 69, "संयोग", 0, .6), (BL, 70, "उलझ", 0, .6), ("bass-sub-drop-medium", 70, "और तब", 0, .8), ("time-clock", 70, "सवाल", 0, .8, 0, 3), ("data-number-land", 71, "35", 0, .8), ("data-number-land", 71, "25।", 0, .8), ("time-clock", 72, None, 0, .9, 0, 2), ("data-number-land", 73, "पैंतालीस।", 0, .9), ("cinematic-slam-big", 74, "दस!", 0, 1.0), ("appear-poof", 74, "हम भी", 0, .9),
           ("ting", 75, "सन्नाटा।", .2, .5), ("celebration-applause-big", 75, "और फिर...", .4, .8, 0, 3), ("celebration-popper", 75, "और फिर...", .4, .8), ("celebration-applause-small", 76, None, 0, .5, 0, 3), ("spring_03", 76, "School", 0, .6), ("whoosh-fast-medium", 77, "ठीक", .3, .7), ("footstep_concrete_001", 78, None, .1, .7), ("footstep_concrete_002", 78, None, .35, .7), ("cinematic-drum-big", 78, "और सामने", 0, 1.0), ("sting-warm-short", 78, "सावित्री।", 0, .9), ("props-shop-bell", 79, "उठाया...", 0, .6), ("spring_03", 79, "पान", 0, .6), ("celebration-applause-small", 79, None, _e(79), .5, 0, 1.4)):
    fx(*a_)

for a_ in (("wind", 80, None, 0, .5, 0, 6), ("crow", 80, None, 1.0, .25), ("shimmer-medium-soft", 84, "किसके", 0, .7), ("shimmer-long-soft", 85, "जो मेरे", 0, .8), ("mechanical-shutter-heavy", 86, "खिंची।", 0, .9), ("ting", 86, "कंगन।", 0, .7), ("shimmer-long-bright", 86, "छोटा", 0, .9), ("hammer_02", 87, None, .1, .4), ("celebration-popper", 87, "तारा", 0, .8), ("sting-warm-long", 87, "तारा", .1, .7), ("cinematic-drum-big", 88, None, 0, .8), ("data-number-land", 88, "October", 0, .7), (BL, 88, "शिकायत", 0, .7), (BL, 88, "मशीन", 0, .7), (BL, 88, "60-65", 0, .7), (BL, 89, "लोगों", 0, .6), ("money-register", 89, "25", 0, .7), (BL, 89, "ख़बरों", 0, .6), ("money-register", 89, "40", 0, .7), ("cinematic-slam-big", 90, "35", 0, .8), (BL, 90, "असली", 0, .6), (BL, 91, "इनकार", 0, .7), (BL, 91, "विदेशी", 0, .7), ("money-coin-drop", 91, "640", 0, .9), ("cinematic-slam-big", 91, "640", 0, .7), ("props-page-turn", 92, "400", 0, .8), ("gavel", 92, "फ़ैसला...", 0, .9),
           (BL, 93, "बिरजू,", 0, .6), (BL, 93, "सावित्री,", 0, .6), (BL, 93, "प्रोफ़ेसर", 0, .6), ("cinematic-slam-big", 93, "कल्पना", 0, .8), ("digital-denied", 93, "नहीं", 0, .8), ("notification-success-warm", 93, "डॉक्टर", 0, .7)) + tuple((BL, 94, "उम्र", .2 * i, .7) for i in range(4)) + ((BL, 94, "Comment", 0, .8), ("money-register", 95, "25", 0, .7), ("shimmer-long-bright", 95, "तो पहले", 0, .8), ("cinematic-drum-big", 95, "टाँका", 0, 1.0)):
    fx(*a_)


def mix_film(out):
    m = score.Score(END + 1); E_ = lambda n: VO.span[n][1]
    m.mystery(.05, T(2, "25") - .3); m.mute(T(2, "25") - .28, T(2, "25") - .12); m.hit(T(2, "25") - .1, 1.6); m.playful(T(3), T(4) - .2, .24); m.sneak(T(4), T(5) - .3, .26); m.playful(T(5), T(5, "पर एक") - .15, .18); m.mystery(T(5, "पर एक"), T(5, "रुक") - .1); m.mute(T(5, "रुक") - .08, T(6) - .1); m.hit(T(6, "मेरा"), 1.5); m.hit(E_(6) + .95, 1.5); m.playful(E_(6) + 1.2, T(7) - .3, .17)
    m.playful(T(7), T(7, "और चादर") - .1, .26); m.mystery(T(7, "और चादर"), T(8) - .2); m.playful(T(8), T(9) - .1, .15); m.sneak(T(9), T(9, "और सामने") - .1, .24); m.hit(T(9, "प्रोफ़ेसर"), 1.2); m.mystery(T(10), T(11) - .2); m.playful(T(11), T(13) - .3, .22); m.sad(T(13), T(14) - .3); m.playful(T(14) - .1, T(16) - .4, .32); m.sad(T(16) - .1, T(17) - .2); m.sneak(T(17), T(17, "और नाचने") - .15, .34); m.playful(T(17, "नाचने"), T(20) - .2, .14); m.playful(T(20), T(21) - .2, .24); m.sneak(T(21), T(22) - .2, .22); m.chase(T(22), E_(22) + .4, .20, .9)
    m.playful(T(23) - .4, T(24) - .2, .30); m.sneak(T(24), T(24, "एक तारा।") - .15, .30); m.hit(T(24, "एक तारा।"), 1.0); m.playful(T(25), T(28) - .2, .26); m.sad(T(28), T(29) - .3); m.sneak(T(29), T(29, "हाथ") - .1, .30); m.chase(T(29, "हाथ"), T(29, "कि तभी!") - .08, .16, 1.1); m.hit(T(29, "कि तभी!"), 1.5); m.chase(T(30), T(31) - .3, .22, .9); m.playful(T(31), T(32) - .3, .26); m.mystery(T(32) - .1, T(32, "क्यों") - .1); m.hit(T(32, "क्यों"), 1.3)
    m.sneak(T(33) - .3, T(33, "पूरे दस") - .1, .24); m.playful(T(33, "पूरे दस"), T(35) - .3, .15); m.mystery(T(35), T(36) - .3); m.sad(T(36) - .1, T(37) - .3); m.sneak(T(37), T(38) - .3, .36); m.mute(T(38) - .2, T(38)); m.sad(T(38) + .1, E_(38) + 1.0)
    m.mystery(T(39) - .4, T(39, "सीईईई।") - .1); m.sneak(T(40), T(41) - .2, .22); m.playful(T(41), T(42) - .2, .16); m.mute(T(42) - .1, T(43) - .1); m.sneak(T(43), T(44) - .2, .28); m.mystery(T(44), T(45) - .2); m.sneak(T(45), T(46) - .3, .34); m.mystery(T(46) - .1, T(47) - .3); m.mute(T(47) - .28, T(47) - .08); m.hit(T(47) - .06, 1.9); m.mystery(T(48), T(49) - .2); m.chase(T(49), E_(49) + .1, .15, 1.1)
    m.mystery(T(50) - .5, T(51) - .2); m.sneak(T(51), T(52) - .2, .34); m.sneak(T(52), T(53) - .2, .24); m.hit(T(53, "25"), 1.4); m.hit(T(53, "62"), 1.7); m.chase(T(54) - .3, T(55) - .1, .17, 1.0); m.chase(T(55), T(56) - .1, .20, 1.0); m.playful(T(56), T(58) - .2, .22); m.sad(T(58), T(59) - .5); m.sneak(T(59) - .1, T(60) - .2, .30); m.mystery(T(60), T(61) - .2); m.sneak(T(61), E_(61) + .5, .26)
    m.chase(T(62) - .4, T(64) - .2, .20, .9); m.playful(T(64), T(65) - .2, .17); m.chase(T(65), T(65, "बिरजू।") - .1, .16, 1.1); m.hit(T(65, "बिरजू।"), 1.4); m.sneak(T(66), T(67) - .2, .34); m.sneak(T(67), T(67, "और नीचे") - .1, .24); m.mute(T(67, "और नीचे") - .05, T(67, "एक तारा।") - .15); m.hit(T(67, "एक तारा।") - .1, 1.8); m.chase(T(68), T(69) - .2, .17, 1.1); m.playful(T(69), T(70) - .2, .20); m.sneak(T(70), T(70, "और तब") - .1, .28); m.mystery(T(70, "और तब"), T(71) - .2); m.sneak(T(71), T(72) - .2, .32); m.mute(T(72) - .15, T(73) - .1); m.sneak(T(73), T(74) - .2, .36); m.sneak(T(74), T(74, "दस!") - .1, .22); m.hit(T(74, "दस!"), 1.6); m.playful(T(74, "तो पहले"), T(75) - .5, .24); m.mute(T(75) - .4, T(75, "और फिर...") + .3); m.playful(T(75, "और फिर...") + .35, T(78) - .2, .13); m.chase(T(78), T(78, "और सामने") - .1, .13, 1.2); m.hit(T(78, "और सामने"), 1.6); m.playful(T(78, "और पुलिस"), T(80) - .7, .22)
    m.sad(T(80) - .5, T(82) - .4); m.sad(T(82) - .1, T(84) - .4); m.mute(T(84) - .3, T(84)); m.sad(T(84) + .1, T(85) - .5); m.sad(T(85) - .2, T(86) - .4); m.playful(T(86), T(86, "और पीछे,") - .2, .34); m.mystery(T(86, "और पीछे,"), E_(86) + .5); m.playful(T(87), E_(87) + .8, .22)
    m.mystery(T(88) - .4, T(89) - .3); m.sneak(T(89) - .1, T(90) - .3, .28); m.mystery(T(90), T(91) - .3); m.sneak(T(91), T(91, "640") - .1, .30); m.hit(T(91, "640"), 1.1); m.mystery(T(92) - .2, E_(92) + .4); m.playful(T(93), T(93, "और हाँ,") - .1, .28); m.sneak(T(93, "और हाँ,"), T(94) - .3, .30); m.playful(T(94), T(95) - .3, .24); m.mystery(T(95), T(95, "तो पहले") - .1); m.hit(T(95, "टाँका"), 1.4); m.playful(E_(95) + .3, END - .6, .20)
    sound_mix(out, VO.y, FX, np.tanh(2.6 * m.done()) * .60, END, .52, 2.6)
