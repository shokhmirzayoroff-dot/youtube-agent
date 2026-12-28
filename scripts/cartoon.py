"""Turn a script JSON into a cartoon Short: a 3D place, a talking host, thick cut-out props, moving camera,
word captions, sound effects and music. Everything is chosen from the script itself, no AI tokens needed.

  python scripts/cartoon.py content/uz/2026-12-25.json out/        full video
  python scripts/cartoon.py content/uz/2026-12-25.json out/ --plan  voice + plan only (writes page data, no render)
"""
import asyncio, base64, functools, hashlib, http.server, json, os, random, re, shutil, subprocess, sys, threading, time, urllib.parse, urllib.request, colorsys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_video import tts, attach_punctuation, duration, run, EMOJI_INDEX, EMOJI_BASE, DEFAULT_VOICE

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "cartoon" / "page"
SVG = ROOT / "cartoon" / "cache"
FPS = 30
W = lambda s: {x.strip() for x in s.split(",")}

# ---------------------------------------------------------------- what each picture does
FACES = {  # faces are not shown as pictures: the host makes the face
    "thinking face": ("smirk", "chin"), "face with raised eyebrow": ("smirk", "chin"), "smirking face": ("smirk", "both"),
    "exploding head": ("shock", "up"), "astonished face": ("shock", "up"), "flushed face": ("shock", "both"), "star-struck": ("laugh", "up"),
    "face with tears of joy": ("laugh", "both"), "rolling on the floor laughing": ("laugh", "up"), "smiling face with smiling eyes": ("laugh", "both"),
    "smiling face with sunglasses": ("grin", "both"), "relieved face": ("laugh", "rest"), "upside-down face": ("smirk", "both"),
    "loudly crying face": ("sad", "both"), "crying face": ("sad", "rest"), "weary face": ("sad", "both"), "worried face": ("nervous", "chin"),
    "anxious face with sweat": ("nervous", "both"), "face with spiral eyes": ("shock", "both"), "pouting face": ("sad", "down"), "tired face": ("sad", "both"),
    "sleepy face": ("sad", "rest"), "shushing face": ("smirk", "chin"), "cold face": ("nervous", "both"), "face with thermometer": ("sad", "rest"),
}
SWAP = {"face with thermometer": "thermometer", "sleeping face": "bed", "sleepy face": "bed", "cold face": "snowflake", "face with spiral eyes": "dizzy",
        "thinking face": "red question mark", "exploding head": "collision", "shushing face": "muted speaker"}
HOP = W("camel, two-hump camel, penguin, elephant, giraffe, polar bear, bear, leopard, dog, cat, mouse, lion, cow, rooster, ant, bug, sauropod, t-rex, snake, tortoise, turtle, rabbit, horse, "
        "goat, ewe, pig, monkey, gorilla, kangaroo, frog, crocodile, hedgehog, wolf, fox, tiger, person running, man dancing, woman dancing, baby, boy, child, robot, ox, snail, chicken, crab, duck, flamingo, peacock, zebra, hippopotamus, rhinoceros, spider, scorpion")
FLY = W("rocket, airplane, bird, dove, eagle, owl, butterfly, honeybee, bat, cloud, sun, sun behind cloud, full moon, crescent moon, star, glowing star, feather, wing, wind face, dashing away, flying saucer, satellite, "
        "fish, tropical fish, octopus, dolphin, spouting whale, whale, shark, shrimp, balloon, parachute, sparkles, sunrise, milky way, ringed planet, blue circle, black circle, leaf fluttering in wind, kite, parrot, comet, dragon, cloud with rain, cloud with lightning, snowflake, umbrella with rain drops, thought balloon, speech balloon, jellyfish")
