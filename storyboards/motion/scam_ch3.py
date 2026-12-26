# Chapters 3 and 4: the bait of the gold chain, and the other end of the phone. Runs inside scammer_full.py.

def plan(c, x, y, k, done, now=None, u=1.0, rot=-2):
    """Golu's plan on a page of his script."""
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    box(c, -430, -380, 860, 760, 12, (.98, .95, .84), INK, 6)
    for i in range(9):
        c.move_to(-430, -230 + 72 * i); c.line_to(430, -230 + 72 * i); c.set_source_rgba(.4, .55, .8, .28); c.set_line_width(3); c.stroke()
    word(c, txt("नाटक का plan", 78, "#7a1010", "#ffffff", 0), 0, -305)
    for i, s in enumerate(("1. सोने की चेन", "2. पुराना ब्याज", "3. बड़ा loan", "4. सीधा police")):
        y = -160 + 144 * i
        a = u if i == now else 1
        if i <= (now if now is not None else done):
            w = txt(s, 74, "#1b2a5a", "#ffffff", 0); c.save(); c.rectangle(-380, y - 70, 700 * a, 140); c.clip(); word(c, w, -370 + w.get_width() / 2, y); c.restore()
        if i < done:
            c.move_to(270, y); c.line_to(305, y + 34); c.line_to(375, y - 46); c.set_source_rgb(.10, .60, .28); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()


@shot(20)
def c20(c, t, u, d):
    loc(c, "g_room", 960, 560, 1.25, None, 0, 10, .6)
    j = 1 if t < T(20, "Golu") else 1
    bigphone(c, 960 + 7 * math.sin(t * 52), 540, 1.12 * pop(u, 0), lambda: ringing(c, t, "Unknown Number", "98••• ••471"), 2 * math.sin(t * 41) * j)
    cap_card(c, "आज", u, d, 330, 200, 96)
    k = pop(t, T(20, "वही number")); chip(c, "वही number!", 1530, 560, k, RED, 96, "#ffffff", 5)


@shot(20, "Golu")
def c20b(c, t, u, d):                                           # he knows who is calling
    q = ez(u, .2, .7)
    loc(c, "g_room", 960, 540, mix(1.05, 1.3, u / d), lambda: man(c, GOLU, 900, 1330, 1.7, t, "firm" if q > .5 else "worry", Q.rest_n(t), Q.hold_f(t, 930, 110, lambda z: (z.save(), z.rotate(.12), cell(z, 1.25), z.restore())), look=(.7, mix(.5, .1, q))), 0, 5)


@shot(21)
def c21(c, t, u, d):                                            # cut the call, or act
    a = T(21, "Acting")
    def go():
        if t < a:
            man(c, GOLU, 960, 1200, 1.25, t, "calm", Q.chest_n(GOLU, t), Q.rest_f(t), look=(.3 + .3 * math.sin(t * 2), 0), brow=(4, 6))
        else:
            man(c, GOLU, 960, 1200 - 40 * math.sin(min(1, (t - a) * 3) * math.pi), 1.25, t, "happy", Q.cheer(t), head=5 * math.sin(t * 5))
    loc(c, "g_room", 960, 560, 1.06 + .14 * ez(t, a, a + .2), go, 0, 4)
    if t < a:
        k = pop(t, T(21, "call")); chip(c, "Call काटो", 420, 420, k, RED, 88)
        if t > T(21, "पर"):
            q = ez(t, T(21, "पर"), T(21, "पर") + .25); c.move_to(230, 480); c.line_to(230 + 380 * q, 480 - 120 * q); c.set_source_rgb(1, 1, 1); c.set_line_width(16); c.stroke()
        word(c, txt("?", 260, "#ffe27a", "#140a06", 16), 1480, 420, pop(t, T(21, "जो उसे")))
    else:
        confetti(c, t - a, 60); word(c, txt("ACTING!", 230, "#ffe27a", "#140a06", 18), 960, 190, pop(t, a), -4); flash(c, t - a)


def in_cloud(c, f, k, y=0):
    w, h = f.get_width() / 2, f.get_height() / 2
    c.save(); c.scale(k, k); c.translate(-w / 2, -h / 2 + y); P.put(c, f, .5); c.restore()


@shot(22)
def c22(c, t, u, d):                                            # the bait
    s = abs(math.sin(t * 4))
    loc(c, "g_room", 960, 560, mix(1.04, 1.12, u / d), lambda: man(c, GOLU, 620, 1220 + 5 * s, 1.35, t, "cry", ph(GOLU, t), Q.give_f(t, lv(t)), say=22), 0, 4)
    think(c, 1420, 360, 1.12 * pop(t, T(22, "सोने")), lambda: in_cloud(c, CHAIN, .92), 800, 300)
    chip(c, "गिरवी", 1420, 660, pop(t, T(22, "गिरवी")), RED, 84, "#ffffff", -5)


