"""Kissa Files pipeline stages: research -> script -> fact check -> voice -> pictures -> render -> package -> upload.

Every outside service is a provider picked in config.yaml. The defaults need no API key at all.
Better services switch on by changing one word there and adding a key as a repository secret.
"""
import asyncio
import base64
import datetime
import hashlib
import shutil
import json
import os
import re
import subprocess
import time
import urllib.parse
import wave
import zlib
from pathlib import Path

import cv2
import numpy as np
import requests
import yaml

import engine as E

ROOT = Path(__file__).resolve().parent
SR = 48000
UA = {"User-Agent": "KissaFilesBot/1.0 (YouTube documentary pipeline)"}


def load_config():
    return yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8"))


def load_history():
    p = ROOT / "history.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"done": []}


def save_history(hist):
    (ROOT / "history.json").write_text(json.dumps(hist, ensure_ascii=False, indent=1), encoding="utf-8")


def today():
    return datetime.date.today().isoformat()


# ---------- script model providers ----------
def _llm_once(prompt, cfg):
    sc = cfg["script"]
    prov, model = sc["provider"], sc["model"]
    if prov == "github":  # free: GitHub Models through the workflow's own token, no key needed
        r = requests.post("https://models.github.ai/inference/chat/completions",
                          headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
                                   "Accept": "application/vnd.github+json"},
                          json={"model": model, "temperature": 0.8, "response_format": {"type": "json_object"},
                                "messages": [{"role": "user", "content": prompt}]}, timeout=600)
    elif prov == "gemini":  # free tier with GEMINI_API_KEY
        r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                          headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]},
                          json={"contents": [{"parts": [{"text": prompt}]}],
                                "generationConfig": {"temperature": 0.8, "responseMimeType": "application/json"}},
                          timeout=600)
    elif prov == "anthropic":  # paid
        r = requests.post("https://api.anthropic.com/v1/messages",
                          headers={"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"},
                          json={"model": model, "max_tokens": 8000,
                                "messages": [{"role": "user", "content": prompt + "\n\nReturn only JSON."}]}, timeout=600)
    elif prov == "openai":  # paid
        r = requests.post("https://api.openai.com/v1/chat/completions",
                          headers={"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]},
                          json={"model": model, "response_format": {"type": "json_object"},
                                "messages": [{"role": "user", "content": prompt}]}, timeout=600)
    else:
        raise ValueError(f"unknown script provider {prov}")
    if r.status_code == 429 or r.status_code >= 500:
        raise RuntimeError(f"busy ({r.status_code}): {r.text[:200]}")
    if r.status_code >= 400:
        raise SystemExit(f"script model refused the request ({r.status_code}): {r.text[:400]}")
    try:
        j = r.json()
    except ValueError:
        raise RuntimeError(f"non-JSON reply ({r.status_code}): {r.text[:300]!r}")
    if prov == "gemini":
        return j["candidates"][0]["content"]["parts"][0]["text"]
    if prov == "anthropic":
        return j["content"][0]["text"]
    return j["choices"][0]["message"]["content"]


def llm(prompt, cfg, log=print):
    """Returns parsed JSON from the configured model, retrying when the service is busy or the JSON is broken."""
    last = None
    for attempt in range(5):
        try:
            out = _llm_once(prompt, cfg) or ""
            out = re.sub(r"^```(?:json)?\s*|\s*```$", "", out.strip())
            if not out.startswith("{"):
                m = re.search(r"\{.*\}", out, re.S)
                if not m:
                    raise RuntimeError(f"reply was not JSON: {out[:300]!r}")
                out = m.group(0)
            time.sleep(float(cfg["script"].get("pause", 7)))  # stay under free rate limits
            return json.loads(out)
        except (RuntimeError, json.JSONDecodeError, requests.RequestException, KeyError) as e:
            last = e
            log(f"  script model retry {attempt + 1}: {str(e)[:400]}")
            time.sleep(20 * (attempt + 1))
    raise SystemExit(f"script model failed after 5 tries: {last}")


# ---------- research ----------
def wiki_extract(title, lang="en", limit=11000):
    r = requests.get(f"https://{lang}.wikipedia.org/w/api.php", headers=UA, timeout=60, params={
        "action": "query", "prop": "extracts", "explaintext": 1, "redirects": 1, "titles": title, "format": "json"})
    r.raise_for_status()
    pages = r.json().get("query", {}).get("pages", {})
    txt = next(iter(pages.values()), {}).get("extract", "") if pages else ""
    return re.sub(r"\n{2,}", "\n", txt)[:limit]


def pick_topic(hist, name=None):
    topics = yaml.safe_load((ROOT / "topics.yaml").read_text(encoding="utf-8"))
    done = {d["topic"] for d in hist["done"]}
    for t in topics:
        if (name and name.lower() in t["topic"].lower()) or (not name and t["topic"] not in done):
            return t
    raise SystemExit("No unused topic found in topics.yaml. Add more topics.")


def research(topic):
    parts, sources = [], []
    for lang, key in (("en", "wiki_en"), ("hi", "wiki_hi")):
        if topic.get(key):
            txt = wiki_extract(topic[key], lang)
            if txt:
                parts.append(f"[Wikipedia {lang}: {topic[key]}]\n{txt}")
                sources.append(f"https://{lang}.wikipedia.org/wiki/{topic[key].replace(' ', '_')}")
    if not parts:
        raise SystemExit(f"No source text found for {topic['topic']}; refusing to write from memory.")
    return "\n\n".join(parts), sources


# ---------- script ----------
LANG_MIXED = """Narration is HINGLISH, the way popular Indian YouTubers speak: Hindi sentences written in Devanagari, with everyday
English words (company, market, launch, brand, factory, sales, profit, CEO, government) kept in English in Latin letters.
Example: "लेकिन असली game तो तब शुरू हुआ, जब market में एक नई company की entry हुई।"
Write years and numbers as Hindi words in narration ("उन्नीस सौ अट्ठावन", "चौबीस लाख"). On-screen text uses digits."""
LANG_PURE = """Narration is simple spoken Hindi written fully in Devanagari. Write English names in Devanagari ("एंबेसडर")
and numbers as Hindi words ("उन्नीस सौ अट्ठावन"). On-screen text may use digits and Latin names."""

RULES = """HARD RULES
1. Use ONLY facts found in SOURCE. No invented numbers, dates, quotes or names. If SOURCE lacks a detail, leave it out.
2. {lang}
3. Tone: a gripping storyteller talking to one friend. Short punchy sentences. Rhetorical questions. No "namaskar dosto" intro.
4. No party politics, no religion, no abuse, no medical, financial or legal advice. Stay neutral about real people and companies."""

OUTLINE_PROMPT = """You are the head writer of "Kissa Files", a Hindi YouTube documentary channel with suspense storytelling.
Plan a {minutes}-minute video about: {topic}   (series: {series})

{rules}

Plan exactly {n} beats. A beat is one scene of about 14 seconds.
Story shape: cold-open hook with the most shocking fact and one open question (beats 1-2) -> stakes -> rise -> peak ->
the turning point -> fall -> a twist most people get wrong -> the answer to the opening question -> one-line lesson -> outro.
Every fourth beat must end on a question or a tease.

Return JSON:
{{"title": "Hinglish title", "title_options": [5 titles, each "<Hinglish hook> | <English keywords>", <= 70 chars],
  "thumbnail_text": "<= 4 words, Hinglish", "thumbnail_hl": ["one of those words"],
  "summary": "2 line Hinglish description", "tags": [12 tags],
  "hero": "English description of ONE invented everyday person through whose eyes the story is told (for example a taxi driver, a shopkeeper): age, face, hair, exact clothes and colours, so an artist can draw the same person every time. Not a real person.",
  "hero_name": "a short Hindi name with bhaiya / ji / didi",
  "beats": [{{"fact": "what this beat says, in English, with the exact fact from SOURCE",
             "chapter": "2-4 word Hinglish chapter name, only on the first beat of each of 5-7 chapters, else empty"}}]}}

SOURCE
{source}
"""

SCENES_PROMPT = """You are the head writer of "Kissa Files". Write the scenes for beats {a} to {b} of a video about: {topic}

{rules}
5. Each narration is 2-3 sentences, 28-42 words, and continues smoothly from the previous one.
6. Every scene is type "image" except a rare "timeline" or "bars" where a chart is truly the point.
7. Tell the story through the hero {hero_name}: what he saw, earned, lost. Introduce him as an example ("सोचिए, ...") so
   viewers know he is illustrative. All numbers, dates and company facts still come only from SOURCE.

SCENE TYPES. Every scene has "type", "narration" and "chapter" (copy from the beat, may be empty).
Picture prompts are English: one concrete picture of what the narration says: who, doing what, where, era, mood, camera angle.
No text or logos in pictures. Real, named people never appear; only the invented hero and unnamed ordinary people.
- image:    shots (exactly 3 English picture prompts, one per third of the narration, each a different place or angle;
            write {{hero}} where the hero appears, in about half of the shots),
            label (optional small corner label: {{"title": "<= 4 words", "sub": "<= 6 words"}}),
            stat (optional number card: {{"value": number, "prefix": "", "suffix": "", "label": "<= 5 words", "tone": "bad" or ""}}),
            kick ("twist" for a shocking reveal, else "normal")
- title:    kicker, title (<= 6 words), subtitle, hl            (only for the very first beat)
- counter:  value (number), prefix, suffix, label, note (source name), tone ("bad" for losses)
- timeline: heading, events (3-5 of {{"year": "...", "label": "<= 5 words"}})
- bars:     heading, unit, items (2-5 of {{"label": "...", "value": number, "tone": "bad" or ""}})
- points:   heading, items (2-4 short lines)
- quote:    quote (word for word from SOURCE, else a one-line takeaway), by, hl
- outro:    heading, subtitle, button                          (only for the very last beat)

PREVIOUS NARRATION (continue from here): {prev}

BEATS
{beats}

Return JSON: {{"scenes": [one scene per beat, in order]}}

SOURCE
{source}
"""

CHECK_PROMPT = """You are a strict fact checker. Compare each scene's narration and on-screen text with SOURCE.
A claim is supported only if SOURCE states it. Return JSON:
{{"fixes": [{{"index": <scene number from 0>, "action": "rewrite" or "drop", "reason": "...",
"scene": <the full corrected scene, same type and language style, when action is rewrite>}}]}}
List only scenes with an unsupported number, date, name, quote or cause. Return {{"fixes": []}} if all are supported.

SOURCE
{source}

SCENES
{scenes}
"""

REQUIRED = {"image": [], "title": ["title"], "text": ["lines"], "counter": ["value"], "timeline": ["events"],
            "bars": ["items"], "points": ["items"], "quote": ["quote"], "photo": [], "outro": []}


def clean_scenes(sb):
    """Repair or downgrade scenes the renderer cannot draw, so one bad scene never kills a run."""
    good = []
    for s in sb.get("scenes", []):
        if not isinstance(s, dict) or not s.get("narration"):
            continue
        t = s.get("type")
        ok = t in REQUIRED and all(s.get(k) not in (None, "", []) for k in REQUIRED[t])
        try:
            if t == "counter":
                s["value"] = float(str(s["value"]).replace(",", ""))
            if t == "bars":
                for it in s["items"]:
                    it["value"] = float(str(it["value"]).replace(",", ""))
            if t == "timeline":
                s["events"] = [{"year": str(e["year"]), "label": str(e["label"])} for e in s["events"]]
        except (ValueError, KeyError, TypeError):
            ok = False
        if isinstance(s.get("lines"), str):
            s["lines"] = [s["lines"]]
        if not ok:
            first = re.split(r"[।.?!]", s["narration"])[0].split()
            s = {"type": "image", "narration": s["narration"], "chapter": s.get("chapter"),
                 "image_prompt": s.get("image_prompt"), "lines": [" ".join(first[:4])]}
        good.append(s)
    sb["scenes"] = good
    return sb


def write_script(topic, source, cfg, minutes, log=print):
    mixed = cfg["voice"]["provider"] != "kokoro"  # the free offline voice cannot read English words
    rules = RULES.format(lang=LANG_MIXED if mixed else LANG_PURE)
    n = max(6, minutes * 4)
    sb = llm(OUTLINE_PROMPT.format(minutes=minutes, topic=topic["topic"], series=topic.get("series", ""),
                                   rules=rules, n=n, source=source), cfg, log)
    beats = sb.pop("beats", [])[:n + 4]
    log(f"  outline: {len(beats)} beats, title: {sb.get('title')}")
    scenes, prev, size = [], "(this is the start of the video)", 8
    for a in range(0, len(beats), size):
        chunk = beats[a:a + size]
        listing = "\n".join(f"{a + i + 1}. {b.get('fact', '')}  [chapter: {b.get('chapter', '')}]" for i, b in enumerate(chunk))
        res = llm(SCENES_PROMPT.format(a=a + 1, b=a + len(chunk), topic=topic["topic"], rules=rules, prev=prev,
                                       beats=listing, source=source, hero_name=sb.get("hero_name", "the hero")), cfg, log)
        part = clean_scenes({"scenes": res.get("scenes", [])})["scenes"]
        if cfg["script"].get("fact_check", True) and part:
            chk = llm(CHECK_PROMPT.format(source=source, scenes=json.dumps(part, ensure_ascii=False)), cfg, log)
            for fx in sorted(chk.get("fixes", []), key=lambda f: -int(f.get("index", -1))):
                i = int(fx.get("index", -1))
                if not 0 <= i < len(part):
                    continue
                log(f"  fact check: scene {a + i + 1} {fx.get('action')}: {str(fx.get('reason', ''))[:90]}")
                if fx.get("action") == "rewrite" and isinstance(fx.get("scene"), dict):
                    part[i] = fx["scene"]
                else:
                    del part[i]
            part = clean_scenes({"scenes": part})["scenes"]
        scenes += part
        if part:
            prev = part[-1]["narration"]
        log(f"  scenes written: {len(scenes)}")
    sb["scenes"] = scenes
    return sb


def quality_gate(sb, cfg, hist, minutes):
    """Returns a list of problems. Any problem stops the run before a weak video is made."""
    probs, sc = [], sb.get("scenes", [])
    words = sum(len(s["narration"].split()) for s in sc)
    need = minutes * 85
    if words < need:
        probs.append(f"script too short: {words} words, need {need}")
    types = [s["type"] for s in sc]
    if minutes >= 5 and len(set(types)) < 4:
        probs.append(f"only {len(set(types))} scene types used; needs 4 or more for variety")
    plain = [t for t in types if t != "image"]
    if any(plain[i] == plain[i + 1] == plain[i + 2] for i in range(len(plain) - 2)) and len(set(plain)) == 1:
        probs.append("every chart scene is the same type")
    if sb.get("title") in {d.get("title", "") for d in hist["done"]}:
        probs.append("title repeats an earlier video")
    if cfg["voice"]["provider"] == "kokoro":
        latin = sum(len(re.findall(r"[A-Za-z]{3,}", s["narration"])) for s in sc)
        if latin > 6:
            probs.append(f"{latin} English words in narration; the offline Hindi voice will misread them")
    return probs


# ---------- voice providers ----------
_kokoro = None


def _decode(path_or_bytes):
    """Any audio file -> mono float32 at the working sample rate."""
    args = ["ffmpeg", "-loglevel", "error", "-i", "pipe:0" if isinstance(path_or_bytes, bytes) else str(path_or_bytes),
            "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]
    raw = subprocess.run(args, input=path_or_bytes if isinstance(path_or_bytes, bytes) else None,
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def _to_sr(x, sr):
    """Raw mono float32 at `sr` -> working sample rate."""
    if int(sr) == SR:
        return np.asarray(x, np.float32)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ac", "1", "-ar", str(int(sr)), "-i", "pipe:0",
                          "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         input=np.asarray(x, np.float32).tobytes(), capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def _edge_say(text, cfg):
    import edge_tts
    v = cfg["voice"]

    async def go():
        buf = b""
        async for chunk in edge_tts.Communicate(text, v.get("edge_voice", "hi-IN-MadhurNeural"),
                                                rate=v.get("edge_rate", "+8%"), pitch=v.get("edge_pitch", "-2Hz")).stream():
            if chunk["type"] == "audio":
                buf += chunk["data"]
        return buf
    for attempt in range(4):
        try:
            data = asyncio.run(go())
            if len(data) > 2000:
                return _decode(data)
        except Exception as e:
            print(f"  edge voice retry {attempt + 1}: {str(e)[:100]}")
        time.sleep(4 * (attempt + 1))
    raise RuntimeError("edge voice gave no audio")


def _kokoro_say(text, cfg):
    global _kokoro
    if _kokoro is None:
        from kokoro_onnx import Kokoro
        m = ROOT / "models"
        subprocess.run(["bash", str(ROOT / "scripts/get_models.sh")], check=True, capture_output=True)
        _kokoro = Kokoro(str(m / "kokoro-v1.0.int8.onnx"), str(m / "voices-v1.0.bin"))
    gap, out = np.zeros(int(SR * 0.2), np.float32), []
    for sent in [s.strip() for s in re.split(r"(?<=[।?!.])\s+", text) if s.strip()]:
        samples, sr = _kokoro.create(sent, voice=cfg["voice"].get("kokoro_voice", "hm_omega"),
                                     speed=cfg["voice"].get("speed", 1.0), lang="hi")
        out += [_to_sr(samples, sr), gap]
    return np.concatenate(out[:-1]) if out else np.zeros(SR, np.float32)


def _eleven_say(text, cfg):
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{cfg['voice']['elevenlabs_voice_id']}",
                      params={"output_format": "pcm_24000"}, headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]},
                      json={"text": text, "model_id": cfg["voice"].get("elevenlabs_model", "eleven_multilingual_v2")},
                      timeout=300)
    r.raise_for_status()
    return _to_sr(np.frombuffer(r.content, dtype=np.int16).astype(np.float32) / 32768, 24000)


