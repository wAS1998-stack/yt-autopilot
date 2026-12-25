"""Thumbnails of the lottery story. Usage: thumbs_lottery.py <out folder>"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
_out = sys.argv[1]
sys.argv = ["x", str(HERE / "assets/voices/14-lottery-cut"), _out]
_n, __name__ = __name__, "pf"
_f = HERE / "storyboards/motion/lottery_full.py"
__file__ = str(_f)
exec(compile(_f.read_text(), str(_f), "exec"))
_s = (HERE / "thumbs_plane.py").read_text()
exec(compile("def rim(" + _s.split("\ndef rim(")[1].split("\ndef scene_(")[0], "thumbs_plane.py", "exec"))
exec(compile("def big(" + _s.split("\ndef big(")[1].split("\ndef A1(")[0], "thumbs_plane.py", "exec"))
OUT = Path(_out); OUT.mkdir(parents=True, exist_ok=True)


def bgd(c, n, x0, x1, cx=960, cy=560, z=1.0, col=None, blur=3, draw=None):
    c.save(); c.rectangle(x0, 0, x1 - x0, H); c.clip(); loc(c, n, cx, cy, z, draw, 0, blur)
    if col:
        c.set_source_rgba(*col); c.paint()
    c.restore()


def rays(c, x, y, col, a=.20):
    for i in range(18):
        b = i * math.pi / 9
        c.move_to(x, y); c.line_to(x + 2400 * math.cos(b), y + 2400 * math.sin(b)); c.line_to(x + 2400 * math.cos(b + .17), y + 2400 * math.sin(b + .17)); c.close_path(); c.set_source_rgba(*col, a); c.fill()


def bolt(c, x=960):
    p = [(x + (-1) ** i * 22, H * i / 12) for i in range(13)]
    for w, col in ((40, (.10, .02, .02)), (24, (.90, .10, .10)), (8, (1, .85, .7))):
        c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.set_source_rgb(*col); c.set_line_width(w); c.stroke()


def hiding(q, x, y, k, flip=False, tears=2, **arms):
    DIM.draw(q, x, y, k, {"legs": False, "flip": flip, "head": 4, **(arms or Q.rest(0)), "face": {"look": (.75, -.05), "brow": (20, -13), "lid": .04, "wide": 1.38, "iris": .9, "mouth": {"open": 0, "wide": 1, "smile": 0}, "tears": tears, "sweat": 0, "t": 1.2}})


def glad(q, x, y, k):
    DIN.draw(q, x, y, k, {"legs": False, "head": -3, **Q.cheer(0), "face": {"look": (.3, -.3), "brow": (10, 6), "lid": 0, "wide": 1.2, "mouth": {"open": .8, "wide": 1.15, "smile": 1}, "t": 1}})


def night(c, z=1.0, cx=960, cy=600, n=8, x0=1010, dx=118):
    def go():
        light(c, GLOW, 1050, 700, 5, .5); window_boy(c, 1.0); light(c, GLOW, 672, 530, 3.2, .55); line_up(c, 0, n, x0, dx, 880, .92, True, 1, (.05, .08, .26, .18))
    loc(c, "5:lane_n", cx, cy, z, go, 0, 0, 1.25)


def C1_(c):                                                     # outside his own house
    night(c, 1.28, 815, 640, 6, 1175, 112)
    rim(c, lambda q: hiding(q, 300, 1330, 1.72, tears=1))
    big(c, "₹25 करोड़", 1240, 150, 260, "#ffe027", "#7a0a08", -2); big(c, "की सज़ा!", 1330, 940, 230, "#ffffff", "#c1120e", -2)


def C2_(c):                                                     # five days apart
    bgd(c, "5:lane", 0, 960, 960, 600, 1.0, (1, .66, .08, .55)); rays(c, 480, 700, (1, .95, .5), .30)
    bgd(c, "5:lane_n", 960, 1920, 560, 600, 1.25, None, 1, lambda: (light(c, GLOW, 672, 530, 4, .5), window_boy(c, 1.0, cake=False))); bolt(c)
    c.save(); c.rectangle(0, 0, 945, H); c.clip(); rim(c, lambda q: (glad(q, 480, 1220, 1.06), fig(q, GARLAND, 482, 1130, 1.12, 0, 0, sway=0))); c.restore()
    c.save(); c.rectangle(975, 0, 945, H); c.clip(); rim(c, lambda q: hiding(q, 1590, 1330, 1.60, True, 1)); c.restore()
    big(c, "जीते ₹25 करोड़", 480, 965, 158, "#ffe027", "#7a0a08", -2); big(c, "5 दिन बाद...", 1440, 965, 178, "#ffffff", "#c1120e", 2)


def C3_(c):                                                     # everybody wants, he has nothing
    bgd(c, "5:lane", 0, 1920, 960, 600, 1.12, (.10, .06, .20, .28), 4)
    for i, (x, f) in enumerate(((100, 0), (290, 0), (1665, 1), (1850, 1))):
        fig(c, QUEUE[(i * 5 + 1) % 6], x, 1090, 1.72, 0, 0, bool(f), sway=0)
    rim(c, lambda q: DIN.draw(q, 960, 1360, 1.62, {"legs": False, "head": 0, **Q.head_both(DIN, 0), "face": {"look": (0, -.1), "brow": (20, -14), "lid": .02, "wide": 1.42, "iris": .85, "mouth": {"open": .9, "wide": .95, "smile": -.7}, "tears": 2, "sweat": 3, "t": 1.2}}))
    big(c, "जीते 25 करोड़", 960, 120, 190, "#ffe027", "#7a0a08", -1); big(c, "खाते में ₹0!", 960, 960, 235, "#ffffff", "#c1120e", -2)


for n, f in (("thumbnail_1", C1_), ("thumbnail_2", C2_), ("thumbnail_3", C3_)):
    one(n, f)
