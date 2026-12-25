# Chapters 5 to 7: until six o'clock, the secret of the photograph, the puncture man. Runs inside plane_full.py.
def lamps_blink(c, t):
    for i, (x, y, k) in enumerate(((1184, 684, .75), (1304, 684, .75), (1566, 682, .85), (1682, 682, .85))):
        light(c, GLOW, x, y, k, .55 + .30 * math.sin(t * (4 + i) + i))


def count(c, t, s, x=1560, y=170):
    """How much time is left."""
    chip(c, s, x, y, 1 + .04 * math.sin(t * 6), RED, 72)


@shot(27, None, -.75)
def s27a(c, t, u, d):
    def f():
        villagers(c, t, T(27) - 2.5)
    bridge(c, t, mix(900, 940, u / d), 650, mix(1.12, 1.04, u / d), -330, "n", front=f)
    dark(c, .30)
    k = pop(u, .3)
    clock(c, 960, 420, 250, 11 * 60 + min(1, u) * .5, k)
    word(c, txt("रात 11:00", 120, "#ffe27a", "#140a06", 12), 960, 780, k)


@shot(27, "पीछे")
def s27b(c, t, u, d):
    loc(c, "jam@n", mix(700, 1180, ez(u, 0, d)), mix(560, 600, u / d), 1.5, lambda: lamps_blink(c, t))
    chip(c, "2 km जाम", 420, 190, pop(t, T(27, "लंबा")), RED, 92, "#ffffff", -4)


@shot(27, "और सामने")
def s27c(c, t, u, d):
    def go():
        x, p, g = walk_in(1500, 960, T(27, "और सामने") - .2, T(27, "और सामने") + 1.3, t, .74, 20)
        light(c, BLUE, 1630, 470, 3, .6 * (math.sin(t * 9) > 0))
        act(c, COP, x, 1060, .74, t, NIGHT_, (.4, 0), (2, 6), .18, **{**p, "flip": True})
    loc(c, "stall@n", 1000, mix(560, 520, u / d), mix(1.05, 1.2, u / d), go)
    light(c, BLUE, 1700, 300, 9, .20 * (math.sin(t * 9) > 0))


