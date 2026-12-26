# Chapters 5 to 7 of the note story: up, down, a wrong thought, eighteen rupees, a man who will not tell his name. Runs inside note_full.py.
from ticket_cast import SWEEP                                  # noqa
from petrol_cast import RIDER, SCOOT                           # noqa


def recv(c):
    """An old telephone receiver in the hand."""
    c.save(); c.rotate(-.10); c.move_to(-14, -112); c.curve_to(-62, -60, -62, 70, -14, 122); c.set_source_rgb(*INK[:3]); c.set_line_width(42); c.set_line_cap(RND); c.stroke(); c.move_to(-14, -112); c.curve_to(-62, -60, -62, 70, -14, 122); c.set_source_rgb(.20, .20, .23); c.set_line_width(30); c.stroke()
    for y in (-118, 128):
        c.save(); c.translate(8, y); c.scale(1, .72); c.arc(0, 0, 44, 0, 7); c.restore(); c.set_source_rgb(.16, .16, .19); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(6); c.stroke()
    c.restore()


def ringing(c, t, x, y, k):
    """The black telephone that rings."""
    j = 5 * math.sin(t * 60) if (t % 1.5) < .9 else 0; thing(c, TPHONE, x + j, y - TPHONE.get_height() / 4 * k, k, j * .4)
    if (t % 1.5) < .9:
        for i in range(3):
            for s in (-1, 1):
                r = (150 + 44 * i) * k; c.arc(x + s * 70 * k, y - 180 * k, r, -.5 + (0 if s > 0 else math.pi), .3 + (0 if s > 0 else math.pi)); c.set_source_rgba(1, .95, .7, .75 - .2 * i); c.set_line_width(9 * k); c.stroke()


# ---------- 5. up and down
@shot(39)
def e39(c, t, u, d):
    a = T(39, "और छह") - .1; h = (a - T(39) + .3) / 3
    if t < a:
        n = min(2, int((t - T(39) + .3) / h)) if t > T(39) - .3 else 0; w = (t - T(39) + .3) - n * h
        if n == 0:
            pl(c, "truck:street", t, w, 1.4, lambda: fig(c, SWEEP, 860 + 60 * math.sin(t * 5), 1010, 1.75, t, 0, rot=3 * math.sin(t * 5), sway=0), (1.05, 1.10), 940, 600)
        elif n == 1:
            x = mix(300, 1500, min(1, w / 1.3)); pl(c, "truck:highway", t, w, 1.4, lambda: (thing(c, SCOOT, x, 960 - SCOOT.get_height() / 4 * 1.5 + 2 * math.sin(t * 30), 1.5), fig(c, RIDER[0] if isinstance(RIDER, tuple) else RIDER, x - 20, 890 + 2 * math.sin(t * 30), 1.35, 0, 0, sway=0)), (1.04, 1.08), 960, 580)
        else:
            pl(c, "truck:room", t, w, 1.4, lambda: (light(c, GLOW, 760, 640, 8, .4), tint(c, lambda: fig(c, G_WRITE, 900, 960, 1.75, t, 0, sway=.4), ROOMY)), (1.08, 1.14), 940, 600)
        chip(c, ("सुबह", "दोपहर", "रात")[n], 330, 180, pop(t, T(39) - .3 + n * h), (GOLD, BLUE, (.16, .14, .36))[n], 130, "#ffffff", -3)
    else:
        w = t - a; pl(c, "office", t, w, 4, lambda: act(c, GOLU, 520, 1010, .64, t, OFFC, **{**MOOD["happy"], **Q.hip_n(GOLU, t), **Q.fist_f(t, .4)}), (1.04, 1.12), 960, 580); tt(c, "6 साल बाद...", 130, 1200, 150, pop(t, a), 0, "#ffffff", NOTEXT); chip(c, "गोलू Company", 1230, 400, pop(t, T(39, "अपनी") - .1), (.12, .32, .20), 150, "#ffe27a", -2); confetti(c, t - T(39, "अपनी"), 80) if t > T(39, "अपनी") else None


