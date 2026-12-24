# Chapters 2 to 4: ten rupees, the auction, the wrong turn. Runs inside plane_full.py.
SIGN = txt("सेठ दीनानाथ बिरयानी", 92, "#fff3d0", "#7a2a08", 8)


def stir(t, y=250):
    return {"arm_n": {"hand": (800 + 46 * math.sin(t * 3.4), y + 16 * math.cos(t * 3.4)), "shape": "fist"}, "arm_f": {"hand": (850 + 46 * math.sin(t * 3.4), y - 10 + 16 * math.cos(t * 3.4)), "shape": "fist"}}


def ladle(c):
    c.save(); c.rotate(.25); c.rectangle(-9, -60, 18, 440); c.set_source_rgb(.62, .40, .18); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()


@shot(None)
def s10a(c, t, u, d):                                           # the little shop on the highway
    z = mix(1.02, 1.16, ez(t, .3, d))
    def go():
        word(c, SIGN, 1163, 210, .86)
        for i, (v, sp_, s, o) in enumerate(((CAR, 260, .42, -500), (BUS, 200, .52, -1500))):
            x = o + sp_ * t
            c.save(); c.translate(x, 640 - CARS[v].get_height() / 2 * s + 60); c.scale(s, s); P.put(c, CARS[v], .5); c.restore() if x < 560 else c.restore()
        r = t * 3.4                                             # he stands behind the fire and really stirs
        act(c, SETH, 1100, 700, .56, t, DAY, (.45, .95), (0, -2), .22, smile=.25, legs=False, head=9, lean=5 + 2 * math.sin(r), arm_n={"hand": (735 + 60 * math.sin(r), 300 + 14 * math.cos(r)), "shape": "fist"}, arm_f={"hand": (775 + 60 * math.sin(r), 262 + 14 * math.cos(r)), "shape": "fist"}, hold_n=ladle)
        shadow(c, 1130, 1002, 200, .4); fig(c, DEGH, 1130, stove(c, 1130, 1004, .78, t) + 8, .62, 0, 0, sway=0); steam(c, 1130, 690, t, 6, 1.0); light(c, GLOW, 1130, 970, 1.6, .30 + .08 * math.sin(t * 12))
        x, p, go_ = walk_in(1760, 1430, 1.0, 3.6, t, .53, 22)
        act(c, GOLU, x, 985, .53, t, DAY, (.5, .1), smile=.4, **{**p, "flip": True, "arm_n": {"up": 40, "bend": 96}}, hold_n=lambda q: (q.save(), q.translate(0, -30), prop(q, 0, 0, 0, .8, 0, False, [BIRYANI]), q.restore()))
    loc(c, "shop", mix(960, 1100, u / d), mix(545, 560, u / d), z, go)
    cap_card(c, "4 महीने पहले", t - .5, 3.2, 390, 330)
    if t < .5:
        dark(c, 1 - t / .5)


@shot(10, "हाईवे")
def s10b(c, t, u, d):                                           # twelve tables
    def go():
        act(c, GOLU, 800, 1030, .56, t, WARM, (.5, .5), smile=.1, lean=9, arm_n={"hand": (900 + 70 * math.sin(t * 6), 300)}, arm_f={"up": 20, "bend": 60})
        act(c, SETH, 1440, 990, .55, t, WARM, (.3, .3), flip=True, **stir(t))
    loc(c, "inside", mix(760, 980, ez(u, 0, d)), 600, mix(1.25, 1.12, u / d), go)
    chip(c, "12 table", 1340, 180, pop(u, .5), RED, 84)


@shot(10, "पर सामने")
def s10c(c, t, u, d):                                           # three bright rivals
    q = ez(u, 0, 1.0)
    loc(c, "inside", mix(960, 940, q), mix(560, 380, q), mix(1.1, 2.15, q))
    for i, (x, s) in enumerate(((430, "नई दुकान 1"), (950, "नई दुकान 2"), (1480, "नई दुकान 3"))):
        chip(c, s, x, 250 - 14 * abs(math.sin(t * 4 + i)), pop(u, 1.0 + .28 * i), ((.75, .1, .1), (.05, .5, .55), (.45, .15, .6))[i], 66, "#ffffff", (-4, 0, 4)[i])


@shot(10, "वही चावल")
def s10d(c, t, u, d):                                           # same rice, twenty rupees less
    def go():
        act(c, SETH, 940, 1190, 1.22, t, WARM, (.7 * math.sin(u * 1.4), -.1), (4, -10), sweat=1, legs=False, arm_n={"up": 6, "bend": 24}, arm_f={"up": 4, "bend": 20})
    loc(c, "inside", 940, 560, 1.12, go, 0, 5, .8)
    a, b = pop(u, .1), pop(t, T(10, "वही मसाला") - .05)             # their plate comes with its words, its price with the word for price
    for x, k, s, p, col, pk in ((330, a, "हमारी", "₹100", RED, 1), (1590, b, "उनकी", "₹80", GREEN, pop(t, T(10, "और दाम") + .1))):
        if k > .02:
            c.save(); c.translate(x, 460); c.scale(k, k); box(c, -210, -250, 420, 500, 30, CREAM, INK, 7)
            fig(c, BIRYANI, 0, 40, .72, 0, 0, sway=0); word(c, txt(s + " plate", 62, "#1b0d08", "#000000", 0), 0, -205); word(c, txt(p, 150, "#%02x%02x%02x" % tuple(int(v * 255) for v in col), "#ffffff", 5), 0, 145, pk); c.restore()
    if t > T(10, "बीस"):
        chip(c, "₹20 कम!", 1590, 760, pop(t, T(10, "बीस")), GREEN, 92, "#ffffff", -6)


