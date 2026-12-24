# Chapters 8 to 10: the thief cries, the police desk, the play, and what is true. Runs inside scammer_full.py.
@shot(63)
def g63(c, t, u, d):                                            # one day, two days
    a = T(63, "Pintu")
    if t < a:
        loc(c, "p_room", 960, 550, mix(1.05, 1.12, u / d), lambda: man(c, PIN, 1150, 1250, 1.4, t, "worry", ph(PIN, t), Q.rest_f(t), col=COLD, flip=True, sweat=1), 0, 4)
        for s, y, w in (("पहला दिन", 300, "एक"), ("दूसरा दिन", 500, "दो")):
            chip(c, s, 460, y, pop(t, T(63, w)), RED, 100, "#ffffff", -3)
    else:
        loc(c, "p_room", 960, 560, 1.4, None, 0, 12, .5)
        b = T(63, "यह")
        bigphone(c, 960, 540, 1.12, lambda: (word(c, txt("Golu", 70, "#ffffff", "#0a1020", 4), 0, -290), word(c, txt("Calling" + "." * (1 + int(t * 3) % 3), 46, "#9fc4e8", "#0a1020", 3), 0, -200),
                                             word(c, txt("यह number", 58, "#ff9d8a", "#0a1020", 3), 0, 30, pop(t, b)), word(c, txt("अभी बंद है", 78, "#ff6a5c", "#0a1020", 4), 0, 130, pop(t, b))), 2 * math.sin(t))


@shot(64)
def g64(c, t, u, d):
    def go():
        boss_wall(c, t, 1330, 1090, 1.9 + .1 * lv(t), .96)
        light(c, RED_L, 1200, 260, 7, .3 + .3 * lv(t))
        man(c, PIN, 540 + 4 * TREM(t), 1210, 1.25, t, "fear", Q.head_both(PIN, t), col=COLD, look=(.6, -.3))
    loc(c, "p_room", 960, 560, 1.08 + .06 * lv(t), go, 0, 4, .7)
    word(c, txt("₹40,000 कहाँ?", 120, "#ffffff", "#7a1010", 14), 1330, 170, pop(t, T(64, "40,000")))


@shot(65)
def g65(c, t, u, d):
    b = T(65, "call")
    loc(c, "p_room", 960, 560, 1.35, None, 0, 12, .5)
    bigphone(c, 960, 540, mix(1.05, 1.2, u / d), lambda: ringing(c, t, "Golu", "जुड़ गया!" if t > b else "Calling" + "." * (1 + int(t * 3) % 3), "तीसरा दिन", t > b), 2)
    flash(c, t - b, .5) if t > b else None


@shot(66)
def g66(c, t, u, d):
    s = abs(math.sin(t * 6))
    loc(c, "p_room", 960, 540, mix(1.04, 1.14, u / d), lambda: man(c, PIN, 1090, 1330 + 8 * s, 1.7, t, "cry", ph(PIN, t), Q.give_f(t, lv(t)), say=66, col=COLD, sweat=2, flip=True), 0, 4)


@shot(67)
def g67(c, t, u, d):                                            # no act any more
    loc(c, "g_room", 960, 540, mix(1.08, 1.16, u / d), lambda: man(c, GOLU, 860, 1300, 1.6, t, "firm", ph(GOLU, t), Q.rest_f(t), say=67, col=(.10, .08, .16, .22), still=.4), 0, 5, .75)


@shot(68)
def g68(c, t, u, d):
    s = abs(math.sin(t * 6))
    loc(c, "p_room", 960, 560, mix(1.04, 1.12, u / d), lambda: man(c, PIN, 760, 1230 + 8 * s, 1.35, t, "cry", ph(PIN, t), Q.give_f(t, lv(t)), say=68, col=COLD), 0, 4)
    word(c, txt("₹10,480", 170, "#ff6a5c", "#2a0505", 15), 1420, 260, pop(u, .02), 4); chip(c, "पूरे महीने की कमाई", 1420, 460, pop(t, T(68, "पूरे")), (.30, .32, .38), 78, "#ffffff", 3)


