# Chapters 4 to 6: the first day, thirty days of counting, and an envelope with a small line. Runs inside train_full.py.
from truck_cast import THALI
EVEN, LAMPS = (.88, .46, .16, .12), (.10, .10, .22, .20)
gol = lambda c, x, y, k, t, mood, *arms, **q: man(c, GOW, x, y, k, t, mood, *arms, **{"front": CARDG, **q})


def fan_(c, x, y, k, t, v=2.2):
    """The platform's big old fan from below: three wings turn round the hub."""
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(.012 * math.sin(t * v * 6)); c.rectangle(-10, -420, 20, 400); c.set_source_rgb(.30, .18, .12); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(7); c.stroke()

    def wing(a, al=1.0):
        ca, sa = math.cos(a), math.sin(a)
        for i, (r, s) in enumerate(((66, -24), (400, -52), (436, -26), (436, 26), (400, 52), (66, 24))):
            (c.line_to if i else c.move_to)(r * ca - s * sa, (r * sa + s * ca) * .30)
        c.close_path(); c.set_source_rgba(.42, .25, .16, al); c.fill_preserve(); c.set_source_rgba(*INK[:3], al); c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    W3 = [(t * v * 2 * math.pi / 3 * 1.0 + i * 2 * math.pi / 3) for i in range(3)]
    for a in W3:
        [wing(a - .10 * j, .16) for j in (1, 2, 3)]; wing(a) if math.sin(a) < 0 else None
    c.save(); c.scale(1, .55); c.arc(0, 0, 92, 0, 7); c.restore(); c.set_source_rgb(.36, .21, .14); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(8); c.stroke()
    for a in W3:
        wing(a) if math.sin(a) >= 0 else None
    c.save(); c.translate(0, 26); c.scale(1, .5); c.arc(0, 0, 58, 0, 7); c.restore(); c.set_source_rgb(.46, .28, .18); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(7); c.stroke(); c.restore()


# ---------- 4. the first day
@shot(25)
def d25(c, t, u, d):
    a = T(25, "नौकरी") - .1; q = ez(t, a - .2, a + .35)
    pl(c, "pf_d", t, u, d, lambda: (tint(c, lambda: fig(c, B5_WRITE, 1420, 985, 1.42, t, 0, sway=.3), DAY_), sur(c, 640, 1250, 1.50, t, "happy", Q.rest(t), card=q > .98, col=DAY_, look=(.4, -.1), smile=1), (c.save(), c.translate(640 - 960 * .47 * 1.5, 1250), c.restore()) if False else None), (1.05, 1.13), 960, 575, back=lambda: tr1(c, 700 + 300 * u, t, 1, 3, 1.5))
    for i in range(12):
        ray(c, 960, -60, 30 + 11 * i + 3 * math.sin(t * .6 + i), 1500, 60, .10 * ez(u, 0, 1))
    tt(c, "पहला दिन!", 210, 1330, 250, pop(t, a), -3, "#ffe27a", "#7a1010"); confetti(c, t, 60, ez(t, a, a + .3))


@shot(26)
def d26(c, t, u, d):                                            # the officer who is none gives his orders
    m = [("हर आने वाली", "आने वाली", GREEN), ("हर जाने वाली", "जाने वाली", BLUE), ("हर डिब्बा", "हर डिब्बा", GOLD)]; b = T(26, "और किसी") - .15
    def go():
        gol(c, 1420, 1240, 1.20, t, "stun" if t > b else "calm", Q.rest(t), col=DAY_, flip=True, look=(.6, 0)); sur(c, 1745, 1240, 1.24, t, "calm", Q.rest(t), col=DAY_, flip=True, look=(.6, 0)); man(c, SAH, 470, 1290, 1.46, t, "firm" if t < b else "sly", Q.hip_n(SAH, t), Q.finger_f(t, lv(t)), say=26, col=DAY_, look=(.6, 0), lean=0 if t < b else 5)
    pl(c, "pf_d", t, u, d, go, (1.05, 1.14), 960, 570, 3, back=lambda: tr1(c, 1300 + 420 * u, t, 1, 3, 1.5, GRNT))
    for i, (w, s, col) in enumerate(m):
        w = {0: "आने", 1: "जाने", 2: "डिब्बा"}[i]; chip(c, s, 470 + 500 * i, 96 + 12 * (i % 2), pop(t, T(26, w) - .15) * (1 - ez(t, b - .1, b + .1)), col, 92, "#ffffff", (-3, 2, -2)[i])
    k = pop(t, b + .05); tt(c, "किसी से बात मत करना!", 130, 1010, 110, k, -2, "#ffffff", "#7a1010")