@shot(28)
def s28a(c, t, u, d):                                           # the inspector's word
    def go():
        lamps_blink(c, t)
        act(c, GOLU, 330, 1210, 1.16, t, NIGHT_, (.6, 0), (8, -10), sweat=2, legs=False, wide=1.1, arm_n={"up": 8, "bend": 40}, arm_f={"up": 6, "bend": 20})
        act(c, SETH, 660, 1200, 1.26, t, NIGHT_, (.6, 0), (2, -11), .12, legs=False, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
        act(c, COP, 1490, 1200, 1.40, t, NIGHT_, (.5, 0), (0, 7), .15, say=28, legs=False, flip=True, arm_n={"up": 4, "bend": 14}, **Q.finger_f(t, .4))
    loc(c, "jam@n", 960, 560, mix(1.04, 1.10, u / d), go, 0, 3)
    k = pop(t, T(28, "छह"))
    clock(c, 960, 210, 130, 360, k)


@shot(28, "वरना")
def s28b(c, t, u, d):
    h = ez(u, .3, .55)
    def go():
        act(c, COP, 1000, 1530, 2.0, t, NIGHT_, (.45, .05), (-2, 9), .12, say=28, legs=False, flip=True, lean=3, arm_n={"up": 4, "bend": 14}, arm_f={"up": mix(10, 52, h), "bend": mix(30, 98, h), "shape": "point"})
    loc(c, "jam@n", 960, 540, mix(1.1, 1.25, u / d), go, 0, 7)
    light(c, BLUE, 300, 300, 10, .22 * (math.sin(t * 9) > 0))


@shot(29)
def s29(c, t, u, d):                                            # from treasure to scrap
    q = T(29, "कबाड़")
    def f():
        fig(c, CUTTER, 520, 1060, .95, t, 0)
        light(c, BLUE, 760, 690, 1.4 + .3 * math.sin(t * 40), 1); spark(c, 790, 690, t, 1, 26, .8)
    bridge(c, t, mix(760, 820, u / d), 660, mix(1.12, 1.2, u / d), -330, "n", front=f)
    fall = max(0, t - q)
    if fall <= 0:
        tag(c, "₹75 लाख", 1330, 260, pop(t, T(29, "75")))
    else:
        c.save(); c.translate(0, 900 * fall * fall); tag(c, "₹75 लाख", 1330, 260, 1, -4 - 60 * fall); c.restore()
        stamp(c, "कबाड़", 1330, 330, t - q - .15, -10, RED, 170)


@shot(30)
def s30(c, t, u, d):                                            # first try: a rope
    snap = T(30, "टूट") + .02                                   # the rope goes on the very word
    pull = ez(t, T(30, "पीछे"), T(30, "रस्सी"))
    v = t - snap
    ten = ez(t, T(30, "रस्सी"), snap)
    X = 260 - 60 * pull - (220 * ez(v, 0, .5) if v > 0 else 14 * ten) + 3 * math.sin(t * 60) * ten * (v < 0)
    def f():
        w, h = CARS[LORRY].get_width() / 2 * .92, CARS[LORRY].get_height() / 2 * .92
        shadow(c, X - 20, 958, 260, .4)
        c.save(); c.translate(X + w / 2, 962 - h); c.scale(-.92, .92); tint(c, lambda: P.put(c, CARS[LORRY], .5), NIGHT_); c.restore()
        xa, ya, xb, yb = X + w / 2 - 20, 868, 776, 890
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for col, lw in (((.10, .06, .04), 17), ((.80, .62, .36), 10)):
            c.set_source_rgb(*col); c.set_line_width(lw)
            if v < 0:
                sag = mix(70, 0, max(pull * .6, ten))
                c.move_to(xa, ya); c.curve_to(xa + 60, ya + sag + 5 * math.sin(t * 50) * ten, xb - 60, yb + sag, xb, yb); c.stroke()
            else:
                w_ = math.exp(-v * 3)
                c.move_to(xa, ya); c.curve_to(xa + 60, ya - 160 * w_, xa + 130, ya - 60 * w_ + 60, xa + 90 + 60 * math.sin(v * 16) * w_, ya + 84); c.stroke()
                c.move_to(xb, yb); c.curve_to(xb - 60, yb - 190 * w_, xb - 120, yb - 40 * w_ + 60, xb - 80 - 60 * math.sin(v * 15) * w_, yb + 96); c.stroke()
        if pull > .2 and v < 0:
            for i in range(5):
                q = (t * 3 + i / 5) % 1
                c.save(); c.translate(X + 160 + 90 * q, 950 - 40 * q); s = .4 + q; c.scale(s, s); c.translate(-100, -100); P.put(c, PUFF, 1, .3 * (1 - q)); c.restore()
        if v > 0:
            dust(c, (xa + xb) / 2, 850, v, 12, .9)
    evening(c, 960, 1.05, 20, .3, ROAD_N)
    c.save(); cam(c, mix(960, 760, ez(t, T(30, "रस्सी") - .3, snap)), 700, mix(1.05, 1.5, ez(t, T(30, "रस्सी") - .3, snap)))
    truck_at(c, 620, 1.0, t, False, 0, TRUCK_NF, 2 * math.sin(t * 50) * ten * (v < 0), NIGHT_[:3] + (.18,))
    f()
    c.restore()
    chip(c, "कोशिश 1", 960, 160, pop(u, .1), (.10, .33, .62), 84)
    stamp(c, "FAIL", 1420, 330, v - .45, -10, RED, 140)


@shot(31)
def s31(c, t, u, d):                                            # second try: a crane too tall for the bridge
    hit = T(31, "कि पुल")
    x = mix(2500, 1660, ez(t, T(31, "Crane"), hit))
    v = t - hit
    sh = 9 * math.exp(-v * 5) * math.sin(v * 70) if v > 0 else 0
    evening(c, 900, 1.05, 20, .3, ROAD_N)
    c.save(); cam(c, mix(1400, 1330, ez(u, 0, 3)), 620, mix(1.02, 1.18, ez(t, hit - .5, hit + .4)) + .035 * max(0, t - hit))
    c.save(); c.translate(-760, 0)
    for px in (1020,):
        c.save(); c.translate(px, 676); c.scale(1.2, .51); tint(c, lambda: P.put(c, PIER, .5), (.04, .04, .16, .45)); c.restore()
    deck_at(c, 140, 503, 1.25, sh * .4); c.restore()
    shadow(c, x + 40, 1000, 480, .4)
    tint(c, lambda: fig(c, CRANE, x + 30, 1012, 1.62, 0, 0, flip=True, rot=(-1.2 * math.exp(-v * 4) if v > 0 else 0) + .16 * math.sin(t * 2.2), sway=0), NIGHT_)
    if v > 0:
        spark(c, x - 340, 560, t, math.exp(-v * 1.2), 30, 1.0); dust(c, x - 340, 580, v, 14, 1.4)
    c.restore()
    chip(c, "कोशिश 2", 960, 160, pop(u, .1), (.10, .33, .62), 84)
    stamp(c, "FAIL", 560, 330, t - T(31, "घुसी"), -10, RED, 140)


def phone_ring(t):
    def f(q):
        q.save(); q.translate(2 + 3 * math.sin(t * 70), -20); q.rotate(-.1 + .05 * math.sin(t * 60)); cell(q, 1.25)
        word(q, txt("घर", 40, "#ffffff", "#0a2030", 4), 0, 14); q.restore()
    return f


@shot(32)
def s32(c, t, u, d):
    def go():
        act(c, SETH, 880, 1540, 1.95, t, NIGHT_, (.55, .75), (4, -13), .20, legs=False, head=7, arm_n={"up": 4, "bend": 14}, arm_f={"hand": (960, 90), "shape": "fist", "over": True}, hold_f=phone_ring(t))
        light(c, GLOW, 1420, 760, 3, .25)
    loc(c, "stall@n", 960, 540, mix(1.1, 1.25, u / d), go, 0, 7)


def ear(k=1.1):
    return lambda q: (q.save(), q.translate(-4, -34), q.rotate(.18), cell(q, k, back_=True), q.restore())


@shot(33, None, -.35)
def s33(c, t, u, d):                                            # when are you coming home?
    c.save(); c.rectangle(0, 0, 956, H); c.clip(); c.translate(-480, 0)
    loc(c, "home", 960, 520, 1.12, lambda: act(c, SAV, 960, 1290, 1.62, t, WARM, (.4, .1), (6, -14), .10, say=33, tears=1, legs=False, head=3, **Q.phone_arm(SAV, t, lambda q: (q.save(), q.translate(-10, -34), hold_phone(-6)(q), q.restore())), arm_f={"up": 8, "bend": 20}), 0, 3)
    c.restore()
    c.save(); c.rectangle(964, 0, 956, H); c.clip(); c.translate(480, 0)
    loc(c, "stall@n", 960, 540, 1.1, lambda: act(c, SETH, 960, 1300, 1.62, t, NIGHT_, (.4, .6), (3, -14), .24, legs=False, flip=True, head=6, **Q.phone_arm(SETH, t, hold_phone(-4)), arm_f={"up": 4, "bend": 14}), 0, 6)
    c.restore()
    c.rectangle(954, 0, 12, H); c.set_source_rgb(1, .95, .85); c.fill()


@shot(34)
def s34a(c, t, u, d):
    k = t < T(34, "जहाज़ को")
    q = ez(t, T(34, "जहाज़ को") - .15, T(34, "जहाज़ को") + .5)
    bridge(c, t, mix(1250, 560, q), mix(560, 700, q), mix(1.45, 1.35, q), -330, "n")
    dustfall(c, 960, 500, t, 1, 8, 500, .12)


@shot(34, "और धीरे")
def s34b(c, t, u, d):
    s = T(34, "सुबह")
    def go():
        act(c, SETH, 900, 1600, 2.1, t, NIGHT_, (.4, mix(.1, .55, ez(t, s, s + 2))), (3, -15), .26, legs=False, tears=2 if t > s + .8 else 0, head=mix(2, 9, ez(t, s, s + 2)), mouth={"open": .55 * VO.loud(t) if t > s else 0, "wide": .85, "smile": -.4}, **Q.phone_arm(SETH, t, hold_phone(-4)), arm_f={"up": 4, "bend": 14})
    loc(c, "stall@n", 960, 540, mix(1.08, 1.30, u / d), go, 0, 7)
    a = T(34, "कि घर")
    if t > a:
        k = pop(t, a)
        fl = t > T(34, "या") and math.sin(t * 16) > 0
        house(c, 1560, 380, 1.0 * k, .25 if fl else 1, not fl)


@shot(35, None, -.4)
def s35a(c, t, u, d):
    def go():
        lamps_blink(c, t)
        tint(c, lambda: (fig(c, LADY_, 520, 1050, 1.25, t, 1), fig(c, MOTHER, 1020, 1060, 1.72, t * 2, 0, sway=1.6)), NIGHT_)
        for i in range(4):
            v = (t * 1.3 + i * .27) % 1
            c.arc(1225 + (30 if i % 2 else -10) + 26 * v * (1 if i % 2 else -1), 640 + 90 * v * v, 7, 0, 7); c.set_source_rgba(.75, .92, 1, 1 - v); c.fill()
    loc(c, "jam@n", mix(960, 1080, u / d), 620, mix(1.08, 1.25, u / d), go, 0, 3)


LADY_ = CROWD[LADY]


@shot(35, "सेठ ने")
def s35b(c, t, u, d):                                           # the biggest pot comes down
    t1 = T(35, "उतरवाई")                                         # the two of them carry it in and set it down on that word
    go_ = 1 - ez(t, t1 - .35, t1 - .15)
    dn = ez(t, t1 - .1, t1 + .3)
    X = mix(-620, 0, min(1, max(0, (u + .25) / (t1 - .15 - T(35, "सेठ ने") + .25))))
    y = 915 + 95 * dn - 7 * abs(math.sin(t * 7)) * go_
    v = t - t1 - .3
    w1, w2 = P.walk(t * 7, 15), P.walk(-t * 7, 15)
    leg = lambda w: {n: tuple(mix(r, q, go_) for r, q in zip(rest, w[n])) for n, rest in (("near", (2, 4)), ("far", (-3, 4)))}
    def go():
        rim = y - 215 * 1.05
        shadow(c, 960 + X, 1012, 260, .4)
        fig(c, DEGH, 960 + X, y, 1.05, 0, 0, sway=0)
        for who, x, k, flip, L in ((GOLU, 700, .60, False, w1), (SETH, 1222, .62, True, w2)):
            J = who.c["J"]; hy = 1040 - 575 * k
            h = J["hip"][1] + (rim - hy) / k
            act(c, who, x + X, 1040, k, t, NIGHT_, (.6, .5), (4, -6), sweat=2, flip=flip, lean=4 + 16 * dn * (1 - ez(t, t1 + .7, t1 + 1.1)), head=4, **leg(L), arm_n={"hand": (850, h), "shape": "fist"}, arm_f={"hand": (900, h - 16), "shape": "fist"})
        if v > 0:
            dust(c, 960, 1010, v, 14, 1.5)
        steam(c, 960 + X, y - 330, t, 8, 1.8, .34); light(c, GLOW, 960 + X, y - 330, 4, .22)
    loc(c, "stall@n", 960, mix(560, 600, u / d), 1.08, go)


@shot(36)
def s36a(c, t, u, d):                                           # tonight he is my guest
    def go():
        light(c, GLOW, 960, 900, 8, .25)
        act(c, SETH, 900, 1130, 1.34, t, WARM, (.5, 0), (3, -6), .10, say=36, legs=False, lean=5, arm_n={"hand": (850 + 40 * math.sin(t * 3.2), 225 + 12 * math.cos(t * 3.2)), "shape": "fist"}, arm_f={"up": 76 + 8 * VO.loud(t) * 0, "bend": 44}, hold_n=ladle)
        fig(c, DEGH, 1225, 1200, 1.45, 0, 0, sway=0); steam(c, 1225, 700, t, 8, 2.0, .3)
    loc(c, "stall@n", 960, 540, mix(1.05, 1.14, u / d), go, 0, 3)


def serving(c, t, n=6, blur=0):
    """The hungry travellers and the plates that keep coming."""
    who = (CROWD[OLD], LAUGH1, CROWD[LADY], CROWD[TEA], CLAP, FAMILY, LAUGH2)
    for i in range(n):
        x = 1840 - 215 * i + 10 * math.sin(t * 1.2 + i)
        k = {id(FAMILY): 1.0, id(LAUGH1): 1.0, id(LAUGH2): 1.0, id(CLAP): .92}.get(id(who[i]), .84)
        tint(c, lambda i=i, x=x, k=k: fig(c, who[i], x, 1020 + (i % 2) * 26, k, t * 1.4, i, flip=True), WARM)
    for i in range(3):
        q = (t * .55 + i / 3) % 1
        fig(c, BIRYANI, mix(620, 1840, q), 905 - 46 * math.sin(math.pi * q), .42, 0, 0, rot=8 * math.sin(t * 6 + i), sway=0)


@shot(36, "किसी से")
def s36b(c, t, u, d):
    def go():
        light(c, GLOW, 700, 850, 8, .28)
        q = .5 + .5 * math.sin(t * 5)
        act(c, SETH, 395, 1050, .60, t, WARM, (.6, .3), (4, -4), smile=.2, say=36, lean=4, arm_n={"hand": (840 + 70 * q, 330 - 110 * q), "shape": "fist"}, arm_f={"hand": (980, 200)}, hold_n=ladle)
        fig(c, DEGH, 535, stove(c, 535, 1056, .72, t) + 8, .66, 0, 0, sway=0); steam(c, 535, 720, t, 7, 1.3, .3)
        c.save(); c.translate(130, 0); serving(c, t); c.restore()
    loc(c, "stall@n", mix(880, 1040, u / d), 640, 1.14, go)
    stamp(c, "FREE", 1500, 300, t - T(36, "पैसा"), -10, GREEN, 150)


@shot(37)
def s37a(c, t, u, d):                                           # Mukesh cannot believe it
    h = ez(t, T(37, "सिर"), T(37, "सिर") + .25)
    def go():
        act(c, MUK, 1180, 1230, 1.55, t, NIGHT_, (.5, -.2), (10, -10), .1 + .5 * h, legs=False, head=10 * h, smile=-.6, mouth={"open": .3 * (1 - h) + .1, "wide": .9, "smile": -.7}, sweat=2, arm_n={"hand": (mix(400, 560, h), mix(250, -80, h)), "elbow": -1}, arm_f={"hand": (mix(1040, 860, h), mix(200, -90, h))})
    loc(c, "stall@n", 1060, 540, mix(1.1, 1.2, u / d), go, 0, 5)


@shot(37, "डूबता")
def s37b(c, t, u, d):
    def go():
        light(c, GLOW, 700, 850, 8, .3)
        fig(c, DEGH, 330, 1060, .9, 0, 0, sway=0); steam(c, 330, 700, t, 7, 1.4, .3)
        serving(c, t, 7)
    loc(c, "stall@n", mix(1120, 860, u / d), 700, mix(1.4, 1.28, u / d), go)


@shot(37, "पर यही")
def s37c(c, t, u, d):                                           # this very biryani
    dark(c, 1, (.06, .03, .03))
    k = mix(1.7, 2.1, u / d)
    light(c, GLOW, 960, 560, 8 + .5 * math.sin(t * 3), .6)
    fig(c, BIRYANI, 960, 840, k, t, 0, sway=.3); steam(c, 960, 460, t, 9, 2.2, .35)
    word(c, txt("सुबह... सब बदलेगा", 96, "#ffe27a", "#140a06", 11), 960, 190, pop(t, T(37, "सुबह")))


@shot(38, None, -.3)
def s38a(c, t, u, d):                                           # a piece of the bridge comes down
    hit = T(38, "टूटकर") + .55
    q = max(0, (t - T(38, "टुकड़ा")) / (hit - T(38, "टुकड़ा")))
    y = mix(640, 905, min(1, q) ** 2)
    v = t - hit
    def f():
        rubble(c, 1100, 692, t, 1, 14, 300, 950, .8); dustfall(c, 1100, 690, t, 1, 10, 300, .25)
        if v > 0:
            dust(c, 1180, 930, v, 18, 1.5); stones(c, 1180, 900, v, 18)
        if q > 0:
            c.save(); c.translate(1180, y); c.rotate(min(1, q) * 1.1); c.scale(1.5, 1.2)
            c.move_to(-70, -30); c.line_to(-20, -52); c.line_to(56, -40); c.line_to(76, 8); c.line_to(30, 46); c.line_to(-48, 38); c.close_path()
            c.set_source_rgb(.36, .34, .36); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
            c.move_to(-20, -52); c.line_to(6, -6); c.line_to(76, 8); c.move_to(6, -6); c.line_to(-10, 42); c.set_line_width(4); c.stroke(); c.restore()
        for i, (s, x) in enumerate(((CROWD[TEA], 1560), (CROWD[YOUNG], 1760))):
            j = 60 * abs(math.sin(max(0, v) * 9)) * math.exp(-max(0, v) * 3) if v > 0 else 0
            tint(c, lambda s=s, x=x, j=j, i=i: fig(c, s, x + (90 * ez(v, 0, .5) if v > 0 else 0), 1080 - j, .62, t, i, True), NIGHT_)
    bridge(c, t, mix(1180, 1250, u / d), 720, mix(1.2, 1.32, u / d), -330, "n", front=f, quake_=(16 * math.exp(-v * 5) if v > 0 else 0))


@shot(38, "रात के")
def s38b(c, t, u, d):
    loc(c, "stall@n", 960 + 40 * u / d, 540, mix(1.08, 1.30, u / d), None, 0, 9, .45)
    m = mix(11 * 60, 14 * 60, ez(u, .1, 1.2))
    clock(c, 560, 470, 270, m, pop(u, .02), t); word(c, txt("रात 2:00", 104, "#ffffff", "#140a06", 11), 560, 850, pop(u, .8))
    k = pop(t, T(38, "चार"))
    word(c, txt("4 घंटे", 260, "#ff5a3a", "#200604", 18), 1370, 440, k * (1 + .03 * math.sin(t * 8))); word(c, txt("बाक़ी", 110, "#ffffff", "#140a06", 10), 1370, 650, k)


# ---------- 6: the photograph
def give(c):
    c.save(); c.translate(0, -60); photo(c, .5); c.restore()


@shot(39, None, -.4)
def s39a(c, t, u, d):
    h = ez(t, T(39, "Golu"), T(39, "Golu") + .8)
    def go():
        act(c, SETH, 1290, 1190, 1.30, t, NIGHT_, (.4, .4), (2, -13), .26, legs=False, flip=True, head=5, arm_n={"up": 4, "bend": 14}, arm_f={"hand": (mix(880, 1010, h), mix(330, 170, h)), "shape": "fist"}, hold_f=lambda q: (q.save(), q.scale(-1, 1), give(q), q.restore()))
        act(c, GOLU, 560, 1190, 1.24, t, NIGHT_, (.5, mix(0, .5, h)), (6, -8), legs=False, head=4 * h, arm_n={"up": 4, "bend": 14}, arm_f={"hand": (mix(870, 1000, h), mix(420, 250, h))})
    loc(c, "stall@n", 940, 550, mix(1.05, 1.2, u / d), go, 0, 4)


def big_photo(c, t, z, cx=960, cy=540, rot=0.0):
    dark(c, 1, (.09, .05, .05))
    s, f = pic("stall@n", 9, .5)
    c.save(); c.scale(1 / 1.45, 1 / 1.45); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
    c.save(); cam(c, cx, cy, z, rot); c.translate(960 + 2 * math.sin(t * 9), 520); c.rotate(-.04); shadow(c, 10, 420, 640, .3); photo(c, 3.3); c.restore()


@shot(39, "एक आदमी")
def s39b(c, t, u, d):
    big_photo(c, t, mix(1.0, 1.25, u / d), mix(960, 860, u / d), 560)


def memory(c, t, a=.13):
    dark(c, a, (.75, .45, .12))
    for i in range(16):
        x, y = (i * 211 + 14 * t * (1 + i % 3)) % 1920, (i * 137 + 30 * math.sin(t * .5 + i)) % 1080
        light(c, GLOW, x, y, .22 + .1 * (i % 3), .35 + .25 * math.sin(t * 2 + i))


FIELD = None


def field(c, t, cx, cy, z, go):
    """The airfield fence of twenty years ago: sky, grass, and an aeroplane that climbs."""
    global FIELD
    if FIELD is None:
        a = cv2.imread(str(A / "plane/field.png"))[..., :3]
        a = a[200:1024]                                          # its parked aeroplane is covered by grass and sky
        sky = np.zeros((1620, 2880, 3), np.float32)
        yy = np.linspace(0, 1, 1620)[:, None]
        for i, (p, q) in enumerate(((150, 205), (185, 226), (235, 250))):
            sky[..., i] = p + (q - p) * np.clip(yy * 1.6, 0, 1)
        g = cv2.resize(cv2.imread(str(A / "plane/field.png"))[620:1024, :, :3], (2880, 620), interpolation=cv2.INTER_CUBIC)
        sky[1000:] = g
        FIELD = P.surf(np.dstack([np.clip(sky, 0, 255).astype(np.uint8), np.full((1620, 2880), 255, np.uint8)]))
    c.save(); cam(c, cx, cy, max(z, 1.02)); c.save(); c.scale(1 / 1.5, 1 / 1.5); c.set_source_surface(FIELD, 0, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); c.restore()
    for i in range(3):
        x = (300 + 700 * i + 12 * t) % 2300 - 200
        for j, (dx, r) in enumerate(((0, 60), (60, 84), (130, 66), (190, 44))):
            c.save(); c.translate(x + dx, 200 + 90 * (i % 2) - (r - 50) * .4); c.scale(1, .55); c.arc(0, 0, r, 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, .85); c.fill()
    c.set_source_rgb(.38, .36, .34); c.set_line_width(5)          # the fence
    for x in range(-60, 2000, 170):
        c.move_to(x, 560); c.line_to(x, 730); c.stroke()
    c.set_line_width(2.4)
    for i in range(6):
        c.move_to(-60, 575 + 27 * i); c.line_to(2000, 575 + 27 * i); c.stroke()
    go(); c.restore()


def jet(c, t, x, y, k, rot=-14):
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    c.set_source_rgba(1, 1, 1, .5); c.set_line_width(10); c.move_to(-60, 6); c.line_to(-500, 40); c.stroke()
    plane_icon(c, (.97, .97, 1)); c.save(); c.rectangle(-80, -3, 150, 5); c.set_source_rgb(.2, .42, .75); c.fill(); c.restore(); c.restore()


@shot(39, "दोनों")
def s39c(c, t, u, d):                                           # the picture comes alive
    def go():
        jet(c, t, mix(700, 1750, u / d), mix(420, 130, u / d), 1.5)
        shadow(c, 760, 1010, 260, .3); fig(c, FATHER, 760, 1015, 1.35, t, 0)
    field(c, t, mix(900, 1000, u / d), mix(600, 540, u / d), mix(1.25, 1.1, u / d), go)
    memory(c, t); flash(c, u, .9, .35)


@shot(40)
def s40a(c, t, u, d):
    def go():
        act(c, GOLU, 900, 1560, 2.0, t, NIGHT_, (.4, .7), (12, -12), .12, wide=1.12, legs=False, head=8, mouth={"open": .25, "wide": .8, "smile": -.4}, arm_n={"hand": (900, 90), "shape": "fist"}, arm_f={"up": 6, "bend": 20}, hold_n=lambda q: (q.save(), q.translate(40, -90), photo(q, .62), q.restore()))
    loc(c, "stall@n", 960, 540, mix(1.08, 1.2, u / d), go, 0, 7)


@shot(40, "वो उसके")
def s40b(c, t, u, d):
    def go():
        fig(c, FATHER, 900, 1960, 3.3, t, 0, sway=.5)
    field(c, t, mix(760, 720, u / d), 560, mix(1.05, 1.15, u / d), go)
    memory(c, t); flash(c, u, .8, .3)
    chip(c, "रघु  •  Golu के पापा", 1420, 300, pop(u, .3), (.10, .33, .62), 66)


@shot(40, "और वो बच्चा")
def s40c(c, t, u, d):                                           # that child was he
    q = ez(t, T(40, "ख़ुद") - .15, T(40, "ख़ुद") + .45)
    def go():
        fig(c, BOYFACE, 960, 1180, 2.0, t, 0, sway=.6)
    field(c, t, 960, 560, mix(1.05, 1.15, u / d), go); memory(c, t)
    if q > 0:
        c.push_group()
        loc(c, "stall@n", 960, 540, 1.15, lambda: act(c, GOLU, 960, 1500, 1.95, t, NIGHT_, (.4, -.3), (13, -14), .06, wide=1.15, tears=2, legs=False, mouth={"open": .2, "wide": .8, "smile": -.5}, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14}), 0, 7)
        c.pop_group_to_source(); c.paint_with_alpha(q)


