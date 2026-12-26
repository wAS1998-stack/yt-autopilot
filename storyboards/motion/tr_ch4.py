# Chapters 8 to 11 of the truck story: the man under the bridge, a giant cooker, five small steps; then what is real. Runs inside truck_full.py.
def HAT(c):
    """The engineer's white helmet."""
    thing(c, HELMET, 232, 92, 1.24, -3)


def bigb(c, t, u, d, f=None, z=(1.04, 1.12), cx=960, cy=560, blur=0, k=1.0):
    pl(c, "bigbridge", t, u, d, f, z, cx, cy, blur, k)


BY = 268                                                        # the road of the great bridge


# ---------- 8. the bridge everybody fears
@shot(61)
def g61(c, t, u, d):
    x = mix(120, 520, ez(u, -.5, d + 1)); bigb(c, t, u, d, lambda: truck_(c, x, BY, .36, t, x), (1.40, 1.12), 640, 430); tt(c, "यही वो पुल", 190, 960, 860, pop(t, T(61, "पुल...") - .1), -2, "#ffffff", "#0c2038")


@shot(62)
def g62(c, t, u, d):
    b = T(62, "150") - .1; q = ez(u, .1, 2.0); bigb(c, t, u, d, lambda: truck_(c, 560, BY, .36, t, 0), (1.35, 1.28), 900, mix(400, 720, q) if t < b else mix(720, 400, ez(t, b, b + .6))); tt(c, "गहरा पानी", 200, 960, 700, pop(t, T(62, "गहरा") - .1) * (1 - ez(t, b - .1, b)), 0, "#a9dcff", "#0c2038"); tt(c, "150 टन!", 300, 960, 760, pop(t, b + .2), -3, "#ffe27a", "#7a1010")


@shot(63)
def g63(c, t, u, d):                                            # a white jeep, an old man
    a = T(63, "और उसमें") - .1
    if t < a:
        q = ez(u, 0, 1.6); pl(c, "highway", t, u, 3, lambda: (truck_(c, 640, 950, .74, t, 0), fig(c, JEEP, mix(2400, 1400, q), 985 - 3 * abs(math.sin(t * 20)) * (q < 1), .98, 0, 0, sway=0)), (1.05, 1.11), 1000, 570)
    else:
        pl(c, "highway", t, t - a, 4, lambda: (fig(c, JEEP, 1420, 985, 1.15, 0, 0, sway=0), man(c, MAS, 700, 1240, 1.42, t, "calm", Q.rest(t), col=SUN_, look=(.4, 0), smile=.4, hat=HAT)), (1.07, 1.16), 940, 570, 3); chip(c, "पुल के engineer", 1380, 210, pop(t, T(63, "engineer।") - .1), BLUE, 120, "#ffffff", 3)


@shot(64)
def g64(c, t, u, d):
    a = T(64, "जब तक") - .1
    pl(c, "highway", t, u, d, lambda: (man(c, RAGB, 1540, 1240, 1.36, t, "stun" if t > a else "calm", Q.rest(t), col=SUN_, flip=True, look=(.6, 0)), man(c, MAS, 560, 1240, 1.44, t, "firm" if t < a else "warm", Q.rest_n(t), Q.give_f(t, lv(t), -6) if t < a else Q.finger_f(t, lv(t)), say=64, col=SUN_, look=(.6, 0), smile=.5, hat=HAT)), (1.06, 1.16), 950, 570, 4)


def shore(c):
    """A piece of the bank under the bridge."""
    c.move_to(-60, 1200); c.line_to(-60, 700); c.curve_to(120, 690, 330, 716, 470, 770); c.curve_to(600, 820, 760, 900, 860, 1200); c.close_path(); c.set_source_rgb(.46, .42, .36); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(7); c.stroke()
    for i in range(16):
        x = -20 + 52 * i; y = 770 + 24 * math.sin(i * 2.1) + max(0, (x - 260)) * .42; c.save(); c.translate(x, y); c.scale(1.5, .8); c.arc(0, 0, 26 + 10 * math.sin(i * 1.9), 0, 7); c.restore(); c.set_source_rgb(*[v * (1 + .10 * math.sin(i * 3)) for v in (.56, .53, .48)]); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(5); c.stroke()


@shot(65)
def g65(c, t, u, d):                                            # and he really does
    a = T(65, "पुल") - .1
    def go():
        truck_(c, 760, BY, .36, t, 0); shore(c); act(c, MAS, mix(60, 330, ez(u, 0, 1.8)), 790, .30, t, (.05, .10, .20, .08), **{**MOOD["firm"], **Q.rest(t), "look": (.3, -.8), "hat": HAT, "head": -8 if t > a + .5 else 0})
    bigb(c, t, u, d, go, (1.10, 1.32), 560, 420); tt(c, "पुल के नीचे!", 180, 1290, 760, pop(t, a), -3, "#ffe27a", "#7a1010")


@shot(66)
def g66(c, t, u, d):                                            # one wheel, ten, fifty, seventy-four
    m = [(T(66, "एक") - .1, "1"), (T(66, "दस") - .1, "10"), (T(66, "पचास।") - .1, "50"), (T(66, "74।") - .1, "74")]; q = ez(t, m[0][0], VO.span[66][1] + .6); x = mix(700, 1500, q); s, w = "", 0
    for a, l in m:
        if t > a:
            s, w = l, a
    def go():
        truck_(c, x, BY, .36, t, x); shore(c); act(c, MAS, 330, 790, .30, t, (.05, .10, .20, .08), **{**MOOD["firm"], **Q.rest(t), "look": (.3, -.8), "hat": HAT, "head": -8})
    bigb(c, t, u, d, go, (1.12, 1.16), mix(820, 1080, q), 470)
    if s:
        tt(c, s, 380, 1420, 740, pop(t, w), -3, "#ffe27a", "#7a1010"); tt(c, "पहिये", 110, 1420, 930, 1, 0, "#ffffff", NOTEXT)


@shot(67)
def g67(c, t, u, d):                                            # it does not even swing
    a = T(67, "और शीशे") - .1
    if t < a:
        bigb(c, t, u, 3, lambda: truck_(c, 1560 + 60 * u, BY, .36, t, 60 * u), (1.10, 1.14), 1040, 480); tt(c, "हिला तक नहीं", 180, 960, 780, pop(t, T(67, "हिला") - .1), 0, "#8af0a8", NOTEXT)
    else:
        cabin(c, t, t - a, 4, (1.25, 1.85), 950, 330, 0.0, .5)


@shot(68)
def g68(c, t, u, d):
    pl(c, "highway", t, u, d, lambda: (truck_(c, 2300, 960, .90, t, 40 * u), man(c, GOLU, 560, 1250 - 18 * abs(math.sin(t * 9)), 1.50, t, "happy", Q.cheer(t), say=68, col=SUN_, look=(.3, -.1), smile=1)), (1.07, 1.15), 940, 570, 3); tt(c, "पार!", 300, 1580, 300, pop(t, T(68) - .05), 4, "#8af0a8", NOTEXT); confetti(c, t - T(68), 90)


