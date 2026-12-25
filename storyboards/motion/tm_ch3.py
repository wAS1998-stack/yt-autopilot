# Chapters 6 to 8 of the machine story: a stranger's order, a clever wife, a wet cloth and one question. Runs inside machine_full.py.


def fact_(c, t, u, d, f, z=(1.04, 1.12), k=.85, blur=2):
    old_(c, lambda: loc(c, "machine:factory", 960, 570, mix(z[0], z[1], u / d), f, 0, blur, k), .32)


def gogg_(c, x, y, k, rot=0):
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k * 1.05); w, h = GOGG.get_width() / 2, GOGG.get_height() / 2; c.translate(-w / 2, -h / 2); P.put(c, GOGG, .5); c.restore()


def stranger(c, x, y, k, t, mood="sly", say=None, look=(.6, 0), *arms, **q):
    """The professor before he was a professor: dark coat, dark glasses."""
    man(c, PRO, x, y, k, t, mood, *(arms or (Q.rest(t),)), say=say, col=(.05, .03, .04, .52), look=look, still=.25, **q)
    e = PRO.c; hk = e["head_k"]; ex = (e["eyes"][0][0] + e["eyes"][1][0]) / 2; ey = (e["eyes"][0][1] + e["eyes"][1][1]) / 2; nx, ny = e["J"]["neck"]; bx, by = e["J"]["neck_b"]; hx, hy = e["J"]["hip"]
    X, Y = bx + (ex - nx) * hk - hx, by + (ey - ny) * hk - hy; gogg_(c, x + (X + 3) * k, y + (Y + 2) * k, .335 * k, -2)


# ---------- 6. four months earlier
@shot(50)
def g50(c, t, u, d):
    a = T(50, "वहाँ") - .1; b = T(50, "काले") - .1
    if t < a:
        fact_(c, t, u, 4, lambda: (mach(c, 1290, 990, 1.35, 0, 0, 1.0), fig(c, WELDER_, 640, 1020, 1.9, t, 0, sway=.3), spark(c, t, 950, 655, 22, 1.0))); cap_card(c, "4 महीने पहले", u, 3.0, 960, 150, 110)
    else:
        w = t - a; q = ez(t, a, a + 1.6)
        def go():
            light(c, GLOW, 1290, 560, 7, .35); stranger(c, mix(1900, 1240, q), 1240, 1.42, t, "calm", None, (.5, 0)); man(c, BIR, 480, 1240, 1.36, t, "calm", Q.rest(t), col=(.10, .08, .06, .10), look=(.6, 0))
        fact_(c, t, w, 4, go, (1.05, 1.14)); tt(c, "काला चश्मा...", 130, 1330, 180, pop(t, b), 3, "#ffffff", "#2a1a08")


@shot(51)
def g51(c, t, u, d):
    a = T(51, "और काम") - .1
    fact_(c, t, u, d, lambda: stranger(c, 640, 1290, 1.62, t, "sly", 51, (.6, 0), Q.rest_n(t), Q.finger_f(t, lv(t)) if t > a else Q.give_f(t, lv(t))), (1.12, 1.26), .75, 6)
    k = pop(t, T(51, "tank") - .1) * (t < a); c.save(); c.translate(1400, 430); c.scale(max(.01, k), max(.01, k)); mach(c, 0, 0, .78, 0, 0, 1.0) if k > .03 else None; c.restore(); tt(c, "10 कुर्सियाँ", 120, 1400, 560, pop(t, T(51, "दस") - .1) * (t < a), 0, "#ffffff", "#2a1a08"); tt(c, "पता न चले!", 170, 1380, 260, pop(t, T(51, "पता") - .1), 3, "#ffe27a", "#5a2208")


