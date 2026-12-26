# Chapters 8 to 11 of the note story: the last night of the eatery, five hundred times twenty, one note is left; then what is real. Runs inside note_full.py.
LOWL = (.10, .10, .22, .20)


def dho(c, t, u, d, f=None, z=(1.04, 1.12), cx=960, cy=560, blur=0, k=1.0, lamp=.55):
    """The eatery twenty-eight years later, with one weak bulb."""
    pl(c, "dhaba_old", t, u, d, lambda: (light(c, GLOW, 880, 100, 5.5, lamp), light(c, GLOW, 880, 520, 13, .42 * lamp), f() if f else None), z, cx, cy, blur, k)


def motes(c, t, n=26, a=.5):
    for i in range(n):
        x = (i * 173 + 40 * math.sin(t * .4 + i)) % 1920; y = (i * 97 - t * 9 * (1 + i % 3)) % 1000; c.arc(x, y, 2 + (i % 3), 0, 7); c.set_source_rgba(1, .92, .72, a * (.4 + .6 * abs(math.sin(t * .8 + i)))); c.fill()


# ---------- 8. the last night
@shot(65)
def h65(c, t, u, d):
    m = [T(65, "वही") - .1, TN(65, "वही", 2) - .1, TN(65, "वही...", 1) - .1]; q = ez(u, 0, 2.4)
    pl(c, "dhaba_out", t, u, d, lambda: (dusky(c, .42, (.02, .03, .12)), fog(c, t, .24, 820), sedan(c, mix(-500, 560, q), 990, 1.30, t, 1 - q, lamp=1, col=(.04, .06, .22, .10)), fog(c, t + 30, .22, 1010)), (1.04, 1.30), mix(860, 1010, u / d), 560); cap_card(c, "28 साल बाद", u, 2.6, 960, 150, 140)
    for i, (s, x, y) in enumerate((("वही सड़क", 1480, 900), ("वही पेड़", 420, 300), ("वही ढाबा", 1360, 260))):
        chip(c, s, x, y, pop(t, m[i]), (.10, .08, .07), 100, "#ffffff", (-3, 3, 2)[i])


@shot(66)
def h66(c, t, u, d):                                            # the last time he scrubs it
    dho(c, t, u, d, lambda: (tint(c, lambda: fig(c, K_SCRUB, 960, 1015, 1.85, t, 0, rot=1.2 * math.sin(t * 5), sway=.2), LOWL), motes(c, t)), (1.05, 1.28), 940, 630, 0, 1.12)


@shot(67)
def h67(c, t, u, d):
    a = T(67, "कल") - .1
    dho(c, t, u, d, lambda: (man(c, BAD, 1660, 1250, 1.38, t, "worry", Q.rest(t), col=LOWL, flip=True, look=(.6, 0)), man(c, KAO, 510, 1250, 1.46, t, "sad", Q.rest_n(t), Q.give_f(t, lv(t), -4), say=67, col=LOWL, look=(.6, 0) if t < a else (.2, .5), lid=.2)), (1.06, 1.14), 960, 570, 4, 1.05)


@shot(68)
def h68(c, t, u, d):                                            # you gave me back a note that had fallen
    a = T(68, "बीस") - .1
    dho(c, t, u, d, lambda: (man(c, KAO, 1580, 1250, 1.38, t, "doubt", Q.rest(t), col=LOWL, flip=True, look=(.6, 0)), man(c, BAD, 540, 1250, 1.46, t, "warm", Q.chest_n(BAD, t), Q.give_f(t, lv(t), -6), say=68, col=LOWL, look=(.6, 0), tears=1 if t > a else 0)), (1.06, 1.16), 960, 570, 4, 1.05); k = pop(t, a); n20(c, 1060, 260, 1.35 * k, -5 + 2 * math.sin(t * 2), glow=.6 * min(1, k))


@shot(69)
def h69(c, t, u, d):
    a = T(69, "बहुत") - .1; dho(c, t, u, d, lambda: man(c, KAO, 860, 1420, 2.02, t, "doubt", Q.rest(t), col=LOWL, look=(.45, 0), lid=.30 if t < a else .12, wide=1.0 if t < a else 1.12), (1.14, 1.36), 930, 540, 8, 1.0)


@shot(70)
def h70(c, t, u, d):                                            # many people's notes fell here
    a = T(70, "यहाँ") - .1
    dho(c, t, u, d, lambda: man(c, KAO, 760, 1290, 1.66, t, "warm", Q.rest_n(t), Q.give_f(t, lv(t) * .6) if t > a else Q.rest_f(t), say=70, col=LOWL, look=(.5, .1), smile=.8, lid=.22), (1.10, 1.24), 930, 555, 6, 1.05)


@shot(71)
def h71(c, t, u, d):                                            # he had not been the only one
    a, b = T(71, "यानी") - .1, T(71, "हर भूखे") - .15
    if t < a:
        dho(c, t, u, 3, lambda: man(c, BAD, 820, 1300, 1.70, t, "cry", Q.rest_n(t), Q.rest_f(t), col=LOWL, look=(.4, .1), tears=2), (1.12, 1.24), 920, 550, 7, 1.0)
    else:
        w = t - a
        def go():
            for i, (s, x, y, k, f_) in enumerate(((G_FEAR, 330, 940, .92, False), (NEWBOY, 640, 930, .90, False), (OLDMAN, 900, 930, .88, False), (MA_KID, 1500, 940, .92, False), (QUEUE[4], 1760, 935, .90, True))):
                q = ez(t, a + .28 * i, a + .28 * i + .7)
                if q > 0:
                    c.push_group(); tint(c, lambda: fig(c, s, x, y, k * 1.25, t, i, f_, sway=.4), (.60, .36, .12, .30)); c.pop_group_to_source(); c.paint_with_alpha(.90 * q)
            q = ez(t, b - .3, b + .5)
            if q > 0:
                c.push_group(); tint(c, lambda: fig(c, K_BEND, 1190, 1020, 1.55, t, 0, sway=.3), (.60, .36, .12, .22)); c.pop_group_to_source(); c.paint_with_alpha(q)
            for i in range(9):
                k = pop(t, b + .10 * i); c.save(); c.translate(230 + 190 * i + 30 * math.sin(i * 2), 1000 + 34 * math.sin(i * 1.7)); c.scale(1, .45); n20(c, 0, 0, .34 * k, -20 + 13 * i, glow=.5 * min(1, k)); c.restore()
        pl(c, "dhaba", t, w, 5, go, (1.03, 1.14), 960, 600, 0, .95); old_(c, lambda: None, .10) if False else None; dusky(c, .08, (.5, .3, .05))


