# Helpers of the lottery story, then chapters 1 and 2: outside his own home, and the evening before. Runs inside lottery_full.py.
from lottery_cast import *                                     # noqa

DIN, DIM, SUM = AC.Actor(str(V5 / "dinesh.png"), DINESH), Masked(str(V5 / "dinesh_mask.png"), {**DINESH, "neck_cut": [(160, 338), (166, 346), (196, 388), (247, 417), (303, 421), (303, 470), (138, 470), (138, 390), (155, 342)]}), Lady(str(V5 / "suman.png"), SAVITRI)
SEED[id(DIN)], SEED[id(DIM)], SEED[id(SUM)] = 4, 4, 7
_place0 = place


def place(n, blur=0, k=1.0):                                    # the new places live in their own folder
    if n.startswith("5:"):
        a = cv2.imread(str(V5 / f"{n[2:]}.png"))[..., :3]
        a = cv2.resize(a, (int(1912 * 1.25), int(1076 * 1.25)), interpolation=cv2.INTER_CUBIC)
        a = cv2.addWeighted(a, 1.4, cv2.GaussianBlur(a, (0, 0), 1.8), -.4, 0)
        a = cv2.GaussianBlur(a, (0, 0), blur) if blur else a
        a = cv2.convertScaleAbs(a, alpha=k) if k != 1 else a
        return P.surf(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]))
    return _place0(n, blur, k)


SRC.update({"5:" + n: (V5, 1) for n in ("lane", "lane_n", "kitchen", "mela", "teashop", "platform", "godown", "bazaar")})
DUSKY, EVE, SUN, DEEP = (.05, .08, .26, .34), (.55, .28, .08, .10), (1, .95, .8, .04), (.03, .05, .18, .50)
GOLD, GREEN, BLUE = (.70, .48, .06), (.08, .42, .22), (.10, .33, .62)
CROWD_ = QUEUE + [MOTHER, SELFIE, LAUGH2, POINTER]


def talk_fig(c, pair, n, x, y, k, t, seed=0, open0=True, flip=False, **q):
    """A whole figure that speaks: its mouth opens and shuts with the voice."""
    a, b = VO.span[n] if n else (0, 0)
    o = VO.loud(t) if a <= t <= b else 0
    op = o > .22 and (math.sin(t * 34) > -.55)
    s = pair[0] if op == open0 or (n is None) else pair[1]
    fig(c, s, x, y, k * (1 + .012 * o), t, seed, flip, rot=1.6 * lv(t) * math.sin(t * 7) if o else 0, **q)


def line_up(c, t, n, x0, dx, y, k, flip=False, seed=0, col=None, bob=2.0, skip=()):
    """People waiting one behind the other."""
    def go():
        for i in range(n):
            if i in skip:
                continue
            fig(c, QUEUE[(i * 5 + seed) % 6], x0 + dx * i, y + bob * math.sin(t * 2.1 + i * 1.7), k * (1 + .035 * math.sin(i * 2.3 + seed)), t, i * 1.3 + seed, flip)
    tint(c, go, col) if col else go()


def backs(c, t, y, k, n, col=(.03, .04, .14, .60), x0=-60, amp=6):
    """The backs of a crowd in front of the camera."""
    tint(c, lambda: [fig(c, CROWD, x0 + j * 930 * k * .98, y + amp * abs(math.sin(t * 5 + j * 1.3)), k, 0, 0, flip=j % 2 == 1, sway=0) for j in range(n)], col)


