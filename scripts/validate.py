"""Check video scripts before they are committed.

  python scripts/validate.py content/uz/2026-12-17.json [more files...]
  python scripts/validate.py --all

Exits non-zero with a list of problems if any script is invalid.
"""
import datetime, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAMES = set((ROOT / "engine" / "data" / "emoji-names.txt").read_text().split("\n"))
FEMALE = {"uz-UZ-MadinaNeural", "en-US-AnaNeural", "en-US-JennyNeural", "en-GB-SoniaNeural", "en-US-AriaNeural"}
VOICES = {"uz-UZ-MadinaNeural", "uz-UZ-SardorNeural", "en-US-AnaNeural", "en-US-JennyNeural",
          "en-US-GuyNeural", "en-GB-SoniaNeural", "en-US-AriaNeural", "en-US-AndrewNeural", "en-US-BrianNeural"}
WPS = {"uz": 2.3, "en": 2.6}  # rough speaking speed, words per second


def check(path):
    errs = []
    try:
        s = json.loads(Path(path).read_text())
    except Exception as e:
        return [f"not valid JSON: {e}"]
    ch = s.get("channel")
    if ch not in ("uz", "en"):
        errs.append("channel must be 'uz' or 'en'")
    if Path(path).parent.name != ch:
        errs.append(f"file is in content/{Path(path).parent.name}/ but channel is {ch}")
    try:
        datetime.date.fromisoformat(s.get("date", ""))
    except ValueError:
        errs.append("date must be YYYY-MM-DD")
    if Path(path).stem != s.get("date"):
        errs.append("file name must equal the date")
    for k in ("title", "description", "hook", "scenes"):
        if not s.get(k):
            errs.append(f"missing '{k}'")
    if len(s.get("title", "")) > 100:
        errs.append("title longer than 100 characters")
    if "#shorts" not in s.get("title", "").lower() + s.get("description", "").lower():
        errs.append("add #shorts to the title or description")
    if s.get("voice") and s["voice"] not in VOICES:
        errs.append(f"unknown voice {s['voice']}")
    used = {s.get("voice")} | {x.get("voice") for x in s.get("scenes", [])}
    if s.get("date", "") >= "2026-12-25" and used & FEMALE:
        errs.append("female voice, but the hosts (So'roqbek, Max) are boys: use Sardor, Brian or Andrew")
    if ch == "en":
        # Old child-directed scripts must keep the flag; new general-audience ones must not read like kids' videos.
        text = " ".join([s.get("title", ""), s.get("description", "")] + [x.get("say", "") for x in s.get("scenes", [])]).lower()
        childish = "hi buddies" in text or "kidslearning" in text or "forkids" in text or s.get("voice") == "en-US-AnaNeural"
        if childish and s.get("madeForKids") is not True:
            errs.append("child-directed script without \"madeForKids\": true")
        if not childish and s.get("madeForKids") is not False:
            errs.append("general-audience script must set \"madeForKids\": false")
    scenes = s.get("scenes", [])
    if not 4 <= len(scenes) <= 8:
        errs.append(f"use 4-8 scenes (has {len(scenes)})")
    words = 0
    for i, sc in enumerate(scenes):
        say = sc.get("say", "")
        if not say.strip():
            errs.append(f"scene {i}: empty 'say'")
        words += len(say.split())
        if len(say.split()) > 30:
            errs.append(f"scene {i}: too long ({len(say.split())} words, max 30)")
        if re.search(r"[<>{}\[\]*_#]", say):
            errs.append(f"scene {i}: 'say' must be plain spoken text")
        show = sc.get("show", [])
        if not 1 <= len(show) <= 3:
            errs.append(f"scene {i}: 'show' needs 1-3 illustrations")
        for n in show:
            if n.lower() not in NAMES:
                errs.append(f"scene {i}: unknown illustration '{n}' (see engine/data/emoji-names.txt)")
        if sc.get("big") and len(sc["big"]) > 16:
            errs.append(f"scene {i}: 'big' text longer than 16 characters")
        if sc.get("voice") and sc["voice"] not in VOICES:
            errs.append(f"scene {i}: unknown voice {sc['voice']}")
    if ch in WPS:
        secs = words / WPS[ch] + 0.4 * len(scenes)
        if not 20 <= secs <= 58:
            errs.append(f"estimated length {secs:.0f}s; keep it between 20 and 58 seconds")
    return errs


def main(args):
    files = sorted(ROOT.glob("content/[ue][zn]/*.json")) if args == ["--all"] else [Path(a) for a in args]
    bad = 0
    for f in files:
        e = check(f)
        print(("OK   " if not e else "FAIL ") + str(f))
        for x in e:
            print("     - " + x)
        bad += bool(e)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
