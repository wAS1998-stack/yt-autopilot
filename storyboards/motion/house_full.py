"""The walking house, whole film. Same stage and helpers as the scammer film. Usage: house_full.py <cut recordings> <out folder> [list | part a b file]"""
import re as _r
from pathlib import Path as _Q

_g = {1: .3, 2: .4, 3: .3, 4: .45, 5: .4, 6: .4, 7: .35, 8: .7, 9: .4, 10: 3.4, 11: .5, 12: .4, 13: .4, 14: .8, 15: .6, 16: .3, 17: .8, 18: 1.1, 19: .5, 20: 1.2, 21: .5, 22: .4, 23: .3, 24: .7, 25: .8, 26: 1.0, 27: .9, 28: .9,
      29: 1.3, 30: .6, 31: .4, 32: .6, 33: .35, 34: 1.0, 35: .5, 36: .4, 37: .4, 38: 1.4, 39: .6, 40: .6, 41: .5, 42: .3, 43: 1.1, 44: 1.0, 45: 1.0, 46: 1.2, 47: .3, 48: .7, 49: .5, 50: .5, 51: 1.2, 52: 1.4, 53: .6, 54: .8, 55: 1.0, 56: .9, 57: .8, 58: .4, 59: .7,
      60: 1.3, 61: .9, 62: 1.6, 63: .5, 64: .5, 65: .6, 66: .5, 67: .4, 68: .5, 69: 1.5, 70: .8, 71: .7, 72: .8, 73: 1.1, 74: .8, 75: .6, 76: .8, 77: 1.1, 78: 1.3, 79: .6, 80: .5, 81: .8, 82: .8, 83: 1.2, 84: .9, 85: .7, 86: .9, 87: 1.1, 88: .9, 89: .9, 90: .7, 91: .9,
      92: 2.2, 93: .5, 94: .6, 95: .6, 96: .7, 97: .8, 98: .6}
_h = _Q(__file__).parent
_t = (_h / "scammer_full.py").read_text().replace("from scammer_words import", "from house_words import")
_t = _r.sub(r"_gap = \{.*?\}", lambda m: "_gap = " + repr(_g), _t, count=1, flags=_r.S)
_t = _t.replace('"SLOW = {4, 10, 19, 46, 48, 53, 54, 55, 70, 88}"', '"SLOW = {9, 17, 25, 45, 48, 54, 62, 71, 72, 73, 76, 91}"')
_t = _t.replace('"scam_ch1.py", "scam_ch3.py", "scam_ch5.py", "scam_ch8.py"', '"hs_ch1.py", "hs_ch4.py", "hs_ch7.py", "hs_ch9.py"')
_t = _t.replace('"b": "#ff8a5c", "v": "#ffc4dd"', '"b": "#d8f0c0", "v": "#ffc4dd", "d": "#ffe27a", "p": "#ffc4dd", "e": "#ffc48a", "x": "#ff9d8a"')
exec(compile(_t, str(_h / "scammer_full.py"), "exec"))