@shot(11)
def s11a(c, t, u, d):                                           # where a hundred rupees goes
    paper(c, t)
    k = pop(u, .05)
    fig(c, BIRYANI, 480, 640, 1.35 * k, t, 0, sway=.4); steam(c, 480, 380, t, 6, 1.5, .3)
    word(c, txt("₹100", 170, "#ffffff", "#7a1010", 12), 480, 790, k)
    rows = [("खाना", "₹35", T(11, "क़रीब"), 35), ("staff", "", T(11, "staff"), 18), ("किराया", "", T(11, "किराया"), 16), ("gas, बिजली", "₹55", T(11, "gas"), 21)]
    x0, w, done = 930, 860, 0
    box(c, x0, 250, w, 96, 14, (.30, .22, .16), INK, 6)
    for i, (s, p, a, v) in enumerate(rows):
        q = ez(t, a, a + .35)
        col = ((.85, .35, .12), (.70, .16, .16), (.55, .14, .30), (.35, .16, .42))[i]
        if q > 0:
            c.rectangle(x0 + w * done / 100, 254, w * v / 100 * q, 88); c.set_source_rgb(*col); c.fill()
            chip(c, s, 1130, 450 + 112 * i, pop(t, a), col, 60)
            if p and i == 0:
                word(c, txt("₹35", 84, "#ffffff", "#200a06", 8), 1560, 450, pop(t, a))
        done += v
    if t > T(11, "gas") + .3:
        q = pop(t, T(11, "gas") + .3)
        c.save(); c.translate(1430, 674); c.scale(1, q); c.move_to(0, -140); c.curve_to(50, -140, 20, 0, 60, 0); c.curve_to(20, 0, 50, 140, 0, 140); c.set_source_rgb(1, .9, .7); c.set_line_width(9); c.stroke(); c.restore()
        word(c, txt("₹55", 84, "#ffffff", "#200a06", 8), 1580, 674, q)


@shot(11, "सेठ के हाथ")
def s11b(c, t, u, d):                                           # what is left in his hand
    z = mix(1.05, 1.22, u / d)
    k = pop(t, T(11, "दस") - .12)
    def go():
        act(c, SETH, 880, 1560, 2.0, t, WARM, (.45, .75), (4, -13), .28, legs=False, head=8, arm_n={"hand": (960, 100), "wrist": 0}, arm_f={"up": 4, "bend": 10}, hold_n=lambda q: coin(q, 10, -86, 66 * max(k, .02), "₹10", math.cos(min(1, k) * 6.28 * 1)) if k > .02 else None)
    loc(c, "inside", 960, 560, z, go, 0, 7, .7)


@shot(12)
def s12a(c, t, u, d):                                           # two men in an empty shop
    def go():
        act(c, GOLU, 540, 1190, 1.24, t, WARM, (.6, -.1), (4, -8), legs=False, arm_n={"up": 10, "bend": 60}, arm_f={"up": 6, "bend": 20})
        act(c, SETH, 1340, 1200, 1.36, t, WARM, (.4, .2), (3, -12), .15, say=12, legs=False, flip=True, arm_n={"up": 24 + 14 * VO.loud(t), "bend": 70}, arm_f={"up": 8, "bend": 24})
    loc(c, "inside", mix(980, 1040, u / d), 560, mix(1.08, 1.18, u / d), go, 0, 3, .85)


@shot(12, "लोग मुझे")
def s12b(c, t, u, d):                                           # they are forgetting me
    def go():
        act(c, SETH, 900, 1600, 2.1, t, WARM, (.5, mix(-.1, .6, ez(u, .8, 2))), (2, -15), .22, say=12, legs=False, head=mix(0, 8, ez(u, .8, 2)), arm_n={"up": 4, "bend": 16}, arm_f={"up": 4, "bend": 16})
    loc(c, "inside", 960, 540, mix(1.1, 1.25, u / d), go, 0, 8, .6)


@shot(13)
def s13a(c, t, u, d):
    def go():
        act(c, GOLU, 960, 1170, 1.25, t, WARM, (.4, 0), (5, -2), smile=.6, legs=False, arm_n={"up": 22, "bend": 118}, arm_f={"up": 10, "bend": 60}, hold_n=lambda q: (q.save(), q.translate(0, -40), prop(q, 0, 0, 0, .62, 0, False, [BIRYANI]), q.restore()))
    loc(c, "inside", 960, 560, mix(1.05, 1.14, u / d), go, 0, 5, .9)
    chip(c, "Golu  •  manager", 1400, 330, pop(u, .25), (.10, .33, .62), 72, "#ffffff", 4)


