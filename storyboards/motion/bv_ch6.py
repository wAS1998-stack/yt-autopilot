# The beaver story, chapters 6 to 8: a tube from the scrap, old Jerry, and the first real flight. Runs inside beaver_full.py.


def halves(c, gap, y=0.0):
    """The box cut in two, like a suitcase; middle at the origin."""
    for s in (-1, 1):
        c.save(); c.translate(s * gap / 2, y); c.rectangle(-CW_ if s < 0 else 0, -CH_ / 2 + 43, CW_, CH_); c.clip(); c.translate(-CW_ / 2, -CH_ / 2); P.put(c, CRATE, .5); c.restore()


def arrow(c, x0, y0, x1, y1, w=26, col=(.86, .14, .10)):
    a = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0)
    c.save(); c.translate(x0, y0); c.rotate(a); c.move_to(0, -w / 2); c.line_to(L - w * 1.7, -w / 2); c.line_to(L - w * 1.7, -w * 1.25); c.line_to(L, 0); c.line_to(L - w * 1.7, w * 1.25); c.line_to(L - w * 1.7, w / 2); c.line_to(0, w / 2); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()


def spark_(c, x, y, r, u, n=12, col=(1, .86, .25)):
    """Lines that jump out of a point when something snaps."""
    if 0 < u < .5:
        for i in range(n):
            a = i * 2 * math.pi / n + .2; q = u / .5; c.move_to(x + math.cos(a) * r * (.5 + q * .5), y + math.sin(a) * r * (.5 + q * .5) * .8); c.line_to(x + math.cos(a) * r * (.62 + q), y + math.sin(a) * r * (.62 + q) * .8); c.set_source_rgba(*col, 1 - q); c.set_line_width(14 * (1 - q) + 2); c.set_line_cap(RND); c.stroke()


# ---------- 6. a tube from the scrap
@shot(47)
def g47(c, t, u, d):
    a = T(47, "और") - .1
    paper(c, t, ((.12, .14, .20), (.26, .30, .42)))
    for i, (x, w) in enumerate(((520, T(47, "हवा") - .2), (1400, a))):
        k = pop(t, w)
        if k < .03:
            continue
        c.save(); c.translate(x, 450); c.scale(k, k); box(c, -390, -350, 780, 700, 22, ((.60, .80, .95), (.78, .88, .62))[i], INK, 9); c.rectangle(-386, -346, 772, 692); c.clip()
        if i == 0:
            drop_(c, 0, -320, 1.05, t, 0, 1, None, False, 5)
        else:
            c.rectangle(-400, 170, 800, 200); c.set_source_rgb(.52, .68, .36); c.fill(); fig(c, OPENED, 0, 250, 1.25, 0, 0, sway=0)
        c.restore()
    tt(c, "हवा में: बंद", 120, 520, 870, pop(t, T(47, "बंद")), 0, "#ffffff", "#7a1010"); tt(c, "ज़मीन पर: ख़ुद खुले!", 120, 1400, 870, pop(t, T(47, "ख़ुद")), 0, "#ffe27a", "#0a3018")


@shot(48)
def g48(c, t, u, d):                                            # treasure
    a = T(48, "truck") - .2; q = ez(t, a, a + .5)
    def go():
        if q > 0:
            def ring(z):
                z.save(); z.translate(0, -120); thing(z, TUBE, 0, 0, 1.45, 8 * math.sin(t * 3)); z.restore()
            man(c, HAR, 900, mix(1750, 1190, over(q)), 1.34, t, "happy", Q.rest_n(t), Q.hold_f(t, 1040, 60, ring), col=LAMPY, look=(.6, -.5), smile=1)
        fig(c, SCRAP, 960, 1085, 2.0, 0, 0, rot=1.5 * math.sin(t * 17) * (1 - q), sway=0)
        if q < 1:
            for i, (s, k) in enumerate(((BUNDLE, .6), (CAN, .8), (TEA_, .0), (STONES, .4), (BINO, .8))):
                v = (t * .9 + i / 5) % 1
                if k:
                    thing(c, s, 960 + (-1) ** i * (120 + 620 * v), 760 - 900 * v + 1100 * v * v, k, 500 * v + 60 * i)
    loc(c, "beaver:store", 960, 570, mix(1.04, 1.13, u / d), go)
    tt(c, "फटी हुई tube!", 160, 460, 190, pop(t, T(48, "tube।")), -4, "#ffe27a", "#7a1010")


