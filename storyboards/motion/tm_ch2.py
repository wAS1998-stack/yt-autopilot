# Chapters 3 to 5 of the machine story: a welder with a secret mark, golden bangles, a leak at midnight. Runs inside machine_full.py.


def shop(c, t, u, d, f, z=(1.04, 1.13), cx=960, cy=570, blur=2, k=1.0, sign=None):
    def go():
        if sign:
            c.save(); c.translate(985, 108); word(c, txt(sign, 78, "#7a1010", "#ffffff", 0), 0, 0); c.restore()
        f()
    loc(c, "machine:shop", cx, cy, mix(z[0], z[1], u / d), go, 0, blur, k)


# ---------- 3. the man with the star
@shot(23)
def d23(c, t, u, d):
    a = T(23, "वो लोहे") - .1
    if t < a:
        shop(c, t, u, 3, lambda: man(c, BIR, 700, 1240, 1.42, t, "warm", Q.rest(t), col=SUN, look=(.5, 0)), (1.03, 1.10)); chip(c, "बिरजू", 1400, 210, pop(t, T(23, "बिरजू") - .05), BLUE, 140, "#ffffff", 3)
    else:
        w = t - a; shop(c, t, w, 3, lambda: (fig(c, GATE, 1400, 1010, 1.55, 0, 0, sway=0), fig(c, WELDER_, 900, 1020, 2.0, t, 0, sway=.3), spark(c, t, 1225, 640, 26, 1.0)), (1.10, 1.20), 1060, 590, 2, .82)


def steel(c, t, w=0.0, col=SILVER, dim=.0):
    metal(c, col)
    if dim:
        dusky(c, dim)


@shot(24)
def d24(c, t, u, d):                                            # every seam ends with a star
    a = T(24, "हर जोड़") - .1; b = T(24, "एक तारा।") - .15; q = ez(t, a, b - .3)
    if t < a:                                                   # the man with the odd habit
        shop(c, t, u, 3, lambda: man(c, BIR, 760, 1300, 1.72, t, "warm", Q.rest_n(t), Q.finger_f(t, .3), col=SUN, look=(.6, -.1), smile=1), (1.06, 1.16), 960, 560, 6)
        tt(c, "अजीब आदत!", 150, 1440, 190, pop(t, T(24, "अजीब") - .1), 3, "#ffe27a", "#2a1a08")
        return
    metal(c, (.50, .50, .55)); z = mix(1, 1.25, ez(t, b - .3, VO.span[24][1])); c.save(); c.translate(1330, 560); c.scale(z, z); c.translate(-1330, -560)
    seam(c, -60, 590, 1200, 560, 100, max(.02, q)); x = mix(-60, 1200, q)
    if t < b - .2:
        spark(c, t, x + 30, mix(590, 560, q), 26, 1.3) if t > a else None
    k = pop(t, b); star_(c, 1360, 556, 88, k, -90 + 4, (.72, .72, .76), (.10, .09, .11), .9 * k); c.restore()
    if b < t:
        for i in range(8):
            q = i * math.pi / 4; v = ez(t, b, b + .5); c.move_to(1330 + 150 * z * math.cos(q), 560 + 150 * z * math.sin(q)); c.line_to(1330 + (150 + 90 * v) * z * math.cos(q), 560 + (150 + 90 * v) * z * math.sin(q)); c.set_source_rgba(1, .92, .6, .9 * (1 - ez(t, b + .4, b + 1.0))); c.set_line_width(10); c.set_line_cap(RND); c.stroke()
    tt(c, "एक तारा", 190, 640, 260, pop(t, b + .15), -3, "#ffe27a", "#2a1a08")


@shot(25)
def d25(c, t, u, d):
    a = T(25, "हाथ फेरे...") - .1; q = .5 - .5 * math.cos((t - a) * 2.2) if t > a else 0; J = BIR.c["J"]["hip"]
    def go():
        fig(c, GATE, 1390, 1010, 1.75, 0, 0, sway=0); man(c, BIR, 640, 1240, 1.42, t, "calm", Q.rest_n(t), {"arm_f": {"hand": ((mix(1130, 1200, q) - 640) / 1.42 + J[0], (mix(560, 760, q) - 1240) / 1.42 + J[1]), "shape": "open"}} if t > a - .3 else Q.rest_f(t), col=SUN, look=(.7, mix(-.2, .3, q)), lid=.45 if t > a else .1)
    shop(c, t, u, d, go, (1.06, 1.18), 1000, 570, 3); tt(c, "किसका काम?", 130, 420, 112, pop(t, T(25, "किसके") - .1), -3, "#ffe27a", NOTEXT)


