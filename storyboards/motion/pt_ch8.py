# Chapters 8 to 13 of the petrol story: a scale in the crowd, what was in the stick, a father, a name on a door, and what is real. Runs inside petrol_full.py.


def show_(c, t, u, d, f, z=(1.04, 1.12), cx=960, cy=570, blur=0, k=1.0, front=True, rot=0):
    loc(c, "petrol:stage", cx, cy, mix(z[0], z[1], u / d), f, rot, blur, k)
    if front:
        heads(c, t, 1010, 1.0, 9, -30, 250, amp=0)


def settle(q, a, b, v=5.0, w=11.0):
    """A pointer that swings from a to b and comes to rest."""
    return a if q <= 0 else b + (a - b) * math.exp(-v * q) * math.cos(w * q)


# ---------- 8. weigh it first
@shot(65)
def h65(c, t, u, d):
    a = T(65, "मदन") - .1; f = T(65, "कि भीड़") - .05; tm = min(t, f)
    if t < a:
        loc(c, "petrol:square", 960, mix(560, 610, u / 4), mix(1.02, 1.14, u / 4), lambda: (folk(c, t, (120, 330, 540, 760, 980, 1200, 1410, 1620, 1820), 930, 1.02, 1, None, 8), folk(c, t, (40, 280, 560, 850, 1130, 1420, 1690, 1890), 1080, 1.45, 4, None, 10)))
        tt(c, "इतवार!", 240, 960, 190, pop(t, T(65) + .05), -3, "#ffe27a", "#7a1010")
    else:
        up = ez(t, T(65, "उठाया") - .3, T(65, "उठाया") + .2); w = t - a; hop = .06 * math.sin(tm * 9)
        def go():
            pail(c, 1330, 985, 1.55, t, 0, .4)
            man(c, MDN, 800, 1240, 1.42, tm, "happy" if t < f + .4 else "stun", Q.rest_n(tm), Q.hold_f(tm, mix(1000, 960, up), mix(230, -40, up), lambda s: thing(s, STICK, 0, -40, 1.35, mix(8, 24, up) + 40 * hop * up)), col=SUN, still=1 if t < f else 0, look=(.6, -.1) if t < f + .4 else (.8, .35), smile=1)
        show_(c, t, u, d, go, (1.05, 1.12))
        if t > f:
            dark(c, .30 * ez(t, f, f + .3)); tt(c, "रुकिए!", 170, 1500, 760, pop(t, VO.span[65][1] + .02), 4, "#ffffff", "#0c2038")


@shot(66)
def h66(c, t, u, d):                                            # a young man with a scale
    def go():
        folk(c, t, (150, 420, 1500, 1790), 1000, 1.45, 1, (.05, .05, .09, .30), 0); light(c, GLOW, 940, 520, 7, .45)
        man(c, CHA, 780, 1250, 1.52, t, "firm", Q.rest_n(t), Q.hold_f(t, 965, 95 - 26 * lv(t), lambda s: dial(s, 60, 160, .92, 0, None, False)), say=66, col=SUN, look=(.65, -.1))
    loc(c, "petrol:square", 940, 560, mix(1.06, 1.26, u / d), go, 0, 4); tt(c, "पहले तौलो!", 180, 1420, 170, pop(t, T(66, "तौल") - .1), 3, "#ffe27a", "#0c2038")


@shot(67)
def h67(c, t, u, d):
    a = T(67, "Petrol") - .1
    show_(c, t, u, d, lambda: man(c, MDN, 640, 1270, 1.58, t, "fear" if t < a else "happy", Q.rest_n(t), Q.shrug(t, lv(t)) if False else Q.give_f(t, lv(t)), say=67, col=SUN, look=(.7, .15), sweat=3, smile=.9), (1.10, 1.24), 860, 540, 5, front=False)
    k = pop(t, a); pail(c, 1450, 760, 1.55 * k, t, 1, .6) if k > .03 else None; tt(c, "Petrol देखो!", 150, 1440, 180, k, 3, "#ffe27a", "#7a1010")


@shot(68)
def h68(c, t, u, d):
    def go():
        folk(c, t, (120, 400, 1500, 1800), 1000, 1.45, 2, None, 6); man(c, GOLU, 820, 1240, 1.45, t, "happy", Q.rest_n(t), Q.give_f(t, lv(t)), say=68, col=SUN, smile=1)
    loc(c, "petrol:square", 940, 570, mix(1.08, 1.18, u / d), go, 0, 3); tt(c, "डंडा ही तो है!", 160, 1330, 170, pop(t, T(68, "डंडा") - .05), 3, "#ffffff", "#7a1010")


def onscale(c, t, u, d, g, item, z=(1.05, 1.18), k=2.35, x=760, blur=6, dk=.8):
    """The scale fills the picture."""
    loc(c, "petrol:stage", 960, 620, mix(z[0], z[1], u / d) + .3, None, 0, blur, dk); q = mix(1, 1.07, u / d); box(c, -60, 985, 2040, 200, 0, (.42, .27, .15), INK, 8); c.save(); c.translate(x, 1000); c.scale(q, q); dial(c, 0, 0, k, g, item); c.restore()


@shot(69)
def h69(c, t, u, d):
    a = T(69) + .20; w = STICK.get_height() / 2
    g = settle(t - a, 0, 900)
    onscale(c, t, u, d, g, lying(None, 1.0) if t > a - .02 else None)
    if t <= a:
        c.save(); c.translate(760, mix(-100, 300, ez(t, a - .35, a))); c.rotate(math.pi / 2 - .05); thing(c, STICK, 0, 0, 2.35); c.restore()
    tt(c, "900", 420, 1440, 420, pop(t, T(69, "900") - .1), 3, "#ffe27a", "#0c2038"); tt(c, "gram", 170, 1440, 660, pop(t, T(69, "gram।") - .1), 0, "#ffffff", "#0c2038")


@shot(70)
def h70(c, t, u, d):                                            # the same wonder once more
    m = [(T(70, "दस") - .1, 10), (T(70, "बीस") - .1, 20)]; a = T(70, "और पानी") - .1; b = T(70, "भीड़") - .1; g = ez(t, T(70, "वही") - .2, T(70, "परत।") + .2)
    if t < b:
        z = ez(t, a, a + 1.0)
        def go():
            stirring(c, t, 700, 1240, 1.40, 1200, 985, 1.6, "happy" if t < a else "greed", g, 1)
        loc(c, "petrol:stage", mix(960, 1300, z), mix(570, 690, z), mix(1.05, 1.80, z), go)
        for i, (w, n) in enumerate(m):
            if t > w and t < (m[i + 1][0] if i == 0 else a + .2):
                clock(c, 240, 210, 120, n * 6, pop(t, w), t); tt(c, f"{n} मिनट", 110, 250, 410, pop(t, w), 0, "#ffffff", NOTEXT)
        tt(c, "फिर वही परत!", 160, 1300, 130, pop(t, T(70, "सुनहरी") - .1), -3, "#ffe27a", "#5a3208")
    else:
        w = t - b
        def go():
            folk(c, t, (130, 360, 1560, 1790), 960, 1.35, 0, None, 30)
            for i, (f_, x, k) in enumerate(((LAUGHB[0], 590, 1.32), (LAUGHG[0], 1340, 1.32), (JUMPER[0], 960, 1.30))):
                fig(c, f_, x, 1010 - (80 if i == 2 else 40) * abs(math.sin(w * 5.2 + i * 1.1)), k, t, i, i == 1)
        loc(c, "petrol:square", 960, 570, mix(1.06, 1.14, w / 2), go); confetti(c, w, 90); tt(c, "PETROL! PETROL!", 176, 960, 138, pop(t, b + .05), -2, "#ffe27a", "#7a1010")


@shot(71)
def h71(c, t, u, d):                                            # once more on the scale
    a = T(71, "और डंडा...") - .1; b = T(71, "रख") - .05
    if t < a:
        def go():
            pail(c, 1330, 985, 1.5, t, 1, .3); act(c, MDN, 1560, 1030, .74, t, SUN, **{**MOOD["stun"], **Q.rest(t), "flip": True, "look": (.6, 0)})
            man(c, CHA, 620, 1240, 1.42, t, "firm", Q.rest_n(t), {"arm_f": {"up": mix(10, 66, ez(t, T(71, "हाथ") - .2, T(71, "बढ़ाया।"))), "bend": 26}}, col=SUN, look=(.75, 0))
        show_(c, t, u, 3.2, go, (1.05, 1.12), 960, 570, 3); dark(c, .18)
    else:
        w = t - a; q = ez(t, a, b); off = ez(t, b + .12, b + .5)
        onscale(c, t, w, 2.4, settle(t - b, 0, 675) if t > b else 0, lying(None, 1.0) if t > b else None, (1.05, 1.12)); y = mix(60, 318, q)
        if t <= b:
            c.save(); c.translate(760, y); c.rotate(math.pi / 2 - .05); thing(c, STICK, 0, 0, 2.35); c.restore()
        arm_(c, mix(620, -500, off), (y if t <= b else 318) - 6, 2.0, -84, CHA, "fore_fist", 900, (.47, .62, .80)); dark(c, .22)