DRIVE = W("bus, racing car, automobile, taxi, delivery truck, tractor, bicycle, motorcycle, locomotive, high-speed train, sailboat, ship, canoe, ambulance, fire engine, police car, trolleybus, motor scooter")
SPIN = W("globe showing europe-africa, globe showing americas, globe showing asia-australia, globe with meridians, coin, compass, 1st place medal, gear, cyclone, dizzy")
PULSE = W("red heart, anatomical heart, beating heart, two hearts, light bulb, check mark button, cross mark, fire, high voltage, party popper, collision, red question mark, warning, brain, trophy, gem stone, up arrow, down arrow, repeat button, fireworks, four leaf clover, magnet, battery, drop of blood, thumbs up")
SHAKE = W("alarm clock, stopwatch, bomb, volcano, telephone, telephone receiver, mobile phone, hourglass done, hourglass not done, dna, microscope")
AIR = W("eye, ear, nose, tongue, hammer, scissors, straight ruler, pencil, handshake, key, magnifying glass tilted left, calendar, tear-off calendar, spiral calendar, speaker high volume, muted speaker, musical note, musical notes, "
        "crossed fingers, flexed biceps, raised hand, raised fist, oncoming fist, crossed swords, shield, crown, droplet, bone, scroll, world map, memo, page facing up, balance scale, feather, bullseye, crystal ball, game die, socks, jeans, top hat")

def motion(n):
    for k, s in (("hop", HOP), ("fly", FLY), ("drive", DRIVE), ("spin", SPIN), ("pulse", PULSE), ("shake", SHAKE), ("bob", AIR)):
        if n in s: return k
    return "swing" if n == "bell" else "stand"

# ---------------------------------------------------------------- which places suit which pictures
THEME = {
    "reef": W("fish, tropical fish, octopus, dolphin, spouting whale, whale, shark, shrimp, crab, jellyfish, squid, fishing pole"),
    "beach": W("water wave, sailboat, ship, desert island, beach with umbrella, penguin, sunset, droplet, anchor, canoe, crab, cloud with rain, desert, umbrella with rain drops, ice, polar bear"),
    "space": W("rocket, astronaut, ringed planet, full moon, crescent moon, milky way, satellite, flying saucer, telescope, blue circle, black circle, sun, comet, globe showing europe-africa, globe showing americas, globe showing asia-australia, star, satellite antenna"),
    "oldcity": W("scroll, mosque, castle, crown, classical building, camel, desert, crossed swords, shield, abacus, old man, bat, world map, compass, brick, gem stone, coin, stethoscope"),
    "orchard": W("banana, strawberry, green apple, red apple, tomato, cherries, deciduous tree, evergreen tree, seedling, herb, butterfly, honeybee, bug, ant, owl, bird, four leaf clover, giraffe, leopard, snake, squirrel, feather, wing"),
    "road": W("cow, cow face, farmer, sheaf of rice, rooster, chicken, military helmet, bomb, tractor, dashing away, elephant, bear, polar bear, wood, dog, cat, racing car, wind face, delivery truck, glass of milk, cat face, paw prints"),
    "hill": W("mountain, snow-capped mountain, volcano, cloud, sun behind cloud, airplane, rock, sauropod, t-rex, bird, dove, eagle, lion, cloud with lightning, sunrise, up arrow, wind face, snowflake, railway track"),
    "office": W("books, laptop, briefcase, microscope, test tube, scientist, brain, dna, calendar, spiral calendar, tear-off calendar, printer, gear, memo, page facing up, light bulb, magnet, battery, telephone, mobile phone, telephone receiver, robot, radio, speaking head, bullseye, chart increasing, straight ruler, triangular ruler, alarm clock"),
    "flat": W("bed, sleeping face, house, teddy bear, baby, person in bed, alarm clock, eye, ear, nose, tongue, bone, anatomical heart, open book, books, cat, dog, face with thermometer, thermometer, hourglass done, socks, jeans, violin, wrapped gift, backpack, brain, drop of blood, umbrella with rain drops"),
    "choyxona": W("hamburger, hot beverage, beans, spoon, salt, hot pepper, chocolate bar, teacup without handle, handshake, people hugging, speech balloon, egg, red heart, sheaf of rice, birthday cake"),
    "shop": W("money bag, coin, mobile phone, wrapped gift, money with wings, gem stone, credit card, convenience store, balance scale"),
    "street": W("house, handshake, people hugging, child, boy, old man, dog, door, bicycle, key, brick, hammer, hammer and wrench, scissors, seedling"),
    "yard": W("house, people hugging, child, baby, red heart, cat, dog, seedling, bird, hammer, old man, deciduous tree"),
    "avenue": W("bus, cityscape, racing car, automobile, taxi, school, telephone, mobile phone, person running, scissors, convenience store, backpack, umbrella with rain drops, cloud with rain"),
    "stadium": W("person running, trophy, 1st place medal, soccer ball, tennis, flexed biceps, stopwatch, dashing away, party popper, person lifting weights, boxing glove, raised fist, crossed fingers, clapping hands, rooster, man dancing, woman dancing, musical notes, fireworks"),
    "park": W("bicycle, person running, dog, balloon, child, baby, kite, duck, swan, soft ice cream, soccer ball, umbrella with rain drops, seedling, bird, dove, butterfly, people hugging, clapping hands, deciduous tree, wrapped gift, guitar"),
    "camp": W("full moon, crescent moon, owl, bat, wolf, bear, fire, tent, wood, telescope, milky way, sleeping face, snow-capped mountain, hot beverage, snowman, snowflake, candle, violin"),
    "town": W("bus, cityscape, automobile, taxi, police officer, police car, newspaper, telephone, money with wings, office building, hamburger, pizza, delivery truck, convenience store, briefcase, umbrella with rain drops, bicycle, classical building, credit card, department store"),
}
UZ_PLACES = ["street", "yard", "avenue", "flat", "office", "choyxona", "shop", "beach", "reef", "space", "hill", "oldcity", "road", "orchard", "stadium", "park", "camp", "town"]
EN_PLACES = ["office", "flat", "beach", "reef", "space", "hill", "oldcity", "road", "orchard", "stadium", "park", "camp", "town"]   # no Uzbek shop signs
PLACE_NAMES = set(THEME)
PLAIN = {"uz": ["street", "avenue", "yard", "hill", "flat", "choyxona", "office", "stadium", "park"], "en": ["road", "hill", "flat", "stadium", "orchard", "beach", "office", "park", "town"]}
NEAR = {"reef": W("beach"), "beach": W("reef, hill"), "space": W("hill, office"), "oldcity": W("hill, beach, street, choyxona"), "orchard": W("road, hill, yard"), "road": W("orchard, hill"), "hill": W("orchard, road, beach"),
        "office": W("flat, avenue, shop"), "flat": W("yard, office, street"), "choyxona": W("yard, street, shop"), "shop": W("avenue, office, choyxona"), "street": W("yard, avenue, flat"), "yard": W("street, choyxona, flat"), "avenue": W("street, office, shop"), "stadium": W("road, hill, avenue, park"), "park": W("orchard, street, avenue, town, hill"), "camp": W("hill, orchard, road, space"), "town": W("avenue, office, park, flat, shop")}