@shot(40)
def e40(c, t, u, d):
    a, b = T(40, "नई गाड़ी।") - .1, T(40, "और मुँह") - .1
    if t < a:
        pl(c, "office", t, u, 2, None, (1.05, 1.12), 960, 560); tt(c, "नया OFFICE!", 180, 960, 200, pop(t, T(40) - .05), -2, "#ffe27a", "#0c2038")
    elif t < b:
        w = t - a; q = ez(w, 0, .8); pl(c, "truck:street", t, w, 2, lambda: sedan(c, mix(-600, 960, q), 1000, 1.72, t, 1 - q), (1.04, 1.10), 960, 590); tt(c, "नई गाड़ी!", 180, 960, 190, pop(t, a + .3), 2, "#ffe27a", "#0c2038"); [star_(c, 500 + 230 * i, 560 + 60 * (i % 2), 40, abs(math.sin(t * 5 + i)), 45, (1, 1, 1), (.7, .8, .8)) for i in range(5)]
    else:
        w = t - b; pl(c, "office", t, w, 4, lambda: (act(c, GOLU, 420, 1010, .60, t, OFFC, **{**MOOD["happy"], **Q.chest_n(GOLU, t), **Q.rest_f(t)}), fig(c, FLATTER, 1010, 1020, 1.50, t, 0, sway=.8), [fig(c, QUEUE[(i * 5) % 6], 1430 + 150 * i, 1020, 1.22, t, i + 2, True) for i in range(4)]), (1.05, 1.14), 960, 590)


@shot(41)
def e41(c, t, u, d):                                            # the same man, now sweet as sugar
    a = T(41, "लड़का") - .1
    pl(c, "office", t, u, d, lambda: (man(c, GOLU, 1700, 1250, 1.36, t, "happy", Q.rest(t), col=OFFC, flip=True, look=(.6, 0)), man(c, MUK, 490, 1250, 1.46, t, "greed", Q.chest_n(MUK, t), Q.give_f(t, lv(t), -6), say=41, col=OFFC, look=(.6, 0), smile=1, lean=4)), (1.06, 1.14), 960, 570, 4); k = pop(t, a)
    if k > .03:                                                 # a diamond
        c.save(); c.translate(1080, 300); c.scale(1.5 * k, 1.5 * k); P_ = [(-110, -30), (-60, -86), (60, -86), (110, -30), (0, 100)]; c.move_to(*P_[0]); [c.line_to(*p) for p in P_[1:]]; c.close_path(); c.set_source_rgb(.62, .88, 1); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(8); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        for p, q in (((-110, -30), (110, -30)), ((-60, -86), (-36, -30)), ((60, -86), (36, -30)), ((-36, -30), (0, 100)), ((36, -30), (0, 100))):
            c.move_to(*p); c.line_to(*q); c.set_line_width(5); c.stroke()
        c.restore(); [star_(c, 1080 + 230 * math.cos(i * 1.6), 300 + 150 * math.sin(i * 1.6), 30, abs(math.sin(t * 5 + i)), 45, (1, 1, 1), (.6, .8, .9)) for i in range(4)]


@shot(42)
def e42(c, t, u, d):
    a = T(42, "काका") - .1
    pl(c, "office", t, u, d, lambda: man(c, GOLU, 640, 1260, 1.50, t, "happy", Q.rest_n(t), Q.hold_f(t, 1160, 150, lambda s: thing(s, REDBOOK, 60, -40, 1.05, -8)), say=42, col=OFFC, look=(.5, .2), smile=1), (1.07, 1.16), 940, 565, 5); k = pop(t, T(42) - .05); c.save(); c.translate(1480, 330); c.rotate(.04); cal(c, 0, 0, .92 * k, "कल", "पक्का!", (.16, .42, .26), 150); c.restore(); n20(c, 1600, 850, 1.25 * pop(t, a), -5)


@shot(43)
def e43(c, t, u, d):                                            # tomorrow never came
    a = T(43, "कभी") - .1; q = max(0, t - a); sky(c, (.05, .05, .08), (.11, .10, .14)); y = 480 + 900 * q * q; c.save(); c.translate(960 + 90 * math.sin(q * 5), y); c.rotate(.5 * math.sin(q * 4) + .03 * math.sin(t * 2)); cal(c, 0, 0, 1.45, "कल", "पक्का!" if False else "...", (.30, .30, .34), 230); c.restore()
    for i in range(16):
        v = (t * .16 + i / 16) % 1; c.arc((i * 263) % 1920 + 30 * math.sin(t + i), 1100 * v, 3 + (i % 3), 0, 7); c.set_source_rgba(.8, .8, .85, .35); c.fill()


