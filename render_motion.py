"""Renders a finished storyboard as living pictures. Usage: render_motion.py <job.json> <first frame> <last frame> <out.mp4>
job: storyboard, direction (python file with D), pictures (folder with <scene>.<picture>.jpg), scenes [[first, last, views], ...], frames"""
import importlib.util
import json
import subprocess
import sys

import cv2
import numpy as np

import engine as E
import motion as M

W, H, FPS = 1920, 1080, 30
CHAP = 2.3                                                    # seconds a chapter card stays
T = 11                                                        # frames in a transition


def load(job):
    sp = importlib.util.spec_from_file_location("direction", job["direction"])
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m.D


def views(job, sb):
    out = []
    for s, (a, b, n) in enumerate(job["scenes"]):
        m = len(sb["scenes"][s]["images"])
        cut = job.get("cuts", {}).get(str(s))                 # [[second, picture], ...]: a picture for each spoken name
        if cut:
            at = [a + round(x[0] * FPS) for x in cut] + [b]
            out += [dict(s=s, p=x[1], sub=x[2] if len(x) > 2 else 0, i0=at[k], i1=at[k + 1], first=k == 0) for k, x in enumerate(cut)]
            continue
        for k in range(n):
            i0, i1 = int(np.ceil(a + (b - a) * k / n - 1e-6)), int(np.ceil(a + (b - a) * (k + 1) / n - 1e-6))
            out.append(dict(s=s, p=k * m // n, sub=k - (k * m // n) * n // m, i0=i0, i1=i1, first=k == 0))
    return out


def style(V, n):
    """How shot n arrives."""
    v = V[n]
    if n == 0 or v.get("hard"):
        return "cut"
    if v["first"]:
        return "zoom" if v["twist"] else ("leak", "whip")[v["s"] % 2]
    if v["sub"] == 0:
        return ("depth", "whip", "zoom")[(v["s"] + v["p"]) % 3]
    return "cut"                                             # second look at the same picture: a clean punch-in


def main(job_path, i0, i1, out, stills=None):
    job = json.load(open(job_path))
    sb = json.load(open(job["storyboard"]))
    D, V, N = load(job), views(job, sb), job["frames"]
    wide_only = set(job.get("wide_only", []))
    if job.get("talk"):
        env = np.load(job["talk"])
        M.TALK = lambda t: env[min(len(env) - 1, max(0, int(round(t * FPS))))]
    for v in V:
        v["twist"] = sb["scenes"][v["s"]].get("kick") == "twist"
        v["hard"] = f"{v['s']}.{v['p']}" in job.get("hard", [])
    cache, deps = {}, {}

    def shot(n):
        if n not in cache:
            v = V[n]
            key = f"{v['s']}.{v['p']}"
            mv, foc, wp, fx, _, _ = D[key]
            mv = mv.split()
            img = cv2.imread(f"{job['pictures']}/{key}.jpg")
            if key not in deps:
                deps[key] = M.depth(img)
            if v["sub"] and key in job.get("close_y", {}):    # the close view may look at another height, so heads stay whole
                foc = (foc[0], job["close_y"][key])
            z = (1.0, 1.05 if key in wide_only else 1.2)[min(1, v["sub"])]
            z *= job.get("zoom", {}).get(key, 1.0)
            cache[n] = M.Shot(img, mv[min(v["sub"], len(mv) - 1)], foc, z, 1.0, wp, fx, seed=(n + job.get("seed_shift", 0)) % 17, dep=deps[key])
            for o in [o for o in cache if o < n - 1]:
                del cache[o]
        return cache[n]

    def pic(n, i):
        v = V[n]
        t0 = next(x["i0"] for x in V if x["s"] == v["s"] and x["p"] == v["p"])
        M.NOW = i / FPS
        return shot(n).frame((i - v["i0"]) / (v["i1"] - v["i0"]), (i - t0) / FPS)

    brand, mini = E.text("KISSA FILES", 30, E.AMBER, "bold"), E.mascot(54, 1.0)
    plate = E.box(brand.shape[1] + 86, 72, (8, 14, 24), 12, 0.6)
    vig = np.hypot(np.linspace(-1, 1, W)[None], np.linspace(-1, 1, H)[:, None])
    vig = cv2.merge([np.uint8(255 * (1 - .30 * np.clip(vig - .75, 0, 1)))] * 3)
    ui = {}

    def overlay(f, n, i):
        v = V[n]
        s = v["s"]
        a, b, _ = job["scenes"][s]
        sc, dur, t = sb["scenes"][s], (b - a) / FPS, (i - a) / FPS
        if ui.get("s") != s:
            ui.clear()
            lab, st = sc["label"], sc.get("stat")
            ui.update(s=s, card=E.corner_card(lab["title"], lab.get("sub")), caps=job["captions"][s] if "captions" in job else E.caption_chunks(sc["narration"], 0.3, dur - 0.4))
            if sc.get("chapter"):
                num = sum(1 for x in sb["scenes"][:s + 1] if x.get("chapter"))
                size = 118
                while E.text(sc["chapter"], size, E.CREAM, "bold").shape[1] > 1560:
                    size -= 6
                ui["chap"] = (E.text(f"CHAPTER {num}", 44, E.AMBER, "bold"), E.text(sc["chapter"], size, E.CREAM, "bold"))
            elif v["twist"] or "slam" in sc:
                size = 190
                lab = sc.get("slam", lab)
                while E.text(lab["title"], size, E.CREAM, "bold", stroke=10).shape[1] > 1600:
                    size -= 10
                ui["slam"] = E.text(lab["title"], size, E.AMBER, "bold", stroke=12)
                ui["sub"] = E.text(lab.get("sub") or " ", 64, E.CREAM, "bold", stroke=7)
            if st:
                col = E.RED if st.get("tone") == "bad" else E.AMBER
                v1 = float(str(st["value"]).replace(",", ""))
                fmt = lambda x: f"{st.get('prefix', '')}{E.fmt_in(x)}{st.get('suffix', '')}"
                big = E.text(fmt(v1), 96, col, "bold")
                sl = E.text(st.get("label", ""), 32, (215, 220, 228), "semi")
                bx = E.box(max(big.shape[1], sl.shape[1] + 12) + 30, 202, (8, 14, 24), 10, 0.82)
                bx[:, :8] = np.uint8(col[::-1] + (255,))
                ui["stat"] = (bx, sl, fmt, v1, col)
        d0 = 0.0
        if "slam" in ui:                                     # the twist is announced across the whole screen first
            late = sc.get("slam", {}).get("at", 0)               # or exactly when the voice says it
            d0 = 0 if late else 1.25
            t -= late
            if 0 <= t < (1.5 if not late else 1.5):
                k = float(M.ss(0, .16, t)) * (1 - float(M.ss(1.2, 1.45, t)))
                f[:] = cv2.convertScaleAbs(f, alpha=1 - .5 * k)
                q = 1 + 1.4 * max(0, 1 - t / .17) ** 2 + .035 * t - .5 * float(M.ss(1.2, 1.45, t))
                sh = max(0, 1 - (t - .17) / .25) * 9 if t > .17 else 0
                E.blit(f, ui["slam"], W / 2 + sh * np.sin(t * 90), 455 + sh * np.cos(t * 77), alpha=k, scale=q, anchor="c")
                E.blit(f, ui["sub"], W / 2, 610, alpha=k * float(M.ss(.3, .5, t)), anchor="c")
            t += late
        if "chap" in ui:                                     # a new part of the story opens with its own card
            d0 = CHAP - .35
            if t < CHAP:
                k = float(M.ss(0, .22, t)) * (1 - float(M.ss(CHAP - .4, CHAP - .05, t)))
                sm = cv2.GaussianBlur(cv2.resize(f, (W // 8, H // 8), interpolation=cv2.INTER_AREA), (0, 0), 5)
                bg = cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR)
                bg = cv2.add(cv2.convertScaleAbs(bg, alpha=.26), (46, 26, 12, 0))
                f[:] = cv2.addWeighted(bg, k, f, 1 - k, 0)
                top, big = ui["chap"]
                z = 1 + .05 * t / CHAP + .5 * float(M.ss(CHAP - .4, CHAP - .05, t))
                rise = 60 * (1 - E.ease(E.prog(t, .12, .4)))
                E.blit(f, top, W / 2, 392 - rise * .4, alpha=k * float(M.ss(.1, .3, t)), scale=z, anchor="c")
                E.blit(f, big, W / 2, 500 + rise, alpha=k * float(M.ss(.15, .4, t)), scale=z, anchor="c")
                L = int(230 * E.ease(E.prog(t, .4, .5)) * z)
                if L > 4 and k > .5:
                    y = int(500 + 112 * z)
                    cv2.line(f, (W // 2 - L, y), (W // 2 + L, y), E.AMBER[::-1], 6, cv2.LINE_AA)
        a_ = E.ease(E.prog(t, d0 + sc.get("label_at", .2), .35))
        E.blit(f, ui["card"], 70 - 90 * (1 - a_), 120, alpha=a_)
        gone = 0.0
        if s in job.get("stat_first", []):                   # the number leaves when it would cover a face
            i2 = next(x["i0"] for x in V if x["s"] == s and x["p"] == 1)
            gone = float(M.ss(-10, 0, i - i2))
        if "stat_until" in sc:
            gone = float(M.ss(sc["stat_until"] - .3, sc["stat_until"], t))
        if "stat" in ui and gone < 1:
            bx, sl, fmt, v1, col = ui["stat"]
            d0 += sc.get("stat_at", 0)
            a_ = E.ease(E.prog(t, d0 + .5, .35)) * (1 - gone)
            y = 120 + ui["card"].shape[0] + 16
            E.blit(f, bx, 70 - 90 * (1 - a_), y, alpha=a_)
            p = E.ease(E.prog(t, d0 + .7, min(1.8, dur * .4)))
            num = E.text(fmt(v1 * p), 96, col, "bold")
            pop = 1 + .16 * max(0, 1 - abs(t - (d0 + .7 + min(1.8, dur * .4))) / .18)
            E.blit(f, num, 86 - 90 * (1 - a_) + num.shape[1] / 2, y - 6 + num.shape[0] / 2, alpha=a_, scale=pop, anchor="c")
            E.blit(f, sl, 92 - 90 * (1 - a_), y + 132, alpha=a_)
        for x, y, tx in ui["caps"]:
            if x <= t < y:
                w = len(tx.split())
                E.blit(f, E._karaoke(tx, min(w - 1, int((t - x) / (y - x) * w))), 960, 965, anchor="c",
                       scale=1 + .10 * max(0.0, 1 - (t - x) / .12))
                break
        E.blit(f, plate, W - 44, 30, anchor="tr")
        E.blit(f, brand, W - 60, 40, alpha=.9, anchor="tr")
        E.blit(f, mini, W - 70 - brand.shape[1] + 6, 48, alpha=.9, anchor="tr")
        f[H - 5:, :int(W * i / N)] = E.AMBER[::-1]

    pr = None
    if stills is None:
        pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                               "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                               "-video_track_timescale", "15360", out], stdin=subprocess.PIPE)
    n, res = 0, []
    for i in (range(i0, i1) if stills is None else stills):
        if stills is not None:
            n = 0
            cache.clear()
        while i >= V[n]["i1"]:
            n += 1
        f = None
        half = T // 2
        for m in (n, n + 1):                                 # inside a change between two shots?
            if 0 < m < len(V) and abs(i - V[m]["i0"] + .5) <= half + .5:
                st = style(V, m)
                if st != "cut":
                    u = (i - V[m]["i0"] + half + .5) / (T + .5)
                    A = pic(m - 1, i)
                    B = pic(m, i)
                    f = M.blend(A, B, min(1, max(0, u)), st, shot(m).dep)
                break
        if f is None:
            f = pic(n, i)
        f = np.ascontiguousarray(cv2.multiply(cv2.multiply(f, vig, scale=1 / 255), E.shade(), scale=1 / 255))
        overlay(f, n, i)
        if pr is None:
            res.append(f)
        else:
            pr.stdin.write(f.tobytes())
            if i % 1500 == 0:
                print(i, flush=True)
    if pr is None:
        return res
    pr.stdin.close()
    assert pr.wait() == 0
    print("DONE", i0, i1)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