def auto(c, x, y, k, t, who=None, mood="calm", rider=None, v=0.0, say=None, col=SUN, flip=False, **q):
    """The auto with its driver; v: speed, turns the wheels and shakes the body."""
    s = AUTO
    w, h = s.get_width() / 2, s.get_height() / 2
    c.save(); c.translate(x, y - 3 * abs(math.sin(t * 13)) * min(1, v) * k); c.scale(-k if flip else k, k); c.translate(-w / 2, -h)
    shadow(c, w / 2, h - 4, w * .98, .4)
    if rider:
        rider()
    if who:
        act(c, who, 535, 326, .40, t, col, say=say, legs=False, **{**MOOD[mood], **{"arm_n": {"hand": (868, 300 + 4 * math.sin(t * 5)), "shape": "fist"}, "arm_f": {"hand": (900, 270), "shape": "fist"}}, **q})
    P.put(c, s, .5)
    if v:
        for (wx, wy), r in (((131, 502), 66), ((790, 499), 66)):
            c.save(); c.translate(wx, wy); c.arc(0, 0, r, 0, 7); c.clip(); c.rotate(t * 9 * v); c.translate(-wx, -wy); P.put(c, s, .5); c.restore()
    c.restore()


def bars(c, x, y, w, h, n=6, col=(.16, .08, .05)):
    for i in range(1, n):
        c.rectangle(x + w * i / n - 4, y, 8, h); c.set_source_rgb(*col); c.fill()


def page(c, x, y, k, lines, t, rot=-3, strike=None, wr=.5):
    """An open page of his diary: lines = (words on the left, sum on the right, the moment it is written)."""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    box(c, -470, -400, 940, 810, 26, (.52, .09, .09), INK, 9); box(c, -440, -380, 880, 770, 10, (.98, .95, .86), INK, 4, 0)
    c.move_to(0 - 340, -380); c.line_to(-340, 390); c.set_source_rgba(.85, .2, .2, .5); c.set_line_width(4); c.stroke()
    for i in range(7):
        c.move_to(-440, -270 + 96 * i); c.line_to(440, -270 + 96 * i); c.set_source_rgba(.35, .50, .78, .38); c.set_line_width(3); c.stroke()
    for i, (a, b, w) in enumerate(lines):
        u = ez(t, w, w + wr)
        if u > 0:
            yy = -312 + 96 * i
            c.save(); c.rectangle(-430, yy - 58, 860 * u, 116); c.clip()
            s = txt(a, 62, "#1b2a5a", "#ffffff", 0); word(c, s, -322 + s.get_width() / 2, yy)
            if b:
                s = txt(b, 64, "#a01818" if b.startswith("₹0") or "बाक़ी" in b else "#0f5a30", "#ffffff", 0); word(c, s, 415 - s.get_width() / 2, yy)
            c.restore()
            if 0 < u < 1:                                       # the pencil that writes it
                c.save(); c.translate(-430 + 860 * u, yy + 10); c.rotate(-.7 + .08 * math.sin(t * 40)); c.rectangle(0, -9, 170, 18); c.set_source_rgb(.93, .66, .14); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.move_to(0, -9); c.line_to(-26, 0); c.line_to(0, 9); c.close_path(); c.set_source_rgb(.95, .82, .62); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.restore()
    if strike:
        i, a = strike
        u = ez(t, a, a + .5)
        if u > 0:
            yy = -312 + 96 * i; c.move_to(-330, yy + 6); c.curve_to(-100, yy - 14, 150, yy + 18, -330 + 750 * u, yy); c.set_source_rgb(.85, .10, .10); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()


def ticket_(c, x, y, k, num="482917", rot=0, glow=0.0, lit=6):
    """A made-up ticket."""
    if k < .03:
        return
    if glow:
        light(c, GLOW, x, y, 4.6 * k, glow)
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    box(c, -300, -140, 600, 280, 18, (.99, .84, .36), INK, 7); box(c, -276, -118, 552, 70, 8, (.74, .12, .16), INK, 0, 0)
    word(c, txt("बम्पर LOTTERY", 52, "#ffffff", "#5a0808", 3), 0, -83)
    word(c, txt(" ".join(num[:lit]) + " " + " ".join("·" * (6 - lit)), 92, "#1b0d08", "#ffffff", 0), 0, 22); word(c, txt("₹500", 44, "#7a1010", "#ffffff", 0), 0, 104)
    for s in (-1, 1):
        for i in range(6):
            c.arc(300 * s, -115 + 46 * i, 11, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.restore()


def sky(c, a=(.04, .05, .14), b=(.16, .14, .34)):
    g = cairo.LinearGradient(0, 0, 0, 1080); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b); c.set_source(g); c.paint()