OUT = W("street, yard, avenue, beach, hill, oldcity, road, orchard, stadium, park, town")

SPACE_WORDS = W("space, spacecraft, nasa, moon, mars, planet, planets, sun, galaxy, astronaut, astronauts, astronomy, apollo, kosmos, koinot, sayyora, sayyoralar, yulduz, yulduzlar, quyosh, galaktika, astronavt, kosmonavt, mars, yupiter, saturn")
SPACE_FIT = {"space": 3.4, "office": 1.6, "flat": .4, "orchard": -3, "road": -3, "stadium": -3, "beach": -1.5, "reef": -3, "hill": -1, "street": -1, "shop": -3, "yard": -1, "avenue": -2, "camp": 2.2, "park": -2.5, "town": -2.5}   # stars and mission control, no farms

def about_space(script):
    n = sum(e in THEME["space"] for s in script["scenes"] for e in s.get("show", []))
    return n >= 3 and any(w in SPACE_WORDS for t in script.get("tags", []) for w in t.lower().split())

def choose_places(script, rng):
    ch, S = script["channel"], script["scenes"]; allowed = UZ_PLACES if ch == "uz" else EN_PLACES
    if script.get("snow"): allowed = ["park", "camp", "town", "office", "flat"] + (["choyxona"] if ch == "uz" else [])   # winter holidays
    allshow = [e for s in S for e in s.get("show", [])]; whole = {p: sum(e in THEME[p] for e in allshow) for p in allowed}
    res = []; used = {}; top = max(allowed, key=lambda p: whole[p]); sky = about_space(script)
    for k, s in enumerate(S):
        best = {}
        for p in allowed:
            hit = sum((1.6 if i == 0 else 1) for i, e in enumerate(s.get("show", [])) if e in THEME[p])
            v = hit * 2 + min(whole[p], 4) * 0.45 + (0.5 if p in PLAIN[ch] else 0) + (1.3 if p in NEAR[top] else 0) + rng.random() * 0.8 - used.get(p, 0) * 1.5
            if sky: v += SPACE_FIT.get(p, 0) + (used.get(p, 0) * 1.1 if p == "space" else 0)
            if res and res[-1] == p: v -= 9
            if p in ("stadium", "office", "shop") and not hit and p != top: v -= 1.5
            if p in ("reef", "space") and not hit and whole[p] < 2: v -= 9
            if p == "camp" and not hit and not sky: v -= 3   # night only when the words call for it
            if p == "oldcity" and ch == "en" and not hit: v -= 4
            best[p] = v
        p = s["place"] if s.get("place") in PLACE_NAMES else max(best, key=best.get); res.append(p); used[p] = used.get(p, 0) + 1   # a script may name the place itself
    return res

