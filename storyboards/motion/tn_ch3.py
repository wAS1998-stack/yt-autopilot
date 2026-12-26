# Chapters 7 to 9: an old porter and one question, three papers that are not real, a soldier's choice. Runs inside train_full.py.
from truck_cast import WATCH
from house_cast import DHOL                                     # noqa
VERC = AC.Actor(str(VT / "verma.png"), VERMA)
GARL = None


def board_(c, x, y, k, t, rows, on=1.0):
    """The platform's display with its yellow lights: rows of (train, time, coaches)."""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.scale(k, k); thing(c, SBOARD4, 0, 0, 2.0); c.translate(-425.5, -305.5); c.transform(cairo.Matrix(1, -.0793, 0, 1, 38, 345)); c.rectangle(0, 0, 720, 224); c.set_source_rgb(.03, .03, .04); c.fill()
    for i, r_ in enumerate((("TRAIN", "TIME", "COACH"),) + tuple(rows)):
        if on > .1 + .22 * i:
            [word(c, txt(q, 46, "#ff9d3a" if i else "#7dffa8", "#120600", 0), 120 + 240 * j, 36 + 52 * i) for j, q in enumerate(r_)]
    c.restore()


COACHR = (("NIGHT MAIL", "05:12", "22"), ("GAON EXP", "06:40", "24"), ("LOCAL", "09:05", "16"))


# ---------- 7. one question
@shot(43)
def g43(c, t, u, d):
    a, b = T(43, "लाल") - .1, T(43, "बाज़ू") - .15
    if t < b:
        pl(c, "pf_d", t, u, 5, lambda: (thing(c, SUITS, 1330, 850, 1.15), man(c, BHI, 720, 1250, 1.50, t, "calm", Q.rest_n(t), Q.rest_f(t), col=DAY_, look=(.4, 0), smile=.5)), (1.05, 1.16), 900, 575, 0, 1, back=lambda: tr1(c, 1700 + 200 * u, t, 1, 3, 1.5)); chip(c, "भीमा", 1370, 190, pop(t, T(43, "भीमा।") - .1), RED, 150, "#ffffff", -3); chip(c, "30 साल से कुली", 1370, 420, pop(t, T(43, "तीस") - .1), (.10, .08, .07), 100, "#ffffff", 2)
    else:
        w = t - b; pl(c, "pf_d", t, w, 3, None, (1.2, 1.3), 960, 600, 10, .62); light(c, GLOW, 960, 520, 8, .55); k = pop(t, b); thing(c, BADGE_, 960, 520, 3.4 * k, -3 + 1.5 * math.sin(t * 1.6)); word(c, txt("कुली 30", 150, "#5a3a06", "#ffe9a8", 5), 945, 500, k, -3); q = (t * .5) % 1; star_(c, 760 + 420 * q, 400 + 60 * q, 46, math.sin(q * math.pi), 45, (1, 1, 1), (.9, .7, .3))


@shot(44)
def g44(c, t, u, d):
    pl(c, "pf_d", t, u, d, lambda: (sur(c, 1640, 1240, 1.32, t, "calm", Q.rest(t), col=DAY_, flip=True, look=(.6, 0), smile=.3), man(c, BHI, 500, 1240, 1.44, t, "warm", Q.rest_n(t), Q.give_f(t, lv(t), -6), say=44, col=DAY_, look=(.6, 0), smile=.4)), (1.06, 1.15), 960, 570, 4, back=lambda: tr1(c, 1500, t, 0, 3, 1.5, GRNT))


@shot(45)
def g45(c, t, u, d):
    pl(c, "pf_d", t, u, d, lambda: sur(c, 760, 1260, 1.56, t, "happy", Q.chest_n(SUR, t), Q.give_f(t, lv(t), -6), say=45, col=DAY_, look=(.5, 0), smile=1), (1.10, 1.18), 920, 560, 5, back=lambda: tr1(c, 1800, t, 0, 3, 1.5, GRNT)); chip(c, "नौकरी!", 1440, 300, pop(t, T(45, "नौकरी") - .1), GREEN, 170, "#ffffff", 4)


