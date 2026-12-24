# Chapters 8 to 10: the real arithmetic, the window seat, what is true. And the music. Runs inside plane_full.py.
def handset(c, x, y, k, inside, rot=0):
    """A big phone with a moving picture in it (720 x 405 upright cut)."""
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    rr(c, -262, -472, 540, 960, 60); c.set_source_rgba(0, 0, 0, .4); c.fill()
    rr(c, -270, -480, 540, 960, 60); c.set_source_rgb(.10, .10, .13); c.fill_preserve(); c.set_source_rgb(.45, .45, .5); c.set_line_width(6); c.stroke()
    c.save(); rr(c, -246, -456, 492, 912, 40); c.clip(); inside(); c.restore()
    c.restore()


@shot(56, None, -.7)
def s56a(c, t, u, d):                                           # on every phone
    paper(c, t, ((.05, .07, .14), (.12, .16, .32)))
    def vid():
        c.save(); c.translate(-960 * .85, -560 * .85); c.scale(.85, .85)
        bridge(c, t, 960, 640, 1.0, mix(-330, -200, u / d), "d", True, front=lambda: villagers(c, t, T(56) - 5)); c.restore()
        g = cairo.LinearGradient(0, 200, 0, 456); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .7); c.set_source(g); c.paint()
        word(c, txt("पुल में फँसा जहाज़!", 46, "#ffffff", "#000000", 5), 0, 380)
    for i, (x, k, r) in enumerate(((420, .62, -9), (1500, .62, 9), (960, .92, 0))):
        q = pop(u, .1 + .18 * i)
        if q > .02:
            handset(c, x, 520 + 8 * math.sin(t * 2 + i), k * q, vid, r)
    n = 5000000 * ez(u, .4, d) ** 2
    chip(c, f"{n / 1e5:.1f} लाख views", 960, 120, pop(u, .5), RED, 76)
    for i in range(12):
        q = (t * .6 + i / 12) % 1
        x, y = 1230 + 60 * math.sin(i * 2 + t * 2), 900 - 700 * q
        c.save(); c.translate(x, y); s = .5 + .5 * math.sin(math.pi * q); c.scale(s, s); c.move_to(0, 14); c.curve_to(-40, -16, -18, -44, 0, -20); c.curve_to(18, -44, 40, -16, 0, 14); c.set_source_rgba(1, .25, .3, 1 - q); c.fill(); c.restore()


def crowd_at_gate(c, t, u, away=False):
    for i, (s, k) in enumerate(((SELFIE, .92), (FAMILY, .95), (CROWD[YOUNG], .72), (CLAP, .88), (CROWD[LADY], .72), (SELFIE, .92), (CROWD[OLD], .72), (FAMILY, .95))):
        if away:
            x = 1180 - 190 * i - 250 * u
        else:
            x = 1340 - 200 * i - 260 * max(0, 1 - u / 1.2)
        tint(c, lambda i=i, s=s, x=x, k=k: carry(c, s, x, 1040 + 16 * (i % 2), k, t, i, 6) if (away or u < 1.2) else fig(c, s, x, 1040 + 16 * (i % 2), k, t, i, away), (.20, .10, .22, .14))


@shot(56, "सेठ को")
def s56b(c, t, u, d):                                           # now they will queue
    loc(c, "rest", mix(1200, 1050, u / d), mix(560, 600, u / d), mix(1.25, 1.12, u / d), lambda: crowd_at_gate(c, t, u))
    for i in range(16):
        light(c, GLOW, 200 + 100 * i, 300 + 40 * math.sin(i * 1.7), .3, .4 + .4 * math.sin(t * 5 + i * 2))


@shot(56, "लोग आए...")
def s56c(c, t, u, d):
    go_ = t > T(56, "और बिना")
    def go():
        if not go_:
            for i, (s, x, k, f) in enumerate(((SELFIE, 520, 1.55, False), (SELFIE, 1080, 1.62, True), (CROWD[YOUNG], 1560, 1.15, False))):
                tint(c, lambda s=s, x=x, k=k, f=f, i=i: fig(c, s, x, 1080, k, t, i, f), (.20, .10, .22, .12))
        else:
            v = t - T(56, "और बिना")
            for i, (s, k) in enumerate(((FAMILY, 1.3), (SELFIE, 1.25), (CROWD[OLD], 1.0), (FAMILY, 1.3))):
                w, h = s.get_width() / 2, s.get_height() / 2
                x = 1300 - 420 * i - 330 * v
                p_ = t * 7 + i
                tint(c, lambda s=s, k=k, x=x, p_=p_, i=i: fig(c, s, x, 1070 - 9 * abs(math.sin(p_)), k, 0, 0, True, 2 * math.sin(p_), 0), (.20, .10, .22, .14))
            act(c, SETH, 1560, 1050, .60, t, (.20, .10, .22, .14), (.5, .1), (4, -13), .12, flip=True, arm_n={"up": 40, "bend": 40}, arm_f={"up": 30, "bend": 40})
    loc(c, "rest", 1000, 590, mix(1.08, 1.16, u / d), go)
    for i in range(3):
        flash(c, (t * 1.6 + i * .37) % 1.2, .5 if not go_ else 0, .07)
    if go_:
        chip(c, "photo ✓" if False else "photo हाँ... खाना नहीं", 960, 170, pop(t, T(56, "और बिना") + .3), RED, 84)