@shot(72)
def h72(c, t, u, d):
    onscale(c, t, u, d, 675, lying(None, 1.0), (1.12, 1.34)); dark(c, .22)
    k = pop(t, T(72) - .05); flash(c, t - T(72), .6, .12); tt(c, "675", 460, 1440, 430, k * (1 + .02 * math.sin(t * 9)), 3, "#ff6a4a", "#2a0808"); tt(c, "gram", 170, 1440, 690, k, 0, "#ffffff", "#2a0808")


@shot(73)
def h73(c, t, u, d):
    a = T(73, "और जो") - .1; b = T(73, "अब") - .1
    if t < a:
        show_(c, t, u, d, lambda: man(c, CHA, 420, 1240, 1.36, t, "firm", Q.rest_n(t), Q.finger_f(t, lv(t)), say=73, col=SUN, look=(.7, -.05)), (1.05, 1.10), 960, 570, 6, .75, False)
        slate(c, 1270, 470, 1.0 * pop(t, T(73) - .1), t, (("पहले", "900", T(73) + .15, "#ffe27a"), ("अब", "675", T(73) + .5, "#ff9d7a"), ("कम हुआ", "225", T(73, "225") - .05, "#8af0a8")))
    else:
        w = t - a
        def go():
            man(c, CHA, 640, 1250, 1.48, t, "calm", Q.rest_n(t), Q.point_f(t, lv(t), 58), say=73, col=SUN, look=(.7, .2), smile=.35); pail(c, 1370, 990, 1.75, t, 1, .5)
        show_(c, t, w, d - (a - T(73)), go, (1.06, 1.18), 980, 570, 4, 1.0, False)
        tt(c, "अब इसे तौलो!", 170, 1330, 190, pop(t, b), 3, "#ffe27a", "#0c2038")


@shot(74)
def h74(c, t, u, d):                                            # the golden layer goes into a bottle
    a = T(74, "और तौला।") - .15
    if t < a:
        def go():
            pail(c, 1330, 985, 1.7, t, 1 - .9 * ez(t, T(74, "एक बोतल") - .2, a), .5)
            man(c, ASH, 640, 1240, 1.42, t, "calm", Q.rest_n(t), Q.hold_f(t, 1010, 150, lambda s: tool(s, BOTTLE, .5, .55, 1.25, 4)), col=SUN, look=(.7, .15), smile=.1)
        show_(c, t, u, 4, go, (1.06, 1.18), 980, 570, 4, 1.0, False)
        chip(c, "ऊपर वाला petrol", 1370, 200, pop(t, T(74, "परत") - .1), GOLD, 100)
    else:
        q = ez(t, a, a + .45); w = t - a; on = w > .45
        onscale(c, t, w, 2.0, settle(w - .45, 0, 225) if on else 0, standing(BOTTLE, .74) if on else None, (1.05, 1.10), 1.95); dark(c, .18)
        if not on:
            c.save(); c.translate(760, mix(-240, 352, q)); thing(c, BOTTLE, 0, 0, 1.44); c.restore()


@shot(75)
def h75(c, t, u, d):                                            # the same number
    onscale(c, t, u, d, 225, standing(BOTTLE, .74), (1.10, 1.30), 1.95); dark(c, .18); k = pop(t, T(75) - .05); flash(c, t - T(75), .8, .14)
    tt(c, "225", 460, 1440, 380, k * (1 + .02 * math.sin(t * 9)), 3, "#8af0a8", "#0a3018"); tt(c, "gram", 170, 1440, 630, k, 0, "#ffffff", "#0a3018"); chip(c, "वही 225!", 1440, 830, pop(t, VO.span[75][1] - .1), GREEN, 100)


@shot(76)
def h76(c, t, u, d):                                            # a needle would be heard
    a = T(76, "सुई") - .1; q = min(1, max(0, (t - a) / .75)); tm = T(76)
    def go():
        crowd_(c, tm, (110, 330, 560, 1370, 1600, 1810), 970, 1.35, 1, None, 0); man(c, MDN, 960, 1240, 1.32, tm, "fear", Q.rest(tm), col=SUN, still=0, look=(0, .5))
    loc(c, "petrol:square", 960, 570, mix(1.05, 1.13, u / d), go); c.set_source_rgba(.04, .06, .16, .34); c.paint()
    if t > a:
        x, y = 1230, mix(120, 905, q * q); r = mix(8, 92, q) if q < 1 else 92 - 8 * math.exp(-6 * (t - a - .75)) * math.cos(26 * (t - a - .75))
        c.save(); c.translate(x, y); c.rotate(math.radians(r)); c.move_to(0, -80); c.line_to(0, 80); c.set_source_rgb(.05, .04, .05); c.set_line_width(15); c.set_line_cap(RND); c.stroke(); c.move_to(0, -78); c.line_to(0, 78); c.set_source_rgb(.86, .90, .96); c.set_line_width(8); c.stroke(); c.restore()
        v = (t - a - .75) / .9
        if 0 < v < 1:
            for i in range(3):
                e = v - i * .16
                if e > 0:
                    c.save(); c.translate(x, 912); c.scale(1, .30); c.arc(0, 0, 40 + 330 * e, 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, .8 * (1 - v)); c.set_line_width(7); c.stroke()
        tt(c, "टिंग!", 130, 1430, 760, pop(t, a + .78), 6, "#ffffff", "#0c2038")


# ---------- 9. what was in the stick
def steam(c, t, x, y, k=1.0, n=7):
    for i in range(n):
        v = (t * .5 + i / n) % 1; c.save(); c.translate(x + 60 * k * math.sin(i * 2.3 + t * .8), y - 230 * k * v); c.scale(k * (.5 + .9 * v), k * (.6 + 1.0 * v)); c.translate(-100, -100); P.put(c, PUFF, 1, .55 * math.sin(math.pi * v)); c.restore()


def pot_(c, x, y, k, t, front=False):
    """A steel pot of hot water; front: only its near wall."""
    c.save(); c.translate(x, y); c.scale(k, k)
    if not front:
        c.save(); c.scale(1, .26); c.arc(0, 0, 250, 0, 7); c.restore(); c.set_source_rgb(.62, .66, .72); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(8); c.stroke()
        c.save(); c.translate(0, 14); c.scale(1, .24); c.arc(0, 0, 226, 0, 7); c.restore(); c.set_source_rgb(.42, .74, .92); c.fill()
        for i in range(8):
            v = (t * 1.1 + i / 8) % 1; c.arc(170 * math.sin(i * 2.4), 14 + 34 * math.cos(i * 1.7), 4 + 10 * v, 0, 7); c.set_source_rgba(.92, .98, 1, .9 * (1 - v)); c.set_line_width(4); c.stroke()
    else:
        c.move_to(-250, 0); c.save(); c.scale(1, .26); c.arc_negative(0, 0, 250, math.pi, 0); c.restore(); c.line_to(232, 230); c.curve_to(228, 268, 200, 280, 160, 284); c.line_to(-160, 284); c.curve_to(-200, 280, -228, 268, -232, 230); c.close_path()
        g = cairo.LinearGradient(-250, 0, 250, 0); [g.add_color_stop_rgb(p, *[v] * 2, v + .03) for p, v in ((0, .50), (.25, .86), (.5, .68), (.8, .80), (1, .46))]; c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(8); c.stroke()
        for s in (-1, 1):
            c.move_to(s * 246, 60); c.curve_to(s * 320, 56, s * 320, 130, s * 240, 128); c.set_source_rgb(*INK[:3]); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(.55, .58, .64); c.set_line_width(12); c.stroke()
    c.restore()


