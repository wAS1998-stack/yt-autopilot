"""Voice audition: the same two lines read by several Sarvam voices, joined into one short video.
Each voice's number and name is on screen while it speaks, so the best one can be picked by ear."""
import sys
from pathlib import Path

import numpy as np

import engine as E
import pipeline as P

TEXT = ("सोचिए, Kolkata की सड़कों पर Bhola bhaiya की पीली taxi बरसों तक दौड़ती रही। "
        "लेकिन फिर ऐसा क्या हुआ, कि सड़कों का King, सड़कों से ही गायब हो गया?")
VOICES = [("bulbul:v4-flash", "anand_hi_documentary"), ("bulbul:v4-flash", "ratan_hi_documentary"),
          ("bulbul:v4-flash", "shubh_hi_stories_dramatic"), ("bulbul:v4-flash", "shubh_hi_stories_mixed"),
          ("bulbul:v4-flash", "ratan_hi_latenight"), ("bulbul:v4-flash", "ashok_hi_news"),
          ("bulbul:v4-flash", "zz_list_all")]  # the last one is not a voice: the refusal names the valid ones


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "output/voice-test")
    out.mkdir(parents=True, exist_ok=True)
    cfg = P.load_config()
    cfg["voice"]["sarvam_temperature"] = 0.75
    scenes, clips, durs = [], [], []
    for n, (model, speaker) in enumerate(VOICES, 1):
        cfg["voice"].update(sarvam_model=model, sarvam_speaker=speaker)
        try:
            v = P._sarvam_say(TEXT, cfg)
        except Exception as e:
            print(f"voice {n} {speaker} failed: {str(e)[:6000]}")
            continue
        v = v * (0.9 / max(1e-6, float(np.max(np.abs(v)))))
        clip = np.concatenate([np.zeros(int(P.SR * 0.5), np.float32), v, np.zeros(int(P.SR * 0.7), np.float32)])
        clips.append(clip)
        durs.append(len(clip) / P.SR)
        letter = "ABCDEFGH"[len(scenes)]
        scenes.append({"type": "text", "kicker": speaker.split("_", 2)[-1].replace("_", " "),
                       "lines": [f"Voice {letter}", speaker.split("_")[0]], "hl": [letter]})
        print(f"voice {letter} {speaker}: {len(v) / P.SR:.1f}s")
    if not clips:
        raise SystemExit("no voice worked")
    silent = out / "silent.mp4"
    E.render({"scenes": scenes}, durs, silent, captions=False, log=lambda m: None)
    P.mux(silent, np.concatenate(clips), out / "video.mp4")
    silent.unlink()
    (out / "titles.txt").write_text("Voice test\n", encoding="utf-8")
    for name in ("description.txt", "tags.txt", "storyboard.json"):
        (out / name).write_text("voice test\n", encoding="utf-8")
    E.thumbnail("Voice test", out / "thumbnail_1.png")


if __name__ == "__main__":
    main()
