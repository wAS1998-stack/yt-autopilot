# Chapters 9 and 10: the last feet, and what is true. Runs inside house_full.py.
def walk_home(c, t, x, y, k, roll, tilt=0.0, col=SUN, ropes=True, bricks=True):
    """The house on its way over the bricks, pulled by the men."""
    if bricks:
        brick_road(c, -300, 2300, y - 6, 40)
    home(c, x, y, k, t, roll=roll, tilt=tilt, col=col)
    if ropes:
        pull(c, t, x - 1010 * k / .42 * .95, y + 62, 1.05 * k / .42, 3, 1.0, x - 975 * k, y - 80 * k)


# ---------- 9. the five hundredth foot
@shot(83)
def i83(c, t, u, d):
    a = T(83, "सीटी")
    loc(c, "6:field_e", 960, 550, 1.08 + .08 * lv(t), lambda: (man(c, GOLU, 1480, 1230, 1.3, t, "firm", *((whistling(GOLU, t), Q.rest_f(t)) if t > a + .5 else (Q.rest(t),)), col=SUN, flip=True, mouth={"open": 0, "wide": .8, "smile": .1}), man(c, BAN, 560, 1250, 1.5, t, "firm", Q.rest_n(t), Q.fist_f(t, lv(t)), say=83, col=SUN, wide=1.15)), 0, 5)
    blow(c, t, 1300, 500, 1.0, a + .8, True)


@shot(84)
def i84(c, t, u, d):                                            # it straightens, and walks
    a, b = T(84, "सीधा") - .1, T(84, "चल") - .15
    q = max(0, t - b); X = 1240 - 80 * q - 14 * q * q
    def go():
        walk_home(c, t, X, 940, .42, 1240 - X, TILT * (1 - ez(t, a, a + .7)))
    loc(c, "6:field_e", mix(980, 920, min(1, q / 2)), 600, mix(1.14, 1.03, ez(t, b, b + 1.2)), go, .22 * math.sin(t * 21) * (t > T(84)))
    if t > b:
        flash(c, t - b, .5); confetti(c, t - b, 80); word(c, txt("चल पड़ा!", 230, "#ffe27a", "#7a1010", 21), 1450, 230, pop(t, b), 3)


@shot(85)
def i85(c, t, u, d):                                            # three hundred, four hundred, and the machine behind
    a = T(85, "और") - .1
    def go():
        X = 760 - 40 * u
        if t < a:
            walk_home(c, t, X, 940, .40, 300 * u)
        else:
            walk_home(c, t, X - 60, 940, .36, 300 * u, ropes=False); fig(c, DIGGER, mix(2150, 1560, ez(t, a, a + 2.4)), 1015, 1.1, t, 1, rot=.5 * math.sin(t * 23), sway=.2)
    loc(c, "6:field" if t < a else "6:road", mix(1000, 940, u / d), 600, mix(1.05, 1.12, u / d), go, .15 * math.sin(t * 19))
    if t < a:
        s, at = ("300", T(85)) if t < T(85, "400।") else ("400", T(85, "400।")) if t < T(85, "450।") else ("450", T(85, "450।"))
        word(c, txt(f"{int(feet(t) // 10 * 10)} फीट", 230, "#ffffff", "#0f5a30", 21), 1430, 250, pop(t, at) if t > at else .001, -3)


@shot(86)
def i86(c, t, u, d):                                            # the last ten feet
    a = T(86, "आख़िरी") if False else T(86) + 1.0
    def go():
        brick_road(c, -300, 2300, 960, 60); home(c, 1180 - 55 * u, 965, 1.05, t, roll=55 * u, sh=.7); base_(c, 60, 1010, 560, 60, (.55, .55, .56))
    loc(c, "6:field", mix(1000, 860, u / d), 700, mix(1.02, 1.16, u / d), go, .10 * math.sin(t * 17))
    word(c, txt("आख़िरी 10 फीट", 170, "#ffe27a", "#7a1010", 17), 960, 230, pop(t, a), -2)


@shot(87)
def i87(c, t, u, d):                                            # and it sits down
    a, b = T(87, "बैठ") - .2, T(87, "पूरा") - .1
    q = ez(t, a, a + 1.3); s = 7 * math.exp(-5 * max(0, t - a - 1.2)) * math.sin(t * 60) * (t > a + 1.2)
    def go():
        light(c, GLOW, 960, 560, 11, .30 * ez(t, a, b)); base_(c, 960, 962, 860, 40, (.56, .56, .58)); home(c, 960, 924 - 58 * (1 - q), .43, t, wheels=False, col=SUN, lit=.8 * ez(t, b, b + .6), sh=.3)
        if t > a + 1.2:
            for i in range(14):
                w = (t - a - 1.2) * 1.1 + .03 * i
                if w < 1:
                    for sd in (-1, 1):
                        c.arc(960 + sd * (430 + 170 * w + 12 * i), 950 - 90 * w * (i % 3) / 2, 20 + 46 * w, 0, 7); c.set_source_rgba(.85, .74, .56, .40 * (1 - w)); c.fill()
        y = mix(1500, 1050, over(ez(t, b - .3, b + .4)))
        for i, (f, X) in enumerate(((JUMP, 170), (JOY[0], 380), (CLAP, 1530), (DHOL, 1750))):
            fig(c, f, X, y - 40 * abs(math.sin(t * 6 + i)), 1.15, 0, 0, i > 2, sway=0)
    c.save(); c.translate(0, s); loc(c, "6:field_e", 960, 600, mix(1.18, 1.03, u / d), go); c.restore()
    if t > b:
        confetti(c, t - b, 110); stamp(c, "500 फीट!", 1500, 230, t - b, -6, GREEN, 150)


