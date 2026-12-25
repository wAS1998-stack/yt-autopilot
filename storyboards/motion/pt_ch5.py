# Chapters 5 to 7 of the petrol story: a father who will not hear it, a stick of glass, and the night before. Runs inside petrol_full.py.
HOME_ = (.45, .30, .06, .06)


# ---------- 5. at home it is worse
@shot(47)
def e47(c, t, u, d):
    def go():
        man(c, MGL, 1420, 1240, 1.36, t, "angry", Q.hip_n(MGL, t), Q.rest_f(t), col=HOME_, flip=True, look=(.6, 0))
        x = mix(120, 430, ez(u, 0, 1.6)); man(c, CHA, x, 1240 - 10 * abs(math.sin(u * 6)) * (u < 1.6), 1.30, t, "sad", Q.rest(t), col=HOME_, tears=0, look=(.5, .5))
    home_(c, t, u, d, go, (1.05, 1.13), blur=2)


@shot(48)
def e48(c, t, u, d):                                            # you, a bottle washer
    a = T(48, "और तू...") - .1; b = T(48, "उसे") - .1
    if t < a:
        home_(c, t, u, d, lambda: (man(c, CHA, 1500, 1240, 1.26, t, "sad", Q.rest(t), col=HOME_, flip=True, tears=0, look=(.5, .5)), man(c, MGL, 540, 1240, 1.42, t, "angry", Q.rest_n(t), Q.give_f(t, lv(t), 6), say=48, col=HOME_, look=(.65, 0))), (1.06, 1.16), 940, 560, 4)
        for i, (s, w) in enumerate((("पूरा शहर", "पूरा"), ("College", "College"))):
            k = pop(t, T(48, w) - .05)
            if k > .03:
                chip(c, s, 980 + 40 * i, 170 + 150 * i, k, (.80, .14, .12), 88); tick(c, 1290 + 20 * i, 170 + 150 * i, .8 * k, (.55, 1, .65))
    elif t < b:
        loc(c, "petrol:room", 800, 520, mix(1.35, 1.48, (t - a) / 2.6), lambda: man(c, MGL, 700, 1440, 1.95, t, "angry", Q.rest_n(t), Q.finger_f(t, lv(t)), say=48, col=HOME_, look=(.7, .05)), 0, 7)
    else:
        loc(c, "petrol:room", 1000, 520, mix(1.30, 1.40, (t - b) / 1.6), lambda: man(c, CHA, 900, 1400, 1.85, t, "cry", Q.rest(t), col=HOME_, flip=True, tears=1, look=(.45, .4)), 0, 7, .9)


@shot(49)
def e49(c, t, u, d):
    def go():
        man(c, CHA, 560, 1240, 1.42, t, "worry", Q.rest_n(t), Q.give_f(t, lv(t), -4), say=49, col=HOME_, look=(.75, .25)); tinbox(c, 1330, 930, 1.75, t, True, .4)
    home_(c, t, u, d, go, (1.08, 1.20), 980, 580, 5)


@shot(50)
def e50(c, t, u, d):                                            # he shouts, and then his face breaks
    a = VO.span[50][1] + .05
    def go():
        man(c, MGL, 700, 1340, 1.72, t, "angry" if t < a else "cry", Q.rest_n(t), Q.fist_f(t, lv(t)) if t < a else Q.rest_f(t), say=50, col=HOME_, look=(.7, 0) if t < a else (.2, .8), tears=0 if t < a else 2)
    q = max(0, 1 - (t - T(50)) / .5); loc(c, "petrol:room", 860 + 12 * q * math.sin(t * 60), 540, mix(1.22, 1.34, u / d), go, 0, 6, .95)
    tt(c, "इसीलिए!", 200, 1470, 190, pop(t, T(50) + .05), 4, "#ffffff", "#7a1010")


@shot(51)
def e51(c, t, u, d):
    paper(c, t, ((.18, .08, .08), (.40, .18, .14))); cal(c, 560, 540, 1.35 * pop(u, .0), "आख़िरी तारीख़", "इतवार", (.80, .14, .12), 150)
    tt(c, "2 दिन!", 330, 1370, 540, pop(t, T(51, "दो") - .1) * (1 + .03 * math.sin(t * 7)), 3, "#ffe27a", "#7a1010")