# ---------- 9. what was under the cloth
@shot(69)
def h69(c, t, u, d):
    a = T(69, "पूरे 377") - .1; n = int(377 * ez(t, a, a + 1.0)); pl(c, "gate", t, u, d, lambda: truck_(c, mix(1500, 1660, ez(u, 0, 4)), 965, .70, t, 160 * ez(u, 0, 4), who=win(RAGB, t)), (1.03, 1.14), 960, 590); cap_card(c, "19 July 2020", u, 2.7, 960, 150, 130); tt(c, f"{n} दिन बाद", 230, 960, 190, pop(t, a), -2, "#ffe27a", "#7a1010")


@shot(70)
def h70(c, t, u, d):
    e = T(70, "और एक") - .1; pl(c, "gate", t, u, d, lambda: truck_(c, 1660, 965, .70, t, 0), (1.05, 1.12), 960, 600, 3, .72)
    for i, (s, w) in enumerate((("आगे", "आगे।"), ("पीछे", "पीछे।"), ("ऊपर", "ऊपर।"), ("नीचे", "नीचे।"))):
        k = pop(t, T(70, w) - .05); x = 330 + 420 * i
        if k > .03:
            chip(c, s, x, 180, k, (.10, .08, .07), 110); c.arc(x + 150, 120, 44 * k, 0, 7); c.set_source_rgb(.10, .60, .28); c.fill(); tick(c, x + 147, 120, .48, (1, 1, 1), ez(t, T(70, w) + .1, T(70, w) + .3))
    tt(c, "0 खरोंच!", 300, 960, 480, pop(t, e), -3, "#ffe27a", "#7a1010")


@shot(71)
def h71(c, t, u, d):
    pl(c, "gate", t, u, d, lambda: (fig(c, ENG[0], 1500, 1020, 1.55, t, 1), man(c, GOLU, 560, 1240, 1.44, t, "greed", Q.rest_n(t), Q.give_f(t, lv(t)), say=71, col=SUN_, look=(.6, 0), smile=.7)), (1.06, 1.14), 960, 570, 4)


@shot(72)
def h72(c, t, u, d):                                            # the grandmother's cooker
    a, b = T(72, "ये था") - .1, T(72, "pressure") - .15
    if t < a:
        q = ez(t, T(72, "ज़मीन") - .4, T(72, "ज़मीन") + .4); pl(c, "gate", t, u, 3.6, lambda: man(c, GOLU, 900, 1250 + 190 * q - 10 * abs(math.sin(t * 13)), 1.52, t, "happy", Q.belly_n(GOLU, t, 1), Q.rest_f(t), col=SUN_, look=(.2, .1), smile=1, lid=.95, mouth={"open": .55 + .25 * abs(math.sin(t * 13)), "wide": 1.1, "smile": 1}, lean=8 * math.sin(t * 3)), (1.08, 1.16), 950, 580, 5)
        for i, (x, y, s) in enumerate(((420, 260, 150), (1450, 240, 170), (1560, 470, 120))):
            tt(c, "हा हा!", s, x, y - 14 * abs(math.sin(t * 6 + i)), pop(t, T(72) + .5 + .3 * i), (-7, 6, 9)[i], "#ffe27a", "#7a1010")
    else:
        w = t - a; spot(c, 960, 990, 900, .18); q = ez(t, a + .5, a + 1.1); fig(c, MACHINE, 760, 960, 1.95, 0, 0, sway=0)
        if q < 1:                                               # the blue cloth flies away
            c.save(); c.translate(1500 * q, -420 * q); c.rotate(.5 * q); fig(c, COVER, 760, 960, 1.98, 0, 0, sway=0); c.restore()
        k = pop(t, b); thing(c, COOKER, 1590, 830, 1.05 * k, 3 * math.sin(t * 2)); tt(c, "PRESSURE COOKER!", 180, 960, 190, k, -2, "#ffe27a", "#7a1010"); steam(c, t, 1560, 640, .9 * k, 7) if k > .1 else None


@shot(73)
def h73(c, t, u, d):
    h, p, r, n = T(73, "गर्मी") - .1, T(73, "दबाव") - .1, T(73, "rocket") - .1, T(73, "autoclave।") - .1; sky(c, (.10, .14, .24), (.20, .28, .44)); z = mix(1.0, 1.05, u / d); c.save(); c.translate(960, 640); c.scale(z, z); c.translate(-960, -640); g = .5 + .5 * math.sin(t * 5); light(c, GLOW, 880, 640, 9, .35 * ez(t, h, h + .4) * (.8 + .2 * g)); fig(c, CUTOPEN, 960, 965, 2.15, 0, 0, sway=0); light(c, GLOW, 800, 660, 5, .30 * ez(t, h, h + .4) * (.7 + .3 * g))
    q = ez(t, p, p + .3)
    if q > 0:                                                   # pressure from every side
        for i in range(8):
            a = i * math.pi / 4; R = 250 + 26 * math.sin(t * 6); X, Y = 790 + R * 1.55 * math.cos(a), 660 + R * .72 * math.sin(a); c.save(); c.translate(X, Y); c.rotate(a + math.pi / 2 + math.pi); arrow_(c, 0, 0, .22 * q, True, (1, .86, .35)); c.restore()
    c.restore(); o = 1 - ez(t, n - .12, n); chip(c, "गर्मी", 290, 185, pop(t, h) * o, RED, 112); chip(c, "दबाव", 640, 185, pop(t, p) * o, GOLD, 112); chip(c, "Rocket के मज़बूत हिस्से", 1290, 185, pop(t, r) * o, BLUE, 88); tt(c, "AUTOCLAVE", 220, 960, 180, pop(t, n), -2, "#ffffff", "#0c2038")


@shot(74)
def h74(c, t, u, d):
    a = T(74, "सही") - .1; pl(c, "street", t, u, d, lambda: (fig(c, DADI, 760, 1030, 1.95, t, 2, sway=1.5), fig(c, AMAZED, 1420, 1020, 1.36, t, 0)), (1.05, 1.16), 900, 585, 2); k = pop(t, a); stamp(c, "100% सही!", 1460, 270, t - a, -6, (.10, .60, .30), 150); star_(c, 330, 260, 90, k, -90 + 6 * math.sin(t * 2), glow=.6)


@shot(75)
def h75(c, t, u, d):
    a = T(75, "कछुआ...") - .1; b = T(75, "जीत") - .1
    pl(c, "depot", t, u, d, lambda: (fig(c, DRIVERS3, 1660, 1040, 1.42, t, 0, sway=1.2), man(c, MUK, 480, 1240, 1.44, t, "stun", Q.phone_arm(MUK, t, EAR), Q.give_f(t, lv(t), -4), say=75, col=SUN_, look=(.6, 0), smile=.7)), (1.06, 1.14), 950, 570, 4); k = pop(t, a); turtle(c, 1130, 450, .95 * k, t); tt(c, "जीत गया!", 180, 1130, 170, pop(t, b), -3, "#ffe27a", "#7a1010")


