# Long-form cartoons (16:9, about 5 minutes, regular videos, not Shorts)

One per channel every week, public on Friday 20:00 Tashkent (15:00 UTC). The user asked for this on 2026-12-24.
The first pair was approved on 2026-12-24.

**Since 2026-12-28 every Friday film is made in the block style of `blok/`** (user: the 5-minute one "ham Roblox'da endi ... Har juma chiqadi"), on both
channels. 16:9: `"wide": true` in `story.json` gives a 1920x1080 picture with smaller captions. Our own block characters and town only: never the
Roblox or Minecraft name, logo or characters, in the picture, title, tags or description. Never copy another channel's story.

| Video | Channel | State (2026-12-24) |
|---|---|---|
| `uz-01-afandi-2026-yilda` | Qiziqarli Dunyo | approved; uploaded as https://www.youtube.com/watch?v=8KsnmeVrrlw, public from 2026-12-24 20:00 Tashkent; cover set after the channel was verified by phone |
| `en-01-worst-race-ever-run` | English channel | approved; uploaded as https://www.youtube.com/watch?v=DHWzx0nzVXE, public from 2026-12-24 20:00 Tashkent; cover set |
| `uz-hit-the-books-3d` (vertical Short, 59 s, Blender remake of the 2D special of 2026-12-26) | Qiziqarli Dunyo | approved 2026-12-27; uploaded as https://youtube.com/shorts/ts_ZmQplOuY, public from 2026-12-27 20:00 Tashkent; do not upload it again |
| `uz-02-kichkina-toy` (block style, 4:32): the small wedding that grew to 500 guests | Qiziqarli Dunyo | uploaded as https://www.youtube.com/watch?v=nHs5-cRy6_o, public from 2027-01-01 20:00 Tashkent; cover set; do not upload it again |
| `en-02-eiffel-tower` (block style, 3:56): Victor Lustig, the man who sold the Eiffel Tower | English channel | uploaded as https://www.youtube.com/watch?v=5nZqDa-kEIE, public from 2027-01-01 20:00 Tashkent; cover set; do not upload it again |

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
2. **Voices: Google Gemini, acted, one voice per character, no ElevenLabs** (user, 2026-12-24; both films).
   - The user's rule: funny lines are really laughed, sad ones really sad, shouts really shouted; **every character has a voice of their
     own that fits their age** (old character = older voice, child = young voice) and keeps it for the whole film. Boys and men get male
     voices, girls and women female ones; So'roqbek and Max are `boy`.
   - `cd tts && v/bin/python voice_google.py scene.json OUTDIR [take]`. `cast` gives each character a role (narrator, old_man, old_woman, man,
     woman, young_man, boy, girl...; the list is `ROLE` in the file), `lines` are who + text. One request reads a whole scene (about two
     minutes), so the characters react to each other; the tool cuts it into lines and keeps the loudness, so do not level the lines one by one.
   - Start nearly every line with a strong acting tag of **one to three words**: `[laughing hard]`, `[sobbing]`, `[shouting angrily]`, `[scared whisper]`,
     `[scolding]`, `[chuckling]`, `[screaming]`. Write the laugh too: "Ha-ha-ha!", "He-he-he!". Longer tags with commas and any instruction outside
     a tag are sometimes read aloud (it happened in the English test). Two working scenes: `tts/examples/`.
   - **Approved by the user on 2026-12-24** ("Yaxshi chiqdi"): the voices of `tts/examples/` with the thickness clearing. Keep these roles for the same
     characters in every film: narrator = narrator, So'roqbek and Max = boy, Afandi and grandpas = old_man, grandmothers = old_woman, Lola = girl.
   - No strangely thick voice (user, 2026-12-24, about the crying old man in both tests). Never lower a voice to make it older. The tool measures the
     thickness of every line and clears it (about 0.5 is natural); `still thick` means another take. Crying and whispering lines need it most.
   - One language per scene file: English lines in the same request spoil the Uzbek pronunciation (letter errors 26-90 % instead of 2-10 %).
   - Free tier: 10 requests a day for this model (Google's own message), new ones from 08:00 UTC = 13:00 Tashkent. Requests are cached, a repeated run
     costs nothing. Record on Wednesday so that Thursday is left for repeats. Never ask the user to turn on billing for this. The key is a network
     secret of the environment "youtube-agent" (header `x-goog-api-key`); it is never in this repository.
   - Check: the tool prints what was heard for every line. Read the `??` lines; a wrong, missing or added word means another take. Then `tts/pitch.py`.
   - If Google refuses (limit, 429) also the next day: Uzbek with `voice_sardor.py` (native voice, acted phrase by phrase), English with Chatterbox Turbo
     (`tts/vc/bin/python tts/voice_en.py jobs.json`, tags [laugh] [gasp] [sigh] [angry] [fear] [whispering], reference clips from `tts/ref/`, all synthetic; never a recording of a real person who has not agreed), and
     say so to the user. Rejected because they distort Uzbek: Navoiy TTS and the Uzbek fine-tune of Chatterbox.
     If a film really needs ElevenLabs, ask the user first and name the cost (AGENT.md).
3. **Pictures: the block engine** (`blok/README.md`). One folder `longform/blok/<name>/` with `voice.json`, `voice.mp3`, `story.json` (`"wide": true`), `plan.json`,
   `story.ts`; to build it, link or copy that folder into `blok/stories/<name>` (do not commit it there: `blok/stories` is the queue of the daily Shorts).
   Use the usual people (`blok/src/cast.ts`), the town and the room, and build at least two new places per film. Every line has an action, every scene
   moves, no empty frame, natural colours, faces above the captions; two or more people in the picture need the camera further away.
   Look at stills of every shot (`--stills`), fix, then render with `CARTOON_WORKERS=2` in the background (about 45 minutes for 5 minutes of film).
4. **Check.** Whole voice present, no black, frozen or flickering frames, subtitles match the words, about -14 LUFS.
5. **Show it to the user by Thursday evening** (video, cover, title). Upload on Friday from noon Tashkent, with publish time
   `<friday>T15:00:00Z`, unless they asked for a change. Do not upload earlier: an uploaded video cannot be changed or removed from here.
6. Keep the scripts, sets and covers in this folder and update the table.

## Uploading a finished video
1. Push the mp4 to the branch `longform-media` as `<name>.mp4` (the repository is public, so not before upload day; keep it off `main`). GitHub takes at most 100 MB per
   file: cut a bigger one with `split -b 90M -d <name>.mp4 <name>.mp4.part`; the workflow joins the parts, so never lower the quality for this.
2. Run the workflow "Long-form video" with that name and, if wanted, a UTC publish time.
3. If only the cover failed, run the workflow "Set video cover" with the name and the video id. The channel must be phone-verified.
