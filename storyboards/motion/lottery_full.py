"""The lottery story, whole film. Same stage and helpers as the scammer film. Usage: lottery_full.py <cut recordings> <out folder> [list | part a b file]"""
import re as _r
from pathlib import Path as _Q

_g = {1: .3, 2: .45, 3: .4, 4: .5, 5: .35, 6: .5, 7: .5, 8: .8, 9: 3.5, 10: .6, 11: .4, 12: .5, 13: .8, 14: .5, 15: .3, 16: .8, 17: .3, 18: .6, 19: 1.2, 20: .5, 21: .35, 22: .4, 23: .8, 24: 1.1, 25: 1.0, 26: .7, 27: .5, 28: 1.2, 29: .35, 30: .5, 31: .5, 32: .3, 33: .8,
      34: 1.3, 35: .6, 36: .6, 37: .8, 38: .4, 39: .4, 40: .9, 41: .6, 42: .5, 43: .6, 44: 1.3, 45: .5, 46: .3, 47: .35, 48: .6, 49: .7, 50: .8, 51: .8, 52: .7, 53: .9, 54: 1.3, 55: .9, 56: .7, 57: .5, 58: .8, 59: .5, 60: .5, 61: .35, 62: .35, 63: .7, 64: .8, 65: .3, 66: .6, 67: .9, 68: .6,
      69: 1.5, 70: .6, 71: .7, 72: .8, 73: .5, 74: .4, 75: .4, 76: .7, 77: .4, 78: .9, 79: .6, 80: 1.3, 81: .5, 82: .6, 83: .7, 84: .5, 85: 1.1, 86: .8, 87: .8, 88: .8, 89: .5, 90: .7, 91: 1.0, 92: .7, 93: 1.2, 94: .5, 95: 2.2, 96: .5, 97: .6, 98: .6, 99: .6, 100: .8, 101: .7}
_h = _Q(__file__).parent
_t = (_h / "scammer_full.py").read_text().replace("from scammer_words import", "from lottery_words import")
_t = _r.sub(r"_gap = \{.*?\}", lambda m: "_gap = " + repr(_g), _t, count=1, flags=_r.S)
_t = _t.replace('"SLOW = {4, 10, 19, 46, 48, 53, 54, 55, 70, 88}"', '"SLOW = {2, 7, 23, 25, 33, 50, 56, 71, 87, 91, 92}"')
_t = _t.replace('"scam_ch1.py", "scam_ch3.py", "scam_ch5.py", "scam_ch8.py"', '"lot_ch1.py", "lot_ch3.py", "lot_ch6.py", "lot_ch9.py"')
_t = _t.replace('"b": "#ff8a5c", "v": "#ffc4dd"', '"b": "#d8f0c0", "v": "#ffc4dd", "d": "#ffe27a", "u": "#ffc4dd", "c": "#a9f0c4", "x": "#ff9d8a"')
exec(compile(_t, str(_h / "scammer_full.py"), "exec"))