# ---------- 9. five hundred times
@shot(72)
def h72(c, t, u, d):
    a, b = T(72, "दस") - .1, T(72, "बीस") - .1; y = 800; q = ez(t, T(72, "लिफ़ाफ़ा") - .5, T(72, "लिफ़ाफ़ा")); dho(c, t, u, d, None, (1.5, 1.6), 860, 640, 9, .95); c.rectangle(-10, y, 1940, 400); g = cairo.LinearGradient(0, y, 0, 1080); g.add_color_stop_rgb(0, .46, .31, .19); g.add_color_stop_rgb(1, .28, .18, .11); c.set_source(g); c.fill(); c.rectangle(-10, y, 1940, 12); c.set_source_rgb(*INK[:3]); c.fill()
    light(c, GLOW, 620, 640, 7, .5); thing(c, ENV_, 620, mix(200, 720, q), 1.55, mix(-30, -4, q), alpha=min(1, q * 3))
    if t > a:
        for i in range(5):
            k = pop(t, a + .08 * i); n20(c, 600 + 26 * i, 400 - 34 * i, 1.25 * k, -16 + 9 * i, "₹500", (.80, .84, .66))
    tt(c, "₹10,000", 230, 1360, 260, pop(t, a), 2, "#ffe27a", "#7a1010"); k = pop(t, b); n20(c, 1140, 560, .9 * k, -5); tt(c, "× 500", 170, 1500, 560, pop(t, T(72, "500") - .1), 0, "#ffffff", NOTEXT)


@shot(73)
def h73(c, t, u, d):
    dho(c, t, u, d, lambda: man(c, KAO, 760, 1290, 1.64, t, "cry", Q.chest_n(KAO, t), Q.rest_f(t), say=73, col=LOWL, look=(.45, .3), tears=1), (1.10, 1.22), 930, 555, 6, 1.0)


@shot(74)
def h74(c, t, u, d):
    dho(c, t, u, d, lambda: man(c, BAD, 760, 1290, 1.62, t, "warm", Q.rest_n(t), Q.give_f(t, lv(t) * .6), say=74, col=LOWL, look=(.5, .1), smile=1, tears=2, lid=.12), (1.10, 1.22), 930, 555, 6, 1.0)


@shot(75)
def h75(c, t, u, d):                                            # ten thousand less nine thousand nine hundred and eighty
    a, b = T(75, "9,980") - .1, T(75, "और हाथ") - .1
    dho(c, t, u, d, None, (1.2, 1.3), 900, 600, 9, .75); slate(c, 700, 500, 1.02 * pop(u, .02), t, (("गोलू के", "₹10,000", T(75) + .5, "#ffe27a"), ("नीलामी वालों के", "₹9,980", a, "#ff9d7a"), ("बचा", "₹20", b, "#8af0a8")), "काका का हिसाब", 125)
    k = pop(t, T(75, "बीस") - .1); n20(c, 1620, 500, 1.35 * k, -7 + 2 * math.sin(t * 2), glow=.9 * min(1, k))


@shot(76)
def h76(c, t, u, d):                                            # he bends down as he did then
    a, b = T(76, "और झुके...") - .1, T(76, "ठीक") - .1
    if t < a:
        dho(c, t, u, 2.4, lambda: man(c, KAO, 820, 1300, 1.70, t, "warm", Q.rest(t), col=LOWL, look=(.5, .1), smile=1, lid=.25), (1.12, 1.20), 920, 550, 7, 1.05)
    else:
        w = t - a; q = ez(t, b, b + .8)
        dho(c, t, w, 6, lambda: (light(c, GLOW, 1120, 990, 3.4 * ez(t, a + .3, a + .8), .85), tint(c, lambda: fig(c, KO_BEND, mix(1200, 1420, q), 1020, 1.72, t, 0, sway=.3), LOWL)), (1.08, 1.08), mix(1100, 960, q), 640, 0, 1.1)
        if q > 0:                                               # the same movement, twenty-eight years apart
            c.save(); c.rectangle(-10, -10, 970 * q, 1100); c.clip(); pl(c, "dhaba", t, w, 6, lambda: (light(c, GLOW, 420, 990, 3.4, .85), tint(c, lambda: fig(c, K_BEND, 700, 1020, 1.72, t, 0, sway=.3), (.60, .36, .12, .22))), (1.08, 1.08), 600, 640); c.set_source_rgba(.55, .32, .08, .16); c.paint(); c.restore(); c.rectangle(970 * q - 14, -10, 10, 1100); c.set_source_rgb(1, .95, .8); c.fill(); chip(c, "28 साल पहले", 470, 160, pop(t, b + .5), (.45, .26, .08), 110, "#ffffff", -3); chip(c, "आज", 1450, 160, pop(t, b + .7), (.14, .18, .40), 110, "#ffffff", 3)


@shot(77)
def h77(c, t, u, d):                                            # the same sentence
    dho(c, t, u, d, lambda: man(c, KAO, 700, 1280, 1.66, t, "warm", Q.rest_n(t), Q.hold_f(t, 1190, 60, lambda s: n20(s, 110, -40, .92, -6)), say=77, col=LOWL, look=(.5, .15), lid=.24, smile=1, tears=1), (1.10, 1.28), 940, 555, 6, 1.1); light(c, GLOW, 1300, 500, 8, .30)