@shot(76)
def h76(c, t, u, d):
    b = T(76, "लौटने") - .1; e = T(76, "सिर्फ़") - .1; sky(c, (.12, .16, .26), (.26, .34, .50))
    for y, s, v, col, w, n in ((330, "जाना", ez(t, T(76) + .1, T(76, "377") + .4), (.88, .34, .14), 1.0, "377 दिन"), (720, "लौटना", ez(t, b, e + .2), (.16, .60, .34), 377 and .016, "6 दिन!")):
        tt(c, s, 120, 250, y, pop(t, T(76) if y < 500 else b), 0, "#ffffff", NOTEXT); c.set_line_cap(RND); c.move_to(480, y); c.line_to(1330, y); c.set_source_rgba(.05, .06, .10, .7); c.set_line_width(70); c.stroke()
        if v > 0:
            c.move_to(480, y); c.line_to(480 + 850 * w * v, y); c.set_source_rgb(*col); c.set_line_width(52); c.stroke()
        tt(c, n, 150, 1620 if y < 500 else 740, y if y < 500 else y, pop(t, T(76, "377") if y < 500 else T(76, "छह।") - .1), -2, "#ffe27a" if y < 500 else "#8af0a8", NOTEXT)


# ---------- 10. five steps
def yard(c, t, u, d, f=None, z=(1.04, 1.12), cx=960, cy=580, blur=0, gold=.0):
    pl(c, "yard", t, u, d, f, z, cx, cy, blur)
    if gold:
        c.set_source_rgba(1, .55, .15, gold); c.paint()


@shot(77)
def i77(c, t, u, d):
    b = T(77, "और सामने") - .1; q = ez(t, b, b + 1.6)
    yard(c, t, u, d, lambda: (fig(c, STANDSHOE, 420, 940, 1.20, t, 0, sway=.4), fig(c, MUM_SIT, 890, 668, .62, t, 1, sway=.3) if False else None, act(c, RAD, 1620, 930, .46, t, SUN_, **{**MOOD["warm"], **Q.rest(t), "flip": True, "tears": 1}), fig(c, BSIT, 1330, 950, .86, t, 2, sway=.5)), (1.78, 1.12), mix(520, 900, q), mix(560, 600, q), 0, .06)


@shot(78)
def i78(c, t, u, d):                                            # she does not know him
    a = T(78, "पहचानती") - .1
    yard(c, t, u, d, lambda: (fig(c, BSIT, 1360, 1030, 2.0, t, 2, sway=.5), man(c, RAGB, 480, 1250, 1.44, t, "sad", Q.rest(t), col=SUN_, look=(.6, .4), tears=2 if t > a else 0, smile=.2 if t < a else -.5)), (1.06, 1.16), 960, 580, 4, .06); k = pop(t, a); tt(c, "?", 260, 1610, 300, k, 8, "#ffffff", NOTEXT)


@shot(79)
def i79(c, t, u, d):                                            # he puts the shoe on the ground
    a = T(79, "और जूता...") - .1; q = ez(t, T(79, "ज़मीन") - .5, T(79, "ज़मीन") + .2)
    yard(c, t, u, d, lambda: (fig(c, KNEEL, 600, 985, 1.38, t, 0, sway=.3), act(c, RAD, 1640, 930, .46, t, SUN_, **{**MOOD["warm"], **Q.rest(t), "flip": True}), fig(c, BSIT, 1420, 960, .90, t, 2, sway=.5), shadow(c, 960, 982, 60, .35 * q), thing(c, SHOE, 960, mix(700, 958, q), .95 * ez(t, a, a + .3), mix(-14, 0, q))), (1.10, 1.30), mix(940, 960, ez(u, 0, d)), 640, 0, .08)


STEP5 = [("1", "एक क़दम।"), ("2", "दो क़दम।"), ("3", "तीन।"), ("4", "चार।"), ("5", "पाँच।")]


@shot(80)
def i80(c, t, u, d):                                            # one, two, three, four, five
    b = T(80, "लड़खड़ाई।") - .1; m = [T(80, w) - .05 for _, w in STEP5]; x = 1420.0
    for q in m:
        x -= 104 * ez(t, q, q + .45)
    wob = 9 * math.sin(t * 9) * math.exp(-1.2 * max(0, t - b)) if t > b else 0; go_ = any(q <= t < q + .45 for q in m)
    def go():
        fig(c, KNEEL, 520, 985, 1.38, t, 0, sway=.3); act(c, RAD, 1660, 930, .46, t, SUN_, **{**MOOD["warm"], **Q.rest(t), "flip": True, "tears": 1}); shadow(c, x, 956, 90, .3)
        if t < T(80, "उठी।") - .15:
            fig(c, BSIT, 1420, 960, .90, t, 2, sway=.5)
        elif t < m[0]:
            fig(c, BSTAND, 1420, 960, .92, t, 0, sway=.3, rot=wob)
        else:
            fig(c, BWALK, x, 960 - (9 if go_ else 0) * abs(math.sin(t * 7)), .92, t, 0, sway=.4, rot=3 * math.sin(t * 6))
    yard(c, t, u, d, go, (1.08, 1.30), mix(1080, 860, ez(t, m[0], m[-1] + .6)), 640, 0, .10)
    for (s, _), q in zip(STEP5, m):
        if t > q:
            n, w = s, q
    if t > m[0]:
        tt(c, n, 330, 960, 230, pop(t, w), -3, "#ffe27a", "#7a1010")


@shot(81)
def i81(c, t, u, d):
    yard(c, t, u, d, lambda: (act(c, RAD, 1500, 960, .50, t, SUN_, **{**MOOD["warm"], **Q.rest(t), "flip": True, "tears": 2}), fig(c, HUG, 840, 1010, 1.72, t, 0, sway=.8)), (1.10, 1.32), 880, 620, 0, .14); hearts(c, t, 960, 640, 10, 260, 520, 1.6)