@shot(88)
def i88(c, t, u, d):                                            # the engineer claps too
    a = T(88, "पहली")
    loc(c, "6:field_e", 960, 560, mix(1.04, 1.13, u / d), lambda: (home(c, 520, 880, .30, t, wheels=False, lit=.8, sh=.3), talk_fig(c, CLAP_E, 88, 1320, 1330 , 2.5, t * 1.2, 2, open0=True)), 0, 4)
    word(c, txt("घर ने सड़क को रास्ता दिया", 84, "#ffe27a", "#140a06", 11), 700, 150, pop(t, a), -1)


@shot(89)
def i89(c, t, u, d):                                            # one more line
    a = T(89, "मेरी")
    loc(c, "6:hall", 960, 560, mix(1.06, 1.18, u / d), lambda: (lines_(c, t, [T(89) - 9] * 4, False), talk_fig(c, UP, 89, 640, 1040, 1.75, t, 1, open0=False)), 0, 0, 1.03)
    c.set_source_rgba(1, .80, .40, .10); c.paint()


@shot(90)
def i90a(c, t, u, d):                                           # the same old pencil
    loc(c, "6:hall", 960, 550, mix(1.08, 1.22, u / d), lambda: (lines_(c, t, [T(90) - 9] * 4, False), man(c, DAY, 480, 1250, 1.5, t, "warm", Q.rest_n(t), Q.hold_f(t, 930, 130, lambda q: tool(q, PENCIL, .80, .22, 1.5, 155)), col=(1, .85, .5, .08), look=(.6, .1), tears=1)), 0, 4, 1.03)
    c.set_source_rgba(1, .80, .40, .12); c.paint()


@shot(90, "और")
def i90(c, t, u, d):                                            # the fifth
    a = T(90, "पाँचवीं") - .2
    q = ez(t, a, a + .8); yy = MK[1] - MK[2] * TALL[4]
    def go():
        lines_(c, t, [T(90) - 9] * 4, False)
        if q > 0:
            c.move_to(925, yy); c.line_to(925 + 170 * q, yy); c.set_source_rgb(.80, .10, .14); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); light(c, GLOW, 1010, yy, 2.0, .6 * q)
        fig(c, SIDE[0], 985, 800, 1.35 * 1.10, t, 1, sway=.15)
        hx = 775 + 12 * q; hy = yy + 40 * (1 - ez(t, a - .5, a))
        man(c, DAY, 410, 1130, 1.28, t, "warm", Q.rest_n(t), {"arm_f": {"hand": ((hx - 410) / 1.28 + 664, 455 + (hy - 1130) / 1.28 + 6), "shape": "fist"}, "hold_f": lambda z: tool(z, PENCIL, .85, .20, .95, 204)}, col=(1, .85, .5, .08), look=(.7, -.2), smile=.9)
    loc(c, "6:hall", mix(860, 900, u / d), mix(520, 420, ez(t, a - .6, a + 1)), mix(1.16, 1.40, ez(t, a - .6, a + 1)), go, 0, 0, 1.03)
    c.set_source_rgba(1, .80, .40, .12); c.paint()


@shot(91)
def i91(c, t, u, d):                                            # what it was worth
    a = T(91, "दयाल") - .2
    if t < a:
        loc(c, "6:field_e", 960, 590, mix(1.04, 1.14, u / 4), lambda: home(c, 1200, 950, .43, t, wheels=False, lit=.8, col=SUN))
        k = pop(t, T(91, "डेढ़") - .1)
        if k > .03:
            c.save(); c.translate(430, 420); c.rotate(-.08 + .03 * math.sin(t * 2)); c.scale(k, k); box(c, -330, -130, 660, 260, 26, (.98, .94, .80), INK, 9); c.arc(-280, 0, 22, 0, 7); c.set_source_rgb(*INK); c.fill(); word(c, txt("₹1,50,00,000", 104, "#0f5a30", "#ffffff", 0), 24, 0); c.restore()
    else:
        w = t - a
        def go():
            lines_(c, t, [a - 9] * 4, False); yy = MK[1] - MK[2] * TALL[4]; c.move_to(925, yy); c.line_to(1095, yy); c.set_source_rgb(.80, .10, .14); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); light(c, GLOW, 1010, 330, 5, .35)
            word(c, txt("Pinky", 80, "#8a1c3a", "#ffffff", 0), 1010, 112, 1, -3)
        loc(c, "6:hall", 1030, mix(330, 300, w / 6), mix(1.9, 2.4, min(1, w / 7)), go, 0, 0, 1.0); c.set_source_rgba(1, .72, .30, .18); c.paint()
        dark(c, ez(t, VO.span[91][1] + .9, VO.span[91][1] + 1.7))