# ---------- 6. a stick of glass
@shot(52)
def f52(c, t, u, d):
    a = T(52, "पहुँचा।") - .15
    if t < a:
        def go():
            x, p, g = steps(260, 1250, T(52) - .5, a + .6, t, .62); act(c, CHA, x, 980, .62, t, (.04, .07, .22, .36), **{**MOOD["worry"], **p, "look": (.6, 0)})
        loc(c, "petrol:street", mix(800, 1080, u / 3.4), 590, mix(1.12, 1.20, u / 3.4), go)
    else:
        w = t - a
        def go():
            man(c, CHA, 1430, 1240, 1.28, t, "worry", Q.rest(t), col=HOME_, flip=True, look=(.6, 0)); man(c, ASH, 540, 1240, 1.36, t, "calm", Q.chest_n(ASH, t), Q.rest_f(t), col=HOME_, look=(.6, 0), smile=.2)
        loc(c, "petrol:study", 960, 560, mix(1.05, 1.14, w / 3.6), go, 0, 3)
        chip(c, "बस एक सवाल", 960, 170, pop(t, T(52, "एक सवाल") - .1), (.42, .16, .40), 110)


@shot(53)
def f53(c, t, u, d):                                            # the question that breaks the trick
    a, b = T(53, "तो डंडा") - .1, T(53, "क्या") - .1
    loc(c, "petrol:study", 860, 540, mix(1.14, 1.28, u / d), lambda: man(c, ASH, 560, 1290, 1.58, t, "calm" if t < b else "firm", Q.rest_n(t), Q.finger_f(t, lv(t)), say=53, col=HOME_, look=(.7, -.05), smile=.1), 0, 6, .85)
    k = pop(t, T(53, "पत्तियों") - .1)
    if k > .03:
        light(c, GLOW, 1330, 330, 4 * k, .4); fig(c, SLEAF, 1330, 420, 1.7 * k, 0, 0, sway=0); tt(c, "राज़?", 120, 1660, 330, k, 4, "#ffe27a", NOTEXT)
    k = pop(t, a)
    if k > .03:
        c.save(); c.translate(1370, 780); c.rotate(.2); thing(c, STICK, 0, 0, 1.2 * k); c.restore(); bamboo(c, 1540 - 30 * k, 780 + 170 * k, 1540 + 30 * k, 780 - 170 * k, 30); c.save(); c.translate(1720, 780); c.rotate(-.15); thing(c, GLASSROD, 0, 0, 1.25 * k); c.restore()
    tt(c, "कोई भी डंडा!", 110, 1540, 545, pop(t, T(53, "कोई") - .05), -2, "#ffffff", NOTEXT)


@shot(54)
def f54(c, t, u, d):                                            # all the same, but one thing
    a = T(54, "वही बाल्टी।") - .1; b = T(54, "बस डंडे") - .1; g = T(54, "काँच") - .12
    if t < a:
        def go():
            fig(c, HEADM2[0], 1330, 1030, 1.80, t, 2); act(c, ASH, 1640, 1030, .76, t, INDOOR, **{**MOOD["calm"], **Q.rest(t), "flip": True}); act(c, CHA, 1040, 1030, .72, t, INDOOR, **{**MOOD["calm"], **Q.rest(t), "flip": True}); x, p, q = steps(-120, 520, T(54) - .2, a, t, .72); act(c, MDN, x, 1030, .72, t, INDOOR, **{**MOOD["happy"], **p})
        lab_(c, t, u, 4, go, (1.03, 1.10), 960, 580); cap_card(c, "अगली सुबह", u, 2.6, 960, 150, 100)
    else:
        lab_(c, t, u, d, None, (1.05, 1.14), 960, 540, 7, .50); q = ez(t, b, b + .5)
        P_ = lambda w: pop(t, T(54, w) - .1); Y, K = mix(470, 300, q), mix(1, .62, q)
        c.save(); c.translate(960, Y); c.scale(K, K)
        cardp(c, -540, 0, P_("वही बाल्टी।"), lambda s: fig(s, PAIL, 0, 120, 1.15, 0, 0, sway=0), "वही बाल्टी", 1, t); cardp(c, 0, 0, P_("वही पानी।"), lambda s: (s.move_to(0, -190), s.curve_to(150, 10, 110, 120, 0, 120), s.curve_to(-110, 120, -150, 10, 0, -190), s.set_source_rgb(.25, .62, .92), s.fill_preserve(), s.set_source_rgb(*INK[:3]), s.set_line_width(8), s.stroke()), "वही पानी", 1, t); cardp(c, 540, 0, P_("वही पत्तियाँ।"), lambda s: fig(s, SLEAF, 0, 110, 1.35, 0, 0, sway=0), "वही पत्तियाँ", 1, t, 460)
        c.restore()
        k = pop(t, b)
        if k > .03:
            c.save(); c.translate(560, 780); c.rotate(math.pi / 2 - .06); thing(c, STICK, 0, 0, 1.5 * k); c.restore(); cross_(c, 560, 780, 110, ez(t, b + .3, b + .6))
            arrow_side(c, 960, 780, k * .8)
        k = pop(t, g)
        if k > .03:
            light(c, GLOW, 1380, 760, 5 * k, .5); c.save(); c.translate(1380, 780); c.rotate(math.pi / 2 - .06); thing(c, GLASSROD, 0, 0, 1.9 * k); c.restore(); tt(c, "काँच की छड़!", 120, 1380, 650, k, -2, "#8fd0ff", "#0c2038")


