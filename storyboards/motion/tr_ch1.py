# Helpers of the truck story, then chapters 1 and 2: a year for one week's road, the tortoise driver, one small shoe. Runs inside truck_full.py.
from lottery_cast import QUEUE                                 # noqa
from machine_cast import OLDMAN, OLDWOMAN, COUPLE, LORRY       # noqa
from petrol_cast import LAUGHB, LAUGHG                         # noqa
from house_cast import ENG                                     # noqa
from truck_cast import *                                       # noqa

RAG, RAGB, CHA = AC.Actor(str(VU / "raghu.png"), RAGHU), AC.Actor(str(VU / "raghu.png"), RAGHUB), AC.Actor(str(VU / "chacha.png"), CHACHA)
RAD = Lady(str(A / "v5/suman.png"), SAVITRI)
for i_, w_ in enumerate((RAG, RAGB, CHA, RAD)):
    SEED[id(w_)] = 3 + 2 * i_
SUN_, NITE, EVE2, SHOP_, ROOMY = (1, .92, .75, .05), (.03, .05, .22, .34), (.75, .32, .08, .14), (.35, .20, .06, .08), (.45, .30, .10, .10)
LEN = 2231                                                      # the whole transport, in its own points


def wheel_(c, x, y, r, a):
    q = 2 * r / (WHEEL_.get_height() / 2); c.save(); c.translate(x, y); c.rotate(a); c.scale(q, q); c.translate(-WHEEL_.get_width() / 4, -WHEEL_.get_height() / 4); P.put(c, WHEEL_, .5); c.restore()


def truck_(c, x, y, k, t, go=0.0, load="cover", lamp=0.0, col=None, who=None, flip=False):
    """The transport, its bumper at x, the road at y, facing right. go: how far it has rolled, in points of the picture."""
    go = go / k

    def base():
        c.save(); c.translate(x, y); c.scale(-k if flip else k, k); x0, j = -LEN, 1.1 * math.sin(go * .05)
        for i in range(16):
            wheel_(c, x0 + 56 + 95 * i, -42, 42, go / 42 + i * .7)
        s = {"cover": COVER, "machine": MACHINE, "cut": CUTOPEN}.get(load)
        if s is not None:
            q = 1.80 if load == "cover" else 1.62; c.save(); c.translate(x0 + 770, -140 + j); c.scale(q, q); c.translate(-s.get_width() / 4, -s.get_height() / 2); P.put(c, s, .5); c.restore()
        c.save(); c.translate(x0, -228 + j); P.put(c, BED, .5); c.restore()
        if who:                                                 # the driver at his window
            c.save(); c.rectangle(-156, -336, 112, 100); c.clip(); c.set_source_rgb(.20, .16, .16); c.paint(); who(c); c.restore()
        c.save(); c.translate(-697, -373); P.put(c, CAB, .5); c.restore()
        for wx in (106, 258.6, 524.5):
            wheel_(c, wx - 697, -70, 69, go / 69 + wx)
        c.restore()
    s = -1 if flip else 1; shadow(c, x - 1100 * k * s, y - 3, 1120 * k, .4)
    tint(c, base, col) if col else base()
    if lamp:
        X = x - 24 * k * s; light(c, GLOW, X, y - 112 * k, 3.4 * k * lamp, .95); c.move_to(X, y - 120 * k); c.line_to(X + s * 900 * k, y - 200 * k); c.line_to(X + s * 900 * k, y + 10 * k); c.line_to(X, y - 96 * k); c.close_path(); g = cairo.LinearGradient(X, 0, X + s * 900 * k, 0); g.add_color_stop_rgba(0, 1, .94, .70, .45 * lamp); g.add_color_stop_rgba(1, 1, .94, .70, 0); c.set_source(g); c.fill()


def win(who, t, mood="calm", **q):
    """A face in the window of the cab."""
    return lambda c: act(c, who, -128, -94, .36, t, (0, 0, 0, 0), legs=False, sh=0, **{**MOOD[mood], **Q.rest(t), **q})


def pl(c, n, t, u, d, f=None, z=(1.04, 1.12), cx=960, cy=570, blur=0, k=1.0, rot=0):
    loc(c, "truck:" + n, cx, cy, mix(z[0], z[1], u / d), f, rot, blur, k)