@shot(41)
def s41a(c, t, u, d):
    def go():
        act(c, GOLU, 470, 1200, 1.22, t, NIGHT_, (.6, 0), (10, -11), .08, tears=1, legs=False, arm_n={"up": 6, "bend": 50}, arm_f={"up": 4, "bend": 14})
        act(c, SETH, 1300, 1190, 1.36, t, NIGHT_, (.4, -.2), (4, -12), .18, say=41, smile=.05, legs=False, flip=True, arm_n={"up": 8 + 8 * VO.loud(t), "bend": 40}, arm_f={"up": 4, "bend": 14})
    loc(c, "stall@n", mix(960, 1000, u / d), 550, mix(1.05, 1.13, u / d), go, 0, 4)


@shot(41, "Airport")
def s41b(c, t, u, d):                                           # two friends at the sink
    def go():
        fig(c, DISHES, 960, 1060, 1.72, t * 1.6, 0, sway=1.0)
        for i in range(12):
            q = (t * .5 + i / 12) % 1
            x, y = 700 + 48 * i + 16 * math.sin(t * 2 + i), 760 - 300 * q
            c.arc(x, y, 7 + (i % 4) * 4, 0, 7); c.set_source_rgba(1, 1, 1, .45 * (1 - q)); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .8 * (1 - q)); c.set_line_width(2.5); c.stroke()
    loc(c, "canteen", mix(860, 1020, u / d), 580, mix(1.06, 1.18, u / d), go)
    memory(c, t, .10); flash(c, u, .9, .35)
    cap_card(c, "20 साल पहले", u - .2, d, 1530, 160)