@shot(49)
def g49(c, t, u, d):                                            # cut in two, joined with rubber
    a, b = T(49, "दो") - .1, T(49, "और") - .1
    paper(c, t, ((.18, .13, .09), (.40, .30, .20)))
    g = 130 * ez(t, a, a + .4)
    c.save(); c.translate(960, 500); c.scale(2.1, 2.1)
    q = ez(t, b + .1, b + .7)
    if q > 0:
        for y in (-28, 14, 56):
            L = (g / 2 + 34) * q; c.move_to(-L, y); c.line_to(L, y); c.set_source_rgb(.10, .10, .12); c.set_line_width(20); c.set_line_cap(RND); c.stroke(); c.move_to(-L + 8, y - 4); c.line_to(L - 8, y - 4); c.set_source_rgba(1, 1, 1, .22); c.set_line_width(4); c.stroke()
    halves(c, g); c.restore()
    if a - .5 < t < a + .1:
        v = ez(t, a - .5, a + .05); c.move_to(960, 270); c.line_to(960, 270 + 470 * v); c.set_source_rgb(.92, .12, .10); c.set_line_width(12); c.set_dash([24, 18]); c.stroke(); c.set_dash([])
    chip(c, "दो हिस्से", 960, 160, pop(t, a + .1) * (1 - ez(t, b, b + .15)), BLUE, 110)
    if t > b:
        thing(c, TUBE, 330, 250, .95 * pop(t, b), 20 * t); tt(c, "रबड़!", 190, 960, 160, pop(t, T(49, "रबड़।") - .1), -3, "#ffe27a", "#7a1010")


@shot(50)
def g50(c, t, u, d):                                            # its own weight keeps it shut
    a = T(50, "और ज़मीन") - .1; b = T(50, "खटाक!") - .02
    sky(c, (.44, .68, .90), (.80, .92, .98)); ground(c, 860, (.50, .66, .34), (.32, .46, .22))
    y = mix(400, 640, ez(t, a, T(50, "रस्सी ढीली") - .1)); land = t > T(50, "रस्सी ढीली") - .1
    if t < b:
        c.set_source_rgb(.42, .28, .16); c.set_line_width(13); c.set_line_cap(RND)
        if not land:
            c.move_to(960, -20); c.line_to(960, y - 172); c.stroke()
        c.save(); c.translate(960, y); c.rotate(.025 * math.sin(t * 2) * (not land)); c.scale(1.75, 1.75); c.translate(0, -CH_ / 2); box_(c, t); c.restore()
        if land:
            for w_, col in ((17, INK), (10, (.62, .44, .26))):
                c.move_to(960, y - 178); c.curve_to(1010, y - 330, 1180, y - 260, 1300, y - 40); c.curve_to(1360, y + 90, 1300, 862, 1520, 858); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
        if t < a:
            k1, k2 = pop(t, T(50, "रस्सी") + .1), pop(t, T(50, "वज़न") - .1)
            if k1 > .03:
                arrow(c, 1380, 520, 1380, 520 - 330 * k1, 40, (.16, .42, .72)); tt(c, "रस्सी", 100, 1590, 300, k1, 0, "#ffffff", "#16365c")
            if k2 > .03:
                arrow(c, 540, 300, 540, 300 + 330 * k2, 40, (.86, .14, .10)); tt(c, "वज़न", 100, 320, 480, k2, 0, "#ffffff", "#7a1010")
            tt(c, "बंद!", 170, 960, 760, pop(t, T(50, "बंद")), 0, "#ffffff", NOTEXT)
        elif land:
            tt(c, "रस्सी ढीली", 130, 960, 200, pop(t, T(50, "रस्सी ढीली")), 0, "#ffffff", "#16365c")
    else:
        w = t - b; k = over(min(1, w / .22))
        fig(c, OPENED, 960, 880, 1.95 * max(.3, k), 0, 0, sway=0); spark_(c, 960, 700, 520, w); flash(c, w, .5, .1)
        tt(c, "खटाक!", 260, 960, 260, pop(t, b), -4, "#ffe27a", "#7a1010")


@shot(51)
def g51(c, t, u, d):                                            # stones go first
    a = T(51, "उतरा...") - .1; b = T(51, "खुल") - .05
    def go():
        if t < a:
            drop_(c, 960, mix(-560, 60, ez(u, 0, a - T(51))), 1.30, t, 0, 1, None, False, 5)
        else:
            q = ez(t, a, a + .7); c.save(); c.translate(1230, 940); thing(c, CHUTE, 60 * q, -260 * (1 - q), 1.05, 78 * q, ky=mix(1, .5, q)); c.restore()
            if t < b:
                c.save(); c.translate(940, 985 - CH_ * 1.0); box_(c, t); c.restore()
            else:
                w = t - b; fig(c, OPENED, 940, 990, 1.25 * over(min(1, w / .22)), 0, 0, sway=0); fig(c, STONES, 940, 975 - 20 * max(0, 1 - w * 5), .85, 0, 0, sway=0); spark_(c, 940, 890, 330, w)
    loc(c, "beaver:airfield", 960, mix(520, 660, ez(t, a - .3, b)), mix(1.03, 1.28, ez(t, a - .3, b + .5)), go)
    tt(c, "खुल गया!", 200, 960, 200, pop(t, b), -3, "#8af0a8", "#0a3018")


@shot(52)
def g52(c, t, u, d):
    loc(c, "beaver:airfield", 960, 560, 1.1 + .04 * lv(t), lambda: (talk_fig(c, BOSS3, 52, 1440, 1040, 2.1, t, 1), man(c, HAR, 480, 1230, 1.36, t, "happy", Q.rest_n(t), Q.fist_f(t, .6), col=SUN, smile=1)), 0, 3)
    tt(c, "कमाल है!", 190, 790, 165, pop(t, T(52) + .05), -3, "#ffe27a", "#7a1010")