@shot(13, "पहले इसी")
def s13b(c, t, u, d):                                           # he once mended tyres here
    r = t * 1.6
    def go():
        c.save(); c.translate(1130, 860); c.rotate(r); c.scale(.86, .86); c.translate(-BIGTYRE.get_width() / 4, -BIGTYRE.get_height() / 4); tint(c, lambda: P.put(c, BIGTYRE, .5), MEM); c.restore()
        act(c, GOLU, 800, 1000, .56, t, MEM, (.6, .5), smile=.2, lean=24, near=(38, 66), far=(-10, 74), arm_n={"hand": (1050 + 26 * math.sin(t * 9), 380 + 22 * math.cos(t * 9)), "shape": "fist"}, arm_f={"hand": (980, 250)})
    loc(c, "street", mix(900, 1000, u / d), 700, mix(1.3, 1.42, u / d), go)
    dark(c, .10, (.6, .35, .1))


@shot(13, "रिश्तेदार")
def s13c(c, t, u, d):                                           # and his relatives still laugh
    def go():
        fig(c, LAUGH2, 1700, 1080, 1.7, t * 2, 2, flip=True, sway=2)
        act(c, MUK, 1240, 1170, 1.15, t, DAY, (.5, .1), (9, 4), .25, legs=False, flip=True, head=-6 + 4 * math.sin(t * 11), mouth={"open": .55 + .4 * abs(math.sin(t * 11)), "wide": 1.1, "smile": .8}, arm_n={"hand": (690, 285 + 12 * math.sin(t * 11))}, arm_f={"hand": (1045 + 14 * math.sin(t * 5), 120), "shape": "point"})
        act(c, GOLU, 520, 1160, 1.12, t, DAY, (.2, .8), (3, -14), .30, legs=False, head=11, arm_n={"up": 4, "bend": 18}, arm_f={"up": 4, "bend": 14})
    loc(c, "shop", 900, 560, 1.12, go, 0, 4)
    bubble(c, "ए puncture वाले!", 1080, 180, pop(u, .5), 1)


@shot(13, "ये बात")
def s13d(c, t, u, d):                                           # remember this
    dark(c, 1, (.05, .03, .04))
    light(c, GLOW, 960, 500, 7 + .4 * math.sin(t * 3), .55)
    c.save(); c.translate(960, 480); c.rotate(t * .5); k = mix(1.5, 1.95, ez(u, 0, d)); c.scale(k, k); c.translate(-BIGTYRE.get_width() / 4, -BIGTYRE.get_height() / 4); P.put(c, BIGTYRE, .5); c.restore()
    word(c, txt("याद रखना...", 120, "#ffe27a", "#140a06", 12), 960, 850, pop(u, .2))


# ---------- 3: the auction
def hall(c, t, cx, cy, z, front=None, laugh=0.0, blur=0):
    def go():
        fig(c, HAMMER, 330, 742, .78, t, 0, rot=-3 * laugh)
        for i, (s, x, k, f) in enumerate(((LAUGH2, 760, .92, False), (POINTER, 1010, .95, False), (LAUGH1, 1290, .92, True))):
            j = laugh * abs(math.sin(t * 13 + i))
            fig(c, s, x, 930 - 12 * j, k, t * (1 + laugh), i, f, rot=2 * laugh * math.sin(t * 11 + i))
        if front:
            front()
    loc(c, "auction", cx, cy, z, go, 0, blur)


@shot(14, None, -.55)
def s14a(c, t, u, d):
    def front():
        for w_, a, k, y in ((GOLU, -120, .52, 1040), (SETH, 130, .55, 1050)):
            x, p, g = walk_in(1500 + a, 960 + a, T(14) - .9, T(14) + 2.4, t, k, 24)
            act(c, w_, x, y, k, t, DAY, (.5, -.1), **{**p, "flip": True})
    hall(c, t, mix(1160, 900, ez(u, 0, 3)), 620, mix(1.25, 1.08, ez(u, 0, 3)), front, .15)


@shot(14, "एक retired")
def s14b(c, t, u, d):
    q = ez(u, 0, 1.2)
    loc(c, "auction", mix(1300, 1560, q) - 36 * u / d, mix(540, 500, q), mix(1.3, 2.18, q) + .34 * u / d, lambda: birds(c, t, 1330, 292, 6, .55))
    a, b = T(14, "Engine"), T(14, "पंख")
    for s, y, w_ in (("Engine", 230, a), ("पंख", 400, b)):
        k = pop(t, w_)
        chip(c, s + " नहीं", 420, y, k, RED, 96, "#ffffff", -3)
    chip(c, "retired जहाज़", 1400, 180, pop(u, .5) * (t < a), (.10, .33, .62), 80)


@shot(15)
def s15a(c, t, u, d):                                           # others weigh it
    def go():
        fig(c, LAUGH1, 560, 1080, 1.75, t, 0); fig(c, POINTER, 1180, 1080, 1.75, t, 2)
    loc(c, "auction", 900, 600, mix(1.05, 1.12, u / d), go, 0, 4)
    bubble(c, "कबाड़! कितने किलो?", 800, 170, pop(u, .15), -1)