@shot(82)
def i82(c, t, u, d):                                            # the shoe fits
    a = T(82, "बिलकुल") - .1; q = ez(t, a - .5, a)
    loc(c, "truck:yard", 960, 880, mix(1.9, 2.0, u / d), None, 0, 7)
    for i, x in enumerate((700, 1190)):                         # two small legs
        for g_, col in ((9, INK[:3]), (0, (.78, .50, .34))):
            rr(c, x - 74 - g_, -60, 148 + 2 * g_, 640 + g_, 60); c.set_source_rgb(*col); c.fill()
        c.rectangle(x - 40, 0, 18, 600); c.set_source_rgba(1, 1, 1, .12); c.fill()
    c.move_to(420, -20); c.line_to(1500, -20); c.line_to(1540, 210)
    for i in range(8):
        c.curve_to(1500 - 144 * i, 262, 1440 - 144 * i, 262, 1396 - 144 * i, 214)
    c.close_path(); c.set_source_rgb(.96, .76, .24); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(9); c.stroke()
    thing(c, SHOE, 740, 640, 3.6, 0); thing(c, SHOE, mix(1700, 1230, q), mix(420, 640, q), 3.6, mix(-20, 0, q)); tt(c, "बिलकुल सही!", 150, 960, 872, pop(t, a), -2, "#ffe27a", "#7a1010") if t > a else None
    for i in range(7):
        k = ez(t, a, a + .3) * abs(math.sin(t * 4 + i * 1.3)); star_(c, 420 + 180 * i, 480 + 90 * (i % 2), 34, k, 45 + 30 * t, (1, 1, 1), (.95, .8, .3))


@shot(83)
def i83(c, t, u, d):                                            # the slowest and the dearest walk
    a = T(83, "और इससे") - .1; x = mix(1330, 1010, ez(u, .3, d)); b = 6 * abs(math.sin(t * 5))
    def go():
        fig(c, KNEEL, 520, 985, 1.38, t, 0, sway=.3); act(c, RAD, 1640, 940, .48, t, SUN_, **{**MOOD["happy"], **Q.rest(t), "flip": True, "tears": 1}); shadow(c, x, 964, 100, .3); fig(c, BWALK, x, 966 - b, 1.0, t, 0, sway=.4, rot=3 * math.sin(t * 5)); [thing(c, SHOE, x + dx, 948 - b + dy, .46, r, True) for dx, dy, r in ((-38, 0, 0), (62, 2, -8))]
    yard(c, t, u, d, go, (1.10, 1.36), 860, 660, 0, .20); hearts(c, t, 760, 560, 8, 300, 480, 1.3) if t > a else None


# ---------- 11. what is real
@shot(84)
def k84(c, t, u, d):
    a = T(84, "July 2019") - .1; pl(c, "highway", t, u, d, lambda: truck_(c, 1660, 960, .70, t, 0), (1.04, 1.12), 960, 580, 6, .46)
    if t < a:
        tt(c, "अब सच क्या है?", 210, 960, 480, pop(t, T(84) + .05), -2, "#ffe27a", NOTEXT)
    else:
        q = ez(t, T(84, "निकली।") - .5, T(84, "पहुँची।")); chip(c, "महाराष्ट्र", 400, 330, pop(t, T(84, "महाराष्ट्र") - .1), RED, 100); chip(c, "तिरुवनंतपुरम", 1500, 330, pop(t, T(84, "तिरुवनंतपुरम") - .1), GREEN, 100); km(c, 400, 1520, 540, q, "July 2019", "July 2020" if t > T(84, "July 2020") - .1 else ""); tt(c, "क़रीब 1 साल", 170, 960, 790, pop(t, T(84, "और क़रीब") - .05), 0, "#ffe27a", NOTEXT)


@shot(85)
def k85(c, t, u, d):
    pl(c, "highway", t, u, d, None, (1.10, 1.04), 960, 580, 7, .44); facts(c, t, 85, (("74 पहिये, क़रीब 70 टन", "74"), ("चार राज्य", "चार"), ("तार, पेड़ हटे, दीवारें टूटीं*", "तार"), ("Lockdown में 1 महीना खड़ी*", "lockdown")), None, 960, 190, 185, 92, 1420); chip(c, "*ख़बरों के मुताबिक़", 1560, 930, pop(t, T(85, "ख़बरों") - .1), BLUE, 56)


@shot(86)
def k86(c, t, u, d):
    a = T(86, "और कन्याकुमारी") - .1
    if t < a:
        pl(c, "highway", t, u, 5, None, (1.04, 1.10), 960, 580, 7, .44); tt(c, "रफ़्तार, रोज़", 120, 960, 190, pop(t, T(86) + .05), 0, "#ffffff", NOTEXT); chip(c, "कहीं 5 km", 480, 500, pop(t, T(86, "5") - .1), BLUE, 130, "#ffffff", -3); chip(c, "कहीं 6 से 7 km", 1370, 500, pop(t, T(86, "कहीं 6") - .1), GREEN, 120, "#ffffff", 3)
    else:
        w = t - a; bigb(c, t, w, 6, lambda: truck_(c, 900 + 20 * w, BY, .36, t, 20 * w), (1.06, 1.14), 960, 500, 0, .85); chip(c, "कन्याकुमारी के पास", 960, 480, pop(t, a), BLUE, 100); tt(c, "हौसला देने आए थे", 160, 960, 760, pop(t, T(86, "हौसला") - .1), -2, "#ffe27a", NOTEXT)


@shot(87)
def k87(c, t, u, d):
    def go():
        for w, f_ in (("रघु,", lambda k: act(c, RAG, 380, 960, .52 * k, t, SUN_, **{**MOOD["warm"], **Q.rest(t)})), ("मुनिया,", lambda k: fig(c, BSTAND, 760, 960, .90 * k, t, 0)), ("ढाबे", lambda k: act(c, CHA, 1130, 960, .52 * k, t, SUN_, **{**MOOD["warm"], **Q.rest(t)}))):
            k = pop(t, T(87, w) - .05); f_(k) if k > .05 else None
        k = pop(t, T(87, "नन्हा") - .05); thing(c, SHOE, 1540, 890, 1.5 * k, 3 * math.sin(t * 2))
    yard(c, t, u, d, go, (1.03, 1.10), 960, 600, 2); stamp(c, "कल्पना", 960, 160, t - T(87, "कल्पना") + .05, -5, RED, 170)


@shot(88)
def k88(c, t, u, d):
    pl(c, "highway", t, u, d, lambda: man(c, RAG, 420, 1240, 1.42, t, "warm", Q.rest_n(t), Q.give_f(t, .4), col=SUN_, look=(.7, 0), smile=.8), (1.04, 1.12), 960, 575, 5); ask_(c, t, 88, "1 साल घर से दूर?", "एक साल", (("हाँ", "हाँ", GREEN), ("ना", "ना।", RED)), size=170)


@shot(89)
def k89(c, t, u, d):                                            # slow, and safe
    a = T(89, "कुछ") - .1; b = T(89, "सलामत") - .1; x = 1560 + 26 * u; loc(c, "ticket:field", 960, 570, mix(1.04, 1.12, u / d), lambda: (truck_(c, x, 960, .70, t, 26 * u, col=EVE2, who=win(RAGB, t, "warm")), turtle(c, 1730 + 30 * u, 1010, .62, t))); tt(c, "जल्दी नहीं...", 140, 960, 160, pop(t, a), 0, "#ffffff", NOTEXT); tt(c, "सलामत!", 260, 960, 380, pop(t, b), -2, "#ffe27a", "#7a1010")


