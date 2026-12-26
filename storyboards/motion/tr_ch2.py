# Chapters 3 to 5 of the truck story: a goat overtakes, wires and walls, iron under a bridge. Runs inside truck_full.py.


# ---------- 3. thirty people on foot
@shot(21)
def c21(c, t, u, d):
    a = T(21, "और सबसे") - .1; x = 1180 + 34 * u
    def go():
        truck_(c, x, 930, .62, t, 34 * u, who=win(RAG, t)); walkers(c, t, [(REDFLAG, 300 + 30 * u, 1010, .95), (TORCHMAN, 620 + 30 * u, 1020, .95), (REDFLAG, 900 + 30 * u, 1015, .92)]); X, p, g = run(1330, 1330 + 36 * d, T(21) - .5, VO.span[21][1] + .8, t, .46, 20.0); act(c, GOLU, X, 1010, .46, t, SUN_, **{**MOOD["happy"], **p, **Q.rest_n(t), **Q.rest_f(t)})
    pl(c, "street", t, u, d, go, (1.03, 1.14), 1060, 590); cap_card(c, "पहला गाँव", u, 2.4, 960, 150, 110); chip(c, "30 लोग पैदल", 460, 210, pop(t, T(21, "30") - .1), BLUE, 110, "#ffffff", -3); chip(c, "गोलू, helper", 1440, 210, pop(t, T(21, "गोलू।") - .05), GOLD, 110, "#ffffff", 3)


@shot(22)
def c22(c, t, u, d):                                            # a goat overtakes
    a = T(22, "यहाँ") - .1; q = (t - a) / 2.6
    def go():
        truck_(c, 1500 + 12 * u, 900, .55, t, 12 * u); fig(c, GOAT, mix(-200, 2150, q), 1010 - 14 * abs(math.sin(t * 9)), 1.02, t, 0, rot=2 * math.sin(t * 9), sway=0) if 0 < q < 1.05 else None; man(c, GOLU, 520, 1250, 1.48, t, "stun" if t > a else "sad", Q.rest_n(t), Q.give_f(t, lv(t), 4), say=22, col=SUN_, tears=0, look=(.5, 0))
    pl(c, "street", t, u, d, go, (1.05, 1.13), 960, 575, 2); tt(c, "OVERTAKE!", 200, 1330, 220, pop(t, T(22, "overtake") - .1), -4, "#ffe27a", "#7a1010")


@shot(23)
def c23(c, t, u, d):
    a = T(23, "उसे") - .1
    pl(c, "street", t, u, d, lambda: (truck_(c, 2560, 1000, 1.10, t, 0), man(c, RAG, 700, 1270, 1.58, t, "calm", Q.rest_n(t), Q.give_f(t, lv(t), -6), say=23, col=SUN_, look=(.5, 0), lid=.2, smile=.5)), (1.08, 1.17), 930, 560, 5)


@shot(24)
def c24(c, t, u, d):                                            # what everybody thinks it is
    b, e, g = T(24, "rocket") - .15, T(24, "पनडुब्बी") - .15, T(24, "और एक") - .1; k_ = T(24, "इतना") - .1
    def go():
        truck_(c, 1250 + 14 * u, 930, .60, t, 14 * u); fig(c, AMAZED, 290, 1020, 1.10, t, 0); fig(c, ROOFMAN, 470, 318, .52, t, 0, sway=.4); fig(c, COUPLE, 1640, 1020, 1.10, t, 1, True)
        if t > g:
            fig(c, DADI, 1300, 1050, 1.62 * pop(t, g), t, 2, sway=1.4)
    pl(c, "street", t, u, d, go, (1.03, 1.16), 960, 585)
    for s, w, x, y, sd in (("Rocket है!", b, 520, 200, -1), ("पनडुब्बी है!", e, 1000, 330, -1)):
        k = pop(t, w) * (1 - ez(t, g, g + .3)); bubble(c, s, x, y, k, sd, 100) if k > .03 else None
    k = pop(t, k_); think(c, 640, 330, k, lambda: (thing(c, COOKER, 6, 6, 1.0, 3 * math.sin(t * 2))), 1180, 480, 210) if k > .03 else None; tt(c, "इतना बड़ा COOKER?", 112, 1420, 170, k, 2, "#ffe27a", "#7a1010")