@shot(27)
def d27(c, t, u, d):                                            # the best question of the day
    b = T(27, "या") - .15; e = VO.span[27][1]
    def go():
        man(c, SAH, 1580, 1245, 1.42, t, "calm" if t < b else "stun", Q.rest(t) if t < e - .1 else Q.head_both(SAH, t), col=DAY_, flip=True, look=(.6, 0)); gol(c, 480, 1245, 1.46, t, "calm", Q.rest_n(t), Q.finger_f(t, lv(t)), say=27, col=DAY_, look=(.6, 0), brow=(12, -9))
    pl(c, "pf_d", t, u, d, go, (1.05, 1.13), 960, 570, 2, back=lambda: tr1(c, 1500, t, 0, 3, 1.5)); chip(c, "खड़ी train", 1010, 330, pop(t, T(27, "खड़ी") - .1), BLUE, 90, "#ffffff", -3)
    for i, w in enumerate(("एक", "या")):
        tt(c, ("1 बार?", "2 बार?")[i], 164, 740 + 500 * i, 130, pop(t, T(27, w) - .05), (-4, 4)[i], ("#ffffff", "#ffe27a")[i], "#7a1010")


def thermo(c, x, y, k, q, t):
    """A thermometer that climbs."""
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(.02 * math.sin(t * 9) * q); box(c, -62, -330, 124, 560, 62, (.98, .97, .94), INK, 11); c.arc(0, 250, 104, 0, 7); c.set_source_rgb(.98, .97, .94); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(11); c.stroke(); c.rectangle(-52, 120, 104, 90); c.set_source_rgb(.98, .97, .94); c.fill()
    c.arc(0, 250, 74, 0, 7); c.set_source_rgb(.90, .14, .08); c.fill(); h = 60 + 440 * q; c.rectangle(-22, 250 - h, 44, h); c.fill(); c.arc(0, 250 - h, 22, 0, 7); c.fill()
    for i in range(8):
        c.move_to(34, 120 - 56 * i); c.line_to(58 if i % 2 else 34 + 14, 120 - 56 * i); c.set_source_rgb(*INK[:3]); c.set_line_width(7); c.stroke()
    c.arc(-26, 226, 16, 0, 7); c.set_source_rgba(1, 1, 1, .75); c.fill(); c.restore()


def soles(c, x, y, t, a=1.0):
    """Red ache round a foot."""
    for i in range(7):
        q = math.radians(-200 + 36 * i); r0, r1 = 150 + 10 * math.sin(t * 9), 196 + 16 * math.sin(t * 9 + i); c.move_to(x + r0 * math.cos(q) * 1.25, y + r0 * math.sin(q) * .62); c.line_to(x + r1 * math.cos(q) * 1.25, y + r1 * math.sin(q) * .62)
    c.set_source_rgba(.92, .12, .08, a); c.set_line_width(15); c.set_line_cap(RND); c.stroke()


