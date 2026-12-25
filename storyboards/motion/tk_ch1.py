# Helpers of the station story, then chapters 1 to 3: a box under a tree, a ticket that is real, a miser who counts sugar. Runs inside ticket_full.py.
from lottery_cast import QUEUE, GLASS
from petrol_cast import LAUGHB, LAUGHG, RUNNER                 # noqa
from machine_cast import OLDMAN, OLDWOMAN, COUPLE              # noqa
from house_cast import DAYAL                                   # noqa
import ticket_cast as TC
from ticket_cast import *                                      # noqa

VER, OVER = AC.Actor(str(VT / "verma.png"), VERMA), AC.Actor(str(VT / "verma_old.png"), OVERMA)
SHA = AC.Actor(str(VT / "shambhu.png"), TC.SHAMBHU) if hasattr(TC, "SHAMBHU") else AC.Actor(str(A / "v6/dayal.png"), DAYAL)
for i_, w_ in enumerate((VER, OVER, SHA)):
    SEED[id(w_)] = 5 + 2 * i_
OUTD, STN_N, EVE_ = (1, .92, .75, .05), (.03, .05, .22, .36), (.75, .32, .08, .14)
TREES = {"station": [(-60, -60), (560, -60), (560, 170), (420, 330), (362, 382), (318, 438), (290, 488), (268, 540), (262, 585), (271, 632), (290, 690), (326, 728), (380, 745), (430, 764), (480, 787), (520, 800), (440, 806), (340, 836), (200, 828), (110, 852), (-60, 846)],
         "station_n": [(-60, -60), (560, -60), (560, 170), (400, 334), (362, 384), (330, 430), (290, 500), (276, 545), (275, 600), (285, 668), (310, 716), (345, 744), (420, 765), (470, 786), (520, 802), (440, 808), (340, 838), (200, 830), (110, 852), (-60, 846)]}
TR_ = {}


TREES["coach"] = [(1352, 508), (1912, 512), (1912, 1076), (1352, 1076)]


def tree_(n, blur=0, k=1.0):
    """A piece of a painting that stands in front: the trunk (a train passes behind it), a bench."""
    q = (n, blur, k)
    if q not in TR_:
        if len(TR_) > 3:
            TR_.pop(next(iter(TR_)))
        a = cv2.resize(cv2.imread(str(VT / f"{n}.png"))[..., :3], (2390, 1345), interpolation=cv2.INTER_CUBIC); a = cv2.addWeighted(a, 1.4, cv2.GaussianBlur(a, (0, 0), 1.8), -.4, 0)
        a = cv2.GaussianBlur(a, (0, 0), blur) if blur else a; a = cv2.convertScaleAbs(a, alpha=k) if k != 1 else a
        m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.array(TREES[n]) * 1.25)], 255, cv2.LINE_AA); TR_[q] = P.surf(np.dstack([a, cv2.GaussianBlur(m, (0, 0), max(1.0, blur))]))
    return TR_[q]


def stn(c, t, u, d, f=None, z=(1.04, 1.12), cx=960, cy=570, blur=0, k=1.0, night=False, back=None, rot=0):
    """The little station with its tree. back: what stands behind the trunk, on the rails."""
    n = "station_n" if night else "station"

    def go():
        if back:
            back(); c.save(); c.scale(.8, .8); c.set_source_surface(tree_(n, blur, k), 0, 0); c.paint(); c.restore()
        if f:
            f()
    loc(c, "ticket:" + n, cx, cy, mix(z[0], z[1], u / d), go, rot, blur, k)


def vil(c, t, u, d, f=None, z=(1.04, 1.12), cx=960, cy=570, blur=0, k=1.0):
    loc(c, "ticket:village", cx, cy, mix(z[0], z[1], u / d), f, 0, blur, k)


WINS = [(42, 90, 63, 48.5), (195, 94, 57, 44), (262, 93.5, 53, 45), (325.5, 92.5, 56, 46), (392, 94, 61.5, 44.5), (467, 93, 67, 45.5), (548, 93, 65, 45.5), (626.5, 90, 61, 48.5), (700.5, 92, 62, 46.5), (774, 90, 61, 48.5), (926.5, 90, 46, 48.5), (980.5, 90, 51.5, 48.5)]
DOORS_ = [(110, 62.5, 78, 105), (840, 62.5, 79.5, 105)]