@shot(15, "सेठ ने")
def s15b(c, t, u, d):                                           # he counts seats
    q = ez(u, .5, 1.1)
    def go():
        act(c, SETH, 760, 1600, 2.1, t, DAY, (.6, -.35), (8, -2), .05, legs=False, smile=.25, arm_n={"up": 4, "bend": 16}, arm_f={"up": 4, "bend": 16})
    loc(c, "auction", 1000, 540, 1.15, go, 0, 7)
    if q > 0:
        r = mix(0, 1300, q)
        c.save(); c.arc(1250, 420, r, 0, 7); c.clip()
        def seats():
            for i, x in enumerate((480, 1040, 1610)):
                chip(c, str((i + 1) * 4), x, 400, pop(u, 1.1 + .25 * i), GREEN, 66)
        loc(c, "cabin", mix(900, 1040, u / d), 500, 1.16, seats)
        c.restore()
        c.arc(1250, 420, r, 0, 7); c.set_source_rgba(1, .92, .6, .9 * (1 - q)); c.set_line_width(16); c.stroke()


@shot(16)
def s16a(c, t, u, d):                                           # the last bid
    h = ez(u, .1, .45)
    def go():
        fig(c, HAMMER, 330, 742, .78, t, 0)
        act(c, GOLU, 780, 1180, 1.02, t, DAY, (.6, -.3), (12, -6), wide=1.25, legs=False, mouth={"open": .5, "wide": .8, "smile": -.3}, arm_n={"up": 10, "bend": 50}, arm_f={"up": 10, "bend": 30})
        act(c, SETH, 1200, 1180, 1.20, t, DAY, (.5, -.2), (2, -6), legs=False, flip=True, arm_n={"up": mix(10, 168, h), "bend": mix(20, 12, h)}, arm_f={"up": 4, "bend": 16})
    loc(c, "auction", 900, 560, mix(1.02, 1.10, u / d), go)
    tag(c, "₹75,00,000", 560, 250, pop(t, T(16, "75")) * (1 + .03 * math.sin(t * 6)))


@shot(16, "पूरा hall")
def s16b(c, t, u, d):
    hall(c, t, 1000, 700, mix(1.35, 1.5, u / d), None, 1.0)
    for i, (x, y) in enumerate(((400, 230), (960, 160), (1610, 190))):
        word(c, txt("हा हा हा", 90, "#ffe27a", "#5a1508", 10), x + 12 * math.sin(t * 17 + i), y, pop(u, .1 + .2 * i), (-8, 3, 9)[i])


@shot(16, "सबसे")
def s16c(c, t, u, d):
    j = abs(math.sin(t * 12))
    def go():
        act(c, MUK, 880, 1290, 1.5, t, DAY, (.4, .1), (10, 5), .35, legs=False, head=-9 + 6 * j, neck=(0, -10 * j), mouth={"open": .6 + .4 * j, "wide": 1.15, "smile": .9}, arm_n={"hand": (690, 262 - 18 * j)}, arm_f={"up": 50 + 14 * j, "bend": 84})
    loc(c, "auction", 960, 540, mix(1.05, 1.2, u / d), go, 0, 7)
    chip(c, "मुकेश  •  साला", 1440, 300, pop(t, T(16, "उनका")), (.10, .33, .62), 72, "#ffffff", 4)


