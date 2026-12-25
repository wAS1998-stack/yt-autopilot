# Helpers of the petrol story, then chapters 1 and 2: fire from a bucket, and a father who does his sums. Runs inside petrol_full.py.
from lottery_cast import QUEUE, AUTO                           # noqa  the same townspeople, the same auto
from petrol_cast import *                                      # noqa

CHA, MDN, MGL, ASH = AC.Actor(str(VP / "chandu.png"), CHANDU), AC.Actor(str(VP / "madan.png"), MADAN), AC.Actor(str(VP / "mangal.png"), MANGAL), Lady2(str(VP / "asha.png"), ASHA)
SEED[id(CHA)], SEED[id(MDN)], SEED[id(MGL)], SEED[id(ASH)] = 8, 5, 4, 7
NOTEXT, NIGHTY, EVEN, INDOOR = "#140a06", (.03, .05, .18, .30), (.55, .26, .06, .12), (.10, .08, .06, .05)
FOLK = [QUEUE[0], QUEUE[1], QUEUE[2], QUEUE[3], QUEUE[4], QUEUE[5], LAUGHB[0], LAUGHG[0]]
PW, PH = PAIL.get_width() / 2, PAIL.get_height() / 2           # 256 x 279
WY = .245                                                      # the water lies this far under the top of the bucket


def flame(c, x, y, k, t, seed=0.0, a=1.0):
    """Fire that stands at x, y: tongues that swing, one colour inside the other."""
    light(c, GLOW, x, y - 120 * k, 5.4 * k, .62 * a * (.9 + .1 * math.sin(t * 17)))
    L = [(-52, 34, 190, 1.1), (-26, 40, 285, 2.3), (4, 46, 350, 3.7), (32, 38, 260, 5.2), (54, 30, 170, 6.4)]
    for col, q, dy in (((.90, .22, .06), 1.0, 0), ((.99, .56, .10), .74, 2), ((1, .90, .46), .44, 2)):
        for i, (px, r, h, p) in enumerate(L):
            if q < .5 and i in (0, 4):
                continue
            H_ = h * q * (.84 + .16 * math.sin(t * (9 + 1.7 * i) + p + seed)); w = r * (q * .55 + .45 if q < 1 else 1); sw = 16 * math.sin(t * (6 + i) + p + seed); X = x + px * (q * .4 + .6) * k
            tipx, tipy = X + sw * k, y - H_ * k; w *= k
            c.move_to(tipx, tipy); c.curve_to(tipx + 4 * k, tipy + H_ * .35 * k, X + w * 1.15, y - H_ * .34 * k, X + w, y - 14 * k); c.curve_to(X + w * .9, y + (24 + dy) * k, X - w * .9, y + (24 + dy) * k, X - w, y - 14 * k); c.curve_to(X - w * 1.15, y - H_ * .30 * k, tipx - 10 * k, tipy + H_ * .42 * k, tipx, tipy); c.close_path()
        c.set_source_rgba(*col, a); c.fill()


def pail(c, x, y, k, t=0.0, gold=0.0, ripple=0.0, sh=.4):
    """The bucket, its floor at x, y; gold: how much of the golden layer has come up."""
    if k < .03:
        return
    if sh:
        shadow(c, x, y - 4, PW * k * .62, sh)
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-PW / 2, -PH); P.put(c, PAIL, .5)
    if gold > .01:
        c.save(); c.translate((PW - PAIL_G.get_width() / 2) / 2, 0); P.put(c, PAIL_G, .5, min(1, gold)); c.restore()
    c.restore()
    if ripple:
        for i in range(3):
            v = (t * .8 + i / 3) % 1; c.save(); c.translate(x, y - PH * k * (1 - WY)); c.scale(1, .24); c.arc(0, 0, (20 + 62 * v) * k, 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, .5 * ripple * (1 - v)); c.set_line_width(3.2 * k); c.stroke()


def water(x, y, k):
    """The middle of the water in a bucket that stands at x, y."""
    return x, y - PH * k * (1 - WY)


def rod(c, x0, y0, x1, y1, k, s=None):
    """The stick from the hand down to the water; whatever is under the water is not seen."""
    s = s or STICK; w, h = s.get_width() / 2, s.get_height() / 2; a = math.atan2(x0 - x1, y1 - y0)
    c.save(); c.rectangle(-400, -900, 2800, y1 + 900 + 5 * k); c.clip(); c.translate(x1, y1); c.rotate(a); c.scale(k, k); c.translate(-w / 2, -h + 14); P.put(c, s, .5); c.restore()