def train_(c, x, y, k, t, n=2, go=0.0, lit=0.0, lamp=0.0, folk=0.0, flip=False, col=None):
    """x: the nose of the engine, y: the rails. go: 1 while it rolls; lit: lamps in the windows; folk: people behind them."""
    We, Wc = ENGINE_.get_width() / 2 * k, COACH.get_width() / 2 * k - 7 * k; j = lambda i: go * 1.5 * math.sin(t * 23 + i * 1.9); X = [x - We - Wc * (i + .5) for i in range(n)]; c.save()
    if flip:
        c.translate(2 * x, 0); c.scale(-1, 1)

    def base():
        for i, q in enumerate(X):
            c.save(); c.translate(q - COACH.get_width() / 4 * k, y - COACH.get_height() / 2 * k + j(i + 1)); c.scale(k, k); P.put(c, COACH, .5); c.restore()
        c.save(); c.translate(x - We, y - ENGINE_.get_height() / 2 * k + j(0)); c.scale(k, k); P.put(c, ENGINE_, .5); c.restore()
    if go:
        for i in range(7):                                      # smoke
            v = (t * .8 + i / 7) % 1; c.save(); c.translate(x - We * .66 - 330 * k * v, y - (250 + 170 * v) * k + 12 * math.sin(i * 2)); c.scale(k * (.35 + 1.1 * v), k * (.3 + .8 * v)); c.translate(-100, -100); P.put(c, PUFF, 1, .38 * go * (1 - v)); c.restore()
    tint(c, base, col) if col else base()
    if lit:
        for i, q in enumerate(X):
            c.save(); c.translate(q - COACH.get_width() / 4 * k, y - COACH.get_height() / 2 * k + j(i + 1)); c.scale(k, k)
            for m, (a, b, p, q_) in enumerate(WINS + DOORS_):
                c.save(); rr(c, a + 2, b + 2, p - 4, q_ - 4, 10); c.clip(); c.set_source_rgba(1, .80, .40, .85 * lit); c.paint()
                if folk and m > 11:                             # somebody stands in the door
                    hx = a + p * .5 + 2 * math.sin(t * 1.6 + i); c.arc(hx, b + 30, 12, 0, 7); c.set_source_rgba(.22, .10, .08, .92 * folk); c.fill(); c.move_to(hx - 24, b + q_); c.curve_to(hx - 26, b + 44, hx - 14, b + 42, hx, b + 42); c.curve_to(hx + 14, b + 42, hx + 26, b + 44, hx + 24, b + q_); c.close_path(); c.fill()
                elif folk:
                    for e in range(2):
                        hx = a + p * (.28 + .46 * e) + 3 * math.sin(m * 2.1 + e + i); hy = b + q_ * .55 + 1.6 * math.sin(t * 5 + m + e * 2); c.arc(hx, hy, 9.5, 0, 7); c.set_source_rgba(.22, .10, .08, .92 * folk); c.fill(); c.arc(hx, hy + 27, 17, 0, 7); c.fill()
                if m < 12:
                    for e in range(1, 5):
                        c.rectangle(a, b + q_ * e / 5 - 1.2, p, 2.4); c.set_source_rgba(.10, .08, .12, .85); c.fill()
                c.restore()
            c.restore()
    if lamp:
        light(c, GLOW, x - 26 * k, y - 118 * k, 4.6 * k * lamp, .95); c.move_to(x - 20 * k, y - 126 * k); c.line_to(x + 900 * k, y - 260 * k); c.line_to(x + 900 * k, y + 60 * k); c.line_to(x - 20 * k, y - 104 * k); c.close_path(); g = cairo.LinearGradient(x, 0, x + 900 * k, 0); g.add_color_stop_rgba(0, 1, .94, .70, .42 * lamp); g.add_color_stop_rgba(1, 1, .94, .70, 0); c.set_source(g); c.fill()
    c.restore()


def tkt(c, x, y, k, rot=0, s="यात्री टिकट", sub="No. 04471", glow=0.0, col=(.88, .72, .48)):
    """The small cardboard ticket, big."""
    if k < .03:
        return
    if glow:
        light(c, GLOW, x, y, 5.2 * k, glow)
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k); w, h, r = 330, 190, 34
    for dx, a in ((7, .30), (0, 0)):
        c.new_path(); c.move_to(-w + 14 + dx, -h + dx); c.line_to(w - 14 + dx, -h + dx); c.line_to(w + dx, -h + 14 + dx); c.line_to(w + dx, -r + dx); c.arc_negative(w + dx, dx, r, -math.pi / 2, math.pi / 2); c.line_to(w + dx, h - 14 + dx); c.line_to(w - 14 + dx, h + dx); c.line_to(-w + 14 + dx, h + dx); c.line_to(-w + dx, h - 14 + dx); c.line_to(-w + dx, r + dx); c.arc_negative(-w + dx, dx, r, math.pi / 2, -math.pi / 2); c.line_to(-w + dx, -h + 14 + dx); c.close_path()
        c.set_source_rgba(0, 0, 0, a) if a else c.set_source_rgb(*col)
        c.fill_preserve() if not a else c.fill()
        if not a:
            c.set_source_rgb(*INK[:3]); c.set_line_width(8); c.stroke()
    c.rectangle(-w + 52, -h + 26, 2 * w - 104, 2 * h - 52); c.set_source_rgba(.42, .24, .10, .55); c.set_line_width(4); c.stroke()
    for i in range(3):
        c.rectangle(-w + 70, -h + 40 + 6 * i, 2 * w - 140, 1.6); c.set_source_rgba(.42, .24, .10, .22); c.fill()
    word(c, txt(s, 92, "#4a2208", "#ffffff", 0), 0, -34); word(c, txt(sub, 58, "#7a1010", "#ffffff", 0), 0, 78); c.restore()