@shot(77)
def i77(c, t, u, d):                                            # hot water, and wax runs out of the wood
    a, b = T(77, "गर्म") - .2, T(77, "और लकड़ी") - .1; m = T(77, "मोम") - .15; dn = ez(t, a, a + .6); up = ez(t, b, b + .7)
    loc(c, "petrol:stage", 960, 620, mix(1.30, 1.42, u / d), None, 0, 7, .62); z = mix(1, 1.12, ez(t, b, VO.span[77][1])); c.save(); c.translate(960, 560); c.scale(z, z); c.translate(-960, -560)
    fig(c, STOVE_, 960, 1130, 1.35, 0, 0, sway=0); pot_(c, 960, 640, 1.05, t); y = mix(mix(120, 480, dn), 250, up); rot = 6
    c.save(); c.rectangle(-300, -600, 2600, 600 + 662); c.clip(); c.translate(960, y); c.rotate(math.radians(rot)); thing(c, STICK, 0, 0, 1.75)
    tip = STICK.get_height() / 2 * 1.75 / 2
    if t > m:                                                   # wax: a soft plug that runs down in drops
        q = min(1, (t - m) / 1.4)
        c.move_to(-26, tip - 6); c.curve_to(-30, tip + 40 * q, -14, tip + 60 * q, -10, tip + 96 * q); c.curve_to(-6, tip + 110 * q, 6, tip + 110 * q, 8, tip + 80 * q); c.curve_to(12, tip + 50 * q, 28, tip + 40 * q, 26, tip - 6); c.close_path(); c.set_source_rgb(.97, .93, .80); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(5); c.stroke()
    c.restore()
    if t > m + .5:
        for i in range(4):
            v = ((t - m - .5) * 1.1 + i / 4) % 1; Y = mix(y + tip + 90, 648, v * v); c.arc(948 + 5 * math.sin(i * 2), Y, 11, 0, 7); c.set_source_rgb(.97, .93, .80); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(4); c.stroke()
    pot_(c, 960, 640, 1.05, t, True); steam(c, t, 960, 600, 1.2); arm_(c, 975, y - 205, 1.5, -78, CHA, "fore_fist", 1200, (.47, .62, .80)); c.restore()
    tt(c, "मोम!", 260, 1480, 300, pop(t, m + .1), 4, "#fff3c4", "#5a3208")


def cutstick(c, x, y, k, rot=180, a=1.0):
    """The stick, cut open along its length."""
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); thing(c, STICK_X, 0, 0, k, 0, False, a); c.restore()


def point_(c, x0, y0, x1, y1, k, col=(1, 1, 1)):
    """A line from the words to the place."""
    if k < .05:
        return
    X, Y = mix(x0, x1, k), mix(y0, y1, k); c.move_to(x0, y0); c.line_to(X, Y); c.set_source_rgb(.05, .04, .05); c.set_line_width(15); c.set_line_cap(RND); c.stroke(); c.move_to(x0, y0); c.line_to(X, Y); c.set_source_rgb(*col); c.set_line_width(7); c.stroke(); c.arc(X, Y, 14, 0, 7); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.05, .04, .05); c.set_line_width(4); c.stroke()


@shot(78)
def i78(c, t, u, d):                                            # hollow
    o = T(78, "खोखला") - .12; e = T(78, "तेल") - .1; m = T(78, "और ऊपर") - .1; q = ez(t, o, o + .5); z = mix(1.0, 1.05, u / d)
    paper(c, t, ((.10, .06, .05), (.34, .20, .11))); light(c, GLOW, 960, 540, 8, .3); c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540)
    if q < 1:
        thing(c, STICK, 960, 540, 3.05, 0, False, 1)
    if q > 0:                                                   # the front half slides away
        c.save(); c.rectangle(960 - 400, 0, 800, 1080); c.clip(); cutstick(c, 960, 540, 3.05, 180, min(1, q * 2)); c.restore()
        if q < 1:
            thing(c, STICK, 960 + 520 * q, 540, 3.05, 20 * q, False, 1 - q)
    c.restore()
    tt(c, "खोखला!", 230, 480, 330, pop(t, o + .1), -4, "#ffffff", "#7a1010")
    k = pop(t, e); point_(c, 640, 690, 930, 640, ez(t, e, e + .35), (1, .88, .45)); tt(c, "तेल!", 220, 500, 720, k, -3, "#ffe27a", "#5a3208")
    k = pop(t, T(78, "मोम") - .1); point_(c, 1290, 300, 985, 215, ez(t, m + .1, m + .5), (1, .97, .85)); tt(c, "मोम का ढक्कन", 120, 1500, 380, k, 3, "#fff3c4", "#5a3208")


@shot(79)
def i79(c, t, u, d):                                            # how the trick worked
    a = T(79, "वो तो") - .1; q = ez(t, a, VO.span[79][1] + .2); paper(c, t, ((.06, .12, .18), (.14, .30, .42))); z = mix(1, 1.08, u / d); c.save(); c.translate(960, 560); c.scale(z, z); c.translate(-960, -560)
    X, Y = 700, 985; TOP = Y - 560
    c.save(); c.translate(X + 40, Y - 430); c.rotate(.10 + .05 * math.sin(t * 3)); thing(c, STICK_X, 0, 0, 2.15); c.restore()
    c.rectangle(X - 300, TOP, 600, 552); c.set_source_rgba(.38, .70, .95, .40); c.fill()
    H_ = 74 * q
    if H_ > 1:                                                  # the golden layer grows on top
        c.move_to(X - 300, TOP + H_)
        for i in range(31):
            c.line_to(X - 300 + 20 * i, TOP + H_ + 5 * math.sin(t * 3 + i * .8))
        c.line_to(X + 300, TOP); c.line_to(X - 300, TOP); c.close_path(); c.set_source_rgba(.94, .70, .14, .92); c.fill()
    if t > a:
        for i in range(16):
            v = ((t - a) * .55 + i * .11) % 1; x = X + 6 + (150 * math.sin(i * 2.4)) * v; y = mix(Y - 70, TOP + 40, v); r = 9 + 7 * (i % 3)
            if (t - a) * .55 + i * .11 > 1.0 or i * .11 < (t - a) * .55:
                c.arc(x + 10 * math.sin(t * 4 + i), y, r, 0, 7); c.set_source_rgba(.96, .74, .18, .95 * min(1, 6 * v) * (1 - .5 * v)); c.fill_preserve(); c.set_source_rgba(.40, .24, .04, .8); c.set_line_width(3); c.stroke()
    c.move_to(X - 322, TOP - 110); c.line_to(X - 304, Y); c.line_to(X + 304, Y); c.line_to(X + 322, TOP - 110); c.set_source_rgba(.92, .97, 1, .95); c.set_line_width(14); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.restore()
    k = pop(t, T(79) + .1)
    if t < a:
        tt(c, "पानी", 200, 1440, 330, k, 0, "#8fd0ff", "#0c2038"); tt(c, "= Petrol?", 170, 1440, 560, k, 0, "#ffe27a", "#7a1010"); cross_(c, 1440, 450, 210, ez(t, T(79, "नहीं") - .1, T(79, "नहीं") + .25), 34)
    else:
        tt(c, "तेल शुरू से", 160, 1430, 340, pop(t, T(79, "शुरू") - .1), -2, "#ffe27a", "#5a3208"); tt(c, "डंडे में था!", 190, 1430, 560, pop(t, T(79, "डंडे") - .1), -2, "#ffffff", "#7a1010")


@shot(80)
def j80(c, t, u, d):
    a = T(80, "बस") - .1
    def go():
        man(c, SETH, 1450, 1240, 1.36, t, "stun" if t < a else "worry", Q.belly_n(SETH, t), Q.rest_f(t), col=SUN, flip=True, look=(.6, 0)); man(c, GOLU, 520, 1240, 1.40, t, "happy", Q.belly_n(GOLU, t, 1), Q.give_f(t, lv(t)), say=80, col=SUN, look=(.7, 0), smile=1)
    loc(c, "petrol:square", 960, 570, mix(1.06, 1.16, u / d), go, 0, 3)
    think(c, 1010, 270, pop(t, T(80, "आपका") - .1), lambda: (c.save(), c.translate(0, 120), fig(c, WELL, 0, 0, .56, 0, 0, sway=0), c.restore()), 1330, 420, 185); tt(c, "बस कुआँ!", 170, 470, 190, pop(t, a), -4, "#ffffff", "#7a1010")


@shot(81)
def j81(c, t, u, d):
    a = T(81, "मुझे") - .1
    loc(c, "petrol:square", 900, 540, mix(1.14, 1.28, u / d), lambda: man(c, SETH, 760, 1300, 1.66, t, "angry" if t < a else "sly", Q.belly_n(SETH, t), Q.finger_f(t, lv(t)), say=81, col=SUN, look=(-.3, 0) if t < a else (.5, -.35), smile=.2), 0, 6)
    tt(c, "पहले दिन से शक था!", 112, 1420, 110, pop(t, T(81, "पहले") - .05), 3, "#ffffff", "#7a1010")