def stirring(c, t, x, y, k, bx, by, bk, mood="calm", gold=0.0, go=1.0, s=None, say=None, who=None, col=SUN, **q):
    """The showman turns his stick in the bucket. x, y: his hips; bx, by: the floor of the bucket."""
    who = who or MDN; hip = who.c["J"]["hip"]; w = 5.2
    wx, wy = water(bx, by, bk); ex, ey = 34 * bk * math.cos(w * t) * go, 9 * bk * math.sin(w * t) * go
    hx, hy = (wx + ex * .5 - x) / k + hip[0], (wy - 236 * bk + ey - y) / k + hip[1]
    pail(c, bx, by, bk, t, gold, go); rod(c, wx + ex * .5, wy - 236 * bk + ey, wx + ex, wy + ey + 8 * bk, bk * 1.06, s)
    man(c, who, x, y, k, t, mood, Q.rest_n(t), {"arm_f": {"hand": (hx, hy), "shape": "fist"}}, say=say, col=col, **{"look": (.6, .5), "still": 0.0, **q})


def dial(c, x, y, k, g, item=None, unit=True, wob=0.0):
    """The scale of the laboratory, its foot at x, y, with its pointer at g grams; item: what lies on the pan."""
    if k < .03:
        return
    w, h = SCALE_.get_width() / 2, SCALE_.get_height() / 2; shadow(c, x, y - 4, w * k * .6, .4)
    c.save(); c.translate(x, y); c.scale(k, k)
    if item:
        c.save(); c.translate(0, -h + 34); item(c); c.restore()
    c.translate(-w / 2, -h); P.put(c, SCALE_, .5); c.translate(w * .496, h * .640); r = w * .37
    for i in range(41):
        a = math.radians(-150 + 7.5 * i); q = .86 if i % 4 == 0 else .92; c.move_to(math.sin(a) * r * q, -math.cos(a) * r * q); c.line_to(math.sin(a) * r * .98, -math.cos(a) * r * .98); c.set_source_rgb(.15, .13, .12); c.set_line_width(3.4 if i % 4 == 0 else 1.6); c.stroke()
    a = math.radians(-150 + 300 * min(1000, max(0, g)) / 1000 + wob); c.move_to(-math.sin(a) * r * .16, math.cos(a) * r * .16); c.line_to(math.sin(a) * r * .80, -math.cos(a) * r * .80); c.set_source_rgb(.84, .10, .08); c.set_line_width(6); c.set_line_cap(RND); c.stroke(); c.arc(0, 0, 8, 0, 7); c.set_source_rgb(.15, .13, .12); c.fill()
    q = txt(f"{int(round(g))}", 40, "#1b0d08", "#ffffff", 0); word(c, q, 0, r * .46, 1); 
    if unit:
        word(c, txt("gram", 18, "#5a4a40", "#ffffff", 0), 0, r * .74, 1)
    c.restore()


def lying(s=None, k=1.0):
    """The stick on the pan of the scale."""
    def f(c):
        q = s or STICK; w, h = q.get_width() / 2, q.get_height() / 2; c.save(); c.translate(0, -34); c.rotate(math.pi / 2 - .05); c.scale(k, k); c.translate(-w / 2, -h / 2); P.put(c, q, .5); c.restore()
    return f


def standing(s, k=1.0):
    def f(c):
        w, h = s.get_width() / 2, s.get_height() / 2; c.save(); c.scale(k, k); c.translate(-w / 2, -h + 8); P.put(c, s, .5); c.restore()
    return f


def tinbox(c, x, y, k, t=0.0, label=True, glow=0.0):
    """The iron box with the wedding money."""
    if k < .03:
        return
    if glow:
        light(c, GLOW, x, y - 60 * k, 3.6 * k, glow)
    fig(c, CASHBOX, x, y, k * 1.6, 0, 0, sway=0)
    if label:
        c.save(); c.translate(x, y - 66 * k); c.rotate(-.03); c.scale(k, k); box(c, -84, -26, 168, 52, 4, (.98, .95, .86), INK, 3, 0); word(c, txt("गुड़िया की शादी", 25, "#7a1010", "#ffffff", 0), 0, 0); c.restore()