def pass_(c, x, y, k, rot=0, who=None, glow=0.0):
    """A monthly pass with a small photograph."""
    if k < .03:
        return
    if glow:
        light(c, GLOW, x, y, 4.6 * k, glow)
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k); box(c, -320, -190, 640, 380, 24, (.74, .86, .95), INK, 8); box(c, -320, -190, 640, 96, 24, (.12, .34, .62), INK, 8, 0); word(c, txt("महीने का पास", 74, "#ffffff", "#0a1a30", 4), 0, -144)
    c.save(); c.rectangle(-286, -70, 180, 220); c.clip(); c.set_source_rgb(.96, .90, .78); c.paint()
    if who:
        c.save(); c.translate(-196, 150); who(c); c.restore()
    else:
        c.arc(-196, 14, 42, 0, 7); c.set_source_rgb(.55, .38, .28); c.fill(); c.arc(-196, 150, 74, 0, 7); c.fill()
    c.restore(); c.rectangle(-286, -70, 180, 220); c.set_source_rgb(*INK[:3]); c.set_line_width(6); c.stroke(); lines_(c, -70, -56, 340, 3, 50, .34); tick(c, 210, 116, .9); c.restore()


def tbl(c, x, y, k=.80, t=0.0, glow=0.0):
    """The table with the box of tickets."""
    shadow(c, x, y - 4, 210 * k, .4)
    if glow:
        light(c, GLOW, x, y - 230 * k, 5 * k, glow)
    fig(c, TBOX, x, y, k, 0, 0, sway=0)


def line_(c, t, x0, n, y=960, k=1.12, dx=128, seed=0, col=None):
    """The queue in front of the table; everybody looks to the left."""
    L = [QUEUE[0], QUEUE[1], OLDMAN, QUEUE[3], QUEUE[4], QUEUE[5], QUEUE[2]]

    def go():
        for i in reversed(range(n)):
            s = L[(i + seed) % len(L)]; fig(c, s, x0 + dx * i, y + 3 * math.sin(t * 2.1 + i * 1.7), k * (1.10 if s is OLDMAN else 1), t, i * 1.3, True)
    tint(c, go, col) if col else go()


# ---------- 1. everybody pays twice
@shot(1)
def a1(c, t, u, d):                                             # from the crown of the tree down to the box
    a, b, g = T(1, "पेड़ के") - .1, T(1, "और उस") - .1, T(1, "असली") - .1; q = ez(t, a, a + 1.6); w = ez(t, b, b + 1.4); z = mix(mix(1.25, 1.75, q), 2.5, w); cx, cy = mix(mix(420, 660, q), 716, w), mix(mix(300, 780, q), 790, w)
    def go():
        tbl(c, 716, 940, .74, t, .55 * q + .3 * w)
        if t > g:
            for i in range(9):                                  # tickets rise out of the box
                v = (t - g) * .75 - i * .07
                if 0 < v < 1:
                    c.save(); c.translate(716 + (i - 4) * 46 * v + 14 * math.sin(t * 3 + i), 770 - 210 * v); c.rotate(.5 * math.sin(t * 2.2 + i * 1.7)); c.scale(.30, .30); c.translate(-TICK_.get_width() / 4, -TICK_.get_height() / 4); P.put(c, TICK_, .5, min(1, 4 * (1 - v))); c.restore()
    loc(c, "ticket:station_n", cx, cy, z, go); tkt(c, 960, 330, 1.35 * pop(t, g + .15), -4 + 2 * math.sin(t * 1.4), glow=.7)


def buyer(c, t, n, fgs, wd_p, wd_t, u, first=True):
    """Under one lamp: the table and a man who has a pass and still buys."""
    spot(c, 960, 990, 900, .16); p, b = T(n, wd_p) - .1, T(n, wd_t) - .1; tbl(c, 560, 985, 1.15, t, .35)
    for i, (s, x, k, w) in enumerate(fgs):
        q = ez(t, w, w + .9); fig(c, s, mix(2100, x, q), 1000 - 8 * abs(math.sin(t * 8)) * (q < 1), k, t, i, s is not MILK)
    return p, b


@shot(2)
def a2(c, t, u, d):
    p, b = buyer(c, t, 2, [(MILK, 1120, 1.62, T(2) - .1)], "जेब", "ticket", u); a = pop(t, p)
    pass_(c, 1580, 380, .92 * a, 4 + 2 * math.sin(t * 1.5), glow=.4); tt(c, "फिर भी?", 150, 620, 200, pop(t, T(2, "फिर") - .05) * (1 - ez(t, b, b + .2)), -3, "#ffe27a", "#7a1010"); tkt(c, 600, 380, 1.12 * pop(t, b), -5 + 2 * math.sin(t * 1.4), glow=.6)


@shot(3)
def a3(c, t, u, d):
    p, b = buyer(c, t, 3, [(MILK, 1620, 1.42, T(3) - 9), (OLDMAN, 1180, 1.62, T(3) - .15)], "पास भी", "ख़रीदा", u)
    pass_(c, 1640, 210, .60, 4); pass_(c, 1190, 210, .60 * pop(t, p), -3, glow=.4); tkt(c, 330, 300, .66, -8); tkt(c, 660, 420, .86 * pop(t, b), 5, glow=.6); tt(c, "?!", 300, 930, 620, pop(t, b + .35), 6, "#ffe27a", "#7a1010")


@shot(4)
def a4(c, t, u, d):
    stn(c, t, u, d, lambda: man(c, VER, 760, 1330, 1.72, t, "doubt", Q.rest(t), say=4, col=(.03, .05, .18, .22), look=(.7, 0)), (1.16, 1.30), 900, 550, 7, 1.0, True); tt(c, "झूठ?", 260, 1430, 330, pop(t, T(4, "झूठ") - .05), 4, "#ffffff", "#7a1010")


