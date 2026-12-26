# Chapters 10 to 12: a notebook that nobody needed, the way home, what is real; then sounds and music. Runs inside train_full.py.
from truck_cast import JEEP


def siren(c, x, y, t, k=1.0):
    """Red and blue police light."""
    q = (t * 2.2) % 1 < .5; light(c, GLOW, x, y, 5 * k, .25); g = cairo.RadialGradient(x, y, 10, x, y, 620 * k); g.add_color_stop_rgba(0, *((.95, .12, .10) if q else (.10, .30, 1)), .42); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.paint()


# ---------- 10. the notebook
@shot(64)
def k64(c, t, u, d):
    loc(c, "thana", 960, 570, 1.05 + .08 * u / d, lambda: (man(c, SUR, 700, 1240, 1.18, t, "worry", Q.rest(t), col=(.4, .35, .3, .12), look=(.6, 0)), man(c, DADB, 300, 1240, 1.40, t, "firm", Q.rest(t), col=(.4, .35, .3, .12), look=(.6, 0)), man(c, COP, 1580, 1240, 1.42, t, "doubt", Q.rest_n(t), Q.finger_f(t, lv(t)), say=64, col=(.4, .35, .3, .12), flip=True, look=(.6, 0))), 0, 4)
    tt(c, "सबूत?", 170, 1000, 170, pop(t, T(64, "सबूत") - .1), -3, "#ffe27a", "#7a1010")


def nbook(s, q=1.0, k=1.0):
    """The open notebook in a hand."""
    tool(s, DIARY, .46, .90, .92 * k * max(.05, q), -4)


@shot(65)
def k65(c, t, u, d):                                            # silence; then he opens it
    a = T(65, "और तब") - .15; b = T(65, "अपनी") - .1; q = ez(t, b, b + .4)
    if t < a:
        loc(c, "thana", 960, 560, 1.12 + .03 * u, None, 0, 6, .7); clockf(c, 960, 560, 260, 10, 12 + (t - T(65)) / 60, int((t - T(65)) * 1.0 + 40))
    else:
        w = t - a; loc(c, "thana", 960, 560, 1.12 + .05 * w, lambda: (light(c, GLOW, 1200, 700, 7 * q, .8), sur(c, 680, 1270, 1.62, t, "calm", Q.rest_n(t), {**Q.hold_f(t, 925, 180, lambda s: nbook(s, q) if q > .05 else None), **({} if q > .05 else Q.rest_f(t))}, card=False, col=(.4, .35, .3, .10), look=(.5, .15))), 0, 6, .9)


@shot(66)
def k66(c, t, u, d):                                            # car, number, date, time
    R = [("गाड़ी आई", "11 बार", T(66, "ग्यारह") - .1, "#0c5a30"), ("Number", "लिखा है", T(66, "number।") - .15, "#1b2a5a"), ("तारीख़", "लिखी है", T(66, "तारीख़") - .1, "#1b2a5a"), ("समय", "लिखा है", T(66, "समय") - .1, "#1b2a5a")]; a = R[0][2] - .7
    loc(c, "thana", 960, 570, 1.06 + .06 * u / d, lambda: sur(c, 460, 1250, 1.46, t, "calm", Q.rest_n(t), Q.give_f(t, lv(t), -10), say=66, card=False, col=(.4, .35, .3, .10), look=(.6, 0), smile=.2), 0, 5, .92)

    def rows(s):
        thing(s, WCAR, 0, -300, .78); s.rectangle(-400, -196, 800, 7); s.set_source_rgb(.45, .20, .12); s.fill()
        for i, (l_, v, w, col) in enumerate(R):
            k = pop(t, w)
            if k > .03:
                q = txt(l_, 92, "#3a2a1c", "#ffffff", 0); word(s, q, -390 + q.get_width() / 2, -110 + 140 * i, k); q = txt(v, 100, col, "#ffffff", 0); word(s, q, 330 - q.get_width() / 2, -110 + 140 * i, k); tick(s, 380, -112 + 140 * i, .8, (.10, .60, .28), ez(t, w + .2, w + .45))
    sheet_(c, 1350, 520, pop(t, a), 2, 900, 900, rows)


@shot(67)
def k67(c, t, u, d):                                            # the useless thing becomes the greatest
    a = T(67, "वही") - .1; q = ez(t, a, a + .5); sky(c, (.05 + .10 * q, .05 + .06 * q, .08), (.12 + .30 * q, .10 + .16 * q, .12)); light(c, GLOW, 960, 520, 13 * q, .9)
    [ray(c, 960, 520, 24 * i + t * 12, 1300, 80, .16 * q) for i in range(15)]; thing(c, DIARY, 960, 540 + 8 * math.sin(t * 2), mix(2.2, 3.0, q), -5 + 3 * math.sin(t * 1.4)); k = pop(t, T(67, "कोई") - .1) * (1 - q); tt(c, "किसी काम की नहीं?", 130, 960, 160, k, 0, "#c8c8d0", NOTEXT); tt(c, "सबसे बड़ा सबूत!", 200, 960, 160, pop(t, T(67, "सबसे") - .1), -2, "#ffe27a", "#7a1010")


@shot(68)
def k68(c, t, u, d):                                            # the car, the house, the gang
    a, b = T(68, "फिर") - .15, T(68, "और एक-एक") - .15
    if t < a:
        q = min(1, u / 1.2); pl(c, "office_out", t, u, 2, lambda: (thing(c, WCAR, mix(-100, 1150, ez(q, 0, 1)), 884, 1.9), thing(c, JEEP, mix(-1300, 170, ez(q, .1, 1)), 860, 1.35)), (1.04, 1.10), 960, 600, 1); siren(c, mix(-1200, 300, q), 640, t); stamp(c, "मिली!", 1230, 420, t - T(68, "मिली।") + .05, -10, GREEN, 200)
    elif t < b:
        w = t - a; pl(c, "village", t, w, 2, lambda: thing(c, JEEP, 1330, 880, 1.45, 0, True), (1.10, 1.18), 900, 580, 0, .5); dusky(c, .34, (.02, .04, .16)); siren(c, 1180, 640, t); light(c, GLOW, 330, 520, 3.4, .5); stamp(c, "घर भी!", 640, 300, t - T(68, "मिला।") + .05 if t > T(68, "घर") else -1, 8, GREEN, 190)
    else:
        w = t - b; X = mix(560, 1010, min(1, w / 3.2)); pl(c, "thana_out", t, w, 4, lambda: tint(c, lambda: fig(c, ARREST, X, 1015 - 8 * abs(math.sin(t * 5)), 1.72, t, 0, rot=.8 * math.sin(t * 5), sway=0), DAY_), (1.05, 1.14), 980, 590); siren(c, 200, 420, t, .9)