def form(c, x, y, k, rot=0, tear=0.0):
    """The paper of the agency; tear: how far it has been torn."""
    if k < .03:
        return
    for s in (-1, 1):
        c.save(); c.translate(x + s * 210 * k * tear, y + 120 * k * tear * tear); c.rotate(math.radians(rot + s * 24 * tear)); c.scale(k, k)
        c.move_to(0, -330)
        for i in range(12):
            c.line_to((9 if i % 2 else -9) * (tear > 0), -330 + 660 * (i + 1) / 12)
        c.line_to(s * 250, 330); c.line_to(s * 250, -330); c.close_path(); c.clip()
        box(c, -240, -320, 480, 640, 8, (.98, .96, .89), INK, 6, 0); c.rectangle(-240, -320, 480, 96); c.set_source_rgb(.16, .42, .26); c.fill(); word(c, txt("AGENCY FORM", 54, "#ffffff", "#0a2010", 0), 0, -272)
        word(c, txt("पानी से Petrol", 46, "#1b2a5a", "#ffffff", 0), 0, -170); word(c, txt("₹20,000", 104, "#a01818", "#ffffff", 0), 0, -50)
        for i in range(4):
            c.rectangle(-190, 50 + 46 * i, 380 - 70 * (i % 2), 12); c.set_source_rgba(.2, .15, .15, .30); c.fill()
        c.move_to(-180, 270); c.line_to(160, 270); c.set_source_rgb(.3, .25, .2); c.set_line_width(4); c.stroke(); c.restore()


def cal(c, x, y, k, head, s, col=(.80, .14, .12), size=170, sub=None):
    """A page of a wall calendar."""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.scale(k, k); box(c, -260, -240, 520, 500, 20, (.98, .97, .92), INK, 8); box(c, -260, -240, 520, 118, 20, col, INK, 8, 0); word(c, txt(head, 74, "#ffffff", "#2a0808", 4), 0, -180)
    word(c, txt(s, size, "#1b1410", "#ffffff", 0), 0, 34 if sub else 60)
    if sub:
        word(c, txt(sub, 62, "#7a1010", "#ffffff", 0), 0, 190)
    c.restore()


def folk(c, t, xs, y, k, seed=0, col=None, bob=2.0, flip=None):
    crowd_(c, t, xs, y, k, seed, col, bob, flip, FOLK)


def heads(c, t, y, k, n=9, x0=-40, dx=250, col=(.05, .04, .08, .62), amp=5.0, seed=0):
    """The backs of a crowd in front of the camera."""
    def go():
        for i in range(n):
            X, Y = x0 + dx * i, y + amp * abs(math.sin(t * 5 + i * 1.7)) * -1 + 26 * math.sin(i * 2.3 + seed); q = k * (1 + .12 * math.sin(i * 3.1 + seed))
            c.arc(X, Y, 62 * q, 0, 7); c.set_source_rgb(.13, .09, .08); c.fill(); c.save(); c.translate(X, Y + 190 * q); c.scale(1, 1.15); c.arc(0, 0, 128 * q, math.pi, 0); c.restore(); c.line_to(X + 128 * q, Y + 700 * q); c.line_to(X - 128 * q, Y + 700 * q); c.close_path(); c.set_source_rgb(*((.42, .24, .20), (.22, .32, .42), (.38, .36, .24), (.30, .22, .34))[(i + seed) % 4]); c.fill()
    tint(c, go, col)


def spot(c, x, y=960, w=420, top=.20, q=1.0):
    """A dark stage with one beam of light."""
    sky(c, (.05, .05, .08), (.13, .10, .13)); ground(c, 860, (.20, .16, .15), (.08, .07, .08))
    c.move_to(x, -200); c.line_to(x - w, y); c.line_to(x + w, y); c.close_path(); g = cairo.LinearGradient(0, 0, 0, y); g.add_color_stop_rgba(0, 1, .95, .75, (top + .30) * q); g.add_color_stop_rgba(1, 1, .95, .75, .14 * q); c.set_source(g); c.fill()
    c.save(); c.translate(x, y - 6); c.scale(1, .15); c.arc(0, 0, w, 0, 7); c.restore(); c.set_source_rgba(1, .95, .75, .32 * q); c.fill()


