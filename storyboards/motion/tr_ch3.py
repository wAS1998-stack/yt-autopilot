# Chapters 6 and 7 of the truck story: everything stops, a shutter goes up, a birthday passes in the night. Runs inside truck_full.py.
NCOL = (.02, .04, .18, .40)


def hwn(c, t, u, d, f=None, z=(1.04, 1.12), cx=960, cy=570, blur=0, k=1.0):
    pl(c, "highway_n", t, u, d, f, z, cx, cy, blur, k)


@shot(40)
def e40(c, t, u, d):
    sky(c, (.02, .02, .05), (.06, .06, .12)); q = min(1, u / .5); tt(c, "March 2020", 260, 960, 520, .96 + .04 * q + .02 * u / d, 0, "#ffffff", "#0a0a12", q)


@shot(41)
def e41(c, t, u, d):                                            # one voice in the dark
    a = T(41, "सब बंद।") - .1; hwn(c, t, u, d, None, (1.05, 1.14), 960, 600, 8, .7); light(c, GLOW, 960, 620, 6, .35); thing(c, RADIO_, 960, 640 + 2 * math.sin(t * 40) * (VO.loud(t) > .2), 2.3); b = T(41, "आवाज़") - .1
    for i in range(4):
        v = (t - b) * .7 - i * .22
        if 0 < v < 1.6:
            v %= 1
            for s in (-1, 1):
                c.save(); c.translate(960, 640); c.scale(s, 1); c.arc(0, 0, 330 + 330 * v, -.55, .55); c.restore(); c.set_source_rgba(1, .9, .6, .6 * (1 - v)); c.set_line_width(12); c.stroke()
    tt(c, "सब बंद", 270, 960, 210, pop(t, a), 0, "#ffffff", "#7a1010")


@shot(42)
def e42(c, t, u, d):
    a, b = T(42, "ढाबे") - .1, T(42, "और highway") - .1
    if t < a:
        pl(c, "highway", t, u, 3, None, (1.04, 1.14), 960, 560, 0, .72); dusky(c, .20, (.10, .10, .20))
    elif t < b:
        pl(c, "dhaba", t, t - a, 3, None, (1.05, 1.14), 860, 560)
    else:
        pl(c, "highway_n", t, t - b, 6, lambda: truck_(c, 1640, 955, .72, t, 0, col=NITE), (1.16, 1.02), 960, 570)
    for i in range(5):
        v = (t * .14 + i / 5) % 1; c.save(); c.translate(-80 + 2100 * v, 930 + 50 * math.sin(i * 2) - 26 * abs(math.sin(t * 3 + i))); c.rotate(t * 2 + i); c.scale(1, .5); c.arc(0, 0, 10, 0, 7); c.restore(); c.set_source_rgba(.62, .58, .50, .6); c.fill()


@shot(43)
def e43(c, t, u, d):                                            # days and nights over the same place
    m = [T(43) - .1, T(43, "एक हफ़्ता।") - .1, T(43, "एक महीना।") - .1]; v = u * (1.2 + .6 * u); n = (v % 1)
    pl(c, "highway", t, 0, 1, lambda: truck_(c, 1640, 955, .72, t, 0), (1.02, 1.02), 960, 570); q = .5 - .5 * math.cos(2 * math.pi * v); dusky(c, .72 * q, (.02, .04, .18)); y = 420 - 300 * math.sin(math.pi * (n if n < .5 else n - .5) * 2)
    if q < .5:
        light(c, GLOW, mix(100, 1820, (v % 1)), 240, 5, .9 - q); c.arc(mix(100, 1820, v % 1), 240, 60, 0, 7); c.set_source_rgb(1, .92, .55); c.fill()
    else:
        X = mix(100, 1820, (v + .5) % 1); c.arc(X, 230, 52, 0, 7); c.set_source_rgb(.95, .96, 1); c.fill()
    s, w = [(l, k) for l, k in zip(("1 दिन", "1 हफ़्ता", "1 महीना"), m) if t >= k - .01][-1]; tt(c, s, 260, 960, 500, pop(t, w), 0, "#ffffff", NOTEXT)