@shot(26)
def d26(c, t, u, d):
    a = T(26, "और उस") - .1
    shop(c, t, u, d, lambda: (fig(c, GATE, 1500, 1010, 1.45, 0, 0, sway=0), man(c, BIR, 620, 1250, 1.50, t, "calm", Q.rest_n(t), Q.finger_f(t, lv(t)), say=26, col=SUN, look=(.7, 0), lid=.30)), (1.08, 1.22), 900, 560, 5)
    chip(c, "राजू का काम", 1330, 200, pop(t, T(26, "राजू") - .1) * (t < a), BLUE, 110)
    k = pop(t, T(26, "बीवी") - .1); bubble(c, "फिर देर से आए?!", 1290, 230, k, -1, 84) if k > .03 else None


@shot(27)
def d27(c, t, u, d):
    shop(c, t, u, d, lambda: (man(c, BIR, 1590, 1240, 1.30, t, "calm", Q.rest(t), col=SUN, flip=True, look=(.6, 0)), man(c, GOLU, 540, 1240, 1.45, t, "happy", Q.belly_n(GOLU, t, 1), Q.give_f(t, lv(t)), say=27, col=SUN, look=(.7, 0), smile=1)), (1.07, 1.16), 940, 570, 4); tt(c, "जासूस?!", 190, 1040, 190, pop(t, T(27, "जासूस?") - .1), 3, "#ffe27a", "#7a1010")


@shot(28)
def d28(c, t, u, d):
    a = T(28, "टाँके") - .15
    def go():
        fig(c, LAUGHB[0], 330, 1020, 1.8, t, 1); fig(c, LAUGHG[0], 1590, 1020, 1.8, t, 2, True); fig(c, MUSCLE, 1340, 1020, 1.55, t, 3) if False else None; man(c, BIR, 960, 1240, 1.38, t, "sad", Q.rest(t), col=SUN, tears=0, look=(.2, .6))
    shop(c, t, u, d, go, (1.05, 1.14), 960, 570, 3); stamp(c, "टाँके वाला", 960, 170, t - a, -5, RED, 150)


@shot(29)
def d29(c, t, u, d):                                            # he comes nearer
    a = T(29, "वो पास") - .1; f = T(29, "कि तभी!") - .05; b = T(29, "हाथ") - .1; J = BIR.c["J"]["hip"]
    if t < a:
        moh(c, t, u, 3, lambda: (mach(c, 1290, 960, 1.15, t, 1), man(c, BIR, 520, 1240, 1.38, t, "doubt", Q.rest(t), col=SUN, look=(.7, .1))), (1.05, 1.12), 960, 570, 3)
    else:
        w = min(t, f) - a; q = ez(t, b, f)
        def go():
            mach(c, 1330, 1010, 1.75, min(t, f), 1); man(c, BIR, mix(300, 520, ez(t, a, b)), 1240, 1.45, min(t, f), "doubt", Q.rest_n(t), {"arm_f": {"up": mix(10, 68, q), "bend": mix(18, 12, q)}}, col=SUN, look=(.7, .1), still=1 if t < f else 0)
        moh(c, t, w, 3, go, (1.06, 1.22), 960, 580, 2)
        if t > f:
            dark(c, .25); tt(c, "रुको!", 200, 1050, 300, pop(t, f), -5, "#ffffff", "#7a1010")


@shot(30)
def d30(c, t, u, d):
    a = T(30, "तेरे") - .1; q = max(0, 1 - (t - T(30)) / .5)
    moh(c, t, u, d, lambda: (mach(c, 1500, 940, 1.0, t, 1), man(c, PRO, 760, 1290, 1.62, t, "angry", Q.rest_n(t), Q.point_f(t, lv(t), 60) if t < a else Q.finger_f(t, lv(t)), say=30, col=SUN, look=(.7, .1), sweat=1 if t > a else 0)), (1.12, 1.26), 940 + 12 * q * math.sin(t * 60), 550, 5)


@shot(31)
def d31(c, t, u, d):
    k = pop(t, T(31, "board") - .1)
    def go():
        mach(c, 1290, 960, 1.30, t, 1)
        if k > .03:
            c.save(); c.translate(560, 1010); c.scale(k, k); fig(c, BOARD_, 0, 0, 2.15, 0, 0, sway=0); word(c, txt("छूना मना है!", 108, "#a01010", "#ffffff", 0), 0, -420); word(c, txt("जुर्माना ₹500", 96, "#1b1410", "#ffffff", 0), 0, -285, pop(t, T(31, "500") - .15)); c.restore()
    moh(c, t, u, d, go, (1.04, 1.13), 960, 590); dusky(c, .12, (.4, .15, .05))