# ---------- 1. fire out of a bucket
@shot(1)
def a1(c, t, u, d):                                             # three simple things
    b, e = T(1, "मुट्ठी") - .1, T(1, "और एक") - .1
    spot(c, 960, 960, 760)
    z = mix(1.0, 1.06, u / d); c.save(); c.translate(960, 600); c.scale(z, z); c.translate(-960, -600)
    pail(c, 480, 950, 1.75 * pop(t, T(1) + .05), t, 0, .6); k = pop(t, b); fig(c, SLEAF, 970, 950, 1.7 * k, 0, 0, sway=0) if k > .03 else None
    k = pop(t, e)
    if k > .03:
        fig(c, STICK, 1430, 955, 2.15 * k, 0, 0, sway=0, rot=4); light(c, GLOW, 1430, 620, 4.2 * k, .25)
    c.restore()
    for s, x, w in (("पानी", 480, T(1, "पानी।") - .1), ("पत्तियाँ", 970, T(1, "पत्तियाँ।") - .1), ("डंडा", 1430, T(1, "डंडा।") - .1)):
        tt(c, s, 130, x, 240, pop(t, w), -3, "#ffe27a", NOTEXT)


def arm_(c, x, y, k, rot=0, who=None, part="fore_fist", ext=1200, col=None):
    """Only an arm, its hand at x, y. rot 0: it comes from above, 90 from the right, -90 from the left (palm up). col: the sleeve that ends at a bare elbow."""
    w = who or MDN; J = w.c["J"][part]; r, mid, u_ = w.cap[part]; r += 1.5; mid = -mid

    def sleeve(y1):
        c.rectangle(mid - r, -ext, 2 * r, ext + y1); c.set_source_rgb(*(col or AC.HUE[id(u_)])); c.fill()
        for s in (-1, 1):
            c.move_to(mid + s * r, -ext); c.line_to(mid + s * r, y1)
        c.set_source_rgb(*INK[:3]); c.set_line_width(4.5); c.stroke()
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k); c.translate(0, -math.dist(*J))
    if not col:
        sleeve(4)
    w._p(c, part, J[0], 0, J[1])
    if col:
        r *= 1.16; sleeve(r * .52); rr(c, mid - r * 1.05, r * .30, 2.1 * r, r * .46, 10); c.set_source_rgb(*[min(1, v * 1.10) for v in col]); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(4.5); c.stroke()
    c.restore()


def hand_(c, x, y, k, rot=0, who=None):
    """Only a hand that comes from above."""
    arm_(c, x, y, k, rot, who)


@shot(2)
def a2(c, t, u, d):                                             # the paper goes in wet and comes out burning
    a, b = T(2, "काग़ज़") - .1, T(2, "आग") - .12
    spot(c, 960, 990, 560); wx, wy = water(960, 1200, 2.5)
    z = mix(1.0, 1.10, u / d); c.save(); c.translate(960, 600); c.scale(z, z); c.translate(-960, -600)
    pail(c, 960, 1200, 2.5, t, .75, 1 if a < t < b else .3)
    q = ez(t, a, a + .55) - ez(t, b - .55, b - .1)              # down and up again
    y = mix(-400, wy - 180, ez(t, a - .3, a + .5)) if t < b - .55 else mix(wy - 180, wy - 540, ez(t, b - .55, b))
    if t > a - .3:
        c.save(); c.rectangle(-200, -900, 2400, wy + 930); c.clip(); c.save(); c.translate(960, y); c.rotate(.06 * math.sin(t * 5)); box(c, -58, -20, 116, 320, 6, (.97, .95, .88) if t < b - .4 else (.98, .93, .72), INK, 5, 0); c.restore()
        if t > b:
            flame(c, 960, y + 308, .92 * min(1, (t - b) / .25 + .2), t)
        hand_(c, 960, y - 6, 1.35, 0)
        c.restore()
    c.restore()
    if t > b:
        flash(c, t - b, .8, .16); tt(c, "आग!!", 290, 1500, 380, pop(t, b) * (1 + .03 * math.sin(t * 21)), 7, "#ffe27a", "#a01808"); embers_(c, t, 26, 960, 700)


