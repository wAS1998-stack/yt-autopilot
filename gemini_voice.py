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


TAGS = (("whisper", "[whispers] "), ("shout", "[shouting] "), ("scream", "[shouting] "), ("laugh", "[laughs] "), ("furious", "[angry] "), ("angry", "[angry] "), ("tears", "[sad] "), ("sad", "[sad] "),
        ("panic", "[scared] "), ("scared", "[scared] "), ("nervous", "[scared] "), ("excit", "[excited] "), ("joy", "[excited] "), ("triumph", "[excited] "), ("stern", "[serious] "), ("serious", "[serious] "))


def tag(style):
    """The one short tag that fits a longer description of how a line is said."""
    return next((t for w, t in TAGS if w in style), "")


def ask(model, voice, lines):
    if "2.5" in model or "3.1" in model:              # the older voices take one instruction in plain words; 3.1 also knows short tags
        lead = next((l["lead"] for l in lines if l.get("lead")), "")
        lines = [{"text": "Read these Hindi lines aloud as a professional story film voice, expressive and natural, with a pause of two seconds between lines. " + lead + "\n\n" + "\n\n".join((tag(l.get("style", "")) if "3.1" in model else "") + l["text"] for l in lines)}]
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


def words(rep, out):
    """Writes down what was really said, and when."""
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "faster-whisper"], check=True)
    import numpy as np
    from faster_whisper import WhisperModel
    m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
    for r in rep:
        pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(out / (r["name"] + ".flac")), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], check=True, capture_output=True).stdout
        seg, _ = m.transcribe(np.frombuffer(pcm, np.float32), language="hi", word_timestamps=True)
        r["words"] = [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in seg for w in s.words]
        print(r["name"], " ".join(w[2] for w in r["words"]), flush=True)


def packed(rep, out):
    """The same as words(), five times faster: several short lines share one listening window."""
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "faster-whisper"], check=True)
    import numpy as np
    from faster_whisper import WhisperModel
    m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
    SR, GAP = 16000, 1.0
    for r in rep:
        pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(out / (r["name"] + ".flac")), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], check=True, capture_output=True).stdout
        r["x"] = np.frombuffer(pcm, np.float32)
    q = []
    for r in rep + [None]:
        if r is None or (q and sum(len(z["x"]) / SR + GAP for z in q) + len(r["x"]) / SR > 28):
            at, parts, off = 0.0, [], []
            for z in q:
                off.append(at)
                parts += [z["x"], np.zeros(int(GAP * SR), np.float32)]
                at += len(z["x"]) / SR + int(GAP * SR) / SR
            seg, _ = m.transcribe(np.concatenate(parts), language="hi", word_timestamps=True, condition_on_previous_text=False)
            W = [w for s in seg for w in s.words]
            for z, o in zip(q, off):
                n = len(z.pop("x")) / SR
                z["words"] = [[round(max(0, w.start - o), 2), round(min(n, w.end - o), 2), w.word.strip()] for w in W if o - GAP / 2 <= (w.start + w.end) / 2 < o + n + GAP / 2]
                print(z["name"], " ".join(w[2] for w in z["words"]), flush=True)
            q = []
        if r is not None:
            q.append(r)


def main(job, out):
    if job.get("check"):                          # listens to lines that are already cut
        out = Path(out)
        out.mkdir(parents=True, exist_ok=True)
        rep = []
        many = "," in str(job["check"])             # several films at once: 18-machine-cut/05 becomes 18005
        for f in sorted((q for d in str(job["check"]).split(",") for q in Path(d.strip()).glob("*.flac")), key=str):
            name = f"{f.parent.name.split('-')[0]}{int(f.stem):03d}" if many else f.stem
            if job.get("only") and name not in job["only"]:
                continue
            (out / (name + ".flac")).write_bytes(f.read_bytes())
            rep.append({"name": name})
        (packed if job.get("pack") else words)(rep, out)
        json.dump(rep, open(out / "report.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return
    if not os.environ.get("GEMINI_API_KEY"):
        raise SystemExit("GEMINI_API_KEY is not saved in the repository secrets yet")
    out = Path(out)
    if job.get("live"):                           # single lines with the live models
        import live_voice
        rep = live_voice.record(job, out)
        if not rep:
            raise SystemExit("no line was recorded")
        words(rep, out)
        json.dump(rep, open(out / "report.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return
    out.mkdir(parents=True, exist_ok=True)
    if job.get("models"):
        r = requests.get(BASE[:-1] + "?pageSize=300", headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]}, timeout=60)
        print("voice models:", [m["name"] for m in r.json().get("models", []) if "tts" in m["name"] or "audio" in m["name"]], flush=True)
    rep, made = [], []
    if job.get("from_run"):                       # recordings already made: take them from that run, ask for nothing again
        subprocess.run(["gh", "run", "download", str(job["from_run"]), "-D", "/tmp/old", "-R", os.environ["GITHUB_REPOSITORY"]], check=True,
                       env={**os.environ, "GH_TOKEN": os.environ["GITHUB_TOKEN"]})
    for n, t in enumerate(job["takes"]):
        lines = [l for l in job["lines"] if l["who"] == t["who"] and (not t.get("ids") or l["id"] in t["ids"])]
        name = t.get("name") or f"{t['who']}_{t['voice']}"
        mime = "kept"
        if job.get("from_run"):
            old = next(Path("/tmp/old").rglob(name + ".flac"), None)
            if not old:
                continue
            (out / (name + ".flac")).write_bytes(old.read_bytes())
        else:
            data, mime = ask(t.get("model") or job["gemini"], t["voice"], lines)
            if n < len(job["takes"]) - 1:
                time.sleep(21)
            if not data:
                continue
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
    try:
        words(rep, out)
    except Exception as e:                        # a failed check must never lose the recordings
        print("check failed:", repr(e)[:600], flush=True)
    json.dump(rep, open(out / "report.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2])
