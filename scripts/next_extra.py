"""Print the next queued extra video (content/uz-extra/NNN-*.json) for a date, or nothing.

  python scripts/next_extra.py 2026-12-23

One per day, in file-name order. content/extra.log ("<date> <name>") records what went out.
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content"


def pick(date, root=ROOT):
    log = root / "extra.log"
    rows = [l.split() for l in log.read_text().splitlines() if l.strip()] if log.exists() else []
    if any(r[0] == date for r in rows):
        return None
    done = {r[1] for r in rows}
    for f in sorted((root / "uz-extra").glob("*.json")):
        meta = json.loads(f.read_text())
        if f.stem in done:
            continue
        # Strict order: a video that is not due yet holds back the ones after it.
        ready = meta.get("notBefore", "") <= date and (f.parent / meta["video"]).exists()
        return f if ready else None
    return None


if __name__ == "__main__":
    f = pick(sys.argv[1])
    if f:
        print(f.relative_to(ROOT.parent))
