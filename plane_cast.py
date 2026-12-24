"""The people, things and places of the full aeroplane story: Mukesh and Savitri as actors, the others as whole figures."""
import math

import cairocffi as cairo
import cv2
import numpy as np

import actor as AC
import puppet as P
from stage import *                                           # noqa

V2, V3 = A / "v2", A / "v3"


class Lady(AC.Actor):
    """A woman in a sari: one skirt instead of two legs, and a second face with closed, happy, wet eyes."""

    def __init__(self, png, cfg):
        super().__init__(png, cfg)
        img = cv2.imread(png, -1)
        for n, (x, y, w, h) in cfg["more"].items():
            self.part[n] = (P.surf(P.grow(img[y - 6:y + h + 6, x - 6:x + w + 6].copy())), (x - 6, y - 6))
        img2 = img[526:950, 1116:1460].copy()
        a, o = img2, (1116 - 1061, 526 - 503)
        nm = AC._mask(a, o, cfg["neck_cut"])
        a[..., 3] = np.minimum(a[..., 3], 255 - cv2.erode(nm, np.ones((3, 3), np.uint8)))
        self.part["glad"] = (P.surf(P.grow(a)), o)

    def foot(self, *a):
        return 560

    def _leg(self, c, hip, up, bend, shade):
        if shade:                                                # called twice, drawn once: under the body
            s, o = self.part["skirt"]
            c.save()
            c.translate(638, 452)
            c.scale(1.62, 1.42)
            c.translate(o[0] - 915, o[1] - 600)
            P.put(c, s)
            c.restore()

    def head(self, c, f):
        if f.get("glad"):
            self._p(c, "glad", self.c["J"]["neck"])
        else:
            super().head(c, f)


MUKESH = dict(
    box=dict(head=(80, 38, 305, 416), torso=(479, 21, 372, 511), upper=(949, 37, 157, 473), fore_open=(1245, 39, 159, 484), fore_point=(128, 555, 132, 434), fore_fist=(512, 555, 134, 390),
             thigh=(847, 550, 184, 434), shin=(1223, 548, 264, 417)),
    eyes=[(266, 216), (347, 213)],
    brows=[[(226, 202), (238, 180), (255, 164), (300, 166), (309, 175), (305, 186), (270, 185), (245, 194)], [(336, 185), (338, 169), (355, 162), (370, 172), (370, 184), (356, 181)]],
    tash=[(271, 301), (278, 283), (300, 268), (318, 267), (332, 269), (347, 274), (357, 293), (352, 297), (340, 289), (328, 283), (310, 289), (290, 298)],
    neck_cut=[(138, 312), (152, 308), (163, 340), (193, 376), (235, 407), (275, 419), (306, 412), (318, 398), (318, 470), (115, 470), (127, 380), (134, 350)],
    collar=[(608, 30), (625, 90), (655, 130), (695, 168), (715, 130), (722, 90), (715, 38), (790, -500), (520, -500)],
    melt=34, mouth=(318, 300), mouth_w=62, mouth_h=50, tilt=-2, ink="#24110c", lid="#b9713f", head_k=.74, arm_k=.74, leg_k=.86, sweat=[(225, 170), (362, 240), (195, 290)],
    J=dict(neck=(225, 432), neck_b=(664, 92), sh_n=(508, 152), sh_f=(818, 165), shoulder_u=(1020, 100), elbow_u=(1046, 455), fore_open=((1305, 90), (1345, 415)), fore_point=((192, 600), (205, 868)), fore_fist=((576, 600), (580, 878)),
           hip=(670, 490), hip_n=(600, 455), hip_f=(745, 455), hip_t=(938, 610), knee_t=(928, 925), knee_s=(1295, 595), sole=(1300, 955)))
