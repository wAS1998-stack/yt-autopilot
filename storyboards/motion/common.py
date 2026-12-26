# Helpers shared by the newer films. Runs inside the film, before its chapters.
SKIES = {}
FOLDER = {"5": "v5", "6": "v6"}
_place0 = place
DUSKY, EVE, SUN, WET, DEEP = (.05, .08, .26, .34), (.75, .32, .08, .13), (1, .95, .8, .04), (.12, .16, .26, .30), (.02, .04, .16, .52)
GOLD, GREEN, BLUE = (.70, .48, .06), (.08, .42, .22), (.10, .33, .62)
RND = cairo.LINE_CAP_ROUND


def place(n, blur=0, k=1.0):
    """"folder:name" is a painting of one film; old names keep working."""
    if ":" in n:
        f, m = n.split(":")
        a = cv2.imread(str(A / FOLDER.get(f, f) / f"{m}.png"))[..., :3]
        a = cv2.resize(a, (int(1912 * 1.25), int(1076 * 1.25)), interpolation=cv2.INTER_CUBIC)
        a = cv2.addWeighted(a, 1.4, cv2.GaussianBlur(a, (0, 0), 1.8), -.4, 0)
        a = cv2.GaussianBlur(a, (0, 0), blur) if blur else a
        a = cv2.convertScaleAbs(a, alpha=k) if k != 1 else a
        return P.surf(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]))
    return _place0(n, blur, k)


def pic(n, blur=0, k=1.0):
    q = (n, blur, k)
    if q not in PL_:
        if len(PL_) > 7:
            PL_.pop(next(iter(PL_)))
        if ":" in n or n in SRC:
            PL_[q] = (place(n, blur, k), 1.25)
        else:
            b, _, m = n.partition("@")
            PL_[q] = (plate(b, blur=blur, dark={"n": .92, "h": .45, "": 0}[m]), 1.5)
    return PL_[q]


def TN(n, s, k=2):
    """When these words are said for the k-th time in their line."""
    q = -1
    for _ in range(k):
        q = CAP[n].index(s, q + 1)
    t, w = VO.map[n]
    return t + w[len((CAP[n][:q] + "x").split()) - 1]


def tt(c, s, size, x, y, k=1.0, rot=0, col="#ffffff", edge="#7a1010", a=1.0, ew=None):
    """Big words on the picture."""
    if k > .02 and a > .01:
        word(c, txt(s, size, col, edge, max(4, int(size * .1)) if ew is None else ew), x, y, k, rot, a)


def inr(n):
    """A number written the Indian way: 4,80,000."""
    s = str(int(n)); h, out = s[:-3], s[-3:]
    while h:
        out, h = h[-2:] + "," + out, h[:-2]
    return out


def talk_fig(c, pair, n, x, y, k, t, seed=0, open0=True, flip=False, **q):
    """A whole figure that speaks: its mouth opens and shuts with the voice."""
    a, b = VO.span[n] if n else (0, 0)
    o = VO.loud(t) if a <= t <= b else 0
    op = o > .22 and (math.sin(t * 34) > -.55)
    s = pair[0] if op == open0 or (n is None) else pair[1]
    fig(c, s, x, y, k * (1 + .012 * o), t, seed, flip, rot=1.6 * lv(t) * math.sin(t * 7) if o else 0, **q)


def crowd_(c, t, xs, y, k, seed=0, col=None, bob=2.0, flip=None, who=None):
    """People who stand and watch."""
    L = who or QUEUE

    def go():
        for i, x in enumerate(xs):
            fig(c, L[(i * 5 + seed) % len(L)], x, y + (bob * abs(math.sin(t * 5 + i * 1.7)) * -1 if bob > 3 else bob * math.sin(t * 2.1 + i * 1.7)), k * (1 + .035 * math.sin(i * 2.3 + seed)), t, i * 1.3 + seed, bool((flip if flip is not None else x > 960)))
    tint(c, go, col) if col else go()


def tool(c, s, gx, gy, k, rot):
    """A thing held in the hand: the point (gx, gy) of the drawing, as parts of its size, sits in the hand."""
    if k < .03:
        return
    w, h = s.get_width() / 2, s.get_height() / 2
    c.save(); c.rotate(math.radians(rot)); c.scale(k, k); c.translate(-w * gx, -h * gy); P.put(c, s, .5); c.restore()


def thing(c, s, x, y, k=1.0, rot=0, flip=False, alpha=1.0, ky=1.0):
    """A drawing with its middle at x, y."""
    if k < .02 or alpha < .01:
        return
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(-k if flip else k, k * ky); w, h = s.get_width() / 2, s.get_height() / 2; c.translate(-w / 2, -h / 2); P.put(c, s, .5, alpha); c.restore()


def slate(c, x, y, k, t, rows, head=None, dy=None):
    """A school slate with sums; rows = (left, right, moment, colour)."""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.scale(k, k); box(c, -620, -330, 1240, 660, 26, (.52, .32, .17), INK, 8); box(c, -580, -290, 1160, 580, 10, (.13, .19, .17), INK, 4, 0)
    if head:
        word(c, txt(head, 84, "#ffffff", "#0a100e", 4), 0, -225)
    for i, (a, b, w, col) in enumerate(rows):
        u = pop(t, w)
        if u > .03:
            yy = ((-60 if len(rows) < 3 else -76 if len(rows) == 3 else -112) if head else -200) + ((138 if head and len(rows) == 3 else 160) if len(rows) < 4 else 112 if head else 125) * i if dy is None else (-95 if head else -200) + dy * i; s = txt(a, 84, "#f4f0df", "#0a100e", 3); word(c, s, -540 + s.get_width() / 2, yy, u); s = txt(b, 96, col, "#0a100e", 4); word(c, s, 540 - s.get_width() / 2, yy, u)
    c.restore()