@shot(None)
def l99e(c, t, u, d):
    end_card(c, t, u); thing(c, SHOE, 960, 456, .9 * pop(u, .4), 4 * math.sin(t * 1.5))


SHOTS[-1] = (VO.span[89][1] + .5, l99e)
_e = lambda n: VO.span[n][1] - VO.span[n][0]                    # how long a line lasts
BL = "pop-medium-in"
_d = lambda n, w, k: TN(n, w, k) - T(n, w)                      # how much later a word is said again
_s = lambda n, a, k=4, d=.42, g=.45: tuple((f"footstep_concrete_00{1 + i % 3}", n, a, d * i, g) for i in range(k))

for a_ in (("diesel", 1, None, -.3, .8, 0, 7.5), ("airbrake", 1, None, .1, .5), ("data-number-land", 1, None, .15, .5), ("cinematic-slam-big", 1, "74", 0, .9), (BL, 2, None, .05, .6), (BL, 2, "हफ़्ते", -.05, .7), ("whoosh-medium-medium", 2, "इसे", -.1, .5), ("data-countup-medium", 2, "पूरा एक", -.3, .6), ("boom-hit-medium", 2, "साल!", 0, .9), ("metal_hit_04", 3, "तार", 0, .5), ("creak2", 3, "उठाए", -.1, .5), ("clothflap", 3, "पेड़", 0, .6), ("hammer_02", 3, "तोड़ी", -.1, 1.0), ("impact-heavy-hard", 3, "तोड़ी", 0, .8),
           ("birdsong", 4, None, 0, .35, 0, 5), ("diesel", 4, None, -.2, .5, 0, 5), ("notification-attention-soft", 4, "भाई,", 0, .6), ("diesel", 5, None, 0, .35, 0, 4), ("creak1", 5, "लटका", 0, .3), ("shimmer-long-bright", 5, "एक नन्हा", -.2, .9), ("bass-sub-drop-medium", 5, "असली", 0, .7), ("cinematic-slam-big", 5, None, _e(5) + .62, .8), ("horn2", 5, None, _e(5) + .78, .6), ("boom-hit-strong", 5, None, _e(5) + .95, .9),
           ("birdsong", 6, None, 0, .4, 0, 4), (BL, 6, "रघु", 0, .6), ("metal_hit_03", 6, "depot", 0, .3), ("spring_03", 6, "कछुआ।", 0, .7), ("horn2", 7, None, -.58, .4), ("data-number-land", 8, "20", 0, .6), ("shimmer-medium-sparkle", 8, "एक भी", 0, .9), ("whoosh-slow-medium", 9, "एक अजीब", -.2, .6), ("impact-heavy-hard", 9, "एक मशीन।", 0, 1.0), ("bass-rumble-medium", 9, "एक मशीन।", .1, .7), ("cinematic-slam-big", 9, "70", 0, .7), (BL, 9, "दो", 0, .7),
           ("shimmer-long-soft", 10, "अंतरिक्ष", 0, .8), ("data-countup-medium", 10, "1,750", -.1, .6), ("boom-hit-medium", 10, "किलोमीटर", 0, .7), ("foley-paper-slide", 11, "काग़ज़", 0, .8), (BL, 11, "रोज़", 0, .6), ("notification-failure-fall", 11, "5", .1, .7), ("cinematic-slam-big", 12, "ये सज़ा", 0, .8), *_s(13, None, 6, .22, .5), ("bass-sub-drop-long", 13, "एक को", 0, .7), ("heartbeat", 14, None, -.7, .7),
           ("birdsong", 15, None, 0, .5, 0, 7), ("shimmer-long-soft", 15, "बेटी", 0, .9), ("bell_01", 15, "मुनिया।", 0, .5), *_s(16, None, 6, .34, .4), ("props-shop-bell", 16, "बाज़ार", 0, .7), ("foley-paper-slide", 16, "और एक", 0, .7), ("shimmer-medium-soft", 16, "जूता", 0, .8), (BL, 16, "एक साल", 0, .6), ("birdsong", 17, None, 0, .4, 0, 3), ("shimmer-medium-soft", 18, "पहले", 0, .6), ("heartbeat", 18, "वादा।", -.3, .8), ("boom-hit-medium", 18, "वादा।", 0, .6),
           ("lock_01", 19, "टाँग", 0, .7), ("creak1", 19, "टाँग", .2, .4), ("shimmer-long-bright", 19, "शीशे", 0, .6), ("diesel", 19, "टाँग", .9, .6, 0, 4), ("Pen Writing 3", 20, None, .1, .7, 0, 1.4), (BL, 20, "यानी", 0, .7), (BL, 20, "जन्मदिन", 0, .7), ("notification-success-warm", 20, "दो", 0, .8)):
    fx(*a_)
