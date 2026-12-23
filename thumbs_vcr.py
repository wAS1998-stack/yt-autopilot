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
# A: the victim cries, the killer stands right behind him
f = u8(pop(crop("T.0", 0, 0, 1190), 1.15, 1.12, 132))
E.blit(f, fit("VCR वाला", 560, 150, WHT, 15), 1256, -36, anchor="tr")
E.blit(f, fit("कहाँ", 520, 180, Y, 16), 1250, 52, anchor="tr"); E.blit(f, fit("गया?", 520, 190, Y, 16), 1250, 215, anchor="tr")
tag(f, "90,000 दुकानें ग़ायब!", 1256, 482, 54, (12, 12, 16), WHT); A = fin(f, "A")
# B: shock, with the words people already search for
c = crop("T.1", 0, 30, 1420).astype(np.float32); x = np.linspace(0, 1, W)[None, :, None]
f = u8(pop(c, 1.2, 1.12, 130) + np.clip((x - .5) / .4, 0, 1) * np.float32((14, 10, 95)))
E.blit(f, fit("VCR वाला", 560, 170, Y, 16), 1250, -40, anchor="tr"); E.blit(f, fit("कैसे बर्बाद", 540, 140, WHT, 15), 1250, 95, anchor="tr"); E.blit(f, fit("हुआ?", 540, 150, WHT, 15), 1250, 212, anchor="tr")
tag(f, "90,000 दुकानें ग़ायब!", 1256, 474, 58, R, WHT); B = fin(f, "B")
# C: four suspects
f = pop(crop("3.0", 0, 40, 1536).astype(np.float32), 1.2, 1.18, 134); yy = np.linspace(0, 1, H)[:, None, None]
f = u8(f * (1 - .85 * np.clip((yy - .62) / .25, 0, 1)))
E.blit(f, fit("असली गुनहगार कौन?", 1010, 190, Y, 18), 20, H - 16, anchor="bl"); tag(f, "VCR वाला ख़त्म!", 16, 12, 50, R, WHT, "tl"); C = fin(f, "C")
sm = np.zeros((H, W, 3), np.uint8)
for k, z in enumerate((A, B, C)):
    sm[80:80 + 174, 20 + k * 415:20 + k * 415 + 310] = cv2.resize(z, (310, 174), interpolation=cv2.INTER_AREA)
cv2.imwrite("/tmp/vcr/th.jpg", cv2.resize(np.vstack([np.hstack([A, B]), np.hstack([C, sm])]), None, fx=.75, fy=.75, interpolation=cv2.INTER_AREA))
