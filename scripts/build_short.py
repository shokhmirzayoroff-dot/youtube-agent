"""Build one daily Short: the 3D cartoon first, the old template only if the cartoon cannot be made.

  python scripts/build_short.py content/uz/2026-12-25.json out

A finished content/<channel>/<date>.mp4 (a prebuilt special) is still used as it is, by make_video.py.
"""
import json, os, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = int(os.environ.get("CARTOON_LIMIT_MIN", "32")) * 60


def good(mp4, meta):
    """the file must exist, be 1080x1920 with sound, and last a sensible time"""
    if not (mp4.exists() and meta.exists()):
        return False
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration", "-of", "json", str(mp4)], capture_output=True, text=True)
    if r.returncode:
        return False
    d = json.loads(r.stdout); v = [s for s in d["streams"] if s["codec_type"] == "video"]; a = [s for s in d["streams"] if s["codec_type"] == "audio"]
    return bool(v and a) and (v[0]["width"], v[0]["height"]) == (1080, 1920) and 8 < float(d["format"]["duration"]) < 175


def main(path, out="out"):
    path = Path(path); s = json.loads(path.read_text()); name = f"{s['channel']}-{s['date']}"; mp4 = Path(out) / f"{name}.mp4"; meta = Path(out) / f"{name}.meta.json"
    if not path.with_suffix(".mp4").exists():
        try:
            subprocess.run([sys.executable, str(HERE / "cartoon.py"), str(path), out], check=True, timeout=LIMIT)
            if good(mp4, meta):
                print("CARTOON OK", mp4); return
            print("::warning::The cartoon file did not pass the check, using the old template")
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
            print(f"::warning::Cartoon build failed ({type(e).__name__}), using the old template")
        for f in (mp4, meta):
            f.unlink(missing_ok=True)
    subprocess.run([sys.executable, str(HERE / "make_video.py"), str(path), out], check=True)


if __name__ == "__main__":
    main(*sys.argv[1:3])
