"""The plane's suspense opening with the painted cast, about 22 seconds. Usage: plane_open.py <recordings> <out folder> [times to look at]"""
import json
import math
import sys
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import face
import puppet as P
import score
from stage import *                                           # noqa
from stage import _g

REC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
F = ROOT / "assets/film/plane"
ALL = [s["narration"] for s in json.load(open(ROOT / "storyboards/09-plane-open.json"))["scenes"]]
LINES = [("00_2", .55), ("01_2", 6.35), ("02_0", 9.05), ("03_0", 12.75), ("04_0", 17.75)]
CUT = [0, 6.15, 12.55, 15.15, 17.55, 21.35]
END = 22.4
VO = Voice(REC, LINES, ALL[:5], END)
COL = {3: "#ffd84a", 4: "#ff9a7a"}
SEE = VO.caps[2][-1][0]                                        # the second the words "a plane" begin


def clean(a, dots):
    """Stones that hang still in the painting are taken out; moving ones are drawn instead."""
    m = np.zeros(a.shape[:2], np.uint8)
    for x, y, r in dots:
        cv2.circle(m, (int(x), int(y)), int(r), 255, -1)
    return cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA)


K = 1536 / 900
SCR = clean(cv2.imread(str(F / "scrape.png"))[..., :3], [(x * K, y * K, r * K + 5) for x, y, r in (
    (235, 250, 13), (262, 328, 9), (207, 333, 7), (176, 336, 6), (212, 285, 8), (196, 272, 7), (142, 232, 22), (102, 184, 13), (123, 153, 8), (91, 262, 8), (27, 113, 11), (116, 24, 8), (230, 208, 8),
    (265, 355, 3), (180, 368, 3), (627, 254, 11), (655, 227, 9), (703, 250, 16), (688, 167, 22), (752, 202, 8), (745, 228, 7), (762, 213, 7), (769, 276, 18), (737, 288, 7), (805, 222, 12), (836, 125, 13),
    (821, 158, 8), (733, 315, 6), (761, 330, 5), (797, 336, 12), (745, 349, 3), (842, 331, 3), (797, 402, 13), (832, 404, 3), (693, 378, 3))])
WIDE = clean(cv2.imread(str(F / "wide.png"))[..., :3], [(685, 274, 15), (708, 243, 9), (682, 330, 10), (700, 340, 18), (714, 316, 17), (694, 300, 8)])
big = lambda a, k: cv2.addWeighted(cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4), 1.35, cv2.GaussianBlur(cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4), (0, 0), 2), -.35, 0)
SCR, WIDE2 = big(SCR, 2), big(WIDE, 2)
q_ = cv2.GaussianBlur(cv2.resize(WIDE, (768, 512), interpolation=cv2.INTER_AREA), (0, 0), 6)
SOFT = cv2.resize(q_, (2304, 1536), interpolation=cv2.INTER_CUBIC)
GOLU, SETH = face.Face(str(F / "golu.png"), face.GOLU), face.Face(str(F / "seth.png"), face.SETH)
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_b = np.zeros((200, 200, 4), np.uint8)
_b[..., 0], _b[..., 1], _b[..., 2], _b[..., 3] = 255, 90, 20, (_g * 255).astype(np.uint8)
BLUE = P.surf(_b)
LEFT = np.clip(1.1 - _xx / 1100, 0, 1)[..., None]
_r = np.random.default_rng(4)
DROPS = [(_r.random(), _r.random(), _r.random()) for _ in range(230)]
jit = lambda t, a: (a * (math.sin(t * 1.9) + .6 * math.sin(t * 3.7 + 1)), a * (math.sin(t * 2.3 + 2) + .5 * math.sin(t * 4.3)))