@shot(82)
def j82(c, t, u, d):                                            # he runs, and the auto men stand there
    a = T(82, "पर इस") - .1; b = T(82, "और सबसे") - .1
    if t < a:
        x = mix(200, 1500, min(1, u / 1.5)); loc(c, "petrol:square", mix(700, 1150, u / 1.5), 600, 1.16, lambda: (folk(c, t, (200, 620, 1080, 1520, 1800), 900, 1.0, 2, None, 6), fig(c, RUNNER[0], x, 1030 - 30 * abs(math.sin(t * 11)), 1.7, 0, 0, sway=0, rot=3 * math.sin(t * 11)), dust(c, x - 160, 1020, t, 1.0) if False else None), .5 * math.sin(t * 22))
        for i in range(6):
            v = (t * 1.5 + i / 6) % 1; c.save(); c.translate(960 - 130 - 420 * v, 985 - 60 * v); c.scale(.5 + 1.1 * v, .4 + .8 * v); c.translate(-100, -100); P.put(c, PUFF, 1, .55 * (1 - v)); c.restore()
    else:
        w = t - a; q = ez(t, b, b + .8)
        def go():
            fig(c, AUTO, 330, 940, 1.0, 0, 0, sway=0); fig(c, AUTO, 1600, 940, 1.0, 0, 0, True, sway=0); fig(c, AUTOMEN[0], 1220, 1000, 1.75 * pop(t, a), t, 1, sway=.4); man(c, MGL, 700, 1240, 1.36, t, "firm", Q.hip_n(MGL, t), Q.rest_f(t), col=SUN, flip=False, look=(-.55, 0)) if t > b - .1 else None
        loc(c, "petrol:square", mix(960, 800, q), mix(580, 560, q), mix(1.04, 1.28, q) + .02 * w, go, 0, 2); chip(c, "मंगल", 420, 170, pop(t, T(82, "मंगल।") - .1), GOLD, 140, "#ffffff", 3)


@shot(83)
def j83(c, t, u, d):                                            # he tears the form
    a = T(83, "फाड़") - .1; q = ez(t, a, a + .7)
    def go():
        folk(c, t, (90, 320, 1600, 1830), 960, 1.30, 3, (.05, .05, .09, .22), 0); man(c, MGL, 560, 1240, 1.40, t, "firm" if t < a else "warm", Q.rest_n(t), Q.hold_f(t, 1010, 120, lambda s: None) if t < a else Q.rest_f(t), col=SUN, look=(.7, 0))
    loc(c, "petrol:square", 960, 570, mix(1.05, 1.15, u / d), go, 0, 3); k = pop(t, T(83, "form") - .15); form(c, 1290, 500, 1.05 * k, 4, 1.4 * q)
    if t > a:
        flash(c, t - a, .4, .10)
        for i in range(26):
            v = (t - a) * .8 - i * .012
            if 0 < v < 1.4:
                x, y = 1290 + 420 * math.sin(i * 2.4) * v, 430 - 260 * v * math.cos(i * 1.3) + 620 * v * v; c.save(); c.translate(x, y); c.rotate(i + v * 7); box(c, -16, -11, 32, 22, 2, (.98, .96, .89), INK, 3, 0); c.restore()


@shot(84)
def j84(c, t, u, d):                                            # eyes, and a scale
    a = T(84, "मेरे") - .1; q = ez(t, a, a + 1.0)
    def go():
        man(c, CHA, 1380, 1240, 1.32, t, "worry" if t < a else "warm", Q.rest(t), col=SUN, flip=True, look=(.6, 0), tears=2 if t > a + 1 else 0, smile=.5 if t > a else -.2); man(c, MGL, 640, 1240, 1.42, t, "warm", Q.rest_n(t), {"arm_f": {"hand": (mix(930, 1062, q), mix(330, 176, q) + 3 * math.sin(t * 2)), "shape": "open"}}, say=84, col=SUN, look=(.7, 0), tears=2 if t > a else 0)
    loc(c, "petrol:square", mix(900, 1000, q), 560, mix(1.06, 1.24, u / d), go, 0, 5); c.set_source_rgba(1, .72, .35, .10); c.paint()
    k = pop(t, T(84, "तराज़ू") - .1); dial(c, 1010, 430, .92 * k, 0, None, False) if k > .03 else None; light(c, GLOW, 1010, 300, 4 * k, .5)


# ---------- 10. a new plate on the door
@shot(85)
def j85(c, t, u, d):
    a = T(85, "और दरवाज़े") - .1; r = ez(t, T(85, "हाथ") - .3, T(85, "बढ़ाया...")); q = ez(t, a, a + .4)
    def go():
        man(c, CHA, 700, 1240, 1.42, t, "calm" if t < a else "stun", Q.rest_n(t), {"arm_f": {"up": mix(8, 44, r), "bend": mix(16, 30, r)}}, col=(1, .85, .55, .08), look=(.6, mix(.4, -.15, q)), smile=.2); thing(c, TUB, 1290, 965, 2.1)
    loc(c, "petrol:sink", 960, 560, mix(1.04, 1.16, u / d), go, 0, 3, 1.12); c.set_source_rgba(1, .82, .5, .10); c.paint(); cap_card(c, "सोमवार", u, 2.8, 960, 150, 110)
    if t > a:
        light(c, GLOW, 1800, 360, 8 * q, .6 * q); tt(c, "?", 260, 1520, 330, pop(t, a + .3), 8, "#ffe27a", NOTEXT)


@shot(86)
def j86(c, t, u, d):                                            # hands do not lie
    a = T(86, "और नीचे") - .1; z = ez(t, T(86) - .2, T(86, "चंदू...") + .4); y = ez(t, a, a + .8)
    def go():
        X, Y = 960, 330; k = 1.0; light(c, GLOW, X, Y, 3.4, .35 + .05 * math.sin(t * 2)); c.save(); c.translate(X, Y); c.scale(k, k); thing(c, PLATE_, 0, 0, 1.62); word(c, txt("चंदू", 38, "#4a2a08", "#ffffff", 0), 0, -20, pop(t, T(86, "चंदू...") - .1)); word(c, txt("LAB ASSISTANT", 20, "#4a2a08", "#ffffff", 0), 0, 14, pop(t, T(86, "lab") - .1)); word(c, txt("हाथ झूठ नहीं बोलते", 14, "#4a2a08", "#ffffff", 0), 0, 33, pop(t, T(86, "हाथ") - .1)); c.restore()
    loc(c, "petrol:door", 960, mix(520, 338, z), mix(1.06, 3.7, z) + .25 * y, go); q = ez(t, VO.span[86][1] + .05, VO.span[86][1] + .45)
    if q > .02:
        man(c, CHA, 300, 1260 + 700 * (1 - q), 1.25, t, "warm", Q.rest(t), col=(1, .85, .55, .08), tears=2, look=(.7, -.5)); man(c, ASH, 1640, 1260 + 700 * (1 - q), 1.25, t, "warm", Q.rest(t), col=(1, .85, .55, .08), flip=True, look=(.7, 0))


# ---------- 11. what is real
@shot(87)
def k87(c, t, u, d):
    a = T(87, "September") - .1
    loc(c, "petrol:college", 960, 540, mix(1.04, 1.14, u / d), None, 0, 6, .45)
    if t < a:
        tt(c, "अब सच क्या है?", 210, 960, 500, pop(t, T(87) + .05), -2, "#ffe27a", NOTEXT)
    else:
        tt(c, "September 1996, तमिलनाडु", 104, 960, 130, pop(t, a), 0, "#ffffff", NOTEXT)
        facts(c, t, 87, (("दावा: पानी + पत्ती = ईंधन", "पानी"), ("कुछ वैज्ञानिक भी चौंके", "वैज्ञानिक")), None, 760, 380, 210, 92, 1240); k = pop(t, T(87, "पानी") - .1)
        pail(c, 1620, 640, 1.1 * k, t, .6, .4) if k > .03 else None; k = pop(t, T(87, "पत्तियों") - .1); fig(c, SLEAF, 1620, 900, 1.3 * k, 0, 0, sway=0) if k > .03 else None


@shot(88)
def k88(c, t, u, d):
    loc(c, "petrol:lab", 960, 540, mix(1.04, 1.14, u / d), None, 0, 7, .48)
    facts(c, t, 88, (("IIT Madras में test", "IIT"), ("दूसरे बर्तन, दूसरी छड़", "दूसरे"), ("तेल ऊपर नहीं आया", "तेल"), ("अपना ही डंडा माँगा", "अपना"), ("डंडा अंदर से खोखला*", "खोखला")), None, 720, 130, 168, 82, 1160)
    k = pop(t, T(88, "खोखला") - .1); cutstick(c, 1600, 500, 1.75 * k, 190) if k > .03 else None; chip(c, "*ख़बरों के मुताबिक़", 1590, 930, pop(t, T(88, "ख़बरों") - .1), BLUE, 58)


