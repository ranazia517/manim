"""Writes a lesson's script.json and index.html. Used by the files in modules/."""
import json
import os
import re
from pathlib import Path

# COURSE is the folder of the course to build: this one unless it is set.
HOME = Path(os.environ.get("COURSE", Path(__file__).parent)).resolve()
ROOT = HOME / "lessons"
PLAN = [f'{p["lesson"]} {p["title"]}' for p in json.loads((HOME / "plan.json").read_text())]

# Books that many lessons refer to.
MML = "Deisenroth, Faisal and Ong, Mathematics for Machine Learning (free PDF): https://mml-book.github.io/"
GBC = "Goodfellow, Bengio and Courville, Deep Learning: https://www.deeplearningbook.org/"
ALG = "OpenStax, Algebra and Trigonometry 2e (free): https://openstax.org/details/books/algebra-and-trigonometry-2e"
BOP = "Richard Hammack, Book of Proof (free): https://richardhammack.github.io/BookOfProof/"


# A sum or product sign with its limits, and a fraction.
op = lambda s, top, bot: f"<span class='op'><small>{top}</small><b>{s}</b><small>{bot}</small></span>"
frac = lambda a, b: f"<span class='op'><span style='border-bottom:5px solid;padding:0 14px'>{a}</span><span>{b}</span></span>"
r = lambda s: f"<span class='red'>{s}</span>"
b = lambda s: f"<span class='blue'>{s}</span>"
g = lambda s: f"<span class='shade'>{s}</span>"
# Drawing parts that several of these lessons use.
C = r'''const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b", PALE = "#d9d1c0";
const T = (x, y, s, cls = "", p = "art", a = "middle") => add("text", { x, y, "text-anchor": a, class: cls, text: s }, p);
const box = (x, y, w, h, fill, p, more = {}) => add("rect", { x, y, width: w, height: h, fill, ...more }, p);
const grp = (p = "art") => add("g", {}, p), ln = (d, stroke, w, p, more = {}) => add("path", { d, fill: "none", stroke, "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round", ...more }, p);
const rng = (s) => () => { s = (s + 0x6d2b79f5) | 0; let v = Math.imul(s ^ (s >>> 15), 1 | s); v = (v + Math.imul(v ^ (v >>> 7), 61 | v)) ^ v; return ((v ^ (v >>> 14)) >>> 0) / 4294967296; };
const gauss = (u) => () => Math.sqrt(-2 * Math.log(1 - u())) * Math.cos(2 * Math.PI * u());
const bell = (x, m = 0, s = 1) => Math.exp(-0.5 * ((x - m) / s) ** 2) / (s * Math.sqrt(2 * Math.PI));
const mix = (a, c, k) => a + (c - a) * k, lerp = (p, q, k) => p.map((v, i) => mix(v, q[i], k));
// The region under f between a and c, drawn on plane P.
const under = (P, f, a, c, n = 120) => { if (c - a < 1e-6) return ""; let d = `M${P.X(a).toFixed(1)} ${P.Y(0).toFixed(1)}`; for (let i = 0; i <= n; i++) { const x = a + ((c - a) * i) / n; d += `L${P.X(x).toFixed(1)} ${P.Y(f(x)).toFixed(1)}`; } return d + `L${P.X(c).toFixed(1)} ${P.Y(0).toFixed(1)}Z`; };
// Bars standing on y = base: x of the first, step, width.
const bars = (n, x0, dx, w, base, fill, p) => { const e = Array.from({ length: n }, (_, i) => box(x0 + i * dx, base, w, 0, fill, p)); return (i, h) => set(e[i], { y: base - h, height: Math.max(0, h) }); };
const base = (x1, x2, y, p) => ln(`M${x1} ${y}H${x2}`, INK, 5, p);
'''
# A line of code in the art.
code = lambda y, s, i, o, c="": f'<text class="mono {c}" x="135" y="{y}" xml:space="preserve" data-in="{i}" data-out="{o}">{s}</text>'