@shot(46)
def g46(c, t, u, d):                                            # he only points upwards
    a = T(46, "ऊपर") - .25; b = T(46, "board") - .1; q = ez(t, b, b + .9)
    if t < b + .1:
        pl(c, "pf_d", t, u, 5, lambda: man(c, BHI, 700, 1260, 1.52, t, "firm" if t < a else "doubt", Q.rest_n(t), arms_up(t, ez(t, a, a + .45)), col=DAY_, look=(.5, -.55 * ez(t, a, a + .3)), brow=(10, -6)), (1.08, 1.16), 920, 560, 4)
    else:
        w = t - b - .1; pl(c, "pf_d", t, w, 4, None, (1.35, 1.55), 1000, 330, 7, .8); board_(c, 1000, 500, mix(1.35, 1.62, ez(w, 0, 2.6)), t, COACHR, w / .9)


def arms_up(t, q):
    return {"arm_f": {"up": mix(8, 128, q) + 2 * math.sin(t * 2), "bend": mix(16, 8, q), "shape": "point" if q > .35 else "open"}}


def croom(c, t):
    """A control room: small screens with trains on them."""
    for i in range(6):
        x, y = -230 + 230 * (i % 3), -80 + 150 * (i // 3); box(c, x - 100, y - 62, 200, 124, 10, (.05, .10, .14), INK, 6, 0)
        for j in range(3):
            y0 = y - 34 + 34 * j; c.move_to(x - 84, y0); c.line_to(x + 84, y0); c.set_source_rgb(.18, .42, .40); c.set_line_width(4); c.stroke(); q = ((t * (.18 + .05 * j) + i * .31 + j * .4) % 1); c.rectangle(x - 80 + 120 * q, y0 - 7, 42, 14); c.set_source_rgb(*((.45, 1, .62), (1, .72, .25), (.4, .8, 1))[(i + j) % 3]); c.fill()


@shot(47)
def g47(c, t, u, d):                                            # who gave you this work?
    a, b = T(47, "control") - .15, T(47, "तुम्हें...") - .15; q = ez(t, b, b + .8); k = pop(t, a) * (1 - ez(t, b - .3, b - .05))
    pl(c, "pf_d", t, u, d, lambda: man(c, BHI, 640, 1270, 1.56, t, "worry", Q.rest_n(t), Q.give_f(t, lv(t), -4) if t < b else Q.chest_n(BHI, t), say=47, col=DAY_, look=(.6, 0), lid=.1, smile=-.2), (mix(1.08, 1.30, q),) * 2, mix(930, 700, q), mix(565, 520, q), 5, mix(1, .72, q))
    if k > .03:
        think(c, 1390, 330, k, lambda: croom(c, t), 900, 500, 250)
    tt(c, "रखा", 190, 1500, 330, pop(t, T(47, "रखा") - .05), -3, "#ffe27a", "#7a1010"); tt(c, "किसने है?", 190, 1500, 540, pop(t, T(47, "किसने") - .05), -3, "#ffe27a", "#7a1010")


@shot(48)
def g48(c, t, u, d):                                            # the notebook falls
    a = T(48, "कॉपी") - .35; q = max(0, t - a); y = min(930, 300 + 60 * q + 620 * q * q); h = y >= 930; w = max(0, t - (a + .98))
    if t < a:
        pl(c, "pf_d", t, u, 2.4, lambda: sur(c, 760, 1290, 1.78, t, "stun", Q.rest(t), col=DAY_, look=(.35, -.1)), (1.16, 1.24), 930, 560, 6, .85)
    else:
        pl(c, "pf_d", t, q, 3, None, (1.24, 1.32), 960, 760, 9, .62); shake(c, t, 12 * max(0, 1 - w * 4)) if h else None; light(c, GLOW, 960, y - 40, 5, .35); c.save(); c.translate(960, y); c.scale(1, .30 if h else mix(1, .42, min(1, q))); c.save(); c.scale(1.02, 1); c.arc(0, 150 if h else 0, 330, 0, 7) if h else None; c.set_source_rgba(0, 0, 0, .28); c.fill() if h else None; c.restore(); thing(c, DIARY, 0, 0, 2.2, 0 if h else -30 + 300 * q); c.restore()
        for i in range(9):                                      # dust
            if h and w < .8:
                g = math.radians(-170 + 20 * i); c.arc(960 + (220 + 420 * w) * math.cos(g), 960 + (60 + 150 * w) * math.sin(g), 24 * (1 - w), 0, 7); c.set_source_rgba(.95, .92, .86, .6 * (1 - w)); c.fill()


@shot(49)
def g49(c, t, u, d):                                            # one call, ten calls, fifty calls
    m = [(T(49, "एक") - .1, 1), (T(49, "दस") - .1, 10), (T(49, "पचास") - .1, 50)]; b = T(49, "बंद।") - .1; n = 0
    for i, (w, v) in enumerate(m):
        if t > w:
            p = m[i - 1][1] if i else 0; n = int(mix(p, v, min(1, (t - w) / .7)) + .5)
    pl(c, "pf_d", t, u, d, lambda: sur(c, 620, 1250, 1.48, t, "worry" if t < m[2][0] else "fear", ph(SUR, t), Q.rest_f(t), col=EVEN, look=(.5, 0), sweat=2), (1.05, 1.16), 940, 570, 5, .85); dusky(c, .14, (.3, .10, .12))
    def scr():
        c.arc(0, -210, 92, 0, 7); c.set_source_rgb(.26, .34, .52); c.fill(); word(c, txt("साहब", 96, "#ffffff", "#0a1020", 0), 0, -60); word(c, txt("बंद है" if t > b or (t * 1.5) % 1 > .5 and n > 0 else "Calling...", 62, "#ff8a7a" if t > b else "#bcd0f0", "#0a1020", 0), 0, 30); c.arc(0, 260, 76, 0, 7); c.set_source_rgb(.88, .14, .10); c.fill(); c.set_line_width(26); c.set_line_cap(RND); c.arc(0, 292, 46, math.radians(205), math.radians(335)); c.set_source_rgb(1, 1, 1); c.stroke()
    bigphone(c, 1290, 560, .98 * pop(u, .02), scr, 4 + 1.2 * math.sin(t * 22) * (t < b)); num_(c, n, 1690, 330, pop(t, m[0][0]), "#ffffff", 230) if n else None; tt(c, "बार", 110, 1690, 500, pop(t, m[0][0]), 0, "#ffe27a", NOTEXT); stamp(c, "बंद!", 1290, 620, t - b, -14, RED, 210)


@shot(50)
def g50(c, t, u, d):                                            # the card beside a real one
    a, b, e = T(50, "रंग") - .1, T(50, "मुहर") - .1, T(50, "और सूरज") - .15; q = ez(t, e, e + .8); aa = b - .1; f = T(50, "spelling") - .1
    pl(c, "pf_d", t, u, d, None, (1.12, 1.2), 960, 560, 10, .55); c.save(); z = mix(1, 1.62, q); c.translate(960, 540); c.scale(z, z); c.translate(-mix(960, 1400, q), -mix(540, 440, q)); idcard(c, 500, 480, 1.30 * pop(u, .02), -3, True); k = pop(t, T(50, "रखा।") - .3); idcard(c, 1410, 480, 1.30 * k, 3, False); chip(c, "असली", 500, 840, pop(t, T(50, "असली") - .1), GREEN, 120) if q < .05 else None; chip(c, "सूरज का", 1410, 840, k, (.10, .08, .07), 120) if q < .05 else None
    for w, x0, x1, y in ((a, 500, 1410, 295), (b, 760, 1664, 662)):
        if t > w and q < .05:
            for x in (x0, x1):
                c.save(); c.translate(x, y); c.scale(1 if w == b else 3.2, 1); c.arc(0, 0, 92, 0, 7 * min(1, (t - w) * 2.4)); c.restore(); c.set_source_rgb(1, .86, .20); c.set_line_width(13); c.stroke()
    if t > f:                                                   # the wrong letter
        c.save(); c.translate(1546, 306); c.rotate(math.radians(3)); c.scale(1, 1.1); c.arc(0, 0, 46, 0, 7 * min(1, (t - f) * 2.2)); c.restore(); c.set_source_rgb(1, .16, .10); c.set_line_width(12); c.stroke()
    c.restore(); tt(c, "Spelling ही ग़लत!", 150, 960, 850, pop(t, f + .25), -2, "#ffe27a", "#7a1010")
    for w, s in ((a, "रंग अलग"), (b, "मुहर अलग")):
        chip(c, s, 960, 118, pop(t, w) * (1 - ez(t, (b if w == a else e) - .15, b if w == a else e)), RED, 116)


# ---------- 8. window number four
def night_(c, a=.46):
    dusky(c, a, (.02, .04, .18))


@shot(51)
def h51(c, t, u, d):                                            # the news comes to the village, and he takes the night train
    a, b = T(51, "और फ़ौजी") - .15, T(51, "सारे") - .15
    if t < a:
        pl(c, "home_in", t, u, 3, lambda: (man(c, DAD, 620, 1250, 1.48, t, "stun", Q.rest(t), col=HOMEY, look=(.5, 0)), man(c, SAV, 1480, 1240, 1.34, t, "sad", Q.chest_n(SAV, t), Q.rest_f(t), col=HOMEY, flip=True, look=(.6, .1), tears=1)), (1.06, 1.16), 960, 570, 4, .8)
    elif t < b:
        w = t - a; pl(c, "village", t, w, 3.4, None, (1.08, 1.16), 1000, 580, 0, .8, back=lambda: vtr(c, 300 + 820 * w, t)); night_(c, .58); [star_(c, 260 + 190 * i, 90 + 60 * math.sin(i * 2.1), 7, .6 + .4 * math.sin(t * 3 + i), 45, (1, 1, 1), (.7, .8, 1)) for i in range(9)]
        for i in range(2):
            light(c, GLOW, 300 + 820 * w - 120 - 260 * i, 590, 2.4, .5)
    else:
        w = t - b; pl(c, "pf_n", t, w, 3, lambda: man(c, DADB, 760, 1260, 1.56, t, "firm", Q.rest_n(t), {**Q.fist_f(t, 0), "hold_f": lambda s: tool(s, PFOLD, .30, .62, .92, 8)}, col=NITE, look=(.5, 0)), (1.08, 1.20), 930, 560, 3, 1, back=lambda: tr1(c, 1700, t, 0, 3, 1.5, None, 1)); chip(c, "सारे काग़ज़", 1400, 260, pop(t, T(51, "सारे") - .05), GOLD, 120, "#ffffff", 3)


@shot(52)
def h52(c, t, u, d):                                            # window number four
    a = T(52, "खिड़की") - .1; q = ez(t, a, a + .9); X = mix(-60, 700, ez(u, 0, 2.6))
    def go():
        for i in range(4):
            x = (445, 790, 1132, 1480)[i]; on = i == 3 and t > a
            if i < 3 and t > a + .25:
                continue
            light(c, GLOW, x, 400, 4.6, .8 * ez(t, a, a + .4)) if on else None; box(c, x - 62, 206, 124, 92, 14, (.86, .14, .10) if on else (.20, .24, .34), INK, 6); word(c, txt(str(i + 1), 82, "#ffffff", "#140a06", 0), x, 252)
        for who, x, k, extra in ((GOW, X - 330, .50, CARDG), (SUR, X - 150, .50, CARD), (DADB, X + 60, .53, None)):
            act(c, who, x, 1005, k, t, HALL_, **{**MOOD["firm" if who is DADB else "worry"], **(run(-60, 700, T(52) - .02, T(52) + 2.6, t, k, 14.0)[1] if u < 2.6 else {}), **Q.rest(t), **({"front": extra} if extra else {}), "look": (.6, -.1)})
    pl(c, "counter", t, u, d, go, (1.04, 1.34), mix(900, 1130, q), mix(560, 500, q)); tt(c, "खिड़की 4", 180, 560, 160, pop(t, a), -3, "#ffe27a", "#7a1010")


@shot(53)
def h53(c, t, u, d):                                            # false, false, false
    m = [T(53, "Certificate...") - .15, T(53, "ID") - .15, T(53, "Joining") - .15]; h = [TN(53, "नक़ली", i + 1) - .05 for i in range(3)]; i = sum(t > w for w in m) - 1
    if i < 0:
        pl(c, "counter", t, u, 3, lambda: tint(c, lambda: fig(c, CLERK4, 960, 1010, 1.95, t, 0, sway=.2), HALL_), (1.05, 1.16), 960, 600, 3)
    else:
        w = t - m[i]; hit = max(0, 1 - (t - h[i]) * 5) if t > h[i] else 0; pl(c, "counter", t, w, 3, None, (1.2, 1.26), 960, 560, 9, .5); shake(c, t, 22 * hit) if hit else None; k = pop(t, m[i])
        letter_(c, 960, 540, 1.12 * k, 2, "CERTIFICATE", None, 1, "#7a4a08") if i == 0 else idcard(c, 960, 540, 1.75 * k, -3) if i == 1 else letter_(c, 960, 540, 1.12 * k, -2, "JOINING LETTER"); stamp(c, "नक़ली", 960, 560, t - h[i], (-14, 10, -12)[i], RED, 330)


@shot(54)
def h54(c, t, u, d):                                            # there is no such job
    b = T(54, "है ही") - .1; pl(c, "counter", t, u, d, lambda: (tint(c, lambda: fig(c, CLERK4, 1420, 1030, 1.75, t, 0, sway=.2), HALL_), man(c, DADB, 520, 1250, 1.48, t, "firm" if t < T(54, "ऐसी") else "stun", Q.rest(t), col=HALL_, look=(.6, 0), tears=1 if t > b else 0)), (1.05, 1.26), mix(960, 760, ez(t, b, b + 1.5)), 570, 3, .9); dusky(c, .30 * ez(t, b, b + .8), (.02, .02, .08)); tt(c, "है ही नहीं।", 190, 1180, 200, pop(t, b), 0, "#ffffff", NOTEXT)


@shot(55)
def h55(c, t, u, d):
    a, b, e = T(55, "28") - .1, T(55, "करोड़ों") - .1, T(55, "और नौकरी...") - .1; sky(c, (.02, .02, .05), (.09, .08, .14)); tt(c, "28 घर", 220, 960, 210, pop(t, a), 0, "#ffffff", NOTEXT); tt(c, "करोड़ों रुपये", 220, 960, 500, pop(t, b), 0, "#ffe27a", NOTEXT); g = T(55, "कभी") - .1
    if t > e:
        k = pop(t, e); tt(c, "नौकरी", 220, 960, 790, k * (1 if t < g + .3 else max(0, 1 - (t - g - .3) * 1.4)), 0, "#8af0a8", NOTEXT, max(0, min(1, 1 - (t - g - .3) * 1.4)) if t > g + .3 else 1); tt(c, "0", 330, 960, 800, pop(t, g + .5), 0, "#ff6a5a", "#2a0606")


@shot(56)
def h56(c, t, u, d):                                            # nobody cries
    pl(c, "pf_n", t, u, d, lambda: tint(c, lambda: (fig(c, B5_SAD, 1180, 985, 1.62, t, 0, sway=.15), fig(c, S_SAD, 420, 1020, 1.32, t, 2, sway=.15)), NITE), (1.03, 1.16), 900, 640, 0, .9, back=lambda: tr1(c, 900 + 1200 * u, t, 1, 4, 1.5, None, .7))


@shot(57)
def h57(c, t, u, d):
    pl(c, "pf_n", t, u, d, lambda: (man(c, DADB, 1500, 1240, 1.40, t, "sad", Q.rest(t), col=NITE, flip=True, look=(.6, .15), tears=0), gol(c, 580, 1260, 1.50, t, "cry", Q.chest_n(GOW, t), Q.rest_f(t), say=57, col=NITE, look=(.6, .1), tears=2)), (1.06, 1.18), 920, 575, 4, .9)


# ---------- 9. two roads
def sign_(c, x, y, s, sub, col, k, flip=False):
    """A wooden arrow on a post."""
    c.save(); c.translate(x, y); c.scale(k, k); c.rectangle(-16, 40, 32, 330); c.set_source_rgb(.36, .22, .12); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(8); c.stroke(); f = -1 if flip else 1
    c.move_to(-270 * f, -92); c.line_to(210 * f, -92); c.line_to(310 * f, -4); c.line_to(210 * f, 84); c.line_to(-270 * f, 84); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(9); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); word(c, txt(s, 118, "#ffffff", "#140a06", 7), -18 * f, -4); c.restore()


