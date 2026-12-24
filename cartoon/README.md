# Cartoon Shorts engine

`scripts/cartoon.py` turns a script JSON (`content/<channel>/<date>.json`) into a cartoon Short without any AI step:

1. free voice (edge-tts) with word times;
2. a plan chosen from the script: 3D place for each scene, host gestures and face, camera shots, how each picture moves;
3. the page in `cartoon/page` drawn frame by frame in headless Chromium (30 fps, 1080x1920);
4. music, effects and room tone from `scripts/cartoon_audio.py`, voice on top, -14 LUFS.

The same script always gives the same video. Uzbek host: So'roqbek (do not redesign). English host: Max.

- Preview without rendering: `python scripts/cartoon.py FILE out --plan`, then `python scripts/cartoon_stills.py out/<name>.work sheet.jpg`
- Places, lights and cameras: `cartoon/src/dk_places.txt`, `cartoon/src/dk_tl0.txt`; host Max and cut-out props: `dk_set.txt`. Rebuild with `cartoon/build.sh`.
- Captions, big words, wipes and the subscribe button: `cartoon/page/DK_ui.js` (no rebuild needed).
- Pictures: Microsoft Fluent emoji (MIT licence), downloaded once into `cartoon/cache`.