@shot(44)
def e44(c, t, u, d):                                            # all of it gone
    a, b, e = T(44, "Company") - .1, T(44, "Office") - .1, T(44, "और हीरा") - .1
    def go():
        act(c, GOLU, 760, 1010, .60, t, (.10, .10, .16, .20), **{**MOOD["sad"], **Q.rest(t), "look": (.4, .4)})
        if t > e:
            q = (t - e) / 2.4; fig(c, FLATTER, mix(1200, 2300, q), 1020 - 6 * abs(math.sin(t * 8)), 1.45, t, 0, True, sway=.6)
        else:
            fig(c, FLATTER, 1200, 1020, 1.45, t, 0, sway=.5)
    pl(c, "office", t, u, d, go, (1.10, 1.04), 960, 580, 0, .72); dusky(c, .22, (.04, .05, .14))
    k = pop(t, a - .5); q = max(0, t - a); c.save(); c.translate(560, 190 + (1000 * q * q if q else 0)); c.rotate(.9 * q); chip(c, "Company", 0, 0, k, (.12, .32, .20), 120, "#ffe27a", 0); c.restore(); q = max(0, t - b); c.save(); c.translate(1240, 190 + 1000 * q * q); c.rotate(-.9 * q); chip(c, "Office", 0, 0, k, BLUE, 120, "#ffffff", 0); c.restore()


@shot(45)
def e45(c, t, u, d):                                            # one dark thought, two seconds
    a = T(45, "और मन") - .1
    pl(c, "petrol:street", t, u, d, lambda: (fog(c, t, .16, 820), act(c, GOLU, 780, 990, .60, t, (.03, .04, .16, .34), **{**MOOD["sad"], **Q.rest(t), "look": (.8, 0)}), thing(c, PADLOCK, 1205, 720, .52, 3 * math.sin(t * .8))), (1.06, 1.30), 960, 620, 0, .82); q = ez(t, a, a + .8); dusky(c, .34 * q, (.10, .01, .03)); k = pop(t, a + .2); think(c, 1330, 280, k, lambda: tt(c, "...", 260, 0, 4, 1, 0, "#5a0a0a", "#ffffff"), 860, 420, 190) if k > .03 else None


@shot(46)
def e46(c, t, u, d):                                            # the notebook stops him
    a, b = T(46, "वहाँ...") - .1, T(46, "काका।") - .1
    if t < b:
        pl(c, "petrol:street", t, u, 4, lambda: man(c, GOLU, 640, 1280, 1.62, t, "sad", Q.belly_n(GOLU, t, 0), Q.rest_f(t) if t < a else Q.hold_f(t, 1090, 130, lambda s: thing(s, REDBOOK, 60, -40, 1.1, -8)), col=(.04, .05, .18, .28), look=(.4, .5) if t > a else (.7, 0), tears=1 if t > a else 0), (1.12, 1.24), 930, 555, 7, .8)
    else:
        w = t - b; pl(c, "petrol:street", t, w, 4, None, (1.3, 1.34), 960, 620, 10, .6); light(c, GLOW, 960, 520, 12, .6); page_(c, 960, 580, 1.02 + .02 * w, (("काका", 1, "#1a2f7a"), ("₹20", 1, "#1a2f7a"), ("एक दिन लौटाने हैं", 1, "#7a1010")), "एहसान की कॉपी", 1080)