@shot(44)
def e44(c, t, u, d):
    a = T(44, "दिन-रात...") - .1
    def go():
        truck_(c, 2650, 960, 1.20, t, 0, col=NITE); light(c, GLOW, 560, 860, 7, .7); fig(c, WATCH, 700, 1010, 1.55, t, 0, sway=.3); light(c, GLOW, 1420, 760, 4.5, .6); tint(c, lambda: fig(c, GUARD_, 1400, 1000, 1.32, t, 1, sway=.3), (.03, .05, .22, .20))
    hwn(c, t, u, d, go, (1.05, 1.18), 860, 600); chip(c, "दिन-रात पहरा", 1300, 170, pop(t, a), (.10, .08, .07), 120)


def shutter(c, q, t, glow=1.0):
    """The rolling shutter of the eatery: q, how far it is open; warm light comes out."""
    x, y, w, h = 457, 296, 572, 356; g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, .98, .74, .36); g.add_color_stop_rgb(1, .86, .52, .22); c.save(); c.rectangle(x, y + h * (1 - q), w, h * q + 4); c.clip(); c.set_source(g); c.paint()
    for i in range(3):                                          # shelves and pots inside
        c.rectangle(x + 30, y + 90 + 80 * i, 170, 9); c.set_source_rgb(.42, .24, .12); c.fill()
        for j in range(3):
            c.arc(x + 62 + 52 * j, y + 74 + 80 * i, 17, 0, 7); c.set_source_rgb(*((.70, .72, .76), (.62, .34, .16), (.80, .66, .40))[(i + j) % 3]); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(3); c.stroke()
    c.restore()
    if q > .02:
        c.rectangle(x - 3, y + h * (1 - q) - 14, w + 6, 18); c.set_source_rgb(.30, .30, .33); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(4); c.stroke(); light(c, GLOW, x + w / 2, y + h - 30, 9 * q * glow, .55 * q); c.move_to(x, y + h + 4); c.line_to(x + w, y + h + 4); c.line_to(x + w + 260 * q, y + h + 330 * q); c.line_to(x - 260 * q, y + h + 330 * q); c.close_path(); g = cairo.LinearGradient(0, y + h, 0, y + h + 330); g.add_color_stop_rgba(0, 1, .78, .40, .40 * q); g.add_color_stop_rgba(1, 1, .78, .40, 0); c.set_source(g); c.fill()


def dhb(c, t, u, d, f=None, q=.5, z=(1.04, 1.12), cx=900, cy=560, blur=0, k=1.0):
    pl(c, "dhaba", t, u, d, lambda: (shutter(c, q, t) if q else None, f() if f else None), z, cx, cy, blur, k)


@shot(45)
def e45(c, t, u, d):
    a, b = T(45, "और तब,") - .1, T(45, "आधा") - .2
    if t < a:
        hwn(c, t, u, 4, lambda: (man(c, GOLU, 620, 1240, 1.40, t, "sad", Q.belly_n(GOLU, t), Q.rest_f(t), col=NITE, look=(.5, .4), tears=0)), (1.06, 1.12), 940, 570, 5); chip(c, "राशन ख़त्म", 1360, 260, pop(t, T(45, "ख़त्म") - .1), RED, 150, "#ffffff", 3)
    else:
        q = .52 * ez(t, b, b + .9); dhb(c, t, t - a, 5, None, q, (1.04, 1.34), 760, 520)


@shot(46)
def e46(c, t, u, d):                                            # the uncle who will not be paid
    a = T(46, "पैसे") - .1
    k = pop(t, T(46, "दाल") - .1); hold = {"arm_f": {"up": 26 + 1.5 * math.sin(t * 1.6), "bend": 92, "shape": "open"}, "hold_f": lambda s: thing(s, THALI, 70, -10, 1.0 * k, 0)}
    dhb(c, t, u, d, lambda: man(c, CHA, 700, 1250, 1.50, t, "warm" if t < a else "firm", Q.rest_n(t), hold if t < a else Q.finger_f(t, lv(t)), say=46, col=(.55, .28, .08, .10), look=(.5, 0), smile=.9 if t < a else .3), 1.0, (1.08, 1.18), 860, 570, 5); note_(c, 1650, 470, 1.6 * pop(t, a), -6, "₹"); cross_(c, 1650, 470, 118, ez(t, T(46, "कुछ") - .1, T(46, "कुछ") + .25), 30) if t > a else None


