"""Kissa Files animation engine.

Draws every frame in code: text sprites (Pillow + HarfBuzz for Devanagari),
vector shapes (cairo), compositing (NumPy/OpenCV), encode (FFmpeg).
A storyboard is a list of scenes; each scene type below animates itself.
"""
import math
import re
import subprocess
import zlib
from functools import lru_cache
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
W, H, FPS = 1920, 1080, 30
NAVY, NAVY2 = (15, 27, 45), (27, 45, 70)
AMBER, CREAM, RED, MUTED = (242, 169, 59), (244, 239, 230), (228, 87, 46), (160, 172, 190)
FONTS = {"bold": "Anek-ExtraBold.ttf", "semi": "Anek-SemiBold.ttf", "med": "Anek-Medium.ttf"}


# ---------- small maths ----------
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease(x):  # ease-out cubic
    x = clamp(x)
    return 1 - (1 - x) ** 3


def back(x):  # overshoot pop
    x = clamp(x)
    c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def prog(t, start, length):
    return clamp((t - start) / length) if length > 0 else float(t >= start)


def fmt_in(n):
    """Indian digit grouping: 1234567 -> 12,34,567"""
    s = str(abs(int(round(n))))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while head:
            parts.insert(0, head[-2:])
            head = head[:-2]
        s = ",".join(parts) + "," + tail
    return ("-" if n < 0 else "") + s


# ---------- sprites (premultiplied BGRA uint8) ----------
@lru_cache(maxsize=128)
def font(kind, size):
    return ImageFont.truetype(str(ROOT / "assets/fonts" / FONTS[kind]), size,
                              layout_engine=ImageFont.Layout.RAQM)


def _premult(img):
    a = np.asarray(img, dtype=np.uint8)
    al = a[..., 3:4].astype(np.uint16)
    out = np.empty_like(a)
    out[..., :3] = (a[..., :3].astype(np.uint16) * al // 255)[..., ::-1]
    out[..., 3] = a[..., 3]
    return out


def text(txt, size, color=CREAM, kind="bold", max_w=None, align="left", hl=(), hl_color=AMBER, spacing=1.2, stroke=0):
    """Text sprite. Words listed in hl are drawn in hl_color."""
    f = font(kind, size)
    lines = []
    for para in str(txt).split("\n"):
        if not max_w:
            lines.append(para)
            continue
        cur = ""
        for w in para.split(" "):
            trial = (cur + " " + w).strip()
            if f.getlength(trial) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    lh, pad = int(size * spacing), int(size * 0.4)
    widths = [int(math.ceil(f.getlength(l))) for l in lines]
    w, h = max(widths + [1]) + 2 * pad, lh * len(lines) + 2 * pad
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    hls = {x.strip(" ,.?!।") for x in hl}
    for i, l in enumerate(lines):
        x = pad + {"left": 0, "center": (w - 2 * pad - widths[i]) // 2, "right": w - 2 * pad - widths[i]}[align]
        y = pad + i * lh
        sk = dict(stroke_width=stroke, stroke_fill=(6, 10, 18, 255)) if stroke else {}
        if not hls:
            d.text((x, y), l, font=f, fill=tuple(color) + (255,), **sk)
            continue
        for word in l.split(" "):
            c = hl_color if word.strip(" ,.?!।") in hls else color
            d.text((x, y), word, font=f, fill=tuple(c) + (255,), **sk)
            x += f.getlength(word + " ")
    return _premult(img)


def blit(frame, spr, x, y, alpha=1.0, scale=1.0, anchor="tl", crop_w=None):
    """Alpha-blend a premultiplied sprite. anchor: tl, tc, tr, ml, c, mr, bl, bc."""
    if alpha <= 0.004 or spr is None:
        return
    if scale != 1.0:
        nw, nh = max(1, int(spr.shape[1] * scale)), max(1, int(spr.shape[0] * scale))
        spr = cv2.resize(spr, (nw, nh), interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR)
    h, w = spr.shape[:2]
    if anchor[1:] == "c" or anchor == "c":
        x -= w / 2
    elif anchor[1:] == "r":
        x -= w
    if anchor[0] == "m" or anchor == "c":
        y -= h / 2
    elif anchor[0] == "b":
        y -= h
    if crop_w is not None:
        w = int(clamp(crop_w, 0, w))
        spr = spr[:, :w]
    x, y = int(round(x)), int(round(y))
    fh, fw = frame.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, fw), min(y + h, fh)
    if x0 >= x1 or y0 >= y1:
        return
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x]
    roi = frame[y0:y1, x0:x1]
    a = s[..., 3:4].astype(np.uint16)
    col = s[..., :roi.shape[2]].astype(np.uint16)  # 4 channels when drawing onto another sprite
    if alpha < 1:
        k = int(alpha * 256)
        a, col = (a * k) >> 8, (col * k) >> 8
    roi[:] = ((roi.astype(np.uint16) * (255 - a)) // 255 + col).astype(np.uint8)


def trim(spr):
    """Crop a sprite to its visible pixels."""
    ys, xs = np.nonzero(spr[..., 3] > 8)
    return spr[ys.min():ys.max() + 1, xs.min():xs.max() + 1] if len(ys) else spr


class Layer:
    """A cairo drawing surface that becomes a sprite."""

    def __init__(self, w, h):
        self.w, self.h = int(w), int(h)
        self.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.w, self.h)
        self.c = cairo.Context(self.surf)

    def rgb(self, color, a=1.0):
        self.c.set_source_rgba(color[0] / 255, color[1] / 255, color[2] / 255, a)
        return self.c

    def rrect(self, x, y, w, h, r):
        c = self.c
        r = min(r, w / 2, h / 2)
        c.new_sub_path()
        c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
        c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
        c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
        c.close_path()

    def sprite(self):
        self.surf.flush()
        return np.ndarray((self.h, self.w, 4), np.uint8, buffer=self.surf.get_data()).copy()


