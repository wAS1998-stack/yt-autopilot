# Chapters 7 to 9 of the station story: twelve hundred and forty short, a hundred lanterns, one black sleeve. Runs inside ticket_full.py.
_things = cv2.imread(str(VT / "things.png"), -1)


def _piece(x0, y0, x1, y1, keep=None, drop=None):
    """A part of the object sheet, half size, without what lies outside keep or inside drop."""
    a = _things[y0:y1, x0:x1].copy()
    for q, inv in ((keep, True), (drop, False)):
        if q:
            m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(x - x0, y - y0) for x, y in q])], 255); a[..., 3] = np.where((m > 0) != inv, 0, a[..., 3]) if not inv else np.where(m > 0, a[..., 3], 0)
    from figcut import small
    return P.surf(P.grow(small(a, .5)))


_BQ = [(2440, 836), (2750, 836), (2750, 1262), (2440, 1262)]
BELLF, BELLB = _piece(2308, 755, 2888, 1417, None, _BQ), _piece(2440, 836, 2750, 1262)
BOXO = _piece(150, 783, 512, 1010)                              # the ticket box without its table
NIGHTB = (.02, .04, .20)


def eve(c, t, u, d, f=None, z=(1.05, 1.13), cx=960, cy=570, blur=0, k=1.0, back=None):
    """The station in the last light."""
    stn(c, t, u, d, f, z, cx, cy, blur, k, False, back); c.set_source_rgba(.80, .30, .08, .17); c.paint()


def nstn(c, t, u, d, f=None, z=(1.05, 1.13), cx=960, cy=570, blur=0, k=1.0, back=None):
    stn(c, t, u, d, f, z, cx, cy, blur, k, True, back)


def lamp_(c, x, y, k, t, i=0):
    """A lantern of its own."""
    fig(c, LANTERN, x, y, k, 0, 0, sway=0); light(c, GLOW, x, y - 120 * k, 4.2 * k * (1 + .06 * math.sin(t * 9 + i)), .75)


WALK = [(LANT_M, .66, .63), (LANT_W, .74, .50), (LANT_G, .14, .46), (LANT_G, .84, .60)]


def lanterns(c, t, items, v=0.0, col=STN_N, flip=False):
    """People who walk with lit lanterns: items = (figure, x, y, size)."""
    def go():
        for i, (s, x, y, k) in enumerate(items):
            fig(c, s, x, y - 9 * abs(math.sin(t * 5.4 + i * 1.3)) * (v > 0), k, t, i, flip, rot=1.4 * math.sin(t * 5.4 + i) * (v > 0))
    tint(c, go, col)
    for i, (s, x, y, k) in enumerate(items):
        w, h = s.get_width() / 2 * k, s.get_height() / 2 * k; sg = -1 if flip else 1
        for f_, px, py in ((LANT_M, .80, .16), (LANT_W, .78, .36), (LANT_G, .135, .50), (LANT_G, .955, .38)):
            if s is f_:
                light(c, GLOW, x + sg * (px - .5) * w, y - (1 - py) * h, 2.1 * k * (1 + .06 * math.sin(t * 9 + i)), .85)