def shoe_(c, x, y, k, a=0.0):
    """The little shoe hangs from x, y; a: how far it swings."""
    c.save(); c.translate(x, y); c.rotate(math.radians(a)); c.scale(k, k); c.translate(-SHOE_H.get_width() / 4, -4); P.put(c, SHOE_H, .5); c.restore()


def cabin(c, t, u, d, z=(1.05, 1.2), cx=950, cy=420, swing=5.0, glow=.0, night=0.0, shoe=1.0, f=None, blur=0):
    """The cab from the driver's seat, the shoe under the mirror."""
    def go():
        if glow:
            light(c, GLOW, 950, 340, 6, glow)
        if f:
            f()
        if shoe > .02:
            shoe_(c, 951, 216, .92 * shoe, swing * math.sin(t * 2.3))
    loc(c, "truck:cabin", cx, cy, mix(z[0], z[1], u / d), go, 0, blur)
    if night:
        dusky(c, night, (.02, .04, .18))


def walkers(c, t, items, v=1.0, col=None):
    """People who walk beside the transport: (figure, x, y, size)."""
    def go():
        for i, (s, x, y, k) in enumerate(items):
            fig(c, s, x, y - 8 * v * abs(math.sin(t * 5 + i * 1.4)), k, t, i, rot=1.2 * v * math.sin(t * 5 + i), sway=.3)
    tint(c, go, col) if col else go()


def turtle(c, x, y, k, t, walk=1.0):
    """A small tortoise that takes its time."""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.scale(k, k); s = lambda i: 10 * walk * math.sin(t * 3 + i * 1.6); out = lambda w=7: (c.set_source_rgb(*INK[:3]), c.set_line_width(w), c.stroke()); GR = (.45, .62, .30)
    for i, px in enumerate((-86, 62)):
        rr(c, px + s(i) - 24, -46, 48, 46, 16); c.set_source_rgb(*[v * .8 for v in GR]); c.fill_preserve(); out()
    for i, px in enumerate((-60, 90)):
        rr(c, px + s(i + 2) - 26, -50, 52, 50, 16); c.set_source_rgb(*GR); c.fill_preserve(); out()
    h = 6 * math.sin(t * 1.7); c.move_to(110, -60); c.curve_to(140, -70, 150, -110 + h, 172, -128 + h); c.curve_to(214, -150 + h, 236, -110 + h, 214, -86 + h); c.curve_to(190, -66 + h, 160, -52, 118, -36); c.close_path(); c.set_source_rgb(*GR); c.fill_preserve(); out(); c.arc(198, -114 + h, 6, 0, 7); c.set_source_rgb(.08, .06, .05); c.fill(); c.move_to(222, -96 + h); c.curve_to(212, -90 + h, 204, -90 + h, 196, -94 + h); out(4)
    c.move_to(-140, -40); c.curve_to(-140, -200, 130, -210, 140, -40); c.close_path(); c.set_source_rgb(.62, .44, .20); c.fill_preserve(); out(9)
    for px, py, r in ((-60, -96, 34), (10, -118, 40), (78, -90, 30)):
        for i in range(6):
            q = i * math.pi / 3 + .3; (c.move_to if i == 0 else c.line_to)(px + r * math.cos(q), py + r * .8 * math.sin(q))
        c.close_path(); c.set_source_rgb(.78, .60, .30); c.fill_preserve(); out(5)
    c.rectangle(-150, -52, 300, 20); c.set_source_rgb(.80, .64, .36); c.fill_preserve(); out(6); c.restore()


def km(c, x0, x1, y, q, s0="", s1="", col=(.90, .30, .12)):
    """A road from one point to another; q: how far we are."""
    c.set_line_cap(RND); c.move_to(x0, y); c.line_to(x1, y); c.set_source_rgb(.16, .13, .13); c.set_line_width(54); c.stroke(); n = int((x1 - x0) / 74)
    for i in range(n):
        c.rectangle(x0 + 18 + 74 * i, y - 4, 38, 8); c.set_source_rgb(.95, .92, .84); c.fill()
    if q > 0:
        c.move_to(x0, y); c.line_to(mix(x0, x1, q), y); c.set_source_rgb(*col); c.set_line_width(22); c.stroke()
    for x, s in ((x0, s0), (x1, s1)):
        c.arc(x, y, 34, 0, 7); c.set_source_rgb(1, .85, .35); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(8); c.stroke()
        if s:
            tt(c, s, 72, x, y + 96, 1, 0, "#ffffff", NOTEXT)


