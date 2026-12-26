# Helpers of the walking house, then chapters 1 to 3. Runs inside house_full.py.
from lottery_cast import QUEUE                                 # noqa  the same villagers stand around
from house_cast import *                                       # noqa

DAY, BAN = AC.Actor(str(V6 / "dayal.png"), DAYAL), AC.Actor(str(V6 / "bansi.png"), BANSI)
SEED[id(DAY)], SEED[id(BAN)] = 4, 9
_place0 = place


def place(n, blur=0, k=1.0):                                    # the new places live in their own folder
    if n.startswith("6:"):
        a = cv2.imread(str(V6 / f"{n[2:]}.png"))[..., :3]
        a = cv2.resize(a, (int(1912 * 1.25), int(1076 * 1.25)), interpolation=cv2.INTER_CUBIC)
        a = cv2.addWeighted(a, 1.4, cv2.GaussianBlur(a, (0, 0), 1.8), -.4, 0)
        a = cv2.GaussianBlur(a, (0, 0), blur) if blur else a
        a = cv2.convertScaleAbs(a, alpha=k) if k != 1 else a
        return P.surf(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]))
    return _place0(n, blur, k)


SRC.update({"6:" + n: (V6, 1) for n in ("field", "field_r", "field_n", "field_e", "hall", "road", "village", "yard_n")})
DUSKY, EVE, SUN, WET, NIGHT = (.05, .08, .26, .34), (.75, .32, .08, .13), (1, .95, .8, .04), (.12, .16, .26, .30), (.02, .04, .16, .52)
GOLD, GREEN, BLUE = (.70, .48, .06), (.08, .42, .22), (.10, .33, .62)
HW, HH = HOUSE.get_width(), HOUSE.get_height()
PANES = ((276, 1250, 292, 340), (1382, 1250, 292, 340), (334, 545, 285, 215), (1334, 545, 285, 215))
END_X = 330                                                     # in the wide shots the new foundation lies here


def talk_fig(c, pair, n, x, y, k, t, seed=0, open0=True, flip=False, **q):
    """A whole figure that speaks: its mouth opens and shuts with the voice."""
    a, b = VO.span[n] if n else (0, 0)
    o = VO.loud(t) if a <= t <= b else 0
    op = o > .22 and (math.sin(t * 34) > -.55)
    s = pair[0] if op == open0 or (n is None) else pair[1]
    fig(c, s, x, y, k * (1 + .012 * o), t, seed, flip, rot=1.6 * lv(t) * math.sin(t * 7) if o else 0, **q)


def crowd_(c, t, xs, y, k, seed=0, col=None, bob=2.0, flip=None):
    """Villagers who stand and watch."""
    def go():
        for i, x in enumerate(xs):
            fig(c, QUEUE[(i * 5 + seed) % 6], x, y + (bob * abs(math.sin(t * 5 + i * 1.7)) * -1 if bob > 3 else bob * math.sin(t * 2.1 + i * 1.7)), k * (1 + .035 * math.sin(i * 2.3 + seed)), t, i * 1.3 + seed, bool((flip if flip is not None else x > 960)))
    tint(c, go, col) if col else go()


def trolley(c, x, y, k, roll):
    """A steel beam on two iron wheels; roll: how far it has rolled, in pixels."""
    s = TROLLEY; w, h = s.get_width() / 2, s.get_height() / 2
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-w / 2, -h); P.put(c, s, .5)
    for wx in (66, 258):
        c.save(); c.translate(wx, 73); c.arc(0, 0, 37, 0, 7); c.clip(); c.rotate(-roll / (37 * k)); c.translate(-wx, -73); P.put(c, s, .5); c.restore()
    c.restore()


