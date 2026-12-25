"""Cuts whole figures and objects out of the drawing sheets."""
import cv2
import numpy as np

import puppet as P
from stage import A


def whole(a, part=.12):
    """Only the figure itself: slivers of a neighbour that fell inside the box are removed."""
    n, lab, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 40).astype(np.uint8), connectivity=8)
    big = max(st[1:, 4])
    keep = np.zeros(a.shape[:2], np.uint8)
    for i in range(1, n):
        if st[i, 4] > part * big:
            keep[lab == i] = 255
    a[..., 3] = np.minimum(a[..., 3], cv2.dilate(keep, np.ones((3, 3), np.uint8)))
    return a


def small(v, k):
    al = v[..., 3:].astype(np.float32) / 255
    c = cv2.resize(v[..., :3] * al, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    b = cv2.resize(al, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)[..., None]
    return np.dstack([np.clip(c / np.maximum(b, 1e-3), 0, 255), b * 255]).astype(np.uint8)


def cuts(folder, png, boxes, one=True, k=None, grow=True, part=.12, fix=None):
    """k: big drawings are made smaller once, cleanly; grow: drawn at double size (paint with P.put(c, s, .5))."""
    a = cv2.imread(str(A / folder / f"{png}.png"), -1)
    q = [a[max(0, y - 5):y + h + 5, max(0, x - 5):x + w + 5].copy() for x, y, w, h in boxes]
    q = [whole(v, part) if one else v for v in q]
    q = [fix(i, v) if fix else v for i, v in enumerate(q)]
    q = [small(v, k) if k else v for v in q]
    return [P.surf(P.grow(v) if grow else v) for v in q]


def pairs(folder, png, boxes, **q):
    """Each figure as (mouth as drawn, other mouth)."""
    a = cuts(folder, png, boxes, **q)
    f = A / folder / f"{png}_b.png"
    return list(zip(a, cuts(folder, png + "_b", boxes, **q))) if f.exists() else [(v, v) for v in a]