# ---------- 10. what is true
@shot(92, None, -.6)
def j92(c, t, u, d):
    paper(c, t, ((.08, .09, .14), (.16, .19, .30)))
    word(c, txt("असली कहानी", 190, "#ffe27a", "#140a06", 17), 960, 200, pop(t, T(92) - .4))
    chip(c, "August 2022", 520, 440, pop(t, T(92, "August")), RED, 104, "#ffffff", -3); chip(c, "पंजाब", 520, 620, pop(t, T(92, "पंजाब।")), BLUE, 110, "#ffffff", 3)
    k = pop(t, T(92, "किसान") - .1)
    if k > .03:
        home(c, mix(1500, 1360, u / d), 1010, .33 * k, t, roll=140 * u / d, sh=.6)


REAL = (("घर: ₹1.5 करोड़", "डेढ़"), ("ख़र्च: ₹50 लाख", "50"), ("रोज़ 10 फीट", "रोज़"), ("दूरी: 500 फीट", "500"))


@shot(93)
def j93(c, t, u, d):
    paper(c, t, ((.08, .09, .14), (.16, .19, .30)))
    for i, (s, w) in enumerate(REAL):
        k = pop(t, T(93, w)); y = 200 + 190 * i
        if k > .03:
            c.save(); c.translate(720, y); c.scale(k, k); box(c, -580, -70, 1160, 140, 18, (.96, .94, .86), INK, 6); word(c, txt(s, 88, "#1b2a5a", "#ffffff", 0), -40, 0)
            c.move_to(456, 0); c.line_to(488, 34); c.line_to(546, -38); c.set_source_rgb(.10, .60, .28); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
    if t > T(93, "ख़बरों"):
        stamp(c, "ख़बरों में दर्ज", 1600, 480, t - T(93, "ख़बरों"), -9, RED, 84)


@shot(94)
def j94(c, t, u, d):                                            # half of it nobody reported
    paper(c, t, ((.08, .09, .14), (.16, .19, .30)))
    a = T(94, "उसके") - .1
    x0, x1, y = 210, 1710, 720; q = ez(t, T(94, "घर") - .2, T(94, "चल") + .2)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x0, y); c.line_to(x1, y); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(16); c.set_dash([4, 44]); c.stroke(); c.set_dash([])
    X = mix(x0, (x0 + x1) / 2, q); c.move_to(x0, y); c.line_to(X + .1, y); c.set_source_rgb(.98, .78, .22); c.set_line_width(20); c.stroke(); home(c, X, y - 6, .16, t, roll=X)
    word(c, txt("250 फीट", 120, "#ffe27a", "#140a06", 13), 960, 850, pop(t, T(94, "250"))); word(c, txt("ख़बर यहाँ तक", 90, "#ffffff", "#140a06", 10), 560, 230, pop(t, T(94) + .1))
    word(c, txt("इसके बाद?", 130, "#ff8a7a", "#2a0808", 14), 1450, 480, pop(t, a) * (1 + .03 * math.sin(t * 5)), 3)


@shot(95)
def j95(c, t, u, d):                                            # what we made up, and a warning
    a = T(95, "और ये काम") if False else T(95, "काम") - .3
    if t < a:
        def go():
            home(c, 960, 880, .30, t, wheels=False)
            for i, (w, x) in enumerate(((DAY, 700), (BAN, 440), (MUK, 1500), (GOLU, 1250))):
                man(c, w, x, 1040, .52, t + i, "warm", Q.rest(t + i), col=SUN, legs=True, flip=x > 960)
            fig(c, SIDE[0], 930, 1040, 1.05, t, 1); fig(c, ENG[0], 1740, 1040, 1.30, t, 2)
        loc(c, "6:field", 960, 610, mix(1.02, 1.08, u / 6), go); stamp(c, "हमारी कल्पना", 960, 120, t - T(95, "कल्पना"), -2, RED, 110)
    else:
        w = t - a
        loc(c, "6:field", 960, mix(720, 700, w / 3), mix(1.10, 1.18, w / 3), lambda: under(c, t, 20)); dark(c, .35)
        word(c, txt("ख़ुद मत आज़माना", 190, "#ffffff", "#7a1010", 18), 960, 330, pop(t, a)); word(c, txt("सिर्फ़ trained लोगों का काम", 84, "#ffe27a", "#140a06", 10), 960, 500, pop(t, T(95, "trained")))


def tower(c, x, y, k):
    """An office of the year 1930, from the front."""
    c.save(); c.translate(x, y); c.scale(k, k); box(c, -330, -720, 660, 720, 6, (.70, .48, .36), INK, 9); box(c, -356, -756, 712, 50, 6, (.85, .78, .66), INK, 8, 0); box(c, -356, -196, 712, 28, 4, (.85, .78, .66), INK, 6, 0)
    for r in range(6):
        for i in range(6):
            c.rectangle(-290 + 100 * i, -680 + 80 * r, 56, 54); c.set_source_rgb(.98, .86, .50); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    box(c, -70, -140, 140, 140, 6, (.30, .18, .12), INK, 7, 0); c.restore()


