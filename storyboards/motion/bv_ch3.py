# The beaver story, chapters 3 to 5: mules, a cloth from the shelf, and a box that can be eaten. Runs inside beaver_full.py.


def sun(c, x, y, r, t, a=1.0):
    light(c, GLOW, x, y, r / 28, .55 * a)
    c.save(); c.translate(x, y); c.rotate(t * .12)
    for i in range(14):
        c.rotate(math.pi / 7); c.move_to(r * 1.18, -r * .10); c.line_to(r * (1.55 + .08 * math.sin(t * 3 + i)), 0); c.line_to(r * 1.18, r * .10); c.close_path(); c.set_source_rgba(1, .84, .30, a); c.fill()
    c.arc(0, 0, r, 0, 7); c.set_source_rgba(1, .90, .45, a); c.fill(); c.restore()


def soldier(c, x, y, k):
    """A small dark man who hangs under a parachute."""
    c.save(); c.translate(x, y); c.scale(k, k); c.set_source_rgb(.22, .27, .20); c.set_line_cap(RND)
    c.set_line_width(20)
    for a, b in (((-14, 30), (-34, -22)), ((14, 30), (34, -22)), ((-9, 84), (-15, 146)), ((9, 84), (15, 146))):
        c.move_to(*a); c.line_to(*b); c.stroke()
    rr(c, -25, 18, 50, 76, 14); c.fill(); c.arc(0, 0, 19, 0, 7); c.set_source_rgb(.86, .64, .48); c.fill(); c.arc(0, -4, 24, math.pi, 0); c.close_path(); c.set_source_rgb(.22, .27, .20); c.fill(); c.restore()


def pilotcap(c, x, y, k):
    """Flying goggles for an animal."""
    c.save(); c.translate(x, y); c.scale(k, k); c.move_to(-62, 14); c.curve_to(-66, -60, 66, -60, 62, 14); c.curve_to(30, -6, -30, -6, -62, 14); c.close_path(); c.set_source_rgb(.36, .21, .13); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    for s in (-1, 1):
        c.arc(s * 23, -20, 19, 0, 7); c.set_source_rgb(.62, .80, .88); c.fill_preserve(); c.set_source_rgb(.55, .50, .42); c.set_line_width(8); c.stroke(); c.arc(s * 23, -20, 23, 0, 7); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.restore()


# ---------- 3. the way that everybody trusts
@shot(21)
def d21(c, t, u, d):
    a, b = T(21, "घोड़े") - .3, T(21, "और कई") - .1
    q = mix(.02, .42, ez(t, T(21, "truck,") - .5, a)) if t < a else mix(.42, .72, ez(t, a, b)) if t < b else mix(.72, 1, ez(t, b, VO.span[21][1] + .3))
    w = ez(t, b, VO.span[21][1])
    x, y = mapp(c, t, q)
    if t < a:
        fig(c, PICKUP, x, y + 16 - 4 * abs(math.sin(t * 11)), .30, 0, 0, sway=0)
    else:
        for i in (2, 1, 0):
            fig(c, MULE, x - 92 * i, y + 20 + 14 * i - 7 * abs(math.sin(t * 6 + i)), .30, 0, 0, sway=0)
    chip(c, "Truck", 480, 160, pop(t, T(21, "truck,")) * (1 - ez(t, a, a + .2)), BLUE, 90); chip(c, "घोड़े और खच्चर", 560, 160, pop(t, a + .15) * (1 - ez(t, b, b + .2)), GOLD, 90)
    if t > b:
        n = 1 + int(3.99 * w); chip(c, f"दिन {n}", 420, 160, 1 + .2 * max(0, 1 - (3.99 * w % 1) * 5), RED, 110)
        dark(c, .34 * max(0, math.sin(w * 4 * 2 * math.pi - math.pi * .5)), (.02, .03, .14))


@shot(22)
def d22(c, t, u, d):                                            # an animal of the water, in the sun
    a = T(22, "धूप") - .2
    if t < a:
        loc(c, "beaver:creek", mix(980, 1060, u / 2), 640, 1.32, lambda: (fig(c, YSWIM, mix(900, 1180, u / 3), 716, 1.7, t, 0, sway=.4), None))
        for i in range(3):
            c.save(); c.translate(960, 700); c.scale(1, .2); c.restore()
        chip(c, "पानी का जानवर", 960, 190, pop(t, T(22, "पानी")), BLUE, 110)
    else:
        w = t - a; q = ez(t, a, VO.span[22][1])
        def go():
            sun(c, 1500, 210, 100, t)
            c.save(); c.translate(860, 560); c.rotate(.02 * math.sin(t * 3)); c.scale(1.65, 1.65); box_(c, t, (.2 * math.sin(t), .5), False, mix(.15, .72, q)); c.restore()
            for i in range(3):                                  # it gets warm in there
                v = (t * .5 + i / 3) % 1; c.move_to(700 + 160 * i, 560 - 120 * v); c.rel_curve_to(26, -26, -26, -52, 0, -80); c.set_source_rgba(1, .5, .2, .6 * math.sin(math.pi * v)); c.set_line_width(12); c.set_line_cap(RND); c.stroke()
        loc(c, "beaver:trail", 960, 600, mix(1.05, 1.16, q), go); c.set_source_rgba(1, .55, .10, .16 * q); c.paint()
        x, y = 1690, 560                                        # a thermometer
        box(c, x - 34, y - 260, 68, 460, 34, (.97, .97, .94), INK, 7); c.arc(x, y + 236, 62, 0, 7); c.set_source_rgb(.86, .12, .10); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        hh = mix(120, 400, q); c.rectangle(x - 16, y + 200 - hh, 32, hh + 10); c.set_source_rgb(.86, .12, .10); c.fill()
        tt(c, "बिना पानी...", 150, 560, 200, pop(t, T(22, "बिना")), -3, "#ffffff", "#7a1010")