def home(c, x, y, k, t, roll=0.0, wheels=True, tilt=0.0, lift=0.0, lit=0.0, col=None, sh=.5, up=1.0):
    """The house. y: the ground; wheels: it stands on its trolleys; up: how much of it is built."""
    hb = 162 * k if wheels else 0
    shadow(c, x, y - 2, HW * k * .60, sh)
    def go():
        if wheels:
            for i in range(4):
                trolley(c, x + (-1.5 + i) * 478 * k, y, 1.48 * k, roll + 40 * i)
        c.save(); c.translate(x, y - hb - lift); c.rotate(math.radians(tilt)); c.scale(k, k); c.translate(-HW / 2, -HH)
        if up < 1:
            c.rectangle(-20, HH * (1 - up), HW + 40, HH * up + 10); c.clip()
        c.set_source_surface(HOUSE, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
        if lit:
            for a, b, w, h in PANES:
                c.rectangle(a, b, w, h); c.set_source_rgba(1, .74, .26, .72 * lit); c.fill()
                for i in (1, 2, 3):
                    c.rectangle(a + w * i / 4 - 6, b, 12, h); c.set_source_rgba(.25, .13, .06, .9); c.fill()
        c.restore()
    tint(c, go, col) if col else go()


def base_(c, x, y, w, h=34, col=(.62, .30, .20)):
    """A foundation of bricks seen from the front."""
    c.save(); c.rectangle(x - w / 2, y - h, w, h); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.rectangle(x - w / 2, y - h, w, h); c.clip()
    c.set_source_rgba(.95, .85, .7, .75); c.set_line_width(3)
    n = max(1, int(h / 17))
    for r in range(n):
        yy = y - h + h * (r + 1) / n; c.move_to(x - w / 2, yy); c.line_to(x + w / 2, yy); c.stroke()
        for i in range(int(w / 46) + 2):
            xx = x - w / 2 + 46 * i + (23 if r % 2 else 0); c.move_to(xx, yy - h / n); c.line_to(xx, yy); c.stroke()
    c.restore()


def cloth(c, x, y, w, h, t, up=0.0):
    """The cloth that hangs over one wall; up: how far it is pulled aside."""
    c.save(); c.translate(x, y)
    for s in ((-1, 1) if up < .3 else (-1,)):
        c.arc(s * w / 2, 0, 7, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.save(); W2 = w * (1 - .86 * up); c.translate(-w / 2, 0); n = 14
    c.move_to(0, 0)
    for i in range(n + 1):
        c.line_to(W2 * i / n, 7 * math.sin(i * 2.2))
    for i in range(n, -1, -1):
        c.line_to(W2 * i / n + 5 * math.sin(t * 1.5 + i * .5), h + 9 * math.sin(i * 1.4 + t * 1.2))
    c.close_path(); c.set_source_rgb(.56, .16, .20); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke_preserve(); c.clip()
    for i in range(n):
        g = cairo.LinearGradient(W2 * i / n, 0, W2 * (i + 1) / n, 0); g.add_color_stop_rgba(0, .15, .02, .05, .42); g.add_color_stop_rgba(.5, .9, .4, .4, .10); g.add_color_stop_rgba(1, .15, .02, .05, .42); c.rectangle(W2 * i / n, -20, W2 / n + 1, h + 60); c.set_source(g); c.fill()
    for yy, hh in ((30, 16), (h - 62, 26)):
        c.rectangle(0, yy, W2, hh); c.set_source_rgba(.93, .70, .22, .9); c.fill()
    c.restore(); c.restore()


YEARS = ("2019", "2020", "2021", "2022", "2026")
TALL = (.70, .80, .90, 1.0, 1.10)


def marks(c, x, y, h, t, at, size=44, w=150, name=True):
    """Pencil lines on the wall: the height of a girl, birthday after birthday. y: the floor; h: her height now; at: when each line shows."""
    for i, a in enumerate(at):
        u = ez(t, a, a + .5)
        if u > 0:
            yy = y - h * TALL[i]
            c.move_to(x - w / 2, yy); c.curve_to(x - w / 6, yy - 3, x + w / 6, yy + 3, x - w / 2 + w * u, yy); c.set_source_rgb(.20, .20, .26); c.set_line_width(max(4, size * .13)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            if u > .9 and i < 4:
                s = txt(YEARS[i], size, "#2a2a38", "#ffffff", 0); word(c, s, x + w / 2 + size * .35 + s.get_width() / 2, yy, 1, -2)
    if name and t > at[0]:
        word(c, txt("Pinky", size * 1.5, "#2a2a38", "#ffffff", 0), x + size * .4, y - h * TALL[4] - size * 1.35, 1, -3, ez(t, at[0], at[0] + .5))


def rain(c, t, a=1.0, n=170):
    for i in range(n):
        s = .7 + .6 * ((i * 37) % 10) / 10
        x = (i * 211 + t * -260 * s) % 2200 - 120; y = (i * 97 + t * 1900 * s) % 1240 - 80
        c.move_to(x, y); c.line_to(x - 9 * s, y + 58 * s)
    c.set_source_rgba(.78, .86, .96, .34 * a); c.set_line_width(2.6); c.stroke()


def tool(c, s, gx, gy, k, rot):
    """A thing held in the hand: the point (gx, gy) of the drawing, as parts of its size, sits in the hand."""
    if k < .03:
        return
    w, h = s.get_width() / 2, s.get_height() / 2
    c.save(); c.rotate(math.radians(rot)); c.scale(k, k); c.translate(-w * gx, -h * gy); P.put(c, s, .5); c.restore()


def ruler(c, x0, x1, y, a, b, t, step=50, col=(.98, .86, .30)):
    """A measuring tape along the ground from a to b feet."""
    c.rectangle(min(x0, x1), y - 15, abs(x1 - x0), 30); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    n = int((b - a) / step)
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / max(1, n); c.move_to(x, y - 15); c.line_to(x, y + (12 if i % 2 == 0 else 2)); c.stroke()


def notes_music(c, t, x, y, k=1.0, n=4):
    for i in range(n):
        u = (t * .45 + i / n) % 1; q = k * (.7 + .5 * u); xx, yy = x + 150 * u * k + 26 * math.sin(t * 3 + i * 2), y - 230 * u * k
        c.save(); c.translate(xx, yy); c.scale(q, q); c.rotate(.2 * math.sin(t * 4 + i)); c.set_source_rgba(.98, .80, .25, min(1, 4 * u, 3 * (1 - u))); c.save(); c.scale(1.25, 1); c.arc(0, 0, 13, 0, 7); c.restore(); c.fill(); c.rectangle(11, -56, 6, 56); c.fill(); c.move_to(11, -56); c.curve_to(30, -50, 40, -36, 34, -18); c.curve_to(32, -32, 24, -36, 11, -36); c.close_path(); c.fill(); c.restore()


def slate(c, x, y, k, t, rows, head=None):
    """A school slate with sums; rows = (left, right, moment, colour)."""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.scale(k, k); box(c, -620, -330, 1240, 660, 26, (.52, .32, .17), INK, 8); box(c, -580, -290, 1160, 580, 10, (.13, .19, .17), INK, 4, 0)
    if head:
        word(c, txt(head, 84, "#ffffff", "#0a100e", 4), 0, -225)
    for i, (a, b, w, col) in enumerate(rows):
        u = pop(t, w)
        if u > .03:
            yy = -60 + 160 * i; s = txt(a, 84, "#f4f0df", "#0a100e", 3); word(c, s, -540 + s.get_width() / 2, yy, u); s = txt(b, 96, col, "#0a100e", 4); word(c, s, 540 - s.get_width() / 2, yy, u)
    c.restore()


def feet(t):
    """Feet on the way, from the words of the story."""
    e = lambda n: VO.span[n][1]
    K = ((T(57, "10") - .1, 0), (T(57, "10") + 1, 10), (T(60), 10), (T(60, "ठीक..."), 250), (T(84, "चल"), 250), (T(85), 300), (T(85, "400।"), 400), (T(85, "450।"), 450), (T(86), 470), (T(86, "10"), 490), (e(86) + .3, 492), (T(87, "बैठ") + 1.0, 500))
    v = 0
    for (a, x), (b, y) in zip(K, K[1:]):
        if t >= b:
            v = y
        elif t > a:
            return mix(x, y, (t - a) / (b - a))
    return v


def hud(c, t, name):
    """How far the house has come."""
    if t < T(57, "10") or t > T(88) + 1 or name in NOHUD:
        return
    v = feet(t); x0, x1, y = 90, 700, 74
    box(c, x0 - 40, 26, x1 - x0 + 310, 96, 22, (.10, .07, .06), (1, .93, .8), 4)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x0, y); c.line_to(x1, y); c.set_source_rgb(.58, .50, .44); c.set_line_width(12); c.stroke()
    c.move_to(x0, y); c.line_to(mix(x0, x1, v / 500) + .1, y); c.set_source_rgb(.98, .78, .22); c.stroke()
    X = mix(x0, x1, v / 500); c.save(); c.translate(X, y + 6); c.scale(.030, .030); c.translate(-HW / 2, -HH); c.set_source_surface(HOUSE, 0, 0); c.paint(); c.restore()
    word(c, txt(f"{int(v)}/500 फीट", 44, "#ffffff", "#140a06", 0), x1 + 140, y)


NOHUD = set()


# ---------- 1. the house walks
@shot(1)
def a1(c, t, u, d):
    a = T(1, "और")
    if t < a - .12:
        loc(c, "6:field_e", mix(1000, 940, u / 3), 590, mix(1.16, 1.06, u / 3), lambda: (home(c, 1180, 960, .40, t, wheels=False, lit=1, col=EVE), fig(c, TRACTOR, 330, 985, .95, t, 0, sway=0)))
        cap_card(c, "कल शाम", u, 3.0, 420, 190, 110)
    else:
        q = ez(t, a - .1, a + 1.4)
        def go():
            base_(c, 1180, 966, 800, 26, (.45, .30, .20)); home(c, mix(1180, 900, q), 960, .40, t, roll=280 * q); fig(c, TRACTOR, 330, 985, .95, t, 0, sway=0, alpha=0)
            if t > T(1, "10") - .1:
                w = ez(t, T(1, "10") - .1, T(1, "10") + .4); c.set_source_rgb(.85, .1, .08); c.set_line_width(12); c.move_to(1290, 1000); c.line_to(1290 + 290 * w, 1000); c.stroke()
                for x, s in ((1290, 1), (1290 + 290 * w, -1)):
                    c.move_to(x, 975); c.line_to(x, 1025); c.stroke()
        loc(c, "6:field", mix(1060, 960, q), 600, mix(1.10, 1.04, q) + .022 * max(0, t - a), go); flash(c, t - a + .12, .8)
        cap_card(c, "आज सुबह", t - a + .1, 3.4, 420, 190, 110)
        word(c, txt("10 फीट आगे?!", 135, "#ffffff", "#7a1010", 14), 1450, 130, pop(t, T(1, "10")), 3)


@shot(2)
def a2(c, t, u, d):                                             # every part of it is moving
    x = mix(1130, 830, u / d)
    q = ez(t, T(2, "दीवारें,") - .3, T(2, "सब"))
    j = 2.2 * math.sin(t * 31)
    loc(c, "6:field", mix(1000, 900, u / d), mix(780, 560, q), mix(1.75, 1.05, q), lambda: home(c, x, 960 + j * .5, .42, t, roll=1130 - x), .15 * math.sin(t * 3))
    for i, (s, w) in enumerate((("दीवारें", "दीवारें,"), ("छत", "छत,"), ("खिड़कियाँ", "खिड़कियाँ..."))):
        chip(c, s, 330, 210 + 160 * i, pop(t, T(2, w)), (RED, BLUE, GREEN)[i], 92, "#ffffff", -3 + 2 * i)


@shot(3)
def a3(c, t, u, d):                                             # and people run
    def go():
        home(c, 1440 - 40 * u, 940, .40, t, roll=60 * u)
        for i, (s, a) in enumerate(((3, 0), (0, .5), (5, 1.0))):
            p = t * 13 + i; fig(c, QUEUE[s], 1000 - 270 * u + 230 * i - 90 * a, 1050 + 10 * i - 14 * abs(math.sin(p)), 1.25, 0, 0, True, rot=-5 + 3 * math.sin(p), sway=0)
    loc(c, "6:field", 960, 620, 1.06 + .05 * lv(t), go, .6 * lv(t) * math.sin(t * 31))
    word(c, txt("घर चल रहा है!", 170, "#ffffff", "#7a1010", 17), 560, 190, pop(t, T(3, "घर")) * (1 + .04 * math.sin(t * 20)), -4)


@shot(4)
def a4(c, t, u, d):                                             # not magic: wheels
    a = T(4, "लोहे")
    z = mix(1.0, 1.12, u / d)
    def go():
        home(c, 960 - 60 * u, 930, 1.12, t, roll=60 * u, sh=.7)
    loc(c, "6:field", 960, 650, z, go, .12 * math.sin(t * 9))
    dark(c, .45 * (1 - ez(t, a - .3, a)))
    for s, x, w in (("भूकंप", 560, "भूकंप,"), ("जादू", 1360, "जादू।")):
        k = pop(t, T(4, w)) * (1 - ez(t, a - .5, a - .2))
        if k > .03:
            word(c, txt(s, 190, "#ffffff", "#140a06", 18), x, 330, k)
            q = ez(t, T(4, w) + .35, T(4, w) + .6); c.move_to(x - 230 * k, 330); c.line_to(x - 230 * k + 460 * k * q, 330); c.set_source_rgb(.92, .12, .1); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    word(c, txt("लोहे के पहिये!", 190, "#ffe27a", "#7a1010", 18), 960, 260, pop(t, a), -2)


@shot(5)
def a5(c, t, u, d):                                             # the road is coming
    a = T(5, "सीधा...")
    def go():
        home(c, 560, 985, .33, t, roll=0)
        fig(c, DIGGER, mix(1900, 1420, ez(u, 0, d)), 1010, 1.15, t, 1, rot=.4 * math.sin(t * 23), sway=.2)
        if t > a:                                               # the line it wants to take
            q = ez(t, a, a + .7); c.rectangle(1290 - 1330 * q, 800, 1330 * q, 74); c.set_source_rgba(.92, .12, .08, .55); c.fill()
            for i in range(9):
                X = 1230 - 150 * i
                if X > 1290 - 1330 * q:
                    c.rectangle(X, 828, 80, 16); c.set_source_rgba(1, 1, 1, .9); c.fill()
    loc(c, "6:road", mix(1040, 930, u / d), 640, mix(1.04, 1.12, u / d), go, .15 * math.sin(t * 17))
    word(c, txt("EXPRESSWAY", 150, "#ffffff", "#1a2c4a", 15), 960, 170, pop(t, T(5, "expressway")))


@shot(6)
def a6(c, t, u, d):                                             # everybody gives the same advice
    a = T(6, "पर")
    def go():
        home(c, 960, 900, .36, t, wheels=False); crowd_(c, t, (170, 400, 1540, 1760), 1050, 1.35, 1)
        man(c, DAY, 960, 1250, mix(1.0, 1.25, ez(t, a - .2, a + .3)), t, "sad" if t < a else "firm", Q.rest(t), col=SUN, tears=0)
    loc(c, "6:field", 960, 600, mix(1.04, 1.20, ez(u, 0, d)), go)
    for s, x, w, f in (("तोड़ दो!", 400, "तोड़", -1), ("पैसे ले लो!", 1520, "पैसे", 1)):
        bubble(c, s, x, 215, pop(t, T(6, w)) * (1 - ez(t, a - .1, a + .1)) or .001, f, 86) if t > T(6, w) and t < a + .1 else None


@shot(7)
def a7(c, t, u, d):
    a = T(7, "चलेगा।")
    loc(c, "6:field", 960, 560, mix(1.06, 1.2, u / d), lambda: (home(c, 1330 - 30 * max(0, t - a), 860, .34, t, roll=30 * max(0, t - a), sh=.3), man(c, DAY, 640, 1230, 1.55, t, "firm", Q.rest_n(t), Q.fist_f(t, lv(t)) if hasattr(Q, "fist_f") else Q.rest_f(t), say=7, col=SUN)), 0, 5)
    word(c, txt("ये घर... चलेगा!", 135, "#ffe27a", "#7a1010", 14), 1370, 130, pop(t, a), -3)


WALL = (1010, 230, 330, 440)                                    # the cloth: middle, top, width, height


@shot(8)
def a8(c, t, u, d):                                             # a rumour
    def go():
        cloth(c, *WALL, t); light(c, GLOW, 1010, 450, 3.4, .35 + .12 * math.sin(t * 5)); crowd_(c, t, (420, 640), 1010, 1.35, 2, DUSKY, flip=False); crowd_(c, t, (1470, 1690), 1010, 1.35, 3, DUSKY, flip=True)
    loc(c, "6:hall", 980, 560, mix(1.05, 1.22, u / d), go, 0, 0, .62)
    word(c, txt("सोना?", 200, "#ffe27a", "#7a1010", 19), 1010, 190, pop(t, T(8, "सोना")), -3)


@shot(9)
def a9(c, t, u, d):                                             # something is hidden there, but not gold
    z = mix(1.4, 2.3, ez(u, 0, d))
    a = T(9, "नहीं।")
    loc(c, "6:hall", 1010, 460, z, lambda: (cloth(c, *WALL, t, .10 * ez(t, T(9, "छुपा") - .2, T(9, "छुपा") + .5) * (1 + .3 * math.sin(t * 3))), light(c, GLOW, 860, 450, 2.2, .3)), 0, 0, .55)
    word(c, txt("सोना", 220, "#ffe27a", "#7a1010", 20), 960, 540, pop(t, T(9, "सोना...")))
    if t > a - .05:
        q = ez(t, a - .05, a + .15); c.move_to(640, 600); c.line_to(640 + 640 * q, 480); c.set_source_rgb(.92, .12, .1); c.set_line_width(32); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    dark(c, ez(t, VO.span[9][1] + .3, VO.span[9][1] + .8))


@shot(9, None, VO.span[9][1] + .8 - VO.span[9][0])
def a9t(c, t, u, d):                                            # title
    paper(c, t, ((.10, .16, .30), (.95, .55, .20)))
    home(c, mix(1540, 1470, u / d), 1010, .36, t, roll=90 * u / d, sh=.6)
    act(c, DAY, 330, 1260, 1.18, t, SUN, **{**MOOD["warm"], **Q.rest(t), "legs": False})
    word(c, txt("घर चल पड़ा!", 230, "#ffe27a", "#140a06", 22), 700, 260, pop(u, .05), -2); word(c, txt("सच्ची घटना से प्रेरित", 70, "#ffffff", "#140a06", 9), 700, 440, pop(u, .5))


# ---------- 2. the man who mends
@shot(10)
def b10(c, t, u, d):
    a = T(10, "मरम्मत")
    loc(c, "6:village", mix(1010, 940, u / d), 580, mix(1.14, 1.05, u / d), lambda: man(c, DAY, 900, 1230, 1.45, t, "warm", Q.rest_n(t), Q.hold_f(t, 960, 190, lambda q: (q.save(), q.translate(20, 26), fig(q, SHOE, 0, 0, .80, 0, 0, sway=0), q.restore())), col=SUN), 0, 3)
    cap_card(c, "कुछ महीने पहले", u, 2.6, 960, 160, 96)
    chip(c, "दयाल", 430, 330, pop(t, T(10, "दयाल।")), BLUE, 100, "#ffffff", -3) if u > .5 else None
    chip(c, "मरम्मत वाला दयाल", 1440, 200, pop(t, a), GREEN, 84, "#ffffff", 3)


@shot(11)
def b11(c, t, u, d):                                            # shoe, radio
    a = T(11, "30") - .3
    paper(c, t, ((.16, .22, .20), (.30, .40, .34)))
    if t < a:
        fig(c, SHOE, 960, 830, mix(2.7, 3.0, u), t, 0, sway=.4)
        for i in range(8):                                      # stitches appear
            q = ez(t, T(11, "सिल") - .4 + .12 * i, T(11, "सिल") - .25 + .12 * i)
            if q > 0:
                c.move_to(820 + 34 * i, 672 - 5 * i); c.line_to(820 + 34 * i + 20 * q, 672 - 5 * i + 44 * q); c.set_source_rgb(.98, .85, .3); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        chip(c, "सिल लिया", 1430, 230, pop(t, T(11, "सिल")), GREEN, 100, "#ffffff", 3)
    else:
        s = T(11, "गाने")
        fig(c, RADIO, 960, 850, mix(3.0, 3.2, (t - a) / 3), t, 0, rot=1.4 * math.sin(t * 10) if t > s else 0, sway=0)
        if t > s:
            notes_music(c, t, 1180, 420, 1.7, 5); notes_music(c, t + .5, 600, 440, 1.5, 4)
        chip(c, "30 साल पुराना", 480, 200, pop(t, a + .3), RED, 92, "#ffffff", -3)


@shot(12)
def b12(c, t, u, d):
    def go():
        man(c, DAY, 380, 1200, 1.24, t, "calm", Q.rest_n(t), Q.rest_f(t), col=SUN, look=(.6, .1)); man(c, MUK, 1500, 1200, 1.36, t, "sly", Q.belly_n(MUK, t), Q.finger_f(t, lv(t)), say=12, col=SUN, flip=True, lean=3)
    loc(c, "6:village", 960, 560, mix(1.03, 1.12, u / d), go, 0, 5)
    chip(c, "Mukesh", 1480, 170, pop(u, .1), BLUE, 76, "#ffffff", 2); chip(c, "नया ले लो!", 880, 230, pop(t, T(12, "नया")), RED, 110, "#ffffff", -4)


@shot(13)
def b13(c, t, u, d):
    loc(c, "6:village", 960, 550, mix(1.1, 1.24, u / d), lambda: man(c, DAY, 900, 1290, 1.7, t, "warm", Q.rest_n(t), Q.give_f(t, lv(t)), say=13, col=SUN), 0, 7)
    chip(c, "फेंकते नहीं", 1480, 230, pop(t, T(13, "फेंकते")), GREEN, 100, "#ffffff", 3)


@shot(14)
def b14(c, t, u, d):                                            # brick by brick
    up = ez(u, .1, d * .78)
    def go():
        home(c, 1240, 965, .43, t, wheels=False, up=max(.02, up))
        fig(c, BRICKS, 420, 990, .95, t, 0, sway=0); act(c, DAY, 700, 1060, .54, t, SUN, **{**MOOD["warm"], **Q.rest_n(t), **Q.point_f(t, .3)})
        if up < 1:
            for i in range(3):
                w = (t * 1.1 + i / 3) % 1; c.save(); c.translate(mix(520, 1020 + 200 * i, w), mix(930, 960 - 790 * up, w) - 260 * w * (1 - w)); c.rotate(w * 6); box(c, -22, -12, 44, 24, 3, (.76, .34, .22), INK, 3, 0); c.restore()
    loc(c, "6:field", 960, 590, mix(1.12, 1.02, u / d), go)
    chip(c, "2 साल", 260, 130, pop(t, T(14, "दो")), BLUE, 110, "#ffffff", -3); word(c, txt("₹1.5 करोड़", 120, "#6be08a", "#0a2010", 13), 330, 300, pop(t, T(14, "डेढ़")), -3)


def hall(c, t, u, d, f, cx=960, cy=560, z=(1.04, 1.12), blur=0, br=1.0, up=0.0, clo=True):
    loc(c, "6:hall", cx, cy, mix(z[0], z[1], u / d), lambda: (cloth(c, *WALL, t, up) if clo else None, f()), 0, blur, br)


@shot(15)
def b15(c, t, u, d):                                            # a painter asks
    def go():
        fig(c, QUEUE[2], 560, 1010, 1.55, t, 1, rot=1.4 * lv(t) * math.sin(t * 7)); man(c, DAY, 1560, 1210, 1.2, t, "calm", Q.rest(t), col=SUN, flip=True)
        c.save(); c.translate(676, 1012); shadow(c, 0, 0, 120, .35)                    # his paint pail with the brush in it
        c.save(); c.translate(26, -120); c.rotate(.34); c.rectangle(-8, -150, 16, 150); c.set_source_rgb(.6, .38, .2); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()
        c.arc(0, -112, 74, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        c.move_to(-76, -112); c.line_to(-60, 0); c.line_to(60, 0); c.line_to(76, -112); c.close_path(); c.set_source_rgb(.72, .74, .76); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        c.save(); c.translate(0, -112); c.scale(1, .26); c.arc(0, 0, 76, 0, 2 * math.pi); c.restore(); c.set_source_rgb(.35, .62, .86); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.move_to(-58, -96); c.curve_to(-52, -40, -40, -44, -36, -92); c.close_path(); c.set_source_rgb(.35, .62, .86); c.fill(); c.restore()
    hall(c, t, u, d, go)
    bubble(c, "रंग कर दूँ?", 880, 190, pop(t, T(15, "रंग") - .1), -1, 74)


@shot(16)
def b16(c, t, u, d):                                            # never this one
    a = T(16, "ये")
    hall(c, t, u, d, lambda: man(c, DAY, 440, 1240, 1.5, t, "angry" if t < a else "worry", Q.rest_n(t), Q.point_f(t, lv(t), 106) if t > a else Q.give_f(t, lv(t), 14), say=16, col=SUN), 980, 560, (1.06, 1.20))
    word(c, txt("नहीं!", 230, "#ffffff", "#7a1010", 21), 1450, 240, pop(t, T(16) + .02) * (1 - ez(t, a - .1, a + .1)) or .001, 4) if t < a + .1 else None


@shot(17)
def b17(c, t, u, d):                                            # the secret comes later
    a = T(17, "क्यों?")
    hall(c, t, u, d, lambda: light(c, GLOW, 1010, 450, 3.2, .22), 1010, 470, (1.25, 1.9), 0, .72)
    word(c, txt("क्यों?", 230, "#ffe27a", "#140a06", 21), 960, 520, pop(t, a) * (1 + .03 * math.sin(t * 5)), -3)


@shot(18)
def b18(c, t, u, d):                                            # a red mark in the middle of the room
    a = T(18, "लाल") - .2
    def go():
        for i in range(2):                                      # the cross grows stroke by stroke
            q = ez(t, a + .4 * i, a + .4 * i + .35)
            if q > 0:
                x0, y0, x1, y1 = ((440, 250, 680, 560), (680, 250, 440, 560))[i]; c.move_to(x0, y0); c.line_to(mix(x0, x1, q), mix(y0, y1, q)); c.set_source_rgb(.86, .08, .08); c.set_line_width(40); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        if t > a + .8:
            for i in range(4):
                h = 60 * ez(t, a + .8, a + 2.6) * (1 + i % 2); c.move_to(460 + 70 * i, 545 - 20 * (i % 2)); c.line_to(460 + 70 * i, 545 + h); c.set_source_rgb(.86, .08, .08); c.set_line_width(9); c.stroke()
        fig(c, ENG[0], mix(2100, 1560, ez(u, 0, 1.2)), 1050, 1.7, t, 1)
    hall(c, t, u, d, go, 960, 560, (1.03, 1.12), 0, .85)
    dark(c, .10)


@shot(19)
def b19(c, t, u, d):
    a = T(19, "Expressway...")
    def go():
        man(c, DAY, 420, 1210, 1.3, t, "stun", Q.rest(t), col=SUN); talk_fig(c, ENG, 19, 1420, 1330, 2.5, t, 2, open0=False)
    hall(c, t, u, d, go, 960, 560, (1.04, 1.14), 5, .9, 0, False)
    word(c, txt("EXPRESSWAY", 150, "#ffffff", "#7a1010", 15), 880, 190, pop(t, a), -3)


# ---------- 3. take the money, break the house
@shot(20)
def c20(c, t, u, d):                                            # a very long road, a very small house
    a = T(20, "और")
    paper(c, t, ((.10, .22, .16), (.24, .44, .30)))
    z = mix(1, 3.0, ez(t, a - .1, a + 1.3))
    c.save(); c.translate(960, 560); c.scale(z, z); c.translate(-960, -560)
    q = ez(u, .1, T(20, "लंबी।") - T(20) + .2)
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    for w, col in ((74, (.10, .08, .08)), (62, (.30, .31, .34))):
        c.move_to(-40, 760); c.curve_to(500, 500, 1300, 660, 2000, 320); c.set_source_rgb(*col); c.set_line_width(w); c.set_dash([2300 * q + .1, 9000]); c.stroke()
    c.set_dash([34, 30], -t * 60); c.move_to(-40, 760); c.curve_to(500, 500, 1300, 660, 2000, 320); c.set_source_rgba(1, 1, 1, .9 * (q > .98)); c.set_line_width(5); c.stroke(); c.set_dash([])
    if t > a - .1:
        k = pop(t, a - .1); home(c, 975, 640, .075 * max(.05, k), t, wheels=False, sh=.3)
        c.arc(975, 575, 105 * k, 0, 7); c.set_source_rgb(.92, .1, .08); c.set_line_width(9); c.stroke()
    c.restore()
    word(c, txt(f"{int(668 * q)} किलोमीटर", 170, "#ffffff", "#0c2016", 17), 960, 190, pop(t, T(20, "668") - .3) * (1 - ez(t, a, a + .4)) or .001) if t < a + .4 else None


@shot(21)
def c21(c, t, u, d):                                            # money, and a date
    a = T(21, "चार")
    hall(c, t, u, d, lambda: talk_fig(c, ENG, 21, 1420, 1330, 2.5, t, 2, open0=False), 960, 560, (1.04, 1.12), 5, .9, 0, False)
    k = pop(t, T(21, "मुआवज़ा") - .1)
    envelope(c, 520, 280, 1.15 * k, "मुआवज़ा", -4) if k > .03 else None
    k = pop(t, a - .1)
    if k > .03:
        c.save(); c.translate(540, 730); c.scale(k, k); c.rotate(.04 * math.sin(t * 3)); box(c, -230, -150, 460, 320, 18, (.98, .96, .90), INK, 7); box(c, -230, -150, 460, 84, 18, (.82, .12, .10), INK, 7, 0); word(c, txt("4 महीने", 130, "#7a1010", "#ffffff", 0), 0, 60); c.restore()


@shot(22)
def c22(c, t, u, d):
    def go():
        crowd_(c, t, (300, 520, 760, 1180, 1420, 1640), 960, 1.15, 1, None, 6); talk_fig(c, (LAUGH1, LAUGH1), 22, 960, 1010, 1.35, t, 1)
    loc(c, "6:village", 960, 600, 1.05 + .06 * lv(t), go)
    word(c, txt("पैसे ले लो!", 190, "#ffffff", "#7a1010", 18), 960, 190, pop(t, T(22) + .05), -3)


@shot(23)
def c23(c, t, u, d):
    a = T(23, "तोड़")
    def ham(q):
        tool(q, HAMMER_, .93, .90, 1.5, 62 + 28 * math.sin(max(0, t - a) * 9) * (t > a))
    loc(c, "6:village", 960, 560, mix(1.05, 1.15, u / d), lambda: man(c, MUK, 960, 1250, 1.55, t, "sly", Q.belly_n(MUK, t), Q.hold_f(t, 960, 60, ham), say=23, col=SUN), 0, 6)
    word(c, txt("तोड़ दो!", 180, "#ffffff", "#7a1010", 17), 1470, 220, pop(t, a), 4)


@shot(24)
def c24(c, t, u, d):                                            # the only one who asks
    hall(c, t, u, d, lambda: (talk_fig(c, WORRY, 24, 700, 1050, 1.75, t, 1, open0=False), man(c, DAY, 1500, 1220, 1.32, t, "sad", Q.rest(t), col=SUN, flip=True, tears=0, look=(.6, .4))), 960, 580, (1.05, 1.16))


@shot(25)
def c25(c, t, u, d):                                            # his hand is on that wall
    hall(c, t, u, d, lambda: man(c, DAY, 640, 1230, 1.45, t, "sad", Q.rest_n(t), {"arm_f": {"hand": (905 + 3 * math.sin(t), 60), "shape": "open", "elbow": 1}}, col=SUN, tears=1, look=(.7, 0)), 940, 540, (1.12, 1.32), 0, .86)


@shot(26)
def c26(c, t, u, d):                                            # night, a tractor on a jack
    a = T(26, "अचानक")
    lift = 26 * abs(math.sin(min(u, a - T(26)) * 1.7))
    def go():
        fig(c, TRACTOR, 1230, 900 - lift, 1.75, 0, 0, rot=-.06 * lift, sway=0); fig(c, JACK, 1010, 925, .62, 0, 0, sway=0); shadow(c, 1240, 915, 420, .5)
        man(c, DAY, 560, 1180, 1.22, t, "sad" if t < a else "stun", Q.rest_n(t), Q.rest_f(t) if t > a else {"arm_f": {"up": 40 + lift * .5, "bend": 36, "shape": "fist"}}, col=(.35, .20, .05, .22), tears=0)
    loc(c, "6:yard_n", mix(900, 980, u / d), 590, mix(1.05, 1.20, ez(t, a - .2, a + 1.2)), go)
    if t > a:
        word(c, txt("!", 260, "#ffe27a", "#7a1010", 22), 760, 260, pop(t, a), 8)


@shot(27)
def c27(c, t, u, d):                                            # one lifts a tractor. a hundred?
    a = T(27, "सौ")
    loc(c, "6:yard_n", 760, 560, mix(1.08, 1.2, u / d), lambda: man(c, DAY, 500, 1230, 1.5, t, "stun", Q.rest_n(t), Q.finger_f(t, lv(t)), say=27, col=(.35, .20, .05, .20), look=(.6, -.3)), 0, 6)
    def art():
        if t < a - .1:
            fig(c, TRACTOR, 10, 70 - 12 * abs(math.sin(t * 3)), .95, 0, 0, sway=0); fig(c, JACK, -96, 118, .52, 0, 0, sway=0)
        else:
            q = pop(t, a - .1); home(c, 0, 78 - 14 * q, .150, t, wheels=False, sh=0)
            for i in range(7):
                fig(c, JACK, -138 + 46 * i, 118, .25 * max(.05, pop(t, a + .06 * i)), 0, 0, sway=0)
    think(c, 1360, 430, 1.75 * pop(t, T(27) - .1), art, 900, 330)


@shot(28)
def c28(c, t, u, d):                                            # the mad idea
    a = T(28, "पूरा")
    paper(c, t, ((.10, .12, .24), (.24, .28, .52)))
    k = pop(u, .3); x = mix(1200, 900, ez(u, .6, d))
    if k > .03:
        home(c, x, 940, .34 * k, t, roll=1200 - x, sh=.6)
    word(c, txt("घर को... चला दूँ?", 160, "#ffe27a", "#140a06", 16), 960, 140, pop(t, T(28, "पागल")), -2)
    if t > a:                                                   # and the village laughs
        for i, (f, X, fl) in enumerate(((LAUGH1, 210, 0), (LAUGH2, 1740, 1))):
            fig(c, f, X, mix(1500, 1040, over(ez(t, a + .1 * i, a + .4 + .1 * i))), 1.25, t * 2, i, bool(fl), rot=3 * math.sin(t * 9 + i))