def _sarvam_say(text, cfg):
    v = cfg["voice"]
    out = []
    parts = re.findall(r".{1,1400}(?:[।?!.]|$)\s*", text, re.S) or [text]  # stay well under the per-request limit
    for part in [p.strip() for p in parts if p.strip()]:
        body = {"text": part, "target_language_code": "hi-IN", "model": v.get("sarvam_model", "bulbul:v3"),
                "speaker": v.get("sarvam_speaker", "shubh"), "pace": float(v.get("sarvam_pace", 1.0)),
                "speech_sample_rate": 48000, "enable_preprocessing": True}
        if v.get("sarvam_temperature") is not None:
            body["temperature"] = float(v["sarvam_temperature"])
        for extra in ("temperature", "enable_preprocessing", None):  # drop an option the chosen model refuses, then try again
            r = requests.post("https://api.sarvam.ai/text-to-speech", timeout=300,
                              headers={"api-subscription-key": os.environ["SARVAM_API_KEY"]}, json=body)
            if r.status_code != 400 or extra is None or extra not in body or extra not in r.text:
                break
            body.pop(extra)
        if r.status_code >= 400:
            raise RuntimeError(f"sarvam {r.status_code}: {r.text[:6000]}")
        audios = r.json().get("audios") or []
        if not audios:
            raise RuntimeError(f"sarvam returned no audio: {r.text[:200]}")
        out.append(_decode(base64.b64decode(audios[0])))
    return np.concatenate(out)