@shot(28)
def d28(c, t, u, d):                                            # heat, crowd, feet, eight hours
    a, b, e = T(28, "भीड़।") - .1, T(28, "सूजे") - .1, T(28, "आठ") - .15
    if t < a:
        pl(c, "pf_d", t, u, 2, lambda: sur(c, 760, 1270, 1.62, t, "worry", Q.rest(t), col=(1, .70, .34, .16), look=(.3, -.5), sweat=3, tears=0), (1.12, 1.18), 930, 560, 5)
        dusky(c, .13, (.95, .38, .05)); thermo(c, 1480, 520, 1.25, ez(u, 0, max(.5, a - T(28))) * .92, t)
    elif t < b:
        w = t - a; pl(c, "pf_d", t, w, 2, lambda: (act(c, SUR, 960, 985, .56, t, DAY_, **{**MOOD["worry"], **Q.rest(t), "front": CARD}), tint(c, lambda: [fig(c, s, (x0 + v * t * 210) % 2500 - 280, y, k, t, i, v < 0, sway=3) for i, (s, x0, v, y, k) in enumerate(((TRAV3, 300, 1, 1050, 1.35), (QUEUE[1], 1500, -1, 1060, 1.65), (OLDWOMAN, 900, 1, 1065, 1.55), (QUEUE[4], 2100, -1, 1070, 1.70), (COUPLE, 1500, 1, 1075, 1.45)))], DAY_)), (1.05, 1.08), 960, 580)
    elif t < e:
        w = t - b; pl(c, "pf_d", t, w, 2, lambda: act(c, SUR, 900, 960, 1.90, t, DAY_, **{**MOOD["sad"], **Q.rest(t)}), (1.04, 1.08), 960, 660, 4); soles(c, 860, 890, t, ez(w, 0, .3)); soles(c, 1090, 900, t + 1, ez(w, 0, .3))
    else:
        w = t - e; q = w / max(.5, VO.span[28][1] - e); h = 10 + 8 * min(1, q); pl(c, "pf_d", t, w, 4, lambda: tint(c, lambda: fig(c, S_WRITE, 480, 1010, 1.62, t, 0, sway=.6), mixt(DAY_, EVEN, min(1, q))), (1.06, 1.14), 940, 580, 0, 1, back=lambda: tr1(c, 700 + 900 * w, t, 1, 4, 1.5, REDT)); dusky(c, .24 * min(1, q), (.55, .20, .04)); clockf(c, 1330, 520, 200, h % 12, (h % 1) * 60); chip(c, "8 घंटे", 1330, 860, pop(t, e + .05), RED, 130, "#ffffff", -3)


mixt = lambda a, b, u: tuple(mix(x, y, u) for x, y in zip(a, b))


def scratch(who, t):
    """The near hand scratches the back of the head."""
    (ex, ey), (cx, cy) = Q.ear(who); return {"arm_n": {"hand": (ex - 26 + 6 * math.sin(t * 9), ey - 74 + 5 * math.sin(t * 9)), "elbow": -1, "shape": "fist", "short": .86, "short_f": .86}}


@shot(29)
def d29(c, t, u, d):                                            # wrong every evening, never wrong
    b = T(29, "और सूरज...") - .1; e = T(29, "एक बार") - .1
    half(c, True, lambda: (c.translate(-440, 0), pl(c, "pf_d", t, u, d, lambda: gol(c, 1010, 1260, 1.42, t, "worry", scratch(GOW, t), Q.rest_f(t), col=EVEN, look=(.4, -.5)), (1.08, 1.14), 980, 570, 5), dusky(c, .10, (.6, .25, .05))))
    half(c, False, lambda: (c.translate(440, 0), pl(c, "pf_d", t, u, d, lambda: sur(c, 900, 1260, 1.42, t, "calm" if t < b else "warm", Q.rest(t), col=EVEN, look=(.5, 0), smile=.7), (1.08, 1.14), 980, 570, 5), dusky(c, .10, (.6, .25, .05))))
    c.rectangle(952, 0, 16, 1080); c.set_source_rgb(1, .96, .86); c.fill(); g = T(29, "ग़लत") - .1
    for x, s, w, ok, y in ((806, "21?", T(29, "हर") - .1, 0, 250), (1650, "22", b, 1, 300)):
        k = pop(t, w); sheet_(c, x, y, (.82 if ok else .64) * k, -5 if not ok else 4, 400, 460, lambda s_, s=s, ok=ok: (word(s_, txt("डिब्बे", 64, "#1b2a5a", "#ffffff", 0), 0, -160), word(s_, txt(s, 210, "#1b1410", "#ffffff", 0), 0, 20)))
    cross_(c, 806, 262, 96, ez(t, g, g + .4), 26) if t > g else None; tick(c, 1650, 480, 2.4, (.10, .60, .28), ez(t, e, e + .4)) if t > e else None; chip(c, "गोलू", 270, 880, pop(u, .1), GOLD, 110); chip(c, "सूरज", 1650, 880, pop(t, b), GREEN, 110)