@shot(89)
def k89(c, t, u, d):
    loc(c, "petrol:pump", 960, 540, mix(1.04, 1.14, u / d), None, 0, 7, .48); chip(c, "CBI के मुताबिक़", 960, 140, pop(t, T(89) + .05), BLUE, 88)
    facts(c, t, 89, (("Petrol जैसे chemical मिलाए", "petrol"), ("नाम दिया: हर्बल ईंधन", "हर्बल")), None, 740, 340, 200, 92, 1260); tt(c, "₹2.27 करोड़", 270, 960, 800, pop(t, T(89, "2 करोड़") - .1), -2, "#ffe27a", "#7a1010"); k = pop(t, T(89, "मिलाकर") - .1); fig(c, BOTTLE, 1640, 620, 1.7 * k, t, 0, sway=.5) if k > .03 else None


@shot(90)
def k90(c, t, u, d):
    b = T(90, "Test से") - .1; e = T(90, "और वो") - .1
    loc(c, "petrol:law", 960, 540, mix(1.04, 1.16, u / d), None, 0, 4, .55)
    if t < b:
        tt(c, "October 2016", 120, 960, 150, pop(t, T(90) + .05), 0, "#ffffff", NOTEXT); facts(c, t, 90, (("वो और 4 साथी", "चार"), ("3-3 साल की सज़ा", "तीन-तीन")), None, 960, 420, 220, 110, 1200)
    elif t < e:
        w = ez(t, b, T(90, "20") + .1); tt(c, str(int(mix(1996, 2016, w))), 330, 960, 350, 1, 0, "#ffffff", NOTEXT); tt(c, "पूरे 20 साल!", 200, 960, 680, pop(t, T(90, "20") - .1), -2, "#ffe27a", "#7a1010")
    else:
        k = pop(t, e); c.save(); c.translate(960, 500); c.scale(k, k); box(c, -660, -190, 1320, 380, 40, (.98, .97, .93), INK, 9); word(c, txt("“मेरा ईंधन असली है”", 130, "#1b1410", "#ffffff", 0), 0, -30); word(c, txt("वो हमेशा यही कहता रहा", 66, "#7a1010", "#ffffff", 0), 0, 110); c.restore()


@shot(91)
def l91(c, t, u, d):
    a = T(91, "और घर") - .1
    if t < a:
        def go():
            for w, who, x in (("चंदू,", CHA, 420), ("मंगल,", MGL, 820), ("प्रोफ़ेसर", ASH, 1220)):
                k = pop(t, T(91, w) - .05)
                if k > .05:
                    act(c, who, x, 1000, .72 * k, t, SUN, **{**MOOD["warm"], **Q.rest(t)})
            k = pop(t, T(91, "इतवार") - .05); dial(c, 1600, 1000, 1.25 * k, 0, None, False) if k > .03 else None
        loc(c, "petrol:door", 960, 560, mix(1.03, 1.10, u / 5), go, 0, 3); stamp(c, "कल्पना", 860, 650, t - T(91, "कल्पना") + .05, -8, RED, 190)
    else:
        w = t - a; paper(c, t, ((.20, .05, .04), (.50, .14, .08))); k = pop(t, a); c.save(); c.translate(960, 420); c.scale(k, k); pail(c, 0, 250, 1.35, t, 1, .4); flame(c, 0, water(0, 250, 1.35)[1] + 6, .95, t); c.restore(); q = ez(t, T(91, "मत") - .15, T(91, "मत") + .25)
        c.save(); c.translate(960, 380); c.arc(0, 0, 330 * k, 0, 7); c.set_source_rgb(.92, .10, .08); c.set_line_width(34); c.stroke(); c.rotate(math.radians(-45)); c.move_to(-314 * q, 0); c.line_to(314 * q, 0); c.set_line_width(34); c.stroke() if q > 0 else c.new_path(); c.restore()
        tt(c, "घर पर बिलकुल मत आज़माइए!", 130, 960, 850, pop(t, T(91, "बिलकुल") - .1), -1, "#ffffff", "#2a0606")


@shot(92)
def l92(c, t, u, d):
    loc(c, "petrol:pump", 960, 560, mix(1.05, 1.15, u / d), None, 0, 6, .62); fig(c, PUMP, 420, 1010, 1.95, t, 0, sway=0)
    tt(c, "सबसे सस्ता petrol?", 124, 1240, 170, pop(t, T(92, "सबसे") - .1), 0, "#ffffff", NOTEXT)
    for i, (s, col, x, y) in enumerate((("₹25", GREEN, 980, 400), ("₹50", GOLD, 1500, 400), ("₹70", (.80, .14, .12), 980, 620), ("₹?", (.42, .16, .40), 1500, 620))):
        chip(c, s, x, y, pop(t, T(92, "कितने") + .22 * i) * (1 + .03 * math.sin(t * 6 + i * 2)), col, 130)
    chip(c, "Comment में बस number", 1240, 830, pop(t, T(92, "Comment") - .1), BLUE, 88)


@shot(93)
def l93(c, t, u, d):                                            # look at the stick
    a = T(93, "उसका") - .12; z = ez(t, a, a + 1.0)
    def go():
        pail(c, 1590, 985, 1.55, t, 1, .5); light(c, GLOW, 1590, 760, 5, .4 * (1 - z))
        man(c, MDN, 700, 1240, 1.40, t, "happy", Q.rest_n(t), Q.hold_f(t, 1010, 60, lambda s: thing(s, STICK, 0, -30, 1.35, 8 + 3 * math.sin(t * 3))), col=SUN, look=(.6, 0), smile=1)
    sc = 1.40; J = MDN.c["J"]["hip"]; SX, SY = 700 + (1010 - J[0]) * sc, 1240 + (30 - J[1]) * sc
    loc(c, "petrol:stage", mix(960, SX, z), mix(570, SY, z), mix(1.05, 2.1, z), go, 0, 2)
    tt(c, "चमत्कार!", 180, 1260, 190, pop(t, T(93, "चमत्कार") - .1) * (1 - ez(t, a - .5, a - .3)), -3, "#ffe27a", "#7a1010")
    if t > a:
        k = pop(t, a + .5); c.save(); c.translate(1090, 455); c.rotate(.12); c.scale(1, 2.1); c.arc(0, 0, 165 * k, 0, 7); c.restore(); c.set_source_rgb(.92, .12, .08); c.set_line_width(18); c.stroke() if k > .03 else c.new_path(); tt(c, "डंडा देखिए!", 170, 1500, 860, pop(t, T(93, "डंडा") - .05), 3, "#ffffff", "#7a1010")


@shot(None)
def l99e(c, t, u, d):
    end_card(c, t, u)


SHOTS[-1] = (VO.span[93][1] + .5, l99e)
_e = lambda n: VO.span[n][1] - VO.span[n][0]                    # how long a line lasts

for a_ in (("bass-sub-drop-medium", 1, None, 0, .7), ("loop_water_01", 1, None, 0, .5, 0, 1.6), ("foley-fabric-slide", 1, "मुट्ठी", 0, .6), ("wood_hit_03", 1, "डंडा।", 0, .8), ("splash_01", 2, "डुबोया...", -.2, .6), ("riser-2s-strong", 2, "आग", -1.6, .7), ("lit", 2, "आग", -.1, 1.0), ("firebed", 2, "आग", 0, .6, 0, 1.6), ("boom-hit-strong", 2, "आग", -.05, .9), ("data-number-land", 3, "25", 0, .7), ("loop_water_01", 3, "पानी", 0, .4, 0, 1.6), ("money-register", 3, "10", 0, .9), ("celebration-applause-small", 4, None, .2, .35, 0, 2), ("cinematic-slam-big", 4, "ये है", 0, .8), ("celebration-applause-big", 4, "ये है", .5, .45, 0, 1.8), ("sting-tech-short", 5, None, .1, .5), ("pop-medium-in", 5, "चकरा", 0, .8), ("spring_03", 5, "चकरा", .1, .6),
           ("whoosh-slow-medium", 6, "उसकी", 0, .7), ("cinematic-drum-big", 6, "डंडे", 0, .9), ("heartbeat", 7, None, 0, .8, 0, 3), ("cinematic-slam-big", 7, None, _e(7) + .9, .9), ("lit", 7, None, _e(7) + 1.1, .9), ("firebed", 7, None, _e(7) + 1.2, .6, 0, 1.8),
           ("birdsong", 8, None, 0, .5, 0, 4), ("celebration-applause-small", 8, "पूरा", 0, .35, 0, 2), ("sting-warm-short", 9, "मदन।", 0, .8), ("wood_hit_03", 9, "डंडा,", 0, .6), ("plop_01", 10, None, .05, .7), ("pop-medium-in", 10, "पत्तियाँ...", 0, .6), ("shimmer-medium-sparkle", 10, "राज़!", 0, .8), ("loop_water_02", 11, None, 0, .6, 0, 8), ("time-clock", 11, "एक मिनट।", 0, .8, 0, 3), ("shimmer-long-bright", 11, "सुनहरी", -.1, .9), ("loop_water_03", 12, "scooter", -.1, .6, 0, 1.1), ("kickstart", 12, "Kick", 0, 1.0), ("engine", 13, None, 0, .5, 0, 3), ("celebration-applause-big", 13, "चल", 0, .5, 0, 3),
           ("money-register", 14, "कितने", 0, .7), ("splash_01", 15, None, .1, .4), ("pop-medium-in", 15, "petrol", -.1, .8), ("shimmer-medium-sparkle", 15, "petrol", 0, .7), ("horn2", 16, "Auto", -.2, .35), ("sting-warm-short", 16, "मंगल", 0, .7), ("Pen Writing 3", 17, None, .2, .7, 0, 1.2), ("data-number-land", 17, "15", 0, .6), ("data-number-land", 17, "60...", 0, .6), ("money-register", 17, "1,800", 0, .9), ("shimmer-medium-sparkle", 18, None, 0, .5), ("foley-paper-slide", 18, "agency", 0, .8), ("foley-paper-slide", 19, None, 0, .7), ("data-number-land", 19, "20,000", 0, .8), ("bass-sub-drop-medium", 19, "सिर्फ़", 0, .8), ("lock_01", 20, "डिब्बे", 0, .8), ("shimmer-medium-soft", 20, "गुड़िया", 0, .8), ("cinematic-drum-big", 21, None, 0, .8), ("time-clock-fast", 21, "चार", -.2, .8, 0, 2.2)):
    fx(*a_)