@shot(69)
def g69(c, t, u, d):
    e = T(69, "Case")
    if t < e:
        loc(c, "g_room", 960, 540, mix(1.10, 1.24, u / d), lambda: man(c, GOLU, 860, 1310, 1.65, t, "firm", ph(GOLU, t), Q.mixp(Q.rest_f(t), Q.finger_f(t * .4, 0), ez(t, T(69, "एक नाम") - .1, T(69, "एक नाम") + .25)), say=69, col=(.10, .08, .16, .22), still=.4), 0, 5, .75)
        chip(c, "मास्टर दयाशंकर", 1450, 230, pop(t, T(69, "मास्टर")), (.10, .33, .62), 84, "#ffffff", 3)
    else:
        q = t - e; loc(c, "g_room", 960, 540, 1.2, None, 0, 10, .45); case_letter(c, 960, 640, 1.35 + .10 * q, ez(q, .1, .6), -2)


@shot(70)
def g70(c, t, u, d):                                            # silence at the other end
    loc(c, "p_room", 960, 540, mix(1.12, 1.34, u / d), lambda: man(c, PIN, 960, 1330, 1.7, t, "stun", ph(PIN, t), Q.rest_f(t), col=(.04, .08, .16, .36), still=.15, tears=2), 0, 6, .6)


@shot(71)
def g71(c, t, u, d):
    def go():
        tint(c, lambda: fig(c, MEERA_SAD, 1130, 1030, 1.12, t, 0, True), GREY)
    loc(c, "m_home", mix(1000, 1080, u / d), 650, mix(1.15, 1.32, u / d), go, 0, 0, .85)
    chip(c, "एक बच्ची की फ़ीस", 960, 180, pop(t, T(71, "एक")), RED, 96, "#ffffff", -2)


@shot(71, "अब पता")
def g71b(c, t, u, d):
    loc(c, "g_room", 960, 540, mix(1.12, 1.26, u / d), lambda: man(c, GOLU, 880, 1320, 1.7, t, "angry", ph(GOLU, t), Q.finger_f(t, lv(t)), say=71, col=(.10, .08, .16, .22), still=.4), 0, 5, .75)


@shot(72)
def g72(c, t, u, d):
    loc(c, "p_room", 960, 540, mix(1.2, 1.32, u / d), lambda: man(c, PIN, 1000 + 4 * TREM(t), 1330, 1.7, t, "fear", ph(PIN, t), Q.rest_f(t), say=72, col=COLD, flip=True), 0, 6, .7)


@shot(73)
def g73(c, t, u, d):
    r = T(73, "record")
    loc(c, "g_room", 960, 540, mix(1.04, 1.2, u / d), lambda: man(c, GOLU, 900, 1310, 1.65, t, "sly", ph(GOLU, t), Q.give_f(t, .2 * lv(t)), say=73), 0, 4)
    chip(c, "नौटंकीबाज़", 430, 330, pop(t, T(73, "नौटंकीबाज़")), (.70, .48, .06), 100, "#ffffff", -5)
    if t > r - .05:
        c.save(); k = pop(t, r); c.translate(1520, 240); c.scale(k, k); box(c, -200, -70, 400, 140, 30, (.10, .08, .10), INK, 7)
        c.arc(-125, 0, 34, 0, 7); c.set_source_rgba(1, .12, .10, .55 + .45 * math.sin(t * 8)); c.fill(); word(c, txt("REC", 96, "#ffffff", "#000000", 0), 50, 4); c.restore()


# ---------- the desk of the police
def desk_items(c, t):
    notes(c, 560, 850, .8, 5)
    c.save(); c.translate(1010, 850); c.scale(1, .5); c.rotate(-.5); cell(c, 1.3); c.restore()


@shot(74)
def h74(c, t, u, d):
    def go():
        man(c, COP, 1430, 1130, 1.22, t, "calm", Q.belly_n(COP, t), Q.rest_f(t), col=DAY, flip=True, look=(.5, .5))
        man(c, GOLU, 420, 1190, 1.25, t, "firm", Q.rest_n(t), Q.give_f(t, .3), col=DAY, look=(.6, .3), smile=.2)
        table(c, 640, 1980, 850); notes(c, 880, 840, .85, 6 if t > T(74, "10,480") else 1)
        c.save(); c.translate(1130, 832); c.scale(1.25, .62); c.rotate(-.5); cell(c, 1.0); c.restore()
    loc(c, "thana", 960, 560, mix(1.03, 1.10, u / d), go, 0, 2)
    tag(c, "Golu ने रखा: ₹0", 620, 190, pop(t, T(74, "नहीं")) * (t < T(74, "10,480") - .1) or .001)
    for s, x, w in (("₹10,480", 420, "10,480"), ("वो number", 900, "number"), ("हर recording", 1430, "हर")):
        chip(c, s, x, 190, pop(t, T(74, w)), (.08, .42, .22), 74)


