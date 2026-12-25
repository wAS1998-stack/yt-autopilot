# Chapters 3 and 4 of the petrol story: the boy whose hands can weigh, and a test that goes too well. Runs inside petrol_full.py.


def suds(c, t, x, y, w, n=16, a=1.0, seed=0):
    """Soap bubbles that rise and burst."""
    for i in range(n):
        v = (t * (.28 + .05 * (i % 4)) + i * .173 + seed) % 1; r = 7 + 5 * (i % 4); X, Y = x + w * math.sin(i * 2.4 + seed) + 16 * math.sin(t * 2 + i), y - 380 * v
        c.arc(X, Y, r, 0, 7); c.set_source_rgba(.85, .95, 1, .22 * a * (1 - v)); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .75 * a * (1 - v)); c.set_line_width(2.4); c.stroke(); c.arc(X - r * .35, Y - r * .35, r * .22, 0, 7); c.set_source_rgba(1, 1, 1, .9 * a * (1 - v)); c.fill()


def bamboo(c, x0, y0, x1, y1, w=26):
    """Some other stick, a light one."""
    a = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0); c.save(); c.translate(x0, y0); c.rotate(a); box(c, 0, -w / 2, L, w, w * .4, (.86, .74, .42), INK, 5, 0); c.rectangle(6, -w * .30, L - 12, w * .22); c.set_source_rgba(1, .95, .7, .5); c.fill()
    for i in range(1, 4):
        c.rectangle(L * i / 4 - 4, -w / 2, 8, w); c.set_source_rgb(.55, .42, .20); c.fill()
    c.restore()


def cardp(c, x, y, k, f, label, on, t, w=430, h=560, col=(.96, .94, .87)):
    """A card with a picture, its words and a tick."""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.scale(k, k); box(c, -w / 2, -h / 2, w, h, 22, col, INK, 8); c.save(); f(c); c.restore()
    word(c, txt(label, 66, "#1b2a5a", "#ffffff", 0), 0, h / 2 - 62)
    if on > 0:
        c.arc(w / 2 - 40, -h / 2 + 40, 58 * min(1, on * 2), 0, 7); c.set_source_rgb(.10, .60, .28); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke(); tick(c, w / 2 - 44, -h / 2 + 40, .62, (1, 1, 1), on)
    c.restore()


def sink_(c, t, u, d, f, z=(1.04, 1.12), cx=960, cy=560, blur=0, k=1.0):
    loc(c, "petrol:sink", cx, cy, mix(z[0], z[1], u / d), f, 0, blur, k)


def lab_(c, t, u, d, f, z=(1.04, 1.12), cx=960, cy=560, blur=0, k=1.0):
    loc(c, "petrol:lab", cx, cy, mix(z[0], z[1], u / d), f, 0, blur, k)


def close_(c, pair, x, y, k, t, n=None, seed=0, flip=False, open0=False):
    """A painted figure close to the camera, only its upper half in the picture."""
    talk_fig(c, pair, n, x, y, k, t, seed, open0, flip, sh=0) if False else talk_fig(c, pair, n, x, y, k, t, seed, open0, flip)


# ---------- 3. hands that can weigh
@shot(22)
def c22(c, t, u, d):
    a, b = T(22, "वैज्ञानिक") - .1, T(22, "बोतलें") - .1
    def go():
        man(c, CHA, 700, 1240, 1.42, t, "warm", {"arm_n": {"hand": (850 + 20 * math.sin(t * 7), 335 + 12 * math.cos(t * 7)), "shape": "fist"}}, Q.hold_f(t, 1010, 290, lambda q: (tool(q, FLASK, .5, .20, 1.15, 158))), col=INDOOR, look=(.6, .4))
        thing(c, TUB, 1160, 960, 2.2); suds(c, t, 1150, 860, 230, 18)
    sink_(c, t, u, d, go, blur=3)
    chip(c, "चंदू", 330, 190, pop(t, T(22, "चंदू") - .05), BLUE, 130, "#ffffff", -3)
    k = pop(t, a); tt(c, "वैज्ञानिक", 120, 1450, 200, k, 0, "#ffffff", NOTEXT); strike(c, 1230, 1670, 205, ez(t, T(22, "नहीं") - .05, T(22, "नहीं") + .25))
    tt(c, "बोतल धोने वाला", 110, 1430, 370, pop(t, b), 0, "#ffe27a", NOTEXT)