def box(w, h, color, r=16, a=1.0):
    L = Layer(w, h)
    L.rgb(color, a)
    L.rrect(0, 0, w, h, r)
    L.c.fill()
    return L.sprite()


def _folder_path(L, s):
    c = L.c
    c.save()
    c.scale(s, s)
    c.new_path()
    c.move_to(0, 110)
    c.line_to(0, 40)
    c.arc(30, 40, 30, math.pi, 1.5 * math.pi)
    c.line_to(200, 10)
    c.line_to(250, 70)
    c.line_to(530, 70)
    c.arc(530, 100, 30, -math.pi / 2, 0)
    c.line_to(560, 380)
    c.arc(530, 380, 30, 0, math.pi / 2)
    c.line_to(30, 410)
    c.arc(30, 380, 30, math.pi / 2, math.pi)
    c.close_path()
    c.restore()


def mascot(width, t=0.0, mood="happy", look=0.0, color=AMBER):
    """'Filu', the channel's folder character. mood: happy, wow, think."""
    s = width / 560
    L = Layer(width, int(420 * s) + 2)
    _folder_path(L, s)
    L.rgb(color)
    L.c.fill()
    c = L.c
    c.save()
    c.scale(s, s)
    blink = 0.12 if (t % 3.4) < 0.13 else 1.0
    for ex in (190, 370):
        c.save()
        c.translate(ex, 215)
        c.scale(1, blink)
        L.rgb(CREAM)
        c.arc(0, 0, 50, 0, 2 * math.pi)
        c.fill()
        L.rgb(NAVY)
        c.arc(14 * look, 6 if mood != "think" else -10, 24, 0, 2 * math.pi)
        c.fill()
        c.restore()
    L.rgb(CREAM if tuple(color) == NAVY else NAVY)
    if mood == "wow":
        c.save()
        c.translate(280, 325)
        c.scale(1, 1.25)
        c.arc(0, 0, 24, 0, 2 * math.pi)
        c.restore()
        c.fill()
    else:
        c.set_line_width(13)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        if mood == "think":
            c.move_to(245, 325)
            c.line_to(315, 318)
        else:
            c.arc(280, 300, 42, 0.18 * math.pi, 0.82 * math.pi)
        c.stroke()
    c.restore()
    return L.sprite()


def background(w=W, h=H, color=NAVY):
    L = Layer(w, h)
    L.rgb(color)
    L.c.paint()
    L.rgb(CREAM, 0.055)
    for y in range(40, h, 64):
        for x in range(40, w, 64):
            L.c.new_sub_path()
            L.c.arc(x, y, 2.2, 0, 2 * math.pi)
    L.c.fill()
    return np.ascontiguousarray(L.sprite()[..., :3])


_RNG = np.random.default_rng(11)
_DUST = [(_RNG.uniform(0, W), _RNG.uniform(0, H + 80), _RNG.uniform(3, 8), _RNG.uniform(10, 26),
          _RNG.uniform(0, 6.28), _RNG.uniform(0.10, 0.30)) for _ in range(18)]


def ambient(f, T):
    """Slow floating amber dust so no frame is ever fully still."""
    for x0, y0, r, v, ph, a in _DUST:
        x = x0 + 24 * math.sin(T * 0.35 + ph)
        y = (y0 - T * v) % (H + 80) - 40
        col = tuple(int(NAVY[k] * (1 - a) + AMBER[k] * a) for k in (2, 1, 0))
        cv2.circle(f, (int(x), int(y)), int(r), col, -1, cv2.LINE_AA)


# ---------- scene types ----------
def s_title(sc, dur):
    kick = text(sc.get("kicker", "नई फ़ाइल"), 46, AMBER, "semi")
    title = text(sc["title"], 150 if len(sc["title"]) < 22 else 116, CREAM, "bold", max_w=1150, hl=sc.get("hl", ()))
    sub = text(sc.get("subtitle", ""), 54, CREAM, "med", max_w=1100) if sc.get("subtitle") else None
    bar = box(8, 320, AMBER, 4)

    def draw(f, t):
        p = back(prog(t, 0.05, 0.55))
        m = mascot(360, t, "happy", look=0.6)
        blit(f, m, 330, 540 + 8 * math.sin(t * 2.2), alpha=prog(t, 0.05, 0.2), scale=max(p, 0.01), anchor="c")
        blit(f, bar, 590, 540, alpha=prog(t, 0.3, 0.3), anchor="mc", crop_w=None)
        ty = 540 - (title.shape[0] + (sub.shape[0] if sub is not None else 0)) / 2
        blit(f, kick, 650, ty - 58 + 20 * (1 - ease(prog(t, 0.35, 0.4))), alpha=prog(t, 0.35, 0.3))
        blit(f, title, 650, ty, crop_w=title.shape[1] * ease(prog(t, 0.5, 0.8)))
        if sub is not None:
            blit(f, sub, 650, ty + title.shape[0] - 30, alpha=prog(t, 1.2, 0.4))
    return draw


