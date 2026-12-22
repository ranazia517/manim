"""What every module of this course uses: the page builder of the math course,
and a kit of friendly pictures (robot, people, speech bubbles, tiles)."""
import os
import sys
from pathlib import Path

HOME = Path(__file__).resolve().parents[1]
os.environ["COURSE"] = str(HOME)
sys.path[:0] = [str(HOME.parent / "course"), str(HOME.parent / "course/modules")]
from build import *  # noqa: E402,F403

KIT = C + r'''const SOFT = "#e6ddca", CREAM = "#fffdf7", GREY = "#7d8a99", GREEN = "#3f7d4e";
const G = (p = "art") => add("g", {}, p);
// Move, size and turn a drawing; fade it.
const put = (e, x, y, s = 1, a = 0) => { e.setAttribute("transform", `translate(${x.toFixed(2)} ${y.toFixed(2)}) rotate(${a}) scale(${s})`); return e; };
const op = (e, v) => { e.style.opacity = v; return e; };
const dot = (x, y, r, c, p, more = {}) => add("circle", { cx: x, cy: y, r, fill: c, ...more }, p);
// Several lines of text; returns them.
const para = (x, y, lines, cls = "", p = "art", a = "start", lh = 66) => lines.map((s, i) => T(x, y + i * lh, s, cls, p, a));
// The first n words of a list of lines, for text that appears word by word.
const typed = (els, lines, n) => els.forEach((e, i) => { const w = lines[i].split(" "); set(e, { text: w.slice(0, Math.max(0, Math.floor(n))).join(" ") }); n -= w.length; });
const count = (lines) => lines.join(" ").split(" ").length;
// A word on a coloured tile, centred on its own origin.
const tile = (w, h, s, fill, p, cls = "on", more = {}) => { const g = G(p); g.box = box(-w / 2, -h / 2, w, h, fill, g, { rx: 16, ...more }); g.say = T(0, 17, s, cls, g); return g; };
// The robot that stands for the model, about 220 wide, centred on its origin.
const bot = (p = "art", c = INK) => {
  const g = G(p); ln("M0 -92V-128", c, 10, g); dot(0, -136, 15, GOLD, g);
  box(-110, -92, 220, 196, c, g, { rx: 46 }); box(-84, -66, 168, 104, CREAM, g, { rx: 30 });
  const e = [-36, 36].map((x) => add("ellipse", { cx: x, cy: -22, rx: 12, ry: 15, fill: INK }, g)); ln("M-20 10Q0 26 20 10", INK, 7, g); g.slot = box(-52, 62, 104, 14, GOLD, g, { rx: 7 });
  g.look = (dx, dy = 0, t = 0) => { const shut = (t % 4.3) > 4.15 ? 0.15 : 1; e.forEach((q, i) => set(q, { cx: [-36, 36][i] + dx * 14, cy: -22 + dy * 10, ry: 15 * shut })); };
  return g;
};
// A person, about 150 wide and 220 high, centred.
const man = (c, p = "art") => { const g = G(p); dot(0, -58, 48, c, g); add("path", { d: "M-78 110V60A78 70 0 0 1 78 60V110Z", fill: c }, g); return g; };
// A speech bubble with its tail at the bottom left ("l") or right ("r"), or none.
const bubble = (x, y, w, h, p, side = "l", fill = CREAM, edge = INK) => { const g = G(p), r = 34, t = side === "l" ? `H${x + 110}L${x + 40} ${y + h + 46}L${x + 54} ${y + h}` : side === "r" ? `H${x + w - 54}L${x + w - 40} ${y + h + 46}L${x + w - 110} ${y + h}` : "";
  add("path", { d: `M${x + r} ${y}H${x + w - r}Q${x + w} ${y} ${x + w} ${y + r}V${y + h - r}Q${x + w} ${y + h} ${x + w - r} ${y + h}${t}H${x + r}Q${x} ${y + h} ${x} ${y + h - r}V${y + r}Q${x} ${y} ${x + r} ${y}Z`, fill, stroke: edge, "stroke-width": 6, "stroke-linejoin": "round" }, g); return g; };
// A closed book standing up, its foot on the origin.
const book = (w, h, c, p) => { const g = G(p); box(-w / 2, -h, w, h, c, g, { rx: 6 }); box(-w / 2, -h + 22, w, 9, CREAM, g, { opacity: 0.7 }); box(-w / 2, -34, w, 9, CREAM, g, { opacity: 0.7 }); return g; };
// The cat Biscuit, about 220 wide, centred.
const cat = (p, c = "#d9822b") => { const g = G(p); add("path", { d: "M-88 -20L-84 -112L-28 -78A100 88 0 0 1 28 -78L84 -112L88 -20A92 84 0 1 1 -88 -20Z", fill: c }, g);
  for (const x of [-36, 36]) { add("ellipse", { cx: x, cy: -8, rx: 15, ry: 19, fill: CREAM }, g); add("ellipse", { cx: x, cy: -8, rx: 5, ry: 15, fill: INK }, g); }
  add("path", { d: "M-10 24H10L0 36Z", fill: INK }, g); ln("M0 36V46M0 46Q-14 60 -28 48M0 46Q14 60 28 48M-52 28L-118 16M-52 38L-118 44M52 28L118 16M52 38L118 44", INK, 5, g); return g; };
const tick = (x, y, p, c = GREEN, s = 1) => ln(`M${x - 24 * s} ${y}L${x - 6 * s} ${y + 20 * s}L${x + 28 * s} ${y - 24 * s}`, c, 13 * s, p);
const cross = (x, y, p, c = RED, s = 1) => ln(`M${x - 22 * s} ${y - 22 * s}L${x + 22 * s} ${y + 22 * s}M${x + 22 * s} ${y - 22 * s}L${x - 22 * s} ${y + 22 * s}`, c, 13 * s, p);
// A car seen from the side, 620 wide, its wheels on the origin, nose to the left. g.nose holds the engine, g.seat the driver.
const car = (c, p) => { const g = G(p); add("path", { d: "M-310 -52V-130Q-302 -172 -230 -182L-150 -188L-82 -292Q-72 -306 -46 -306H118Q146 -306 160 -290L226 -188L280 -178Q310 -170 310 -130V-52Z", fill: c }, g);
  add("path", { d: "M-112 -190L-58 -280H34V-190Z", fill: CREAM }, g); add("path", { d: "M54 -190V-280H112Q124 -280 132 -270L184 -190Z", fill: CREAM }, g); g.seat = put(G(g), -30, -190); g.nose = put(G(g), -222, -112);
  g.wheels = [-182, 190].map((x) => { const w = put(G(g), x, -56); dot(0, 0, 58, INK, w); dot(0, 0, 24, SOFT, w); ln("M0 -20V20M-20 0H20", INK, 5, w); return w; });
  g.roll = (d) => g.wheels.forEach((w, i) => put(w, i ? 190 : -182, -56, 1, (d / 58) * 57.3)); return g; };
// An engine, about 130 wide, centred.
const engine = (p, c = GOLD) => { const g = G(p); for (const x of [-42, 0, 42]) box(x - 13, -58, 26, 26, INK, g, { rx: 4 }); box(-64, -38, 128, 84, c, g, { rx: 12, stroke: INK, "stroke-width": 6 }); g.gear = put(G(g), 0, 4); dot(0, 0, 24, INK, g.gear); ln("M0 -30V30M-30 0H30M-21 -21L21 21M21 -21L-21 21", INK, 9, g.gear); dot(0, 0, 10, c, g.gear); g.turn = (a) => put(g.gear, 0, 4, 1, a); return g; };
// A sheet of paper with a border.
const sheet = (x, y, w, h, p, fill = CREAM, edge = INK) => box(x, y, w, h, fill, p, { rx: 14, stroke: edge, "stroke-width": 6 });
'''