@shot(42)
def s42a(c, t, u, d):
    def go():
        fig(c, FATHER, 800, 1050, 1.45, t, 0)
        jet(c, t, mix(1100, 1800, u / d), mix(330, 200, u / d), 1.3)
    field(c, t, 960, 600, mix(1.08, 1.2, u / d), go); memory(c, t); flash(c, u, .8, .3)


@shot(42, "पापा, जहाज़")
def s42b(c, t, u, d):                                           # what is it like inside?
    def go():
        fig(c, BOYFACE, 620, 1190, 2.05, t, 0, sway=.8)
        jet(c, t, mix(1000, 1900, u / d), mix(330, 150, u / d), 1.6)
    field(c, t, 960, 560, mix(1.04, 1.16, u / d), go); memory(c, t)
    bubble(c, "जहाज़ अंदर से कैसा होता है?", 1330, 640, pop(u, .15), -1, 60)


@shot(42, "रघु बोला")
def s42c(c, t, u, d):                                           # one day I will feed you in one
    q = ez(t, T(42, "एक दिन"), T(42, "एक दिन") + .9)
    def go():
        fig(c, FATHER, 560, 1050, 1.45, t, 0)
    field(c, t, 960, 600, 1.1, go); memory(c, t)
    if q > 0:
        r = 330 * q
        for x, y, z in ((830, 640, 20), (905, 575, 32)):
            c.arc(x, y, z * q, 0, 7); c.set_source_rgba(1, 1, 1, .92); c.fill()
        c.save(); c.translate(1360, 400); c.scale(1.36, 1)
        c.arc(0, 0, r + 12, 0, 7); c.set_source_rgba(1, 1, 1, .95); c.fill(); c.arc(0, 0, r, 0, 7); c.clip(); c.scale(1 / 1.36, 1)
        s, f = pic("window"); c.translate(-560, -370); c.scale(.585 / f, .585 / f); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
        fig(c, BIRYANI, 1360, 510, .42 * q, t, 0, sway=.3)


def _kid():
    """The child of the memory without his father's hand."""
    a = cv2.imread(str(V3 / "young.png"), -1)[7:490, 263:600].copy()
    a[:, :418 - 263] = 0
    a[:150] = np.where(np.arange(a.shape[1])[None, :, None] < 440 - 263, 0, a[:150])
    return P.surf(P.grow(a))


KID = _kid()


@shot(43)
def s43a(c, t, u, d):                                           # he did not live to see it
    gone = ez(u, .5, d - .5)
    def go():
        w, h = FATHER.get_width() / 2, FATHER.get_height() / 2
        c.save(); c.translate(860, 1050 - 26 * gone); c.scale(1.45, 1.45); c.translate(-w / 2, -h); P.put(c, FATHER, .5, 1 - gone); c.restore()
        light(c, GLOW, 730, 700, 6, .7 * gone * (1 - gone) * 4)
        c.save(); c.translate(860, 1050); c.scale(1.45, 1.45); c.translate(-w / 2, -h); P.put(c, KID, .5); c.restore()
    field(c, t, 960, 600, mix(1.1, 1.2, u / d), go); memory(c, t); dark(c, .35 * gone, (.05, .05, .15))