@shot(75)
def h75(c, t, u, d):
    loc(c, "thana", 960, 560, mix(1.04, 1.12, u / d), lambda: man(c, COP, 620, 1230, 1.38, t, "warm" if t < T(75, "पर") else "firm", Q.hip_n(COP, t), Q.mixp(Q.give_f(t, lv(t)), Q.finger_f(t * .5, lv(t)), ez(t, T(75, "पर") - .15, T(75, "पर") + .2)), say=75, col=DAY), 0, 3)
    chip(c, "Call काटो", 1440, 280, pop(t, T(75, "call")), RED, 100, "#ffffff", 3); word(c, txt("1930", 260, "#ffe27a", "#140a06", 19), 1440, 540, pop(t, T(75, "1930")))


@shot(76)
def h76(c, t, u, d):                                            # his first complaint
    def go():
        man(c, COP, 1440, 1130, 1.18, t, "warm", Q.rest(t), col=DAY, flip=True)
        w = 14 * math.sin(t * 9) * (t < T(76, "शर्म"))
        table(c, 700, 1980, 850); c.save(); c.translate(1000, 862); c.scale(1, .32); c.rotate(-.12); box(c, -190, -120, 380, 240, 4, (.98, .97, .92), INK, 6); [(c.rectangle(-150, -80 + 38 * i, 260 * ez(t, T(76, "शिकायत") - 1 + .3 * i, T(76, "शिकायत") - .6 + .3 * i), 9), c.set_source_rgb(.2, .25, .5), c.fill()) for i in range(5)]; c.restore()
        man(c, MAS, 520, 1190, 1.25, t, "firm" if t < T(76, "शर्म") else "warm", Q.rest_n(t), {"arm_f": {"hand": (925 + w, 262 + .3 * w), "shape": "fist"}}, col=DAY, look=(.6, .5 if t < T(76, "शर्म") else 0), hold_f=lambda q: (q.save(), q.rotate(.5), box(q, -5, -30, 11, 84, 3, (.12, .25, .60), INK, 3, 0), q.restore()))
    loc(c, "thana", 960, 560, mix(1.03, 1.12, u / d), go, 0, 2)
    if t > T(76, "शर्म"):
        chip(c, "शर्म  →  ठग की".replace("→", "="), 960, 190, pop(t, T(76, "शर्म")), RED, 96)


@shot(77)
def h77(c, t, u, d):                                            # the fee is still missing
    def go():
        tint(c, lambda: fig(c, MEERA_SAD, 1130, 1030, 1.05, t, 0, True), GREY)
        man(c, GOLU, 560, 1040, .63, t, "sad", Q.rest(t), col=GREY, legs=True, tears=0)
    loc(c, "m_home", mix(920, 1000, u / d), 620, mix(1.08, 1.22, u / d), go, 0, 0, .95)
    chip(c, "कल शुक्रवार!".replace("कल ", "कल "), 1390, 150, pop(t, T(77, "शुक्रवार")), RED, 92, "#ffffff", -4); tag(c, "फ़ीस: ₹0 / 16,000", 1390, 340, pop(t, T(77, "फ़ीस")))


@shot(78)
def h78(c, t, u, d):
    n = T(78, "नाटक")
    def go():
        man(c, GOLU, 960, 1210, 1.3, t, "calm" if t < n else "happy", *((Q.chest_n(GOLU, t), Q.rest_f(t)) if t < n else (Q.cheer(t),)), look=(.3, -.4) if t < n else (.4, 0))
    loc(c, "g_room", 960, 560, mix(1.05, 1.1, u / d) + .12 * ez(t, n, n + .2), go, 0, 4)
    if t > n:
        flash(c, t - n); word(c, txt("नाटक!", 250, "#ffe27a", "#140a06", 19), 960, 200, pop(t, n), -4)