def fist_hold(c, t, z, a=.0):
    """The old man, seen close: the camera sits on his closed hand."""
    fig(c, BABA[0], 960, 1330, 2.6, t, 0)


def hud(c, t, name):
    """The only number nobody asked about."""
    a = T(42, "35")
    if t < a or t > T(80, "पैसे") or name in NOHUD:
        return
    day = 1
    for d, n, s in ((2, 44, "दूसरे"), (3, 44, "तीसरे"), (4, 49, None), (5, 55, None)):
        if t >= T(n, s):
            day = d
    if t < T(44):
        chip(c, "खाते में  ₹0", 215, 62, pop(t, a + .6), RED, 46, "#ffffff")
    else:
        chip(c, f"दिन {day}   •   खाते में ₹0", 300, 62, 1, RED, 46, "#ffffff")


NOHUD = {"i80", "f49", "f44", "g60", "g61", "g62", "h72", "g59", "f49b", "g57", "g68", "h74", "h73"}
CAKE_L = lambda c, t, x, y, k: (fig(c, CAKE, x, y, k, 0, 0, sway=0), light(c, GLOW, x, y - 190 * k, 1.6 * k, .55 + .12 * math.sin(t * 13)))


def window_boy(c, t, talk=None, k=.62, cake=True, x=672, pair=None):
    """The lit window of the house with the boy behind its bars."""
    c.save(); c.rectangle(574, 446, 200, 168); c.clip(); c.set_source_rgb(.98, .66, .26); c.paint(); light(c, GLOW, 672, 500, 1.5, .8)
    p_ = pair or SADC; k = .56 if pair is None else .66
    talk_fig(c, p_, talk, x - (34 if cake else 0), 455 + p_[0].get_height() / 2 * k, k, t, 1, open0=pair is not None)
    if cake:
        CAKE_L(c, t, 730, 616, .23)
    bars(c, 574, 446, 200, 168, 6); c.restore()
    c.rectangle(574, 446, 200, 168); c.set_source_rgb(.22, .11, .06); c.set_line_width(9); c.stroke()


def door_crowd(c, t, n=9, a=1.0):
    """The night queue at his door."""
    line_up(c, t, n, 1910 - 0, -84, 850, .92, True, 1, DUSKY)
    for i in range(4):
        pass


# ---------- 1. outside his own home
@shot(None)
def a1(c, t, u, d):                                             # five days ago: gold
    paper(c, t, ((.60, .30, .04), (.95, .66, .12)))
    def go():
        man(c, DIN, 960, 1240, 1.32, t, "happy", Q.cheer(t), col=SUN, tears=0, head=3 * math.sin(t * 4))
        c.save(); c.translate(960, 850); c.rotate(.03 * math.sin(t * 5)); fig(c, GARLAND, 0, 300, 1.45, 0, 0, sway=0); c.restore()
    c.save(); c.translate(960, 640); z = mix(1.0, 1.1, u / d); c.scale(z, z); c.translate(-960, -640); go(); c.restore()
    confetti(c, t, 110)
    v = int(mix(1, 25, ez(t, T(1, "25") - .5, T(1, "करोड़") + .2))) if t > T(1, "25") - .5 else 0
    if v:
        word(c, txt(f"₹{v} करोड़", 220, "#ffffff", "#7a1010", 20), 960, 190, pop(t, T(1, "25") - .5))
    else:
        chip(c, "5 दिन पहले", 960, 170, pop(t, .02), (.10, .07, .06), 110, "#ffe9b0")


