"""One stage for every new film: takes the scammer film's stage and puts in this film's words, pauses, chapters and caption colours."""
import re
from pathlib import Path

HERE = Path(__file__).parent


def source(film, chapters, gap, slow=(), colours=None, outro=10.5):
    """The program text of a film; run it with exec in the film's own file."""
    t = (HERE / "scammer_full.py").read_text().replace("from scammer_words import", f"from {film}_words import")
    t = re.sub(r"_gap = \{.*?\}", lambda m: "_gap = " + repr(gap), t, count=1, flags=re.S)
    t = t.replace('"SLOW = {4, 10, 19, 46, 48, 53, 54, 55, 70, 88}"', repr("SLOW = " + repr(set(slow) or {0})))
    t = t.replace('"OUTRO = 10.5"', f'"OUTRO = {outro}"')
    t = t.replace('"scam_ch1.py", "scam_ch3.py", "scam_ch5.py", "scam_ch8.py"', ", ".join(f'"{c}"' for c in ["common.py", *chapters] if (HERE / c).exists()))
    c = {"d": "#ffe27a", "p": "#ffc4dd", "e": "#ffc48a", "x": "#ff9d8a", **(colours or {})}
    t = t.replace('"b": "#ff8a5c", "v": "#ffc4dd"', '"b": "#ff8a5c", "v": "#ffc4dd", ' + ", ".join(f'"{k}": "{v}"' for k, v in c.items()))
    return t
