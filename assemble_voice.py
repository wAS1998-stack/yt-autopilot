"""Joins recorded scene files into one voice track, times the scenes to it, and lines captions up with the real pauses.
Usage: assemble_voice.py <old job.json> <recordings folder> <new job.json> <voice.wav>"""
import json
import re
import subprocess
import sys

import numpy as np
import soundfile as sf

import engine as E
import spoken

SR, FPS = 48000, 30
LEAD, TAIL = .30, .55
EQ = ("highpass=f=75,equalizer=f=280:t=q:w=1.1:g=-2.5,equalizer=f=3000:t=q:w=1.0:g=3,equalizer=f=9000:t=q:w=.8:g=1.5,"
      "deesser=i=0.25,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120:knee=6")


def size(t):
    """How long a piece takes to say: "1985" is short to read but long to speak."""
    return len(spoken.say(t))


def even(narr, end):
    """Caption pieces at even speaking speed."""
    ch = [c[2] for c in E.caption_chunks(narr, 0, 1)]
    tot, t, out = sum(size(c) for c in ch), 0.0, []
    for c in ch:
        d = end * size(c) / tot
        out.append((t, t + d, c))
        t += d
    return out


def gaps(x):
    """Silent moments inside a recording: (start, end) in seconds."""
    h = SR // 100
    e = np.sqrt(np.mean(x[:len(x) // h * h].reshape(-1, h) ** 2, 1))
    q = e < .035 * np.percentile(e, 90)
    out, i = [], 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]:
                j += 1
            if j - i >= 7 and i > 5 and j < len(q) - 5:
                out.append((i / 100, j / 100))
            i = j
        else:
            i += 1
    return out


def align(narr, g, end):
    """Matches pauses in the text to pauses in the sound; returns a map from even-paced time to real time (0..end)."""
    ph = [p for p in re.split(r"(?<=[।?!.,])\s+", narr.strip()) if p]
    tot = sum(size(p) for p in ph)
    exp, c = [], 0
    for p in ph[:-1]:
        c += size(p)
        exp.append((c / tot * end, p[-1] in "।?!"))
    n, m = len(exp), len(g)
    INF = 1e9
    D = np.full((n + 1, m + 1), INF)
    D[0, :] = 0
    B = {}
    for i in range(1, n + 1):
        for j in range(0, m + 1):
            best = (D[i - 1, j] + .9, None)                       # no pause was made here
            for k in range(j):
                t = (g[k][0] + g[k][1]) / 2
                cst = D[i - 1, k] + min(2.5, abs(t - exp[i - 1][0])) - min(.5, g[k][1] - g[k][0]) * (1.2 if exp[i - 1][1] else .6)
                if cst < best[0]:
                    best = (cst, k)
            D[i, j], B[i, j] = best
    j, pts = int(np.argmin(D[n])), []
    for i in range(n, 0, -1):
        k = B[i, j]
        if k is not None:
            pts.append((exp[i - 1][0], g[k][1] - .04))
            j = k
    pts = [(0, 0)] + pts[::-1] + [(end, end)]
    return np.array([p[0] for p in pts]), np.array([p[1] for p in pts]), len(pts) - 2, n


def main(job_path, rec, new_job, out):
    job = json.load(open(job_path))
    sb = json.load(open(job["storyboard"]))
    take = job.get("takes", {})
    a, scenes, caps, parts, hit, want = 0, [], [], [], 0, 0
    for i, sc in enumerate(sb["scenes"]):
        x, sr = sf.read(f"{rec}/{i:02d}_{take.get(str(i), 0)}.flac", dtype="float32")
        assert sr == SR
        raw = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", EQ, "-f", "f32le", "-"],
                             input=x.tobytes(), capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).copy()
        on = np.nonzero(np.abs(x) > .012)[0]
        x = x[max(0, on[0] - 600):on[-1] + 3600]
        x[:300] *= np.linspace(0, 1, 300)
        x[-2400:] *= np.linspace(1, 0, 2400)
        x *= .15 / np.sqrt(np.mean(x[np.abs(x) > .02] ** 2))
        h = SR // 100                                         # between words the recording fades to true silence
        e = np.sqrt(np.mean(np.pad(x, (0, -len(x) % h)).reshape(-1, h) ** 2, 1))
        o = (e > .010).astype(np.float32)
        o = np.array([o[max(0, q - 9):q + 5].max() for q in range(len(o))])
        o = np.convolve(np.pad(o, 3, mode="edge"), np.ones(7) / 7, mode="valid")
        x = x * np.interp(np.arange(len(x)) / h, np.arange(len(o)) + .5, .02 + .98 * o).astype(np.float32)
        n = len(x) / SR
        frames = int(np.ceil((LEAD + n + TAIL) * FPS))
        y = np.zeros(int(frames / FPS * SR), np.float32)
        k = int(LEAD * SR)
        y[k:k + len(x)] = x[:len(y) - k]
        parts.append(y)
        xs, ys, h, w = align(sc["narration"], gaps(x), n)
        hit, want = hit + h, want + w
        caps.append([[round(LEAD + float(np.interp(p, xs, ys)), 3), round(LEAD + float(np.interp(q, xs, ys)), 3), t] for p, q, t in even(sc["narration"], n)])
        scenes.append([a, a + frames, job["scenes"][i][2]])
        a += frames
    voice = np.concatenate(parts)
    sf.write(out, voice, SR, subtype="FLOAT")
    job.update(scenes=scenes, frames=a, captions=caps)
    json.dump(job, open(new_job, "w"), ensure_ascii=False)
    print(f"{a} frames = {a / FPS / 60:.2f} min; {hit} of {want} pauses matched")


if __name__ == "__main__":
    main(*sys.argv[1:5])