SAVITRI = dict(
    box=dict(head=(61, 28, 330, 413), torso=(470, 29, 334, 452), upper=(911, 29, 133, 431), fore_open=(1244, 29, 166, 463), fore_point=(128, 538, 138, 429), fore_fist=(469, 538, 150, 390)),
    more=dict(skirt=(779, 488, 257, 508)),
    eyes=[(258, 209), (337, 208)],
    brows=[[(216, 197), (232, 180), (255, 167), (297, 161), (300, 177), (262, 181), (240, 188)], [(326, 178), (328, 164), (345, 161), (361, 168), (363, 184), (345, 178)]],
    neck_cut=[(172, 292), (180, 285), (195, 311), (225, 332), (262, 347), (285, 352), (312, 352), (312, 445), (110, 445), (125, 368), (150, 352), (166, 312)],
    collar=[(530, 50), (560, 72), (605, 114), (655, 88), (712, 40), (790, -500), (470, -500)],
    melt=40, mouth=(323, 294), mouth_w=44, mouth_h=36, tilt=-3, ink="#2a120d", lid="#b0683f", head_k=.68, arm_k=.76, leg_k=.92, sweat=[(225, 165)],
    J=dict(neck=(222, 425), neck_b=(632, 96), sh_n=(500, 104), sh_f=(768, 128), shoulder_u=(978, 92), elbow_u=(1003, 415), fore_open=((1298, 82), (1345, 420)), fore_point=((184, 590), (205, 825)), fore_fist=((525, 590), (550, 845)),
           hip=(640, 455), hip_n=(600, 455), hip_f=(680, 455), hip_t=(0, 0), knee_t=(0, 1), knee_s=(0, 0), sole=(0, 1)))


def _figs(png, boxes, fix=None):
    a = cv2.imread(str(V3 / f"{png}.png"), -1)
    if fix:
        fix(a)
    return [P.surf(P.grow(a[max(0, y - 5):y + h + 5, max(0, x - 5):x + w + 5].copy())) for x, y, w, h in boxes]


def _torch(a):                                                   # the burning stick becomes an electric torch: the light is painted by the scene
    a[430:520, 330:415] = 0


LAUGH1, POINTER, LAUGH2, HAMMER, DRIVER, MOTHER, CUTTER, WAITER = _figs("people", [(82, 24, 247, 446), (416, 24, 351, 446), (870, 35, 157, 435), (1194, 12, 289, 454), (56, 435, 353, 562), (442, 531, 338, 464), (806, 518, 402, 478), (1216, 515, 293, 482)], _torch)
BAG1, BAG2, BAG3, BAG4, JUMP, CLAP, SELFIE, FAMILY = _figs("people2", [(65, 14, 290, 433), (458, 11, 279, 431), (814, 30, 257, 412), (1210, 6, 257, 440), (63, 465, 242, 484), (357, 477, 264, 521), (709, 501, 267, 500), (1027, 522, 485, 477)])
FATHER, DISHES, BED, CART, BOYFACE = _figs("young", [(268, 12, 327, 473), (811, 25, 482, 437), (47, 540, 542, 439), (648, 484, 438, 506), (1171, 538, 322, 450)])
def _feet(a):                                                    # the feet of the barrier reach into the desk's place
    a[690:744, 600:735] = 0
    a[690:744, 822:975] = 0


CRANE, CEMENT, DEGH, BAG, BARRIER, BIGTYRE, PAPERS, DESK, BIRYANI = _figs("things", [(30, 6, 505, 430), (566, 207, 486, 236), (1103, 13, 394, 430), (67, 559, 371, 144), (596, 462, 394, 276), (1142, 454, 323, 320), (30, 763, 450, 244), (637, 722, 306, 292), (1084, 784, 425, 223)], None)
DESK = _figs("things", [(637, 722, 306, 292)], _feet)[0]
CROWD_V3 = [LAUGH1, POINTER, LAUGH2, MOTHER, JUMP, CLAP, SELFIE, FAMILY]


