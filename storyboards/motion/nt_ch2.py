# Chapters 3 and 4 of the note story: two hungry days, six parathas, a lie, a note from the floor. Runs inside note_full.py.
FIRE = (.75, .36, .05, .10)


def table3(c, t, x=700, y=1010, k=1.75, s=None, seed=0, col=FIRE):
    """Golu at the small table; s: which drawing of him."""
    tint(c, lambda: fig(c, s or G_EAT, x, y, k, t, seed, sway=.5), col)


def smell(c, t, x0, y0, x1, y1, a=.8, n=3):
    """The scent of the parathas, a soft ribbon that curls to a nose."""
    for j in range(n):
        for i in range(46):
            v = i / 45; q = (v + t * .35 + j * .33) % 1; X = mix(x0, x1, q); Y = mix(y0, y1, q) - 90 * math.sin(q * math.pi) + 46 * math.sin(q * 9 + t * 2.2 + j * 2) * (1 - .6 * q); r = 5 + 9 * math.sin(math.pi * q); c.arc(X, Y, r, 0, 7); c.set_source_rgba(1, .90, .66, .30 * a * math.sin(math.pi * q)); c.fill()


# ---------- 3. two days without food
@shot(17)
def c17(c, t, u, d):
    a = T(17, "आठ") - .1
    pl(c, "busstand", t, u, d, lambda: (fog(c, t, .22, 740), tint(c, lambda: fig(c, G_BENCH, 960, 960, 1.62, t, 0, sway=.25), NITE), breath(c, t, 640, 700, .9, 2.6), fog(c, t + 30, .26, 1010)), (1.04, 1.20), 960, 640)
    chip(c, "गोलू, 22 साल", 420, 170, pop(t, T(17, "गोलू।") - .05), GOLD, 110, "#ffffff", -3); chip(c, "नौकरी", 1500, 170, pop(t, T(17, "नौकरी") - .1), BLUE, 110, "#ffffff", 3); cross_(c, 1500, 170, 120, ez(t, T(17, "छूट") - .1, T(17, "छूट") + .25), 24) if t > T(17, "छूट") - .1 else None; tt(c, "8 रातें", 190, 1500, 420, pop(t, a), 3, "#ffffff", NOTEXT)


@shot(18)
def c18(c, t, u, d):                                            # and nothing to eat
    a = T(18, "कुछ") - .1
    pl(c, "busstand", t, u, d, lambda: (fog(c, t, .22, 760), man(c, GOLU, 700, 1260, 1.52, t, "sad", Q.belly_n(GOLU, t, .4), Q.rest_f(t), col=NITE, look=(.5, .25), tears=0), breath(c, t, 830, 520, 1.0)), (1.08, 1.20), 920, 560, 6, .9)
    k = pop(t, a); think(c, 1370, 330, k, lambda: thing(c, PARA, 0, 4, 1.20, 2 * math.sin(t * 2)), 900, 480, 230) if k > .03 else None; tt(c, "2 दिन", 200, 1370, 760, pop(t, T(18) + .1), 0, "#ffffff", NOTEXT)


@shot(19)
def c19(c, t, u, d):                                            # an eatery across the road
    a, b = T(19, "तवे") - .1, T(19, "और जेब") - .1
    if t < a:
        def go():
            fog(c, t, .22, 820); x, p, g = run(-160, 240, T(19) - .4, a + .6, t, .40, 22.0); act(c, GOLU, x, 985, .40, t, NITE, **{**MOOD["sad"], **p, **Q.rest_n(t), **Q.rest_f(t), "look": (.8, 0)})
        pl(c, "dhaba_out", t, u, 3, go, (1.03, 1.16), 1010, 560)
    elif t < b:
        w = t - a; pl(c, "dhaba", t, w, 3, lambda: (light(c, GLOW, 1180, 760, 7, .5), tint(c, lambda: fig(c, K_COOK, 1000, 1020, 1.72, t, 0, sway=.4), FIRE), steam(c, t, 1230, 610, 1.3, 9)), (1.10, 1.24), 1040, 620)
    else:
        w = t - b; pl(c, "dhaba_out", t, w, 3, lambda: (fog(c, t, .2, 820), tint(c, lambda: fig(c, G_POCK, 760, 1030, 1.75, t, 0, sway=.4), NITE)), (1.12, 1.20), 960, 620, 5); tt(c, "जेब: ₹0", 210, 1370, 430, pop(t, T(19, "कुछ") - .1), 3, "#ffffff", "#7a1010")