@shot(53)
def g53(c, t, u, d):                                            # stones cannot say if it hurts
    a = T(53, "अब") - .1
    if t < a:
        def go():
            fig(c, STONES, 960, 980, 2.2, 0, 0, sway=0)
            for i, x in enumerate((790, 960, 1130)):
                eyes(c, x, 850 - 60 * (i == 1), 26, t + i, (0, 0), 0)
        loc(c, "beaver:airfield", 960, 660, mix(1.12, 1.24, u / 3), go, 0, 2)
        for i, x in enumerate((640, 960, 1280)):
            bubble(c, "...", x, 420 - 60 * (i == 1), pop(t, T(53, "नहीं") + .15 * i), (-1) ** i, 90)
    else:
        w = t - a; sky(c, (.05, .05, .08), (.12, .10, .14)); ground(c, 860, (.20, .17, .16), (.08, .07, .08))
        c.move_to(960, -200); c.line_to(560, 940); c.line_to(1360, 940); c.close_path(); g = cairo.LinearGradient(0, 0, 0, 940); g.add_color_stop_rgba(0, 1, .95, .75, .50); g.add_color_stop_rgba(1, 1, .95, .75, .16); c.set_source(g); c.fill()
        c.save(); c.translate(960, 940); c.scale(1, .16); c.arc(0, 0, 420, 0, 7); c.restore(); c.set_source_rgba(1, .95, .75, .35); c.fill()
        fig(c, OPENED, 960, 950, mix(1.45, 1.6, w / 4), 0, 0, sway=0)
        tt(c, "पहला मुसाफ़िर?", 180, 960, 260, pop(t, T(53, "मुसाफ़िर") - .1), -2, "#ffe27a", "#3a1408")


# ---------- 7. old Jerry
@shot(54)
def h54(c, t, u, d):                                            # the entrance of a legend
    a = T(54, "जेरी।") - .12
    sky(c, (.05, .05, .08), (.16, .11, .12)); ground(c, 860, (.22, .18, .16), (.09, .07, .08))
    q = ez(t, a - .4, a)
    c.move_to(1230, -200); c.line_to(780, 960); c.line_to(1680, 960); c.close_path(); g = cairo.LinearGradient(0, 0, 0, 960); g.add_color_stop_rgba(0, 1, .95, .75, .20 + .45 * q); g.add_color_stop_rgba(1, 1, .95, .75, .06 + .20 * q); c.set_source(g); c.fill()
    c.save(); c.translate(1230, 950); c.scale(1, .16); c.arc(0, 0, 450, 0, 7); c.restore(); c.set_source_rgba(1, .95, .75, .12 + .30 * q); c.fill()
    tint(c, lambda: fig(c, JSIT, 1230, 960, mix(2.9, 3.15, u / d), t, 0, True, sway=.7), (.02, .02, .05, .94 * (1 - q)))
    tt(c, "जेरी", 330, 500, 450, pop(t, a), -4, "#ffe27a", "#7a1010")
    if t > a:
        flash(c, t - a, .7, .16)


@shot(55)
def h55(c, t, u, d):
    a, b = T(55, "और चेहरे") - .15, T(55, "\"अब") - .1
    if t < a:
        loc(c, "beaver:airfield", mix(860, 1000, u / 4), 700, 1.42, lambda: waddle(c, (JW1, JW2), mix(620, 1140, u / 4.6), 975, 1.9, t, v=1.35))
        for s, x, w, col in (("बूढ़ा", 420, "बूढ़ा", BLUE), ("मूँछें सफ़ेद", 960, "मूँछें", GOLD), ("चाल धीमी", 1500, "चाल", GREEN)):
            chip(c, s, x, 190, pop(t, T(55, w)), col, 96, "#ffffff", -2)
    else:
        loc(c, "beaver:airfield", 960, 640, mix(1.3, 1.45, (t - a) / 3), None, 0, 6)
        fig(c, JSIT, 540, 1080, mix(3.6, 3.9, (t - a) / 3), t, 0, sway=.5)
        bubble(c, "अब क्या है?", 1420, 300, 1.12 * pop(t, b), -1, 116)