@shot(69)
def k69(c, t, u, d):                                            # what lay in one room
    m = [T(69, "नक़ली मुहरें।") - .1, T(69, "नक़ली card।") - .1, T(69, "चालीस") - .15]; a = T(69, "और अगली") - .15
    pl(c, "home_in", t, u, d, None, (1.14, 1.20), 960, 520, 7, .34)
    if t < a:
        for x, y in ((560, 540), (1360, 540)):
            light(c, GLOW, x, y, 6.5, .55 * ez(t, m[0] if x < 900 else m[1], (m[0] if x < 900 else m[1]) + .3))
        thing(c, STAMPS5, 560, 520, 2.0 * pop(t, m[0]), 1.5 * math.sin(t * 2)); chip(c, "नक़ली मुहरें", 560, 800, pop(t, m[0] + .1), RED, 116); thing(c, IDCARDS, 1360, 500, 2.0 * pop(t, m[1]), 2 * math.sin(t * 2)); chip(c, "नक़ली card", 1360, 800, pop(t, m[1] + .1), RED, 116)
    else:
        light(c, GLOW, 960, 560, 9, .7); k = pop(t, m[2]); [thing(c, NBOOKS, 960 + 430 * (i - 1), 590 + 14 * (i % 2), (1.35, 1.6, 1.35)[i] * pop(t, a + .12 * i), 0) for i in (0, 2, 1)]; num_(c, "40", 960, 180, k, "#ffe27a", 300); chip(c, "अगली भर्ती के लिए", 960, 880, pop(t, a + .1), RED, 100)