@shot(52)
def g52(c, t, u, d):                                            # silver over iron
    a = T(52, "Tank बना।") - .1; b = T(52, "उस पर") - .1; q = 1 - ez(t, b, VO.span[52][1] - .3)
    if t < a:
        paper(c, t, ((.16, .10, .05), (.40, .26, .12))); sheet_(c, 960, 530, 1.1 * pop(u, .02), -3, 900, 700, lambda s: (word(s, txt("सौदा", 130, "#1b1410", "#ffffff", 0), 0, -240), word(s, txt("₹40 लाख", 210, "#a01818", "#ffffff", 0), 0, -20, pop(t, T(52, "40") - .1)), lines_(s, -340, 150, 680, 4)))
    else:
        w = t - a
        fact_(c, t, w, 4, lambda: mach(c, 960, 1000, 1.72, t, 1.0 if t > b else 0, q), (1.03, 1.12), 1.0, 0)
        if b < t and q > .02:
            x = 960 - 800 + 1600 * q
            for i in range(14):
                v = (t * 2 + i / 14) % 1; c.save(); c.translate(x - 90 * v, 700 + 220 * math.sin(i * 2.4) * v); c.scale(.4 + v, .4 + v); c.translate(-100, -100); P.put(c, PUFF, 1, .6 * (1 - v)); c.restore()


@shot(53)
def g53(c, t, u, d):
    a = T(53, "यानी") - .1; spot(c, 960, 990, 900, .17); z = mix(1.02, 1.08, u / d); c.save(); c.translate(960, 640); c.scale(z, z); c.translate(-960, -640); mach(c, 960, 1000, 1.55, t, 1.3); c.restore()
    tt(c, "₹40 लाख", 150, 420, 210, pop(u, .05), 0, "#d8d0c0", "#2a2218"); arrow_side(c, 860, 215, .55 * pop(t, T(53) + .1)); tt(c, "₹25 करोड़!", 190, 1390, 210, pop(t, T(53, "25") - .05), -2, "#ffe27a", "#7a1010"); stamp(c, "62 गुना!", 960, 610, t - T(53, "62") + .1, -8, RED, 200)


# ---------- 7. nobody listens
@shot(54)
def h54(c, t, u, d):
    def go():
        x, p, g = steps(-200, 1320, T(54) - .3, VO.span[54][1] + .3, t, .72); act(c, BIR, x, 1010, .72, t, SUN, **{**MOOD["fear"], **p, "look": (.6, 0)}); act(c, SETH, 1640, 1010, .72, t, SUN, **{**MOOD["happy"], **Q.rest(t), "flip": True})
    moh(c, t, u, d, go, (1.04, 1.16), 1000, 600); cap_card(c, "इतवार की सुबह", u, 2.6, 960, 150, 100)


@shot(55)
def h55(c, t, u, d):
    a = T(55, "ये मशीन") - .1
    moh(c, t, u, d, lambda: (man(c, SETH, 1450, 1240, 1.34, t, "doubt", Q.belly_n(SETH, t), Q.rest_f(t), col=SUN, flip=True, look=(.6, 0)), man(c, BIR, 520, 1240, 1.42, t, "fear" if t < a else "worry", Q.rest_n(t), Q.give_f(t, lv(t)) if t < a else {"arm_f": {"hand": (690, 250), "shape": "open", "short": .8}}, say=55, col=SUN, look=(.7, 0), sweat=2)), (1.06, 1.15), 960, 570, 4)
    tt(c, "मैंने जोड़ा है!", 160, 960, 180, pop(t, T(55, "मैंने") - .1), -3, "#ffe27a", "#7a1010")


@shot(56)
def h56(c, t, u, d):
    a = T(56, "और ये...") - .1
    moh(c, t, u, d, lambda: (mach(c, 1500, 930, 1.0, t, 1), man(c, SETH, 700, 1280, 1.60, t, "happy" if t < a else "greed", Q.belly_n(SETH, t), Q.point_f(t, lv(t), 62) if t > a else Q.give_f(t, lv(t)), say=56, col=SUN, look=(.7, 0), smile=1)), (1.10, 1.22), 920, 550, 5); tt(c, "विज्ञान है!", 190, 1340, 230, pop(t, T(56, "विज्ञान") - .1), 3, "#8fd0ff", "#0c2038")