@shot(56)
def h56(c, t, u, d):                                            # in, up, out, open, snap
    m = [T(56), T(56, "जहाज़") - .06, T(56, "डिब्बा गिरा।") - .06, T(56, "पैराशूट") - .06, T(56, "और...") - .06, T(56, "खटाक!") - .04]
    k = max(i for i in range(6) if t >= m[i] or i == 0); w = t - m[k]
    if k == 0:
        loc(c, "beaver:airfield", 960, 640, 1.18, lambda: (man(c, HAR, 480, 1230, 1.30, t, "warm", Q.rest_n(t), Q.give_f(t, .5), col=SUN, look=(.7, .3)), lowbox(c, 1290, 1000, 1.7, JCURL, 1 - .25 * ez(w, .1, .6), .95, t=t)))
    elif k == 1:
        loc(c, "beaver:high", 960, 560, 1.06); puffs(c, t, ((300, 900, 1.2), (1500, 960, 1.5)), 700); plane_(c, mix(-200, 1300, w / 1.2), mix(700, 460, w / 1.2), 1.5, t, -7)
    elif k == 2:
        loc(c, "beaver:high", 960, mix(400, 640, min(1, w)), 1.14)
        for i in range(12):
            X = 560 + 74 * i; c.move_to(X, 1180 - (i * 311 + t * 2900) % 1400); c.rel_line_to(0, 150); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(6); c.set_line_cap(RND); c.stroke()
        c.save(); c.translate(960, 540); c.rotate(2.6 * w); c.scale(1.5, 1.5); c.translate(0, -CH_ / 2); box_(c, t, (0, 0), True, .45); c.restore()
    elif k in (3, 4):
        loc(c, "beaver:high", 960, 600, 1.14); puffs(c, t, ((500, 980, 1.3), (1700, 900, 1.1)), 90); drop_(c, 960, 60, 1.6, t, 0, max(.12, over(min(1, (t - m[3]) / .3))), (0, 0), True, 5)
    else:
        loc(c, "beaver:airfield", 960, 660, 1.30 + .1 * max(0, 1 - w * 5), lambda: (fig(c, OPENED, 960, 990, 1.45, 0, 0, sway=0), fig(c, JCURL, 965, 985, 1.40, t, 0), spark_(c, 960, 860, 400, w)))
        tt(c, "खटाक!", 220, 960, 200, pop(t, m[5]), -4, "#ffe27a", "#7a1010")


def lifted(c, x, y, k, t, mood, dy=0.0, **q):
    """Harry carries the old beaver in front of his chest with both hands."""
    man(c, HAR, x, y, k, t, mood, {"arm_f": {"hand": (893, 262 + dy), "shape": "open", "elbow": -1, "short": .60, "short_f": .66}, "arm_n": {"hand": (742, 272 + dy), "shape": "open", "short": .9}}, **{"col": SUN, "look": (.5, .5), **q})
    fig(c, JHANG, x + (816 - 690) * k, y + (262 + dy - 470) * k + 236 * k, 1.16 * k, t, 0, sway=1.0, rot=2.4 * math.sin(t * 2.2))


@shot(57)
def h57(c, t, u, d):
    a, b = T(57, "और सामने") - .1, T(57, "और फिर") - .1
    if t < a:
        q = min(1, u / 2.6); s = min(1, q * 2.2)
        loc(c, "beaver:airfield", 1000, 660, 1.26, lambda: (fig(c, OPENED, 640, 985, 1.35, 0, 0, sway=0), waddle(c, (JW1, JW2), mix(700, 1130, q), 1000, 1.65, t, v=1.5, go=q < 1)))
        n = 2 if t > T(57, "क़दम") - .1 else 0
        if n:
            chip(c, "दो क़दम", 960, 190, pop(t, T(57, "दो") - .05), BLUE, 120)
    elif t < b:
        w = t - a; q = ez(w, .1, .9)
        loc(c, "beaver:airfield", 960, 560, mix(1.05, 1.14, w / 2), lambda: lifted(c, 860, 1185, 1.42, t, "warm", 130 * (1 - q)), 0, 3)
    else:
        w = t - b; q = ez(w, 0, .45)
        loc(c, "beaver:airfield", 960, 660, 1.24, lambda: (lowbox(c, 960, 1000, 1.9, JCURL, 1, .95, t=t) if q >= 1 else (fig(c, JHANG, 960, mix(560, 900, q * q), 1.7, t, 0, sway=0), lowbox(c, 960, 1000, 1.9))))
        tt(c, "फिर से!", 190, 380, 260, pop(t, T(57, "फिर से") - .05), -3, "#ffffff", "#7a1010")


@shot(58)
def h58(c, t, u, d):                                            # up, down, snap
    m = VO.map[58]; W6 = [m[0] + v for v in m[1]]                 # ऊपर नीचे खटाक फिर से ऊपर नीचे खटाक
    k = max([i for i, v in enumerate(W6) if t >= v - .06] or [0])
    kind = ("up", "down", "snap", "snap", "snap", "up", "down", "snap")[k]; w = t - (W6[k] - .06); n = 1 if k < 3 else 2
    if kind == "up":
        loc(c, "beaver:high", 960, mix(660, 420, min(1, w * 1.4)), 1.14); plane_(c, mix(500, 1100, min(1, w)), mix(820, 420, min(1, w)), 1.4, t, -12)
    elif kind == "down":
        loc(c, "beaver:high", 960, mix(420, 660, min(1, w * 1.4)), 1.14); drop_(c, 960, mix(-260, 90, min(1, w * 1.1)), 1.5, t, n, 1, (0, 0), True, 6)
    else:
        loc(c, "beaver:airfield", 960, 660, 1.30, lambda: (fig(c, OPENED, 960, 990, 1.45, 0, 0, sway=0), fig(c, JCURL, 965, 985, 1.40, t, 0), spark_(c, 960, 860, 400, t - W6[2 if k < 5 else 7])))
    s = {"up": "ऊपर", "down": "नीचे", "snap": "खटाक"}[kind]; at = W6[{0: 0, 1: 1, 2: 2, 3: 2, 4: 2, 5: 5, 6: 6, 7: 7}[k]] - .06
    tt(c, s, 220, 470, 220, pop(t, at), -5, "#ffe27a", "#7a1010")
    chip(c, f"बार {3 if k < 5 else 7}", 1560, 190, 1, RED, 110)