@shot(47)
def e47(c, t, u, d):                                            # he turns, and at home it rings
    a = T(47, "और घर पर...") - .1
    if t < a:
        x, p, g = run(960, 60, T(47) - .2, a + .6, t, .56, 22.0); pl(c, "petrol:street", t, u, 3, lambda: (fog(c, t, .16, 820), act(c, GOLU, x, 990, .56, t, (.03, .04, .16, .28), **{**MOOD["calm"], **p, **Q.rest_n(t), **Q.rest_f(t), "flip": True})), (1.10, 1.05), 900, 610, 0, .85)
    else:
        w = t - a; pl(c, "truck:room", t, w, 3, lambda: (light(c, GLOW, 960, 600, 9, .45), thing(c, TABLE_, 960, 950 - TABLE_.get_height() / 4 * 1.5, 1.5), ringing(c, t, 960, 950 - TABLE_.get_height() / 2 * 1.5 + 14, 1.05)), (1.06, 1.34), 960, 600); tt(c, "ट्रिंग ट्रिंग!", 170, 960, 190, pop(t, a + .1), 3 * math.sin(t * 20), "#ffffff", "#7a1010")


@shot(48)
def e48(c, t, u, d):
    a = T(48, "बस") - .1
    pl(c, "truck:room", t, u, d, lambda: man(c, GOLU, 660, 1270, 1.56, t, "cry" if t > a else "calm", Q.phone_arm(GOLU, t, recv), Q.rest_f(t), col=ROOMY, look=(.5, .1), tears=2 if t > a else 0, smile=.5 if t > a else 0), (1.10, 1.24), 930, 555, 6); k = pop(t, T(48, "पैसों") - .1) * (1 - ez(t, a - .05, a)); bubble(c, "पैसे चाहिए?", 1370, 330, k, 1, 120) if k > .03 else None; k = pop(t, a); bubble(c, "बस बता देना।", 1370, 330, k, 1, 120) if k > .03 else None; chip(c, "जीजा", 1500, 600, pop(t, T(48) - .05), GREEN, 110, "#ffffff", 3)


# ---------- 6. eighteen rupees
@shot(49)
def f49(c, t, u, d):                                            # hired, fired, hired, fired
    m = [T(49, "नई नौकरी") - .1, T(49, "दिसंबर") - .1, T(49, "अगले") - .1, TN(49, "दिसंबर", 2) - .1]; paper(c, t, ((.08, .10, .18), (.20, .24, .40)))
    for i, (x, y) in enumerate(((480, 330), (480, 760), (1440, 330), (1440, 760))):
        k = pop(t, m[i]); g = i % 2 == 0
        if k > .03:
            c.save(); c.translate(x, y); c.rotate((-.03, .03, .02, -.04)[i]); c.scale(k, k); box(c, -390, -140, 780, 280, 22, (.93, .97, .90) if g else (.98, .90, .88), INK, 8); word(c, txt("नई नौकरी" if g else "छूट गई", 130, "#14502a" if g else "#7a1010", "#ffffff", 0), -70, 6); tick(c, 285, 10, 1.7, (.10, .60, .28), ez(t, m[i] + .15, m[i] + .4)) if g else cross_(c, 290, 0, 62, ez(t, m[i] + .15, m[i] + .4), 24); c.restore()
    for i, x in ((1, 480), (3, 1440)):
        chip(c, "दिसंबर", x, 590, pop(t, m[i]), (.16, .28, .52), 84, "#ffffff", -4)


@shot(50)
def f50(c, t, u, d):
    pl(c, "teastall", t, u, d, lambda: (man(c, GOLU, 640, 1260, 1.52, t, "sad", Q.rest_n(t), Q.hold_f(t, 1140, 130, lambda s: n20(s, 128, -44, .90, -6)), col=FOGC, look=(.5, .3)), breath(c, t, 790, 520, 1.0)), (1.08, 1.20), 930, 565, 6); tt(c, "आख़िरी ₹20", 170, 1390, 240, pop(t, T(50, "आख़िरी") - .1), 2, "#ffffff", NOTEXT)


def coldwind(c, t, a=.5):
    for i in range(14):
        y = 80 + 72 * i + 20 * math.sin(i); x = (t * 900 * (1 + .2 * (i % 3)) + i * 417) % 2700 - 400; c.move_to(x, y); c.curve_to(x + 90, y - 16, x + 180, y + 18, x + 300, y); c.set_source_rgba(1, 1, 1, a * .5); c.set_line_width(4); c.stroke()