@shot(78)
def h78(c, t, u, d):
    a = T(78, "और फिर") - .1; dho(c, t, u, d, lambda: (light(c, GLOW, 960, 640, 11, .5), hearts(c, t, 960, 560, 12, 520, 460, 1.4), tint(c, lambda: fig(c, B_HUG, 960, 1190, 1.98, t, 0, rot=(1.6 if t < a else .5) * math.sin(t * (9 if t < a else 2)), sway=.4), LOWL)), (1.06, 1.24), 960, 600, 3, 1.1)


# ---------- 10. the gift goes on
@shot(79)
def i79(c, t, u, d):
    a = T(79, "पर कहानी") - .1; q = ez(t, T(79) - .2, T(79) + .5)
    pl(c, "dhaba_out", t, u, d, lambda: (dusky(c, .42 * (1 - q), (.02, .03, .12)), light(c, GLOW, 1080, 620, 12 * q, .6), fog(c, t, .16, 840), fig(c, NBOARD, 1600, 980, 1.40, 0, 0, sway=0), word(c, txt("नीलामी", 120, "#fff4d8", "#2a1408", 8), 1600, 606), cross_(c, 1600, 606, 150, ez(t, T(79, "बच") - .1, T(79, "बच") + .3), 26)), (1.04, 1.16), 1080, 570, 0, 1.05); confetti(c, t - T(79, "बच"), 80) if t > T(79, "बच") else None
    tt(c, "ढाबा बच गया!", 170, 960, 170, pop(t, T(79, "बच") - .1) * (1 - ez(t, a, a + .2)), -2, "#ffe27a", "#7a1010")


@shot(80)
def i80(c, t, u, d):                                            # every note carries his name
    a = T(80, "उन पर") - .1; sky(c, (.16, .11, .09), (.32, .22, .16)); light(c, GLOW, 960, 560, 12, .4); m = [a + .15 + .62 * i for i in range(4)]; n = sum(1 for q in m if t > q)
    for i in range(3):
        n20(c, 960 + 46 * (i - 1), 640 + 30 * (i - 1), 3.1, -7 + 5 * i, "₹100", (.72, .80, .90))
    if n:
        w = t - m[n - 1]; k = 1 + .35 * max(0, 1 - w / .18); c.save(); c.translate(1322, 610); c.rotate(-.18); c.scale(.86 * k, .86 * k); c.arc(0, 0, 150, 0, 7); c.set_source_rgba(.80, .10, .08, .92); c.set_line_width(12); c.stroke(); c.arc(0, 0, 126, 0, 7); c.set_line_width(5); c.stroke(); word(c, txt("काका", 108, "#b01510", "#ffffff", 0), 0, 0); c.restore()
    v = min([abs(t - q) for q in m] + [9]); y = 250 + 250 * max(0, 1 - v / .22); thing(c, STAMPER, 1322, y - 40, 1.7, 4 * math.sin(t * 3)) if t > a - .5 else None
    shake(c, t, 0) if False else None


@shot(81)
def i81(c, t, u, d):                                            # the old man gives away his savings
    a, b = T(81, "उन्होंने") - .1, T(81, "और ख़ुद") - .1
    if t < b:
        dho(c, t, u, 4, None, (1.4, 1.5), 860, 640, 8, 1.0); k = pop(t, T(81) + .1); light(c, GLOW, 960, 560, 9 * k, .7); thing(c, TINBOX, 960, 560, 2.5 * k, 2 * math.sin(t * 2))
        for i in range(8):
            v = ((t - a) * .8 - i * .12) % 1 if t > a else -1
            if v > 0:
                n20(c, 960 + (220 + 420 * v) * math.cos(i * 2.4), 470 - 360 * math.sin(math.pi * v) + 90 * (i % 3), .55, 60 * v * (1 if i % 2 else -1), ("₹10", "₹20", "₹50")[i % 3], ((.90, .80, .56), PINK, (.80, .72, .90))[i % 3])
        tt(c, "ज़िंदगी भर की बचत", 140, 960, 150, pop(t, T(81, "जमा-पूँजी") - .1), 0, "#ffffff", NOTEXT)
    else:
        w = t - b; x = mix(420, 980, min(1, w / 3.2)); pl(c, "bazaar", t, w, 3, lambda: (tint(c, lambda: fig(c, KO_WALK, x, 1010 - 12 * abs(math.sin(t * 6)), 1.62, t, 0, rot=2 * math.sin(t * 6), sway=0), LAMP), fig(c, OLDWOMAN, 1500, 1005, 1.30, t, 1, True), fig(c, KIDBOY, 1680, 1010, 1.2, t, 2) if False else fig(c, QUEUE[3], 1690, 1005, 1.25, t, 2, True)), (1.05, 1.14), 1000, 600); hearts(c, t, x + 100, 480, 6, 200, 300, 1.2)


@shot(82)
def i82(c, t, u, d):                                            # and again somebody is hungry
    a, b = T(82, "दुबला।") - .1, T(82, "जेब") - .1; q = ez(t, b, b + 1.2)
    pl(c, "dhaba", t, u, d, lambda: (tint(c, lambda: fig(c, LAUGHG[0], 330, 1000, 1.10, t, 3, sway=.3), (.05, .04, .10, .30)), thing(c, TABLE_, 700, 1010 - TABLE_.get_height() / 4 * 1.25, 1.25), thing(c, EPLATE, 700, 1010 - TABLE_.get_height() / 2 * 1.25 - 20, .8), tint(c, lambda: fig(c, NEWBOY, 1100, 1020, 1.65, t, 0, rot=1.6 * math.sin(t * 7) * q, sway=.4), FIRE)), (1.04, 1.24), mix(960, 1050, q), 610, 0, .95)


@shot(83)
def i83(c, t, u, d):                                            # one more hand goes to the floor
    q = ez(u, 0, d); a = T(83, "फ़र्श") - .2
    pl(c, "dhaba", t, u, d, lambda: (tint(c, lambda: fig(c, NEWBOY, 640, 1020, 1.60, t, 0, sway=.4), FIRE), light(c, GLOW, 1010, 985, 3.6 * ez(t, a, a + .6), .95), tint(c, lambda: fig(c, B_BEND, 1300, 1025, 1.80, t, 0, sway=.3), FIRE)), (1.06, 1.60), mix(980, 1090, q), mix(610, 780, q), 0, .92); dark(c, ez(t, VO.span[83][1] + .9, VO.span[83][1] + 1.7))