@shot(23)
def c23(c, t, u, d):                                            # three things, three numbers
    a = T(23, "चीज़") - .15; b = T(23, "उसका वज़न") - .1; e = VO.span[23][1]
    paper(c, t, ((.07, .11, .16), (.16, .27, .36)))
    L = [(STONE_, "540 gram", 1.5, 0), (BOTTLE, "230 gram", 1.7, 0), (FLASK, "150 gram", 1.45, 0)]
    w = [a, mix(a, e, .40), mix(a, e, .74)]
    i = 0 if t < w[1] else 1 if t < w[2] else 2; q = t - w[i]
    s, lab, k, r = L[i]; dip = 26 * math.exp(-5 * max(0, q - .18)) * math.sin(14 * max(0, q - .18)) if q > .18 else 0
    y = 640 + dip
    light(c, GLOW, 960, 560, 6.0, .35)
    if t > a - .02:
        h = s.get_height() / 2 * k; thing(c, s, 970, mix(-260, y - h * .46 - 8, ez(q, 0, .20)), k, 8 * math.sin(q * 3) * math.exp(-2 * q))
    arm_(c, 960, y + 26, 2.5, -96, CHA, "fore_open", 900, (.47, .62, .80))
    tt(c, lab, 200, 1430, 330, pop(t, w[i] + .28) if t > a else 0, 4, "#ffe27a", "#0c2038")
    tt(c, "अजीब हुनर!", 170, 560, 190, pop(t, T(23, "अजीब") - .05) * (1 - ez(t, a, a + .2)), -3, "#ffffff", "#0c2038")


@shot(24)
def c24(c, t, u, d):
    lab_(c, t, u, d, lambda: man(c, CHA, 640, 1250, 1.55, t, "calm", Q.rest_n(t), {"arm_f": {"up": 50 + 3 * lv(t), "bend": 50}, "hold_f": lambda q: thing(q, FLASK, 26, -150, 1.4, 3 * math.sin(t * 2))}, say=24, col=INDOOR, look=(.7, -.1), smile=.3), (1.10, 1.24), 860, 540, 5)
    tt(c, "412 gram", 210, 1440, 200, pop(t, T(24, "412") - .1), 3, "#ffe27a", "#0c2038")


@shot(25)
def c25(c, t, u, d):                                            # and the scale says the same
    a = T(25) + .25; q = max(0, t - a); g = 412 * (1 - math.exp(-5 * q) * math.cos(11 * q)) if t > a else 0
    def go():
        dial(c, 720, 1000, 1.85, g, standing(FLASK, .86) if t > a - .05 else None)
        if t < a + .15:
            thing(c, FLASK, 720, mix(140, 330, ez(t, a - .3, a - .02)), 1.6) if t < a - .05 else None
        close_(c, HEADM2, 1600, 1060, 1.9, t, None, 2)
    lab_(c, t, u, d, go, (1.04, 1.12), 960, 580, 5)
    tt(c, "412!", 270, 1110, 210, pop(t, T(25, "412") - .05), -4, "#ffe27a", "#0c2038")


@shot(26)
def c26(c, t, u, d):                                            # they laugh at him
    a = T(26, "तराज़ू") - .15
    def go():
        fig(c, LAUGHB[0], 1690, 1000, 1.55, t, 3, True); man(c, CHA, 420, 1240, 1.32, t, "sad", Q.rest(t), col=INDOOR, tears=0, look=(.3, .6)); talk_fig(c, HEADM, 26, 1290, 1060, 2.0, t, 1, False)
    lab_(c, t, u, d, go, (1.05, 1.15), 960, 570, 3)
    def pict():
        c.save(); c.scale(.62, .62); fig(c, SLEAF, -170, 190, 1.0, 0, 0, sway=0); dial(c, 60, 190, 1.05, 540 + 60 * math.sin(t * 9), standing(SLEAF, .55), False); c.restore()
    think(c, 850, 240, pop(t, a), pict, 1180, 300, 180)


