"""Make one Kissa Files video.

  python run.py                        full automatic run: next topic -> research -> script -> pictures -> video
  python run.py --minutes 2            a short pilot of the next topic (does not mark the topic as done)
  python run.py --topic "Kingfisher"   a specific topic from topics.yaml
  python run.py --demo                 channel trailer from samples/trailer.json
  python run.py --storyboard FILE      render a storyboard you wrote or edited by hand
Options: --voice edge|kokoro|elevenlabs|silent   --no-captions   --out DIR
"""
import argparse
import json
import re
import sys
import time
from pathlib import Path

import engine as E
import pipeline as P


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--storyboard")
    ap.add_argument("--topic")
    ap.add_argument("--minutes", type=int)
    ap.add_argument("--voice")
    ap.add_argument("--no-captions", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()

    cfg = P.load_config()
    if a.voice:
        cfg["voice"]["provider"] = a.voice
    minutes = a.minutes or cfg["video"]["minutes"]
    pilot = minutes < cfg["video"]["minutes"]
    hist = P.load_history()
    t0 = time.time()
    topic, sources = None, []

    queue = sorted((P.ROOT / "storyboards/queue").glob("*.json"))
    queued = None
    if not (a.demo or a.storyboard or a.topic) and queue:
        queued = queue[0]  # a hand-written, fact-checked script waits in the queue: use it before asking a model
        print(f"storyboard from queue: {queued.name}")
    if a.demo or a.storyboard or queued:
        path = queued or Path(a.storyboard or P.ROOT / "samples/trailer.json")
        sb = P.clean_scenes(json.loads(path.read_text(encoding="utf-8")))
        sources = sb.get("sources", [])
        slug = path.stem
    else:
        topic = P.pick_topic(hist, a.topic)
        print(f"topic: {topic['topic']} ({minutes} min)")
        source, sources = P.research(topic)
        print(f"research: {len(source)} characters of source text")
        sb = P.write_script(topic, source, cfg, minutes)
        probs = P.quality_gate(sb, cfg, hist, minutes)
        if probs:
            print("QUALITY GATE STOPPED THIS VIDEO:")
            for p in probs:
                print("  -", p)
            sys.exit(2)
        slug = re.sub(r"[^a-z0-9]+", "-", topic["topic"].lower()).strip("-")
        sb["file_no"] = f"FILE {len(hist['done']) + 1:02d}"

    out = Path(a.out or P.ROOT / "output" / f"{P.today()}-{slug}")
    out.mkdir(parents=True, exist_ok=True)
    print("voice:", P.voice_provider(cfg))  # the voice comes first: it is cheap, and if it fails nothing is spent on pictures
    audio, durs, ends, plain = P.build_audio(sb, cfg)
    print(f"voice done: {len(sb['scenes'])} scenes, {sum(durs):.0f} seconds")
    print("pictures:", P.image_provider(cfg))
    P.add_pictures(sb, out, cfg)

    print(f"render: {len(sb['scenes'])} scenes, {sum(durs):.0f} seconds")
    silent = out / "video_silent.mp4"
    E.render(sb, durs, silent, captions=cfg["video"].get("captions", True) and not a.no_captions, voice_ends=ends,
             log=lambda m: None)
    final = out / "video.mp4"
    P.mux(silent, audio, final)
    if cfg["audio"].get("music", "none") != "none":
        P.mux(silent, plain, out / "video_no_music.mp4")  # same video, voice only, in case the music is not wanted
    silent.unlink()
    meta = P.package(sb, durs, sources, cfg, out)
    for f in out.glob("art_*.jpg"):  # keep the package small
        f.unlink()
    print(f"done in {time.time() - t0:.0f}s -> {final}")

    if queued:
        queued.rename(P.ROOT / "storyboards/done" / queued.name)
    if topic and not pilot:
        if cfg["upload"].get("enabled"):
            P.upload(final, meta, cfg)
        hist["done"].append({"topic": topic["topic"], "title": sb.get("title", ""), "date": P.today()})
        P.save_history(hist)


if __name__ == "__main__":
    main()
