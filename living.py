"""One drawing becomes an acted shot: the camera travels along a path, people talk, blink and move, and things happen on top.

    V = View("scene.png", path=[(second, x, y, width), ...], acts=[...], warps=[...], fx=[...])
    V.frame(second)                       all places are in pixels of the drawing, before it is enlarged
acts:
    ("talk", x, y, half width, jaw length, slope, most, rest)    the jaw follows the voice; most, rest = pixels it drops
    ("blink", x, top, bottom, half width, seconds ...)           the upper lid comes down
    ("line", [(x, y) ...], start, seconds, thickness)            a crack that grows
"""
import math

import cv2
import numpy as np

import motion as M

W, H = 1920, 1080


def ease(u):
    u = min(1, max(0, u))
    return u * u * (3 - 2 * u)


class View(M.Shot):
    def __init__(self, png, path, acts=(), warps=(), fx=(), gamma=1.0, punch=.0, hand=1.0, par=60, seed=1, linear=False):
        a = cv2.imread(str(png))[..., :3]
        self.K = K = 2560 / a.shape[1]
        a = cv2.resize(a, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)
        a = cv2.addWeighted(a, 1.55, cv2.GaussianBlur(a, (0, 0), 1.5 * K), -.55, 0)
        if gamma != 1:
            a = cv2.LUT(a, np.uint8(255 * (np.arange(256) / 255.) ** gamma))
            h = cv2.cvtColor(a, cv2.COLOR_BGR2HSV)                     # lifting the shadows washes colours out: give them back
            h[..., 1] = cv2.convertScaleAbs(h[..., 1], alpha=1 + (1 - gamma) * 1.1)
            a = cv2.cvtColor(h, cv2.COLOR_HSV2BGR)
        super().__init__(a, warps=warps, fx=fx, seed=seed)
        self.src, self.path, self.acts = a.copy(), path, acts
        self.punch, self.hand, self.par, self.linear = punch, hand, par, linear
        self.f = (float(np.mean([p[1] for p in path])) * K / self.iw, float(np.mean([p[2] for p in path])) * K / self.ih)
        self.t0, self.shake, self.box = path[0][0], None, []

    def _base(self, v, t):
        p = self.path
        k = max([i for i in range(len(p)) if t >= p[i][0]] + [0])
        a, b = p[k], p[min(k + 1, len(p) - 1)]
        u = 0 if a is b else (t - a[0]) / (b[0] - a[0])
        u = min(1, max(0, u)) if self.linear else .45 * min(1, max(0, u)) + .55 * ease(u)
        x, y, w = (a[i] + (b[i] - a[i]) * u for i in (1, 2, 3))
        w *= 1 + self.punch * math.exp(-(t - self.t0) * 11)
        w = min(w, self.iw / self.K, self.ih / self.K * W / H)
        s = W / (w * self.K)
        q = self.hand
        ox, oy = q * (4 * math.sin(t * 1.1 + self.seed) + 2 * math.sin(t * 2.7)), q * (3 * math.sin(t * .9 + 2 * self.seed) + 2 * math.sin(t * 2.2))
        if self.shake:
            sx, sy = self.shake(t)
            ox, oy = ox + sx, oy + sy
        hw, hh = W / 2 / s, H / 2 / s
        cx = min(max(x * self.K + ox / s, hw), self.iw - hw)
        cy = min(max(y * self.K + oy / s, hh), self.ih - hh)
        g = (u - .5) * (1 if self.seed % 2 else -1)
        return tuple(float(v) for v in (s, cx, cy, self.par * g, 0, .05 * g))

    def at(self, x, y, t):
        s, cx, cy = self._base(0, t)[:3]
        return (x * self.K - cx) * s + W / 2, (y * self.K - cy) * s + H / 2, s * self.K

    def _patch(self, x0, y0, x1, y1):
        x0, y0, x1, y1 = max(0, int(x0)), max(0, int(y0)), min(self.iw, int(x1)), min(self.ih, int(y1))
        self.box.append((x0, y0, x1, y1))
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        return (slice(y0, y1), slice(x0, x1)), xx, yy, x0, y0

    def frame(self, t, open_=0.0):
        for x0, y0, x1, y1 in self.box:
            self.img[y0:y1, x0:x1] = self.src[y0:y1, x0:x1]
        self.box, K = [], self.K
        for a in self.acts:
            if a[0] == "talk":
                x, y, w, jaw, slope, most, rest = (v * (1 if i == 4 else K) for i, v in enumerate(a[1:8]))
                A = rest + (most - rest) * open_
                r, xx, yy, x0, y0 = self._patch(x - 2.6 * w, y - w, x + 2.6 * w, y + jaw * 1.15 + abs(A))
                line = y + slope * (xx - x)
                g = np.exp(-np.abs((xx - x) / (w * 1.25)) ** 2.6)
                d = yy - line
                hole = A * g
                down = np.where(d <= 0, 0, np.minimum(d, hole) if A > 0 else hole) if A > 0 else np.where(d > 0, hole, 0)
                fade = np.clip((jaw - d) / (jaw * .7), 0, 1)
                fade = fade * fade * (3 - 2 * fade)
                src = self.img[r].copy()
                o = cv2.remap(src, xx - x0, yy - y0 - (down * fade).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                if A > .5:                                             # the inside of the mouth, with a tongue
                    m = np.clip(np.minimum(d + .5, hole - d) / (1.1 * K), 0, 1) * np.clip((1.02 - np.abs(xx - x) / w) * w / (2 * K), 0, 1)
                    tongue = np.clip((d - hole * .55) / (hole * .4 + 1), 0, 1)[..., None]
                    col = np.float32([24, 14, 46]) * (1 - tongue) + np.float32([52, 44, 128]) * tongue
                    m = m[..., None]
                    o = np.uint8(o * (1 - m) + col * m)
                self.img[r] = o
            elif a[0] == "blink":
                x, y0_, y1_, w = (v * K for v in a[1:5])
                q = max([max(0, 1 - abs(t - b) / .09) for b in a[5:]] + [0])
                if q <= 0:
                    continue
                h = y1_ - y0_
                r, xx, yy, x0, y0 = self._patch(x - 1.6 * w, y0_ - .7 * h, x + 1.6 * w, y1_ + 3)
                g = q * np.exp(-np.abs((xx - x) / (w * 1.15)) ** 3)
                top = y0_ - .55 * h                                    # lid and lashes slide down over the eye
                edge = y0_ + g * h * .92
                sy = np.where(yy < edge, top + (yy - top) * (y0_ - top) / np.maximum(edge - top, 1), yy)
                self.img[r] = cv2.remap(self.img[r].copy(), xx - x0, np.float32(sy - y0), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            elif a[0] == "line":
                pts, t0, d, th = a[1:5]
                u = min(1, max(0, (t - t0) / d)) * (len(pts) - 1)
                if u <= 0:
                    continue
                q = [np.float32(p) for p in pts[:int(u) + 1]]
                if u > int(u):
                    q.append(np.float32(pts[int(u)]) + (np.float32(pts[int(u) + 1]) - np.float32(pts[int(u)])) * (u - int(u)))
                q = np.float32(q) * K
                self._patch(q[:, 0].min() - 20, q[:, 1].min() - 20, q[:, 0].max() + 20, q[:, 1].max() + 20)
                n = len(q)
                for i in range(n - 1):
                    k = max(1, th * K * (1 - .75 * i / max(1, len(pts) - 1)))
                    cv2.line(self.img, *[tuple(int(v * 8) for v in p + np.float32([k * .5, k * .5])) for p in q[i:i + 2]], (120, 135, 150), max(1, int(k * .6)), cv2.LINE_AA, 3)
                    cv2.line(self.img, *[tuple(int(v * 8) for v in p) for p in q[i:i + 2]], (22, 20, 26), int(max(1, k)), cv2.LINE_AA, 3)
        return super().frame(0, t)