@shot(30)
def d30(c, t, u, d):                                            # a notebook like a computer
    e = T(30, "किसी") - .15; R = [("5:12", "22", T(30, "22") - .1), ("6:40", "24", T(30, "24") - .1), ("9:05", "16", T(30, "16") - .1)]
    if t < e:
        pl(c, "pf_d", t, u, 5, None, (1.2, 1.3), 960, 620, 10, .75, back=lambda: tr1(c, 900 + 1500 * u, t, 1, 4, 1.5))
        def rows(s):
            for x, h in ((-250, "समय"), (190, "डिब्बे")):
                word(s, txt(h, 84, "#7a1010", "#ffffff", 0), x, -330)
            s.rectangle(-430, -272, 860, 7); s.set_source_rgb(.45, .20, .12); s.fill(); s.rectangle(-30, -380, 6, 760); s.set_source_rgba(.4, .5, .8, .5); s.fill()
            for i, (h, n, w) in enumerate(R):
                k = pop(t, w)
                if k > .03:
                    word(s, txt(h, 120, "#1b2a5a", "#ffffff", 0), -250, -160 + 190 * i, k); word(s, txt(n, 150, "#0c5a30", "#ffffff", 0), 190, -160 + 190 * i, k)
        sheet_(c, 960, 520, pop(u, .02), -2, 960, 860, rows); arm_(c, 1540, 870, 1.5, 128, SUR, "fore_fist", 1200)
    else:
        w = t - e; k = pop(t, e); sky(c, (.03, .05, .07), (.06, .10, .12)); c.save(); c.translate(960, 470); c.scale(k, k); box(c, -720, -400, 1440, 800, 34, (.13, .14, .17), INK, 9); box(c, -670, -352, 1340, 704, 18, (.02, .09, .06), INK, 6, 0); c.rectangle(-120, 400, 240, 80); c.set_source_rgb(.13, .14, .17); c.fill(); box(c, -300, 470, 600, 40, 14, (.13, .14, .17), INK, 6)
        for i, s in enumerate((("TRAIN", "TIME", "COACH"), ("001", "05:12", "22"), ("002", "06:40", "24"), ("003", "09:05", "16"))):
            [word(c, txt(q, 96, "#7dffa8" if i else "#ffe27a", "#02140a", 0), -430 + 430 * j, -270 + 136 * i) for j, q in enumerate(s)] if w > .10 * i else None
        n = int(w * 26); word(c, txt("ERROR: 0", 92, "#ffffff", "#02140a", 0), -330, 300) if w > .7 else None
        if t % .7 < .4:
            c.rectangle(-60, 242, 40, 78); c.set_source_rgb(.49, 1, .66); c.fill()
        for y in range(-352, 352, 14):
            c.rectangle(-670, y, 1340, 4); c.set_source_rgba(0, 0, 0, .16); c.fill()
        c.restore()


# ---------- 5. a room without a roof
@shot(31)
def e31(c, t, u, d):
    R = [("सोने की जगह?", "जगह?", "Platform", "Platform।", BLUE), ("बिस्तर?", "बिस्तर?", "पुराना अख़बार", "पुराना", GOLD), ("तनख़्वाह?", "तनख़्वाह?", "Training के बाद!", "वो...", RED)]
    pl(c, "pf_n", t, u, d, lambda: tint(c, lambda: (fig(c, S_SLEEP, 960, 1000, 1.62, t, 0, sway=.12), fig(c, S_SLEEP, 1690, 900, .92, t, 1, sway=.1), fig(c, S_SLEEP, 250, 890, .90, t, 2, True, sway=.1)), NITE), (1.04, 1.16), 960, 620)
    for i, (q_, wq, s, w, col) in enumerate(R):
        y = 130 + 168 * i; chip(c, q_, 520, y, pop(t, T(31, wq) - .15), (.10, .08, .07), 100); chip(c, s, 1370, y, pop(t, T(31, w) - .1), col, 100, "#ffffff", (-2, 2, -2)[i])
    for i in range(3):
        v = (t * .40 + i * .33) % 1; tt(c, "z", 70 + 50 * v, 850 + 110 * v, 610 - 170 * v, 1, 10, "#ffffff", "#0c1a38", 1 - v)