@shot(47)
def e47(c, t, u, d):
    a = T(47, "और एक") - .1
    dhb(c, t, u, d, lambda: (act(c, CHA, 420, 960, .52, t, (.55, .28, .08, .10), **{**MOOD["warm"], **Q.rest_n(t), **Q.give_f(t, .2)}), [act(c, w_, x, 990, .50, t, (.40, .20, .10, .16), **{**MOOD["warm"], **Q.rest_n(t), "arm_f": {"up": 24, "bend": 92, "shape": "open"}, "hold_f": lambda s: thing(s, THALI, 70, -10, 1.15, 0), "flip": True}) for w_, x in ((RAGB, 900), (GOLU, 1220), (MUK, 1590))] if True else None), 1.0, (1.03, 1.14), 960, 590); chip(c, "पूरा महीना", 270, 100, pop(t, T(47, "पूरा") - .05), GREEN, 92, "#ffffff", -3); tt(c, "₹0", 210, 1690, 140, pop(t, a), 3, "#ffe27a", "#7a1010")


def call_(c, t, f):
    """What the small screen shows: the yard at home."""
    c.save(); c.scale(.80, .80); c.translate(-960, -620); s, q = pic("truck:yard", 0, 1.0); c.save(); c.scale(1 / q, 1 / q); c.set_source_surface(s, 0, 0); c.paint(); c.restore(); f(); c.restore()


@shot(48)
def e48(c, t, u, d):                                            # she learns to crawl on a screen
    a = T(48, "और छोटी") - .1
    if t < a:
        hwn(c, t, u, 4, lambda: (light(c, BLUE_L, 1120, 700, 4, .7), man(c, RAGB, 640, 1240, 1.44, t, "warm", Q.rest_n(t), Q.hold_f(t, 1180, 170, lambda s: (s.save(), s.scale(1.25, 1.25), hold_phone(-8)(s), s.restore())), col=(.03, .06, .22, .26), look=(.5, .35), smile=.7)), (1.06, 1.14), 930, 570, 5)
    else:
        w = t - a; x = mix(760, 1040, ez(w, .5, 4.5)); paper(c, t, ((.06, .08, .16), (.14, .18, .32))); bigphone(c, 960, 540, 1.10, lambda: call_(c, t, lambda: fig(c, CRAWL, x, 850 - 5 * abs(math.sin(t * 6)), 1.35, t, 0, rot=2.4 * math.sin(t * 6), sway=0)), 0)


@shot(49)
def e49(c, t, u, d):
    a = T(49, "पापा के") - .1
    pl(c, "yard", t, u, d, lambda: (man(c, RAD, 500, 1230, 1.38, t, "warm", Q.rest_n(t), Q.point_f(t, lv(t), 58) if t < a else Q.give_f(t, lv(t), -4), say=49, col=SUN_, look=(.6, .3), smile=1), fig(c, CRAWL, mix(1240, 1370, u / d), 1010 - 6 * abs(math.sin(t * 6)), 1.55, t, 0, rot=2 * math.sin(t * 6), sway=0)), (1.06, 1.15), 960, 575, 4); c.save(); c.translate(1755, 740); c.rotate(.12); c.scale(.36, .36); bigphone(c, 0, 0, 1, lambda: (c.set_source_rgb(.05, .07, .18), c.paint(), act(c, RAGB, 0, 560, 1.05, t, NITE, legs=False, sh=0, **{**MOOD["warm"], **Q.rest(t), "look": (-.3, 0)}))); c.restore()