# ---------- 11. what is real
def america(c, t, u, d, k=.55):
    pl(c, "truck:highway_n", t, u, d, None, (1.04, 1.12), 960, 560, 6, k + .25)


@shot(84)
def k84(c, t, u, d):
    a = T(84, "1971") - .1
    if t < a:
        america(c, t, u, 5); tt(c, "अब सच क्या है?", 210, 960, 420, pop(t, T(84) + .05), -2, "#ffe27a", NOTEXT); chip(c, "America", 960, 720, pop(t, T(84, "America") - .1), BLUE, 130)
    else:
        w = t - a; america(c, t, w, 7, .6); sedan(c, 700, 1000, 1.45, t, 0, col=NITE); fog(c, t, .16, 900); chip(c, "1971", 380, 200, pop(t, a), RED, 170, "#ffffff", -3); chip(c, "8 रातें car में", 1360, 300, pop(t, T(84, "आठ") - .1), (.10, .08, .07), 110, "#ffffff", 2); chip(c, "2 दिन भूखा", 1360, 520, pop(t, T(84, "और दो") - .1), (.10, .08, .07), 110, "#ffffff", -2)
        for i in range(3):
            v = ((t * .45 + i * .33) % 1); tt(c, "z", 90 + 50 * v, 720 + 130 * v, 640 - 260 * v, 1, 10, "#ffffff", "#0c1a38", 1 - v)


@shot(85)
def k85(c, t, u, d):
    a = T(85, "उसे") - .1; pl(c, "dhaba", t, u, d, None, (1.05, 1.12), 960, 560, 8, .55); chip(c, "purse खोने का बहाना ✓" if False else "Purse खोने का बहाना", 960, 200, pop(t, T(85, "purse") - .1), (.10, .08, .07), 100); k = pop(t, a); n20(c, 960, 560, 2.8 * k, -5 + 2 * math.sin(t * 2), "$20", (.72, .84, .66), .8 * min(1, k)); tt(c, "ऐसे ही!", 140, 960, 842, pop(t, T(85, "ऐसे") - .1), 0, "#ffe27a", NOTEXT)


@shot(86)
def k86(c, t, u, d):
    a = T(86, "उसके") - .1; pl(c, "bazaar", t, u, d, lambda: giver(c, 420, 1020, 1.45, t, False, 0, LAMP), (1.04, 1.10), 960, 580, 4, .62); tt(c, "26 साल तक", 200, 1240, 260, pop(t, T(86, "26") - .1), -2, "#ffffff", NOTEXT); tt(c, "≈" if False else "क़रीब 13 लाख dollar", 130, 1240, 560, pop(t, T(86, "क़रीब") - .1), 0, "#ffe27a", NOTEXT); chip(c, "उसका अपना अंदाज़ा", 1240, 760, pop(t, a), BLUE, 76)


@shot(87)
def k87(c, t, u, d):
    pl(c, "bazaar", t, u, d, None, (1.10, 1.04), 960, 580, 7, .42); facts(c, t, 87, (("भीड़ ने पीछा किया", "भीड़"), ("Police वाले के आँसू", "police"), ("28 साल बाद मुलाक़ात", "28"), ("500 गुना रक़म लौटाई", "500"), ("नोटों पर मालिक की मुहर", "और नोटों")), None, 960, 150, 158, 84, 1300); chip(c, "ख़बरों और किताब में दर्ज", 1500, 960, pop(t, T(87, "ये सब") - .1), BLUE, 60)


@shot(88)
def k88(c, t, u, d):
    def go():
        for w, f_ in (("गोलू", lambda k: act(c, GOLU, 360, 985, .54 * k, t, FIRE, **{**MOOD["warm"], **Q.rest(t)})), ("रुपये,", lambda k: n20(c, 760, 760, 1.15 * k, -8)), ("कॉपी,", lambda k: thing(c, REDBOOK, 1090, 780, 1.4 * k, 4)), ("नीलामी,", lambda k: (fig(c, NBOARD, 1520, 985, 1.36 * k, 0, 0, sway=0), word(c, txt("नीलामी", 118, "#fff4d8", "#2a1408", 8), 1520, 985 - 366 * k, k)))):
            k = pop(t, T(88, w) - .05); f_(k) if k > .05 else None
    pl(c, "dhaba", t, u, d, go, (1.03, 1.10), 960, 600, 3, .92); stamp(c, "कल्पना", 960, 200, t - T(88, "कल्पना") + .05, -6, RED, 190)


@shot(89)
def k89(c, t, u, d):
    pl(c, "bazaar", t, u, d, lambda: man(c, BAD, 420, 1240, 1.42, t, "warm", Q.rest_n(t), Q.give_f(t, .4), col=LAMP, look=(.7, 0), smile=.8), (1.04, 1.12), 960, 575, 5, .92); ask_(c, t, 89, "किसी अनजान ने मदद की?", "कभी", (("हाँ", "हाँ", GREEN), ("ना", "ना।", RED)), size=170)


@shot(90)
def k90(c, t, u, d):                                            # look at the floor
    a = T(90, "तो ज़रा") - .1; q = ez(t, a, a + 2.4); z = mix(1.05, 1.95, q); g = ez(t, a + .4, a + 1.6)
    pl(c, "dhaba", t, 0, 1, lambda: (tint(c, lambda: fig(c, NEWBOY, 620, 1010, 1.55, t, 0, sway=.4), FIRE), light(c, GLOW, 1180, 968, 6 * g, .95), c.save(), c.translate(1180, 972), c.scale(1, .42), n20(c, 0, 0, .50 * ez(t, a - .2, a), -14), c.restore()), (z, z), mix(820, 1140, q), mix(560, 840, q), 0, .92)


@shot(None)
def l99e(c, t, u, d):
    end_card(c, t, u); n20(c, 960, 456, .62 * pop(u, .4), -6 + 3 * math.sin(t), glow=.4)