def embers_(c, t, n, x, y, w=460):
    for i in range(n):
        v = (t * (.45 + .1 * (i % 4)) + i * .137) % 1; c.arc(x + w * math.sin(i * 2.4) * (.3 + v), y - 620 * v, 3 + 3 * (i % 3), 0, 7); c.set_source_rgba(1, .6 + .3 * (i % 2), .15, 1 - v); c.fill()


@shot(3)
def a3(c, t, u, d):                                             # twenty-five against ten
    a = T(3, "और") - .1
    loc(c, "petrol:pump", 960, 560, mix(1.04, 1.12, u / d), None, 0, 6, .82)
    fig(c, PUMP, 520, 985, 1.75, 0, 0, sway=0); tt(c, "₹25", 250, 520, 250, pop(t, T(3, "25") - .1), -4, "#ffffff", "#7a1010"); chip(c, "1 लीटर", 520, 420, pop(t, T(3, "लीटर।") - .1), RED, 78)
    if t > a:
        pail(c, 1400, 985, 2.2 * pop(t, a), t, 1, .5); tt(c, "₹10!", 300, 1400, 250, pop(t, T(3, "10") - .1) * (1 + .03 * math.sin(t * 9)), 4, "#ffe27a", "#0a3018")


@shot(4)
def a4(c, t, u, d):                                             # the showman
    a = T(4, "ये है") - .1
    def go():
        pail(c, 1300, 985, 1.55, t, 1, .5)
        man(c, MDN, 760, 1240, 1.45, t, "happy", Q.rest_n(t), Q.give_f(t, lv(t), 8) if t < a else Q.cheer(t) if False else Q.give_f(t, lv(t), 26), say=4, col=SUN, smile=1)
    loc(c, "petrol:stage", 960, 570, mix(1.06, 1.18, u / d), go, .3 * lv(t) * math.sin(t * 20)); heads(c, t, 990, 1.0, 8, 10, 270)
    tt(c, "ये है PETROL!", 190, 1240, 190, pop(t, a), -3, "#ffe27a", "#7a1010")


@shot(5)
def a5(c, t, u, d):                                             # and the clever ones do not understand it
    def go():
        fig(c, HEADM2[0], 620, 1040, 1.95, t, 1); act(c, ASH, 1330, 1040, .82, t, INDOOR, **{**MOOD["stun"], **Q.rest_n(t), **Q.rest_f(t), "flip": True})
    loc(c, "petrol:lab", 960, 570, mix(1.05, 1.16, u / d), go)
    for i in range(5):
        a = t * 1.7 + i * 1.257; tt(c, "?", 150, 620 + 260 * math.cos(a), 210 + 60 * math.sin(a), pop(t, T(5, "चकरा") + .06 * i), 12 * math.sin(a), "#ffe27a", "#7a1010")


@shot(6)
def a6(c, t, u, d):                                             # one boy looks somewhere else
    a = T(6, "उसकी") - .1; b = T(6, "डंडे") - .1
    if t < a:
        loc(c, "petrol:square", 960, 560, mix(1.06, 1.16, u / (a - T(6) + .1)), lambda: (folk(c, t, (240, 480, 1450, 1690), 1050, 1.5, 1, None, 5, True), man(c, CHA, 900, 1240, 1.4, t, "doubt", Q.rest(t), col=SUN, look=(.7, .1))), 0, 3)
    else:
        w = t - a; q = ez(w, 0, 1.6); spot(c, 960, 1000, 520); c.save(); c.translate(960, 560); c.scale(1 + .12 * q, 1 + .12 * q); c.translate(-960, -560); fig(c, STICK, 960, 985, 3.0, 0, 0, sway=0, rot=3 * math.sin(t * 1.2)); c.restore()
        k = pop(t, b); c.save(); c.translate(960, 560); c.scale(1, 1.9); c.arc(0, 0, 210 * max(.02, k), 0, 7); c.restore(); c.set_source_rgb(.92, .12, .08); c.set_line_width(16); c.stroke(); tt(c, "डंडा?", 250, 1470, 330, k, 5, "#ffe27a", "#7a1010")


@shot(7)
def a7(c, t, u, d):
    loc(c, "petrol:square", 860, 520, mix(1.18, 1.36, u / d), lambda: man(c, CHA, 780, 1260, 1.6, t, "doubt", Q.rest_n(t), Q.finger_f(t, lv(t)), say=7, col=SUN, look=(.6, 0)), 0, 6)
    tt(c, "अपना ही क्यों?", 150, 1370, 250, pop(t, T(7, "अपना") - .05) * (1 - ez(t, VO.span[7][1] + .5, VO.span[7][1] + .7)), 4, "#ffffff", "#7a1010"); dark(c, ez(t, VO.span[7][1] + .5, VO.span[7][1] + .85))