# ---------- 7. the last day of the month
@shot(48)
def g48(c, t, u, d):
    a, b = T(48, "सब खेतों") - .12, T(48, "Train") - .12
    if t < a:
        eve(c, t, u, 5, lambda: (man(c, VER, 1600, 1240, 1.36, t, "doubt", Q.rest(t), col=OUTD, flip=True, look=(.6, 0)), man(c, SETH, 500, 1240, 1.42, t, "worry", Q.rest_n(t), Q.give_f(t, lv(t), -6), say=48, col=OUTD, look=(.6, 0))), (1.05, 1.13), 960, 570, 4)
    elif t < b:
        def go():
            for i, (s, x, y, k) in enumerate(((GRANNY, 330, 930, 1.1), (QUEUE[1], 1250, 900, .92), (QUEUE[4], 1500, 930, 1.0), (QUEUE[5], 620, 900, .92))):
                fig(c, s, x, y, k, t, i, i > 1, rot=(7 + 5 * math.sin(t * 3 + i)) * (-1 if i > 1 else 1))
        loc(c, "ticket:field", 960, 640, mix(1.06, 1.14, (t - a) / 2.5), go); tt(c, "फ़सल का महीना", 170, 960, 200, pop(t, a + .05), -2, "#ffffff", "#7a1010")
    else:
        wagon(c, t, t - b, 2.6, lambda: None, (1.05, 1.16)); tt(c, "ख़ाली...", 230, 960, 760, pop(t, T(48, "ख़ाली") - .05), 0, "#ffffff", NOTEXT)


@shot(49)
def g49(c, t, u, d):
    paper(c, t, ((.20, .08, .06), (.46, .20, .10))); cal(c, 640, 540, 1.40 * pop(u, .02), "आज", "30", (.80, .14, .12), 260, "आख़िरी तारीख़"); k = pop(t, T(49, "आख़िरी") - .1); tt(c, "आख़िरी", 230, 1400, 420, k, -3, "#ffffff", "#7a1010"); tt(c, "दिन!", 280, 1400, 670, k * (1 + .02 * math.sin(t * 7)), 3, "#ffe27a", "#7a1010")


@shot(50)
def g50(c, t, u, d):
    a = T(50, "गोलू") - .1; b = T(50, "तीन") - .1; n = int(min(3, max(0, (t - b) / .55 + 1))) if t > b else 0
    eve(c, t, u, d, lambda: (man(c, GOLU, 560, 1240, 1.42, t, "worry", Q.rest(t), col=OUTD, look=(.7, .5)), desk(c, t, 1120, 1230, 1.75)), (1.06, 1.18), 960, 575, 4)
    clock(c, 1540, 330, 190, 360 + u * .4, pop(u, .02), None); tt(c, str(n), 300, 1120, 330, pop(t, b + .55 * (n - 1)) if n else 0, -4, "#ffe27a", "#7a1010")


@shot(51)
def g51(c, t, u, d):
    b = T(51, "1,240") - .1
    eve(c, t, u, d, lambda: man(c, GOLU, 560, 1260, 1.54, t, "sad", Q.rest_n(t), Q.rest_f(t) if t < b else Q.give_f(t, lv(t), -6), say=51, col=OUTD, tears=0 if t < b else 1, look=(.6, .1)), (1.08, 1.18), 930, 560, 5)
    chip(c, "₹38,760", 1370, 250, pop(t, T(51, "38,760") - .05), (.10, .08, .07), 160); tt(c, "₹1,240 कम!", 200, 1370, 540, pop(t, b), 3, "#ff9d7a", "#4a0808")


@shot(52)
def g52(c, t, u, d):                                            # two hours, or the lock again
    a, b, e = T(52, "तब तक") - .1, T(52, "और स्टेशन...") - .1, T(52, "फिर") - .1
    if t < b:
        paper(c, t, ((.10, .08, .14), (.28, .18, .30))); q = ez(t, T(52, "दो घंटे") - .3, T(52, "दो घंटे") + 1.0); clock(c, 560, 540, 330, mix(360, 480, q), 1, None)
        chip(c, "अभी: 6 बजे", 1380, 260, pop(t, T(52) + .05), BLUE, 120); chip(c, "आख़िरी TRAIN: 8 बजे", 1380, 480, pop(t, T(52, "दो घंटे") - .1), RED, 100); tt(c, "₹40,000 या शर्त टूटी", 104, 1380, 740, pop(t, a), 0, "#ffe27a", NOTEXT)
    else:
        w = t - b; eve(c, t, w, 3, None, (1.10, 1.24), 1220, 560, 0, .8); q = pop(t, e); thing(c, LOCK_, 960, 470, 2.0 * q, 6 * math.sin(t * 2)); tt(c, "फिर बंद?", 220, 960, 830, q, -2, "#ffffff", "#7a1010")


