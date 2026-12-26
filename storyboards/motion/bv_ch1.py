# Helpers of the beaver story, then chapters 1 and 2: the box from the sky, and the neighbour who cuts trees. Runs inside beaver_full.py.
from beaver_cast import *                                      # noqa

HAR = AC.Actor(str(VB / "harry.png"), HARRY)
SEED[id(HAR)] = 8
SRC.update({n: SRC.get(n, 0) for n in ()})
CW_, CH_ = CRATE.get_width() / 2, CRATE.get_height() / 2       # the closed box; its rope loop is the top 43 of 224
AIR, SNOWY, LAMPY, DUSK_ = (.75, .88, 1, .06), (.55, .62, .78, .16), (.45, .24, .04, .16), (.62, .30, .10, .16)
NOTEXT = "#140a06"


def eyes(c, x, y, r, t, look=(0, 0), lid=0.0, old=False, gap=2.3):
    """Two eyes in the dark."""
    b = blink((t + .7) % 3.1, 1.1, 1.36)
    for s in (-1, 1):
        X = x + s * r * gap / 2
        c.save(); c.translate(X, y); c.scale(1, max(.06, 1 - max(b, lid) * .96)); c.arc(0, 0, r, 0, 7); c.set_source_rgb(1, 1, .96); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(r * .16); c.stroke()
        c.arc(look[0] * r * .42, look[1] * r * .42, r * .52, 0, 7); c.set_source_rgb(.07, .04, .03); c.fill(); c.arc(look[0] * r * .42 + r * .18, look[1] * r * .42 - r * .2, r * .16, 0, 7); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
        if old:
            c.save(); c.translate(X, y - r * 1.05); c.rotate(s * .22); c.scale(1, .42); c.arc(0, 0, r * .95, math.pi * .96, math.pi * 2.04); c.restore(); c.set_source_rgb(.93, .92, .88); c.set_line_width(r * .42); c.set_line_cap(RND); c.stroke()


def box_(c, t, look=None, old=False, lid=0.0):
    """The closed box, the top of its rope at the origin; look: somebody looks out of its window."""
    c.save(); c.translate(-CW_ / 2, 0); P.put(c, CRATE, .5); c.restore()
    if look is not None:
        rr(c, -84, 76, 168, 58, 26); c.set_source_rgb(.10, .06, .04); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        c.save(); rr(c, -82, 78, 164, 54, 25); c.clip(); eyes(c, 0, 106, 21, t, look, lid, old); c.restore()


def drop_(c, x, y, k, t, seed=0.0, op=1.0, look=None, old=False, sw=6.0, art=None):
    """A parachute with a box under it; x, y: the top of the cloth."""
    c.save(); c.translate(x, y); c.rotate(math.radians(sw * math.sin(t * 1.6 + seed))); c.scale(k, k)
    w = CHUTE.get_width() / 2
    c.save(); c.scale(max(.05, op), .75 + .25 * op); c.translate(-w * .494, 0); P.put(c, CHUTE, .5); c.restore()
    c.translate(0, 446 * (.75 + .25 * op)); c.rotate(math.radians(-sw * .6 * math.sin(t * 1.6 + seed + .5))); c.scale(.62, .62)
    if art is None:
        box_(c, t, look, old)
    else:
        c.translate(-art.get_width() / 4, 0); P.put(c, art, .5)
    c.restore()


def plane_(c, x, y, k, t, rot=0.0, flip=False):
    """The small plane, its middle at x, y, with turning propellers."""
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(-k if flip else k, k); w, h = PLANE.get_width() / 2, PLANE.get_height() / 2; c.translate(-w / 2, -h / 2); P.put(c, PLANE, .5)
    for px, py, r in ((632, 180, 78),):
        c.save(); c.translate(px, py); c.scale(.17, 1); c.arc(0, 0, r, 0, 7); c.set_source_rgba(.85, .88, .92, .45); c.fill()
        for i in range(3):
            q = math.sin(t * 61 + i * 2.1); c.move_to(-r * .5, -r * q); c.line_to(r * .5, -r * q); c.set_source_rgba(.12, .12, .14, .55); c.set_line_width(9); c.stroke()
        c.restore()
    c.restore()


DOOR = (274, 160)                                              # the door inside the drawing of the plane


def puffs(c, t, xs, v=300, a=.9, k=3.0):
    """Clouds that pass by."""
    for i, (x, y, s) in enumerate(xs):
        X = (x - t * v * s) % 2700 - 400
        for dx, dy, q in ((0, 0, 1), (90, 16, .8), (-95, 20, .74), (40, -34, .7), (-40, -26, .62)):
            c.save(); c.translate(X + dx * s * k / 2, y + dy * s * k / 2); c.scale(k * s * q, k * s * q * .62); c.translate(-100, -100); P.put(c, PUFF, 1, a); c.restore()