@shot(7, None, VO.span[7][1] + .85 - VO.span[7][0])
def a7t(c, t, u, d):                                            # title
    spot(c, 1420, 985, 420, .24); pail(c, 1420, 985, 2.0, t, 1, .6); flame(c, 1420, water(1420, 985, 2.0)[1] + 10, 1.35, t)
    tt(c, "पानी से", 220, 640, 300, pop(u, .05), -3, "#8fd0ff", "#0c2038"); tt(c, "PETROL!", 290, 640, 560, pop(u, .25), -3, "#ffe27a", "#7a1010"); tt(c, "सच्ची घटना से प्रेरित", 70, 640, 780, pop(u, .7), 0, "#ffffff", NOTEXT)


# ---------- 2. a whole town and one father
@shot(8)
def b8(c, t, u, d):
    def go():
        folk(c, t, (150, 340, 520, 1400, 1590, 1780), 930, 1.02, 0); pail(c, 960, 955, .82, t); man(c, MDN, 830, 955, .50, t, "warm", Q.rest(t), col=SUN, legs=True); folk(c, t, (60, 290, 1640, 1870), 1080, 1.4, 3)
    loc(c, "petrol:square", 960, mix(560, 640, u / d), mix(1.03, 1.18, ez(u, 0, d)), go)
    cap_card(c, "साल 1996", u, 3.4, 960, 160, 120)


@shot(9)
def b9(c, t, u, d):
    a, b = T(9, "हाथ") - .1, T(9, "सामने") - .1
    def go():
        pail(c, 1290, 985, 1.55, t); man(c, MDN, 720, 1240, 1.42, t, "warm", Q.rest_n(t), Q.hold_f(t, 1010, 190, lambda q: (q.save(), q.translate(0, 90), thing(q, STICK, 0, -120, 1.35, 6), q.restore())), col=SUN, smile=.8)
    loc(c, "petrol:stage", 960, 570, mix(1.05, 1.15, u / d), go); chip(c, "मदन", 420, 200, pop(t, T(9, "मदन।") - .05), RED, 130, "#ffffff", -3)


@shot(10)
def b10(c, t, u, d):
    a = T(10, "और मेरा") - .1
    loc(c, "petrol:stage", 700, 540, mix(1.12, 1.22, u / d), lambda: man(c, MDN, 540, 1260, 1.55, t, "sly" if t > a else "happy", Q.rest_n(t), Q.finger_f(t, lv(t)) if t > a else Q.give_f(t, lv(t)), say=10, col=SUN, smile=1), 0, 5)
    k = pop(t, T(10) + .05); pail(c, 1200, 560, 1.05 * k, t, 0, .5, 0) if k > .03 else None; k = pop(t, T(10, "पत्तियाँ...") - .1); fig(c, SLEAF, 1600, 560, 1.4 * k, 0, 0, sway=0) if k > .03 else None
    tt(c, "राज़!", 260, 1400, 760, pop(t, T(10, "राज़!") - .1), -4, "#ffe27a", "#7a1010")


@shot(11)
def b11(c, t, u, d):                                            # one, two, ten minutes
    a = T(11, "और पानी") - .1; g = ez(t, a, T(11, "परत") + .3)
    z = ez(t, a, a + 1.4)
    loc(c, "petrol:stage", mix(960, 1330, z), mix(570, 700, z), mix(1.05, 1.85, z), lambda: stirring(c, t, 760, 1240, 1.40, 1250, 985, 1.6, "warm" if t < a else "happy", g, 1), 0, 3)
    for n, w, e in ((1, T(11, "एक मिनट।"), T(11, "दो")), (2, T(11, "दो"), T(11, "दस")), (10, T(11, "दस"), a + .2)):
        if w - .1 <= t < e - .1:
            clock(c, 330, 230, 130, n * 6, pop(t, w - .1), t); tt(c, f"{n} मिनट", 130, 330, 440, pop(t, w - .1), 0, "#ffffff", NOTEXT)
    tt(c, "सुनहरी परत!", 170, 1370, 130, pop(t, T(11, "सुनहरी") - .1), -3, "#ffe27a", "#5a3208")