@shot(25)
def c25(c, t, u, d):
    a = T(25, "पर दादी") - .1
    pl(c, "street", t, u, d, lambda: (fig(c, AMAZED, 330, 1020, 1.32, t, 0, sway=2), fig(c, LAUGHB[0], 690, 1020, 1.40, t, 1, sway=2), fig(c, DADI, 1190, 1040, 1.62, t, 2, sway=1.6), fig(c, LAUGHG[0], 1610, 1020, 1.36, t, 3, True, sway=2)), (1.05, 1.14), 960, 580, 2, 1 if t < a else .55)
    if t > a:
        k = pop(t, a); light(c, GLOW, 960, 290, 8 * k, .7); thing(c, COOKER, 960, 262, 1.25 * k, 4 * math.sin(t * 2)); chip(c, "याद रखिएगा...", 960, 860, pop(t, T(25, "याद") - .1), (.10, .08, .07), 120)


@shot(26)
def c26(c, t, u, d):                                            # too low
    a, b = T(26, "सामने") - .1, T(26, "और मशीन...") - .1
    def go():
        wirescene(c, t, 1090, 0, man_=False); q = ez(t, b, b + .4)
        if q > 0:
            y = 700 - 418 * .92 + 60; c.set_dash([26, 18]); c.move_to(120, y + 6); c.line_to(120 + 1500 * q, y + 6); c.set_source_rgb(1, .85, .30); c.set_line_width(9); c.stroke(); c.set_dash([])
    pl(c, "street", t, u, d, go, (1.05, 1.22), 1060, 540); tt(c, "रुको!", 240, 960, 850, pop(t, T(26, "रुक") - .05) * (1 - ez(t, a - .1, a)), -3, "#ffffff", "#7a1010"); chip(c, "तार", 1400, 150, pop(t, a), GOLD, 110); chip(c, "मशीन ऊँची है!", 500, 150, pop(t, b), RED, 120, "#ffffff", -3)


@shot(27)
def c27(c, t, u, d):
    a = T(27, "पहले") - .1
    pl(c, "street", t, u, d, lambda: man(c, RAG, 740, 1280, 1.62, t, "angry", Q.rest_n(t), Q.finger_f(t, lv(t)) if t > a else {"arm_f": {"up": 74, "bend": 12, "shape": "open"}}, say=27, col=SUN_, look=(.5, 0)), (1.12, 1.24), 920, 550, 6); chip(c, "पहले बिजली बंद!", 1430, 150, pop(t, a), RED, 100, "#ffffff", 3)


def lever(c, x, y, k, on):
    """A big mains switch: on 1 is up, 0 is down."""
    c.save(); c.translate(x, y); c.scale(k, k); box(c, -200, -270, 400, 540, 26, (.50, .55, .60), INK, 10); box(c, -150, -220, 300, 440, 16, (.24, .26, .30), INK, 7, 0); tt(c, "ON", 70, 0, -176, 1, 0, "#8af0a8" if on > .5 else "#5a6a60", "#101418"); tt(c, "OFF", 70, 0, 180, 1, 0, "#ff9d7a" if on < .5 else "#6a5a56", "#101418"); a = math.radians(mix(52, -52, on)); c.move_to(0, 0); c.line_to(170 * math.cos(a) * .55, 170 * math.sin(a)); c.set_source_rgb(*INK[:3]); c.set_line_width(56); c.set_line_cap(RND); c.stroke(); c.move_to(0, 0); c.line_to(170 * math.cos(a) * .55, 170 * math.sin(a)); c.set_source_rgb(.86, .16, .12); c.set_line_width(40); c.stroke(); c.arc(0, 0, 36, 0, 7); c.set_source_rgb(.66, .68, .72); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(7); c.stroke(); c.restore()


@shot(28)
def c28(c, t, u, d):                                            # power off, wire up, one metre
    a = T(28, "लंबे") - .1; m = [T(28, "एक मीटर"), TN(28, "एक मीटर", 2)]; r = [T(28, "रुको।"), TN(28, "रुको।", 2)]
    if t < a:
        pl(c, "street", t, u, 2.5, None, (1.08, 1.14), 960, 560, 10, .6); q = ez(t, T(28, "बंद") - .1, T(28, "बंद") + .12); lever(c, 960, 520, 1.45 * pop(u, .02), 1 - q); flash(c, t - T(28, "बंद") - .05, .35, .15)
    else:
        w = t - a; lift = 215 * ez(t, a + .2, a + 1.3); x = 1090 + 95 * (ez(t, m[0] - .1, r[0] - .1) + ez(t, m[1] - .1, r[1] - .1)); pl(c, "street", t, w, 6, lambda: wirescene(c, t, x, lift), (1.06, 1.20), 1120, 545)
        for q in m:
            tt(c, "+1 मीटर", 170, 480, 190, pop(t, q - .05) * (1 - ez(t, q + .95, q + 1.1)), -3, "#8af0a8", NOTEXT)
        for q in r:
            tt(c, "रुको!", 210, 480, 190, pop(t, q - .05) * (1 - ez(t, q + .5, q + .62)) if q is r[0] else pop(t, q - .05), 4, "#ff9d7a", "#4a0808")


