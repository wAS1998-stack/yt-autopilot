# Helpers of the story of the train counters, then chapters 1 to 3: twenty-eight notebooks, a walking timetable, a man with three phones. Runs inside train_full.py.
from lottery_cast import QUEUE                                 # noqa
from machine_cast import OLDMAN, OLDWOMAN, COUPLE, BANGLES     # noqa
from petrol_cast import LAUGHB, LAUGHG                         # noqa
import ticket_cast as TC
from ticket_cast import COACH, ENGINE_, VERMA, DRUMMER, CHEER5, DIARY, GRANNY, KIDS_   # noqa
from train_cast import *                                       # noqa

VT = A / "ticket"
SUR, DAD, DADB, SAH, BHI = (AC.Actor(str(VR / f), q) for f, q in (("suraj.png", SURAJ), ("dada.png", DADA), ("dada.png", DADAB), ("sahab.png", SAHAB), ("bhima.png", BHIMA)))
GOW, VER = AC.Actor(str(VR / "golu_w.png"), AC.GOLU), AC.Actor(str(VT / "verma.png"), VERMA)
for i_, w_ in enumerate((SUR, DAD, DADB, SAH, BHI, GOW, VER)):
    SEED[id(w_)] = 4 + 2 * i_
DAY_, NITE, SUNS, HOMEY, HALL_ = (1, .95, .85, .04), (.04, .06, .20, .24), (.80, .38, .10, .10), (.45, .30, .10, .12), (.60, .50, .40, .06)
_q = (Path(__file__).resolve().parent / "tk_ch1.py").read_text() if "Path" in globals() else open("tk_ch1.py").read()
exec(compile(_q[_q.index("WINS = "):_q.index("def tkt(")], "tk_ch1.py", "exec"), globals())                                                       # the train of the station story
PIL = {"pf_d": [[(221, 200), (291, 200), (291, 606), (320, 660), (322, 714), (178, 714), (184, 660), (208, 606), (221, 560)], [(1664, 200), (1743, 200), (1743, 600), (1764, 640), (1768, 690), (1645, 690), (1650, 640), (1664, 600)]],
       "pf_n": [[(222, 200), (300, 200), (300, 606), (322, 660), (326, 714), (188, 714), (194, 660), (214, 606), (222, 560)], [(1676, 200), (1756, 200), (1756, 600), (1768, 640), (1772, 690), (1646, 690), (1652, 640), (1676, 600)]],
       "village": [[(-20, -20), (720, -20), (720, 250), (706, 372), (652, 380), (644, 700), (-20, 760)]]}
PI_ = {}


def front_(n, blur=0, k=1.0):
    """The parts of a painting that stand before the rails: iron pillars, the house."""
    q = (n, blur, k)
    if q not in PI_:
        if len(PI_) > 4:
            PI_.pop(next(iter(PI_)))
        a = cv2.resize(cv2.imread(str(VR / f"{n}.png"))[..., :3], (2390, 1345), interpolation=cv2.INTER_CUBIC); a = cv2.addWeighted(a, 1.4, cv2.GaussianBlur(a, (0, 0), 1.8), -.4, 0)
        a = cv2.GaussianBlur(a, (0, 0), blur) if blur else a; a = cv2.convertScaleAbs(a, alpha=k) if k != 1 else a
        m = np.zeros(a.shape[:2], np.uint8); [cv2.fillPoly(m, [np.int32(np.array(p) * 1.25)], 255, cv2.LINE_AA) for p in PIL[n]]; PI_[q] = P.surf(np.dstack([a, cv2.GaussianBlur(m, (0, 0), max(1.0, blur))]))
    return PI_[q]


def pl(c, n, t, u, d, f=None, z=(1.04, 1.12), cx=960, cy=560, blur=0, k=1.0, back=None, rot=0):
    """A place of this film. back: the train, on the rails behind the pillars or the house."""
    m = n if ":" in n else "train:" + n

    def go():
        if back:
            c.save(); c.rectangle(-60, -60, 2100, 1300) if n != "village" else c.rectangle(560, -60, 1500, 1300); c.clip(); back(); c.restore(); c.save(); c.scale(.8, .8); c.set_source_surface(front_(n, blur, k), 0, 0); c.paint(); c.restore()
        if f:
            f()
    loc(c, m, cx, cy, mix(z[0], z[1], min(1.25, u / max(.1, d))), go, rot, blur, k)


REDT, GRNT = (.70, .10, .06, .42), (.10, .42, .16, .40)


def tr1(c, x, t, go=1.0, n=3, k=1.50, col=None, lit=0.0, y=672, folk=1.0, flip=False):
    """A train at the platform edge, its nose at x."""
    train_(c, x, y, k, t, n, go, lit, lit, folk * (1 if lit else 0), flip, col)