@shot(53)
def g53(c, t, u, d):                                            # three strokes of the bell
    n = [T(53, "टन।") - .02, TN(53, "टन।", 2) - .02, TN(53, "टन।", 3) - .02]; a = T(53, "पुरानी") - .3
    if t < a:
        eve(c, t, u, 2, lambda: man(c, GOLU, 900, 1270, 1.52, t, "firm", Q.rest(t), col=OUTD, look=(.5, -.1)), (1.08, 1.14), 940, 560, 5)
    else:
        sw = sum(math.exp(-1.3 * (t - q)) * math.cos((t - q) * 7.2) * 13 for q in n if t > q)
        def go():
            fig(c, BELLF, 1060, 1110, 2.5, 0, 0, sway=0); c.save(); c.translate(1041, 330); c.rotate(math.radians(sw)); c.scale(2.5, 2.5); c.translate(-BELLB.get_width() / 4, -2); P.put(c, BELLB, .5); c.restore()
        eve(c, t, t - a, 6, go, (1.04, 1.10), 980, 570, 6, .85)
        for q in n:
            for i in range(3):
                v = (t - q) * .9 - i * .16
                if 0 < v < 1:
                    c.arc(1040, 560, 160 + 760 * v, 0, 7); c.set_source_rgba(1, .93, .66, .55 * (1 - v)); c.set_line_width(12); c.stroke()
        for q, x, y, r in zip(n, (390, 1620, 420), (300, 420, 740), (-8, 7, -4)):
            tt(c, "टन!", 210, x, y, pop(t, q), r, "#ffe27a", "#7a1010")


@shot(54)
def g54(c, t, u, d):                                            # nobody
    a = T(54, "कोई") - .1; q = u / d
    loc(c, "ticket:field", 960, 600, mix(1.04, 1.12, q), lambda: act(c, GOLU, 960, 1010, .44, t, (.10, .05, .16, .30), **{**MOOD["sad"], "tears": 0, **Q.rest(t), "look": (.1, -.3)})); dusky(c, .22 + .16 * q, (.05, .03, .20))
    clock(c, 1640, 230, 140, mix(360, 370, q), 1, None); tt(c, "कोई नहीं...", 180, 960, 260, pop(t, a), 0, "#ffffff", NOTEXT)
    for i in range(5):
        v = (t * .15 + i / 5) % 1; c.save(); c.translate(-80 + 2100 * v, 880 + 50 * math.sin(i * 2) - 26 * abs(math.sin(t * 3 + i))); c.rotate(t * 2 + i); c.scale(1, .5); c.arc(0, 0, 9, 0, 7); c.restore(); c.set_source_rgba(.16, .10, .12, .6); c.fill()


_rng = np.random.default_rng(11)
LIGHTS = [(985, 640, 1.0), (1240, 560, .8)] + [(float(_rng.uniform(560, 1500)), float(_rng.uniform(520, 640)), .55) for _ in range(8)] + [(float(x), float(490 + 210 * v ** 1.6 + 8 * math.sin(x)), .26 + .5 * v) for x, v in zip(_rng.uniform(120, 1800, 100), _rng.uniform(0, 1, 100))]