def arrow_side(c, x, y, k):
    c.save(); c.translate(x, y); c.rotate(math.pi / 2); arrow_(c, 0, 0, k, True, (.95, .72, .16)); c.restore()


@shot(55)
def f55(c, t, u, d):                                            # half an hour of stirring
    L = [("5 मिनट", T(55, "पाँच") - .1, 5), ("10 मिनट", T(55, "दस") - .1, 10), ("30 मिनट", T(55, "आधा") - .1, 30)]; n = sum(t > w for _, w, _ in L)
    def go():
        fig(c, HEADM2[0], 1560, 1010, 1.75, t, 2)
        stirring(c, t, 620, 1240, 1.38, 1110, 1000, 1.55, ("calm", "calm", "worry", "fear")[n], 0, 1, GLASSROD, col=INDOOR, sweat=(0, 0, 2, 3)[n], smile=(.4, .3, -.2, -.5)[n])
    lab_(c, t, u, d, go, (1.04, 1.18), 960, 580, 4)
    if n:
        s, w, m = L[n - 1]; clock(c, 205, 190, 110, m * 6, pop(t, w), t); tt(c, s, 100, 215, 380, pop(t, w), 0, "#ffffff", NOTEXT)


@shot(56)
def f56(c, t, u, d):                                            # water stays water
    a = T(56, "पानी ही") - .1; z = mix(1.0, 1.12, u / d)
    lab_(c, t, u, d, None, (1.2, 1.3), 960, 640, 9, .55); c.save(); c.translate(960, 640); c.scale(z, z); c.translate(-960, -640); pail(c, 960, 1250, 3.1, t, 0, .7); c.restore()
    tt(c, "पानी!", 300, 960, 250, pop(t, a), -3, "#8fd0ff", "#0c2038")


@shot(57)
def f57(c, t, u, d):
    a = T(57, "मेरा") - .1
    q = max(0, 1 - (t - a) / .5) * (t > a); loc(c, "petrol:lab", 880 + 12 * q * math.sin(t * 60), 540, mix(1.14, 1.32, u / d), lambda: man(c, MDN, 660, 1310, 1.65, t, "angry", Q.rest_n(t), Q.finger_f(t, lv(t)) if t < a else Q.fist_f(t, lv(t)), say=57, col=INDOOR, look=(.7, 0), sweat=3), 0, 6)
    k = pop(t, a); tt(c, "मेरा डंडा!", 210, 1390, 260, k * (1 + .03 * math.sin(t * 17)), 4, "#ffffff", "#7a1010")


@shot(58)
def f58(c, t, u, d):                                            # silence inside, a story outside
    a = T(58, "पर बाहर") - .1
    if t < a:
        def go():
            fig(c, HEADM2[0], 960, 1020, 1.80, t, 2); act(c, ASH, 1420, 1020, .76, t, INDOOR, **{**MOOD["doubt"], **Q.rest(t), "flip": True}); act(c, CHA, 480, 1020, .74, t, INDOOR, **{**MOOD["doubt"], **Q.rest(t)})
        lab_(c, t, u, 3, go, (1.10, 1.18), 960, 560)
    else:
        w = t - a
        def go():
            crowd_(c, t, (140, 420, 700, 1180, 1460, 1740), 960, 1.35, 1, None, 4)
        loc(c, "petrol:college", 960, 590, mix(1.05, 1.16, w / 3.4), go); heads(c, t, 1010, 1.0, 8, 20, 265)
        for i, (x, y) in enumerate(((330, 250), (900, 190), (1500, 260))):
            k = pop(t, a + .5 + .45 * i); bubble(c, ("झूठा?", "मारा उसे?", "ग़रीब को?")[i], x, y, k, 1 if i % 2 else -1, 74) if k > .03 else None