def voice_provider(cfg):
    """elevenlabs when its key and voice are set, else whatever config says; falls back to the offline voice."""
    prov = cfg["voice"]["provider"]
    if prov == "auto":
        if os.environ.get("SARVAM_API_KEY"):
            prov = "sarvam"
        elif os.environ.get("ELEVENLABS_API_KEY") and cfg["voice"].get("elevenlabs_voice_id"):
            prov = "elevenlabs"
        else:
            prov = "edge"
    return prov


def speak(narration, cfg):
    prov = voice_provider(cfg)
    if prov == "silent":
        return np.zeros(int(SR * max(2.0, len(narration) / 15)), np.float32)
    say = {"edge": _edge_say, "kokoro": _kokoro_say, "elevenlabs": _eleven_say, "sarvam": _sarvam_say}[prov]
    err = None
    for attempt in range(4):
        try:
            return say(narration, cfg)
        except Exception as e:
            err = e
            if prov == "edge":
                raise
            print(f"  {prov} voice retry {attempt + 1}: {str(e)[:300]}")
            time.sleep(8 * (attempt + 1))
    if not cfg["voice"].get("fallback", False):  # one video, one voice: stop here, before any picture is paid for
        raise RuntimeError(f"{prov} voice failed: {str(err)[:300]}")
    print(f"  {prov} voice failed; using the free Edge voice for this scene")
    return _edge_say(narration, cfg)