@shot(59)
def h59(c, t, u, d):
    a = T(59, "मैं") - .1
    loc(c, "beaver:airfield", 960, 570, mix(1.06, 1.18, u / d), lambda: (man(c, HAR, 520, 1240, 1.42, t, "worry" if t < a else "warm", Q.rest_n(t) if t < a else Q.chest_n(HAR, t), Q.finger_f(t, lv(t)) if t < a else Q.rest_f(t), say=59, col=SUN, look=(.7, .4)), fig(c, JSIT, 1420, 1040, 2.35, t, 0, True, sway=.6)), 0, 4)
    chip(c, "वादा!", 960, 200, pop(t, T(59, "वादा")), GREEN, 120, "#ffffff", -3)


@shot(60)
def h60(c, t, u, d):                                            # one broken promise after the other
    a = T(60, "झूठा") - .2
    paper(c, t, ((.16, .10, .08), (.34, .22, .14)))
    for i in range(6):
        x, y = 640 + 330 * (i % 3), 300 + 250 * (i // 3); k = pop(t, T(60) + .1 + .22 * i)
        if k > .03:
            c.save(); c.translate(x, y); c.rotate(math.radians((-1) ** i * 4)); c.scale(k, k); box(c, -140, -88, 280, 176, 12, (.97, .94, .84), INK, 6); tt(c, "वादा", 84, 0, -8, 1, 0, "#1b2a5a", "#ffffff", 1, 0); c.restore()
            cross_(c, x, y, 78, ez(t, a + .08 * i, a + .08 * i + .25), 22)
    fig(c, JSIT, 250, 1060, 2.3, t, 0, sway=.5)


@shot(61)
def h61(c, t, u, d):                                            # he comes out, and looks at Harry
    a, b, e = T(61, "डिब्बा") - .1, T(61, "जेरी") - .1, T(61, "उसने") - .1
    op = T(61, "खुला।") - .05
    def go():
        act(c, HAR, 520, 985, .62, t, DUSK_, **{**MOOD["warm"], **Q.rest(t), "look": (.7, .5)})
        if t < a:
            drop_(c, 1290, mix(-420, -120, u / max(.1, a - T(61))), 1.0, t, 0, 1, (0, 0), True, 5)
        elif t < op:
            q = ez(t, a, op - .1); drop_(c, 1290, mix(-120, 402, q), 1.0, t, 0, 1, (0, 0), True, 5 * (1 - q))
        else:
            thing(c, CHUTE, 1560, 940, .8, 80, ky=.45); fig(c, OPENED, 1290, 985, 1.15, 0, 0, sway=0); spark_(c, 1290, 900, 280, t - op)
            if t < b:
                fig(c, JCURL, 1290, 980, 1.1, t, 0)
            else:
                q = ez(t, b, e); waddle(c, (JW1, JW2), mix(1270, 960, q), 992, 1.35, t, True, 1.6, q < 1) if q < 1 else fig(c, JSIT, 940, 992, 1.45, t, 0, True, sway=.5)
    z = ez(t, e, VO.span[61][1])
    loc(c, "beaver:evening", mix(960, 830, z), mix(600, 760, z), mix(1.05, 1.62, z), go)


@shot(62)
def h62(c, t, u, d):                                            # a sigh, and back into the box
    a = T(62, "और चुपचाप...") - .15; b = T(62, "ख़ुद") - .1; e = T(62, "बैठ") - .15
    if t < a:
        q = math.sin(math.pi * min(1, u / max(.1, a - T(62))))
        loc(c, "beaver:evening", 960, 600, 1.35, None, 0, 6); fig(c, JSIGH if u > .35 else JSIT, 1000, 1090 + 10 * q, 3.7, t, 0, True, sway=.3, sy=1 + .035 * math.sin(u * 2.4))
        for i in range(3):                                      # his breath
            v = min(1, max(0, (u - .9 - .15 * i) / 1.6)); 
            if 0 < v < 1:
                c.save(); c.translate(560 - 260 * v, 420 + 30 * i); c.scale((.5 + 1.1 * v), (.4 + .8 * v)); c.translate(-100, -100); P.put(c, PUFF, 1, .55 * (1 - v)); c.restore()
    else:
        q = ez(t, a, e)
        def go():
            fig(c, OPENED, 1330, 985, 1.45, 0, 0, sway=0)
            if t < e:
                waddle(c, (JW1, JW2), mix(620, 1290, q), 992, 1.7, t, False, 1.7)
            else:
                fig(c, JCURL, 1335, 980, 1.62 * (1 + .06 * max(0, 1 - (t - e) * 4)), t, 0, sway=.6)
            act(c, HAR, 300, 1000, .66, t, DUSK_, **{**MOOD["sad"], **Q.rest(t), "look": (.8, .4), "tears": 0})
        loc(c, "beaver:evening", mix(900, 1300, ez(t, b, e + 1.4)), mix(610, 760, ez(t, b, e + 1.4)), mix(1.05, 1.9, ez(t, e - .2, e + 2.0)), go)


@shot(63)
def h63(c, t, u, d):
    a = T(63, "बेचारा!") - .1
    stall(c, t, u, d, "happy" if t < a else "sad", "warm", (Q.belly_n(SETH, t, .8 if t < a else 0), Q.give_f(t, lv(t))), (Q.rest(t),), 63, **({"smile": 1.0, "head": -7} if t < a else {"tears": 0}))
    tt(c, "छुट्टी दो!", 170, 960, 230, pop(t, T(63, "छुट्टी")), -3, "#ffffff", "#7a1010")


@shot(64)
def h64(c, t, u, d):
    a = T(64, "ऐसी") - .1
    tea(c, t, u, d, lambda: man(c, GOLU, 860, 1290, 1.70, t, "warm" if t < a else "firm", Q.rest_n(t), Q.give_f(t, lv(t)) if t < a else Q.finger_f(t, lv(t)), say=64, col=SUN, smile=.5), (1.10, 1.26), 960, 560, 6)


# ---------- 8. the first real flight
@shot(65)
def i65(c, t, u, d):
    x = mix(760, 1040, ez(u, d * .55, d + .6)); q = ez(u, d * .55, d)
    loc(c, "beaver:airfield", mix(900, 980, u / d), 600, mix(1.03, 1.12, u / d), lambda: (shadow(c, x, 985, 620, .4), plane_(c, x, 830 - 4 * abs(math.sin(t * 17)) * q, 1.7, t, .3 * math.sin(t * 13) * q)))
    cap_card(c, "अगस्त 1948", u, 9, 960, 170, 120); tt(c, "पहली असली उड़ान", 130, 960, 320, pop(t, T(65, "पहली")), 0, "#ffe27a", NOTEXT)


@shot(66)
def i66(c, t, u, d):                                            # three girls, and seat number one
    a = T(66, "और") - .1
    def go():
        for i, x in enumerate((900, 1300, 1700)):
            k = pop(t, T(66, "तीन") + .15 * i - .1); lowbox(c, x, 985, 1.08, YWOW, .52 * min(1, k) + .02 * math.sin(t * 3 + i), .95, t=t + i, flip=i == 1)
        lowbox(c, 400, 1000, 1.42, JPEEK, ez(t, a, a + .5), 1.25, t=t)
    z = ez(t, a, a + .9)
    loc(c, "beaver:cabin", mix(1000, 560, z), mix(620, 740, z), mix(1.03, 1.55, z), go, .3 * math.sin(t * 2.1))
    chip(c, "तीन जवान मादा", 1250, 200, pop(t, T(66, "तीन")) * (1 - ez(t, a, a + .2)), GREEN, 100); chip(c, "Seat 1: जेरी", 1250, 230, pop(t, T(66, "जेरी।") - .1), GOLD, 130, "#ffffff", -2)


@shot(67)
def i67(c, t, u, d):                                            # this time it is true
    a = T(67, "वादा") - .1
    def go():
        lowbox(c, 1330, 1040, 2.05, JPEEK2, 1, 1.25, t=t); man(c, HAR, 560, 1250, 1.46, t, "warm", Q.chest_n(HAR, t), Q.rest_f(t), say=67, col=(.10, .12, .16, .06), look=(.7, .5), lid=.2, head=4)
    cabin(c, t, u, d, go, (1.10, 1.24), 960, 580, 0, 1, 4)


@shot(68)
def i68(c, t, u, d):                                            # higher than fifty floors
    a = T(68, "ऊँचाई...") - .15
    if t < a:
        loc(c, "beaver:valley", 960, mix(470, 560, u / 3), mix(1.02, 1.10, u / 3)); plane_(c, mix(500, 1050, u / 3), 250 + 8 * math.sin(t * 2), .62, t, -1)
    else:
        w = t - a; q = ez(t, a + .1, T(68, "इमारत") + .3)
        loc(c, "beaver:valley", 960, 560, 1.08, None, 0, 3)
        n = int(50 * q); fh = 14.6; X, B = 700, 975
        box(c, X - 130, B - fh * n - 12, 260, fh * n + 12, 4, (.70, .74, .82), INK, 7)
        for i in range(n):
            for j in range(6):
                c.rectangle(X - 112 + 39 * j, B - fh * i - 12, 24, 7); c.set_source_rgb(.98, .86, .45) if (i * 7 + j * 3) % 5 else c.set_source_rgb(.35, .42, .55); c.fill()
        plane_(c, 1010 + 10 * math.sin(t), 130 + 6 * math.sin(t * 2), .60, t, -1); tt(c, f"{n} मंज़िल", 190, 1330, 520, pop(t, a + .1), -2, "#ffffff", "#1a2c4a")


@shot(69)
def i69(c, t, u, d):
    loc(c, "beaver:cabin", 960, 560, 1.30 + .1 * u, lambda: talk_fig(c, PILOT, 69, 820, 1150, 2.35, t, 1, open0=False), .5 * math.sin(t * 2.1), 4)
    tt(c, "अब!", 300, 1480, 330, pop(t, T(69) + .02), 6, "#ffffff", "#7a1010")


@shot(70)
def i70(c, t, u, d):                                            # snap, snap, and off to the water
    a, b = T(70, "खटाक!") - .05, T(70, "तीनों") - .1
    a2 = TN(70, "खटाक!") - .05
    def go():
        for i, (x, w, sd) in enumerate(((620, a, 0), (1240, a2, 2))):
            if t < w:
                q = ez(t, T(70) - .3, w); drop_(c, x, mix(-640, 418, q), .98, t, sd, 1, (0, .3), i == 1, 5 * (1 - q))
            else:
                thing(c, CHUTE, x + 260, 930, .70, 78, ky=.45)
                if i == 0:
                    fig(c, OPENED, x, 985, 1.05, 0, 0, sway=0); fig(c, YWOW, x, 975, .78, t, 0) if t < b else None
                else:
                    c.save(); c.translate(x, 985 - CH_ * .95); c.scale(.95, .95); box_(c, t, None); c.restore()
                spark_(c, x, 900, 260, t - w)
        if t > b:
            for i in range(3):
                q = min(1.15, (t - b) * .52 - .24 * i)
                if q > 0:
                    gallop(c, (YR1, YR2), mix(600, 60 + 190 * i, q), mix(985, 640 + 22 * i, q), mix(1.15, .55, min(1, q)), t, i * .35, True)
    loc(c, "beaver:valley", mix(960, 860, u / d), mix(560, 620, u / d), mix(1.03, 1.12, u / d), go)
    tt(c, "खटाक!", 170, 420, 230, pop(t, a) * (1 - ez(t, b, b + .2)), -5, "#ffe27a", "#7a1010"); tt(c, "खटाक!", 170, 1420, 250, pop(t, a2) * (1 - ez(t, b, b + .2)), 5, "#ffe27a", "#7a1010")


def wind(c, t, a=.45, y0=560):
    for i in range(7):
        X = (i * 330 + t * 300) % 2300 - 200; c.move_to(X, y0 + 50 * (i % 4)); c.rel_curve_to(80, -18, 140, 18, 220, 0); c.set_source_rgba(1, 1, 1, a); c.set_line_width(5); c.set_line_cap(RND); c.stroke()


@shot(71)
def i71(c, t, u, d):                                            # his box says nothing
    loc(c, "beaver:valley", 960, mix(620, 780, ez(u, 0, d)), mix(1.10, 1.9, ez(u, 0, d + .6)), lambda: (thing(c, CHUTE, 1230, 940, .72, 78, ky=.45), lowbox(c, 960, 985, .95)))
    wind(c, t, .35)


def binos(c, t, f, sh=1.0):
    """What Harry sees through his glasses; his hands are not steady."""
    c.save(); c.translate(10 * sh * math.sin(t * 23) + 7 * sh * math.sin(t * 37), 8 * sh * math.cos(t * 29)); f(); c.restore()
    c.save(); c.rectangle(-10, -10, 1940, 1100)
    for x in (680, 1240):
        c.new_sub_path(); c.arc_negative(x, 540, 430, 7, 0); c.close_path()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.push_group()
    c.set_source_rgb(.03, .03, .04); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT)
    for x in (680, 1240):
        g = cairo.RadialGradient(x, 540, 400, x, 540, 440); g.add_color_stop_rgba(0, 0, 0, 0, 1); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.new_path(); c.arc(x, 540, 440, 0, 7); c.set_source(g); c.fill()
    c.pop_group_to_source(); c.new_path(); c.paint(); c.restore()