@shot(50)
def e50(c, t, u, d):                                            # and the finger stops at the glass
    a, b = T(50, "रघु") - .1, T(50, "काँच") - .1; q = ez(t, a, b); z = mix(1.25, 1.75, ez(u, 0, d)); hit = max(0, 1 - (t - b) / .5) if t > b else 0
    paper(c, t, ((.05, .06, .13), (.11, .14, .26))); bigphone(c, 1240 + 5 * hit * math.sin(t * 50), 600, z, lambda: call_(c, t, lambda: fig(c, CRAWL, mix(840, 930, ez(u, 0, 2.4)), 930 - 5 * abs(math.sin(t * 6)) * (t < a), 1.75, t, 0, sway=.4)), 0); light(c, BLUE_L, 1240, 600, 12, .18)
    X = mix(-120, 800, q) if t < b else 800 - 10 * hit; arm_(c, X, 560, 2.2, -86, RAGB, "fore_point", 1200, (.60, .24, .13))
    if t > b:
        for i in range(3):
            v = (t - b) * .9 - i * .2
            if 0 < v < 1:
                c.arc(960, 575, 30 + 260 * v, 0, 7); c.set_source_rgba(.75, .90, 1, .7 * (1 - v)); c.set_line_width(9); c.stroke()


# ---------- 7. only at night
@shot(51)
def f51(c, t, u, d):
    a, b = T(51, "पर एक") - .1, T(51, "रात में") - .1
    hwn(c, t, u, d, None, (1.05, 1.14), 960, 560, 7, .7); sheet_(c, 960, 520, 1.05 * (.98 + .02 * min(1, u * 3)), -2, 860, 700, lambda s: (word(s, txt("इजाज़त", 170, "#1f6a34", "#ffffff", 0), 0, -210, pop(t, T(51, "इजाज़त") - .1)), lines_(s, -320, -60, 640, 4, 56), tick(s, 240, 220, 2.0, (.10, .60, .28), ez(t, T(51, "मिली।") - .1, T(51, "मिली।") + .3))))
    k = pop(t, b); chip(c, "सिर्फ़ रात में", 1180, 830, k, (.08, .12, .34), 160, "#ffffff", -4); c.arc(1600, 250, 96 * k, 0, 7); c.set_source_rgb(.95, .96, 1); c.fill(); c.arc(1645, 222, 90 * k, 0, 7); c.set_source_rgb(.08, .11, .28); c.fill()


@shot(52)
def f52(c, t, u, d):
    a = T(52, "और 5") - .1; x = 1080 + 40 * u
    def go():
        truck_(c, x, 930, .62, t, 40 * u, lamp=1, col=NITE); walkers(c, t, [(TORCHMAN, 330 + 36 * u, 1010, 1.05), (TORCHMAN, 700 + 36 * u, 1020, 1.05), (TORCHMAN, 1420 + 36 * u, 1000, 1.10)], 1, (.03, .05, .20, .24)); [light(c, GLOW, X + 36 * u, Y, 3.0, .8) for X, Y in ((475, 840), (845, 850), (1575, 820))]
    pl(c, "street_n", t, u, d, go, (1.04, 1.14), 1040, 590); chip(c, "पूरी रात = 5 km", 960, 160, pop(t, a), (.08, .12, .34), 130)


@shot(53)
def f53(c, t, u, d):                                            # the one who wanted to race
    b = T(53, "वो अब") - .1; x = 720 + 30 * u
    def go():
        truck_(c, x, 930, .60, t, 30 * u, lamp=1, col=NITE); c.save(); c.translate(1500, 1008); c.scale(1, .24); c.arc(0, 0, 130, 0, 7); c.restore(); c.set_source_rgb(.10, .08, .10); c.fill(); light(c, GLOW, 1240, 900, 6, .45); X, p, g = run(980, 1230, T(53) - .2, b, t, .50, 22.0); up = {"arm_n": {"up": -8, "bend": 14}, "arm_f": {"up": 128, "bend": 10, "shape": "open"}} if t > T(53, "हाथ") - .15 else Q.rest(t); act(c, GOLU, X, 1000, .50, t, (.05, .06, .18, .14), **{**MOOD["calm" if t < b else "firm"], **p, **up})
    pl(c, "street_n", t, u, d, go, (1.05, 1.18), 1060, 600)