def oldphone(c, x, y, k, t, ring=True):
    s = 6 * math.sin(t * 55) if ring and (t * .9) % 1 < .6 else 0
    c.save(); c.translate(x + s, y); c.scale(k, k); c.rotate(math.radians(s * .6))
    c.move_to(-90, 60); c.curve_to(-80, -20, -40, -40, 0, -40); c.curve_to(40, -40, 80, -20, 90, 60); c.close_path(); c.set_source_rgb(.12, .12, .15); c.fill_preserve(); c.set_source_rgb(.9, .9, .9); c.set_line_width(4); c.stroke()
    c.arc(0, 14, 32, 0, 7); c.set_source_rgb(.92, .88, .76); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.arc(0, 14, 12, 0, 7); c.set_source_rgb(.12, .12, .15); c.fill()
    c.move_to(-104, -52); c.curve_to(-90, -96, 90, -96, 104, -52); c.set_line_width(30); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(.9, .9, .9); c.stroke_preserve(); c.set_line_width(23); c.set_source_rgb(.12, .12, .15); c.stroke(); c.restore()


@shot(96)
def j96(c, t, u, d):                                            # a telephone office that turned round while it worked
    a, b = T(96, "घुमा") - .3, T(96, "अंदर...") + .5
    paper(c, t, ((.16, .13, .10), (.38, .31, .22)))
    if t < a:
        q = ez(t, T(96, "खिसकाकर") - .2, T(96, "खिसकाकर") + 1.0)
        x = mix(1000, 800, q); shadow(c, x, 960, 420, .5); tower(c, x, 960, .92)
        chip(c, "1930, America", 420, 170, pop(t, T(96, "1930,") - .1), BLUE, 84, "#ffffff", -3); word(c, txt("10,000 टन", 170, "#ffe27a", "#140a06", 16), 1540, 180, pop(t, T(96, "10,000")), 3)
    elif t < b:                                                 # seen from above
        q = ez(t, a + .1, a + 1.5)
        c.rectangle(0, 470, 1920, 150); c.rectangle(1150, 0, 150, 1080); c.set_source_rgba(.25, .24, .24, .9); c.fill()
        c.save(); c.translate(mix(860, 820, q), mix(300, 330, q) + 30); c.rotate(math.radians(90 * q)); box(c, -260, -150, 520, 300, 8, (.70, .48, .36), INK, 9); box(c, -220, -110, 440, 220, 8, (.80, .58, .44), INK, 5, 0); c.move_to(-120, 0); c.line_to(120, 0); c.line_to(80, -36); c.move_to(120, 0); c.line_to(80, 36); c.set_source_rgb(1, .95, .85); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
        c.arc(820, 350, 330, -1.2, -1.2 + 1.57 * q + .01); c.set_source_rgb(1, .85, .3); c.set_line_width(16); c.stroke()
        word(c, txt("90° घूमा", 190, "#ffe27a", "#140a06", 18), 1520, 800, pop(t, a + .7), -3)
    else:
        w = t - b
        for i in range(3):
            oldphone(c, 420 + 540 * i, 600 + 40 * (i % 2), 1.7, t + .3 * i)
            for j in range(2):
                r = (t * 1.6 + j * .5 + i * .2) % 1; c.arc(420 + 540 * i, 470 + 40 * (i % 2), 150 + 130 * r, -2.6, -.5); c.set_source_rgba(1, .85, .3, .8 * (1 - r)); c.set_line_width(12); c.stroke()
        word(c, txt("Phone बजते रहे!", 170, "#ffffff", "#140a06", 16), 960, 190, pop(w, .05), -2)


@shot(97)
def j97(c, t, u, d):
    loc(c, "6:field", 960, 560, 1.10, lambda: man(c, GOLU, 400, 1220, 1.35, t, "happy", Q.rest(t), col=SUN, smile=.8), 0, 5, .95)
    word(c, txt("आप क्या करते?", 130, "#ffffff", "#140a06", 14), 1230, 180, pop(t, T(97, "आप") if False else T(97, "क्या") - .2))
    for s, y, w, col in (("तोड़ना", 400, "तोड़ना...", RED), ("चलाना", 630, "चलाना?", GREEN)):
        chip(c, s, 1230, y, pop(t, T(97, w)) * (1 + .03 * math.sin(t * 6 + y)), col, 124)
    chip(c, "Comment में लिखिए", 1230, 830, pop(t, T(97, "Comment")), BLUE, 80)


@shot(98)
def j98(c, t, u, d):                                            # one line at home, today
    a = T(98, "लकीर") - .2
    def go():
        lines_(c, t, [T(98) - 9] * 4, False); q = ez(t, a, a + .6); yy = MK[1] - MK[2] * TALL[4]
        if q > 0:
            c.move_to(925, yy); c.line_to(925 + 170 * q, yy); c.set_source_rgb(.80, .10, .14); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        talk_fig(c, UP, None, 700, 1040, 1.75, t, 1)
    loc(c, "6:hall", 960, 540, mix(1.05, 1.16, u / d), go, 0, 0, 1.03); c.set_source_rgba(1, .80, .40, .12); c.paint()


