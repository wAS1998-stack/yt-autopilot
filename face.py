"""Makes one painted, open-mouthed portrait speak: the jaw closes and opens with the voice, the eyes blink and move, the head turns.
Every pixel stays the artist's: upper teeth hang on the upper lip, lower teeth and tongue ride on the lower lip."""
import math

import cv2
import numpy as np


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


class Face:
    """cfg, in the picture's own pixels: up / low = inner edges of the lips [(x, y), ...], chin y, jaw half width,
    eyes = [(upper lid points, lower lid points), ...], brows = [(x, y, r)], neck = turning point, head = (x, y, r), nose = (x, y)."""

    def __init__(self, png, cfg):
        a = cv2.imread(png, -1).astype(np.float32)
        al = a[..., 3:] / 255
        self.im = np.dstack([a[..., :3] * al, a[..., 3]]).round().astype(np.uint8)
        self.h, self.w = self.im.shape[:2]
        self.c = cfg
        self.gx, self.gy = np.meshgrid(np.arange(self.w, dtype=np.float32), np.arange(self.h, dtype=np.float32))
        x = np.arange(self.w)
        f = lambda p: np.interp(x, [q[0] for q in p], [q[1] for q in p]).astype(np.float32)
        self.U, self.L = f(cfg["up"]), f(cfg["low"])
        x0, x1 = cfg["up"][0][0], cfg["up"][-1][0]
        self.inside = ((x > x0) & (x < x1))
        self.gap = np.where(self.inside, np.maximum(0, self.L - self.U), 0).astype(np.float32)
        self.mx0, self.mx1 = x0, x1
        self.cx = (x0 + x1) / 2
        hd = cfg["head"]
        self.hd = np.exp(-(((self.gx - hd[0]) ** 2 + (self.gy - hd[1]) ** 2) / hd[2] ** 2) ** 2)

    def _mouth(self, mx, my, s):
        """s: 0 closed, 1 as painted, more than 1 wider. Works column by column on a window under the nose."""
        G = float(self.gap.max())
        s = 0 if s < .06 else s
        chin, jw = self.c["chin"], self.c["jaw"]
        y0, y1 = int(self.U.min()) - 4, chin + self.c.get("absorb", 90)
        xa, xb = max(0, int(self.cx - jw * 2)), min(self.w, int(self.cx + jw * 2))
        X, Y = self.gx[y0:y1, xa:xb], self.gy[y0:y1, xa:xb]
        U, L, g = self.U[None, xa:xb], self.L[None, xa:xb], self.gap[None, xa:xb]
        side = np.exp(-((X - self.cx) / jw) ** 4)
        lift = (1 - s) * g                                               # how far the lower lip rises in this column
        jaw = (1 - s) * G * self.c.get("jaw_k", .62) * side
        nl = L - lift                                                    # the lip's new edge
        t = ss(0, 1, (Y - nl) / np.maximum(1, chin - jaw - nl))
        below = lift * (1 - t) + jaw * t
        below = below * (1 - ss(chin - jaw, y1 - 2, Y))
        out = Y + below                                                  # under the mouth everything rides along
        far = ~self.inside[None, xa:xb] & np.ones_like(Y, bool)          # cheeks beside the mouth follow softly
        cm = (self.U[None, xa:xb] + self.L[None, xa:xb]) / 2
        ch = jaw * ss(cm - 6, chin - jaw, Y) * (1 - ss(chin - jaw, y1 - 2, Y))
        out = np.where(far, Y + ch, out)
        hgt = np.maximum(nl - U, 0)
        mid = U + g * self.c.get("split", .42)
        ink = (Y >= U) & (Y < nl) & (g > .5)
        rel = Y - U
        topn = hgt * self.c.get("split", .42)
        up = U + np.minimum(rel, mid - U)
        dn = np.maximum(L - (nl - Y), mid)
        out = np.where(ink, np.where(rel < topn, up, dn), out)
        out = np.where(Y < U, Y, out)
        my[y0:y1, xa:xb] += out - Y

    def _eye(self, mx, my, e, dx, dy):
        u, l = e
        x0, x1 = u[0][0], u[-1][0]
        y0, y1 = min(p[1] for p in u) - 26, max(p[1] for p in l) + 6
        X, Y = self.gx[y0:y1, x0:x1 + 1], self.gy[y0:y1, x0:x1 + 1]
        U = np.interp(X[0], [p[0] for p in u], [p[1] for p in u])[None]
        L = np.interp(X[0], [p[0] for p in l], [p[1] for p in l])[None]
        g = np.maximum(L - U, .01)
        q = np.clip((X - x0) / (x1 - x0), 0, 1)
        bump = np.clip(np.sin(np.pi * q), 0, 1) ** .6
        ins = (Y > U) & (Y < L)
        v = np.clip((Y - U) / g, 0, 1)
        MX = np.where(ins, X - dx * bump, X)
        MY = np.where(ins, Y - dy * np.sin(np.pi * v) * bump, Y)
        mx[y0:y1, x0:x1 + 1] += (MX - X).astype(np.float32)
        my[y0:y1, x0:x1 + 1] += (MY - Y).astype(np.float32)

    def _lid(self, im, e, b):
        """The upper lid comes down: skin of this face, a soft shadow, and the dark line of lashes at its edge."""
        u, l = e
        x0, x1 = u[0][0], u[-1][0]
        x = np.arange(x0, x1 + 1)
        U = np.interp(x, [p[0] for p in u], [p[1] for p in u])
        L = np.interp(x, [p[0] for p in l], [p[1] for p in l])
        N = U + (L - U) * b
        y0, y1 = int(U.min()) - 4, int(L.max()) + 5
        roi = im[y0:y1, x0:x1 + 1].astype(np.float32)
        Y = np.arange(y0, y1, dtype=np.float32)[:, None]
        sk = np.median(self.im[int(L.max()) + 7:int(L.max()) + 14, x0 + 6:x1 - 6].reshape(-1, 4), 0)[:3]
        v = np.clip((Y - U) / np.maximum(1, L - U), 0, 1)[..., None]
        col = sk * (.90 + .14 * v)
        a = (np.clip(Y - U + 1.2, 0, 1) * np.clip(N - Y + .5, 0, 1))[..., None]
        roi[..., :3] = roi[..., :3] * (1 - a) + col * a
        edge = np.sin(np.pi * np.clip((x - x0) / (x1 - x0), 0, 1)) ** .4
        k = (np.exp(-((Y - N) / 1.7) ** 2) * edge * min(1, b * 2))[..., None]
        roi[..., :3] = roi[..., :3] * (1 - .9 * k) + np.array([14, 18, 30], np.float32) * .9 * k
        im[y0:y1, x0:x1 + 1] = np.clip(roi, 0, 255).astype(np.uint8)

    def draw(self, p):
        """p: mouth, blink, look (dx, dy), brow, turn, nod (deg), breath, warps [(x, y, r, px, py, deg)] -> premultiplied BGRA"""
        c = self.c
        mx, my = self.gx.copy(), self.gy.copy()
        self._mouth(mx, my, p.get("mouth", 1))
        for e in c["eyes"]:
            self._eye(mx, my, e, *p.get("look", (0, 0)))
        im = cv2.remap(self.im, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
        if p.get("blink", 0) > .02:
            for e in c["eyes"]:
                self._lid(im, e, min(1, p["blink"]))
        mx, my = self.gx.copy(), self.gy.copy()
        for x, y, r in c["brows"]:
            my += p.get("brow", 0) * np.exp(-((self.gx - x) / (r * 1.5)) ** 2 - ((self.gy - y) / r) ** 2)
        if p.get("turn"):                                                # the nose travels further than the ears
            nx, ny = c["nose"]
            k = np.exp(-((self.gx - nx) / c["turn_r"]) ** 2 - ((self.gy - ny) / (c["turn_r"] * 1.7)) ** 2)
            mx -= p["turn"] * k
        if p.get("nod"):
            px, py = c["neck"]
            a = math.radians(p["nod"])
            ux, uy = mx - px, my - py
            ca, sa = math.cos(a) - 1, math.sin(a)
            mx, my = mx + self.hd * (ca * ux + sa * uy), my + self.hd * (-sa * ux + ca * uy)
        for x, y, r, px, py, deg in p.get("warps", ()):
            a = math.radians(deg)
            g = np.exp(-(((self.gx - x) ** 2 + (self.gy - y) ** 2) / r ** 2) ** 2)
            ux, uy = mx - px, my - py
            ca, sa = math.cos(a) - 1, math.sin(a)
            mx, my = mx + g * (ca * ux + sa * uy), my + g * (-sa * ux + ca * uy)
        if p.get("breath"):
            b = p["breath"] * ss(c["chin"] + 40, self.h * .75, self.gy)
            my += b
        return cv2.remap(im, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)


GOLU = dict(
    up=[(533, 526), (545, 508), (560, 496), (580, 487), (600, 485), (615, 489), (622, 503), (626, 520)],
    low=[(533, 527), (540, 538), (560, 547), (580, 550), (600, 547), (610, 541), (620, 530), (626, 521)],
    chin=622, jaw=88, absorb=100, jaw_k=.55, split=.40, neck=(500, 700), head=(490, 390, 330), nose=(605, 440), turn_r=120,
    eyes=[([(486, 391), (500, 380), (510, 375), (520, 373), (530, 376), (540, 389)], [(486, 392), (500, 396), (510, 398), (520, 397), (530, 394), (540, 390)]),
          ([(599, 385), (609, 376), (620, 372), (630, 375), (635, 385)], [(599, 386), (609, 391), (620, 392), (630, 389), (635, 386)])],
    brows=[(515, 345, 26), (618, 342, 22)])
SETH = dict(
    up=[(589, 519), (600, 515), (620, 506), (640, 499), (660, 498), (680, 498), (690, 501), (700, 512)],
    low=[(589, 520), (600, 521), (620, 521), (640, 521), (660, 521), (680, 520), (690, 517), (700, 513)],
    chin=618, jaw=100, absorb=95, jaw_k=.7, split=.40, neck=(560, 690), head=(520, 350, 340), nose=(690, 420), turn_r=140,
    eyes=[([(546, 358), (560, 345), (570, 340), (580, 337), (590, 338), (600, 347), (609, 359)], [(546, 359), (560, 361), (570, 363), (580, 364), (590, 364), (600, 362), (609, 360)]),
          ([(686, 361), (700, 351), (710, 347), (720, 349), (727, 362)], [(686, 362), (700, 367), (710, 372), (720, 371), (727, 363)])],
    brows=[(580, 315, 26), (710, 320, 20)])