@shot(54)
def f54(c, t, u, d):
    pl(c, "street_n", t, u, d, lambda: (light(c, GLOW, 400, 800, 12, .35), man(c, GOLU, 840, 1300, 1.68, t, "firm", Q.rest_n(t), {"arm_f": {"up": 60 + 5 * math.sin(t * 2), "bend": 26, "shape": "open"}}, say=54, col=(.08, .08, .22, .14), look=(-.4, 0), smile=.3)), (1.12, 1.20), 930, 550, 6)


@shot(55)
def f55(c, t, u, d):
    paper(c, t, ((.10, .05, .12), (.28, .12, .26))); cal(c, 640, 540, 1.45 * pop(u, .02), "July 2020", "8", (.80, .30, .42), 320); tt(c, "पहला", 190, 1460, 430, pop(t, T(55, "8") - .1), -2, "#ffffff", NOTEXT); tt(c, "जन्मदिन", 206, 1460, 640, pop(t, T(55, "8") + .1), 2, "#ffb0c8", "#5a1030")


@shot(56)
def f56(c, t, u, d):                                            # an empty chair by the door
    b = T(56, "और दरवाज़े") - .1; q = ez(t, b, b + 1.4)
    def go():
        fig(c, CHAIR_, 1430, 930, .84 * 1.1, 0, 0, sway=0); fig(c, MUM_HOLD, 560, 960, .98, t, 0, sway=.4); fig(c, CAKE1, 900, 965, 1.15, 0, 0, sway=0); light(c, GLOW, 905, 690, 3.6 * (1 + .06 * math.sin(t * 9)), .8)
    loc(c, "truck:room", mix(800, 1330, q), mix(600, 620, q), mix(1.12, 1.75, q), go); dusky(c, .10 + .12 * q, (.06, .04, .16))


@shot(57)
def f57(c, t, u, d):
    hwn(c, t, u, d, lambda: (truck_(c, 2560, 950, 1.12, t, 0, col=NITE), light(c, GLOW, 900, 800, 8, .35), tint(c, lambda: fig(c, SITSHOE, 900, 1010, 1.45, t, 0, sway=.3), (.03, .05, .22, .18))), (1.05, 1.32), 900, 640)


@shot(58)
def f58(c, t, u, d):
    a = T(58, "अब") - .1
    hwn(c, t, u, d, lambda: (light(c, GLOW, 1300, 850, 12, .3), man(c, RAGB, 660, 1280, 1.60, t, "cry" if t > a else "sad", Q.rest_n(t), {"arm_f": {"hand": (1190, 90 + 4 * math.sin(t * 2)), "shape": "fist", "over": True}, "hold_f": lambda s: shoe_(s, 34, -8, 1.15, 4 * math.sin(t * 1.8))}, say=58, col=(.05, .06, .22, .18), look=(.5, .3), tears=2)), (1.10, 1.22), 930, 555, 6)


@shot(59)
def f59(c, t, u, d):
    hwn(c, t, u, d, lambda: (man(c, RAGB, 1580, 1240, 1.38, t, "sad", Q.rest(t), col=(.04, .06, .22, .22), flip=True, look=(.4, .5)), man(c, GOLU, 540, 1240, 1.42, t, "worry", Q.rest_n(t), Q.give_f(t, lv(t), -8), say=59, col=(.04, .06, .22, .20), look=(.6, .05))), (1.06, 1.13), 960, 570, 5)


@shot(60)
def f60(c, t, u, d):
    a = T(60, "उस") - .1
    hwn(c, t, u, d, lambda: (light(c, GLOW, 1300, 850, 12, .3), man(c, RAGB, 820, 1310, 1.74, t, "firm", Q.chest_n(RAGB, t) if t > a else Q.rest_n(t), Q.rest_f(t), say=60, col=(.05, .06, .22, .16), look=(.4, 0), tears=1 if t < a else 0)), (1.14, 1.28), 920, 545, 7)
