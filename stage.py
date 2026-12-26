"""The stage for puppet films: backgrounds, camera, props, steam, words, speaking mouths, sound and film writing. Films import it."""
import math
import subprocess as sp
import sys
from functools import lru_cache
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

import assemble_voice as AV
import engine as E
import pipeline as PL
import puppet as P
import sound as S

ROOT = Path(__file__).resolve().parent
A = ROOT / "assets/puppets"
W, H, FPS, SR = 1920, 1080, 30, 48000


class Voice:
    """Puts recorded lines [(file, start second)] on one track, lines captions up with the real pauses, and moves mouths."""

    def __init__(self, rec, lines, texts, end, words=None):
        """words: {file name: start second of every written word}; with them every phrase appears exactly when it is said."""
        self.y, self.caps, self.span = np.zeros(int(end * SR), np.float32), [], []
        for (n, t), text in zip(lines, texts):
            x, _ = sf.read(Path(rec) / f"{n}.flac", dtype="float32")
            on = np.nonzero(np.abs(x) > .012)[0]
            r0 = max(0, on[0] - 500) / SR
            x = x[max(0, on[0] - 500):on[-1] + 3000]
            raw = sp.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-af", AV.EQ, "-f", "f32le", "-"], input=x.tobytes(), capture_output=True, check=True).stdout
            x = np.frombuffer(raw, np.float32).copy()
            x[:300] *= np.linspace(0, 1, 300)
            x[-2400:] *= np.linspace(1, 0, 2400)
            x *= .15 / np.sqrt(np.mean(x[np.abs(x) > .02] ** 2))
            k = int(t * SR)
            self.y[k:k + len(x)] += x[:len(self.y) - k]
            d = len(x) / SR
            if words and n in words:
                w, ch, i = [max(0, v - r0) for v in words[n]], [], 0
                for _, _, c in E.caption_chunks(text, 0, 1):
                    ch.append((i, c))
                    i += len(c.split())
                assert i == len(w), (n, i, len(w))
                self.caps.append([(t + max(0, w[a] - .04), t + (w[ch[j + 1][0]] - .04 if j + 1 < len(ch) else d + .12), c) for j, (a, c) in enumerate(ch)])
            else:
                xs, ys, _, _ = AV.align(text, AV.gaps(x), d)
                self.caps.append([(t + float(np.interp(a, xs, ys)), t + float(np.interp(b, xs, ys)), w) for a, b, w in AV.even(text, d)])
            self.span.append((round(t, 2), round(t + d, 2)))
        h = SR // FPS
        q = self.y[:len(self.y) // h * h].reshape(-1, h)
        e = np.sqrt(np.mean(q ** 2, 1))
        self.e = np.clip(e / np.percentile(e[e > .02], 88), 0, 1.15)
        d = np.sqrt(np.mean(np.diff(self.y, prepend=0)[:q.size].reshape(-1, h) ** 2, 1))
        b = np.where(self.e > .1, d / (self.e + .05), 0)
        self.b = np.clip(b / (np.percentile(b[b > 0], 85) + 1e-6), 0, 1)

    def loud(self, t):
        return self.e[min(len(self.e) - 1, max(0, int(t * FPS)))]

    def lips(self, t, smile=.5):
        """Mouth follows the sound: loud = open, hissing sounds = wide, round vowels = narrow."""
        i = min(len(self.e) - 2, max(1, int(t * FPS)))
        o = .25 * self.e[i - 1] + .75 * self.e[i]
        return {"open": max(0, o - .1) * .95, "wide": .78 + .34 * self.b[i], "smile": smile}


def bg(n, blur=0, dark=1.0):
    a = cv2.imread(str(A / f"{n}.png"))[..., :3]
    a = cv2.resize(a, (1920, 1280), interpolation=cv2.INTER_LANCZOS4)
    a = cv2.addWeighted(a, 1.5, cv2.GaussianBlur(a, (0, 0), 1.6), -.5, 0)
    if blur:
        q = cv2.resize(a, (480, 320), interpolation=cv2.INTER_AREA)
        a = cv2.resize(cv2.GaussianBlur(q, (0, 0), blur / 4), (1920, 1280), interpolation=cv2.INTER_CUBIC)
    a = cv2.convertScaleAbs(a, alpha=dark)
    return P.surf(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]))


