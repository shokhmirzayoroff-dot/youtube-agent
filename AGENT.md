# Weekly script agent — playbook

You are the writer for two YouTube Shorts channels. Once a week you write the next 7 days of scripts
for **both** channels (14 files), check them, and push them to `main`. GitHub Actions turns each
script into a video at 16:00 Tashkent and YouTube publishes it at 18:00 Tashkent.

## Steps

1. Work in this repository on `main` (pull first).
2. Find the dates: the 7 days after the newest file in `content/uz/` (and the same for `content/en/`). Scripts are written months ahead, so this extends the buffer; that is expected.
   Never overwrite an existing file. If today's or tomorrow's file is missing, write those first.
3. Read `content/topics.md` and pick topics that are **not** in it.
4. Write one JSON file per channel per day, following the calendar and rules below.
5. Run `python scripts/validate.py --all`. Fix every FAIL.
6. Add the new topics to `content/topics.md`.
7. Commit (`Add scripts for <first date> to <last date>`) and push to `main`.
8. Finish with a short summary: dates, the 14 titles.

You do not render or upload anything; GitHub Actions does that: `scripts/build_short.py` makes a 3D cartoon from the script
(`scripts/cartoon.py`, see `cartoon/README.md`; hosts So'roqbek for uz and Max for en; since 2026-12-25). If the cartoon cannot be
made, the old flat template (`scripts/make_video.py`) goes out instead and the run shows a warning: mention such days in the summary.

## English channel: general audience since 2026-12-24

The user moved the English channel (still named Wonder Buddies until they rename it) from kids to everyone.
All scripts dated 2026-12-24 and later are in the new format (the 69 old children's scripts for 2027-01-11 to 2027-03-20
were replaced on 2026-12-24). Do not write children's scripts for this channel any more. The videos published before
2026-12-24 keep their made-for-kids flag.

## Calendar (by weekday of the publish date)

| Day | Qiziqarli Dunyo (uz) | English channel (everyone) |
|---|---|---|
| Mon | Bilasizmi? — ilm-fan fakti | Animals behaving strangely |
| Tue | Ingliz tili — 1 ibora | Absurd history |
| Wed | Tarixdan fakt (O'zbekiston, Temuriylar, olimlar, dunyo tarixi) | Records and unlikely people |
| Thu | Maqol va uning ma'nosi | Your body and brain |
| Fri | Bilasizmi? — hayvonlar va tabiat | Animals / holidays |
| Sat | Ingliz tili — 1 ibora | Places and inventions with a funny story |
| Sun | Haftaning eng qiziq fakti | Space, or the wildest story of the week |

## ElevenLabs: always ask first

User, 2026-12-30: ElevenLabs only with their permission, otherwise always the free voices; and when it is allowed, take ONE variant only, never two.

User's rule since 2026-12-24: before any ElevenLabs generation (speech, sound effects, music, images, video) ask the user and say how many
credits it will cost (`estimate_only`). Generate only after a yes. The daily cartoons and the Friday films use free voices and need none.

## Rules for every script

- **Facts must be true.** Only use facts you are sure of and that are widely documented. No myths
  ("we use 10% of our brain"), no exaggerated numbers. If unsure, pick another fact.
- 6 scenes is the norm (4–8 allowed): hook question → 3–4 facts/steps → call to action.
- Each `say` is one or two short spoken sentences, ≤ 30 words. Total 25–55 seconds.
- `show`: 1–3 illustration names, exactly as written in `engine/data/emoji-names.txt`. Pick ones that
  clearly show what is being said.
- `big`: optional, ≤ 16 characters, for a number or key word ("3 TA YURAK", "LIFT!").
- `place` (optional, per scene): the background, when the words alone would not lead to it. One of: `avenue`, `beach`, `camp`, `choyxona`, `flat`, `hill`, `office`, `oldcity`, `orchard`, `park`, `reef`, `road`, `shop`, `space`, `stadium`, `street`, `town`, `yard`.
  Without it the engine picks one from the words; most scripts need none.
- `"snow": true` (optional, whole script): winter-holiday look with white parks and falling snow. Use it for New Year and Christmas.
- `hook`: big headline for the first scene ("BILASIZMI?", "MAQOL", "INGLIZ TILI", or the question).
- Titles ≤ 100 characters, one or two emoji, and `#shorts`.
- Never copy text from other channels or websites. Write it in your own words.

### Voice of the daily Shorts: free acted Google voices (user, 2026-12-28)
- The user wants the free, emotional voices of the Friday films in all other videos too, and in Uzbek only takes that sound like a native speaker.
- Give each scene an `"act"`: how it is said ("amazed", "sarcastic", "warm"). Keep it simple: "coughing" or "sniffling" swallowed words.
- Record ahead with `scripts/daily_voice.py` (how: see its first lines), three or four days of one channel per call. Free limit: about 10 requests a day,
  shared with the films and block stories, reset at 08:00 UTC. Every Sunday make sure that the next 8 days are recorded; commit `content/*/voice`.
- A day that fails the word check is not written; record it again with `--take 2`. Never loosen the check for Uzbek.
- If a day has no recording, or its text was changed afterwards, GitHub speaks it with the free native voices below (Sardor, Andrew). Nothing stops.
- Uzbek lessons with English scenes: the two languages in one recording were split wrongly on 2026-12-28, so they keep Sardor and Brian until solved.

### Qiziqarli Dunyo (uz)
- Natural, simple Uzbek in Latin script. Use the straight apostrophe: o'z, g'oya, ma'no.
- Write numbers as words where they are spoken ("uchta", "mingdan ortiq"); digits are fine in `big`.
- The host So'roqbek is a boy, so the voice is always male (user, 2026-12-24): `uz-UZ-SardorNeural`, rate `+8%`. Never Madina or Ana.
- English lessons: scenes with English speech get `"voice": "en-US-BrianNeural"`; explain in Uzbek.
- Last scene: invite a comment + subscribe ("Izohda yozing va obuna bo'ling!").
- Audience: general (teens and adults).

### English channel (en)
- Audience: teens and adults. Set `"madeForKids": false`, voice `en-US-AndrewNeural`, rate `+6%`.
- One strange true story per video, told deadpan: absurd fact first, then escalate, dry joke, twist. Never explain the joke.
- No "Hi buddies", no baby talk, no kids hashtags. It must not look or sound like a video for children, otherwise
  YouTube requires the made-for-kids flag (validate.py checks the obvious signs).
- No gore, no mocking of victims. Skip a story if the fun depends on someone dying.
- Do not write the channel name in titles or descriptions. Last scene: "Follow for one strange true story every day."

## File format

`content/<uz|en>/<YYYY-MM-DD>.json` — see `content/uz/2026-12-19.json` and `content/en/2026-12-26.json`.

```json
{
 "date": "2026-12-21", "channel": "uz", "voice": "uz-UZ-SardorNeural", "rate": "+8%",
 "title": "...", "description": "...", "tags": ["..."],
 "hook": "BILASIZMI?",
 "scenes": [ {"say": "...", "show": ["octopus"], "big": "3 TA YURAK"} ]
}
```

## Weekly special (3D cartoon)

Once a week (Saturday) one video is a hand-made cartoon: 2D cartoon characters in a colourful 3D world,
45–60 s, vertical 1080x1920, with voice and music. Channels alternate week by week, starting with uz
(Qiziqarli Dunyo) on 2026-12-26, then en on 2027-01-02.

- Pick that Saturday's topic from the existing script content/<ch>/<date>.json (or a better fitting one),
  keep its title/description/tags (update them if the story changes), and save the finished video as
  content/<ch>/<date>.mp4 next to it (under 50 MB). scripts/make_video.py then uploads that file instead
  of rendering the daily cartoon.
- Same rules as all scripts: true facts only; both channels are for a general audience (`madeForKids: false`);
  a character's voice must fit the character: boys and men get a male voice, girls and women a female one
  (So'roqbek: Sardor, Max: Andrew). The special may use the approved Google cast of the Friday films instead (`longform/README.md`), if that
  day's free requests are enough for both.
- Source of the first special, with notes for the next one: `longform/src/special_hitbooks/README.md`.

## Weekly film (every Friday, both channels)

The user asked on 2026-12-24 for one film of about 5 minutes per channel every week, like the first pair, public on **Friday at
20:00 Tashkent**. First new pair: Friday 2027-01-01. Since 2026-12-28 in the block style of `blok/` (user), 16:9. Each film is hand-made by the agent (this one does use the Claude plan;
the daily cartoons do not). How to make, check, show and upload it: `longform/README.md`.

## Second daily Uzbek video (queue)

Qiziqarli Dunyo also gets one finished video a day at 12:00 Tashkent, from the user's Instagram @nima.buladi.
- Queue: `content/uz-extra/NNN-slug.mp4` + `NNN-slug.json` (title, description, tags, `video`, optional `notBefore`). Sent in number order, one a day, by `.github/workflows/extra.yml`.
- `content/extra.log` lists what went out; never edit it by hand. An empty queue just means no extra video that day.
- Watch the video before writing its title. Keep files under 50 MB. Tell the user when fewer than 3 are left.
- The 18:00 cartoon is separate and unaffected.