def s_text(sc, dur):
    lines = sc["lines"]
    size = 128 if max(len(l) for l in lines) < 20 else 100
    sprs = [text(l, size, CREAM, "bold", max_w=1640, align="center", hl=sc.get("hl", ())) for l in lines]
    kick = text(sc["kicker"], 44, AMBER, "semi") if sc.get("kicker") else None
    total_h = sum(s.shape[0] - int(size * 0.5) for s in sprs)
    step = min(0.9, dur * 0.55 / max(len(sprs), 1))

    def draw(f, t):
        y = 540 - total_h / 2 - int(size * 0.25)
        if kick is not None:
            blit(f, kick, 960, y - 30, alpha=prog(t, 0.1, 0.3), anchor="bc")
        for i, s in enumerate(sprs):
            p = ease(prog(t, 0.2 + i * step, 0.45))
            blit(f, s, 960, y + 50 * (1 - p), alpha=p, anchor="tc")
            y += s.shape[0] - int(size * 0.5)
    return draw


def s_counter(sc, dur):
    label = text(sc.get("label", ""), 60, CREAM, "med", max_w=1100, align="center")
    note = text(sc["note"], 40, MUTED, "med", max_w=1100, align="center") if sc.get("note") else None
    v0, v1 = float(sc.get("from", 0)), float(sc["value"])
    color = RED if sc.get("tone") == "bad" else AMBER
    count_len = min(2.2, dur * 0.55)

    def draw(f, t):
        p = ease(prog(t, 0.3, count_len))
        val = v0 + (v1 - v0) * p
        s = f"{sc.get('prefix', '')}{fmt_in(val)}{sc.get('suffix', '')}"
        num = text(s, 260, color, "bold", align="center")
        pop = 1.0 + 0.06 * math.sin(clamp(prog(t, 0.3 + count_len, 0.35)) * math.pi)
        blit(f, num, 760, 470, alpha=prog(t, 0.15, 0.25), scale=pop, anchor="c")
        blit(f, label, 760, 640, alpha=prog(t, 0.5, 0.4), anchor="tc")
        if note is not None:
            blit(f, note, 760, 650 + label.shape[0] - 20, alpha=prog(t, 0.9, 0.4), anchor="tc")
        m = mascot(300, t, "wow" if p > 0.6 else "think", look=-0.8)
        blit(f, m, 1560, 560 + 8 * math.sin(t * 2.4), alpha=prog(t, 0.2, 0.3), anchor="c")
    return draw


def s_timeline(sc, dur):
    ev = sc["events"][:5]
    head = text(sc.get("heading", ""), 64, CREAM, "bold", max_w=1500, align="center") if sc.get("heading") else None
    x0, x1, y = 240, 1680, 560
    xs = [x0 + (x1 - x0) * (i + 0.5) / len(ev) for i in range(len(ev))]
    years = [text(e["year"], 76, AMBER, "bold", align="center") for e in ev]
    labels = [text(e["label"], 38, CREAM, "med", max_w=(x1 - x0) / len(ev) - 30, align="center") for e in ev]
    draw_len = dur * 0.6
    dot = box(44, 44, AMBER, 22)
    ring = box(64, 64, NAVY, 32)

    def draw(f, t):
        if head is not None:
            blit(f, head, 960, 190, alpha=prog(t, 0.1, 0.4), anchor="tc")
        p = prog(t, 0.3, draw_len)
        xe = int(x0 + (x1 - x0) * p)
        cv2.line(f, (x0, y), (x1, y), NAVY2[::-1], 8, cv2.LINE_AA)
        if xe > x0:
            cv2.line(f, (x0, y), (xe, y), AMBER[::-1], 8, cv2.LINE_AA)
        for i, x in enumerate(xs):
            hit = 0.3 + draw_len * (x - x0) / (x1 - x0)
            q = back(prog(t, hit, 0.35))
            if q <= 0:
                continue
            blit(f, ring, x, y, scale=max(q, 0.01), anchor="c")
            blit(f, dot, x, y, scale=max(q, 0.01), anchor="c")
            a = prog(t, hit, 0.3)
            blit(f, years[i], x, y - 60 - 20 * (1 - q), alpha=a, anchor="bc")
            blit(f, labels[i], x, y + 40, alpha=a, anchor="tc")
    return draw