@shot(23)
def d23(c, t, u, d):                                            # and then the mules
    a = T(23, "खच्चर बिदक") - .15
    j = 7 * max(0, math.sin(t * 21)) * (t > T(23, "पीठ"))
    if t < a:
        z = mix(1.06, 1.30, u / d)
        def go():
            fig(c, MULE, 930 + 5 * math.sin(t * 40) * (j > 3), 990, 1.75, t, 0, sway=.3)
            c.save(); c.translate(808 + j * math.sin(t * 50), 520 - j); c.rotate(.05 * math.sin(t * 44) * (j > 0)); c.scale(.92, .92); box_(c, t, (math.sin(t * 7), 0), False) ; c.restore()
        loc(c, "beaver:trail", 930, 620, z, go)
        for i, (s, x, y, w) in enumerate((("खर्र!", 420, 330, "अंदर"), ("धम!", 1420, 260, "अजीब"), ("खट!", 460, 620, "आवाज़ें..."))):
            tt(c, s, 130, x, y, pop(t, T(23, w)) * (1 + .06 * math.sin(t * 30)), -8 + 8 * i, "#ffe27a", "#7a1010")
    else:
        w = t - a
        def go():
            fig(c, MULE_UP, 820, 1000, 1.85 + .1 * ez(w, 0, .2), 0, 0, sway=0, rot=-4 + 5 * math.sin(t * 9))
            for s in (-1, 1):                                   # both boxes take off
                c.save(); c.translate(720 + s * (90 + 560 * min(1, w)), 480 - 520 * w + 560 * w * w); c.rotate(s * 3.4 * w); c.scale(.9, .9); c.translate(0, -100); box_(c, t, (0, 0)); c.restore()
        loc(c, "beaver:trail", 960, 590, 1.10, go, 1.2 * math.sin(t * 27) * max(0, 1 - w))
        tt(c, "बिदक गए!", 200, 1440, 210, pop(t, T(23, "बिदक")), 5, "#ffffff", "#7a1010")


@shot(24)
def d24(c, t, u, d):                                            # boxes here, mules there, and Harry
    a, b = T(24, "खच्चर") - .15, T(24, "और") - .1
    if t < a:
        def go():
            for x, y, r, k in ((480, 960, 8, .95), (1290, 1000, -24, 1.05)):
                c.save(); c.translate(x, y - 110); c.rotate(math.radians(r)); c.scale(k, k); c.translate(0, -CH_ / 2); box_(c, t, (math.sin(t * 3), 0)); c.restore()
        loc(c, "beaver:trail", mix(900, 1000, u), 650, 1.18, go)
    elif t < b:
        w = t - a
        loc(c, "beaver:trail", 1000, 560, 1.12, lambda: (fig(c, MULE_UP, 700 + 420 * w, 900 - 60 * w - 30 * abs(math.sin(t * 9)), .70 - .16 * w, 0, 0, sway=0, rot=6 * math.sin(t * 9)), dust(c, 640 + 400 * w, 900 - 60 * w, .4, 9, .9)))
    else:
        w = t - b; h = T(24, "झाड़ी") - .1
        loc(c, "beaver:trail", 960, mix(700, 650, w / 2), mix(1.1, 1.34, ez(t, h - .3, h + .2)), lambda: fig(c, BUSH[0], 960, 1010, 1.75, 0, 0, rot=2.6 * math.sin(t * 8) * (t > h), sway=0))
        tt(c, "हैरी", 170, 1420, 330, pop(t, h), 5, "#ffe27a", "#7a1010")
        if t > h:
            c.move_to(1330, 380); c.curve_to(1260, 400, 1190, 440, 1130, 520); c.set_source_rgb(1, .88, .48); c.set_line_width(12); c.set_line_cap(RND); c.stroke(); c.move_to(1130, 520); c.line_to(1140, 470); c.move_to(1130, 520); c.line_to(1180, 505); c.stroke()


