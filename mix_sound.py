"""Mixes voice, places, effects, transitions, hits and music in stereo. Usage: mix_sound.py <job.json> <voice.wav> <out.wav>"""
import json
import sys

import numpy as np
import soundfile as sf

import pipeline as P
import render_motion as R
import sound as S

SR = 48000
# sounds that hum or hoot like a voice are never used under the narrator
DROP = {"horn", "horn2", "shiphorn", "cello", "snore", "whistle", "crow", "digital-interference", "bass-rumble-medium", "bass-rumble-long",
        "gong_01", "gong_02", "shimmer-long-soft", "notification-failure-low", "notification-failure-fall", "rolling", "machine_start", "powerdown", "Slide", "brake", "alarm_01", "digital-power-down"}
NOISY = {"steam", "ac", "water_flowing", "pump_01", "weld", "carpass", "roller", "clothflap", "swish-soft", "writing-wipe", "foley-fabric-slide", "Chair Roll 1", "chain_01", "chain_02", "chain_03",
         "metal_falling_01", "metal_falling_02", "splash_02", "splash_05", "splash_08", "celebration-fireworks", "machine_03", "cloth1", "cloth2", "Ratchet Harsh 1", "Ratchet Harsh 2", "Ratchet Harsh 3"}
PLACE = {"babble": "street", "babble_low": "room", "crowd": "street", "eerie": "room", "wind": "leaves", "factory_off": "room", "band": "drums", "bandfar": "street", "dock": "river", "steps": "steps2", "office": "room"}