@shot(32)
def d32(c, t, u, d):                                            # why is it afraid of a hand
    a = T(32, "वो एक") - .1; spot(c, 960, 990, 900, .15); z = mix(1.0, 1.10, u / d); c.save(); c.translate(960, 600); c.scale(z, z); c.translate(-960, -600); sh = 5 * math.sin(t * 40) * ez(t, a, a + .3); mach(c, 1230 + sh, 1000, 1.35, t, 1)
    if t > a:
        arm_(c, mix(-300, 470, ez(t, a, a + .9)), 740, 2.0, -88, BIR, "fore_open", 1200, (.33, .33, .24))
    c.restore(); tt(c, "क्यों डरती है?", 180, 960, 230, pop(t, T(32, "क्यों") - .1), -2, "#ffe27a", "#7a1010")


# ---------- 4. two photographs and two bangles
@shot(33)
def e33(c, t, u, d):
    b, e = T(33, "पहले...") - .1, T(33, "और बाद") - .1; m = T(33, "पूरे दस") - .1
    def go():
        for x, w_, wd, hw in ((539, DAY, b, "पहले"), (1183, YDAY, e, "बाद में")):
            k = pop(t, wd)
            if k > .03:
                c.save(); c.rectangle(x - 170, 155, 340, 250); c.clip(); c.set_source_rgb(*((.60, .58, .54) if w_ is DAY else (.66, .86, .96))); c.paint(); act(c, w_, x - 6, 700, .80, .4, SUN if w_ is not DAY else (.2, .2, .2, .25), legs=False, still=0, **{**(MOOD["sad"] if w_ is DAY else MOOD["happy"]), **Q.rest(.4), "tears": 0, "look": (.3, 0)}); c.restore()
    loc(c, "machine:hall", 860, mix(420, 380, u / d), mix(1.25, 1.42, u / d), go, 0, 0, .95)
    tt(c, "पहले", 110, 560, 840, pop(t, b), 0, "#ffffff", NOTEXT); tt(c, "बाद में", 110, 1440, 840, pop(t, e), 0, "#8fd0ff", "#0c2038"); tt(c, "10 साल छोटा!", 170, 1000, 120, pop(t, m), -2, "#ffe27a", "#7a1010")


@shot(34)
def e34(c, t, u, d):
    a = T(34, "एक ही") - .1
    def go():
        for i, (f_, x) in enumerate(((OLDMAN, 230), (COUPLE, 560), (MUSCLE, 930), (OLDWOMAN, 1270), (COUPLE, 1620))):
            fig(c, f_, x, 1040 - 22 * abs(math.sin(t * 6 + i)), 1.72, t, i, x > 1200); note_(c, x + 60, 540 - 30 * abs(math.sin(t * 6 + i)), .85, 15 * math.sin(t * 5 + i), "₹")
    moh(c, t, u, d, go, (1.04, 1.13), 960, 580); tt(c, "24 परिवार!", 220, 960, 190, pop(t, T(34, "24") - .1), -3, "#ffe27a", "#7a1010")


@shot(35)
def e35(c, t, u, d):                                            # his hand in the wardrobe
    a, b = T(35, "तो उस") - .1, T(35, "और सावित्री") - .1
    if t < a:
        loc(c, "machine:hall", 960, 560, 1.08 + .02 * u, lambda: man(c, SETH, 720, 1240, 1.42, t, "worry", Q.rest_n(t), Q.shrug(t) if False else Q.give_f(t, .2), col=(.05, .06, .16, .18), look=(.5, .3)), 0, 6, .7); tt(c, "जेब ख़ाली", 150, 1380, 230, pop(t, T(35, "फँसा") - .1), 3, "#ffffff", NOTEXT)
    else:
        w = t - a; q = ez(t, b, b + .8); J = SETH.c["J"]["hip"]
        def go():
            man(c, SETH, 960, 1240, 1.36, t, "worry", Q.rest_n(t), {"arm_f": {"hand": ((mix(1370, 1300, q) - 960) / 1.36 + J[0], (mix(560, 800, q) - 1240) / 1.36 + J[1]), "shape": "open"}, "hold_f": lambda s: thing(s, BANGLES, 24, -46, .74, 0) if t > b else None}, col=(.04, .05, .18, .30), look=(.75, .2))
        bedr(c, t, w, 5, go, (1.10, 1.30), 1130, 560, 3, .62); dusky(c, .20)
        if t > b:
            light(c, GLOW, 1240, 760, 4 * q, .6 * q)


