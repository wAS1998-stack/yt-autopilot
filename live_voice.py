"""Records single lines with Google's live voice models: the same speakers as the other voices, with a free allowance of their own.
One short session for every line, so that nothing from another line leaks in."""
import asyncio
import base64
import json
import os
import subprocess
from pathlib import Path

URL = "wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent"
RULE = ("You are a professional voice actor recording one line for a Hindi animated story film. Speak ONLY the Hindi words given by the user, exactly as written, once, word for word. "
        "Never add a word, never answer, never explain, never greet, never translate. The words in square brackets describe how to act the line; never say them. ")


async def one(model, voice, line):
    import websockets
    head = {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}
    try:
        ws = await websockets.connect(URL, additional_headers=head, max_size=None, open_timeout=30)
    except TypeError:
        ws = await websockets.connect(URL, extra_headers=head, max_size=None, open_timeout=30)
    pcm, said = b"", []
    async with ws:
        await ws.send(json.dumps({"setup": {"model": "models/" + model, "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}},
                                            "outputAudioTranscription": {}, "systemInstruction": {"parts": [{"text": RULE + line.get("lead", "")}]}}}))
        while "setupComplete" not in json.loads(await asyncio.wait_for(ws.recv(), 30)):
            pass
        text = f"[{line.get('style', 'natural')}]\n{line['text']}"
        await ws.send(json.dumps({"clientContent": {"turns": [{"role": "user", "parts": [{"text": text}]}], "turnComplete": True}}))
        asked = False
        while True:
            try:
                m = json.loads(await asyncio.wait_for(ws.recv(), 25 if pcm else 14))
            except asyncio.TimeoutError:
                if pcm or asked:
                    break
                asked = True                                  # the newest models take their words by another door
                await ws.send(json.dumps({"realtimeInput": {"text": text}}))
                continue
            c = m.get("serverContent", {})
            for p in c.get("modelTurn", {}).get("parts", []):
                if p.get("inlineData"):
                    pcm += base64.b64decode(p["inlineData"]["data"])
            if c.get("outputTranscription", {}).get("text"):
                said.append(c["outputTranscription"]["text"])
            if c.get("turnComplete") or len(pcm) > 48000 * 40:
                break
    return pcm, "".join(said)


def record(job, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run(["python", "-m", "pip", "install", "-q", "websockets"], check=True)
    import requests
    r = requests.get("https://generativelanguage.googleapis.com/v1beta/models?pageSize=400", headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]}, timeout=60)
    print("live models:", [m["name"] for m in r.json().get("models", []) if "bidiGenerateContent" in m.get("supportedGenerationMethods", [])], flush=True)
    rep = []
    for l in job["lines"]:
        for k, model in enumerate(job["live"]):
            for n in range(job.get("tries", 2)):
                name = f"{l['id']}_{k}{n}"
                try:
                    pcm, said = asyncio.run(one(model, l["voice"], l))
                except Exception as e:                        # never print the request itself
                    print(name, model, "failed:", type(e).__name__, str(e)[:200].replace(os.environ["GEMINI_API_KEY"], "***"), flush=True)
                    continue
                print(name, model, round(len(pcm) / 48000, 1), "s |", said[:200], flush=True)
                if len(pcm) < 24000:
                    continue
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", "-c:a", "flac", str(out / (name + ".flac"))], input=pcm, check=True)
                rep.append({"name": name, "lines": [l["id"]], "want": [l["text"]], "model": model, "said": said})
    return rep