def lowbox(c, x, y, k, who=None, up=1.0, wk=1.0, dx=0, flip=False, t=0.0):
    """The box with an open top, standing at x, y; who looks over its edge, up: how far he has come out."""
    c.save(); c.translate(x, y); c.scale(k, k); T0 = -CH_ + 43
    c.move_to(-CW_ / 2 + 12, T0 + 4); c.line_to(-CW_ / 2 + 34, T0 - 26); c.line_to(CW_ / 2 - 34, T0 - 26); c.line_to(CW_ / 2 - 12, T0 + 4); c.close_path(); c.set_source_rgb(.13, .08, .05); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if who is not None and up > .01:
        c.save(); c.rectangle(-900, T0 - 900, 1800, 908); c.clip(); h = who.get_height() / 2 * wk; fig(c, who, dx, T0 + 8 + h * (1 - up), wk, t, 0, flip, sway=.6); c.restore()
    c.save(); c.rectangle(-CW_, T0, CW_ * 2, CH_ + 60); c.clip(); c.translate(-CW_ / 2, -CH_); P.put(c, CRATE, .5); c.restore(); c.restore()


def gallop(c, pair, x, y, k, t, seed=0, flip=False, v=5.2):
    """Two running pictures one after the other."""
    q = (t * v + seed) % 1; s = pair[0] if q < .5 else pair[1]
    fig(c, s, x, y - 26 * k * abs(math.sin(q * 2 * math.pi)), k, 0, 0, flip, rot=(-4 if q < .5 else 5) * (-1 if flip else 1), sway=0)


def waddle(c, pair, x, y, k, t, flip=False, v=2.6, go=True):
    q = (t * v) % 1; s = pair[0] if q < .5 or not go else pair[1]
    fig(c, s, x, y - (5 * k * abs(math.sin(q * 2 * math.pi)) if go else 0), k, t if not go else 0, 0, flip, rot=1.6 * math.sin(q * 2 * math.pi) if go else 0, sway=0 if go else 1)


def tea(c, t, u, d, f, z=(1.03, 1.10), cx=960, cy=560, blur=0, k=1.0):
    loc(c, "5:teashop", cx, cy, mix(z[0], z[1], u / d), f, 0, blur, k)


def glass(c, x, y, k, t=0.0, rot=0):
    thing(c, TEA_, x, y, k, rot); steam(c, x, y - 60 * k, t, 3, .5 * k, .25)


# ---------- 1. a box falls from the sky
@shot(1)
def a1(c, t, u, d):                                             # a plane high over the mountains, a door opens
    a = T(1, "दरवाज़ा") - .3
    z = mix(1.02, 1.0, min(1, u))
    q = ez(t, a, a + 1.3)
    loc(c, "beaver:high", mix(900, 1010, u / d), 540, mix(1.04, 1.12, u / d))
    puffs(c, t, ((300, 860, 1.2), (1500, 930, 1.5), (2300, 800, 1.0)), 420)
    k = mix(1.15, 2.5, q); x = mix(960, 960 + (378 - DOOR[0]) * 2.0, q)
    plane_(c, x + 14 * math.sin(t * 1.3), mix(500, 560, q) + 9 * math.sin(t * 2.1), k, t, 1.0 * math.sin(t * 1.1))
    puffs(c, t + 3, ((900, 170, .5), (2100, 260, .7)), 700, .8)
    tt(c, "1948", 210, 960, 170, pop(t, T(1) + .02) * (1 - ez(t, a, a + .3)), -2, "#ffe27a", NOTEXT)


@shot(1, "और", -.1)
def a1b(c, t, u, d):                                            # and a wooden box is pushed out
    a = T(1, "डिब्बा...") - .15
    v = max(0, t - a); f = min(1, v / 2.6); e = ez(v, 0, .9)
    loc(c, "beaver:high", 960, mix(470, 640, f), 1.12)
    puffs(c, t, ((300, 940 - 700 * f, 1.3), (1500, 1040 - 900 * f, 1.6), (2300, 1300 - 900 * f, 1.4)), 380)
    c.save(); c.translate(0, -1000 * v * v * .42); plane_(c, 960 + 104 * 2.3 + 60 * v, 560 + 6 * math.sin(t * 3), 2.3, t, 1); c.restore()
    s = ez(t, a - .5, a)
    if s > 0:
        for i in range(12):
            if v > .15:                                         # the air rushes past
                X = 560 + 74 * i; c.move_to(X, 1180 - (i * 311 + t * 2900) % 1400); c.rel_line_to(0, 150); c.set_source_rgba(1, 1, 1, .5 * min(1, v)); c.set_line_width(6); c.set_line_cap(RND); c.stroke()
        k = mix(.26, .62, s) + .84 * e                          # out of the door, towards us
        c.save(); c.translate(mix(966, 940, s) + 20 * e, mix(650, 560, e) + 14 * math.sin(t * 5) * e); c.rotate(2.1 * v + .10 * s * math.sin(t * 3)); c.scale(k, k); c.translate(0, -CH_ / 2); box_(c, t); c.restore()