@shot(58)
def h58(c, t, u, d):                                            # the fork
    a = T(58, "दो") - .15; sky(c, (.08, .07, .16), (.62, .30, .22)); ground(c, 640, (.20, .17, .15), (.10, .08, .08))
    for s in (-1, 1):                                           # two roads part
        c.move_to(960 - 170, 1100); c.curve_to(960 - 120, 900, 960 + s * 250 - 60, 760, 960 + s * 640 - 26, 642); c.line_to(960 + s * 640 + 26, 642); c.curve_to(960 + s * 250 + 90, 770, 960 + 130, 900, 960 + 170, 1100); c.close_path(); c.set_source_rgb(.46, .38, .32); c.fill()
    for i in range(26):
        x = 80 * i - 40; h = 40 + 46 * abs(math.sin(i * 1.7)); c.arc(x, 646, h, math.pi, 0); c.set_source_rgb(.10, .08, .14); c.fill()
    house(c, 316, 640, .62, 1, False); light(c, GLOW, 1604, 560, 5.2, .7); box(c, 1500, 520, 210, 122, 4, (.72, .62, .50), INK, 6, 0); c.rectangle(1490, 506, 230, 20); c.set_source_rgb(.16, .32, .46); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(5); c.stroke(); box(c, 1580, 556, 48, 86, 2, (1, .82, .42), INK, 5, 0); act(c, DADB, 960, 1010, .62 * mix(1, .92, min(1, u / d)), t, (.10, .10, .20, .22), **{**MOOD["firm"], **Q.rest(t), "look": (0, -.1)}); sign_(c, 400, 420, "चुप्पी", "", (.34, .36, .44), pop(t, a), True); sign_(c, 1520, 420, "Police", "", (.70, .14, .10), pop(t, a + .25))