@shot(27)
def c27(c, t, u, d):                                            # all but one
    a = T(27, "एक को") - .1; q = ez(t, a, a + .7)
    def go():
        tint(c, lambda: (fig(c, LAUGHB[0], 300, 1010 - 8 * abs(math.sin(t * 9)), 1.75, t, 1), fig(c, LAUGHG[0], 640, 1010 - 6 * abs(math.sin(t * 8)), 1.75, t, 2), fig(c, HEADM[1], 950, 1010, 1.75, t, 3)), (.04, .04, .07, .62 * q))
        man(c, ASH, 1430, 1230, 1.30, t, "warm", Q.rest(t), col=INDOOR, flip=True, look=(.6, 0))
    loc(c, "petrol:lab", mix(840, 1130, q), 570, mix(1.06, 1.34, q), go, 0, 3)
    chip(c, "प्रोफ़ेसर आशा", 560, 800, pop(t, T(27, "प्रोफ़ेसर") - .05), (.42, .16, .40), 130, "#ffffff", -3)


@shot(28)
def c28(c, t, u, d):
    a = T(28, "बस...") - .1
    def go():
        man(c, CHA, 1400, 1235, 1.28, t, "worry" if t < T(28, "चंदू।") else "warm", Q.rest(t), col=INDOOR, flip=True, look=(.6, -.1), smile=.1)
        man(c, ASH, 560, 1240, 1.36, t, "warm", Q.rest_n(t), Q.give_f(t, lv(t)), say=28, col=INDOOR, look=(.6, 0))
    lab_(c, t, u, d, go, (1.06, 1.17), 960, 560, 5)
    tt(c, "हाथ झूठ नहीं बोलते", 150, 960, 170, pop(t, T(28) + .1), -2, "#ffe27a", NOTEXT)


@shot(29)
def c29(c, t, u, d):                                            # news in the evening
    a = T(29, "मदन") - .1
    loc(c, "petrol:college", 960, 540, mix(1.04, 1.12, u / d), None, 0, 4 * ez(t, a, a + .3), mix(.72, .42, ez(t, a, a + .3)) if False else .60); c.set_source_rgba(.55, .24, .10, .26); c.paint()
    k = pop(t, a)
    if k > .03:
        c.save(); c.translate(960, 545); c.rotate(-.03); c.scale(k, k); box(c, -640, -380, 1280, 760, 24, (.97, .95, .87), INK, 10); box(c, -640, -380, 1280, 190, 24, (.80, .14, .12), INK, 10, 0)
        word(c, txt("NOTICE", 130, "#ffffff", "#2a0808", 5), 0, -285); word(c, txt("मदन का TEST", 190, "#1b1410", "#ffffff", 0), 0, -60, pop(t, T(29, "test") - .1)); word(c, txt("इसी LAB में", 130, "#1b2a5a", "#ffffff", 0), 0, 110, pop(t, T(29, "इसी lab") - .1)); c.restore()
        stamp(c, "कल!", 1450, 850, t - T(29, "कल।") + .05, -10, RED, 190)


# ---------- 4. a test without a mistake
@shot(30)
def d30(c, t, u, d):
    def go():
        folk(c, t, (120, 330, 540, 760, 980, 1200, 1420, 1640, 1830), 930, 1.18, 1, (.10, .08, .10, .12), 4); folk(c, t, (40, 300, 1560, 1830), 1090, 1.7, 4, (.05, .04, .07, .30), 5); pail(c, 960, 985, 1.0, t)
    lab_(c, t, u, d, go, (1.02, 1.20)); heads(c, t, 1020, .95, 9, -20, 245)
    cap_card(c, "अगला दिन", u, 2.6, 960, 150, 100)