@shot(2)
def a2(c, t, u, d):                                             # the cloth opens with a jerk
    a = T(2, "खुलता") - .1
    op = over(min(1, max(0, (t - a) / .35))) if t > a else 0
    loc(c, "beaver:high", 980, mix(440, 640, u / d), 1.14, None, .4 * math.sin(t))
    puffs(c, t, ((500, 980 - 90 * u, 1.3), (1700, 900 - 90 * u, 1.1)), 90)
    y = 130 - 60 * math.exp(-3 * max(0, t - a)) * math.sin(9 * max(0, t - a)) if t > a else mix(-60, 130, u / max(.1, a - T(2)))
    if t < a:
        c.save(); c.translate(960, y + 250); c.rotate(.25 * math.sin(t * 9)); c.scale(1.25, 1.25); thing(c, CHUTE, 0, -170, .5 + .1 * math.sin(t * 30), 0, ky=1.7); c.scale(.62, .62); c.translate(0, 0); box_(c, t); c.restore()
    else:
        drop_(c, 960, y, 1.42, t, 0, max(.12, op))
        if t - a < .5:
            flash(c, t - a, .5, .12)


@shot(2, "और", -.1)
def a2b(c, t, u, d):                                            # and somebody looks out
    a = T(2, "दो") - .15
    loc(c, "beaver:high", 960, 640, 1.5, None, 0, 5)
    puffs(c, t, ((300, 1010, 1.6), (1900, 960, 1.3)), 70)
    k = mix(2.2, 3.2, ez(u, 0, d))
    c.save(); c.translate(960, 150); c.rotate(math.radians(3.4 * math.sin(t * 1.6))); c.scale(k, k)
    c.set_source_rgb(.92, .88, .80); c.set_line_width(3)
    for i in range(7):
        c.move_to(0, 4); c.line_to(-150 + 50 * i, -300); c.stroke()
    L = (math.sin(t * 1.9) * .9, .1) if t > a + .5 else (0, 0)
    box_(c, t, None if t < a - .1 else L, False, 1 - ez(t, a, a + .35)); c.restore()
    if t > a:
        tt(c, "ये कौन है?", 130, 330, 150, pop(t, T(2, "झाँकती") - .1), -4, "#ffffff", "#7a1010")


@shot(3)
def a3(c, t, u, d):                                             # not goods: two living animals
    a = T(3, "दो") - .1
    paper(c, t, ((.10, .14, .22), (.24, .34, .46)))
    q = ez(t, a, a + .5)
    c.save(); c.translate(960, 110 + 8 * math.sin(t * 2)); k = 2.25 + .10 * u; c.scale(k, k); box_(c, t)
    if q > 0:                                                   # the front becomes glass
        c.rectangle(-CW_ / 2 + 18, 52, CW_ - 36, 152); c.set_source_rgba(.09, .05, .03, .96 * q); c.fill()
        c.save(); c.rectangle(-CW_ / 2 + 18, 52, CW_ - 36, 152); c.clip()
        eyes(c, -64, 122, 19, t, (.6 * math.sin(t * 2), .1), 1 - ez(t, a + .1, a + .4)); eyes(c, 70, 138, 19, t + 1.3, (-.5, .3 * math.sin(t * 3)), 1 - ez(t, a + .35, a + .7), True); c.restore()
    c.restore()
    if t < a:
        s = pop(t, T(3, "सामान")); tt(c, "सामान", 160, 960, 810, s, 0, "#ffffff", NOTEXT); strike(c, 720, 1200, 818, ez(t, T(3, "नहीं") - .1, T(3, "नहीं") + .2))
    else:
        tt(c, "दो ज़िंदा जानवर!", 160, 960, 830, pop(t, a + .1), -2, "#ffe27a", "#7a1010")


@shot(4)
def a4(c, t, u, d):                                             # seventy-six of them
    q = ez(u, .05, T(4, "जानवर...") - T(4) + .4)
    loc(c, "beaver:high", 960, mix(420, 560, u / d), 1.13)
    N = 26
    for i in range(N):
        if i / N < q + .05:
            s = .22 + .30 * ((i * 7) % 10) / 10; x = 90 + (i * 397) % 1760; y0 = -340 + (i * 211) % 620
            drop_(c, x, y0 + 70 * u * (1 + s), s, t, i, 1, (math.sin(t + i), .2), i % 5 == 0, 7)
    puffs(c, t, ((700, 1010, 1.6), (2000, 980, 1.8)), 80)
    tt(c, str(max(2, int(round(76 * q)))), 420, 960, 470, 1 + .05 * math.sin(t * 6), -2, "#ffffff", "#7a1010")
    tt(c, "जानवर, आसमान से!", 120, 960, 800, pop(t, T(4, "आसमान")), 0, "#ffe27a", NOTEXT)


