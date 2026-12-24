# Cartoon Shorts engine

`scripts/cartoon.py` turns a script JSON (`content/<channel>/<date>.json`) into a cartoon Short without any AI step:

1. free voice (edge-tts) with word times;
2. a plan chosen from the script: 3D place for each scene, host gestures and face, camera shots, how each picture moves;
3. the page in `cartoon/page` drawn frame by frame in headless Chromium (30 fps, 1080x1920);
4. music, effects and room tone from `scripts/cartoon_audio.py`, voice on top, -14 LUFS.

The same script always gives the same video. Uzbek host: So'roqbek (do not redesign). English host: Max.

- Preview without rendering: `python scripts/cartoon.py FILE out --plan`, then `python scripts/cartoon_stills.py out/<name>.work sheet.jpg`
- Places, lights and cameras: `cartoon/src/dk_places.txt`, `cartoon/src/dk_tl0.txt`; host Max and cut-out props: `dk_set.txt`. Rebuild with `cartoon/build.sh`.
- Life in the backgrounds (people, animals, plants, vehicles, stalls): `cartoon/src/dk_decor.txt` (toolkit) and `dk_decor2.txt`
  (one entry per place, plus the park, night camp and town). `python cartoon/decor.py` packs the pictures they name into `page/decor.js`.
  Rules: natural colours, nothing empty, the horizon always filled, props of the story stay in front and readable.
- `"snow": true` in a script turns the park, camp and town white with falling snow.
- Pictures that the set draws almost black get a readable colour in `LIFT` (`scripts/cartoon.py`).
- Captions, big words, wipes and the subscribe button: `cartoon/page/DK_ui.js` (no rebuild needed).
- Pictures: Microsoft Fluent emoji (MIT licence), downloaded once into `cartoon/cache`.