def cert(c, t=0.0, num=0.0):
    """The certificate: a big seal, and far below a small telephone number."""
    box(c, -400, -290, 800, 580, 8, (.99, .97, .90), (.62, .46, .14), 12, 0); box(c, -376, -266, 752, 532, 4, (.99, .97, .90), (.62, .46, .14), 4, 0); word(c, txt("CERTIFICATE", 96, "#7a5a10", "#ffffff", 0), 0, -190); word(c, txt("Time Machine No. 1", 50, "#1b2a5a", "#ffffff", 0), 0, -110)
    lines_(c, -300, -60, 600, 3, 34); c.save(); c.translate(230, 130); c.arc(0, 0, 92, 0, 7); c.set_source_rgb(.80, .12, .10); c.fill_preserve(); c.set_source_rgb(.45, .04, .04); c.set_line_width(7); c.stroke(); c.arc(0, 0, 70, 0, 7); c.set_source_rgb(1, .86, .5); c.set_line_width(5); c.stroke(); word(c, txt("OK", 66, "#ffe9a8", "#5a0808", 4), 0, 0); c.restore(); word(c, txt("Phone: 0512-XXXXXX", 44 if num else 34, "#1b1410", "#ffffff", 0), -150, 214)


@shot(57)
def h57(c, t, u, d):
    moh(c, t, u, d, lambda: man(c, PRO, 620, 1250, 1.50, t, "happy", Q.hip_n(PRO, t), Q.hold_f(t, 1010, 130, lambda s: (s.save(), s.translate(130, -90), s.rotate(-.06), s.scale(.62, .62), cert(s), s.restore())), say=57, col=SUN, look=(.5, 0), smile=1), (1.08, 1.18), 960, 560, 5); star_(c, 1560, 260, 60, abs(math.sin(t * 4)), t * 50, (1, 1, 1), (.9, .8, .4))


@shot(58)
def h58(c, t, u, d):                                            # thrown out
    a = T(58, "धक्के") - .15; q = ez(t, a, a + .8)
    def go():
        for x, f_, fl in ((1250, MUSCLE, False), (1520, COUPLE, True), (1780, OLDMAN, True)):
            fig(c, f_, x, 1020, 1.6, t, x, fl)
        x = mix(900, 330, q); c.save(); c.translate(x, 1010 - 130 * math.sin(math.pi * q)); c.rotate(-.55 * math.sin(math.pi * min(1, q * 1.1))); act(c, BIR, 0, 0, .72, t, SUN, **{**MOOD["fear" if t < a + .8 else "sad"], **(Q.cheer(t) if 0 < q < 1 else Q.rest(t)), "tears": 0}); c.restore()
        if q > .05:
            for i in range(7):
                v = min(1, (t - a) * 1.2 + i * .05); c.save(); c.translate(x + 120 + 60 * i * v, 990 - 50 * v); c.scale(.5 + v, .4 + .7 * v); c.translate(-100, -100); P.put(c, PUFF, 1, .6 * (1 - v)); c.restore()
    moh(c, t, u, d, go, (1.04, 1.12), 940, 590); tt(c, "बाहर!", 230, 480, 250, pop(t, a), -7, "#ffffff", "#7a1010")


@shot(59)
def h59(c, t, u, d):                                            # they saw the seal, she saw the number
    a = T(59, "पर सावित्री") - .1; b = T(59, "नीचे") - .1; q = ez(t, b, b + .8); loc(c, "machine:mohalla", 960, 560, 1.2, None, 0, 9, .55); c.save(); z = mix(1.45, 2.9, q); c.translate(960, 500); c.scale(z, z); c.translate(150 * q, -205 * q); c.rotate(mix(-.04, 0, q)); cert(c, t, 1.0)
    if t < a:
        k = pop(t, T(59, "मोहर") - .1); c.arc(230, 130, 118 * k, 0, 7); c.set_source_rgb(.10, .45, .85); c.set_line_width(12); c.stroke() if k > .03 else c.new_path()
    c.restore()
    if q > .3:                                                  # her magnifying glass
        c.arc(960, 540, 330, 0, 7); c.set_source_rgb(.20, .14, .10); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(.86, .70, .30); c.set_line_width(20); c.stroke(); c.move_to(1200, 780); c.line_to(1420, 1010); c.set_source_rgb(.20, .14, .10); c.set_line_width(70); c.set_line_cap(RND); c.stroke()


@shot(60)
def h60(c, t, u, d):
    a = T(60, "और code") - .1
    moh(c, t, u, d, lambda: man(c, SAV, 700, 1260, 1.55, t, "doubt" if t < a else "sly", Q.rest_n(t), Q.finger_f(t, lv(t)), say=60, col=SUN, look=(.7, 0), smile=.5 if t > a else -.1), (1.10, 1.22), 900, 550, 5); tt(c, "0512?!", 250, 1380, 300, pop(t, T(60, "code") - .1), 3, "#ffe27a", "#7a1010")