@shot(2)
def a2(c, t, u, d):                                             # today: outside his own house
    def go():
        light(c, GLOW, 1050, 760, 4, .35); door_crowd(c, t, 7); window_boy(c, t)
    loc(c, "5:lane_n", mix(1080, 980, ez(u, 0, d)), 640, mix(1.5, 1.12, ez(u, 0, d)), go); dark(c, .12)
    q = ez(u, .1, .8)
    man(c, DIM, mix(-250, 330, q), 1260, 1.5, t, "fear", Q.rest(t), col=DUSKY, sweat=0, look=(.7, -.1))
    flash(c, u)


@shot(2, "मुँह")
def a2b(c, t, u, d):
    loc(c, "5:lane_n", 900, 560, mix(1.25, 1.4, u / d), lambda: man(c, DIM, 940, 1330, 1.75, t, "fear", Q.rest(t), col=DUSKY, sweat=0, look=(.75, 0)), 0, 7, .9)


@shot(3)
def a3(c, t, u, d):                                             # a birthday behind the bars
    loc(c, "5:lane_n", mix(690, 672, u / d), mix(560, 540, u / d), mix(2.6, 3.4, u / d), lambda: window_boy(c, t))
    chip(c, "जन्मदिन", 960, 170, pop(t, T(3, "जन्मदिन")), GOLD, 100, "#ffffff", -3)


@shot(3, "और दरवाज़े")
def a3b(c, t, u, d):                                            # and three hundred people at the door
    q = ez(u, .1, d - .2)
    loc(c, "5:lane_n", mix(1050, 960, q), mix(620, 590, q), mix(1.9, 1.02, q), lambda: (light(c, GLOW, 1050, 760, 5, .4), door_crowd(c, t, 11), line_up(c, t, 4, 860, -92, 905, 1.0, False, 3, DUSKY)))
    backs(c, t, 1230 - 60 * q, 1.0, 3)
    word(c, txt("300 लोग", 230, "#ffffff", "#7a1010", 20), 960, 200, pop(t, T(3, "300") - .05))


@shot(4)
def a4(c, t, u, d):                                             # they shout his name
    j = 9 * lv(t)
    c.save(); c.translate(j * math.sin(t * 50), 0)
    loc(c, "5:lane_n", 1050, 620, mix(1.55, 1.68, u / d), lambda: (light(c, GLOW, 1050, 600, 4, .5), line_up(c, t, 3, 1480, -110, 860, .98, True, 2, DUSKY, 9), line_up(c, t, 3, 640, 110, 860, .98, False, 0, DUSKY, 9)), 0, 0)
    backs(c, t, 1200, 1.05, 3, amp=16); c.restore()
    word(c, txt("बाहर आओ!", 170, "#ffffff", "#7a1010", 16), 960, 180, pop(t, T(4, "बाहर")) * (1 + .1 * lv(t)), -3)


@shot(5)
def a5(c, t, u, d):                                             # all of them want money
    loc(c, "5:lane_n", mix(1200, 1000, u / d), 700, 1.75, lambda: line_up(c, t, 11, 1900, -120, 900, 1.12, True, 1, DUSKY), 0, 2)


@shot(5, "जबकि")
def a5b(c, t, u, d):                                            # and he has not seen one rupee
    loc(c, "5:lane_n", 960, 560, 1.3, None, 0, 12, .5)
    z = T(5, "एक")
    def scr():
        word(c, txt("आपके खाते में", 48, "#9fc4e8", "#0a1020", 3), 0, -230)
        word(c, txt("₹25,00,00,000" if t < z else "₹0", 62 if t < z else 190, "#ffffff" if t < z else "#ff6a5c", "#0a1020", 5), 0, -60, pop(t, z) if t >= z else pop(u, .1)); word(c, txt("इनाम: अभी आना बाक़ी" if t >= z else "देखा जा रहा है" + "." * (1 + int(t * 4) % 3), 38, "#cfe3ff", "#0a1020", 3), 0, 110)
    bigphone(c, 960, 540, mix(1.08, 1.2, u / d), scr, -3 + math.sin(t))
    if t > z:
        flash(c, t - z, .5)