@shot(31)
def d31(c, t, u, d):                                            # nothing can be hidden
    lab_(c, t, u, d, None, (1.05, 1.12), 960, 540, 7, .55)
    P_ = lambda w: pop(t, T(31, w) - .1); G = lambda w: ez(t, T(31, w) + .35, T(31, w) + .75)
    cardp(c, 420, 400, P_("बाल्टी"), lambda q: fig(q, PAIL, 0, 120, 1.15, 0, 0, sway=0), "College की", G("बाल्टी"), t)
    def tap(q):
        box(q, -120, -190, 190, 46, 12, (.70, .72, .76), INK, 6, 0); box(q, 30, -190, 46, 100, 10, (.70, .72, .76), INK, 6, 0); box(q, -70, -238, 100, 30, 10, (.80, .20, .16), INK, 6, 0)
        q.rectangle(40, -90, 26, 190); q.set_source_rgba(.40, .72, .95, .9); q.fill()
        for i in range(4):
            v = (t * 1.6 + i / 4) % 1; q.arc(53 + 34 * math.sin(i * 2.3) * v, 100 + 10 * math.sin(i), 26 * v + 4, 0, 7); q.set_source_rgba(.65, .88, 1, 1 - v); q.fill()
    cardp(c, 960, 400, P_("पानी"), tap, "College का", G("पानी"), t)
    def wash(q):
        fig(q, SLEAF, 0, 110, 1.35, 0, 0, sway=0)
        for i in range(9):
            v = (t * 1.3 + i / 9) % 1; q.move_to(-130 + 32 * i, -210 + 210 * v); q.line_to(-134 + 32 * i, -186 + 210 * v); q.set_source_rgba(.35, .68, .95, .9); q.set_line_width(8); q.set_line_cap(RND); q.stroke()
    cardp(c, 1500, 400, P_("पत्तियाँ"), wash, "सबके सामने धोई", G("सबके"), t, 460)
    tt(c, "चोरी? नामुमकिन!", 160, 960, 815, P_("चोरी"), -2, "#ffe27a", "#7a1010")


@shot(32)
def d32(c, t, u, d):                                            # not this one, mine
    a, b = T(32, "अरे") - .1, T(32, "मेरा") - .1
    def go():
        man(c, CHA, 1480, 1240, 1.30, t, "calm" if t < a else "doubt", Q.rest_n(t), Q.hold_f(t, 985, 130, lambda q: bamboo(q, 0, 190, 16, -230, 24)) if t < b else Q.rest_f(t), col=INDOOR, flip=True, look=(.6, 0))
        man(c, MDN, 440, 1240, 1.42, t, "happy" if t < a or t > b + .3 else "stun", Q.rest_n(t), Q.give_f(t, lv(t)) if t < a else Q.finger_f(t, lv(t)), say=32, col=INDOOR, look=(.6, 0), smile=.9)
    lab_(c, t, u, d, go, (1.05, 1.13), 960, 570, 4)
    if t < b:
        cross_(c, 1035, 690, 120, ez(t, T(32, "नहीं,") - .1, T(32, "नहीं,") + .25))
    tt(c, "मेरा वाला!", 190, 1000, 190, pop(t, b), -3, "#ffe27a", "#7a1010"); k = pop(t, b)
    if k > .03:
        light(c, GLOW, 1060, 690, 4.4 * k, .5); c.save(); c.translate(1060, 690); c.rotate(.12 * math.sin(t * 3)); thing(c, STICK, 0, 0, 1.5 * k); c.restore()


@shot(33)
def d33(c, t, u, d):                                            # nine hundred grams
    a = T(33, "भारी") - .15; q = ez(t, a, a + .35); h = 14 * math.sin((t - a) * 9) * math.exp(-3 * max(0, t - a)) if t > a else 0
    def go():
        man(c, CHA, 620, 1250, 1.50, t, "calm" if t < a else "stun", Q.rest_n(t), Q.hold_f(t, 1000, mix(190, 290, q) + h, lambda s: thing(s, STICK, 0, -40, 1.30, 7)), col=INDOOR, look=(.75, .1), brow=(8, -6))
    lab_(c, t, u, d, go, (1.08, 1.20), 900, 560, 5)
    tt(c, "भारी!", 150, 1440, 150, pop(t, a), -4, "#ffffff", "#0c2038"); tt(c, "900 gram", 200, 1420, 330, pop(t, T(33, "900") - .1), 3, "#ffe27a", "#0c2038")