@shot(61)
def h61(c, t, u, d):
    a = T(61, "phone") - .15
    def go():
        fig(c, PHONER, 1330, 1000, 1.5, 0, 0, sway=0, rot=2 * math.sin(t * 40) * 0); man(c, SAV, 760, 1240, 1.42, t, "calm" if t < a else "sly", {**Q.chest_n(SAV, t)} if t < a else Q.phone_arm(SAV, t, EAR), Q.rest_f(t), col=HOMEY, look=(.6, .1), smile=.4)
    bedr(c, t, u, d, go, (1.08, 1.20), 960, 560, 4)


# ---------- 8. the big day
def gr(c, t, u, d, f, z=(1.04, 1.12), cx=960, cy=570, blur=0, k=1.0, front=False, rot=0):
    loc(c, "machine:ground", cx, cy, mix(z[0], z[1], u / d), f, rot, blur, k)
    if front:
        heads(c, t, 1012, 1.0, 9, -30, 250, amp=0)


@shot(62)
def i62(c, t, u, d):
    a = T(62, "24") - .1
    def go():
        mach(c, 960, 890, 1.15, t, 1)
        for i, (f_, x) in enumerate(((OLDMAN, 170), (COUPLE, 440), (OLDWOMAN, 700), (MUSCLE, 1230), (COUPLE, 1500), (OLDMAN, 1780))):
            fig(c, f_, x, 1040, 1.5, t, i, x > 960 and f_ is not MUSCLE); k = pop(t, T(62, "90-90") - .1 + .05 * i); note_(c, x + 40, 620 + 8 * math.sin(t * 4 + i), .8 * k, 10 * math.sin(t * 3 + i), "₹") if k > .03 else None
    gr(c, t, u, d, go, (1.03, 1.14), 960, 600); tt(c, "24 परिवार", 170, 960, 170, pop(t, a), -2, "#ffe27a", "#7a1010")


@shot(63)
def i63(c, t, u, d):
    gr(c, t, u, d, None, (1.1, 1.2), 960, 560, 7, .6); slate(c, 960, 480, 1.25 * pop(u, .02), t, (("24 परिवार", "× ₹90,000", T(63) + .15, "#ffe27a"), ("एक दिन में", "₹21,60,000", T(63, "21") - .1, "#ff9d7a")), "हिसाब")


@shot(64)
def i64(c, t, u, d):
    a = T(64, "25") - .1
    gr(c, t, u, d, lambda: (mach(c, 1180, 940, 1.35, t, 1), man(c, PRO, 560, 1240, 1.42, t, "happy", Q.rest_n(t), Q.give_f(t, lv(t), 20), say=64, col=SUN, look=(.5, 0), smile=1)), (1.05, 1.14), 960, 570, 2, front=True); number_(c, "25?", 1440, 230, pop(t, a), "#8fd0ff", t=t)


@shot(65)
def i65(c, t, u, d):                                            # a wet cloth
    a = T(65, "और तभी") - .1; b = T(65, "बिरजू।") - .1
    if t < a:
        gr(c, t, u, 3, lambda: (mach(c, 1290, 940, 1.2, t, 1), man(c, SETH, mix(420, 640, u / 3), 1240, 1.40, t, "greed", Q.belly_n(SETH, t), Q.hold_f(t, 1010, 190, lambda s: notes(s, 20, -30, .8, 6)), col=SUN, look=(.7, 0))), (1.05, 1.12), 960, 570, 2)
    else:
        w = t - a; q = ez(t, a, b + .2)
        def go():
            man(c, BIR, 940, 1240, mix(.9, 1.45, q), t, "firm", Q.rest_n(t), Q.hold_f(t, 1000, 200, lambda s: thing(s, CLOTH_, 20, 30, .95, 6 * math.sin(t * 3))), col=SUN, look=(.55, 0))
            for x, s in ((340, -1), (1590, 1)):                 # the crowd opens like a curtain
                X = x + s * 330 * q; fig(c, COUPLE, X, 1060, 1.9, t, x, s > 0); fig(c, OLDMAN, X + s * 230, 1060, 1.85, t, x + 1, s > 0)
        gr(c, t, w, 4, go, (1.05, 1.16), 960, 580, 2); tt(c, "गीला कपड़ा!", 150, 1360, 200, pop(t, T(65, "गीला") - .1), 3, "#8fd0ff", "#0c2038")