@shot(12)
def b12(c, t, u, d):                                            # into the scooter
    a = T(12, "Kick") - .1; j = 7 * math.sin(t * 45) * (t > a)
    def go():
        fig(c, SCOOT, 1000, 990 + j * .4, 1.42, 0, 0, sway=0, rot=.5 * j / 7)
        if t < a:                                               # the golden stream
            q = ez(t, T(12, "scooter") - .3, T(12, "scooter") + .2); c.save(); c.translate(800, 330); c.rotate(math.radians(118 * q)); thing(c, BOTTLE, 0, 0, 1.7); c.restore()
            if q > .9:
                c.move_to(905, 372); c.curve_to(935, 400, 940, 480, 940, 600); c.set_source_rgb(.93, .68, .12); c.set_line_width(20); c.set_line_cap(RND); c.stroke()
        else:
            for i in range(6):
                v = ((t - a) * .9 + i / 6) % 1; c.save(); c.translate(620 - 260 * v, 940 - 120 * v); c.scale(.6 + 1.2 * v, .5 + v); c.translate(-100, -100); P.put(c, PUFF, 1, .6 * (1 - v)); c.restore()
    loc(c, "petrol:square", mix(960, 1000, u / d), 640, mix(1.10, 1.22, u / d), go)
    tt(c, "Kick...", 170, 1440, 250, pop(t, a), 4, "#ffffff", NOTEXT)


@shot(13)
def b13(c, t, u, d):                                            # it runs
    x = mix(-300, 1500, u / d); j = 5 * abs(math.sin(t * 23))
    def go():
        folk(c, t, (240, 520, 800, 1080, 1360, 1640), 900, 1.0, 2, None, 16)
        fig(c, RIDER[0], x - 30, 965 - j, 1.35, 0, 0, sway=0, rot=-1); fig(c, SCOOT, x, 1000 - j, 1.22, 0, 0, sway=0)
        for i in range(5):
            v = (t * 1.3 + i / 5) % 1; c.save(); c.translate(x - 380 - 260 * v, 960 - 90 * v); c.scale(.5 + v, .4 + .8 * v); c.translate(-100, -100); P.put(c, PUFF, 1, .6 * (1 - v)); c.restore()
    loc(c, "petrol:square", mix(860, 1040, u / d), 620, 1.10, go, .3 * math.sin(t * 23))
    tt(c, "चल गया!", 230, 960, 180, pop(t, T(13, "चल") - .05), -4, "#ffe27a", "#7a1010")


@shot(14)
def b14(c, t, u, d):                                            # he counts litres
    a = T(14, "कितने") - .1
    loc(c, "petrol:square", 960, 540, mix(1.12, 1.30, u / d), lambda: man(c, SETH, 880, 1260, 1.6, t, "greed", Q.belly_n(SETH, t), Q.give_f(t, lv(t)), say=14, col=SUN, look=(.6, 0)), 0, 6)
    tt(c, "मेरा कुआँ...", 150, 1420, 230, pop(t, T(14, "मेरा") - .05), 3, "#ffffff", NOTEXT); tt(c, "₹ ₹ ₹", 170, 1430, 430, pop(t, a) * (1 + .05 * math.sin(t * 9)), -3, "#ffe27a", "#0a3018")


@shot(15)
def b15(c, t, u, d):                                            # a well with a hose
    a = T(15, "petrol") - .15; k = pop(t, a)
    def go():
        fig(c, WELL, 1130, 1000, 1.50, 0, 0, sway=0); act(c, SETH, 420, 1010, .66, t, SUN, **{**MOOD["greed"], **Q.hip_n(SETH, t), **Q.give_f(t, .4)})
        if k > .03:
            c.save(); c.translate(1130, 330); c.scale(k, k); box(c, -430, -84, 860, 168, 20, (.80, .14, .12), (1, 1, 1), 8); tt(c, "सेठ PETROL PUMP", 96, 0, 0, 1, 0, "#ffffff", "#3a0808"); c.restore()
            for w_, col in ((24, INK), (15, (.16, .16, .18))):
                c.move_to(1420, 800); c.curve_to(1560, 700, 1650, 860, 1560, 930); c.curve_to(1500, 980, 1470, 900, 1480, 860); c.set_source_rgb(*col); c.set_line_width(w_); c.set_line_cap(RND); c.stroke()
            box(c, 1440, 806, 86, 40, 8, (.86, .20, .14), INK, 6, 0)
    loc(c, "petrol:court", 980, 600, mix(1.04, 1.14, u / d), go)


