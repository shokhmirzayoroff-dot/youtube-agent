# Long-form cartoons (16:9, about 5 minutes, regular videos, not Shorts)

Two per channel were requested on 2026-12-23. The scripts and storyboards were approved the same day ("Boshla").
Every finished video is shown to the user first and is uploaded only after they approve it.

| Video | Channel | State (2026-12-24) |
|---|---|---|
| `uz-01-afandi-2026-yilda` | Qiziqarli Dunyo | approved; uploaded as https://www.youtube.com/watch?v=8KsnmeVrrlw, public from 2026-12-24 20:00 Tashkent; cover set after the channel was verified by phone |
| `en-01-worst-race-ever-run` | English channel | approved; uploaded as https://www.youtube.com/watch?v=DHWzx0nzVXE, public from 2026-12-24 20:00 Tashkent; cover set |
| Uzbek 2: the small wedding that grew to 500 guests | Qiziqarli Dunyo | idea only |
| English 2: Victor Lustig, the man who sold the Eiffel Tower | English channel | idea only, facts not checked yet |

- `<name>.md` = script, `<name>.json` = title, description, tags, cover; `thumbs/` = covers; `storyboard/` = storyboards.
- `src/afandi`, `src/marathon` = sets, scenes, cameras, overlays, music and sound scripts. They build on the
  nima-buladi-video skill engine in a workspace at `/home/claude/nb` and are not runnable from here alone.
- Voices: Afandi uses ElevenLabs takes that were already paid for. The user asked not to spend more ElevenLabs credits,
  so the English film uses the free Kokoro voices (kokoro-onnx). Kokoro has no Uzbek; edge-tts (Madina, Sardor) is the free Uzbek option.

## Uploading an approved video
1. Push the mp4 to the branch `longform-media` as `<name>.mp4`, under 100 MB (the repository is public, so only after approval; keep it off `main`).
2. Run the workflow "Long-form video" with that name and, if wanted, a UTC publish time.
3. If only the cover failed, run the workflow "Set video cover" with the name and the video id. The channel must be phone-verified.