@shot(66)
def i66(c, t, u, d):                                            # he pays the fine first
    a = T(66, "ये लीजिए") - .1; b = T(66, "अब...") - .1
    gr(c, t, u, d, lambda: (man(c, PRO, 1480, 1240, 1.36, t, "calm" if t < a else "stun", Q.rest(t), col=SUN, flip=True, look=(.6, 0)), man(c, BIR, 520, 1240, 1.42, t, "calm", Q.rest_n(t), Q.give_f(t, lv(t)) if t < a else Q.hold_f(t, 1005, 130, lambda s: note_(s, 34, -46, 1.15, -8)) if t < b else Q.point_f(t, lv(t), 66), say=66, col=SUN, look=(.7, 0), smile=.7)), (1.06, 1.16), 960, 570, 3); tt(c, "छू लूँ?", 220, 1000, 200, pop(t, T(66, "छू लूँ?") - .05), -3, "#ffe27a", "#7a1010")


@shot(67)
def i67(c, t, u, d):
    a = T(67, "बिरजू") - .1; b = T(67, "चाँदी") - .1; e = T(67, "एक तारा।") - .15
    if t < b:
        gr(c, t, u, 4, lambda: (mach(c, 1320, 960, 1.45, t, 1, 0), fig(c, RUBBER, 640 + 16 * math.sin(t * 9) * (t > a), 1040, 2.15, t, 0, sway=.3)), (1.05, 1.16), 1000, 580, 2, front=t < a)
    else:
        q = mix(.1, 1.0, ez(t, b, e)); v = t * 6.5; c.save(); z = mix(1.0, 1.18, ez(t, e, e + 1.2)); c.translate(1085, 566); c.scale(z, z); c.translate(-1085, -566); under(c, t, q, min(1, pop(t, e)) if t > e else 0)
        if t < e + .3:
            o = ez(t, e, e + .3); arm_(c, 985 + 260 * math.sin(v) * q - 900 * o, 640 + 70 * math.cos(v * 1.3), 2.4, -80, BIR, "fore_fist", 1300, (.33, .33, .24)); thing(c, CLOTH_, 1000 + 260 * math.sin(v) * q - 900 * o, 665 + 70 * math.cos(v * 1.3), 1.5, 10 * math.sin(v))
        c.restore(); light(c, GLOW, 1085, 566, 8, .7 * ez(t, e, e + .4)); flash(c, t - e, .6, .14) if t > e else None


@shot(68)
def i68(c, t, u, d):                                            # one on every joint
    P3 = ((-.40, -.18), (-.24, -.85), (.02, -.92), (.24, -.86), (.41, -.20), (-.10, -.12)); w3 = (T(68) + .05, T(68, "फिर तीसरा।") - .05, T(68, "हर") - .05, T(68, "हर") + .12, T(68, "हर") + .24, T(68, "हर") + .36)
    def go():
        K = 1.72; W_, H_ = MACH.get_width() / 2 * K, MACH.get_height() / 2 * K; mach(c, 960, 990, K, t, .8)
        for (px, py), w in zip(P3, w3):
            k = pop(t, w)
            if k > .03:
                X, Y = 960 + px * W_, 990 + py * H_; c.save(); c.translate(X, Y); c.scale(1.4, 1); c.arc(0, 0, 62 * k, 0, 7); c.restore(); c.set_source_rgb(*RUSTY); c.fill_preserve(); c.set_source_rgb(.92, .94, .98); c.set_line_width(7); c.stroke(); star_(c, X, Y, 46, k, -90, glow=.7)
    gr(c, t, u, d, go, (1.03, 1.12), 960, 600); tt(c, "हर जोड़ पर तारा!", 160, 960, 170, pop(t, T(68, "वही") - .1), -2, "#ffe27a", "#7a1010")


@shot(69)
def i69(c, t, u, d):
    a = T(69, "विदेश") - .1
    gr(c, t, u, d, lambda: man(c, PRO, 700, 1290, 1.62, t, "fear", Q.rest_n(t), Q.shrug(t, lv(t)) if False else Q.give_f(t, lv(t), 8), say=69, col=SUN, look=(.6, 0) if t < a else (-.4, -.2), sweat=3), (1.12, 1.26), 920, 550, 5); tt(c, "संयोग?!", 210, 1370, 230, pop(t, T(69, "संयोग") - .1), 4, "#ffffff", "#7a1010")


