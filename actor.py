"""Second generation cut-out actors: natural Indian faces with real irises, moustaches that lie over a speaking mouth, three hand shapes, and a neck that sits inside the collar."""
import math

import cairocffi as cairo
import cv2
import numpy as np

import puppet as P
from puppet import grow, hexc, put, surf


def _mask(a, o, pts):
    m = np.zeros(a.shape[:2], np.uint8)
    cv2.fillPoly(m, [np.round(np.array(pts, float) - o).astype(np.int32)], 255, cv2.LINE_AA)
    return m


def _round(a, o, p0, p1, top=False, fade=12):
    """Gives a part a round end at the joint p1 (p0 is its other joint). Beyond the joint only a disc stays, in the plain colour beside it."""
    m = 90
    b = np.zeros((a.shape[0] + 2 * m, a.shape[1] + 2 * m, 4), np.uint8)
    b[m:-m, m:-m] = a
    o = (o[0] - m, o[1] - m)
    u = np.array(p1, float) - p0
    u /= np.hypot(*u)
    yy, xx = np.mgrid[:b.shape[0], :b.shape[1]].astype(np.float32)
    dx, dy = xx + o[0] - p1[0], yy + o[1] - p1[1]
    d, side = dx * u[0] + dy * u[1], dy * u[0] - dx * u[1]
    row = side[(np.abs(d + (16 if not top else 6)) < 1) & (b[..., 3] > 128)]
    lo, hi = (float(row.min()), float(row.max())) if len(row) > 8 else (-50., 50.)
    r, mid = (hi - lo) / 2 - 1.5, (hi + lo) / 2                  # the disc sits in the middle of the part, not of the drawn joint
    far = np.hypot(d, side - mid)
    pick = (d > -46) & (d < -10) & (np.abs(side - mid) < r * .55) & (b[..., 3] > 250)
    v = b[..., :3].astype(np.float32)
    dark = v.sum(2) > np.percentile(v.sum(2)[pick], 25) if pick.any() else pick
    base = np.median(v[pick & dark], 0) if pick.any() else np.array([90., 120., 180.])
    w = np.clip((d + fade) / fade, 0, 1)[..., None]
    v = np.where(b[..., 3:] > 0, v, base) * (1 - w) + base * w
    al = np.where(d <= 0, b[..., 3].astype(np.float32), 0)
    disc = np.clip(r - far + .5, 0, 1) * 255
    al = np.where(d > -r * .2, np.maximum(al * (d <= 0), np.where(d > -2, disc, 0)), al)
    out = np.dstack([np.clip(v, 0, 255), al]).astype(np.uint8)
    HUE[id(u)] = tuple(base[::-1] / 255)
    return out, o, (r, -mid if top else mid, u)


HUE = {}                                                         # the plain colour at a round joint
TRACE = None                                                     # a list here collects where every arm goes, for the check of crossing hands