@shot(6)
def a6(c, t, u, d):                                             # down the queue, to one old man
    q = ez(u, 0, T(6, "बाबा") - T(6) + .1)
    def go():
        line_up(c, t, 9, 1900, -165, 960, 1.18, True, 2, DUSKY)
        tint(c, lambda: fig(c, BABA[1], 470, 965, 1.12, t, 2, True), (.05, .08, .26, .12)); light(c, GLOW, 470, 600, 2.4, .35 * q)
        line_up(c, t, 3, 300, -165, 960, 1.18, True, 4, DUSKY)
    loc(c, "5:lane_n", mix(1300, 520, q), 720, mix(1.55, 1.7, q), go, 0, 3)


@shot(6, "मुट्ठी")
def a6b(c, t, u, d):                                            # the closed hand
    q = ez(u, .2, d)
    loc(c, "5:lane_n", 960, 560, 1.3, None, 0, 9, .7)
    z = mix(1.0, 1.5, q)
    c.save(); c.translate(960, 560); c.scale(z, z); c.translate(-960, -560)
    tint(c, lambda: fig(c, BABA[1], 960, 1420, 2.5, t, 2), (.05, .08, .26, .10)); c.restore()
    chip(c, "मुट्ठी में क्या है?", 330, 250, pop(t, T(6, "चुप") - .3), RED, 84, "#ffffff", 3)


@shot(7)
def a7(c, t, u, d):                                             # a promise
    sky(c, (.03, .03, .09), (.14, .09, .20))
    q = ez(t, T(7, "छोटे") - .2, T(7, "छोटे") + .6)
    word(c, txt("₹25 करोड़", 200, "#ffe27a", "#7a1010", 19), mix(1390, 1440, q), mix(320, 330, q), pop(t, T(7, "25") - .05) * mix(1, .42, q))
    light(c, GLOW, 700, 800, mix(3, 9, u / d), .5 + .15 * math.sin(t * 3))
    fig(c, BABA[1], 640, 1780, mix(3.2, 3.7, u / d), t, 2)


@shot(8)
def a8(c, t, u, d):                                             # his only wish
    loc(c, "5:lane_n", 760, 560, mix(1.3, 1.5, u / d), lambda: (window_boy(c, t), ), 0, 7, .85)
    man(c, DIM, 1180, 1330, 1.75, t, "sad", Q.rest(t), col=DUSKY, flip=True, tears=2, look=(.7, -.1), lid=.15)
    dark(c, ez(u, d - .3, d))


@shot(9, None, -2.5)
def a9t(c, t, u, d):                                            # title
    paper(c, t, ((.05, .06, .18), (.14, .18, .42)))
    act(c, DIM, mix(300, 340, u / d), 1260, 1.28, t, DUSKY, **{**MOOD["fear"], "sweat": 0, **Q.rest(t), "legs": False})
    line_up(c, t, 6, 1900, -128, 1060, 1.05, True, 2, DUSKY)
    word(c, txt("₹25 करोड़ की सज़ा", 178, "#ffe27a", "#140a06", 18), 1150, 300, pop(u, .05)); word(c, txt("सच्ची घटना से प्रेरित", 70, "#ffffff", "#140a06", 9), 1150, 480, pop(u, .5))


# ---------- 2. six days before
@shot(9)
def b9(c, t, u, d):                                             # an auto comes down the road
    x = mix(-260, 860, ez(u, 0, 2.2)); v = 1 - ez(u, 1.5, 2.3)
    loc(c, "5:bazaar", mix(820, 960, u / d), 620, mix(1.05, 1.13, u / d), lambda: auto(c, x, 1000, 1.08, t, DIN, "warm", v=v))
    cap_card(c, "6 दिन पहले", u, 1.7, 960, 170, 96)
    chip(c, "दिनेश", 980, 205, pop(t, T(9, "दिनेश")) * (t > 0), BLUE, 90, "#ffffff", -3) if u > 1.2 else None


