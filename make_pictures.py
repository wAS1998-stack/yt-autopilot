"""Draws single pictures from storyboards/fixes/<name>.json: used to replace pictures in a finished video."""
import json
import sys
import zlib
from pathlib import Path

import pipeline as P

job = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
out = Path("output/pictures")
out.mkdir(parents=True, exist_ok=True)
cfg = P.load_config()
if job.get("raw"):                                       # puppet parts and backgrounds: the prompt is sent exactly as written
    only = [x for x in (sys.argv[2] if len(sys.argv) > 2 else "").split(",") if x]
    for key, j in job["pictures"].items():
        if only and key not in only:
            continue
        ref = j.get("ref")
        ref = None if not ref else str(out / ref) if (out / ref).exists() else ref
        extra = {k: j[k] for k in ("size", "background", "output_format") if k in j}
        if ref and not str(ref).endswith(".png"):               # the service wants a PNG
            import cv2
            pic = cv2.imread(str(ref))
            if job.get("ref_width"):                          # a smaller sample costs less
                pic = cv2.resize(pic, (job["ref_width"], round(pic.shape[0] * job["ref_width"] / pic.shape[1])), interpolation=cv2.INTER_AREA)
            cv2.imwrite(f"/tmp/ref_{key}.png", pic)
            ref = f"/tmp/ref_{key}.png"
        text = f"{j['prompt']} {job['style']}"
        for a in range(3):
            try:
                (out / f"{key}.png").write_bytes(P._openai_image(text, cfg, j.get("quality", "low"), ref, **extra))
                print(key, "ok", flush=True)
                break
            except Exception as e:
                print(key, "retry", str(e)[:300], flush=True)
                if "background" in str(e):               # see-through pictures refused: the parts stand on flat green instead
                    extra.pop("background", None)
                    text += " The whole background is one flat pure green colour (#00FF00)."
    sys.exit()
sheet = P.make_hero_sheet(job, out, cfg)
only = [x for x in (sys.argv[2] if len(sys.argv) > 2 else "").split(",") if x]
for key, pr in job["pictures"].items():
    if only and key not in only:
        continue
    has = "{hero}" in pr
    ok = P.make_picture(pr.replace("{hero}", job["hero"]), out / f"{key}.jpg", cfg, zlib.crc32(pr.encode()) % 100000, "low",
                        sheet if has else None, job["hero"])
    print(key, "ok" if ok else "FAILED", flush=True)
print("reused from the library:", P._reused[0])