for a_ in (("diesel", 21, None, -.2, .6, 0, 9), *_s(21, None, 10, .3, .5), ("birdsong", 21, None, 0, .3, 0, 6), (BL, 21, "30", 0, .6), (BL, 21, "गोलू।", 0, .6), ("whoosh-fast-medium", 22, "overtake", 0, .6), ("goat", 22, "गई!", .38, 1.0), (BL, 24, "rocket", 0, .6), (BL, 24, "पनडुब्बी", 0, .6), ("bass-sub-drop-medium", 24, "और एक", 0, .5), ("cooker", 24, None, _e(24) - .1, .5, 0, 1.3), ("celebration-applause-small", 25, None, 0, .5, 0, 1.8), ("shimmer-medium-soft", 25, "पर दादी", 0, .8), ("bass-sub-drop-medium", 25, "याद", 0, .6),
           ("brake", 26, None, -.1, .4), ("airbrake", 26, None, .15, 1.0), ("weld", 26, "बिजली", 0, .3, 0, 1.0), ("bass-rumble-medium", 26, "और मशीन...", 0, .7), (BL, 26, "उससे", 0, .6), ("cinematic-drum-big", 27, None, -.1, .8), ("cinematic-slam-big", 27, "पहले", 0, .6), ("mechanical-shutter-heavy", 28, "बंद", -.05, 1.0), ("digital-power-down", 28, "बंद", 0, .6), ("creak2", 28, "तार", 0, .6), ("diesel", 28, "एक मीटर", -.1, .7, 0, 1.6), ("airbrake", 28, "रुको।", 0, .9), ("diesel", 28, "एक मीटर", _d(28, "एक मीटर", 2) - .1, .7, 0, 1.6), ("airbrake", 28, "रुको।", _d(28, "रुको।", 2), .9),
           ("weld", 29, None, .2, .25, 0, .8), ("creak1", 29, "पेड़", 0, .6), ("clothflap", 29, "पेड़", .2, .5), ("airbrake", 29, "और फिर", .1, .8), (BL, 29, "एक हाथ", 0, .7), ("hammer_02", 30, "तोड़ी", -.1, 1.0), ("impact-heavy-hard", 30, "तोड़ी", 0, .9), ("diesel", 30, "Truck", -.1, .7, 0, 2), ("Good Thunk 1", 30, "वापस", 0, .6), ("Good Thunk 1", 30, "वापस", .5, .6), ("Good Thunk 1", 30, "एक-एक", 0, .7), ("Good Thunk 1", 30, "ईंट।", 0, .8), ("cricket", 31, None, 0, .3, 0, 6), ("time-clock-fast", 31, None, 0, .5, 0, 1.5), ("notification-failure-low", 31, "साढ़े", 0, .7), ("crow", 32, None, _e(32) + .05, .7),
           ("data-countup-medium", 33, "कोई", 0, .5), (BL, 33, "70", 0, .7), ("boom-hit-strong", 33, "350", 0, .9), ("wind", 34, None, 0, .4, 0, 5), ("diesel", 34, None, 0, .6, 0, 5), ("bass-rumble-long", 34, "150", -.1, .9), ("boom-hit-strong", 34, "150", 0, .9), ("metal_slam_01", 35, "लोहे", 0, .9), ("metal_hit_02", 35, "गर्डर", .2, .8), ("metal_hit_05", 35, "लगाए", 0, .7), ("diesel", 35, "और फिर", 0, .6, 0, 7), ("heartbeat", 35, "और फिर", .3, .6), ("ting", 35, "चींटी", .2, .6), ("swish-soft", 35, "आगे", 0, .6),
           (BL, 36, None, .05, .6), ("data-number-land", 36, "दो", 0, .6), ("groan", 36, "पुल", -.2, 1.1), ("crack", 36, "चरमराया...", .1, .7), ("shimmer-medium-sparkle", 36, "टूटा", 0, .9), ("celebration-applause-small", 36, "नहीं।", 0, .5, 0, 1.8), ("diesel", 37, None, 0, .7, 0, 6), ("horn2", 37, "खुला", -.55, .5), ("carpass", 37, "सड़क", 0, .5), ("birdsong", 37, "मौसम", 0, .4, 0, 3), *((BL, 37, "गोलू", .05 + .24 * i, .55) for i in range(5)), ("celebration-popper", 38, "जन्मदिन", 0, .7), ("shimmer-medium-sparkle", 38, "जन्मदिन", 0, .5), ("creak1", 39, None, .2, .3), ("shimmer-long-bright", 39, "मुस्कुराया।", -.2, 1.0)):
    fx(*a_)
for a_ in (("digital-power-down", 40, None, -.5, .8), ("bass-sub-drop-long", 40, None, 0, .9), ("radionoise", 41, None, -.3, .5, 0, 2.4), ("radionoise", 41, "आवाज़", .4, .2, 0, 2.6), ("cinematic-slam-big", 41, "सब", 0, .8), ("wind", 42, None, 0, .7, 0, 9), ("shutterup", 42, "ढाबे", 0, .6), ("airbrake", 42, "खड़ी", 0, .7), ("time-clock-fast", 43, None, 0, .6, 0, 3.6), (BL, 43, "एक हफ़्ता।", 0, .7), (BL, 43, "एक महीना।", 0, .8), ("bass-sub-drop-medium", 43, "एक महीना।", .2, .6), ("cricket", 44, None, 0, .6, 0, 6), ("firebed", 44, None, 0, .25, 0, 5),
           ("cricket", 45, None, 0, .4, 0, 3.5), ("notification-failure-low", 45, "ख़त्म", 0, .5), ("shutterup", 45, "आधा", -.15, 1.0), ("shimmer-medium-soft", 45, "आधा", .4, .7), ("Ceramic Bowl 1", 46, "दाल", 0, .6), ("Ceramic Bowl 3", 46, "रोटी", 0, .6), (BL, 46, "तो", 0, .5), ("Ceramic Bowl 1", 47, None, .3, .5), ("Ceramic Bowl 3", 47, "सबको", 0, .5), ("money-coin-drop", 47, "पैसा...", 0, .6), ("shimmer-long-soft", 47, "नहीं", 0, .9), ("notification-attention-soft", 48, None, -.3, .5), ("cricket", 48, None, 0, .4, 0, 4), ("shimmer-medium-soft", 48, "मुनिया", 0, .7), ("birdsong", 49, None, 0, .3, 0, 5),
           ("heartbeat", 50, "और उसकी", 0, .7), ("ting", 50, "काँच", 0, .9), ("bass-sub-drop-medium", 50, "काँच", .1, .7), ("Good Thunk 1", 51, "इजाज़त", 0, .8), ("shimmer-medium-sparkle", 51, "मिली।", 0, .6), ("bass-sub-drop-medium", 51, "रात", 0, .7), ("cricket", 52, None, 0, .7, 0, 8), ("diesel", 52, "सोते", 0, .5, 0, 7), ("mechanical-shutter-light", 52, "Torch", 0, .7), *_s(52, "सोते", 12, .36, .35), ("cricket", 53, None, 0, .5, 0, 7), ("diesel", 53, None, 0, .45, 0, 7), ("airbrake", 53, "हाथ", 0, .6), *_s(53, None, 5, .3, .4), ("cricket", 54, None, 0, .4, 0, 3),
           ("props-page-turn", 55, None, .1, .8), ("cinematic-drum-big", 55, "8", 0, .9), ("cricket", 56, None, 0, .35, 0, 7), ("lit", 56, "एक मोमबत्ती।", -.2, .5), ("bass-sub-drop-long", 56, "एक ख़ाली", 0, .7), ("cricket", 57, None, 0, .5, 0, 7), ("wind", 57, None, 0, .4, 0, 7), ("cricket", 58, None, 0, .35, 0, 6), ("cricket", 59, None, 0, .35, 0, 3), ("exhale", 60, None, -.6, .5), ("cinematic-drum-big", 60, "उस", 0, .7),
           ("wind", 61, None, 0, .7, 0, 6), ("diesel", 61, None, 0, .5, 0, 6), ("cinematic-drum-big", 61, "पुल...", 0, .9), ("loop_water_01", 62, None, 0, .6, 0, 4), ("bass-rumble-long", 62, "150", -.1, .9), ("boom-hit-strong", 62, "150", 0, .9), ("carpass", 63, None, -.3, .5), ("brake", 63, "रुकी।", -.3, .6), ("doorClose_1", 63, "उतरे...", -.1, .7), (BL, 63, "engineer।", 0, .6), ("wind", 64, None, 0, .3, 0, 8), ("loop_water_01", 65, None, 0, .5, 0, 5), *_s(65, None, 5, .34, .5), ("cinematic-drum-big", 65, "पुल", 0, .7),
           ("diesel", 66, None, 0, .7, 0, 9), ("heartbeat", 66, None, .2, .9), ("cinematic-drum-big", 66, "एक", 0, .6), ("cinematic-drum-big", 66, "दस", 0, .7), ("cinematic-drum-big", 66, "पचास।", 0, .8), ("groan", 66, "पचास।", 0, .5), ("boom-hit-strong", 66, "74।", 0, 1.0), ("wind", 67, None, 0, .3, 0, 3), ("shimmer-long-soft", 67, "और शीशे", 0, .8), ("celebration-applause-big", 68, None, 0, .6, 0, 4), ("celebration-popper", 68, None, .05, .8), ("horn2", 68, None, _e(68) + .02, .6)):
    fx(*a_)