# ---------- picture providers ----------
def _img_cloudflare(prompt, seed):
    acct, tok = os.environ["CF_ACCOUNT_ID"], os.environ["CF_API_TOKEN"]
    r = requests.post(f"https://api.cloudflare.com/client/v4/accounts/{acct}/ai/run/@cf/black-forest-labs/flux-1-schnell",
                      headers={"Authorization": "Bearer " + tok}, json={"prompt": prompt, "steps": 4, "seed": seed},
                      timeout=180)
    r.raise_for_status()
    return base64.b64decode(r.json()["result"]["image"])


def _openai_image(prompt, cfg, quality, ref=None, **extra):
    """One picture from OpenAI. With ref (a PNG path), the hero in that picture is kept the same."""
    im = cfg["images"]
    auth = {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]}
    base = {"model": im.get("openai_model", "gpt-image-2.5-sunburst"), "prompt": prompt,
            "size": im.get("openai_size", "1536x1024"), "quality": quality, **extra}
    if ref:
        with open(ref, "rb") as fh:
            r = requests.post("https://api.openai.com/v1/images/edits", headers=auth, data=base,
                              files={"image": ("hero.png", fh, "image/png")}, timeout=600)
        if r.status_code >= 400:  # newer form of the same endpoint: JSON with image references
            b64 = base64.b64encode(Path(ref).read_bytes()).decode()
            r = requests.post("https://api.openai.com/v1/images/edits", headers=auth, timeout=600,
                              json={**base, "images": [{"image_url": "data:image/png;base64," + b64}]})
    else:
        r = requests.post("https://api.openai.com/v1/images/generations", headers=auth, json={**base, "n": 1}, timeout=600)
    if r.status_code >= 400:
        raise RuntimeError(f"openai {r.status_code}: {r.text[:300]}")
    j = r.json()
    if j.get("usage"):                                        # what this picture really cost
        print("  usage", json.dumps(j["usage"]), flush=True)
    d = j["data"][0]
    return base64.b64decode(d["b64_json"]) if d.get("b64_json") else requests.get(d["url"], timeout=300).content


