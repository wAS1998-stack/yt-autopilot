"""Cuts one long Gemini recording into its lines and shortens over-long pauses.
cut(file, [(line name, start, end, longest second)…], out)"""
import subprocess as sp
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 48000


def load(f):
    raw = sp.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-af", "aresample=resampler=soxr", "-f", "f32le", "-"], check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def tight(x, most):
    """Pauses longer than `most` lose their middle, joined by a short fade."""
    h = SR // 100
    e = np.sqrt(np.mean(x[:len(x) // h * h].reshape(-1, h) ** 2, 1))
    q = np.concatenate([[False], e < max(.008, .05 * np.percentile(e, 95)), [False]]).astype(int)
    a, b = np.nonzero(np.diff(q) == 1)[0], np.nonzero(np.diff(q) == -1)[0]
    f = SR // 50
    out, at = np.zeros(0, np.float32), 0
    for i, j in zip(a, b):
        if i == 0 or j >= len(e) - 1 or (j - i) / 100 <= most:
            continue
        p, r = int(i * h + most * SR / 2), int(j * h - most * SR / 2)
        s = x[at:p].copy(); s[-f:] *= np.linspace(1, 0, f)
        out = np.concatenate([out, s])
        at = r
        x[r:r + f] *= np.linspace(0, 1, f)
    return np.concatenate([out, x[at:]])


def cut(f, lines, out, most=.5):
    x = load(f)
    for name, a, b, room in lines:
        y = tight(x[int(max(0, a - .06) * SR):int((b + .12) * SR)].copy(), most)
        k = min(1.12, max(1, len(y) / SR / room)) if room else 1
        if k > 1.005:
            y = np.frombuffer(sp.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={k:.4f}", "-f", "f32le", "-"], input=y.astype(np.float32).tobytes(), check=True, capture_output=True).stdout, np.float32)
        sf.write(Path(out) / f"{name}.flac", y, SR)
        print(name, round(len(y) / SR, 2), "of", room, "speed", round(k, 3))