@shot(57)
def s57(c, t, u, d):                                            # 180 needed, 70 come
    paper(c, t, ((.08, .10, .17), (.15, .20, .34)))
    a, b, e = T(57, "रोज़"), T(57, "खा रहे"), T(57, "हर महीने")
    need, have = 180 * ez(t, a, a + .9), 70 * ez(t, b, b + .9)
    for i in range(180):
        if i >= need:
            break
        x, y = 190 + (i % 20) * 56, 270 + (i // 20) * 62
        col = (.30, .80, .42) if i < have else (.75, .24, .20) if t > b + .5 else (.75, .78, .88)
        c.arc(x, y - 13, 10, 0, 7); c.set_source_rgb(*col); c.fill(); rr(c, x - 14, y, 28, 32, 10); c.fill()
    word(c, txt("ज़रूरी: 180", 104, "#ffffff", "#140a06", 11), 1590, 300, pop(t, a)); word(c, txt("आ रहे: 70", 104, "#6be08a", "#0a2010", 11), 1590, 460, pop(t, T(57, "सिर्फ़")))
    q = ez(t, a - .35, a + .1)                                   # the two costs fill the screen while they are named, then make room
    k1, k2, y = pop(t, T(57) + .05) * mix(2.1, 1, q), pop(t, T(57, "ब्याज") - .05) * mix(2.1, 1, q), mix(500, 140, q)
    chip(c, "ख़र्चा", mix(520, 400, q), y, k1, (.70, .16, .16), 84)
    word(c, txt("+", 110, "#ffffff", "#140a06", 10), mix(960, 640, q), y, k2); chip(c, "ब्याज", mix(1400, 880, q), y, k2, (.35, .16, .42), 84)
    if t > e:
        stamp(c, "−₹6 लाख / महीना", 1040, 700, t - T(57, "छह"), -4, RED, 130)


@shot(58)
def s58a(c, t, u, d):
    q = ez(t, T(58, "bank"), T(58, "notice") + .1)
    def go():
        fig(c, DESK, 960, 1150, 2.1, 0, 0, sway=0)
        envelope(c, 960 + 40 * (1 - q), mix(-260, 430, q), 1.25, "BANK", mix(-40, -5, q))
    loc(c, "cabin", 1000, 540, mix(1.1, 1.25, u / d), go, 0, 6, .6)
    stamp(c, "NOTICE", 1010, 400, t - T(58, "आ गया") - .1, -10, RED, 170)
    cap_card(c, "3 महीने बाद", u, 2.4, 420, 150)


@shot(58, "पुल से")
def s58b(c, t, u, d):                                           # the plane was saved, now the house will go
    q = T(58, "अब घर")
    def go():
        act(c, SETH, 420, 1190, 1.26, t, WARM, (.5, .4), (3, -14), .24, legs=False, tears=1, head=6, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
        act(c, SAV, 1500, 1190, 1.26, t, WARM, (.5, .3), (5, -15), .15, legs=False, flip=True, tears=2, arm_n={"hand": (690, 60)}, arm_f={"up": 6, "bend": 30})
    loc(c, "home", 960, 550, mix(1.04, 1.12, u / d), go, 0, 5, .75)
    k = pop(t, q)
    if k > .02:
        v = max(0, t - q - .4)
        house(c, 960, 480 + 6 * math.sin(t * 40) * (v < .8), 1.3 * k, 1 - .6 * ez(v, .2, 1.2), math.sin(t * 14) > 0 or v < .3)
        if v > .2:
            stamp(c, "जाने वाला", 960, 600, v - .2, -10, RED, 110)


@shot(59)
def s59a(c, t, u, d):                                           # Golu's little table
    def go():
        x, p, g = walk_in(420, 1050, T(59) - .3, T(59, "छोटी"), t, .58, 24)
        act(c, GOLU, x, 1010, .58, t, (.20, .10, .22, .12), (.6, .2), (6, 0), smile=.4, **{**p, "arm_n": {"up": 62, "bend": 44}, "arm_f": {"up": 58, "bend": 50}})
        fig(c, DESK, x + 230, 1030 - 40 * g, .92, 0, 0, sway=0)
    loc(c, "rest", mix(1100, 1280, u / d), 620, mix(1.15, 1.35, u / d), go)


@shot(59, "Boarding")
def s59b(c, t, u, d):                                           # a boarding pass you can eat
    paper(c, t, ((.10, .20, .34), (.24, .42, .62)))
    q = pop(u, .02, .4)
    back_ = T(59, "वापस!")
    m = ez(t, T(59, "और वही"), T(59, "और वही") + .5)
    bpass(c, mix(960, 560, m), 470 + 8 * math.sin(t * 2), mix(1.25, .95, m) * q, mix(-6, -8, m) + 2 * math.sin(t * 1.6))
    if m > 0:
        c.save(); c.translate(1420, 470); c.scale(m, m)
        box(c, -250, -330, 500, 660, 12, (.99, .98, .93), INK, 6); word(c, txt("खाने का bill", 66, "#1b0d08", "#000000", 0), 0, -262)
        for i, (s, p) in enumerate((("बिरयानी × 3", "₹900"), ("Boarding pass", "−₹100"))):
            y = -150 + 110 * i
            if i == 0 or t > back_ - .1:
                word(c, txt(s, 44, "#1b0d08" if i == 0 else "#13803a", "#000000", 0), -88, y); word(c, txt(p, 56, "#1b0d08" if i == 0 else "#13803a", "#000000", 0), 158, y)
        c.move_to(-210, 40); c.line_to(210, 40); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        word(c, txt("₹800" if t > back_ - .1 else "₹900", 120, "#c4181a", "#ffffff", 4), 0, 150); c.restore()
        stamp(c, "₹100 वापस!", 1420, 815, t - back_, -6, GREEN, 110)


def diners(c, t, n, walk=True):
    """A full cabin: guests behind long tables, waiters behind them."""
    if walk:
        x = (t * 240) % 2500 - 300
        fig(c, WAITER, x, 930, .98, t * 2, 0)
    who = (FAMILY, LAUGH1, CLAP, SELFIE, LAUGH2, FAMILY, POINTER, CLAP)
    for i in range(n):
        x = 130 + 245 * i
        fig(c, who[i % 8], x, 1130 - 10 * abs(math.sin(t * 3 + i * 1.7)), 1.18, t * 1.3, i, i % 2 == 1)
    for i in range(4):
        x = 20 + 490 * i
        box(c, x, 800, 440, 44, 14, (.62, .36, .17), INK, 6, .3); c.rectangle(x + 40, 846, 26, 240); c.rectangle(x + 374, 846, 26, 240); c.set_source_rgb(.45, .25, .11); c.fill()
        for j in range(2):
            if i * 2 + j < n:
                fig(c, BIRYANI, x + 120 + 200 * j, 815, .36, 0, 0, sway=0); steam(c, x + 120 + 200 * j, 730, t + j, 3, .5, .2)


@shot(60)
def s60a(c, t, u, d):
    n = 3 + int(5 * ez(u, .2, d - .3))
    loc(c, "cabin", mix(880, 1020, u / d), 580, 1.12, lambda: diners(c, t, n))


@shot(60, "70")
def s60b(c, t, u, d):                                           # over the line
    paper(c, t, ((.05, .16, .12), (.10, .30, .22)))
    x0, y0, w, h = 300, 800, 1320, 560
    pts = [(0, 70), (.33, 120), (.66, 180), (1, 240)]
    ts = [T(60, "70"), T(60, "120।"), T(60, "180।"), T(60, "240!")]
    Y = lambda v: y0 - h * v / 260
    c.set_source_rgba(1, 1, 1, .5); c.set_line_width(6); c.move_to(x0, y0 - h - 30); c.line_to(x0, y0); c.line_to(x0 + w + 60, y0); c.stroke()
    c.set_dash([26, 18]); c.move_to(x0, Y(180)); c.line_to(x0 + w + 60, Y(180)); c.set_source_rgba(1, .85, .3, .9); c.stroke(); c.set_dash([])
    word(c, txt("180 = न नुक़सान, न फ़ायदा", 46, "#ffd95a", "#0a1a10", 6), x0 + 330, Y(180) - 40)
    k = 0
    for i in range(3):
        k = i + ez(t, ts[i] + .1, ts[i + 1]) if t > ts[i] else k
    n = 60
    q = [(x0 + w * (j / n) * min(1, k / 3), None) for j in range(n + 1)]
    def val(u_):
        for (a, va), (b, vb) in zip(pts, pts[1:]):
            if u_ <= b + 1e-9:
                return mix(va, vb, (u_ - a) / (b - a))
        return 240
    head = (x0, Y(70))
    for j in range(n + 1):
        u_ = (j / n) * (k / 3)
        head = (x0 + w * u_, Y(val(u_))); (c.move_to if j == 0 else c.line_to)(*head)
    c.set_source_rgb(.45, .95, .55); c.set_line_width(16); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.save(); c.translate(*head); c.rotate(-.32); c.scale(1.1, 1.1); plane_icon(c, (1, 1, 1)); c.restore()
    for (a, v), s in zip(pts, ts):
        p_ = pop(t, s)
        word(c, txt(str(v), 92 if v < 240 else 170, "#ffffff" if v < 240 else "#ffe27a", "#0a1a10", 11), x0 + w * a + (40 if v == 70 else 0), Y(v) - (90 if v < 240 else 110), p_)
    word(c, txt("रोज़ के मेहमान", 60, "#ffffff", "#0a1a10", 6), 960, 880)
    if t > ts[3]:
        confetti(c, t - ts[3], 60)


@shot(61)
def s61(c, t, u, d):                                            # and Mukesh?
    j = abs(math.sin(t * 5))
    def go():
        x = mix(-200, 560, ez(u, 1.0, 3.2))
        tint(c, lambda: carry(c, FAMILY, x, 1060, 1.12, t, 0, 7), (.20, .10, .22, .12))
        act(c, MUK, 1190, 1140, 1.14, t, (.20, .10, .22, .12), (.5, .3), (2, -6), .14, smile=.35, legs=False, flip=True, arm_n={"hand": (430 - 40 * j, 20), "elbow": -1}, arm_f={"hand": (935, 150 - 10 * j)})
        fig(c, DESK, 1020, 1120, 1.35, 0, 0, sway=0)
        bpass(c, 830, 745 - 12 * j, .34, -8, j)
    loc(c, "rest", mix(1120, 1060, u / d), 640, mix(1.22, 1.32, u / d), go, 0, 2)


@shot(62, None, -.4)
def s62a(c, t, u, d):
    def go():
        act(c, SETH, 440, 1190, 1.28, t, WARM, (.6, .2), (10, -10), .05, wide=1.1, legs=False, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
        act(c, SAV, 1400, 1190, 1.30, t, WARM, (.5, .6), (9, -12), .10, legs=False, flip=True, arm_n={"hand": (900, 190), "shape": "fist"}, arm_f={"hand": (870, 210)}, hold_n=lambda q: (q.save(), q.scale(-1, 1), envelope(q, 60, -50, .55, "BANK", -4), q.restore()))
    loc(c, "home", 960, 550, mix(1.04, 1.14, u / d), go, 0, 4)
    cap_card(c, "3 साल बाद", u, 2.6, 960, 150, 90)


@shot(62, "इस बार")
def s62b(c, t, u, d):
    loc(c, "home", 960, 600, mix(1.35, 1.62, u / d), None, 0, 8, .8)
    q = T(62, "घर के")
    if t < q:
        envelope(c, 960, 480, 1.5 + .05 * math.sin(t * 6), "BANK", -3 + 2 * math.sin(t * 9))
        chip(c, "notice?", 960, 180, pop(u, .3), RED, 90)
    else:
        v = t - q
        light(c, GLOW, 960, 480, 9, .5)
        fig(c, PAPERS, 960, 800, 1.7 * pop(t, q), 0, 0, sway=0); house(c, 960, 260, 1.0 * pop(t, q + .1))
        stamp(c, "क़र्ज़ ख़त्म", 960, 690, v - .45, -8, GREEN, 150)


@shot(62, "सावित्री")
def s62c(c, t, u, d):                                           # she holds them to her heart
    def go():
        light(c, GLOW, 960, 420, 10, .4)
        act(c, SAV, 940, 1290, 1.60, t, WARM, legs=False, glad=t > T(62, "और मुस्कुराईं"), look=(.4, .5), brow=(9, -12), tears=2 * (t <= T(62, "और मुस्कुराईं")), head=3, arm_n={"hand": (760, 330)}, arm_f={"hand": (600, 350)})
        fig(c, PAPERS, 930, 1075 + 4 * math.sin(t * 2.6), 1.0, 0, 0, sway=0, rot=-8)
    loc(c, "home", 960, 540, mix(1.06, 1.18, u / d), go, 0, 7)


@shot(63)
def s63a(c, t, u, d):
    def go():
        light(c, GLOW, 960, 420, 10, .35)
        act(c, SETH, 430, 1190, 1.30, t, WARM, (.6, 0), (6, -8), .10, tears=1, smile=.4, legs=False, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
        act(c, SAV, 1330, 1190, 1.38, t, WARM, (.5, -.05), (8, -10), .10, say=63, smile=.5, tears=2, legs=False, flip=True, arm_n={"hand": (700, 300)}, arm_f={"up": 6, "bend": 30})
    loc(c, "home", 960, 550, mix(1.04, 1.12, u / d), go, 0, 4)


@shot(63, "सच में")
def s63b(c, t, u, d):                                           # your aeroplane really flew
    q = ez(u, 0, d)
    loc(c, "rest", mix(960, 1000, q), mix(640, 480, q), mix(1.0, 1.22, q))
    for i in range(26):
        light(c, GLOW, (i * 173) % 1920, 180 + (i * 97) % 620, .28, .35 + .5 * math.sin(t * 5 + i * 2))
    for i in range(20):
        v = (t * .25 + i / 20) % 1
        light(c, GLOW, (i * 211) % 1920 + 30 * math.sin(t + i), 1080 - 1150 * v, .25, .8 * (1 - v))


# ---------- 9: the window seat
def table2(c):
    s, f = pic("window")
    c.save(); c.rectangle(590, 606, 720, 80); c.rectangle(860, 440, 240, 200); c.clip(); c.scale(1 / f, 1 / f); c.set_source_surface(s, 0, 0); c.paint(); c.restore()


def seat_photo(c, t):
    c.save(); c.translate(1600, 640); c.rotate(.06); shadow(c, 0, 120, 170, .4); photo(c, .95); c.restore()


@shot(64, None, -1.0)
def s64a(c, t, u, d):
    loc(c, "cabin", mix(700, 1240, u / d), 520, 1.3, lambda: None)
    dark(c, max(0, 1 - u / .6))


@shot(64, "खिड़की")
def s64b(c, t, u, d):                                           # one seat is never sold
    q = ez(t, T(64, "उस पर") - .3, T(64, "पुरानी"))
    loc(c, "window", mix(960, 1500, q), mix(560, 620, q), mix(1.05, 1.95, q) + .16 * u / d, lambda: (seat_photo(c, t), chip(c, "Reserved", 1205, 584, pop(u, .3), (.45, .30, .12), 38, "#ffe9b0"), light(c, GLOW, 880, 330, 5, .25)))
    for i in range(14):
        light(c, GLOW, (i * 197 + 12 * t) % 1920, (i * 131 + 18 * math.sin(t * .6 + i)) % 900, .16, .5 + .3 * math.sin(t * 2 + i))


def sit(c, t, **k):
    act(c, GOLU, 330, 1080, .92, t, DAWN, near=(84, 80), far=(78, 76), sh=0, **k)


@shot(65)
def s65a(c, t, u, d):                                           # the first plate, on the first day
    def go():
        seat_photo(c, t)
        sit(c, t, look=(.6, .1), brow=(9, -12), lid=.12, arm_n={"hand": (900, 400)}, arm_f={"hand": (880, 380)})
        table2(c); light(c, GLOW, 880, 330, 6, .3); fig(c, BIRYANI, 760, 640, .50, 0, 0, sway=0); steam(c, 760, 540, t, 4, .8, .3)
    loc(c, "window", mix(960, 1000, u / d), 560, mix(1.02, 1.12, u / d), go)


@shot(65, "देर तक")
def s65b(c, t, u, d):
    s = ez(t, T(65, "फिर"), T(65, "फिर") + .6)
    def go():
        light(c, GLOW, 1500, 300, 10, .4)
        act(c, GOLU, 860, 1530, 1.95, t, DAWN, (mix(.5, .45, s), mix(.5, .05, s)), (10, -14), mix(.24, .08, s), tears=2, legs=False, head=mix(7, 1, s), mouth={"open": .12 * s, "wide": .8, "smile": -.3}, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
    loc(c, "window", 960, 540, mix(1.06, 1.18, u / d), go, 0, 7)


@shot(66)
def s66a(c, t, u, d):                                           # papa... this is what it is like inside
    def go():
        light(c, GLOW, 1500, 300, 11, .5)
        act(c, GOLU, 860, 1560, 2.05, t, DAWN, (.5, -.1), (12, -12), .10, say=66, smile=.45, tears=2, legs=False, head=-1, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
    loc(c, "window", 960, 540, mix(1.08, 1.22, u / d), go, 0, 7)


@shot(66, "है।", .55)
def s66b(c, t, u, d):                                           # and for a moment he is not alone
    q = ez(u, .1, 1.1)
    def go():
        c.push_group()
        c.save(); w, h = FATHER.get_width() / 2, FATHER.get_height() / 2
        c.translate(1365, 1130); c.scale(-1.75, 1.75); c.rectangle(-w / 2, -h, 126, h); c.clip(); c.translate(-w / 2, -h); P.put(c, FATHER, .5); c.restore()
        g = c.pop_group(); c.save(); c.set_source(g); m = cairo.LinearGradient(0, 470, 0, 690); m.add_color_stop_rgba(0, 0, 0, 0, .55 * q); m.add_color_stop_rgba(1, 0, 0, 0, 0); c.mask(m); c.restore()
        light(c, GLOW, 1600, 420, 4, .5 * q)
        seat_photo(c, t)
        sit(c, t, look=(.6, .05), brow=(9, -8), lid=.10, smile=.7, tears=1, arm_n={"hand": (900, 400)}, arm_f={"hand": (880, 380)})
        table2(c); light(c, GLOW, 880, 330, 7, .4 + .3 * q); fig(c, BIRYANI, 760, 640, .50, 0, 0, sway=0); steam(c, 760, 540, t, 4, .8, .3)
    loc(c, "window", 960, 560, mix(1.04, 1.12, u / d), go)
    dark(c, ez(u, d - .45, d))


# ---------- 10: what is true
@shot(67, None, -.35)
def s67a(c, t, u, d):
    def go():
        act(c, SETH, 660, 1190, 1.3, t, DAWN, (.6, 0), (2, -4), smile=.3, legs=False, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
        act(c, GOLU, 1260, 1190, 1.24, t, DAWN, (.6, 0), (5, -2), smile=.5, legs=False, flip=True, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
    loc(c, "rest", 960, 540, 1.08, go, 0, 4)
    stamp(c, "काल्पनिक", 960, 230, t - T(67, "काल्पनिक"), -6, (.10, .33, .62), 140)
    dark(c, max(0, 1 - u / .4))


_ICON = {}


def under_icon(c, x, y, k):
    """A small picture of a plane under a bridge, drawn once and kept."""
    if not _ICON:
        q = cairo.ImageSurface(cairo.FORMAT_ARGB32, 760, 480); b = cairo.Context(q); b.scale(2, 2); b.translate(190, 120)
        b.save(); b.translate(-330, -262); b.scale(.36, .36); P.put(b, ROAD_H, 1 / 1.5); b.restore()
        b.save(); b.scale(.36, .36); b.translate(-905, -705); bridge_(b, -330, .2, False, 0, 0, TRUCK_NF, 0, False, (1, .8, .5, .05))
        crack(b, [(930, 682), (914, 640), (944, 606), (912, 560), (940, 520)], 1, 12); spark(b, 965, 690, .3, 1, 26, 1.2); b.restore()
        q.flush(); _ICON[0] = q
    c.save(); c.translate(x, y); c.scale(k, k); rr(c, -190, -120, 380, 240, 18); c.clip(); c.translate(-190, -120); P.put(c, _ICON[0], .5); c.restore()


@shot(67, "पर ऐसी")
def s67b(c, t, u, d):                                           # four real nights
    paper(c, t, ((.08, .10, .17), (.15, .20, .34)))
    word(c, txt("असली घटनाएँ", 100, "#ffe27a", "#140a06", 11), 960, 130, pop(u, .1))
    for i, (y, s, w_) in enumerate((("2019", "दुर्गापुर", "दुर्गापुर"), ("2021", "दिल्ली", "दिल्ली"), ("2022", "आंध्र प्रदेश", "आंध्र"), ("2023", "मोतिहारी", "मोतिहारी"))):
        k = pop(u, .55 + .28 * i)
        if k <= .02:
            continue
        on = t > T(67, w_)
        x = 270 + 460 * i
        c.save(); c.translate(x, 520 - (18 * pop(t, T(67, w_)) if on else 0)); c.scale(k, k); box(c, -212, -250, 424, 500, 26, CREAM, (.98, .74, .16) if on else INK, 10 if on else 6)
        under_icon(c, 0, -110, 1); word(c, txt(y, 104, "#c4181a", "#ffffff", 4), 0, 80); word(c, txt(s, 64, "#1b0d08", "#000000", 0), 0, 182) if on else None
        c.restore()


@shot(68)
def s68(c, t, u, d):                                            # and the trick with the tyres
    loc(c, "under26", 956, 560, mix(1.04, 1.16, u / d), lambda: (wheel(c, 640, 760, 1.5, 1.6 * ez(t, T(68, "सच"), T(68, "किया"))), wheel(c, 1270, 760, 1.5, 1.6 * ez(t, T(68, "सच"), T(68, "किया")))))
    chip(c, "China  •  2019", 960, 180, pop(t, T(68, "2019")), RED, 104)
    stamp(c, "सच", 960, 470, t - T(68, "सच"), -8, GREEN, 230)


def lesson(c, n, s_, u):
    """The number and the words of a lesson, over a moving scene."""
    k = pop(u, .05)
    if k <= .02:
        return
    q = txt(s_, 92, "#ffffff", "#140a06", 0)
    w = q.get_width() + 200
    c.save(); c.translate(150, 170); c.scale(k, k); box(c, 0, -76, w, 152, 76, (.80, .12, .10), (1, 1, 1), 7)
    word(c, q, 130 + q.get_width() / 2, 0); c.arc(6, 0, 96, 0, 7); c.set_source_rgb(.98, .78, .18); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.stroke()
    word(c, txt(str(n), 150, "#7a0a08", "#ffe9a0", 5), 6, 0); c.restore()


@shot(69)
def s69a(c, t, u, d):                                           # three things to remember
    paper(c, t)
    word(c, txt("3 बातें", 230, "#ffe27a", "#140a06", 20), 960, 360, pop(u, .02))
    for i in range(3):
        k = pop(u, .30 + .22 * i)
        if k > .02:
            c.save(); c.translate(600 + 360 * i, 690); c.scale(k, k); c.arc(0, 0, 120, 0, 7); c.set_source_rgb(*((.80, .12, .10), (.10, .33, .62), (.13, .56, .27))[i]); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(9); c.stroke(); word(c, txt(str(i + 1), 170, "#ffffff", "#140a06", 6), 0, 0); c.restore()


@shot(69, "एक...", -.05)
def s69b(c, t, u, d):                                           # everyone sells the same
    loc(c, "inside", mix(880, 1000, u / d), 385, 2.15)
    for i, x in enumerate((430, 950, 1480)):
        chip(c, "₹80", x, 380 - 12 * abs(math.sin(t * 4 + i)), pop(u, .5 + .2 * i), GREEN, 84)
    lesson(c, 1, "सब एक जैसा बेचें...", u)


@shot(69, "तो अनुभव")
def s69c(c, t, u, d):                                           # sell what they will remember
    loc(c, "cabin", mix(880, 1020, u / d), 580, 1.12, lambda: diners(c, t, 8))
    lesson(c, 1, "अनुभव बेचो", u)


@shot(69, "दो...", -.05)
def s69d(c, t, u, d):                                           # a crowd is not an income
    loc(c, "rest", 1000, 590, mix(1.08, 1.16, u / d), lambda: [tint(c, lambda s=s, x=x, k=k, f=f, i=i: fig(c, s, x, 1080, k, t, i, f), (.20, .10, .22, .12)) for i, (s, x, k, f) in enumerate(((SELFIE, 420, 1.45, False), (SELFIE, 960, 1.5, True), (SELFIE, 1500, 1.45, False)))])
    flash(c, (t * 1.6) % 1.2, .5, .07)
    lesson(c, 2, "भीड़ कमाई नहीं है", u)


@shot(69, "bill कमाई")
def s69e(c, t, u, d):                                           # the bill is
    paper(c, t, ((.05, .16, .12), (.10, .30, .22)))
    for i in range(26):
        q = (t * .55 + i / 26) % 1
        coin(c, 120 + (i * 353) % 1700, -80 + 1240 * q, 46 + (i * 7) % 26, "₹", math.cos(t * 5 + i))
    c.save(); c.translate(960, 620); c.rotate(-.05); k = pop(u, .05); c.scale(k, k); box(c, -260, -330, 520, 660, 12, (.99, .98, .93), INK, 6); word(c, txt("खाने का bill", 70, "#1b0d08", "#000000", 0), 0, -255)
    for i in range(3):
        c.rectangle(-200, -170 + 74 * i, 230, 18); c.rectangle(110, -170 + 74 * i, 90, 18); c.set_source_rgba(.2, .15, .15, .35); c.fill()
    c.move_to(-210, 70); c.line_to(210, 70); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); word(c, txt("₹900", 170, "#13803a", "#ffffff", 5), 0, 190); c.restore()
    lesson(c, 2, "bill कमाई है", u)


@shot(69, "तीन...", -.05)
def s69f(c, t, u, d):                                           # the skill they laughed at
    def go():
        fig(c, LAUGH2, 1700, 1080, 1.7, t * 2, 2, flip=True, sway=2)
        act(c, MUK, 1240, 1190, 1.25, t, DAY, (.5, .1), (9, 4), .25, legs=False, flip=True, head=-6 + 4 * math.sin(t * 11), mouth={"open": .55 + .4 * abs(math.sin(t * 11)), "wide": 1.1, "smile": .8}, arm_n={"hand": (690, 285 + 12 * math.sin(t * 11))}, arm_f={"hand": (1045 + 14 * math.sin(t * 5), 120), "shape": "point"})
        act(c, GOLU, 520, 1190, 1.22, t, DAY, (.2, .8), (3, -14), .30, legs=False, head=11, arm_n={"up": 4, "bend": 18}, arm_f={"up": 4, "bend": 14})
    loc(c, "shop", 900, 560, 1.12, go, 0, 4)
    lesson(c, 3, "जिस हुनर पर हँसते हैं...", u)


@shot(69, "वही एक")
def s69g(c, t, u, d):                                           # one day saves everyone
    def go():
        light(c, GLOW, 960, 500, 10, .45)
        c.save(); c.translate(1330, 800); c.rotate(.5 * u); c.scale(1.5, 1.5); c.translate(-BIGTYRE.get_width() / 4, -BIGTYRE.get_height() / 4); P.put(c, BIGTYRE, .5); c.restore()
        act(c, GOLU, 820, 1190, 1.40, t, DAWN, (.5, -.1), (7, -2), smile=.6, legs=False, arm_n={"up": 8, "bend": 26}, arm_f={"hand": (1010, 210)})
    loc(c, "dawn", 960, 540, mix(1.04, 1.16, u / d), go, 0, 3)
    lesson(c, 3, "वही सबको बचाता है", u)


@shot(70)
def s70a(c, t, u, d):                                           # what would you have saved?
    def go():
        light(c, GLOW, 960, 420, 9, .4)
        act(c, SETH, 940, 1190, 1.38, t, DAWN, (.5 * math.sin(t * 1.5), 0), (6, -8), .08, legs=False, arm_n={"up": 4, "bend": 14}, arm_f={"up": 4, "bend": 14})
    loc(c, "rest", 960, 560, mix(1.05, 1.12, u / d), go, 0, 6)
    a, b = T(70, "घर..."), T(70, "वादा?")
    k = pop(t, a)
    if k > .02:
        house(c, 330, 480, 1.35 * k); word(c, txt("घर", 170, "#ffffff", "#7a1010", 15), 330, 790, k)
    k = pop(t, b)
    if k > .02:
        c.save(); c.translate(1590, 450); c.scale(k, k); c.rotate(.06); photo(c, 1.35); c.restore(); word(c, txt("वादा", 170, "#ffffff", "#103a70", 15), 1590, 790, k)
    word(c, txt("या", 110, "#ffe27a", "#140a06", 11), 960, 130, pop(t, T(70, "या वादा")))


@shot(70, "लिखो।", .75)
def s70b(c, t, u, d):                                           # room for the end screen
    def go():
        act(c, SETH, 900, 1000, .50, t, DAWN, (.6, 0), (3, -2), smile=.5, arm_n={"up": 8, "bend": 30}, arm_f={"up": 4, "bend": 14})
        act(c, GOLU, 1070, 1000, .47, t, DAWN, (.6, 0), (6, 0), smile=.7, flip=True, arm_n={"up": 150 + 14 * math.sin(t * 7), "bend": 24}, arm_f={"up": 4, "bend": 14})
    loc(c, "rest", 960, 560, mix(1.02, 1.08, u / d), go, 0, 3, .8)
    dark(c, .18)
    word(c, txt("घर... या वादा?", 150, "#ffe27a", "#140a06", 14), 960, 170, pop(u, .1)); word(c, txt("comment में एक शब्द लिखो", 72, "#ffffff", "#140a06", 9), 960, 300, pop(u, .4))
    k = pop(u, .8)
    word(c, txt("अगली कहानी", 60, "#ffffff", "#140a06", 8), 430, 500, k); word(c, txt("Subscribe करो", 60, "#ffffff", "#140a06", 8), 1580, 500, k)
    if k > .02:
        rr(c, 90, 550, 680, 384, 22); c.set_source_rgba(0, 0, 0, .35); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(5); c.stroke()
        c.arc(1580, 740, 160, 0, 7); c.set_source_rgba(0, 0, 0, .35); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .7); c.stroke()
    dark(c, ez(u, d - .8, d))


for a_ in (("whoosh-medium-medium", 56, None, -.7, .6), ("data-countup-medium", 56, None, -.2, .5), ("pop-medium-in", 56, None, -.4, .5), ("pop-medium-in", 56, None, -.2, .5), ("celebration-applause-small", 56, "अब line", 0, .4, 0, 2.5), ("mechanical-shutter-light", 56, "लोग आए...", .3, .9, -.4), ("mechanical-shutter-heavy", 56, "photo", .1, .8, .3), ("mechanical-shutter-light", 56, "photo", .6, .8), ("notification-failure-fall", 56, "और बिना", 0, .6),
           ("pop-medium-in", 57, None, .05, .5, -.3), ("pop-medium-in", 57, "ब्याज", -.05, .5, .1), ("data-countup-medium", 57, "रोज़", 0, .5), ("data-decrease-medium", 57, "खा रहे", 0, .5), ("Hardcover Taps 1", 57, "छह", 0, .9), ("boom-hit-medium", 57, "छह", 0, .8), ("swish-soft", 58, "bank", 0, .8), ("Hardcover Taps 1", 58, "आ गया", .1, .9), ("boom-hit-strong", 58, "आ गया", .1, .8), ("creak3", 58, "अब घर", 0, .7), ("boom-hit-medium", 58, "अब घर", .6, .9),
           ("Good Thunk 1", 59, "छोटी", 0, .9), ("props-shop-bell", 59, "छोटी", .2, .6), ("swish-medium", 59, "Boarding", 0, .7), ("notification-success-warm", 59, "Boarding", .1, .6), ("Hardcover Taps 1", 59, "वापस!", 0, .9), ("money-register", 59, "वापस!", .05, .8), ("props-shop-bell", 60, None, .2, .5), ("celebration-applause-small", 60, None, .3, .3, 0, 3.0),
           ("data-number-land", 60, "70", 0, .6), ("data-number-land", 60, "120।", 0, .7), ("data-number-land", 60, "180।", 0, .9), ("cinematic-slam-big", 60, "240!", 0, .8), ("celebration-popper", 60, "240!", .1, .8), ("Hardcover Taps 1", 61, "boarding", 0, .7), ("Hardcover Taps 1", 61, "boarding", .63, .7), ("swish-soft", 62, "bank", .2, .6), ("shimmer-long-bright", 62, "घर के", 0, .7), ("Hardcover Taps 1", 62, "घर के", .45, .9),
           ("shimmer-long-soft", 62, "और मुस्कुराईं", 0, .5), ("shimmer-long-bright", 63, "सच में", 0, .7), ("shimmer-medium-soft", 64, "खिड़की", 0, .4), ("shimmer-long-soft", 66, "है।", .6, .6), ("Hardcover Taps 1", 67, "काल्पनिक", 0, .7), ("swipe-medium-soft", 67, "भारत", 0, .5), ("swipe-medium-soft", 67, "भारत", .25, .5), ("swipe-medium-soft", 67, "भारत", .5, .5), ("swipe-medium-soft", 67, "भारत", .75, .5),
           ("pop-medium-in", 67, "दुर्गापुर", 0, .5), ("pop-medium-in", 67, "दिल्ली", 0, .5), ("pop-medium-in", 67, "आंध्र", 0, .5), ("pop-medium-in", 67, "मोतिहारी", 0, .5), ("steam", 68, "सच", .1, .8, 0, 2.0), ("Hardcover Taps 1", 68, "सच", 0, .9), ("boom-hit-medium", 69, None, 0, .7), ("whoosh-medium-medium", 69, "एक...", -.1, .6), ("notification-success-clear", 69, "तो अनुभव", 0, .5), ("whoosh-medium-medium", 69, "दो...", -.1, .6), ("mechanical-shutter-light", 69, "भीड़", .1, .8), ("money-coins-pour", 69, "bill कमाई", 0, .7, 0, 1.8), ("whoosh-medium-medium", 69, "तीन...", -.1, .6), ("sting-warm-short", 69, "वही एक", 0, .8), ("pop-medium-in", 70, "घर...", 0, .7, -.4), ("pop-medium-in", 70, "वादा?", 0, .7, .4), ("sting-warm-long", 70, "लिखो।", .7, .7)):
    fx(*a_)


def mix_film(out):
    q = score.Score(END + 1)

    def tender(a, b, g=1.0, beat=.72):                           # a soft piano with a music box far above
        ch = ((48, 60, 64, 67, 72, 67), (45, 57, 60, 64, 69, 64), (41, 53, 57, 60, 65, 60), (43, 55, 59, 62, 67, 62))
        t, i = a, 0
        while t < b - .5:
            n = ch[i // 6 % 4]
            q.play("acoustic_grand_piano", n[i % 6], t, (.46 if i % 6 == 0 else .32) * g, (i % 6 - 2.5) * .15)
            if i % 12 == 5:
                q.play("music_box", n[4] + 12, t, .20 * g, .5)
            t += beat / 2; i += 1

    def bright(a, b, g=1.0, beat=.235):                          # hope: plucked strings in a major key, drum on one
        ch = ((48, 60, 64, 67), (43, 59, 62, 67), (45, 60, 64, 69), (41, 57, 60, 65))
        t, i = a, 0
        while t < b - .15:
            n = ch[i // 8 % 4]
            q.play("pizzicato_strings", n[1 + (0, 1, 2, 1, 2, 1, 2, 1)[i % 8]] + 12 * (i % 4 == 2), t, (.50 if i % 4 == 0 else .34) * g, (-.4, .4)[i % 2])
            if i % 8 == 0:
                q.play("contrabass", n[0], t, .5 * g, dur=1.5); q.play("taiko_drum", 43, t, .30 * g); q.play("acoustic_grand_piano", n[1], t, .34 * g)
            if i % 8 == 4:
                q.play("acoustic_grand_piano", n[3], t, .28 * g, .3)
            t += beat; i += 1

    low = lambda a, b, n=26, g=.45: [q.play("contrabass", n + (0, 1)[j % 2], a + j * 1.45, g, dur=1.6) for j in range(int(max(0, b - a) / 1.45))]
    m = lambda t, w=.35: q.mute(t - w, t)
    q.playful(.2, T(10, "पर सामने") - .1); q.sneak(T(10, "पर सामने"), T(11, "सेठ के") - .1, .30); q.sad(T(11, "सेठ के"), T(13) - .2)
    q.playful(T(13), T(13, "रिश्तेदार") - .1); q.sad(T(13, "रिश्तेदार"), T(13, "ये बात") - .4); m(T(13, "ये बात")); q.hit(T(13, "ये बात"), .8); low(T(13, "ये बात") + .6, T(14) - .6)
    q.sneak(T(14) - .5, T(16) - .1, .30); q.chase(T(16), T(16, "75") - .35, .15); q.mute(T(16, "75") - .35, T(16, "75")); q.hit(T(16, "75"), 1.2); q.playful(T(16, "पूरा"), T(18) - .4, .21)
    q.chase(T(18), T(18, "कुल") - .1, .20, .9); q.mute(T(18, "कुल"), T(18, "डेढ़")); q.hit(T(18, "डेढ़"), 1.4); q.mystery(T(19) - .4, T(19, "घर, गिरवी") - .1); q.mute(T(19, "घर, गिरवी"), T(19, "गिरवी")); q.hit(T(19, "गिरवी"), 1.4); q.sad(T(20) - .2, T(22) - .6)
    q.sneak(T(22) - .4, T(23) - .1, .22); q.playful(T(23), T(24) - .5, .20); q.mystery(T(24) - .3, T(25, "एक इंच") - .1); low(T(25, "एक इंच"), T(26) - .8, 25, .6); q.shiver(T(25, "उसने") - .2, BOOM - .35, (50, 51, 57), .22); q.mute(BOOM - .35, BOOM); q.hit(BOOM, 1.8)
    low(BOOM + 1.0, T(28), 24, .5); q.chase(T(28), T(29) - .1, .22, .7); low(T(29), T(30) - .3, 25, .55); q.hit(T(29, "कबाड़"), 1)
    q.chase(T(30), T(30, "टूट") - .05, .17, 1.2); q.mute(T(30, "टूट") - .03, T(30, "टूट") + .8); q.chase(T(31), T(31, "कि पुल") - .1, .17, 1.2); q.hit(T(31, "कि पुल"), 1.2); q.sad(T(32), T(35) - .5)
    tender(T(35) - .2, T(36) - .2); bright(T(36), T(37, "पर यही") - .3, .9); q.mystery(T(37, "पर यही"), T(38) - .3); q.hit(T(38, "टूटकर") + .55, 1.5); q.chase(T(38, "रात के"), T(38, "चार") - .1, .20); q.hit(T(38, "चार"), 1.3)
    tender(T(39) - .3, T(43) - .3); tender(T(43), T(45) - .2, .85, .86); q.mute(T(45, "पीछे") - .1, T(45, "पीछे") + .2); q.shiver(T(45, "पीछे") + .2, T(45, "जहाज़ काटने"), (50, 51, 57), .25); q.hit(T(45, "जहाज़ काटने"), 1.6)
    q.mystery(T(46) - .4, T(47) - .2); q.hit(T(46, "अकेला") + 1.5, .8); q.chase(T(47), T(48) - .1, .19, .8); q.sad(T(48), T(48, "आज वही") - .1); q.chase(T(48, "आज वही"), T(49, "चर्ररर!") - .1, .155, 1.5); q.mute(T(49, "चर्ररर!") - .12, T(49, "चर्ररर!")); q.hit(T(49, "चर्ररर!"), 1.8)
    low(T(50), T(51), 24, .6); q.hit(T(50, "एक"), 1.1); q.chase(T(51), T(52) - .25, .17, 1.3); q.mute(T(52) - .22, T(52) + .5); q.hit(T(52, "वज़न"), 1.1); q.sneak(T(53), T(54) - .3, .28)
    bright(T(54) - .2, T(55) - .1, 1.1); q.chase(T(55), OUTT - .3, .15, 1.6); q.mute(OUTT - .28, OUTT); q.hit(OUTT, 1.8); bright(OUTT + .1, T(56) - .8, 1.5, .20)
    q.playful(T(56) - .5, T(56, "और बिना") - .2, .22); q.sad(T(57) - .2, T(59) - .3); q.hit(T(57, "छह"), 1); q.hit(T(58, "आ गया") + .1, 1.2); bright(T(59) - .1, T(60, "240!") - .1, 1.0); q.hit(T(60, "240!"), 1.4); bright(T(60, "240!") + .1, T(61) - .1, 1.4, .20); q.playful(T(61), T(62) - .5, .24)
    q.mystery(T(62) - .3, T(62, "घर के") - .1); tender(T(62, "घर के"), T(64) - 1.1, 1.1); tender(T(64) - .8, T(66) - .3, .8, .92); tender(T(66, "है।") + .5, T(67) - .4, 1.2, .8)
    q.sneak(T(67), T(69) - .2, .30); bright(T(69), T(70) - .2, .85); tender(T(70), T(70, "लिखो।") + .6, 1.0); bright(T(70, "लिखो।") + .8, END - .3, 1.2)
    mu = np.tanh(2.6 * q.done()) * .60                           # the drum hits no longer push the melody down
    k = int(T(70, "लिखो।") * SR)
    mu[k:] *= 1.7
    sound_mix(out, VO.y, FX, mu, END, .52, 2.6)
