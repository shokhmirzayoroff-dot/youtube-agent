"""Build one daily Short: the 3D cartoon first, the old template only if the cartoon cannot be made.

  python scripts/build_short.py content/uz/2026-12-25.json out

A finished content/<channel>/<date>.mp4 (a prebuilt special) is still used as it is, by make_video.py.
"""
import datetime, json, os, signal, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = int(os.environ.get("CARTOON_LIMIT_MIN", "110"))   # minutes; GitHub needs 0.8 to 1.7 minutes per second of video, depending on the machine it gives
PUBLISH_UTC = 13                                          # 18:00 Tashkent


def minutes(day):
    """how long the cartoon may take: never so long that today's video would miss 18:00 Tashkent"""
    now = datetime.datetime.now(datetime.timezone.utc); pub = datetime.datetime.fromisoformat(f"{day}T{PUBLISH_UTC}:00:00+00:00"); left = (pub - now).total_seconds() / 60 - 20
    return LIMIT if left <= -20 or left > LIMIT else left


def cartoon(path, out, limit):
    """run the cartoon builder in its own process group, so that its browsers stop with it"""
    p = subprocess.Popen([sys.executable, str(HERE / "cartoon.py"), str(path), out], start_new_session=True)
    try:
        code = p.wait(timeout=limit * 60)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL); p.wait(); raise
    if code:
        raise subprocess.CalledProcessError(code, "cartoon.py")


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
            m = minutes(s["date"])
            if m < 20:
                raise subprocess.TimeoutExpired("cartoon.py", 0)
            cartoon(path, out, m)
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