@shot(36)
def e36(c, t, u, d):                                            # thirty-five years ago
    def go():
        paper(c, 0, ((.62, .44, .26), (.86, .66, .42))); z = mix(1.02, 1.10, u / d); c.save(); c.translate(960, 560); c.scale(z, z); c.translate(-960, -560)
        man(c, YSETH, 520, 1240, 1.40, t, "warm", Q.rest_n(t), Q.give_f(t, .1, 4), col=(.6, .35, .1, .12), look=(.6, .2)); man(c, SUMY, 1400, 1240, 1.36, t, "warm", Q.rest_n(t), Q.give_f(t, .1, -6), col=(.6, .35, .1, .12), flip=True, look=(.6, .3)); thing(c, BANGLES, 960, 800, .95, 5 * math.sin(t * 1.6)); light(c, GLOW, 960, 780, 4.4, .6); c.restore()
    old_(c, go, .30); hearts(c, t, 960, 700, 8, 260, 480, 1.4, (.86, .20, .26)); tt(c, "35 साल पहले", 150, 960, 150, pop(t, T(36, "35") - .1), 0, "#ffffff", "#4a2208")


@shot(37)
def e37(c, t, u, d):
    a = T(37, "पूरे") - .1; loc(c, "machine:shop", 960, 560, 1.25, None, 0, 9, .42); fig(c, JEWELLER, 760, 1010, 2.45, t, 0, sway=.3); thing(c, BANGLES, 1130, 905, .55); k = pop(t, a)
    for i in range(6):
        note_(c, 1390 + 14 * i, 760 - 16 * i, 1.35 * pop(t, T(37) + .12 * i), -4 + 2 * i, "₹")
    tt(c, "₹90,000", 230, 1400, 330, k, 3, "#ffe27a", "#0a3018")


@shot(38)
def e38(c, t, u, d):                                            # she saw it
    a = T(38, "पर उसने...") - .1; z = ez(t, a, VO.span[38][1] + .6)
    def go():
        man(c, SAV, 960, 1260, 1.50, t, "sad", Q.rest(t), col=(.03, .04, .18, .34), look=(-.2, .5), tears=1 if t > a else 0)
        c.rectangle(-200, -200, 880, 1600); c.set_source_rgb(.13, .09, .08); c.fill(); c.rectangle(662, -200, 20, 1600); c.set_source_rgb(.28, .19, .12); c.fill()   # the door in front of her
    bedr(c, t, u, d, go, (1.02, 1.02), mix(940, 1000, z), mix(570, 540, z), 6, .50); dusky(c, .16)


# ---------- 5. midnight
@shot(39)
def f39(c, t, u, d):
    a = T(39, "और मशीन") - .1; b = T(39, "सीईईई।") - .1
    moh(c, t, u, d, lambda: (mach(c, 1080, 990, 1.45, t, .8), steam(c, t * 1.6, 1590, 760, 1.0 * ez(t, b, b + .4), 8) if t > b else None), (1.04, 1.24), mix(960, 1200, ez(t, a, b)), 590, 0, 1.0, True)
    chip(c, "शनिवार, आधी रात", 480, 160, pop(t, T(39) + .05), (.12, .16, .36), 100); tt(c, "सीईईई...", 200, 1330, 250, pop(t, b) * (1 + .03 * math.sin(t * 31)), 5, "#8fd0ff", "#0c2038")


