import sys
import cv2
import numpy as np
import engine as E
W, H = 1280, 720
Y, R, WHT = (255, 221, 51), (214, 26, 24), (255, 255, 255)
P, OUT = sys.argv[1], sys.argv[2]


def pop(a, s=1.2, c=1.1, b=126):
    h = cv2.cvtColor(np.uint8(np.clip(a, 0, 255)), cv2.COLOR_BGR2HSV).astype(np.float32)
    h[..., 1] = np.clip(h[..., 1] * s, 0, 255)
    a = cv2.cvtColor(np.uint8(h), cv2.COLOR_HSV2BGR).astype(np.float32)
    a = np.clip((a - 118) * c + b, 0, 255)
    return np.clip(a * 1.35 - cv2.GaussianBlur(a, (0, 0), 1.6) * .35, 0, 255)


def crop(name, x, y, w):
    i = cv2.imread(f"{P}/{name}.jpg"); h = int(w * H / W)
    c = i[y:y + h, x:x + w]
    return cv2.resize(c, (W, H), interpolation=cv2.INTER_LANCZOS4 if w < W else cv2.INTER_AREA)


def fit(t, wmax, size, col, st=None):
    while True:
        z = E.text(t, size, col, "bold", stroke=st or size // 9)
        if z.shape[1] <= wmax:
            return z
        size -= 4


def tag(f, t, x, y, size, bg, fg, anchor="tr"):
    z = E.text(t, size, fg, "bold"); b = E.box(z.shape[1] + 44, int(size * 1.6), bg, 12)
    E.blit(b, z, b.shape[1] / 2, b.shape[0] / 2 + 2, anchor="c"); E.blit(f, b, x, y, anchor=anchor)


def fin(f, n):
    cv2.imwrite(f"{OUT}/VCR wala thumbnail {n}.jpg", f, [1, 94]); return f


u8 = lambda f: np.ascontiguousarray(np.uint8(np.clip(f, 0, 255)))
# YouTube prints the running time over the bottom right corner and trims the sides in small previews:
# keep words inside 60 < x < 1190, and out of x > 1030, y > 575
def ink(s, w, col, st):                    # the word itself, no empty border, scaled to an exact width
    z = E.text(s, 300, col, "bold", stroke=st); al = z[..., 3]
    y = np.where(al.max(1) > 0)[0]; x = np.where(al.max(0) > 0)[0]
    z = z[y[0]:y[-1] + 1, x[0]:x[-1] + 1]
    return np.ascontiguousarray(cv2.resize(z, (w, int(z.shape[0] * w / z.shape[1])), interpolation=cv2.INTER_AREA))


def stack(f, cx, y, rows, strip):
    for s, w, col, st, gap in rows:
        z = ink(s, w, col, st); E.blit(f, z, cx, y, anchor="tc"); y += z.shape[0] + gap
    s, w, fg, bg = strip
    z = ink(s, w, fg, 0); b = E.box(w + 44, z.shape[0] + 26, bg, 14)
    E.blit(b, z, b.shape[1] / 2, b.shape[0] / 2, anchor="c"); E.blit(f, b, cx, y, anchor="tc"); print("words end at", y + b.shape[0])


# A: Raju cries, a shadow stands behind him
f = u8(pop(crop("T.0", 70, 0, 1190), 1.15, 1.12, 132))
stack(f, 968, 24, [("VCR वाला", 400, WHT, 24, 0), ("कहाँ", 335, Y, 20, -8), ("गया?", 370, Y, 20, 6)], ("90,000 दुकानें ग़ायब!", 380, (200, 16, 16), WHT)); A = fin(f, "A")
# B: shock, with the words people already search for
c = crop("T.1", 60, 30, 1420).astype(np.float32); x = np.linspace(0, 1, W)[None, :, None]
f = u8(pop(c, 1.2, 1.12, 130) + np.clip((x - .5) / .4, 0, 1) * np.float32((14, 10, 95)))
stack(f, 975, 24, [("VCR वाला", 410, Y, 24, 2), ("कैसे बर्बाद", 410, WHT, 24, 2), ("हुआ?", 340, WHT, 24, 8)], ("90,000 दुकानें ग़ायब!", 380, (200, 16, 16), WHT)); B = fin(f, "B")
# C: four suspects
f = pop(crop("3.0", 0, 40, 1536).astype(np.float32), 1.2, 1.18, 134); yy = np.linspace(0, 1, H)[:, None, None]
f = u8(f * (1 - .85 * np.clip((yy - .62) / .25, 0, 1)))
z = ink("असली गुनहगार कौन?", 900, Y, 26); E.blit(f, z, 70, H - 24, anchor="bl"); C = fin(f, "C")
sm = np.zeros((H, W, 3), np.uint8)
for k, z in enumerate((A, B, C)):
    sm[80:80 + 174, 20 + k * 415:20 + k * 415 + 310] = cv2.resize(z, (310, 174), interpolation=cv2.INTER_AREA)
cv2.imwrite("/tmp/vcr/th.jpg", cv2.resize(np.vstack([np.hstack([A, B]), np.hstack([C, sm])]), None, fx=.75, fy=.75, interpolation=cv2.INTER_AREA))

# D: the whole VCR is visible and the words fill half the picture, like the videos that win now
f = u8(pop(crop("T.0", 0, 60, 1536), 1.2, 1.14, 134))
stack(f, 905, 40, [("VCR वाला", 560, Y, 30, 4), ("कैसे खत्म", 520, WHT, 28, -4), ("हुआ?", 330, WHT, 28, 10)], ("90,000 दुकानें ग़ायब!", 500, WHT, (205, 16, 16))); D_ = fin(f, "D")
# E: he pours tea for the man who will finish him
i = cv2.imread(f"{P}/27.1.jpg")
f = pop(cv2.resize(i[90:90 + 864, 0:1536], (W, H), interpolation=cv2.INTER_AREA).astype(np.float32), 1.25, 1.15, 138); yy = np.linspace(0, 1, H)[:, None, None]
f = u8(f * (1 - .92 * np.clip((yy - .55) / .2, 0, 1)))
z = ink("VCR वाला", 430, Y, 28); E.blit(f, z, 66, 440, anchor="tl")
z2 = ink("कैसे खत्म हुआ?", 640, WHT, 28); E.blit(f, z2, 66, 440 + z.shape[0] - 6, anchor="tl")
E_ = fin(f, "E")
sm = np.zeros((230, W * 2, 3), np.uint8)
for k, z in enumerate((D_, E_)):
    sm[20:194, 40 + k * 400:350 + k * 400] = cv2.resize(z, (310, 174), interpolation=cv2.INTER_AREA); sm[60:154, 1000 + k * 250:1168 + k * 250] = cv2.resize(z, (168, 94), interpolation=cv2.INTER_AREA)
cv2.imwrite("/tmp/vcr/th2.jpg", cv2.resize(np.vstack([np.hstack([D_, E_]), sm]), None, fx=.7, fy=.7, interpolation=cv2.INTER_AREA))