@shot(29)
def c29(c, t, u, d):                                            # again, and again, and a wall
    a, b = T(29, "फिर पेड़") - .1, T(29, "और फिर") - .1
    if t < a:
        pl(c, "street", t, u, 2.5, lambda: wirescene(c, t, 1210 + 40 * u, 200), (1.10, 1.16), 1140, 545)
    elif t < b:
        pl(c, "depot", t, t - a, 2.5, lambda: branchscene(c, t, 1620 + 60 * (t - a), ez(t, a, a + .6)), (1.06, 1.13), 760, 560)
    else:
        w = t - b
        def go():
            truck_(c, 1180, 930, .62, t, 0); wall_(c, 1210, 1000, t); q = ez(t, T(29, "एक हाथ") - .1, T(29, "एक हाथ") + .3)
            if q > 0:
                c.rectangle(1204, 640, 124 * q, 366); c.set_source_rgba(1, .25, .15, .38); c.fill_preserve(); c.set_source_rgb(.90, .15, .10); c.set_line_width(8); c.stroke()
        pl(c, "street", t, w, 5, go, (1.06, 1.24), 1180, 590); chip(c, "बस एक हाथ बाहर", 1180, 170, pop(t, T(29, "एक हाथ") - .1), RED, 110)


@shot(30)
def c30(c, t, u, d):                                            # down, through, and up again brick by brick
    a, b = T(30, "Truck") - .1, T(30, "और फिर") - .1; h = T(30, "तोड़ी") - .05
    if t < a:
        q = ez(t, h, h + .5); pl(c, "street", t, u, 2.6, lambda: (wall_(c, 1000, 1000, t, q), fig(c, HAMMERER, 720, 1010, 1.45, t, 0, sway=.3, rot=mix(-10, 14, ez(t, h - .2, h)))), (1.08, 1.18), 960, 610); flash(c, t - h, .45, .12)
    elif t < b:
        w = t - a; pl(c, "street", t, w, 2.4, lambda: (truck_(c, 1300 + 260 * w, 940, .70, t, 260 * w, who=win(RAG, t)), wall_(c, 1560, 1010, t, 1.0)), (1.05, 1.10), 1040, 590)
    else:
        q = ez(t, b + .1, VO.span[30][1] + .1); pl(c, "street", t, t - b, 4, lambda: (wall_(c, 960, 1000, t, 0, 7, 6, q), fig(c, MASON, 760, 1010, 1.45, t, 0, sway=.6), thing(c, BRICKS_, 480, 960, .95)), (1.08, 1.20), 1000, 610)


@shot(31)
def c31(c, t, u, d):
    a = T(31, "और चले") - .1; b = T(31, "साढ़े") - .1; loc(c, "ticket:field", 960, 560, mix(1.05, 1.12, u / d), lambda: truck_(c, 1560, 960, .62, t, 0, col=EVE2)); km(c, 420, 1500, 480, .10 * ez(t, b, b + .6), "सुबह", "शाम") if t > a else None; tt(c, "पूरा दिन...", 150, 960, 200, pop(t, T(31, "पूरे") - .05) * (1 - ez(t, a - .1, a)), 0, "#ffffff", NOTEXT); tt(c, "4.5 km!", 280, 960, 230, pop(t, b), -3, "#ffe27a", "#7a1010")


@shot(32)
def c32(c, t, u, d):
    loc(c, "ticket:field", 960, 570, mix(1.08, 1.16, u / d), lambda: (truck_(c, 1980, 930, .62, t, 0, col=EVE2), man(c, GOLU, 560, 1250, 1.50, t, "sad", Q.rest_n(t), Q.shrug(t) if False else Q.give_f(t, lv(t)), say=32, col=(.6, .28, .08, .12), look=(.5, 0), tears=0, sweat=2)), 0, 4)


