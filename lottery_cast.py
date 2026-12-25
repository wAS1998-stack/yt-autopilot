"""The lottery story's own people and things: Dinesh, his wife, his son, the old man, the queue, the auto and the kiosk."""
import math

import cairocffi as cairo
import cv2
import numpy as np

import actor as AC
import puppet as P
from plane_cast import SAVITRI, Lady                           # noqa
from stage import A, tint                                      # noqa

V5 = A / "v5"
DINESH = dict(
    box=dict(head=(60, 34, 332, 428), torso=(489, 24, 344, 506), upper=(950, 40, 146, 460), fore_open=(1284, 58, 160, 474), fore_point=(142, 553, 164, 440), fore_fist=(524, 553, 174, 388), thigh=(868, 553, 208, 416), shin=(1246, 544, 256, 432)),
    eyes=[(260, 217), (343, 217)],
    brows=[[(214, 202), (228, 178), (262, 167), (304, 171), (307, 192), (262, 193), (238, 201)], [(323, 197), (331, 175), (356, 167), (375, 180), (375, 192), (352, 190)]],
    neck_cut=[(166, 302), (178, 324), (198, 347), (240, 366), (285, 380), (302, 383), (302, 470), (138, 470), (138, 390), (163, 342)],
    collar=[(618, 34), (623, 66), (648, 98), (672, 128), (688, 152), (704, 120), (713, 98), (716, 40), (800, -500), (520, -500)],
    mouth=(318, 325), mouth_w=60, mouth_h=44, tilt=-3, ink="#24110c", lid="#b5703f", clean=330, head_k=.70, arm_k=.72, leg_k=.90, sweat=[(225, 180), (352, 250), (195, 290)],
    J=dict(neck=(225, 430), neck_b=(664, 82), sh_n=(526, 138), sh_f=(804, 142), shoulder_u=(1014, 88), elbow_u=(1052, 450), fore_open=((1337, 98), (1380, 430)), fore_point=((195, 594), (245, 872)), fore_fist=((577, 594), (640, 876)),
           hip=(662, 480), hip_n=(592, 462), hip_f=(738, 462), hip_t=(974, 600), knee_t=(968, 930), knee_s=(1315, 576), sole=(1330, 960)))


class Masked(AC.Actor):
    """The same man with the cloth over his mouth."""

    def mouth(self, *a, **q):
        pass


def whole(a):
    """Only the figure itself: slivers of a neighbour that fell inside the box are removed."""
    n, lab, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 40).astype(np.uint8), connectivity=8)
    big = max(st[1:, 4]); keep = np.zeros(a.shape[:2], np.uint8)
    for i in range(1, n):
        if st[i, 4] > .12 * big:
            keep[lab == i] = 255
    a[..., 3] = np.minimum(a[..., 3], cv2.dilate(keep, np.ones((3, 3), np.uint8)))
    return a


def cuts(png, boxes, one=False):
    a = cv2.imread(str(V5 / f"{png}.png"), -1)
    q = [a[max(0, y - 5):y + h + 5, max(0, x - 5):x + w + 5].copy() for x, y, w, h in boxes]
    return [P.surf(P.grow(whole(v) if one else v)) for v in q]


KB = [(64, 54, 202, 396), (494, 14, 146, 434), (804, 74, 326, 370), (1284, 122, 196, 330), (30, 481, 212, 519), (350, 493, 320, 507)]
POT, SADC, RUNC, SITC, BABA, BABA2 = [tuple(v) for v in zip(cuts("kids", KB), cuts("kids_b", KB))]        # each: mouth as drawn, other mouth
QUEUE = cuts("kids", [(754, 498, 128, 498), (876, 548, 130, 446), (1020, 518, 116, 478), (1132, 543, 128, 452), (1274, 538, 118, 458), (1386, 572, 140, 422)], True)
AUTO, KIOSK, GULLAK, BROKEN, CAKE, GLASS, DIARY, GARLAND = cuts("auto", [(36, 52, 862, 574), (954, 58, 520, 548), (30, 692, 190, 230), (246, 728, 296, 202), (564, 694, 290, 238), (882, 770, 104, 150), (1022, 760, 300, 156), (1346, 628, 160, 320)])
