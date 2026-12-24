"""Set the cover of a video that is already on YouTube.

  python scripts/set_thumbnail.py longform/uz-01-afandi-2026-yilda.json VIDEO_ID
"""
import json, sys
from pathlib import Path

import requests

from upload import access_token

meta_path = Path(sys.argv[1])
meta = json.loads(meta_path.read_text())
r = requests.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set", params={"videoId": sys.argv[2]},
                  headers={"Authorization": f"Bearer {access_token(meta['channel'])}", "Content-Type": "image/jpeg"},
                  data=(meta_path.parent / meta["thumbnail"]).read_bytes(), timeout=120)
if r.status_code != 200:
    sys.exit(f"::error::Thumbnail not set: {r.status_code} {' '.join(r.text.split())[:400]}")
print("Thumbnail set for", sys.argv[2])