@shot(None)
def j99e(c, t, u, d):                                           # end screen
    paper(c, t, ((.13, .07, .06), (.34, .17, .09)))
    word(c, txt("अगली कहानी भी सच्ची है", 100, "#ffe27a", "#140a06", 13), 960, 130, pop(u, .1))
    for x in (500, 1420):
        box(c, x - 330, 270, 660, 372, 16, (.10, .06, .05), (.95, .78, .35), 6)
    word(c, txt("Kissa Files", 84, "#ffffff", "#140a06", 10), 960, 760, pop(u, .3)); word(c, txt("सच्ची कहानियाँ, चलती तस्वीरें", 52, "#ffd9a0", "#140a06", 7), 960, 850, pop(u, .5))


SHOTS[-1] = (VO.span[98][1] + .5, j99e)
NOHUD |= {"i89", "i90", "i91", "i88"}
NOHUD |= {"i90a"}

for a_ in (("birds-morning-loop", 1, "और", -.1, .0) if False else ("whoosh-fast-medium", 1, "और", -.2, .8), ("boom-hit-medium", 1, "10", 0, .9), ("rolling", 2, None, 0, .5, 0, 6), ("Creaking Door Spooky", 2, "सब", 0, .4) if False else ("creak1", 2, "सब", 0, .5), ("pop-medium-in", 2, "दीवारें,", 0, .8), ("pop-medium-in", 2, "छत,", 0, .8), ("pop-medium-in", 2, "खिड़कियाँ...", 0, .8), ("boom-hit-medium", 3, None, 0, .7), ("whoosh-slow-medium", 3, None, .1, .6),
           ("digital-denied", 4, "भूकंप,", .3, .6), ("digital-denied", 4, "जादू।", .3, .6), ("boom-hit-strong", 4, "लोहे", 0, .8), ("rolling", 4, "लोहे", 0, .6, 0, 2), ("sfx100v2_loop_highway", 5, None, 0, .4, 0, 5), ("cinematic-drum-big", 5, "सीधा...", 0, .8), ("pop-medium-in", 6, "तोड़", 0, .8), ("pop-medium-in", 6, "पैसे", 0, .8), ("impact-heavy-hard", 7, "चलेगा।", 0, .9), ("shimmer-long-bright", 8, "सोना", 0, .7), ("bass-sub-drop-long", 9, "नहीं।", 0, .9), ("cinematic-slam-big", 9, None, VO.span[9][1] + .85 - VO.span[9][0], .8),
           ("props-page-turn", 11, None, 0, .5), ("keys_01", 11, "सिल", 0, .5), ("radio-static", 11, "30", 0, .0) if False else ("sting-warm-short", 11, "गाने", 0, .7), ("spring_03", 12, "नया", 0, .6), ("Good Thunk 1", 14, None, .3, .6), ("Good Thunk 1", 14, None, 1.3, .6), ("Good Thunk 1", 14, "डेढ़", 0, .6), ("money-register", 14, "डेढ़", 0, .6), ("impact-heavy-hard", 16, None, 0, .8), ("shimmer-long-soft", 17, None, 0, .5), ("bass-sub-drop-medium", 17, "क्यों?", 0, .7),
           ("creak1", 18, None, -.2, .7), ("swish-medium", 18, "लाल", -.15, .9), ("swish-medium", 18, "लाल", .25, .9), ("cinematic-drum-big", 19, "Expressway...", 0, .8), ("data-countup-medium", 20, None, .1, .6), ("boom-hit-medium", 20, "और", .8, .7), ("foley-paper-slide", 21, "मुआवज़ा", 0, .7), ("time-clock", 21, "चार", 0, .7, 0, 2), ("celebration-applause-small", 22, None, 0, .3, 0, 2), ("Good Thunk 1", 23, "तोड़", .1, .8), ("bass-sub-drop-long", 25, None, 0, .5),
           ("creak2", 26, "tractor", 0, .6), ("sting-tech-short", 26, "अचानक", 0, .8), ("shimmer-medium-sparkle", 27, None, 0, .5), ("data-number-land", 27, "सौ", 0, .8), ("rolling", 28, "पागल", -.4, .5, 0, 2.4), ("celebration-applause-small", 28, "पूरा", .2, .3, 0, 2),
           ("data-number-land", 29, "डेढ़", 0, .8), ("data-number-land", 29, "पूरे", 0, .8), ("data-number-land", 30, "50", 0, .8), ("data-number-land", 30, "चार", 0, .8), ("money-coins-pour", 31, "एक", 0, .8, 0, 2), ("swish-medium", 32, "500", -.2, .8), ("money-register", 32, "10,000", 0, .9), ("data-countup-medium", 33, "taxi", 0, .7), ("whoosh-fast-medium", 34, "बंसी", -.4, .7), ("creak1", 34, "40", 0, .5), ("notification-failure-low", 35, "एक", 0, .6), ("boom-hit-medium", 37, "मलबा", 0, .8),
           ("foley-fabric-slide", 38, "बिस्तर,", 0, .7), ("Ceramic Bowl 1", 38, "बर्तन,", 0, .7), ("Good Thunk 1", 38, "चूल्हा...", 0, .6)) + tuple(("lock_01", 39, "घर", .11 * i, .7) for i in range(7)) + (("cinematic-slam-big", 39, "ही", 0, .7), ("creak2", 40, "सब", 0, .5), ("boom-hit-strong", 40, "फट", -.1, .8), ("shimmer-medium-soft", 41, None, .3, .4), ("heartbeat", 42, None, 0, .7, 0, 2),
           ("creak1", 43, "एक", -.3, .7), ("creak1", 44, "दो", -.3, .7), ("creak2", 44, "पहली", 0, .5), ("shimmer-long-soft", 44, "हवा", 0, .6), ("impact-heavy-hard", 45, "टक!", 0, 1.0), ("creak2", 46, "एक", -.1, .9), ("creak1", 46, "ऊपर", 0, .9), ("riser-2s-strong", 46, "सीधा", -.3, .8), ("boom-hit-medium", 47, None, 0, .7), ("Ceramic Bowl 3", 48, "steel", 0, .5), ("heartbeat", 48, "कान", 0, .6, 0, 2), ("heartbeat", 50, None, 0, 1.0, 0, 3),
           ("digital-denied", 51, "पीछे", 0, .6), ("lock_01", 51, "काका", .5, .9), ("shimmer-medium-soft", 51, "रुक", 0, .8), ("lock_01", 52, "पटरी", 0, .8), ("lock_01", 52, "पहिये", 0, .8), ("footstep_concrete_001", 52, "और", 0, .6), ("celebration-applause-small", 52, "हँसने।", 0, .3, 0, 2), ("impact-heavy-hard", 53, None, 0, .8), ("time-clock", 54, None, 0, .9, 0, 4), ("creak2", 54, "दो", .4, .7), ("boom-hit-strong", 55, "घर", 0, 1.0), ("rolling", 55, "घर", .1, .8, 0, 4), ("celebration-popper", 55, "घर", .1, .9), ("celebration-applause-big", 55, "पड़ा!", 0, .5, 0, 5),
           ("celebration-popper", 57, None, .1, .7), ("celebration-applause-big", 57, None, .2, .35, 0, 4), ("data-number-land", 57, "10", 0, .8), ("mechanical-shutter-light", 58, None, .4, .9), ("mechanical-shutter-light", 58, "ये", .2, .9), ("bass-rumble-long", 59, "आसमान।", -.3, 1.0), ("rolling", 60, None, 0, .5, 0, 7), ("data-countup-medium", 60, None, .2, .5), ("money-register", 60, "एक", 0, .6), ("cinematic-slam-big", 60, "आधा", 0, .7),
           ("bass-rumble-long", 61, "बारिश", 0, 1.0), ("rain-loop", 61, "बारिश", 0, .0) if False else ("bass-rumble-medium", 61, "बारिश", .9, .7), ("creak2", 62, "पहिये", 0, .8), ("creak1", 62, "एक", 0, .9), ("boom-hit-medium", 64, "डेढ़", 0, .7), ("time-clock", 65, "दस", 0, .8, 0, 2.4), ("footstep_concrete_001", 66, None, 0, .6), ("data-decrease-medium", 66, "पैसे", .1, .8), ("shimmer-long-bright", 67, "सोना", 0, .6), ("bass-sub-drop-long", 68, "Mukesh।", 0, 1.0),
           ("bell_01", 69, None, 0, .5), ("keys_01", 69, "torch,", 0, .6), ("footstep_concrete_000", 69, "और", 0, .6), ("footstep_concrete_002", 69, "टेढ़ा", 0, .6), ("creak1", 70, None, -.4, .6), ("foley-fabric-slide", 71, "कपड़ा", .2, 1.0), ("riser-2s-strong", 71, "हथौड़ी", -.6, .9), ("bass-sub-drop-long", 72, None, .1, .8), ("shimmer-long-soft", 73, "pencil", -.2, .9)) + tuple(("Pen Writing 1", 74, w, -.1, .8, 0, .7) for w in ("2019,", "2020,", "2021,", "2022।")) + (("shimmer-long-bright", 74, "Pinky।", 0, .8), ("Pen Writing 3", 75, "एक", 0, .8, 0, .8), ("shimmer-medium-soft", 76, "वो", 0, .7),
           ("Good Thunk 1", 77, "रख", .1, .6), ("doorClose_1", 77, "घर", 0, .5)) + tuple(("Good Thunk 1", 78, "ठक...", .75 * .85 * i, .9) for i in range(3)) + (("sting-warm-short", 80, "रुक", 0, .5), ("footstep_concrete_001", 81, None, .1, .6), ("footstep_concrete_003", 81, "फिर", .1, .6), ("Good Thunk 1", 82, "ईंटों", -.8, .6), ("Good Thunk 1", 82, "ईंटों", -.3, .6), ("sting-warm-long", 82, "ईंटों", 0, .8),
           ("creak2", 84, None, 0, .8), ("boom-hit-strong", 84, "चल", 0, .9), ("rolling", 84, "चल", .1, .7, 0, 3), ("celebration-popper", 84, "चल", .1, .8), ("data-number-land", 85, None, 0, .8), ("data-number-land", 85, "400।", 0, .8), ("data-number-land", 85, "450।", 0, .8), ("sfx100v2_loop_highway", 85, "और", 0, .7, 0, 4), ("rolling", 86, None, 0, .7, 0, 4), ("heartbeat", 86, None, .2, .7, 0, 3),
           ("impact-heavy-hard", 87, "बैठ", 1.0, 1.0), ("celebration-applause-big", 87, "पूरा", .1, .5, 0, 5), ("celebration-popper", 87, "पूरा", 0, .9), ("celebration-applause-small", 88, None, 0, .3, 0, 4), ("Pen Writing 3", 90, "पाँचवीं", -.15, 1.0, 0, .8), ("shimmer-long-soft", 90, "पाँचवीं", .3, .8), ("money-register", 91, "डेढ़", 0, .6), ("sting-warm-long", 91, "pencil", 0, .8),
           ("cinematic-drum-big", 92, None, -.4, .8), ("data-number-land", 92, "August", 0, .6), ("data-number-land", 92, "पंजाब।", 0, .6)) + tuple(("pop-medium-in", 93, w, 0, .8) for _, w in REAL) + (("cinematic-slam-big", 93, "ख़बरों", 0, .7), ("data-number-land", 94, "250", 0, .7), ("notification-failure-low", 94, "उसके", 0, .6), ("cinematic-slam-big", 95, "कल्पना", 0, .6), ("notification-failure-low", 95, "काम", -.2, .8), ("data-number-land", 96, "1930,", 0, .6), ("rolling", 96, "खिसकाकर", -.2, .7, 0, 1.2), ("swish-medium", 96, "घुमा", -.1, .9),
           ("bell_01", 96, "अंदर...", .5, .6), ("bell_01", 96, "बजते", .2, .5), ("pop-medium-in", 97, "तोड़ना...", 0, .8), ("pop-medium-in", 97, "चलाना?", 0, .8), ("Pen Writing 3", 98, "लकीर", -.15, .9, 0, .7), ("sting-warm-long", 98, "ज़रूर", 0, .6)):
    fx(*a_)


