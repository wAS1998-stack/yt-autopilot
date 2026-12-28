"""Living pictures: turns one still drawing into a moving shot.

 - depth camera: near things move more than far things (depth is read from the picture by a small model)
 - puppet moves: heads tilt, hands wave or polish, chests breathe (soft local warps)
 - weather and matter: rain, dust, smoke, sparks, embers, confetti, leaves, birds, light rays, glow, water, speed lines
 - transitions between shots: whip, zoom, depth wipe, light leak
Everything is a pure function of time, so a video can be rendered in parts."""
import math
from pathlib import Path

import cv2
import numpy as np

W, H = 1920, 1080
GW, GH = 240, 135                       # coarse grid for the warp maps
MODEL = Path(__file__).parent / "models" / "midas-small.onnx"
MODEL_URL = "https://github.com/isl-org/MiDaS/releases/download/v2_1/model-small.onnx"
_net = None
NOW = 0.0                               # the film second that is being drawn
TALK = lambda t: 1.0                    # how open a speaking mouth is at that second


def depth(img):
    """0 = far, 1 = near, same size as a small copy of the picture."""
    global _net
    if _net is None:
        import onnxruntime as ort
        if not MODEL.exists():
            import urllib.request
            MODEL.parent.mkdir(exist_ok=True)
            urllib.request.urlretrieve(MODEL_URL, MODEL)
        o = ort.SessionOptions()
        o.log_severity_level = 3
        _net = ort.InferenceSession(str(MODEL), o)
    x = cv2.cvtColor(cv2.resize(img, (256, 256), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB) / 255.0
    x = ((x - [.485, .456, .406]) / [.229, .224, .225]).astype(np.float32).transpose(2, 0, 1)[None]
    d = _net.run(None, {_net.get_inputs()[0].name: x})[0].squeeze()
    lo, hi = np.percentile(d, 2), np.percentile(d, 98)
    d = np.clip((d - lo) / max(1e-6, hi - lo), 0, 1).astype(np.float32)
    d = cv2.resize(d, (480, 270))
    d = cv2.dilate(d, np.ones((9, 9)))  # the near thing takes its outline with it
    return cv2.GaussianBlur(d, (0, 0), 6)


def ss(a, b, x):
    x = np.clip((x - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


def _h(*k):
    """Repeatable random number in 0..1."""
    v = 0
    for i, a in enumerate(k):
        v += a * (12.9898 + 65.233 * i)
    v = math.sin(v) * 43758.5453
    return v - math.floor(v)


# ---------------------------------------------------------------- soft sprites
def _blob(r):
    y, x = np.mgrid[-1:1:complex(2 * r), -1:1:complex(2 * r)]
    return np.clip(1 - np.sqrt(x * x + y * y), 0, 1).astype(np.float32) ** 1.6


_PUFF = None


def _puff(k):
    global _PUFF
    if _PUFF is None:
        rng = np.random.default_rng(4)
        _PUFF = []
        for _ in range(5):
            n = sum(cv2.resize(rng.random((s, s)).astype(np.float32), (128, 128), interpolation=cv2.INTER_CUBIC) / (i + 1)
                    for i, s in enumerate((4, 8, 16)))
            n = (n - n.min()) / (n.max() - n.min())
            _PUFF.append(np.clip(_blob(64) * 1.5 * (0.35 + n), 0, 1))
    return _PUFF[k % 5]


def _stamp(layer, spr, x, y, size, a):
    """max-free soft add of a grey sprite to a one-channel layer"""
    s = max(3, int(size))
    x0, y0 = int(x - s / 2), int(y - s / 2)
    a0, b0, a1, b1 = max(0, x0), max(0, y0), min(layer.shape[1], x0 + s), min(layer.shape[0], y0 + s)
    if a0 >= a1 or b0 >= b1:
        return
    p = cv2.resize(spr, (s, s), interpolation=cv2.INTER_LINEAR)[b0 - y0:b1 - y0, a0 - x0:a1 - x0]
    r = layer[b0:b1, a0:a1]
    r += p * a * (1 - r)


# ---------------------------------------------------------------- the shot
class Shot:
    """One camera move over one picture.
    move: in, out, left, right, orbit, orbit2, rise, vertigo.  focus: (x, y) in 0..1 of the picture.
    zoom: base size.  warps / fx: lists, see _warp() and _fx()."""

    def __init__(self, img, move="in", focus=(0.5, 0.45), zoom=1.0, amt=1.0, warps=(), fx=(), seed=0, dep=None):
        self.k = max(W / img.shape[1], H / img.shape[0]) * 1.07 * zoom
        self.img, self.move, self.f, self.amt = img, move, focus, amt
        self.warps, self.fx, self.seed = list(warps), list(fx), seed
        self.dep = depth(img) if dep is None else dep
        self.ih, self.iw = img.shape[:2]
        self.half = cv2.resize(img, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
        g = np.meshgrid((np.arange(GW) + .5) / GW * W - W / 2, (np.arange(GH) + .5) / GH * H - H / 2)
        self.gx, self.gy = g[0].astype(np.float32), g[1].astype(np.float32)

    def cam(self, v, t):
        """zoom, centre x, centre y, parallax (near pushes x, y, and grows by pz)"""
        m, a = self.move, self.amt
        e = 0.55 * v + 0.45 * float(ss(-0.12, 1.12, v))
        s = e - 0.5
        z, px, py, pz, ox, oy = 1.05, 0.0, 0.0, 0.0, 0.0, 0.0
        if m == "in":
            z, pz, px = 1.02 + .15 * a * e, .10 * a * s, 14 * a * s
        elif m == "out":
            z, pz, px = 1.17 - .15 * a * e, -.10 * a * s, -14 * a * s
        elif m == "left":
            z, ox, px = 1.09, -52 * a * s, 62 * a * s
        elif m == "right":
            z, ox, px = 1.09, 52 * a * s, -62 * a * s
        elif m == "orbit":
            z, px, pz = 1.06 + .04 * a * e, 84 * a * s, .03 * a * s
        elif m == "orbit2":
            z, px, pz = 1.10 - .04 * a * e, -84 * a * s, -.03 * a * s
        elif m == "rise":
            z, oy, py, px = 1.10, -34 * a * s, 46 * a * s, 12 * a * s
        elif m == "vertigo":
            z, pz = 1.05 + .05 * a * e, .20 * a * s
        px += 3.0 * math.sin(t * .9 + self.seed)          # a hand-held camera is never quite still
        oy += 2.2 * math.sin(t * .7 + 1.7 * self.seed)
        return z, ox, oy, px, py, pz

    def _base(self, v, t):
        z, ox, oy, px, py, pz = self.cam(v, t)
        s = self.k * z
        hw, hh = W / 2 / s, H / 2 / s
        cx = self.f[0] * self.iw * .55 + self.iw / 2 * .45 + ox / s
        cy = self.f[1] * self.ih * .55 + self.ih / 2 * .45 + oy / s
        cx = min(max(cx, hw + 4), self.iw - hw - 4) if self.iw > 2 * hw + 8 else self.iw / 2
        cy = min(max(cy, hh + 4), self.ih - hh - 4) if self.ih > 2 * hh + 8 else self.ih / 2
        return s, cx, cy, px, py, pz

    def frame(self, v, t):
        s, cx, cy, px, py, pz = self._base(v, t)
        mx, my = cx + self.gx / s, cy + self.gy / s
        d = cv2.remap(self.dep, mx * (480 / self.iw) - .5, my * (270 / self.ih) - .5, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        q = d - .45
        fx, fy = self.f[0] * self.iw, self.f[1] * self.ih
        mx = mx - q * (px / s + (mx - fx) * pz)
        my = my - q * (py / s + (my - fy) * pz)
        for w in self.warps:
            mx, my = self._warp(w, mx, my, d, t)
        bmx = cv2.resize(mx, (W, H), interpolation=cv2.INTER_LINEAR)
        bmy = cv2.resize(my, (W, H), interpolation=cv2.INTER_LINEAR)
        f = cv2.remap(self.img, bmx, bmy, cv2.INTER_CUBIC if s > 1.05 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
        for x in self.fx:
            f = self._fx(x, f, t, s, cx, cy, d)
        return f

    def _warp(self, w, mx, my, d, t):
        """Soft local moves. Places are in 0..1 of the picture, r is part of its height.
        rot x y r px py deg per     turn a head or hand about a pivot        (per = seconds for one swing)
        nod x y r px py deg per at  one turn that starts at `at`
        slide x y r dx dy per       to and fro, dx dy are part of the height
        breathe x y r amount        chest rises and falls
        shiver r amount             everything near trembles (engine running)
        sway amount                 a crowd or leaves move a little
        water y0 y1 x0 x1 amount    ripples"""
        n, I, J = w[0], self.iw, self.ih
        if n in ("rot", "nod"):
            x, y, r, qx, qy, deg, per = w[1:8]
            if n == "rot":
                a = math.sin(2 * math.pi * t / per + x * 9) * .8 + .2 * math.sin(2 * math.pi * t / per * 2.3)
            else:
                u = (t - w[8]) / per
                a = float(ss(0, .3, u) - ss(.7, 1.0, u)) if 0 < u < 1 else 0.0
            a = math.radians(deg) * a
            g = np.exp(-(((mx - x * I) ** 2 + (my - y * J) ** 2) / (r * J) ** 2) ** 1.5)
            ux, uy = mx - qx * I, my - qy * J
            ca, sa = math.cos(a) - 1, math.sin(a)
            return (mx + g * (ca * ux + sa * uy)).astype(np.float32), (my + g * (-sa * ux + ca * uy)).astype(np.float32)
        if n == "slide":
            x, y, r, dx, dy, per = w[1:7]
            a = math.sin(2 * math.pi * t / per)
            b = math.sin(4 * math.pi * t / per) * .3
            g = np.exp(-(((mx - x * I) ** 2 + (my - y * J) ** 2) / (r * J) ** 2) ** 1.5)
            return (mx - g * dx * J * a).astype(np.float32), (my - g * (dy * a + abs(dx) * b * .4) * J).astype(np.float32)
        if n == "breathe":
            x, y, r, am = w[1:5]
            a = am * (.5 + .5 * math.sin(2 * math.pi * t / 3.4))
            ux, uy = (mx - x * I) / (r * J), (my - y * J) / (r * J)
            g = np.exp(-(ux * ux + uy * uy))
            return (mx - g * ux * r * J * a).astype(np.float32), (my - g * (uy - .5) * r * J * a).astype(np.float32)
        if n == "jaw":                                    # jaw x y ang w open chin: a mouth that is drawn open closes when the voice is silent (TALK gives 0..1)
            x, y, ang, wd, op, chin = w[1:7]                # x y = middle of the upper teeth edge, ang = where the jaw points (90 = down)
            nx, ny = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            ux, uy = mx - x * I, my - y * J
            a, b = (ux * nx + uy * ny) / J, (-ux * ny + uy * nx) / J
            D = op * .8 * (1 - float(TALK(NOW)))
            g = D * ss(0, op, a + D * ss(0, op, a)) * (1 - ss(chin, chin + 3.2 * op, a)) * np.exp(-(b / wd) ** 4)
            return (mx + g * J * nx).astype(np.float32), (my + g * J * ny).astype(np.float32)
        if n == "shiver":
            a = w[1] * (math.sin(t * 71) + .6 * math.sin(t * 113))
            return mx, (my + ss(.45, .7, d) * a).astype(np.float32)
        if n == "sway":
            am = w[1]
            return (mx + am * np.sin(mx / 95 + t * 2.1) * np.sin(my / 70 + t * 1.3)).astype(np.float32), \
                   (my + am * .8 * np.sin(mx / 60 - t * 2.9 + np.sin(my / 90))).astype(np.float32)
        if n == "water":
            y0, y1, x0, x1, am = w[1:6]
            g = ss(y0 * J, y0 * J + .03 * J, my) * (1 - ss(y1 * J - .03 * J, y1 * J, my)) * ss(x0 * I, x0 * I + .02 * I, mx) \
                * (1 - ss(x1 * I - .02 * I, x1 * I, mx)) * (1 - ss(.45, .6, d))
            return (mx + g * am * np.sin(my / 5.5 + t * 3.1)).astype(np.float32), \
                   (my + g * am * .5 * np.sin(mx / 26 + my / 9 - t * 2.3)).astype(np.float32)
        return mx, my

    # ---------------------------------------------------------- matter and light
    def _fx(self, x, f, t, s, cx, cy, d):
        n, sd = x[0], self.seed
        P = lambda u, v: ((u * self.iw - cx) * s + W / 2, (v * self.ih - cy) * s + H / 2)
        if n == "rain":
            am = x[1]
            lay = np.zeros((H // 2, W // 2), np.uint8)
            for dep_, cnt, ln, sp, th, c in ((0, 170, 20, 900, 1, 70), (1, 90, 38, 1350, 1, 110), (2, 26, 80, 2100, 2, 120)):
                for i in range(int(cnt * am)):
                    a, b = _h(i, dep_, sd), _h(i, dep_ + 7, sd)
                    y = (b * 700 + t * sp * (.9 + .2 * a)) % 700 - 80
                    X = (a * 1100 - y * .12) % 1100 - 60
                    cv2.line(lay, (int(X), int(y)), (int(X - ln * .12), int(y + ln)), int(c), th, cv2.LINE_AA)
            for i in range(int(34 * am)):               # splashes on the ground
                p = t * 2.6 + _h(i, 3, sd)
                j, u = int(p), p % 1
                X, Y = _h(i, j, sd) * W / 2, (.72 + .27 * _h(i, j, sd + 5)) * H / 2
                cv2.ellipse(lay, (int(X), int(Y)), (int(2 + 9 * u), int(1 + 3 * u)), 0, 180, 360, int(120 * (1 - u)), 1, cv2.LINE_AA)
            lay = cv2.resize(lay, (W, H), interpolation=cv2.INTER_LINEAR)
            return cv2.add(f, cv2.merge([lay, lay, cv2.convertScaleAbs(lay, alpha=.9)]))
        if n in ("dust", "ember", "spark"):
            am, u0, v0, r0 = (list(x[1:]) + [1, .5, .5, 1])[:4] if n == "dust" else x[1:5]
            lay = np.zeros((H // 2, W // 2), np.uint8)
            if n == "dust":
                for i in range(int(70 * x[1])):
                    a, b, c = _h(i, 1, sd), _h(i, 2, sd), _h(i, 3, sd)
                    X = (a * 1000 + t * (8 + 20 * c) + 16 * math.sin(t * (.4 + b) + i)) % 1000 - 20
                    Y = (b * 580 - t * (4 + 12 * a) + 10 * math.sin(t * .6 + i)) % 580 - 20
                    q = .5 + .5 * math.sin(t * (1 + 2 * c) + i)
                    cv2.circle(lay, (int(X * 8), int(Y * 8)), int((.8 + 2.2 * c * c) * 8), int(40 + 120 * q), -1, cv2.LINE_AA, 3)
                lay = cv2.GaussianBlur(lay, (0, 0), .9)
                col = (.72, .88, 1.0)
            else:
                X0, Y0 = P(u0, v0)
                for i in range(int((60 if n == "spark" else 46) * am)):
                    life = .55 if n == "spark" else 2.6
                    p = t / life + _h(i, 1, sd)
                    j, q = int(p), p % 1
                    a, b = _h(i, j, sd), _h(i, j + 3, sd)
                    if n == "spark":
                        if _h(j, 9, sd + i // 30) < .35:
                            continue
                        an, sp = -math.pi * (.1 + .8 * a), (180 + 520 * b) * r0
                        fx_ = lambda q: (X0 + math.cos(an) * sp * q * life, Y0 + math.sin(an) * sp * q * life + 900 * r0 * (q * life) ** 2)
                        A, B = fx_(q), fx_(max(0, q - .09))
                        cv2.line(lay, (int(A[0] / 2), int(A[1] / 2)), (int(B[0] / 2), int(B[1] / 2)), int(255 * (1 - q)), 2 if b > .6 else 1, cv2.LINE_AA)
                    else:
                        A = (X0 + (a - .5) * 700 * r0 + 40 * math.sin(q * 6 + i), Y0 - q * 620 * r0)
                        cv2.circle(lay, (int(A[0] / 2), int(A[1] / 2)), 1 + int(b * 2), int(230 * math.sin(math.pi * q)), -1, cv2.LINE_AA)
                gl = cv2.GaussianBlur(lay, (0, 0), 5)
                lay = cv2.add(lay, cv2.convertScaleAbs(gl, alpha=1.6))
                col = (.25, .62, 1.0)
            lay = cv2.resize(lay, (W, H), interpolation=cv2.INTER_LINEAR)
            return cv2.add(f, cv2.merge([cv2.convertScaleAbs(lay, alpha=c) for c in col]))
        if n == "smoke":                                # smoke u v size amount grey rise drift
            u0, v0, sz, am, grey, rise, drift = (list(x[1:]) + [1, 225, 1, .3])[:7] if len(x) < 8 else x[1:8]
            lay = np.zeros((H // 4, W // 4), np.float32)
            X0, Y0 = P(u0, v0)
            N = 15
            for i in range(N):
                p = t / 3.6 + i / N
                j, q = int(p), p % 1
                a = _h(i, j, sd) - .5
                X = X0 + (a * 60 + drift * 420 * q ** 1.2 + 30 * math.sin(q * 5 + i)) * sz * s / 1.1
                Y = Y0 - rise * 420 * q ** .85 * sz * s / 1.1
                _stamp(lay, _puff(i + j), X / 4, Y / 4, (70 + 330 * q) * sz * s / 4.4, am * .55 * float(ss(0, .12, q)) * (1 - q) ** 1.1)
            return _tint(f, lay, (grey, grey, grey))
        if n == "fog":                                  # low drifting mist
            am = x[1]
            lay = np.zeros((H // 4, W // 4), np.float32)
            for i in range(9):
                X = (_h(i, 1, sd) * 760 + t * (9 + 12 * _h(i, 2, sd))) % 760 - 140
                _stamp(lay, _puff(i), X, (.62 + .36 * _h(i, 3, sd)) * H / 4, 210 + 150 * _h(i, 4, sd), am * .28)
            return _tint(f, lay, (228, 226, 220))
        if n in ("confetti", "petals", "leaves", "money"):
            am = x[1]
            cols = {"confetti": ((60, 80, 235), (60, 190, 245), (90, 200, 90), (230, 160, 60), (200, 90, 200)),
                    "petals": ((70, 90, 235), (60, 160, 250), (120, 130, 245)), "leaves": ((40, 110, 190), (30, 80, 150), (50, 140, 170)),
                    "money": ((150, 200, 170), (170, 190, 215))}[n]
            for i in range(int({"confetti": 80, "petals": 46, "leaves": 15, "money": 13}[n] * am)):
                a, b, c = _h(i, 1, sd), _h(i, 2, sd), _h(i, 3, sd)
                near = .5 + 1.3 * c * c
                sp = {"confetti": 210, "petals": 130, "leaves": 105, "money": 150}[n] * near
                Y = (b * 1300 + t * sp) % 1300 - 110
                X = (a * 2100 + t * 45 * near + 60 * near * math.sin(t * (1 + a) + i)) % 2100 - 90
                r = t * (2 + 3 * a) + i
                w_, h_ = {"confetti": (9, 15), "petals": (11, 13), "leaves": (24, 11), "money": (54, 25)}[n]
                e1 = np.array([math.cos(r), math.sin(r)]) * w_ * near
                e2 = np.array([-math.sin(r), math.cos(r)]) * h_ * near * (.25 + .75 * abs(math.cos(t * (2.2 + b * 3) + i)))
                c0 = np.array([X, Y])
                if n in ("leaves", "petals"):
                    pts = np.array([c0 - e1, c0 - e1 * .2 - e2, c0 + e1 * .5 - e2 * .7, c0 + e1 * 1.1, c0 + e1 * .4 + e2 * .7, c0 - e1 * .3 + e2 * .9])
                else:
                    pts = np.array([c0 - e1 - e2, c0 + e1 - e2, c0 + e1 + e2, c0 - e1 + e2])
                q = np.int32(pts * 8)
                col = np.float32(cols[i % len(cols)]) * (.75 + .25 * abs(math.cos(t * 3 + i)))
                cv2.fillConvexPoly(f, q, tuple(float(v) for v in col), cv2.LINE_AA, 3)
                if n in ("leaves", "money"):
                    cv2.polylines(f, [q], True, (25, 35, 45), 2, cv2.LINE_AA, 3)
            return f
        if n == "birds":
            u0, v0, cnt = x[1:4]
            for i in range(int(cnt)):
                a, b = _h(i, 1, sd), _h(i, 2, sd)
                X, Y = P(u0 + .10 * (a - .5) * cnt ** .5, v0 + .07 * (b - .5) * cnt ** .5)
                X, Y = X + t * (62 + 22 * a) - 130, Y - t * 9 + 8 * math.sin(t * 1.3 + i)
                r, fl = 9 + 8 * b, math.sin(t * (10 + 3 * a) + i * 2)
                p = np.array([[X - r * 1.5, Y - r * .75 * fl], [X - r * .5, Y - r * .28 * fl - 2], [X, Y + 2], [X + r * .5, Y - r * .28 * fl - 2], [X + r * 1.5, Y - r * .75 * fl]])
                cv2.polylines(f, [np.int32(p * 8)], False, (38, 40, 48), 3, cv2.LINE_AA, 3)
            return f
        if n in ("glow", "flick", "flash"):             # glow u v size strength (b g r)
            u0, v0, sz, am = x[1:5]
            col = x[5] if len(x) > 5 else (120, 200, 255)
            X, Y = P(u0, v0)
            a = .72 + .28 * math.sin(t * 2.2 + u0 * 20)
            if n == "flick":
                a = .8 + .12 * math.sin(t * 31) + .16 * math.sin(t * 17.3) - (.5 if _h(int(t * 11), 5, sd) > .86 else 0)
            if n == "flash":                            # press cameras
                j = int(t * 2.4 + u0 * 3)
                u = (t * 2.4 + u0 * 3) % 1
                if _h(j, 2, sd + int(u0 * 100)) < .3:
                    return f
                a = max(0.0, 1 - u * 4.5)
            if a * am < .02:
                return f
            lay = np.zeros((H // 4, W // 4), np.float32)
            _stamp(lay, _blob(64), X / 4, Y / 4, sz * s * 250, min(1.0, am * a))
            L = cv2.resize(lay, (W, H), interpolation=cv2.INTER_LINEAR)
            return cv2.add(f, cv2.merge([np.uint8(np.clip(L * c, 0, 255)) for c in col]))
        if n == "rays":                                 # moving light shafts from a point above
            u0, v0, am = x[1:4]
            X, Y = P(u0, v0)
            lay = np.zeros((H // 4, W // 4), np.float32)
            for i in range(7):
                an = math.pi / 2 + (i - 3) * .17 + .05 * math.sin(t * .5 + i * 1.9)
                w_ = .035 + .03 * _h(i, 1, sd)
                q = [(X / 4, Y / 4)] + [(X / 4 + math.cos(an + e) * 700, Y / 4 + math.sin(an + e) * 700) for e in (-w_, w_)]
                L = np.zeros_like(lay)
                cv2.fillConvexPoly(L, np.int32(q), .5 + .5 * math.sin(t * (.6 + .2 * i) + i * 2))
                lay += L * .5
            lay = cv2.GaussianBlur(lay, (0, 0), 9) * np.linspace(1, .15, H // 4)[:, None].astype(np.float32)
            L = cv2.resize(lay, (W, H), interpolation=cv2.INTER_LINEAR) * am
            return cv2.add(f, cv2.merge([np.uint8(np.clip(L * c, 0, 255)) for c in (105, 150, 185)]))
        if n == "speed":                                # speed lines around the focus
            am = x[1]
            X, Y = P(*self.f)
            lay = np.zeros((H // 2, W // 2), np.uint8)
            j = int(t * 14)
            for i in range(int(46 * am)):
                an = _h(i, j, sd) * 2 * math.pi
                r0, ln = 520 + 420 * _h(i, j + 1, sd), 160 + 420 * _h(i, j + 2, sd)
                A = (X + math.cos(an) * r0 * 1.25, Y + math.sin(an) * r0 * .75)
                B = (X + math.cos(an) * (r0 + ln) * 1.25, Y + math.sin(an) * (r0 + ln) * .75)
                cv2.line(lay, (int(A[0] / 2), int(A[1] / 2)), (int(B[0] / 2), int(B[1] / 2)), 120, 1 + (i % 3 == 0), cv2.LINE_AA)
            lay = cv2.resize(cv2.GaussianBlur(lay, (0, 0), .8), (W, H))
            return cv2.add(f, cv2.merge([lay] * 3))
        if n == "shine":                                # a glint runs across the near things
            per = x[1]
            u = (t % per) / per * 2.2 - .6
            X = (np.arange(GW) / GW)[None] + (np.arange(GH) / GH)[:, None] * .35
            g = np.exp(-((X - u * 1.35) / .045) ** 2) * ss(.45, .7, d)
            L = cv2.resize(np.float32(g), (W, H)) * x[2] * (f.mean(2) / 255.0)
            return cv2.add(f, cv2.merge([np.uint8(np.clip(L * 255, 0, 255))] * 3))
        if n == "twinkle":                              # twinkle u v count spread
            u0, v0, cnt, r = x[1:5]
            for i in range(int(cnt)):
                p = t * 1.1 + _h(i, 1, sd)
                j, q = int(p), p % 1
                X, Y = P(u0 + (_h(i, j, sd) - .5) * r, v0 + (_h(i, j + 2, sd) - .5) * r * .8)
                R = 34 * math.sin(math.pi * q) ** 2
                if R > 2:
                    for a, k in ((0, 1), (90, 1), (45, .4), (135, .4)):
                        c_, s_ = math.cos(math.radians(a)) * R * k, math.sin(math.radians(a)) * R * k
                        cv2.line(f, (int((X - c_) * 8), int((Y - s_) * 8)), (int((X + c_) * 8), int((Y + s_) * 8)), (215, 245, 255), 2, cv2.LINE_AA, 3)
            return f
        return f


def _tint(f, lay, col):
    a = cv2.resize(np.clip(lay, 0, 1), (W, H), interpolation=cv2.INTER_LINEAR)
    a8 = np.uint8(a * 255)
    a3 = cv2.merge([a8, a8, a8])
    solid = np.empty_like(f)
    solid[:] = col
    return cv2.add(cv2.multiply(f, 255 - a3, scale=1 / 255), cv2.multiply(solid, a3, scale=1 / 255))


# ---------------------------------------------------------------- transitions
def blend(A, B, u, kind, dep=None):
    """u runs 0..1 over the change from picture A to picture B."""
    if kind == "whip":
        side = 1
        k = int(8 + 150 * math.sin(math.pi * u))
        off = W * float(ss(0, 1, u))
        M = np.zeros_like(A)
        o = int(off)
        if o < W:
            M[:, :W - o] = A[:, o:]
        if o > 0:
            M[:, W - o:] = B[:, :o]
        return cv2.blur(M, (k, 1))
    if kind == "zoom":
        z = 1 + 1.3 * u * u if u < .5 else 1.45 - .45 * float(ss(.5, 1, u))
        S = cv2.resize(A if u < .5 else B, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
        w, h, am = W // 2, H // 2, .30 * math.sin(math.pi * u)
        out = None
        for i in range(14):                                 # many fine steps: a smooth rush, no ghost lines
            q = z * (1 + am * i / 13)
            M = np.float32([[1 / q, 0, w / 2 - w / 2 / q], [0, 1 / q, h / 2 - h / 2 / q]])
            L = cv2.warpAffine(S, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT_101)
            out = L.astype(np.float32) if out is None else cv2.accumulateWeighted(L, out, 1 / (i + 1))
        return cv2.resize(np.uint8(out), (W, H), interpolation=cv2.INTER_LINEAR)
    if kind == "leak":
        m = cv2.addWeighted(A, 1 - float(ss(.25, .75, u)), B, float(ss(.25, .75, u)), 0)
        a = math.sin(math.pi * u)
        g = np.exp(-(((np.arange(W) / W) - (u * 1.5 - .25)) / .32) ** 2).astype(np.float32) * a
        L = np.repeat(g[None], H, 0)
        return cv2.add(m, cv2.merge([np.uint8(L * c) for c in (70, 150, 235)]))
    if kind == "depth" and dep is not None:            # near things of the new picture arrive first
        d = cv2.resize(dep, (W, H))
        a = np.clip((d - (1.15 - 1.35 * u)) / .15, 0, 1).astype(np.float32)
        a8 = np.uint8(a * 255)
        a3 = cv2.merge([a8] * 3)
        return cv2.add(cv2.multiply(A, 255 - a3, scale=1 / 255), cv2.multiply(B, a3, scale=1 / 255))
    return A if u < .5 else B