def meadow(c, t, up=0.0, who=None, z=1.5, cy=800, blur=0, k=1.0):
    loc(c, "beaver:valley", 960, cy, z, lambda: (thing(c, CHUTE, 1240, 940, .72, 78, ky=.45), lowbox(c, 960, 990, 1.05, who, up, 1.0, t=t)), 0, blur, k)


@shot(72)
def i72(c, t, u, d):                                            # five minutes
    a = T(72, "हैरी") - .1; b = T(72, "हाथ") - .1
    if a <= t < b:
        def bn(q):
            q.save(); thing(q, BINO, 6, -46, .92, -4 + 2 * math.sin(t * 19)); q.restore()
        cabin(c, t, t - a, b - a, lambda: man(c, HAR, 820, 1250, 1.5, t, "worry", Q.rest_n(t), Q.hold_f(t, 1000, 120, bn), col=(.10, .12, .16, .06), look=(.7, .2)), (1.12, 1.2), 960, 560, 0, 1, 4)
        return
    binos(c, t, lambda: meadow(c, t, 0, None, mix(1.5, 1.7, u / d)), .5 if t < a else 1.5)
    if t < a:
        for i, (n, s) in enumerate((("1", "एक"), ("2", "दो"), ("5", "पाँच"))):
            e = T(72, s) - .05; f = (T(72, "दो") - .05, T(72, "पाँच") - .05, a)[i]
            if e <= t < f:
                tt(c, f"{n} minute", 200, 960, 190, pop(t, e), 0, "#ffffff", NOTEXT)