@shot(5)
def a5(c, t, u, d):                                             # the oldest one climbs in by himself
    a, b = T(5, "वो") - .1, T(5, "ख़ुद") - .1
    e = T(5, "बैठने") + .1
    def go():
        fig(c, OPENED, 1220, 960, 1.25, 0, 0, sway=0)
        if t < e:
            x = mix(380, 1190, ez(t, T(5) - .3, e - .1)); waddle(c, (JW1, JW2), x, 962, 1.55, t)
        else:
            fig(c, JCURL, 1225, 955, 1.42 * (1 + .10 * max(0, 1 - (t - e) * 4)), t, 0)
    loc(c, "beaver:airfield", mix(900, 1130, ez(t, a, e + .4)), mix(560, 690, ez(t, b, e + .5)), mix(1.05, 1.62, ez(t, b, e + .6)), go)
    chip(c, "सबसे बूढ़ा", 480, 180, pop(t, T(5, "बूढ़ा")) * (1 - ez(t, b, b + .2)), BLUE, 100, "#ffffff", -3)
    tt(c, "ख़ुद ही?!", 190, 520, 230, pop(t, e + .1), -5, "#ffffff", "#7a1010")
    dark(c, ez(t, VO.span[5][1] + .35, VO.span[5][1] + .8))


@shot(5, None, VO.span[5][1] + .8 - VO.span[5][0])
def a5t(c, t, u, d):                                            # title
    loc(c, "beaver:high", 960, mix(500, 560, u / d), 1.08, None, 0, 3)
    puffs(c, t, ((400, 940, 1.6), (1700, 1000, 1.7)), 60)
    drop_(c, 1480, 60 + 24 * u, 1.55, t, 1, 1, (-.8, .1), True, 5)
    tt(c, "आसमान से", 200, 640, 300, pop(u, .05), -3, "#ffffff", NOTEXT); tt(c, "मुसाफ़िर!", 260, 640, 540, pop(u, .25), -3, "#ffe27a", "#7a1010"); tt(c, "सच्ची घटना से प्रेरित", 70, 640, 740, pop(u, .7), 0, "#ffffff", NOTEXT)


def stall(c, t, u, d, sm, gm, sa, ga, say_s=None, say_g=None, z=(1.03, 1.10), **q):
    """Golu on the left, Seth on the right, two glasses between them."""
    def go():
        man(c, GOLU, 430, 1235, 1.30, t, gm, *ga, say=say_g, col=SUN, look=(.7, 0))
        man(c, SETH, 1500, 1235, 1.32, t, sm, *sa, say=say_s, col=SUN, flip=True, look=(.7, 0), **q)
    tea(c, t, u, d, go, z)


@shot(6)
def b6(c, t, u, d):
    a = T(6, "जानवर...")
    stall(c, t, u, d, "doubt" if t < a else "stun", "warm", (Q.belly_n(SETH, t), Q.give_f(t, lv(t))), (Q.rest(t),), 6)
    tt(c, "झूठ!", 250, 960, 230, pop(t, T(6) + .02) * (1 - ez(t, a - .2, a)), -5, "#ffffff", "#7a1010")
    k = pop(t, a)
    if k > .03:
        think(c, 930, 300, 1.35 * k, lambda: (c.save(), c.scale(.5, .5), drop_(c, 0, -300, 1.02, t, 0, 1, (0, 0), False, 8), c.restore()), 1330, 330)


@shot(7)
def b7(c, t, u, d):
    def sheet_(q):
        q.save(); q.rotate(.06); box(q, -92, -230, 184, 240, 6, (.97, .95, .88), INK, 5); box(q, -92, -230, 184, 50, 6, (.20, .40, .28), INK, 4, 0)
        for i in range(5):
            q.rectangle(-70, -160 + 30 * i, 140 - 40 * (i % 2), 9); q.set_source_rgb(.6, .56, .5); q.fill()
        q.restore()
    stall(c, t, u, d, "doubt", "happy", (Q.belly_n(SETH, t), Q.rest_f(t)), (Q.rest_n(t), Q.hold_f(t, 1010, 190, sheet_)), None, 7)
    chip(c, "छपी हुई report", 960, 200, pop(t, T(7, "report")), GREEN, 100, "#ffffff", -2)


@shot(8)
def b8(c, t, u, d):
    a = T(8, "चाय") - .1
    stall(c, t, u, d, "sly", "warm", (Q.belly_n(SETH, t), Q.finger_f(t, lv(t))), (Q.rest(t),), 8)
    k = pop(t, a)
    if k > .03:
        glass(c, 960, 470, 1.9 * k, t, 3 * math.sin(t * 3))
    chip(c, "शर्त लगी!", 960, 190, pop(t, a + .2), RED, 120, "#ffffff", -3)


@shot(9)
def b9(c, t, u, d):
    a = T(9, "रोए...") - .1
    tea(c, t, u, d, lambda: man(c, GOLU, 900, 1290, 1.72, t, "sly", Q.rest_n(t), Q.give_f(t, lv(t)), say=9, col=SUN), (1.10, 1.24), 960, 560, 6)
    tt(c, "रोना आएगा?", 150, 1430, 260, pop(t, a), 4, "#ffffff", "#1a2c4a")