# ---------- 1. one week, one year
@shot(1)
def a1(c, t, u, d):                                             # it fills the road
    a = T(1, "74") - .15
    if t < a:
        x = mix(1420, 1840, min(1, u / 4.6)); pl(c, "highway", t, u, 5, lambda: truck_(c, x, 948, .78, t, x, who=win(RAG, t)), (1.03, 1.06), 960, 560); cap_card(c, "July 2019", u, 9, 330, 150, 110)
    else:
        w = t - a; x = 2900 + 300 * w; pl(c, "highway", t, w, 4, lambda: truck_(c, x, 925, 1.62, t, x), (1.02, 1.05), 960, 570); n = int(74 * ez(t, a, a + .9)); tt(c, f"{n} पहिये!", 240, 960, 260, pop(t, a), -3, "#ffe27a", "#7a1010")


@shot(2)
def a2(c, t, u, d):
    a = T(2, "इसे") - .1; b = T(2, "पूरा एक") - .1; paper(c, t, ((.14, .12, .10), (.36, .28, .18)))
    chip(c, "आम truck", 420, 170, pop(u, .02), BLUE, 90); fig(c, LORRY, 440 + 30 * math.sin(t), 540, .74, 0, 0, sway=0); tt(c, "7 दिन", 200, 420, 700, pop(t, T(2, "हफ़्ते") - .1), 0, "#ffffff", NOTEXT)
    if t > a:
        k = pop(t, a); chip(c, "ये truck", 1400, 170, k, RED, 90); truck_(c, 1400 + LEN * .20 * k, 520, .40 * k, t, 40 * t) if k > .05 else None; q = ez(t, b - .2, b + 1.1); tt(c, f"{int(365 * q)} दिन!" if q < 1 else "पूरा 1 साल!", 220, 1400, 720, pop(t, b - .2), -3, "#ffe27a", "#7a1010")


def wire_(c, x0, y0, x1, y1, lift=0.0, sag=70, px=.5, w=6):
    """An electric wire; lift: how far a pole pushes its middle up."""
    mx, my = mix(x0, x1, px), mix(y0, y1, px) + sag - lift
    if lift > sag * .4:
        c.move_to(x0, y0); c.curve_to(mix(x0, mx, .5), mix(y0, my, .5) + 26, mix(x0, mx, .8), my + 14, mx, my); c.curve_to(mix(mx, x1, .2), my + 14, mix(mx, x1, .5), mix(my, y1, .5) + 26, x1, y1)
    else:
        c.move_to(x0, y0); c.curve_to(mix(x0, x1, .33), my + sag * .3, mix(x0, x1, .67), my + sag * .3, x1, y1)
    c.set_source_rgb(.10, .09, .11); c.set_line_width(w); c.stroke(); return mx, my


def pole2(c, x, y, k):
    fig(c, EPOLE, x, y, k, 0, 0, sway=0)


def wirescene(c, t, x, lift, y=960, k=.66, man_=True, w2=0):
    """A wire over the village road and the load that is too high for it."""
    pole2(c, 1130, 700, .92); truck_(c, x, y, k, t, x)
    mx, my = wire_(c, 1130 - 66 * .92, 700 - 418 * .92, 1560 + 64 * 1.55, 1035 - 420 * 1.55, lift, 60, .42)
    if man_:
        c.move_to(1392, 1010); c.line_to(mx, my + 4); c.set_source_rgb(.34, .22, .12); c.set_line_width(15); c.set_line_cap(RND); c.stroke(); c.move_to(1392, 1010); c.line_to(mx, my + 4); c.set_source_rgb(.62, .44, .24); c.set_line_width(8); c.stroke(); fig(c, POLEMAN2, 1340, 1022, 1.12, t, 0, sway=.4)
    pole2(c, 1560, 1035, 1.55)


def _nopole():
    """The electrician without his short stick; the long one is drawn by hand."""
    a = cv2.imread(str(VU / "crew.png"), -1)[13:527, 63:235].copy(); m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(126, 0), (172, 0), (172, 92), (143, 92), (126, 92)])], 255); a[..., 3] = np.where(m > 0, 0, a[..., 3]); return P.surf(P.grow(a))