def norm(s): return re.sub(r"[^\w']", "", s.lower().replace("’", "'").replace("ʻ", "'").replace("‘", "'"))

def punct(words, text):
    """keep a closing apostrophe that belongs to the word (yog', tog')"""
    pos = 0
    for w in words:
        i = text.find(w["text"], pos)
        if i < 0: continue
        j = i + len(w["text"])
        if j < len(text) and text[j] in "'’ʻ‘" and (j + 1 == len(text) or not text[j + 1].isalpha()):
            j += 1
            while j < len(text) and text[j] in ".,!?:;…": j += 1
            w["text"] = text[i:j]
        pos = j
    return words

def svg_uri(name):
    """Vector picture from the Fluent set (MIT licence), cached on disk."""
    key = name.lower().strip(); p = EMOJI_INDEX.get(key)
    if not p: return None
    q = p.replace("/3D/", "/Color/").replace("_3d", "_color").replace(".png", ".svg"); f = SVG / q.split("/")[-1]
    if not f.exists():
        SVG.mkdir(parents=True, exist_ok=True)
        for k in range(4):
            try: urllib.request.urlretrieve(EMOJI_BASE + urllib.parse.quote(q), f); break
            except Exception as e:
                if k == 3: print("no picture", name, e, flush=True); return None
                time.sleep(2 * k + 1)
    return "data:image/svg+xml;base64," + base64.b64encode(natural(f.read_text(encoding="utf8"), key).encode()).decode()

LIFT = {"speaking head": (205, .38), "busts in silhouette": (205, .38), "footprints": (28, .42), "paw prints": (28, .42), "chess pawn": (36, .4), "people hugging": (200, .36), "musical notes": (188, .5), "musical note": (188, .5)}   # drawn almost black: give them a colour that reads at night too
RECOLOUR = {"bird": (28, .42, .82)}   # name: hue, saturation, lightness factor (the set draws it hot pink)
def natural(svg, name):
    """The Fluent set uses neon pinks and magentas. Turn them into natural reds and soft pinks (standing colour rule)."""
    def fix(m):
        h = m[1]; r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; H, L, S = colorsys.rgb_to_hls(r, g, b); H *= 360
        if name in LIFT: return "#" + "".join(f"{round(v * 255):02X}" for v in colorsys.hls_to_rgb(LIFT[name][0] / 360, .32 + L * .56, LIFT[name][1]))
        if S < .5 or not 280 <= H <= 352: return m[0]
        if name in RECOLOUR: H, S, L = RECOLOUR[name][0], RECOLOUR[name][1], L * RECOLOUR[name][2]
        else: H, S = 356 + (H - 356) * .3, S * (.78 if L < .62 else .7)
        return "#" + "".join(f"{round(v * 255):02X}" for v in colorsys.hls_to_rgb((H % 360) / 360, L, S))
    return re.sub(r"#([0-9A-Fa-f]{6})\b", fix, svg)

