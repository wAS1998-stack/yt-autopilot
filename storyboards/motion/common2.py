# Helpers shared by the films after the petrol story. Runs after common.py.
NOTEXT, NIGHTY, EVEN, INDOOR = "#140a06", (.03, .05, .18, .30), (.55, .26, .06, .12), (.10, .08, .06, .05)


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


def cal(c, x, y, k, head, s, col=(.80, .14, .12), size=170, sub=None):
    """A page of a wall calendar."""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.scale(k, k); box(c, -260, -240, 520, 500, 20, (.98, .97, .92), INK, 8); box(c, -260, -240, 520, 118, 20, col, INK, 8, 0); word(c, txt(head, 74, "#ffffff", "#2a0808", 4), 0, -180)
    word(c, txt(s, size, "#1b1410", "#ffffff", 0), 0, 34 if sub else 60)
    if sub:
        word(c, txt(sub, 62, "#7a1010", "#ffffff", 0), 0, 190)
    c.restore()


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


def arm_(c, x, y, k, rot=0, who=None, part="fore_fist", ext=1200, col=None):
    """Only an arm, its hand at x, y. rot 0: it comes from above, 90 from the right, -90 from the left (palm up). col: the sleeve that ends at a bare elbow."""
    w = who; J = w.c["J"][part]; r, mid, u_ = w.cap[part]; r += 1.5; mid = -mid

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


def embers_(c, t, n, x, y, w=460):
    for i in range(n):
        v = (t * (.45 + .1 * (i % 4)) + i * .137) % 1; c.arc(x + w * math.sin(i * 2.4) * (.3 + v), y - 620 * v, 3 + 3 * (i % 3), 0, 7); c.set_source_rgba(1, .6 + .3 * (i % 2), .15, 1 - v); c.fill()


def cardp(c, x, y, k, f, label, on, t, w=430, h=560, col=(.96, .94, .87)):
    """A card with a picture, its words and a tick."""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.scale(k, k); box(c, -w / 2, -h / 2, w, h, 22, col, INK, 8); c.save(); f(c); c.restore()
    word(c, txt(label, 66, "#1b2a5a", "#ffffff", 0), 0, h / 2 - 62)
    if on > 0:
        c.arc(w / 2 - 40, -h / 2 + 40, 58 * min(1, on * 2), 0, 7); c.set_source_rgb(.10, .60, .28); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke(); tick(c, w / 2 - 44, -h / 2 + 40, .62, (1, 1, 1), on)
    c.restore()


def arrow_(c, x, y, k, up=True, col=(.90, .20, .12)):
    if k < .03:
        return
    c.save(); c.translate(x, y); c.scale(k, k if up else -k); c.move_to(0, -170); c.line_to(120, -30); c.line_to(52, -30); c.line_to(52, 160); c.line_to(-52, 160); c.line_to(-52, -30); c.line_to(-120, -30); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK[:3]); c.set_line_width(10); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.restore()


def arrow_side(c, x, y, k):
    c.save(); c.translate(x, y); c.rotate(math.pi / 2); arrow_(c, 0, 0, k, True, (.95, .72, .16)); c.restore()


def settle(q, a, b, v=5.0, w=11.0):
    """A pointer that swings from a to b and comes to rest."""
    return a if q <= 0 else b + (a - b) * math.exp(-v * q) * math.cos(w * q)


def steam(c, t, x, y, k=1.0, n=7):
    for i in range(n):
        v = (t * .5 + i / n) % 1; c.save(); c.translate(x + 60 * k * math.sin(i * 2.3 + t * .8), y - 230 * k * v); c.scale(k * (.5 + .9 * v), k * (.6 + 1.0 * v)); c.translate(-100, -100); P.put(c, PUFF, 1, .55 * math.sin(math.pi * v)); c.restore()


def point_(c, x0, y0, x1, y1, k, col=(1, 1, 1)):
    """A line from the words to the place."""
    if k < .05:
        return
    X, Y = mix(x0, x1, k), mix(y0, y1, k); c.move_to(x0, y0); c.line_to(X, Y); c.set_source_rgb(.05, .04, .05); c.set_line_width(15); c.set_line_cap(RND); c.stroke(); c.move_to(x0, y0); c.line_to(X, Y); c.set_source_rgb(*col); c.set_line_width(7); c.stroke(); c.arc(X, Y, 14, 0, 7); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.05, .04, .05); c.set_line_width(4); c.stroke()


_gb = np.clip(1 - np.hypot(*np.mgrid[-1:1:200j, -1:1:200j]), 0, 1) ** 1.6
BLUE_L = P.surf(np.dstack([np.full((200, 200), 255, np.uint8), np.full((200, 200), 190, np.uint8), np.full((200, 200), 60, np.uint8), (_gb * 255).astype(np.uint8)]))


def dusky(c, a=.30, col=(.03, .05, .22)):
    """Evening or night over a day painting."""
    c.set_source_rgba(*col, a); c.paint()


def old_(c, f, a=.42):
    """A memory: the picture turns brown."""
    c.push_group(); f(); g = c.pop_group(); c.set_source(g); c.paint(); c.push_group(); c.set_source(g); c.paint(); c.set_operator(cairo.OPERATOR_HSL_COLOR); c.set_source_rgb(.62, .46, .28); c.paint(); c.set_operator(cairo.OPERATOR_OVER); h = c.pop_group(); c.set_source(h); c.paint_with_alpha(min(1, a * 2))


def star_(c, x, y, r, k=1.0, rot=-90, col=(.98, .82, .30), edge=(.25, .14, .03), glow=0.0):
    """A small star with five points."""
    if k < .03:
        return
    if glow:
        light(c, GLOW, x, y, r * k / 42, glow)
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    for i in range(10):
        q = i * math.pi / 5; R = r if i % 2 == 0 else r * .44; (c.move_to if i == 0 else c.line_to)(R * math.cos(q), R * math.sin(q))
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*edge); c.set_line_width(max(2.5, r * .10)); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.restore()


def note_(c, x, y, k=1.0, rot=0, s="₹500", col=(.76, .84, .66)):
    """One bank note."""
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k); box(c, -120, -56, 240, 112, 6, col, (.14, .24, .14), 4, .3); c.arc(0, 0, 40, 0, 7); c.set_source_rgba(1, 1, .95, .55); c.fill(); word(c, txt(s, 46, "#1f5a30", "#ffffff", 0), 0, 0); c.restore()


def sheet_(c, x, y, k, rot, w, h, f, col=(.98, .96, .89)):
    """A paper with anything on it, its middle at x, y."""
    if k < .03:
        return
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k); box(c, -w / 2, -h / 2, w, h, 10, col, INK, 7); f(c); c.restore()


def lines_(c, x, y, w, n, dy=38, a=.30):
    for i in range(n):
        c.rectangle(x, y + dy * i, w * (1 - .22 * (i % 3 == 2)), 11); c.set_source_rgba(.2, .15, .15, a); c.fill()


def hearts(c, t, x, y, n=6, w=120, h=300, k=1.0, col=(.90, .22, .30)):
    for i in range(n):
        v = (t * .35 + i / n) % 1; X, Y, s = x + w * math.sin(i * 2.4 + t * .8), y - h * v, k * (12 + 6 * (i % 3)) * math.sin(math.pi * v) ** .5
        c.move_to(X, Y + s); c.curve_to(X - 2 * s, Y - .4 * s, X - s, Y - 1.7 * s, X, Y - .6 * s); c.curve_to(X + s, Y - 1.7 * s, X + 2 * s, Y - .4 * s, X, Y + s); c.set_source_rgba(*col, .9 * (1 - v)); c.fill()
