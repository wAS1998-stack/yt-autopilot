"""Shared start of the thumbnail files: puts one film's stage and people at hand. Use: exec(source("beaver", out folder), globals())"""
from pathlib import Path

HERE = Path(__file__).parent


def source(film, rec, out):
    s = (HERE / "thumbs_plane.py").read_text()
    return f'''
import sys
from pathlib import Path
_here = Path({str(HERE)!r}); sys.argv = ["x", {str(rec)!r}, {str(out)!r}]
__name__ = "pf"; __file__ = str(_here / "storyboards/motion/{film}_full.py")
exec(compile(Path(__file__).read_text(), __file__, "exec"))
''' + "def rim(" + s.split("\ndef rim(")[1].split("\ndef scene_(")[0] + "\n\ndef big(" + s.split("\ndef big(")[1].split("\ndef A1(")[0] + '''

OUT.mkdir(parents=True, exist_ok=True)


def face(q, who, x, y, k, flip=False, look=(.6, 0), brow=(18, -13), wide=1.4, mouth=None, tears=0, sweat=0, head=3, **arms):
    who.draw(q, x, y, k, {"legs": False, "flip": flip, "head": head, **(arms or Q.rest(0)), "face": {"look": look, "brow": brow, "lid": .02, "wide": wide, "iris": .9, "mouth": mouth or {"open": .9, "wide": 1.0, "smile": -.2}, "tears": tears, "sweat": sweat, "t": 1.2}})
'''
