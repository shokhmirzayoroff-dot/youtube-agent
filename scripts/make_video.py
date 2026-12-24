"""Build one Short from a script JSON.

  python scripts/make_video.py content/uz/2026-12-16.json out/

Steps: voice (edge-tts, word timings) -> illustrations -> music -> Remotion render -> audio mix.
Writes out/<channel>-<date>.mp4 and out/<channel>-<date>.meta.json (title, description, tags).
"""
import asyncio, json, os, subprocess, sys, urllib.parse, urllib.request, hashlib, shutil
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
ENGINE = ROOT / "engine"
CACHE = ENGINE / "public" / "cache"
EMOJI_INDEX = json.loads((ENGINE / "data" / "emoji-index.json").read_text())
EMOJI_BASE = "https://raw.githubusercontent.com/microsoft/fluentui-emoji/main/"
COMPOSITION = {"uz": "FactsUz", "en": "FactsEn"}  # old en scripts with madeForKids use WonderBuddies
# So'roqbek and Max are boys: only male voices. A little higher than the plain voice, so that So'roqbek sounds young.
PITCH = {"uz-UZ-SardorNeural": "+30Hz", "en-US-BrianNeural": "+20Hz"}
DEFAULT_VOICE = {"uz": "uz-UZ-SardorNeural", "en": "en-US-AndrewNeural"}
GAP = 0.35  # seconds of silence between scenes
PROXY = os.environ.get("HTTPS_PROXY") or None


def run(cmd, **kw):
    print("+", " ".join(map(str, cmd)), flush=True)
    subprocess.run(cmd, check=True, **kw)


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


async def tts(text, voice, rate, out_mp3, tries=5):
    """Speak one line; the free voice service sometimes drops the connection, so retry."""
    for k in range(tries):
        try:
            return await tts_once(text, voice, rate, out_mp3)
        except Exception as e:
            if k == tries - 1:
                raise
            print(f"voice service failed ({type(e).__name__}), retry {k + 1}", flush=True)
            await asyncio.sleep(4 * (k + 1))