# ---------- 8. a hundred lanterns
@shot(55)
def h55(c, t, u, d):
    w = [T(55, "एक") - .1, T(55, "फिर दूसरी।") - .05, T(55, "फिर दस।") - .05, T(55, "फिर सौ!") - .05]
    def go():
        dusky(c, .60, (.02, .03, .16))
        for i, (x, y, k) in enumerate(LIGHTS):
            at = w[0] if i == 0 else w[1] if i == 1 else w[2] + .06 * i if i < 10 else w[3] + .012 * i
            q = pop(t, at)
            if q > .02:
                X = x + 5 * math.sin(t * 1.3 + i); Y = y + 3 * abs(math.sin(t * 2.6 + i)); light(c, GLOW, X, Y, .95 * k * q * (1 + .07 * math.sin(t * 8 + i)), .95); c.arc(X, Y, 5.5 * k * q, 0, 7); c.set_source_rgb(1, .93, .66); c.fill()
    loc(c, "ticket:field", mix(985, 960, ez(t, w[2], w[3])), mix(620, 585, ez(t, w[2], w[3])), mix(1.9, 1.03, ez(t, w[1], w[3] + .6)), go)


@shot(56)
def h56(c, t, u, d):                                            # they leave the harvest and come
    v = u * 60
    def go():
        dusky(c, .56, (.02, .03, .16)); lanterns(c, t, [(LANT_G, 420 + v, 900, .95), (LANT_M, 830 + v, 890, .95), (LANT_G, 1370 + v, 905, 1.0)], 1, (.02, .03, .16, .20)); lanterns(c, t, [(LANT_W, 150 + v * 1.3, 1030, 1.55), (LANT_G, 760 + v * 1.3, 1040, 1.55), (LANT_M, 1420 + v * 1.3, 1035, 1.55)], 1, (.02, .03, .16, .10))
    loc(c, "ticket:field", 960, 610, mix(1.05, 1.13, u / d), go)


@shot(57)
def h57(c, t, u, d):                                            # the checker behind his tree
    a = T(57, "सबसे") - .12; b = T(57, "और उसकी") - .1
    if t < a:
        nstn(c, t, u, 3.5, lambda: lanterns(c, t, [(LANT_G, 1300, 960, 1.25), (LANT_M, 900, 965, 1.25)], 0), (1.42, 1.55), 700, 610, 0, 1.0, back=lambda: act(c, VER, 405, 885, .40, t, STN_N, **{**MOOD["doubt"], **Q.rest(t)}))
    else:
        w = t - a; k = pop(t, b)
        def go():
            man(c, SHA, 700, 1240, 1.46, t, "warm", Q.rest_n(t), {"arm_f": {"up": 44 + 2 * math.sin(t * 2), "bend": 88, "shape": "fist"}, "hold_f": lambda s: (fig(s, LANTERN, 4, 262, .88, 0, 0, sway=0), light(s, GLOW, 4, 160, 4.4, .75))}, col=(.05, .05, .20, .16), look=(.5, 0), smile=.7)
        nstn(c, t, w, 5, go, (1.06, 1.18), 940, 565, 4); pass_(c, 1420, 380, .92 * k, 5 + 2 * math.sin(t * 1.4), glow=.5); tt(c, "वही पास!", 130, 1420, 680, pop(t, T(57, "वही पास") - .05), -3, "#ffe27a", "#7a1010")


@shot(58)
def h58(c, t, u, d):
    nstn(c, t, u, d, lambda: (man(c, SHA, 1540, 1240, 1.36, t, "calm", Q.rest(t), col=(.05, .05, .20, .20), flip=True, look=(.6, 0)), man(c, VER, 540, 1240, 1.44, t, "firm", Q.rest_n(t), Q.give_f(t, lv(t), -6), say=58, col=(.05, .05, .20, .16), look=(.6, 0))), (1.06, 1.14), 960, 570, 4)


