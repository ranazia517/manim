"""Page builder for the playlists of ages 3 to 8: full-screen pictures, a narrator and Pip the bird."""
import json
import os
import re
import shutil
import sys
from pathlib import Path

HOME = Path(__file__).resolve().parents[1]
os.environ["COURSE"] = str(HOME)
PLAN = json.loads((HOME / "plan.json").read_text())
EYFS = "Department for Education, Early years foundation stage framework (England): https://www.gov.uk/government/publications/early-years-foundation-stage-framework--2"
WHO = "World Health Organization, screen time under 5: https://www.who.int/news/item/24-04-2019-to-grow-up-healthy-children-need-to-sit-less-and-play-more"

NC = "Department for Education, National curriculum in England, {0} programmes of study: https://www.gov.uk/government/publications/national-curriculum-in-england-{1}-programmes-of-study"

SPOKEN = {"Schrödinger": "Schrodinger", "Gödel": "Girdle", "ångström": "angstrom"}  # words that the voice does not know


def script(slug, title, yt, about, home, learn, lines, sounds=(), tags=(), refs=(), speed=0.76, slower=1.45):
    """lines: (id, words, pause after); pauses are stretched by `slower`, to give small children time. Words that start with "Pip:" are spoken by Pip.
    home: what a grown-up can do with the child afterwards. sounds: (moment, name) or (moment, name, loudness)."""
    num, here = slug.split("-")[0], HOME / "lessons" / slug
    (here / "assets").mkdir(parents=True, exist_ok=True)
    k = next(i for i, p in enumerate(PLAN) if p["lesson"] == num)
    assert PLAN[k]["title"] == title, (PLAN[k]["title"], title)
    sources = [EYFS, WHO] if int(num.split(".")[0]) < 6 else [NC.format("mathematics", "mathematics") if PLAN[k]["subject"] == "Math" else NC.format("science", "science")]
    out = []
    for i, (key, text, pause) in enumerate(lines):
        o = {"id": key, "text": text, "pause": round(pause * slower, 2)}
        if text.startswith("Pip:"):
            o |= {"say": text[4:].strip(), "voice": "af_bella", "speed": 0.78, "pitch": 1.28}
        if "Brr" in text:  # the voice would spell it out, letter by letter; it does that with "Shh" too
            o["say"] = text.replace("Brr", "Burr")
        for w, spoken in SPOKEN.items():
            if w in o.get("say", text):
                o["say"] = o.get("say", text).replace(w, spoken)
        out.append(o)
    out[0]["chapter"] = title
    o = {"title": f"{num} {title}", "voice": "af_heart", "speed": speed, "lead_in": 2.75, "tail": 1.4,
         "youtube": {"title": yt, "about": f"{about}\n\nFor grown-ups, away from the screen: {home}", "learn": learn,
                     "references": [*refs, *sources], "tags": list(tags), "next": f'{PLAN[(k + 1) % len(PLAN)]["lesson"]} {PLAN[(k + 1) % len(PLAN)]["title"]}'},
         "sounds": [["0.35", "jingle", 0.5], ["2.0", "whoosh", 0.5], *map(list, sounds)], "lines": out}
    (here / "script.json").write_text(json.dumps(o, indent=1, ensure_ascii=False) + "\n")
    if not (here / "index.html").exists():
        (here / "index.html").write_text('<div id="root" data-duration="1"></div><audio data-duration="1">')


def page(slug, js):
    here = HOME / "lessons" / slug
    lesson = next(p for p in PLAN if p["lesson"] == slug.split("-")[0])
    title = lesson["title"]
    paper = int(slug.split(".")[0]) >= 9
    kid = '"EB Garamond", serif; font-weight: 500; font-variant-numeric: lining-nums tabular-nums' if paper else '"Baloo 2", sans-serif; font-weight: 700'
    load = '500 100px "EB Garamond"' if paper else '700 100px "Baloo 2"'
    baloo = "" if paper else '\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@700&display=block" />'
    cues = here / "assets/cues.js"
    total = float(re.search(r"TOTAL = ([\d.]+)", cues.read_text())[1]) if cues.exists() else 1
    for f in ("kids.js", "props.js"):
        shutil.copy(HOME / "shared" / f, here / "assets" / f)
    (here / "index.html").write_text(f'''<!doctype html>
<html lang="en" data-resolution="landscape">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<title>{slug.split("-")[0]} {title}</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="assets/cues.js"></script>
<script src="assets/lesson.js"></script>
<script>window.AGE = {slug.split(".")[0]};{f' window.SUBJECT = "{lesson["subject"]}";' if paper else ""}</script>
<script src="assets/kids.js"></script>
<script src="assets/props.js"></script>
<link rel="stylesheet" href="assets/lesson.css" />{baloo}
<style>#art text.kid {{ font-family: {kid}; stroke: none; }}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1920" data-height="1080">
  <svg id="art" viewBox="0 0 1920 1080"></svg>
  <audio id="voice" class="clip" data-start="0" data-duration="{total - 1.4:.2f}" data-track-index="1" data-volume="1" src="assets/voice.wav"></audio>
</div>
<script>
document.fonts.load('{load}');
const {{ $, at, go, line, show, track, set, add, clamp }} = L;
const {{ C, G, put, op, dot, oval, box, shape, ln, say, pop, hop, hops, during, shake, cloud, meadow, room, kid, pip, wave, palm, arrow, claps, badge, counter, stars, ring, trip, scenes, film, crew, wash }} = K, {{ now }} = K;
{{ // the lesson
{js.strip()}
}}
</script>
</body>
</html>
''')