def make_hero_sheet(sb, work, cfg, log=print):
    """Draws the hero once. Every later picture of him is made from this sheet so his face stays the same."""
    if image_provider(cfg) != "openai" or not sb.get("hero"):
        return None
    dest = work / "hero.png"
    own = ROOT / str(sb.get("hero_sheet") or "-")
    if own.is_file():  # an approved face drawn earlier
        shutil.copy(own, dest)
        return str(dest)
    kept = LIBRARY / f"hero_{_library_key(sb['hero'], cfg, 'hero', None)}.png"
    if kept.exists():  # the same hero keeps the same face in every video
        shutil.copy(kept, dest)
        log("  hero sheet taken from the library")
        return str(dest)
    try:
        data = _openai_image(f"{cfg['images']['style']}. Character reference sheet on a plain light background: "
                             f"{sb['hero']}. Show him twice, side by side: full body standing, and a close-up of his face.",
                             cfg, cfg["images"].get("key_quality", "medium"))
        dest.write_bytes(data)
        LIBRARY.mkdir(exist_ok=True)
        shutil.copy(dest, kept)
        log("  hero sheet made")
        return str(dest)
    except Exception as e:
        log(f"  hero sheet failed ({str(e)[:200]}); the hero will be described in words instead")
        return None


_last_poll = [0.0]


def _img_pollinations(prompt, seed):
    wait = 16 - (time.time() - _last_poll[0])  # the keyless tier allows about one picture every 15 seconds
    if wait > 0:
        time.sleep(wait)
    url = ("https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt[:900], safe="") +
           f"?width=1280&height=800&seed={seed}&nologo=true&model=flux")
    try:
        r = requests.get(url, headers=UA, timeout=180)
    finally:
        _last_poll[0] = time.time()
    r.raise_for_status()
    return r.content


def image_provider(cfg):
    prov = cfg["images"]["provider"]
    if prov == "auto":
        if os.environ.get("OPENAI_API_KEY"):
            prov = "openai"
        elif os.environ.get("CF_ACCOUNT_ID") and os.environ.get("CF_API_TOKEN"):
            prov = "cloudflare"
        else:
            prov = "pollinations"
    return prov


_no_credit = [False]


LIBRARY = ROOT / "library"


def _library_key(prompt, cfg, quality, ref, hero=""):
    im = cfg["images"]
    return hashlib.sha1("|".join([prompt, im["style"], im.get("openai_model", ""), quality, hero if ref else ""]).encode()).hexdigest()[:20]


def make_picture(prompt, dest, cfg, seed, quality="low", ref=None, hero=""):
    """Takes the picture from the library when the same one was drawn before; otherwise draws it and keeps a copy."""
    kept = LIBRARY / f"{_library_key(prompt, cfg, quality, ref, hero)}.jpg"
    if kept.exists():
        shutil.copy(kept, dest)
        _reused[0] += 1
        return True
    if not _draw_picture(prompt, dest, cfg, seed, quality, ref):
        return False
    LIBRARY.mkdir(exist_ok=True)
    shutil.copy(dest, kept)
    kept.with_suffix(".txt").write_text(prompt, encoding="utf-8")
    return True


_reused = [0]


def _draw_picture(prompt, dest, cfg, seed, quality="low", ref=None):
    prov = image_provider(cfg)
    if prov == "none" or _no_credit[0]:
        return False
    full = (f"{cfg['images']['style']}. {prompt} Composition: the main subject is near the centre, every head is fully "
            "visible with clear space above it. The top left corner holds only plain background, because a label is placed there. No national emblems, coats of arms or flags.")
    if ref:
        full += " The man is the same character as in the reference image: same face, hair, moustache and clothes."
    for attempt in range(3 if prov == "cloudflare" else 5):
        try:
            if prov == "openai":
                try:
                    data = _openai_image(full, cfg, quality, ref)
                except RuntimeError as e:
                    if not ref:
                        raise
                    print(f"  reference picture not accepted ({str(e)[:160]}); drawing from the description")
                    ref = None
                    data = _openai_image(full, cfg, quality)
            else:
                data = _img_cloudflare(full, seed) if prov == "cloudflare" else _img_pollinations(full, seed + attempt)
            img = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
            if img is None or min(img.shape[:2]) < 400:
                raise ValueError("not a usable picture")
            if prov == "pollinations" and img.shape[0] >= 780:
                img = img[:int(img.shape[0] * 0.9)]  # the bottom strip can carry the service's mark
            cv2.imwrite(str(dest), img, [cv2.IMWRITE_JPEG_QUALITY, 93])
            return True
        except Exception as e:
            msg = str(e)
            print(f"  picture retry {attempt + 1} ({prov}): {msg[:200 if prov == 'openai' else 60]}")
            if prov == "openai" and ("insufficient_quota" in msg or "billing" in msg):
                _no_credit[0] = True  # the account is out of credit: stop asking, finish with the pictures already made
                print("  the picture account has no credit left; no more pictures will be requested")
                return False
            if prov == "openai" and msg.startswith("openai 400"):
                return False  # the picture was refused as written; asking again gives the same answer
            time.sleep((10 if prov == "cloudflare" else 25) * (attempt + 1))
    return False