for a_ in (("loop_water_01", 22, None, 0, .5, 0, 7), ("Ceramic Bowl 1", 22, "बोतलें", 0, .5), ("Ceramic Bowl 3", 22, "बोतलें", .4, .4), ("digital-denied", 22, "नहीं", 0, .5), ("shimmer-medium-soft", 23, "हुनर", 0, .6), ("Good Thunk 1", 23, "चीज़", .05, .6), ("data-number-land", 23, "चीज़", .22, .7), ("data-number-land", 24, "412", 0, .8), ("Ceramic Bowl 1", 25, None, .25, .7), ("notification-success-warm", 25, "412", 0, .8), ("digital-denied", 26, None, 0, .5), ("pop-medium-in", 26, "तराज़ू", 0, .8), ("spring_03", 26, "तराज़ू", .2, .5), ("sting-warm-short", 27, "प्रोफ़ेसर", 0, .8), ("shimmer-medium-soft", 28, None, 0, .5), ("bell_01", 29, None, 0, .5), ("cinematic-slam-big", 29, "मदन", 0, .7), ("cinematic-drum-big", 29, "कल।", 0, .9),
           ("celebration-applause-small", 30, None, 0, .4, 0, 2.4), ("whoosh-medium-medium", 31, "बाल्टी", -.1, .6), ("notification-success-clear", 31, "बाल्टी", .4, .4), ("water_flowing", 31, "पानी", 0, .6, 0, 1.6), ("notification-success-clear", 31, "पानी", .4, .4), ("whoosh-medium-medium", 31, "पत्तियाँ", -.1, .6), ("notification-success-clear", 31, "सबके", .4, .4), ("cinematic-slam-big", 31, "चोरी", 0, .7), ("wood_hit_03", 32, None, .1, .5), ("digital-denied", 32, "नहीं,", 0, .7), ("sting-tech-short", 32, "मेरा", 0, .8), ("Good Thunk 1", 33, "भारी", 0, .9), ("data-number-land", 33, "900", 0, .9), ("loop_water_02", 34, None, 0, .6, 0, 5), ("heartbeat", 34, "सब", 0, .9, 0, 2.6), ("shimmer-long-bright", 34, "सुनहरी", -.1, .9), ("splash_01", 35, None, .4, .6), ("props-scissors", 35, "तीली", 0, .5), ("riser-2s-soft", 35, "तीली", -.6, .7), ("lit", 35, None, _e(35) + .25, 1.0), ("firebed", 36, None, -.4, .7, 0, 5), ("sting-bold-short", 36, "आँखों", 0, .7),
           ("celebration-applause-big", 37, None, 0, .55, 0, 3.4), ("celebration-popper", 37, None, .1, .8), ("whoosh-fast-medium", 37, "अख़बार", -.15, .8), ("cinematic-slam-big", 37, "पानी", -.1, .8), ("bell_01", 37, "वैज्ञानिक", .1, .5), ("celebration-fireworks", 38, None, 0, .5, 0, 2.2), ("celebration-applause-big", 38, None, 0, .4, 0, 1.8), ("digital-power-down", 38, "और चंदू...", -.1, .5), ("loop_water_01", 38, "और चंदू...", 0, .5, 0, 3.5), ("Ceramic Bowl 3", 38, "बर्तन", 0, .5), ("wood_hit_03", 39, "डंडा", 0, .7), ("bass-sub-drop-long", 39, "रुक", 0, 1.0), ("heartbeat", 39, "रुक", .2, 1.0, 0, 3), ("bass-rumble-long", 40, None, 0, .7), ("cinematic-drum-big", 40, "हल्का", 0, 1.0), ("splash_02", 41, "लकड़ी", 0, .5), ("time-clock-fast", 41, "आधा", 0, .7, 0, 1.6), ("loop_water_03", 41, "पानी पीती", 0, .5, 0, 1.6), ("impact-heavy-hard", 41, "भारी", 0, .9), ("whoosh-slow-medium", 42, "हल्का", -.2, .8), ("sting-tech-short", 42, "हल्का", .6, .7),
           ("cinematic-drum-big", 44, None, 0, .7), ("notification-failure-low", 44, "देख", 0, .6), ("riser-2s-strong", 45, "एक हाथ", -1.0, .8), ("whoosh-medium-hard", 45, "छीन", -.05, 1.0), ("boom-hit-strong", 45, "छीन", 0, 1.0), ("bass-rumble-long", 46, None, 0, .9), ("cinematic-drum-big", 46, "कोई", 0, 1.0)):
    fx(*a_)

for a_ in (("cricket", 47, None, 0, .5, 0, 2.6), ("creak1", 47, None, .1, .5), ("impact-heavy-hard", 48, "और तू...", 0, .7), ("lock_01", 49, None, .2, .6), ("shimmer-medium-soft", 49, "गुड़िया", 0, .7), ("cinematic-drum-big", 50, None, 0, .9), ("cinematic-drum-big", 51, "दो", 0, .9), ("time-clock-fast", 51, None, 0, .8, 0, 2), ("footstep_concrete_001", 52, None, 0, .5), ("footstep_concrete_002", 52, None, .5, .5), ("footstep_concrete_001", 52, None, 1.0, .5), ("footstep_concrete_002", 52, None, 1.5, .5), ("cricket", 52, None, 0, .5, 0, 2.6), ("doorClose_1", 52, "पहुँचा।", -.1, .5), ("sting-warm-short", 52, "एक सवाल", 0, .6), ("pop-medium-in", 53, "पत्तियों", 0, .7), ("wood_hit_03", 53, "तो डंडा", 0, .7), ("boom-hit-medium", 53, "क्या", 0, .7),
           ("doorClose_2", 54, None, 0, .5), ("pop-medium-in", 54, "वही बाल्टी।", 0, .7), ("pop-medium-in", 54, "वही पानी।", 0, .7), ("pop-medium-in", 54, "वही पत्तियाँ।", 0, .7), ("digital-denied", 54, "बस डंडे", .3, .6), ("shimmer-long-bright", 54, "काँच", 0, .9), ("loop_water_02", 55, None, 0, .6, 0, 5.4), ("time-clock", 55, "पाँच", 0, .9, 0, 3.2), ("splash_01", 56, None, .1, .4), ("notification-failure-fall", 56, "पानी ही", .1, .8), ("cinematic-drum-big", 57, None, 0, .7), ("impact-heavy-hard", 57, "मेरा", 0, .8), ("bass-sub-drop-long", 58, None, 0, .8), ("crow", 58, "पर बाहर", .2, .3), ("pop-medium-in", 58, "पर बाहर", .5, .5), ("pop-medium-in", 58, "पर बाहर", .95, .5), ("pop-medium-in", 58, "पर बाहर", 1.4, .5), ("cinematic-drum-big", 59, None, 0, .8), ("cinematic-drum-big", 59, "जल", 0, .9),
           ("whoosh-medium-hard", 60, None, 0, 1.0), ("shatter", 60, "काँच", -.12, 1.0), ("boom-hit-strong", 60, "काँच", -.1, .8), ("Good Thunk 1", 60, "काँच", .45, .7), ("cinematic-slam-big", 60, "और test", 0, .9), ("cricket", 61, None, 0, .5, 0, 3), ("machine_start", 61, "अगली", 0, .4, 0, 1.4), ("shimmer-medium-sparkle", 61, "अगली", .3, .6), ("cinematic-slam-big", 61, "सबसे", 0, .6), ("foley-paper-slide", 61, "और उसी", 0, .7), ("money-notes", 61, "पैसे", 0, .8), ("money-notes", 62, None, .1, .8), ("money-register", 62, "लाख", 0, .9), ("splash_01", 62, "और कुआँ...", 0, .7), ("snore", 63, None, .3, .35, 0, 3), ("cricket", 63, None, 0, .4, 0, 5), ("shimmer-medium-soft", 63, "चंदू", 0, .6),
           ("footstep_concrete_001", 64, None, .1, .4), ("footstep_concrete_002", 64, None, .7, .4), ("creak2", 64, "lab", 0, .6), ("machine_start", 64, "और वहाँ", 0, .3, 0, 1.2), ("metal_open_01", 64, "तराज़ू।", 0, .6), ("sting-warm-long", 64, "तराज़ू।", .1, .7)):
    fx(*a_)