@shot(25)
def d25(c, t, u, d):                                            # quiet
    a = T(25, "जिस") - .2
    def go():
        fig(c, OPENED, 1290, 985, .95, 0, 0, sway=0)
        man(c, HAR, 560, 1230, 1.32, t, "sad", Q.rest_n(t), Q.rest_f(t), col=(.40, .20, .22, .16), tears=0, lid=.36, look=(.6, .6), head=5)
    loc(c, "beaver:trail", mix(900, 980, u / d), 600, mix(1.05, 1.16, u / d), go, 0, 0, .80)
    c.set_source_rgba(.34, .14, .26, .20); c.paint()
    tt(c, "सबसे ख़तरनाक रास्ता", 130, 1120, 200, pop(t, T(25, "सबसे")), 0, "#ffffff", "#2a0a14")


@shot(26)
def d26(c, t, u, d):
    a = T(26, "जो") - .2
    loc(c, "beaver:evening", 960, mix(560, 480, ez(t, a, a + 1.2)), mix(1.08, 1.2, u / d), lambda: man(c, HAR, 640, 1260, 1.55, t, "sad" if t < T(26, "कोई") else "firm", Q.rest_n(t), Q.fist_f(t, lv(t)), say=26, col=DUSK_, tears=0, look=(.6, .3 if t < a else -.7), head=0 if t < a else -6), 0, 5)
    birds(c, t, 1000, 230, 5, 2.4, (.20, .10, .14))
    tt(c, "धूप से तेज़?", 150, 1400, 460, pop(t, T(26, "धूप")), -3, "#ffe27a", NOTEXT)


@shot(27)
def d27(c, t, u, d):                                            # a deadline
    a = T(27, "उसके") - .1
    def go():
        c.save(); c.rectangle(462, 22, 552, 368); c.clip(); c.set_source_rgba(.62, .68, .78, .75); c.paint(); c.restore() if False else c.restore()
        talk_fig(c, BOSS, 27, 1330, 1040, 2.0, t, 1, open0=False)
        man(c, HAR, 330, 1220, 1.15, t, "worry", Q.rest(t), col=(.4, .25, .1, .06), look=(.7, 0))
    loc(c, "beaver:office", 960, 560, mix(1.04, 1.16, u / d), go, 0, 3)
    k = pop(t, T(27, "सर्दी") - .1)
    if k > .03:
        c.save(); c.translate(820, 300); c.scale(k, k); c.rotate(.03 * math.sin(t * 3)); box(c, -210, -150, 420, 330, 18, (.98, .97, .93), INK, 7); box(c, -210, -150, 420, 84, 18, (.16, .40, .66), INK, 7, 0); tt(c, "सर्दी", 120, 0, 60, 1, 0, "#1a3c66", "#ffffff", 1, 0); c.restore()
    if t > a:
        tt(c, "घर भी नहीं!", 140, 820, 590, pop(t, a + .3), -3, "#ffffff", "#7a1010")
    snow(c, t, .85 * ez(u, .3, 1.4), 70)


def heap(c, t, x=430, y=1010, k=1.5):
    fig(c, SCRAP, x, y, k, 0, 0, sway=0)


@shot(28)
def d28(c, t, u, d):                                            # something falls on his head
    a = T(28, "गिरा।") - .05; h = T(28, "सिर") + .02
    x = 900
    f = min(1, max(0, (t - a) / (h - a))); y = mix(-160, 268, f * f); w = t - h
    hit = 26 * max(0, 1 - w * 5) if w > 0 else 0
    def go():
        heap(c, t, 330, 1030, 1.35); man(c, HAR, x, 1210 + hit, 1.32, t, "sad" if t < T(28, "और तभी...") else "worry" if w < 0 else "stun", Q.rest(t), col=LAMPY, tears=0, look=(.4, .5) if w < 0 and t < a else (.2, -.8) if w < 0 else (0, 0), bl=0)
        fig(c, SCRAP, 1560, 1040, 1.25, 0, 0, True, sway=0)
        if t > a:
            if w < 0:
                thing(c, BUNDLE, x + 20, y, 1.15, 20 * f)
            else:
                v = min(1, w / .8); thing(c, BUNDLE, x + 20 + 330 * v, mix(250, 860, v * v) - 240 * v * (1 - v), 1.15, 20 + 160 * v)
    loc(c, "beaver:store", 960, mix(600, 560, u / d), mix(1.04, 1.16, u / d) + .05 * max(0, 1 - w * 4) * (w > 0), go, 1.2 * math.sin(t * 50) * max(0, 1 - w * 3) * (w > 0))
    if w > 0:
        for i in range(5):
            r = t * 4 + i * 1.256; c.save(); c.translate(980 + 190 * math.cos(r), 230 + 46 * math.sin(r)); c.rotate(t * 3)
            for j in range(10):
                q = (30 if j % 2 == 0 else 13); c.line_to(q * math.cos(j * math.pi / 5), q * math.sin(j * math.pi / 5))
            c.close_path(); c.set_source_rgba(1, .86, .25, max(0, 1 - w / 2.5)); c.fill(); c.restore()
        tt(c, "धप!", 230, 1450, 260, pop(t, h) * (1 - ez(w, 1.1, 1.4)), 7, "#ffffff", "#7a1010")