@shot(33)
def c33(c, t, u, d):                                            # a walker would be faster
    a, b, e = T(33, "कोई") - .1, T(33, "तो 70") - .1, T(33, "इन्हें") - .1; sky(c, (.10, .13, .20), (.20, .26, .36))
    tt(c, "वही 1,750 km", 110, 960, 110, pop(u, .05), 0, "#ffffff", NOTEXT); q = ez(t, a, b + .3); w = ez(t, e, T(33, "350") + .1)
    for y, col, v in ((430, (.16, .60, .34), q), (790, (.88, .34, .14), w * .20 + q * .0)):
        c.set_line_cap(RND); c.move_to(300, y); c.line_to(1620, y); c.set_source_rgb(.10, .10, .13); c.set_line_width(46); c.stroke()
        if v > 0:
            c.move_to(300, y); c.line_to(mix(300, 1620, v), y); c.set_source_rgb(*col); c.set_line_width(24); c.stroke()
    x = mix(300, 1620, q); fig(c, REDFLAG, x, 410, .62, t, 0, rot=2 * math.sin(t * 9), sway=0); truck_(c, mix(300, 1620, w * .20) + 90, 770, .20, t, 40 * t)
    chip(c, "पैदल, रोज़ 25 km", 520, 540, pop(t, a), GREEN, 72); tt(c, "70 दिन", 170, 1440, 580, pop(t, b), -2, "#8af0a8", NOTEXT); chip(c, "Truck, रोज़ 5 km", 520, 900, pop(t, e), RED, 72); tt(c, "350 दिन!", 190, 1440, 930, pop(t, T(33, "350") - .1), -2, "#ffe27a", "#7a1010")


# ---------- 5. iron under a bridge
def oldb(c, t, u, d, f=None, z=(1.04, 1.12), cx=960, cy=560, blur=0, k=1.0):
    pl(c, "oldbridge", t, u, d, f, z, cx, cy, blur, k)


def girders(c, q):
    """Iron posts and beams that hold up the arches."""
    G = lambda x, y, r, k: thing(c, GIRDER, x, y, k, r)
    for i, x in enumerate((560, 700, 840, 1100, 1240, 1390)):
        v = min(1, max(0, q * 6 - i))
        if v > 0:
            G(x, mix(980, 610, v), 90, .62)
    v = ez(q, .7, 1.0)
    if v > 0:
        G(700, mix(300, 470, v), 0, .74); G(1240, mix(300, 470, v), 0, .74)


@shot(34)
def d34(c, t, u, d):
    b = T(34, "150") - .1; x = mix(260, 640, ez(u, 0, d)); oldb(c, t, u, d, lambda: truck_(c, x, 398, .42, t, x), (1.04, 1.16), 760, 480); tt(c, "150 टन!", 280, 1180, 230, pop(t, b), -3, "#ffe27a", "#7a1010"); chip(c, "कमज़ोर पुल", 960, 815, pop(t, T(34, "कमज़ोर") - .1), RED, 120)


@shot(35)
def d35(c, t, u, d):                                            # girders, and an ant that is faster
    a, b = T(35, "और फिर") - .1, T(35, "कि चींटी") - .15; q = ez(t, T(35) + .1, T(35, "लगाए") + .4)
    if t < b:
        x = 640 + 130 * ez(t, a, b + 1.5); oldb(c, t, u, 8, lambda: (girders(c, q), truck_(c, x, 398, .42, t, x)), (1.05, 1.18), 860, 520)
    else:
        w = t - b; oldb(c, t, w, 3, None, (1.8, 1.9), 900, 420, 6, .95); c.rectangle(-10, 760, 1940, 400); c.set_source_rgb(.62, .56, .46); c.fill(); c.rectangle(-10, 760, 1940, 14); c.set_source_rgb(*INK[:3]); c.fill(); wheel_(c, 420 + 26 * w, 560, 205, w * .13); wheel_(c, -40 + 26 * w, 560, 205, w * .13 + 1); fig(c, ANT, 520 + 420 * w, 900 - 5 * abs(math.sin(t * 22)), 1.35, 0, 0, sway=0, rot=2 * math.sin(t * 22)); tt(c, "चींटी आगे!", 170, 1290, 230, pop(t, b + .35), 3, "#ffe27a", "#7a1010")