# ---------- 2. the neighbour who cuts trees
@shot(10)
def c10(c, t, u, d):
    a = T(10, "बीवर।") - .1
    def go():
        fig(c, YSIT, 1130, 985, mix(2.2, 2.45, u / d) * (1 + .07 * max(0, 1 - abs(t - a) * 4)), t, 1, True)
    loc(c, "beaver:valley2" if t < T(10, "और") - .1 else "beaver:creek", 960, 570, mix(1.03, 1.14, u / d), None if t < T(10, "और") - .1 else go)
    cap_card(c, "America, 1948", u, 3.0, 960, 170, 100)
    tt(c, "बीवर", 300, 470, 330, pop(t, a), -4, "#ffe27a", "#7a1010")


@shot(11)
def c11(c, t, u, d):                                            # a metre long, teeth like a saw
    a, b = T(11, "और") - .15, T(11, "गिरा") - .1
    if t < a:
        def go():
            waddle(c, (YR2, YBRANCH), 960, 850, 2.4, t, False, 2.2, False)
            q = ez(t, T(11, "एक") - .4, T(11, "एक") + .5); x0, x1 = 560, 1370
            c.rectangle(x0, 880, (x1 - x0) * q, 34); c.set_source_rgb(.98, .86, .30); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
            for i in range(11):
                X = x0 + (x1 - x0) * i / 10
                if X <= x0 + (x1 - x0) * q + 1:
                    c.move_to(X, 880); c.line_to(X, 880 + (22 if i % 5 == 0 else 13)); c.stroke()
        loc(c, "beaver:creek", 960, 640, mix(1.06, 1.14, u), go)
        tt(c, "1 मीटर", 170, 960, 250, pop(t, T(11, "एक")), -2, "#ffffff", NOTEXT)
    else:
        w = t - a
        fall = max(0, t - b); rot = min(86, 74 * fall ** 2.2)
        def go():
            K = 1.62; hh = ASPEN.get_height() / 2 * K; cut_ = -190
            c.save(); c.translate(1130, 966)
            c.save(); c.translate(0, cut_); c.rotate(math.radians(rot)); c.translate(0, -cut_)
            for X, Y, r_ in ((-120, -1430, 150), (110, -1460, 160), (0, -1600, 180), (-150, -1650, 130), (150, -1680, 140), (10, -1800, 150)):
                c.arc(X, Y, r_, 0, 7); c.set_source_rgb(.30, .55, .22); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
            c.save(); c.rectangle(-300, -hh * 1.60, 600, hh * .62); c.clip(); fig(c, ASPEN, 0, -hh * .60, K, 0, 0, sway=0); c.restore()
            c.save(); c.rectangle(-300, -hh - 5, 600, hh + 5 + cut_); c.clip(); fig(c, ASPEN, 0, 0, K, 0, 0, sway=0); c.restore(); c.restore()
            c.save(); c.rectangle(-300, cut_, 600, -cut_ + 60); c.clip(); fig(c, ASPEN, 0, 0, K, 0, 0, sway=0); c.restore(); c.restore()
            q = (t * 5.5) % 1
            if t < b:
                fig(c, YBITE if q < .5 else YBITE2, 905, 966, 2.0, 0, 0, sway=0, rot=2 * math.sin(t * 34))
                for i in range(8):                              # chips fly
                    v = (t * 2.2 + i / 8) % 1; c.save(); c.translate(1060 - 260 * v * (.4 + (i % 3) * .3), 800 - 190 * v + 420 * v * v); c.rotate(v * 9 + i); box(c, -13, -6, 26, 12, 3, (.95, .78, .48), INK, 3, 0); c.restore()
            else:
                fig(c, YWOW, 800, 966, 2.0, t, 0)
        loc(c, "beaver:creek", mix(1000, 1060, w / 3), mix(640, 590, w / 3), mix(1.25, 1.10, ez(t, b - .2, b + .6)), go, .5 * math.sin(t * 40) * max(0, 1 - abs(t - b - .9) * 3))
        tt(c, "धड़ाम!", 210, 1430, 300, pop(t, b + .75), 6, "#ffffff", "#7a1010")