POLEMAN2 = _nopole()


@shot(3)
def a3(c, t, u, d):                                             # wires, trees, walls
    a, b = T(3, "पेड़") - .15, T(3, "दीवारें") - .15
    if t < a:
        q = ez(t, T(3, "तार") - .3, T(3, "उठाए") + .2); pl(c, "street", t, u, 3, lambda: wirescene(c, t, mix(900, 1180, ez(u, 0, 3)), 190 * q), (1.04, 1.14), 1180, 560)
    elif t < b:
        w = t - a; pl(c, "depot", t, w, 3, lambda: branchscene(c, t, 1560 + 90 * w, ez(t, a, a + .7)), (1.05, 1.12), 760, 560)
    else:
        w = t - b; q = ez(t, T(3, "तोड़ी") - .25, T(3, "तोड़ी") + .1); pl(c, "street", t, w, 3, lambda: (wall_(c, 1080, 1000, t, q), fig(c, HAMMERER, 780, 1010, 1.40, t, 0, sway=.3, rot=mix(-8, 14, q))), (1.05, 1.16), 1000, 600)
        flash(c, t - T(3, "तोड़ी"), .5, .12)


def branchscene(c, t, x, lift):
    """A branch that is held out of the way."""
    truck_(c, x, 1010, .80, t, x); c.save(); c.translate(120, 330); c.rotate(-.42 * lift); c.move_to(0, 0); c.curve_to(200, 40, 420, 60, 700, 150); c.set_source_rgb(*INK[:3]); c.set_line_width(40); c.set_line_cap(RND); c.stroke(); c.move_to(0, 0); c.curve_to(200, 40, 420, 60, 700, 150); c.set_source_rgb(.45, .32, .18); c.set_line_width(28); c.stroke()
    for i in range(26):
        px = 180 + 22 * i; py = 40 + .16 * (px - 180) + 34 * math.sin(i * 2.4); c.save(); c.translate(px, py + 3 * math.sin(t * 3 + i)); c.scale(1, .72); c.arc(0, 0, 44 + 12 * math.sin(i * 1.7), 0, 7); c.restore(); c.set_source_rgb(*((.40, .56, .16), (.32, .48, .13), (.48, .62, .22))[i % 3]); c.fill_preserve(); c.set_source_rgba(.14, .20, .06, .8); c.set_line_width(5); c.stroke()
    c.restore()


def wall_(c, x, y, t, brk=0.0, rows=7, cols=6, back=1.0, seed=0):
    """A garden wall of single bricks. brk: how far its near end has flown apart; back: how much of it has been built (0..1)."""
    w, h = 118, 50; n = 0; tot = rows * cols
    for j in range(rows):
        for i in range(cols):
            n += 1
            if n > back * tot + .01:
                return
            X, Y = x + w * i + (w / 2 if j % 2 else 0), y - h * (j + 1); loose = i < 3 + (j > 3) and brk > 0; r = 0.0
            if loose:
                q = brk * (1.2 + .5 * math.sin(i * 3.1 + j * 1.7)); X += (-120 + 90 * math.sin(i * 5 + j * 2.3)) * q; Y = min(y - 30 + 10 * math.sin(i + j), Y - 200 * q + 620 * q * q); r = q * 3 * math.sin(i * 2 + j)
            c.save(); c.translate(X + w / 2, Y + h / 2); c.rotate(r); v = 1 + .07 * math.sin(i * 2.7 + j * 1.9 + seed); rr(c, -w / 2 + 2, -h / 2 + 2, w - 4, h - 4, 5); c.set_source_rgb(.72 * v, .33 * v, .22 * v); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(5); c.stroke(); c.restore()


@shot(4)
def a4(c, t, u, d):
    k = pop(t, T(4, "भाई") - .1)
    pl(c, "street", t, u, d, lambda: (truck_(c, 1500 + 40 * u, 990, .62, t, 40 * u), fig(c, ROOFMAN, 470, 318, .52, t, 0, sway=.4), fig(c, ROOFMAN, 1500, 408, .50, t, 2, True, sway=.4), fig(c, AMAZED, 1590, 1040, 1.12, t, 1, True)), (1.03, 1.12), 960, 560); bubble(c, "भाई, rocket है क्या?", 900, 210, k, -1, 100) if k > .03 else None