@shot(73)
def i73(c, t, u, d):
    cabin(c, t, u, d, lambda: man(c, HAR, 760, 1330, 1.95, t, "sad", Q.rest(t), say=73, col=(.10, .12, .16, .06), look=(.7, .3), tears=0, lid=.12, wide=1.0), (1.12, 1.26), 960, 560, 0, .9, 6)


@shot(74)
def i74(c, t, u, d):                                            # one old nose
    a = T(74, "बूढ़ी") - .25; q = ez(t, a, a + 1.6)
    binos(c, t, lambda: meadow(c, t, .42 * q + .05 * math.sin(t * 9) * (0 < q < 1), JPEEK, mix(1.9, 2.5, ez(u, 0, d)), 800), .7 * (1 - q))
    light(c, GLOW, 960, 500, 12, .20 * q)


@shot(75)
def i75(c, t, u, d):                                            # right, left, and he waits
    a, b = T(75, "बाएँ") - .1, T(75, "उसे") - .1
    e = T(75, "फिर") - .3
    who = JPEEK if t < a else JPEEK2 if t < b else (JPEEK2 if (t * .8) % 2 < 1 else JPEEK)
    q = ez(t, b, b + 1)
    meadow(c, t, 1, who, mix(2.5, 1.55, q), mix(790, 700, q)); c.set_source_rgba(1, .72, .30, .10); c.paint()
    k = pop(t, T(75, "कोई") - .1)
    if k > .03:
        def art():
            c.save(); c.scale(.42, .42); lifted(c, -250, 330, .98, t, "warm"); c.restore()
        think(c, 1440, 330, 1.25 * k, art, 1010, 620)