@shot(79)
def h79(c, t, u, d):                                            # the poster
    loc(c, "street", 960, 560, 1.15, None, 0, 5, .85)
    y = 540 - 900 * (1 - ez(u, 0, .35))
    c.save(); c.translate(760, y); c.rotate(-.03 + .01 * math.sin(t * 2)); box(c, -400, -440, 800, 880, 8, (.99, .90, .62), INK, 9); c.rectangle(-370, -410, 740, 820); c.set_source_rgb(.72, .12, .10); c.set_line_width(12); c.stroke()
    word(c, txt("आज रात", 74, "#7a1010", "#ffffff", 0), 0, -330); word(c, txt("ठग को", 190, "#b01c1c", "#fff6d8", 12), 0, -170, pop(t, T(79, "ठग"))); word(c, txt("ठगा!", 210, "#b01c1c", "#fff6d8", 12), 0, 40, pop(t, T(79, "ठगा")))
    word(c, txt("नुक्कड़ नाटक", 78, "#1b2a5a", "#ffffff", 0), 0, 220); word(c, txt("कलाकार: Golu", 58, "#1b0d08", "#ffffff", 0), 0, 320); c.restore()
    tag(c, "Ticket ₹40", 1470, 440, pop(t, T(79, "40")))


def ticket(q):
    q.save(); q.translate(20, -26); q.rotate(-.15); box(q, -78, -42, 156, 84, 8, (.99, .82, .30), INK, 5); word(q, txt("TICKET", 34, "#7a1010", "#ffffff", 0), 0, 0); q.restore()


@shot(80)
def h80(c, t, u, d):                                            # the one who mocked him buys the first ticket
    def go():
        man(c, GOLU, 400, 1200, 1.2, t, "happy", Q.rest_n(t), Q.hold_f(t, 930, 120, ticket), col=LAMP, smile=.7)
        man(c, MUK, 1540, 1200, 1.32, t, "warm", Q.rest_n(t), {"arm_f": {"up": 24 + 6 * lv(t), "bend": 92 + 8 * lv(t)}}, say=80, col=LAMP, flip=True)
    loc(c, "stage", 960, 640, mix(1.10, 1.16, u / d), go, 0, 4)


@shot(80, "और आज")
def h80b(c, t, u, d):                                           # and stands at the gate himself
    loc(c, "stage", 960, 640, mix(1.10, 1.22, u / d), lambda: man(c, MUK, 860, 1250, 1.45, t, "warm", Q.near(MUK, Q.rest_n(t), Q.chest_n(MUK, t), ez(t, T(80, "मैं") - .2, T(80, "मैं") + .2)), Q.hold_f(t, 960, 140, ticket), say=80, col=LAMP), 0, 5)


@shot(81)
def h81(c, t, u, d):                                            # four hundred people
    a, b = T(81, "400"), T(81, "16,000")
    def go():
        s = math.sin(t * 3)
        man(c, GOLU, 960 + 60 * math.sin(t * 1.1), 632, .40, t, "happy", Q.mixp({**Q.rest_n(t), **Q.point_f(t, .5, 86)}, Q.cheer(t), .5 - .5 * math.cos(math.pi * min(1, max(0, 2.2 * abs((t / 2.2) % 1 - .5) * 2 - .6)))), col=(1, .8, .4, .08), legs=True, mouth={"open": .4 + .3 * abs(s), "wide": 1, "smile": .8})
        for y, k, n, o in ((830, .55, 4, 0), (960, .75, 3, 170), (1120, 1.05, 2, -120)):
            for j in range(n + 1):
                tint(c, lambda: fig(c, CROWD, o + j * 930 * k * 1.02, y + 6 * abs(math.sin(t * 5 + j + y)), k, 0, 0, flip=(j + n) % 2 == 1, sway=0), (.05, .05, .20, .45))
    loc(c, "stage", 960, mix(620, 560, u / d), mix(1.0, 1.08, u / d) + .02, go)
    k = pop(t, a)
    if t < b:
        word(c, txt("400 × 40", 190, "#ffffff", "#140a06", 17), 960, 800, k)
    else:
        word(c, txt("= ₹16,000!", 210, "#6be08a", "#0a2010", 18), 960, 800, pop(t, b)); confetti(c, t - b, 90)


@shot(82)
def h82(c, t, u, d):                                            # the lesson goes back
    def go():
        man(c, GOLU, 400, 1200, 1.25, t, "warm", Q.near(GOLU, Q.rest_n(t), Q.chest_n(GOLU, t), ez(t, T(82, "हिम्मत") - .1, T(82, "हिम्मत") + .5)), Q.rest_f(t), col=(.9, .5, .25, .14), tears=1 if t > T(82, "हिम्मत") else 0)
        man(c, MAS, 1500, 1200, 1.28, t, "warm", Q.near(MAS, Q.chest_n(MAS, t), Q.rest_n(t), ez(t, T(82, "आज") - .2, T(82, "आज") + .3)), Q.mixp(Q.rest_f(t), Q.give_f(t, lv(t)), ez(t, T(82, "आज") - .1, T(82, "आज") + .4)), say=82, col=(.9, .5, .25, .14), flip=True, tears=2)
    loc(c, "stage", 960, 560, mix(1.12, 1.26, u / d), go, 0, 6)


