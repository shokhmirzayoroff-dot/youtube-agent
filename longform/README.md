# Long-form cartoons (16:9, about 5 minutes, regular videos, not Shorts)

One per channel every week, public on Friday 20:00 Tashkent (15:00 UTC). The user asked for this on 2026-12-24.
The first pair was approved on 2026-12-24.

| Video | Channel | State (2026-12-24) |
|---|---|---|
| `uz-01-afandi-2026-yilda` | Qiziqarli Dunyo | approved; uploaded as https://www.youtube.com/watch?v=8KsnmeVrrlw, public from 2026-12-24 20:00 Tashkent; cover set after the channel was verified by phone |
| `en-01-worst-race-ever-run` | English channel | approved; uploaded as https://www.youtube.com/watch?v=DHWzx0nzVXE, public from 2026-12-24 20:00 Tashkent; cover set |
| Uzbek 2: the small wedding that grew to 500 guests | Qiziqarli Dunyo | next: Friday 2027-01-01 |
| English 2: Victor Lustig, the man who sold the Eiffel Tower | English channel | next: Friday 2027-01-01; check the facts first |

- `<name>.md` = script, `<name>.json` = title, description, tags, cover; `thumbs/` = covers; `storyboard/` = storyboards.
- `src/afandi`, `src/marathon` = sets, scenes, cameras, overlays, music and sound scripts. They build on the
  workspace `/home/claude/nb`. `bash longform/kit/setup.sh` rebuilds that workspace from this repository alone (checked on
  2026-12-24: both films' scene code came out byte for byte the same).
- Voices: Afandi uses ElevenLabs takes that were already paid for. The user asked not to spend more ElevenLabs credits,
  so the English film uses the free Kokoro voices (kokoro-onnx). Later films: see "Voices" below.

## Every week
1. **Wednesday: write.** One story per channel, 4:30-6:00. Uzbek: comedy with characters (Afandi, So'roqbek, family life).
   English: one strange true story told deadpan; every stated fact checked on the web, sources noted in the `.md`.
   Never repeat a topic from the table above, from `content/topics.md` or from the daily scripts of the last month.
2. **Voices: free, with emotion, no ElevenLabs** (user, 2026-12-24).
   - Uzbek must sound like a native Uzbek (user, 2026-12-24: the first test "does not sound Uzbek"). Use the native voice Sardor, acted
     phrase by phrase: `cd tts && python3 voice_sardor.py jobs.json`. Give every phrase its own rate, pitch, volume and pause; characters
     (H narrator, A old man, D driver, S boy) differ by pitch and formants. `uz-UZ-MadinaNeural` only for women and girls.
     Tried and rejected because they distort Uzbek sounds (letter errors 10-18 %, Sardor 0-3 % on the same lines): Navoiy TTS (CosyVoice2) and the
     Uzbek fine-tune of Chatterbox, both also with native Uzbek reference clips.
   - English: **Chatterbox Turbo** (MIT). `tts/vc/bin/python tts/voice_en.py jobs.json`; tags inside the text: [laugh] [gasp] [sigh]
     [angry] [fear] [whispering] [sarcastic] [dramatic]... Use a tag only where the story asks for it. Every character keeps one
     reference clip from `tts/ref/` for the whole film. The clips are synthetic (made with Kokoro, Apache-2.0); never use a recording
     of a real person who has not agreed. About 3 s of work per second of speech on 4 cores: run it in the background.
   - Check every line: `tts/v/bin/python tts/check.py jobs.json` (what the speech recogniser hears; it writes Uzbek in mixed alphabets, so
     read the `??` lines yourself) and `tts/pitch.py`. Repeat a wrong line with another `seed`.
   - If a model cannot be downloaded, use Kokoro for English. If a film really needs ElevenLabs, ask the user first and name the cost (AGENT.md).
3. **Pictures.** Start from the sets of the first two films and the 18 daily places (`cartoon/src/dk_decor*.txt`), and add at least
   one new place per film. Every line has an action, every scene moves, no empty frame, natural colours, So'roqbek is not redesigned.
   Look at stills of every shot, fix, then render (`render_*.py` in chunks, `comp*.py`, `segs*.sh`).
4. **Check.** Whole voice present, no black, frozen or flickering frames, subtitles match the words, about -14 LUFS.
5. **Show it to the user by Thursday evening** (video, cover, title). Upload on Friday from noon Tashkent, with publish time
   `<friday>T15:00:00Z`, unless they asked for a change. Do not upload earlier: an uploaded video cannot be changed or removed from here.
6. Keep the scripts, sets and covers in this folder and update the table.

## Uploading a finished video
1. Push the mp4 to the branch `longform-media` as `<name>.mp4`, under 100 MB (the repository is public, so not before upload day; keep it off `main`).
2. Run the workflow "Long-form video" with that name and, if wanted, a UTC publish time.
3. If only the cover failed, run the workflow "Set video cover" with the name and the video id. The channel must be phone-verified.