SHOTS[-1] = (VO.span[90][1] + .8, l99e)
_e = lambda n: VO.span[n][1] - VO.span[n][0]                    # how long a line lasts
BL = "pop-medium-in"
_d = lambda n, w, k: TN(n, w, k) - T(n, w)                      # how much later a word is said again
_s = lambda n, a, k=4, d=.42, g=.45, o=0.0: tuple((f"footstep_concrete_00{1 + i % 3}", n, a, o + d * i, g) for i in range(k))
CARD = "foley-card-slide"

for a_ in (("wind", 1, None, -.4, .5, 0, 8), *_s(1, "एक अनजान", 5, .47, .45), (CARD, 1, "सौ", 0, .7), ("shimmer-medium-soft", 1, "नोट", 0, .5), ("whoosh-slow-medium", 1, "और ग़ायब।", 0, .9), ("bass-sub-drop-medium", 1, "और ग़ायब।", .05, .7), ("wind", 2, None, 0, .4, 0, 4), *_s(2, None, 5, .47, .35), (BL, 2, "नाम।", 0, .6), (BL, 2, "पता।", 0, .6), *(("props-page-turn", 2, "और ऐसा", .28 * i, .6) for i in range(4)), ("cinematic-drum-big", 2, "हर साल...", 0, .6), ("cinematic-drum-big", 2, "हर दिसंबर।", 0, .8),
           ("steam", 3, "धोबी", 0, .5), (CARD, 3, "दुकान", 0, .5), ("props-scissors", 3, "कभी नाई", 0, .7), (CARD, 3, "यहाँ।", 0, .5), ("cricket", 3, "कभी... bus", 0, .4, 0, 3), (CARD, 3, "bench", 0, .5), (BL, 4, "नाम", 0, .5), ("mechanical-shutter-light", 4, "अख़बार", 0, .8), ("cinematic-slam-big", 4, "बताया", 0, .7), ("bass-rumble-medium", 5, None, 0, .5), ("foley-paper-slide", 5, "फ़र्श", 0, .6), ("shimmer-long-bright", 5, "बीस", -.1, .9), ("cinematic-slam-big", 5, None, _e(5) + .62, .8), ("boom-hit-strong", 5, None, _e(5) + .95, .9),
           ("walla", 6, None, -.2, .45, 0, 4), ("whoosh-medium-medium", 6, "देख", 0, .6), ("cinematic-drum-big", 6, "और फिर...", 0, .7), ("boom-hit-strong", 6, "दौड़!", 0, .9), ("wallafast", 6, "दौड़!", -.1, 1.0, 0, 3), *_s(6, "दौड़!", 8, .17, .6), ("wallafast", 7, None, -.1, .6, 0, 3), *_s(7, None, 14, .17, .45), ("wallafast", 8, None, 0, .9, 0, 3), ("metal_sheet_02", 8, "चढ़", 0, .6), ("horn2", 8, "चढ़", .3, .6), ("engine", 8, "वो किसी", -.2, .9, 0, 2.2), ("carpass", 8, "बचा।", -.6, .7), ("doorClose_1", 8, "थाने।", -.2, .7),
           ("spring_03", 10, "बाँटने", .2, .5), (BL, 11, "पागल", 0, .6), *_s(11, "फिर", 6, .42, .5), ("walla", 11, "फिर", 0, .25, 0, 3), ("walla", 12, None, 0, .2, 0, 6), (CARD, 12, "एक बूढ़ी", 0, .6), ("shimmer-medium-soft", 12, "अम्मा", 0, .6), ("bell_01", 12, "रिक्शे", 0, .6), (CARD, 12, "एक माँ", 0, .6), ("Good Thunk 1", 12, "फ़ीस", .3, .8), ("shimmer-long-soft", 12, "बाक़ी", 0, .8), ("cloth1", 13, "रूमाल", 0, .7), ("exhale", 13, "आँखें", .2, .5), ("shimmer-medium-sparkle", 15, "बीस", 0, .7),
           ("props-page-turn", 16, None, .3, .7), ("riser-2s-strong", 16, "चलना", -.2, .7), ("time-clock-fast", 16, "चलना", 0, .9, 0, 3), ("whoosh-slow-medium", 16, "बरसों", 0, .8)):
    fx(*a_)