for a_ in (("whistle", 43, None, .1, .5), ("whistle", 44, None, 0, .5), ("whistle", 83, "सीटी", .8, .55), ("crack", 45, "टक!", 0, 1.0), ("crack", 46, "ऊपर", .2, .8), ("crack", 46, "सीधा", .3, .8), ("thunder", 59, "आसमान।", .2, .9), ("thunder", 61, "बारिश", .4, 1.0), ("rainbed", 61, "बारिश", -.3, .30), ("digger", 5, None, 0, .5), ("digger", 85, "और", 0, .6),
           ("dhol4", 57, "ढोल", -.3, .40, 0, 3.6), ("dhol4", 87, "पूरा", 0, .35, 0, 2.6), ("clothflap", 9, "छुपा", -.2, .5), ("clothflap", 71, "कपड़ा", .2, .9), ("crow", 10, None, .1, .25), ("hammer_01", 14, None, .2, .6), ("hammer_03", 14, None, .7, .6), ("hammer_01", 14, None, 1.2, .6), ("hammer_03", 14, None, 1.7, .6), ("hammer_01", 23, "तोड़", .25, .7)) + tuple(("hammer_01", 78, "ठक...", .64 * i, .8) for i in range(3)):
    fx(*a_)


def mix_film(out):
    m = score.Score(END + 1)
    E_ = lambda n: VO.span[n][1]
    m.mystery(.05, T(1, "10") - .1); m.hit(T(1, "10"), 1.4); m.mystery(T(2) - .1, T(3) - .2); m.chase(T(3), T(4) - .3, .16, 1.0); m.sneak(T(4), T(4, "लोहे") - .15, .26); m.mute(T(4, "लोहे") - .15, T(4, "लोहे")); m.hit(T(4, "लोहे"), 1.4); m.chase(T(5) - .2, T(6) - .2, .17, .9); m.sneak(T(6), T(6, "पर") - .1, .24); m.mute(T(6, "पर"), T(7) - .1); m.hit(T(7, "चलेगा।"), 1.5); m.mystery(T(8) - .3, T(9, "नहीं।") - .1); m.hit(T(9, "नहीं।"), 1.0); m.chase(E_(9) + .8, T(10) - .3, .18, 1.0)
    m.playful(T(10), T(13) - .3, .26); m.sad(T(13), T(14) - .4); m.playful(T(14) - .1, T(15) - .3, .20); m.sneak(T(15), T(16) - .1, .28); m.hit(T(16), 1.0); m.mystery(T(17) - .4, T(18) - .7); m.sneak(T(18) - .2, T(18, "लाल") - .2, .22); m.hit(T(18, "लाल"), 1.3); m.sad(T(19) - .2, T(20) - .8)
    m.chase(T(20), T(20, "और") - .1, .20, .9); m.hit(T(20, "और") + .8, 1.1); m.mystery(T(21) - .2, T(22) - .2); m.playful(T(22), T(24) - .5, .18); m.sad(T(24) - .2, T(26) - .7); m.sneak(T(26) - .2, T(26, "अचानक") - .1, .30); m.mute(T(26, "अचानक") - .1, T(27) - .3); m.mystery(T(27) - .1, T(28) - .5); m.playful(T(28) - .2, E_(28) + .6, .16)
    m.sneak(T(29) - .3, T(31) - .2, .22); m.playful(T(31), T(32) - .3, .16); m.mystery(T(32), T(33) - .2); m.playful(T(33), T(34) - .6, .17); m.sneak(T(34) - .2, T(35) - .3, .24); m.playful(T(35), T(37) - .3, .30); m.mystery(T(37), E_(37) + .4)
    m.sad(T(38) - .4, T(39) - .3); m.sneak(T(39), T(40) - .4, .22); m.mystery(T(40), T(41) - .3); m.sneak(T(41), T(43) - .7, .28); m.chase(T(43) - .1, T(44) - .4, .24, .8); m.chase(T(44), T(44, "पहली") - .2, .20, .9); m.mystery(T(44, "पहली"), T(45) - .3); m.mute(T(45) - .2, T(45, "टक!")); m.hit(T(45, "टक!"), 1.7); m.chase(T(46) - .2, T(47) - .1, .15, 1.2); m.mute(T(47) + .9, T(48) - .1); m.mystery(T(48), T(51) - .7); m.sneak(T(51), T(51, "रुक") - .2, .24); m.sad(T(51, "रुक"), T(52) - .8)
    m.playful(T(52) - .4, T(53) - .2, .20); m.hit(T(53), 1.2); m.mute(T(54) - .3, T(55) - .1); m.mystery(T(54, "दो"), T(55) - .2); m.hit(T(55, "घर"), 1.7); m.playful(T(55, "घर") + .3, T(59, "सिर्फ़") - .2, .15); m.mystery(T(59, "सिर्फ़"), T(59, "आसमान।") - .2); m.hit(T(59, "आसमान।"), 1.4)
    m.chase(T(60) - .3, T(60, "ठीक...") - .1, .19, .9); m.playful(T(60, "ठीक..."), T(61) - .4, .18); m.mystery(T(61) - .1, T(61, "बारिश") - .2); m.hit(T(61, "बारिश"), 1.5); m.sad(T(62) - .7, T(63) - .2); m.chase(T(63), T(64) - .2, .18, .9); m.sad(T(64), T(66) - .2); m.sad(T(66), T(67) - .2); m.sneak(T(67), T(68) - .3, .22); m.mystery(T(68), T(68, "Mukesh।") - .1); m.hit(T(68, "Mukesh।"), 1.5)
    m.sneak(T(69) - .6, T(71) - .4, .30); m.chase(T(71), T(72) - .5, .24, 1.0); m.mute(T(72) - .4, T(72, "रुक")); m.hit(T(72, "रुक"), 1.1); m.mystery(T(73) - .5, T(73, "pencil") - .3); m.sad(T(73, "pencil") - .1, T(75) - .3); m.sad(T(75), T(76, "वो") - .4); m.sad(T(76, "वो") - .1, T(77) - .5); m.mystery(T(77) - .2, E_(77) + .6)
    m.sneak(T(78) - .4, T(79) - .3, .30); m.sad(T(79) - .1, T(81) - .4); m.playful(T(81), T(82) - .3, .28); m.playful(T(82), T(83) - .5, .20); m.hit(T(83, "सीटी"), 1.0); m.chase(T(84) - .1, T(84, "चल") - .1, .17, 1.0); m.hit(T(84, "चल"), 1.6); m.playful(T(84, "चल") + .3, T(85) - .3, .15); m.chase(T(85), T(86) - .3, .15, 1.1); m.mystery(T(86), T(87) - .5); m.mute(T(87) - .3, T(87, "बैठ") + .9); m.hit(T(87, "बैठ") + 1.0, 1.5); m.playful(T(87, "अपनी"), T(88) - .3, .17)
    m.sad(T(88), T(89) - .4); m.playful(T(89) - .2, T(90) - .2, .34); m.sad(T(90), T(91) - .4); m.sad(T(91), E_(91) + 1.4)
    m.mystery(T(92) - .5, T(93) - .3); m.sneak(T(93), T(94) - .3, .24); m.mystery(T(94), T(95) - .3); m.playful(T(95), T(96) - .3, .28); m.sneak(T(96), T(96, "अंदर...") + .3, .22); m.playful(T(96, "अंदर...") + .4, T(97) - .3, .18); m.sneak(T(97), T(98) - .3, .26); m.playful(T(98) - .1, END - .6, .22)
    sound_mix(out, VO.y, FX, np.tanh(2.6 * m.done()) * .60, END, .52, 2.6)