for a_ in (("diesel", 69, None, -.3, .6, 0, 5), ("data-countup-medium", 69, "पूरे", 0, .7), ("boom-hit-strong", 69, "377", .4, .8), ("airbrake", 69, "गेट", 0, 1.0), *((BL, 70, w, 0, .7) for w in ("आगे।", "पीछे।", "ऊपर।", "नीचे।")), ("cinematic-slam-big", 70, "और एक", 0, .9), ("shimmer-medium-sparkle", 70, "खरोंच", 0, .8), ("spring_03", 72, "ज़मीन", 0, .8), ("whoosh-slow-medium", 72, "एक बहुत", -.1, .7), ("clothflap", 72, "एक बहुत", .1, 1.0), ("boom-hit-strong", 72, "pressure", 0, .9), ("cooker", 72, None, _e(72) - .05, .8, 0, 1.75), ("firebed", 73, "गर्मी", 0, .5, 0, 3), ("steam", 73, "दबाव", 0, .6), (BL, 73, "rocket", 0, .6), ("cinematic-slam-big", 73, "autoclave।", 0, .8),
           ("notification-success-warm", 74, "सही", 0, .9), ("celebration-applause-small", 74, "सही", 0, .6, 0, 2), ("spring_03", 75, "कछुआ...", 0, .6), ("celebration-applause-big", 75, "जीत", 0, .6, 0, 2.5), ("data-countup-medium", 76, None, .1, .6), (BL, 76, "377", .2, .7), ("whoosh-fast-medium", 76, "लौटने", 0, .7), ("notification-success-clear", 76, "छह।", 0, .8), ("birdsong", 77, None, -.4, .5, 0, 8), ("creak1", 77, "दरवाज़े", -.3, .6), ("shimmer-medium-soft", 77, "मुनिया।", 0, .6), ("bass-sub-drop-long", 78, "पहचानती", 0, .8), ("foley-fabric-slide", 79, "घुटनों", 0, .6), ("wood_hit_03", 79, "ज़मीन", .15, .3),
           ("foley-fabric-slide", 80, "उठी।", -.1, .5), ("spring_03", 80, "लड़खड़ाई।", 0, .3), *(("footstep_concrete_001", 80, w, .1, .5) for _, w in STEP5), ("shimmer-long-bright", 81, None, 0, .9), ("foley-fabric-slide", 81, "उसकी", 0, .8), ("squeak", 82, "बिलकुल", -.1, .8), ("shimmer-medium-sparkle", 82, "सही", 0, .8), ("birdsong", 83, None, 0, .4, 0, 8), *(("squeak", 83, "और इससे", .628 * i, .36) for i in range(int((VO.span[83][1] + 1.0 - T(83, "और इससे")) / .628))),
           ("cinematic-drum-big", 84, None, 0, .8), (BL, 84, "महाराष्ट्र", 0, .6), (BL, 84, "तिरुवनंतपुरम", 0, .6), ("shimmer-medium-soft", 84, "July 2020", 0, .6), ("data-number-land", 85, None, .05, .6), (BL, 85, "चार", 0, .6), (BL, 85, "तार", 0, .6), (BL, 85, "lockdown", 0, .6), (BL, 86, "5", 0, .6), (BL, 86, "कहीं 6", 0, .6), ("shimmer-medium-soft", 86, "हौसला", 0, .8), (BL, 87, "रघु,", 0, .6), (BL, 87, "मुनिया,", 0, .6), (BL, 87, "ढाबे", 0, .6), ("squeak", 87, "नन्हा", 0, .6), ("cinematic-slam-big", 87, "कल्पना", 0, .8), (BL, 88, "एक साल", 0, .7), (BL, 88, "हाँ", 0, .7), (BL, 88, "ना।", 0, .7), (BL, 88, "Comment", 0, .7),
           ("diesel", 89, None, 0, .5, 0, 8), ("birdsong", 89, None, 0, .4, 0, 8), ("shimmer-long-bright", 89, "सलामत", 0, .9), ("horn2", 89, None, _e(89) + .1, .5)):
    fx(*a_)