@shot(76)
def i76(c, t, u, d):                                            # nobody comes
    q = ez(u, 0, d)
    loc(c, "beaver:valley", 960, mix(660, 560, q), mix(1.30, 1.02, q), lambda: (thing(c, CHUTE, 1180, 950, .55, 78, ky=.45), lowbox(c, 960, 985, .72, JPEEK, 1, .95, t=t)))
    c.set_source_rgba(1, .70, .28, .16); c.paint(); light(c, GLOW, 1700, 120, 12, .35); wind(c, t, .28, 600)


@shot(77)
def i77(c, t, u, d):                                            # to the water
    a = T(77, "जेरी") - .1; b = T(77, "दौड़") - .15; e = VO.span[77][1]
    x = mix(260, 520, min(1, max(0, (t - a) / max(.1, b - a))))
    s = b + 1.25; r = min(1, max(0, (t - b) / 1.25))            # he jumps in
    def go():
        if t < b:
            waddle(c, (JW1, JW2), x, 1000, 1.75, t, False, 1.5, t > a)
        elif t < s:
            gallop(c, (JR1, JR2), mix(520, 1090, r), mix(1000, 625, r ** 1.2), mix(1.75, 1.0, r), t)
        else:
            w = t - s; X = 1130 + 34 * w
            for i in range(3):
                v = (w * .55 + i / 3) % 1; c.save(); c.translate(X, 578); c.scale(1, .13); c.arc(0, 0, 110 + 210 * v, 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, .7 * (1 - v)); c.set_line_width(4); c.stroke()
            fig(c, JSWIM, X, 582, 1.0, t, 0, sway=.8)
            for i in range(16):
                v = min(1, w / .9); g = -math.pi * (i + .5) / 16; c.arc(1130 + math.cos(g) * 210 * v, 570 + math.sin(g) * 240 * v + 300 * v * v, 10 * (1 - v) + 2, 0, 7); c.set_source_rgba(.86, .96, 1, 1 - v); c.fill()
    q = ez(t, b, s + .3)
    loc(c, "beaver:evening", mix(620, 1130, q), mix(730, 590, q), mix(1.35, 1.95, q), go)
    light(c, GLOW, 1240, 420, 14 * ez(t, s, s + 1), .28)


@shot(78)
def i78(c, t, u, d):                                            # seventy-five
    a, b = T(78, "75...") - .1, T(78, "एक...") - .15
    loc(c, "beaver:evening", 960, mix(520, 600, u / d), 1.10, None, 0, 6, .8 if t < b else .55)
    if t < b:
        n = 76 if t < a else 75
        tt(c, str(n), 460, 960, 440, 1 + .12 * max(0, 1 - (t - (a if t >= a else T(78))) * 3), 0, "#ffffff" if t < a else "#8af0a8", NOTEXT if t < a else "#0a3018"); tt(c, "उतारे गए" if t < a else "सही सलामत", 130, 960, 760, 1, 0, "#ffe27a", NOTEXT)
    else:                                                       # one light for the one who did not make it
        w = t - b; y = 520; light(c, GLOW, 960, y - 60, 4.2 + .3 * math.sin(t * 6), .8 * ez(w, 0, .8)); box(c, 938, y, 44, 210, 8, (.95, .93, .86), INK, 5); c.save(); c.translate(960, y - 8); c.rotate(.06 * math.sin(t * 5)); c.move_to(0, 6); c.curve_to(-30, -20, -14, -60, 0, -92); c.curve_to(14, -60, 30, -20, 0, 6); c.set_source_rgb(1, .78, .25); c.fill(); c.move_to(0, 2); c.curve_to(-13, -14, -7, -34, 0, -50); c.curve_to(7, -34, 13, -14, 0, 2); c.set_source_rgb(1, .96, .8); c.fill(); c.restore()