@shot(51)
def f51(c, t, u, d):                                            # the woman without a sweater
    a, b = T(51, "बर्फ़") - .1, T(51, "और चाय") - .1; s = 3 * math.sin(t * 46)
    if t < b:
        pl(c, "teastall", t, u, 4, lambda: (thing(c, LBENCH, 1250, 890, 1.0), fog(c, t, .22, 760), man(c, GOLU, 560, 1260, 1.46, t, "sad", Q.rest_n(t), Q.hold_f(t, 1130, 120, lambda s_: thing(s_, TEA_G, 34, -64, 1.0, 0)), col=FOGC, look=(.6, 0)), breath(c, t, 700, 540, 1.0)), (1.06, 1.14), 940, 575, 3); coldwind(c, t, .8 * ez(t, a, a + .4))
    else:
        w = t - b; pl(c, "teastall", t, w, 4, lambda: (fog(c, t, .2, 760), act(c, DID, 1040 + s, 1000, .60, t, FOGC, **{**MOOD["sad"], **Q.chest_n(DID, t), **Q.rest_f(t), "look": (-.2, .3)}), breath(c, t, 1080, 420, .8, 1.3)), (1.10, 1.34), 1040, 590); coldwind(c, t, .7)


@shot(52)
def f52(c, t, u, d):
    pl(c, "teastall", t, u, d, lambda: (act(c, DID, 1500 + 3 * math.sin(t * 46), 1010, .56, t, FOGC, **{**MOOD["sad"], **Q.chest_n(DID, t), **Q.rest_f(t), "flip": True}), man(c, GOLU, 640, 1270, 1.56, t, "worry", Q.rest_n(t), Q.rest_f(t), col=FOGC, look=(.8, 0)), breath(c, t, 800, 510, 1.0)), (1.08, 1.18), 940, 565, 4)


@shot(53)
def f53(c, t, u, d):                                            # tea for two rupees, a note of twenty
    a, b = T(53, "उसने") - .1, T(53, "और चुपचाप") - .1
    if t < b:
        pl(c, "teastall", t, u, 4, None, (1.9, 2.0), 520, 470, 9, .9); c.rectangle(-10, 700, 1940, 400); g = cairo.LinearGradient(0, 700, 0, 1080); g.add_color_stop_rgb(0, .52, .36, .22); g.add_color_stop_rgb(1, .34, .22, .13); c.set_source(g); c.fill(); c.rectangle(-10, 700, 1940, 12); c.set_source_rgb(*INK[:3]); c.fill()
        thing(c, TEA_G, 620, 560, 1.7); steam(c, t, 620, 330, 1.2, 7); chip(c, "₹2", 360, 250, pop(t, T(53, "दो") - .1), GREEN, 170, "#ffffff", -4); q = ez(t, a, a + .6); back = ez(t, a + .9, a + 1.5)
        if t > a - .3:
            n20(c, mix(2100, 1240, q), 760, 1.35, -4); arm_(c, mix(2300, 1420, q) + 900 * back, mix(600, 690, q) - 60 * back, 1.75, 98, GOLU, "fore_open", 1200, (.80, .53, .34))
    else:
        w = t - b; x, p, g_ = run(900, 1700, b - .1, b + 2.4, t, .56, 22.0); pl(c, "teastall", t, w, 2.4, lambda: (fog(c, t, .2, 780), act(c, GOLU, x, 1000, .56, t, FOGC, **{**MOOD["calm"], **p, **Q.rest_n(t), **Q.rest_f(t)}), fog(c, t + 30, .2, 1000)), (1.05, 1.10), 1000, 590)


@shot(54)
def f54(c, t, u, d):
    pl(c, "teastall", t, u, d, lambda: (act(c, GOLU, 1600 + 30 * u, 960, .40, t, FOGC, **{**MOOD["calm"], **Q.rest(t)}), man(c, DID, 600, 1250, 1.44, t, "worry", Q.rest_n(t), Q.hold_f(t, 1120, 140, lambda s: (n20(s, 120, -84, .74, 12, "₹10", (.90, .80, .56)), n20(s, 130, -26, .74, -6, "₹8", (.72, .84, .66)))), say=54, col=FOGC, look=(.7, 0)), breath(c, t, 730, 520, .9)), (1.06, 1.14), 960, 570, 3)