@shot(34)
def d34(c, t, u, d):                                            # nobody breathes
    a = T(34, "और फिर...") - .1; g = ez(t, T(34, "वही") - .2, T(34, "परत!") + .2); z = ez(t, a, a + 1.0)
    def go():
        folk(c, t, (90, 1560, 1790), 960, 1.5, 2, (.08, .06, .09, .25)); fig(c, HEADM2[0], 1480, 1010, 1.7, t, 2)
        stirring(c, t, 640, 1240, 1.38, 1130, 1000, 1.55, "calm" if t < a else "happy", g, 1, col=INDOOR)
    loc(c, "petrol:lab", mix(960, 1130, z), mix(570, 690, z), mix(1.04, 1.95, z), go, 0, 4)
    tt(c, "वही सुनहरी परत!", 160, 1240, 120, pop(t, T(34, "सुनहरी") - .05), -3, "#ffe27a", "#5a3208")


@shot(35)
def d35(c, t, u, d):                                            # the match
    a = T(35, "तीली") - .1; f = VO.span[35][1] + .25
    spot(c, 960, 1010, 620); z = mix(1.02, 1.12, u / d); c.save(); c.translate(960, 560); c.scale(z, z); c.translate(-960, -560)
    pail(c, 960, 1240, 2.7, t, 1, .5); wx, wy = water(960, 1240, 2.7)
    y = mix(-420, wy - 190, ez(u, .1, .55)) if t < a - .35 else mix(wy - 190, wy - 560, ez(t, a - .35, a + .15))
    c.save(); c.rectangle(-300, -900, 2600, wy + 926); c.clip(); c.translate(800, y); c.rotate(.05 * math.sin(t * 5)); box(c, -58, -20, 116, 330, 6, (.98, .93, .72) if t > a - .35 else (.97, .95, .88), INK, 5, 0); c.restore(); hand_(c, 800, y - 4, 1.3)
    if t > a:
        x = mix(1700, 1010, ez(t, a, f - .1)); 
        if t < f + .2:
            arm_(c, x + 210, y + 296, 1.5, 96); c.save(); c.translate(x + 96, y + 260); c.rotate(math.radians(-62)); thing(c, MATCH, 0, 0, 1.15); c.restore(); light(c, GLOW, x, y + 240, 2.2, .8)
    if t > f:
        flame(c, 800, y + 318, .92 * min(1, (t - f) / .25 + .15), t)
    c.restore()
    if t > f:
        flash(c, t - f, .7, .16)


@shot(36)
def d36(c, t, u, d):
    lab_(c, t, u, d, lambda: close_(c, HEADM2, 560, 1790, 3.7, t, 36, 1), (1.05, 1.18), 960, 560, 6, .8)
    light(c, GLOW, 420, 900, 9 + .5 * math.sin(t * 15), .45); tt(c, "यक़ीन नहीं होता...", 130, 1420, 230, pop(t, T(36) + .05) if t < T(36, "पर") - .1 else 0, 3, "#ffffff", NOTEXT); tt(c, "आँखों के सामने!", 140, 1400, 230, pop(t, T(36, "आँखों") - .1), 3, "#ffe27a", "#7a1010")


