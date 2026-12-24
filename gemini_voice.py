"""Records a job with Google's Gemini voices: one request per voice, holding all of that voice's lines.
The free key allows very few requests a day, so nothing is asked twice without need."""
import base64
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import requests

BASE = "https://generativelanguage.googleapis.com/v1beta/models/"


def ask(model, voice, lines):
    parts = [{"text": l["text"], "speechMetadata": {"style": l["style"]}} if l.get("style") else {"text": l["text"]} for l in lines]
    body = {"contents": [{"role": "user", "parts": parts}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    for wait in (25, 45, 0):
        r = requests.post(BASE + model + ":generateContent", headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]}, json=body, timeout=400)
        if r.ok:
            for p in r.json()["candidates"][0].get("content", {}).get("parts", []):
                d = p.get("inlineData")
                if d:
                    return base64.b64decode(d["data"]), d.get("mimeType", "")
            print("no audio:", r.text[:600], flush=True)
            return None, ""
        print(voice, r.status_code, r.text[:900], flush=True)
        if r.status_code not in (429, 500, 503) or "PerDay" in r.text or not wait:
            return None, ""
        time.sleep(wait)


def main(job, out):
    if not os.environ.get("GEMINI_API_KEY"):
        raise SystemExit("GEMINI_API_KEY is not saved in the repository secrets yet")
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    rep, made = [], []
    for n, t in enumerate(job["takes"]):
        lines = [l for l in job["lines"] if l["who"] == t["who"] and (not t.get("ids") or l["id"] in t["ids"])]
        data, mime = ask(job["gemini"], t["voice"], lines)
        if n < len(job["takes"]) - 1:
            time.sleep(21)
        if not data:
            continue
        name = f"{t['who']}_{t['voice']}"
        raw = out / (name + ".bin")
        raw.write_bytes(data)
        fmt = [] if data[:4] == b"RIFF" else ["-f", "s16le", "-ar", "24000", "-ac", "1"]
        subprocess.run(["ffmpeg", "-y", "-v", "error", *fmt, "-i", str(raw), "-c:a", "flac", str(out / (name + ".flac"))], check=True)
        raw.unlink()
        made.append(name)
        rep.append({"name": name, "mime": mime, "lines": [l["id"] for l in lines], "want": [l["text"] for l in lines]})
        print("made", name, mime, flush=True)
    if not made:
        raise SystemExit("no voice was recorded")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "faster-whisper"], check=True)
    from faster_whisper import WhisperModel
    m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
    for r in rep:
        seg, _ = m.transcribe(str(out / (r["name"] + ".flac")), language="hi", word_timestamps=True)
        r["words"] = [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in seg for w in s.words]
        print(r["name"], " ".join(w[2] for w in r["words"]), flush=True)
    json.dump(rep, open(out / "report.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2])