def fig(c, s, x, y, k, t=0.0, seed=0, flip=False, rot=0.0, sway=1.0, sy=1.0, alpha=1.0):
    """A whole figure standing at x, y (its feet), breathing a little."""
    if k < .03:
        return
    w, h = s.get_width() / 2, s.get_height() / 2                   # grow() doubles the size
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(rot + .7 * sway * math.sin(t * 1.9 + seed)))
    c.scale(-k if flip else k, k * sy * (1 + .008 * sway * math.sin(t * 3.1 + seed)))
    c.translate(-w / 2, -h)
    P.put(c, s, .5, alpha)
    c.restore()


def carry(c, s, x, y, k, t, seed=0, step=7.0):
    """A whole figure that walks: it bobs and leans with every step."""
    p = t * step + seed
    fig(c, s, x, y - 9 * k * abs(math.sin(p)), k, 0, 0, rot=2.2 * math.sin(p), sway=0)


def place(n, blur=0, k=1.0):
    a = cv2.imread(str(V3 / f"{n}.png"))[..., :3]
    a = cv2.resize(a, (int(1912 * 1.25), int(1076 * 1.25)), interpolation=cv2.INTER_CUBIC)
    a = cv2.addWeighted(a, 1.4, cv2.GaussianBlur(a, (0, 0), 1.8), -.4, 0)
    if blur:
        a = cv2.GaussianBlur(a, (0, 0), blur)
    if k != 1:
        a = cv2.convertScaleAbs(a, alpha=k)
    return P.surf(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]))


def stove(c, x, y, s, t):
    """A brick stove with burning logs, its floor at y; returns the height of its top."""
    w, h = 330 * s, 150 * s
    c.save(); c.translate(x - w / 2, y - h)
    c.rectangle(0, 0, w, h); c.set_source_rgb(.62, .29, .20); c.fill_preserve(); c.set_source_rgb(.13, .07, .05); c.set_line_width(6 * s + 1); c.stroke()
    c.set_line_width(3 * s + .5); c.set_source_rgba(.13, .07, .05, .6)
    for r in range(1, 4):
        c.move_to(0, h * r / 4); c.line_to(w, h * r / 4); c.stroke()
    for r in range(4):
        for i in range(1, 6):
            q = w * (i - .5 * (r % 2)) / 5.5
            c.move_to(q, h * r / 4); c.line_to(q, h * (r + 1) / 4); c.stroke()
    c.move_to(w * .22, h); c.line_to(w * .22, h * .5); c.curve_to(w * .22, h * .12, w * .78, h * .12, w * .78, h * .5); c.line_to(w * .78, h); c.close_path(); c.set_source_rgb(.10, .05, .04); c.fill()
    for i in range(5):
        fx_, f = w * (.32 + .09 * i), h * (.48 + .12 * math.sin(t * 13 + i * 2.1))
        for col, m in (((.96, .42, .08), 1), ((1, .82, .28), .55)):
            c.move_to(fx_ - w * .06 * m, h * .94); c.curve_to(fx_ - w * .08 * m, h * .94 - f * .5 * m, fx_, h * .94 - f * .6 * m, fx_ + w * .012 * math.sin(t * 9 + i), h * .94 - f * m)
            c.curve_to(fx_ + w * .02, h * .94 - f * .6 * m, fx_ + w * .08 * m, h * .94 - f * .5 * m, fx_ + w * .06 * m, h * .94); c.close_path(); c.set_source_rgb(*col); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for a, b in ((.14, .60), (.86, .40)):
        c.move_to(w * a, h * 1.0); c.line_to(w * b, h * .86); c.set_source_rgb(.13, .07, .05); c.set_line_width(26 * s); c.stroke(); c.move_to(w * a, h * 1.0); c.line_to(w * b, h * .86); c.set_source_rgb(.45, .27, .14); c.set_line_width(17 * s); c.stroke()
    c.restore()
    return y - h