@shot(70)
def i70(c, t, u, d):
    a = T(70, "और तब") - .1
    if t < a:
        def go():
            for i, (f_, x) in enumerate(((OLDMAN, 300), (COUPLE, 640), (OLDWOMAN, 1010), (MUSCLE, 1350), (COUPLE, 1680))):
                fig(c, f_, x, 1040, 1.65, t, i, int(t * 1.6 + i) % 2 == 0 and f_ is not MUSCLE)
        gr(c, t, u, 3, go, (1.04, 1.10), 960, 590, 1)
        for i in range(4):
            tt(c, "?", 170, 330 + 430 * i, 230 + 40 * math.sin(t * 3 + i), pop(t, T(70, "उलझ") + .08 * i), 12 * math.sin(t * 2 + i), "#ffe27a", "#7a1010")
    else:
        w = t - a; gr(c, t, w, 4, lambda: man(c, BIR, 860, 1330, 1.80, t, "calm", Q.rest(t), col=SUN, look=(.6, .1), smile=.35), (1.16, 1.36), 920, 540, 6)


@shot(71)
def i71(c, t, u, d):                                            # sixty less thirty-five
    gr(c, t, u, d, lambda: man(c, BIR, 420, 1240, 1.36, t, "calm", Q.rest_n(t), Q.finger_f(t, lv(t)), say=71, col=SUN, look=(.7, -.05), smile=.4), (1.05, 1.10), 960, 570, 6, .75); slate(c, 1270, 470, 1.0 * pop(u, .02), t, (("मशीन घटाए", "35", T(71, "35") - .1, "#ff9d7a"), ("60 − 35", "= 25", T(71, "60") - .1, "#8af0a8")), "हिसाब")


@shot(72)
def i72(c, t, u, d):
    gr(c, t, u, d, lambda: (man(c, PRO, 1460, 1240, 1.34, t, "calm", Q.rest(t), col=SUN, flip=True, look=(.6, 0), sweat=1), man(c, BIR, 560, 1240, 1.42, t, "calm", Q.rest_n(t), Q.give_f(t, lv(t)), say=72, col=SUN, look=(.7, 0), smile=.7)), (1.06, 1.12), 960, 570, 4)


@shot(73)
def i73(c, t, u, d):
    gr(c, t, u, d, lambda: man(c, PRO, 760, 1390, 2.0, t, "fear", Q.rest(t), say=73, col=SUN, look=(.6, .1), sweat=3), (1.20, 1.36), 900, 540, 7); number_(c, "45", 1430, 300, pop(t, T(73, "पैंतालीस।") - .05), "#ffe27a", "#7a1010", 330, t)


@shot(74)
def i74(c, t, u, d):                                            # a professor of ten
    a = T(74, "तो पहले") - .1; b = T(74, "हम भी") - .1
    gr(c, t, u, d, lambda: (man(c, PRO, 1560, 1240, 1.24, t, "stun", Q.rest(t), col=SUN, flip=True, look=(.6, 0), sweat=3) if t < b else None, man(c, BIR, 460, 1240, 1.40, t, "happy" if t > a else "calm", Q.rest_n(t), Q.finger_f(t, lv(t)) if t < a else Q.give_f(t, lv(t), 6), say=74, col=SUN, look=(.7, 0), smile=1)), (1.05, 1.14), 960, 570, 4)
    if t < a + .1:
        slate(c, 1160, 330, .66 * pop(t, T(74) - .05), t, (("45 − 35", "= 10!", T(74, "दस!") - .1, "#8af0a8"),), None)
    if t > b:
        k = pop(t, b); think(c, 1330, 420, k, lambda: (c.save(), c.scale(1.35, 1.35), fig(c, BOYPROF, 0, 190, 1.10, t, 0, sway=.6), c.restore()), 700, 520, 330)