for a_ in (("cricket", 17, None, 0, .5, 0, 8), ("wind", 17, None, 0, .5, 0, 8), (BL, 17, "गोलू।", 0, .6), ("notification-failure-fall", 17, "छूट", 0, .7), ("bass-sub-drop-medium", 17, "आठ", 0, .5), ("growl", 18, None, .2, 1.0), ("growl", 18, "कुछ", .3, .8), ("wind", 18, None, 0, .4, 0, 4), ("cricket", 19, None, 0, .4, 0, 3), *_s(19, None, 5, .42, .4), ("sizzle", 19, "तवे", -.2, .9, 0, 3.4), ("cloth1", 19, "और जेब", 0, .6), ("notification-failure-low", 19, "कुछ", 0, .6), ("sizzle", 20, None, 0, .4, 0, 4), ("shimmer-long-soft", 20, None, 0, .8), ("whoosh-slow-medium", 20, "चला", -.2, .6),
           (BL, 21, "दो", 0, .7), (BL, 21, "चार!", 0, .8), ("cinematic-drum-big", 21, "छह!", 0, .8), *(("chew", 22, None, .75 * i, .9) for i in range(5)), *(("Ceramic Bowl 1" if i % 2 else "Ceramic Bowl 3", 22, None, .77 * i, .5) for i in range(5)), ("Ceramic Bowl 1", 23, "ख़ाली", 0, .8), ("bass-sub-drop-long", 23, "डर", 0, .8), ("heartbeat", 23, "डर", .2, .8), ("cloth1", 24, "पहले", 0, .7), ("cloth1", 24, "फिर वो", 0, .7), ("cloth1", 24, "फिर वही", 0, .7), ("spring_03", 24, "दोबारा।", 0, .6), ("cinematic-slam-big", 25, None, 0, .4),
           ("clothflap", 26, "और purse", 0, .7), ("clothflap", 26, "और purse", .45, .5), ("cinematic-slam-big", 26, "मुफ़्तखोर!", 0, .8), ("Ceramic Bowl 3", 27, None, .1, .6), ("bass-sub-drop-long", 27, "चुप", 0, .7), ("creak1", 27, "और तभी", 0, .7), ("cinematic-drum-big", 27, "काका।", 0, .9), *(("cinematic-drum-big", 28, None, -.1 + .62 * i, .7) for i in range(3)), *(("footstep_concrete_000", 28, None, -.1 + .62 * i, .9) for i in range(3)), ("heartbeat", 28, "और वो", 0, .9), *_s(28, "और वो", 5, .52, .7), ("heartbeat", 29, None, -.4, 1.0), ("heartbeat", 29, None, 1.0, .9),
           *_s(30, None, 3, .5, .6), ("foley-fabric-slide", 30, "झुके।", 0, .7), ("foley-paper-slide", 30, "कुछ", 0, .9), ("boom-hit-strong", 32, None, 0, .9), ("shimmer-long-bright", 32, None, 0, 1.0), ("exhale", 33, None, .2, .8), ("money-coins-pour", 33, "बिल", 0, .6), (CARD, 33, "बाक़ी", 0, .7), *_s(33, "और भागा!", 9, .16, .6), ("wind", 34, None, 0, .5, 0, 5), *(("footstep_concrete_001", 34, None, o, .5) for o in (0, .34, .72, 1.16, 1.7, 2.4)), ("wind", 35, None, 0, .4, 0, 7), ("cloth1", 35, "उसकी", 0, .5), ("cinematic-slam-big", 35, "गिरा", 0, .6), ("bass-sub-drop-long", 36, "किसका", 0, .8),
           (BL, 37, "चोर", 0, .5), (BL, 37, "भिखारी", 0, .5), ("shimmer-long-soft", 37, "बस", 0, .9), ("cricket", 38, None, 0, .4, 0, 8), ("Pen Writing 3", 38, "काका।", -.1, .9, 0, .8), ("Pen Writing 3", 38, "बीस", -.1, .9, 0, .7), ("Pen Writing 3", 38, "एक दिन", -.1, .9, 0, 1.2)):
    fx(*a_)
for a_ in (("writing-wipe", 39, None, -.1, .8), ("engine", 39, None, .9, .6, 0, 1.2), ("Pen Writing 3", 39, None, 1.9, .6, 0, 1), ("celebration-popper", 39, "अपनी", 0, .8), ("celebration-applause-small", 39, "अपनी", 0, .6, 0, 2), ("money-register", 40, None, 0, .6), ("engine", 40, "नई गाड़ी।", -.3, .6, 0, 1.6), ("horn2", 40, "नई गाड़ी।", .4, .6), ("walla", 40, "और मुँह", 0, .5, 0, 4), ("shimmer-medium-sparkle", 41, "हीरा", 0, .9), (BL, 42, None, 0, .5), (CARD, 42, "काका", 0, .5), ("digital-power-down", 43, "कभी", 0, .8), ("bass-sub-drop-long", 43, "कभी", 0, .8),
           ("bass-rumble-long", 44, None, 0, .6), ("metal_falling_01", 44, "Company", .15, .8), ("metal_falling_02", 44, "Office", .15, .8), *_s(44, "और हीरा", 7, .3, .5), ("cricket", 45, None, 0, .4, 0, 5), ("wind", 45, None, 0, .5, 0, 6), ("creak2", 45, "बंद", 0, .4), ("heartbeat", 45, "और मन", 0, 1.0), ("cloth1", 46, None, .2, .6), ("shimmer-medium-soft", 46, "वहाँ...", 0, .8), ("props-page-turn", 46, "काका।", -.1, .8), *_s(47, None, 6, .4, .5), ("oldphone", 47, "और घर पर...", 0, .8), ("oldphone", 47, "phone", .3, .6), ("mechanical-shutter-light", 48, None, -.3, .7), ("shimmer-long-soft", 48, "बस", 0, .8),
           ("notification-success-clear", 49, "नई नौकरी", 0, .6), ("notification-failure-fall", 49, "दिसंबर", 0, .7), ("notification-success-clear", 49, "अगले", 0, .6), ("notification-failure-fall", 49, "दिसंबर", _d(49, "दिसंबर", 2), .8), (CARD, 50, "आख़िरी", 0, .6), ("wind", 50, None, 0, .4, 0, 3), ("wind", 51, None, 0, .9, 0, 9), ("boil", 51, None, 0, .4, 0, 4), ("Ceramic Bowl 1", 51, "चाय की", 0, .4), ("wind", 52, None, 0, .5, 0, 4), ("Ceramic Bowl 3", 53, None, 0, .5), (CARD, 53, "रखा।", -.1, .8), *_s(53, "और चुपचाप", 5, .42, .5), ("wind", 54, None, 0, .3, 0, 3), ("shimmer-long-bright", 56, "आँसू", 0, .7),
           ("wind", 57, None, 0, .3, 0, 4), ("shimmer-long-bright", 57, "अमीर", 0, 1.0), ("bell_01", 57, "अमीर", 0, .5), ("cinematic-drum-big", 58, "हर दिसंबर...", 0, .6), *((CARD, 58, "हर दिसंबर...", .3 + .62 * i, .7) for i in range(5)), *(("data-number-land", 59, None, .22 * i, .4) for i in range(6)), ("money-coins-pour", 59, "और गोलू...", 0, .7), ("shimmer-long-soft", 59, "सच", 0, .7), (CARD, 60, None, -.1, .8), (CARD, 60, "पचास का हुआ।", -.1, .8), (CARD, 60, "सौ", -.1, .8), ("walla", 60, "कोई", 0, .25, 0, 2.5), ("horn2", 61, "मेरी", 0, .5), *_s(61, None, 6, .17, .5, _e(61) - .3),
           ("props-page-turn", 62, None, -.1, .7), ("cinematic-drum-big", 62, "काका।", 0, .6), *_s(63, None, 5, .4, .5), ("cinematic-slam-big", 63, "टूट", 0, .6), ("carpass", 63, "शहर", 0, .6), *((BL, 63, "और ढाबे", .15 + .25 * i, .5) for i in range(3)), ("foley-paper-slide", 64, None, .1, .8), ("whoosh-medium-medium", 64, "पुराने", -.1, .6), ("gavel", 64, "नीलामी।", 0, .9), ("cinematic-slam-big", 64, "9,980", 0, .8)):
    fx(*a_)