@shot(5)
def a5(c, t, u, d):
    a, b = T(5, "पर जब") - .1, T(5, "तो checker") - .15
    if t < b:
        z = mix(1.9, 2.4, ez(t, a, b)); loc(c, "ticket:station_n", 716, 800, z, lambda: tbl(c, 716, 940, .74, t, .3 + .5 * ez(t, a, b))); stamp(c, "घोटाला?", 960, 330, t - T(5, "घोटाला") + .05, -8, RED, 210) if t < a + .3 else tt(c, "राज़...", 210, 960, 260, pop(t, T(5, "राज़") - .1), -3, "#ffe27a", NOTEXT)
    else:
        w = t - b; stn(c, t, w, 3, lambda: (light(c, GLOW, 1330, 900, 9, .55), man(c, VER, 780, 1330, 1.76, t, "warm", Q.rest(t), col=(.6, .30, .08, .12), look=(.55, .15), tears=3, brow=(14, -9))), (1.18, 1.32), 900, 540, 7, 1.0, True); dark(c, ez(t, VO.span[5][1] + .25, VO.span[5][1] + .6))


@shot(5, None, VO.span[5][1] + .6 - VO.span[5][0])
def a5t(c, t, u, d):                                            # title
    loc(c, "ticket:station_n", mix(700, 760, u / d), 640, mix(1.30, 1.38, u / d), lambda: tbl(c, 640, 950, .78, t, .75), 0, 2, .75)
    tt(c, "पेड़ के नीचे", 190, 1250, 230, pop(u, .05), -3, "#ffe27a", "#7a1010"); tt(c, "रेलवे स्टेशन!", 220, 1250, 450, pop(u, .25), -3, "#ffffff", "#7a1010"); tt(c, "सच्ची घटना से प्रेरित", 72, 1250, 620, pop(u, .7), 0, "#ffe9b0", NOTEXT)


# ---------- 2. the man nobody could cheat
@shot(6)
def b6(c, t, u, d):                                             # the train comes, and a black coat stands there
    a, b, e = T(6, "Train") - .1, T(6, "और उतरे") - .15, T(6, "22") - .15
    if t < b:
        q = ez(t, T(6) - .3, T(6, "रुकी,") + .2); stn(c, t, u, 6, None, (1.03, 1.08), 960, 590, back=lambda: train_(c, mix(-100, 1500, q), 706, 1.22, t, 2, 1 if q < .97 else 0)); cap_card(c, "राजस्थान, एक छोटा सा स्टेशन", u, 3.6, 960, 150, 84)
    elif t < e:
        w = t - b; stn(c, t, w, 4, lambda: man(c, VER, 720, 1250, 1.44, t, "firm", Q.rest(t), col=OUTD, look=(.5, 0)), (1.08, 1.18), 940, 570, 4); chip(c, "वर्मा जी", 1380, 230, pop(t, T(6, "वर्मा") - .05), BLUE, 150, "#ffffff", -3); chip(c, "TICKET CHECKER", 1380, 420, pop(t, T(6, "Ticket checker") - .05), (.10, .10, .13), 84, "#ffffff", 2)
    else:
        w = t - e; paper(c, t, ((.10, .10, .16), (.24, .22, .34))); act(c, VER, 460, 1030, .70, t, (.2, .2, .3, .05), **{**MOOD["firm"], **Q.rest(t)})
        tt(c, "22 साल", 210, 1240, 250, pop(t, e), -2, "#ffe27a", "#7a1010"); k = pop(t, T(6, "एक भी") - .1); tt(c, "बचे हुए चोर", 110, 1240, 480, k, 0, "#ffffff", NOTEXT); tt(c, "0", 400, 1240, 760, pop(t, T(6, "बचा") - .1), 0, "#ff9d7a", "#4a0808")


@shot(7)
def b7(c, t, u, d):                                             # a station without anybody
    a = T(7, "Ticket") - .15; b = T(7, "अंदर") - .1; e = T(7, "कोई station") - .15
    if t < a:
        stn(c, t, u, 3, lambda: act(c, VER, 760, 960, .42, t, OUTD, **{**MOOD["doubt"], **Q.rest(t)}), (1.05, 1.12), 1060, 600)
    else:
        w = t - a; z = mix(1.05, 1.45, ez(t, a, b)) if t < b else mix(1.45, 1.06, ez(t, b, b + .8))
        def go():
            fig(c, LOCK_, 985, 690 + 4 * math.sin(t * 2), .62, 0, 0, sway=0, rot=0)
            for i in range(26):                                 # dust in the beam of light
                x = 180 + (i * 97 + t * 14 * (1 + i % 3)) % 900; y = 330 + (i * 53 + 20 * math.sin(t * .7 + i)) % 420; c.arc(x, y, 2.5 + (i % 3), 0, 7); c.set_source_rgba(1, .95, .80, .40); c.fill()
        loc(c, "ticket:office", mix(980, 960, ez(t, b, b + .8)), mix(520, 590, ez(t, b, b + .8)), z, go)
        if t > e:
            for i, (s, wd) in enumerate((("station master", "कोई station"), ("कुली", "कोई कुली"), ("कोई भी!", "कोई भी"))):
                k = pop(t, T(7, wd) - .05); x = 420 + 540 * i
                if k > .03:
                    c.save(); c.translate(x, 330); c.scale(k, k); box(c, -240, -200, 480, 400, 24, (.96, .94, .87), INK, 8); c.arc(0, -70, 52, 0, 7); c.set_source_rgba(.30, .24, .22, .75); c.fill(); c.arc(0, 78, 96, math.pi, 0); c.fill(); word(c, txt(s, 62, "#1b2a5a", "#ffffff", 0), 0, 140); cross_(c, 0, -30, 100, ez(t, T(7, wd) + .15, T(7, wd) + .4), 24); c.restore()