@shot(17)
def s17(c, t, u, d):                                            # will you put wings in the biryani?
    f = math.sin(t * 10) * ez(t, T(17, "पंख"), T(17, "पंख") + .3)
    def go():
        act(c, SETH, 360, 1190, 1.26, t, DAY, (.6, 0), (-2, -4), .12, legs=False, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
        act(c, MUK, 1250, 1200, 1.36, t, DAY, (.5, 0), (9, 3), .15, say=17, smile=.7, legs=False, flip=True, lean=4, arm_n={"hand": (345, 80 - 130 * f), "elbow": -1}, arm_f={"hand": (1010, 90 - 140 * f)})
    loc(c, "auction", 900, 560, mix(1.05, 1.12, u / d), go, 0, 5)


@shot(18)
def s18(c, t, u, d):                                            # the bill
    paper(c, t, ((.08, .10, .17), (.15, .20, .34)))
    a, b, e, z = T(18), T(18, "उसे लाने"), T(18, "अंदर"), T(18, "कुल")
    v = 75 * ez(t, a, a + .8) + 25 * ez(t, b, b + .7) + 50 * ez(t, e, e + .8)
    for i, (w_, s, p) in enumerate(((a, "जहाज़", "₹75 लाख"), (b, "रास्ता", "₹25 लाख"), (e, "restaurant", "₹50 लाख"))):
        k = pop(t, w_)
        if k <= .02:
            continue
        x = 380 + 580 * i
        c.save(); c.translate(x, 330); c.scale(k, k); box(c, -260, -215, 520, 470, 30, CREAM, INK, 7)
        c.save(); rr(c, -236, -190, 472, 260, 16); c.clip()
        if i == 0:
            c.set_source_rgb(.62, .83, .96); c.paint(); c.translate(-240 - 20 * math.sin(t), -210); c.scale(.34, .34); P.put(c, TRUCK_NF, .5)
        elif i == 1:
            c.set_source_rgb(.62, .83, .96); c.paint(); c.rectangle(-300, 40, 700, 60); c.set_source_rgb(.35, .35, .38); c.fill(); c.translate(-250 + ((t * 60) % 60) - 30, -195); c.scale(.32, .32); truck(c, t * 300, bump=2 * math.sin(t * 15))
        else:
            c.translate(-330, -210); c.scale(.42, .42); s_, f_ = pic("cabin"); c.scale(1 / f_, 1 / f_); c.set_source_surface(s_, 0, 0); c.paint()
        c.restore()
        word(c, txt(s, 60, "#1b0d08", "#000000", 0), 0, 118); word(c, txt(p, 96, "#c4181a", "#ffffff", 4), 0, 196)
        c.restore()
    if t > z:
        shake = 10 * math.exp(-(t - z - .5) * 7) * math.sin(t * 80) if t > z + .5 else 0
        stamp(c, "₹1.5 करोड़", 960 + shake, 770, t - T(18, "डेढ़"), -4, RED, 170)
    else:
        word(c, txt(f"₹{v:.0f} लाख", 150, "#ffe27a", "#140a06", 12), 960, 760, 1)


def table(c, x0=0):
    """The table of the plate once more, in front of whoever sits behind it."""
    s, f = pic("home")
    c.save(); c.move_to(430, 748); c.line_to(556, 648); c.line_to(1372, 648); c.line_to(1482, 748); c.line_to(1482, 812); c.line_to(430, 812); c.close_path(); c.clip()
    c.scale(1 / f, 1 / f); c.set_source_surface(s, 0, 0); c.paint(); c.restore()


@shot(19, None, -.55)
def s19a(c, t, u, d):                                           # he comes home late
    x, p, g = walk_in(-160, 330, T(19) - .5, T(19) + 1.7, t, .66, 22)
    def go():
        act(c, SAV, 1180, 760, .98, t, WARM, (.2, .5), (1, -8), .2, legs=False, flip=True, arm_n={"hand": (820, 390)}, arm_f={"hand": (850, 400)})
        table(c)
        fig(c, PAPERS, 940, 735, .55, 0, 0, sway=0)
        act(c, SETH, x, 1060, .66, t, WARM, (.5, .4), (0, -11), .25, head=6, **p)
    loc(c, "home", 930, 570, mix(1.03, 1.10, u / d), go)
    cap_card(c, "उसी रात, घर", u - .2, 2.4, 1690, 130, 62)


@shot(19, "रात को")
def s19b(c, t, u, d):
    def go():
        act(c, SAV, 960, 1010, 1.55, t, WARM, (.35, mix(.7, 0, ez(t, T(19, "सब समझ"), T(19, "सब समझ") + .3))), (mix(0, 10, ez(t, T(19, "सब समझ"), T(19, "सब समझ") + .3)), -10), .08, wide=1 + .2 * ez(t, T(19, "सब समझ"), T(19, "सब समझ") + .3), legs=False, head=5, arm_n={"hand": (930, 330)}, arm_f={"hand": (980, 310)},
            hold_n=lambda q: (q.save(), q.translate(30, -40), q.rotate(.1), q.scale(.42, .42), letter(q, 0, 0, 1, "घर के काग़ज़", []), q.restore()))
    loc(c, "home", 960, 470, mix(1.2, 1.35, u / d), go, 0, 3)


@shot(19, "घर, गिरवी")
def s19c(c, t, u, d):
    loc(c, "home", 960, 760, 1.9, None, 0, 6, .7)
    k = mix(1.9, 2.1, u / max(d, .1))
    fig(c, PAPERS, 960, 800, k, 0, 0, sway=0)
    house(c, 960, 260, 1.0 * pop(u, 0), 1, u < .5)
    stamp(c, "गिरवी", 960, 640, t - T(19, "गिरवी"), -12, RED, 200)


@shot(20)
def s20a(c, t, u, d):
    def go():
        act(c, SETH, 470, 1190, 1.30, t, WARM, (.5, .3), (0, -12), .28, legs=False, head=5, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
        act(c, SAV, 1370, 1190, 1.34, t, WARM, (.5, 0), (6, -13), .05, say=20, legs=False, flip=True, arm_n={"up": 20 + 10 * VO.loud(t), "bend": 90}, arm_f={"up": 6, "bend": 30})
    loc(c, "home", 940, 540, mix(1.06, 1.14, u / d), go, 0, 3)


@shot(20, "ये जहाज़")
def s20b(c, t, u, d):
    def go():
        act(c, SAV, 960, 1530, 2.0, t, WARM, (.45, 0), (7, -15), .04, say=20, tears=2, legs=False, flip=True, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
    loc(c, "home", 960, 540, mix(1.1, 1.24, u / d), go, 0, 7)


@shot(21)
def s21(c, t, u, d):                                            # he has an answer and keeps it
    away = ez(t, T(21, "पर") - .1, T(21, "पर") + .4)
    def go():
        act(c, SETH, 900, 1600, 2.1, t, WARM, (mix(.5, -.5, away), mix(0, .5, away)), (1, -14), mix(.12, .34, away), legs=False, head=mix(0, 9, away), arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
    loc(c, "home", 960, 540, mix(1.1, 1.3, u / d), go, 0, 7, .85)
    dark(c, .6 * ez(u, d - .5, d))


# ---------- 4: the wrong turn
@shot(22, None, -.5)
def s22(c, t, u, d):
    g = (u * .7) % 1
    s, f = pic("street", 5)
    loc(c, "street", 960 + 120 * math.sin(u * .3), 500, 1.15, None, 0, 5, .75 if int(u * .7) % 2 else 1.0)
    a = math.pi * (1 - g)
    x, y = 960 + 900 * math.cos(a), 560 - 420 * math.sin(a)
    if int(u * .7) % 2 == 0:
        light(c, GLOW, x, y, 2.6, 1); c.arc(x, y, 58, 0, 7); c.set_source_rgb(1, .86, .30); c.fill()
    else:
        c.arc(x, y, 50, 0, 7); c.set_source_rgb(.95, .95, .85); c.fill(); dark(c, .25, (.02, .04, .2))
    t1 = T(22, "हज़ार") + .15
    days = 1 + int(max(0, t - t1 - .5) / .62)
    v = 5000 * ez(t, T(22, "रोज़"), t1) if days < 2 else 5000 * days
    meter(c, 960, 500, 1.25 * pop(u, .15), v, t)
    if t > T(22, "रोज़"):
        chip(c, f"दिन {days}", 960, 830, 1, RED, 76)


def road(c, t, v=420, cx0=0, z=1.0, draw=None, n="street", y=880, k=.98, img=None, cy=560):
    """The truck rolls and the village slides by behind it."""
    s, f = pic(n)
    w = 1912.0
    off = (t * v * .55 + cx0) % (2 * w)
    c.save(); cam(c, 960, cy, z)
    for i in range(-1, 3):                                       # every second picture is mirrored: the seams meet
        c.save(); c.translate(i * w - off, 0)
        if i % 2:
            c.translate(w, 0); c.scale(-1, 1)
        c.scale(1 / f, 1 / f); c.set_source_surface(s, 0, 0); c.rectangle(0, 0, w * f + 3, 1076 * f); c.fill(); c.restore()
    if draw:
        draw(-(t * v))
    c.restore()


@shot(23)
def s23a(c, t, u, d):
    def go(o):
        c.save(); c.translate(mix(-260, 300, u / d), 930 - 752 * .92); c.scale(.92, .92); shadow(c, 860, 752, 720, .4); truck(c, t * 420 / .92, bump=2 * math.sin(t * 15), img=TRUCK_NF); c.restore()
        for i in range(4):
            q = (t * 1.6 + i / 4) % 1
            c.save(); c.translate(mix(-180, 380, u / d) - 260 * q, 920 - 40 * q); s = .5 + 1.2 * q; c.scale(s, s); c.translate(-100, -100); P.put(c, PUFF, 1, .30 * (1 - q)); c.restore()
    road(c, t, 420, 200, mix(1.03, 1.09, u / d), go, cy=545)
    n = pop(t, T(23, "trailer"))
    chip(c, "26 पहिये", 380, 180, pop(u, .15), RED, 88, "#ffffff", -4)


@shot(23, "हर गाँव")
def s23b(c, t, u, d):
    def go(o):
        c.save(); c.translate(560, 900 - 752 * 1.0); shadow(c, 860, 752, 720, .4); truck(c, t * 420, bump=2 * math.sin(t * 15), img=TRUCK_NF); c.restore()
        for i, (s, x, k) in enumerate(((CROWD[BOY], 120, .92), (CROWD[BOY], 345, .80), (CROWD[BOY], 545, .86))):
            hop = abs(math.sin(t * 9 + i * 1.3)) * 40
            w_, h_ = s.get_width() / 2, s.get_height() / 2
            c.save(); c.translate(x + 20 * math.sin(t * 2 + i), 990 - hop); c.rotate(.10 + .06 * math.sin(t * 9 + i)); c.scale(k, k); c.translate(-w_ / 2, -h_); P.put(c, s, .5); c.restore()
            shadow(c, x, 996, 80, .3)
    road(c, t, 420, 900, 1.10, go, cy=580)
    bubble(c, "Uncle, ये कब उड़ेगा?", 620, 210, pop(t, T(23, "uncle")), -1, 66)


@shot(24, None, -.4)
def s24a(c, t, u, d):                                           # road closed
    q = ez(u, .3, 1.8)
    def go():
        fig(c, BARRIER, 430, 905, 1.0, 0, 0, sway=0)
        word(c, txt("रास्ता बंद", 50, "#7a1010", "#ffd23c", 2), 432, 742, 1.0)
        for x in (330, 545):
            if math.sin(t * 7) > 0:
                light(c, GLOW, x, 648, 1.3, .9)
        ray(c, 960, 1290, mix(-128, -122, math.sin(t * .8)), 1100, 330, .32)
    loc(c, "fork", mix(960, 560, q), mix(560, 640, q), mix(1.05, 1.75, q), go)
    cap_card(c, "चौथी रात", u - .3, 2.0, 1500, 160)


def bent_arrow(c, p, u, t):
    """A road arrow that draws itself and gets thinner with distance."""
    if u <= 0:
        return
    at = lambda v: tuple((1 - v) ** 3 * p[0][k] + 3 * (1 - v) ** 2 * v * p[1][k] + 3 * (1 - v) * v * v * p[2][k] + v ** 3 * p[3][k] for k in (0, 1))
    n = 40
    for col, add in (((.25, .12, .02, .9), 14), ((1, .82, .16, 1), 0)):
        L, R = [], []
        for i in range(n + 1):
            v = u * i / n
            (x, y), (x1, y1) = at(v), at(min(1, v + .01))
            d = math.hypot(x1 - x, y1 - y) or 1
            w = mix(34, 13, v) + add / 2
            nx, ny = -(y1 - y) / d * w, (x1 - x) / d * w * .7
            L.append((x + nx, y + ny)); R.append((x - nx, y - ny))
        (x, y), (x0, y0) = at(u), at(max(0, u - .03))
        d = math.hypot(x - x0, y - y0) or 1
        tx, ty, w = (x - x0) / d, (y - y0) / d, mix(84, 36, u) + add
        c.move_to(*L[0])
        for q in L[1:]:
            c.line_to(*q)
        c.line_to(x - ty * w, y + tx * w * .7); c.line_to(x + tx * w * 1.5, y + ty * w * 1.5); c.line_to(x + ty * w, y - tx * w * .7)
        for q in R[::-1]:
            c.line_to(*q)
        c.close_path(); c.set_source_rgba(*col); c.fill()


@shot(24, "Driver ने")
def s24b(c, t, u, d):                                           # and turns into the dark one
    q = ez(u, .1, d)
    def go():
        ray(c, 960, 1290, mix(-122, -58, ez(u, .1, 1.4)), 1150, 330, .36)
        bent_arrow(c, ((985, 1035), (1230, 930), (1400, 790), (1480, 615)), ez(u, .25, 1.35), t)
    loc(c, "fork", mix(700, 1470, q), mix(600, 560, q), mix(1.3, 2.0, q), go, mix(0, 2, q))


@shot(24, "उस सड़क")
def s24c(c, t, u, d):                                           # a bridge nobody measured
    x = mix(-1500, -760, ez(u, 0, d))
    def f():
        if t > T(24, "जिसकी"):
            k = ez(t, T(24, "जिसकी"), T(24, "जिसकी") + .5)
            c.set_source_rgba(1, .86, .2, k); c.set_line_width(8)
            c.move_to(1330, 694); c.line_to(1330, 694 + 262 * k); c.stroke()
            for y, s_ in ((694, 1), (694 + 262 * k, -1)):
                c.move_to(1306, y + 26 * s_); c.line_to(1330, y); c.line_to(1354, y + 26 * s_); c.stroke()
            word(c, txt("ऊँचाई ???", 92, "#ffe27a", "#140a06", 10), 1580, 830, pop(t, T(24, "जिसकी") + .3))
    bridge(c, t, mix(1100, 1000, u / d), 640, mix(1.0, 1.12, u / d), x, "n", moving=True, front=f, broken=False)


@shot(25)
def s25a(c, t, u, d):                                           # the driver looks with his torch
    q = T(25, "बोला")
    a = 30 + 5 * math.sin(t * 1.7)
    def f():
        shadow(c, 700, 1050, 150, .4)
        tint(c, lambda: fig(c, DRIVER, 640, 1060, .98, t, 1), NIGHT_)
        ray(c, 807, 600, a, 520, 90, .60); light(c, GLOW, 808, 598, .8, 1)
        dustfall(c, 1100, 690, t, .6, 6, 200, .12)
    bridge(c, t, mix(880, 960, u / d), 700, mix(1.15, 1.28, u / d), -480, "n", front=f, broken=False)
    if t > q:
        bubble(c, "निकल जाएगा सेठ!", 640, 200, pop(t, q + .2), -1, 62)


@shot(25, "एक इंच बच")
def s25b(c, t, u, d):
    gap_view(c, t, mix(44, 34, u / d), 1.15 + .08 * u / d)
    word(c, txt("1 इंच?", 130, "#ffffff", "#7a1010", 14), 1430, 480, pop(u, .15), -3)


@shot(25, "उसने अंदाज़े")
def s25c(c, t, u, d):
    def go():
        act(c, SETH, 900, 1600, 2.1, t, NIGHT_, (.55, -.5), (12, -8), .02, wide=1.18, sweat=3, legs=False, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
    loc(c, "stall@n", 960, 540, mix(1.1, 1.3, u / d), go, 0, 7)
    stamp(c, "अंदाज़ा!", 1400, 300, t - T(25, "अंदाज़े"), -8, RED, 150)


G_TOP, G_SKY, G_LOW = plate("gap", 0, 411), plate("gap", 416, 520, dark=.8), plate("gap", 525, None)


def gap_view(c, t, gap, z, x=0, cracks=0.0, h=None, dy=0.0, cx=940):
    """The finger of air between the roof of the aeroplane and the bridge."""
    c.save(); cam(c, cx, max(430 + dy, 540 / z + 30), z)
    c.save(); c.translate(-300, 380); c.scale(1.35, 1.9); pt(c, G_SKY); c.restore()
    c.save(); c.translate(-170 + x, 411 + gap + 1.4 * math.sin(t * 33)); c.scale(1.17, 1.17); tint(c, lambda: pt(c, G_LOW), (.05, .05, .22, .18)); c.restore()
    c.save(); c.translate(-60, 0); c.scale(1.07, 1.0); tint(c, lambda: pt(c, G_TOP), (.05, .05, .22, .18)); c.restore()
    if cracks:
        crack(c, C1, cracks, 9); crack(c, C2, cracks, 6); crack(c, C3, max(0, cracks - .3), 7)
    c.restore()


BOOM = T(26)


@shot(26, None, -.12)
def s26a(c, t, u, d):                                           # crash
    h = t - BOOM
    q = 34 * math.exp(-max(0, h) * 5) * (h > 0)
    c.save(); c.translate(q * math.sin(t * 91), q * math.cos(t * 77))
    gap_view(c, t, mix(26, 0, ez(u, 0, .12)), 1.32, 14 * ez(h, 0, .1), ez(h, 0, .35))
    c.save(); cam(c, 940, 440, 1.32)
    if h > 0:
        spark(c, 960, 416, t, 1, 46, 1.6); rubble(c, 940, 412, t, 1.6, 18, 700, 1300, .8); dust(c, 950, 420, h, 20, 2.0)
    c.restore(); c.restore()
    flash(c, h, 1, .12)


@shot(26, None, .72)
def s26b(c, t, u, d):
    h = t - BOOM - .72
    q = 20 * math.exp(-h * 4)
    def f():
        rubble(c, 935, 690, t, .9, 16, 180, 950, .8); dustfall(c, 935, 690, t, .9, 12, 260, .3); dust(c, 930, 700, h + .15, 18, 1.8, 3)
    bridge(c, t, mix(1000, 860, ez(u, 0, 1.6)), 650, mix(1.35, 1.0, ez(u, 0, 1.6)), -330, "n", quake_=q, front=f)


for a_ in ((("sfx100v2_loop_highway", 10, None, -.5, .5, -.3, 4.0), ("bell_01", 10, "हाईवे", 0, .25, .3), ("whoosh-slow-medium", 10, "पर सामने", -.1, .6), ("pop-medium-in", 10, "पर सामने", 1.0, .5, -.4), ("pop-medium-in", 10, "पर सामने", 1.28, .5), ("pop-medium-in", 10, "पर सामने", 1.56, .5, .4),
            ("swish-medium", 10, "वही चावल", .05, .5, -.3), ("swish-medium", 10, "वही चावल", .45, .5, .3), ("notification-failure-low", 10, "बीस", 0, .5), ("Ceramic Bowl 1", 11, None, 0, .6), ("money-coins-pour", 11, "क़रीब", 0, .5, 0, 1.2), ("swipe-medium-soft", 11, "staff", 0, .6), ("swipe-medium-soft", 11, "किराया", 0, .6), ("swipe-medium-soft", 11, "gas", 0, .6),
            ("money-coin-drop", 11, "दस", -.12, .9), ("props-shop-bell", 13, None, .1, .4), ("Ratchet Harsh 1", 13, "पहले इसी", .2, .6), ("Ratchet Harsh 2", 13, "पहले इसी", 1.0, .6), ("boom-hit-medium", 13, "ये बात", 0, .7), ("shimmer-medium-soft", 13, "ये बात", .3, .5),
            ("whoosh-slow-medium", 14, None, -.6, .6), ("whoosh-medium-medium", 14, "एक retired", -.1, .6), ("digital-denied", 14, "Engine", 0, .5), ("digital-denied", 14, "पंख", 0, .5), ("shimmer-long-bright", 15, "सेठ ने", .6, .6), ("wood_hit_03", 16, "75", 0, 1.2), ("impact-heavy-hard", 16, "75", 0, .6),
            ("celebration-applause-small", 16, "पूरा hall", 0, .4, 0, 2.0), ("notification-failure-knock", 17, None, -.1, .4), ("cloth1", 17, "पंख", 0, .7), ("money-register", 18, None, .1, .6), ("money-register", 18, "उसे लाने", .1, .6), ("money-register", 18, "अंदर", .1, .6), ("cinematic-slam-big", 18, "डेढ़", 0, 1.0),
            ("doorClose_1", 19, None, -.5, .7, -.5), ("paper_02", 19, "रात को", .2, .7), ("boom-hit-strong", 19, "गिरवी", 0, 1.0), ("Hardcover Taps 1", 19, "गिरवी", 0, .8), ("time-clock", 20, None, -.3, .5, .2, 3.0), ("bass-sub-drop-medium", 21, "पर", 0, .6),
            ("digital-scan-clear", 22, None, -.3, .3), ("data-countup-medium", 22, "रोज़", 0, .6), ("money-register", 22, "हज़ार", .15, .6), ("rolling", 23, None, 0, .6, 0, 5.0), ("sfx100v2_loop_highway", 23, None, 0, .4, 0, 7.0), ("pop-medium-in", 23, "uncle", 0, .5, -.3),
            ("whoosh-slow-medium", 24, None, -.4, .6), ("digital-denied", 24, "रास्ता बंद", 0, .5), ("whoosh-medium-hard", 24, "Driver ने", 0, .6), ("bass-rumble-medium", 24, "उस सड़क", 0, .6), ("sting-tech-short", 24, "जिसकी", 0, .4), ("metal_open_01", 25, None, 0, .6), ("creak1", 25, "एक इंच बच", 0, .8), ("heartbeat", 25, "एक इंच बच", 0, .8, 0, 3.2), ("Hardcover Taps 1", 25, "अंदाज़े", 0, .8),
            ("cinematic-slam-big", 26, None, 0, 1.5), ("impact-heavy-hard", 26, None, 0, 1.3), ("metal_falling_01", 26, None, .15, .9, .2), ("cinematic-metal-big", 26, None, .05, .9), ("creak3", 26, None, .9, 1.0, -.2), ("metal_falling_02", 26, None, 1.0, .6))):
    fx(*a_)
