# Kissa Files video pipeline

Makes a finished Hinglish documentary video from a topic: research, script, fact check, pictures, voice, animation,
captions, thumbnails, titles and description. The defaults need no API key. Better services switch on by adding a secret.

## What one run produces

Each run saves a `video-N` package (Actions tab -> the run -> Artifacts) holding:

- `video.mp4` (1920x1080, 30 fps, captions burned in)
- `thumbnail_1.png` to `thumbnail_3.png` (1280x720)
- `titles.txt` (five options), `description.txt` (chapters, sources, disclaimer), `tags.txt`
- `storyboard.json` (the full script; edit it and re-render with `python run.py --storyboard FILE`)

## Run it

Actions tab -> "Make video" -> Run workflow. `minutes: 2` makes a quick pilot, `minutes: 9` a full video.
The schedule in `.github/workflows/make-video.yml` also runs it four mornings a week.

## Services: free by default, better with a key

| Stage | Default (no key) | Better option | Secrets to add |
|---|---|---|---|
| Script | GitHub Models through the workflow's own token | `script.provider: anthropic` or `gemini` | `ANTHROPIC_API_KEY` / `GEMINI_API_KEY` |
| Pictures | Pollinations (slow, keyless) | Cloudflare Workers AI FLUX (free account) | `CF_ACCOUNT_ID`, `CF_API_TOKEN` |
| Voice | Microsoft Edge Hindi voice | ElevenLabs: set `voice.elevenlabs_voice_id` in `config.yaml` | `ELEVENLABS_API_KEY` |
| Upload | off | `upload.enabled: true` after the YouTube API audit | `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` |

Pictures and voice pick the better service automatically once its secrets exist.

## Files

- `engine.py`: the animation engine (picture scenes with camera moves, punch-ins, shake and flash; counters, timelines,
  bar charts, lists, quotes; captions; thumbnails).
- `pipeline.py`: research (Wikipedia), script and fact check, quality gate, pictures, voice, sound effects, packaging, upload.
- `run.py`: runs the stages in order. `topics.yaml`: the topic queue. `history.json`: finished topics.

## Rules built in

- The script may use only facts found in the fetched source text; a second pass removes unsupported claims.
- Picture prompts never ask for a real person's face, a logo or text.
- Upload marks the video as containing synthetic media.
- No maps yet: a map of India must follow the official boundary and needs a checked map file first.

## Known limits

- Sources are Wikipedia only for now. Watch each video once before publishing.
- The rights to use Microsoft Edge voices in monetised videos are not stated anywhere. Move to ElevenLabs before monetising.
- The keyless picture service is slow and can fail; scenes without a picture fall back to drawn scenes.