@shot(37)
def d37(c, t, u, d):                                            # a hero, and a headline
    a = T(37, "अख़बार") - .15
    if t < a:
        def go():
            folk(c, t, (110, 330, 1560, 1790), 1010, 1.35, 3, None, 22); fig(c, LIFTED[0], 960, 1050 - 16 * abs(math.sin(t * 6)), 1.95, t, 1)
        loc(c, "petrol:college", 960, 570, mix(1.05, 1.16, u / 3.4), go); confetti(c, u, 90)
    else:
        w = t - a; paper(c, t, ((.22, .10, .06), (.52, .28, .12))); q = min(1, w / .45); k = back(q) if False else mix(.15, 1, ez(w, 0, .45))
        c.save(); c.translate(960, 500); c.rotate(mix(-9, -.04, ez(w, 0, .5))); c.scale(k * 1.04, k * 1.04); box(c, -640, -430, 1280, 880, 8, (.94, .92, .85), INK, 8); word(c, txt("शहर समाचार", 92, "#1b1410", "#ffffff", 0), 0, -360); c.rectangle(-600, -304, 1200, 6); c.set_source_rgb(.1, .08, .06); c.fill()
        word(c, txt("पानी से PETROL!", 168, "#a01010", "#ffffff", 0), 0, -196, pop(t, T(37, "पानी") - .1)); word(c, txt("वैज्ञानिक भी हैरान!", 112, "#1b1410", "#ffffff", 0), 0, -36, pop(t, T(37, "वैज्ञानिक") - .1))
        c.save(); c.rectangle(-600, 56, 560, 354); c.set_source_rgb(.80, .76, .66); c.fill_preserve(); c.clip(); tint(c, lambda: man(c, MDN, -330, 560, .62, .4, "happy", Q.rest(.4), col=SUN, still=0, smile=1), (.45, .36, .26, .45)); c.restore()
        for i in range(7):
            c.rectangle(0, 70 + 48 * i, 600 - 120 * (i % 3 == 2), 16); c.set_source_rgba(.15, .12, .10, .35); c.fill()
        c.restore()
        if t > a + .6:
            x = mix(-260, 2200, (t - a - .6) / 2.6); fig(c, NEWSBOY[0], x, 1060 - 14 * abs(math.sin(t * 11)), 1.35, 0, 0, sway=0)


@shot(38)
def d38(c, t, u, d):                                            # while they dance, he washes
    a = T(38, "और चंदू...") - .1
    if t < a:
        def go():
            folk(c, t, (200, 440, 1480, 1720), 1000, 1.3, 1, None, 22); fig(c, LIFTED[0], 960, 1040 - 16 * abs(math.sin(t * 6)), 1.9, t, 1)
        loc(c, "petrol:square", 960, 570, 1.08 + .03 * u, go, 0, 0, .55); c.set_source_rgba(.10, .10, .34, .26); c.paint(); confetti(c, t, 90)
        for i in range(4):
            v = (t * .8 + i * .25) % 1; x, y = 320 + 430 * i, 220 + 40 * (i % 2)
            for j in range(12):
                q = j * math.pi / 6; c.move_to(x + 130 * v * math.cos(q), y + 130 * v * math.sin(q)); c.line_to(x + (130 * v + 30) * math.cos(q), y + (130 * v + 30) * math.sin(q))
            c.set_source_rgba(1, .75 - .2 * (i % 2), .3 + .4 * (i % 3) / 2, 1 - v); c.set_line_width(7); c.set_line_cap(RND); c.stroke()
    else:
        w = t - a
        def go():
            man(c, CHA, 700, 1240, 1.36, t, "sad", {"arm_n": {"hand": (850 + 16 * math.sin(t * 4), 335 + 10 * math.cos(t * 4)), "shape": "fist"}}, Q.hold_f(t, 1010, 305, lambda q: tool(q, FLASK, .5, .20, 1.1, 158)), col=(.05, .05, .12, .26), tears=0, look=(.5, .7)); thing(c, TUB, 1160, 965, 2.1); suds(c, t, 1150, 880, 220, 10)
        loc(c, "petrol:sink", 960, 560, 1.04 + .02 * w, go, 0, 2, .62)


@shot(39)
def d39(c, t, u, d):                                            # his hand stops
    a = T(39, "और उसका") - .1; f = T(39, "रुक") - .05; q = ez(t, a, f); z = ez(t, f - .2, f + 1.2)
    tm = min(t, f)
    def go():
        y = mix(430, 205, ez(t, T(39, "डंडा") - .5, T(39, "डंडा") + .3))
        man(c, CHA, 660, 1240, 1.42, tm, "calm" if t < f else "stun", Q.rest_n(tm), Q.hold_f(tm, 1000, y, lambda s: thing(s, STICK, 0, -30, 1.30, 10)), col=(.05, .05, .12, .20), look=(.75, .1), still=0 if t < f else 1)
        thing(c, TUB, 1500, 985, 1.9)
    loc(c, "petrol:sink", mix(960, 860, z), mix(560, 520, z), mix(1.05, 1.50, z), go, 0, 3, .68)
    if t > f:
        dark(c, .22 * z)