def add_pictures(sb, work, cfg, log=print):
    """One picture per scene. A scene whose picture fails falls back to a drawn scene, so the video still finishes."""
    ok = fail = 0
    hero = sb.get("hero", "")
    sheet = make_hero_sheet(sb, work, cfg, log)
    im = cfg["images"]
    cap = int(im.get("max_per_video", 130))
    for i, s in enumerate(sb["scenes"]):
        prompts = s.get("shots") or ([s["image_prompt"]] if s.get("image_prompt") else [])
        if s.get("images") or s.get("image") or not prompts:
            continue
        made = []
        for j, pr in enumerate(prompts[:4]):
            if ok >= cap:
                break
            has_hero = "{hero}" in str(pr)
            pr = str(pr).replace("{hero}", hero)
            dest = work / f"art_{i:02d}_{j}.jpg"
            key = j == 0 and (i == 0 or s.get("kick") == "twist" or i == len(sb["scenes"]) - 1)  # hook, twists, ending
            q = im.get("key_quality", "medium") if key else im.get("quality", "low")
            if make_picture(pr, dest, cfg, zlib.crc32(pr.encode()) % 100000, q, sheet if has_hero else None, hero):
                made.append(str(dest))
                ok += 1
            else:
                fail += 1
            if fail >= 6 and ok == 0:
                break
        s["images"] = made
        if fail >= 6 and ok == 0:
            log("  picture service is not answering; continuing without pictures")
            break
    # a scene whose pictures all failed borrows its neighbour's, so no scene is ever text only
    last = None
    for s in sb["scenes"]:
        if s.get("images"):
            last = s["images"]
        elif last and s.get("type") == "image":
            s["images"] = last[-1:]
    nxt = None
    for s in reversed(sb["scenes"]):
        if s.get("images"):
            nxt = s["images"]
        elif nxt and s.get("type") == "image":
            s["images"] = nxt[:1]
    thumbs = []
    for k, pr in enumerate((sb.get("thumbnail_shots") or [])[:3]):  # thumbnails get pictures drawn for them
        dest = work / f"art_thumb_{k}.jpg"
        has_hero = "{hero}" in str(pr)
        if make_picture(str(pr).replace("{hero}", hero), dest, cfg, 7 + k, im.get("key_quality", "medium"),
                        sheet if has_hero else None, hero):
            thumbs.append(str(dest))
    sb["thumbnail_images"] = thumbs
    log(f"  pictures: {ok} made, {fail} failed, {_reused[0]} reused from the library ({image_provider(cfg)}); thumbnail pictures: {len(thumbs)}")
    return ok


# ---------- audio ----------
def _whoosh():
    n = int(SR * 0.32)
    noise = np.random.default_rng(7).standard_normal(n).astype(np.float32)
    noise = np.convolve(noise, np.ones(24) / 24, mode="same")
    return noise * np.sin(np.linspace(0, np.pi, n)) ** 2 * 0.22


def _hit(power=1.0):
    n = int(SR * 0.6)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (48 + 60 * np.exp(-t * 30)) * t) * np.exp(-t * 7)
    click = np.random.default_rng(3).standard_normal(n) * np.exp(-t * 120) * 0.25
    return ((body + click) * 0.42 * power).astype(np.float32)


def _riser(seconds=1.4):
    n = int(SR * seconds)
    t = np.arange(n) / SR
    sweep = np.sin(2 * np.pi * (180 * t + 380 * t * t / seconds))
    noise = np.convolve(np.random.default_rng(5).standard_normal(n), np.ones(6) / 6, mode="same")
    return ((sweep * 0.5 + noise * 0.5) * (t / seconds) ** 2 * 0.16).astype(np.float32)


def _drone(n):
    t = np.arange(n) / SR
    out = np.zeros(n, np.float32)
    for f, lfo in ((55.0, 0.07), (82.4, 0.11), (110.0, 0.05), (164.8, 0.09)):
        out += (np.sin(2 * np.pi * f * t) * (0.6 + 0.4 * np.sin(2 * np.pi * lfo * t))).astype(np.float32)
    pulse = (np.sin(2 * np.pi * 41 * t) * np.exp(-((t % 1.6) * 9))).astype(np.float32) * 1.6  # slow heartbeat
    fade = np.minimum(1, np.minimum(t, t[-1] - t) / 2.0).astype(np.float32)
    return (out + pulse) * fade * 0.012