@shot(83)
def h83(c, t, u, d):                                            # Meera is at school
    m = T(83, "मीरा")
    def go():
        x = mix(150, 1000, ez(t, T(83) - .3, m + .1))
        man(c, MAS, 420, 1030, .58, t, "happy", Q.rest_n(t), {"arm_f": {"up": 118 + 14 * math.sin(t * 6), "bend": 10}}, col=DAY, legs=True)
        if t < m + .1:
            carry(c, MEERA_RUN, x + 130, 1010, .92, t, 0, 10)
        else:
            fig(c, MEERA, 1130, 1010, .98 * (1 + .03 * abs(math.sin(t * 6))), t * 2, 0, flip=True)
    loc(c, "school", mix(880, 980, u / d), 620, mix(1.06, 1.18, u / d), go)
    stamp(c, "फ़ीस जमा!", 1500, 230, t - T(83, "school"), 6, (.08, .42, .22), 130)


# ---------- what is true
@shot(84)
def i84(c, t, u, d):
    paper(c, t, ((.08, .09, .14), (.16, .19, .30)))
    word(c, txt("असली कहानी", 190, "#ffe27a", "#140a06", 17), 960, 260, pop(u, .05))
    chip(c, "March 2025", 620, 540, pop(t, T(84, "March")), RED, 110, "#ffffff", -3); chip(c, "Kanpur", 1330, 540, pop(t, T(84, "Kanpur")), (.10, .33, .62), 110, "#ffffff", 3)
    stamp(c, "सच्ची घटना से प्रेरित", 960, 790, t - T(84, "सच्ची"), -3, (.08, .42, .22), 100)


@shot(85)
def i85(c, t, u, d):                                            # only shadows here: the real people are not drawn
    paper(c, t, ((.20, .26, .42), (.34, .42, .62)))
    b = T(85, "उसने")
    SHW = (.02, .02, .05, .96)
    act(c, PIN, 1500, 1230, 1.3, t, SHW, **{**ph(PIN, t), **Q.mixp(Q.finger_f(t, .3), Q.rest_f(t), ez(t, b - .3, b)), "legs": False, "flip": True}); act(c, GOLU, 420, 1230, 1.3, t, SHW, **{**ph(GOLU, t), **Q.rest_f(t), "legs": False})
    if t < b:
        word(c, txt("₹16,000 माँगे", 120, "#ff9d8a", "#140a06", 13), 960, 230, pop(t, T(85, "16,000")))
    else:
        think(c, 960, 250, .85 * pop(t, T(85, "सोने")) * (t < T(85, "10,000") - .1), lambda: in_cloud(c, CHAIN, .8), 560, 360)
        k = pop(t, T(85, "10,000")); word(c, txt("क़रीब ₹10,000 वापस", 120, "#6be08a", "#0a2010", 13), 960, 230, k)
        money(c, (1420, 700), (520, 700), t - T(85, "10,000"), 12, arc=300)


@shot(86)
def i86(c, t, u, d):
    b = T(86, "और police")
    loc(c, "thana", 960, 560, mix(1.04, 1.12, u / d), lambda: man(c, COP, 620, 1220, 1.32, t, "warm", Q.belly_n(COP, t), Q.give_f(t, .3), col=DAY), 0, 5)
    chip(c, "पूरी बात police को", 1380, 260, pop(t, T(86, "police")), (.10, .33, .62), 80); chip(c, "Cyber जागरूकता का चेहरा", 1380, 480, pop(t, T(86, "जागरूकता")), (.08, .42, .22), 74)
    if t > T(86, "चेहरा"):
        confetti(c, t - T(86, "चेहरा"), 50)


@shot(87)
def i87(c, t, u, d):
    def go():
        for i, (w, x, f) in enumerate(((SETH, 330, 0), (GOLU, 700, 0), (MAS, 1200, 1), (MUK, 1590, 1))):
            man(c, w, x, 1040, .56, t + i, "warm", Q.rest(t + i), col=DAY, legs=True, flip=bool(f))
    loc(c, "street", 960, 600, mix(1.02, 1.08, u / d), go)
    stamp(c, "किरदार काल्पनिक", 960, 170, t - T(87, "काल्पनिक"), -3, RED, 130)