def CARD(c):
    """The blue ribbon and the white card on the chest, in the places of Suraj's drawing."""
    for g_, w in ((INK[:3], 15), ((.12, .28, .60), 9)):
        c.move_to(612, 92); c.curve_to(616, 190, 634, 250, 644, 292); c.curve_to(654, 250, 672, 190, 672, 92); c.set_source_rgb(*g_); c.set_line_width(w); c.stroke()
    box(c, 606, 290, 78, 104, 8, (.97, .97, .95), INK, 5, .3); c.rectangle(606, 296, 78, 22); c.set_source_rgb(.12, .30, .62); c.fill(); c.rectangle(618, 328, 26, 32); c.set_source_rgb(.72, .52, .38); c.fill(); [(c.rectangle(650, 330 + 11 * i, 26, 4), c.set_source_rgba(.2, .2, .25, .6), c.fill()) for i in range(3)]


def CARDG(c):
    """The same card for Golu."""
    c.save(); c.translate(38, 30); CARD(c); c.restore()


def sur(c, x, y, k, t, mood, *arms, card=True, **q):
    man(c, SUR, x, y, k, t, mood, *arms, **({"front": CARD} if card else {}), **q)


def idcard(c, x, y, k=1.0, rot=0, good=False, glow=0.0):
    """A big identity card: the real one, or the one with the wrong letter."""
    if k < .03:
        return
    if glow:
        light(c, GLOW, x, y, 4.4 * k, glow)
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k); box(c, -300, -200, 600, 400, 26, (.98, .97, .93) if good else (.93, .95, .99), INK, 9); box(c, -300, -200, 600, 108, 26, (.52, .08, .10) if good else (.14, .34, .70), INK, 7, 0); word(c, txt("RAILWAY" if good else "RAILWEY", 88, "#ffffff", "#140a0a", 5), 0, -142)
    box(c, -264, -66, 170, 206, 10, (.80, .84, .88), INK, 6, 0); c.arc(-179, 6, 40, 0, 7); c.set_source_rgb(.62, .42, .30); c.fill(); c.save(); c.rectangle(-261, -63, 164, 200); c.clip(); c.arc(-179, 140, 74, 0, 7); c.set_source_rgb(.10, .10, .13) if good else c.set_source_rgb(.95, .95, .95); c.fill(); c.restore()
    word(c, txt("Ticket Checker" if good else "Trainee", 50 if good else 58, "#1b1410", "#ffffff", 0), 102, -36); lines_(c, -60, 20, 310, 3, 40, .34)
    for g_, w in ((.9, 9), (.9, 4)):
        c.arc(200, 128, 46 if w == 9 else 32, 0, 7); c.set_source_rgba(*((.70, .10, .10) if good else (.30, .16, .62)), g_); c.set_line_width(w); c.stroke()
    c.restore()


def letter_(c, x, y, k=1.0, rot=0, head="JOINING LETTER", last=None, q=1.0, col="#14305e"):
    """A sheet with a grand heading; last: the small line at the bottom."""
    if k < .03:
        return
    def go(s):
        word(s, txt(head, 82, col, "#ffffff", 0), 0, -330); s.rectangle(-270, -268, 540, 6); s.set_source_rgb(.72, .55, .16); s.fill(); lines_(s, -290, -220, 580, 7, 54, .30); s.arc(200, 250, 66, 0, 7); s.set_source_rgba(.72, .12, .10, .85); s.set_line_width(9); s.stroke(); star_(s, 200, 250, 34, 1, -90, (.80, .20, .16), (.6, .1, .1))
        if last:
            word(s, txt(last, 46, "#7a1010", "#ffffff", 0), 0, 372, q)
    sheet_(c, x, y, k, rot, 700, 860, go)


def num_(c, s, x, y, k, col="#ffe27a", size=300, rot=-3):
    tt(c, str(s), size, x, y, k, rot, col, "#7a1010")


# ---------- 1. twenty-eight notebooks
@shot(1)
def a1(c, t, u, d):
    a, b = T(1, "गले") - .15, T(1, "और हाथ") - .15
    if t < a:
        X = mix(300, 3600, min(1, u / 7.5)); pl(c, "pf_d", t, u, 6, lambda: (tint(c, lambda: fig(c, B5_WRITE, 1290, 985, 1.45, t, 0, sway=.3), DAY_), tint(c, lambda: fig(c, S_WRITE, 700, 1030, 1.55, t, 1, sway=.4), DAY_)), (1.03, 1.12), 960, 580, back=lambda: tr1(c, X, t, 1, 3, 1.5)); chip(c, "28 नौजवान", 1330, 190, pop(t, T(1, "28") - .1), BLUE, 130, "#ffffff", -3)
    elif t < b:
        w = t - a; pl(c, "pf_d", t, w, 3, lambda: sur(c, 760, 1290, 1.80, t, "calm", Q.rest(t), col=DAY_, look=(.6, -.1), smile=.5), (1.16, 1.30), 930, 640, 7)
    else:
        w = t - b; pl(c, "pf_d", t, w, 3, None, (1.3, 1.4), 960, 640, 10, .8); k = pop(t, b); thing(c, DIARY, 960, 560, 2.7 * k, -4 + 2 * math.sin(t * 1.4)); arm_(c, 1290, 760, 1.7, 118, SUR, "fore_fist", 1200)