@shot(40)
def d40(c, t, u, d):
    loc(c, "petrol:sink", 900, 520, mix(1.30, 1.55, u / d), lambda: man(c, CHA, 700, 1450, 2.15, t, "stun", Q.rest(t), say=40, col=(.05, .05, .12, .18), look=(.65, .5)), 0, 7, .62)
    tt(c, "हल्का?!", 270, 1430, 300, pop(t, T(40, "हल्का") - .1) * (1 + .02 * math.sin(t * 13)), 4, "#ffe27a", "#7a1010")


def soak(c, t, x, y, k, wet, up, light_=False):
    """A stick that stands in a glass of water; wet: how much it has drunk."""
    c.save(); c.translate(x, y); c.scale(k, k)
    c.save(); c.translate(0, -120); w, h = STICK.get_width() / 2, STICK.get_height() / 2; c.scale(1.5, 1.5); c.translate(-w / 2, -h + 60); P.put(c, STICK, .5)
    if wet > 0:
        c.push_group(); P.put(c, STICK, .5); c.set_operator(cairo.OPERATOR_IN); c.set_source_rgba(.05, .16, .38, .62); H_ = 300 * wet; c.rectangle(-20, h - H_, 200, H_ + 20); c.fill(); g = c.pop_group(); c.set_source(g); c.paint()
    c.restore()
    c.rectangle(-190, -300, 380, 290); c.set_source_rgba(.40, .72, .95, .42); c.fill(); c.move_to(-190, -300)
    for i in range(20):
        c.line_to(-190 + 20 * i, -300 + 6 * math.sin(t * 4 + i * .9))
    c.set_source_rgba(.85, .96, 1, .9); c.set_line_width(5); c.stroke()
    c.move_to(-210, -400); c.line_to(-196, 0); c.line_to(196, 0); c.line_to(210, -400); c.set_source_rgba(.92, .97, 1, .95); c.set_line_width(12); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    if wet > 0:
        for i in range(8):
            v = (t * .7 + i / 8) % 1; s = -1 if i % 2 else 1; X, Y = s * mix(160, 26, v), -60 - 56 * (i % 4); c.move_to(X, Y - 15); c.curve_to(X + 14, Y + 4, X + 10, Y + 16, X, Y + 16); c.curve_to(X - 10, Y + 16, X - 14, Y + 4, X, Y - 15); c.set_source_rgba(.10, .42, .85, .9 * math.sin(math.pi * v)); c.fill()
    c.restore()


def arrow_(c, x, y, k, up=True, col=(.90, .20, .12)):
    if k < .03:
        return
    c.save(); c.translate(x, y); c.scale(k, k if up else -k); c.move_to(0, -170); c.line_to(120, -30); c.line_to(52, -30); c.line_to(52, 160); c.line_to(-52, 160); c.line_to(-52, -30); c.line_to(-120, -30); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(10); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.restore()


@shot(41)
def d41(c, t, u, d):                                            # think: what does wood do in water
    a, b = T(41, "पानी पीती") - .1, T(41, "भारी") - .1
    paper(c, t, ((.06, .12, .18), (.14, .30, .42))); q = ez(t, a, b + .4)
    soak(c, t, 700, 960, 1.5, q, 0); clock(c, 1330, 250, 130, 30 * ez(t, T(41, "आधा") - .2, T(41, "रहे,") + .2), pop(t, T(41, "आधा") - .3), t); tt(c, "आधा घंटा", 100, 1330, 450, pop(t, T(41, "आधा") - .1), 0, "#ffffff", "#0c2038")
    k = pop(t, b); arrow_(c, 1230, 760 + 10 * math.sin(t * 6), k * 1.05, False, (.90, .20, .12)); tt(c, "भारी", 220, 1530, 760, k, 3, "#ffe27a", "#7a1010")