# ---------------------------------------------------------------- voice + plan
def plan(script, work):
    ch = script["channel"]; name = f"{ch}-{script['date']}"; rng = random.Random(name); voice = script.get("voice", DEFAULT_VOICE[ch]); rate = script.get("rate", "+0%")
    async def speak():
        return await asyncio.gather(*[tts(s["say"], s.get("voice", voice), s.get("rate", rate), work / f"s{k}.mp3") for k, s in enumerate(script["scenes"])])
    rec = ROOT / "content" / ch / "voice" / script["date"]; J = json.loads((rec / "words.json").read_text()) if (rec / "words.json").exists() else None
    if J and J["say"] == [s["say"] for s in script["scenes"]]:  # acted voice recorded by daily_voice.py
        allw = J["words"]; print("recorded voice", rec)
        for k in range(len(allw)): shutil.copy(rec / f"s{k}.mp3", work / f"s{k}.mp3")
    else: allw = asyncio.run(speak())
    t = 0.22; gap = 0.26; SC = []; parts = []
    for k, s in enumerate(script["scenes"]):
        w = punct(attach_punctuation(allw[k], s["say"]), s["say"]); d = duration(work / f"s{k}.mp3"); end = max([x["t"] + x["d"] for x in w] or [d]) + 0.12; d = min(d, end)
        SC.append(dict(src=s, v0=t, v1=t + d, w=[[round(t + x["t"], 3), round(t + x["t"] + x["d"], 3), x["text"]] for x in w])); parts.append((work / f"s{k}.mp3", t)); t += d + gap
    total = round(t + 0.75, 2); places = choose_places(script, rng); light = "dusk" if rng.random() < 0.25 else "day"
    img, scenes, bigs, wipes, caps, fx = {}, [], [], [], [], []; ACC = ["#e8743a", "#2f8f9a", "#d8a02e", "#b8503f", "#4f8a4a"]; acc = rng.randrange(5); n = len(SC)
    for k, q in enumerate(SC):
        s = q["src"]; t0 = 0 if k == 0 else round(q["v0"] - 0.14, 3); t1 = total if k == n - 1 else round(SC[k + 1]["v0"] - 0.14, 3); d = t1 - t0; last = k == n - 1; w = q["w"]
        near = lambda x: min((a[0] for a in w), key=lambda v: abs(v - x), default=x)
        expr, arm = None, None; names = []
        for e in s.get("show", []):
            e = e.lower().strip()
            if e in FACES: expr, arm = FACES[e]
            if e in FACES or e in SWAP:
                if e in SWAP and SWAP[e] in EMOJI_INDEX and len(s["show"]) < 3: names.append(SWAP[e])
            else: names.append(e)
        if last: names = [x for x in names if x != "speech balloon"][:1] or ["bell"]
        names = list(dict.fromkeys(names))[:3]; pics = []
        for i, e in enumerate(names):
            u = svg_uri(e)
            if u: img[e] = u; pics.append(e)
        props = [dict(n=e, m=motion(e), t=round(t0 + 0.16 if i == 0 else near(t0 + d * (0.08 + 0.84 * i / len(pics))) - 0.06, 3)) for i, e in enumerate(pics)]
        side = 1 if k % 2 == 0 else -1; bigT = None
        if s.get("big"):
            toks = [norm(x) for x in s["big"].split() if len(norm(x)) > 2]; hit = next((h for h in ([a[0] for a in w if norm(a[2])[:4] == x[:4]] for x in toks) if h), [])
            bigT = round(max(t0 + 0.35, (hit[0] if hit else near(t0 + d * 0.42)) - 0.05), 3); bigs.append(dict(t0=bigT, t1=round(min(t1 - 0.12, bigT + 3.4), 3), s=s["big"].upper(), c=["#ffd447", "#ffffff"][0])); fx.append((bigT, "big"))
        # shots: cut on a word, 2 or 3 per scene
        pat = (["W", "M"] if last else [["W", "M"], ["M", "C"], ["W", "H"], ["M", "H"], ["C", "M"]][(k + acc) % 5]) if props else ["M", "C"]
        if k == 0: pat = ["M", "H"] if props else ["M", "C"]
        if d > 5.6 and not last: pat = pat + [{"H": "M", "M": "C", "C": "H" if props else "W"}[pat[-1]]]
        if s.get("big"): pat = [x if x != "C" else "M" if i and pat[i - 1] != "M" else "W" for i, x in enumerate(pat)]
        if d < 2.6: pat = pat[:1]
        cuts = [t0] + [round(near(t0 + d * i / len(pat)) - 0.05, 3) for i in range(1, len(pat))]; shots = [dict(t=c, k=x, side=side) for c, x in zip(cuts, pat) if c < t1 - 0.7]
        for h in shots[1:]: fx.append((h["t"], "cut"))
        # gestures: a new hand shape about once a second, pointing at each new picture
        A = [[t0 - 9, "rest"]]; pt = "ptR" if side > 0 else "ptL"; g = t0 + 0.12; marks = {round(p["t"], 2): pt for p in props}
        if bigT: marks[round(bigT, 2)] = "up"
        seq = sorted(marks.items()); idle = ["both", "R" if side > 0 else "L", "rest", "both", arm or "chin"]; j = 0
        for i, (mt, a) in enumerate(seq):
            A.append([mt, a]); g = mt + rng.uniform(0.95, 1.3); stop = seq[i + 1][0] if i + 1 < len(seq) else t1
            while g < stop - 0.45: A.append([round(g, 2), idle[j % 5]]); j += 1; g += rng.uniform(0.85, 1.35)
        if last: A = [[t0 - 9, "rest"], [t0 + 0.15, "wave"], [t0 + 1.5, "both"], [t0 + 2.7, pt], [t1 - 0.9, "wave"]]
        qm, ex = s["say"].count("?"), s["say"].count("!"); e1 = expr or ("open" if qm else "laugh" if ex and (k == n - 1 or rng.random() < 0.35) else ["smile", "smirk", "open", "smile"][(k + acc) % 4])
        enter = "hop" if k == 0 else ["run", "drop", "hop"][(k + acc) % 3]; indoor = places[k] not in OUT
        scenes.append(dict(t0=t0, t1=t1, place=places[k], light=None if indoor else light, expr=e1, expr2="smile" if e1 != "smile" else "laugh", arms=A, props=props, shots=shots, big=bool(s.get("big")), bigT=bigT, enter=enter))
        if scenes[-1]["light"] is None: del scenes[-1]["light"]
        if places[k] == "choyxona": scenes[-1]["light"] = "dusk"
        if k: wipes.append(dict(t=t0, d=side, c=ACC[(acc + k) % 5])); fx.append((t0, "wipe"))
        for p in props: fx.append((p["t"], "pop:" + p["m"]))
        # caption groups
        g = []
        for i, a in enumerate(w):
            g.append(a); txt = " ".join(x[2] for x in g); brk = a[2][-1:] in ".,!?:;…"
            if len(g) >= 3 or len(txt) >= 17 or brk or i == len(w) - 1: caps.append(g); g = []
    C = [dict(t0=round(g[0][0], 3), w=[[a[0], max(a[1], g[i + 1][0] if i + 1 < len(g) else a[1]), a[2]] for i, a in enumerate(g)]) for g in caps]
    for i, c in enumerate(C): e = c["w"][-1][1]; nx = C[i + 1]["t0"] if i + 1 < len(C) else total; c["t1"] = round(nx - 0.04 if nx - e < 0.45 else e + 0.3, 3)
    if script.get("hook"): h1 = min([2.3] + [b["t0"] - 0.05 for b in bigs]); bigs.insert(0, dict(t0=0.0, t1=max(1.2, h1), s=script["hook"].upper(), c="#ffd447"))
    L = scenes[-1]; ct = L["t0"] + 0.35; press = ct + min(1.7, (total - ct) * 0.5); fx += [(ct, "pop:bob"), (press, "press")]
    T = dict(uz=dict(text="OBUNA BO'LING", done="OBUNA BO'LDINGIZ"), en=dict(text="SUBSCRIBE", done="SUBSCRIBED"))[ch]
    DK = dict(host="boy" if ch == "uz" else "max", TOTAL=total, scenes=scenes, bigs=bigs, wipes=wipes, caps=C, snow=bool(script.get("snow")), cta=dict(t0=ct, t1=total, **T), img=img)
    return DK, parts, sorted(fx), places

