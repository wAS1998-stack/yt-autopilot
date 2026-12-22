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