@shot(59)
def h59(c, t, u, d):                                            # keep quiet, or be the first to be blamed
    a, b, e = T(59, "Police") - .15, T(59, "पहली") - .15, T(59, "क्योंकि") - .15
    if t < a:
        pl(c, "village", t, u, 3, lambda: (tint(c, lambda: [fig(c, s, x, 1005, k, t, i, x > 900) for i, (s, x, k) in enumerate(((OLDMAN, 420, 1.35), (QUEUE[2], 620, 1.40), (OLDWOMAN, 1330, 1.40), (QUEUE[4], 1530, 1.45)))], SUNS), act(c, DAD, 960, 1010, .54, t, SUNS, **{**MOOD["sad"], **Q.rest(t), "tears": 0})), (1.04, 1.10), 960, 600, 0, .95); chip(c, "इज़्ज़त बची रहेगी", 960, 108, pop(t, T(59, "इज़्ज़त") - .1), GREEN, 104)
    elif t < e:
        w = t - a; q = ez(t, b, b + .5); pl(c, "thana_out", t, w, 4, lambda: man(c, DADB, 960, 1290, 1.50, t, "firm" if t < b else "worry", Q.rest(t), col=DAY_, look=(.1, 0)), (1.05, 1.12), 960, 580, 5, .75)
        for i, (x, y, r) in enumerate(((600, 420, -84), (1320, 400, 84), (520, 640, -96), (1400, 620, 96), (640, 190, -72), (1280, 170, 72))):
            k = ez(t, b + .07 * i, b + .07 * i + .22)
            if k > .02:
                q_ = math.radians(r); dx, dy = (1 - k) * 700 * math.copysign(1, r), 0; arm_(c, x + dx + 8 * math.sin(t * 5 + i), y, 1.20, r, (SAV, BHI, MUK, SUR, GOW, SAV)[i], "fore_point", 900)
    else:
        w = t - e; pl(c, "village", t, w, 4, lambda: (act(c, DAD, 620, 1000, .60, t, SUNS, **{**MOOD["warm"], **run(420, 620, e, e + 3, t, .6, 9.0)[1], **Q.rest(t)}), tint(c, lambda: fig(c, B5_WRITE, 1180, 985, 1.20, t, 1, sway=1), SUNS)), (1.06, 1.12), 940, 580, 0, .95); old_(c, None, .3) if False else None; dusky(c, .22, (.35, .20, .05)); tt(c, "इन्हें लाए... वही थे", 124, 1290, 200, pop(t, T(59, "वही") - .1), 0, "#ffffff", NOTEXT)