@shot(36)
def d36(c, t, u, d):                                            # two tonnes on every wheel
    b, e = T(36, "पुल चरमराया...") - .1, T(36, "पर टूटा") - .1
    if t < b:
        w = u * 60; pl(c, "highway", t, u, 4, None, (1.3, 1.36), 960, 700, 8, .8); c.rectangle(-10, 820, 1940, 400); c.set_source_rgb(.55, .50, .42); c.fill(); c.rectangle(-10, 820, 1940, 14); c.set_source_rgb(*INK[:3]); c.fill(); c.rectangle(-10, 420, 1940, 190); c.set_source_rgb(.15, .14, .16); c.fill()
        for i in range(9):
            X = -120 + 250 * i + w % 250; wheel_(c, X, 720, 110, w / 110 + i)
            k = pop(t, T(36, "दो") - .1 + .06 * i); tt(c, "2 टन", 74, X, 500, k, 0, "#ffe27a", NOTEXT)
        tt(c, "74 पहिये × 2 टन", 150, 960, 200, pop(t, T(36) + .05), 0, "#ffffff", NOTEXT)
    else:
        w = t - b; q = max(0, 1 - (t - b) / 1.1); x = 780 + 700 * ez(t, e - .1, VO.span[36][1] + 1.2)
        def go():
            girders(c, 1); truck_(c, x, 398, .42, t, x)
            for i in range(14):
                v = (w * 1.2 + i * .11) % 1
                if t < e + .4:
                    c.arc(420 + 90 * i, 440 + 330 * v * v, 5 + 3 * (i % 3), 0, 7); c.set_source_rgba(.50, .44, .36, .9 * (1 - v)); c.fill()
        oldb(c, t, w, 5, go, (1.10, 1.18), 960 + 9 * q * math.sin(t * 70), 500 + 6 * q * math.cos(t * 63)); tt(c, "चर्ररर...", 190, 480, 760, pop(t, b) * (1 - ez(t, e - .1, e)), -4, "#ffffff", "#7a1010"); tt(c, "टूटा नहीं!", 210, 960, 850, pop(t, e), -2, "#8af0a8", NOTEXT)


@shot(37)
def d37(c, t, u, d):
    a = T(37, "गोलू") - .1; x = 1100 + 120 * u
    if t < a:
        pl(c, "highway", t, u, 5, lambda: truck_(c, x + 300, 948, .74, t, x, who=win(RAG, t)), (1.04, 1.10), 960, 560); tt(c, "खुला HIGHWAY!", 210, 960, 190, pop(t, T(37, "खुला") - .1), -2, "#ffe27a", "#0c2038")
    else:
        pl(c, "highway", t, t - a, 3, lambda: man(c, GOLU, 760, 1260, 1.52, t, "happy", Q.rest_n(t), Q.finger_f(t, .5), col=SUN_, look=(.6, .1), smile=.6), (1.10, 1.18), 930, 560, 5)
        for i in range(5):
            chip(c, str(i + 1), 1230 + 130 * i, 230 + 26 * math.sin(i * 2), pop(t, a + .1 + .24 * i), (GREEN, BLUE, RED, GOLD, (.42, .16, .40))[i], 110)


@shot(38)
def d38(c, t, u, d):
    pl(c, "highway", t, u, d, lambda: man(c, GOLU, 640, 1260 - 14 * abs(math.sin(t * 8)), 1.52, t, "happy", Q.rest_n(t), Q.fist_f(t, lv(t)), say=38, col=SUN_, look=(.5, 0), smile=1), (1.08, 1.16), 930, 560, 5); k = pop(t, T(38, "जन्मदिन") - .1); thing(c, CAKE1, 1400, 560, 1.7 * k, 2 * math.sin(t * 2)); tt(c, "जन्मदिन से पहले!", 130, 1400, 180, k, -2, "#ffe27a", "#7a1010"); confetti(c, t - T(38, "जन्मदिन"), 70) if k > .03 else None


@shot(39)
def d39(c, t, u, d):                                            # he smiles for the first time
    a = T(39, "और पहली") - .1
    if t < a:
        cabin(c, t, u, 2.6, (1.35, 1.62), 950, 360, 5, .4)
    else:
        pl(c, "highway", t, t - a, 4, lambda: man(c, RAG, 860, 1320, 1.78, t, "warm", Q.rest(t), col=SUN_, look=(.35, -.2), smile=mix(0, 1, ez(t, T(39, "मुस्कुराया।") - .5, T(39, "मुस्कुराया।") + .2)), lid=.12), (1.14, 1.28), 930, 545, 7)