@shot(87, "पर वो")
def i87b(c, t, u, d):                                           # the same call, house after house
    c.set_source_rgb(.04, .05, .12); c.paint()
    for i in range(40):
        c.arc((i * 387) % 1920, (i * 151) % 460, 1.6 + i % 3, 0, 7); c.set_source_rgba(1, 1, 1, .4 + .3 * math.sin(t * 3 + i)); c.fill()
    for i in range(6):
        x = 190 + 310 * i; house(c, x, 900 + 30 * (i % 2), 1.05, 1, True)
        q = t - T(87, "पर वो") - .35 * i
        if q > 0:
            for r in range(2):
                z = (q * 1.3 + r / 2) % 1; c.arc(x, 560 + 30 * (i % 2), 40 + 90 * z, 0, 7); c.set_source_rgba(1, .35, .3, .6 * (1 - z)); c.set_line_width(8); c.stroke()
            c.save(); c.translate(x, 560 + 30 * (i % 2)); c.rotate(.18 * math.sin(t * 40 + i)); cell(c, .72 * pop(q, 0)); c.restore()


@shot(88)
def i88(c, t, u, d):                                            # what to do
    b = T(88, "Call")
    if t < b:
        loc(c, "p_room", 960, 560, 1.1, lambda: man(c, PIN, 960, 1210, 1.3, t, "angry", ph(PIN, t), Q.finger_f(t, .3), col=COLD), 0, 7, .6)
        stamp(c, "ये खेल मत खेलिए", 960, 200, t - T(88, "मत"), -3, RED, 120) if t < T(88, "कोई") else word(c, txt("कोई अफ़सर phone पर पैसे नहीं माँगता", 92, "#ffffff", "#7a1010", 13), 960, 190, pop(t, T(88, "कोई")))
    else:
        paper(c, t, ((.05, .20, .12), (.10, .38, .22)))
        chip(c, "1. Call काटिए", 960, 260, pop(t, b), RED, 130)
        word(c, txt("1930", 400, "#ffe27a", "#140a06", 26), 960, 580, pop(t, T(88, "1930")) * (1 + .02 * math.sin(t * 7))); chip(c, "2. ये number मिलाइए", 960, 840, pop(t, T(88, "1930") + .15), (.10, .33, .62), 88)


@shot(89)
def i89(c, t, u, d):
    loc(c, "street", 960, 560, 1.12, lambda: man(c, GOLU, 480, 1220, 1.35, t, "happy", Q.rest_n(t), Q.give_f(t, .3, 14), col=DAY, smile=.8), 0, 5, .9)
    word(c, txt("आपको ऐसा call आया?", 104, "#ffffff", "#140a06", 13), 1240, 200, pop(u, .05))
    for s, x, w, col in (("हाँ", 1130, "हाँ", (.08, .42, .22)), ("नहीं", 1520, "नहीं", RED)):
        chip(c, s, x, 480, pop(t, T(89, w)) * (1 + .03 * math.sin(t * 6 + x)), col, 150)
    chip(c, "Comment में लिखिए", 1320, 720, pop(t, T(89, "Comment")), (.10, .33, .62), 80)


@shot(90)
def i90(c, t, u, d):                                            # someone at home is alone with a phone
    def go():
        man(c, MAS, 700, 1210, 1.3, t, "warm", ph(MAS, t), Q.rest_f(t), col=(.6, .45, .25, .08))
        fig(c, MEERA, 1330, 1040, 1.05, t, 1, flip=True)
    loc(c, "m_home", mix(920, 990, u / d), 570, mix(1.05, 1.15, u / d), go, 0, 2)
    chip(c, "आज ही भेजिए", 1330, 230, pop(t, T(90, "आज")), (.08, .42, .22), 100, "#ffffff", 3)


@shot(None)
def i99(c, t, u, d):                                            # end screen: room for two videos and the subscribe button
    paper(c, t, ((.13, .07, .06), (.34, .17, .09)))
    word(c, txt("अगली कहानी भी सच्ची है", 100, "#ffe27a", "#140a06", 13), 960, 130, pop(u, .1))
    for x in (500, 1420):
        box(c, x - 330, 270, 660, 372, 16, (.10, .06, .05), (.95, .78, .35), 6)
    word(c, txt("Kissa Files", 84, "#ffffff", "#140a06", 10), 960, 760, pop(u, .3)); word(c, txt("सच्ची कहानियाँ, चलती तस्वीरें", 52, "#ffd9a0", "#140a06", 7), 960, 850, pop(u, .5))