@shot(9, "जेब")
def b9b(c, t, u, d):
    loc(c, "5:bazaar", 960, 560, mix(1.06, 1.15, u / d), lambda: man(c, DIN, 640, 1210, 1.35, t, "worry", Q.rest_n(t), Q.give_f(t, .2), col=SUN, look=(.7, .3)), 0, 4)
    tag(c, "जेब में ₹450", 1400, 300, pop(t, T(9, "450"))); chip(c, "Loan ₹3,00,000", 1400, 520, pop(t, T(9, "3") - .02), RED, 88)


@shot(10)
def b10(c, t, u, d):                                            # his habit
    def go():
        auto(c, 1420, 960, .92, t)
        man(c, DIN, 620, 1210, 1.32, t, "calm", Q.rest_n(t), Q.hold_f(t, 940, 200, lambda q: (q.save(), q.translate(30, -40), q.rotate(-.1), fig(q, DIARY, 0, 60, .62, 0, 0, sway=0), q.restore())), col=SUN, look=(.7, .55), smile=.4)
        tint(c, lambda: fig(c, LAUGH2, 1130, 1010, 1.0, t * 1.5, 1, True), SUN)
    loc(c, "5:bazaar", 960, 560, mix(1.03, 1.1, u / d), go, 0, 3)


@shot(10, "हर रुपये")
def b10b(c, t, u, d):
    loc(c, "5:bazaar", 960, 560, 1.25, None, 0, 12, .75)
    a = T(10, "हर रुपये")
    page(c, 960, 560, mix(1.0, 1.1, u / d), (("सुबह की चाय", "₹10", a), ("छोटू की copy", "₹15", a + .55), ("Petrol", "₹200", a + 1.1), ("टायर में हवा", "₹5", a + 1.65), ("सवारी, station", "+₹60", a + 2.2)), t, -3 + math.sin(t * .8))


@shot(11)
def b11(c, t, u, d):                                            # and the man who laughs at it
    def go():
        man(c, DIN, 360, 1200, 1.24, t, "calm", Q.rest_n(t), Q.hold_f(t, 900, 250, lambda q: (q.save(), q.translate(20, -30), fig(q, DIARY, 0, 50, .5, 0, 0, sway=0), q.restore())), col=SUN, smile=-.1, look=(.6, .1))
        man(c, MUK, 1500, 1200, 1.36, t, "sly", Q.belly_n(MUK, t), Q.finger_f(t, lv(t)), say=11, col=SUN, flip=True, lean=3)
    loc(c, "5:bazaar", 960, 560, mix(1.03, 1.12, u / d), go, 0, 5)
    chip(c, "Mukesh", 1450, 170, pop(u, .1), BLUE, 76, "#ffffff", 2); word(c, txt("₹20 ?!", 170, "#ffffff", "#7a1010", 16), 900, 230, pop(t, T(11, "20")), -5)


@shot(12)
def b12(c, t, u, d):                                            # one small line that will matter
    loc(c, "5:bazaar", 960, 560, 1.25, None, 0, 12, .75)
    page(c, 960, 560, mix(1.05, 1.16, u / d), (("Petrol", "₹200", 0), ("टायर में हवा", "₹5", 0), ("सवारी, station", "+₹60", 0), ("एक सवारी", "₹20 बाक़ी", T(12, "20") - .1)), t, -2 + math.sin(t * .8))
    dark(c, .55 * ez(t, T(12, "भूल"), T(12, "भूल") + .5))


@shot(13)
def b13(c, t, u, d):                                            # work, far away
    loc(c, "5:kitchen", mix(900, 980, u / d), 560, mix(1.05, 1.13, u / d), lambda: man(c, DIN, 620, 1210, 1.32, t, "sad", Q.chest_n(DIN, t), Q.rest_f(t), col=EVE, tears=0, look=(.6, -.2)), 0, 4)
    def art():
        c.save(); c.translate(0, -40); plane_icon(c, (.10, .33, .62), 1.35); c.restore(); word(c, txt("Cook", 72, "#b01c1c", "#ffffff", 6), 0, 90, pop(t, T(13, "Cook")))
    think(c, 1380, 340, 1.05 * pop(t, T(13, "परदेस")), art, 850, 330)


