# Weekly special of 2026-12-26: "Hit the books" (uz)

Source of the first Saturday special (58.7 s, 1080x1920). Start the next one from these files.

1. `bash longform/kit/setup.sh` makes the workspace `/home/claude/nb`. Copy `hb_set.txt`, `hb_tl.txt` to `src/`, `HB_ui.js` to `out/`,
   `hbs.sh` to the workspace and the rest to `hb/`.
2. Voices: `uz.json`, `en.json` (+ `uz2.json`, three lines recorded again) with `tts/voice_google.py`, one language per file, then 48 kHz copies in `hb/v/`.
   `comp.py` places the lines and writes `voice.wav`, `tl.json` and `out/hbdata.js` (word times for captions and shots).
3. Picture: `bash build.sh hb "q6_pre.txt q6_set.txt hb_set.txt"`; stills with `bash hbs.sh NEWFOLDER "times" "times" "times"`.
   Look at every scene before rendering. `render.sh` renders with 3 processes (about 20 min), `finish.sh` waits for it,
   encodes with `enc.sh` and lists jumps, flicker, blank and frozen frames. Keep the file under 50 MB (this one: 37 MB).
4. Sound: `audio.py` (music, crowd, effects). Music and effects must stay well under the voice: run `tts/check.py` on pieces of `mix.wav`,
   not only on the voice; English lines with `tts/check_en.py`.

Learned here: ropes and posts between camera and faces go in a separate group that is hidden in close shots; a word on screen lands on its
spoken time (`WF(line, word)`), never on a guessed index; screaming faces use `blink: false`.