@shot(75)
def i75(c, t, u, d):                                            # one second of silence
    a = T(75, "और फिर...") + .35
    def go():
        for i, (f_, x) in enumerate(((LAUGHB[0], 300), (COUPLE, 640), (MUSCLE, 980), (LAUGHG[0], 1300), (OLDWOMAN, 1560), (LAUGHB[0], 1800))):
            fig(c, f_, x, 1040 - (24 * abs(math.sin(t * 8 + i * 1.3)) if t > a else 0), 1.72, t if t > a else 0, i, x > 1400)
    gr(c, t if t > a else a, u, d, go, (1.04, 1.12), 960, 590, 0, 1.0, False, .5 * math.sin(t * 24) * (a < t < a + 1.2)); dark(c, .34 * (1 - ez(t, a - .1, a + .1)))
    if t > a:
        for i in range(5):
            tt(c, "हा हा!", 110 + 20 * (i % 3), 260 + 350 * i, 210 + 90 * (i % 2) + 20 * math.sin(t * 7 + i), pop(t, a + .1 * i), 10 * math.sin(t * 5 + i), "#ffe27a", "#7a1010")


@shot(76)
def i76(c, t, u, d):
    gr(c, t, u, d, lambda: (fig(c, LAUGHB[0], 1560, 1040, 1.8, t, 3, True), man(c, GOLU, 700, 1250, 1.50, t, "happy", Q.belly_n(GOLU, t, 1), Q.give_f(t, lv(t), 10), say=76, col=SUN, look=(.7, 0), smile=1)), (1.08, 1.18), 920, 560, 4); chip(c, "Class 5 में admission!", 1300, 190, pop(t, T(76, "School") - .1), BLUE, 90, "#ffffff", 3)


@shot(77)
def i77(c, t, u, d):
    a = T(77, "तबीयत") - .1; gr(c, t, u, d, lambda: man(c, PRO, 860 - 180 * ez(t, a, VO.span[77][1] + .4), 1260, 1.52, t, "fear", Q.belly_n(PRO, t, 1), Q.rest_f(t), say=77, col=SUN, look=(.6, 0), sweat=3, flip=True), (1.10, 1.20), 960, 560, 5)


@shot(78)
def i78(c, t, u, d):                                            # and who stands there
    a = T(78, "और सामने") - .15; b = T(78, "और पुलिस") - .1
    if t < a:
        def go():
            mach(c, 1400, 950, 1.1, t, 1); x = mix(900, 420, u / max(.4, a - T(78) + .1)); act(c, PRO, x, 1015, .74, t, SUN, **{**MOOD["fear"], **steps(900, 420, T(78) - .1, a, t, .74)[1], "flip": True, "look": (.6, 0)})
        gr(c, t, u, 3, go, (1.05, 1.12), 900, 590, 1)
    else:
        w = t - a; q = ez(t, b, b + .7)
        gr(c, t, w, 4, lambda: (man(c, COP, 1330, 1240, 1.42, t, "firm", Q.hip_n(COP, t), Q.rest_f(t), col=SUN, flip=True, look=(.6, 0)), man(c, SAV, mix(1000, 640, q), 1240, 1.40, t, "warm", Q.hip_n(SAV, t), Q.rest_f(t), col=SUN, look=(.4, 0), smile=.7) if t > b else None), (1.05, 1.16), 960, 570, 3); chip(c, "सावित्री!", 480, 190, pop(t, T(78, "सावित्री।") - .1), GREEN, 130, "#ffffff", -3)


@shot(79)
def i79(c, t, u, d):
    a = T(79, "उठाया...") - .1
    gr(c, t, u, d, lambda: man(c, SAV, 620, 1250, 1.50, t, "sly", Q.hip_n(SAV, t), Q.finger_f(t, lv(t)) if t < a else Q.give_f(t, lv(t)), say=79, col=SUN, look=(.7, 0), smile=.7), (1.08, 1.18), 920, 560, 5)
    k = pop(t, T(79, "चौराहे") - .05)
    if k > .03:
        c.save(); c.translate(1360, 430); c.scale(k, k); box(c, -330, -250, 660, 520, 18, (.96, .90, .74), INK, 9); c.rectangle(-330, -250, 660, 110); c.set_source_rgb(.72, .12, .10); c.fill(); word(c, txt("पान भंडार", 84, "#ffe27a", "#3a0808", 5), 0, -196); thing(c, PHONER, 0, 60, 1.35, 4 * math.sin(t * 40)); c.restore()