@shot(70)
def k70(c, t, u, d):                                            # most of the money was gone
    a = T(70, "ज़्यादातर...") - .05; paper(c, t, ((.10, .11, .14), (.24, .26, .32)))
    for i in range(18):
        x, y = 420 + 216 * (i % 6), 330 + 210 * (i // 6); keep = i in (7, 14); w = a + .07 * ((i * 7) % 18); q = 0 if keep else ez(t, w, w + .8)
        if q < 1:
            c.push_group(); note_(c, x + 160 * q * math.sin(i), y - 420 * q, 1.0 * pop(u, .03 * i), (-4, 5, -6, 3, 7, -5)[i % 6] + 60 * q * (1 if i % 2 else -1), "₹500"); c.pop_group_to_source(); c.paint_with_alpha(1 - q)
    tt(c, "पैसे?", 190, 960, 150, pop(t, T(70, "पैसे?") - .1), 0, "#ffffff", NOTEXT); tt(c, "जा चुके थे...", 150, 960, 950, pop(t, T(70, "जा") - .1), 0, "#ffe27a", NOTEXT)


# ---------- 11. the way home
@shot(71)
def m71(c, t, u, d):
    b = T(71, "घर...") - .1; pl(c, "pf_n", t, u, d, lambda: act(c, SUR, 1010, 1010, .62, t, NITE, **{**MOOD["sad"], **Q.rest(t), "tears": 0, "look": (.3, .6)}), (1.04, 1.24), 990, 600, 0, .92, back=lambda: tr1(c, 1900, t, 0, 4, 1.5, None, .9))


@shot(72)
def m72(c, t, u, d):                                            # numbers go by and he does not take them
    def go():
        for i, n in enumerate(("17", "22", "24", "16", "18")):
            q = (t * .16 + i * .21) % 1.05; x = mix(1960, 900, q); al = math.sin(min(1, q) * math.pi) * .55; tt(c, n, 170, x, 330 + 60 * math.sin(i * 2.1) + 10 * math.sin(t * 2 + i), 1, 0, "#ffffff", "#5a4a60", al)
        sur(c, 660, 1250, 1.52, t, "sad", Q.rest(t), card=False, col=(.70, .40, .30, .14), look=(.25, .75), tears=0, tilt=5)
    loc(c, "ticket:coach", 960 + 2 * math.sin(t * 9), 560 + 3 * abs(math.sin(t * 11)), mix(1.05, 1.15, u / d), go, .22 * math.sin(t * 2.1), 3, .95)


@shot(73)
def m73(c, t, u, d):                                            # she stands in the door
    a = T(73, "और सूरज...") - .15
    if t < a:
        X = mix(1500, 900, min(1, u / 2.6)); pl(c, "village", t, u, 3.4, lambda: (light(c, GLOW, 275, 560, 4.4, .6), act(c, SAV, 330, 800, .40, t, SUNS, **{**MOOD["warm"], **Q.rest(t), "look": (.7, 0), "smile": .1}), act(c, SUR, X, 960, .50, t, SUNS, **{**MOOD["sad"], **(run(1500, 900, T(73), T(73) + 2.6, t, .5, 12.0)[1] if u < 2.6 else {}), **Q.rest(t), "flip": True, "tears": 0, "look": (.5, .5)})), (1.05, 1.20), 760, 600)
    else:
        w = t - a; pl(c, "village", t, w, 3, lambda: sur(c, 980, 1290, 1.70, t, "cry", Q.rest(t), card=False, col=SUNS, flip=True, look=(.4, .35), tears=2, mouth={"open": .05 + .04 * math.sin(t * 13), "wide": .8, "smile": -1}), (1.12, 1.22), 960, 560, 7)


@shot(74)
def m74(c, t, u, d):                                            # she asks for nothing
    pl(c, "home_in", t, u, d, lambda: (light(c, GLOW, 980, 560, 11, .45), tint(c, lambda: fig(c, S_MA, 960, 1030, 1.95, t, 0, sway=.18), HOMEY)), (1.04, 1.26), 960, 560, 3, .92)
    for i, (w, s) in enumerate(((T(74, "पैसों") - .1, "पैसे?"), (T(74, "कंगनों") - .1, "कंगन?"))):
        k = pop(t, w); x = (330, 1600)[i]; tt(c, s, 130, x, 230, k, (-4, 4)[i], "#ffffff", NOTEXT, .85); strike(c, x - 190, x + 190, 236, ez(t, w + .5, w + .9), 18) if t > w + .5 else None


@shot(75)
def m75(c, t, u, d):                                            # is the counting over?
    a = T(75, "चल...") - .1
    pl(c, "home_in", t, u, d, lambda: (light(c, GLOW, 1100, 500, 10, .35), sur(c, 1500, 1240, 1.36, t, "cry" if t < a else "warm", Q.rest(t), card=False, col=HOMEY, flip=True, look=(.6, .1), tears=2 if t < a else 1), man(c, SAV, 560, 1250, 1.46, t, "warm", Q.chest_n(SAV, t), Q.give_f(t, lv(t), -4), say=75, col=HOMEY, look=(.6, 0), smile=.8, tears=1)), (1.07, 1.20), 960, 565, 5); hearts(c, t, 1040, 420, 5, 170, 260, .8) if t > a else None


def blanket(c, t):
    """Him under a warm blanket, his head on a real pillow. The places are those of the drawing."""
    b = 1 + .014 * math.sin(t * 1.9); box(c, 462, 296, 196, 62, 28, (.97, .95, .90), INK, 5, .2); c.move_to(480, 318); c.curve_to(520, 330, 560, 330, 600, 322); c.set_source_rgba(.3, .25, .2, .3); c.set_line_width(4); c.stroke()
    c.save(); c.translate(480 + 125, 185 + 97.5); thing(c, HEAD_S, 0, 0, 1); c.restore(); c.save(); c.translate(0, 356); c.scale(1, b); c.translate(0, -356)

    def shape():
        c.move_to(650, 236); c.curve_to(660, 206, 690, 200, 722, 212); c.curve_to(760, 226, 790, 246, 812, 238); c.curve_to(842, 226, 876, 236, 896, 270); c.curve_to(912, 298, 960, 300, 1010, 300); c.curve_to(1056, 298, 1092, 318, 1096, 356); c.line_to(622, 358); c.curve_to(616, 330, 640, 316, 636, 290); c.curve_to(634, 268, 642, 252, 650, 236); c.close_path()
    shape(); c.set_source_rgb(.56, .16, .15); c.fill_preserve(); c.save(); c.clip()
    for i in range(16):
        c.move_to(620 + 36 * i, 180); c.curve_to(630 + 36 * i, 250, 612 + 36 * i, 310, 626 + 36 * i, 370); c.set_source_rgba(.96, .78, .40, .55 if i % 2 else .22); c.set_line_width(7 if i % 2 else 3); c.stroke()
    for y in (232, 268, 304, 340):
        c.move_to(600, y + 18); c.curve_to(760, y - 14, 900, y + 26, 1110, y + 8); c.set_source_rgba(.10, .30, .24, .45); c.set_line_width(6); c.stroke()
    c.restore(); shape(); c.set_source_rgb(*INK[:3]); c.set_line_width(6); c.stroke()
    c.move_to(650, 236); c.curve_to(664, 262, 652, 300, 648, 356); c.curve_to(634, 356, 628, 356, 622, 358); c.curve_to(616, 330, 640, 316, 636, 290); c.curve_to(634, 268, 642, 252, 650, 236); c.close_path(); c.set_source_rgb(.95, .92, .84); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(5); c.stroke(); c.restore()


@shot(76)
def m76(c, t, u, d):                                            # under a real roof
    def go():
        c.save(); c.translate(64 - 462, 562 - 356); blanket(c, t); c.restore(); act(c, SAV, 930, 770, .43, t, HOMEY, **{**MOOD["warm"], **Q.chest_n(SAV, t), **Q.rest_f(t), "flip": True, "look": (.5, .5), "smile": .8, "lid": .3})
    pl(c, "home_in", t, u, d, go, (1.62, 1.86), 560, 470, 0, .84); light(c, GLOW, 1500, 300, 8, .18); dusky(c, .12, (.02, .03, .14))


@shot(77)
def m77(c, t, u, d):
    pl(c, "village", t, u, d, lambda: tint(c, lambda: fig(c, D_TEACH, 1130, 1010, 1.62, t, 0, sway=.25), SUNS), (1.04, 1.18), 1020, 590); chip(c, "आज भी, हर शाम", 460, 180, pop(t, T(77, "आज") - .1), GOLD, 110, "#ffffff", -3)


@shot(78)
def m78(c, t, u, d):
    b = T(78, "लिफ़ाफ़े") - .1
    pl(c, "village", t, u, d, lambda: (tint(c, lambda: fig(c, KIDS3, 1510, 1040, 1.80, t, 1, sway=.4), SUNS), man(c, DAD, 440, 1250, 1.46, t, "warm", Q.rest_n(t), Q.finger_f(t, lv(t)), say=78, col=SUNS, look=(.5, .15), smile=.5)), (1.06, 1.15), 960, 575, 3)
    k = pop(t, T(78, "परीक्षा") - .1); sheet_(c, 1130, 250, .52 * k, -4, 520, 520, lambda s: (word(s, txt("परीक्षा", 110, "#1b2a5a", "#ffffff", 0), 0, -170), lines_(s, -200, -80, 400, 6, 50))); tick(c, 1230, 340, 1.5, (.10, .60, .28), ez(t, T(78, "परीक्षा") + .3, T(78, "परीक्षा") + .6)); k = pop(t, b)
    if k > .03:
        envelope(c, 1620, 260, 1.05 * k, "₹", 5, True); cross_(c, 1620, 260, 130, ez(t, b + .3, b + .7), 26)


@shot(79)
def m79(c, t, u, d):                                            # the fourth form
    a, b = T(79, "form") - .15, T(79, "बिना") - .1; pl(c, "home_in", t, u, d, None, (1.2, 1.28), 1100, 560, 9, .7); light(c, GLOW, 960, 520, 11, .4); q = ez(t, a, a + 1.8)

    def rows(s):
        word(s, txt("परीक्षा FORM", 104, "#1b2a5a", "#ffffff", 0), 0, -320); s.rectangle(-360, -250, 720, 7); s.set_source_rgb(.2, .3, .6); s.fill()
        for i, (l_, v) in enumerate((("नाम", "सूरज"), ("कोशिश", "चौथी"), ("लिफ़ाफ़ा", "नहीं"))):
            k = pop(t, (a, T(79, "चौथी") + .2, b)[i]); x = txt(l_, 84, "#4a3a2c", "#ffffff", 0); word(s, x, -340 + x.get_width() / 2, -140 + 160 * i); x = txt(v, 104, ("#0c5a30", "#0c5a30", "#b01810")[i], "#ffffff", 0); word(s, x, 340 - x.get_width() / 2, -140 + 160 * i, k) if k > .03 else None
        tick(s, 0, 350, 1.8, (.10, .60, .28), ez(t, b + .4, b + .8))
    sheet_(c, 960, 520, 1.02 * pop(u, .02), -2, 860, 900, rows); arm_(c, 1400 - 60 * math.sin(t * 7) * (1 - q), 880, 1.5, 128, SUR, "fore_fist", 1200)


# ---------- 12. what is real
@shot(80)
def n80(c, t, u, d):
    a = T(80, "June") - .1
    if t < a:
        pl(c, "pf_d", t, u, 3, None, (1.05, 1.12), 960, 560, 4, .6, back=lambda: tr1(c, 900 + 500 * u, t, 1, 4, 1.5)); tt(c, "अब सच क्या है?", 220, 960, 440, pop(u, .05), -2, "#ffe27a", NOTEXT)
    else:
        w = t - a; pl(c, "pf_d", t, w, 9, lambda: tint(c, lambda: fig(c, B5_WRITE, 1480, 1000, 1.42, t, 0, sway=.3), (.3, .3, .5, .2)), (1.04, 1.14), 960, 570, 2, .8, back=lambda: tr1(c, 600 + 330 * w, t, 1, 5, 1.5))
        for i, (s, wd, col, z) in enumerate((("June – July 2022", "June", BLUE, 98), ("नई दिल्ली station", "नई", (.10, .08, .07), 98), ("28 लोग", "28", RED, 110), ("1 महीना, रोज़ 8 घंटे", "पूरे", GOLD, 98))):
            chip(c, s, 510, 200 + 190 * i, pop(t, T(80, wd) - .1), col, z, "#ffffff", (-2, 1, -2, 1)[i])
        chip(c, "Police शिकायत के मुताबिक़", 1400, 118, pop(t, T(80, "Police") - .1), GREEN, 76)


@shot(81)
def n81(c, t, u, d):
    a, b = T(81, "दो") - .1, T(81, "कुल...") - .1; paper(c, t, ((.10, .09, .14), (.26, .22, .34))); chip(c, "हर एक ने दिए", 960, 150, pop(u, .05), (.10, .08, .07), 100); tt(c, "₹2 लाख", 180, 460, 370, pop(t, a), -2, "#ffffff", NOTEXT); tt(c, "से", 110, 870, 390, pop(t, T(81, "से") - .05), 0, "#ffffff", NOTEXT); tt(c, "₹24 लाख", 190, 1370, 370, pop(t, T(81, "चौबीस") - .1), 2, "#ffffff", NOTEXT)
    k = pop(t, b); chip(c, "कुल", 960, 590, k, RED, 100); tt(c, "₹2,67,00,000", 260, 960, 800, pop(t, T(81, "क़रीब") - .1), -2, "#ffe27a", "#7a1010")


@shot(82)
def n82(c, t, u, d):
    a = T(82, "वो") - .1; pl(c, "thana_out", t, u, d, lambda: tint(c, lambda: fig(c, D_SHOW, 420, 1020, 1.72, t, 0, sway=.25), DAY_), (1.04, 1.12), 960, 580, 4, .72); chip(c, "78 साल", 1290, 180, pop(t, T(82, "78") - .1), RED, 150, "#ffffff", -3); chip(c, "पूर्व सैनिक", 1290, 420, pop(t, T(82, "पूर्व") - .1), (.20, .26, .12), 120); k = pop(t, a); chip(c, "\"मुझे भी धोखा दिया गया\"", 1290, 660, k, (.10, .08, .07), 88) if k > .03 else None; chip(c, "उनका कहना है", 1290, 820, pop(t, a + .15), BLUE, 64)


@shot(83)
def n83(c, t, u, d):
    pl(c, "office_out", t, u, d, None, (1.12, 1.05), 960, 560, 8, .42); facts(c, t, 83, (("4 लोगों पर chargesheet", "चार"), ("December 2025: High Court", "December"), ("मुक़दमा: शुरू के दौर में", "मुक़दमा")), None, 960, 230, 215, 94, 1500); chip(c, "अदालत का फ़ैसला बाक़ी", 960, 860, pop(t, T(83, "दौर") - .1), RED, 84)


@shot(84)
def n84(c, t, u, d):
    def go():
        for w, f_ in (("सूरज,", lambda k: act(c, SUR, 330, 985, .52 * k, t, DAY_, **{**MOOD["warm"], **Q.rest(t), "front": CARD})), ("गोलू,", lambda k: act(c, GOW, 720, 985, .52 * k, t, DAY_, **{**MOOD["happy"], **Q.rest(t), "front": CARDG})), ("भीमा,", lambda k: act(c, BHI, 1130, 985, .53 * k, t, DAY_, **{**MOOD["warm"], **Q.rest(t)})), ("कॉपी...", lambda k: thing(c, DIARY, 1560, 790, 1.7 * k, -4))):
            k = pop(t, T(84, w) - .05); f_(k) if k > .05 else None
    pl(c, "pf_d", t, u, d, go, (1.03, 1.09), 960, 600, 3, .9); stamp(c, "कल्पना", 960, 146, t - T(84, "कल्पना") + .05, -5, RED, 160)


@shot(85)
def n85(c, t, u, d):                                            # three things to remember
    R = [("सरकारी नौकरी बिकती नहीं", "सरकारी", None), ("भर्ती की ख़बर: सरकारी website", "असली", None), ("बिना परीक्षा, पैसे? वो ठग है", "और जो", None)]; pl(c, "counter", t, u, d, None, (1.06, 1.14), 960, 560, 8, .42); tt(c, "3 बातें", 170, 960, 140, pop(t, T(85, "तीन") - .1), -2, "#ffe27a", "#7a1010")
    for i, (s, wd, _) in enumerate(R):
        k = pop(t, T(85, wd) - .1); y = 370 + 215 * i
        if k > .03:
            c.save(); c.translate(960, y); c.scale(k, k); box(c, -800, -82, 1600, 164, 22, (.97, .95, .87), INK, 7); c.arc(-700, 0, 62, 0, 7); c.set_source_rgb(*((.08, .42, .22), (.10, .33, .62), (.78, .12, .10))[i]); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(6); c.stroke(); word(c, txt(str(i + 1), 96, "#ffffff", "#140a06", 0), -700, 0); q = txt(s, 100, "#1b2a5a" if i < 2 else "#8a1410", "#ffffff", 0); word(c, q, -600 + q.get_width() / 2, 0); c.restore()
    chip(c, "ख़रीदना भी ग़लत है", 1500, 480, pop(t, T(85, "ख़रीदना") - .1) * (1 - ez(t, T(85, "असली") - .2, T(85, "असली"))), RED, 72, "#ffffff", 3)


@shot(86)
def n86(c, t, u, d):
    pl(c, "pf_d", t, u, d, lambda: sur(c, 430, 1240, 1.42, t, "warm", Q.rest_n(t), Q.give_f(t, .4, -14), card=False, col=DAY_, look=(.7, 0), smile=.8), (1.04, 1.12), 960, 575, 5, .92); ask_(c, t, 86, "नौकरी के नाम पर ठगी?", "किसी", (("हाँ", "हाँ", RED), ("ना", "ना।", GREEN)), size=170)


@shot(87)
def n87(c, t, u, d):                                            # the porter's question
    a, b = T(87, "तो पहले") - .15, T(87, "तुम्हें...") - .15; q = ez(t, b, b + 1.0); e = VO.span[87][1]
    pl(c, "pf_d", t, u, d, lambda: man(c, BHI, 620, 1260, 1.54, t, "warm", Q.rest_n(t), Q.give_f(t, .5, -4) if t < b else Q.chest_n(BHI, t), col=EVEN, look=(.5, 0), smile=.5), (1.05, mix(1.16, 1.30, q)), mix(940, 780, q), 560, 4, mix(.96, .8, q), back=lambda: tr1(c, 1400 + 300 * u, t, 1, 5, 1.5)); dusky(c, .12, (.6, .25, .05)); k = pop(t, a) * (1 - ez(t, b - .25, b)); chip(c, "भीमा वाला सवाल", 1370, 300, k, BLUE, 120, "#ffffff", 3)
    tt(c, "तुम्हें", 170, 1430, 300, pop(t, b + .05), -3, "#ffffff", "#7a1010"); tt(c, "रखा किसने है?", 170, 1400, 500, pop(t, T(87, "रखा") - .1), -3, "#ffe27a", "#7a1010")


@shot(None)
def n99e(c, t, u, d):
    end_card(c, t, u); thing(c, DIARY, 960, 456, .92 * pop(u, .4), -5 + 3 * math.sin(t))


SHOTS[-1] = (VO.span[87][1] + .8, n99e)
_e = lambda n: VO.span[n][1] - VO.span[n][0]                    # how long a line lasts
BL, CARD_ = "pop-medium-in", "foley-card-slide"
_d = lambda n, w, k: TN(n, w, k) - T(n, w)                      # how much later a word is said again
_s = lambda n, a, k=4, d=.42, g=.45, o=0.0: tuple((f"footstep_concrete_00{1 + i % 3}", n, a, o + d * i, g) for i in range(k))
NQ, SL, DR = "नक़ली", "cinematic-slam-big", "cinematic-drum-big"

for a_ in (("trainfar", 1, None, -.4, .8, 0, 6), ("walla", 1, None, 0, .3, 0, 8), (BL, 1, "28", 0, .6), ("foley-fabric-slide", 1, "गले", 0, .5), ("props-page-turn", 1, "एक कॉपी।", 0, .8), ("bass-sub-drop-medium", 1, "एक कॉपी।", 0, .5), ("trainrun", 2, None, -.4, .8, 0, 9), ("trainhorn", 2, None, -.2, .35), (SL, 2, "train", 0, .7), *((BL, 2, w, 0, .6) for w in ("कौन सी आई।", "कौन सी गई।", "कितने", "रोज़")), ("wind", 3, None, 0, .4, 0, 4), ("wood_hit_03", 3, "ज़मीन", 0, .6), ("shimmer-medium-sparkle", 3, "माँ", 0, .7), ("money-notes", 3, "हर घर", 0, .9), (SL, 3, "लाखों", 0, .7),
           ("walla", 4, None, 0, .35, 0, 6), (DR, 4, "एक बूढ़े", 0, .8), ("bass-rumble-medium", 4, "और बस", 0, .5), ("bass-rumble-long", 5, None, 0, .4), ("cricket", 6, None, 0, .4, 0, 4), *(("lit", 6, "28", .05 + .11 * i, .4) for i in range(7)), ("bass-sub-drop-long", 6, "नींद", 0, .8), ("trainhorn", 6, None, _e(6) + .5, .7), ("trainrun", 6, None, _e(6) + .5, .8, 0, 2.6), (SL, 6, None, _e(6) + .66, .8),
           ("birdsong", 7, None, 0, .4, 0, 5), ("trainfar", 7, None, -.2, .6, 0, 6), (BL, 7, "सूरज।", 0, .6), *(("data-number-land", 7, "और दिमाग़", .12 + .13 * i, .45) for i in range(6)), ("spring_03", 8, "ओए", 0, .5), *((BL, 9, w, 0, .6) for w in ("पाँच", "सत्रह", "तीन")), ("time-clock", 10, None, 0, .9, 0, 3), ("trainhorn", 10, None, _e(10) + .1, .6), ("trainrun", 11, None, -1.5, 1.0, 0, 4.4), *(("data-number-land", 11, None, -1.35 + 3.4 * i / 17.9, .30) for i in range(1, 17)), ("notification-success-clear", 11, "सत्रह", 0, .8), ("sting-tech-short", 11, "एक कम", 0, .6),
           ("celebration-applause-small", 12, None, 0, .35, 0, 2), ("trainfar", 12, "पर सूरज", 0, .7, 0, 5), ("shimmer-long-soft", 12, "railway", 0, .8), ("foley-paper-slide", 13, None, .1, .7), ("foley-paper-slide", 13, None, .32, .7), ("foley-paper-slide", 13, None, .54, .7), *((SL, 13, "तीनों", .2 + .28 * i, .6) for i in range(3)), ("digital-power-down", 13, "रह", 0, .5),
           ("wood_hit_03", 14, "दरवाज़ा", .0, 1.0), ("wood_hit_03", 14, "दरवाज़ा", .3, 1.0), ("creak1", 14, "फ़ौजी", -.3, .6), ("sting-bold-short", 14, "फ़ौजी", 0, .7), (BL, 14, "उम्र", 0, .6), ("shimmer-medium-sparkle", 14, "सीने", 0, .8), (SL, 14, "और ज़बान", .2, .6), ("shimmer-medium-soft", 15, "Railway", 0, .6), ("impact-heavy-hard", 16, "छह", 0, 1.0), ("bass-sub-drop-long", 16, "छह", 0, .8), (BL, 17, None, 0, .7), ("bass-sub-drop-medium", 17, None, .1, .5), (BL, 17, "एक लाख", 0, .7), ("bass-sub-drop-medium", 17, "एक लाख", .1, .5), (BL, 17, "और अस्सी", 0, .7), ("bass-sub-drop-medium", 17, "और अस्सी", .1, .6), ("shimmer-long-soft", 18, "काला", 0, .8)):
    fx(*a_)
for a_ in (("carpass", 19, None, -.5, .6), ("brake", 19, None, .7, .35), ("doorClose_1", 19, "साहब।", -.2, .7), ("sting-tech-short", 19, "महँगा", 0, .6), *_s(19, "चमकते", 4, .30, .8), ("ting", 19, "चमकते", .5, .5), *(("oldphone", 19, "और दो", .15 + .22 * i, .3 + .06 * i, 0, 1.4) for i in range(3)), *((BL, 19, "और दो", .2 + .22 * i, .6) for i in range(3)), ("bass-rumble-medium", 20, "और हाँ...", 0, .6), ("mechanical-shutter-light", 20, "अंदर", .1, .8), ("bass-sub-drop-medium", 21, "शक", 0, .6), ("writing-wipe", 21, "मिट", 0, .8), ("birdsong", 22, None, 0, .4, 0, 4), ("heartbeat", 22, "वो", .1, .7, 0, 2), (SL, 22, "असली", 0, .8), ("walla", 23, None, 0, .25, 0, 5), ("foley-paper-slide", 23, "काग़ज़", 0, .8), ("notification-success-clear", 23, "जाँचे", 0, .6), (SL, 23, "असली", 0, .8),
           ("bass-rumble-long", 24, None, 0, .6), ("whoosh-slow-medium", 24, "साहब", 0, .5), ("digital-denied", 24, "नहीं गए।", 0, .7), ("carpass", 24, "हर बार,", .2, .35), ("steam", 24, "चाय", 0, .4), ("trainhorn", 25, None, 0, .5), ("trainrun", 25, None, .2, .6, 0, 4), ("foley-fabric-slide", 25, "नौकरी", -.1, .6), ("celebration-popper", 25, "नौकरी", 0, .8), ("celebration-applause-small", 25, "नौकरी", .1, .5, 0, 2), ("trainrun", 26, None, 0, .45, 0, 7), *((BL, 26, w, -.1, .6) for w in ("आने", "जाने", "डिब्बा")), ("bass-sub-drop-medium", 26, "और किसी", 0, .8), ("airbrake", 27, None, 0, .5), (BL, 27, "एक", 0, .7), (BL, 27, "या", 0, .8), ("spring_03", 27, None, _e(27) + .1, .8), ("crow", 27, None, _e(27) + .5, .4),
           ("sizzle", 28, None, 0, .5, 0, 1.4), ("riser-2s-soft", 28, None, -.6, .4), ("wallafast", 28, "भीड़।", 0, .8, 0, 1.6), ("heartbeat", 28, "सूजे", 0, .9), ("bass-sub-drop-medium", 28, "सूजे", 0, .6), ("time-clock-fast", 28, "आठ", 0, .9, 0, 4), ("trainrun", 28, "आठ", 0, .5, 0, 4), ("notification-failure-fall", 29, "ग़लत", 0, .7), ("notification-success-clear", 29, "एक बार", 0, .7), ("sting-warm-short", 29, "नहीं।", 0, .6), *((BL, 30, w, 0, .7) for w in ("22", "24", "16")), *(("Pen Writing 3", 30, w, -.05, .8, 0, .5) for w in ("22", "24", "16")), ("machine_start", 30, "किसी", -.1, .5, 0, 1.6), *(("data-number-land", 30, "किसी", .10 * i, .5) for i in range(5))):
    fx(*a_)
for a_ in (("cricket", 31, None, 0, .5, 0, 9), ("trainfar", 31, None, 0, .5, 0, 5), ("snore", 31, "बिस्तर?", 0, .35), *((BL, 31, w, 0, .6) for w in ("Platform।", "पुराना")), ("props-page-turn", 31, "पुराना", 0, .7), ("digital-denied", 31, "वो...", 0, .7), ("cricket", 32, None, 0, .35, 0, 8), *((BL, 32, w, 0, .6) for w in ("बड़ा", "पंखा", "और खाना...")), ("trainfar", 32, "पंखा", 0, .35, 0, 3), *(("squeak", 33, None, .1 + .78 * i, .5) for i in range(4)), (SL, 33, "Platform", 0, .6), ("spring_03", 33, "Platform", .2, .5), *((BL, 34, w, 0, .7) for w in ("रोज़", "तीस", "यानी")), ("time-clock", 34, "तीस", 0, .6, 0, 2), ("riser-2s-soft", 34, "शून्य।", -1.7, .5), ("impact-heavy-hard", 34, "शून्य।", 0, 1.0),
           ("props-page-turn", 35, None, .1, .7), ("data-countup-medium", 35, None, .1, .7), *_s(35, "साहब", 6, .30, .7), ("trainhorn", 35, "साहब", 0, .35), ("foley-paper-slide", 35, "लिफ़ाफ़े।", -.1, .9), ("shimmer-medium-sparkle", 35, "लिफ़ाफ़े।", 0, .7), ("celebration-applause-small", 36, None, .2, .5, 0, 3), ("celebration-popper", 36, None, .1, .8), ("shimmer-long-bright", 36, "certificate।", -.1, .7), (CARD_, 36, "ID", -.1, .9), ("shimmer-medium-sparkle", 36, "ID", 0, .6), ("shimmer-long-bright", 36, "joining", -.1, .8), ("celebration-applause-big", 37, None, 0, .9, 0, 4), ("clothflap", 37, "हवा", -.2, .8), ("clothflap", 37, "हवा", .05, .7), ("celebration-confetti", 37, None, .1, .7), ("trainhorn", 37, None, .3, .4), ("celebration-popper", 38, "नौकरी", 0, .8), ("celebration-applause-small", 38, "नौकरी", .1, .4, 0, 2),
           ("dhol4", 39, None, -.1, 1.0, 0, 3), ("celebration-applause-big", 39, None, 0, .5, 0, 3), ("snapbox", 39, "माँ", .1, .7), ("shimmer-medium-soft", 39, "मिठाई", 0, .6), (SL, 39, "salute", 0, .7), ("sting-warm-long", 39, "salute", 0, .6), ("foley-paper-slide", 40, None, .1, .8), ("whoosh-slow-medium", 40, "नीचे", 0, .7), ("bass-sub-drop-long", 40, "अगले", 0, .7), ("Pen Writing 3", 40, "इंतज़ार", 0, .8, 0, .7), ("props-page-turn", 41, None, 0, .8), ("props-page-turn", 41, "दो", 0, .8), ("time-clock", 41, None, .3, .7, 0, 4), ("creak2", 41, "कोई", 0, .5), ("digital-power-down", 41, "नहीं", 0, .5), ("trainrun", 42, None, 0, .5, 0, 8), ("walla", 42, None, 0, .25, 0, 8), ("Pen Writing 3", 42, "अपनी", 0, .6, 0, 1.2)):
    fx(*a_)
for a_ in (("walla", 43, None, 0, .25, 0, 6), ("sting-warm-short", 43, "भीमा।", 0, .6), (BL, 43, "तीस", 0, .6), ("ting", 43, "बाज़ू", .1, .7), ("shimmer-medium-sparkle", 43, "पीतल", 0, .6), (BL, 45, "नौकरी", 0, .7), ("bass-rumble-long", 46, None, 0, .6), ("foley-fabric-slide", 46, "ऊपर", -.2, .7), ("radionoise", 46, "board", 0, .3, 0, 2), *(("data-number-land", 46, "board", .2 + .2 * i, .5) for i in range(4)), ("bass-rumble-long", 47, None, 0, .6), ("radionoise", 47, "control", 0, .35, 0, 3), ("digital-scan-clear", 47, "control", .1, .5), ("heartbeat", 47, "तुम्हें...", -.5, 1.0), ("heartbeat", 47, "तुम्हें...", .7, 1.0), ("cinematic-slam-big", 47, "रखा", 0, .9), ("bass-sub-drop-long", 47, "किसने", 0, .8),
           ("exhale", 48, None, .1, .6), ("whoosh-slow-medium", 48, "कॉपी", -.3, .8), ("Good Thunk 1", 48, "कॉपी", .66, 1.0), ("boom-hit-medium", 48, "कॉपी", .66, .7), ("props-page-turn", 48, "कॉपी", .7, .8), ("oldphone", 49, "phone", 0, .35, 0, 1.4), *((BL, 49, w, 0, .7) for w in ("एक", "दस", "पचास")), ("data-countup-medium", 49, "पचास", 0, .7), ("heartbeat", 49, "दस", 0, .8, 0, 5), ("digital-power-down", 49, "बंद।", -.05, .8), (SL, 49, "बंद।", 0, .9), (CARD_, 50, None, 0, .8), (CARD_, 50, "रखा।", -.3, .9), ("writing-wipe", 50, "रंग", 0, .6), ("notification-failure-low", 50, "रंग", 0, .6), ("writing-wipe", 50, "मुहर", 0, .6), ("notification-failure-low", 50, "मुहर", 0, .6), ("riser-2s-soft", 50, "spelling", -1.8, .6), ("writing-wipe", 50, "spelling", 0, .8), ("impact-heavy-hard", 50, "spelling", .2, .9),
           ("bass-sub-drop-long", 51, None, 0, .7), ("trainhorn", 51, "और फ़ौजी", 0, .5), ("trainrun", 51, "और फ़ौजी", 0, .9, 0, 4), ("cricket", 51, "और फ़ौजी", 0, .4, 0, 4), ("foley-paper-slide", 51, "सारे", 0, .9), *_s(52, None, 8, .32, .7), ("walla", 52, None, 0, .25, 0, 4), (DR, 52, "खिड़की", 0, .8), ("props-page-turn", 53, None, .2, .8), ("foley-paper-slide", 53, "Certificate...", 0, .8), (CARD_, 53, "ID", 0, .9), ("foley-paper-slide", 53, "Joining", 0, .8), *((n_, 53, NQ, _d(53, NQ, i + 1) - .02, g_) for i in range(3) for n_, g_ in (("impact-heavy-hard", 1.0), ("wood_hit_03", .8))), ("time-clock", 54, None, 0, .7, 0, 5), ("bass-sub-drop-long", 54, "है ही", 0, 1.0),
           (DR, 55, "28", 0, .7), (DR, 55, "करोड़ों", 0, .8), (DR, 55, "और नौकरी...", 0, .8), ("digital-power-down", 55, "कभी", .1, .8), ("bass-sub-drop-long", 55, "कभी", .4, .9), ("trainfar", 56, None, 0, .8, 0, 7), ("cricket", 56, None, 0, .4, 0, 8), ("wind", 56, None, 0, .4, 0, 8), ("cricket", 57, None, 0, .35, 0, 5)):
    fx(*a_)
for a_ in (("wind", 58, None, 0, .5, 0, 5), (DR, 58, "दो", -.1, .9), ("wood_hit_03", 58, "दो", 0, .7), ("wood_hit_03", 58, "दो", .25, .7), ("walla", 59, None, 0, .3, 0, 3), ("bass-rumble-medium", 59, "Police", 0, .6), *(("whoosh-fast-medium", 59, "पहली", .07 * i, .6) for i in range(5)), (SL, 59, "पहली", .2, .8), ("wallafast", 59, "पहली", 0, .5, 0, 3), ("bass-sub-drop-long", 59, "वही", 0, .8), ("cricket", 60, None, 0, .6, 0, 6), ("time-clock", 60, None, 0, .9, 0, 5), ("trainfar", 60, None, 1.0, .4, 0, 4), ("birdsong", 61, None, -.3, .8, 0, 7), ("foley-fabric-slide", 61, "दादा", 0, .6), ("cloth1", 61, "टोपी", .2, .9), ("shimmer-medium-soft", 61, "टोपी", .3, .6), ("ting", 61, "medal...", 0, .8), *(("ting", 61, "फिर से", .1 + .24 * i, .8) for i in range(3)), (SL, 61, "फिर से", 0, .6),
           (DR, 62, None, 0, .7), (DR, 62, "आज", 0, .9), *_s(63, None, 9, .36, .8), *((DR, 63, None, .1 + .72 * i, .5) for i in range(4)), ("cinematic-slam-big", 63, "थाने", 0, .9), ("bass-rumble-medium", 64, None, 0, .4), (SL, 64, "सबूत", 0, .5), ("time-clock", 65, None, 0, 1.0, 0, 3), ("props-page-turn", 65, "अपनी", 0, 1.0), ("shimmer-long-bright", 65, "अपनी", 0, .7), (BL, 66, "ग्यारह", 0, .7), ("writing-wipe", 66, "ग्यारह", .1, .6), *((BL, 66, w, 0, .7) for w in ("number।", "तारीख़", "समय")), *(("notification-success-clear", 66, w, .2, .4) for w in ("ग्यारह", "number।", "तारीख़", "समय")), ("riser-2s-strong", 67, "वही", -1.9, .7), ("boom-hit-strong", 67, "वही", 0, 1.0), ("shimmer-long-bright", 67, "वही", 0, .9), (SL, 67, "सबसे", 0, .8),
           ("alarm_01", 68, None, 0, .25, 0, 4), ("engine", 68, None, 0, .8, 0, 2), ("brake", 68, "मिली।", -.3, .6), (SL, 68, "मिली।", 0, .7), ("wood_hit_03", 68, "घर", 0, .8), (SL, 68, "मिला।", 0, .7), ("lock_01", 68, "पकड़े", 0, 1.0), *_s(68, "और एक-एक", 6, .5, .7), ("creak1", 69, None, 0, .7), ("wood_hit_03", 69, "नक़ली मुहरें।", 0, .8), (CARD_, 69, "नक़ली card।", 0, .9), *(("Good Thunk 1", 69, "और अगली", .12 * i, .9) for i in range(3)), (SL, 69, "चालीस", 0, .9), ("bass-sub-drop-medium", 70, "पैसे?", 0, .6), ("money-notes", 70, "ज़्यादातर...", 0, .9), ("whoosh-slow-medium", 70, "ज़्यादातर...", .1, .8), ("digital-power-down", 70, "जा", 0, .6)):
    fx(*a_)
for a_ in (("trainfar", 71, None, 0, .5, 0, 5), ("wind", 71, None, 0, .4, 0, 5), ("trainrun", 72, None, -.2, .55, 0, 7), ("trainhorn", 72, "एक", 0, .25), ("birdsong", 73, None, 0, .3, 0, 4), *_s(73, None, 6, .42, .5), ("exhale", 73, "कुछ", .2, .7), ("writing-wipe", 74, "पैसों", .5, .4), ("writing-wipe", 74, "कंगनों", .5, .4), ("firebed", 74, None, 0, .3, 0, 9), ("firebed", 75, None, 0, .3, 0, 5), ("shimmer-long-soft", 75, "चल...", 0, .8), ("cricket", 76, None, 0, .5, 0, 8), ("foley-fabric-slide", 76, None, .2, .7), ("shimmer-long-soft", 76, "असली", 0, .8), ("birdsong", 77, None, 0, .5, 0, 7), ("sting-warm-short", 77, "बस", 0, .6), ("notification-success-clear", 78, "परीक्षा", .3, .6), ("digital-denied", 78, "लिफ़ाफ़े", .3, .6),
           ("foley-paper-slide", 79, None, .1, .8), ("Pen Writing 3", 79, "form", -.1, 1.0, 0, 1.6), ("Pen Writing 3", 79, "बिना", 0, .9, 0, .7), ("notification-success-warm", 79, "बिना", .4, .7), ("trainhorn", 79, None, _e(79) + .3, .5), ("trainrun", 80, None, -.2, .6, 0, 9), (DR, 80, None, 0, .8), *((BL, 80, w, 0, .6) for w in ("June", "नई", "Police", "28", "पूरे")), *((BL, 81, w, 0, .7) for w in ("दो", "चौबीस")), ("data-countup-medium", 81, "कुल...", 0, .7), ("impact-heavy-hard", 81, "क़रीब", 0, .8), *((BL, 82, w, 0, .6) for w in ("78", "पूर्व", "वो")), *((BL, 83, w, 0, .6) for w in ("चार", "December", "मुक़दमा")), ("gavel", 83, "December", 0, .8), ("gavel", 83, "December", .3, .7), *((BL, 84, w, 0, .6) for w in ("सूरज,", "गोलू,", "भीमा,", "कॉपी...")), (SL, 84, "कल्पना", 0, .8),
           *((BL, 85, w, 0, .7) for w in ("तीन", "सरकारी", "ख़रीदना", "असली", "और जो")), ("cinematic-slam-big", 85, "ठग", 0, .7), *((BL, 86, w, 0, .7) for w in ("किसी", "हाँ", "ना।", "Comment")), ("trainfar", 87, None, 0, .5, 0, 8), (BL, 87, "तो पहले", 0, .6), (DR, 87, "तुम्हें...", 0, .7), (SL, 87, "रखा", 0, .8), ("trainhorn", 87, None, _e(87) + .5, .6)):
    fx(*a_)


def mix_film(out):
    m = score.Score(END + 1); E_ = lambda n: VO.span[n][1]
    m.mystery(.05, T(1, "और हाथ") - .1); m.hit(T(1, "एक कॉपी।"), .8); m.sneak(T(2), T(2, "कौन सी आई।") - .1, .36); m.playful(T(2, "कौन सी आई।"), T(3) - .3, .26); m.sad(T(3) - .1, T(4) - .4); m.mystery(T(4) - .2, T(5) - .4); m.hit(T(4, "एक बूढ़े"), .9); m.mystery(T(5) - .1, T(6) - .3); m.sad(T(6) - .1, E_(6) + .3); m.hit(E_(6) + .62, 1.4); m.folk(E_(6) + 1.0, T(7) - .3, .20, 1.2)
    m.folk(T(7) - .1, T(8) - .2, .24, 1.0); m.playful(T(8) - .1, T(9) - .2, .22); m.playful(T(9) - .1, T(10) - .2, .20); m.sneak(T(10), T(10) + _e(10), .30); m.chase(T(11) - 1.3, T(11, "सत्रह") - .05, .16, 1.0); m.hit(T(11, "सत्रह"), 1.1); m.bright(T(11, "सत्रह") + .1, T(12) - .3, 1.1, .22); m.tender(T(12) - .1, T(13) - .3, .9, .88); m.sad(T(13) - .1, T(14) - .4); m.mystery(T(14), T(14, "दरवाज़ा") - .1); m.folk(T(14, "फ़ौजी"), T(15) - .3, .30, 1.0); m.tender(T(15) - .1, T(16) - .4, .9, .88); m.mute(T(16) - .3, T(16, "छह") - .05); m.hit(T(16, "छह"), 1.5)
    m.sad(T(17) - .2, T(18) - .4); m.tender(T(18) - .2, T(19) - .5, 1.1, .84); m.sneak(T(19) - .2, T(20) - .2, .26); m.playful(T(20) - .1, T(20, "और हाँ...") - .1, .24); m.sneak(T(20, "और हाँ..."), T(21) - .3, .34); m.mystery(T(21) - .1, T(21, "मिट") - .1); m.sneak(T(22), T(22, "वो") - .1, .30); m.hit(T(22, "असली"), 1.0); m.playful(T(22, "असली") + .3, T(24) - .4, .26); m.mystery(T(24) - .1, T(25) - .6); m.bright(T(25) - .2, T(26) - .3, 1.4, .20); m.playful(T(26) - .1, T(26, "और किसी") - .1, .24); m.sneak(T(26, "और किसी"), T(27) - .3, .36)
    m.playful(T(27) - .1, T(27) + _e(27), .30); m.chase(T(28) - .1, T(28, "आठ") - .1, .26, .7); m.sad(T(28, "आठ"), T(29) - .3); m.playful(T(29) - .1, T(30) - .2, .24); m.bright(T(30) - .1, T(31) - .4, 1.0, .20); m.tender(T(31) - .2, T(32) - .3, .8, .96); m.sad(T(32) - .2, T(33) - .3); m.sneak(T(33) - .1, T(34) - .3, .40); m.sneak(T(34) - .1, T(34, "और कमाई...") - .1, .30); m.mute(T(34, "और कमाई..."), T(34, "शून्य।") - .05); m.hit(T(34, "शून्य।"), 1.4); m.mystery(T(35) - .3, T(35, "साहब") - .1); m.folk(T(35, "साहब"), T(36) - .2, .24, .9); m.bright(T(36) - .1, T(37) - .2, 1.3, .20); m.folk(T(37) - .1, T(38) - .3, .19, 1.4)
    m.bright(T(38) - .1, T(39) - .3, 1.4, .19); m.folk(T(39) - .2, T(39, "और फ़ौजी") - .1, .19, 1.4); m.tender(T(39, "और फ़ौजी"), T(40) - .5, 1.3, .80); m.sneak(T(40) - .1, T(40, "अगले") - .1, .38); m.mystery(T(40, "अगले"), T(41) - .3); m.sneak(T(41) - .1, T(42) - .4, .44); m.tender(T(42) - .2, T(43) - .3, .9, .92); m.folk(T(43) - .1, T(44) - .3, .27, .9); m.playful(T(44) - .1, T(45) - .2, .28); m.bright(T(45) - .1, T(46) - .4, .9, .24); m.mystery(T(46) - .2, T(47) - .3); m.sneak(T(47) - .1, T(47, "तुम्हें...") - .5, .40); m.mute(T(47, "तुम्हें...") - .45, T(47, "रखा") - .05); m.hit(T(47, "रखा"), 1.5)
    m.mystery(T(47, "रखा") + .4, T(48, "कॉपी") + .5); m.hit(T(48, "कॉपी") + .66, 1.2); m.chase(T(49) - .2, T(49, "बंद।") - .1, .27, .8); m.hit(T(49, "बंद।"), 1.3); m.sneak(T(50) - .1, T(50, "और सूरज") - .1, .32); m.mystery(T(50, "और सूरज"), T(50, "spelling") - .1); m.hit(T(50, "spelling") + .2, 1.4); m.chase(T(51) - .2, T(52) - .4, .32, .7); m.sneak(T(52) - .1, T(53) - .4, .30); m.mystery(T(53) - .1, T(53, "Certificate...") - .1); [m.hit(T(53, NQ) + _d(53, NQ, i + 1), 1.3) for i in range(3)]; m.mute(T(54) - .3, T(54, "है ही") - .1); m.sad(T(54, "है ही"), T(55) - .4)
    m.hit(T(55, "28"), .9); m.hit(T(55, "करोड़ों"), 1.0); m.sad(T(55, "और नौकरी..."), T(56) - .4); m.sad(T(56) - .2, T(57) - .4); m.tender(T(57) - .2, T(58) - .5, .8, 1.0); m.mystery(T(58) - .2, T(59) - .3); m.sneak(T(59) - .1, T(59, "पहली") - .1, .36); m.hit(T(59, "पहली") + .1, 1.3); m.sad(T(59, "क्योंकि"), T(60) - .4); m.tender(T(60) - .2, T(61) - .5, .7, 1.04); m.tender(T(61) - .3, T(61, "और एक-एक") - .1, 1.0, .88); m.bright(T(61, "और एक-एक"), T(62) - .3, 1.2, .24); m.hit(T(62), 1.1); m.folk(T(62) + .1, T(63) - .3, .25, 1.2); m.chase(T(63) - .1, T(63, "थाने") - .1, .28, 1.0); m.hit(T(63, "थाने"), 1.4); m.bright(T(63, "थाने") + .1, T(64) - .4, 1.3, .22)
    m.sneak(T(64) - .1, T(65) - .3, .36); m.mute(T(65) - .25, T(65, "और तब") - .1); m.mystery(T(65, "और तब"), T(66) - .3); m.playful(T(66) - .1, T(67) - .3, .24); m.mystery(T(67) - .1, T(67, "वही") - .1); m.hit(T(67, "वही"), 1.5); m.bright(T(67, "वही") + .1, T(68) - .3, 1.5, .19); m.chase(T(68) - .2, T(69) - .4, .20, 1.0); m.sneak(T(69) - .1, T(69, "और अगली") - .1, .30); m.hit(T(69, "चालीस"), 1.2); m.mystery(T(69, "और अगली"), T(70) - .3); m.sad(T(70) - .1, T(71) - .5); m.sad(T(71) - .3, T(72) - .4); m.tender(T(72) - .3, T(73) - .4, .7, 1.06); m.tender(T(73) - .2, T(74) - .5, .8, 1.0); m.tender(T(74) - .3, T(75) - .5, 1.1, .90)
    m.mute(T(75) - .45, T(75, "चल...") - .15); m.tender(T(75, "चल...") - .1, T(76) - .5, 1.4, .78); m.tender(T(76) - .3, T(77) - .5, 1.2, .86); m.folk(T(77) - .2, T(78) - .3, .28, 1.0); m.tender(T(78) - .1, T(79) - .4, 1.0, .88); m.bright(T(79) - .2, T(80) - .8, 1.3, .22); m.hit(T(80), 1.0); m.mystery(T(80) + .1, T(81) - .3); m.sneak(T(81) - .1, T(81, "क़रीब") - .1, .32); m.hit(T(81, "क़रीब"), 1.1); m.sneak(T(82) - .1, T(83) - .3, .38); m.sneak(T(83) - .1, T(84) - .3, .32); m.playful(T(84) - .1, T(84, "कल्पना") - .1, .28); m.hit(T(84, "कल्पना"), .9)
    m.folk(T(85) - .1, T(86) - .3, .28, .9); m.playful(T(86) - .1, T(87) - .4, .25); m.tender(T(87) - .2, T(87, "तुम्हें...") - .1, .9, .90); m.hit(T(87, "रखा"), 1.0); m.folk(E_(87) + .6, END - .6, .21, 1.2)
    sound_mix(out, VO.y, FX, np.tanh(2.6 * m.done()) * .60, END, .52, 2.6)