@shot(20)
def c20(c, t, u, d):                                            # the smell wins
    q = ez(t, T(20) - .1, VO.span[20][1] + .3); x = mix(330, 860, q); y = 960 - 46 * math.sin(math.pi * min(1, q * 1.1)) - 8 * math.sin(t * 4)
    def go():
        fog(c, t, .18, 830); light(c, GLOW, 1060, 640, 9, .5); smell(c, t, 1120, 620, x + 62, y - 270, 1.0); act(c, GOLU, x, y, .42, t, (.40, .22, .10, .14), **{**MOOD["happy"], **Q.rest_n(t), "arm_f": {"up": 40, "bend": 20, "shape": "open"}, "lid": .95, "smile": 1, "lean": 9, "head": -8, "near": (26 + 4 * math.sin(t * 4), 34), "far": (12, 26)})
    pl(c, "dhaba_out", t, u, d, go, (1.10, 1.42), 900, 640); tt(c, "ख़ुशबू जीत गई!", 150, 960, 190, pop(t, T(20, "जीत") - .1), -2, "#ffe27a", "#7a1010")


@shot(21)
def c21(c, t, u, d):                                            # two, four, six
    m = [(T(21, "दो") - .05, "2"), (T(21, "चार!") - .1, "4"), (T(21, "छह!") - .1, "6!")]; pl(c, "dhaba", t, u, d, lambda: man(c, GOLU, 640, 1250, 1.48, t, "greed", Q.belly_n(GOLU, t, .3), Q.finger_f(t, lv(t)), say=21, col=FIRE, look=(.7, 0), smile=1), (1.06, 1.15), 950, 570, 4)
    for i, (w, s) in enumerate(m):
        e = m[i + 1][0] if i < 2 else 1e9
        if w <= t < e:
            tt(c, s, 380, 1420, 330, pop(t, w), (-5, 4, -3)[i], "#ffe27a", "#7a1010")
            for j in range((2, 4, 6)[i]):
                thing(c, PARA, 1424 + 188 * (j % 3), 690 + 150 * (j // 3), .57 * pop(t, w + .05 * j), 0)


@shot(22)
def c22(c, t, u, d):                                            # as if there were no tomorrow
    j = 5 * abs(math.sin(t * 13))
    def go():
        table3(c, t, 760, 1030 + 0 * j, 1.95, G_EAT)
        for i in range(10):
            v = (t * 1.7 + i * .1) % 1; x = 830 + 160 * v * math.cos(i * 2.3); y = 560 + 340 * v * v - 60 * math.sin(math.pi * v); c.arc(x, y, 5 + 3 * (i % 3), 0, 7); c.set_source_rgba(.86, .62, .26, 1 - v); c.fill()
        n = min(5, 1 + int(max(0, t - T(22)) * 1.3))
        for i in range(n):
            thing(c, EPLATE, 1450 + 12 * math.sin(i * 2), 960 - 46 * i, 1.05 * pop(t, T(22) + i / 1.3))
    pl(c, "dhaba", t, u, d, go, (1.10, 1.24), 900, 620, 3)
    for i, (x, y, s) in enumerate(((1180, 220, 150), (420, 260, 130), (1500, 430, 130))):
        tt(c, "चप!", s, x, y - 14 * abs(math.sin(t * 9 + i)), pop(t, T(22) + .4 + .35 * i), (-7, 6, 9)[i], "#ffffff", NOTEXT)


@shot(23)
def c23(c, t, u, d):                                            # full stomach, full of fear
    a = T(23, "और पेट") - .1; b = T(23, "डर") - .15
    if t < a:
        pl(c, "dhaba", t, u, 2.5, None, (1.7, 1.8), 700, 760, 9, .85); thing(c, EPLATE, 960, 640, 2.7, 0); c.save(); c.translate(960, 640); [star_(c, -230 + 160 * i, -60 + 40 * (i % 2), 30, abs(math.sin(t * 5 + i)), 45, (1, 1, 1), (.7, .75, .8)) for i in range(4)]; c.restore()
    else:
        w = t - a; f = ez(t, b, b + .5); pl(c, "dhaba", t, w, 3, lambda: man(c, GOLU, 640, 1300, 1.70, t, "happy" if t < b else "worry", Q.belly_n(GOLU, t, 0), Q.rest_f(t), col=FIRE, look=(.2, .3) if t < b else (.6, -.1), sweat=0 if t < b else 4, lid=.7 if t < b else 0, wide=1.0 if t < b else 1.4), (1.14, 1.30), 920, 550, 6); dusky(c, .34 * f, (.02, .02, .10)); tt(c, "अब बिल?!", 200, 1430, 300, pop(t, b + .15), 4, "#ffffff", "#7a1010")


@shot(24)
def c24(c, t, u, d):                                            # this pocket, that pocket, this pocket again
    m = [T(24, "पहले") - .1, T(24, "फिर वो") - .1, T(24, "फिर वही") - .1, T(24, "दोबारा।") - .1]; i = max(0, sum(1 for q in m if t > q) - 1)
    pl(c, "dhaba", t, u, d, lambda: tint(c, lambda: fig(c, G_POCK, 900 + (14 if i % 2 else -14) * math.sin(t * 16) * max(0, 1 - (t - m[i]) * 1.6), 1030, 1.78, t, 0, i % 2 == 1, rot=(5 if i % 2 else -5) * max(0, 1 - (t - m[i]) * 1.4), sway=.3), FIRE), (1.08, 1.20), 920, 620, 4)
    for j, (q, s, x, y, r) in enumerate(((m[0], "ये जेब?", 400, 380, -5), (m[1], "वो जेब?", 1480, 380, 5), (m[2], "ये वाली?", 400, 640, 4), (m[3], "फिर से?!", 1480, 640, -4))):
        chip(c, s, x, y, pop(t, q), (BLUE, GREEN, GOLD, RED)[j], 120, "#ffffff", r)


@shot(25)
def c25(c, t, u, d):
    a = T(25, "कहीं") - .1
    pl(c, "dhaba", t, u, d, lambda: (tint(c, lambda: [fig(c, QUEUE[i], x, 990, 1.05, t, i, i > 1) for i, x in enumerate((1560, 1720))], (.10, .06, .10, .25)), man(c, GOLU, 760, 1260, 1.50, t, "stun", Q.head_both(GOLU, t) if t < a else {**Q.shrug(t, lv(t)), "arm_f": {"up": 42 + 6 * lv(t), "bend": 74 + 8 * lv(t)}}, say=25, col=FIRE, look=(.3, 0), sweat=4)), (1.06, 1.15), 950, 570, 4)


@shot(26)
def c26(c, t, u, d):
    a, b = T(26, "और purse") - .1, T(26, "मुफ़्तखोर!") - .1
    pl(c, "dhaba", t, u, d, lambda: (man(c, GOLU, 1730, 1250, 1.34, t, "worry", Q.rest(t), col=FIRE, flip=True, look=(.5, .3), sweat=4), man(c, MUK, 490, 1250, 1.46, t, "greed", Q.hip_n(MUK, t), Q.give_f(t, lv(t), -6) if t < b else Q.finger_f(t, lv(t)), say=26, col=FIRE, look=(.6, 0), smile=.8)), (1.06, 1.14), 960, 570, 4)
    if a < t < b:                                                # a purse with wings
        w = t - a; x, y = 960 + 50 * math.sin(t * 2), 250 - 34 * math.sin(t * 5); s = .7 + .3 * math.sin(t * 22)
        for sg in (-1, 1):
            c.save(); c.translate(x + sg * 80, y - 8); c.scale(sg, s); c.move_to(0, 0); c.curve_to(50, -90, 150, -100, 190, -60); c.curve_to(150, -40, 160, -10, 110, 0); c.curve_to(90, 26, 40, 26, 0, 14); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(7); c.stroke(); c.restore()
        c.save(); c.translate(x, y); c.scale(pop(t, a), pop(t, a)); box(c, -100, -60, 200, 124, 18, (.46, .26, .13), INK, 8); c.rectangle(-100, -14, 200, 8); c.set_source_rgba(.15, .07, .03, .6); c.fill(); c.arc(0, -8, 15, 0, 7); c.set_source_rgb(.95, .78, .30); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(4); c.stroke(); c.restore()
    stamp(c, "मुफ़्तखोर!", 1110, 190, t - b, -7, RED, 160)


@shot(27)
def c27(c, t, u, d):                                            # and out of the kitchen comes the owner
    a, b = T(27, "और तभी") - .1, T(27, "काका।") - .1
    def go():
        light(c, GLOW, 290, 560, 6, .35 * ez(t, a, a + .6)); q = ez(t, a + .2, a + 1.6); tint(c, lambda: act(c, KAK, mix(250, 330, q), mix(800, 850, q), mix(.44, .50, q), t, (0, 0, 0, .0), **{**MOOD["firm"], **Q.rest(t), "look": (.8, 0)}), (.02, .02, .06, .72 * (1 - ez(t, b - .5, b + .2)))) if t > a else None
        for i, (s, x, f_) in enumerate(((QUEUE[2], 760, True), (QUEUE[1], 940, True), (QUEUE[4], 1120, True))):
            tint(c, lambda: fig(c, s, x, 1000, 1.18, t, i, f_, sway=.2), (.05, .04, .10, .42))
        table3(c, t, 1500, 1030, 1.30, G_FEAR)
    pl(c, "dhaba", t, u, d, go, (1.04, 1.24), mix(960, 640, ez(t, a, a + 1.4)), 590, 0, .92); tt(c, "सन्नाटा...", 160, 1180, 230, pop(t, T(27, "चुप") - .1) * (1 - ez(t, a, a + .2)), 0, "#ffffff", NOTEXT); chip(c, "काका, ढाबे के मालिक", 1290, 190, pop(t, b), (.45, .16, .10), 100, "#ffffff", 2)


@shot(28)
def c28(c, t, u, d):                                            # heavy steps
    a, b = T(28, "चेहरे") - .1, T(28, "और वो") - .1; beat = .62
    if t < a:
        w = t - T(28) + .1; s = (w % beat) / beat; n = int(w / beat); thud = max(0, 1 - s * 5) if w > 0 else 0; pl(c, "dhaba", t, u, 2, None, (2.1, 2.2), 700, 860, 5, .8)
        x, p, g = run(330, 330 + 520 * 2.4 / 2, T(28) - .3, T(28) + 2.2, t, 1.9, 17.0); act(c, KAK, x + 240, 1000, 1.90, t, FIRE, **{**MOOD["firm"], **p, **Q.rest(t)})   # only his legs
        tt(c, "धम!", 230, 1500, 300, thud * .4 + .75 if w > 0 else 0, 5, "#ffffff", NOTEXT)
    elif t < b:
        w = t - a; pl(c, "dhaba", t, w, 2.5, lambda: man(c, KAK, 860, 1360, 1.86, t, "firm", Q.rest(t), col=FIRE, look=(.35, .1), lid=.16), (1.16, 1.30), 930, 560, 7, .9)
    else:
        w = t - b; q = ez(t, b, VO.span[28][1] + .4); pl(c, "dhaba", t, w, 3, lambda: (table3(c, t, 560, 1030, 1.60, G_FEAR), act(c, KAK, mix(1680, 1240, q), 1015, .62, t, FIRE, **{**MOOD["firm"], **run(1680, 1240, b, VO.span[28][1] + .4, t, .62, 20.0)[1], **Q.rest(t), "flip": True})), (1.06, 1.16), 900, 600, 2)


# ---------- 4. a note from the floor
@shot(29)
def d29(c, t, u, d):
    pl(c, "dhaba", t, u, d, lambda: table3(c, t, 1080, 1640, 3.2, G_FEAR), (1.06, 1.18), 960, 540, 8, .72); q = ez(u, 0, .8)
    c.rectangle(0, 0, 1920, 130 * q); c.rectangle(0, 1080 - 130 * q, 1920, 130 * q); c.set_source_rgb(0, 0, 0); c.fill()


@shot(30)
def d30(c, t, u, d):                                            # he stops, he bends, he picks something up
    a, b, e = T(30, "रुके।") - .1, T(30, "झुके।") - .15, T(30, "और फ़र्श") - .1
    def go():
        table3(c, t, 620, 1030, 1.70, G_FEAR)
        if t < b:
            act(c, KAK, 1250, 1020, .66, t, FIRE, **{**MOOD["firm"], **Q.rest(t), "flip": True, "look": (.5, .5)})
        else:
            tint(c, lambda: fig(c, K_BEND, 1270, 1020, 1.78, t, 0, sway=.3), FIRE)
        light(c, GLOW, 990, 985, 3.0 * ez(t, e, e + .6), .85)
    pl(c, "dhaba", t, u, d, go, (1.05, 1.42), mix(940, 1010, ez(t, b, e)), mix(600, 760, ez(t, b, e)), 2, .86)


@shot(31)
def d31(c, t, u, d):                                            # the sentence
    pl(c, "dhaba", t, u, d, lambda: man(c, KAK, 700, 1280, 1.66, t, "calm", Q.rest_n(t), Q.hold_f(t, 1190, 60, lambda s: n20(s, 84, -34, .92, -6)), say=31, col=FIRE, look=(.5, .15), lid=.24), (1.10, 1.26), 940, 555, 6)


@shot(32)
def d32(c, t, u, d):
    pl(c, "dhaba", t, u, d, None, (1.3, 1.4), 960, 700, 10, .6); k = pop(u, .02); r = t * .25
    for i in range(14):
        a = i * math.pi / 7 + r; c.move_to(960, 520); c.line_to(960 + 1400 * math.cos(a - .10), 520 + 1400 * math.sin(a - .10)); c.line_to(960 + 1400 * math.cos(a + .10), 520 + 1400 * math.sin(a + .10)); c.close_path(); c.set_source_rgba(1, .85, .45, .10); c.fill()
    n20(c, 960, 520, 3.3 * k, -5 + 2 * math.sin(t * 2), glow=.9)


@shot(33)
def d33(c, t, u, d):                                            # saved
    a, b = T(33, "उसने") - .1, T(33, "और भागा!") - .1
    if t < a:
        pl(c, "dhaba", t, u, 2, lambda: man(c, GOLU, 800, 1290, 1.66, t, "happy", Q.chest_n(GOLU, t), Q.rest_f(t), col=FIRE, look=(.4, .1), lid=.4, smile=1), (1.12, 1.20), 920, 550, 6); tt(c, "फ़्यू...", 190, 1420, 300, pop(t, T(33) + .3), 4, "#ffffff", NOTEXT)
    elif t < b:
        w = t - a; q = ez(t, T(33, "बाक़ी") - .1, T(33, "डाले।")); pl(c, "dhaba", t, w, 3, None, (1.4, 1.5), 860, 660, 9, .8); chip(c, "बिल", 520, 200, pop(t, a), RED, 120, "#ffffff", -3); chip(c, "बाक़ी", 1400, 200, pop(t, T(33, "बाक़ी") - .1), GREEN, 120, "#ffffff", 3); n20(c, 520, 520, 1.5 * pop(t, a), -7, "₹14"); n20(c, 1400, mix(520, 700, q), 1.5 * pop(t, T(33, "बाक़ी") - .1), 6, "₹6", (.72, .84, .66))
    else:
        w = t - b
        def go():
            tint(c, lambda: fig(c, LAUGHB[0], 420, 1010, 1.15, t, 1), (.05, .04, .10, .30)); act(c, MUK, 640, 1010, .56, t, FIRE, **{**MOOD["stun"], **Q.rest(t)}); x, p, g = run(960, 2300, b - .1, b + 1.6, t, .62, 26.0); act(c, GOLU, x, 1010, .62, t, FIRE, **{**MOOD["happy"], **p, "lean": 10, "arm_n": {"up": -50 + 30 * math.sin(t * 14), "bend": 80, "shape": "fist"}, "arm_f": {"up": 60 - 30 * math.sin(t * 14), "bend": 70, "shape": "fist"}})
        pl(c, "dhaba", t, w, 2, go, (1.04, 1.10), 1000, 590, 1)


@shot(34)
def d34(c, t, u, d):                                            # slower, slower, still
    a = T(34, "उसके") - .1; x1 = 900; x, p, g = run(180, x1, T(34) - .4, a + .5, t, .56, 22.0)
    pl(c, "busstand", t, u, d, lambda: (fog(c, t, .22, 780), act(c, GOLU, x, 985, .56, t, NITE, **{**MOOD["happy" if t < a - .8 else "worry"], **p, **Q.rest_n(t), **Q.rest_f(t), "look": (.4, .2)}), fog(c, t + 30, .26, 1010)), (1.04, 1.34), mix(960, 900, u / d), 620)


@shot(35)
def d35(c, t, u, d):                                            # but nothing had fallen
    a, b = T(35, "उसकी") - .1, T(35, "Purse") - .1
    pl(c, "busstand", t, u, d, lambda: (fog(c, t, .22, 780), man(c, GOLU, 640, 1260, 1.52, t, "stun", Q.chest_n(GOLU, t) if t < a else Q.belly_n(GOLU, t, 0), Q.finger_f(t, .2) if t < a else Q.rest_f(t), col=NITE, look=(.4, -.1))), (1.08, 1.22), 920, 560, 6)
    k = pop(t, a) * (1 - ez(t, b, b + .2)); think(c, 1390, 360, k, lambda: fig(c, G_POCK, 0, 236, .96, 0, 0, sway=0), 880, 480, 270) if k > .03 else None; k = pop(t, b)
    if k > .03:
        c.save(); c.translate(1390, 400); c.scale(1.7 * k, 1.7 * k); box(c, -100, -60, 200, 124, 18, (.46, .26, .13), INK, 8); c.rectangle(-100, -14, 200, 8); c.set_source_rgba(.15, .07, .03, .6); c.fill(); c.arc(0, -8, 15, 0, 7); c.set_source_rgb(.95, .78, .30); c.fill(); c.restore(); cross_(c, 1390, 400, 200, ez(t, T(35, "नहीं") - .15, T(35, "नहीं") + .2), 40) if t > T(35, "नहीं") - .15 else None


@shot(36)
def d36(c, t, u, d):                                            # whose note was it
    a = T(36, "किसका") - .15
    pl(c, "dhaba_out", t, u, d, lambda: fog(c, t, .22, 840), (1.05, 1.24), 980, 560, 3, .72); k = pop(u, .05); n20(c, 960, 420, 2.4 * k, 4 * math.sin(t * 1.4), glow=.7); tt(c, "किसका था?", 240, 960, 800, pop(t, a), -2, "#ffe27a", "#7a1010")


@shot(37)
def d37(c, t, u, d):                                            # he had known from the start
    a, b, e, g = T(37, "फिर भी") - .1, T(37, "भिखारी") - .1, T(37, "बस") - .1, T(37, "ये शायद") - .1
    def go():
        light(c, GLOW, 900, 640, 10, .45); tint(c, lambda: fig(c, K_GIVE, 1230, 1020, 1.50, t, 0, sway=.5), FIRE)
    pl(c, "dhaba", t, u, d, go, (1.05, 1.13), 1020, 600, 3, .92)
    if t < e:
        for i, (s, q) in enumerate((("चोर", a + .5), ("भिखारी", b))):
            k = pop(t, q); chip(c, s, 420, 330 + 250 * i, k, (.24, .10, .08), 150, "#ffffff", -3 + 5 * i); cross_(c, 420, 330 + 250 * i, 130, ez(t, q + .25, q + .55), 28) if t > q + .25 else None
    else:
        k = pop(t, g); bubble(c, "ये शायद आपसे गिर गया था", 590, 150, k, 1, 84) if k > .03 else None; hearts(c, t, 1240, 470, 5, 200, 280, 1.0) if t > g else None


@shot(38)
def d38(c, t, u, d):                                            # the first page
    a = T(38, "और पहले") - .1; m = [(T(38, "काका।") - .15, T(38, "काका।") + .45), (T(38, "बीस") - .1, T(38, "रुपये।") + .3), (T(38, "एक दिन") - .1, VO.span[38][1] + .1)]
    if t < a:
        pl(c, "busstand", t, u, 3, lambda: (fog(c, t, .20, 780), light(c, GLOW, 860, 760, 7, .35), tint(c, lambda: fig(c, G_WRITE, 900, 1000, 1.80, t, 0, sway=.4), NITE), fog(c, t + 30, .2, 1020)), (1.06, 1.18), 920, 640)
    else:
        w = t - a; pl(c, "busstand", t, w, 6, None, (1.3, 1.4), 900, 640, 10, .7); light(c, GLOW, 960, 520, 11, .5); q = [0 if t < x else min(1, (t - x) / max(.1, y - x)) for x, y in m]; z = 1.02 + .05 * w / 6; page_(c, 960, 560, z, (("काका", q[0], "#1a2f7a"), ("₹20", q[1], "#1a2f7a"), ("एक दिन लौटाने हैं", q[2], "#7a1010")), "एहसान की कॉपी", 1080)