async def tts_once(text, voice, rate, out_mp3):
    words = []
    c = edge_tts.Communicate(text, voice, rate=rate, pitch=PITCH.get(voice, "+0Hz"), boundary="WordBoundary", proxy=PROXY)
    with open(out_mp3, "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "text": ch["text"]})
    return words


def attach_punctuation(words, text):
    """edge-tts drops punctuation; re-attach it from the source text so captions read naturally."""
    pos = 0
    low = text
    for w in words:
        i = low.find(w["text"], pos)
        if i < 0:
            continue
        j = i + len(w["text"])
        while j < len(low) and low[j] in ".,!?:;…\"”»)":
            j += 1
        w["text"] = low[i:j]
        pos = j
    return words


def fetch_emoji(name):
    key = name.lower().strip()
    if key not in EMOJI_INDEX:
        raise SystemExit(f"Unknown illustration '{name}'. Pick one from engine/data/emoji-names.txt")
    path = EMOJI_INDEX[key]
    fname = path.split("/")[-1]
    dest = CACHE / "emoji" / fname
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        url = EMOJI_BASE + urllib.parse.quote(path)
        print("download", url, flush=True)
        urllib.request.urlretrieve(url, dest)
    return fname


def main(script_path, out_dir):
    script = json.loads(Path(script_path).read_text())
    ch = script["channel"]
    name = f"{ch}-{script['date']}"
    out = Path(out_dir).resolve()
    prebuilt = Path(script_path).with_suffix(".mp4")
    if prebuilt.exists():  # weekly special: a finished cartoon video sits next to its script
        out.mkdir(parents=True, exist_ok=True)
        shutil.copy(prebuilt, out / f"{name}.mp4")
        meta = {k: script[k] for k in ("title", "description", "tags") if k in script}
        meta.update({"channel": ch, "date": script["date"], "madeForKids": script.get("madeForKids", False),
                     "language": "uz" if ch == "uz" else "en", "video": f"{name}.mp4"})
        (out / f"{name}.meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
        print(f"DONE prebuilt {prebuilt.name}")
        return
    work = out / f"{name}.work"
    work.mkdir(parents=True, exist_ok=True)
    voice = script.get("voice", DEFAULT_VOICE[ch])
    rate = script.get("rate", "+0%")

    # 1. Voice per scene
    scenes, parts, t = [], [], 0.4
    for k, sc in enumerate(script["scenes"]):
        mp3 = work / f"s{k}.mp3"
        words = asyncio.run(tts(sc["say"], sc.get("voice", voice), sc.get("rate", rate), mp3))
        words = attach_punctuation(words, sc["say"])
        d = duration(mp3)
        scenes.append({
            "start": round(t - (0.4 if k == 0 else GAP / 2), 3), "end": 0, "say": sc["say"],
            "show": [fetch_emoji(e) for e in sc.get("show", [])],
            "big": sc.get("big"),
            "words": [{"t": round(t + w["t"], 3), "d": round(w["d"], 3), "text": w["text"]} for w in words],
        })
        parts.append((mp3, t))
        t += d + GAP
    total = round(t + 0.6, 3)
    for k in range(len(scenes)):
        scenes[k]["end"] = scenes[k + 1]["start"] if k + 1 < len(scenes) else total

    # place all scene audio on one timeline
    inputs, filt = [], []
    for k, (mp3, st) in enumerate(parts):
        inputs += ["-i", str(mp3)]
        filt.append(f"[{k}:a]adelay={int(st * 1000)}|{int(st * 1000)},aresample=44100[a{k}]")
    filt.append("".join(f"[a{k}]" for k in range(len(parts))) + f"amix=inputs={len(parts)}:normalize=0,apad,atrim=0:{total}[v]")
    voice_wav = work / "voice.wav"
    run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt), "-map", "[v]", "-ac", "2", str(voice_wav)])

    # 2. Music
    seed = int(hashlib.md5(name.encode()).hexdigest()[:8], 16)
    music_wav = work / "music.wav"
    run([sys.executable, str(ROOT / "scripts" / "music.py"), str(total), str(seed), str(music_wav)])

    # 3. Render picture
    kids = ch == "en" and script.get("madeForKids", False)
    mascot = None
    if kids:
        # the channel's own character if present, otherwise a stand-in illustration
        mascot = "mascot.png" if (ENGINE / "public" / "mascot.png").exists() else "cache/emoji/" + fetch_emoji("girl")
    props = {"channel": ch, "title": script["title"], "hook": script.get("hook", ""), "scenes": scenes,
             "duration": total, **({"mascot": mascot} if mascot else {})}
    props_path = work / "props.json"
    props_path.write_text(json.dumps(props, ensure_ascii=False, indent=1))
    silent = work / "picture.mp4"
    cmd = ["npx", "remotion", "render", "src/index.ts", "WonderBuddies" if kids else COMPOSITION[ch], str(silent), f"--props={props_path}",
           "--codec=h264", "--crf=18", "--log=warn"]
    if os.environ.get("REMOTION_BROWSER"):
        cmd.append(f"--browser-executable={os.environ['REMOTION_BROWSER']}")
    run(cmd, cwd=ENGINE)

    # 4. Mix: voice on top, music quiet underneath (ducked while speaking), loudness ~ -14 LUFS
    final = out / f"{name}.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(voice_wav), "-i", str(music_wav),
         "-filter_complex",
         "[2:a]volume=0.32[m];[1:a]asplit=2[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];"
         "[v1][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
         "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
         "-movflags", "+faststart", "-shortest", str(final)])

    meta = {k: script[k] for k in ("title", "description", "tags") if k in script}
    meta.update({"channel": ch, "date": script["date"], "madeForKids": script.get("madeForKids", False),
                 "language": "uz" if ch == "uz" else "en", "video": final.name})
    (out / f"{name}.meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    print(f"DONE {final} ({total:.1f}s)")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "out")
