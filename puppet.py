"""Cut-out puppets: a character is cut into head, body, arms and legs once, then walks, eats, talks, blinks and looks around at no extra cost."""
import math

import cairocffi as cairo
import cv2
import numpy as np

_scale = cairo.Context.scale


def _safe_scale(self, sx, sy=None):
    """A thing that is just appearing has size zero for one frame: cairo refuses that, so it becomes a speck instead."""
    sy = sx if sy is None else sy
    _scale(self, sx if abs(sx) > 1e-4 else 1e-4, sy if abs(sy) > 1e-4 else 1e-4)


if not getattr(cairo.Context, "_safe", False):
    cairo.Context.scale, cairo.Context._safe = _safe_scale, True


UP = 2                                                   # parts are kept at twice their drawn size so close-ups stay sharp


def surf(a):
    """Straight-alpha BGRA picture -> cairo surface."""
    a = a.copy()
    al = a[..., 3:].astype(np.uint16)
    a[..., :3] = (a[..., :3].astype(np.uint16) * al // 255).astype(np.uint8)
    a = np.ascontiguousarray(a)
    s = cairo.ImageSurface.create_for_data(memoryview(bytearray(a.tobytes())), cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])
    return s


def grow(a, k=UP):
    a = a.copy()
    if a.shape[2] == 4:                                  # colour is spread under the see-through edge, so edges do not turn dark
        m = (a[..., 3] < 200).astype(np.uint8)
        d = cv2.dilate(np.where(m[..., None] == 1, 0, a[..., :3]).astype(np.uint8), np.ones((5, 5), np.uint8))
        e = a[..., 3] < 90
        a[..., :3][e] = d[e]
    b = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    g = cv2.GaussianBlur(b, (0, 0), 1.6)
    return cv2.addWeighted(b, 1.7, g, -.7, 0)


def put(c, s, k=1.0 / UP, alpha=1.0):
    """Paints a surface with its corner at the current origin."""
    c.save()
    c.scale(k, k)
    c.set_source_surface(s, 0, 0)
    c.get_source().set_filter(cairo.FILTER_GOOD)
    q = c.get_matrix()
    if abs(q.xx * q.yy - q.xy * q.yx) > 2e-5:                    # too small to see
        c.paint_with_alpha(alpha) if alpha < 1 else c.paint()
    c.restore()


def hexc(h, a=1.0):
    return int(h[1:3], 16) / 255, int(h[3:5], 16) / 255, int(h[5:7], 16) / 255, a


