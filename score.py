"""Suspense music from real recorded instruments (FluidR3 GM, MIT licence). Written to cues, so it stops, builds and hits with the story.
Only plucked and struck notes play under the voice; bowed notes are kept for gaps, so nothing hums behind the words."""
import base64
import re
import subprocess
from pathlib import Path

import numpy as np

SR = 48000
DIR = Path(__file__).parent / "assets" / "notes"
NAMES = "C Db D Eb E F Gb G Ab A Bb B".split()
SRC = "https://raw.githubusercontent.com/gleitz/midi-js-soundfonts/gh-pages/FluidR3_GM/%s-ogg.js"
_c, _js = {}, {}


def note(inst, m):
    if (inst, m) in _c:
        return _c[inst, m]
    p = DIR / f"{inst}_{m}.ogg"
    if not p.exists():
        if inst not in _js:
            _js[inst] = subprocess.run(["curl", "-sf", SRC % inst], capture_output=True, text=True, check=True).stdout
        b = re.search(r'"%s%d": "data:audio/ogg;base64,([^"]+)"' % (NAMES[m % 12], m // 12 - 1), _js[inst])[1]
        DIR.mkdir(parents=True, exist_ok=True)
        p.write_bytes(base64.b64decode(b))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).copy()
    x = x[max(0, int(np.argmax(np.abs(x) > .02 * np.abs(x).max())) - 60):]
    _c[inst, m] = x / (np.abs(x).max() + 1e-6)
    return _c[inst, m]


class Score:
    def __init__(self, seconds):
        self.y = np.zeros((int(seconds * SR), 2), np.float32)
        self.k = 0                                       # moods can be moved up or down so scenes do not sound the same

    def play(self, inst, m, t, g=.5, pan=0.0, dur=None):
        x = note(inst, m if inst in ("timpani", "taiko_drum", "woodblock") else m + self.k)
        if dur:
            x = x[:int(dur * SR)].copy()
            k = min(len(x), int(.25 * dur * SR) + 1)
            x[-k:] *= np.linspace(1, 0, k)
        a = int(t * SR)
        x = x[:max(0, len(self.y) - a)]
        for c, s in ((0, -1), (1, 1)):
            self.y[a:a + len(x), c] += x * g * (1 + s * pan * .7)

    def mute(self, a, b, fade=.06):                       # the music stops dead: the best suspense there is
        i, j, k = int(a * SR), int(b * SR), int(fade * SR)
        self.y[i - k:i] *= np.linspace(1, 0, k)[:, None]
        self.y[i:j] = 0

    # ---- moods. each fills a..b
    def mystery(self, a, b):                              # a heart, a clock and a lonely piano
        t, i = a, 0
        while t < b - .3:
            self.play("timpani", 38, t, .50); self.play("timpani", 38, t + .28, .30)
            m = (74, 77, 76, 69)[i % 4]
            self.play("acoustic_grand_piano", m, t + .62, .42, .4)
            self.play("acoustic_grand_piano", m - 12, t + .62, .20, -.3)
            t += 1.5; i += 1

    def playful(self, a, b, beat=.26):                    # the good days: tiptoe strings
        tune = (62, 69, 65, 69, 62, 70, 67, 70, 60, 69, 64, 69, 62, 69, 65, 72)
        i, t = 0, a
        while t < b - .15:
            self.play("pizzicato_strings", tune[i % 16], t, .55 if i % 4 == 0 else .36, (-.4, .4)[i % 2])
            if i % 4 == 0:
                self.play("contrabass", (38, 43, 45, 38)[i // 4 % 4], t, .30, dur=.45)
            if i % 8 == 6:
                self.play("music_box", tune[i % 16] + 24, t, .22, .5)
            t += beat; i += 1

    def sneak(self, a, b, beat=.42):                      # tiptoe: slow low strings with holes in them
        pat = (50, 0, 53, 52, 0, 49, 50, 0)
        i, t = 0, a
        while t < b - .15:
            if pat[i % 8]:
                self.play("pizzicato_strings", pat[i % 8], t, .55, (-.3, .3)[i % 2])
                self.play("pizzicato_strings", pat[i % 8] + 12, t, .22, (.3, -.3)[i % 2])
            if i % 8 == 4:
                self.play("music_box", 74 if i % 16 < 8 else 73, t, .22, .5)
            t += beat; i += 1

    def sad(self, a, b):                                  # a slow piano alone in an empty shop
        ch = ((50, 65, 69, 74), (46, 62, 65, 70), (43, 58, 62, 67), (45, 61, 64, 69))
        t, i = a, 0
        while t < b - .3:
            c = ch[i // 4 % 4]
            self.play("acoustic_grand_piano", c[i % 4], t, .5 if i % 4 == 0 else .36, (i % 4 - 1.5) * .25)
            t += .62; i += 1

    def chase(self, a, b, beat=.19, lift=1.0):            # evidence closes in: fast low strings, drums, growing louder
        pat = (50, 50, 57, 50, 53, 50, 56, 50)
        i, t = 0, a
        while t < b - .1:
            u = (t - a) / max(.1, b - a)
            g = .30 + .32 * u * lift
            up = 1 if u > .66 else 0
            self.play("pizzicato_strings", pat[i % 8] + up, t, g * (1.25 if i % 4 == 0 else .9), (-.45, .45)[i % 2])
            if i % 8 == 0:
                self.play("taiko_drum", 40, t, .38 + .3 * u)
            if i % 8 in (3, 6) and u > .4:
                self.play("timpani", 38, t, .3 + .2 * u, .3)
            t += beat; i += 1

    def hit(self, t, g=1.0):
        for m in (38, 41):
            self.play("taiko_drum", m, t, .8 * g)
        self.play("timpani", 38, t, .8 * g)
        for m, p in ((26, -.2), (38, .2), (39, 0)):
            self.play("acoustic_grand_piano", m, t, .5 * g, p)

    def shiver(self, a, b, notes=(62, 63, 68), g=.3):     # trembling strings, only where nobody speaks
        for q, m in enumerate(notes):
            self.play("tremolo_strings", m, a, g, (q - 1) * .5, dur=b - a)

    def tender(self, a, b, g=1.0, beat=.72):              # a soft piano with a music box far above
        ch = ((48, 60, 64, 67, 72, 67), (45, 57, 60, 64, 69, 64), (41, 53, 57, 60, 65, 60), (43, 55, 59, 62, 67, 62))
        t, i = a, 0
        while t < b - .5:
            n = ch[i // 6 % 4]
            self.play("acoustic_grand_piano", n[i % 6], t, (.46 if i % 6 == 0 else .32) * g, (i % 6 - 2.5) * .15)
            if i % 12 == 5:
                self.play("music_box", n[4] + 12, t, .20 * g, .5)
            t += beat / 2; i += 1

    def bright(self, a, b, g=1.0, beat=.235):             # hope: plucked strings in a major key, drum on one
        ch = ((48, 60, 64, 67), (43, 59, 62, 67), (45, 60, 64, 69), (41, 57, 60, 65))
        t, i = a, 0
        while t < b - .15:
            n = ch[i // 8 % 4]
            self.play("pizzicato_strings", n[1 + (0, 1, 2, 1, 2, 1, 2, 1)[i % 8]] + 12 * (i % 4 == 2), t, (.50 if i % 4 == 0 else .34) * g, (-.4, .4)[i % 2])
            if i % 8 == 0:
                self.play("contrabass", n[0], t, .5 * g, dur=1.5); self.play("taiko_drum", 43, t, .30 * g); self.play("acoustic_grand_piano", n[1], t, .34 * g)
            if i % 8 == 4:
                self.play("acoustic_grand_piano", n[3], t, .28 * g, .3)
            t += beat; i += 1

    def folk(self, a, b, beat=.25, g=1.0):                # a village day: a plucked string tune over a hand drum
        tune = (62, 0, 66, 69, 71, 69, 66, 64, 62, 0, 64, 66, 69, 66, 64, 0, 62, 0, 66, 69, 74, 71, 69, 0, 71, 69, 66, 64, 62, 64, 62, 0)
        t, i = a, 0
        while t < b - .15:
            m = tune[i % 32]
            if m:
                self.play("sitar", m, t, (.40 if i % 4 == 0 else .29) * g, (-.25, .25)[i % 2], dur=.9)
            if i % 8 in (0, 3, 6):
                self.play("taiko_drum", 43 if i % 8 else 40, t, (.34 if i % 8 == 0 else .20) * g)
            if i % 8 in (2, 4, 7):
                self.play("woodblock", 74, t, .10 * g, .4, dur=.2)
            if i % 8 == 0:
                self.play("contrabass", (38, 38, 43, 45)[i // 8 % 4], t, .30 * g, dur=.6)
            t += beat; i += 1

    def done(self):
        return self.y / (np.abs(self.y).max() + 1e-6) * .8