@shot(59)
def h59(c, t, u, d):                                            # the line this story is about
    a = T(59, "ये") - .1; b = T(59, "स्टेशन") - .15
    nstn(c, t, u, d, lambda: (light(c, GLOW, 760, 700, 14, .35), man(c, SHA, 560, 1290, 1.62, t, "warm", Q.chest_n(SHA, t) if t < a else Q.rest_n(t), Q.rest_f(t) if t < a else Q.give_f(t, lv(t)), say=59, col=(.30, .16, .08, .10), look=(.55, 0), smile=.8)), (1.10, 1.22), 920, 550, 6)
    k = pop(t, T(59, "पास") - .1); pass_(c, 1370, 190, .62 * k, -3); tt(c, "मेरे लिए", 110, 1370, 368, pop(t, T(59, "मेरे") - .05), 0, "#ffffff", NOTEXT); tkt(c, 1370, 600, .78 * pop(t, a), 3, glow=.7); tt(c, "स्टेशन के लिए", 130, 1370, 826, pop(t, b), 0, "#ffe27a", "#7a1010")


@shot(60)
def h60(c, t, u, d):
    nstn(c, t, u, d, lambda: (light(c, GLOW, 1300, 900, 12, .4), man(c, VER, 860, 1390, 1.95, t, "warm", Q.rest(t), col=(.20, .12, .12, .12), look=(.3, .25), smile=0, tears=2, brow=(14, -9))), (1.16, 1.28), 940, 540, 8)


@shot(61)
def h61(c, t, u, d):
    a = T(61, "ये train...") - .1
    nstn(c, t, u, d, lambda: (light(c, GLOW, 1250, 900, 12, .4), man(c, SAV, 740, 1290, 1.62, t, "sad" if t < a else "firm", Q.chest_n(SAV, t), Q.rest_f(t), say=61, col=(.30, .16, .08, .10), look=(.5, 0), tears=2, smile=.1)), (1.12, 1.24), 920, 550, 6); tt(c, "रुकनी चाहिए", 156, 1420, 230, pop(t, T(61, "रुकनी") - .1), -2, "#ffffff", NOTEXT)


@shot(62)
def h62(c, t, u, d):
    a = T(62, "जेब") - .1; g = ez(t, a, a + .6)
    nstn(c, t, u, d, lambda: (light(c, GLOW, 1500, 900, 12, .4), man(c, SETH, mix(500, 700, ez(u, 0, 1.6)), 1240, 1.44, t, "firm", Q.rest_n(t), {"arm_f": {"up": mix(10, 40, g), "bend": mix(18, 92, g), "shape": "fist"}, "hold_f": (lambda s: note_(s, 60, -50, 1.0, 6, "₹100")) if g > .5 else None}, col=(.05, .05, .20, .12), look=(.6, .1), lid=.2)), (1.06, 1.16), 950, 570, 4); note_(c, 1400, 330, 2.3 * pop(t, T(62, "सौ") - .1), -5, "₹100") if t > T(62, "सौ") - .1 else None


@shot(63)
def h63(c, t, u, d):
    a = T(63, "रहने") - .1
    nstn(c, t, u, d, lambda: man(c, SETH, 820, 1300, 1.68, t, "sly" if t > a else "firm", Q.rest_n(t), Q.give_f(t, lv(t), -8), say=63, col=(.12, .08, .16, .12), look=(-.45, .05), lid=.25, smile=.5), (1.14, 1.24), 930, 550, 6)


@shot(64)
def h64(c, t, u, d):
    a = T(64, "छुट्टा") - .1; q = max(0, 1 - (t - a) / .45) if t > a else 0
    nstn(c, t, u, d, lambda: (tint(c, lambda: crowd_(c, t, (1180, 1390, 1600, 1810), 1010, 1.40, 1, None, 0, True), (.05, .05, .20, .22)), man(c, GOLU, 500, 1250, 1.46, t, "stun", Q.head_both(GOLU, t) if t > a else Q.rest(t), col=(.10, .08, .20, .12), look=(.5, 0), mouth={"open": .55 if t > a else .15, "smile": .1})), (1.07, 1.16), 950 + 10 * q * math.sin(t * 60), 570, 3); tt(c, "छुट्टा छोड़ दिया?!", 160, 1160, 180, pop(t, a), -2, "#ffe27a", "#7a1010")