@shot(12)
def c12(c, t, u, d):                                            # a dam, a pond, a house
    a, b = T(12, "बाँध") - .5, T(12, "अपना") - .2
    def go():
        q = ez(t, a, a + 1.6)
        c.save(); c.rectangle(330, 0, 1250 * q, 1080); c.clip(); c.rectangle(330, 800, 1250, 150); g = cairo.LinearGradient(0, 780, 0, 960); g.add_color_stop_rgba(0, .20, .52, .74, .95); g.add_color_stop_rgba(1, .10, .32, .52, .95); c.set_source(g); c.restore()
        c.save(); c.rectangle(330, 0, 1250 * q + 2, 1080); c.clip(); fig(c, DAM, 960, 1000, 1.55, 0, 0, sway=0); c.restore()
        k = pop(t, b)
        if k > .03:
            fig(c, LODGE, 960, 822, 1.05 * k, 0, 0, sway=0)
        x = mix(-100, 760, ez(u, 0, 2.6)); waddle(c, (YBRANCH, YBRANCH), x, 1040, 1.5, t, v=3)
    loc(c, "beaver:valley2", 960, 610, mix(1.04, 1.15, u / d), go)
    chip(c, "बाँध", 420, 250, pop(t, T(12, "बाँध")), BLUE, 120, "#ffffff", -3); chip(c, "अपना घर", 1450, 250, pop(t, b + .1), GREEN, 110, "#ffffff", 3)


def cabin_(c, x, y, k, i=0):
    """A small wooden house of a settler."""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.scale(k, k); box(c, -130, -150, 260, 150, 4, ((.80, .52, .34), (.86, .74, .50), (.70, .44, .36))[i % 3], INK, 7)
    for j in range(4):
        c.move_to(-126, -120 + 30 * j); c.line_to(126, -120 + 30 * j); c.set_source_rgba(.2, .1, .05, .35); c.set_line_width(3); c.stroke()
    c.move_to(-165, -146); c.line_to(0, -262); c.line_to(165, -146); c.close_path(); c.set_source_rgb(.42, .22, .17); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    box(c, -24, -92, 48, 92, 4, (.36, .22, .14), INK, 5, 0); box(c, 54, -104, 46, 44, 3, (.98, .86, .5), INK, 5, 0); c.rectangle(70, -290, 34, 80); c.set_source_rgb(.5, .3, .25); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.restore()


@shot(13)
def c13(c, t, u, d):                                            # people came too
    a = T(13, "घर") - .5
    def go():
        for i, (x, y, k) in enumerate(((420, 800, 1.0), (1530, 790, .95), (760, 860, 1.25), (1240, 880, 1.3))):
            cabin_(c, x, y, k * pop(t, a + .28 * i), i)
        fig(c, YWOW, 990, 1010, 1.25, t, 0)
    loc(c, "beaver:valley2", 960, 620, mix(1.04, 1.12, u / d), go)


@shot(13, "और", -.1)
def c13b(c, t, u, d):                                           # and the orchard went
    a = T(13, "और") - .1
    def go():
        for i, x in enumerate((330, 700, 1080)):
            f = max(0, t - a - .35 * i - .2); r = min(84, 260 * f * f)
            c.save(); c.translate(x, 900 + 14 * i); c.rotate(math.radians(r * (1 if i != 1 else -1))); fig(c, APPLE, 0, 0, .74, t if f == 0 else 0, i); c.restore(); fig(c, STUMP, x, 912 + 14 * i, .42, 0, 0, sway=0) if f > 0 else None
        for i in range(3):
            gallop(c, (YR1, YR2), -200 + 760 * (t - a) + 330 * i, 1010 + 16 * i, 1.0, t, i * .3)
    loc(c, "beaver:farm", mix(980, 900, u / d), 600, mix(1.03, 1.10, u / d), go)
    tt(c, "बग़ीचा साफ़!", 190, 960, 210, pop(t, T(13, "साफ़")), -3, "#ffffff", "#7a1010")


@shot(14)
def c14(c, t, u, d):                                            # the farmer has had enough
    a = T(14, "या तो") - .1
    def go():
        fig(c, FALLEN, 430, 990, .62, 0, 0, sway=0); fig(c, STUMP, 160, 985, .55, 0, 0, sway=0)
        talk_fig(c, FARM, 14, 1290, 1050, 1.95, t, 1, open0=False)
    loc(c, "beaver:farm", mix(1000, 1080, u / d), 590, mix(1.06, 1.22, u / d), go, .5 * lv(t) * math.sin(t * 33))
    tt(c, "एक ही रात में!", 150, 560, 210, pop(t, T(14, "एक")) * (1 - ez(t, a - .1, a + .1)), -4, "#ffffff", "#7a1010")
    chip(c, "ये", 250, 250, pop(t, T(14, "ये")), GREEN, 130); tt(c, "या", 120, 500, 250, pop(t, T(14, "या मैं!") - .1), 0, "#ffffff", NOTEXT); chip(c, "मैं!", 740, 250, pop(t, T(14, "मैं!")), RED, 130)