@shot(29)
def d29(c, t, u, d):                                            # an old cloth
    a = T(29, "पैराशूट।") - .1
    def go():
        light(c, GLOW, 1100, 420, 8 * ez(t, a, a + .5), .5)
        if t < a:
            thing(c, BUNDLE, 1130, 640, 1.6 + .1 * math.sin(t * 8), 6 * math.sin(t * 5))
        else:
            k = over(min(1, (t - a) / .45)); thing(c, CHUTE, 1160, 470 + 8 * math.sin(t * 2), 1.85 * max(.05, k), 2 * math.sin(t * 1.5), ky=1.0)
        man(c, HAR, 430, 1230, 1.36, t, "worry" if t < a else "happy", Q.rest_n(t), Q.give_f(t, .3), col=LAMPY, look=(.7, -.2))
    loc(c, "beaver:store", 960, 570, mix(1.05, 1.14, u / d), go, 0, 3)
    chip(c, "युद्ध का बचा हुआ", 1160, 150, pop(t, T(29, "युद्ध")) * (1 - ez(t, a - .1, a)), GOLD, 96, "#ffffff", -2)
    tt(c, "पैराशूट!", 210, 1190, 880, pop(t, a + .1), -3, "#ffe27a", "#7a1010")


@shot(30)
def d30(c, t, u, d):                                            # if a soldier, why not a beaver
    a = T(30, "वो") - .1
    loc(c, "beaver:store", 760, 560, mix(1.10, 1.25, u / d), lambda: man(c, HAR, 480, 1250, 1.5, t, "stun" if t < a else "happy", Q.rest_n(t), Q.finger_f(t, lv(t)), say=30, col=LAMPY, look=(.6, -.4), smile=.5), 0, 6)
    def art():
        s = 5 * math.sin(t * 1.8); c.save(); c.rotate(math.radians(s)); c.scale(.62, .62); c.translate(0, -250); c.save(); c.translate(-CHUTE.get_width() / 4 * .99, 0); P.put(c, CHUTE, .5); c.restore()
        if t < a:
            soldier(c, 0, 470, .95)
        else:
            c.translate(0, 446); fig(c, YWOW, 0, 200, .82 * max(.05, pop(t, a)), t, 0, sway=0)
        c.restore()
    think(c, 1370, 440, 1.95 * pop(t, T(30) - .1), art, 960, 330)


# ---------- 4. the man of scrap asks for a plane
def chalk(c, x, y, k):
    """His plan on the board."""
    c.save(); c.translate(x, y); c.scale(k, k); c.set_source_rgba(.95, .97, .92, .92); c.set_line_width(7); c.set_line_cap(RND); c.arc(0, 0, 90, math.pi, 0); c.close_path(); c.stroke()
    for i in range(1, 4):
        c.move_to(-90 + 45 * i, 0); c.curve_to(-90 + 45 * i, -40, -30 + 15 * i, -80, 0, -90); c.stroke()
    for s in (-1, -.33, .33, 1):
        c.move_to(90 * s, 0); c.line_to(0, 96); c.stroke()
    c.rectangle(-44, 98, 88, 56); c.stroke(); c.arc(-14, 124, 8, 0, 7); c.fill(); c.arc(14, 124, 8, 0, 7); c.fill(); c.restore()


@shot(31)
def e31(c, t, u, d):                                            # ten seconds without a word
    a = T(31, "पूरे") - .2
    def go():
        chalk(c, 1500, 190, .95)
        man(c, HAR, 480, 1210, 1.22, t, "happy" if t < a else "worry", Q.rest_n(t), Q.give_f(t, .2) if t < a else Q.rest_f(t), col=(.4, .25, .1, .05), look=(.7, 0), smile=.5)
        fig(c, BOSS[0], 1190, 1050, 1.9, t * .3, 1); fig(c, HELPER[0], 1740, 1010, 1.5, t * .3, 2, True)
    loc(c, "beaver:office", 960, 570, mix(1.03, 1.14, u / d), go)
    if t > a:
        clock(c, 870, 210, 112, 555, pop(t, a), t); tt(c, "...", 230, 1190, 70, pop(t, T(31, "सन्नाटा।") - .1), 0, "#ffffff", NOTEXT)