SHOTS[-1] = (VO.span[90][1] + .5, i99)

for a_ in (("whoosh-slow-medium", 63, None, -.3, .6), ("time-clock-fast", 63, None, 0, .5, 0, 2.2), ("notification-failure-fall", 63, "यह", 0, .8), ("impact-heavy-hard", 64, None, 0, .9), ("bass-rumble-medium", 64, None, 0, .7), ("notification-success-clear", 65, "call", 0, .8), ("cinematic-slam-big", 68, None, 0, .6), ("data-decrease-medium", 68, None, 0, .6),
           ("sting-bold-short", 69, "मास्टर", 0, .8), ("cinematic-drum-big", 69, "Case", 0, .9), ("bass-sub-drop-long", 70, None, 0, .9), ("boom-hit-medium", 71, "अब", 0, .7), ("heartbeat", 72, None, -.2, .8, 0, 2.0), ("sting-warm-short", 73, "नौटंकीबाज़", 0, .8), ("boom-hit-strong", 73, "record", 0, .9),
           ("doorOpen_1", 74, None, -.4, .0) if False else ("whoosh-slow-medium", 74, None, -.4, .6), ("money-notes", 74, "10,480", 0, .8), ("notification-success-warm", 74, "हर", 0, .6), ("data-number-land", 75, "call", 0, .7), ("shimmer-medium-sparkle", 75, "1930", 0, .8), ("Pen Writing 1", 76, "शिकायत", -.6, .8, 0, 1.6), ("sting-warm-short", 76, "शर्म", 0, .6),
           ("notification-failure-low", 77, "शुक्रवार", 0, .7), ("digital-denied", 77, "नहीं", 0, .5), ("riser-2s-soft", 78, "जिस", -.2, .7), ("celebration-popper", 78, "नाटक", 0, .9), ("sting-warm-long", 78, "नाटक", .05, .7), ("foley-paper-slide", 79, None, 0, .8), ("money-register", 79, "40", 0, .7), ("props-shop-bell", 80, "ticket", 0, .6),
           ("celebration-applause-big", 81, None, -.2, .45, 0, 5), ("data-number-land", 81, "400", 0, .8), ("celebration-confetti", 81, "16,000", 0, .9), ("money-register", 81, "16,000", .2, .8), ("shimmer-long-soft", 82, "आज", 0, .5), ("bell_02", 83, None, -.3, .6), ("shimmer-long-bright", 83, "मीरा", 0, .6),
           ("cinematic-drum-big", 84, None, 0, .7), ("data-number-land", 84, "March", 0, .6), ("cinematic-slam-big", 84, "सच्ची", 0, .5), ("money-coins-pour", 85, "10,000", 0, .5, 0, 1.6), ("celebration-applause-small", 86, "चेहरा", 0, .4, 0, 2), ("cinematic-slam-big", 87, "काल्पनिक", 0, .6), ("notification-attention-soft", 87, "पर वो", .2, .5), ("notification-attention-soft", 87, "पर वो", 1.2, .5),
           ("impact-heavy-hard", 88, "मत", 0, .8), ("digital-denied", 88, "Call", 0, .7), ("shimmer-medium-sparkle", 88, "1930", 0, .9), ("pop-medium-in", 89, "हाँ", 0, .8), ("pop-medium-in", 89, "नहीं", 0, .8), ("sting-warm-long", 90, "आज", 0, .6)):
    fx(*a_)