@shot(15)
def c15(c, t, u, d):                                            # the officer who keeps everything
    a, b = T(15, "जेब") - .1, T(15, "गाड़ी") - .1
    e = T(15, "लोग") - .1
    s = T(15, "अफ़सर") - .15
    def go():
        fig(c, PICKUP, 1350, 1000, 1.12, 0, 0, True, sway=0, rot=.15 * math.sin(t * 13)); fig(c, FARM[0], 200, 1010, 1.55, t, 1, True)
        man(c, HAR, 760, 1230, 1.30, t, "warm", Q.hip_n(HAR, t), Q.rest_f(t), col=SUN, flip=True)
    cx, cy, z = (960, 580, 1.04) if t < s else (800, 520, mix(1.10, 1.2, t - s)) if t < a else (862, 873, 2.7) if t < b else (1330, 780, 1.75) if t < e else (900, 580, mix(1.1, 1.2, (t - e) / 3))
    loc(c, "beaver:farm", cx, cy, z, go)
    chip(c, "अफ़सर हैरी", 1330, 200, pop(t, s) * (1 - ez(t, a - .1, a)), BLUE, 120, "#ffffff", 3)
    if a < t < b:
        chip(c, "जेब में रस्सी", 1420, 200, pop(t, a + .1), GREEN, 96)
    if b < t < e:
        chip(c, "गाड़ी में कबाड़", 480, 200, pop(t, b + .1), GREEN, 96)
    tt(c, "कबाड़ी अफ़सर", 200, 1240, 210, pop(t, T(15, "कबाड़ी")), -3, "#ffe27a", "#7a1010")


@shot(16)
def c16(c, t, u, d):
    loc(c, "beaver:farm", 960, 560, mix(1.05, 1.14, u / d), lambda: (fig(c, FARM[0], 1480, 1050, 2.0, t, 1), man(c, HAR, 520, 1250, 1.5, t, "warm", Q.rest_n(t), Q.give_f(t, lv(t)), say=16, col=SUN)), 0, 5)


@shot(17)
def c17(c, t, u, d):                                            # the first stream: stones
    a = T(17, "पहली...") - .2
    if t < a:
        def go():
            x, p, g = steps(260, 900, T(17) - .4, a + .4, t, .60); act(c, HAR, x, 1000, .60, t, SUN, **{**MOOD["calm"], **p}); fig(c, FARM[0], x - 330, 1010 - 12 * abs(math.sin(t * 7)), 1.55, 0, 0, True, rot=2.2 * math.sin(t * 7), sway=0)
        loc(c, "beaver:valley2", mix(820, 980, u / 2.4), 590, 1.12, go)
    else:
        w = t - a
        def go():
            for i, (x, k) in enumerate(((330, .8), (1000, 1.0), (1560, .7))):
                fig(c, STONES, x, 960 + 30 * (i % 2), k, 0, 0, i == 1, sway=0)
            fig(c, FARM2[0], 1330, 1030, 1.7, t, 2)
        loc(c, "beaver:dry", mix(930, 990, w / 4), 600, mix(1.05, 1.16, w / 4), go)
        light(c, GLOW, 1560, 160, 5, .35); tt(c, "सूखी", 230, 520, 220, pop(t, T(17, "सूखी।")), -3, "#ffd9a0", "#5a2a08")


@shot(18)
def c18(c, t, u, d):                                            # the second one lives
    f, b, a = T(18, "मछलियाँ"), T(18, "चिड़ियाँ"), T(18, "और बीच") - .1
    def go():
        for i in range(3):
            q = ((t - f) * .62 + i * .31) % 1 if t > f - .1 else 0
            if q > 0:
                c.save(); c.translate(930 + 250 * i + 60 * q, 700 - 250 * math.sin(math.pi * q)); c.rotate(-.9 + 1.9 * q); thing(c, TROUT, 0, 0, .85); c.restore()
        if t > b - .2:
            for i in range(2):
                x = mix(1800, 1250, min(1, (t - b + .2) / 5)) + 170 * i; fig(c, DUCK, x, 712 + 6 * math.sin(t * 3 + i), .62, 0, 0, True, sway=0)
            birds(c, t, 700, 170, 5, 1.8)
        if t > a:
            k = pop(t, a); fig(c, YSWIM, 860 + 60 * (t - a), 690, 1.0, t, 0, sway=.4); fig(c, DAM, 1240, 840, 1.10 * k, 0, 0, sway=0); fig(c, YSIT, 1480, 770, 1.0, t, 1, True) if k > .9 else None
        fig(c, FARM2[0], 360, 1040, 1.75, t, 2)
    loc(c, "beaver:creek", mix(900, 1010, u / d), mix(600, 620, u / d), mix(1.05, 1.16, u / d), go)
    for s, x, w, col in (("पानी", 400, "पानी", BLUE), ("मछलियाँ", 860, "मछलियाँ", GREEN), ("चिड़ियाँ", 1370, "चिड़ियाँ", GOLD)):
        chip(c, s, x, 150, pop(t, T(18, w)) * (1 - ez(t, a, a + .2)), col, 88)
    tt(c, "बीवर का बाँध", 170, 960, 170, pop(t, T(18, "बीवर")), -2, "#ffe27a", "#7a1010")