for a_ in (("celebration-applause-big", 65, None, 0, .5, 0, 4.5), ("cinematic-slam-big", 65, None, 0, .8), ("whoosh-medium-hard", 65, "उठाया", -.1, .7), ("bass-sub-drop-long", 65, "कि भीड़", 0, 1.0), ("boom-hit-strong", 66, None, 0, .9), ("metal_hit_02", 66, "तौल", 0, .4), ("pop-medium-in", 67, "Petrol", 0, .7), ("celebration-applause-small", 68, "डंडा", 0, .4, 0, 1.8), ("Good Thunk 1", 69, None, .20, .9), ("data-number-land", 69, "900", 0, 1.0), ("loop_water_02", 70, None, 0, .6, 0, 6), ("time-clock", 70, "दस", -.2, .9, 0, 2.6), ("shimmer-long-bright", 70, "सुनहरी", -.1, .9), ("celebration-applause-big", 70, "भीड़", 0, .7, 0, 2.6), ("celebration-popper", 70, "भीड़", 0, .9), ("celebration-confetti", 70, "भीड़", .3, .6),
           ("digital-power-down", 71, None, 0, .5), ("heartbeat", 71, None, .3, 1.0, 0, 5), ("Good Thunk 1", 71, "रख", -.05, 1.0), ("creak3", 71, "रख", .1, .5), ("boom-hit-strong", 72, None, -.05, 1.0), ("cinematic-slam-big", 72, None, 0, 1.0), ("Pen Writing 3", 73, None, .1, .7, 0, 1.2), ("data-number-land", 73, "225", 0, .8), ("shimmer-medium-soft", 73, "अब", 0, .7), ("water_flowing", 74, "एक बोतल", -.2, .6, 0, 1.5), ("heartbeat", 74, None, 0, .7, 0, 3), ("Ceramic Bowl 1", 74, "और तौला।", .30, .8), ("cinematic-slam-big", 75, None, 0, 1.0), ("notification-success-warm", 75, None, _e(75), .9), ("bass-sub-drop-long", 76, None, 0, .7), ("ting", 76, "सुई", .65, 1.0), ("boil", 77, None, 0, .7, 0, 6), ("steam", 77, "गर्म", 0, .4, 0, 2), ("splash_02", 77, "गर्म", .3, .5), ("props-drip", 77, "मोम", .3, .8), ("props-drip", 77, "मोम", .9, .8), ("sting-tech-short", 77, "मोम", 0, .7),
           ("snapbox", 78, "खोखला", -.05, .9), ("cinematic-slam-big", 78, "खोखला", 0, .8), ("loop_water_03", 78, "तेल", 0, .6, 0, 1.4), ("pop-medium-in", 78, "मोम", 0, .8), ("digital-denied", 79, "नहीं", 0, .7), ("boil", 79, "वो तो", 0, .6, 0, 3), ("boom-hit-strong", 79, "डंडे", 0, .9), ("spring_03", 80, "बस", 0, .8), ("splash_05", 80, "बस", .3, .5), ("celebration-applause-small", 80, "कुआँ है!", 0, .4, 0, 1.8), ("digital-denied", 81, "मुझे", 0, .5), ("whoosh-fast-medium", 82, None, 0, .8), ("footstep_concrete_001", 82, None, .2, .6), ("footstep_concrete_002", 82, None, .45, .6), ("footstep_concrete_001", 82, None, .7, .6), ("footstep_concrete_002", 82, None, .95, .6), ("horn", 82, "पर इस", 0, .4), ("horn2", 82, "auto", .2, .35), ("impact-heavy-hard", 82, "auto", 0, .9), ("sting-warm-short", 82, "मंगल।", 0, .9), ("foley-paper-slide", 83, "form", 0, .8), ("tear", 83, "फाड़", -.1, 1.0), ("celebration-applause-big", 83, "फाड़", .5, .5, 0, 2.2), ("shimmer-long-soft", 84, "मेरे", 0, .8)):
    fx(*a_)

for a_ in (("birdsong", 85, None, 0, .6, 0, 5), ("loop_water_01", 85, None, 0, .3, 0, 3), ("sting-warm-short", 85, "और दरवाज़े", .1, .7), ("shimmer-long-soft", 86, None, 0, .7), ("pop-medium-in", 86, "चंदू...", 0, .6), ("pop-medium-in", 86, "lab", 0, .6), ("shimmer-long-bright", 86, "हाथ", 0, .8), ("cinematic-drum-big", 87, None, 0, .8), ("data-number-land", 87, "September", 0, .7), ("pop-medium-in", 87, "पानी", 0, .7), ("pop-medium-in", 87, "वैज्ञानिक", 0, .7)) + tuple(("pop-medium-in", 88, w, 0, .8) for w in ("IIT", "दूसरे", "तेल", "अपना")) + (("cinematic-slam-big", 88, "खोखला", 0, .8), ("pop-medium-in", 89, "petrol", 0, .7), ("pop-medium-in", 89, "हर्बल", 0, .7), ("money-register", 89, "2 करोड़", 0, .9), ("cinematic-slam-big", 89, "2 करोड़", .05, .7), ("gavel", 90, "अदालत", 0, .9), ("pop-medium-in", 90, "चार", 0, .7), ("gavel", 90, "तीन-तीन", 0, .9), ("data-countup-medium", 90, "Test से", 0, .7), ("cinematic-slam-big", 90, "20", 0, .8), ("foley-paper-slide", 90, "और वो", 0, .7),
           ("pop-medium-in", 91, "चंदू,", 0, .6), ("pop-medium-in", 91, "मंगल,", 0, .6), ("pop-medium-in", 91, "प्रोफ़ेसर", 0, .6), ("pop-medium-in", 91, "इतवार", 0, .6), ("cinematic-slam-big", 91, "कल्पना", 0, .8), ("firebed", 91, "और घर", 0, .5, 0, 2.4), ("digital-denied", 91, "मत", 0, .9), ("cinematic-drum-big", 91, "मत", 0, .7), ("props-shop-bell", 92, None, 0, .5), ("pop-medium-in", 92, "कितने", 0, .7), ("pop-medium-in", 92, "कितने", .22, .7), ("pop-medium-in", 92, "कितने", .44, .7), ("pop-medium-in", 92, "Comment", 0, .8), ("shimmer-long-bright", 93, "चमत्कार", 0, .7), ("whoosh-slow-medium", 93, "उसका", -.1, .8), ("cinematic-drum-big", 93, "डंडा", 0, 1.0), ("sting-warm-long", 93, None, _e(93) + .2, .6)):
    fx(*a_)