@shot(32)
def e32(c, t, u, d):
    a = T(32, "पायलट") - .1
    loc(c, "beaver:office", 1050, 540, mix(1.1, 1.26, u / d), lambda: talk_fig(c, BOSS2, 32, 1330, 1190, 2.5, t, 1, open0=False), 0, 4)
    def art():
        c.save(); c.translate(0, 120); fig(c, YSIT, 0, 0, 1.12, t, 0, sway=.5); pilotcap(c, 44, -188, .84); c.restore()
    think(c, 560, 400, 1.75 * pop(t, a), art, 1130, 330)
    tt(c, "पायलट?!", 190, 560, 880, pop(t, a + .15), -4, "#ffffff", "#7a1010")


@shot(33)
def e33(c, t, u, d):                                            # they laugh, he puts down a paper
    a = T(33, "हैरी") - .15
    if t < a:
        def go():
            for s, x, k, i in ((LADYL, 420, 2.0, 0), (CLERK, 980, 2.1, 1), (BOSS3, 1510, 2.1, 2)):
                fig(c, s[0], x, 1060 - 14 * abs(math.sin(t * 9 + i)), k, 0, 0, rot=2.6 * math.sin(t * 11 + i), sway=0)
        loc(c, "beaver:office", 960, 570, 1.06 + .03 * math.sin(t * 9), go)
        tt(c, "हा हा हा!", 190, 960, 170, pop(t, T(33) + .1) * (1 + .04 * math.sin(t * 20)), -3, "#ffe27a", "#7a1010")
    else:
        w = t - a
        def bill(q):
            q.save(); q.rotate(.05); box(q, -96, -240, 192, 250, 6, (.97, .95, .88), INK, 5)
            for i in range(6):
                q.rectangle(-74, -206 + 32 * i, 100, 9); q.set_source_rgb(.6, .56, .5); q.fill(); q.rectangle(46, -206 + 32 * i, 34, 9); q.set_source_rgb(.75, .2, .16); q.fill()
            q.restore()
        loc(c, "beaver:office", mix(900, 1000, w / 2), 560, mix(1.08, 1.2, w / 2.5), lambda: man(c, HAR, 620, 1240, 1.5, t, "calm", Q.rest_n(t), Q.hold_f(t, 1040, 190, bill), col=(.4, .25, .1, .05), smile=.5), 0, 4)


@shot(34)
def e34(c, t, u, d):                                            # the bill
    paper(c, t, ((.10, .16, .14), (.20, .34, .28)))
    slate(c, 1060, 530, mix(1.12, 1.18, u / d), t, (("डिब्बे", "$2", T(34, "2"), "#ffe27a"), ("पैराशूट", "$16", T(34, "16"), "#ffe27a"), ("जहाज़", "$12", T(34, "12"), "#ffe27a"), ("कुल", "$30", T(34, "30"), "#8af0a8")), "4 बीवर का ख़र्च")
    fig(c, YSIT, 200, 1010, 1.55, t, 1)


@shot(35)
def e35(c, t, u, d):                                            # an air ticket for a beaver
    paper(c, t, ((.10, .18, .30), (.26, .44, .62)))
    a = T(35, "साढ़े") - .1; k = pop(u, .05)
    if k > .03:
        c.save(); c.translate(960, 480 + 6 * math.sin(t * 2)); c.rotate(math.radians(-3 + math.sin(t * 1.4))); c.scale(k * 1.25, k * 1.25)
        box(c, -560, -230, 1120, 460, 28, (.98, .95, .86), INK, 8); box(c, -560, -230, 1120, 96, 28, (.80, .30, .10), INK, 8, 0); tt(c, "हवाई TICKET", 78, 0, -182, 1, 0, "#ffffff", "#5a1a05")
        c.move_to(200, -130); c.line_to(200, 228); c.set_source_rgba(.2, .1, .05, .6); c.set_line_width(5); c.set_dash([14, 14]); c.stroke(); c.set_dash([])
        c.save(); c.rectangle(-530, -120, 250, 330); c.clip(); fig(c, YSIT, -404, 208, 1.35, t, 1, sway=.4); c.restore()
        for i, s in enumerate(("यात्री: बीवर", "सामान: दाँत", "वापसी: नहीं")):
            q = txt(s, 58, "#2a1a10", "#ffffff", 0); word(c, q, -250 + q.get_width() / 2, -62 + 92 * i)
        tt(c, "$7.50", 118, 380, 50, pop(t, a), -6, "#0f7a38", "#ffffff", 1, 6); c.restore()
    tt(c, "एक बीवर: साढ़े सात dollar!", 110, 960, 880, pop(t, a + .2), 0, "#ffe27a", NOTEXT)


@shot(36)
def e36(c, t, u, d):
    a = T(36, "पर") - .1
    loc(c, "beaver:office", 1000, 560, mix(1.06, 1.2, u / d), lambda: (talk_fig(c, BOSS, 36, 1330, 1120, 2.25, t, 1, open0=False), man(c, HAR, 330, 1230, 1.2, t, "happy" if t < a else "firm", Q.rest(t), col=(.4, .25, .1, .05), smile=.6, look=(.7, 0))), 0, 4)
    tt(c, "ठीक है।", 160, 650, 190, pop(t, T(36) + .02) * (1 - ez(t, a - .1, a)), -3, "#8af0a8", "#0a3018"); tt(c, "पहले साबित करो!", 122, 630, 190, pop(t, T(36, "साबित")), -3, "#ffffff", "#7a1010")