def rain(c, t, a=1.0, n=170):
    for i in range(n):
        s = .7 + .6 * ((i * 37) % 10) / 10
        x = (i * 211 + t * -260 * s) % 2200 - 120; y = (i * 97 + t * 1900 * s) % 1240 - 80
        c.move_to(x, y); c.line_to(x - 9 * s, y + 58 * s)
    c.set_source_rgba(.78, .86, .96, .34 * a); c.set_line_width(2.6); c.stroke()


def snow(c, t, a=1.0, n=130):
    for i in range(n):
        s = .5 + .7 * ((i * 37) % 10) / 10
        x = (i * 173 + 60 * math.sin(t * .9 * s + i) + t * 30 * s) % 2040 - 60; y = (i * 131 + t * 120 * s) % 1180 - 50
        c.arc(x, y, 3 + 5 * s, 0, 7); c.set_source_rgba(1, 1, 1, .85 * a); c.fill()


def sky(c, a, b):
    g = cairo.LinearGradient(0, 0, 0, 1080); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b); c.set_source(g); c.paint()


def ground(c, y, a=(.36, .26, .16), b=(.22, .15, .09)):
    g = cairo.LinearGradient(0, y, 0, 1080); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b); c.rectangle(-200, y, 2400, 1300 - y); c.set_source(g); c.fill()


def tick(c, x, y, k=1.0, col=(.10, .60, .28), u=1.0):
    if u <= 0:
        return
    c.move_to(x - 40 * k, y); c.line_to(x - 40 * k + 32 * k * min(1, u * 2), y + 34 * k * min(1, u * 2))
    if u > .5:
        c.line_to(x - 8 * k + 58 * k * (u * 2 - 1), y + 34 * k - 72 * k * (u * 2 - 1))
    c.set_source_rgb(*col); c.set_line_width(20 * k); c.set_line_cap(RND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()


def cross_(c, x, y, r, u=1.0, w=26, col=(.90, .10, .08)):
    """A red cross drawn in two strokes."""
    c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(RND)
    for i, (x0, y0, x1, y1) in enumerate(((x - r, y - r, x + r, y + r), (x + r, y - r, x - r, y + r))):
        q = min(1, max(0, u * 2 - i))
        if q > 0:
            c.move_to(x0, y0); c.line_to(mix(x0, x1, q), mix(y0, y1, q)); c.stroke()


def strike(c, x0, x1, y, u, w=26, col=(.92, .12, .10)):
    if u > 0:
        c.move_to(x0, y); c.line_to(mix(x0, x1, u), y - 8); c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(RND); c.stroke()


def facts(c, t, n, rows, seal=None, x=720, y0=200, dy=190, size=88, w=1160):
    """The real story, ticked off line by line: rows = (words, the word of line n that brings it)."""
    for i, (s, wd) in enumerate(rows):
        a = T(n, wd); k = pop(t, a); y = y0 + dy * i
        if k > .03:
            c.save(); c.translate(x, y); c.scale(k, k); box(c, -w / 2, -min(70, dy * .37), w, min(140, dy * .74), 18, (.96, .94, .86), INK, 6); word(c, txt(s, size, "#1b2a5a", "#ffffff", 0), -40, 0)
            tick(c, w / 2 - 84, 0, 1.0, (.10, .60, .28), ez(t, a + .15, a + .45)); c.restore()
    if seal:
        stamp(c, seal[0], seal[2], seal[3], t - T(n, seal[1]), -9, RED, 84)


def ask_(c, t, n, head, hw, opts, note="Comment में लिखिए", nw="Comment", x=1230, size=124):
    """The question to the viewers: opts = (words, the word that brings them, colour)."""
    tt(c, head, 130, x, 180, pop(t, T(n, hw) - .2), 0, "#ffffff", "#140a06")
    for i, (s, w, col) in enumerate(opts):
        chip(c, s, x, 400 + 230 * i, pop(t, T(n, w)) * (1 + .03 * math.sin(t * 6 + i * 2)), col, size)
    chip(c, note, x, 400 + 230 * len(opts) - 20, pop(t, T(n, nw)), BLUE, 80)


def end_card(c, t, u, line="अगली कहानी भी सच्ची है"):
    """The last ten seconds, with room for YouTube's own boxes."""
    paper(c, t, ((.13, .07, .06), (.34, .17, .09)))
    tt(c, line, 100, 960, 130, pop(u, .1), 0, "#ffe27a", "#140a06")
    for x in (500, 1420):
        box(c, x - 330, 270, 660, 372, 16, (.10, .06, .05), (.95, .78, .35), 6)
    tt(c, "Kissa Files", 84, 960, 760, pop(u, .3), 0, "#ffffff", "#140a06"); tt(c, "सच्ची कहानियाँ, चलती तस्वीरें", 52, 960, 850, pop(u, .5), 0, "#ffd9a0", "#140a06")


def closed_mouth(who):
    return {"mouth": {"open": 0, "smile": .2}}


def steps(x0, x1, t0, t1, t, k, A_=26.0):
    """Walking without sliding feet: place and pose."""
    x, p, go = run(x0, x1, t0, t1, t, k, A_)
    return x, p, go


def shake(c, t, a):
    c.translate(a * math.sin(t * 57), a * math.cos(t * 49))


NOHUD = set()


def hud(c, t, name):
    pass
