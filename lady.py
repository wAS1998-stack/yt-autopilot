"""A woman in a long skirt or sari as a jointed actor: one skirt instead of two legs, and a second face with closed, happy eyes."""
import cv2
import numpy as np

import actor as AC
import puppet as P


class Lady2(AC.Actor):
    """cfg also holds: skirt=(x, y, w, h), skirt_k, skirt_up (how far its top reaches over the hips), glad=(dx, dy) from the first head to the second."""

    def __init__(self, png, cfg):
        super().__init__(png, cfg)
        img = cv2.imread(png, -1)
        x, y, w, h = cfg["skirt"]
        self.part["skirt"] = (P.surf(P.grow(img[max(0, y - 6):y + h + 6, x - 6:x + w + 6].copy())), (x - 6, max(0, y - 6)))
        hx, hy, hw, hh = cfg["box"]["head"]
        dx, dy = cfg["glad"]
        a = img[max(0, hy + dy - 6):hy + dy + hh + 6, hx + dx - 6:hx + dx + hw + 6].copy()
        o = (hx - 6, max(0, hy + dy - 6) - dy)
        nm = AC._mask(a, o, cfg["neck_cut"])
        a[..., 3] = np.minimum(a[..., 3], 255 - cv2.erode(nm, np.ones((3, 3), np.uint8)))
        self.part["glad"] = (P.surf(P.grow(a)), o)

    def foot(self, *a):
        return self.c["skirt"][3] * self.c["skirt_k"] - self.c.get("skirt_up", 0) + (self.c["J"]["hip"][1] - self.c["J"]["hip_n"][1])

    def _leg(self, c, hip, up, bend, shade):
        if shade:                                                # called twice, drawn once: under the body
            s, o = self.part["skirt"]
            x, y, w, h = self.c["skirt"]
            k = self.c["skirt_k"]
            hx, hy = self.c["J"]["hip"]
            c.save()
            c.translate(hx + self.c.get("skirt_dx", 0), hy - self.c.get("skirt_up", 0))
            c.scale(k * self.c.get("skirt_w", 1), k)
            c.translate(o[0] - (x + w / 2), o[1] - y)
            P.put(c, s)
            c.restore()

    def head(self, c, f):
        if f.get("glad"):
            self._p(c, "glad", self.c["J"]["neck"])
        else:
            super().head(c, f)