# ---------- 5. a box to eat
@shot(37)
def f37(c, t, u, d):                                            # who will open it out there
    a, b = T(37, "उसे") - .1, T(37, "वहाँ") - .1
    z = mix(1.5, 1.04, ez(t, b - .2, b + 1.4)); g = 960
    def go():
        c.save(); c.translate(1130, 905); c.rotate(-.06); thing(c, CHUTE, 90, 26, .75, 76, ky=.55); c.restore()
        c.save(); c.translate(900, g - CH_ * 1.05); c.scale(1.05, 1.05); box_(c, t, (math.sin(t * 2.4), 0) if t > T(37, "डिब्बे") else None); c.restore()
    loc(c, "beaver:valley", mix(920, 960, u / d), mix(760, 580, ez(t, b - .2, b + 1.4)), z, go)
    tt(c, "खोलेगा कौन?", 190, 960, 210, pop(t, T(37, "खोलेगा") - .1) * (1 - ez(t, b, b + .2)), -3, "#ffffff", "#7a1010")
    if t > b:
        for i in range(7):                                      # only wind
            X = (i * 330 + t * 420) % 2300 - 200; c.move_to(X, 560 + 50 * (i % 4)); c.rel_curve_to(80, -18, 140, 18, 220, 0); c.set_source_rgba(1, 1, 1, .45); c.set_line_width(5); c.set_line_cap(RND); c.stroke()
        tt(c, "कोई इंसान नहीं", 140, 960, 210, pop(t, T(37, "कोई")), 0, "#ffd9a0", "#5a2a08")


def bulb(c, x, y, k, t):
    if k < .03:
        return
    light(c, GLOW, x, y, 5 * k, .6 + .1 * math.sin(t * 7)); c.save(); c.translate(x, y); c.scale(k, k)
    c.arc(0, -20, 70, math.radians(130), math.radians(50)); c.line_to(28, 62); c.line_to(-28, 62); c.close_path(); c.set_source_rgb(1, .90, .40); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    box(c, -28, 60, 56, 44, 8, (.6, .6, .62), INK, 6, 0); c.move_to(-22, 50); c.line_to(-14, -8); c.line_to(0, 18); c.line_to(14, -8); c.line_to(22, 50); c.set_source_rgb(.9, .5, .1); c.set_line_width(6); c.stroke(); c.restore()


@shot(38)
def f38(c, t, u, d):                                            # ends made of willow
    a, b = T(38, "डिब्बे") - .1, T(38, "टहनियों") - .3
    def go():
        man(c, HAR, 430, 1230, 1.36, t, "stun" if t < a else "happy", Q.rest_n(t), Q.finger_f(t, .5), col=LAMPY, look=(.7, -.1), smile=.8)
        if t < b + .7:
            fig(c, CRATE, 1290, 900, 1.6, 0, 0, sway=0)
        q = ez(t, b, b + .9)
        if q > 0:
            c.save(); w = WILLOW.get_width() / 2; c.rectangle(1290 - 300, 0, 600 * q, 1080); c.clip(); fig(c, WILLOW, 1290, 906, 1.72, 0, 0, sway=0); c.restore()
            for i in range(9):                                  # twigs fly in
                v = ez(t, b + .07 * i - .3, b + .07 * i + .3)
                if 0 < v < 1:
                    c.save(); c.translate(mix(1900, 1100 + 45 * i, v), mix(200 + 60 * i, 760, v)); c.rotate(6 * v + i); c.move_to(-90, 0); c.line_to(90, 0); c.set_source_rgb(.36, .42, .16); c.set_line_width(12); c.set_line_cap(RND); c.stroke(); c.restore()
    loc(c, "beaver:store", 960, 570, mix(1.04, 1.14, u / d), go, 0, 3)
    bulb(c, 500, 130, .95 * pop(t, T(38, "ज़बरदस्त") - .1) * (1 - ez(t, a + 1, a + 1.3)) or .001, t)
    chip(c, "पसंदीदा पेड़ की टहनियाँ", 1200, 190, pop(t, T(38, "पसंदीदा")), GREEN, 92, "#ffffff", -2)


