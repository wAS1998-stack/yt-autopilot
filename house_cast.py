"""The walking house story's own people and things: Dayal, Bansi kaka, Pinky, the engineer, the village, the house and the tools."""
import cv2
import numpy as np

import actor as AC                                             # noqa
import puppet as P
from plane_cast import SAVITRI, Lady                           # noqa
from stage import A, tint                                      # noqa

V6 = A / "v6"
DAYAL = dict(
    box=dict(head=(80, 40, 325, 436), torso=(499, 13, 323, 504), upper=(935, 30, 156, 447), fore_open=(1242, 27, 165, 506), fore_point=(160, 547, 139, 453), fore_fist=(510, 547, 168, 423), thigh=(842, 565, 200, 424), shin=(1213, 556, 291, 425)),
    eyes=[(281, 223), (360, 223)],
    brows=[[(238, 213), (246, 197), (262, 183), (281, 183), (324, 189), (330, 204), (318, 207), (280, 204), (255, 207)], [(345, 207), (351, 189), (378, 181), (389, 190), (386, 205), (363, 205)]],
    tash=[(274, 332), (274, 311), (296, 289), (338, 277), (364, 285), (382, 306), (381, 328), (367, 326), (347, 314), (322, 318), (297, 331)],
    neck_cut=[(180, 314), (187, 335), (197, 351), (214, 365), (232, 371), (280, 385), (317, 392), (325, 392), (325, 480), (128, 480), (128, 396), (152, 364), (166, 322)],
    collar=[(616, 28), (634, 45), (662, 57), (668, 71), (671, 85), (686, 91), (700, 84), (712, 64), (719, 44), (716, 30), (800, -500), (540, -500)],
    mouth=(340, 326), mouth_w=58, mouth_h=42, tilt=3, ink="#24110c", lid="#b5703f", clean=330, head_k=.68, arm_k=.75, leg_k=.88, sweat=[(245, 175), (372, 262), (210, 290)],
    J=dict(neck=(238, 425), neck_b=(670, 64), sh_n=(532, 132), sh_f=(792, 134), shoulder_u=(1010, 88), elbow_u=(1032, 425), fore_open=((1308, 85), (1338, 425)), fore_point=((242, 604), (214, 874)), fore_fist=((579, 604), (608, 895)),
           hip=(664, 455), hip_n=(600, 440), hip_f=(732, 440), hip_t=(942, 612), knee_t=(948, 945), knee_s=(1290, 592), sole=(1300, 960)))
BANSI = dict(
    box=dict(head=(43, 30, 350, 448), torso=(503, 46, 343, 439), upper=(952, 39, 146, 445), fore_open=(1295, 38, 157, 463), fore_point=(125, 530, 137, 463), fore_fist=(469, 542, 162, 410), thigh=(821, 533, 222, 451), shin=(1222, 532, 271, 453)),
    eyes=[(272, 219), (355, 219)],
    brows=[[(228, 202), (238, 183), (266, 168), (314, 174), (324, 192), (306, 198), (272, 193), (247, 200)], [(341, 199), (349, 179), (380, 172), (389, 187), (380, 197), (355, 197)]],
    neck_cut=[(178, 310), (187, 342), (212, 359), (246, 375), (280, 388), (302, 392), (312, 392), (312, 480), (128, 480), (128, 400), (165, 366), (165, 320)],
    collar=[(608, 50), (614, 104), (640, 152), (704, 184), (752, 152), (764, 96), (752, 54), (860, -500), (520, -500)],
    mouth=(322, 338), mouth_w=60, mouth_h=42, tilt=0, ink="#24110c", lid="#a9683d", clean=330, white=True, head_k=.68, arm_k=.76, leg_k=.84, sweat=[(240, 165), (364, 255), (205, 280)],
    J=dict(neck=(226, 428), neck_b=(682, 84), sh_n=(542, 140), sh_f=(806, 140), shoulder_u=(1030, 95), elbow_u=(1040, 432), fore_open=((1347, 92), (1362, 400)), fore_point=((180, 586), (196, 864)), fore_fist=((524, 596), (550, 880)),
           hip=(676, 430), hip_n=(612, 412), hip_f=(742, 412), hip_t=(930, 585), knee_t=(928, 940), knee_s=(1310, 572), sole=(1310, 965)))


def whole(a, part=.12):
    """Only the figure itself: slivers of a neighbour that fell inside the box are removed."""
    n, lab, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 40).astype(np.uint8), connectivity=8)
    big = max(st[1:, 4]); keep = np.zeros(a.shape[:2], np.uint8)
    for i in range(1, n):
        if st[i, 4] > part * big:
            keep[lab == i] = 255
    a[..., 3] = np.minimum(a[..., 3], cv2.dilate(keep, np.ones((3, 3), np.uint8)))
    return a


def cuts(png, boxes, one=True, k=None, grow=True):
    a = cv2.imread(str(V6 / f"{png}.png"), -1)
    q = [a[max(0, y - 5):y + h + 5, max(0, x - 5):x + w + 5].copy() for x, y, w, h in boxes]
    q = [whole(v) if one else v for v in q]
    if k:                                                      # big drawings are made smaller once, cleanly
        def small(v):
            al = v[..., 3:].astype(np.float32) / 255; c = cv2.resize(v[..., :3] * al, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); b = cv2.resize(al, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)[..., None]
            return np.dstack([np.clip(c / np.maximum(b, 1e-3), 0, 255), b * 255]).astype(np.uint8)
        q = [small(v) for v in q]
    return [P.surf(P.grow(v) if grow else v) for v in q]


CB = [(46, 110, 120, 381), (243, 77, 197, 376), (534, 88, 108, 402), (757, 109, 171, 382), (1010, 35, 220, 458), (1329, 34, 154, 459)]
WORRY, JOY, SIDE, UP, ENG, CLAP_E = [tuple(v) for v in zip(cuts("crew", CB), cuts("crew_b", CB))] if (V6 / "crew_b.png").exists() else [(v, v) for v in cuts("crew", CB)]
JACKMAN, ROPER, BRICK1, BRICK2, BRICK3, DHOL = cuts("crew", [(28, 692, 233, 271), (307, 655, 321, 310), (655, 561, 195, 407), (865, 539, 177, 428), (1060, 565, 198, 403), (1288, 567, 224, 401)])
HOUSE, = cuts("objects", [(48, 79, 1933, 1841)], False, None, False)                                      # 1943 x 1851, drawn at its own size
TRACTOR, DIGGER, TENT, JACK, TROLLEY, BRICKS, RADIO, SHOE, TUMBLER, WHISTLE, HAMMER_, PENCIL = cuts("objects", [
    (2033, 299, 680, 561), (2711, 35, 1069, 822), (1991, 908, 712, 398), (2761, 907, 270, 390), (3136, 1053, 644, 221), (2036, 1398, 491, 276), (2686, 1350, 382, 352), (3230, 1442, 543, 256),
    (2070, 1767, 204, 313), (2396, 1870, 442, 180), (2959, 1760, 428, 275), (3470, 1866, 301, 126)], True, .5)