@shot(65)
def h65(c, t, u, d):                                            # so near
    m = [(T(65, "39,000।") - .1, "₹39,000"), (T(65, "39,500।") - .1, "₹39,500"), (T(65, "39,900।") - .1, "₹39,900")]; a, b = T(65, "एक") - .1, T(65, "पर line...") - .1; s, w = "", 0
    for q, l in m:
        if t > q:
            s, w = l, q
    if t < b:
        nstn(c, t, u, 7, lambda: (light(c, GLOW, 640, 800, 8, .45), desk(c, t, 640, 1200, 1.7), tint(c, lambda: line_(c, t, 1050, max(1, 5 - int(u * .8)), 1090, 1.62, 200, 3), (.05, .05, .20, .22))), (1.06, 1.14), 960, 580, 3); tt(c, s, 250, 1010, 220, pop(t, w), -2, "#ffe27a", "#7a1010") if s else None; chip(c, "बस एक TICKET!", 1010, 470, pop(t, a), RED, 120, "#ffffff", 3)
    else:
        nstn(c, t, t - b, 3, lambda: (act(c, GOLU, 470, 930, .44, t, STN_N, **{**MOOD["sad"], "tears": 0, **Q.rest(t)}), tbl(c, 640, 965, .74, t, .7)), (1.10, 1.22), 900, 620); tt(c, "Line ख़त्म", 180, 1290, 260, pop(t, T(65, "ख़त्म") - .1), 0, "#ffffff", NOTEXT)


@shot(66)
def h66(c, t, u, d):                                            # a light on the rails
    q = ez(u, 0, d + .4)
    def back():
        light(c, GLOW, mix(-60, 60, q), 620, mix(2, 9, q), .85); c.move_to(-40, 640); c.line_to(1900 * q, 560); c.line_to(1900 * q, 730); c.close_path(); g = cairo.LinearGradient(0, 0, max(1, 1860 * q), 0); g.add_color_stop_rgba(0, 1, .94, .70, .62 * min(1, q * 1.6)); g.add_color_stop_rgba(1, 1, .94, .70, 0); c.set_source(g); c.fill()
    nstn(c, t, u, d, lambda: (act(c, GOLU, 800, 950, .46, t, STN_N, **{**MOOD["fear"], **Q.rest(t), "flip": True}), tbl(c, 980, 975, .74, t, .5)), (1.05, 1.18), 780, 610, back=back)


# ---------- 9. a black sleeve
@shot(67)
def i67(c, t, u, d):
    a = T(67, "आगे") - .3; q = ez(t, a, a + 1.1)
    nstn(c, t, u, d, lambda: (light(c, GLOW, 1240, 760, 13, .5), desk(c, t, 1240, 1420, 2.9)), (1.10, 1.20), 960, 600, 6)
    x = mix(-260, 720, q); note_(c, x + 110, 560, 1.5, 6, "₹100"); arm_(c, x, 590, 2.1, -82, VER, "fore_open", 1300); tt(c, "काला coat!", 150, 1380, 190, pop(t, T(67, "काले") - .05), 3, "#ffe27a", "#7a1010")


@shot(68)
def i68(c, t, u, d):
    nstn(c, t, u, d, lambda: (light(c, GLOW, 1300, 900, 12, .45), man(c, VER, 820, 1330, 1.78, t, "warm", Q.rest(t), say=68, col=(.24, .14, .10, .12), look=(.45, .15), smile=.2, brow=(10, -8))), (1.14, 1.24), 930, 545, 7)


@shot(69)
def i69(c, t, u, d):
    nstn(c, t, u, d, lambda: (light(c, GLOW, 1300, 900, 12, .45), man(c, GOLU, 800, 1300, 1.68, t, "stun", Q.rest(t), say=69, col=(.24, .14, .10, .12), look=(.45, 0), smile=.2)), (1.12, 1.20), 930, 550, 7)