def decode(p, ch=1):
    return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), "-ar", "44100", "-ac", str(ch), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)

def voice_track(parts, total):
    v = np.zeros(int(total * 44100) + 1)
    for p, t in parts:
        x = decode(p); i = int(t * 44100); m = min(len(x), len(v) - i); v[i:i + m] += x[:m]
    return v

def envelope(v, total):
    n = int(total * 15) + 2; h = 44100 // 15; e = np.array([np.sqrt(np.mean(v[i * h:(i + 1) * h] ** 2)) if i * h < len(v) - 10 else 0 for i in range(n)]); ref = np.percentile(e[e > 0.005], 85) if (e > 0.005).any() else 1
    return [round(float(min(1, x / ref)), 2) for x in e]

# ---------------------------------------------------------------- picture
ARGS = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]

def serve(folder):
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(folder))); threading.Thread(target=s.serve_forever, daemon=True).start(); return s

VIEW = {"width": 540, "height": 960}  # blok/build.py sets a wide one for 16:9 films
async def worker(url, frames, out, log):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        kw = {"executable_path": os.environ["CARTOON_BROWSER"]} if os.environ.get("CARTOON_BROWSER") else {}
        br = await p.chromium.launch(args=ARGS, **kw); pg = await br.new_page(viewport=VIEW, device_scale_factor=2); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)[:300])); await pg.goto(url, wait_until="commit", timeout=240000); await pg.wait_for_function("window.ready===true", timeout=400000); await pg.wait_for_timeout(400)
        while True:
            try: f = frames.pop(0)
            except IndexError: break
            for g in range(f, min(f + 12, log["n"])):
                fn = out / f"f{g:05d}.jpg"
                if fn.exists(): continue
                await pg.evaluate(f"R({g / FPS:.5f})"); b = await pg.screenshot(type="jpeg", quality=93); fn.with_suffix(".tmp").write_bytes(b); fn.with_suffix(".tmp").rename(fn); log["d"] += 1
                if log["d"] % 150 == 0: print(f"{log['d']} frames, {(time.time() - log['t']) / log['d']:.2f} s each", flush=True)
            if errs: raise RuntimeError("page error: " + errs[0])
        await br.close()