BOX = [(19, 81, 401, 219), (454, 147, 404, 153), (934, 29, 194, 312), (1230, 50, 280, 267), (31, 366, 339, 245), (415, 382, 336, 251), (798, 402, 325, 229), (1156, 397, 369, 209), (35, 688, 336, 267),
       (420, 684, 355, 283), (830, 748, 307, 208), (1279, 640, 144, 364)]
FULL, EMPTY, DRINK, SAMOSA, LEG, PURI, CURRY, NOODLE, RICE, PIZZA, SWEET, SPOON = range(12)
_pr = cv2.imread(str(A / "props.png"), -1)
_fr = cv2.GaussianBlur
PROP = [P.surf(P.grow(_pr[y - 4:y + h + 4, x - 4:x + w + 4])) for x, y, w, h in BOX]


def soft(a, s):
    b = cv2.copyMakeBorder(a, 40, 40, 40, 40, cv2.BORDER_CONSTANT)
    al = b[..., 3:] / 255.
    m = _fr((b[..., :3] * al).astype(np.float32), (0, 0), s)
    k = _fr(b[..., 3].astype(np.float32), (0, 0), s)
    return np.dstack([np.clip(m / np.maximum(k[..., None] / 255, 1e-3), 0, 255), k]).astype(np.uint8)


NEAR = {i: P.surf(soft(_pr[BOX[i][1] - 4:BOX[i][1] + BOX[i][3] + 4, BOX[i][0] - 4:BOX[i][0] + BOX[i][2] + 4], 5)) for i in (LEG, SWEET, CURRY, SAMOSA)}
_y, _x = np.mgrid[0:H, 0:W].astype(np.float32)
_v = np.clip((np.hypot((_x - W / 2) / (W * .62), (_y - H / 2) / (H * .68)) - .55) * 1.05, 0, 1) ** 1.5
VIG = P.surf(np.dstack([np.full((H, W), 16, np.uint8), np.full((H, W), 6, np.uint8), np.full((H, W), 8, np.uint8), (_v * 190).astype(np.uint8)]))
_g = np.clip(1 - np.hypot(*np.mgrid[-1:1:200j, -1:1:200j]), 0, 1) ** 1.6
PUFF = P.surf(np.dstack([np.full((200, 200, 3), 245, np.uint8), (_g * 255).astype(np.uint8)]))
GLOW = P.surf(np.dstack([np.full((200, 200), 90, np.uint8), np.full((200, 200), 190, np.uint8), np.full((200, 200), 255, np.uint8), (_g * 255).astype(np.uint8)]))


def ez(t, a, b):
    u = min(1, max(0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def pop(t, a, d=.32):
    """0 -> overshoot -> 1"""
    u = (t - a) / d
    return 0 if u <= 0 else 1 if u >= 1 else 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2


def mix(a, b, u):
    return a + (b - a) * u


def blink(t, *at):
    return max([max(0, 1 - abs(t - a) / .085) for a in at] + [0])


def back(c, s, cx, cy, z, par=.5, top=-110):
    """Far picture under the camera: it moves less than the people do."""
    zz = 1 + (z - 1) * par
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(zz, zz)
    c.translate(-W / 2 - (cx - W / 2) * par, -H / 2 - (cy - H / 2) * par + top)
    c.set_source_surface(s, 0, 0)
    c.get_source().set_filter(cairo.FILTER_GOOD)
    c.get_source().set_extend(cairo.EXTEND_PAD)
    c.paint()
    c.restore()


def cam(c, cx, cy, z, rot=0):
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.rotate(math.radians(rot))
    c.translate(-cx, -cy)


def prop(c, i, x, y, k=1.0, rot=0, base=False, lib=None):
    if k < .01:
        return
    s = (lib or PROP)[i]
    w, h = s.get_width() / (1 if lib else 2), s.get_height() / (1 if lib else 2)
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(rot))
    c.scale(k, k)
    c.translate(-w / 2, -h if base else -h / 2)
    P.put(c, s, 1 if lib else .5)
    c.restore()


def shadow(c, x, y, w, a=.35):
    c.save()
    c.translate(x, y)
    c.scale(w, w * .13)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, .1, .03, 0, a)
    g.add_color_stop_rgba(.6, .1, .03, 0, a * .7)
    g.add_color_stop_rgba(1, .1, .03, 0, 0)
    c.set_source(g)
    c.arc(0, 0, 1, 0, 7)
    c.fill()
    c.restore()