@shot(8)
def b8(c, t, u, d):                                             # and outside a queue without an end
    a = T(8, "लंबी") - .1; q = ez(t, T(8) + .2, VO.span[8][1])
    def go():
        act(c, GOLU, 470, 930, .44, t, OUTD, **{**MOOD["happy"], **Q.rest_n(t), **Q.give_f(t, .3, -14)}); tbl(c, 640, 965, .74, t); line_(c, t, 830, 13, 975, 1.10, 118)
    stn(c, t, u, d, go, (1.32, 1.06), mix(720, 960, q), mix(700, 590, q)); tt(c, "लंबी LINE!", 190, 1330, 200, pop(t, a), -3, "#ffe27a", "#7a1010")


def desk(c, t, x=1010, y=1180, k=1.75):
    """The ticket table close to the camera."""
    tbl(c, x, y, k, t)


@shot(9)
def b9(c, t, u, d):
    stn(c, t, u, d, lambda: (man(c, GOLU, 640, 1240 - 8 * abs(math.sin(t * 8)), 1.42, t, "happy", Q.rest_n(t), Q.cheer(t) if False else Q.give_f(t, lv(t), 20), say=9, col=OUTD, look=(.6, 0), smile=1), desk(c, t, 1130, 1230, 1.7), line_(c, t, 1510, 3, 1180, 1.72, 210, 1)), (1.05, 1.14), 960, 570, 4)


@shot(10)
def b10(c, t, u, d):
    a = T(10, "Station") - .15
    if t < a:
        stn(c, t, u, 4, lambda: man(c, GOLU, 760, 1240, 1.46, t, "warm", Q.hip_n(GOLU, t), Q.rest_f(t), col=OUTD, look=(.5, 0), smile=1), (1.06, 1.14), 930, 560, 4); chip(c, "गोलू", 1380, 240, pop(t, T(10, "गोलू") - .05), GOLD, 170, "#ffffff", 3); chip(c, "26 साल", 1380, 490, pop(t, T(10, "26") - .1), (.10, .08, .07), 100)
    else:
        paper(c, t, ((.12, .10, .18), (.30, .22, .40))); tt(c, "Station Master परीक्षा", 110, 960, 130, pop(t, a), 0, "#ffffff", NOTEXT); b = T(10, "तीन") - .1
        for i in range(3):
            k = pop(t, a + .1 + .12 * i); w = b + .28 * i
            sheet_(c, 420 + 540 * i, 580, k, (-4, 2, 5)[i], 420, 560, lambda s, i=i: (word(s, txt(f"साल {i + 1}", 66, "#1b2a5a", "#ffffff", 0), 0, -210), lines_(s, -160, -130, 320, 7, 48)))
            stamp(c, "फ़ेल", 420 + 540 * i, 620, t - w, -14 + 6 * i, RED, 170)


@shot(11)
def b11(c, t, u, d):                                            # he knows every train; one whistle he never blew
    a, b, e = T(11, "गले") - .15, T(11, "पर बजाता") - .1, T(11, "कहता") - .1
    if t < a:
        stn(c, t, u, 4, lambda: man(c, GOLU, 700, 1260, 1.55, t, "happy", Q.rest_n(t), Q.finger_f(t, .4), col=OUTD, look=(.4, -.2), smile=1), (1.08, 1.16), 900, 560, 6)
        for i, (s, x, y) in enumerate((("6:10", 1180, 220), ("9:35", 1560, 330), ("12:50", 1220, 470), ("4:25", 1590, 590), ("8:00", 1260, 720))):
            chip(c, s, x, y + 6 * math.sin(t * 2 + i), pop(t, T(11, "time") - .1 + .16 * i), (BLUE, GREEN, RED, GOLD, (.42, .16, .40))[i], 100, "#ffffff", (-5, 4, 3, -4, 2)[i])
    elif t < e:
        w = t - a; spot(c, 960, 990, 620, .22); light(c, GLOW, 960, 520, 8, .5); thing(c, WHIS, 960, 520 + 8 * math.sin(t * 1.6), 3.4 * pop(t, a), 6 * math.sin(t * 1.3)); tt(c, "एक भी बार नहीं", 140, 960, 190, pop(t, b), 0, "#ffffff", NOTEXT)
    else:
        w = t - e
        stn(c, t, w, 4, lambda: man(c, GOLU, 620, 1260, 1.52, t, "warm", Q.chest_n(GOLU, t), Q.rest_f(t), col=OUTD, look=(.5, -.4), smile=.9), (1.08, 1.16), 900, 560, 6)
        def dream():
            act(c, GOLU, 0, 196, .44, t, OUTD, legs=False, still=0, **{**MOOD["happy"], **Q.rest(t)}); cap_(c, 6, -66, .47)
        think(c, 1360, 380, pop(t, T(11, "station") - .1), dream, 900, 420, 230)


