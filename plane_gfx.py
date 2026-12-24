"""Clocks, money cards, stamps, tickets and other drawn graphics of the aeroplane story."""
import math

import cairocffi as cairo

from stage import *                                            # noqa

INK, CREAM, RED, GOLD, GREEN = (.08, .04, .03), (.98, .94, .84), (.80, .12, .10), (.98, .74, .16), (.13, .56, .27)


def rr(c, x, y, w, h, r):
    c.new_sub_path()
    for a, b, q in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        c.arc(a, b, r, math.radians(q), math.radians(q + 90))
    c.close_path()


def box(c, x, y, w, h, r, fill, line=INK, lw=5, sh=.35):
    if sh:
        rr(c, x + 7, y + 10, w, h, r); c.set_source_rgba(0, 0, 0, sh); c.fill()
    rr(c, x, y, w, h, r); c.set_source_rgba(*fill, *([1] if len(fill) == 3 else [])); c.fill_preserve()
    c.set_source_rgb(*line); c.set_line_width(lw); c.stroke()


def chip(c, s, x, y, k=1.0, fill=RED, size=64, col="#ffffff", rot=0, alpha=1.0):
    """A coloured label with words, its middle at x, y."""
    if k <= .02 or alpha <= .01:
        return
    q = txt(s, size, col, "#000000", 0)
    w, h = q.get_width() + size * .8, q.get_height() + size * .42
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    if alpha < 1:
        c.push_group()
    box(c, -w / 2, -h / 2, w, h, size * .28, fill, (1, 1, 1), 5)
    word(c, q, 0, 0)
    if alpha < 1:
        c.pop_group_to_source(); c.paint_with_alpha(alpha)
    c.restore()


def birds(c, t, x, y, n=5, k=1.0, col=(.16, .12, .14)):
    """A few birds crossing the sky."""
    for i in range(n):
        X, Y = x + (t * (46 + 7 * (i % 3)) + i * 83) % 700, y + 34 * k * (i % 3) + 10 * k * math.sin(t * 1.3 + i)
        f = math.sin(t * 9 + i * 1.7) * 9 * k
        w = (15 + 3 * (i % 2)) * k
        c.move_to(X - w, Y - f); c.curve_to(X - w * .5, Y - f * .9 - 5 * k, X - w * .2, Y - 2 * k, X, Y); c.curve_to(X + w * .2, Y - 2 * k, X + w * .5, Y - f * .9 - 5 * k, X + w, Y - f)
        c.set_source_rgba(*col, .85); c.set_line_width(3.2 * k); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def clock(c, x, y, r, minutes, k=1.0, sec=None):
    if k <= .02:
        return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.arc(8, 12, r, 0, 7); c.set_source_rgba(0, 0, 0, .35); c.fill()
    c.arc(0, 0, r, 0, 7); c.set_source_rgb(.98, .95, .87); c.fill_preserve(); c.set_line_width(r * .10); c.set_source_rgb(.45, .10, .09); c.stroke()
    for i in range(12):
        a = i * math.pi / 6
        q = .74 if i % 3 == 0 else .80
        c.move_to(math.sin(a) * r * q, -math.cos(a) * r * q); c.line_to(math.sin(a) * r * .88, -math.cos(a) * r * .88)
        c.set_line_width(r * (.05 if i % 3 == 0 else .025)); c.set_source_rgb(*INK); c.stroke()
    for a, l, w in ((minutes / 720 * 2 * math.pi, .48, .075), (minutes / 60 * 2 * math.pi, .72, .05)):
        c.move_to(0, 0); c.line_to(math.sin(a) * r * l, -math.cos(a) * r * l); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(r * w); c.set_source_rgb(*INK); c.stroke()
    if sec is not None:                                          # a red hand that never rests
        a = sec * 2.1
        c.move_to(-math.sin(a) * r * .16, math.cos(a) * r * .16); c.line_to(math.sin(a) * r * .80, -math.cos(a) * r * .80); c.set_line_width(r * .022); c.set_source_rgb(*RED); c.stroke()
    c.arc(0, 0, r * .06, 0, 7); c.set_source_rgb(*RED); c.fill()
    c.restore()