@shot(23)
def c23(c, t, u, d):
    loc(c, "p_room", 960, 540, mix(1.05, 1.35, ez(u, 0, d)), lambda: man(c, PIN, 1000, 1330, 1.7, t, "greed", ph(PIN, t), Q.rest_f(t), say=23, col=COLD, flip=True, lean=4), 0, 5)
    chip(c, "चेन?", 420, 300, pop(u, .05), (.70, .48, .06), 130, "#ffffff", -5)


@shot(24)
def c24(c, t, u, d):
    loc(c, "g_room", 960, 560, mix(1.10, 1.02, u / d), lambda: man(c, GOLU, 660, 1220, 1.35, t, "worry", ph(GOLU, t), Q.give_f(t, lv(t)), say=24, smile=.2), 0, 4)
    tag(c, "चेन ₹40,000", 1420, 250, pop(t, T(24, "चालीस")))
    chip(c, "बस ₹3,000 दो", 1420, 460, pop(t, T(24, "3,000")), RED, 84)
    k = pop(t, T(24, "फिर")); word(c, txt("सब आपका!", 110, "#6be08a", "#0a2010", 12), 1420, 650, k)


@shot(25)
def c25(c, t, u, d):                                            # greed wakes up
    q = ez(t, T(25, "खड़े"), T(25, "खड़े") + .15)
    loc(c, "p_room", 960, 540, 1.1 + .3 * q, lambda: man(c, PIN, 620, 1330 - 22 * q * abs(math.sin(u * 9)) * (u < 2.4), 1.7, t, "greed", ph(PIN, t), Q.rest_f(t), col=COLD, lean=5 * q), 0, 5)
    for s, x, h, w, col in (("₹16,000", 1230, 230, "16,000", (.45, .48, .55)), ("₹40,000", 1580, 575, "40,000", (.86, .62, .10))):
        g = over(ez(t, T(25, w) - .05, T(25, w) + .45))
        if g > 0:
            box(c, x - 120, 880 - h * g, 240, h * g + 1, 10, col, INK, 7); word(c, txt(s, 72, "#ffffff", "#140a06", 9), x, 830 - h * g)


@shot(26)
def c26(c, t, u, d):                                            # the door of the mind shuts
    b = T(26, "बंद")
    j = 9 * math.exp(-8 * max(0, t - b)) * math.sin(t * 90) * (t >= b)
    c.save(); c.translate(j, 0)
    loc(c, "dooro" if t < b else "door", 960, 560, mix(1.05, 1.16, u / d), None)
    c.restore()
    chip(c, "दिमाग़", 960, 190, pop(u, .1), (.10, .33, .62), 104)
    if t >= b:
        flash(c, t - b, .5); stamp(c, "बंद!", 960, 600, t - b, -8, RED, 190)


@shot(26, "और जेब")
def c26b(c, t, u, d):                                           # and the pocket opens
    loc(c, "p_room", 960, 560, mix(1.05, 1.14, u / d), lambda: man(c, PIN, 760, 1190, 1.25, t, "greed", ph(PIN, t), Q.hold_f(t, 940, 280, lambda q: (q.save(), q.translate(30, -10), q.rotate(-.2), notes(q, 0, 0, .8, 5), q.restore())), col=COLD), 0, 4)
    money(c, (1160, 720), (2100, 300), u + .1, 14, arc=220)
    chip(c, "जेब खुली", 420, 330, pop(t, T(26, "खोल")), (.08, .42, .22), 96, "#ffffff", -4)


@shot(27)
def b27(c, t, u, d):                                            # three thousand arrive
    e = T(27, "3,000")
    def go():
        man(c, GOLU, 560, 1220, 1.35, t, "stun" if t > e else "calm", Q.rest_n(t), Q.hold_f(t, 930, 110, lambda z: (z.save(), z.rotate(.12), cell(z, 1.25), z.restore())), look=(.7, .4))
    loc(c, "g_room", 960, 560, 1.06 + .08 * ez(t, e, e + .2), go, 0, 5)
    if t > e:
        paid(c, 1380, mix(120, 380, over(ez(t, e, e + .4))), 1.12, "+₹3,000", "आपके खाते में जमा"); flash(c, t - e, .4)