class Puppet:
    """cfg gives, in the coordinates of the parts sheet: boxes, joints, eyes, mouth, colours."""

    def __init__(self, png, cfg):
        img = cv2.imread(png, -1)
        self.c = cfg
        self.part = {}
        for n, (x, y, w, h) in cfg["box"].items():
            p = 6
            a = img[max(0, y - p):y + h + p, max(0, x - p):x + w + p].copy()
            o = (max(0, x - p), max(0, y - p))
            if n in cfg.get("fix", {}):
                a = cfg["fix"][n](a, o)
            if n == "head":
                a = self._head(a, o)
                q = a.copy()
                q[self._poly(q, o, cfg["neck_cut"]) > 0] = 0
                self.part["face"] = (surf(grow(q)), o)
            self.part[n] = (surf(grow(a)), o)

    @staticmethod
    def _poly(a, o, pts):
        m = np.zeros(a.shape[:2], np.uint8)
        cv2.fillPoly(m, [np.round(np.array(pts, float) - o).astype(np.int32)], 255)
        return m

    def _head(self, a, o):
        self.eyes, self.brows = [], []
        for ex, ey in self.c["eyes"]:
            m = (a[..., :3].min(2) > 200).astype(np.uint8)
            _, l = cv2.connectedComponents(m)
            m = (l == l[ey - o[1], ex - o[0]]).astype(np.uint8)
            q, _ = cv2.findContours(cv2.dilate(m, np.ones((3, 3), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            q = max(q, key=cv2.contourArea)[:, 0].astype(float) + o
            self.eyes.append((q[::3], q.min(0), q.max(0)))
        for x, y, w, h in self.c.get("brows", []):
            r = a[y - o[1]:y - o[1] + h, x - o[0]:x - o[0] + w]
            m = cv2.dilate((r[..., :3].astype(int).sum(2) < 270).astype(np.uint8), np.ones((3, 3), np.uint8))
            b = r.copy()
            b[..., 3] = cv2.GaussianBlur(m * 255, (3, 3), 0)
            r[..., :3] = cv2.inpaint(r[..., :3].copy(), cv2.dilate(m, np.ones((7, 7), np.uint8)), 3, cv2.INPAINT_TELEA)
            self.brows.append((surf(grow(b)), (x, y), (x + w / 2, y + h / 2)))
        return a

    # ---- one joint chain is drawn at a time; the origin is the joint
    def _p(self, c, n, joint, shade=0.0, to=None):
        s, o = self.part[n]
        c.save()
        if to:                                           # a limb drawn a little slanted is first turned to hang straight down
            c.rotate(math.atan2(to[0] - joint[0], to[1] - joint[1]))
        c.translate(o[0] - joint[0], o[1] - joint[1])
        if shade:
            c.push_group()
            put(c, s)
            c.set_operator(cairo.OPERATOR_ATOP)
            c.set_source_rgba(.05, .02, .12, shade)
            c.paint()
            c.pop_group_to_source()
            c.paint()
        else:
            put(c, s)
        c.restore()

    def head(self, c, f):
        J, C = self.c["J"], self.c
        only = f.get("eyes_only")
        if not only:
            self._p(c, "face", J["neck"])
        c.save()
        c.translate(-J["neck"][0], -J["neck"][1])
        lx, ly = f.get("look", (0, 0))
        for i, (q, lo, hi) in enumerate(self.eyes):
            cx, cy, rx, ry = (lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (hi[0] - lo[0]) / 2, (hi[1] - lo[1]) / 2
            c.save()
            c.move_to(*q[0])
            for p in q[1:]:
                c.line_to(*p)
            c.close_path()
            c.clip()
            if only:
                c.set_source_rgba(1, .97, .9, 1)
                c.paint()
            r = min(rx, ry * .95) * C.get("pupil", .48) * f.get("pupil", 1)
            px, py = cx + lx * (rx - r * .75) , cy + ly * (ry - r * .75)
            c.arc(px, py, r, 0, 7)
            c.set_source_rgba(*hexc("#24120c"))
            c.fill()
            c.arc(px + r * .32, py - r * .38, r * .30, 0, 7)
            c.set_source_rgba(1, 1, 1, .95)
            c.fill()
            lid = min(1, max(0, f.get("lid", 0)))
            for level, sgn in ((lid, 1), (f.get("low", 0), -1)):
                if level <= 0:
                    continue
                e = lo[1] - 3 + (hi[1] - lo[1] + 6) * level if sgn > 0 else hi[1] + 3 - (hi[1] - lo[1] + 6) * level
                bend = ry * .28 * sgn * (1 if sgn < 0 else (level - .35) * 1.6)
                c.move_to(lo[0] - 4, e)
                c.curve_to(cx - rx * .4, e + bend, cx + rx * .4, e + bend, hi[0] + 4, e)
                c.line_to(hi[0] + 4, lo[1] - 9 if sgn > 0 else hi[1] + 9)
                c.line_to(lo[0] - 4, lo[1] - 9 if sgn > 0 else hi[1] + 9)
                c.close_path()
                c.set_source_rgba(*hexc("#0b0a14" if only else C["lid"]))
                c.fill()
                c.move_to(lo[0] - 4, e)
                c.curve_to(cx - rx * .4, e + bend, cx + rx * .4, e + bend, hi[0] + 4, e)
                c.set_line_width(4.2)
                c.set_source_rgba(*hexc(C["ink"]))
                c.stroke()
            c.restore()
        if only:
            c.restore()
            return
        for i, (s, (x, y), (mx, my)) in enumerate(self.brows):
            b = f.get("brow", (0, 0))
            b = b[i] if isinstance(b[0], (tuple, list)) else b      # (height, tilt) for both or for each
            c.save()
            c.translate(mx, my - b[0])
            c.rotate(math.radians(b[1] * (1 if i == 0 else -1)))
            c.translate(x - mx, y - my)
            put(c, s)
            c.restore()
        self.mouth(c, **{**{"open": 0, "wide": 1, "smile": .3}, **f.get("mouth", {})})
        c.restore()

    def mouth(self, c, open, wide, smile, teeth=True, puff=0):
        C = self.c
        (mx, my), W, H, tilt = C["mouth"], C["mouth_w"], C["mouth_h"], C.get("tilt", 0)
        c.save()
        c.translate(mx, my)
        c.rotate(math.radians(tilt))
        w, s, o = W * wide / 2, smile * W * .20, open * H
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)

        def top():
            c.curve_to(-w * .45, s * .75 - o * .10, w * .45, s * .75 - o * .10, w, -s)
        if o < H * .07:
            c.move_to(-w, -s)
            c.curve_to(-w * .45, s * 1.1, w * .45, s * 1.1, w, -s)
            c.set_source_rgba(*hexc(C["ink"]))
            c.set_line_width(5)
            c.stroke()
        else:
            def shape():
                c.new_path()
                c.move_to(-w, -s)
                top()
                c.curve_to(w * .95, s + o * 1.18, -w * .95, s + o * 1.18, -w, -s)
                c.close_path()
            shape()
            c.save()
            c.clip()
            c.set_source_rgba(*hexc("#5a1216"))
            c.paint()
            c.save()
            c.translate(0, s * .6 + o * .98)
            c.scale(w * .62, max(4, o * .42))
            c.arc(0, 0, 1, 0, 7)
            c.restore()
            c.set_source_rgba(*hexc("#d9605c"))
            c.fill()
            if teeth:
                th = min(o * .34, H * .17)
                c.move_to(-w, -s - 9)
                c.line_to(-w, -s)
                c.curve_to(-w * .45, s * .75 - o * .10 + th, w * .45, s * .75 - o * .10 + th, w, -s)
                c.line_to(w, -s - 9)
                c.close_path()
                c.set_source_rgba(1, .98, .93, 1)
                c.fill()
            c.restore()
            shape()
            c.set_source_rgba(*hexc(C["ink"]))
            c.set_line_width(5)
            c.stroke()
        if smile > .45:                                  # cheek creases
            for d in (-1, 1):
                c.move_to(d * (w + 5), -s - 9)
                c.curve_to(d * (w + 13), -s - 3, d * (w + 12), -s + 5, d * (w + 6), -s + 10)
                c.set_line_width(3.6)
                c.stroke()
        c.restore()

    def _arm(self, c, joint, spec, shade, hold):
        """spec: {"up": deg, "bend": deg} or {"hand": (x, y)} in body coordinates. Angles are forward from hanging."""
        J, k = self.c["J"], self.c.get("arm_k", 1)
        L1 = math.dist(J["elbow_u"], J["shoulder_u"]) * k
        L2 = math.dist(J["grip"], J["elbow_f"]) * k
        if "hand" in spec:
            dx, dy = spec["hand"][0] - joint[0], spec["hand"][1] - joint[1]
            d = min(max(math.hypot(dx, dy), abs(L1 - L2) + 2), L1 + L2 - 2)
            base = math.degrees(math.atan2(dx, dy))
            a = math.degrees(math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)))
            up = base - a
            bend = 180 - math.degrees(math.acos((L1 * L1 + L2 * L2 - d * d) / (2 * L1 * L2)))
        else:
            up, bend = spec["up"], spec["bend"]
        c.save()
        c.translate(*joint)
        c.scale(k, k)
        c.rotate(-math.radians(up))
        c.save()
        c.translate(0, L1 / k)
        c.rotate(-math.radians(bend))
        if hold:
            c.save()
            c.translate(0, L2 / k)
            c.rotate(math.radians(up + bend + spec.get("wrist", 0)))   # the thing in the hand keeps its own angle to the floor
            hold(c)
            c.restore()
        fore = lambda: self._p(c, "fore", J["elbow_f"], shade, J["grip"])
        if not self.c.get("sleeve_over"):
            fore()
            c.restore()
            self._p(c, "upper", J["shoulder_u"], shade, J["elbow_u"])
        else:
            c.restore()
            self._p(c, "upper", J["shoulder_u"], shade, J["elbow_u"])
            c.save()
            c.translate(0, L1 / k)
            c.rotate(-math.radians(bend))
            fore()
            c.restore()
        c.restore()

    def _leg(self, c, joint, th, bend, shade):
        J, k = self.c["J"], self.c.get("leg_k", 1)
        c.save()
        c.translate(*joint)
        c.scale(k, k)
        c.rotate(-math.radians(th))
        c.save()
        c.translate(0, math.dist(J["knee_t"], J["hip_t"]))
        c.rotate(math.radians(bend))
        self._p(c, "shin", J["knee_s"], shade)
        c.restore()
        self._p(c, "thigh", J["hip_t"], shade, J["knee_t"])
        c.restore()

    def foot(self, th, bend):
        J, k = self.c["J"], self.c.get("leg_k", 1)
        a, b = math.radians(th), math.radians(th - bend)
        l1, l2 = math.dist(J["knee_t"], J["hip_t"]) * k, (J["sole"][1] - J["knee_s"][1]) * k
        t = 60 * k                                       # toe reaches forward, so a tilted foot touches with its toe or heel
        return l1 * math.cos(a) + l2 * math.cos(b) + abs(math.sin(b)) * t

    def draw(self, c, x, y, k, p):
        """x, y: the floor point under the hips; k: size. p: pose."""
        J = self.c["J"]
        n, f = p.get("near", (0, 0)), p.get("far", (0, 0))
        hip = J["hip"]
        down = max(self.foot(*n), self.foot(*f)) if p.get("legs", True) else 0
        c.save()
        c.translate(x, y)
        c.scale(-k if p.get("flip") else k, k)
        c.translate(0, -down + (J["hip_n"][1] - hip[1]) * -1 if p.get("legs", True) else 0)
        c.translate(-hip[0], -hip[1])
        eo = p.get("eyes_only")
        if p.get("legs", True) and not eo:
            self._leg(c, J["hip_f"], *f, .30)
        c.translate(*hip)
        c.rotate(math.radians(p.get("lean", 0)))
        q = 1 + p.get("breath", 0)
        c.scale(1 / math.sqrt(q), q)
        c.translate(-hip[0], -hip[1])
        if not eo:
            self._arm(c, J["sh_f"], p.get("arm_f", {"up": 5, "bend": 12}), .28, p.get("hold_f"))
        if p.get("legs", True) and not eo:
            self._leg(c, J["hip_n"], *n, 0)

        def hd(neck):
            c.save()
            c.translate(*J["neck_b"])
            c.rotate(math.radians(p.get("head", 0)))
            c.scale(self.c.get("head_k", 1), self.c.get("head_k", 1))
            self._p(c, "head", J["neck"]) if neck else self.head(c, p.get("face", {}))
            c.restore()
        if p.get("eyes_only"):                           # only the eyes shine in the dark
            c.save()
            c.translate(*J["neck_b"])
            c.rotate(math.radians(p.get("head", 0)))
            c.scale(self.c.get("head_k", 1), self.c.get("head_k", 1))
            self.head(c, {**p.get("face", {}), "eyes_only": 1})
            c.restore()
            c.restore()
            return
        if self.c.get("back"):                           # inside of the collar, behind the neck
            q, col = self.c["back"]
            for z in q:
                c.line_to(*z)
            c.close_path()
            c.set_source_rgba(*hexc(col))
            c.fill()
        hd(True)
        self._p(c, "torso", (0, 0))
        hd(False)
        self._arm(c, J["sh_n"], p.get("arm_n", {"up": -5, "bend": 14}), 0, p.get("hold_n"))
        c.restore()


def walk(ph, A=27.0):
    """Leg and arm angles for a step phase (one full turn = two steps)."""
    def leg(q):
        return A * math.sin(q) + 3, 7 + 48 * max(0.0, math.cos(q + .25)) ** 1.4
    s = math.sin(ph)
    return {"near": leg(ph), "far": leg(ph + math.pi), "arm_n": {"up": -24 * s - 4, "bend": 24 - 10 * s}, "arm_f": {"up": 24 * s, "bend": 24 + 10 * s}}


def _clear(a, o, pts):
    a[Puppet._poly(a, o, pts) > 0] = 0
    return a


def _golu_torso(a, o):
    """Takes both short sleeves off the body: the arms bring their own."""
    pt = lambda q: [(600 + x * .5244, 30 + y * .5213) for x, y in q]
    near = pt([(150, 100), (200, 124), (245, 175), (274, 240), (274, 290), (262, 345), (236, 432), (140, 432), (0, 432), (0, 100)])
    a = _clear(a, o, near)
    body = np.array(pt([(148, 126), (122, 190), (118, 270), (130, 350), (150, 436), (240, 436), (264, 345), (276, 290), (276, 240), (247, 175), (202, 122)]))
    q = [np.round((body - o)).astype(np.int32)]
    cv2.fillPoly(a, q, (38, 145, 205, 255), cv2.LINE_AA)
    cv2.polylines(a, [q[0][:5]], False, (12, 24, 48, 255), 5, cv2.LINE_AA)
    a = _clear(a, o, pt([(706, 132), (728, 200), (742, 260), (742, 350), (800, 350), (800, 150), (712, 100)]))
    q = np.round(np.array(pt([(690, 118), (712, 165), (732, 235), (740, 300), (740, 352)])) - o).astype(np.int32)
    cv2.polylines(a, [q], False, (12, 24, 48, 255), 5, cv2.LINE_AA)
    return _clear(a, o, pt([(320, 44), (430, 56), (540, 50), (555, 48), (558, 90), (530, 124), (480, 130), (420, 118), (360, 86)]))


def _owner_torso(a, o):
    pt = lambda q: [(600 + (x - 820) * .5244, 40 + y * .5) for x, y in q]
    return _clear(a, o, pt([(1102, 52), (1140, 44), (1200, 50), (1270, 66), (1300, 82), (1285, 94), (1240, 96), (1170, 84), (1115, 66)]))


def _owner_head(a, o):
    pt = lambda q: [(80 + (x - 820) * .4878, 30 + y * .489) for x, y in q]
    return _clear(a, o, pt([(1160, 745), (1204, 748), (1215, 790), (1290, 826), (1368, 838), (1372, 795), (1400, 800), (1400, 920), (1160, 920)]))


g = lambda q: [(80 + x * .4878, 20 + y * .5) for x, y in q]
w = lambda q: [(80 + (x - 820) * .4878, 30 + y * .489) for x, y in q]
GOLU = dict(
    box=dict(head=(90, 33, 374, 442), torso=(611, 44, 413, 463), upper=(1197, 89, 148, 367), fore=(192, 573, 152, 384), thigh=(679, 564, 182, 409), shin=(1160, 562, 260, 418)),
    fix=dict(torso=_golu_torso), eyes=[(298, 242), (396, 234)], brows=[(256, 163, 80, 48), (366, 158, 60, 38)],
    neck_cut=g([(218, 700), (238, 706), (262, 738), (330, 784), (420, 818), (520, 830), (592, 826), (600, 920), (215, 920)]),
    mouth=(368, 342), mouth_w=92, mouth_h=74, tilt=-3, ink="#2c140c", lid="#d98d5b", head_k=.86, arm_k=.80, leg_k=.66,
    J=dict(neck=(283, 455), neck_b=(834, 104), sh_n=(692, 138), sh_f=(962, 132), shoulder_u=(1267, 160), elbow_u=(1270, 402), elbow_f=(250, 622), grip=(275, 885),
           hip=(820, 470), hip_n=(735, 445), hip_f=(895, 440), hip_t=(776, 630), knee_t=(760, 925), knee_s=(1240, 622), sole=(1240, 978)))
OWNER = dict(
    back=([(600 + (x - 820) * .5244, 40 + y * .5) for x, y in [(1096, 48), (1200, 46), (1306, 80), (1300, 110), (1200, 110), (1096, 80)]], "#31101a"),
    box=dict(head=(155, 41, 296, 432), torso=(625, 58, 322, 438), upper=(1167, 72, 146, 397), fore=(245, 542, 146, 440), thigh=(685, 549, 166, 412), shin=(1155, 551, 264, 421)),
    fix=dict(torso=_owner_torso, head=_owner_head), eyes=[(358, 222), (429, 216)], brows=[(314, 144, 90, 52)],
    neck_cut=w([(1224, 604), (1238, 630), (1262, 662), (1325, 712), (1386, 752), (1400, 800), (1400, 920), (1160, 920), (1160, 740), (1222, 690)]),
    mouth=(384, 347), mouth_w=60, mouth_h=46, tilt=2, ink="#1c100c", lid="#b97d50", pupil=.46, head_k=.82, arm_k=.86, leg_k=.92, sleeve_over=True,
    J=dict(neck=(303, 432), neck_b=(797, 104), sh_n=(668, 150), sh_f=(922, 160), shoulder_u=(1229, 140), elbow_u=(1258, 415), elbow_f=(297, 600), grip=(330, 885),
           hip=(780, 455), hip_n=(735, 425), hip_f=(835, 425), hip_t=(760, 612), knee_t=(787, 920), knee_s=(1213, 604), sole=(1215, 965)))