@shot(59)
def f59(c, t, u, d):
    def go():
        crowd_(c, t, (120, 380, 1500, 1780), 960, 1.35, 2, None, 14); talk_fig(c, THROWER, 59, 940, 1060, 2.05, t, 1, False)
    loc(c, "petrol:college", 960, 570, mix(1.06, 1.20, u / d), go, .4 * lv(t) * math.sin(t * 19)); tt(c, "जल रहे हैं!", 190, 1420, 200, pop(t, T(59, "जल") - .1), 4, "#ffffff", "#7a1010")


@shot(60)
def f60(c, t, u, d):                                            # a stone, a window, an end
    a, b = T(60, "काँच") - .15, T(60, "और test") - .1
    if t < a:
        q = min(1, u / max(.3, a - (T(60) - .1))); sky(c, (.36, .62, .86), (.74, .86, .93)); loc(c, "petrol:college", mix(700, 1200, q), 420, 1.5, None, 0, 9)
        c.save(); c.translate(mix(250, 1500, q), 620 - 380 * math.sin(math.pi * q * .8)); c.rotate(t * 14); thing(c, STONE_, 0, 0, 1.5 + 1.6 * q); c.restore()
        for i in range(9):
            Y = 130 + 100 * i; c.move_to(120 + 90 * (i % 3), Y); c.line_to(120 + 90 * (i % 3) + 420, Y - 14); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(5); c.stroke()
    else:
        w = t - a; q = max(0, 1 - w / .5)
        def go():
            fig(c, HEADM2[0], 980, 1020, 1.75, t, 2, True); act(c, CHA, 1400, 1020, .74, t, INDOOR, **{**MOOD["fear"], **Q.rest(t), "flip": True}); act(c, ASH, 1700, 1020, .76, t, INDOOR, **{**MOOD["stun"], **Q.rest(t), "flip": True})
            for i in range(14):                                 # the glass of the left window
                s = (SHARD1, SHARD2, SHARD3, SHARD4)[i % 4]; vx, vy = 260 + 90 * (i % 5), -300 + 70 * (i % 7); X, Y = 260 + vx * w, 260 + vy * w + 1500 * w * w
                if Y < 1000:
                    thing(c, s, X, Y, .55 + .1 * (i % 3), w * 300 + i * 50)
                else:
                    thing(c, s, 260 + vx * .75 + 14 * i, 985 + 5 * (i % 4), .42, i * 50, ky=.5)
            fig(c, STONE_, mix(250, 700, min(1, w / .7)), 1000 if w > .55 else mix(300, 1000, (w / .55) ** 2), .9, 0, 0, sway=0)
        loc(c, "petrol:lab", 900 + 16 * q * math.sin(t * 70), 570, mix(1.06, 1.12, w / 3), go); flash(c, w, .8, .12)
        if t > b:
            stamp(c, "TEST बंद!", 980, 330, t - b - .1, -8, RED, 190)


@shot(61)
def f61(c, t, u, d):                                            # the night before
    a, b = T(61, "अगली") - .1, T(61, "और उसी") - .1
    if t < b:
        z = mix(1.04, 1.16, ez(u, 0, 5)); loc(c, "petrol:stage", 960, 560, z, None, 0, 0, .46); c.set_source_rgba(.03, .05, .22, .30); c.paint(); on = ez(t, a, a + .5)
        for i in range(15):                                     # the little lamps of the stage
            x = 960 + (-500 + 1000 * i / 14) * z; y = 540 + (-262 + 26 * math.sin(math.pi * ((i * 3) % 14) / 14)) * z; q = on * (.75 + .25 * math.sin(t * 7 + i * 1.9)); light(c, GLOW, x, y, 1.1, .8 * q); c.arc(x, y, 9, 0, 7); c.set_source_rgba(1, .95 - .3 * (i % 3 == 1), .55 - .2 * (i % 3 == 2), .25 + .75 * q); c.fill()
        light(c, GLOW, 960, 660, 9.5, .42 * on)
        chip(c, "शनिवार की रात", 960, 150, pop(t, T(61) + .05), (.12, .16, .36), 100) if t < a else tt(c, "कल सबसे बड़ा SHOW!", 140, 960, 160, pop(t, T(61, "सबसे") - .1), -2, "#ffe27a", "#7a1010")
    else:
        paper(c, t, ((.10, .06, .10), (.30, .14, .16))); form(c, 560, 540, 1.15 * pop(t, b), -5); k = pop(t, T(61, "पैसे") - .15); tinbox(c, 1370, 860, 2.0 * k, t, True, .35)
        for i in range(8):
            v = ((t - T(61, "पैसे")) * .8 - i * .12)
            if 0 < v < 1:
                c.save(); c.translate(mix(1370, 640, v), 600 - 260 * math.sin(math.pi * v)); c.rotate(v * 5 + i); box(c, -62, -30, 124, 60, 5, (.70, .82, .64), (.12, .22, .12), 4, .1); word(c, txt("₹", 40, "#1f5a30", "#ffffff", 0), 0, 0); c.restore()