@shot(28)
def c28(c, t, u, d):                                            # think about it
    two(c, t, u / d, lambda: man(c, GOLU, 930, 1180, 1.2, t, "sly", ph(GOLU, t), Q.rest_f(t)), lambda: man(c, PIN, 1000, 1180, 1.2, t, "greed", ph(PIN, t), Q.rest_f(t), col=COLD, flip=True))
    a, b = T(28, "जो"), T(28, "वो")
    if a < t < b:
        word(c, txt("लेने आया था", 110, "#ffffff", "#7a1010", 12), 1440, 200, pop(t, a))
    if t >= b:
        word(c, txt("दे रहा है!", 130, "#6be08a", "#0a2010", 13), 1440, 200, pop(t, b)); money(c, (1440, 760), (560, 760), t - b)


# ---------- the other end of the phone
@shot(29)
def c29(c, t, u, d):                                            # through the phone into his room
    q = ez(u, .1, 1.5)
    if q < 1:
        loc(c, "g_room", 960, 560, 1.2, None, 0, 12, .5)
        c.save(); c.translate(960, 540); k = mix(1.0, 5.2, q * q); c.scale(k, k); c.translate(-960, -540)
        def scr():
            c.save(); c.scale(.86, .86); c.translate(-960, -540); loc(c, "p_room", 960, 540, 1.02); c.restore()
        bigphone(c, 960, 540, 1.0, scr); c.restore()
    else:
        loc(c, "p_room", 960, 540, 1.02)
    cap_card(c, "फ़ोन के उस पार", u, d, 960, 170, 96)


@shot(29, "ये है")
def c29b(c, t, u, d):                                           # officer above, pyjama below
    q = ez(t, T(29, "नीचे") - .25, T(29, "नीचे") + .35)
    loc(c, "p_room", mix(900, 960, q), mix(330, 860, q), mix(1.75, 1.95, q), lambda: man(c, PIN, 960, 1045, .64, t, "sly", Q.hip_n(PIN, t), Q.rest_f(t), col=COLD, legs=True), 0, 3)
    chip(c, "Pintu", 430, 250, pop(t, T(29, "Pintu")), (.10, .33, .62), 110, "#ffffff", -4)
    if t > T(29, "ऊपर"):
        chip(c, "अफ़सर की jacket" if q < .5 else "और नीचे... पजामा!", 1430, 300, pop(t, T(29, "अफ़सर") if q < .5 else T(29, "पजामा") - .05), RED, 80, "#ffffff", 4)


@shot(30)
def c30(c, t, u, d):                                            # six phones and one fan
    a = T(30, "एक पंखा")
    x = mix(1080, 1330, ez(t, a - .3, a + .4))
    def go():
        for i in range(6):                                      # they ring one after another
            if t > T(30) + .12 * i:
                light(c, GLOW, (862, 941, 1014, 1085, 1158, 1231)[i], 523, .34, .55 + .4 * math.sin(t * 9 + i * 2))
        for i in range(4):                                      # moving air of the fan
            q = (t * .8 + i / 4) % 1; c.arc(1408, 485, 40 + 90 * q, 2.6, 3.7); c.set_source_rgba(.8, .95, 1, .4 * (1 - q)); c.set_line_width(5); c.stroke()
    loc(c, "p_room", x, 520, 2.0, go)
    word(c, txt("6 phone" if t < a else "1 पंखा", 130, "#ffffff", "#140a06", 13), 960, 200, pop(t, T(30, "छह") if t < a else T(30, "पंखा")))


@shot(30, "और सिर पर")
def c30b(c, t, u, d):                                           # a boss over his head
    def go():
        boss_wall(c, t, 1240, 1080, mix(1.7, 1.95, u / d))
        man(c, PIN, 620, 1200, 1.15, t, "fear", Q.rest(t), col=COLD, look=(.6, -.5), head=-4)
    loc(c, "p_room", 960, 560, mix(1.04, 1.14, u / d), go, 0, 4, .85)
    chip(c, "Boss", 1700, 250, pop(t, T(30, "boss")), RED, 110, "#ffffff", 3)


@shot(31)
def c31(c, t, u, d):
    def go():
        boss_wall(c, t, 1330, 1090, 1.9, .95)
        light(c, RED_L, 1200, 260, 6, .25 + .2 * lv(t))
        man(c, PIN, 560 + 3 * TREM(t), 1200, 1.25, t, "fear", ph(PIN, t), Q.rest_f(t), col=COLD)
    loc(c, "p_room", 960, 560, 1.06 + .05 * lv(t), go, 0, 4, .75)
    word(c, txt("₹3,000 किसको?", 104, "#ffffff", "#7a1010", 13), 1090, 150, pop(t, T(31, "3,000")))