@shot(2)
def a2(c, t, u, d):                                             # their work: to count trains
    a = T(2, "train") - .1; b = T(2, "कौन सी आई।") - .1; X = 1500 + 760 * max(0, t - T(2) + .5); n = max(0, int((t - a) * 2.1)) if t > a else 0
    pl(c, "pf_d", t, u, d, lambda: tint(c, lambda: (fig(c, B5_WRITE, 420, 1010, 1.40, t, 0, sway=.3)), DAY_), (1.05, 1.14), 960, 560, back=lambda: tr1(c, X, t, 1, 3, 1.5, REDT)); tt(c, "नौकरी: TRAIN गिनो!", 160, 960, 170, pop(t, a), -2, "#ffe27a", "#7a1010")
    for i, (s, w, col) in enumerate((("कौन सी आई", "कौन सी आई।", GREEN), ("कौन सी गई", "कौन सी गई।", BLUE), ("कितने डिब्बे", "कितने", GOLD), ("रोज़ 8 घंटे", "रोज़", RED))):
        chip(c, s, 1330 + 60 * (i % 2), 372 + 168 * i, pop(t, T(2, w) - .1), col, 96, "#ffffff", (-2, 2, -2, 2)[i])


@shot(3)
def a3(c, t, u, d):                                             # what every home had paid
    a, b, e = T(3, "किसी ने") - .1, T(3, "माँ") - .15, T(3, "हर घर") - .1
    if t < b:
        pl(c, "ticket:field", t, u, 4, lambda: (fig(c, OLDMAN, 700, 960, 1.35, t, 0), box(c, 1120, 520, 420, 210, 14, (.62, .42, .22), INK, 8) if t > a else None, word(c, txt("ज़मीन", 84, "#ffffff", "#2a1408", 6), 1330, 584, pop(t, a)), word(c, txt("बिक गई", 92, "#ffe27a", "#2a1408", 6), 1330, 674, pop(t, T(3, "बेची") - .05)), [(c.rectangle(x, 726, 18, 190), c.set_source_rgb(.40, .26, .13), c.fill()) for x in (1170, 1470)] if t > a else None), (1.04, 1.12), 960, 580)
    elif t < e:
        w = t - b; paper(c, t, ((.16, .06, .10), (.40, .16, .24))); light(c, GLOW, 960, 540, 10, .7); k = pop(t, b); thing(c, BANGLES, 960, 540, 2.6 * k, 4 * math.sin(t * 2)); tt(c, "माँ के कंगन", 160, 960, 900, k, 0, "#ffffff", NOTEXT)
    else:
        w = t - e; pl(c, "village", t, w, 3, None, (1.05, 1.12), 960, 560, 6, .7)
        for i in range(14):
            k = pop(t, e + .06 * i); note_(c, 240 + 240 * (i % 7), 470 + 230 * (i // 7) + 34 * math.sin(i * 1.9), .98 * k, (-7, 5, -3, 8, -6, 4, -8)[i % 7], "₹500")
        tt(c, "हर घर से... लाखों!", 190, 960, 190, pop(t, T(3, "लाखों") - .1), -2, "#ffe27a", "#7a1010")


@shot(4)
def a4(c, t, u, d):                                             # somebody looks closer
    a = T(4, "और बस") - .1
    pl(c, "pf_d", t, u, d, lambda: (tint(c, lambda: fig(c, B5_WRITE, 1500, 960, 1.12, t, 0, sway=.3), DAY_), man(c, BHI, 620, 1270, 1.60, t, "doubt", Q.rest_n(t), Q.rest_f(t) if t < a else Q.chest_n(BHI, t), col=DAY_, look=(.8, .05), lid=.22)), (1.06, 1.22), 900, 575, 3)


@shot(5)
def a5(c, t, u, d):
    pl(c, "pf_d", t, u, d, lambda: man(c, BHI, 760, 1300, 1.74, t, "doubt", Q.rest_n(t), Q.give_f(t, lv(t) * .7), say=5, col=DAY_, look=(.5, 0)), (1.12, 1.24), 930, 560, 7)


@shot(6)
def a6(c, t, u, d):                                             # and twenty-eight homes lose their sleep
    a = T(6, "28") - .1; sky(c, (.02, .03, .09), (.07, .09, .20)); c.arc(1600, 190, 58, 0, 7); c.set_source_rgb(.95, .95, 1); c.fill()
    for i in range(28):
        x = 140 + 250 * (i % 7) + 60 * ((i // 7) % 2); y = 420 + 170 * (i // 7); s = .82 + .09 * (i // 7); k = pop(t, T(6) + .02 * i); on = .35 + .65 * ez(t, a + .05 * (i * 5 % 28), a + .05 * (i * 5 % 28) + .12)
        c.save(); c.translate(x, y); c.scale(s * k, s * k); c.move_to(-86, 0); c.line_to(0, -72); c.line_to(86, 0); c.close_path(); c.set_source_rgb(.20, .13, .16); c.fill_preserve(); c.set_source_rgb(.03, .03, .05); c.set_line_width(5); c.stroke(); c.rectangle(-68, 0, 136, 78); c.set_source_rgb(.12, .11, .18); c.fill_preserve(); c.stroke(); c.rectangle(-24, 18, 48, 38); c.set_source_rgb(on * .98, on * .76, on * .30 + .04); c.fill_preserve(); c.stroke(); c.restore()
        if on > .9:
            light(c, GLOW, x, y + 38 * s, 1.4, .5)
    tt(c, "28 घर", 200, 960, 190, pop(t, a), -2, "#ffffff", NOTEXT); dark(c, ez(t, VO.span[6][1] + .25, VO.span[6][1] + .6))


@shot(6, None, VO.span[6][1] + .6 - VO.span[6][0])
def a6t(c, t, u, d):                                            # title
    pl(c, "pf_n", t, u, d, None, (1.03, 1.10), 960, 540, 2, .85, back=lambda: tr1(c, 2300 + 260 * u, t, 1, 3, 1.5, None, 1)); tt(c, "नौकरी: TRAIN गिनो!", 190, 960, 330, pop(u, .05), -2, "#ffe27a", "#7a1010"); tt(c, "वो नौकरी, जो थी ही नहीं...", 120, 960, 560, pop(u, .5), 0, "#ffffff", "#0c2038"); tt(c, "सच्ची घटना से प्रेरित", 70, 960, 740, pop(u, .9), 0, "#ffe9b0", NOTEXT)


# ---------- 2. a walking timetable
def vtr(c, x, t, go=1.0, n=6, k=.40):
    train_(c, x, 583, k, t, n, go, .8, .6, 0)


@shot(7)
def b7(c, t, u, d):
    a = T(7, "और दिमाग़") - .1
    pl(c, "village", t, u, d, lambda: man(c, SUR, 1130, 1260, 1.48, t, "calm", Q.rest_n(t), Q.finger_f(t, .3) if t > a else Q.rest_f(t), col=SUNS, look=(.4, -.1), smile=.6, lid=.1), (1.05, 1.15), 1050, 580, 3, back=lambda: vtr(c, 500 + 620 * u, t)); chip(c, "सूरज, 22 साल", 390, 130, pop(t, T(7, "सूरज।") - .05), GOLD, 112, "#ffffff", -3)
    for i, (s, x, y) in enumerate((("5:12", 1500, 150), ("6:40", 1720, 290), ("9:05", 1480, 330), ("12:25", 1740, 470), ("17 डिब्बे", 700, 350), ("22 डिब्बे", 620, 540))):
        chip(c, s, x, y + 7 * math.sin(t * 2 + i), pop(t, a + .12 + .13 * i), (BLUE, GREEN, RED, GOLD, (.42, .16, .40), BLUE)[i], 88, "#ffffff", (-4, 4, 3, -4, 3, -3)[i])


@shot(8)
def b8(c, t, u, d):
    pl(c, "village", t, u, d, lambda: (fig(c, LAUGHB[0], 1180, 1000, 1.20, t, 2), man(c, SUR, 1600, 1240, 1.30, t, "calm", Q.rest(t), col=SUNS, flip=True, look=(.6, 0)), man(c, MUK, 520, 1240, 1.42, t, "happy", Q.hip_n(MUK, t), Q.give_f(t, lv(t), -4), say=8, col=SUNS, look=(.6, 0), smile=1)), (1.05, 1.13), 960, 575, 3)


@shot(9)
def b9(c, t, u, d):                                             # quick and exact
    m = [(T(9) - .05, "5:12"), (T(9, "सत्रह") - .1, "17 डिब्बे"), (T(9, "तीन") - .1, "+3 मिनट late")]
    pl(c, "village", t, u, d, lambda: man(c, SUR, 640, 1250, 1.50, t, "calm", Q.rest_n(t), Q.finger_f(t, lv(t)), say=9, col=SUNS, look=(.6, 0), smile=.5), (1.07, 1.16), 940, 570, 4)
    for i, (w, s) in enumerate(m):
        chip(c, s, 1400, 260 + 210 * i, pop(t, w), (BLUE, GREEN, RED)[i], 150, "#ffffff", (-3, 2, -2)[i])


def clockf(c, x, y, r, h, m, s=None, flip=False):
    """The station clock with real hands."""
    k = r / 87; thing(c, SCLOCK, x + (25.1 if flip else -25.1) * k, y - 59.2 * k, k, 0, flip); k = r / 168
    for a, L_, w in ((h * 30 + m / 2, .52, 13), (m * 6, .76, 9)) + (((s * 6, .80, 4),) if s is not None else ()):
        q = math.radians(a); c.move_to(x - .10 * r * math.sin(q), y + .10 * r * math.cos(q)); c.line_to(x + L_ * r * math.sin(q), y - L_ * r * math.cos(q)); c.set_source_rgb(*((.80, .10, .08) if w == 4 else INK[:3])); c.set_line_width(w * k); c.set_line_cap(RND); c.stroke()
    for i in range(12):
        q = math.radians(30 * i); c.move_to(x + .86 * r * math.sin(q), y - .86 * r * math.cos(q)); c.line_to(x + .95 * r * math.sin(q), y - .95 * r * math.cos(q)); c.set_source_rgb(*INK[:3]); c.set_line_width((8 if i % 3 == 0 else 4) * k); c.stroke()
    c.arc(x, y, 9 * k, 0, 7); c.fill()


@shot(10)
def b10(c, t, u, d):
    m = 14.2 + .8 * min(1, u / max(.1, d - .3)); pl(c, "village", t, u, d, lambda: man(c, MUK, 1500, 1240, 1.38, t, "doubt", Q.rest(t), col=SUNS, flip=True, look=(-.2, -.5)), (1.06, 1.12), 960, 570, 5, .9); clockf(c, 760, 600, 230, 5, m, (m * 60) % 60)


@shot(11)
def b11(c, t, u, d):                                            # one, two, three ... seventeen
    a = T(11) - 1.35; q = (t - a) / 3.4; n = max(0, min(17, int(q * 17.9))); pl(c, "village", t, u, d, None, (1.6, 1.6), 1250, 560, 7, .85)
    c.save(); W_ = 1078 * 1.62; s = (t - a) * W_ * 17.9 / 3.4 if q < 1 else W_ * 17.9
    for i in range(-1, 3):
        x = (s % W_) + W_ * (i - 1); j = int(s // W_) - (i - 1)
        if q < 1.0 and 0 <= j <= 17:
            thing(c, COACH if j else ENGINE_, x + W_ / 2, 620 + 2 * math.sin(t * 40 + i), 1.62)
    c.restore()
    if 0 < q:
        num_(c, n if q < 1 else 17, 960, 215, 1 + .12 * max(0, 1 - ((q * 17.9) % 1) * 3) if q < 1 else pop(t, T(11, "सत्रह") - .05), "#ffffff" if q < 1 else "#8af0a8", 380)
    if q >= 1:
        tick(c, 1290, 215, 2.6, (.10, .60, .28), ez(t, T(11, "एक कम") - .1, T(11, "एक कम") + .3)); man(c, SUR, 960, 1330, 1.40, t, "calm", Q.rest(t), col=SUNS, look=(.4, 0), smile=.8)


@shot(12)
def b12(c, t, u, d):                                            # one dream
    a = T(12, "पर सूरज") - .1; b = T(12, "railway") - .15
    if t < a:
        pl(c, "village", t, u, 2.4, lambda: (fig(c, LAUGHB[0], 700, 1010, 1.40, t, 1), fig(c, LAUGHG[0], 1010, 1010, 1.36, t, 2), fig(c, QUEUE[2], 1300, 1010, 1.30, t, 3), act(c, SUR, 1660, 1000, .50, t, SUNS, **{**MOOD["sad"], **Q.rest(t), "flip": True})), (1.05, 1.10), 1000, 590)
    else:
        w = t - a; pl(c, "village", t, w, 5, lambda: act(c, SUR, 860, 1010, .62, t, (.30, .12, .08, .22), **{**MOOD["warm"], **Q.rest(t), "look": (.8, -.3)}), (1.06, 1.18), 1060, 580, back=lambda: vtr(c, 620 + 420 * w, t)); k = pop(t, b); think(c, 1380, 330, k, lambda: thing(c, COATB, 0, 0, 1.15, 2 * math.sin(t * 2)), 960, 470, 230) if k > .03 else None


@shot(13)
def b13(c, t, u, d):                                            # three times, and each time by a hair
    a = T(13, "तीनों") - .1; paper(c, t, ((.10, .12, .20), (.24, .28, .44)))
    for i in range(3):
        k = pop(t, T(13) + .1 + .22 * i); w = a + .25 + .28 * i
        sheet_(c, 420 + 540 * i, 430, k, (-4, 2, 5)[i], 430, 580, lambda s, i=i: (word(s, txt(f"परीक्षा {i + 1}", 78, "#1b2a5a", "#ffffff", 0), 0, -215), lines_(s, -165, -130, 330, 7, 48))); stamp(c, ("-3 number", "-2 number", "-4 number")[i], 420 + 540 * i, 510, t - w, -12 + 6 * i, RED, 92)
    tt(c, "फिर रह गया...", 124, 960, 860, pop(t, T(13, "रह") - .1), 0, "#ffffff", NOTEXT)


@shot(14)
def b14(c, t, u, d):                                            # a knock on the door
    a, b, e, g = T(14, "फ़ौजी") - .15, T(14, "उम्र") - .1, T(14, "सीने") - .1, T(14, "और ज़बान") - .1
    if t < a:
        j = 5 * math.sin(t * 50) * max(0, 1 - ((t - T(14, "दरवाज़ा")) % .32) * 6) if t > T(14, "दरवाज़ा") - .05 else 0; pl(c, "home_in", t, u, 5, lambda: act(c, SUR, 520, 1010, .54, t, HOMEY, **{**MOOD["calm" if t < T(14, "दरवाज़ा") else "stun"], **Q.rest(t), "look": (.7, 0)}), (1.05, 1.20), 900 + j, 560); [tt(c, "ठक!", 130, 1230 + 60 * i, 300 + 110 * i, pop(t, T(14, "दरवाज़ा") + .05 + .3 * i), 6, "#ffffff", "#7a1010") for i in range(2)]
    elif t < e:
        w = t - a; pl(c, "village", t, w, 4, lambda: (light(c, GLOW, 960, 520, 10, .3), act(c, DAD, 960, 1015, .66, t, SUNS, **{**MOOD["firm"], **Q.rest(t), "look": (.3, 0), "smile": .3})), (1.06, 1.16), 1000, 580); chip(c, "फ़ौजी दादा", 440, 200, pop(t, a), (.20, .26, .12), 130, "#ffffff", -3); chip(c, "78 साल", 440, 400, pop(t, b), GOLD, 110, "#ffffff", 2)
    else:
        w = t - e; pl(c, "village", t, w, 3, lambda: man(c, DAD, 700, 1330, 1.94, t, "firm", Q.rest(t), col=SUNS, look=(.4, 0), smile=.3), (1.10, 1.24), 960, 640, 7); k = 1 - ez(t, g, g + .2); star_(c, 1010, 800, 44, abs(math.sin(t * 5)) * k, 45, (1, 1, 1), (.9, .8, .4)); star_(c, 1075, 830, 34, abs(math.sin(t * 5 + 1)) * k, 45, (1, 1, 1), (.9, .8, .4)); tt(c, "सिर्फ़ सच", 190, 1440, 360, pop(t, g + .2), 3, "#ffe27a", "#1a3010")


@shot(15)
def b15(c, t, u, d):
    pl(c, "home_in", t, u, d, lambda: (man(c, SUR, 1620, 1240, 1.34, t, "greed" if t > T(15, "Railway") else "calm", Q.rest(t), col=HOMEY, flip=True, look=(.6, 0), smile=.8), man(c, DAD, 540, 1240, 1.44, t, "warm", Q.chest_n(DAD, t) if t > T(15, "मैं") else Q.rest_n(t), Q.give_f(t, lv(t), -6), say=15, col=HOMEY, look=(.6, 0), smile=.5)), (1.05, 1.14), 960, 570, 4)


@shot(16)
def b16(c, t, u, d):
    a = T(16, "छह") - .1; sky(c, (.05, .05, .08), (.12, .10, .13)); q = max(0, 1 - (t - a) * 5) if t > a else 0; shake(c, t, 14 * q) if q else None; tt(c, "₹6,00,000", 330, 960, 540, pop(t, a), -2, "#ffe27a", "#7a1010"); tt(c, "क़ीमत?", 170, 960, 240, pop(u, .05), 0, "#ffffff", NOTEXT)


@shot(17)
def b17(c, t, u, d):
    pl(c, "home_in", t, u, d, None, (1.08, 1.16), 960, 560, 8, .55); r = [(T(17) - .1, "ज़मीन", "₹4,00,000", "#8af0a8"), (T(17, "एक लाख") - .1, "माँ के कंगन", "₹1,20,000", "#ffb0c8"), (T(17, "और अस्सी") - .1, "उधार", "₹80,000", "#ff9d7a")]; slate(c, 960, 500, 1.34 * pop(u, .02), t, [(b, s, w, col) for w, b, s, col in r], "₹6,00,000 कहाँ से?", 125)


@shot(18)
def b18(c, t, u, d):                                            # the bracelets can come later
    a = T(18, "तू") - .1; b = T(18, "काला") - .1
    pl(c, "home_in", t, u, d, lambda: (man(c, SUR, 1600, 1240, 1.36, t, "sad", Q.rest(t), col=HOMEY, flip=True, look=(.6, .1), tears=1 if t > a else 0), man(c, SAV, 560, 1240, 1.42, t, "warm", Q.chest_n(SAV, t), Q.give_f(t, lv(t), -4), say=18, col=HOMEY, look=(.6, 0), smile=.6, tears=1 if t > b else 0)), (1.06, 1.16), 960, 570, 4); k = pop(t, b); light(c, GLOW, 1060, 300, 5 * k, .6); thing(c, COATB, 1060, 300, 1.0 * k, 3 * math.sin(t * 2))


# ---------- 3. a man with three phones
def pcell(c, x, y, k, rot, ring=0.0, t=0.0):
    c.save(); c.translate(x + ring * 4 * math.sin(t * 60), y); c.rotate(math.radians(rot)); c.scale(k, k); cell(c, 1.0); c.restore()


def two_ph(n):
    """One or two ringing phones in a fist."""
    def f(s):
        for i in range(n):
            s.save(); s.rotate(math.radians((-10, 16)[i] if n > 1 else -6)); s.translate((-16, 30)[i] if n > 1 else 0, -70); s.scale(.92, .92); cell(s, 1.0); s.restore()
    return f


@shot(19)
def c19(c, t, u, d):
    a, b, e = T(19, "महँगा") - .1, T(19, "चमकते") - .1, T(19, "और दो") - .1
    if t < a:
        q = ez(u, 0, 1.4); pl(c, "office_out", t, u, 3, lambda: (thing(c, WCAR, mix(-700, 700, q), 985 - 101, 1.0), act(c, SAH, 1260, 1000, .60 * pop(t, T(19, "साहब।") - .3), t, DAY_, **{**MOOD["sly"], **Q.hip_n(SAH, t), **Q.rest_f(t)}) if t > T(19, "साहब।") - .3 else None), (1.05, 1.12), 960, 580)
    elif t < b:
        w = t - a; pl(c, "office_out", t, w, 2.4, lambda: man(c, SAH, 800, 1290, 1.70, t, "sly", Q.chest_n(SAH, t), Q.rest_f(t), col=DAY_, look=(.4, 0), lid=.2, smile=.8), (1.14, 1.22), 930, 560, 7)
    elif t < e:
        w = t - b; pl(c, "office_out", t, w, 2.4, lambda: act(c, SAH, 760 + 60 * w, 1000, 1.90, t, DAY_, **{**MOOD["sly"], **run(760, 1240, b - .2, b + 2.6, t, 1.9, 15.0)[1], **Q.rest(t)}), (1.05, 1.08), 960, 620, 3); [star_(c, 860 + 330 * i, 880, 60, abs(math.sin(t * 6 + i)), 45, (1, 1, 1), (.8, .7, .5)) for i in range(2)]
    else:
        w = t - e; pl(c, "office_out", t, w, 3, lambda: man(c, SAH, 900, 1295, 1.52, t, "greed", {"arm_n": {"up": -12, "bend": 118, "shape": "fist"}, "hold_n": two_ph(1)}, {"arm_f": {"up": 40, "bend": 96, "shape": "fist"}, "hold_f": two_ph(2)}, col=DAY_, look=(.3, 0), smile=.9), (1.08, 1.16), 930, 570, 6)
        tt(c, "2 हाथ, 3 phone!", 140, 960, 100, pop(t, T(19, "तीन") - .1), -2, "#ffe27a", "#7a1010")


@shot(20)
def c20(c, t, u, d):                                            # a clue nobody hears
    a, b = T(20, "और हाँ...") - .1, T(20, "अंदर") - .1
    pl(c, "office_out", t, u, d, lambda: (man(c, SUR, 1735, 1240, 1.28, t, "calm" if t < a else "doubt", Q.rest(t), col=DAY_, flip=True, look=(.6, 0)), man(c, SAH, 540, 1250, 1.46, t, "greed" if t < a else "sly", Q.chest_n(SAH, t), Q.give_f(t, lv(t), -4) if t < b else Q.finger_f(t, lv(t)), say=20, col=DAY_, look=(.6, 0), smile=.9, lean=0 if t < a else 6)), (1.06, 1.15), 960, 570, 4); k = pop(t, b)
    if k > .03:                                                 # a small camera
        c.save(); c.translate(1130, 250); c.scale(1.5 * k, 1.5 * k); c.rotate(.12 * math.sin(t * 2)); box(c, -90, -44, 170, 88, 14, (.92, .93, .95), INK, 7); c.arc(86, 0, 34, 0, 7); c.set_source_rgb(.10, .11, .15); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(7); c.stroke(); c.arc(86, 0, 15, 0, 7); c.set_source_rgb(.35, .65, .95); c.fill(); c.arc(-60, -18, 8, 0, 7); c.set_source_rgb(.95, .15, .10) if t % .8 < .4 else c.set_source_rgb(.35, .1, .1); c.fill(); c.restore()


@shot(21)
def c21(c, t, u, d):
    a = T(21, "पर अगले") - .1; b = T(21, "मिट") - .1
    pl(c, "office_out", t, u, d, lambda: man(c, SUR, 680, 1270, 1.58, t, "doubt" if t < a else "calm", Q.chest_n(SUR, t), Q.rest_f(t), col=DAY_, look=(.6, .1) if t < a else (.5, -.1), smile=-.2 if t < a else .6), (1.10, 1.20), 920, 560, 6); k = pop(t, T(21, "शक") - .1); think(c, 1390, 340, k, lambda: (tt(c, "शक?", 170, 0, 6, 1, -4, "#7a1010", "#ffffff"), cross_(c, 0, 0, 120, ez(t, b, b + .35), 30) if t > b else None), 900, 500, 225) if k > .03 else None


@shot(22)
def c22(c, t, u, d):                                            # the hospital was real
    a, b = T(22, "वो") - .1, T(22, "Railway") - .1
    if t < a:
        pl(c, "hospital", t, u, 4, lambda: (act(c, SUR, 700, 1000, .52, t, DAY_, **{**MOOD["calm"], **Q.rest(t)}), act(c, GOW, 940, 1000, .52, t, DAY_, **{**MOOD["happy"], **Q.rest(t)})), (1.04, 1.12), 960, 560)
    else:
        w = t - a; pl(c, "hospital", t, w, 4, lambda: tint(c, lambda: fig(c, DOC, 660, 1010, 1.75, t, 0, sway=.4), DAY_), (1.12, 1.24), 960, 580, 5); stamp(c, "असली!", 1400, 420, t - T(22, "असली") + .05, -9, (.10, .60, .30), 230)


@shot(23)
def c23(c, t, u, d):
    pl(c, "counter", t, u, d, lambda: (act(c, SUR, 760, 1000, .54, t, HALL_, **{**MOOD["calm"], **Q.rest(t)}), act(c, GOW, 520, 1000, .54, t, HALL_, **{**MOOD["happy"], **Q.rest(t)})), (1.05, 1.16), 900, 560); k = pop(t, T(23, "काग़ज़") - .05); [sheet_(c, 1360 + 40 * i, 520 + 26 * i, .62 * k, -8 + 7 * i, 520, 660, lambda s: (lines_(s, -200, -250, 400, 9, 52), tick(s, 120, 230, 1.6, (.10, .60, .28), ez(t, T(23, "जाँचे"), T(23, "जाँचे") + .3)))) for i in range(3)]; stamp(c, "असली!", 1400, 260, t - T(23, "असली") + .05, -8, (.10, .60, .30), 190)


@shot(24)
def c24(c, t, u, d):                                            # he never goes inside
    a, b, e = T(24, "साहब") - .1, T(24, "हर बार,") - .1, T(24, "चाय") - .15; q = ez(t, b, e + .8)
    def go():
        act(c, SAH, 640, 960, .46, t, (.10, .10, .16, .10), **{**MOOD["sly"], **Q.hip_n(SAH, t), **Q.rest_f(t), "look": (.7, -.1)})
        if a < t < e:                                           # the line he does not cross
            k = ez(t, a, a + .6); c.set_dash([30, 20]); c.move_to(760, 760); c.line_to(mix(760, 930, k), mix(760, 520, k)); c.set_source_rgba(1, .90, .35, .95); c.set_line_width(12); c.stroke(); c.set_dash([]); cross_(c, 940, 505, 52, ez(t, T(24, "नहीं गए।") - .15, T(24, "नहीं गए।") + .2), 22) if t > T(24, "नहीं गए।") - .15 else None
    pl(c, "office_out", t, u, d, go, (1.04, 1.44), mix(960, 610, q), mix(560, 690, q)); tt(c, "कभी अंदर नहीं गए!", 140, 1200, 170, pop(t, T(24, "कभी") - .1) * (1 - ez(t, b, b + .2)), -2, "#ffe27a", "#7a1010"); chip(c, "हर बार, सड़क के उस पार", 1520, 300, pop(t, b + .1), (.10, .08, .07), 70)