@shot(42)
def d42(c, t, u, d):
    a = T(42, "हल्का") - .1; z = ez(u, 0, d); spot(c, 760, 985, 520, .20); c.save(); c.translate(760, 560); c.scale(1 + .1 * z, 1 + .1 * z); c.translate(-760, -560); fig(c, STICK, 760, 985 - 46 * ez(t, a, a + .8), 2.7, 0, 0, sway=0, rot=2.5 * math.sin(t * 1.1)); c.restore()
    k = pop(t, a); arrow_(c, 1100, 560 - 12 * math.sin(t * 6), k * 1.2, True, (.16, .62, .86)); tt(c, "हल्का!", 240, 1520, 560, k, 3, "#8fd0ff", "#0c2038"); tt(c, "क्यों?", 200, 1500, 830, pop(t, a + .7), -3, "#ffe27a", "#7a1010")


@shot(43)
def d43(c, t, u, d):
    def go():
        close_(c, HEADM, 1440, 1060, 2.0, t, None, 1); man(c, CHA, 560, 1240, 1.40, t, "worry", Q.rest_n(t), Q.hold_f(t, 1000, 190 - 14 * lv(t), lambda s: thing(s, STICK, 0, -30, 1.28, 8)), say=43, col=INDOOR, look=(.75, -.1))
    lab_(c, t, u, d, go, (1.05, 1.14), 980, 570, 4); chip(c, "बस एक बार तौल लीजिए!", 640, 170, pop(t, T(43, "तौल") - .1), BLUE, 90)


@shot(44)
def d44(c, t, u, d):
    a = T(44, "विज्ञान") - .1
    lab_(c, t, u, d, lambda: (close_(c, HEADM, 1180, 1330, 2.7, t, 44, 1), man(c, CHA, 330, 1270, 1.26, t, "sad", Q.rest(t), col=INDOOR, tears=0, look=(.6, -.3))), (1.08, 1.22), 960, 560, 5)
    tt(c, "तू बोतल धो!", 190, 640, 190, pop(t, T(44, "बोतल") - .1), -4, "#ffffff", "#7a1010")


@shot(45)
def d45(c, t, u, d):                                            # a hand takes it
    a = T(45, "एक हाथ") - .1; g = T(45, "छीन") - .05; q = ez(t, a, g - .05); r = ez(t, g, g + .22)
    def go():
        X, Y = 1000, 190
        man(c, CHA, 560, 1240, 1.42, t, "worry" if t < a else "stun", Q.rest_n(t), {"arm_f": {"hand": (X, Y), "shape": "fist" if t < g else "open"}, **({"hold_f": lambda s: thing(s, STICK, 0, -30, 1.28, 8)} if t < g else {})} if t < g else {"arm_f": {"up": 62, "bend": 34}}, col=INDOOR, look=(.75, .05))
    lab_(c, t, u, d, go, (1.06, 1.18), 960, 560, 5)
    if t > a:
        x = mix(2300, 1150, q) if t < g else mix(1150, 2600, r); y = 590
        if t >= g:
            c.save(); c.translate(x + 4, y + 180); c.rotate(math.radians(8 + 30 * r)); thing(c, STICK, 0, 0, 1.85); c.restore()
        arm_(c, x, y, 2.0, 94)
    if t > g:
        flash(c, t - g, .5, .10); tt(c, "छीन लिया!", 200, 1260, 780, pop(t, g + .05), -4, "#ffffff", "#7a1010")


@shot(46)
def d46(c, t, u, d):
    a = T(46, "इसे...") - .1; z = ez(t, a, a + 2.0)
    loc(c, "petrol:lab", 900, mix(540, 500, z), mix(1.12, 1.42, z), lambda: man(c, MDN, 700, 1330, 1.75, t, "firm" if t < a else "sly", Q.rest_n(t), Q.hold_f(t, 1005, 170, lambda s: thing(s, STICK, 0, -30, 1.3, 6)), say=46, col=(.03, .03, .09, .24), look=(.7, 0), lid=.22, smile=.15), 0, 7, .56)
    light(c, RED_L, 1500, 1000, 7, .30); tt(c, "कोई नहीं छूता!", 170, 1360, 850, pop(t, T(46, "कोई") - .1), 3, "#ffffff", "#7a1010")
