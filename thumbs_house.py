"""Thumbnails of the walking house story. Usage: thumbs_house.py <out folder>"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
_out = sys.argv[1]
sys.argv = ["x", str(HERE / "assets/voices/15-house-cut"), _out]
_n, __name__ = __name__, "pf"
_f = HERE / "storyboards/motion/house_full.py"
__file__ = str(_f)
exec(compile(_f.read_text(), str(_f), "exec"))
_s = (HERE / "thumbs_plane.py").read_text()
exec(compile("def rim(" + _s.split("\ndef rim(")[1].split("\ndef scene_(")[0], "thumbs_plane.py", "exec"))
exec(compile("def big(" + _s.split("\ndef big(")[1].split("\ndef A1(")[0], "thumbs_plane.py", "exec"))
OUT = Path(_out); OUT.mkdir(parents=True, exist_ok=True)


def face(q, who, x, y, k, flip=False, look=(.6, 0), brow=(18, -13), wide=1.4, mouth=None, tears=0, **arms):
    who.draw(q, x, y, k, {"legs": False, "flip": flip, "head": 3, **(arms or Q.rest(0)), "face": {"look": look, "brow": brow, "lid": .02, "wide": wide, "iris": .9, "mouth": mouth or {"open": .9, "wide": 1.0, "smile": -.2}, "tears": tears, "sweat": 0, "t": 1.2}})


def dust(c, x, y, n=9, r=58):
    c.push_group()
    for i in range(n):
        c.arc(x + 52 * i, y - 40 * abs(math.sin(i * 1.7)) - 5 * i, r * (.6 + .5 * abs(math.sin(i * 2.3))), 0, 7); c.set_source_rgb(.95, .84, .66); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(.72)


def D1(c):                                                      # the house walks towards a frightened man
    loc(c, "6:field_e", 960, 590, 1.05, None, 0, 0, 1.12)
    for i in range(5):                                          # speed lines
        c.rectangle(1560, 330 + 110 * i, 360, 14); c.set_source_rgba(1, 1, 1, .65); c.fill()
    rim(c, lambda q: home(q, 1230, 850, .415, 0, roll=30, tilt=-2.0, sh=0), w=8); dust(c, 1560, 850)
    rim(c, lambda q: face(q, DAY, 300, 1330, 1.72, look=(.8, 0)))
    big(c, "घर चल पड़ा!", 1130, 968, 215, "#ffe027", "#7a0a08", -2)


def D2(c):                                                      # the machine against the house
    loc(c, "6:road", 1000, 600, 1.06, None, 0, 0, 1.08)
    rim(c, lambda q: home(q, 560, 900, .40, 0, wheels=True, sh=0), w=8); rim(c, lambda q: fig(q, DIGGER, 1500, 960, 1.75, 0, 0, sway=0), w=8)
    big(c, "तोड़ो मत...", 1330, 130, 190, "#ffffff", "#c1120e", 2); big(c, "चला दो!", 960, 950, 280, "#ffe027", "#7a0a08", -2)


def D3(c):                                                      # what was behind the cloth
    dark_hall(c, 0, 1010, 450, 1.55, lambda: None, 0, 1010, 450, 3.4, .16)
    rim(c, lambda q: face(q, MUK, 330, 1330, 1.72, look=(.8, -.1), brow=(16, -12), mouth={"open": .75, "wide": 1.0, "smile": .3}, **{**Q.rest_n(0), "arm_f": {"up": 104, "bend": 20, "shape": "fist"}, "hold_f": lambda z: tool(z, HAMMER_, .93, .90, 1.35, 50)}))
    big(c, "दीवार में क्या था?", 1050, 945, 196, "#ffe027", "#7a0a08", -2)


for n, f in (("thumbnail_1", D1), ("thumbnail_2", D2), ("thumbnail_3", D3)):
    one(n, f)