@shot(39)
def f39(c, t, u, d):                                            # down, hungry, out
    m = [T(39) + .02, T(39, "भूख") - .1, T(39, "दीवार") - .1, T(39, "डिब्बा") - .1]
    e = m[3]
    loc(c, "beaver:store", 700, 560, mix(1.06, 1.14, u / d), lambda: man(c, HAR, 330, 1250, 1.36, t, "happy", Q.rest_n(t), Q.fist_f(t, lv(t)) if t < e else Q.give_f(t, lv(t)), say=39, col=LAMPY, look=(.7, 0), smile=1), 0, 5)
    for i, (x, w) in enumerate(((840, m[0]), (1240, m[1]), (1640, m[2]))):
        k = pop(t, w)
        if k < .03:
            continue
        c.save(); c.translate(x, 430); c.scale(k, k); box(c, -185, -260, 370, 520, 18, ((.62, .82, .95), (.86, .92, .74), (.98, .90, .70))[i], INK, 8); c.rectangle(-181, -256, 362, 512); c.clip()
        if i == 0:
            drop_(c, 0, -230, .72, t, 0, 1, (0, .3), False, 5, WILLOW)
        elif i == 1:
            fig(c, YSIT, -10, 240, 1.28, t, 0, sway=.6); bubble(c, "भूख!", 20, -160, .9, -1, 74)
        else:
            fig(c, WILLOW_X, 0, 60, .95, 0, 0, sway=0); fig(c, YCHEW, 0, 246, 1.12, t * 2.4, 0, sway=1.6)
        c.restore()
    tt(c, "डिब्बा भी, नाश्ता भी!", 150, 1230, 830, pop(t, e), -2, "#ffe27a", "#7a1010")


@shot(40)
def f40(c, t, u, d):                                            # applause, too early
    a = T(40, "जहाज़") - .2
    if t < a:
        def go():
            for s, x, k, i in ((LADYL, 380, 1.9, 0), (CLERK, 820, 1.9, 1), (BOSS3, 1500, 2.0, 2)):
                fig(c, s[0], x, 1050 - 12 * abs(math.sin(t * 8 + i)), k, 0, 0, rot=1.8 * math.sin(t * 9 + i), sway=0)
        loc(c, "beaver:office", 960, 580, mix(1.03, 1.1, u / 3), go); confetti(c, t, 60)
        stamp(c, "मसला हल!", 960, 200, t - T(40, "मसला"), -5, (.10, .50, .25), 150)
    else:
        w = t - a
        loc(c, "beaver:high", 960, 560, 1.06); puffs(c, t, ((300, 900, 1.2), (1500, 960, 1.5)), 520)
        plane_(c, mix(200, 1150, ez(w, 0, 1.8)), mix(820, 440, ez(w, 0, 1.8)), 1.5, t, -9 * (1 - ez(w, .4, 1.8)))


def cabin(c, t, u, d, f, z=(1.04, 1.12), cx=960, cy=600, tilt=0.0, k=1.0, blur=0):
    loc(c, "beaver:cabin", cx, cy, mix(z[0], z[1], u / d), f, tilt + .35 * math.sin(t * 2.3), blur, k)


def bits(c, t, x, y, n=9, k=1.0):
    for i in range(n):
        v = (t * 1.9 + i / n) % 1; c.save(); c.translate(x + (-1) ** i * (30 + 150 * v * (.3 + (i % 3) * .35)) * k, y + (-190 * v + 330 * v * v) * k); c.rotate(v * 8 + i); box(c, -12 * k, -5 * k, 24 * k, 10 * k, 3, (.48, .52, .22) if i % 2 else (.80, .66, .40), INK, 3, 0); c.restore()


@shot(41)
def f41(c, t, u, d):                                            # crunch
    a = T(41, "कुतर।") - .1
    z = ez(t, T(41), VO.span[41][1])
    def go():
        for i, x in enumerate((330, 740, 1150)):
            fig(c, WILLOW, x, 985, 1.2, 0, 0, sway=0, rot=(1.3 * math.sin(t * 38) if i == 1 and t > a else 0))
        if t > a:
            bits(c, t, 740, 800, 9, 1.1)
    loc(c, "beaver:cabin", mix(900, 740, z), mix(600, 760, z), mix(1.05, 2.0, z), go, .3 * math.sin(t * 2.3), 0, .82)
    w = [T(41, "कुतर।") + q for q in (0, .62, 1.24)]
    m = VO.map[41]; k0 = [m[0] + v for v in m[1]][-3:]
    for i, (s, x, y) in enumerate((("कुतर", 380, 230), ("कुतर", 1500, 330), ("कुतर", 460, 640))):
        tt(c, s, 170 + 22 * i, x, y, pop(t, k0[i] - .05) * (1 + .05 * math.sin(t * 33)), -8 + 9 * i, "#ffe27a", "#7a1010")


@shot(42)
def f42(c, t, u, d):
    a = T(42, "ये") - .1
    cabin(c, t, u, d, lambda: (talk_fig(c, PILOT, 42, 1330, 1035, 2.1, t, 1, open0=False), man(c, HAR, 430, 1230, 1.22, t, "worry" if t < a else "fear", Q.rest(t), col=(.05, .10, .16, .08), look=(.7, 0) if t < a else (-.4, .5))))
    tt(c, "ये आवाज़?", 140, 740, 180, pop(t, a + .1), -3, "#ffffff", NOTEXT)