def s_bars(sc, dur):
    items = sc["items"][:5]
    head = text(sc.get("heading", ""), 64, CREAM, "bold", max_w=1500) if sc.get("heading") else None
    vmax = max(float(i["value"]) for i in items) or 1
    labels = [text(i["label"], 44, CREAM, "semi", max_w=380, align="right") for i in items]
    row_h = min(120, 620 / len(items))
    top = 300 if head is not None else 230
    grow = dur * 0.5

    def draw(f, t):
        if head is not None:
            blit(f, head, 200, 150, alpha=prog(t, 0.1, 0.4))
        for i, it in enumerate(items):
            y = top + i * row_h + row_h / 2
            st = 0.3 + i * 0.18
            p = ease(prog(t, st, grow))
            blit(f, labels[i], 590, y, alpha=prog(t, st, 0.3), anchor="mr")
            full = 1000 * float(it["value"]) / vmax
            wd = int(full * p)
            if wd > 4:
                col = RED if it.get("tone") == "bad" else AMBER
                cv2.rectangle(f, (620, int(y - row_h * 0.27)), (620 + wd, int(y + row_h * 0.27)), col[::-1], -1, cv2.LINE_AA)
            val = text(f"{fmt_in(float(it['value']) * p)}{sc.get('unit', '')}", 50, CREAM, "bold")
            blit(f, val, 640 + wd, y, alpha=prog(t, st, 0.3), anchor="ml")
    return draw


def s_points(sc, dur):
    items = sc["items"][:4]
    head = text(sc.get("heading", ""), 76, AMBER, "bold", max_w=1500) if sc.get("heading") else None
    rows = [text(i, 58, CREAM, "semi", max_w=1250) for i in items]
    badges = []
    for n in range(len(items)):
        L = Layer(96, 96)
        L.rgb(AMBER)
        L.rrect(0, 0, 96, 96, 22)
        L.c.fill()
        b = L.sprite()
        blit(b, text(str(n + 1), 60, NAVY, "bold", align="center"), 48, 50, anchor="c")
        badges.append(b)
    step = min(1.1, dur * 0.6 / len(items))
    gap = 34
    total = sum(max(r.shape[0] - 40, 96) for r in rows) + gap * (len(rows) - 1)

    def draw(f, t):
        y = 560 - total / 2 + (60 if head is not None else 0)
        if head is not None:
            blit(f, head, 250, y - 150, alpha=prog(t, 0.1, 0.4))
        for i, r in enumerate(rows):
            p = ease(prog(t, 0.35 + i * step, 0.45))
            rh = max(r.shape[0] - 40, 96)
            dx = -70 * (1 - p)
            blit(f, badges[i], 290 + dx, y + rh / 2, alpha=p, anchor="c")
            blit(f, r, 370 + dx, y + rh / 2, alpha=p, anchor="ml")
            y += rh + gap
    return draw


def s_quote(sc, dur):
    mark = trim(text("“", 300, AMBER, "bold"))
    q = text(sc["quote"], 84, CREAM, "semi", max_w=1350, hl=sc.get("hl", ()), spacing=1.3)
    by = text("— " + sc["by"], 46, AMBER, "med") if sc.get("by") else None
    lh = int(84 * 1.3)
    n = max(1, round((q.shape[0] - 2 * int(84 * 0.4)) / lh))
    per = min(1.0, dur * 0.6 / n)
    pad = int(84 * 0.4)

    def draw(f, t):
        y0 = 570 - q.shape[0] / 2
        blit(f, mark, 300 + pad, y0 + pad - 24, alpha=prog(t, 0.05, 0.4), anchor="bl")
        for i in range(n):
            p = ease(prog(t, 0.3 + i * per, per * 0.9))
            a, b = pad + i * lh - (pad if i == 0 else 0), pad + (i + 1) * lh + (pad if i == n - 1 else 0)
            line = q[a:b]
            blit(f, line, 300, y0 + a, crop_w=line.shape[1] * p)
        if by is not None:
            blit(f, by, 300 + pad, y0 + q.shape[0] + 6, alpha=prog(t, 0.3 + n * per, 0.4))
    return draw