def nice(c, t, i):
    """What his mother sees: a room, a fan, a full plate."""
    if i == 0:
        c.rectangle(-190, 60, 380, 70); c.set_source_rgb(.30, .52, .80); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(7); c.stroke(); box(c, -186, 14, 110, 56, 16, (1, 1, 1), INK, 6, 0); c.rectangle(-206, -10, 18, 180); c.rectangle(186, 40, 18, 130); c.set_source_rgb(.45, .27, .15); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(6); c.stroke(); box(c, 20, -150, 150, 130, 6, (.62, .84, 1), INK, 7, 0); c.move_to(95, -150); c.line_to(95, -20); c.move_to(20, -85); c.line_to(170, -85); c.set_line_width(6); c.set_source_rgb(*INK[:3]); c.stroke()
    elif i == 1:
        fan_(c, 0, 10, .42, t, 3.4)
    else:
        thing(c, THALI, 0, 10, 1.15, 2 * math.sin(t * 2))


@shot(32)
def e32(c, t, u, d):                                            # a kind lie on the phone
    m = [T(32, "बड़ा") - .1, T(32, "पंखा") - .1, T(32, "और खाना...") - .1]; i = sum(t > w for w in m) - 1
    two(c, t, u, lambda: sur(c, 990, 1240, 1.42, t, "warm", ph(SUR, t), Q.rest_f(t), say=32, col=NITE, look=(.4, -.1), smile=.5, brow=(14, -8), lid=.24), lambda: man(c, SAV, 930, 1270, 1.36, t, "happy", ph(SAV, t), Q.rest_f(t), col=HOMEY, flip=True, look=(.2, -.3), mouth={"open": .04, "wide": 1.1, "smile": 1}), "train:pf_n", "train:home_in")
    if i >= 0:
        think(c, 1690, 196, pop(t, m[i]), lambda: (c.save(), c.scale(.86, .86), nice(c, t, i), c.restore()), 1545, 420, 158)
        lab = ("Platform", "Platform का पंखा", "दो biscuit")[i]; chip(c, lab, 330, 130, pop(t, m[i] + .35), (.10, .08, .07), 74, "#ffffff", -3)


@shot(33)
def e33(c, t, u, d):
    a = T(33, "Platform") - .15
    pl(c, "pf_n", t, u, d, lambda: tint(c, lambda: fig(c, S_CALL, 960, 1010, 1.18, t, 0, sway=.3), NITE), (1.05, 1.10), 960, 560, 1); fan_(c, 960, 330, 1.15, t, 1.1 + .15 * math.sin(t)); chip(c, "पंखा ✓" if False else "सच में!", 420, 520, pop(t, T(33, "सच") - .1), GREEN, 110, "#ffffff", -4); tt(c, "Platform का", 150, 1440, 560, pop(t, a), 3, "#ffe27a", NOTEXT)


@shot(34)
def e34(c, t, u, d):
    r = [(T(34, "रोज़") - .1, "रोज़", "8 घंटे", "#ffffff"), (T(34, "तीस") - .1, "दिन", "× 30", "#ffffff"), (T(34, "यानी") - .1, "मेहनत", "240 घंटे", "#ffe27a"), (T(34, "और कमाई...") - .1, "कमाई", "₹0" if t > T(34, "शून्य।") - .1 else "...", "#ff8a7a")]
    pl(c, "pf_d", t, u, d, None, (1.05, 1.12), 960, 560, 9, .55); slate(c, 960, 500, 1.34 * pop(u, .02), t, [(b, s, w, col) for w, b, s, col in r], "हिसाब"); b = T(34, "शून्य।") - .1; tt(c, "₹0", 420, 960, 520, pop(t, b + .25), -5, "#ff6a5a", "#2a0606")