@shot(32)
def c32(c, t, u, d):
    loc(c, "p_room", 960, 550, mix(1.04, 1.14, u / d), lambda: man(c, PIN, 760, 1260, 1.45, t, "worry", ph(PIN, t), Q.give_f(t, lv(t)), say=32, col=COLD, smile=.7, sweat=3), 0, 4)
    chip(c, "Investment!", 1450, 260, pop(t, T(32, "investment")), (.08, .42, .22), 88, "#ffffff", 4); tag(c, "कल ₹40,000", 1450, 470, pop(t, T(32, "40,000")))


@shot(33)
def c33(c, t, u, d):
    loc(c, "p_room", 960, 560, mix(1.15, 1.3, u / d), lambda: boss_wall(c, t, 960, 1120, 2.1, .97), 0, 7, .55)
    light(c, RED_L, 960, 330, 9, .22 + .25 * lv(t))
    stamp(c, "तेरी जेब से!", 960, 830, t - T(33, "तेरी"), -5, RED, 150)


@shot(34)
def c34(c, t, u, d):                                            # no way back
    def go():
        man(c, PIN, 960, 1200, 1.2, t, "fear", Q.rest(t), col=COLD, look=(.5 * math.sin(t * 3), 0))
    loc(c, "p_room", 960, 560, mix(1.2, 1.06, u / d), go, 0, 5, .8)
    for s, x, a in (("Boss", 330, 1), ("₹3,000 गए", 1590, -1)):
        k = pop(t, T(34, "पीछे") + (.15 if a < 0 else 0)); chip(c, s, x + a * 16 * math.sin(t * 5), 480, k, RED, 84)
        if k > .5:
            c.move_to(x + a * 90, 600); c.line_to(x + a * 250, 600); c.move_to(x + a * 205, 560); c.line_to(x + a * 250, 600); c.line_to(x + a * 205, 640); c.set_source_rgb(.9, .15, .12); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


@shot(34, "और यही")
def c34b(c, t, u, d):                                           # and Golu knows it
    loc(c, "g_room", 960, 560, 1.12, lambda: man(c, GOLU, 480, 1220, 1.35, t, "sly", Q.belly_n(GOLU, t), Q.rest_f(t)), 0, 6, .8)
    q = T(34, "Golu"); plan(c, 1340, 540, 1.02 * pop(u, 0), 1, 1, ez(t, q, q + .7))


for a_ in (("notification-attention-soft", 20, None, 0, .8), ("notification-attention-soft", 20, None, .8, .8), ("sting-bold-short", 20, "वही number", 0, .7), ("notification-failure-low", 21, "call", 0, .5), ("riser-2s-soft", 21, "जो उसे", -.3, .6), ("celebration-popper", 21, "Acting", 0, .9), ("sting-warm-short", 21, "Acting", .05, .8),
           ("shimmer-medium-sparkle", 22, "सोने", 0, .7), ("notification-failure-knock", 22, "गिरवी", 0, .5), ("money-register", 24, "चालीस", .1, .6), ("spring_03", 25, "खड़े", 0, .8), ("data-number-land", 25, "16,000", 0, .6), ("data-number-land", 25, "40,000", 0, .9), ("doorClose_1", 26, "बंद", -.02, 1.0), ("cinematic-slam-big", 26, "बंद", 0, .6), ("money-notes", 26, "और जेब", .1, .9),
           ("riser-2s-soft", 27, "और", -.4, .6), ("notification-success-clear", 27, "3,000", 0, 1.0), ("money-register", 27, "3,000", .3, .7), ("money-coins-pour", 28, "वो", 0, .8, 0, 2.2), ("sting-warm-short", 28, "था!", .3, .5),
           ("reverse-whoosh-medium-strong", 29, None, 0, .7), ("whoosh-slow-medium", 29, None, .5, .7), ("sting-tech-short", 29, "Pintu", 0, .6), ("whoosh-fast-medium", 29, "नीचे", -.2, .7), ("spring_03", 29, "पजामा", 0, .8), ("Large Fan", 30, "पंखा", 0, .5, 0, 2.0), ("cinematic-drum-big", 30, "boss", 0, .9), ("bass-rumble-medium", 31, None, 0, .7), ("impact-heavy-hard", 31, None, 0, .7), ("money-register", 32, "40,000", .1, .5),
           ("bass-rumble-long", 33, None, 0, .7), ("cinematic-slam-big", 33, "तेरी", 0, .9), ("heartbeat", 34, None, 0, .6, 0, 3.0), ("Pen Writing 1", 34, "Golu", 0, .8, 0, 1.0)):
    fx(*a_)