def cap_(c, x, y, k, rot=-3):
    """A plain station master's cap."""
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k); c.move_to(-120, 6); c.curve_to(-150, -70, -100, -104, 0, -108); c.curve_to(110, -106, 156, -74, 124, 6); c.close_path(); c.set_source_rgb(.95, .95, .92); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(7); c.stroke()
    c.rectangle(-118, -18, 240, 38); c.set_source_rgb(.10, .12, .20); c.fill_preserve(); c.set_line_width(6); c.set_source_rgb(*INK[:3]); c.stroke(); c.move_to(-10, 18); c.curve_to(40, 14, 130, 14, 150, 34); c.curve_to(120, 52, 30, 50, -10, 30); c.close_path(); c.set_source_rgb(.06, .06, .08); c.fill_preserve(); c.stroke(); star_(c, 34, 0, 13, 1, -90, (.95, .78, .30)); c.restore()


@shot(12)
def b12(c, t, u, d):
    def go():
        fig(c, LAUGHB[0], 1300, 1040, 1.62, t, 1, True); fig(c, LAUGHG[0], 1610, 1040, 1.58, t, 2, True); man(c, GOLU, 560, 1240, 1.40, t, "sad", Q.rest(t), col=OUTD, tears=0, look=(.5, .4))
    stn(c, t, u, d, go, (1.05, 1.13), 960, 580, 3); k = pop(t, T(12, "Station") - .1); bubble(c, "Station master साहब!", 1330, 165, k, 1, 88) if k > .03 else None


@shot(13)
def b13(c, t, u, d):
    a = T(13, "मैं") - .1
    stn(c, t, u, d, lambda: (desk(c, t, 1330, 1230, 1.6), man(c, VER, 640, 1240, 1.46, t, "firm", Q.rest_n(t), Q.point_f(t, lv(t), 58) if t < a else Q.finger_f(t, lv(t)), say=13, col=OUTD, look=(.6, .05))), (1.06, 1.16), 940, 570, 4); stamp(c, "नक़ली?", 1420, 300, t - T(13, "नक़ली") + .05, 8, RED, 170)


@shot(14)
def b14(c, t, u, d):                                            # against the light, the number, the stamp
    a, b, e = T(14, "रोशनी") - .1, T(14, "नंबर") - .1, T(14, "मोहर") - .1; sky(c, (.98, .82, .46), (.86, .52, .22)); light(c, GLOW, 960, 430, 16, .9)
    for i in range(14):
        q = i * math.pi / 7 + t * .10; ray(c, 960, 430, math.degrees(q), 1500, 70, .16)
    k = pop(t, T(14) + .5); tkt(c, 960, 390, 1.70 * k, 2 * math.sin(t * 1.1), glow=0)
    if t > e:
        c.save(); c.translate(1290, 575); c.rotate(-.2); g = pop(t, e); c.scale(g, g); c.arc(0, 0, 96, 0, 7); c.set_source_rgba(.42, .10, .30, .80); c.set_line_width(12); c.stroke(); c.arc(0, 0, 70, 0, 7); c.set_line_width(5); c.stroke(); word(c, txt("स्टेशन", 44, "#6a1a4c", "#ffffff", 0), 0, 0); c.restore()
    if b < t < e:                                               # a magnifying glass on the number
        x = mix(780, 1100, ez(t, b, b + .8)); c.arc(x, 520, 118, 0, 7); c.set_source_rgba(.8, .93, 1, .28); c.fill_preserve(); c.set_source_rgb(.16, .12, .12); c.set_line_width(20); c.stroke(); c.move_to(x + 86, 606); c.line_to(x + 200, 730); c.set_line_width(36); c.set_line_cap(RND); c.stroke()
    for i, (s, w) in enumerate((("रोशनी", a), ("नंबर", b), ("मोहर", e))):
        g = pop(t, w); x = 420 + 540 * i
        if g > .03:
            chip(c, s, x, 835, g, (.10, .08, .07), 88); tick(c, x + 190, 828, 1.1 * g, (.10, .60, .28), ez(t, w + .25, w + .5))


@shot(15)
def b15(c, t, u, d):
    a = T(15, "बिलकुल") - .1; stn(c, t, u, d, lambda: man(c, VER, 1420, 1250, 1.44, t, "stun", Q.rest(t), col=OUTD, flip=True, look=(.6, 0)), (1.06, 1.14), 980, 570, 5); tkt(c, 620, 470, 1.35, -5 + 2 * math.sin(t * 1.3), glow=.5); stamp(c, "असली", 640, 520, t - T(15, "असली") + .05, -14, (.10, .55, .28), 210)