@shot(35)
def e35(c, t, u, d):                                            # the thirtieth day
    a, b = T(35, "साहब") - .15, T(35, "हाथ") - .15
    if t < a:
        pl(c, "pf_d", t, u, 2.4, None, (1.05, 1.10), 960, 560, 8, .7); n = min(30, 1 + int(max(0, u - .1) * 30)); cal(c, 960, 520, 1.75, "दिन", str(n), size=250)
    else:
        w = t - a; q = ez(t, a - .1, b + .1); X = mix(120, 760, q)
        def env(s):
            [envelope(s, 46 + 16 * i, 0 - 14 * i, .40, "", 78 + 7 * i, True) for i in range(3)]
        pl(c, "pf_d", t, w, 4, lambda: (tint(c, lambda: fig(c, B5_WRITE, 1420, 960, 1.18, t, 0, True, sway=.3), DAY_), act(c, SAH, X, 1015, .66, t, DAY_, **{**MOOD["sly"], **(run(120, 760, a - .1, b + .1, t, .66, 15.0)[1] if t < b + .1 else {}), **Q.rest_n(t), **Q.hold_f(t, *HOLDS, env)})), (1.05, 1.20), 900, 590, back=lambda: tr1(c, 1500, t, 0, 3, 1.5)); tt(c, "लिफ़ाफ़े!", 180, 1400, 230, pop(t, T(35, "लिफ़ाफ़े।") - .1), -3, "#ffe27a", "#7a1010")


HOLDS = (900, 380)


@shot(36)
def e36(c, t, u, d):                                            # three papers with great names
    m = [T(36, "certificate।") - .15, T(36, "ID") - .15, T(36, "joining") - .15]; i = sum(t > w for w in m) - 1
    pl(c, "pf_d", t, u, d, lambda: man(c, SAH, 520, 1250, 1.48, t, "greed", Q.chest_n(SAH, t), Q.give_f(t, lv(t), 0), say=36, col=DAY_, look=(.6, 0), smile=1), (1.06, 1.14), 960, 570, 4); confetti(c, t, 70, .9)
    light(c, GLOW, 1370, 520, 8, .7 * (i >= 0)); k = pop(t, m[max(0, i)])
    if i == 0:
        letter_(c, 1370, 540, .92 * k, 3, "CERTIFICATE", None, 1, "#7a4a08")
    elif i == 1:
        idcard(c, 1370, 540, 1.30 * k, -4)
    elif i == 2:
        letter_(c, 1370, 540, .98 * k, 2, "JOINING LETTER")
    tt(c, "Training पूरी!", 130, 1370, 220, pop(t, T(36, "Training") - .1) * (i < 0), -3, "#ffe27a", "#7a1010")


@shot(37)
def e37(c, t, u, d):
    pl(c, "pf_d", t, u, d, lambda: tint(c, lambda: fig(c, B5_JUMP, 1000, 1010 - 54 * abs(math.sin(t * 4.2)), 1.66, t, 0, sway=1.2), DAY_), (1.05, 1.14), 960, 560, back=lambda: tr1(c, 1500, t, 0, 3, 1.5)); confetti(c, t, 130, 1); chip(c, "28 टोपियाँ!", 340, 170, pop(t, T(37) + .02), RED, 120, "#ffffff", -5)


@shot(38)
def e38(c, t, u, d):
    j = -26 * abs(math.sin(t * 7)); b = T(38, "नौकरी") - .1
    two(c, t, u, lambda: sur(c, 960, 1240 + j, 1.42, t, "happy", ph(SUR, t), Q.fist_f(t, lv(t)), say=38, col=DAY_, look=(.4, -.2), smile=1, tears=1), lambda: man(c, SAV, 960, 1240, 1.40, t, "happy", ph(SAV, t), Q.rest_f(t), col=HOMEY, flip=True, look=(.2, -.3), tears=1), "train:pf_d", "train:home_in"); tt(c, "लग गई!!!", 200, 960, 116, pop(t, b), -3, "#ffe27a", "#7a1010"); confetti(c, t, 60, ez(t, b, b + .3))