# ---------- 7. the night
@shot(62)
def g62(c, t, u, d):
    a = T(62, "और कुआँ...") - .1
    def go():
        man(c, SETH, 660, 1250, 1.50, t, "greed", Q.belly_n(SETH, t), Q.hold_f(t, 1000, 160, lambda q: notes(q, 20, -30, .95, 8)), say=62, col=(.05, .05, .16, .20), look=(.6, 0)); fig(c, WELL, 1450, 1000, 1.05, 0, 0, sway=0) if t > a else None
    loc(c, "petrol:court", 980, 570, mix(1.05, 1.16, u / d), go, 0, 4, .55); c.set_source_rgba(.03, .05, .22, .18); c.paint()
    tt(c, "₹5 लाख!", 220, 1360, 230, pop(t, T(62, "लाख") - .1) if t < a else 0, 3, "#ffe27a", "#0a3018"); tt(c, "+ कुआँ!", 200, 1400, 230, pop(t, a), 3, "#8fd0ff", "#0c2038")


@shot(63)
def g63(c, t, u, d):                                            # asleep with the box in his lap
    a = T(63, "चंदू") - .1; q = ez(t, a, a + 1.6)
    def go():
        fig(c, SLEEPER[0], 1200, 1010, 1.75 * (1 + .006 * math.sin(t * 1.6)), t, 0, sway=.3); man(c, CHA, mix(-60, 390, q), 1230, 1.22, t, "sad", Q.rest(t), col=(.04, .05, .16, .30), tears=1 if t > a + 1.5 else 0, look=(.75, .35))
    loc(c, "petrol:room", mix(1160, 920, q), 600, mix(1.32, 1.08, q), go, 0, 2, .72); c.set_source_rgba(.03, .04, .16, .16); c.paint()
    for i in range(3):
        v = (t * .35 + i / 3) % 1; tt(c, "z", 70 + 40 * v, mix(1290, 1480, v) if q > .5 else mix(1240, 1470, v), mix(420, 210, v), 1, 10, "#cfe3ff", "#0c1428", math.sin(math.pi * v) * .8)


@shot(64)
def g64(c, t, u, d):                                            # he takes one thing
    a = T(64, "और वहाँ") - .1; b = T(64, "तराज़ू।") - .12; q = ez(t, a, a + 1.0); up = ez(t, b, b + .7); X, Y = 1200, mix(905, 770, up)
    J = CHA.c["J"]["hip"]; h = lambda x, y: ((x - 600) / 1.40 + J[0], (y - 1240) / 1.40 + J[1])
    def go():
        light(c, GLOW, 1180, 640, 7 * q, .5 * q); box(c, 830, 900, 1300, 320, 8, (.30, .19, .11), INK, 8); c.rectangle(834, 904, 1292, 26); c.set_source_rgba(1, .85, .6, .16); c.fill()
        dial(c, X, Y, 1.25, 0, None, False)
        man(c, CHA, 600, 1240, 1.40, t, "firm", Q.rest_n(t), {"arm_f": {"hand": h(X - 118, Y - 150), "shape": "open"}} if t > a + .5 else Q.rest_f(t), col=(.03, .05, .18, .26), look=(.7, .1))
    loc(c, "petrol:lab", 980, 580, mix(1.05, 1.18, u / d), go, 0, 4, .42); c.set_source_rgba(.02, .04, .18, .16); c.paint()
    tt(c, "तराज़ू", 220, 1420, 230, pop(t, b), 3, "#ffe27a", NOTEXT)