@shot(16)
def b16(c, t, u, d):                                            # out comes the pass, in goes the pass, and he buys
    p, l, w, b = T(16, "उसने") - .1, T(16, "देखा,") - .05, T(16, "वापस") - .1, T(16, "और ticket") - .1
    if t < p:
        q = ez(u, 0, 1.3); stn(c, t, u, 3, lambda: (tbl(c, 640, 965, .74, t), act(c, GOLU, 470, 930, .44, t, OUTD, **{**MOOD["happy"], **Q.rest(t)}), fig(c, MILK, mix(1900, 1040, q), 980 - 8 * abs(math.sin(t * 8)) * (q < 1), 1.42, t, 1)), (1.10, 1.16), 900, 600); chip(c, "शंभू दूधवाला", 1300, 230, pop(t, T(16, "शंभू") - .1), (.62, .34, .08), 120, "#ffffff", 3)
    else:
        q = ez(t, p, p + .4) * (1 - ez(t, w, w + .45)); g = ez(t, b, b + .4)
        def go():
            hold = (lambda s: (s.save(), s.scale(-1, 1), pass_(s, -40, -110, .42, -6), s.restore())) if q > .5 else (lambda s: (s.save(), s.scale(-1, 1), tkt(s, -40, -90, .40, 6), s.restore())) if g > .5 else None
            man(c, SHA, 1180, 1240, 1.44, t, "warm", Q.rest_n(t), {"arm_f": {"up": mix(10, 44, max(q, g)), "bend": mix(18, 96, max(q, g)), "shape": "fist" if hold else "open"}, "hold_f": hold}, col=OUTD, flip=True, look=(.5, .45 if t < w else 0), smile=.8); desk(c, t, 420, 1230, 1.7)
        stn(c, t, t - p, 5, go, (1.07, 1.17), 980, 570, 4); tkt(c, 620, 330, 1.1 * pop(t, T(16, "ख़रीद") - .1), -6, glow=.6)


@shot(17)
def b17(c, t, u, d):
    stn(c, t, u, d, lambda: man(c, VER, 760, 1300, 1.66, t, "stun", Q.rest_n(t), Q.give_f(t, lv(t)), say=17, col=OUTD, look=(.6, 0), brow=(14, -10)), (1.14, 1.24), 920, 550, 6); tt(c, "पास + TICKET?!", 132, 1420, 180, pop(t, T(17, "ticket?") - .1), 3, "#ffe27a", "#7a1010")


@shot(18)
def b18(c, t, u, d):
    a = T(18, "ये") - .1
    stn(c, t, u, d, lambda: (man(c, VER, 1540, 1240, 1.36, t, "doubt", Q.rest(t), col=OUTD, flip=True, look=(.6, 0)), man(c, SHA, 520, 1240, 1.44, t, "sly", Q.chest_n(SHA, t), Q.give_f(t, lv(t), -4), say=18, col=OUTD, look=(.6, 0), smile=1)), (1.06, 1.14), 960, 570, 4)


INKB = "#1c2f7a"


def page(c, t, k=1.0, y=0, rows=(), tilt=-2):
    """The open diary; rows = (words, y, moment, strike moment or None)."""
    c.save(); c.translate(960, 560 + y); c.rotate(math.radians(tilt)); c.scale(k, k); box(c, -760, -430, 1520, 860, 26, (.42, .20, .12), INK, 9); box(c, -725, -400, 1450, 800, 12, (.98, .95, .86), INK, 5, 0); g = cairo.LinearGradient(-90, 0, 90, 0)
    for p, a in ((0, 0), (.5, .28), (1, 0)):
        g.add_color_stop_rgba(p, .3, .2, .1, a)
    c.set_source(g); c.rectangle(-90, -400, 180, 800); c.fill()
    for i in range(9):
        c.rectangle(-690, -300 + 78 * i, 1380, 3); c.set_source_rgba(.25, .40, .65, .30); c.fill()
    for s, yy, w, x_ in rows:
        q = ez(t, w, w + .05 * len(s) + .25)
        if q > 0:
            i = txt(s, 104, INKB, "#ffffff", 0); W_ = i.get_width(); c.save(); c.rectangle(-W_ / 2 - 6, yy - 90, (W_ + 12) * q, 180); c.clip(); word(c, i, 0, yy); c.restore()
            if q < 1:                                           # the pen that writes
                c.save(); c.translate(-W_ / 2 + W_ * q, yy + 20); c.rotate(.5); c.rectangle(-9, -300, 18, 270); c.set_source_rgb(.10, .10, .14); c.fill(); c.move_to(-9, -30); c.line_to(9, -30); c.line_to(0, 0); c.close_path(); c.set_source_rgb(.80, .66, .30); c.fill(); c.restore()
            if x_ is not None:
                strike(c, -W_ / 2 - 20, W_ / 2 + 20, yy + 6, ez(t, x_, x_ + .45), 16)
    c.restore()


@shot(19)
def b19(c, t, u, d):
    a = T(19, "और लिखा...") - .1
    if t < a:
        stn(c, t, u, 3, lambda: man(c, VER, 800, 1240, 1.44, t, "firm", Q.rest_n(t), Q.hold_f(t, 1010, 230, lambda s: thing(s, DIARY, 70, -60, .95, 4)), col=OUTD, look=(.4, .6), lid=.25), (1.07, 1.15), 940, 570, 4)
    else:
        loc(c, "ticket:station", 960, 700, 1.3, None, 0, 9, .8); page(c, t, 1.0 + .03 * (t - a), 0, [("गाँव झूठ बोल रहा है।", -90, T(19, "गाँव") - .15, None)])