# Chat messages: CHAT is KIT plus me(...) (blue, on the right) and it(...) (the model, on the left).
CHAT = KIT + r'''const msg = (p, x, y, w, lines, mine) => { const g = G(p), h = lines.length * 62 + 44; box(x, y, w, h, mine ? BLUE : SOFT, g, { rx: 34 }); g.t = para(x + 36, y + 66, lines, mine ? "on" : "bare", g, "start", 62); g.h = h; return g; };
const me = (p, y, lines, w = 640) => msg(p, 1010 - w, y, w, lines, 1), it = (p, y, lines, w = 700) => msg(p, 110, y, w, lines, 0);
// A drawing that pops in: grows a little and appears.
const pop = (e, x, y, k, s = 1) => { put(e, x, y, s * (0.8 + 0.2 * k)); return op(e, k); };
'''


def spoken(slug, **words):
    """Say a name in another spelling, for names that the voice reads wrongly; the captions keep the real one."""
    p = ROOT / slug / "script.json"
    o = json.loads(p.read_text())
    for x in o["lines"]:
        say = x["text"]
        for a, b in words.items():
            say = say.replace(a.replace("_", "-"), b)
        if say != x["text"]:
            x["say"] = say
    p.write_text(json.dumps(o, indent=1, ensure_ascii=False) + "\n")


# CHAT and coloured cards: chip(parent, x, y, w, h, words, colour), corner at (x, y).
CARDS = CHAT + r"""const chip = (p, x, y, w, h, s, c, cls = "on", a = "middle") => { const g = G(p); g.box = box(x, y, w, h, c, g, { rx: 20 }); g.t = T(a === "middle" ? x + w / 2 : x + 34, y + h / 2 + 16, s, cls, g, a); return g; };
const to = (x1, x2, y, p, c = GOLD) => add("path", { d: arrow(x1, y, x2, y, 14), fill: c }, p);
"""
