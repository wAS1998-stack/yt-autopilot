"""Records every scene again as separate clean files and reads each one back with speech-to-text.
Usage: record_voice.py <storyboard.json> <out folder> [first scenes with 3 takes]"""
import difflib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import requests
import soundfile as sf

import pipeline as P
import spoken


def read_back(path, mode="verbatim"):
    r = requests.post("https://api.sarvam.ai/speech-to-text", headers={"api-subscription-key": os.environ["SARVAM_API_KEY"]}, timeout=180,
                      files={"file": (path.name, open(path, "rb"), "audio/wav")}, data={"model": "saaras:v4", "mode": mode, "language_code": "hi-IN"})
    return r.json().get("transcript", "") if r.ok else f"ERROR {r.status_code} {r.text[:300]}"


def bare(t):
    return re.sub(r"[^\u0900-\u097Fa-zA-Z0-9]", "", t.replace("़", "").replace("ँ", "ं"))


sb = json.load(open(sys.argv[1], encoding="utf-8"))
if sb.get("gemini"):
    import gemini_voice
    gemini_voice.main(sb, sys.argv[2])
    raise SystemExit
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
many = int(sys.argv[3]) if len(sys.argv) > 3 else 0
cfg = P.load_config()
VOICE = dict(cfg["voice"])
rep = []


def check(x, name, want):
    w = out / f"{name}.wav"
    sf.write(w, x, P.SR, subtype="PCM_16")
    s16 = out / "tmp16.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(w), "-ac", "1", "-ar", "16000", str(s16)], check=True)
    got = read_back(s16)
    s16.unlink()
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(w), "-c:a", "flac", str(w.with_suffix(".flac"))], check=True)
    w.unlink()
    q = difflib.SequenceMatcher(None, bare(want), bare(got)).ratio()
    rep.append({"name": name, "sec": round(len(x) / P.SR, 2), "match": round(q, 3), "want": want, "got": got})
    print(name, rep[-1]["sec"], rep[-1]["match"], flush=True)


for i, sc in enumerate(sb["scenes"]):
    want = spoken.say(sc["narration"])
    cfg["voice"].update({**VOICE, **sc.get("voice", {})})
    for k, temp in enumerate((0.6, 0.45, 0.75) if i < many else (0.6,)):
        cfg["voice"]["sarvam_temperature"] = sc.get("voice", {}).get("sarvam_temperature", temp)
        for attempt in range(3):
            try:
                x = P._sarvam_say(want, cfg)
                break
            except Exception as e:
                print("retry", i, str(e)[:9000], flush=True)
        else:
            raise SystemExit("voice failed")
        check(x, f"{i:02d}_{k}", want)
json.dump(rep, open(out / "report.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