class Actor(P.Puppet):
    def __init__(self, png, cfg):
        img = cv2.imread(png, -1)
        self.c, self.part, self.cap = cfg, {}, {}
        for n, (x, y, w, h) in cfg["box"].items():
            p = 6
            o = (max(0, x - p), max(0, y - p))
            a = img[o[1]:y + h + p, o[0]:x + w + p].copy()
            if n == "head":
                self._face(a, o)
                continue
            if n in ("upper", "thigh") and cfg.get("round", True):   # its far end is a round joint in the colour of the cloth or skin
                J = cfg["J"]
                a, o, self.cap[n] = _round(a, o, *((J["shoulder_u"], J["elbow_u"]) if n == "upper" else (J["hip_t"], J["knee_t"])), fade=cfg.get("fade", 12))
            elif (n.startswith("fore_") or n == "shin") and cfg.get("round", True):
                J = cfg["J"]
                a, o, self.cap[n] = _round(a, o, *((J[n][1], J[n][0]) if n != "shin" else (J["sole"], J["knee_s"])), top=True, fade=cfg.get("fade", 12))
            elif n in ("upper", "thigh"):                        # its far end melts into the next part: no line across elbow and knee
                J = cfg["J"]
                p0, p1 = (J["shoulder_u"], J["elbow_u"]) if n == "upper" else (J["hip_t"], J["knee_t"])
                u = np.array(p1, float) - p0
                u /= np.hypot(*u)
                yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
                d = (xx + o[0] - p1[0]) * u[0] + (yy + o[1] - p1[1]) * u[1]
                a[..., 3] = (a[..., 3] * np.clip(1 - (d + cfg.get("melt", 14)) / cfg.get("melt", 14), 0, 1)).astype(np.uint8)
            self.part[n] = (surf(grow(a)), o)

    def _face(self, a, o):
        C = self.c
        for q in C.get("wipe", []):
            a[_mask(a, o, q) > 90] = 0
        self.eyes, self.brows = [], []
        for ex, ey in C["eyes"]:
            m = (a[..., :3].min(2) > 215).astype(np.uint8)
            _, l = cv2.connectedComponents(m)
            m = (l == l[ey - o[1], ex - o[0]]).astype(np.uint8)
            q, _ = cv2.findContours(cv2.dilate(m, np.ones((3, 3), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            q = max(q, key=cv2.contourArea)[:, 0].astype(float) + o
            q = np.stack([np.convolve(np.r_[q[-3:, k], q[:, k], q[:3, k]], np.ones(7) / 7, "valid") for k in (0, 1)], 1)
            self.eyes.append((q[::2], q.min(0), q.max(0)))
        dark = a[..., :3].astype(int).sum(2)
        for pts in C["brows"]:
            grey = np.ptp(a[..., :3].astype(int), axis=2) < 62
            m = (((dark < 300) | (grey if C.get("white") else False)) & (_mask(a, o, pts) > 120)).astype(np.uint8)
            m = cv2.dilate(m, np.ones((3, 3), np.uint8))
            b = a.copy()
            b[..., 3] = cv2.GaussianBlur(m * 255, (3, 3), 0)
            ys, xs = np.nonzero(m)
            x0, x1, y0, y1 = xs.min() - 3, xs.max() + 4, ys.min() - 3, ys.max() + 4
            if C.get("clean"):                                   # the skin under the brow comes only from real skin around it, never from hair or line
                r = cv2.dilate(_mask(a, o, pts), np.ones((7, 7), np.uint8)) > 60
                v = a[..., :3].astype(np.float32)
                ok = ((v.sum(2) > C["clean"]) & (cv2.dilate((v.min(2) > 150).astype(np.uint8), np.ones((9, 9), np.uint8)) == 0) & (~grey if C.get("white") else True) & (a[..., 3] > 250) & (cv2.dilate(m, np.ones((7, 7), np.uint8)) == 0)).astype(np.float32)
                w = cv2.GaussianBlur(ok, (0, 0), 7) + 1e-4
                skin = cv2.GaussianBlur(v * ok[..., None], (0, 0), 7) / w[..., None]
                h = cv2.GaussianBlur(((r & (ok == 0) & (a[..., 3] > 200)) * 255).astype(np.uint8), (3, 3), 0)[..., None] / 255.
                a[..., :3] = np.clip(v * (1 - h) + skin * h, 0, 255).astype(np.uint8)
            else:
                a[..., :3] = cv2.inpaint(a[..., :3].copy(), cv2.dilate(m, np.ones((5, 5), np.uint8)), 4, cv2.INPAINT_TELEA)
            self.brows.append((surf(grow(b[y0:y1, x0:x1])), (x0 + o[0], y0 + o[1]), ((x0 + x1) / 2 + o[0], (y0 + y1) / 2 + o[1])))
        self.tash = None
        if "tash" in C:
            m = ((dark < 330) | (np.ptp(a[..., :3].astype(int), axis=2) < 45)) & (_mask(a, o, C["tash"]) > 120)
            b = a.copy()
            b[..., 3] = cv2.GaussianBlur(cv2.morphologyEx(m.astype(np.uint8) * 255, cv2.MORPH_CLOSE, np.ones((5, 5))), (3, 3), 0)
            self.tash = (surf(grow(b)), o)
        neck = a.copy()
        nm = _mask(a, o, C["neck_cut"])
        neck[..., 3] = np.minimum(neck[..., 3], nm)
        h = len(neck)
        low = h - 1 - np.argmax(neck[::-1, :, 3] > 60, axis=0)
        f = np.clip((low[None] - np.arange(h)[:, None] - 6) / 16., 0, 1)
        neck[..., 3] = (neck[..., 3] * f).astype(np.uint8)
        self.part["neck"] = (surf(grow(neck)), o)
        fc = a.copy()
        fc[..., 3] = np.minimum(fc[..., 3], 255 - cv2.erode(nm, np.ones((3, 3), np.uint8)))
        self.part["face"] = (surf(grow(fc)), o)

    def head(self, c, f):
        J, C = self.c["J"], self.c
        self._p(c, "face", J["neck"])
        c.save()
        c.translate(-J["neck"][0], -J["neck"][1])
        lx, ly = f.get("look", (0, 0))
        big = 1 + (f.get("wide", 1.0) - 1) * (1 - min(1, max(0, f.get("lid", 0))))   # a wide eye narrows as it closes
        for i, (q, lo, hi) in enumerate(self.eyes):
            cx, cy, rx, ry = (lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (hi[0] - lo[0]) / 2, (hi[1] - lo[1]) / 2
            c.save()
            if big != 1:
                c.translate(cx, cy)
                c.scale(1 + (big - 1) * .35, big)
                c.translate(-cx, -cy)
                c.move_to(*q[0])
                for p in q[1:]:
                    c.line_to(*p)
                c.close_path()
                c.set_source_rgba(*hexc(C["ink"]))
                c.set_line_width(6)
                c.stroke_preserve()
                c.set_source_rgba(1, 1, 1, 1)
                c.fill()
            c.move_to(*q[0])
            for p in q[1:]:
                c.line_to(*p)
            c.close_path()
            c.clip()
            r = ry * 1.02 * f.get("iris", 1) / (big ** .8)
            px, py = cx + lx * (rx - r * .7), cy + ly * ry * .45
            c.save()
            c.translate(px, py)
            c.scale(1, 1 / big)
            for rr, col in ((r, "#1c0d07"), (r * .84, "#5a2f16"), (r * .50, "#0c0503")):
                c.arc(0, 0, rr * (1 if big == 1 else 1.12), 0, 7)
                c.set_source_rgba(*hexc(col))
                c.fill()
            c.arc(r * .30, -r * .36, r * .26, 0, 7)
            c.set_source_rgba(1, 1, 1, .95)
            c.fill()
            c.restore()
            g = cairo.LinearGradient(0, lo[1], 0, lo[1] + ry)              # soft shadow of the upper lid
            g.add_color_stop_rgba(0, .15, .05, .05, .42)
            g.add_color_stop_rgba(1, .15, .05, .05, 0)
            c.set_source(g)
            c.paint()
            lid = min(1, max(0, f.get("lid", 0)))
            for level, sgn in ((lid, 1), (f.get("low", 0), -1)):
                if level <= 0:
                    continue
                e = lo[1] - 3 + (hi[1] - lo[1] + 6) * level if sgn > 0 else hi[1] + 3 - (hi[1] - lo[1] + 6) * level
                bend = ry * .30 * sgn * (1 if sgn < 0 else (level - .35) * 1.6)

                def edge():
                    c.move_to(lo[0] - 4, e)
                    c.curve_to(cx - rx * .4, e + bend, cx + rx * .4, e + bend, hi[0] + 4, e)
                edge()
                c.line_to(hi[0] + 4, lo[1] - 9 if sgn > 0 else hi[1] + 9)
                c.line_to(lo[0] - 4, lo[1] - 9 if sgn > 0 else hi[1] + 9)
                c.close_path()
                c.set_source_rgba(*hexc(C["lid"]))
                c.fill()
                edge()
                c.set_line_width(4.4)
                c.set_source_rgba(*hexc(C["ink"]))
                c.stroke()
            if lid > .68:                                                  # shut: skin all over, and the lashes lie along the lower edge
                c.set_source_rgba(*hexc(C["lid"]))
                c.paint()
                c.move_to(lo[0] - 3, cy + ry * .10)
                c.curve_to(cx - rx * .55, hi[1] - ry * .10, cx + rx * .55, hi[1] - ry * .10, hi[0] + 3, cy + ry * .05)
                c.set_line_width(6.5)
                c.set_line_cap(cairo.LINE_CAP_ROUND)
                c.set_source_rgba(*hexc(C["ink"]))
                c.stroke()
            c.restore()
        for i, (s, (x, y), (mx, my)) in enumerate(self.brows):
            b = f.get("brow", (0, 0))
            b = b[i] if isinstance(b[0], (tuple, list)) else b
            c.save()
            c.translate(mx, my - b[0])
            c.rotate(math.radians(b[1] * (1 if i == 0 else -1)))
            c.translate(x - mx, y - my)
            put(c, s)
            c.restore()
        for q in C.get("glass", []):                             # spectacles lie over brows and lids
            for w, col in ((8.5, C["ink"]), (4.0, "#8d9099")):
                c.move_to(*[(a_ + b_) / 2 for a_, b_ in zip(q[-1], q[0])])
                for i, p in enumerate(q):
                    e = q[(i + 1) % len(q)]
                    c.curve_to(*[a_ + (b_ - a_) * .7 for a_, b_ in zip(c.get_current_point(), p)], *[a_ + (b_ - a_) * .3 for a_, b_ in zip(p, e)], (p[0] + e[0]) / 2, (p[1] + e[1]) / 2)
                c.set_source_rgba(*hexc(col))
                c.set_line_width(w)
                c.stroke()
        if C.get("bridge"):
            for w, col in ((9, C["ink"]), (4.4, "#8d9099")):
                c.move_to(*C["bridge"][0])
                c.curve_to(*C["bridge"][1], *C["bridge"][2], *C["bridge"][3])
                c.set_source_rgba(*hexc(col))
                c.set_line_width(w)
                c.stroke()
        m = {**{"open": 0, "wide": 1, "smile": .1}, **f.get("mouth", {})}
        if m["open"] > .10 or not self.tash or C.get("own_mouth"):                    # a closed mouth is already in the drawing of men with a moustache
            self.mouth(c, **m)
            if self.tash:
                s, o = self.tash
                c.save()
                c.translate(o[0], o[1] - 3 * min(1, m["open"]))
                put(c, s)
                c.restore()
        for i in range(int(f.get("tears", 0))):                  # slow drops from the eye down the cheek
            q, lo, hi = self.eyes[i % len(self.eyes)]
            u = (f["t"] * .30 + i * .43) % 1
            x0, y0 = lo[0] + (hi[0] - lo[0]) * (.42 if i % 2 == 0 else .55), hi[1] - 2
            y1 = y0 + 92 * u ** 1.5
            a_ = min(1, 6 * u, 4 * (1 - u))
            c.move_to(x0, y0)
            c.curve_to(x0 - 3, y0 + (y1 - y0) * .4, x0 - 5, y0 + (y1 - y0) * .7, x0 - 4, y1)
            c.set_line_width(5)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.set_source_rgba(.85, .95, 1, .45 * a_)
            c.stroke()
            c.arc(x0 - 4, y1, 5.5, 0, 7)
            c.set_source_rgba(.85, .95, 1, .95 * a_)
            c.fill()
        for i in range(int(f.get("sweat", 0))):
            u = (f["t"] * (.35 + .08 * i) + i * .37) % 1
            sx, sy = C["sweat"][i % len(C["sweat"])]
            c.save()
            c.translate(sx, sy + 95 * u * u)
            c.scale(.8 + .2 * math.sin(math.pi * u), 1)
            c.move_to(0, -11)
            c.curve_to(7, 0, 7, 9, 0, 9)
            c.curve_to(-7, 9, -7, 0, 0, -11)
            c.set_source_rgba(.75, .92, 1, .9 * min(1, 5 * u, 5 * (1 - u)))
            c.fill_preserve()
            c.set_source_rgba(.15, .3, .45, .8 * min(1, 5 * u, 5 * (1 - u)))
            c.set_line_width(2)
            c.stroke()
            c.restore()
        c.restore()

    def _ring(self, c, n, bend=0.0, sy=1.0):
        """The outline of a bent elbow or knee: a dark disc behind both parts."""
        if n in self.cap:
            r, mid, _ = self.cap[n]
            c.save()
            c.rotate(math.radians(bend))
            c.scale(1, sy)
            c.arc(-mid, 0, r + 3.2, 0, 2 * math.pi)
            c.set_source_rgba(*hexc(self.c["ink"]))
            c.fill()
            c.restore()

    def _leg(self, c, joint, th, bend, shade):
        J, k = self.c["J"], self.c.get("leg_k", 1)
        c.save()
        c.translate(*joint)
        c.scale(k, k)
        c.rotate(-math.radians(th))
        c.save()
        c.translate(0, math.dist(J["knee_t"], J["hip_t"]))
        self._ring(c, "thigh")
        c.rotate(math.radians(bend))
        self._ring(c, "shin")
        self._p(c, "shin", J["knee_s"], shade)
        c.restore()
        self._p(c, "thigh", J["hip_t"], shade, J["knee_t"])
        c.restore()

    def _arm(self, c, joint, spec, shade, hold):
        """spec: angles {"up","bend"} forward from hanging, or {"hand": (x, y)} in body places; "shape": open, point, fist; "elbow": -1 bends the other way."""
        J, k = self.c["J"], self.c["arm_k"]
        sh = "fore_" + spec.get("shape", "open")
        ej, gr = J[sh]
        sq, sf = spec.get("short", 1), spec.get("short_f", 1)     # an arm that points a little towards us looks shorter
        L1 = math.dist(J["elbow_u"], J["shoulder_u"]) * k * sq
        L2 = math.dist(gr, ej) * k * sf
        if "hand" in spec:
            dx, dy = spec["hand"][0] - joint[0], spec["hand"][1] - joint[1]
            d = min(max(math.hypot(dx, dy), abs(L1 - L2) + 2), L1 + L2 - 2)
            base = math.degrees(math.atan2(dx, dy))
            sg = spec.get("elbow", 1)
            a = math.degrees(math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)))
            up = base - a * sg
            bend = sg * (180 - math.degrees(math.acos((L1 * L1 + L2 * L2 - d * d) / (2 * L1 * L2))))
        else:
            up, bend = spec["up"], spec["bend"]
        c.save()
        c.translate(*joint)
        c.scale(k, k)
        c.rotate(-math.radians(up))
        if TRACE is not None:
            m, u2, r = c.get_matrix(), math.radians(bend), math.radians(up)

            def at(x, y):                                        # a place of the body, seen on the screen
                x, y = (x - joint[0]) / k, (y - joint[1]) / k
                return m.transform_point(x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r))
            C = self.c
            q = C["head_k"]
            hc = at(J["neck_b"][0] + (C["eyes"][0][0] - J["neck"][0]) * q, J["neck_b"][1] + (C["eyes"][0][1] + 30 - J["neck"][1]) * q)
            TRACE.append(dict(who=id(self), arm="far" if shade else "near", s=m.transform_point(0, 0), e=m.transform_point(0, L1 / k), h=m.transform_point(L2 / k * math.sin(u2), L1 / k + L2 / k * math.cos(u2)),
                              head=hc, chest=[at(*J["sh_n"]), at(*J["sh_f"]), at(*J["hip_f"]), at(*J["hip_n"])], size=math.dist(at(0, 0), at(100, 0)) / 100))
        c.save()
        c.translate(0, L1 / k)
        c.rotate(-math.radians(bend))
        self._ring(c, "upper", bend, sq)
        self._ring(c, sh, 0, sf)
        if spec.get("mirror"):                                   # the other side of the hand
            c.scale(-1, 1)
        if hold and not spec.get("over"):
            c.save()
            c.translate(0, L2 / k)
            c.rotate(math.radians(up + bend + spec.get("wrist", 0)))
            hold(c)
            c.restore()
        c.save()
        c.scale(1, sf)
        self._p(c, sh, ej, shade, gr)
        c.restore()
        if hold and spec.get("over"):
            c.save()
            c.translate(0, L2 / k)
            c.rotate(math.radians(up + bend + spec.get("wrist", 0)))
            hold(c)
            c.restore()
        c.restore()
        c.scale(1, sq)
        self._p(c, "upper", J["shoulder_u"], shade, J["elbow_u"])
        c.restore()

    def draw(self, c, x, y, k, p):
        """x, y: the floor point under the hips (or the hips when legs are off); k: size; p: pose."""
        J, C = self.c["J"], self.c
        n, f = p.get("near", (2, 4)), p.get("far", (-3, 4))
        hip, legs = J["hip"], p.get("legs", True)
        down = max(self.foot(*n), self.foot(*f)) if legs else 0
        c.save()
        c.translate(x, y)
        c.scale(-k if p.get("flip") else k, k)
        c.translate(-hip[0], -hip[1] - (down + J["hip_n"][1] - hip[1] if legs else 0))
        if legs:
            self._leg(c, J["hip_f"], *f, .30)
        c.translate(*hip)
        c.rotate(math.radians(p.get("lean", 0)))
        q = 1 + p.get("breath", 0)
        c.scale(1 / math.sqrt(q), q)
        c.translate(-hip[0], -hip[1])
        sf, sn = p.get("shrug_f", 0), p.get("shrug", 0)
        self._arm(c, (J["sh_f"][0], J["sh_f"][1] - sf), p.get("arm_f", {"up": 4, "bend": 10}), .26, p.get("hold_f"))
        if legs:
            self._leg(c, J["hip_n"], *n, 0)
        self._p(c, "torso", (0, 0))
        if p.get("front"):                                       # a card or a badge on the chest, in the places of the drawing sheet
            p["front"](c)

        def hd(name):
            c.save()
            c.translate(J["neck_b"][0] + p.get("neck", (0, 0))[0], J["neck_b"][1] + p.get("neck", (0, 0))[1])
            c.rotate(math.radians(p.get("head", 0)))
            if p.get("head_flip"):
                c.translate(C.get("flip_dx", 0), 0)
                c.scale(-1, 1)
            c.scale(C["head_k"], C["head_k"])
            self._p(c, "neck", J["neck"]) if name == "neck" else self.head(c, p.get("face", {}))
            if name == "face" and p.get("hat"):                  # a hat moves with the head; it is drawn in the places of the drawing sheet
                c.translate(-J["neck"][0], -J["neck"][1])
                p["hat"](c)
            c.restore()
        c.save()
        for z in C["collar"]:
            c.line_to(*z)
        c.close_path()
        c.clip()
        hd("neck")
        c.restore()
        hd("face")
        self._arm(c, (J["sh_n"][0], J["sh_n"][1] - sn), p.get("arm_n", {"up": -4, "bend": 12}), 0, p.get("hold_n"))
        c.restore()


SETH = dict(
    box=dict(head=(83, 48, 318, 443), torso=(493, 40, 331, 465), upper=(948, 61, 149, 423), fore_open=(1280, 68, 153, 438), fore_point=(124, 559, 142, 413), fore_fist=(517, 560, 141, 374),
             thigh=(865, 564, 190, 408), shin=(1250, 538, 232, 438)),
    wipe=[[(80, 366), (118, 370), (121, 397), (158, 429), (204, 441), (218, 455), (222, 500), (80, 500)], [(273, 445), (290, 420), (297, 409), (316, 409), (316, 492), (270, 492)]],
    eyes=[(275, 228), (358, 232)],
    brows=[[(232, 216), (250, 194), (270, 184), (298, 189), (324, 201), (324, 213), (300, 212), (270, 207), (250, 212)], [(345, 217), (351, 200), (377, 194), (378, 209), (360, 215)]],
    tash=[(260, 347), (268, 322), (300, 299), (330, 297), (353, 305), (365, 330), (367, 344), (354, 344), (346, 333), (326, 325), (305, 330), (285, 343)],
    neck_cut=[(122, 372), (129, 335), (157, 324), (165, 350), (180, 374), (205, 387), (260, 403), (300, 412), (302, 500), (85, 500), (85, 372)],
    collar=[(622, 43), (640, 64), (684, 85), (688, 99), (697, 113), (706, 95), (712, 70), (722, 50), (780, -500), (500, -500)],
    mouth=(328, 334), mouth_w=66, mouth_h=52, tilt=5, ink="#24110c", lid="#a9623c", head_k=.66, arm_k=.76, leg_k=.92, sweat=[(230, 170), (372, 250), (200, 300)],
    J=dict(neck=(210, 440), neck_b=(679, 74), sh_n=(530, 165), sh_f=(806, 165), shoulder_u=(1022, 125), elbow_u=(1035, 425), fore_open=((1335, 110), (1366, 420)), fore_point=((184, 600), (198, 860)), fore_fist=((578, 600), (590, 868)),
           hip=(660, 470), hip_n=(598, 440), hip_f=(728, 440), hip_t=(958, 622), knee_t=(960, 925), knee_s=(1316, 582), sole=(1316, 970)))
GOLU = dict(
    box=dict(head=(73, 40, 321, 406), torso=(490, 28, 369, 484), upper=(974, 50, 141, 424), fore_open=(1296, 88, 145, 405), fore_point=(146, 558, 121, 420), fore_fist=(483, 559, 173, 373),
             thigh=(833, 542, 192, 425), shin=(1219, 527, 274, 448)),
    eyes=[(260, 212), (333, 212)],
    brows=[[(210, 206), (214, 185), (245, 166), (300, 167), (304, 187), (262, 187), (240, 189), (222, 208)], [(317, 188), (321, 168), (342, 165), (350, 178), (348, 183), (336, 181), (322, 191)]],
    neck_cut=[(158, 352), (165, 312), (176, 318), (190, 341), (220, 361), (260, 375), (298, 374), (312, 362), (316, 455), (130, 455), (130, 352)],
    collar=[(634, 44), (640, 75), (648, 92), (665, 100), (700, 102), (729, 92), (724, 70), (718, 46), (790, -500), (520, -500)],
    mouth=(317, 306), mouth_w=62, mouth_h=42, tilt=-3, ink="#24110c", lid="#c98050", head_k=.68, arm_k=.76, leg_k=.88, sweat=[(225, 175), (345, 240), (190, 270)],
    J=dict(neck=(235, 405), neck_b=(682, 74), sh_n=(520, 170), sh_f=(836, 170), shoulder_u=(1046, 125), elbow_u=(1056, 420), fore_open=((1350, 125), (1382, 410)), fore_point=((202, 600), (200, 868)), fore_fist=((530, 600), (588, 865)),
           hip=(695, 480), hip_n=(622, 440), hip_f=(768, 440), hip_t=(928, 600), knee_t=(930, 912), knee_s=(1294, 574), sole=(1294, 970)))
COP = dict(
    box=dict(head=(85, 22, 289, 404), torso=(457, 32, 367, 481), upper=(960, 45, 133, 449), fore_open=(1280, 81, 124, 439), fore_point=(154, 556, 112, 428), fore_fist=(517, 556, 117, 396),
             thigh=(871, 540, 185, 444), shin=(1256, 540, 246, 435)),
    eyes=[(252, 196), (330, 197)],
    brows=[[(214, 184), (238, 164), (262, 159), (303, 171), (303, 183), (270, 182), (245, 177)], [(317, 186), (330, 168), (352, 164), (351, 177), (336, 180)]],
    tash=[(244, 306), (255, 284), (285, 265), (312, 261), (333, 271), (341, 303), (330, 302), (318, 288), (300, 284), (282, 293), (262, 306)],
    neck_cut=[(125, 345), (138, 330), (141, 285), (153, 285), (160, 305), (180, 325), (225, 344), (275, 361), (294, 362), (294, 435), (118, 435)],
    collar=[(598, 43), (606, 72), (630, 100), (655, 125), (671, 143), (684, 118), (690, 92), (697, 62), (692, 40), (760, -500), (480, -500)],
    mouth=(306, 297), mouth_w=58, mouth_h=50, tilt=4, ink="#24110c", lid="#b0713f", head_k=.70, arm_k=.76, leg_k=.92, sweat=[(210, 150)],
    J=dict(neck=(210, 395), neck_b=(648, 74), sh_n=(490, 175), sh_f=(808, 175), shoulder_u=(1028, 120), elbow_u=(1030, 440), fore_open=((1328, 120), (1350, 430)), fore_point=((206, 600), (212, 872)), fore_fist=((574, 600), (574, 895)),
           hip=(655, 485), hip_n=(592, 460), hip_f=(718, 460), hip_t=(962, 612), knee_t=(955, 932), knee_s=(1320, 588), sole=(1320, 970)))
walk = P.walk