@shot(55)
def f55(c, t, u, d):                                            # the same words, passed on
    a = T(55, "ये शायद...") - .1
    pl(c, "teastall", t, u, d, lambda: (man(c, GOLU, 760, 1280, 1.62, t, "warm", Q.chest_n(GOLU, t) if t > a else Q.rest_n(t), Q.give_f(t, lv(t) * .5, -8), say=55, col=FOGC, look=(-.5, 0), smile=.8), breath(c, t, 900, 500, 1.0)), (1.10, 1.24), 930, 555, 6)


@shot(56)
def f56(c, t, u, d):
    a = T(56, "वो गोलू") - .1
    pl(c, "teastall", t, u, d, lambda: man(c, DID, 820, 1300, 1.66, t, "cry", Q.chest_n(DID, t), Q.rest_f(t), col=FOGC, look=(.4, .1), tears=2, smile=.4), (1.12, 1.30), 920, 545, 7); light(c, GLOW, 900, 520, 12, .25 * ez(t, a, a + 1))


@shot(57)
def f57(c, t, u, d):                                            # empty pocket, rich man
    a = T(57, "और वो") - .1; b = T(57, "अमीर") - .1; q = ez(t, b, b + .8)
    def go():
        fog(c, t, .18, 780)
        if q > 0:
            light(c, GLOW, 960, 620, 13 * q, .8 * q)
        act(c, GOLU, 960, 985, .58, t, NITE if q < .5 else (.50, .32, .08, .14), **{**MOOD["warm" if t > a else "calm"], **Q.rest(t), "smile": 1 if t > b else .3, "look": (.2, -.4)})
    pl(c, "busstand", t, u, d, go, (1.05, 1.22), 960, 620); chip(c, "जेब: ₹0", 420, 300, pop(t, T(57, "जेब") - .1), (.10, .08, .07), 130, "#ffffff", -3); tt(c, "अमीर!", 260, 1480, 330, pop(t, b), 3, "#ffe27a", "#7a1010")


@shot(58)
def f58(c, t, u, d):                                            # and so the secret began
    a = T(58, "हर दिसंबर...") - .1; m = [a + .35 + .62 * i for i in range(5)]
    if t < a:
        pl(c, "bazaar", t, u, 4, lambda: (fog(c, t, .22, 760), giver(c, mix(500, 900, u / 4), 1010, 1.45, t, False, 1, LAMP), fog(c, t + 30, .22, 1000)), (1.05, 1.18), 940, 600)
    else:
        i = max(0, sum(1 for q in m if t > q) - 1); w = t - (m[i] if t > m[0] else a); sky(c, (.06, .06, .12), (.16, .14, .22)); light(c, GLOW, 960, 560, 11, .55); who = (DID, MUK, COP, DID, GOLU)[i]; q = ez(w, 0, .26); arm_(c, mix(200, 760, q), 600, 2.0, -90, BAD, "fore_fist", 1400); n20(c, mix(400, 960, q), 580, 1.5, -4 + 3 * i, "₹" + ("10", "10", "20", "50", "50")[i], ((.90, .80, .56), (.72, .84, .66), PINK, (.80, .72, .90), (.72, .80, .90))[i], .6)
        g = cairo.LinearGradient(0, 0, 420, 0); g.add_color_stop_rgba(0, .03, .03, .07, 1); g.add_color_stop_rgba(.42, .03, .03, .07, .92); g.add_color_stop_rgba(1, .03, .03, .07, 0); c.rectangle(-60, -60, 480, 1200); c.set_source(g); c.fill()          # he stays in the dark
        arm_(c, mix(1800, 1210, q), 640, 2.0, 92, who, "fore_open", 1400, {MUK: None, DID: None}.get(who, (.80, .53, .34))); tt(c, "दिसंबर", 150, 960, 170, 1, 0, "#ffffff", NOTEXT)