def bubble(c, s, x, y, k=1.0, side=-1, size=58):
    if k <= .02:
        return
    q = txt(s, size, "#1b0d08", "#ffffff", 0)
    w, h = q.get_width() + 80, q.get_height() + 56
    c.save(); c.translate(x, y); c.scale(k, k)
    c.move_to(side * w * .22, h / 2 - 6); c.line_to(side * w * .34, h / 2 + 62); c.line_to(side * w * .06, h / 2 - 6); c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    box(c, -w / 2, -h / 2, w, h, h * .42, (1, 1, 1), INK, 6, 0)
    c.move_to(side * w * .22 - side * 3, h / 2 - 4); c.line_to(side * w * .06 + side * 3, h / 2 - 4); c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.stroke()
    word(c, q, 0, 0)
    c.restore()


def stamp(c, s, x, y, u, rot=-14, col=RED, size=120):
    """A rubber stamp that comes down hard: u is the time since it fell."""
    if u < 0:
        return
    k = 1 + 1.6 * max(0, 1 - u / .11) ** 2
    q = txt(s, size, "#%02x%02x%02x" % tuple(int(v * 255) for v in col), "#000000", 0)
    w, h = q.get_width() + 70, q.get_height() + 34
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    rr(c, -w / 2, -h / 2, w, h, 18); c.set_source_rgba(1, .97, .9, .72); c.fill_preserve(); c.set_source_rgba(*col, .95); c.set_line_width(12); c.stroke()
    rr(c, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 10); c.set_line_width(4); c.stroke()
    word(c, q, 0, 0)
    c.restore()


def coin(c, x, y, r, s, spin=1.0):
    c.save(); c.translate(x, y); c.scale(max(.05, abs(spin)), 1)
    c.arc(r * .06, r * .09, r, 0, 7); c.set_source_rgba(0, 0, 0, .3); c.fill()
    g = cairo.LinearGradient(-r, -r, r, r); g.add_color_stop_rgb(0, 1, .88, .42); g.add_color_stop_rgb(1, .82, .52, .08)
    c.arc(0, 0, r, 0, 7); c.set_source(g); c.fill_preserve(); c.set_source_rgb(.36, .18, .03); c.set_line_width(r * .07); c.stroke()
    c.arc(0, 0, r * .78, 0, 7); c.set_line_width(r * .04); c.stroke()
    word(c, txt(s, int(r * .72), "#5a2c05", "#fff0b0", 3), 0, 0)
    c.restore()


def meter(c, x, y, k, value, t):
    """A taxi meter for interest."""
    if k <= .02:
        return
    c.save(); c.translate(x, y); c.scale(k, k)
    box(c, -330, -170, 660, 340, 34, (.13, .13, .15), INK, 8)
    box(c, -290, -70, 580, 170, 14, (.03, .05, .03), (.35, .35, .38), 5, 0)
    word(c, txt("ब्याज का meter", 54, "#ffd36a", "#000000", 0), 0, -118)
    on = math.sin(t * 9) > -.6
    word(c, txt(f"₹{int(value):,}", 128, "#ff4a30" if on else "#ff8a70", "#300500", 4), 0, 14)
    c.arc(280, -126, 14, 0, 7); c.set_source_rgb(*((1, .2, .1) if on else (.3, .05, .05))); c.fill()
    c.restore()


def envelope(c, x, y, k, s="BANK", rot=0, good=False):
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    box(c, -260, -160, 520, 320, 12, (.95, .90, .78) if not good else (.99, .97, .90), INK, 7)
    c.move_to(-258, -158); c.line_to(0, 40); c.line_to(258, -158); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    box(c, -240, 60, 210, 74, 8, (.72, .10, .10) if not good else GREEN, INK, 4, 0)
    word(c, txt(s, 50, "#ffffff", "#000000", 0), -135, 97)
    c.restore()


def letter(c, x, y, k, head, lines, col=RED, rot=0):
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    box(c, -330, -420, 660, 840, 8, (.99, .98, .93), INK, 6)
    c.rectangle(-330, -420, 660, 118); c.set_source_rgb(*col); c.fill()
    word(c, txt(head, 66, "#ffffff", "#000000", 0), 0, -361)
    for i in range(9):
        w = 560 - (i * 67) % 210
        c.rectangle(-280, -236 + i * 52, w, 13); c.set_source_rgba(.2, .15, .15, .30); c.fill()
    for i, s in enumerate(lines):
        word(c, txt(s, 70, "#1b0d08", "#fdfaf0", 12), 0, 250 + 84 * i - 42 * (len(lines) - 1))
    c.restore()