@shot(60)
def h60(c, t, u, d):                                            # the whole night
    q = min(1, u / max(.1, d)); pl(c, "pf_n", t, u, d, lambda: (clockf(c, 1494, 420, 112, 11 + 6 * q, (6 * q % 1) * 60, flip=True), tint(c, lambda: fig(c, D_BENCH, 960, 1010, 1.70, t, 0, sway=.08), NITE)), (1.03, 1.22), 1010, 620, 0, .88)
    for i in range(3):
        x = ((t * 34 + i * 520) % 1900) - 60; c.arc(x, 880 + 20 * math.sin(t + i * 2), 4, 0, 7); c.set_source_rgba(1, 1, .8, .35); c.fill()


@shot(61)
def h61(c, t, u, d):                                            # beret straight, medals back on
    a, b, e, g = T(61, "दादा") - .15, T(61, "टोपी") - .15, T(61, "और एक-एक") - .15, T(61, "फिर से") - .1
    if t < b:
        pl(c, "pf_d", t, u, 3, lambda: (light(c, GLOW, 1050, 330, 12, .7), tint(c, lambda: fig(c, D_BENCH, 960, 1010, 1.70, t, 0, sway=.1), SUNS) if t < a + .1 else act(c, DADB, 1010, 1010, .66, t, SUNS, **{**MOOD["firm"], **Q.rest(t), "look": (.4, -.1)})), (1.05, 1.14), 960, 600); dusky(c, .12, (1, .55, .12))
    elif t < e:
        w = t - b; (ex, ey), (cx, cy) = Q.ear(DADB); j = 5 * math.sin(t * 9) * (w > .35); pl(c, "pf_d", t, w, 2.4, lambda: (light(c, GLOW, 900, 380, 12, .5), man(c, DADB, 860, 1330, 1.72, t, "firm", {"arm_n": {"hand": (cx - 96 + j, cy + 66), "elbow": -1, "shape": "fist", "short": .92, "short_f": .9}}, Q.rest_f(t), col=SUNS, look=(.4, 0), tilt=2 - .4 * j)), (1.06, 1.12), 940, 560, 7); dusky(c, .10, (1, .55, .12))
    elif t < g:
        w = t - e; pl(c, "pf_d", t, w, 3, lambda: (light(c, GLOW, 960, 380, 12, .55), tint(c, lambda: fig(c, D_PIN, 960, 1520, 2.9, t, 0, sway=.12), SUNS)), (1.03, 1.12), 960, 560, 7); dusky(c, .10, (1, .55, .12))
        q = (t * 1.1) % 1; star_(c, 1068, 452, 56, math.sin(q * math.pi), 45, (1, 1, 1), (1, .85, .4))
    else:
        w = t - g; sky(c, (.10, .12, .07), (.30, .30, .16)); light(c, GLOW, 960, 480, 11, .65); k = pop(t, g); thing(c, MEDALS, 960, 470, 2.6 * k, 1.6 * math.sin(t * 2))
        for i in range(3):
            q = ((t - g) * 1.1 - i * .24) % 1.4; star_(c, (650, 960, 1274)[i], 716, 70, math.sin(min(1, q) * math.pi) if t > g + .24 * i else 0, 45, (1, 1, 1), (1, .85, .4))


