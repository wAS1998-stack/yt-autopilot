"""30 second upright reel for the Ambassador story, from the finished pictures. Usage: ambassador_reel.py <recordings> <pictures> <out folder> [times to look at]"""
import importlib.util as iu
import json
import subprocess as sp
import sys
from pathlib import Path

import cv2
import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import assemble_voice as AV
import engine as E
import motion as M
import pipeline as PL
import score
import sound as S

REC, PIC, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 48000
M.W, M.H, M.GW, M.GH = 1080, 1350, 160, 200
TOP = 330                                                     # the picture starts here; the headline stands above it
E.caption_chunks.__defaults__ = (3,)
_s = iu.spec_from_file_location("d", ROOT / "storyboards/motion/ambassador.py")
D = iu.module_from_spec(_s)
_s.loader.exec_module(D)
D = D.D
Y, WH, R = (255, 214, 48), (255, 255, 255), (214, 24, 24)

TAKE = {0: 2, 1: 1}
GAP = [.10, .10, .12, .12, .12, .22, .22]
NARR = [s["narration"] for s in json.load(open(ROOT / "storyboards/06-ambassador-reel.json"))["scenes"]]


def line(i):
    raw = sp.run(["ffmpeg", "-v", "error", "-i", str(REC / f"{i:02d}_{TAKE.get(i, 0)}.flac"), "-af", "atempo=1.06," + AV.EQ, "-ar", "48000", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).copy()
    on = np.nonzero(np.abs(x) > .012)[0]
    x = x[max(0, on[0] - 500):on[-1] + 3000]
    x[:300] *= np.linspace(0, 1, 300)
    x[-2400:] *= np.linspace(1, 0, 2400)
    return x * .15 / np.sqrt(np.mean(x[np.abs(x) > .02] ** 2))


t, ST, CAP, parts = .0, [], [], []
for i, s in enumerate(NARR):
    x = line(i)
    t += GAP[i]
    n = len(x) / SR
    ST.append(t)
    xs, ys, _, _ = AV.align(s, AV.gaps(x), n)
    CAP += [(t + float(np.interp(a, xs, ys)), t + float(np.interp(b, xs, ys)), w) for a, b, w in AV.even(s, n)]
    parts.append((t, x))
    t += n
END = round((t + .35) * FPS) / FPS
VO = np.zeros(int(END * SR), np.float32)
for a, x in parts:
    k = int(a * SR)
    VO[k:k + len(x)] += x[:len(VO) - k]

# start second, picture, centre x and y of the look (0..1), size, camera, sticker (text, second)
a = ST
SHOTS = [(0, "2.1", .69, .55, 1.0, "vertigo"), (a[0] + 1.9, "2.1", .70, .72, 1.45, "in"),
         (a[1] - .05, "10.0", .30, .6, 1.0, "left"), (a[1] + 2.35, "0.2", .27, .5, 1.0, "rise"),
         (a[2] - .05, "9.1", .50, .5, 1.12, "in"),
         (a[3] - .05, "15.0", .47, .5, 1.0, "in"), (a[3] + 2.0, "15.1", .36, .5, 1.0, "right"), (a[3] + 3.85, "20.1", .33, .5, 1.0, "in"),
         (a[4] - .05, "12.0", .50, .5, 1.0, "in"), (a[4] + 2.3, "12.1", .60, .55, 1.05, "in"),
         (a[5] - .08, "2.0", .64, .6, 1.0, "in"),
         (a[6] - .08, "2.2", .70, .5, 1.0, "vertigo"), (a[6] + 3.25, "29.0", .57, .40, 1.0, "orbit")]
TAG = [(a[1] + 1.9, a[2] - .1, "3 में से 2!", Y), (a[2] + .7, a[3] - .1, "1 साल WAITING!", Y), (a[3] + .35, a[3] + 1.95, "1983", Y), (a[3] + 3.9, a[4] - .1, "खेल पलट गया!", R),
       (a[4] + 2.35, a[5] - .1, "गाड़ी? वही की वही!", Y), (a[5] + .15, a[6] - .15, "2014: बंद!", R), (a[6] + .35, a[6] + 3.15, "3 गलतियाँ?", Y), (a[6] + 3.35, END, "पूरी कहानी channel पर", R)]
HOW = {2: "whip", 4: "zoom", 5: "leak", 7: "zoom", 8: "whip", 10: "zoom", 11: "whip"}
I0 = [round(s[0] * FPS) for s in SHOTS] + [round(END * FPS)]
_c = {}


def pic(n, i):
    if n not in _c:
        _, key, x, y, z, mv = SHOTS[n]
        img = cv2.imread(str(PIC / f"{key}.jpg"))
        fx = [q for q in D[key][3] if q[0] not in ("shine", "speed")]
        _c[n] = M.Shot(img, mv, ((x - .225) / .55, (y - .225) / .55), z, 1.0, D[key][2], fx, seed=n)
        for o in [o for o in _c if o < n - 1]:
            del _c[o]
    return _c[n].frame((i - I0[n]) / (I0[n + 1] - I0[n]), (i - I0[n]) / FPS)


def fit(s, size, col, wide, stroke=10):
    q = E.trim(E.text(s, size, col, "bold", stroke=stroke))
    return q if q.shape[1] <= wide else cv2.resize(q, None, fx=wide / q.shape[1], fy=wide / q.shape[1], interpolation=cv2.INTER_AREA)


H1, H2 = fit("₹80 करोड़ में बिक गई", 118, Y, 960), fit("सड़कों की KING!", 118, WH, 960)
BRAND = E.text("KISSA FILES", 36, E.AMBER, "bold")
TG = []
for q0, q1, s, c in TAG:
    w = fit(s, 104, WH if c == R else (20, 16, 12), 860, 0)
    b = E.box(w.shape[1] + 70, w.shape[0] + 46, c, 22, 1.0)
    E.blit(b, w, b.shape[1] / 2, b.shape[0] / 2, anchor="c")
    TG.append((q0, q1, b))
FADE = np.clip(np.minimum(np.arange(1350) / 40, (1349 - np.arange(1350)) / 40), 0, 1).astype(np.float32)[:, None, None]


def frame(i):
    t = i / FPS
    n = max(k for k in range(len(SHOTS)) if i >= I0[k])
    p = None
    for m in (n, n + 1):
        if 0 < m < len(SHOTS) and m in HOW and abs(i - I0[m] + .5) <= 5.5:
            p = M.blend(pic(m - 1, i), pic(m, i), min(1, max(0, (i - I0[m] + 5.5) / 11)), HOW[m])
            break
    if p is None:
        p = pic(n, i)
    bg = cv2.GaussianBlur(cv2.resize(p, (54, 96), interpolation=cv2.INTER_AREA), (0, 0), 5)
    f = cv2.convertScaleAbs(cv2.resize(bg, (W, H), interpolation=cv2.INTER_CUBIC), alpha=.30)
    f[TOP:TOP + 1350] = np.uint8(p * FADE + f[TOP:TOP + 1350] * (1 - FADE))
    k = 1 + .28 * max(0, 1 - t / .22) ** 2
    E.blit(f, H1, W / 2, 158, scale=k, anchor="c")
    E.blit(f, H2, W / 2, 278, scale=k, anchor="c")
    for q0, q1, b in TG:
        if q0 <= t < q1:
            u = min(1, (t - q0) / .22)
            E.blit(f, b, W / 2, 1255, scale=max(.05, E.back(u)) * (1 + .015 * np.sin(t * 7)), anchor="c")
    for q0, q1, s in CAP:
        if q0 <= t < q1:
            w = s.split()
            j = min(len(w) - 1, int((t - q0) / (q1 - q0) * len(w)))
            row = [E.text(x, 92, Y if z == j else WH, "bold", stroke=12) for z, x in enumerate(w)]
            tot = sum(r.shape[1] - 18 for r in row)
            z = min(1, 960 / tot) * (1 + .10 * max(0, 1 - (t - q0) / .12))
            x = W / 2 - tot * z / 2
            for r in row:
                E.blit(f, r, x + (r.shape[1] - 18) * z / 2, 1400, scale=z, anchor="c")
                x += (r.shape[1] - 18) * z
            break
    E.blit(f, BRAND, W / 2, 1740, anchor="c", alpha=.9)
    f[TOP + 1350 - 6:TOP + 1350, :int(W * t / END)] = Y[::-1]
    return f


FX = [("gavel", 1.0, 1.0, 0), ("cinematic-slam-big", .05, .8, 0), ("whoosh-medium-medium", a[1] - .25, .5, -.2), ("data-number-land", a[1] + 1.9, .9, 0), ("pop-medium-in", a[2] + .7, .7, .2), ("time-clock", a[2] + 1.2, .8, .3),
      ("celebration-popper", a[3] + .2, .6, .3), ("whoosh-medium-medium", a[3] + 1.8, .5, .2), ("cinematic-slam-big", a[3] + 3.9, .9, 0), ("whoosh-medium-medium", a[4] - .25, .5, -.2), ("pop-medium-in", a[4] + 2.35, .7, 0),
      ("mechanical-shutter-heavy", a[5] + .1, 1.0, 0), ("cinematic-drum-big", a[5] + .15, .9, 0), ("whoosh-medium-medium", a[6] - .25, .5, .2), ("pop-medium-in", a[6] + .35, .7, 0), ("notification-success-clear", a[6] + 3.35, .6, 0)]


def sound_mix(dst):
    n = len(VO)
    v = VO * .12 / np.sqrt(np.mean(VO[np.abs(VO) > .02] ** 2))
    fx = np.zeros((n, 2), np.float32)
    for name, t, g, pan in FX:
        x = S.load(name)
        k = int(max(0, t) * SR)
        m = min(len(x), n - k)
        r = np.sqrt(np.mean(x[:min(m, SR)] ** 2)) + 1e-4
        g = g * .30 * min(1.6, (.16 / r) ** .55)
        fx[k:k + m, 0] += x[:m] * g * np.cos((pan + 1) * np.pi / 4) * 1.41
        fx[k:k + m, 1] += x[:m] * g * np.sin((pan + 1) * np.pi / 4) * 1.41
    fx *= PL.duck(np.ones(n, np.float32), v, 2.5)[:, None]
    q = score.Score(END)
    q.hit(.05, .8); q.chase(.4, a[1] - .1, .19, .8); q.playful(a[1], a[3] - .1, .22); q.playful(a[3], a[3] + 3.6, .18); q.hit(a[3] + 3.9, .8)
    q.sneak(a[4], a[5] - .15, .36); q.mute(a[5] - .15, a[5] + .1); q.hit(a[5] + .15, 1.0); q.chase(a[6], END - .4, .18, 1.2)
    mu = q.done()[:n]
    mu = np.pad(mu, ((0, n - len(mu)), (0, 0))) * .30 * PL.duck(np.ones(n, np.float32), v, 4.0)[:, None]
    mx = v[:, None] + fx + mu
    mx[-int(.2 * SR):] *= np.linspace(1, 0, int(.2 * SR))[:, None]
    sf.write(dst, mx, SR, subtype="FLOAT")


def render(i0, i1, dst):
    f = sp.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", "2",
                  "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", dst], stdin=sp.PIPE)
    for i in range(i0, i1):
        f.stdin.write(cv2.cvtColor(frame(i), cv2.COLOR_BGR2RGB).tobytes())
    f.stdin.close()
    f.wait()


if __name__ == "__main__":
    print("length %.2f s, lines at" % END, [round(x, 2) for x in ST])
    if len(sys.argv) > 4:
        ims = [cv2.resize(frame(int(float(x) * FPS)), (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[4].split(",")]
        while len(ims) % 5:
            ims.append(ims[0] * 0)
        cv2.imwrite(str(OUT / "look.jpg"), np.vstack([np.hstack(ims[k:k + 5]) for k in range(0, len(ims), 5)]))
        sys.exit()
    sound_mix(OUT / "mix.wav")
    sp.run([sys.executable, str(ROOT / "master.py"), str(OUT / "mix.wav"), str(OUT / "a.m4a")], check=True)
    render(0, I0[-1], str(OUT / "v.mp4"))
    sp.run(["ffmpeg", "-y", "-v", "error", "-i", str(OUT / "v.mp4"), "-i", str(OUT / "a.m4a"), "-c", "copy", "-shortest", "-movflags", "+faststart", str(OUT / "reel.mp4")], check=True)