for a_ in (("engine", 65, None, -.3, .7, 0, 2.6), ("brake", 65, None, 1.9, .3), ("cricket", 65, None, 0, .5, 0, 8), (BL, 65, "वही सड़क", 0, .5), (BL, 65, "वही पेड़", 0, .5), ("shimmer-medium-soft", 65, "वही...", 0, .7), *(("writing-wipe", 66, None, .62 * i, .35) for i in range(7)), ("cricket", 67, None, 0, .3, 0, 5), ("shimmer-medium-soft", 68, "बीस", 0, .5), ("time-clock", 69, None, 0, .8, 0, 4), ("shimmer-long-soft", 71, "यानी", 0, .9), *((CARD, 71, "हर भूखे", .10 * i, .4) for i in range(8)), ("foley-paper-slide", 72, "लिफ़ाफ़ा", 0, 1.0), ("money-notes", 72, "दस", 0, .8), ("cinematic-slam-big", 72, "500", 0, .9),
           ("money-notes", 75, None, .2, .8), (BL, 75, "9,980", 0, .7), ("shimmer-medium-sparkle", 75, "बीस", 0, .8), ("foley-fabric-slide", 76, "और झुके...", 0, .7), ("shimmer-long-bright", 76, "ठीक", 0, .7), ("foley-paper-slide", 76, "झुके थे।", 0, .7), ("shimmer-long-bright", 78, None, -.2, .8), ("cinematic-slam-big", 79, "बच", 0, .8), ("celebration-popper", 79, "बच", 0, .7), ("celebration-applause-small", 79, "बच", .1, .6, 0, 2), *(("Good Thunk 1", 80, "उन पर", .03 + .62 * i, .9) for i in range(4)), ("snapbox", 81, None, .1, .7), ("money-coins-pour", 81, "जमा-पूँजी", 0, .7), ("walla", 81, "और ख़ुद", 0, .3, 0, 3), *_s(81, "और ख़ुद", 6, .42, .5),
           ("sizzle", 82, None, 0, .25, 0, 5), ("growl", 82, "भूखा।", 0, .7), ("cloth1", 82, "जेब", 0, .6), ("foley-fabric-slide", 83, None, .1, .6), ("foley-paper-slide", 83, "फ़र्श", 0, .7), ("shimmer-long-bright", 83, "झुका।", 0, 1.0), ("cinematic-drum-big", 84, None, 0, .8), (BL, 84, "America", 0, .6), (BL, 84, "1971", 0, .7), ("cricket", 84, None, 0, .3, 0, 9), ("snore", 84, "आठ", 0, .35), (BL, 84, "और दो", 0, .6), (BL, 85, "purse", 0, .6), ("shimmer-medium-soft", 85, "उसे", 0, .7), (BL, 86, "26", 0, .7), (BL, 86, "क़रीब", 0, .7), *((BL, 87, w, 0, .6) for w in ("भीड़", "police", "28", "500", "और नोटों")),
           *((BL, 88, w, 0, .6) for w in ("गोलू", "रुपये,", "कॉपी,", "नीलामी,")), ("cinematic-slam-big", 88, "कल्पना", 0, .8), *((BL, 89, w, 0, .7) for w in ("कभी", "हाँ", "ना।", "Comment")), ("cloth1", 90, "जेब", 0, .5), ("foley-paper-slide", 90, "तो ज़रा", 0, .6), ("shimmer-long-bright", 90, "शायद", 0, .9)):
    fx(*a_)