def _bed(n):
    """Soft music bed made here from plain notes (slow minor chords and a quiet plucked pattern), so nobody can claim it."""
    chords = [(38, 50, 57, 62, 65), (34, 46, 53, 58, 62), (31, 43, 50, 55, 58), (33, 45, 52, 57, 61)]  # Dm, Bb, Gm, A
    bar, xf = 6.0, 1.5
    L, X = int(SR * bar), int(SR * xf)
    loop = np.zeros(L * len(chords), np.float32)
    t = np.arange(L + X, dtype=np.float32) / SR
    env = np.ones(L + X, np.float32)
    ramp = (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, X))).astype(np.float32)
    env[:X], env[-X:] = ramp, ramp[::-1]
    hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)
    pt = np.arange(int(SR * 1.4), dtype=np.float32) / SR
    order = (2, 3, 4, 3, 2, 4, 3, 1)
    for c, notes in enumerate(chords):
        pad = np.zeros(L + X, np.float32)
        for k, m in enumerate(notes):
            f, w = hz(m), (0.22, 0.55, 0.6, 0.55, 0.5)[k]  # light bass, so it also carries on phone speakers
            pad += w * (np.sin(2 * np.pi * f * t) + 0.6 * np.sin(2 * np.pi * f * 1.004 * t + k)
                        + 0.3 * np.sin(4 * np.pi * f * t + 1.0) + 0.1 * np.sin(6 * np.pi * f * t))
        pad *= env * (0.85 + 0.15 * np.sin(2 * np.pi * 0.17 * t))
        seg = pad * 0.16
        for step, pick in enumerate(order):  # one soft plucked note every three quarters of a second
            f = hz(notes[pick] + 12)
            pl = (np.sin(2 * np.pi * f * pt) * np.exp(-pt * 4.5) + 0.3 * np.sin(4 * np.pi * f * pt) * np.exp(-pt * 8)) * 0.30
            for echo, g in ((0.0, 1.0), (0.375, 0.35), (0.75, 0.14)):
                a = int(SR * (step * 0.75 + echo))
                m2 = min(len(pl), len(seg) - a)
                if m2 > 0:
                    seg[a:a + m2] += pl[:m2] * g * env[a:a + m2]
        a = c * L
        idx = (a + np.arange(L + X)) % len(loop)  # the tail of each chord flows into the next, and the last into the first
        np.add.at(loop, idx, seg)
    loop /= max(1e-6, float(np.max(np.abs(loop))))
    out = np.tile(loop, n // len(loop) + 1)[:n].copy()
    fade = int(SR * 2.5)
    if n > 2 * fade:
        out[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
        out[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
    return out


def _add(audio, clip, at):
    a = int(max(0, at) * SR)
    n = min(len(clip), len(audio) - a)
    if n > 0:
        audio[a:a + n] += clip[:n]


_CLEAR_HZ = [63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000, 6300, 8000, 10000, 12500]
_CLEAR_DB = [-50.2, -40.3, -24.0, -16.7, -16.4, -19.6, -20.9, -18.1, -16.6, -19.3, -20.4, -26.6, -27.9, -25.9, -31.0, -31.5, -32.2, -31.6, -37.8, -49.0, -46.9, -48.7, -50.2, -55.2]  # tone of the clearest passage of the approved voice


def clear_voice(x, strength=0.8, limit=7.0):
    """Evens out the voice: passages that sound boomy or dull are moved towards the tone of a clear one, at equal loudness."""
    n, hop = 4096, 1024
    x = np.asarray(x, np.float32)
    pad = np.concatenate([np.zeros(n, np.float32), x, np.zeros(2 * n, np.float32)])
    win = np.sqrt(np.hanning(n + 1)[:n]).astype(np.float32)
    f = np.fft.rfftfreq(n, 1 / SR)
    starts = np.arange(0, len(pad) - n, hop)
    cent, want = np.array(_CLEAR_HZ, float), np.array(_CLEAR_DB)
    sel = [(f >= c / 1.13) & (f < c * 1.13) for c in cent]
    bands, power = np.zeros((len(starts), len(cent)), np.float64), np.zeros(len(starts))
    for i, a in enumerate(starts):
        p = np.abs(np.fft.rfft(pad[a:a + n] * win)) ** 2
        power[i] = p.sum()
        bands[i] = [p[s].mean() for s in sel]
    speech = power > 0.05 * np.percentile(power, 80)
    half, out = int(4.0 * SR / hop), np.zeros(len(pad), np.float32)
    cs = np.vstack([np.zeros(len(cent)), np.cumsum(bands * speech[:, None], 0)])
    cp = np.concatenate([[0], np.cumsum(power * speech)])
    for i, a in enumerate(starts):
        lo, hi = max(0, i - half), min(len(starts), i + half)
        tot = cp[hi] - cp[lo]
        spec = np.fft.rfft(pad[a:a + n] * win)
        if tot > 0:
            have = 10 * np.log10((cs[hi] - cs[lo]) / tot + 1e-12)
            g = np.clip((want - have) * strength, -limit, limit)
            g = np.convolve(np.pad(g, 1, mode="edge"), [0.25, 0.5, 0.25], mode="valid")
            gain = 10 ** (np.interp(np.log(np.maximum(f, 20)), np.log(cent), g) / 20)
            gain *= 1 / (1 + (70 / np.maximum(f, 1)) ** 4)  # rumble below the voice goes
            spec = spec * gain
        out[a:a + n] += np.fft.irfft(spec, n).astype(np.float32) * win * 0.5
    y = out[n:n + len(x)]
    r = lambda s: np.sqrt(np.mean(s ** 2) + 1e-12)
    return y * (r(x) / r(y))


def duck(bed, voice, depth_db=7.0):
    """Lowers the music while someone speaks and lets it rise again in the pauses."""
    hop = SR // 50
    k = len(voice) // hop + 1
    e = np.array([np.sqrt(np.mean(voice[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(voice) else 0 for i in range(k)])
    on = (e > 0.12 * np.percentile(e, 85)).astype(float)
    on = np.convolve(np.pad(on, 20, mode="edge"), np.ones(41) / 41, mode="valid")
    g = 10 ** (-depth_db * np.interp(np.arange(len(voice)) / hop, np.arange(k), np.minimum(1, on * 1.5)) / 20)
    return bed * g.astype(np.float32)


def build_audio(sb, cfg, log=print):
    """Speaks every scene. Returns (audio, scene durations, voice end time inside each scene, the same audio without music)."""
    lead, tail = 0.3, 0.4
    clips, durs, ends = [], [], []
    for i, s in enumerate(sb["scenes"]):
        v = speak(s["narration"], cfg)
        peak = float(np.max(np.abs(v))) if len(v) else 0
        if peak > 0:
            v = v * (0.9 / peak)
        dur = max(3.0, lead + len(v) / SR + tail)
        n = int(round(dur * SR))
        clip = np.zeros(n, np.float32)
        clip[int(lead * SR):int(lead * SR) + len(v)] = v[:n - int(lead * SR)]
        clips.append(clip)
        durs.append(n / SR)
        ends.append(lead + len(v) / SR)
        if (i + 1) % 5 == 0 or i == len(sb["scenes"]) - 1:
            log(f"  voice {i + 1}/{len(sb['scenes'])}")
    audio = np.concatenate(clips)
    if voice_provider(cfg) != "silent" and cfg["voice"].get("clarity", True):
        audio = clear_voice(audio)
    fx = cfg["audio"].get("effects", "light")  # none | light (soft whoosh on scene changes) | full (adds hits and risers)
    if fx in ("light", "full", True):
        pos = 0.0
        for i, (s, d) in enumerate(zip(sb["scenes"], durs)):
            twist = s.get("kick") == "twist"
            if i > 0:
                _add(audio, _whoosh() * (1.0 if fx != "light" else 0.5), pos - 0.16)
                if fx != "light":
                    _add(audio, _hit(1.0 if twist else 0.45), pos)
                    if twist:
                        _add(audio, _riser(), pos - 1.4)
            pos += d
    music = cfg["audio"].get("music", "none")
    plain = np.clip(audio, -1, 1).copy()
    if music == "bed":
        audio += duck(_bed(len(audio)) * float(cfg["audio"].get("bed_gain", 0.055)), audio)
    elif music == "drone":
        audio += _drone(len(audio))
    elif music and music != "none" and (ROOT / music).exists():
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-stream_loop", "-1", "-i", str(ROOT / music), "-t",
                              f"{len(audio) / SR:.2f}", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                             capture_output=True, check=True).stdout
        bed = np.frombuffer(raw, np.float32)[:len(audio)]
        audio[:len(bed)] += bed * float(cfg["audio"].get("music_gain", 0.08))
    return np.clip(audio, -1, 1), durs, ends, plain


def mux(video, audio, out):
    wav = Path(video).with_suffix(".wav")
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((audio * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-i", str(wav), "-c:v", "copy",
                    "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-movflags", "+faststart", "-shortest", str(out)], check=True)
    wav.unlink()


# ---------- package ----------
def package(sb, durs, sources, cfg, out_dir):
    """Writes thumbnails, description with chapters, titles and tags next to the video."""
    lines, t = [], 0.0
    for s, d in zip(sb["scenes"], durs):
        if s.get("chapter"):
            lines.append(f"{int(t // 60)}:{int(t % 60):02d} {s['chapter']}")
        t += d
    if lines and not lines[0].startswith("0:00"):
        lines.insert(0, "0:00 Intro")
    ch = cfg["channel"]
    desc = "\n".join([sb.get("summary", ""), "", *lines, "", f"{ch['name_hi']} | {ch['name_en']}", ch["tagline"], "",
                      "स्रोत / Sources:", *sources, "", ch["disclaimer"]])
    (out_dir / "description.txt").write_text(desc, encoding="utf-8")
    titles = sb.get("title_options") or [sb.get("title", "")]
    (out_dir / "titles.txt").write_text("\n".join(titles), encoding="utf-8")
    (out_dir / "tags.txt").write_text(", ".join(sb.get("tags", [])), encoding="utf-8")
    (out_dir / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1), encoding="utf-8")
    arts = [p for s in sb["scenes"] for p in E.scene_pictures(s)]
    picks = [arts[0], arts[len(arts) // 3], arts[len(arts) // 2]] if arts else [None] * 3
    own = [p for p in sb.get("thumbnail_images", []) if Path(p).exists()]
    picks = (own + picks)[:3]
    words = sb.get("thumbnail_texts") or [sb.get("thumbnail_text") or sb.get("title", "")]
    thumbs = [E.thumbnail(words[v % len(words)], out_dir / f"thumbnail_{v + 1}.png", v,
                          hl=sb.get("thumbnail_hl", ()), image=picks[v]) for v in range(3)]
    if sb.get("pinned_comment"):
        (out_dir / "pinned_comment.txt").write_text(sb["pinned_comment"], encoding="utf-8")
    credit = cfg["audio"].get("music_credit")
    if credit:
        desc += "\n\n" + credit
        (out_dir / "description.txt").write_text(desc, encoding="utf-8")
    return {"title": titles[0], "description": desc, "tags": sb.get("tags", []), "thumbnail": str(thumbs[0])}


# ---------- upload (off until the YouTube API audit passes) ----------
def upload(video, meta, cfg, log=print):
    tok = requests.post("https://oauth2.googleapis.com/token", timeout=60, data={
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"})
    tok.raise_for_status()
    auth = {"Authorization": "Bearer " + tok.json()["access_token"]}
    body = {"snippet": {"title": meta["title"][:100], "description": meta["description"][:4900],
                        "tags": meta["tags"][:30], "categoryId": "27", "defaultLanguage": "hi",
                        "defaultAudioLanguage": "hi"},
            "status": {"privacyStatus": cfg["upload"].get("privacy", "private"), "selfDeclaredMadeForKids": False,
                       "containsSyntheticMedia": True}}
    start = requests.post("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                          headers={**auth, "X-Upload-Content-Type": "video/mp4"}, json=body, timeout=60)
    start.raise_for_status()
    with open(video, "rb") as fh:
        up = requests.put(start.headers["Location"], headers={**auth, "Content-Type": "video/mp4"}, data=fh, timeout=3600)
    up.raise_for_status()
    vid = up.json()["id"]
    with open(meta["thumbnail"], "rb") as fh:
        requests.post(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}",
                      headers={**auth, "Content-Type": "image/png"}, data=fh, timeout=300)
    log(f"  uploaded: https://youtu.be/{vid} ({body['status']['privacyStatus']})")
    return vid