@shot(39)
def e39(c, t, u, d):                                            # a drum, sweets on credit, a salute
    a, b = T(39, "माँ") - .15, T(39, "और फ़ौजी") - .15
    if t < a:
        pl(c, "village", t, u, 3, lambda: tint(c, lambda: (fig(c, CHEER5, 1130, 985 - 22 * abs(math.sin(t * 7)), 1.25, t, 1, sway=3), fig(c, KIDS_, 1600, 1005 - 16 * abs(math.sin(t * 8)), 1.20, t, 2, sway=3), fig(c, DRUMMER, 620, 1015 - 14 * abs(math.sin(t * 9)), 1.55, t, 0, sway=4)), SUNS), (1.06, 1.12), 960, 590); confetti(c, t, 90, 1)
    elif t < b:
        w = t - a; pl(c, "village", t, w, 3, lambda: (tint(c, lambda: (fig(c, QUEUE[2], 1440, 1010, 1.50, t, 1, True), fig(c, OLDWOMAN, 1680, 1010, 1.36, t, 2, True)), SUNS), man(c, SAV, 540, 1250, 1.44, t, "happy", Q.rest_n(t), {**Q.give_f(t, .5, 6), "hold_f": lambda s: tool(s, SWEETS, .42, 1.0, .62, 0)}, col=SUNS, look=(.6, 0))), (1.06, 1.14), 960, 580, 2); chip(c, "उधार की मिठाई", 1330, 104, pop(t, T(39, "उधार") - .1), GOLD, 96, "#ffffff", 2)
    else:
        w = t - b; q = ez(t, b, b + 3); light_ = 9 * q; pl(c, "village", t, w, 4, lambda: (light(c, GLOW, 900, 420, 9, .75), tint(c, lambda: fig(c, D_SAL, 900, 1015, 1.78, t, 0, sway=.2), SUNS)), (1.06, 1.24), 940, 520)


# ---------- 6. the small line
@shot(40)
def f40(c, t, u, d):
    a = T(40, "अगले") - .1; q = ez(t, T(40, "नीचे") - .1, a + .2); sky(c, (.10, .08, .09), (.22, .15, .12)); c.save(); c.translate(960, 540); z = mix(1.0, 2.30, q); c.scale(z, z); c.translate(-960, -mix(540, 770, q)); letter_(c, 960, 474, 1.0 * pop(u, .02), 0, "JOINING LETTER", "अगले आदेश का इंतज़ार करें"); c.restore()
    if t > a:                                                    # the red line under the small words
        k = ez(t, T(40, "इंतज़ार") - .1, T(40, "इंतज़ार") + .5); c.move_to(420, 788); c.line_to(mix(420, 1500, k), 788); c.set_source_rgb(.88, .10, .08); c.set_line_width(16); c.set_line_cap(RND); c.stroke()


@shot(41)
def f41(c, t, u, d):
    a, b, e = T(41, "एक") - .1, T(41, "दो") - .1, T(41, "कोई") - .1
    pl(c, "home_in", t, u, d, lambda: act(c, SUR, 1130, 1000, .50, t, HOMEY, **{**MOOD["calm" if t < b else "sad"], **Q.rest(t), "look": (-.4, .1), "tears": 0}), (1.05, 1.14), 960, 560, 2, .8); cal(c, 430, 430, 1.22 * pop(t, a), "हफ़्ता", "1" if t < b else "2", size=240); k = pop(t, e)
    if k > .03:                                                 # an empty letter box
        c.save(); c.translate(1600, 470); c.scale(1.25 * k, 1.25 * k); c.rectangle(-14, 120, 28, 330); c.set_source_rgb(.30, .18, .12); c.fill(); box(c, -130, -110, 260, 250, 20, (.72, .14, .12), INK, 8); box(c, -92, -60, 184, 34, 8, (.06, .03, .03), INK, 5, 0); c.rectangle(-60, 26, 120, 70); c.set_source_rgb(.95, .92, .84); c.fill(); word(c, txt("ख़ाली", 62, "#7a1010", "#ffffff", 0), 0, 60); c.restore()


@shot(42)
def f42(c, t, u, d):                                            # back to the place his heart likes
    pl(c, "pf_d", t, u, d, lambda: tint(c, lambda: fig(c, S_WRITE, 1080, 1010, 1.45, t, 0, sway=.4), EVEN), (1.03, 1.22), 1000, 570, 0, .95, back=lambda: tr1(c, 200 + 620 * u, t, 1, 4, 1.5)); dusky(c, .13, (.60, .24, .05))
