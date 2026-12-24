"""Word start times from a listening model are right inside a phrase but can slip around a pause:
the word after a pause is often placed just before the silence instead of where the voice comes back.
snap(sound, starts) moves such a word to the moment the voice really returns. Breaths and clicks are not voice."""
import numpy as np

SR = 48000


def pauses(x, least=.20):
    """Silent stretches inside a recording, as (start, end) seconds. A breath, a sniff or a click does not end a silence."""
    h = SR // 200
    e = np.sqrt(np.mean(x[:len(x) // h * h].reshape(-1, h) ** 2, 1))
    top = np.percentile(e, 95)
    quiet = e < max(.006, .045 * top)
    q = np.concatenate([[True], quiet, [True]]).astype(int)
    a, b = np.nonzero(np.diff(q) == -1)[0], np.nonzero(np.diff(q) == 1)[0]          # islands of sound
    for i, j in zip(a, b):
        if j - i < 10 or e[i:j].max() < .22 * top:               # shorter than 50 ms, or never louder than 13 dB under the voice
            quiet[i:j] = True
    q = np.concatenate([[False], quiet, [False]]).astype(int)
    a, b = np.nonzero(np.diff(q) == 1)[0] / 200, np.nonzero(np.diff(q) == -1)[0] / 200
    n = len(x) / SR
    return [(s, t) for s, t in zip(a, b) if t - s >= least and t < n - .03]


def snap(x, starts, say=None):
    q = list(starts)
    for s, t in pauses(x):
        near = [i for i in range(len(q)) if t - .08 <= q[i] <= t + .10]
        if near:
            i = min(near, key=lambda i: abs(q[i] - t))
        else:
            before = [i for i in range(len(q)) if q[i] < t]
            if not before or q[before[-1]] < s - .25:            # that word has sound of its own before the pause: leave it
                if say is not None and before:
                    say.append((before[-1], round(q[before[-1]], 2), round(t, 2), "left"))
                continue
            i = before[-1]
            if say is not None:
                say.append((i, round(q[i], 2), round(t, 2), "moved"))
        q[i] = t
    for i in range(1, len(q)):
        q[i] = max(q[i], q[i - 1] + .02)
    return q