@shot(40)
def f40(c, t, u, d):
    a = T(40, "और सुबह...") - .1
    if t < a:
        j = 2.5 * math.sin(t * 57); metal(c); seam(c, -40, 560 + j, 860, 548 + j, 92); seam(c, 1060, 552 - j, 1980, 540 - j, 92, 1, (.56, .55, .56), 3); c.move_to(840, 520); c.line_to(900, 560); c.line_to(880, 590); c.line_to(960, 545); c.line_to(1000, 600); c.line_to(1080, 530); c.line_to(1010, 520); c.line_to(950, 500); c.close_path(); c.set_source_rgb(.04, .05, .08); c.fill()
        for i in range(16):
            v = (t * 1.5 + i / 16) % 1; q = -1.57 + .9 * math.sin(i * 2.4); X, Y = 955 + 560 * v * math.cos(q), 540 + 520 * v * math.sin(q); c.save(); c.translate(X, Y); c.scale(.6 + 1.8 * v, .5 + 1.5 * v); c.translate(-100, -100); P.put(c, PUFF, 1, .7 * (1 - v)); c.restore()
        dusky(c, .34); light(c, BLUE_L, 955, 550, 5, .5); tt(c, "जोड़ खुल गया!", 160, 960, 810, pop(t, T(40, "खुल") - .1), -2, "#ffffff", "#0c2038")
    else:
        paper(c, t, ((.06, .07, .18), (.14, .16, .36))); clock(c, 560, 520, 250, 120, pop(t, a), t); tt(c, "सुबह", 180, 1340, 360, pop(t, a), 0, "#ffffff", "#0c2038"); tt(c, "महा-पैकेज!", 200, 1340, 600, pop(t, T(40, "महा-पैकेज") - .1), -3, "#ffe27a", "#7a1010")


@shot(41)
def f41(c, t, u, d):
    a = T(41, "अरे,") - .1
    moh(c, t, u, d, lambda: (mach(c, 1420, 950, 1.05, t, .8), man(c, PRO, 640, 1270, 1.55, t, "fear", Q.head_both(PRO, t) if t < a else Q.rest_n(t), *(() if t < a else (Q.give_f(t, lv(t), 10),)), say=41, col=(.03, .05, .20, .26), sweat=3, look=(.6, 0))), (1.10, 1.24), 920, 560, 4, 1.0, True)
    k = pop(t, T(41, "दो") - .1) * (t < a); clock(c, 1370, 300, 150, 120, k, t) if k > .03 else None; tt(c, "कोई टाँके वाला?", 140, 1300, 200, pop(t, T(41, "टाँके") - .1), 3, "#ffe27a", "#7a1010")


@shot(42)
def f42(c, t, u, d):
    a = T(42, "दस्तक") - .2; h = [a, a + .28, a + .56]; j = sum(9 * math.exp(-14 * (t - x)) * math.cos(70 * (t - x)) for x in h if t > x)
    loc(c, "door", 960, 540 + j, mix(1.10, 1.22, u / d), None, 0, 0, 1.0)
    for i, x in enumerate(h):
        k = pop(t, x); tt(c, "ठक!", 200, 520 + 420 * i, 260 + 50 * (i % 2), k, -8 + 8 * i, "#ffffff", "#7a1010")


@shot(43)
def f43(c, t, u, d):
    a = T(43, "और किसी") - .1
    moh(c, t, u, d, lambda: (man(c, BIR, 1460, 1240, 1.32, t, "doubt", Q.rest(t), col=(.03, .05, .20, .26), flip=True, look=(.6, 0)), man(c, PRO, 540, 1240, 1.42, t, "sly" if t < a else "angry", Q.rest_n(t), Q.hold_f(t, 1000, 150, lambda s: note_(s, 30, -40, 1.1, -8)) if t < a else Q.finger_f(t, lv(t)), say=43, col=(.03, .05, .20, .26), look=(.7, 0))), (1.06, 1.16), 960, 570, 3, 1.0, True)


@shot(44)
def f44(c, t, u, d):                                            # first the oxygen goes out
    a = T(44, "Oxygen और") - .1
    moh(c, t, u, d, lambda: (fig(c, CYL, 1400, 1010, 1.45, 0, 0, sway=0), man(c, BIR, 640, 1250, 1.50, t, "firm", Q.rest_n(t), Q.point_f(t, lv(t), 56) if t < a else Q.finger_f(t, lv(t)), say=44, col=(.03, .05, .20, .22), look=(.7, .1))), (1.07, 1.18), 960, 570, 4, 1.0, True)
    k = pop(t, a)
    if k > .03:
        tt(c, "Oxygen + आग", 120, 1130, 170, k, -2, "#ffffff", "#0c2038"); cross_(c, 1226, 166, 104, ez(t, T(44, "कभी") - .1, T(44, "कभी") + .25), 26)