def steam(c, x, y, t, n=5, k=1.0, a=.22):
    for i in range(n):
        u = (t * .38 + i / n) % 1
        c.save()
        c.translate(x + math.sin(t * 1.3 + i * 2.1) * 14 * k + (i % 3 - 1) * 16 * k, y - u * 170 * k)
        q = (.35 + u * .8) * k
        c.scale(q, q)
        c.translate(-100, -100)
        P.put(c, PUFF, 1, a * math.sin(math.pi * u))
        c.restore()


def light(c, s, x, y, k, a):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.translate(-100, -100)
    c.set_operator(cairo.OPERATOR_ADD)
    P.put(c, s, 1, max(0, a))
    c.restore()


def rubble(c, x, y, t, k=1.0, n=22, w=420, floor=1200, rate=.62, seed=0, shade=(.27, .235, .215)):
    """Small pieces keep breaking off along the crack."""
    for i in range(n):
        ph = (t * rate * (.7 + .6 * ((i * 37 + seed) % 10) / 10) + ((i * 53 + seed) % 97) / 97) % 1.35
        u = ph * 1.05
        x0 = x + (((i * 71 + seed) % 100) / 100 - .5) * w
        xx, yy = x0 + (((i * 29) % 100) / 100 - .5) * 160 * u * k, y + (30 * u + 760 * u * u) * k
        if yy > floor:
            continue
        r = (3 + (i * 31 + seed) % 11) * k
        c.save()
        c.translate(xx, yy)
        c.rotate(u * (4 + i % 6) * (1 if i % 2 else -1))
        m = 5 + i % 3
        pt = [(r * (.55 + .5 * ((i * 7 + j * j * 5) % 9) / 8) * math.cos(j * 2 * math.pi / m), r * (.5 + .45 * ((i * 5 + j * 11) % 7) / 6) * math.sin(j * 2 * math.pi / m)) for j in range(m)]
        for j, q in enumerate(pt):
            (c.move_to if j == 0 else c.line_to)(*q)
        c.close_path()
        g = cairo.LinearGradient(-r, 0, r, 0)                        # cold on one side, warm on the other
        g.add_color_stop_rgba(0, shade[0] * .7, shade[1] * .9, shade[2] * 1.5, 1)
        g.add_color_stop_rgba(1, shade[0] * 1.9, shade[1] * 1.4, shade[2] * .9, 1)
        c.set_source(g)
        c.fill_preserve()
        c.set_source_rgba(.05, .035, .03, 1)
        c.set_line_width(max(1.0, r * .12))
        c.stroke()
        c.restore()


def dustfall(c, x, y, t, k=1.0, n=12, w=420, a=.16):
    for i in range(n):
        q = (t * (.22 + (i % 5) * .05) + i * .37) % 1
        c.save()
        c.translate(x + (((i * 61) % 100) / 100 - .5) * w + 18 * math.sin(t + i), y + 420 * q * k)
        s = (.4 + 1.5 * q) * k
        c.scale(s, s * 1.3)
        c.translate(-100, -100)
        P.put(c, PUFF, 1, a * math.sin(math.pi * q))
        c.restore()


@lru_cache(None)
def txt(s, size, col="#ffffff", edge="#1a0d08", ew=8, kind="ExtraBold"):
    f = ImageFont.truetype(str(ROOT / f"assets/fonts/Anek-{kind}.ttf"), size, layout_engine=ImageFont.Layout.RAQM)
    b = f.getbbox(s, stroke_width=ew)
    im = Image.new("RGBA", (b[2] - b[0] + 20, b[3] - b[1] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), s, font=f, fill=col, stroke_width=ew, stroke_fill=edge)
    return P.surf(cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA))


def word(c, s, x, y, k=1.0, rot=0, alpha=1.0):
    if k <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(rot))
    c.scale(k, k)
    c.translate(-s.get_width() / 2, -s.get_height() / 2)
    P.put(c, s, 1, alpha)
    c.restore()


def cut(png, x0=None, y0=None, x1=None, y1=None):
    """One object from a transparent picture: (surface at double size). Paint it with P.put(c, s, .5)."""
    a = cv2.imread(str(A / f"{png}.png"), -1)[y0:y1, x0:x1]
    return P.surf(P.grow(a))