@shot(5)
def a5(c, t, u, d):                                             # and a very small shoe
    a = T(5, "एक नन्हा") - .3; cabin(c, t, u, d, (1.05, 1.9), 950, mix(420, 330, ez(t, a, a + 1.5)), 6, .5 * ez(t, a, a + .6)); tt(c, "एक नन्हा जूता?", 150, 960, 815, pop(t, T(5, "जूता।") - .1) * (1 - ez(t, T(5, "और इस"), T(5, "और इस") + .2)), 0, "#ffffff", NOTEXT); dark(c, ez(t, VO.span[5][1] + .25, VO.span[5][1] + .6))


@shot(5, None, VO.span[5][1] + .6 - VO.span[5][0])
def a5t(c, t, u, d):                                            # title
    pl(c, "highway", t, u, d, lambda: truck_(c, 1700, 960, .74, t, 60 * u, who=win(RAG, t)), (1.04, 1.08), 960, 560, 2, .82); tt(c, "7 दिन का सफ़र...", 170, 960, 170, pop(u, .05), -2, "#ffffff", "#0c2038"); tt(c, "लगा पूरा 1 साल!", 230, 960, 390, pop(u, .35), -3, "#ffe27a", "#7a1010"); tt(c, "सच्ची घटना से प्रेरित", 70, 960, 540, pop(u, .8), 0, "#ffe9b0", NOTEXT)


# ---------- 2. the tortoise takes the job
@shot(6)
def b6(c, t, u, d):
    a = T(6, "इतना") - .1; b = T(6, "कछुआ।") - .1
    pl(c, "depot", t, u, d, lambda: man(c, RAG, 640, 1250, 1.50, t, "calm", Q.rest(t), col=SUN_, look=(.5, 0), smile=.4), (1.05, 1.16), 930, 565, 4); chip(c, "रघु", 1380, 200, pop(t, T(6, "रघु") - .05), (.62, .28, .10), 170, "#ffffff", 3); k = pop(t, b); tt(c, "“कछुआ”", 210, 1380, 450, k, -3, "#ffe27a", "#7a1010"); turtle(c, 1340 + 30 * (t - b), 830, 1.35 * k, t)


@shot(7)
def b7(c, t, u, d):
    pl(c, "depot", t, u, d, lambda: (fig(c, DRIVERS3, 1660, 1030, 1.50, t, 0, sway=1.6), man(c, MUK, 430, 1240, 1.42, t, "happy", Q.belly_n(MUK, t, 1), Q.give_f(t, lv(t), -2), say=7, col=SUN_, look=(.6, 0), smile=1)), (1.05, 1.13), 960, 570, 4)


@shot(8)
def b8(c, t, u, d):                                             # twenty years, not one scratch
    a = T(8, "20") - .1; b = T(8, "एक भी") - .1
    def go():
        c.save(); c.translate(1190, 1010); c.scale(1.62, 1.62); c.translate(-CAB.get_width() / 4, -CAB.get_height() / 2); P.put(c, CAB, .5); c.restore(); man(c, RAG, 330, 1240, 1.36, t, "calm", Q.rest(t), col=SUN_, look=(.7, 0), smile=.4)
    pl(c, "depot", t, u, d, go, (1.05, 1.14), 980, 580, 4); tt(c, "20 साल", 180, 720, 190, pop(t, a), -2, "#ffffff", NOTEXT); tt(c, "0 खरोंच", 220, 1390, 190, pop(t, b), 2, "#ffe27a", "#7a1010")
    if t > b:
        for i in range(5):
            q = abs(math.sin(t * 4 + i * 1.4)); star_(c, 900 + 150 * i, 560 + 110 * (i % 2), 38, q * ez(t, b, b + .3), 45 + t * 30, (1, 1, 1), (.7, .8, .9))