def bpass(c, x, y, k, rot=0, tear=0.0):
    """The boarding pass of the restaurant; tear pulls the right piece away."""
    if k <= .02:
        return
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k)
    box(c, -430, -190, 610, 380, 26, (.99, .97, .92), INK, 6)
    c.save(); rr(c, -430, -190, 610, 380, 26); c.clip(); c.rectangle(-430, -190, 610, 92); c.set_source_rgb(.10, .33, .62); c.fill(); c.restore()
    word(c, txt("BOARDING PASS", 56, "#ffffff", "#000000", 0), -125, -144)
    word(c, txt("₹100", 150, "#c4181a", "#ffffff", 6), -185, 10)
    word(c, txt("किस्सा AIRWAYS", 44, "#1b0d08", "#000000", 0, "SemiBold"), -185, 130)
    c.save(); c.translate(80, 20); c.rotate(-.5); c.scale(1.2, 1.2); plane_icon(c, (.10, .33, .62)); c.restore()
    c.save(); c.translate(60 * tear, -20 * tear); c.rotate(.12 * tear)
    box(c, 186, -190, 244, 380, 26, (1, .90, .55), INK, 6)
    word(c, txt("SEAT", 42, "#1b0d08", "#000000", 0), 308, -120); word(c, txt("12A", 92, "#1b0d08", "#000000", 0), 308, -50)
    for i in range(16):
        c.rectangle(214 + i * 12, 40, 3 + (i * 7) % 7, 110); c.set_source_rgb(*INK); c.fill()
    c.restore(); c.restore()


def plane_icon(c, col, s=1.0):
    c.save(); c.scale(s, s); c.set_source_rgb(*col)
    c.save(); c.scale(80, 13); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
    for d in (1, -1):
        c.move_to(16, d * 6); c.line_to(-26, d * 62); c.line_to(-42, d * 62); c.line_to(-16, d * 6); c.close_path(); c.fill()
        c.move_to(-56, d * 4); c.line_to(-76, d * 28); c.line_to(-86, d * 28); c.line_to(-74, d * 3); c.close_path(); c.fill()
    c.restore()


def house(c, x, y, k, a=1.0, lit=True):
    c.save(); c.translate(x, y); c.scale(k, k)
    if a < 1:
        c.push_group()
    box(c, -130, -40, 260, 190, 6, (.95, .80, .55), INK, 8)
    c.move_to(-175, -30); c.line_to(0, -170); c.line_to(175, -30); c.close_path(); c.set_source_rgb(.72, .22, .14); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    box(c, -34, 40, 68, 110, 4, (.42, .22, .10), INK, 6, 0)
    for q in (-96, 48):
        box(c, q, 2, 48, 48, 4, (1, .86, .40) if lit else (.25, .28, .38), INK, 5, 0)
    if a < 1:
        c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()


def dark(c, a, col=(0, 0, 0)):
    if a > 0:
        c.set_source_rgba(*col, a); c.paint()


def paper(c, t, col=((.17, .10, .08), (.30, .17, .10))):
    """Plain warm backdrop with slow rays for number scenes."""
    g = cairo.RadialGradient(960, 520, 60, 960, 540, 1150)
    g.add_color_stop_rgb(0, *col[1]); g.add_color_stop_rgb(1, *col[0]); c.set_source(g); c.paint()
    c.save(); c.translate(960, 540); c.rotate(t * .05)
    for i in range(16):
        c.move_to(0, 0); a = i * math.pi / 8
        c.line_to(1500 * math.cos(a), 1500 * math.sin(a)); c.line_to(1500 * math.cos(a + .2), 1500 * math.sin(a + .2)); c.close_path()
        c.set_source_rgba(1, .85, .6, .035); c.fill()
    c.restore()


def ray(c, x, y, ang, ln, w, a=.5, col=(1, .95, .7)):
    """The beam of an electric torch."""
    c.save(); c.translate(x, y); c.rotate(math.radians(ang))
    g = cairo.LinearGradient(0, 0, ln, 0); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.move_to(0, -5); c.line_to(ln, -w); c.line_to(ln, w); c.line_to(0, 5); c.close_path(); c.set_source(g); c.fill(); c.restore()


def confetti(c, t, n=70, a=1.0):
    for i in range(n):
        x = (i * 137.5 + 60 * math.sin(t * 1.4 + i)) % 1980 - 30
        y = ((t * (230 + (i * 53) % 190) + i * 97) % 1240) - 80
        c.save(); c.translate(x, y); c.rotate(t * (3 + i % 4) + i); c.scale(1, math.cos(t * 6 + i))
        c.rectangle(-9, -6, 18, 12); c.set_source_rgba(*((.98, .75, .15), (.9, .25, .2), (.2, .65, .9), (.3, .75, .35))[i % 4], a); c.fill(); c.restore()