def script(slug, title, yt, about, learn, refs, lines, tags=()):
    """lines: (id, words, pause after, optional chapter name)."""
    num, here = slug.split("-")[0], ROOT / slug
    (here / "assets").mkdir(parents=True, exist_ok=True)
    k = next(i for i, p in enumerate(PLAN) if p.startswith(num + " "))
    o = {"title": f"{num} {title}", "voice": "af_heart", "speed": 0.95, "lead_in": 0.8, "tail": 1.5,
         "youtube": {"title": yt, "about": about, "learn": learn, "references": refs, "tags": list(tags),
                     "next": PLAN[k + 1] if k + 1 < len(PLAN) else "the capstone"},
         "lines": [{"id": a[0], "text": a[1], "pause": a[2], **({"chapter": a[3]} if len(a) > 3 else {})} for a in lines]}
    (here / "script.json").write_text(json.dumps(o, indent=1, ensure_ascii=False) + "\n")
    page = here / "index.html"
    if not page.exists():
        page.write_text('<div id="root" data-duration="1"></div><audio data-duration="1">')
    sample = Path(__file__).parent / "lessons/2.4-dot-product"
    (here / "hyperframes.json").write_text((sample / "hyperframes.json").read_text())
    (here / "package.json").write_text((sample / "package.json").read_text().replace("2-4-dot-product", slug.replace(".", "-").lower()))
    (here / "meta.json").write_text(json.dumps({"id": "lesson-" + slug.replace(".", "-"), "name": o["title"]}) + "\n")


def d(top, cls, html, i=None, o=None, style=""):
    """Words in the right column, `top` pixels down, from moment i to moment o."""
    a = f' data-in="{i}"' if i else ""
    b = f' data-out="{o}"' if o else ""
    return f'    <div class="{cls}" style="top: {top}px;{" " + style if style else ""}"{a}{b}>{html}</div>\n'

def page(slug, title, first, side, quiz, answer, end, nxt, js, svg="", css=""):
    num = slug.split("-")[0]
    side = d(380, "mid q", num, 0.1, first) + d(450, "title", title, 0.1, first) + side
    side += d(300, "mid q", "Your turn", "quiz", "end-0.4")
    side += "".join(d(t, c, h, "quiz+" + str(0.3 + k * 1.2), "end-0.4") for k, (t, c, h) in enumerate(quiz))
    side += '    <div id="wait" style="top: 600px; width: 640px; height: 10px; background: var(--ink); transform-origin: 0 50%"></div>\n'
    side += "".join(d(t, c, h, i, "end-0.4") for t, c, h, i in answer)
    side += d(350, "eq", end, "end", None, "white-space: normal; width: 660px; line-height: 1.1") + d(780, "mid q", "Next: " + nxt, "end+0.8")
    html = f'''<!doctype html>
<html lang="en" data-resolution="landscape">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<title>{num} {re.sub("<[^>]+>", "", title)}</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="assets/cues.js"></script>
<script src="assets/lesson.js"></script>
<link rel="stylesheet" href="assets/lesson.css" />
{f"<style>{css}</style>" if css else ""}</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="1" data-width="1920" data-height="1080">
  <svg id="art" viewBox="0 0 1920 1080">{svg}</svg>
  <div class="side">
{side}  </div>
  <audio id="voice" class="clip" data-start="0" data-duration="1" data-track-index="1" data-volume="1" src="assets/voice.wav"></audio>
</div>
<script>
const {{ $, at, go, line, show, track, set, add, fix, arrow, plane, numline, lesson, clamp, R }} = L;
{js.strip()}
</script>
</body>
</html>
'''
    p = ROOT / slug / "index.html"
    cues = ROOT / slug / "assets/cues.js"
    if cues.exists():
        total = float(re.search(r"TOTAL = ([\d.]+)", cues.read_text())[1])
        html = html.replace('data-start="0" data-duration="1" data-w', f'data-start="0" data-duration="{total}" data-w').replace('data-duration="1" data-track', f'data-duration="{total - 1.5:.2f}" data-track')
    p.write_text(html)