def mix_film(out):
    m = score.Score(END + 1); E_ = lambda n: VO.span[n][1]
    m.mystery(.05, T(1, "और एक") - .1); m.sneak(T(1, "और एक"), T(2, "आग") - .3, .24); m.mute(T(2, "आग") - .28, T(2, "आग") - .08); m.hit(T(2, "आग") - .08, 1.7); m.playful(T(3), T(3, "10") - .1, .20); m.hit(T(3, "10"), 1.0); m.playful(T(4) - .1, T(5) - .2, .16); m.sneak(T(5), T(6) - .2, .30); m.mystery(T(6), T(6, "डंडे") - .15); m.hit(T(6, "डंडे"), 1.4); m.sneak(T(7), E_(7) + .5, .34); m.hit(E_(7) + .9, 1.6); m.playful(E_(7) + 1.2, T(8) - .3, .17)
    m.playful(T(8), T(9) - .2, .26); m.playful(T(9), T(10, "और मेरा") - .1, .20); m.mystery(T(10, "और मेरा"), T(11) - .2); m.sneak(T(11), T(11, "और पानी") - .1, .26); m.mystery(T(11, "और पानी"), T(11, "सुनहरी") - .1); m.hit(T(11, "सुनहरी"), 1.2); m.sneak(T(12), T(12, "Kick") - .1, .30); m.mute(T(12, "Kick") - .05, T(13) - .1); m.playful(T(13), T(14) - .2, .15); m.playful(T(14), T(16) - .3, .24); m.playful(T(16), T(17) - .2, .30); m.playful(T(17), T(17, "और महीने") - .1, .20); m.hit(T(17, "1,800"), .9); m.playful(T(18), T(19) - .3, .22); m.sneak(T(19), T(19, "सिर्फ़") - .2, .40); m.sad(T(19, "सिर्फ़"), T(21) - .4); m.chase(T(21), E_(21) + .3, .20, .9)
    m.playful(T(22) - .4, T(23) - .2, .28); m.sneak(T(23), T(24) - .1, .24); m.playful(T(24), T(26) - .1, .22); m.hit(T(25, "412"), .8); m.playful(T(26), T(27, "एक को") - .1, .17); m.sad(T(27, "एक को"), T(29) - .6); m.mystery(T(29) - .2, T(29, "कल।") - .15); m.hit(T(29, "कल।"), 1.3)
    m.playful(T(30) - .3, T(31) - .1, .20); m.sneak(T(31), T(31, "चोरी") - .1, .24); m.hit(T(31, "चोरी"), 1.0); m.playful(T(32), T(33) - .2, .24); m.sneak(T(33), T(33, "900") - .1, .36); m.hit(T(33, "900"), 1.1); m.sneak(T(34), T(34, "और फिर...") - .1, .30); m.mute(T(34, "और फिर...") - .05, T(34, "वही") - .1); m.hit(T(34, "सुनहरी"), 1.3); m.mystery(T(35) - .1, E_(35) + .1); m.hit(E_(35) + .25, 1.4); m.sneak(T(36), T(37) - .2, .30); m.playful(T(37), T(37, "अख़बार") - .2, .14); m.playful(T(37, "अख़बार"), T(38) - .2, .18); m.playful(T(38), T(38, "और चंदू...") - .15, .15); m.sad(T(38, "और चंदू..."), T(39) - .2); m.mystery(T(39), T(39, "रुक") - .1); m.mute(T(39, "रुक") - .08, T(40) - .1); m.hit(T(40, "हल्का"), 1.6)
    m.mystery(T(41) - .5, T(41, "भारी") - .1); m.hit(T(41, "भारी"), 1.0); m.sneak(T(42), T(42, "हल्का") - .1, .30); m.hit(T(42, "हल्का"), 1.3); m.chase(T(43), T(44) - .1, .21, .9); m.sneak(T(44), T(45) - .2, .26); m.chase(T(45), T(45, "छीन") - .1, .15, 1.2); m.hit(T(45, "छीन"), 1.6); m.mystery(T(46) - .2, E_(46) + .5)
    m.sad(T(47) - .5, T(48) - .3); m.sneak(T(48), T(48, "और तू...") - .1, .32); m.mystery(T(48, "और तू..."), T(49) - .3); m.sad(T(49), T(50) - .15); m.hit(T(50), 1.0); m.sad(T(50, "तो"), T(51) - .4); m.chase(T(51), E_(51) + .3, .20, .9)
    m.mystery(T(52) - .4, T(52, "और उन्होंने") - .1); m.sneak(T(52, "और उन्होंने"), T(53) - .2, .30); m.mystery(T(53), T(53, "क्या") - .1); m.hit(T(53, "क्या"), 1.1); m.sneak(T(54) - .3, T(54, "काँच") - .15, .22); m.hit(T(54, "काँच"), 1.4); m.sneak(T(55), T(55, "आधा") - .1, .36); m.mute(T(55, "आधा") + .4, T(56) - .1); m.playful(T(56), T(57) - .2, .30); m.chase(T(57), T(58) - .2, .16, 1.1); m.mute(T(58) - .1, T(58, "पर बाहर") - .1); m.sneak(T(58, "पर बाहर"), T(59) - .1, .22); m.chase(T(59), T(60) - .1, .15, 1.2); m.chase(T(60), T(60, "काँच") - .15, .11, 1.4); m.hit(T(60, "काँच") - .1, 1.8); m.mute(T(60, "काँच") + .3, T(60, "और test") - .1); m.mystery(T(60, "और test"), T(61) - .4)
    m.mystery(T(61) - .1, T(61, "और उसी") - .1); m.chase(T(61, "और उसी"), E_(61) + .4, .22, .9); m.playful(T(62) - .1, T(63) - .4, .20); m.sad(T(63) - .3, T(64) - .4); m.sneak(T(64) - .1, T(64, "तराज़ू।") - .15, .36); m.hit(T(64, "तराज़ू।"), 1.4)
    m.chase(T(65) - .4, T(65, "मदन") - .1, .19, .9); m.chase(T(65, "मदन"), T(65, "कि भीड़") - .1, .15, 1.1); m.mute(T(65, "कि भीड़") - .08, T(66) - .06); m.hit(T(66), 1.6); m.mystery(T(66, "पहले"), T(67) - .2); m.playful(T(67), T(68) - .1, .22); m.playful(T(68), T(69) - .2, .18); m.sneak(T(69), T(69, "900") - .1, .30); m.hit(T(69, "900"), 1.3); m.sneak(T(70), T(70, "और पानी") - .1, .22); m.mystery(T(70, "और पानी"), T(70, "भीड़") - .1); m.playful(T(70, "भीड़"), E_(70) + .3, .13); m.mute(T(71) - .3, T(71) - .05); m.mystery(T(71), T(71, "रख") - .1); m.mute(T(71, "रख") - .08, T(72) - .08); m.hit(T(72), 1.9)
    m.sneak(T(73) - .2, T(73, "और जो") - .1, .28); m.chase(T(73, "और जो"), T(74) - .2, .22, .8); m.sneak(T(74), T(74, "और तौला।") - .1, .34); m.mute(T(74, "और तौला।") - .05, T(75) - .08); m.hit(T(75), 2.0); m.mute(E_(75) + .5, E_(76) + .4); m.mystery(T(77) - .3, T(77, "और लकड़ी") - .1); m.sneak(T(77, "और लकड़ी"), T(78, "खोखला") - .15, .24); m.hit(T(78, "खोखला"), 1.8); m.chase(T(78, "तेल"), T(79) - .2, .19, 1.0); m.mystery(T(79), T(79, "वो तो") - .1); m.sneak(T(79, "वो तो"), T(79, "डंडे") - .1, .26); m.hit(T(79, "डंडे"), 1.7); m.playful(T(80), T(82) - .2, .20)
    m.chase(T(82), T(82, "पर इस") - .1, .13, 1.3); m.hit(T(82, "auto"), 1.3); m.mystery(T(82, "और सबसे"), T(82, "मंगल।") - .1); m.hit(T(82, "मंगल।"), 1.2); m.sneak(T(83), T(83, "फाड़") - .1, .30); m.hit(T(83, "फाड़"), 1.4); m.sad(T(84) - .4, E_(84) + .8)
    m.playful(T(85) - .4, T(85, "और दरवाज़े") - .1, .30); m.sad(T(85, "और दरवाज़े"), E_(86) + 1.3); m.mystery(T(87) - .4, T(88) - .3); m.sneak(T(88) - .1, T(88, "और ख़बरों") - .1, .30); m.mystery(T(88, "और ख़बरों"), T(89) - .3); m.sneak(T(89), T(89, "कमाई...") - .1, .28); m.hit(T(89, "2 करोड़"), 1.2); m.mystery(T(90) - .2, T(90, "Test से") - .1); m.sneak(T(90, "Test से"), T(91) - .3, .30); m.playful(T(91), T(91, "और घर") - .1, .28); m.sneak(T(91, "और घर"), T(92) - .3, .26); m.playful(T(92), T(93) - .3, .24); m.mystery(T(93), T(93, "उसका") - .15); m.mute(T(93, "उसका") - .12, T(93, "डंडा") - .05); m.hit(T(93, "डंडा"), 1.5); m.playful(E_(93) + .3, END - .6, .20)
    sound_mix(out, VO.y, FX, np.tanh(2.6 * m.done()) * .60, END, .52, 2.6)