@shot(9)
def b9(c, t, u, d):                                             # what is this thing
    a, b, e = T(9, "एक मशीन।") - .15, T(9, "70") - .1, T(9, "दो") - .1
    def go():
        k = pop(t, a) if t > a else 0; y = mix(700, 1000, min(1, k)) if k else 0
        if k > .02:
            shadow(c, 1060, 998, 700, .4); fig(c, COVER, 1060, y, 2.05 * min(1.05, k), 0, 0, sway=0)
        fig(c, AMAZED, 260, 1010, .92, t, 0); act(c, RAG, 1800, 1010, .33, t, SUN_, **{**MOOD["calm"], **Q.rest(t), "flip": True})
        q = ez(t, e, e + .5)
        if q > 0:                                               # as high as two floors
            c.move_to(400, 1000); c.line_to(400, mix(1000, 372, q)); c.set_source_rgb(1, .88, .45); c.set_line_width(11); c.stroke(); [(c.move_to(370, yy), c.line_to(430, yy), c.stroke()) for yy in (1000, mix(1000, 372, q))]
    pl(c, "depot", t, u, d, go, (1.03, 1.10), 980, 580); chip(c, "70 टन", 1500, 170, pop(t, b), RED, 150, "#ffffff", 3); chip(c, "2 मंज़िल ऊँची", 420, 170, pop(t, e), BLUE, 110, "#ffffff", -3)


@shot(10)
def b10(c, t, u, d):
    a = T(10, "1,750") - .1; pl(c, "gate", t, u, d, None, (1.04, 1.14), 960, 540, 0, .82); chip(c, "अंतरिक्ष केंद्र", 960, 130, pop(t, T(10, "अंतरिक्ष") - .1), BLUE, 130); k = pop(t, a)
    if k > .03:
        km(c, 330, 1590, 860, ez(t, a, a + 1.4)); tt(c, "1,750 km", 220, 960, 700, k, -2, "#ffe27a", "#7a1010")


@shot(11)
def b11(c, t, u, d):                                            # the paper says five
    b = T(11, "5") - .1
    pl(c, "depot", t, u, d, lambda: man(c, SETH, 600, 1240, 1.44, t, "doubt", Q.rest_n(t), Q.hold_f(t, 1010, 190, lambda s: thing(s, CLIP_, 70, -120, 1.15, 5)), col=SUN_, look=(.45, .45), lid=.2), (1.06, 1.15), 940, 570, 5); tt(c, "रोज़ का", 130, 1420, 220, pop(t, T(11, "रोज़") - .1), 0, "#ffffff", NOTEXT); tt(c, "5 km?!", 300, 1420, 440, pop(t, b), 3, "#ffe27a", "#7a1010")


@shot(12)
def b12(c, t, u, d):
    a = T(12, "ये सज़ा") - .1
    pl(c, "depot", t, u, d, lambda: (fig(c, DRIVERS3, 1650, 1030, 1.50, t, 0, sway=1.6), man(c, MUK, 520, 1240, 1.44, t, "stun" if t < a else "happy", Q.rest_n(t), Q.give_f(t, lv(t)), say=12, col=SUN_, look=(.6, 0), smile=.9)), (1.06, 1.14), 950, 570, 4); stamp(c, "सज़ा!", 1560, 220, t - a, -9, RED, 170)


@shot(13)
def b13(c, t, u, d):                                            # everyone steps back, one stays
    a = T(13, "एक को") - .1; q = ez(u, .1, 1.4); spot(c, 960, 990, mix(900, 420, ez(t, a, a + .6)), .20)
    tint(c, lambda: [fig(c, s, mix(x, X, q), y - 30 * q, k * (1 - .12 * q), t, i, f_) for i, (s, x, X, y, k, f_) in enumerate(((DRIVERS3, 560, 330, 960, 1.35, False), (QUEUE[0], 1260, 1540, 960, 1.20, True), (QUEUE[4], 1420, 1730, 960, 1.15, True), (QUEUE[2], 1120, 1360, 960, 1.15, True)))], (.03, .03, .08, .35 + .35 * ez(t, a, a + .6))); act(c, RAG, 960, 1000, .56, t, (.05, .04, .10, .06), **{**MOOD["calm"], **Q.rest(t)})


@shot(14)
def b14(c, t, u, d):
    pl(c, "depot", t, u, d, lambda: man(c, RAG, 860, 1310, 1.74, t, "firm", Q.rest(t), say=14, col=SUN_, look=(.35, 0), smile=.2), (1.12, 1.24), 940, 550, 7)