def mix_film(out):
    m = score.Score(END + 1)
    E_ = lambda n: VO.span[n][1]
    m.chase(.05, T(2) - .1, .17, 1.0); m.sneak(T(2), T(4) - .8, .24); m.mystery(T(4) - .6, T(5) - .1); m.hit(T(5), 1.0); m.sad(T(5) + .2, T(6) - .2); m.mute(T(6) - .15, T(6)); m.hit(T(6), 1.4)
    m.playful(T(6) + .5, T(8) - .1, .20); m.sneak(T(8), T(9) - .3, .28); m.mystery(T(9) - .2, T(10) - .2); m.sad(T(10), T(10, "यही ठग") - .1); m.chase(T(10, "यही ठग"), E_(10), .15, 1.2); m.hit(E_(10), 1.5); m.chase(T(11) - 2.3, T(11) - .3, .17, 1.0)
    m.playful(T(11), T(11, "यही"), .30); m.mystery(T(11, "यही"), T(12) - .1); m.chase(T(12), E_(12), .17, .9); m.sad(T(13), T(14) - .3); m.playful(T(14), T(14, "कभी") - .1, .32); m.sad(T(14, "कभी"), T(15, "उन्होंने") - .2); m.hit(T(15, "दिए।") + .3, 1.2); m.sad(T(16), T(16, "वरना") - .2); m.hit(T(16, "वरना"), 1.0); m.sad(T(16, "वरना") + .6, T(19) - .2); m.mystery(T(19), T(20) - .3)
    m.chase(T(20), T(21) - .2, .18, .9); m.sneak(T(21), T(21, "Acting") - .3, .26); m.mute(T(21, "Acting") - .3, T(21, "Acting")); m.hit(T(21, "Acting"), 1.2)
    m.sneak(T(22) - .3, T(25) - .2, .27); m.playful(T(25), T(27) - .7, .24); m.mute(T(27) - .3, T(27, "3,000")); m.hit(T(27, "3,000"), 1.0); m.playful(T(27, "3,000") + .5, T(29) - .3, .20)
    m.playful(T(29) + .3, T(30, "और सिर") - .1, .28); m.mystery(T(30, "और सिर"), T(34) - .2); m.sneak(T(34), T(35) - .5, .26)
    m.playful(T(35) - .3, T(38) - .4, .23); m.sneak(T(38), T(42) - .2, .22); m.chase(T(42), T(42, "धड़ाम") - .1, .15, 1.0); m.mute(T(42, "धड़ाम") - .1, T(42, "धड़ाम")); m.hit(T(42, "धड़ाम"), 1.6)
    m.mute(T(44) - .2, T(45) - .1); m.mystery(T(45), T(46) - .1); m.sneak(T(47), T(48) - .3, .20); m.mute(T(48) - .3, T(49) - .1); m.hit(T(49), .9); m.playful(T(50), T(52) - .7, .19)
    m.mystery(T(52) - .2, T(53) - .3); m.hit(T(53, "दरवाज़े"), 1.0); m.mystery(T(54), T(54, "दस्तक") - .1); m.mute(T(54, "दस्तक") - .1, T(55) - .1); m.chase(T(55), E_(55) + .3, .15, 1.1); m.mute(E_(55) + .3, T(56)); m.hit(T(56), 1.0); m.playful(T(57), T(58) - .4, .24)
    m.sneak(T(58), T(59) - .2, .25); m.playful(T(59), T(62) - .3, .20); m.chase(T(62), T(62, "10,480"), .18, 1.0); m.hit(T(62, "10,480") + 1.0, 1.4); m.mute(T(62, "phone") - .1, T(62, "बंद")); m.hit(T(62, "बंद"), 1.2)
    m.sneak(T(63), T(64) - .2, .30); m.hit(T(64), 1.3); m.mystery(T(65) - .2, T(66) - .2); m.sad(T(66), T(67) - .2); m.mystery(T(67), T(69) - .2); m.chase(T(69, "एक"), T(69, "Case") - .1, .17, 1.0); m.hit(T(69, "Case"), 1.5); m.mute(T(70) - .1, T(71) - .3); m.sad(T(71), T(71, "अब") - .1); m.chase(T(71, "अब"), E_(72), .16, 1.1); m.mute(E_(72), T(73)); m.hit(T(73), 1.0); m.sneak(T(73) + .4, T(73, "record") - .1, .22); m.hit(T(73, "record"), 1.5)
    m.playful(T(74) - .4, T(76) - .2, .28); m.sad(T(76), T(77) - .3); m.mystery(T(77), T(78) - .2); m.sneak(T(78), T(78, "नाटक") - .2, .24); m.mute(T(78, "नाटक") - .2, T(78, "नाटक")); m.hit(T(78, "नाटक"), 1.2); m.playful(T(79) - .3, T(82) - .6, .18); m.sad(T(82) - .3, T(83) - .5); m.playful(T(83) - .4, T(84) - .8, .22)
    m.mystery(T(84) - .2, T(86) - .2); m.playful(T(86), T(87, "पर वो") - .1, .28); m.mystery(T(87, "पर वो"), T(88) - .2); m.sneak(T(88), T(89) - .3, .26); m.playful(T(89) - .2, END - .6, .22)
    sound_mix(out, VO.y, FX, np.tanh(2.6 * m.done()) * .60, END, .52, 2.6)