def render(site, total, out, workers):
    out.mkdir(exist_ok=True); n = int(total * FPS); s = serve(site); url = f"http://127.0.0.1:{s.server_address[1]}/dk.html"; frames = list(range(0, n, 12)); log = dict(n=n, d=0, t=time.time())
    async def go(): await asyncio.gather(*[worker(url, frames, out, log) for _ in range(workers)])
    asyncio.run(go()); s.shutdown(); miss = [i for i in range(n) if not (out / f"f{i:05d}.jpg").exists()]
    if miss: raise RuntimeError(f"{len(miss)} frames missing")
    return n

def make_site(DK, site):
    shutil.copytree(PAGE, site, dirs_exist_ok=True)
    (site / "dkdata.js").write_text('window.D={"S":[],"TOTAL":30,"END_N":999,"subs":[]};window.DK=' + json.dumps(DK, ensure_ascii=False) + ";")

def main(path, out_dir, only_plan=False):
    script = json.loads(Path(path).read_text()); ch = script["channel"]; name = f"{ch}-{script['date']}"; out = Path(out_dir).resolve(); work = out / f"{name}.work"; work.mkdir(parents=True, exist_ok=True)
    DK, parts, fx, places = plan(script, work); total = DK["TOTAL"]; v = voice_track(parts, total); DK["env"] = envelope(v, total); make_site(DK, work / "site")
    (work / "plan.json").write_text(json.dumps(dict(DK=DK | {"img": list(DK["img"])}, fx=fx), ensure_ascii=False, indent=1))
    print(name, f"{total:.1f}s", " > ".join(places), flush=True)
    import cartoon_audio
    cartoon_audio.mix(v, fx, DK, script, name, work / "mix.wav")
    if only_plan: return
    fr = work / "fr"; workers = int(os.environ.get("CARTOON_WORKERS", max(2, os.cpu_count() or 2))); n = render(work / "site", total, fr, workers)
    final = out / f"{name}.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(fr / "f%05d.jpg"), "-i", str(work / "mix.wav"), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{n / FPS:.3f}", "-movflags", "+faststart", str(final)])
    meta = {k: script[k] for k in ("title", "description", "tags") if k in script}; meta.update(channel=ch, date=script["date"], madeForKids=script.get("madeForKids", False), language="uz" if ch == "uz" else "en", video=final.name)
    (out / f"{name}.meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1)); shutil.rmtree(fr); print(f"DONE {final} ({total:.1f}s)")

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]; main(a[0], a[1] if len(a) > 1 else "out", "--plan" in sys.argv)