def under(c, t, q, star=0.0, thumb=None):
    """The silver paint is scraped away; q: how much. Below it: rust, a seam and, at last, a star."""
    metal(c); c.save(); c.new_path()
    pts = [(560, 420), (760, 350), (1010, 380), (1260, 340), (1420, 450), (1450, 640), (1290, 760), (1040, 730), (800, 780), (600, 690), (520, 560)]; cx, cy = 985, 560
    for i, (x, y) in enumerate(pts):
        v = min(1, max(0, q * 1.5 - .5 * (i % 4) / 4)); (c.move_to if i == 0 else c.line_to)(cx + (x - cx) * v, cy + (y - cy) * v)
    c.close_path(); c.set_source_rgb(.30, .23, .20); c.fill_preserve(); c.set_source_rgb(.90, .92, .96); c.set_line_width(12 * q); c.stroke_preserve(); c.set_source_rgba(.1, .08, .08, .8); c.set_line_width(4 * q); c.stroke_preserve(); c.clip()
    if q > .05:
        seam(c, 300, 600, 900, 575, 92, 1, (.47, .42, .40)); star_(c, 1085, 566, 96, 1, -86, (.52, .47, .46), (.12, .09, .09))
        if star:
            star_(c, 1085, 566, 96, 1, -86, (1, .84, .36), (.30, .18, .04), star)
    c.restore()


@shot(45)
def f45(c, t, u, d):
    a = T(45, "चाँदी") - .1; q = .55 * ez(t, a, VO.span[45][1] + .2); v = math.sin(t * 7) * (t > a)
    c.save(); z = mix(1.0, 1.08, u / d); c.translate(985, 560); c.scale(z, z); c.translate(-985, -560); under(c, t, q); c.save(); c.translate(mix(760, 1240, .5 + .5 * v), 690 + 30 * v); c.rotate(math.radians(-28)); thing(c, SCRAPER, 0, 60, 1.5); c.restore()
    if t > a:
        for i in range(12):
            w = (t * 1.4 + i / 12) % 1; c.save(); c.translate(960 + 330 * math.sin(i * 2.1), 640 + 480 * w * w); c.rotate(i + w * 6); c.rectangle(-12, -6, 24, 12); c.restore(); c.set_source_rgba(.86, .88, .93, 1 - w * .6); c.fill()
    c.restore(); dusky(c, .36); light(c, GLOW, 985, 560, 9, .42)


@shot(46)
def f46(c, t, u, d):                                            # his thumb feels something
    a = T(46, "उसके") - .1; b = T(46, "छू") - .1; q = mix(.55, .80, ez(u, 0, d)); c.save(); z = mix(1.05, 1.20, ez(u, 0, d)); c.translate(1085, 566); c.scale(z, z); c.translate(-1085, -566); under(c, t, q)
    if t > a:
        x = mix(420, 1060, ez(t, a, b)) + 14 * math.sin((t - b) * 2.4) * (t > b); arm_(c, x, 606, 2.5, -78, BIR, "fore_open", 1300, (.33, .33, .24))
    c.restore(); dusky(c, .40); light(c, GLOW, 1000, 560, 9, .40)
    for i, w in enumerate(("छोटा", "पाँच")):
        tt(c, ("छोटा सा...", "5 कोने...")[i], 130, 460 + 1000 * i, 200, pop(t, T(46, w) - .1), 0, "#ffffff", "#0c1020")


@shot(47)
def f47(c, t, u, d):
    c.save(); z = mix(1.15, 1.55, ez(u, 0, d + .3)); c.translate(1085, 566); c.scale(z, z); c.translate(-1085, -566); under(c, t, 1.0, min(1, pop(t, T(47) - .1))); c.restore(); dusky(c, .22); light(c, GLOW, 1085, 566, 8, .7 * ez(u, 0, .4)); flash(c, u, .5, .14)


@shot(48)
def f48(c, t, u, d):
    moh(c, t, u, d, lambda: man(c, BIR, 820, 1400, 2.05, t, "stun", Q.rest(t), say=48, col=(.05, .07, .22, .20), look=(.55, .4)), (1.20, 1.36), 900, 540, 7, 1.0, True); light(c, GLOW, 1500, 1000, 9, .5); star_(c, 1480, 330, 130, pop(t, T(48, "मेरा") - .05), -90 + 6 * math.sin(t * 2), glow=.8)


@shot(49)
def f49(c, t, u, d):                                            # time turns back
    q = ez(u, 0, d); moh(c, t, u, d, lambda: man(c, BIR, 820, 1400, 2.05, t, "stun", Q.rest(t), col=(.05, .07, .22, .20), look=(.2, -.5)), (1.36, 1.50), 900, 540, 7, 1.0, True); dark(c, .30 + .35 * q); clock(c, 1500, 480, 270, -u * u * 420, pop(u, .02), None); dark(c, ez(u, d - .35, d), (.9, .8, .6))