# ---------- 7. a man without a name
@shot(59)
def g59(c, t, u, d):
    a = T(59, "और गोलू...") - .1; paper(c, t, ((.10, .14, .12), (.20, .36, .26)))
    if t < a:
        for i in range(6):
            q = ez(t, T(59) + .22 * i, T(59) + .22 * i + .5); h = (90 + 110 * i) * q; box(c, 330 + 215 * i, 930 - h, 150, h + 4, 8, (.16 + .1 * (i % 2), .60, .34), INK, 6) if q > 0 else None
        c.save(); q = ez(t, T(59) + .5, T(59) + 1.9); c.move_to(330, 830); c.line_to(mix(330, 1480, q), mix(830, 220, q)); c.set_source_rgb(1, .86, .30); c.set_line_width(26); c.set_line_cap(RND); c.stroke(); c.restore()
    else:
        w = t - a; q = ez(t, a + .4, a + 1.3); light(c, GLOW, 960, 560, 13, .6)
        if q < 1:
            c.push_group(); man(c, GOLU, 900, 1290, 1.66, t, "happy", Q.rest(t), col=(0, 0, 0, 0), look=(.3, 0)); c.pop_group_to_source(); c.paint_with_alpha(1 - q)
        if q > 0:
            c.push_group(); man(c, BAD, 900, 1290, 1.66, t, "warm", Q.rest(t), col=(0, 0, 0, 0), look=(.3, 0), smile=.8); c.pop_group_to_source(); c.paint_with_alpha(q)
        for i in range(8):
            n20(c, 180 + 230 * i, (t * 260 + i * 190) % 1500 - 200, .62, 30 * math.sin(t * 2 + i), ("₹100", "₹50")[i % 2], ((.72, .80, .90), (.80, .72, .90))[i % 2])


@shot(60)
def g60(c, t, u, d):                                            # ten, fifty, a hundred
    m = [(T(60) - .1, "₹10", (.90, .80, .56)), (T(60, "पचास का हुआ।") - .1, "₹50", (.80, .72, .90)), (T(60, "सौ") - .1, "₹100", (.72, .80, .90))]; b = T(60, "कोई") - .1
    if t < b:
        sky(c, (.06, .06, .12), (.18, .16, .26)); light(c, GLOW, 960, 520, 13, .6); w, s, col = [q for q in m if t >= q[0]][-1] if t >= m[0][0] else m[0]; f = min(1, (t - w) / .25); c.save(); c.translate(960, 520); c.scale(max(.05, f), 1); n20(c, 0, 0, 3.2, -4, s, col); c.restore()
    else:
        w = t - b; pl(c, "bazaar", t, w, 3, lambda: (fig(c, COUPLE, 560, 1010, 1.45, t, 1, sway=.6), giver(c, 1180, 1010, 1.48, t, True, 0, LAMP)), (1.06, 1.14), 940, 600); k = pop(t, T(60, "नाम") - .1); bubble(c, "आपका नाम?", 620, 230, k, -1, 120) if k > .03 else None


@shot(61)
def g61(c, t, u, d):
    a = T(61, "मेरी") - .1
    pl(c, "bazaar", t, u, d, lambda: man(c, BAD, 700 + (260 * max(0, t - VO.span[61][1] + .5) if t > VO.span[61][1] - .5 else 0), 1250 - (16 * abs(math.sin(t * 9)) if t > a else 0), 1.48, t, "stun" if t < a else "happy", Q.rest_n(t), Q.point_f(t, lv(t), 70), say=61, col=LAMP, look=(.7, 0), smile=1, sweat=2, lean=6 if t > a else 0), (1.06, 1.15), 940, 570, 5); k = pop(t, a); sedan(c, 1510, 760, .62 * k, t, 1, lamp=1, col=LAMP) if k > .05 else None


@shot(62)
def g62(c, t, u, d):                                            # one name is still open
    a = T(62, "एक नाम") - .1; b = T(62, "काका।") - .1; sky(c, (.09, .06, .05), (.24, .15, .10)); light(c, GLOW, 960, 520, 13, .55); page_(c, 960, 560, 1.03 + .03 * u / d, (("काका  ₹20", 1, "#1a2f7a"), ("जीजा जी", 1, "#1a2f7a"), ("चाय वाली दीदी", 1, "#1a2f7a")), "एहसान की कॉपी", 1020, 900, -1.5)
    for i, y in enumerate((548, 732)):
        tick(c, 1390, y, 1.6, (.10, .60, .28), ez(t, T(62) + .3 + .3 * i, T(62) + .6 + .3 * i))
    k = pop(t, a)
    if k > .03:
        c.save(); c.translate(845, 368); c.rotate(-.03); c.scale(k, k * .34); c.arc(0, 0, 420, 0, 7); c.restore(); c.set_source_rgb(.90, .10, .08); c.set_line_width(16); c.stroke()