@shot(19)
def c19(c, t, u, d):                                            # not a nuisance, only the wrong address
    a = T(19, "बस") - .1
    loc(c, "beaver:creek", 960, 560, mix(1.08, 1.2, u / d), lambda: (fig(c, YSIT, 1580, 1010, 1.9, t, 1, True), man(c, HAR, 480, 1260, 1.55, t, "warm", Q.rest_n(t), Q.give_f(t, lv(t)) if t < a else Q.finger_f(t, lv(t)), say=19, col=SUN)), 0, 4)
    tt(c, "मुसीबत", 150, 1330, 200, pop(t, T(19, "मुसीबत")) * (1 - ez(t, a, a + .15)), 0, "#ffffff", NOTEXT); strike(c, 1100, 1560, 210, ez(t, T(19, "नहीं") - .1, T(19, "नहीं") + .2) * (1 if t < a + .1 else 0))
    k = pop(t, T(19, "ग़लत"))
    envelope(c, 1330, 290, 1.05 * k, "ग़लत पता", -5) if k > .03 else None


@shot(20)
def c20(c, t, u, d):                                            # an empty valley without a road
    a, b = T(20, "दूर...") - .2, T(20, "पर") - .1
    if t < b:
        z = mix(1.02, 1.25, ez(t, a, b))
        loc(c, "beaver:valley", 960, mix(520, 600, u / d), z, None, 0, 0 if t > a else 6)
        tt(c, "सही पता?", 210, 960, 330, pop(t, T(20, "सही")) * (1 - ez(t, a - .1, a + .1)), -3, "#ffffff", "#1a2c4a")
        tt(c, "ख़ाली...", 150, 520, 220, pop(t, T(20, "ख़ाली,")), -3, "#ffd9a0", "#5a2a08"); tt(c, "सूखती हुई", 150, 1370, 220, pop(t, T(20, "सूखती")), 3, "#ffd9a0", "#5a2a08")
    else:
        w = t - b
        mapp(c, t, ez(t, b, b + 1.3) * .46)
        q = pop(t, T(20, "सड़क") - .1); cross_(c, 985, 480, 70 * q, ez(t, T(20, "सड़क") - .1, T(20, "सड़क") + .3), 30) if q > .03 else None
        tt(c, "सड़क नहीं!", 180, 960, 800, pop(t, T(20, "नहीं") - .1), -2, "#ffffff", "#7a1010")


ROUTE = [(250, 830), (430, 760), (560, 640), (720, 600), (830, 520), (985, 480), (1080, 380), (1230, 420), (1330, 330), (1500, 350), (1650, 250)]


def mapp(c, t, q, mule=False, days=False):
    """The way on an old map; q: how far the pencil has come."""
    c.set_source_rgb(.32, .22, .14); c.paint()
    c.save(); c.translate(960, 540); c.rotate(-.012); c.translate(-960, -540); box(c, 90, 60, 1740, 960, 16, (.93, .86, .70), INK, 9)
    for i, (x, y, k) in enumerate(((620, 380, 1.1), (800, 300, 1.4), (1010, 640, 1.0), (1120, 260, 1.5), (1330, 560, 1.2), (1430, 200, 1.0), (1560, 480, 1.1), (900, 760, .8), (1240, 760, .9))):
        c.move_to(x - 90 * k, y + 60 * k); c.line_to(x, y - 80 * k); c.line_to(x + 90 * k, y + 60 * k); c.close_path(); c.set_source_rgb(.72, .64, .50); c.fill_preserve(); c.set_source_rgb(.36, .25, .16); c.set_line_width(6); c.stroke()
        c.move_to(x - 28 * k, y - 30 * k); c.line_to(x, y - 80 * k); c.line_to(x + 28 * k, y - 30 * k); c.line_to(x + 8 * k, y - 42 * k); c.line_to(x - 8 * k, y - 26 * k); c.close_path(); c.set_source_rgb(.98, .97, .93); c.fill()
    fig(c, fig_house, 250, 850, .30, 0, 0, sway=0) if False else None
    box(c, 190, 850, 120, 70, 6, (.72, .22, .18), INK, 5, 0); c.move_to(180, 852); c.line_to(250, 800); c.line_to(320, 852); c.close_path(); c.set_source_rgb(.40, .20, .14); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.save(); c.translate(1680, 240); c.scale(1.6, .55); c.arc(0, 0, 62, 0, 7); c.restore(); c.set_source_rgb(.30, .60, .80); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    n = (len(ROUTE) - 1) * q; c.set_line_cap(RND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*ROUTE[0]); px, py = ROUTE[0]
    for i in range(1, len(ROUTE)):
        w = min(1, max(0, n - i + 1))
        if w > 0:
            px, py = mix(ROUTE[i - 1][0], ROUTE[i][0], w), mix(ROUTE[i - 1][1], ROUTE[i][1], w); c.line_to(px, py)
    c.set_source_rgb(.80, .12, .10); c.set_line_width(13); c.set_dash([26, 24]); c.stroke(); c.set_dash([]); c.restore()
    return px, py
