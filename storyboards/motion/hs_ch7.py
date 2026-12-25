# Chapters 7 and 8: stuck in the mud, and the man with the hammer. Runs inside house_full.py.
TILT = -3.4


def mud(c, x, y, w, k=1.0):
    """Wet earth that has swallowed half of the wheels."""
    for i in range(9):
        X = x - w / 2 + w * i / 8; r = 62 * k * (1 + .3 * math.sin(i * 2.3)); c.save(); c.translate(X, y); c.scale(1.7, .46); c.arc(0, 0, r, 0, 7); c.restore(); c.set_source_rgb(.24, .15, .12); c.fill()
    for i in range(5):
        c.save(); c.translate(x - w * .4 + w * .2 * i, y + 26 * k + 8 * (i % 2)); c.scale(1.9, .22); c.arc(0, 0, 54 * k, 0, 7); c.restore(); c.set_source_rgba(.62, .70, .80, .40); c.fill()


def stuck(c, t, x=960, y=930, k=.42, night=False, lit=0.0, col=None):
    """The house in the middle of the field, leaning."""
    home(c, x, y + 24, k, t, roll=1500, tilt=TILT, col=col or (NIGHT if night else WET), sh=.3, lit=lit); mud(c, x, y + 30, HW * k * 1.02, k / .42)