@shot(70)
def i70(c, t, u, d):
    a = T(70, "आज") - .1
    nstn(c, t, u, d, lambda: (light(c, GLOW, 1300, 900, 12, .45), man(c, VER, 760, 1340, 1.80, t, "warm", Q.chest_n(VER, t) if t > a else Q.rest_n(t), Q.rest_f(t), say=70, col=(.24, .14, .10, .12), look=(.45, .1), smile=.5, tears=3 if t > a else 1, brow=(14, -9))), (1.16, 1.28), 910, 540, 7)


@shot(71)
def i71(c, t, u, d):
    a = T(71, "पूरे!") - .1
    nstn(c, t, u, d, lambda: (tint(c, lambda: fig(c, CHEER5, 1420, 1010 - 20 * abs(math.sin(t * 7)), 1.55, t, 0), (.05, .05, .20, .14)), man(c, GOLU, 350, 1250 - 14 * abs(math.sin(t * 8)), 1.44, t, "happy", {**Q.rest_n(t), **Q.fist_f(t, .8)}, col=(.20, .12, .10, .10), look=(.5, 0), smile=1)), (1.06, 1.14), 960, 570, 4); k = pop(t, T(71) - .05); light(c, GLOW, 1090, 230, 12 * k, .5); tt(c, "₹40,000", 270, 1110, 190, k * (1 + .02 * math.sin(t * 7)), -2, "#ffe27a", "#7a1010"); chip(c, "पूरे!", 830, 450, pop(t, a), GREEN, 160); confetti(c, t - a, 110) if t > a else None


@shot(72)
def i72(c, t, u, d):                                            # the whole village takes the train, and walks home
    a, b = T(72, "अगले") - .15, T(72, "और लालटेन") - .15; st = T(72, "चढ़ा।") - .1
    if t < a:
        x = 1790 + 150 * max(0, t - st) ** 1.6; nstn(c, t, u, 4.5, lambda: tbl(c, 640, 965, .74, t, .5), (1.04, 1.10), 1000, 590, back=lambda: train_(c, x, 706, 1.22, t, 2, 1 if t > st else 0, 1.0, .9, 1.0, col=(.03, .05, .22, .30)))
    elif t < b:
        def go():
            tint(c, lambda: (fig(c, CHEER5, 960, 1000, 1.45, t, 0), fig(c, KIDS_, 640, 1015, 1.0, t, 1), fig(c, OLDWOMAN, 1290, 1010, 1.5, t, 2, True)), (.30, .16, .06, .16)); [lamp_(c, x, 520, .42, t, i) for i, x in enumerate((420, 1500))]
        wagon(c, t, t - a, 2.6, go, (1.04, 1.12)); dusky(c, .16, (.03, .04, .22))
    else:
        w = t - b; v = -w * 62
        def go():
            dusky(c, .56, (.02, .03, .16)); lanterns(c, t, [(LANT_G, 560 + v, 890, .95), (LANT_M, 960 + v, 885, .95), (LANT_G, 1560 + v, 900, 1.0)], 1, (.02, .03, .16, .20), True); lanterns(c, t, [(LANT_W, 520 + v * 1.3, 1030, 1.55), (LANT_G, 1130 + v * 1.3, 1040, 1.55), (LANT_M, 1790 + v * 1.3, 1035, 1.55)], 1, (.02, .03, .16, .10), True)
            for i in range(8):                                  # they sing
                q = (t * .26 + i / 8) % 1; x, y = 380 + 170 * i + 30 * math.sin(t + i), 560 - 330 * q; c.arc(x, y, 15, 0, 7); c.set_source_rgba(1, .90, .55, math.sin(math.pi * q)); c.fill(); c.move_to(x + 13, y); c.line_to(x + 13, y - 58); c.line_to(x + 36, y - 46); c.set_line_width(6); c.stroke()
        loc(c, "ticket:field", 960, 610, mix(1.13, 1.05, min(1, w / 5)), go)