def view(im, cx, cy, z, rot=0.0, border=cv2.BORDER_REFLECT_101):
    """The camera looks at (cx, cy) of the picture; z = screen pixels for one picture pixel."""
    a = math.radians(rot)
    c, s = z * math.cos(a), z * math.sin(a)
    M = np.float32([[c, -s, W / 2 - c * cx + s * cy], [s, c, H / 2 - s * cx - c * cy]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC if z > .9 else cv2.INTER_AREA if z < .6 else cv2.INTER_LINEAR, borderMode=border), M


def spot(M, x, y):
    return M[0, 0] * x + M[0, 1] * y + M[0, 2], M[1, 0] * x + M[1, 1] * y + M[1, 2]


def canvas(f):
    a = np.dstack([f, np.full((H, W), 255, np.uint8)]).copy()
    s = cairo.ImageSurface.create_for_data(memoryview(a).cast('B'), cairo.FORMAT_RGB24, W, H)
    return a, s, cairo.Context(s)


def light(c, s, x, y, k, a):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.translate(-100, -100)
    c.set_operator(cairo.OPERATOR_ADD)
    P.put(c, s, 1, max(0, a))
    c.restore()


def rain(c, t, a=1.0, wind=.13):
    for i, (x, y, d) in enumerate(DROPS):
        sp_ = 900 + 1500 * d
        yy = (y * 1300 + t * sp_) % 1300 - 110
        xx = (x * 2150 - yy * wind) % 2150 - 100
        ln = 22 + 62 * d
        c.move_to(xx, yy)
        c.line_to(xx - ln * wind, yy + ln)
        c.set_line_width(1 + 1.6 * d)
        c.set_source_rgba(.72, .82, 1, a * (.10 + .20 * d))
        c.stroke()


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


HIT = [1.35, 2.95, VO.caps[0][-1][0] + .05]                      # each slip of the metal shakes everything


def quake(t, hits, a=16):
    s = sum(a * math.exp(-(t - h) * 6) for h in hits if t >= h)
    return s * math.sin(t * 91), s * math.cos(t * 77)


# ---------- the shots
def shot_scrape(t):
    qx, qy = quake(t, HIT, 20)
    close = t > HIT[1]
    z = (mix(.80, .88, ez(t, 0, HIT[1])) if not close else mix(1.18, 1.36, ez(t, HIT[1], 6.2)))
    slip = 7 * sum(ez(t, h, h + .12) for h in HIT)                   # the plane is pushed one finger further each time
    jx, jy = jit(t, 3)
    cx, cy = (mix(1480, 1540, t / 3) if not close else mix(1500, 1530, (t - 3) / 3)), (930 if not close else 880)
    f, M = view(SCR, cx + qx + jx, cy + qy + jy, z, .5 * math.sin(t * .8))
    f = cv2.convertScaleAbs(f, alpha=.92 * ez(t, .25, 1.3) * (1 - .22 * (math.sin(t * 23) > .93)))
    a, s, c = canvas(f)
    x, y = spot(M, 1535, 935)
    glow_ = max(0, math.sin(t * 5.2))
    light(c, BLUE, 80, 760, 9, .30 * glow_)
    dustfall(c, x, y - 20, t, 1.6, 16, 900, .15)
    rubble(c, x, y - 10, t, 1.9, 20, 950, 1300, .55)
    for h in HIT:                                                    # a burst at every slip
        u = t - h
        if 0 < u < 1.3:
            rubble(c, x, y - 12, u, 2.6, 26, 700, 1300, .78, int(h * 100))
            for i in range(16):
                an, v = math.pi * (1 + (i + .5) / 16), 380 + (i * 67) % 420
                if u < .4:
                    X, Y = x + math.cos(an) * v * u * 1.6, y + 6 - math.sin(an) * v * u * .35 + 700 * u * u
                    c.move_to(X, Y)
                    c.line_to(X - math.cos(an) * 34, Y - 8)
                    c.set_source_rgba(1, .80, .35, 1 - u / .4)
                    c.set_line_width(4)
                    c.stroke()
    return a


def shot_reveal(t):
    """From the hanging weight of the bridge down to the thing below it."""
    u = t - CUT[1]
    go = 1.0 if t >= SEE + .1 else 0.0
    qx, qy = quake(t, [SEE + .12], 13)
    jx, jy = jit(t, 3)
    z = mix(1.36, .665, go) + .05 * ez(t, SEE + .1, CUT[2] + .5)
    cx = mix(mix(1000, 1330, ez(u, 0, 4.2)), 1500, go)
    cy = mix(450, 1000, go)
    im = WIDE2
    f, M = view(im, cx + jx + qx, cy + jy + qy, z, mix(-1.6, 0, go))
    yy = spot(M, 0, 1445)[1]
    if yy < H:                                                       # the wet road glitters
        y0 = max(0, int(yy))
        h = H - y0
        Y, X = np.mgrid[y0:H, 0:W].astype(np.float32)
        am = 5 * np.clip((Y - y0) / 90, 0, 1)
        f[y0:] = cv2.remap(f, X + am * np.sin(Y / 9 + t * 4.2) * np.sin(X / 70 + t), Y + am * .6 * np.sin(X / 33 + Y / 11 - t * 3), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
    if t < SEE + .1:                                                 # only a torch finds the way along the concrete
        sx, sy = spot(M, mix(640, 1560, ez(u, .3, 3.3)), mix(300, 330, u / 4) + 26 * math.sin(t * 2.1))
        d = np.hypot(_xx - sx, (_yy - sy) * 1.12)
        k = 1.55 * np.clip(1.18 - d / 420, 0, 1) ** .8 + .035
        k = np.minimum(k, 1.6)[..., None] * np.array([.86, .97, 1.08], np.float32)
        f = np.clip(f * k, 0, 255).astype(np.uint8)
    else:
        f = cv2.convertScaleAbs(f, alpha=1.05 + 1.1 * math.exp(-(t - SEE - .1) * 9))
    a, s, c = canvas(f)
    dark = t < SEE + .1
    bl = 0 if dark else max(0, math.sin(t * 8.4))
    bx, by = spot(M, 200, 1200)
    light(c, BLUE, bx, by, 5.0, .8 * bl)
    light(c, BLUE, bx, by + 420, 3.5, .35 * bl)
    fl = .8 + .2 * math.sin(t * 29) * math.sin(t * 5)
    for lx in (2244, 2450):
        x, y = spot(M, lx, 1322)
        light(c, GLOW, x, y, 2.2 * z / .66, 0 if dark else .55 * fl)
    x, y = spot(M, 1640, 420)
    fl_y = spot(M, 0, 1440)[1]
    if not dark:
        dustfall(c, x, y, t, 1.1, 12, 420, .13)
        rubble(c, x, y, t, 1.0, 16, 330, fl_y, .6)
    if t > SEE + .1:
        rubble(c, x, y, t - SEE - .1, 1.3, 24, 360, fl_y, .7, 5)
    rain(c, t, .15 if dark else .9)
    return a


def person(t, who, p, x, y, k, bgx, bgz, push=0.0):
    """A painted actor in front of the soft night: x, y = where his nose is on the screen, k = size."""
    jx, jy = jit(t, 4)
    f, _ = view(SOFT, bgx + jx * .5, 700 + jy * .5, bgz)
    f = cv2.convertScaleAbs(f, alpha=.95)
    a, s, c = canvas(f)
    bl = max(0, math.sin(t * 8.4))
    light(c, BLUE, 210, 640, 9, .62 * bl)
    light(c, GLOW, 1690, 700, 8, .20 + .04 * math.sin(t * 27))
    rain(c, t, .55)
    d = who.draw(p)
    nx, ny = who.c["nose"]
    M = np.float32([[k, 0, x - k * nx - jx], [0, k, y - k * ny - jy]])
    d = cv2.warpAffine(d, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT).astype(np.float32)
    al = np.clip(d[..., 3:], 0, 255) / 255
    rgb = np.clip(d[..., :3], 0, 255)
    if k > 1:
        rgb = np.clip(rgb * 1.25 - cv2.GaussianBlur(rgb, (0, 0), 1.6) * .25, 0, 255)
    rgb = rgb * .97 + rgb * LEFT * bl * np.array([.62, .10, .0], np.float32) + al * LEFT * bl * np.array([26, 8, 0], np.float32)
    a[..., :3] = np.clip(a[..., :3] * (1 - al) + np.minimum(rgb, 255 * al), 0, 255).astype(np.uint8)
    rain(c, t + 5, .35)
    return a


def shot_golu(t):
    near = t >= CUT[3]
    u = t - (CUT[3] if near else CUT[2])
    e, o = VO.loud(t), VO.loud(t - .10)
    m = VO.lips(t)["open"]
    quiet = t > VO.span[3][1] + .03 or t < VO.span[3][0]
    bk = blink(t, 13.62, 16.35)
    wave = 5 * math.sin(t * 7.5) + 8 * o
    p = dict(mouth=.10 + .5 * 0 if quiet else .05 + 1.12 * m, blink=bk, look=(4 * math.sin(t * 2.1) - 2 + (6 if near else 0), -1.5), brow=-5 * o - 2, turn=7 * math.sin(t * 2.6) + 5 * o,
             nod=1.6 * math.sin(t * 3.1) + 3.2 * (o - .4), breath=5 * math.sin(t * 6.5), warps=[(905, 590, 150, 850, 720, wave)])
    if not near:
        return person(t, GOLU, p, mix(930, 960, ez(u, 0, 2.6)), 455, mix(.98, 1.06, ez(u, 0, 2.6)), 1500, 1.02)
    return person(t, GOLU, p, 1010, 560, mix(1.62, 1.76, ez(u, 0, 2.4)), 1420, 1.35)


def shot_seth(t):
    u = t - CUT[4]
    o = VO.loud(t - .08)
    end = VO.span[4][1]
    talk = VO.span[4][0] < t < end + .03
    m = VO.lips(t)["open"]
    up = ez(t, end + .22, end + .42)                                 # a sound above him
    p = dict(mouth=(.04 + 1.75 * m) if talk else mix(.04, .75, up), blink=max(blink(t, 17.95, 19.35), .16 * (1 - up)), look=(mix(1.5 * math.sin(t * 1.3), -1, up), mix(1, -5, up)), brow=mix(1.5 - 2.5 * o, -6, up),
             turn=3.5 * math.sin(t * 1.4) + 2 * o, nod=mix(1.5 * math.sin(t * 1.1) + 1.6 * o, -3.5, up), breath=4 * math.sin(t * 2.3))
    f = person(t, SETH, p, mix(1060, 1085, ez(u, 0, 3.4)), mix(520, 585, ez(u, 0, 3.4)), mix(1.10, 1.42, ez(u, 0, 3.6)), 1650, 1.22)
    if up > 0:                                                       # dust comes down on him
        s = cairo.ImageSurface.create_for_data(memoryview(f).cast('B'), cairo.FORMAT_RGB24, W, H)
        c = cairo.Context(s)
        dustfall(c, 1100, -260, t * 2.2, 2.0, 12, 1500, .20 * up)
        rubble(c, 1150, -40, max(0, t - end - .2), 1.5, 14, 1500, 1300, .8, 9)
    return f


def frame(i):
    t = i / FPS
    if t >= CUT[5]:
        return np.zeros((H, W, 3), np.uint8)
    k = max(j for j in range(5) if t >= CUT[j] - 1e-6)
    a = (shot_scrape, shot_reveal, shot_golu, shot_golu, shot_seth)[k](t)
    if k == 4 and t > CUT[5] - .42:                                  # the lamps fail
        u = t - CUT[5] + .42
        a[..., :3] = cv2.convertScaleAbs(a[..., :3], alpha=.18 if (.08 < u < .15 or .24 < u < .36) else 1.0)
    s = cairo.ImageSurface.create_for_data(memoryview(a).cast('B'), cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s)
    P.put(c, VIG, 1)
    for n, q in enumerate(VO.caps):
        caption(c, q, t, COL.get(n, "#ffffff"))
    s.flush()
    return a[..., :3]


FX = [("creak1", .05, 1.1, -.2), ("creak2", .75, 1.0, .2), ("metal_spring_01", HIT[0], .8, .1), ("impact-heavy-hard", HIT[0], .7, 0), ("heartbeat", 1.6, .7, 0), ("creak2", HIT[1] - .05, 1.2, 0), ("boom-hit-medium", HIT[1], .8, 0),
      ("creak3", 4.3, .9, .3), ("riser-2s-strong", HIT[2] - 1.0, .45, 0, 1.05), ("boom-hit-strong", HIT[2], 1.0, 0), ("metal_falling_02", HIT[2] + .12, .6, .2), ("bass-sub-drop-medium", 6.15, .7, 0), ("creak1", 8.3, .8, .2),
      ("reverse-whoosh-medium-strong", SEE - .72, .7, 0), ("cinematic-slam-big", SEE + .1, 1.25, 0), ("metal_falling_01", SEE + .35, .45, .2), ("whoosh-medium-medium", 12.42, .45, 0), ("whoosh-medium-medium", 15.05, .4, 0),
      ("bass-sub-drop-medium", 17.45, .7, 0), ("heartbeat", 17.7, .85, 0, 3.2), ("creak2", VO.span[4][1] + .12, 1.4, 0), ("metal_hit_03", VO.span[4][1] + .34, .8, .2), ("boom-hit-strong", CUT[5] - .06, 1.3, 0), ("cinematic-slam-big", CUT[5], 1.2, 0)]


def mix_film(out):
    q = score.Score(END)
    low = lambda a, b, n=26, g=.42: [q.play("contrabass", n + (0, 1)[j % 2], a + j * 1.45, g, dur=1.6) for j in range(int((b - a) / 1.45))]
    low(.3, 5.6)
    q.shiver(3.2, 5.7, (50, 51, 57), .16)
    q.mute(5.72, 6.1)
    low(6.2, 9.0, 24, .5)
    q.chase(8.95, SEE - .15, .17, .8)
    q.mute(SEE - .14, SEE + .06)
    q.hit(SEE + .1, 1.2)
    q.chase(12.6, 17.3, .155, 1.2)
    q.mute(17.32, 17.6)
    q.play("acoustic_grand_piano", 62, 18.0, .35)
    q.play("acoustic_grand_piano", 65, 19.2, .30)
    q.play("acoustic_grand_piano", 61, 20.3, .30)
    low(17.8, 20.8, 26, .35)
    q.hit(CUT[5] - .02, 1.3)
    sound_mix(out, VO.y, FX, q.done(), END)


if __name__ == "__main__":
    print("lines", VO.span, "reveal", round(SEE, 2), "slips", [round(h, 2) for h in HIT])
    film(frame, OUT, END, mix_film)