@shot(43)
def f43(c, t, u, d):                                            # breakfast in the air
    a = T(43, "उड़ान") - .1
    def go():
        fig(c, WILLOW_X, 620, 980, 1.55, 0, 0, sway=0); fig(c, YCHEW, 1130, 1000, 2.15 * max(.05, pop(t, T(43, "नाश्ता...") - .3)), t * 2.6, 0, sway=1.5); bits(c, t, 1130, 780, 7, 1.0)
    cabin(c, t, u, d, go, (1.10, 1.28), 940, 640)
    tt(c, "नाश्ता शुरू!", 200, 960, 180, pop(t, a), -3, "#ffe27a", "#7a1010")


@shot(44)
def f44(c, t, u, d):                                            # he looks at the wooden handle
    a, b = T(44, "और") - .1, T(44, "लकड़ी") - .2
    up = ez(t, T(44, "एक") - .1, T(44, "खड़ा") + .1)
    q = ez(t, b, b + .7)
    def go():
        fig(c, YREACH, 830, 1010 + 260 * (1 - up), 2.1, t, 0, sway=.5); fig(c, PILOT[0], 1230, 1035, 2.1, t, 1, sway=.5)
        if q > 0:
            light(c, GLOW, 1388, 505, 2.6 * q, .7); c.arc(1388, 505, 92 + 6 * math.sin(t * 8), 0, 7); c.set_source_rgba(.92, .12, .08, q); c.set_line_width(11); c.stroke()
    loc(c, "beaver:cabin", mix(960, 1290, q), mix(590, 560, q), mix(1.06, 1.75, q), go, .4 * math.sin(t * 2.3), 0, .88)
    tt(c, "लकड़ी!", 180, 380, 150, pop(t, b + .1), -4, "#ffe27a", "#7a1010")


@shot(45)
def f45(c, t, u, d):                                            # get it off
    r = 7 * math.sin(t * 5.2)
    def go():
        c.save(); c.translate(560, 1040); c.rotate(.14 * math.sin(t * 13)); box(c, -16, -400, 32, 400, 12, (.55, .34, .18), INK, 7); c.arc(0, -410, 36, 0, 7); c.set_source_rgb(.62, .38, .20); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.restore()
        fig(c, YBITE if (t * 7) % 1 < .5 else YBITE2, 330, 1010, 2.1, 0, 0, rot=4 * math.sin(t * 15), sway=0); bits(c, t, 540, 700, 8, 1.1)
        talk_fig(c, PILOT2, 45, 1350, 1040, 2.2, t, 1)
    loc(c, "beaver:cabin", 960, 590, 1.22, go, r, 0, .9); c.set_source_rgba(.9, .1, .05, .12 + .10 * math.sin(t * 10)); c.paint()
    tt(c, "हटाओ!", 220, 700, 180, pop(t, T(45) + .05) * (1 + .06 * math.sin(t * 24)), -5, "#ffffff", "#7a1010")


@shot(46)
def f46(c, t, u, d):                                            # down again, somehow
    a, b = T(46, "Idea...") - .1, T(46, "और") - .1
    q = min(1, u / 1.7); x = mix(-300, 1000, 1 - (1 - q) ** 1.7); y = mix(300, 830, q) - 130 * abs(math.sin(q * 9)) * (1 - q)
    def go():
        plane_(c, x, y - 6 * abs(math.sin(t * 19)) * (q < 1), 1.35, t if t < a + .5 else a + .5, 9 * math.sin(q * 11) * (1 - q))
        if q > .75:
            dust(c, x - 60, 960, u - 1.2, 18, 1.8)
        if q >= 1:
            c.save(); c.translate(x + (DOOR[0] - 378) * 1.35, y + (DOOR[1] - 129) * 1.35); fig(c, YCHEW, 20, 60, .52, t * 2, 0, sway=1); c.restore()
    loc(c, "beaver:airfield", 960, 610, mix(1.04, 1.12, u / d), go)
    stamp(c, "फ़ेल!", 420, 260, t - T(46, "फ़ेल।"), -10, RED, 190) if t < b + 9 else None
    k = pop(t, T(46, "सर्दी...") - .1)
    if k > .03:
        c.save(); c.translate(1440, 270); c.scale(k, k); c.rotate(.03 * math.sin(t * 3)); box(c, -260, -170, 520, 360, 18, (.98, .97, .93), INK, 7); box(c, -260, -170, 520, 90, 18, (.16, .40, .66), INK, 7, 0); tt(c, "सर्दी", 70, 0, -126, 1, 0, "#ffffff", "#0a2040", 1, 3); tt(c, "1 हफ़्ता पास", 92, 0, 50, 1, 0, "#1a3c66", "#ffffff", 1, 0); c.restore()
        snow(c, t, .8 * ez(t, b, b + 1), 80)
