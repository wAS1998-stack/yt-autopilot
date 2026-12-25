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
    loc(c, "6:field_e", 960, 550, 1.08 + .08 * lv(t), lambda: (man(c, GOLU, 1520, 1230, 1.25, t, "firm", Q.rest_n(t), {"arm_f": {"hand": (742, -60), "shape": "fist", "elbow": 1}, "hold_f": lambda q: tool(q, WHISTLE, .60, .45, .55, 180)} if t > a + .5 else Q.rest_f(t), col=SUN, flip=True, mouth={"open": 0, "wide": .8, "smile": .1}), man(c, BAN, 560, 1250, 1.5, t, "firm", Q.rest_n(t), Q.fist_f(t, lv(t)), say=83, col=SUN, wide=1.15)), 0, 5)
    blow(c, t, 1200, 470, -1.0 if False else 1.0, a + .8)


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
        word(c, txt(s + " फीट", 230, "#ffffff", "#0f5a30", 21), 1430, 250, pop(t, at) if t > at else .001, -3)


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
    word(c, txt("घर ने सड़क को रास्ता दिया", 104, "#ffe27a", "#140a06", 13), 960, 170, pop(t, a), -1)


@shot(89)
def i89(c, t, u, d):                                            # one more line
    a = T(89, "मेरी")
    loc(c, "6:hall", 960, 560, mix(1.06, 1.18, u / d), lambda: (lines_(c, t, [T(89) - 9] * 4, False), talk_fig(c, UP, 89, 640, 1040, 1.75, t, 1, open0=False)), 0, 0, 1.03)
    c.set_source_rgba(1, .80, .40, .10); c.paint()


@shot(90)
def i90(c, t, u, d):                                            # the fifth
    a = T(90, "पाँचवीं") - .2
    q = ez(t, a, a + .8); yy = MK[1] - MK[2] * TALL[4]
    def go():
        lines_(c, t, [T(90) - 9] * 4, False)
        if q > 0:
            c.move_to(925, yy); c.line_to(925 + 170 * q, yy); c.set_source_rgb(.80, .10, .14); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); light(c, GLOW, 1010, yy, 2.0, .6 * q)
        fig(c, SIDE[0], 965, 800, 1.35 * 1.10, t, 1, sway=.15)
        hx = mix(700, 775, ez(t, a - .8, a)); hy = mix(640, yy, ez(t, a - .8, a))
        man(c, DAY, 520, 1130, 1.28, t, "warm", Q.rest_n(t), {"arm_f": {"hand": ((hx - 520) / 1.28 + 664, 455 + (hy - 1130) / 1.28 + 6), "shape": "fist"}, "hold_f": lambda z: tool(z, PENCIL, .85, .20, .95, 204)}, col=(1, .85, .5, .08), look=(.7, -.2), smile=.9)
    loc(c, "6:hall", mix(860, 980, u / d), mix(560, 400, ez(t, a - 1, a + 1)), mix(1.10, 1.55, ez(t, a - 1, a + 1)), go, 0, 0, 1.03)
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
    a, b = T(96, "घुमा") - .3, T(96, "phone") - .2
    paper(c, t, ((.16, .13, .10), (.38, .31, .22)))
    if t < a:
        q = ez(t, T(96, "खिसकाकर") - .2, T(96, "खिसकाकर") + 1.0)
        x = mix(1060, 860, q); shadow(c, x, 960, 420, .5); tower(c, x, 960, .92)
        chip(c, "1930, America", 420, 170, pop(t, T(96, "1930,") - .1), BLUE, 84, "#ffffff", -3); word(c, txt("10,000 टन", 170, "#ffe27a", "#140a06", 16), 1500, 220, pop(t, T(96, "10,000")), 3)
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
        c.move_to(925, yy); c.line_to(925 + 170 * q + .1, yy); c.set_source_rgb(.80, .10, .14); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); talk_fig(c, UP, None, 700, 1040, 1.75, t, 1)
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