# ---------- 7. half the way
@shot(60)
def g60(c, t, u, d):                                            # day after day
    a, b = T(60), T(60, "ठीक...")
    q = min(1, max(0, (t - a) / (b - a)))
    day = int(1 + 24 * q)
    def go():
        X = mix(1420, 960, q); home(c, X, 935, .40, t, roll=1500 * q)
        man(c, DAY, X - 560, 1240, .95, t, "warm", Q.rest_n(t), {"arm_f": {"up": 112 + 6 * math.sin(t * 4), "bend": 24}}, col=SUN); crowd_(c, t, (1700, 1850), 1040, 1.1, 2, None, 5)
    loc(c, "6:field" if (day // 2) % 2 == 0 or t > b else "6:field_e", mix(1150, 960, q), 600, mix(1.12, 1.04, q), go)
    chip(c, f"दिन {day}", 1610, 160, pop(t, a), BLUE, 110, "#ffffff", 3); word(c, txt(f"₹{day} लाख", 120, "#ff8a7a", "#2a0808", 13), 1610, 330, pop(t, T(60, "एक")))
    if t > b:
        stamp(c, "आधा रास्ता!", 560, 330, t - T(60, "आधा") + .1, -5, GREEN, 130)


@shot(61)
def g61(c, t, u, d):                                            # and that night
    a = T(61, "बारिश") - .3
    loc(c, "6:field_n", 960, 600, mix(1.05, 1.18, u / d), lambda: home(c, 960, 935, .40, t, roll=1500, col=NIGHT))
    if t > a:
        rain(c, t, min(1, (t - a) * 2)); dark(c, .55 * max(0, 1 - 5 * abs((t - a - .5) % 1.7)) * (t > a + .4), (.9, .95, 1))


@shot(62)
def g62(c, t, u, d):                                            # the morning after
    a, b = T(62, "पहिये") - .1, T(62, "और") - .1
    if a < t < b:
        loc(c, "6:field_r", 960, 700, mix(1.12, 1.25, (t - a) / (b - a)), lambda: (home(c, 960, 990, 1.05, t, roll=1500, tilt=TILT * .4, col=WET), mud(c, 960, 985, 2100, 1.7)))
    else:
        q = ez(t, b, b + 1.4)
        loc(c, "6:field_r", 960, 600, mix(1.2, 1.04, ez(u, 0, 1.4)) if t < b else mix(1.0, 1.14, q) + .03, lambda: stuck(c, t))
    rain(c, t, .8)


@shot(63)
def g63(c, t, u, d):
    loc(c, "6:field_r", 960, 560, 1.08 + .05 * lv(t), lambda: (stuck(c, t, 1420, 860, .34), man(c, GOLU, 620, 1240, 1.5, t, "fear", Q.head_both(GOLU, t), say=63, col=WET)), .3 * lv(t) * math.sin(t * 27), 4); rain(c, t, .8)


@shot(64)
def g64(c, t, u, d):                                            # neither here nor there
    a = T(64, "डेढ़") - .1
    loc(c, "6:field_r", 960, mix(640, 560, u / d), mix(1.5, 1.02, ez(u, 0, d)), lambda: stuck(c, t, 960, 900, .30)); rain(c, t, .7)
    word(c, txt("₹1.5 करोड़ का घर", 140, "#ffe27a", "#140a06", 15), 960, 240, pop(t, a))
    for s, x in (("← 250 फीट", 330), ("250 फीट →", 1590)):
        word(c, txt(s.replace("← ", "").replace(" →", ""), 90, "#ffffff", "#140a06", 10), x, 700, pop(u, .5)); c.move_to(x - 110, 780); c.line_to(x + 110, 780); c.set_source_rgba(1, 1, 1, .9 * min(1, max(0, u - .5) * 3)); c.set_line_width(12); c.stroke()


@shot(65)
def g65(c, t, u, d):                                            # ten days
    a = T(65, "दस") - .1
    loc(c, "6:field_r", 960, 560, mix(1.04, 1.13, u / d), lambda: (man(c, DAY, 460, 1220, 1.35, t, "stun", Q.rest(t), col=WET), tint(c, lambda: talk_fig(c, ENG, 65, 1430, 1320, 2.4, t, 2, open0=False), WET)), 0, 5); rain(c, t, .6)
    k = pop(t, a)
    if k > .03:
        c.save(); c.translate(900, 300); c.scale(k, k); c.rotate(.04 * math.sin(t * 3)); box(c, -230, -150, 460, 320, 18, (.98, .96, .90), INK, 7); box(c, -230, -150, 460, 84, 18, (.82, .12, .10), INK, 7, 0); word(c, txt("10 दिन", 140, "#7a1010", "#ffffff", 0), 0, 60); c.restore()


@shot(66)
def g66(c, t, u, d):                                            # men go, money goes
    a = T(66, "पैसे") - .1
    def go():
        stuck(c, t, 1180, 900, .36)
        def men():
            for i in range(3):
                p = t * 6 + i; fig(c, (JACKMAN_W, BRICK3, QUEUE[2])[i], 760 - 190 * u + 210 * i, 1050 - 8 * abs(math.sin(p)), 1.2, 0, 0, True, rot=2 * math.sin(p), sway=0)
        tint(c, men, WET); man(c, DAY, 1640, 1230, 1.1, t, "sad", Q.rest(t), col=WET, flip=True)
    loc(c, "6:field_r", mix(900, 980, u / d), 600, 1.06, go); rain(c, t, .45)
    v = int(mix(18, 3, ez(t, a, a + 1.6))); word(c, txt(f"बचे: ₹{v} लाख", 140, "#ff8a7a", "#2a0808", 14), 1370, 190, pop(t, a))


@shot(67)
def g67(c, t, u, d):                                            # and the village talks
    a = T(67, "सोना")
    def go():
        crowd_(c, t, (260, 480, 1440, 1660), 990, 1.35, 1, None, 2); talk_fig(c, (POINTER, POINTER), 67, 960, 1020, 1.35, t, 1)
    loc(c, "6:village", 960, 590, mix(1.04, 1.16, u / d), go, 0, 0, .86)
    word(c, txt("दीवार में सोना!", 170, "#ffe27a", "#7a1010", 17), 960, 200, pop(t, a), -3)


@shot(68)
def g68(c, t, u, d):                                            # one man heard it
    a = T(68, "Mukesh।") - .1
    loc(c, "6:village", 960, 540, mix(1.1, 1.45, ez(u, 0, d)), lambda: man(c, MUK, 960, 1270, 1.62, t, "calm" if t < a else "greed", Q.rest(t), col=DUSKY, mouth={"open": 0, "wide": 1, "smile": .2 if t < a else .9}), 0, 8, .7)
    dark(c, .25 + .75 * ez(t, VO.span[68][1] + .6, VO.span[68][1] + 1.2))


# ---------- 8. the man with the hammer
def beam(c, x, y, ang, ln=1500, w=.34, a=.34):
    """The light of a torch."""
    c.save(); c.translate(x, y); c.rotate(ang); g = cairo.RadialGradient(0, 0, 10, 0, 0, ln); g.add_color_stop_rgba(0, 1, .95, .70, a * 1.8); g.add_color_stop_rgba(1, 1, .92, .6, 0)
    c.move_to(0, 0); c.arc(0, 0, ln, -w / 2, w / 2); c.close_path(); c.set_source(g); c.fill(); c.restore()


def torch(q):
    q.save(); q.rotate(-.1); box(q, -16, -24, 120, 48, 10, (.20, .22, .26), INK, 5, 0); box(q, 100, -36, 46, 72, 10, (.75, .77, .80), INK, 5, 0); q.restore()


@shot(69)
def h69(c, t, u, d):                                            # two at night
    x = mix(150, 520, u / d)
    def go():
        stuck(c, t, 1180, 910, .42, True)
        act(c, MUK, x, 1010, .46, t, (.03, .05, .18, .50), (.7, 0), (6, -6), lean=7, legs=True, near=(18 * math.sin(t * 5), 12), far=(-18 * math.sin(t * 5), 12), **{**Q.rest_n(t), "arm_f": {"up": 62, "bend": 24, "shape": "fist"}, "hold_f": lambda q: (torch(q), beam(q, 130, 0, -.06 + .10 * math.sin(t * 1.8), 3000))})
    loc(c, "6:field_n", mix(860, 980, u / d), 610, mix(1.06, 1.20, u / d), go)
    chip(c, "रात 2 बजे", 1530, 190, pop(u, .1), (.10, .07, .06), 96, "#ffe9b0", 3)


def dark_hall(c, t, cx, cy, z, f, up=0.0, tx=None, ty=450, r=3.0, base=.24, cl=True):
    """The room at night; only the round spot of the torch is bright."""
    def go():
        cloth(c, *WALL, t, up) if cl else None; crack(c, CRK, 1.0, 9); f()
        X = tx if tx is not None else 1010
        g = cairo.RadialGradient(X, ty, 60, X, ty, 120 * r); g.add_color_stop_rgba(0, .02, .03, .12, 0); g.add_color_stop_rgba(.72, .02, .03, .12, .25); g.add_color_stop_rgba(1, .01, .02, .09, 1 - base); c.rectangle(-300, -300, 2600, 1800); c.set_source(g); c.fill()
    loc(c, "6:hall", cx, cy, z, go, TILT * .35)


@shot(70)
def h70(c, t, u, d):                                            # he whispers to himself
    def ff():
        man(c, MUK, 520, 1240, 1.5, t, "greed", Q.rest_n(t), {"arm_f": {"up": 74, "bend": 22, "shape": "fist"}, "hold_f": torch}, say=70, col=(.10, .10, .22, .30), mouth=None if VO.loud(t) > .15 else {"open": 0, "wide": 1, "smile": .8})
    dark_hall(c, t, 850, 540, mix(1.10, 1.22, u / d), ff, 0, 820 + 40 * math.sin(t * 1.3), 480, 5.4, .30)


@shot(71)
def h71(c, t, u, d):                                            # the cloth goes, the hammer rises
    a, b = T(71, "कपड़ा") - .1, T(71, "हथौड़ी") - .1
    up = ez(t, a + .3, a + 1.1)
    def ff():
        h = -20 * ez(t, b, b + .8)
        man(c, MUK, 420, 1240, 1.45, t, "greed" if t < b else "firm", Q.rest_n(t), {"arm_f": {"up": 74 + 40 * ez(t, b, b + .8), "bend": 18, "shape": "fist"}, "hold_f": (lambda q: tool(q, HAMMER_, .93, .90, 1.35, 62 + h)) if t > a else torch}, col=(.10, .10, .22, .30), mouth={"open": 0, "wide": 1, "smile": .7 if t < b else -.1})
    dark_hall(c, t, mix(760, 900, u / d), 520, mix(1.12, 1.30, u / d), ff, 0, 980, 450, mix(3.4, 4.2, up), .22) if t < a else dark_hall(c, t, mix(760, 900, u / d), 520, mix(1.12, 1.30, u / d), ff, up, 900, 470, 5.4, .26)


@shot(72)
def h72(c, t, u, d):                                            # and the hand stops
    a = T(72, "रुक") - .2
    def ff():
        q = ez(t, a, a + 1.6)
        man(c, MUK, 420, 1240, 1.45, t, "stun", Q.rest_n(t), {"arm_f": {"up": 114 - 44 * q, "bend": 18, "shape": "fist"}, "hold_f": lambda z: tool(z, HAMMER_, .93, .90, 1.35, 42 + 40 * q)}, col=(.10, .10, .22, .22), mouth={"open": .22 * (t > a), "wide": .9, "smile": -.2})
    dark_hall(c, t, mix(700, 620, ez(u, 0, d)), 500, mix(1.30, 1.62, ez(u, 0, d)), ff, 1, 700, 430, 5.0, .26)


MK = (1010, 800, 556)                                           # the pencil lines: middle, floor, her height


def lines_(c, t, at, name=True):
    marks(c, *MK, t, at, 44, 170, name)


@shot(73)
def h73(c, t, u, d):                                            # not gold
    a = T(73, "pencil") - .3
    if t < a:
        dark_hall(c, t, 1010, 420, mix(1.7, 2.1, u / 3), lambda: None, 1, 1010, 420, 2.2, .10)
        k = pop(t, T(73, "सोना") - .05); word(c, txt("सोना नहीं...", 190, "#ffe27a", "#140a06", 18), 960, 540, k * (1 - ez(t, a - .35, a - .05)) or .001) if k and t < a else None
    else:
        dark_hall(c, t, 1040, mix(400, 370, (t - a) / 3), mix(2.1, 2.35, (t - a) / 3), lambda: lines_(c, t, [a + .28 * i for i in range(4)], False), 1, 1050, 360, 3.4, .20)


@shot(74)
def h74(c, t, u, d):                                            # a year beside every line
    a = T(74, "और") - .1
    at = [T(74) - 9] * 4
    def ff():
        for i, w in enumerate(("2019,", "2020,", "2021,", "2022।")):
            yy = MK[1] - MK[2] * TALL[i]; b = T(74, w) - .15
            c.move_to(925, yy); c.curve_to(980, yy - 3, 1040, yy + 3, 1095, yy); c.set_source_rgb(.20, .20, .26); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            k = pop(t, b)
            if k > .03:
                s = txt(YEARS[i], 46, "#2a2a38", "#ffffff", 0); word(c, s, 1115 + s.get_width() / 2, yy, k, -2)
                if t < b + .8:
                    light(c, GLOW, 1060, yy, 1.1, .5 * (1 - (t - b) / .8))
        q = ez(t, T(74, "Pinky।") - .1, T(74, "Pinky।") + .6)
        if q > 0:
            s = txt("Pinky", 84, "#8a1c3a", "#ffffff", 0); c.save(); c.rectangle(860, 60, 300 * q, 140); c.clip(); word(c, s, 1010, 138, 1, -3); c.restore()
    z = mix(2.05 + .022 * u, 1.9, ez(t, a, a + 1.6))
    dark_hall(c, t, 1040, mix(330, 300, ez(t, a, a + 1.6)), z, ff, 1, 1040, 300, 3.9, .22)


@shot(75)
def h75(c, t, u, d):                                            # every birthday, one line
    a = T(75, "हर") - .2
    n = min(3, max(0, int((t - T(75) - .2) / (max(.8, a + .8 - T(75)) / 3.2))))
    at = [T(75) + .2 + max(.8, a + .8 - T(75)) / 3.2 * i for i in range(4)]
    def go():
        lines_(c, t, [q + .15 for q in at], False); k = 1.35 * TALL[n] * (1 + .05 * max(0, 1 - 4 * (t - at[n])) * (n > 0)); fig(c, SIDE[0], 985, 800, k, t, 1, sway=.2)
        yy = MK[1] - MK[2] * TALL[n]
        man(c, DAY, 410, 1130, 1.28, t, "happy", Q.rest_n(t), {"arm_f": {"hand": ((775 - 410) / 1.28 + 664, 455 + (yy - 1130) / 1.28 + 6), "shape": "fist"}, "hold_f": lambda q: tool(q, PENCIL, .85, .20, .95, 204)}, col=(1, .85, .5, .10))
        fig(c, CAKE_, 1420, 1010, 1.2, 0, 0, sway=0)
    loc(c, "6:hall", 960, 540, mix(1.10, 1.18, u / d), go, 0, 0, 1.03)
    c.set_source_rgba(1, .80, .40, .13); c.paint()
    chip(c, "जन्मदिन " + YEARS[n], 1480, 640, 1 + .2 * max(0, 1 - 4 * (t - at[n])), GOLD, 90, "#ffffff", 3)


@shot(76)
def h76(c, t, u, d):                                            # the heart of it
    a = T(76, "वो") - .3
    if t < a:
        paper(c, t, ((.12, .08, .06), (.30, .20, .13))); light(c, GLOW, 960, 560, 8, .30); fig(c, SHOE, 960, 850, mix(2.5, 2.8, u / 3), t, 0, sway=.3)
    else:
        w = t - a
        def go():
            lines_(c, t, [a - 5] * 4, False); fig(c, SIDE[0], 960, 800, 1.35, t, 1, sway=.2)
            man(c, DAY, 520, 1130, 1.28, t, "warm", Q.rest_n(t), Q.rest_f(t), col=(1, .85, .5, .10), look=(.7, .1), tears=1); light(c, GLOW, 960, 430, 6, .30)
        loc(c, "6:hall", mix(820, 960, w / 5), mix(520, 440, w / 5), mix(1.18, 1.55, w / 5), go, 0, 0, .96)
        c.set_source_rgba(1, .75, .35, .12); c.paint()


@shot(77)
def h77(c, t, u, d):                                            # he puts it down
    a = T(77, "और") - .1
    def ff():
        lines_(c, t, [T(77) - 9] * 4, False)
        man(c, MUK, 460, 1240, 1.45, t, "cry", Q.rest_n(t), {"arm_f": {"up": mix(60, 12, ez(u, .1, 1.1)), "bend": 18, "shape": "fist"}, "hold_f": (lambda z: tool(z, HAMMER_, .93, .90, 1.35, 130)) if u < 1.4 else None}, col=(.10, .10, .22, .20), tears=3, look=(.6, .3))
    if t < a:
        dark_hall(c, t, mix(760, 700, u / 2), 520, mix(1.18, 1.3, u / 2), ff, 1, 800, 400, 6.0, .34)
    else:
        w = t - a
        def go():
            stuck(c, t, 1240, 910, .42, True)
            act(c, MUK, 760 - 90 * w, 1010, .46, t, (.03, .05, .18, .50), (.4, .6), (12, -8), smile=-.6, flip=True, lean=9, legs=True, near=(16 * math.sin(t * 4), 12), far=(-16 * math.sin(t * 4), 12), **Q.rest(t))
        loc(c, "6:field_n", 900, 610, mix(1.14, 1.06, w / 3), go)
        dark(c, ez(t, VO.span[77][1] + .4, VO.span[77][1] + 1.1))


DAWN = (.30, .22, .40, .22)


@shot(78)
def h78(c, t, u, d):                                            # four in the morning
    a = T(78, "ठक...") - .05
    def go():
        fig(c, TENT, 560, 1010, 1.9, t, 0, sway=.2); act(c, DAY, 560, 1110, .82, t, (.05, .06, .22, .40), (.7, -.1), (12, -9), legs=False, wide=1.15, **Q.rest(t))
    loc(c, "6:field_n", mix(700, 860, u / d), 640, mix(1.35, 1.18, u / d), go)
    chip(c, "सुबह 4 बजे", 1490, 180, pop(u, .1), (.10, .07, .06), 96, "#ffe9b0", 3)
    for i, w in enumerate((0, .75, 1.5)):
        q = t - a - w * .85
        if q > 0:
            word(c, txt("ठक", 150, "#ffffff", "#140a06", 15), 1180 + 230 * i, 470 + 60 * (i % 2), pop(q, 0, .15), (-6, 4, -3)[i], max(.25, 1 - .3 * q))


def pile(c, x, y, k, n):
    for i in range(n):
        fig(c, BRICKS, x + 250 * k * i, y, k, 0, 0, sway=0)


@shot(79)
def h79(c, t, u, d):                                            # who is there?
    def go():
        stuck(c, t, 1240, 900, .38, col=DAWN); tint(c, lambda: (pile(c, 860, 1020, .9, 2), fig(c, BRICK1, 1560, 1040, 1.2, 0, 0, True, sway=0) if False else None), DAWN)
        man(c, MUK, 1560, 1220, 1.25, t, "sad", Q.rest(t), col=DAWN, flip=True, tears=0); man(c, DAY, 420, 1230, 1.42, t, "stun", Q.chest_n(DAY, t), Q.rest_f(t), say=79, col=DAWN)
    loc(c, "6:field_e", 960, 560, mix(1.04, 1.12, u / d), go, 0, 3, .66)


@shot(80)
def h80(c, t, u, d):                                            # my wall can wait
    a = T(80, "मेरी", ) if False else T(80, "रुक") - .8
    loc(c, "6:field_e", 960, 550, mix(1.08, 1.24, u / d), lambda: (tint(c, lambda: pile(c, 1240, 1020, 1.1, 2), DAWN), man(c, MUK, 720, 1270, 1.62, t, "cry", Q.chest_n(MUK, t), Q.rest_f(t), say=80, col=DAWN, tears=2, lid=.1)), 0, 6, .70)
    chip(c, "मेरी दीवार: रुक सकती है", 1400, 210, pop(t, a), BLUE, 72, "#ffffff", -2); chip(c, "आपकी: नहीं", 1400, 360, pop(t, T(80, "आपकी")), RED, 92, "#ffffff", 3)


@shot(81)
def h81(c, t, u, d):                                            # one more, and one more
    A = (T(81, "एक"), T(81, "फिर", ) if False else T(81, "जो") - .9, T(81, "जो") + .3, T(81, "आज"))
    q = ez(u, 0, d)
    def go():
        stuck(c, t, 1330, 880, .36, col=mix_col(DAWN, SUN, q))
        def men():
            for i, (f, a) in enumerate(zip((BRICK1, BRICK2, BRICK3, BRICK1), A)):
                if t > a - .4:
                    X = min(1500 - 270 * i, -150 + (t - a + .4) * 430); p = t * 7 + i; mv = X < 1500 - 270 * i; fig(c, f, X, 1040 + 6 * (i % 2) - 9 * abs(math.sin(p)) * mv, 1.32, 0, 0, rot=2 * math.sin(p) * mv, sway=0)
        tint(c, men, mix_col(DAWN, SUN, q))
    loc(c, "6:field_e", mix(880, 980, u / d), 600, mix(1.04, 1.12, u / d), go, 0, 0, mix(.72, .95, q))


def mix_col(a, b, q):
    return tuple(mix(x, y, q) for x, y in zip(a, b))


def brick_road(c, x0, x1, y, h=40):
    c.save(); c.rectangle(min(x0, x1), y, abs(x1 - x0), h); c.set_source_rgb(.74, .34, .22); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.rectangle(min(x0, x1), y, abs(x1 - x0), h); c.clip()
    c.set_source_rgba(.20, .07, .04, .85); c.set_line_width(3)
    for r in range(2):
        c.move_to(-200, y + h / 2 * r); c.line_to(2200, y + h / 2 * r); c.stroke()
        for i in range(60):
            X = -100 + 44 * i + 22 * r; c.move_to(X, y + h / 2 * r); c.line_to(X, y + h / 2 * (r + 1)); c.stroke()
    c.restore()


@shot(82)
def h82(c, t, u, d):                                            # a road of bricks
    a = T(82, "ईंटों") - .3
    q = ez(t, a - 1.2, a + 1.0)
    def go():
        brick_road(c, 1330, 1330 - 1500 * q, 936, 46); stuck(c, t, 1330, 905, .38, col=SUN)
        crowd_(c, t, (170, 380, 600), 1060, 1.1, 1, None, 4)
        for i, f in enumerate((BRICK3, BRICK2)):
            fig(c, f, 760 + 170 * i, 1060, 1.1, t, i)
        light(c, GLOW, 860, 420, 9, .45 * q)
    loc(c, "6:field_e", mix(1040, 940, u / d), 610, mix(1.14, 1.03, u / d), go)
    word(c, txt("ईंटों की सड़क!", 180, "#ffe27a", "#7a1010", 17), 960, 300, pop(t, a), -2)


CAKE_ = __import__("lottery_cast").CAKE
JACKMAN_W = QUEUE[4]
NOHUD |= {"h70", "h71", "h72", "h73", "h74", "h75", "h76", "h77", "g67", "g68", "h78", "h80", "h69"}