def main(job_path, voice_path, out):
    job = json.load(open(job_path))
    sb = json.load(open(job["storyboard"]))
    D, V = R.load(job), R.views(job, sb)
    for v in V:
        v["twist"] = sb["scenes"][v["s"]].get("kick") == "twist"
        v["hard"] = f"{v['s']}.{v['p']}" in job.get("hard", [])
    v0, sr = sf.read(voice_path, dtype="float32")
    assert sr == SR
    n = int(job["frames"] / 30 * SR)
    voice = np.pad(v0, (0, max(0, n - len(v0))))[:n].copy()
    a = np.abs(voice)
    act = voice[a > .02]
    voice *= .12 / np.sqrt(np.mean(act ** 2))
    amb, fx = np.zeros((n, 2), np.float32), np.zeros((n, 2), np.float32)
    places = S.Places(n, voice / .12 * .3)
    log = []

    def put(name, t, g, pan=0.0, dst=fx, seg=None):
        x = S.load(name) if seg is None else seg
        k = int(t * SR)
        if k < 0:
            x, k = x[-k:], 0
        m = min(len(x), n - k)
        if m <= 0:
            return
        r = np.sqrt(np.mean(x[:min(m, SR)] ** 2)) + 1e-4      # long steady sounds count louder than short clicks
        g = g * (.24 if t < 68 else .27) * min(1.6, (.16 / r) ** .55)
        l_, r_ = np.cos((pan + 1) * np.pi / 4) * 1.41, np.sin((pan + 1) * np.pi / 4) * 1.41
        dst[k:k + m, 0] += x[:m] * g * l_
        dst[k:k + m, 1] += x[:m] * g * r_
        log.append((round(t, 2), name))

    pics = []
    for v in V:
        if v["sub"] == 0:
            pics.append(dict(v))
        else:
            pics[-1]["i1"] = v["i1"]
    XF = int(.35 * SR)
    for p in pics:
        s, key = p["s"], f"{p['s']}.{p['p']}"
        _, _, _, _, place, spots = D[key]
        place = PLACE.get(place, place)
        bed = places.get(place)
        if not job.get("places", False):                     # no steady background: it is heard as noise under a voice
            bed = np.zeros(SR, np.float32)
        a0, a1 = max(0, int(p["i0"] / 30 * SR) - XF), min(n, int(p["i1"] / 30 * SR) + XF)
        for ch, off in ((0, 0), (1, int(2.37 * SR))):        # the right side hears another moment of the same place: wide, not doubled
            x = np.take(bed, np.arange(a0 + off, a1 + off), mode="wrap").copy()
            x *= .0125 / (np.sqrt(np.mean(x ** 2)) + 1e-5) * {"drums": 1.5, "leaves": .6, "rain": 1.2, "engine": 1.1, "room": .55, "factory_off": .7, "clock": .7, "office": .7, "babble_low": .8}.get(place, 1)
            x[:2 * XF] *= np.sin(np.linspace(0, np.pi / 2, 2 * XF)) ** 1
            x[-2 * XF:] *= np.cos(np.linspace(0, np.pi / 2, 2 * XF)) ** 1
            amb[a0:a1, ch] += x
        d = 0.0
        if p["first"] and sb["scenes"][s].get("chapter"):
            d = R.CHAP - .3
        L = (p["i1"] - p["i0"]) / 30
        for i, (t, name, g) in enumerate(spots):
            if name in DROP | NOISY or i >= job.get("spots", 2):              # the opening stays clean: at most two effects a picture
                continue
            if t + d < L - .25:
                put(name, p["i0"] / 30 + t + d, g, pan=(-.45, .4, -.15, .5, 0)[(i + s) % 5])
    for m, v in enumerate(V):
        t = v["i0"] / 30
        st = R.style(V, m)
        sc = sb["scenes"][v["s"]]
        if v["first"] and sc.get("chapter"):
            put("reverse-whoosh-medium-strong", t - .78, .8)
            put("cinematic-slam-big", t + .08, 1.05)
            put("whoosh-medium-medium", t + R.CHAP - .42, .8)
        elif v["first"] and v["twist"]:
            put("riser-2s-strong", t - 2.1, .55)
            put("cinematic-drum-big", t + .1, 1.2)
            put("whoosh-medium-medium", t + 1.2, .7)
        elif st == "whip":
            put("whoosh-medium-medium", t - .22, .45, -.2)
        elif st == "zoom":
            put("whoosh-medium-medium", t - .22, .5)
        elif st == "leak":
            put("whoosh-slow-medium", t - .45, .4)
        elif st == "depth":
            put("whoosh-medium-medium", t - .22, .4, .2)
        if v.get("hard"):
            put("cinematic-drum-big", t, .75)
        if v["first"] and "slam" in sc:
            put("cinematic-slam-big", t + sc["slam"]["at"], 1.1)
        if v["first"]:
            d0 = R.CHAP - .35 if sc.get("chapter") else 1.25 if v["twist"] else 0
            put("foley-card-slide", t + d0 + .2, .35, -.6)
            if sc.get("stat"):
                dur = (job["scenes"][v["s"]][1] - job["scenes"][v["s"]][0]) / 30
                e = min(1.8, dur * .4)
                d0 += sc.get("stat_at", 0)
                put("data-countup-medium", t + d0 + .7, .4, -.5)
                put("data-number-land", t + d0 + .7 + e, .9, -.4)
    # everything makes room for the voice
    bed = S.music(n) * .10
    mono = P.duck(np.ones(n, np.float32), voice, 4.0)
    amb *= mono[:, None]
    fx *= P.duck(np.ones(n, np.float32), voice, 2.5)[:, None]
    mus = P.duck(bed, voice, 7.0)
    mr = np.roll(mus, int(.013 * SR))
    if job.get("score"):                                     # music written to the story, played by real instruments
        import score
        sc_ = score.Score(n / SR)
        import importlib.util as iu
        sp = iu.spec_from_file_location("d", job["direction"])
        dm = iu.module_from_spec(sp)
        sp.loader.exec_module(dm)
        dm.SCORE(sc_, [x[0] / 30 for x in job["scenes"]], n / SR)
        q = sc_.done() * job["score"]
        amb += q * P.duck(np.ones(n, np.float32), voice, job.get("score_duck", 5.0))[:, None]
        mus, mr = mus * 0, mr * 0
    mix = np.stack([voice + mus * .9 + mr * .25, voice + mus * .25 + mr * .9], 1) + amb + fx
    k = int(.8 * SR)
    mix[-k:] *= np.linspace(1, 0, k)[:, None] ** .7
    db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    print("voice %.1f dB, places %.1f, effects %.1f, music %.1f; %d effects placed" % (db(act * .12 / np.sqrt(np.mean(act ** 2))), db(amb), db(fx), db(mus), len(log)))
    for nm, x in (("places", amb), ("effects", fx)):
        q = [db(x[i:i + SR]) - db(voice[i:i + SR]) for i in range(0, n - SR, SR) if db(voice[i:i + SR]) > -30]
        print(nm, "against the voice, second by second: middle %.1f, loudest %.1f dB at %ds" % (np.median(q), max(q), int(np.argmax(q))))
    sf.write(out, mix, SR, subtype="FLOAT")
    json.dump(log, open(out + ".json", "w"))


if __name__ == "__main__":
    main(*sys.argv[1:4])