@shot(15)
def b15(c, t, u, d):                                            # a girl is born that morning
    b = T(15, "मुनिया।") - .1
    pl(c, "yard", t, u, d, lambda: (fig(c, MUM_SIT, 860, 660, .92, t, 0, sway=.4), act(c, RAG, 1300, 960, .52, t, SUN_, **{**MOOD["warm"], **Q.rest(t), "flip": True, "look": (.5, .3)})), (1.08, 1.24), 960, 610); hearts(c, t, 900, 520, 7, 150, 420, 1.3); k = pop(t, b); chip(c, "मुनिया", 400, 210, k, (.80, .30, .42), 170, "#ffffff", -3)


@shot(16)
def b16(c, t, u, d):
    a = T(16, "और एक") - .1; b = T(16, "एक साल") - .1
    if t < a:
        pl(c, "street", t, u, 3, lambda: act(c, RAG, mix(1500, 820, ez(u, 0, 2.4)), 1000, .50, t, SUN_, **{**MOOD["warm"], **Q.rest(t), "flip": True, "near": (10 * math.sin(t * 7), 6), "far": (-10 * math.sin(t * 7), 6)}), (1.05, 1.12), 960, 600)
    else:
        w = t - a; pl(c, "street", t, w, 4, None, (1.10, 1.18), 960, 620, 9, .8); light(c, GLOW, 960, 560, 9, .6); thing(c, SHOEBOX, 960, 600, 2.5 * pop(t, a), 2 * math.sin(t * 1.5)); chip(c, "1 साल के बच्चे का", 960, 190, pop(t, b), (.80, .30, .42), 110)


@shot(17)
def b17(c, t, u, d):
    a = T(17, "मेरी") - .1
    pl(c, "yard", t, u, d, lambda: (man(c, RAD, 620, 1240, 1.44, t, "warm", Q.rest_n(t), Q.finger_f(t, .2) if t > a else Q.rest_f(t), say=17, col=SUN_, look=(.55, .35), smile=.45), fig(c, NEWBORN, 1330, 1020, 2.1, t, 0, sway=.4)), (1.07, 1.16), 950, 570, 4)


@shot(18)
def b18(c, t, u, d):
    a = T(18, "वादा।") - .1
    pl(c, "yard", t, u, d, lambda: man(c, RAG, 620, 1250, 1.50, t, "warm", Q.rest_n(t), {"arm_f": {"hand": (1190 + 3 * math.sin(t * 1.7), 40 + 4 * math.sin(t * 2.2)), "shape": "fist", "over": True}, "hold_f": lambda s: shoe_(s, 34, -8, 1.15, 5 * math.sin(t * 2.2))}, say=18, col=SUN_, look=(.55, .1), smile=.7), (1.08, 1.18), 930, 560, 5); chip(c, "पहला जन्मदिन", 1420, 230, pop(t, T(18, "पहले") - .1), (.80, .30, .42), 110, "#ffffff", 3); tt(c, "वादा।", 200, 1590, 480, pop(t, a), -3, "#ffe27a", "#7a1010")


@shot(19)
def b19(c, t, u, d):
    a = T(19, "टाँग") - .3; q = ez(t, a, a + .35); cabin(c, t, u, d, (1.10, 1.42), 950, 380, 14 * math.exp(-max(0, t - a) * .8), .45 * q, shoe=1 if t > a else 0)
    if t < a + .3:
        arm_(c, mix(1500, 1010, ez(t, a - .9, a)), 330, 1.8, 74, RAG, "fore_fist", 1200, (.60, .24, .13)); shoe_(c, mix(1470, 984, ez(t, a - .9, a)), 300, .92 * 1.3, 8 * math.sin(t * 3)) if t < a else None


@shot(20)
def b20(c, t, u, d):                                            # the sum of the journey
    pl(c, "highway", t, u, d, None, (1.05, 1.12), 960, 560, 8, .55); slate(c, 960, 500, 1.32 * pop(u, .02), t, (("1,750 km ÷ 5 km", "350 दिन", T(20, "यानी") - .1, "#8fd0ff"), ("पहला जन्मदिन", "365वाँ दिन", T(20, "जन्मदिन") - .1, "#ffb0c8"), ("घर पहुँचना", "15 दिन पहले!", T(20, "दो") - .1, "#8af0a8")), "रघु का हिसाब", 125)