def mix_film(out):
    m = score.Score(END + 1); E_ = lambda n: VO.span[n][1]
    m.mystery(.05, T(1, "और ग़ायब।") - .15); m.hit(T(1, "और ग़ायब।"), .9); m.sneak(T(2), T(2, "हर साल...") - .1, .36); m.mystery(T(2, "हर साल..."), T(3) - .3); m.playful(T(3), T(4) - .3, .26); m.sneak(T(4), T(4, "पर किसी") - .1, .32); m.mute(T(4, "पर किसी") - .1, T(4, "बताया") - .1); m.hit(T(4, "बताया"), 1.0); m.mystery(T(5) - .2, T(5, "एक ढाबे") - .1); m.tender(T(5, "एक ढाबे"), E_(5) + .4, .9, .86); m.hit(E_(5) + .62, 1.4); m.bright(E_(5) + 1.0, T(6) - .3, 1.3, .21)
    m.folk(T(6), T(6, "देख") - .1, .24, .9); m.mystery(T(6, "देख"), T(6, "और फिर...") - .1); m.hit(T(6, "दौड़!"), 1.4); m.chase(T(6, "दौड़!") + .1, T(8, "और सीधा") - .2, .17, 1.0); m.playful(T(8, "और सीधा"), T(9) - .2, .28); m.playful(T(9), T(10) - .2, .30); m.mute(T(10) - .2, T(10, "आपकी") - .05); m.playful(T(10, "आपकी"), T(11) - .3, .24); m.sneak(T(11), T(11, "फिर") - .1, .30); m.folk(T(11, "फिर"), T(12) - .3, .25, .9); m.tender(T(12) - .2, T(13) - .3, 1.0, .80); m.tender(T(13) - .1, T(14) - .3, .9, .90); m.tender(T(14), T(15) - .4, .7, .96)
    m.mute(T(15) - .4, T(15, "बीस") - .1); m.hit(T(15, "बीस"), .9); m.mystery(T(15, "बीस") + .3, T(16) - .3); m.mystery(T(16), T(16, "चलना") - .1); m.chase(T(16, "चलना"), E_(16) + .3, .22, .7); m.hit(E_(16) + .5, 1.0); m.sad(T(17) - .3, T(18) - .3); m.sad(T(18), T(19) - .4); m.sneak(T(19), T(19, "तवे") - .1, .38); m.folk(T(19, "तवे"), T(19, "और जेब") - .1, .28, .8); m.folk(T(20) - .2, T(21) - .3, .30, .9); m.playful(T(21) - .1, T(22) - .3, .20); m.playful(T(22), T(23) - .4, .165)
    m.playful(T(23), T(23, "डर") - .2, .30); m.hit(T(23, "डर"), 1.1); m.mystery(T(23, "डर") + .2, T(24) - .3); m.sneak(T(24), T(25) - .3, .26); m.playful(T(26), T(26, "मुफ़्तखोर!") - .1, .22); m.hit(T(26, "मुफ़्तखोर!"), 1.2); m.mystery(T(27, "और तभी"), T(28) - .3); m.hit(T(27, "काका।"), 1.1); m.chase(T(28) - .1, T(29) - .6, .31, .7); m.mystery(T(30) - .2, T(30, "और फ़र्श") - .2); m.mute(T(30, "और फ़र्श") - .15, T(32) - .02); m.hit(T(32), 1.6); m.bright(T(32) + .1, T(33) - .2, 1.4, .20); m.playful(T(33), T(34) - .4, .20); m.sneak(T(34), T(34, "उसके") - .1, .40)
    m.mystery(T(35) - .2, T(35, "गिरा") - .1); m.hit(T(35, "गिरा"), 1.0); m.mystery(T(36), T(37) - .5); m.hit(T(36, "किसका"), .9); m.tender(T(37) - .3, T(38) - .4, 1.1, .86); m.tender(T(38) - .1, T(39) - .5, 1.0, .80); m.folk(T(39) - .3, T(39, "और छह") - .1, .20, 1.1); m.bright(T(39, "और छह"), T(40) - .2, 1.2, .21); m.folk(T(40) - .1, T(42) - .3, .20, 1.2); m.bright(T(42) - .1, T(43) - .4, 1.0, .25); m.hit(T(43, "कभी"), 1.2); m.sad(T(43, "कभी") + .3, T(44) - .2); m.sad(T(44), T(45) - .4); m.mystery(T(45) - .2, T(45, "और मन") - .1); m.chase(T(45, "और मन"), T(46) - .6, .36, .5)
    m.tender(T(46, "वहाँ..."), T(47) - .3, 1.0, .84); m.sneak(T(47), T(47, "और घर पर...") - .1, .34); m.tender(T(48) - .1, T(49) - .4, 1.1, .80); m.playful(T(49), T(50) - .3, .28); m.sad(T(50) - .1, T(51) - .3); m.sad(T(51), T(52) - .3); m.tender(T(52) - .1, T(53) - .3, .7, 1.0); m.tender(T(53), T(54) - .3, .9, .88); m.tender(T(55) - .05, T(56) - .2, 1.0, .84); m.tender(T(56), T(57) - .4, 1.2, .80); m.tender(T(57) - .1, T(57, "अमीर") - .2, .8, .96); m.hit(T(57, "अमीर"), .9); m.bright(T(57, "अमीर") + .1, T(58) - .3, 1.0, .25)
    m.mystery(T(58) - .1, T(58, "हर दिसंबर...") - .1); m.bright(T(58, "हर दिसंबर..."), T(59) - .4, 1.2, .22); m.bright(T(59) - .2, T(60) - .2, 1.3, .20); m.folk(T(60), T(61) - .2, .22, 1.0); m.playful(T(61) - .1, T(62) - .3, .20); m.mystery(T(62) - .2, T(62, "एक नाम") - .1); m.tender(T(62, "एक नाम"), T(63) - .3, .9, .9); m.sneak(T(63), T(64) - .4, .34); m.mystery(T(64) - .2, T(64, "पुराने") - .1); m.hit(T(64, "पुराने"), 1.1); m.chase(T(64, "पुराने") + .2, T(65) - .5, .25, .7)
    m.tender(T(65) - .3, T(66) - .4, 1.0, .86); m.sad(T(66) - .2, T(67) - .4); m.sad(T(67) - .1, T(68) - .4); m.tender(T(68) - .2, T(69) - .4, .8, .94); m.tender(T(70, "यहाँ"), T(71) - .3, .7, 1.0); m.tender(T(71) - .1, T(72) - .4, 1.3, .80); m.bright(T(72), T(73) - .3, 1.1, .24); m.hit(T(72, "500"), 1.1); m.tender(T(73) - .1, T(74) - .2, .7, .96); m.tender(T(74) - .1, T(75) - .4, .9, .88); m.sneak(T(75), T(75, "और हाथ") - .1, .34); m.tender(T(76) - .2, T(77) - .5, .9, .90); m.mute(T(77) - .45, E_(77) + .2); m.tender(E_(77) + .25, T(79) - .4, 1.5, .76)
    m.bright(T(79) - .3, T(79, "पर कहानी") - .1, 1.4, .20); m.mystery(T(79, "पर कहानी"), T(80) - .3); m.folk(T(80) - .1, T(82) - .4, .21, 1.2); m.mystery(T(82) - .2, T(83) - .4); m.tender(T(83) - .2, E_(83) + 1.6, 1.2, .86); m.mystery(T(84) - .5, T(85) - .3); m.sneak(T(85), T(86) - .3, .34); m.folk(T(86) - .1, T(87) - .3, .27, .8); m.sneak(T(87), T(88) - .3, .30); m.playful(T(88), T(88, "कल्पना") - .1, .28); m.hit(T(88, "कल्पना"), .9); m.folk(T(89) - .2, T(90) - .4, .25, .9); m.tender(T(90) - .2, E_(90) + .6, 1.2, .86); m.folk(E_(90) + 1.0, END - .6, .21, 1.2)
    sound_mix(out, VO.y, FX, np.tanh(2.6 * m.done()) * .60, END, .52, 2.6)