@shot(43, "जाने से")
def s43b(c, t, u, d):
    loc(c, "home", 1300, 420, mix(1.3, 1.45, u / d), lambda: fig(c, BED, 1230, 900, 1.35, t, 0, sway=.5), 0, 4, .8)
    memory(c, t, .16)
    k = pop(t, T(43, "बारह"))
    chip(c, "₹12,000", 1380, 230, k, GREEN, 120)


@shot(43, "उसी से")
def s43c(c, t, u, d):                                           # the first cart
    loc(c, "street", mix(900, 1000, u / d), 620, mix(1.08, 1.25, u / d), lambda: (shadow(c, 950, 1010, 420, .35), fig(c, CART, 950, 1015, 1.55, t, 0, sway=.4), steam(c, 1000, 470, t, 5, 1.2), light(c, GLOW, 1235, 470, 2.4, .6 + .1 * math.sin(t * 13))), 0, 2, .8)
    memory(c, t, .16); flash(c, u, .7, .3)


@shot(44)
def s44a(c, t, u, d):
    def go():
        act(c, GOLU, 520, 1200, 1.26, t, NIGHT_, (.6, -.05), (13, -13), .06, tears=2, wide=1.12, legs=False, mouth={"open": .2, "wide": .8, "smile": -.5}, arm_n={"up": 6, "bend": 50}, arm_f={"up": 4, "bend": 14})
        act(c, SETH, 1430, 1190, 1.38, t, NIGHT_, (.55, .05), (4, -13), .16, say=44, legs=False, flip=True, arm_n={"up": 4, "bend": 14}, arm_f={"up": 16 + 3 * math.sin(t * 2.3), "bend": 96 + 6 * math.sin(t * 3.1)})
    loc(c, "stall@n", 940, 550, mix(1.05, 1.15, u / d), go, 0, 4)