@shot(16)
def b16(c, t, u, d):                                            # the one who believes most
    a = T(16, "Auto") - .1
    def go():
        fig(c, AUTO, 1380, 1000, 1.15, 0, 0, sway=0); folk(c, t, (110, 1850), 1040, 1.5, 4, None, 4); man(c, MGL, 740, 1240, 1.42, t, "warm", Q.chest_n(MGL, t), Q.rest_f(t), col=SUN, look=(.6, -.1), smile=.9)
    loc(c, "petrol:square", 980, 570, mix(1.05, 1.17, u / d), go); chip(c, "मंगल", 1330, 200, pop(t, T(16, "मंगल") - .05), GOLD, 130, "#ffffff", 3)


@shot(17)
def b17(c, t, u, d):                                            # his sums
    paper(c, t, ((.10, .16, .14), (.20, .34, .28)))
    slate(c, 1130, 520, mix(1.10, 1.16, u / d), t, (("1 लीटर", "₹15 बचत", T(17, "15") - .1, "#ffe27a"), ("4 लीटर रोज़", "₹60", T(17, "60...") - .1, "#ffe27a"), ("महीना", "₹1,800!", T(17, "1,800") - .1, "#8af0a8")), "मंगल का हिसाब")
    man(c, MGL, 250, 1260, 1.10, t, "warm" if t < T(17, "1,800") else "happy", Q.rest_n(t), Q.finger_f(t, .3), col=SUN, look=(.7, -.2), smile=1)


def home_(c, t, u, d, f, z=(1.04, 1.13), cx=960, cy=570, blur=0, k=1.0):
    loc(c, "petrol:room", cx, cy, mix(z[0], z[1], u / d), f, 0, blur, k)


@shot(18)
def b18(c, t, u, d):
    a = T(18, "मैं") - .1
    def go():
        man(c, CHA, 1500, 1230, 1.24, t, "worry", Q.rest(t), col=(.4, .28, .05, .06), flip=True, look=(.7, 0))
        man(c, MGL, 560, 1240, 1.40, t, "happy", Q.rest_n(t), Q.give_f(t, lv(t)) if t < a else Q.hold_f(t, 1010, 150, lambda q: form(q, 0, -120, .52, -4)), say=18, col=(.4, .28, .05, .05), look=(.7, 0), smile=1)
    home_(c, t, u, d, go, blur=3)


@shot(19)
def b19(c, t, u, d):
    a = T(19, "और घर") - .1
    if t < a:
        paper(c, t, ((.16, .12, .09), (.36, .27, .18))); form(c, 960, 530, 1.22 * pop(u, .02) + .05 * u, -3)
    else:
        w = t - a; q = ez(t, T(19, "एक") - .3, T(19, "एक") + .7)
        def go():
            tinbox(c, 780, 742, .62, t, True, .5 * q)
        loc(c, "petrol:room", mix(960, 790, q), mix(560, 660, q), mix(1.04, 2.3, q), go, 0, 0, .92)


@shot(20)
def b20(c, t, u, d):                                            # what the money is for
    a = T(20, "जिस") - .1
    loc(c, "petrol:room", 800, 660, 2.3, None, 0, 7, .72); c.set_source_rgba(1, .7, .3, .08); c.paint()
    z = mix(2.6, 3.0, ez(u, 0, d)); tinbox(c, 960, 860, z, t, t > a, .35)
    if t > a:
        flash(c, t - a, .25, .3)


@shot(21)
def b21(c, t, u, d):
    paper(c, t, ((.18, .08, .08), (.40, .18, .14)))
    cal(c, 560, 540, 1.35 * pop(t, T(21) + .02), "आख़िरी तारीख़", "इतवार", (.80, .14, .12), 150); k = pop(t, T(21, "चार") - .1)
    tt(c, "4 दिन", 330, 1370, 520, k * (1 + .03 * math.sin(t * 6)), 3, "#ffe27a", "#7a1010")
    clock(c, 1370, 860, 90, t * 40, k, t) if k > .03 else None