def s_photo(sc, dur):
    img = cv2.imread(str(sc.get("image", ""))) if sc.get("image") else None
    if img is None:
        return s_text({"lines": [sc.get("heading") or sc.get("caption", "")], "kicker": sc.get("kicker")}, dur)
    pw, ph = 1000, 640
    k = max(pw / img.shape[1], ph / img.shape[0]) * 1.12
    img = cv2.resize(img, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    frame_spr = box(pw + 36, ph + 36, CREAM, 10)
    head = text(sc.get("heading", ""), 70, AMBER, "bold", max_w=640) if sc.get("heading") else None
    cap = text(sc.get("caption", ""), 46, CREAM, "med", max_w=640) if sc.get("caption") else None
    credit = text("फ़ोटो: " + sc["credit"], 26, MUTED, "med", max_w=1000) if sc.get("credit") else None
    mx, my = img.shape[1] - pw, img.shape[0] - ph

    def draw(f, t):
        a = prog(t, 0.05, 0.4)
        e = ease(a)
        x, y = 130 - 60 * (1 - e), 200
        blit(f, frame_spr, x - 18, y - 18, alpha=a)
        u = t / max(dur, 0.01)
        ox, oy = int(mx * (0.15 + 0.7 * u)), int(my * 0.5)
        crop = img[oy:oy + ph, ox:ox + pw]
        if a >= 1:
            f[y:y + ph, int(x):int(x) + pw] = crop
        else:
            roi = f[y:y + ph, int(x):int(x) + pw]
            roi[:] = cv2.addWeighted(crop, a, roi, 1 - a, 0)
        if credit is not None:
            blit(f, credit, 120, y + ph + 20, alpha=a)
        ty = 320
        if head is not None:
            blit(f, head, 1200, ty, alpha=prog(t, 0.4, 0.4))
            ty += head.shape[0] - 20
        if cap is not None:
            blit(f, cap, 1200, ty, alpha=prog(t, 0.7, 0.4))
    return draw


def s_outro(sc, dur):
    head = text(sc.get("heading", "अगली फ़ाइल जल्द"), 110, CREAM, "bold", max_w=1000, hl=sc.get("hl", ()))
    sub = text(sc.get("subtitle", ""), 52, CREAM, "med", max_w=1000) if sc.get("subtitle") else None
    btn_t = text(sc.get("button", "सब्सक्राइब करें"), 56, NAVY, "bold")
    btn = box(btn_t.shape[1] + 70, 110, AMBER, 55)

    def draw(f, t):
        m = mascot(420, t, "happy", look=0.7)
        blit(f, m, 400, 540 + 10 * math.sin(t * 2.2), scale=max(back(prog(t, 0.05, 0.5)), 0.01), anchor="c")
        y = 300
        blit(f, head, 720, y, crop_w=head.shape[1] * ease(prog(t, 0.3, 0.7)))
        y += head.shape[0] - 30
        if sub is not None:
            blit(f, sub, 720, y, alpha=prog(t, 0.9, 0.4))
            y += sub.shape[0] - 10
        pulse = 1 + 0.035 * math.sin(t * 5)
        a = prog(t, 1.2, 0.3)
        cx, cy = 720 + btn.shape[1] / 2 + 20, y + 90
        blit(f, btn, cx, cy, alpha=a, scale=pulse, anchor="c")
        blit(f, btn_t, cx, cy + 4, alpha=a, scale=pulse, anchor="c")
    return draw


# ---------- picture scenes: camera, punch-in, shake, flash ----------
def cover(img, w=W, h=H, zoom=1.0):
    k = max(w / img.shape[1], h / img.shape[0]) * zoom
    return cv2.resize(img, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA)


def beat_time(sc, dur):
    """Picture scenes cut to a tighter shot halfway through, so the screen changes every few seconds."""
    return None  # replaced by shot_times(): picture scenes now cut between several pictures


_SHADE = None


def shade():
    global _SHADE
    if _SHADE is None:
        y = np.linspace(0, 1, H)
        g = np.where(y < 0.10, 0.80 + y / 0.10 * 0.20, np.where(y < 0.66, 1.0, 1.0 - (y - 0.66) / 0.34 * 0.55))
        _SHADE = np.ascontiguousarray(np.broadcast_to((g * 255).astype(np.uint8)[:, None, None], (H, W, 3)))
    return _SHADE


def kick(t0, t, power=1.0):
    """Zoom punch, shake and flash for 0.32 s after t0. Returns (zoom, dx, dy, flash)."""
    p = (t - t0) / 0.32
    if p < 0 or p > 1:
        return 1.0, 0.0, 0.0, 0.0
    d = (1 - p) ** 2 * power
    return 1 + 0.05 * d, 0.0, 0.0, 0.3 * power * max(0.0, 1 - p * 3.2)


def word_sprites(line, size, hl=(), color=CREAM, hl_color=AMBER):
    f, out, x = font("bold", size), [], 0.0
    hls = {h.strip(" ,.?!।") for h in hl}
    for w in line.split(" "):
        c = hl_color if w.strip(" ,.?!।") in hls else color
        out.append((text(w, size, c, "bold", stroke=max(3, size // 14)), x))
        x += f.getlength(w + " ")
    return out


def s_image(sc, dur):
    img = cv2.imread(str(sc.get("image", ""))) if sc.get("image") else None
    lines = [l for l in (sc.get("lines") or []) if l][:2]
    if img is None:
        return s_text({"lines": lines or [" "], "hl": sc.get("hl", ()), "kicker": sc.get("tag")}, dur)
    art = cover(img, zoom=1.3)
    AH, AW = art.shape[:2]
    rng = np.random.default_rng(zlib.crc32(sc.get("narration", "x").encode()))
    z0, z1 = (1.03, 1.15) if rng.random() < 0.6 else (1.17, 1.05)
    side = 1 if rng.random() < 0.5 else -1
    c0, c1 = (AW / 2 - side * AW * 0.03, AH / 2), (AW / 2 + side * AW * 0.03, AH * 0.49)
    cb = (AW / 2 + side * AW * 0.08, AH * 0.46)
    bt = beat_time(sc, dur)
    twist = sc.get("kick") == "twist"
    size = 108 if max([len(l) for l in lines] + [0]) <= 18 else 86
    rows = [word_sprites(l, size, sc.get("hl", ()), hl_color=RED if twist else AMBER) for l in lines]
    pad, lh = int(size * 0.4), int(size * 1.2)
    tag = None
    if sc.get("tag"):
        tt = text(sc["tag"], 40, NAVY, "bold")
        tag = box(tt.shape[1] + 16, 68, AMBER, 12)
        blit(tag, tt, tag.shape[1] / 2, 36, anchor="c")
    y_top = 905 - lh * len(rows)

    def draw(f, t):
        if bt and t >= bt:
            v = (t - bt) / (dur - bt)
            z, cx, cy = 1.22 + 0.08 * v, cb[0], cb[1]
            k = kick(bt, t, 0.7)
        else:
            v = t / (bt or dur)
            z, cx, cy = z0 + (z1 - z0) * v, c0[0] + (c1[0] - c0[0]) * v, c0[1] + (c1[1] - c0[1]) * v
            k = kick(0.0, t, 1.5 if twist else 1.0)
        z *= k[0]
        ww, wh = 1.3 * W / z, 1.3 * H / z
        cx = clamp(cx + k[1], ww / 2, AW - ww / 2)
        cy = clamp(cy + k[2], wh / 2, AH - wh / 2)
        M = np.float32([[ww / W, 0, cx - ww / 2], [0, wh / H, cy - wh / 2]])
        f[:] = cv2.warpAffine(art, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                              borderMode=cv2.BORDER_REPLICATE)
        cv2.multiply(f, shade(), dst=f, scale=1 / 255)
        if tag is not None:
            a = ease(prog(t, 0.15, 0.3))
            blit(f, tag, 110 - 40 * (1 - a), y_top - 62, alpha=a)
        n = 0
        for r, row in enumerate(rows):
            for spr, xo in row:
                q = prog(t, 0.28 + n * 0.14, 0.2)
                n += 1
                if q <= 0:
                    continue
                blit(f, spr, 110 + xo - pad + spr.shape[1] / 2, y_top + r * lh + spr.shape[0] / 2,
                     alpha=min(1.0, q * 2), scale=max(0.01, back(q)), anchor="c")
        if k[3] > 0:
            tint = np.float32(RED[::-1] if twist else (255, 255, 255))
            f[:] = (f.astype(np.float32) * (1 - k[3]) + tint * k[3]).astype(np.uint8)
    return draw


def scene_pictures(sc):
    paths = sc.get("images") or ([sc["image"]] if sc.get("image") else [])
    return [str(p) for p in paths if p]


def shot_times(sc, dur):
    """Times inside a scene where the picture changes."""
    n = len(scene_pictures(sc)) if sc.get("type") == "image" else 0
    if n and dur / n >= 5.0:
        n *= 2
    return [dur * i / n for i in range(1, n)]


def _camera(art, seed, tight=False):
    """One slow camera move over a picture: push in, pull out or drift sideways. tight = a closer second shot."""
    AH, AW = art.shape[:2]
    mode = seed % 3
    z0, z1 = [(1.02, 1.09), (1.10, 1.03), (1.06, 1.08)][mode]
    side = 1 if (seed // 3) % 2 else -1
    pan = 0.018 if mode == 2 else 0.008  # slow: fast drifts make bridges, gates and grilles flicker
    c0 = (AW / 2 - side * AW * pan, AH * 0.47)
    c1 = (AW / 2 + side * AW * pan, AH * 0.46)
    if tight:
        z0, z1 = (1.20, 1.27) if mode != 1 else (1.27, 1.20)
        c0 = (AW / 2 + side * AW * 0.015, AH * 0.40)  # near the top edge, so a head is never cut off
        c1 = (AW / 2 + side * AW * 0.025, AH * 0.40)
    art2 = cv2.resize(art, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_CUBIC)

    def view(f, v, k):
        z = (z0 + (z1 - z0) * v) * k[0]
        ww, wh = 1.3 * W / z, 1.3 * H / z
        cx = clamp(c0[0] + (c1[0] - c0[0]) * v + k[1], ww / 2, AW - ww / 2)
        cy = clamp(c0[1] + (c1[1] - c0[1]) * v + k[2], wh / 2, AH - wh / 2)
        # sampled at double size and averaged down: fine lines stay steady while the camera moves
        M = np.float32([[0.75 * ww / W, 0, 1.5 * (cx - ww / 2)], [0, 0.75 * wh / H, 1.5 * (cy - wh / 2)]])
        big = cv2.warpAffine(art2, M, (2 * W, 2 * H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                             borderMode=cv2.BORDER_REPLICATE)
        f[:] = cv2.resize(big, (W, H), interpolation=cv2.INTER_AREA)
    return view


def corner_card(title, sub=None, tone=""):
    """Small label for the top-left corner: bold title, optional second line, coloured bar."""
    t = text(title, 46, CREAM, "bold")
    u = text(sub, 30, (215, 220, 228), "med") if sub else None
    w = max(t.shape[1], (u.shape[1] + 12) if u is not None else 0) + 30
    h = 92 + (42 if u is not None else 0)
    card = box(w, h, (8, 14, 24), 10, 0.82)
    card[:, :8] = np.uint8((RED if tone == "bad" else AMBER)[::-1] + (255,))
    blit(card, t, 16, 0)
    if u is not None:
        blit(card, u, 22, 62)
    return card


def s_shots(sc, dur):
    """A scene told in pictures: a new picture every few seconds, each with its own camera move."""
    arts = [a for a in (cv2.imread(p) for p in scene_pictures(sc)) if a is not None]
    if not arts:
        lines = [l for l in (sc.get("lines") or []) if l][:2] or [" "]
        return s_text({"lines": lines, "hl": sc.get("hl", ())}, dur)
    arts = [cover(a, zoom=1.3) for a in arts]
    seed = zlib.crc32(sc.get("narration", "x").encode())
    views = []
    for i, a in enumerate(arts):  # each picture gives a wide shot, then a closer one when the scene is long enough
        views.append(_camera(a, seed + i))
        if dur / len(arts) >= 5.0:
            views.append(_camera(a, seed + i, tight=True))
    n = len(views)
    twist = sc.get("kick") == "twist"
    label, stat = sc.get("label"), sc.get("stat")
    card = corner_card(label.get("title", ""), label.get("sub")) if isinstance(label, dict) and label.get("title") else None
    if isinstance(stat, dict) and stat.get("value") is not None:
        v1 = float(str(stat["value"]).replace(",", ""))
        col = RED if stat.get("tone") == "bad" else AMBER
        fmt = lambda v: f"{stat.get('prefix', '')}{fmt_in(v)}{stat.get('suffix', '')}"
        final = text(fmt(v1), 96, col, "bold")
        sl = text(stat.get("label", ""), 32, (215, 220, 228), "semi") if stat.get("label") else None
        sw = max(final.shape[1], (sl.shape[1] + 12) if sl is not None else 0) + 30
        sbox = box(sw, 150 + (52 if sl is not None else 0), (8, 14, 24), 10, 0.82)
        sbox[:, :8] = np.uint8(col[::-1] + (255,))
    else:
        stat = None

    def draw(f, t):
        i = min(n - 1, int(t / dur * n))
        t0 = dur * i / n
        k = kick(t0, t, (1.4 if twist else 0.8) if i == 0 else 0.4)
        views[i](f, (t - t0) / (dur / n), k)
        cv2.multiply(f, shade(), dst=f, scale=1 / 255)
        if card is not None:
            a = ease(prog(t, 0.45, 0.35))
            blit(f, card, 70 - 60 * (1 - a), 120, alpha=a)
        if stat is not None:
            a = ease(prog(t, 0.6, 0.35))
            y = 120 + (card.shape[0] + 16 if card is not None else 0)
            blit(f, sbox, 70 - 60 * (1 - a), y, alpha=a)
            num = text(fmt(v1 * ease(prog(t, 0.8, min(1.8, dur * 0.4)))), 96, col, "bold")
            blit(f, num, 70 + 16 - 60 * (1 - a), y - 6, alpha=a)
            if sl is not None:
                blit(f, sl, 70 + 22 - 60 * (1 - a), y + 132, alpha=a)
        if i == 0 and k[3] > 0:
            tint = np.float32(RED[::-1] if twist else (255, 255, 255))
            fl = k[3] * (1.0 if twist else 0.6)
            f[:] = (f.astype(np.float32) * (1 - fl) + tint * fl).astype(np.uint8)
    return draw


def dark_base(sc):
    """A blurred, darkened copy of the scene's picture, used behind charts and lists."""
    pics = scene_pictures(sc)
    img = cv2.imread(pics[0]) if pics else None
    if img is None:
        return None
    b = cover(img)
    y, x = (b.shape[0] - H) // 2, (b.shape[1] - W) // 2
    b = cv2.GaussianBlur(cv2.resize(b[y:y + H, x:x + W], (W // 4, H // 4)), (0, 0), 6)
    b = cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR)
    return cv2.addWeighted(b, 0.30, np.full_like(b, NAVY[::-1]), 0.70, 0)


SCENES = {"image": s_shots, "title": s_title, "text": s_text, "counter": s_counter, "timeline": s_timeline, "bars": s_bars,
          "points": s_points, "quote": s_quote, "photo": s_photo, "outro": s_outro}


# ---------- captions, header, render ----------
def caption_chunks(narration, start, end, words_per=5):
    chunks = []
    for phrase in re.split(r"(?<=[।?!.,])\s+", narration.strip()):  # break at pauses first, then by length
        words = phrase.split()
        k = max(1, math.ceil(len(words) / words_per))
        size = math.ceil(len(words) / k) if words else 1
        chunks += [" ".join(words[i:i + size]) for i in range(0, len(words), size)]
    total = sum(len(c) for c in chunks) or 1
    out, t = [], start
    for c in chunks:
        d = (end - start) * len(c) / total
        out.append((t, t + d, c))
        t += d
    return out


@lru_cache(maxsize=1024)
def _karaoke(txt, idx):
    """Caption line with the word being spoken in yellow."""
    size, f = 58, font("bold", 58)
    words = txt.split()
    pad = int(size * 0.4)
    total = int(sum(f.getlength(w + " ") for w in words)) + 2 * pad
    row = np.zeros((int(size * 1.2) + 2 * pad, total, 4), np.uint8)
    x = 0.0
    for j, w in enumerate(words):
        blit(row, text(w, size, (255, 214, 64) if j == idx else CREAM, "bold", stroke=6), x, 0)
        x += f.getlength(w + " ")
    return row


@lru_cache(maxsize=256)
def _caption_sprite(txt):
    t = text(txt, 42, CREAM, "med", align="center")
    b = box(t.shape[1] + 30, 78, (8, 14, 24), 14, 0.82)
    blit(b, t, b.shape[1] / 2, 41, anchor="c")
    return b


def render(storyboard, durations, out_path, captions=True, voice_lead=0.3, voice_ends=None, log=print):
    """Render all scenes to a silent H.264 file. durations: seconds per scene."""
    scenes = storyboard["scenes"]
    bg = background(W + 64, H + 64)
    brand = text("KISSA FILES", 30, AMBER, "bold")
    fileno = text(storyboard.get("file_no", ""), 30, MUTED, "semi") if storyboard.get("file_no") else None
    mini = mascot(54, 1.0)
    plate = box(brand.shape[1] + 86, 72, (8, 14, 24), 12, 0.6)  # keeps the logo readable on bright pictures
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
           "-pix_fmt", "yuv420p", str(out_path)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    total = sum(durations)
    cum, done = 0.0, 0
    for i, (sc, dur) in enumerate(zip(scenes, durations)):
        draw = SCENES[sc["type"]](sc, dur)
        base = dark_base(sc) if sc["type"] != "image" else None
        end_voice = voice_ends[i] if voice_ends else dur - 0.3
        caps = caption_chunks(sc.get("narration", ""), voice_lead, max(end_voice, voice_lead + 0.5)) if captions else []
        n = round((cum + dur) * FPS) - round(cum * FPS)
        for k in range(n):
            t = k / FPS
            T = cum + t
            ox, oy = int(T * 9) % 64, int(T * 5) % 64
            if base is not None:
                f = base.copy()
            else:
                f = bg[oy:oy + H, ox:ox + W].copy()
                ambient(f, T)
            draw(f, t)
            blit(f, plate, W - 44, 30, anchor="tr")
            blit(f, brand, W - 60, 40, alpha=0.9, anchor="tr")
            blit(f, mini, W - 70 - brand.shape[1] + 6, 48, alpha=0.9, anchor="tr")
            for (a, b, txt) in caps:
                if a <= t < b:
                    nw = len(txt.split())
                    blit(f, _karaoke(txt, min(nw - 1, int((t - a) / (b - a) * nw))), W / 2, 965, anchor="c")
                    break
            # amber curtain wipe across each cut
            gp = (cum + t) / total
            f[H - 5:, :int(W * gp)] = AMBER[::-1]
            proc.stdin.write(f.tobytes())
        cum += dur
        done += n
        log(f"  scene {i + 1}/{len(scenes)} [{sc['type']}] {dur:.1f}s")
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg failed while encoding video")
    return done


def still(scene, t=None, dur=6.0):
    """One frame of one scene, for previews and tests."""
    f = background()
    SCENES[scene["type"]](scene, dur)(f, dur * 0.85 if t is None else t)
    return f


def thumbnail(big_text, out_path, variant=0, hl=(), tag="पूरी कहानी", image=None):
    """1280x720 thumbnail. variant 0: navy, 1: amber, 2: red alert. With image: picture left, words right."""
    tw, th = 1280, 720
    img = cv2.imread(str(image)) if image else None
    if img is not None:
        b = cover(img, tw, th)
        y, x = (b.shape[0] - th) // 2, (b.shape[1] - tw) // 2
        f = np.ascontiguousarray(b[y:y + th, x:x + tw])
        g = np.clip(1.0 - (np.linspace(0, 1, tw) - 0.30) / 0.28, 0.14, 1.0)
        f[:] = (f * g[None, :, None] + np.float32(NAVY[::-1]) * (1 - g[None, :, None]) * 0.9).astype(np.uint8)
        hlc = (AMBER, (255, 221, 51), RED)[variant % 3]
        size = 138
        while True:
            t = text(big_text, size, CREAM, "bold", max_w=640, hl=hl, hl_color=hlc, spacing=1.12, stroke=size // 14)
            if (t.shape[0] <= 500 and t.shape[1] <= 670) or size <= 60:
                break
            size -= 8
        blit(f, t, 590, 330, anchor="ml")
        tt = text(tag, 40, NAVY, "bold")
        tb = box(tt.shape[1] + 20, 70, hlc, 12)
        blit(tb, tt, tb.shape[1] / 2, 37, anchor="c")
        blit(f, tb, 640, 600)
        blit(f, mascot(210, 1.0, "wow", look=0.9), 150, 590, anchor="c")
        cv2.imwrite(str(out_path), f)
        return out_path
    schemes = [(NAVY, CREAM, AMBER, AMBER), (AMBER, NAVY, (255, 255, 255), NAVY), (NAVY, CREAM, RED, RED)]
    bgc, fg, hlc, tagc = schemes[variant % 3]
    f = background(tw, th, bgc)
    m = mascot(430, 1.0, "wow" if variant != 1 else "think", look=0.9, color=AMBER if variant != 1 else NAVY)
    blit(f, m, 250, 400, anchor="c")
    size = 150
    while True:
        t = text(big_text, size, fg, "bold", max_w=760, hl=hl, hl_color=hlc, spacing=1.12)
        if (t.shape[0] <= 520 and t.shape[1] <= 790) or size <= 60:
            break
        size -= 8
    blit(f, t, 470, 350, anchor="ml")
    tt = text(tag, 40, bgc if variant != 1 else AMBER, "bold")
    tb = box(tt.shape[1] + 20, 70, tagc, 12)
    blit(tb, tt, tb.shape[1] / 2, 37, anchor="c")
    blit(f, tb, 500, 610)
    cv2.imwrite(str(out_path), f)
    return out_path