def mix_film(out):
    m = score.Score(END + 1); E_ = lambda n: VO.span[n][1]
    m.folk(.05, T(1, "74") - .2, .22, 1.1); m.hit(T(1, "74"), 1.2); m.playful(T(2), T(2, "पूरा एक") - .15, .26); m.hit(T(2, "साल!"), 1.4); m.chase(T(3), T(4) - .3, .24, .7); m.playful(T(4), T(5) - .3, .28); m.tender(T(5), T(5, "और इस") - .1, 1.0, .84); m.mystery(T(5, "और इस"), E_(5) + .3); m.hit(E_(5) + .62, 1.4); m.bright(E_(5) + 1.0, T(6) - .3, 1.4, .21)
    m.folk(T(6), T(7) - .2, .25, .9); m.playful(T(7), T(8) - .3, .21); m.mystery(T(8) - .1, T(8, "एक भी") - .1); m.hit(T(8, "एक भी"), 1.0); m.mystery(T(9) - .1, T(9, "एक मशीन।") - .1); m.hit(T(9, "एक मशीन।"), 1.4); m.sneak(T(9, "70"), T(10) - .3, .34); m.bright(T(10) - .1, T(11) - .4, 1.0, .26); m.sneak(T(11), T(11, "5") - .1, .36); m.mute(T(11, "5") - .1, T(12) - .2); m.playful(T(12) - .1, T(13) - .4, .24); m.mystery(T(13) - .2, T(14) - .4); m.mute(T(14) - .3, E_(14) + .1); m.hit(E_(14) + .15, 1.2)
    m.tender(T(15) - .3, T(16) - .4, 1.0, .86); m.folk(T(16) - .1, T(16, "और एक") - .1, .27, .8); m.tender(T(16, "और एक"), T(18, "वादा।") - .2, .9, .80); m.mute(T(18, "वादा।") - .15, T(18, "वादा।")); m.hit(T(18, "वादा।"), .9); m.tender(T(19) - .2, T(20) - .4, 1.0, .90); m.bright(T(20) - .1, T(21) - .6, .9, .27)
    m.folk(T(21) - .5, T(22) - .2, .23, 1.2); m.playful(T(22), E_(22) + .1, .22); m.mute(E_(22) + .15, T(24) - .4); m.folk(T(24) - .2, T(24, "और एक") - .1, .22, 1.1); m.sneak(T(24, "और एक"), T(24, "इतना") - .1, .30); m.folk(T(25) - .1, T(25, "पर दादी") - .1, .19, 1.2); m.mystery(T(25, "पर दादी"), T(26) - .4); m.mute(T(26) - .3, T(26)); m.hit(T(26) + .1, 1.3); m.chase(T(26) + .4, T(27) - .1, .26, .6); m.hit(T(27), 1.0); m.chase(T(27, "पहले"), T(28) - .2, .24, .7)
    m.sneak(T(28, "लंबे") - .1, T(29) - .3, .48); m.sneak(T(29), T(29, "और फिर") - .1, .32); m.hit(T(29, "और फिर"), 1.0); m.mystery(T(29, "और फिर") + .3, T(30) - .3); m.hit(T(30, "तोड़ी"), 1.0); m.folk(T(30, "Truck"), T(30, "और फिर") - .1, .22, .9); m.playful(T(30, "और फिर"), T(31) - .4, .32); m.sneak(T(31), T(31, "साढ़े") - .15, .40); m.mute(T(31, "साढ़े") - .1, E_(31) + .2); m.playful(T(32) - .1, E_(32), .24); m.sneak(T(33), T(33, "350") - .1, .28); m.hit(T(33, "350"), 1.4)
    m.mystery(T(34) - .4, T(34, "150") - .1); m.hit(T(34, "150"), 1.4); m.chase(T(35) - .1, T(35, "और फिर") - .1, .26, .7); m.mystery(T(35, "और फिर"), T(36) - .2); m.chase(T(36), T(36, "पुल") - .25, .20, .9); m.mute(T(36, "पुल") - .2, T(36, "पर टूटा") - .1); m.bright(T(36, "पर टूटा"), T(37) - .4, 1.1, .24); m.bright(T(37) - .2, T(39) - .4, 1.3, .20); m.tender(T(39) - .3, E_(39) + .5, 1.0, .84)
    m.mystery(T(41) - .2, T(41, "सब") - .1); m.hit(T(41, "सब"), 1.3); m.sad(T(42) - .3, T(43) - .4); m.sad(T(43) - .2, T(44) - .3); m.sneak(T(44), T(45) - .3, .52); m.mystery(T(45), T(45, "और तब,") - .1); m.tender(T(45, "आधा") - .2, T(46) - .1, .9, .88); m.folk(T(46), T(47) - .3, .30, .8); m.tender(T(47) - .1, T(48) - .4, 1.0, .80); m.tender(T(48) - .1, T(50, "और उसकी") - .2, .9, .84); m.mute(T(50, "और उसकी") - .1, T(50, "काँच") + .3); m.sad(T(50, "काँच") + .3, T(51) - .5)
    m.bright(T(51) - .2, T(51, "पर एक") - .1, .9, .25); m.mystery(T(51, "पर एक"), T(52) - .4); m.sneak(T(52) - .2, T(53) - .3, .46); m.tender(T(53) - .1, T(54) - .3, .8, .90); m.hit(T(55, "8"), 1.0); m.sad(T(55) - .3, T(56) - .3); m.tender(T(56) - .1, T(56, "और दरवाज़े") - .2, .8, .92); m.sad(T(56, "और दरवाज़े"), T(57) - .4); m.sad(T(57) - .2, T(58) - .4); m.tender(T(58) - .2, T(59) - .4, .7, 1.0); m.tender(T(60) - .1, T(60, "उस") - .1, .8, .9); m.hit(T(60, "उस"), 1.1); m.chase(T(60, "उस") + .2, T(61) - .5, .28, .6)
    m.mystery(T(61) - .2, T(62) - .3); m.hit(T(61, "पुल..."), 1.0); m.mystery(T(62) - .1, T(62, "150") - .1); m.hit(T(62, "150"), 1.4); m.sneak(T(63), T(63, "और उसमें") - .1, .34); m.tender(T(63, "और उसमें"), T(65) - .4, .9, .86); m.mystery(T(65) - .2, T(65, "पुल") - .1); m.hit(T(65, "पुल"), 1.1); m.tender(T(65, "पुल") + .3, T(66) - .4, 1.0, .84); m.chase(T(66) - .3, T(66, "74।") - .1, .24, .9); m.hit(T(66, "74।"), 1.5); m.mute(T(66, "74।") + .8, T(67, "और शीशे") - .1); m.tender(T(67, "और शीशे"), T(68) - .3, .8, .92); m.hit(T(68), 1.6); m.bright(T(68) + .05, T(69) - .5, 1.5, .18)
    m.bright(T(69) - .3, T(70) - .4, 1.3, .22); m.sneak(T(70) - .1, T(70, "और एक") - .2, .24); m.hit(T(70, "और एक"), 1.4); m.bright(T(70, "और एक") + .2, T(71) - .2, 1.0, .24); m.mystery(T(71) - .1, T(72) - .3); m.playful(T(72) - .1, T(72, "ये था") - .1, .20); m.mystery(T(72, "ये था"), T(72, "pressure") - .2); m.mute(T(72, "pressure") - .15, T(72, "pressure") - .02); m.hit(T(72, "pressure"), 1.7); m.sneak(T(73), T(73, "autoclave।") - .1, .28); m.hit(T(73, "autoclave।"), 1.0); m.folk(T(74) - .2, T(75) - .2, .20, 1.2); m.mute(T(75) - .2, T(75, "जीत") - .05); m.bright(T(75, "जीत"), T(76) - .3, 1.4, .19); m.bright(T(76) - .2, T(77) - .9, 1.0, .21)
    m.tender(T(77) - .5, T(78) - .4, .9, .92); m.mute(T(78) - .4, T(78, "पहचानती") + .6); m.sad(T(78, "पहचानती") + .7, T(79) - .4); m.tender(T(79) - .3, T(80) - .6, .7, 1.0); m.mute(T(80) - .5, T(80, "एक क़दम।") - .1)
    for (_, w), n in zip(STEP5, (72, 74, 76, 79, 84)):          # one higher note for every step
        m.play("music_box", n, T(80, w), .85); m.play("music_box", n + 12, T(80, w), .30); m.play("acoustic_grand_piano", n - 12, T(80, w), .55)
    m.tender(T(80, "पाँच।") + .45, T(82) - .5, 1.3, .80); m.bright(T(82, "बिलकुल"), T(83) - .5, 1.0, .26); m.tender(T(83) - .4, E_(83) + 1.2, 1.2, .84)
    m.mystery(T(84) - .4, T(85) - .3); m.sneak(T(85), T(86) - .3, .34); m.folk(T(86) - .1, T(87) - .4, .27, .8); m.playful(T(87), T(87, "कल्पना") - .1, .28); m.hit(T(87, "कल्पना"), .9); m.folk(T(88) - .2, T(89) - .5, .25, .9); m.tender(T(89) - .3, E_(89) + .4, 1.1, .86); m.folk(E_(89) + .6, END - .6, .21, 1.2)
    sound_mix(out, VO.y, FX, np.tanh(2.6 * m.done()) * .60, END, .52, 2.6)