# ---------- 3. the miser and seven grains of sugar
def cup_(c, x, y, k, t):
    """A glass of tea."""
    c.save(); c.translate(x, y); c.scale(k, k); w, h = GLASS.get_width() / 2, GLASS.get_height() / 2; c.translate(-w / 2, -h); P.put(c, GLASS, .5); c.restore(); steam(c, t, x, y - 150 * k, .55 * k, 5)


@shot(20)
def c20(c, t, u, d):
    a = T(20, "इतने") - .15; b = T(20, "गिनकर") - .1
    if t < a:
        vil(c, t, u, 4, lambda: man(c, SETH, 760, 1240, 1.44, t, "firm", Q.belly_n(SETH, t), Q.rest_f(t), col=OUTD, look=(.5, 0), lid=.2), (1.05, 1.13), 940, 570, 4); chip(c, "सेठ जी", 1380, 230, pop(t, T(20, "सेठ") - .05), RED, 150, "#ffffff", 3); chip(c, "सबसे बड़े कंजूस", 1380, 430, pop(t, T(20, "सबसे") - .1), (.10, .08, .07), 96)
    else:
        w = t - a; loc(c, "ticket:village", 960, 700, 1.35, None, 0, 10, .85); cup_(c, 960, 985, 3.6, t); arm_(c, 1010, 300 + 6 * math.sin(t * 3), 1.9, 20, SETH, "fore_fist", 1200)
        for i in range(5):
            v = (t - (T(20, "चीनी") - .1) - i * .55)
            if 0 < v < .42:
                y = 390 + 900 * v * v + 160 * v; c.save(); c.translate(960, y); c.rotate(t * 5); c.rectangle(-13, -13, 26, 26); c.restore(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(.35, .30, .32); c.set_line_width(4); c.stroke()
        n = int(min(5, max(0, (t - T(20, "चीनी") + .1) / .55 + .3))); tt(c, str(n), 330, 1530, 420, 1 if n else 0, -3, "#ffe27a", "#7a1010")


@shot(21)
def c21(c, t, u, d):
    a, b, e = T(21, "छह...") - .05, T(21, "सात...") - .05, T(21, "बस!") - .05; n = "6" if t < b else "7"; g = T(21, "एक दाना") - .1
    vil(c, t, u, d, lambda: man(c, SETH, 640, 1250, 1.50, t, "firm" if t < e else "sly", Q.rest_n(t), Q.finger_f(t, lv(t)), say=21, col=OUTD, look=(.55, .1), lid=.15, smile=.6 if t > e else 0), (1.08, 1.18), 920, 560, 5); cup_(c, 1400, 1000, 2.2, t); tt(c, n if t < g else "7 + 1", 300, 1400, 330, pop(t, a if t < b else b if t < g else g), -3, "#ffe27a", "#7a1010")


@shot(22)
def c22(c, t, u, d):
    vil(c, t, u, d, lambda: (man(c, SETH, 1530, 1240, 1.34, t, "calm", Q.rest(t), col=OUTD, flip=True, look=(.6, 0)), man(c, VER, 520, 1240, 1.44, t, "angry", Q.hip_n(VER, t), Q.give_f(t, lv(t), -6), say=22, col=OUTD, look=(.65, 0))), (1.05, 1.13), 960, 570, 4)


@shot(23)
def c23(c, t, u, d):
    a = T(23, "पर चलाता...") - .1
    vil(c, t, u, d, lambda: man(c, SETH, 700, 1260, 1.54, t, "warm", Q.rest_n(t), Q.give_f(t, lv(t), 10 if t > a else 0), say=23, col=OUTD, look=(.55, 0), smile=.8), (1.10, 1.22), 910, 555, 6); chip(c, "काग़ज़: रेलवे", 1400, 260, pop(t, T(23, "रेलवे") - .1) * (1 if t < a + .2 else .8), BLUE, 100, "#ffffff", -3); tt(c, "पूरा गाँव!", 200, 1370, 560, pop(t, T(23, "पूरा") - .1), 3, "#ffe27a", "#7a1010")


@shot(24)
def c24(c, t, u, d):
    vil(c, t, u, d, lambda: man(c, VER, 780, 1290, 1.62, t, "happy", Q.belly_n(VER, t, 1), Q.give_f(t, lv(t)), say=24, col=OUTD, look=(.6, -.05), smile=1), (1.12, 1.22), 930, 550, 6)


@shot(25)
def c25(c, t, u, d):                                            # and the day turns brown
    a = T(25, "जब यहाँ") - .1
    def go():
        vil(c, t, u, d, lambda: man(c, SETH, 760, 1320, 1.70, t, "firm" if t < a else "sad", Q.rest_n(t), Q.finger_f(t, lv(t)) if t < a else Q.rest_f(t), say=25, col=OUTD, look=(.5, 0) if t < a else (.5, .35), tears=0), (1.16, 1.32), 910, 545, 7)
    q = ez(t, a, VO.span[25][1] + .3)
    old_(c, go, .5 * q) if q > .02 else go()
    c.set_source_rgba(1, .93, .78, ez(t, VO.span[25][1] + .35, VO.span[25][1] + .9)); c.paint()