@shot(44, "मैं धंधा")
def s44b(c, t, u, d):                                           # I carry your father's promise
    def go():
        act(c, SETH, 960, 1590, 2.12, t, NIGHT_, (.5, .05), (4, -16), .14, say=44, tears=2, legs=False, flip=True, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
    loc(c, "stall@n", 960, 540, mix(1.08, 1.30, u / d), go, 0, 7)


@shot(45)
def s45a(c, t, u, d):
    q = ez(t, T(45, "पीछे"), T(45, "पीछे") + .5)
    def go():
        act(c, GOLU, 900, 1530, 1.95, t, NIGHT_, (mix(.4, -.6, q), 0), (12, mix(-14, -4, q)), .04, wide=1.1 + .1 * q, tears=2 * (q < .5), legs=False, mouth={"open": .35 * (1 - q), "wide": .8, "smile": -.4}, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
    loc(c, "stall@n", 960, 540, 1.15, go, 0, 7)
    light(c, GLOW, 1750, 620, 13, .85 * q); light(c, GLOW, 150, 620, 9, .5 * q)


@shot(45, "जहाज़ काटने")
def s45b(c, t, u, d):                                           # the cutters have come
    def go():
        light(c, GLOW, 700, 760, 9, .9); light(c, GLOW, 1260, 760, 9, .9)
        for i, (x, k) in enumerate(((520, 1.15), (1420, 1.15), (960, 1.32))):
            tint(c, lambda x=x, k=k, i=i: fig(c, CUTTER, x + 30, 1060 + 20 * (i == 2), k, t, i), (.02, .02, .08, .62))
            fx_, fy = x + 30 + 185 * k, 1060 - 410 * k
            light(c, BLUE, fx_, fy, 1.6 + .4 * math.sin(t * 37 + i), 1); spark(c, fx_ + 10, fy, t + i, 1, 16, .7)
    loc(c, "jam@n", 980, 640, mix(1.0, 1.18, u / d), go, 0, 4, .7)


# ---------- 7: the puncture man
def dawnpic(t):
    return "h" if t > T(51) else "n"


@shot(46, None, -.5)
def s46a(c, t, u, d):
    bridge(c, t, mix(930, 900, u / d), 650, 1.08, -330, "n", front=lambda: villagers(c, t, T(46) - 4))
    dark(c, .25)
    clock(c, 960, 380, 220, 4 * 60 + 30, pop(u, .1)); word(c, txt("सुबह 4:30", 110, "#ffe27a", "#140a06", 12), 960, 700, pop(u, .1))


@shot(46, "सब ऊपर")
def s46b(c, t, u, d):
    bridge(c, t, mix(1000, 900, u / d), mix(560, 700, ez(u, 1, d)), mix(1.35, 1.2, u / d), -330, "n", front=lambda: villagers(c, t, T(46) - 4))
    for i, x in enumerate((420, 640, 1400)):
        k = pop(u, .3 + .15 * i)
        if k > .02:
            c.save(); c.translate(x, 420 - 14 * abs(math.sin(t * 5 + i))); c.scale(k, k); c.move_to(0, -90); c.line_to(0, 20); c.move_to(-42, -44); c.line_to(0, -90); c.line_to(42, -44); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, .86, .25, .95); c.set_line_width(20); c.stroke(); c.restore()


def wheel(c, x, y, k, flat=0.0, rot=0.0):
    """A tyre that sinks on its rim when the air is out."""
    c.save(); c.translate(x, y); c.scale(1 + .035 * flat, 1 - .085 * flat); c.translate(0, -160 * k); c.rotate(rot); c.scale(k, k)
    c.translate(-BIGTYRE.get_width() / 4, -BIGTYRE.get_height() / 4); tint(c, lambda: P.put(c, BIGTYRE, .5), (.04, .05, .20, .22)); c.restore()


@shot(46, "अकेला")
def s46c(c, t, u, d):                                           # he alone looks down
    q = ez(u, .9, 1.9)
    if u < 1.5:
        def go():
            act(c, GOLU, 900, 1530, 1.95, t, NIGHT_, (.5, mix(-.6, .8, q)), (mix(4, 10, q), mix(-6, 3, q)), .08, legs=False, head=10 * q, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
        loc(c, "stall@n", 960, 540, 1.15, go, 0, 7)
    else:
        z = mix(1.05, 1.35, (u - 1.5) / max(.1, d - 1.5))
        loc(c, "under26", 956, 600, z, lambda: (wheel(c, 640, 760, 1.5), wheel(c, 1270, 760, 1.5)))
        light(c, GLOW, 960, 560, 6, .25 * abs(math.sin(t * 4)))


@shot(47)
def s47a(c, t, u, d):
    def go():
        act(c, SETH, 1440, 1200, 1.26, t, NIGHT_, (.5, 0), (8, -8), wide=1.1, legs=False, flip=True, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
        act(c, GOLU, 560, 1190, 1.40, t, NIGHT_, (.6, -.2), (13, 2), wide=1.15, say=47, smile=.3, legs=False, lean=5, arm_f={"up": 136 + 7 * math.sin(t * 8), "bend": 12, "shape": "point"}, arm_n={"up": 16, "bend": 62})
    loc(c, "under@n", 960, 550, mix(1.04, 1.12, u / d), go, 0, 3)


@shot(47, "पहिये ऊँचे")
def s47b(c, t, u, d):
    k = pop(t, T(47, "हवा"))
    def go():
        wheel(c, 640, 760, 1.5); wheel(c, 1270, 760, 1.5)
        for x in (640, 1270):
            r = 250 + 16 * math.sin(t * 9)
            c.arc(x, 520, r, 0, 7); c.set_source_rgba(1, .84, .2, .9); c.set_line_width(12); c.stroke()
    loc(c, "under26", 956, 560, mix(1.05, 1.22, u / d), go)
    chip(c, "हवा निकाल दो!", 960, 200, k, RED, 110, "#ffffff", -3)


@shot(48)
def s48a(c, t, u, d):                                           # what they laughed at
    if u < 1.75:
        def go():
            act(c, MUK, 1180, 1190, 1.35, t, DAY, (.5, .1), (9, 4), .25, legs=False, flip=True, head=-6 + 4 * math.sin(t * 11), mouth={"open": .55 + .4 * abs(math.sin(t * 11)), "wide": 1.1, "smile": .8}, arm_n={"hand": (690, 285 + 12 * math.sin(t * 11))}, arm_f={"hand": (1045 + 14 * math.sin(t * 5), 120), "shape": "point"})
            act(c, GOLU, 520, 1190, 1.3, t, DAY, (.2, .8), (3, -14), .30, legs=False, head=11, arm_n={"up": 4, "bend": 18}, arm_f={"up": 4, "bend": 14})
        loc(c, "shop", 900, 560, 1.12, go, 0, 4); dark(c, .45, (.35, .33, .36))
    else:
        v = u - 1.75
        act_bg = lambda: act(c, GOLU, 960, 1500, 1.9, t, NIGHT_, (.45, .3), (2, 6), .12, smile=.1, legs=False, lean=4, arm_n={"up": 4, "bend": 14}, arm_f={"up": 50, "bend": 104 + 8 * math.sin(t * 9), "shape": "fist"})
        loc(c, "under@n", 960, 540, mix(1.1, 1.22, v / max(.1, d - 1.75)), act_bg, 0, 6); flash(c, v, .8, .12)


@shot(48, "छब्बीस")
def s48b(c, t, u, d):                                           # twenty-six tyres, one by one
    a = T(48, "एक-एक")
    loc(c, "under26", 956, 560, 1.06, None, 0, 6, .6)
    n = 26 * ez(t, a - .3, T(48, "और जहाज़") + .1)
    for i in range(26):
        x, y = 262 + (i % 9) * 174, 250 + (i // 9) * 200
        k = pop(u, .02 * i, .22)
        fl = min(1, max(0, n - i))
        if k > .02:
            c.save(); c.translate(x, y); c.scale(k, k); wheel(c, 0, 80, .50, 1.8 * fl); c.restore()
            if 0 < fl < 1:
                for j in range(4):
                    q = (t * 4 + j / 4) % 1
                    c.save(); c.translate(x + 60 + 80 * q, y - 10 * j); s = .15 + .4 * q; c.scale(s, s); c.translate(-100, -100); P.put(c, PUFF, 1, .6 * (1 - q)); c.restore()
    word(c, txt(f"{int(n)} / 26", 120, "#ffe27a", "#140a06", 12), 960, 850)


@shot(48, "और जहाज़")
def s48c(c, t, u, d):                                           # one inch, two inches, three
    a = [T(48, "एक इंच"), T(48, "दो इंच"), T(48, "तीन इंच")]
    n = sum(ez(t, q, q + .35) for q in a)
    gap_view(c, t, 4 + 30 * n, 1.25, 0, 1.0)
    for i, q in enumerate(a):
        if t > q:
            nxt = a[i + 1] if i < 2 else 1e9
            if t < nxt:
                word(c, txt(f"{i + 1} इंच", 190, "#ffffff", "#7a1010", 18), 960, 720, pop(t, q) * (1.15 if i == 2 else 1))


def tail_x(t):
    a, b, e = T(49), T(49, "पेट"), T(49, "चर्ररर!") + .35
    return mix(-330, 420, ez(t, a, b)) if t < b else mix(420, 2585, min(1, max(0, (t - b) / (e - b))) ** .9)


@shot(49, None, -.15)
def s49a(c, t, u, d):                                           # the nose is out
    x = mix(1050, 1720, ez(t, T(49), T(49, "पेट") + .3))
    def f():
        for i, (s, X, k) in enumerate(((CROWD[YOUNG], 3080, .66), (CROWD[OLD], 3240, .66), (CLAP, 3420, .72))):
            tint(c, lambda s=s, X=X, k=k, i=i: fig(c, s, X, 1085 - 16 * abs(math.sin(t * 7 + i)), k, t, i, i < 2), NIGHT_)
    bridge(c, t, mix(2700, 2820, u / d), 680, 1.12, x, "n", True, TRUCK_NF, 9, True, front=f, bgx=1000)


@shot(49, "पेट")
def s49b(c, t, u, d):
    e = T(49, "चर्ररर!")
    x = mix(1720, 2560, min(1, u / max(.1, e - T(49, "पेट"))))
    def f():
        for i, (s, X, k) in enumerate(((JUMP, 3300, .85), (CLAP, 3520, .82), (CROWD[YOUNG], 3130, .72), (JUMP, 3720, .8))):
            j = 60 * abs(math.sin(t * 6 + i * 1.1)) if s is JUMP else 14 * abs(math.sin(t * 8 + i))
            tint(c, lambda s=s, X=X, k=k, i=i, j=j: fig(c, s, X, 1090 - j, k, t, i, i % 2 == 0), NIGHT_)
    bridge(c, t, mix(2900, 3150, u / d), 680, 1.02, x, "n", True, TRUCK_NF, 9, True, front=f, bgx=1000)


@shot(49, "चर्ररर!", -.05)
def s49c(c, t, u, d):                                           # and the tail is caught
    q = 26 * math.exp(-max(0, u - .1) * 4)
    x = mix(2560, 2622, ez(u, 0, .35))
    def f():
        if u > .05:
            spark(c, 2792, 690, t, max(0, 1.2 - u * .5), 50, 1.4); rubble(c, 2760, 690, t, 1.1, 14, 160, 950, .9); dust(c, 2790, 690, u, 16, 1.5)
    bridge(c, t, mix(2860, 2800, ez(u, 0, d)), 700, mix(1.4, 2.0, ez(u, 0, 1.4)), x, "n", u < .35, TRUCK_NF, 9, True, front=f, quake_=q, bgx=1000)


@shot(50, None, -.3)
def s50(c, t, u, d):
    bridge(c, t, 2790, 690, mix(3.2, 3.8, u / d), 2622, "n", False, TRUCK_NF, 9, True, bgx=1000)
    stamp(c, "1 इंच", 960, 760, t - T(50, "एक"), -6, RED, 220)


@shot(51)
def s51a(c, t, u, d):
    loc(c, "under26", 956, 600, mix(1.08, 1.26, u / d), lambda: (wheel(c, 640, 760, 1.5, 1.5), wheel(c, 1270, 760, 1.5, 1.5)))
    k = pop(t, T(51, "घड़ी"))
    if k > .02:
        dark(c, .45 * min(1, k)); clock(c, 960, 420, 240, 320, k, t); word(c, txt("5:20", 150, "#ff5a3a", "#200604", 14), 960, 790, k)


@shot(51, "Inspector")
def s51b(c, t, u, d):
    h = ez(t, T(51, "उठाया") - .3, T(51, "उठाया") + .05) - ez(t, T(51, "काट"), T(51, "काट") + .15) * .45
    def go():
        for i, x in enumerate((1500, 1760)):
            tint(c, lambda x=x, i=i: fig(c, CUTTER, x, 1180, 1.25, t, i, True), NIGHT_); light(c, BLUE, x - 230, 670, 1.8 + .4 * math.sin(t * 37), 1); spark(c, x - 240, 670, t, 1, 14, .7)
        act(c, COP, 840, 1200, 1.45, t, NIGHT_, (.4, 0), (0, 7), .14, legs=False, mouth={"open": .8 * VO.loud(t) if t > T(51, "काट") else 0, "wide": 1, "smile": -.4}, arm_n={"up": 10 + 165 * h, "bend": 10}, arm_f={"up": 4, "bend": 20})
    loc(c, "jam@h", 960, 560, mix(1.05, 1.15, u / d), go, 0, 4)


@shot(52)
def s52a(c, t, u, d):                                           # stop!
    x, p, g = walk_in(200, 900, T(52) - .35, T(52) + .55, t, .60, 34)
    def go():
        for i, X in enumerate((1420, 1660)):
            tint(c, lambda X=X, i=i: fig(c, CUTTER, X, 1060, .98, t, i, True), NIGHT_)
        act(c, SETH, x, 1060, .60, t, NIGHT_, (.6, 0), (10, -4), wide=1.2, say=52, sweat=3, **{**p, "arm_n": {"up": -40, "bend": 20}, "arm_f": {"up": 116, "bend": 6}})
    loc(c, "under@h", mix(820, 980, u / d), 590, 1.12, go)


@shot(52, "मुझे")
def s52b(c, t, u, d):
    def go():
        act(c, SETH, 900, 1570, 2.05, t, NIGHT_, (.55, -.05), (9, 3), .02, wide=1.15, say=52, sweat=2, legs=False, lean=3, arm_n={"up": 4, "bend": 14}, arm_f={"up": 50, "bend": 100 + 10 * math.sin(t * 8), "shape": "fist"})
    loc(c, "under@h", 960, 540, mix(1.1, 1.25, u / d), go, 0, 7)
    chip(c, "वज़न!", 1500, 260, pop(t, T(52, "वज़न")), RED, 140, "#ffffff", -5)


@shot(53)
def s53a(c, t, u, d):
    loc(c, "jam@h", mix(900, 1010, ez(u, 0, 1)), mix(560, 680, ez(u, 0, 1)), mix(1.05, 1.32, ez(u, 0, 1)) + .10 * u / d, lambda: (lamps_blink(c, t), shadow(c, 960, 1000, 520, .4), tint(c, lambda: fig(c, CEMENT, 960, 1005, 1.7, 0, 0, sway=0), (.05, .06, .24, .12))))
    chip(c, "सीमेंट", 420, 200, pop(t, T(53, "सीमेंट")), (.35, .35, .40), 100, "#ffffff", -4)


@shot(53, "पर दो सौ")
def s53b(c, t, u, d):
    loc(c, "jam@h", 960 + 50 * u / d, 560, mix(1.08, 1.28, u / d), None, 0, 8, .5)
    for i in range(10):
        k = pop(u, .05 * i, .22)
        r = 0 if i < 4 else 1 if i < 7 else 2 if i < 9 else 3
        j = i - (0, 4, 7, 9)[r]
        if k > .02:
            fig(c, BAG, 960 + (j - (3 - r) / 2) * 330, 830 - 112 * r - 500 * (1 - min(1, k)), .95, 0, 0, sway=0)
    word(c, txt("200 बोरियाँ... उठाएगा कौन?", 96, "#ffe27a", "#140a06", 11), 960, 200, pop(t, T(53, "बोरियाँ")))


@shot(54)
def s54a(c, t, u, d):                                           # then they stood up
    def go():
        for i, (s, x, k, f) in enumerate(((CROWD[OLD], 420, 1.0, False), (CROWD[TEA], 700, 1.0, False), (CROWD[YOUNG], 980, 1.04, False), (CROWD[LADY], 1230, 1.0, False), (FAMILY, 1580, 1.22, False))):
            q = over((u - .12 * i) / .5, 1.2)
            tint(c, lambda s=s, x=x, k=k, f=f, i=i, q=q: fig(c, s, x, 1050 + 520 * (1 - max(0, q)), k, t, i, f), (.10, .08, .20, .16))
    loc(c, "jam@h", mix(860, 1040, u / d), 640, mix(1.08, 1.22, u / d), go, 0, 3)


@shot(54, "जिन्होंने")
def s54b(c, t, u, d):
    def go():
        light(c, GLOW, 700, 850, 8, .3)
        q = .5 + .5 * math.sin(t * 5)
        act(c, SETH, 395, 1050, .60, t, WARM, (.6, .3), (4, -4), smile=.3, lean=4, arm_n={"hand": (840 + 70 * q, 330 - 110 * q), "shape": "fist"}, arm_f={"hand": (980, 200)}, hold_n=ladle)
        fig(c, DEGH, 535, stove(c, 535, 1056, .72, t) + 8, .66, 0, 0, sway=0); steam(c, 535, 720, t, 7, 1.3, .3)
        c.save(); c.translate(130, 0); serving(c, t); c.restore()
    loc(c, "stall@n", mix(900, 1000, u / d), 640, 1.2, go)
    memory(c, t, .12); flash(c, u, .8, .25)


BAGS = (BAG1, BAG2, BAG3, BAG4)


def porters(c, t, y=1060, k=1.0, v=210, n=8, gap=310, col=(.10, .08, .20, .14)):
    for i in range(n):
        x = (i * gap + t * v) % (n * gap) - 300
        shadow(c, x, y - 4, 120 * k, .35)
        tint(c, lambda i=i, x=x: carry(c, BAGS[i % 4], x, y + 14 * (i % 2), k * (1.0 if i % 4 != 2 else .96), t, i * 1.7), col)


@shot(54, "पचास")
def s54c(c, t, u, d):
    loc(c, "jam@h", mix(900, 1000, u / d), 620, mix(1.0, 1.1, u / d), lambda: porters(c, t, 1050, 1.12), 0, 3)
    chip(c, "50 लोग", 420, 190, pop(u, .1), GREEN, 100, "#ffffff", -4)


@shot(54, "बोरी के")
def s54d(c, t, u, d):                                           # sack after sack on the trailer
    n = int(4 + 16 * min(1, u / max(.5, d)))
    evening(c, 960, 1.05, 20, .3, ROAD_H)
    c.save(); cam(c, mix(900, 980, u / d), 760, 1.35)
    truck_at(c, 420, 1.0, t, False, 0, TRUCK_NF, 9 + n * .7, (.10, .06, .16, .12))
    for i in range(n):
        r, j = i // 7, i % 7
        fig(c, BAG, 1010 + j * 92 + (r % 2) * 30, 846 - r * 34 + n * .7, .30, 0, 0, sway=0)
    porters(c, t, 1062, .86, 230, 8, 270)
    c.restore()
    word(c, txt(f"{int(200 * min(1, u / max(.5, d - .3)))} बोरियाँ", 120, "#ffe27a", "#140a06", 12), 960, 190)


@shot(55)
def s55a(c, t, u, d):                                           # ten thousand kilos
    q = ez(t, T(55, "पहिये"), T(55, "दबे।") + .3)
    loc(c, "under26", 956, 600 - 14 * q, mix(1.08, 1.25, u / d), lambda: (wheel(c, 640, 760, 1.5, 1.5 + 1.0 * q), wheel(c, 1270, 760, 1.5, 1.5 + 1.0 * q), dust(c, 640, 760, u - (T(55, "दबे।") - T(55)), 12, 1.0), dust(c, 1270, 760, u - (T(55, "दबे।") - T(55)), 12, 1.0, 2)))
    chip(c, "10,000 किलो", 960, 190, pop(u, .05), RED, 124, "#ffffff", -3)


@shot(55, "जहाज़ दबा")
def s55b(c, t, u, d):
    q = ez(u, .1, .9)
    evening(c, 1000, 1.05, 20, .3, ROAD_H)
    c.save(); cam(c, 2790, 690, mix(2.6, 2.9, u / d)); bridge_(c, 2622, t, False, 0, 0, TRUCK_NF, 9 + 12 * q, True, (.12, .06, .10, .08)); c.restore()
    clock(c, 330, 260, 150, mix(340, 355, ez(t, T(55, "और..."), T(55, "पचपन"))), pop(t, T(55, "और...")))


OUTT = T(55, "पूरा")


@shot(55, "पाँच")
def s55c(c, t, u, d):                                           # and the whole aeroplane is out
    x = mix(2622, 3420, ez(t, OUTT - .2, OUTT + 2.2))
    far = ez(t, OUTT - .2, OUTT + 1.0)
    v = t - OUTT - .5
    def f():
        for i, (s, X, k, fl) in enumerate(((JUMP, 2730, 1.02, False), (CLAP, 2990, .98, False), (CROWD[YOUNG], 3215, .80, False), (JUMP, 3450, 1.0, True), (LAUGH1, 3700, 1.02, False), (CLAP, 3960, .98, True), (JUMP, 4200, 1.04, False), (CROWD[OLD], 4420, .80, True))):
            j = (100 * abs(math.sin(t * 6 + i * 1.1)) if s is JUMP else 20 * abs(math.sin(t * 8 + i))) * far
            if t > OUTT - .05:
                fig(c, s, X, 1330 + 420 * (1 - far) - j, k, t, i, fl)
    z = mix(1.9, .70, far)
    evening(c, 960, 1.08, mix(20, 60, far), .3, ROAD_L)
    c.save(); cam(c, mix(2800, 3560, far), mix(700, 560, far), z)
    c.rectangle(-2000, 1000, 9000, 900); c.set_source_rgb(.115, .115, .20); c.fill()
    bridge_(c, x, t, far > 0, 0, 0, TRUCK_NF, 18, True, (.95, .45, .15, .08)); f(); c.restore()
    flash(c, t - OUTT - .1, .8, .25)
    if v > 0:
        confetti(c, v, 80, min(1, v * 2))
    if t < OUTT + 1.4:
        chip(c, "5:55", 330, 200, pop(u, .05), RED, 150)


@shot(55, "बाहर!", .55)
def s55d(c, t, u, d):                                           # the two of them
    j = abs(math.sin(t * 6)) * 26
    def go():
        light(c, GLOW, 860, 480, 9, .5)
        act(c, SETH, 640, 1190 - j, 1.34, t, DAWN, (.6, -.2), (8, -8), .10, tears=2, smile=.6, legs=False, mouth={"open": .55 + .2 * math.sin(t * 9), "wide": 1.1, "smile": .8}, arm_n={"up": 160, "bend": 20, "shape": "fist"}, arm_f={"up": 150, "bend": 24, "shape": "fist"})
        act(c, GOLU, 1280, 1190 - 26 + j, 1.32, t, DAWN, (.6, -.2), (12, 2), .05, tears=2, legs=False, flip=True, mouth={"open": .55 + .15 * math.sin(t * 8), "wide": .95, "smile": .7}, arm_n={"up": 158, "bend": 22, "shape": "fist"}, arm_f={"up": 146, "bend": 28, "shape": "fist"})
    loc(c, "dawn", 960, 540, mix(1.05, 1.18, u / d), go, 0, 3)
    confetti(c, t, 70)


for a_ in ((("bell_02", 27, None, -.4, .8), ("bell_02", 27, None, .4, .6), ("horn2", 27, "पीछे", .1, .5, -.4), ("horn2", 27, "पीछे", .9, .4, .5), ("footstep_concrete_000", 27, "और सामने", .1, .7), ("footstep_concrete_001", 27, "और सामने", .5, .7), ("footstep_concrete_002", 27, "और सामने", .9, .7), ("sting-bold-short", 27, "inspector", 0, .5),
            ("bell_01", 28, "छह", 0, .5), ("bass-sub-drop-medium", 28, "वरना", 0, .8), ("money-register", 29, "75", 0, .5), ("weld", 29, None, .1, .5, -.3, 4.0), ("notification-failure-fall", 29, "कबाड़", 0, .5), ("Hardcover Taps 1", 29, "कबाड़", .15, .9), ("metal_falling_02", 29, "कबाड़", .3, .7),
            ("engine", 30, "पीछे", 0, .7, -.4, 4.0), ("creak2", 30, "रस्सी", 0, 1.0, -.2), ("creak1", 30, "रस्सी", .7, .9, -.2), ("creak2", 30, "और टूट", 0, 1.0, -.2), ("clothflap", 30, "टूट", .02, 1.2, -.2), ("impact-heavy-hard", 30, "टूट", .04, .8, -.2), ("digital-denied", 30, "टूट", .5, .6), ("machine_03", 31, "Crane", 0, .5, .3, 3.0), ("metal_hit_05", 31, "कि पुल", 0, 1.2), ("cinematic-metal-big", 31, "कि पुल", 0, .7), ("digital-denied", 31, "घुसी", 0, .6),
            ("notification-attention-soft", 32, None, .05, .6), ("notification-attention-soft", 32, None, .95, .6), ("heartbeat", 34, "और धीरे", 0, .6, 0, 5.0), ("creak3", 34, None, .3, .6), ("footstep_concrete_000", 35, "सेठ ने", .0, .6), ("footstep_concrete_001", 35, "सेठ ने", .35, .6), ("footstep_concrete_002", 35, "सेठ ने", .7, .6), ("footstep_concrete_003", 35, "सेठ ने", 1.05, .6), ("metal_slam_01", 35, "उतरवाई", .1, .9), ("steam", 35, "उतरवाई", .2, .4, 0, 2.0),
            ("Ceramic Bowl 1", 36, "किसी से", .1, .5), ("Ceramic Bowl 3", 36, "पैसा", .3, .5), ("Good Thunk 1", 37, "सिर", .22, .9), ("Ceramic Bowl 1", 37, "डूबता", .2, .5, .3), ("Ceramic Bowl 3", 37, "डूबता", 1.1, .5, -.3), ("shimmer-long-soft", 37, "पर यही", 0, .6), ("riser-2s-soft", 37, "पर यही", .6, .5),
            ("creak3", 38, None, -.2, 1.0), ("impact-heavy-hard", 38, "टूटकर", .55, 1.3), ("cinematic-slam-big", 38, "टूटकर", .55, 1.0), ("bell_02", 38, "रात के", .8, .7), ("time-clock-fast", 38, "रात के", .1, .7, 0, 1.0), ("boom-hit-strong", 38, "चार", 0, 1.0),
            ("foley-paper-slide", 39, "तस्वीर", .2, .8), ("shimmer-medium-soft", 39, "दोनों", -.1, .7), ("shimmer-medium-soft", 40, "वो उसके", -.1, .5), ("bass-sub-drop-medium", 40, "ख़ुद", -.1, .8), ("water_flowing", 41, "Airport", 0, .5, 0, 4.0), ("Ceramic Bowl 1", 41, "Airport", .8, .4), ("shimmer-medium-sparkle", 42, "पापा, जहाज़", 0, .4), ("shimmer-long-bright", 42, "एक दिन", 0, .6),
            ("digital-power-down", 43, None, .9, .25), ("money-coin-drop", 43, "बारह", 0, .7), ("shimmer-medium-soft", 43, "उसी से", 0, .5), ("brake", 45, "पीछे", .1, .8, .3), ("doorClose_2", 45, "पीछे", 1.0, .9), ("weld", 45, "जहाज़ काटने", 0, .8, 0, 3.0), ("sting-bold-short", 45, "जहाज़ काटने", 0, .7),
            ("bell_02", 46, None, 0, .7), ("time-clock", 46, None, .2, .6, 0, 2.0), ("shimmer-medium-soft", 46, "अकेला", 1.4, .6), ("bass-sub-drop-medium", 46, "अकेला", 1.5, .8), ("sting-warm-short", 47, "पहिये ऊँचे", 0, .7), ("whoosh-fast-medium", 47, "हवा", -.05, .7), ("whoosh-medium-hard", 48, "जिस", 1.7, .7), ("steam", 48, "एक-एक", -.2, 1.0, 0, 3.0), ("pump_01", 48, "छब्बीस", 0, .6),
            ("creak1", 48, "और जहाज़", 0, .9), ("boom-hit-medium", 48, "एक इंच", 0, .8), ("boom-hit-medium", 48, "दो इंच", 0, .9), ("boom-hit-strong", 48, "तीन इंच", 0, 1.1), ("engine", 49, None, -.1, .8, 0, 6.0), ("celebration-applause-big", 49, "लोग", -.3, .5, .3, 2.6), ("cinematic-metal-big", 49, "चर्ररर!", 0, 1.3), ("creak2", 49, "चर्ररर!", 0, 1.3), ("metal_falling_01", 49, "चर्ररर!", .3, 1.0),
            ("boom-hit-strong", 50, "एक", 0, 1.1), ("heartbeat", 51, None, 0, .9, 0, 5.0), ("time-clock-fast", 51, "घड़ी", 0, .7, 0, 2.0), ("weld", 51, "Inspector", .2, .7, .3, 2.6), ("reverse-whoosh-medium-strong", 52, None, -.6, .7), ("whoosh-fast-medium", 52, None, -.1, .8), ("boom-hit-strong", 52, "वज़न", 0, .8), ("Good Thunk 1", 53, "दो सौ", .1, .8), ("Good Thunk 1", 53, "दो सौ", .4, .8), ("Good Thunk 1", 53, "दो सौ", .7, .8),
            ("sting-warm-short", 54, None, .1, .6), ("shimmer-medium-soft", 54, "जिन्होंने", 0, .5), ("Good Thunk 1", 54, "बोरी के", .0, .7, -.3), ("Good Thunk 1", 54, "बोरी के", .5, .7, .3), ("Good Thunk 1", 54, "बोरी के", 1.0, .8, -.2), ("Good Thunk 1", 54, "बोरी के", 1.5, .8, .2), ("impact-heavy-hard", 55, "दबे।", 0, .9), ("creak3", 55, "जहाज़ दबा", 0, 1.0), ("riser-2s-strong", 55, "पाँच", -.2, .8),
            ("engine", 55, "पूरा", -.2, 1.0, 0, 4.0), ("cinematic-slam-big", 55, "पूरा", 0, 1.0), ("celebration-applause-big", 55, "पूरा", .4, .9), ("celebration-popper", 55, "बाहर!", 0, .8), ("celebration-fireworks", 55, "बाहर!", .4, .5))
           + tuple(("footstep_concrete_00%d" % (i % 5), 54, "पचास", .05 + .22 * i, .5, -.4 + .1 * i) for i in range(9))):
    fx(*a_)
