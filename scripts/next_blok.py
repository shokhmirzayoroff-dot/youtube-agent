"""Print the id of the next block story (blok/stories/NNN-*) of a channel for a date, or nothing.

  python scripts/next_blok.py uz 2026-12-29

One per channel and day, in name order. content/blok.log ("<date> <channel> <id>") records what went out."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def pick(channel, date, root=ROOT):
    log = root / "content/blok.log"
    rows = [r for r in (l.split() for l in log.read_text().splitlines()) if len(r) == 3 and r[1] == channel] if log.exists() else []
    if any(r[0] == date for r in rows):
        return None
    done = {r[2] for r in rows}
    for d in sorted((root / "blok/stories").iterdir()):
        s = d / "story.json"
        if s.exists() and (d / "plan.json").exists() and (d / "voice.mp3").exists() and d.name not in done and json.loads(s.read_text())["channel"] == channel:
            return d.name
    return None


if __name__ == "__main__":
    print(pick(sys.argv[1], sys.argv[2]) or "", end="")