def tint(c, draw, col):
    """Draws something and colours only that thing: night, fire light, shadow."""
    c.push_group()
    draw()
    c.set_operator(cairo.OPERATOR_ATOP)
    c.set_source(col) if isinstance(col, cairo.Pattern) else c.set_source_rgba(*col)
    c.paint()
    c.pop_group_to_source()
    c.paint()


def caption(c, caps, t, col="#ffffff"):
    for a, b, s in caps:
        if a <= t < b:
            q = txt(s, 64, col, "#140a06", 9)
            u = min(1, (t - a) / .12)
            word(c, q, W / 2, 1000 + 14 * (1 - u), .92 + .08 * u, 0, u)


def sound_mix(out, voice, fx_list, music, end, mg=.30, md=4.0):
    n = int(end * SR)
    v = voice[:n].copy()
    v *= .12 / np.sqrt(np.mean(v[np.abs(v) > .02] ** 2))
    fx = np.zeros((n, 2), np.float32)
    for q in fx_list:
        name, t, g, pan = q[:4]
        x = S.load(name)
        if len(q) > 4:                                       # only the first seconds, faded out
            x = x[:int(q[4] * SR)].copy()
            x[-len(x) // 3:] *= np.linspace(1, 0, len(x[-len(x) // 3:]))
        k = int(t * SR)
        m = min(len(x), n - k)
        r = np.sqrt(np.mean(x[:min(m, SR)] ** 2)) + 1e-4
        g = g * .30 * min(1.6, (.16 / r) ** .55)
        fx[k:k + m, 0] += x[:m] * g * math.cos((pan + 1) * math.pi / 4) * 1.41
        fx[k:k + m, 1] += x[:m] * g * math.sin((pan + 1) * math.pi / 4) * 1.41
    fx *= PL.duck(np.ones(n, np.float32), v, 2.5)[:, None]
    mu = music[:n]
    mu = np.pad(mu, ((0, n - len(mu)), (0, 0))) * mg * PL.duck(np.ones(n, np.float32), v, md)[:, None]
    mx = v[:, None] + fx + mu
    mx[-int(.3 * SR):] *= np.linspace(1, 0, int(.3 * SR))[:, None]
    db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    on = np.abs(v) > .02
    print("voice %.1f, effects %.1f, music %.1f dB while someone speaks" % (db(v[on]), db(fx[on]), db(mu[on])))
    sf.write(out, mx, SR, subtype="FLOAT")


def write(frame, a, b, dst):
    f = sp.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-tune", "animation", "-crf", "17", "-g", "60",
                  "-threads", "1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", dst], stdin=sp.PIPE)
    for i in range(a, b):
        f.stdin.write(cv2.cvtColor(frame(i), cv2.COLOR_BGR2RGB).tobytes())
    f.stdin.close()
    f.wait()


def film(frame, out, end, mix_sound):
    """Command line of every film: <recordings> <out folder> [times to look at | part a b file]"""
    n = int(round(end * FPS))
    q = sys.argv[3:]
    if q[:1] == ["part"]:
        return write(frame, int(q[1]), int(q[2]), q[3])
    if q:
        ims = [cv2.resize(frame(int(float(t) * FPS)), (960, 540), interpolation=cv2.INTER_AREA) for t in q[0].split(",")]
        ims += [ims[0] * 0] * (len(ims) % 2)
        cv2.imwrite(str(out / "look.jpg"), np.vstack([np.hstack(ims[k:k + 2]) for k in range(0, len(ims), 2)]), [1, 88])
        return
    mix_sound(out / "mix.wav")
    sp.run([sys.executable, str(ROOT / "master.py"), str(out / "mix.wav"), str(out / "a.m4a")], check=True)
    jobs = [sp.Popen([sys.executable, *sys.argv[:3], "part", str(a), str(b), str(out / f"v{k}.mp4")]) for k, a, b in ((1, 0, n // 2 // 30 * 30), (2, n // 2 // 30 * 30, n))]
    if any([j.wait() for j in jobs]):
        sys.exit("a part failed")
    (out / "l.txt").write_text("file 'v1.mp4'\nfile 'v2.mp4'\n")
    sp.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(out / "l.txt"), "-i", str(out / "a.m4a"), "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", str(out / "sample.mp4")], check=True)