@shot(63)
def g63(c, t, u, d):                                            # he looked everywhere
    a, b, e = T(63, "पर") - .1, T(63, "शहर") - .1, T(63, "और ढाबे") - .1
    if t < a:
        x, p, g = run(200, 1300, T(63) - .3, a + .5, t, .56, 22.0); pl(c, "bazaar", t, u, 2, lambda: act(c, BAD, x, 1005, .56, t, LAMP, **{**MOOD["worry"], **p, **Q.rest_n(t), **Q.rest_f(t)}), (1.04, 1.10), 960, 600)
    elif t < b:
        w = t - a; pl(c, "busstand", t, w, 2.4, lambda: fog(c, t, .25, 800), (1.06, 1.14), 1000, 600, 0, .8); cross_(c, 1040, 600, 300, ez(t, T(63, "टूट") - .1, T(63, "टूट") + .3), 60)
    elif t < e:
        w = t - b; pl(c, "petrol:pump", t, w, 2.4, lambda: act(c, BAD, 420, 1005, .56, t, (1, .95, .8, .04), **{**MOOD["stun"], **Q.rest(t), "look": (.5, -.4)}), (1.05, 1.12), 960, 580); chip(c, "नया शहर", 1300, 200, pop(t, b + .1), BLUE, 140, "#ffffff", 3)
    else:
        w = t - e; pl(c, "truck:street", t, w, 4, lambda: (act(c, BAD, 420, 1005, .56, t, (1, .95, .8, .04), **{**MOOD["sad"], **Q.rest(t)}), fig(c, OLDMAN, 900, 1010, 1.30, t, 1, True), fig(c, COUPLE, 1240, 1010, 1.30, t, 2, True), fig(c, QUEUE[3], 1580, 1010, 1.24, t, 3, True)), (1.05, 1.12), 960, 590)
        for i, x in enumerate((900, 1240, 1580)):
            k = pop(t, e + .25 + .25 * i); chip(c, "पता नहीं", x, 250 + 70 * (i % 2), k, (.10, .08, .07), 84, "#ffffff", (-3, 3, -2)[i])


@shot(64)
def g64(c, t, u, d):                                            # a few lines in a corner
    a, b, e = T(64, "पुराने") - .15, T(64, "कल") - .1, T(64, "उधार...") - .1; q = ez(t, a, a + .9); sky(c, (.16, .13, .11), (.30, .24, .19)); z = mix(1.0, 2.35, q); c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-mix(960, 1330, q), -mix(540, 770, q)); c.rotate(-.015)
    box(c, 260, 60, 1400, 1100, 6, (.93, .91, .85), INK, 6); word(c, txt("समाचार", 150, "#1b1410", "#ffffff", 0), 960, 160); c.rectangle(300, 245, 1320, 6); c.set_source_rgb(.2, .18, .16); c.fill(); box(c, 300, 290, 700, 420, 4, (.70, .68, .63), INK, 4, 0); lines_(c, 1030, 300, 580, 9, 44, .34); lines_(c, 300, 750, 700, 7, 44, .34)
    box(c, 1080, 612, 500, 336, 4, (.97, .95, .88), INK, 5, 0); word(c, txt("पुराने ढाबे की", 54, "#1b1410", "#ffffff", 0), 1330, 656); word(c, txt("नीलामी", 80, "#7a1010", "#ffffff", 0), 1330, 734); word(c, txt("कल सुबह", 54, "#1b1410", "#ffffff", 0), 1330, 822, pop(t, b)); word(c, txt("उधार: ₹9,980", 58, "#7a1010", "#ffffff", 0), 1330, 896, pop(t, e)); c.restore()
    if t > a + .7:
        r = ez(t, a + .7, a + 1.1); c.save(); c.translate(960, 550); c.scale(1, .60); c.arc(0, 0, 690, -1.2, -1.2 + 6.3 * r); c.restore(); c.set_source_rgb(.90, .10, .08); c.set_line_width(18); c.stroke()