@shot(62)
def h62(c, t, u, d):                                            # he never showed his back
    pl(c, "pf_d", t, u, d, lambda: (light(c, GLOW, 760, 420, 12, .55), man(c, DADB, 760, 1290, 1.70, t, "firm", Q.rest_n(t), Q.fist_f(t, lv(t)), say=62, col=SUNS, look=(.5, -.05))), (1.10, 1.28), 900, 540, 7); dusky(c, .08, (1, .55, .12))


@shot(63)
def h63(c, t, u, d):                                            # up the steps
    q = min(1, u / max(.1, d)); a = T(63, "थाने") - .3; v = ez(t, a, a + 1.1)
    def go():
        light(c, GLOW, 1560, 400, 7, .55 + .25 * v); [ray(c, 1560, 420, 96 + 13 * i + 2 * math.sin(t * .7 + i), 900, 60, .08) for i in range(8)]
        if v <= 0:                                              # he walks to the steps
            X = mix(560, 1230, min(1, u / max(.3, a - T(63)))); act(c, DADB, X, 706, .36, t, DAY_, **{**MOOD["firm"], **run(560, 1230, T(63) - .05, a + .05, t, .36, 15.0)[1], **Q.rest(t), "look": (.6, -.1)})
        else:
            tint(c, lambda: fig(c, D_CLIMB, mix(1296, 1330, v), mix(706, 694, v), .66, t, 0, rot=.5 * math.sin(t * 3), sway=.1), DAY_)
    pl(c, "thana_out", t, 0, 1, go, (mix(1.30, 1.96, q),) * 2, mix(1080, 1370, ez(q, 0, .8)), mix(560, 500, q))