@shot(13, "घर,")
def b13b(c, t, u, d):                                           # what he leaves behind
    def go():
        act(c, SUM, 720, 1030, .60, t, EVE, (.5, .1), (8, -6), smile=.2, **Q.rest(t)); fig(c, POT[0], 1080, 1035, .92, t, 1)
        man(c, DIN, mix(1500, 1560, u / d), 1040, .62, t, "sad", Q.rest(t), col=EVE, legs=True, flip=True, tears=0)
    loc(c, "5:kitchen", 1080, 640, mix(1.25, 1.12, u / d), go, 0, 0)


@shot(14)
def b14(c, t, u, d):                                            # a promise is asked
    loc(c, "5:kitchen", 960, 560, mix(1.05, 1.14, u / d), lambda: (man(c, DIN, 1500, 1210, 1.25, t, "warm", Q.rest(t), col=EVE, flip=True, look=(.6, .4)), talk_fig(c, POT, 14, 640, 1060, 1.75, t, 1)), 0, 3)
    chip(c, "छोटू", 330, 230, pop(u, .1), BLUE, 88, "#ffffff", -4)
    k = pop(t, T(14, "जन्मदिन"))
    if k > .05:
        c.save(); c.translate(1010, 470); c.scale(k, k); fig(c, CAKE, 0, 0, .95, 0, 0, sway=0); light(c, GLOW, 0, -170, 1.6, .5); c.restore()


@shot(15)
def b15(c, t, u, d):                                            # and given
    loc(c, "5:kitchen", 960, 540, mix(1.08, 1.18, u / d), lambda: man(c, DIN, 940, 1310, 1.65, t, "happy", Q.chest_n(DIN, t), Q.rest_f(t), say=15, col=EVE, flip=True, look=(.5, .3)), 0, 6)
    stamp(c, "पक्का वादा!", 480, 260, t - T(15, "चाहे"), -8, GREEN, 120)


def kiosk(c, x, y, k, t, inside=None):
    """The ticket stand, with a man behind the counter."""
    c.save(); c.translate(x, y); c.scale(k, k); shadow(c, 0, -4, 520, .4)
    if inside:
        c.save(); c.rectangle(-215, -470, 430, 330); c.clip(); inside(); c.restore()
    fig(c, KIOSK, 0, 0, 1, 0, 0, sway=0); c.restore()


@shot(16)
def b16(c, t, u, d):                                            # fifty rupees short
    def go():
        kiosk(c, 1330, 985, 1.28, t, lambda: fig(c, QUEUE[4], 0, 90, 1.05, t, 1, True))
        man(c, DIN, 560, 1020, .68, t, "worry", Q.rest_n(t), Q.give_f(t, .2), col=SUN, legs=True, look=(.6, 0)); fig(c, POT[0], 830, 1025, .92, t, 1)
    loc(c, "5:bazaar", mix(930, 990, u / d), 600, mix(1.03, 1.12, u / d), go)
    tag(c, "Ticket ₹500", 1330, 160, pop(t, T(16, "500"))); chip(c, "जेब में ₹450", 235, 330, pop(t, T(16, "450")), RED, 84, "#ffffff", -3)


@shot(17)
def b17(c, t, u, d):
    h = 26 * abs(math.sin(t * 5)) * lv(t)
    loc(c, "5:bazaar", 960, 560, mix(1.08, 1.2, u / d), lambda: talk_fig(c, POT, 17, 960, 1120 - h, 2.15, t, 1), 0, 7)


@shot(18)
def b18(c, t, u, d):                                            # the pot breaks
    b = T(18, "टूटी")
    j = 12 * math.exp(-7 * max(0, t - b)) * (t >= b)
    c.save(); c.translate(j * math.sin(t * 80), j * math.cos(t * 70))
    loc(c, "5:bazaar", 960, 760, mix(1.4, 1.55, u / d), None, 0, 8, .8)
    if t < b:
        q = ez(t, b - .42, b) ** 2
        fig(c, GULLAK, 960, mix(560, 900, q), 1.9, 0, 0, rot=10 * q + 3 * math.sin(t * 5), sway=0)
    else:
        fig(c, BROKEN, 960, 920, 2.0, 0, 0, sway=0); money(c, (960, 760), (960 + 700, 1200), t - b, 10, arc=500, r=30); money(c, (960, 760), (260, 1200), t - b, 10, arc=460, r=30)
    c.restore()
    if t > b:
        flash(c, t - b, .5)


@shot(18, "और 50")
def b18b(c, t, u, d):                                           # and a ticket is bought
    paper(c, t, ((.20, .10, .05), (.46, .24, .08)))
    q = ez(t, T(18, "बदल") - .2, T(18, "बदल") + .4)
    word(c, txt("₹450 + ₹50", 170, "#ffffff", "#140a06", 16), 960, 250, pop(u, .05))
    ticket_(c, 960, 650, mix(1.2, 1.5, u / d) * pop(t, T(18, "रुपये")), "482917", -4 + 2 * math.sin(t * 1.4), .35 + .5 * q)


for a_ in (("celebration-fireworks", 1, None, 0, .5, 0, 3), ("money-register", 1, "25", 0, .9), ("shimmer-long-bright", 1, None, .2, .5), ("cinematic-slam-big", 2, None, 0, .9), ("heartbeat", 2, "मुँह", 0, .8, 0, 2.4), ("bell_01", 3, "जन्मदिन", 0, .3), ("cinematic-drum-big", 3, "300", 0, 1.0),
           ("Good Thunk 1", 4, None, .1, .9), ("Good Thunk 1", 4, None, .4, .9), ("Good Thunk 1", 4, "बाहर", 0, .9), ("Good Thunk 1", 4, "बाहर", .3, .9), ("data-countup-medium", 5, "जबकि", .1, .4), ("digital-power-down", 5, "एक", 0, .9), ("bass-sub-drop-medium", 5, "एक", .1, .8),
           ("whoosh-slow-medium", 6, None, 0, .5), ("bass-sub-drop-long", 6, "मुट्ठी", 0, .8), ("riser-2s-soft", 7, None, .1, .7), ("shimmer-long-soft", 7, "छोटे", 0, .7), ("heartbeat", 8, None, 0, .6, 0, 3.2), ("cinematic-drum-big", 9, None, -2.45, 1.0), ("shimmer-long-bright", 9, None, -2.0, .6),
           ("sfx100v2_loop_highway", 9, None, 0, .4, 0, 2.4), ("money-coin-drop", 9, "450", 0, .7), ("impact-heavy-hard", 9, "3", 0, .6), ("props-page-turn", 10, "हर रुपये", 0, .7), ("Pen Writing 1", 10, "हर रुपये", .2, .8, 0, 1.4), ("Pen Writing 3", 10, "एक छोटी", 0, .7, 0, 1.2), ("spring_03", 11, "20", 0, .7),
           ("Pen Writing 1", 12, "20", -.1, .9, 0, .8), ("bookClose", 12, "भूल", 0, .8), ("whoosh-slow-medium", 13, "परदेस", 0, .5), ("shimmer-medium-soft", 14, "जन्मदिन", 0, .6), ("sting-warm-short", 15, None, 0, .5), ("impact-heavy-hard", 15, "चाहे", 0, .6), ("props-shop-bell", 16, "lottery", 0, .6), ("notification-failure-knock", 16, "450", 0, .7),
           ("handleSmallLeather", 17, None, 0, .4), ("metal_falling_01", 18, "टूटी", 0, .5), ("Ceramic Bowl 1", 18, "टूटी", -.02, 1.0), ("money-coins-pour", 18, "टूटी", .05, .9, 0, 1.6), ("shimmer-medium-sparkle", 18, "रुपये", 0, .8), ("riser-2s-soft", 18, "सब", -.6, .5)):
    fx(*a_)
