// Owen and others (2010), Nature: 11,430 people, six weeks, two training groups and a control group.
// Trained tasks improved a lot (0.72 to 1.63); untrained tests hardly moved, in any group.
C.bg = "#A6E8B4";
const G = "#0E7A4C", O = "#F58220";
const SHAPES = [(s) => dot(0, 0, s, C.a, 7), (s) => box(-s, -s, 2 * s, 2 * s, 12, C.b, 7), (s) => { g.beginPath(); g.moveTo(0, -s * 1.15); g.lineTo(s * 1.15, s * 0.9); g.lineTo(-s * 1.15, s * 0.9); g.closePath(); g.fillStyle = O; g.fill(); g.lineWidth = 7; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke(); }];
const card = (x, y, s, kind, open) => about(x, y, s, () => { g.scale(Math.max(0.04, Math.abs(Math.cos(open * Math.PI))), 1); const up = open > 0.5; box(-105, -130, 210, 260, 26, up ? C.paper : C.ink, 8); if (up) SHAPES[kind](52); else text("?", 0, 52, 150, C.bg); });
const DECK = [0, 1, 2, 2, 0, 1, 1, 2, 0];
const people = (n, step, tone) => { for (let i = 0; i < n; i++) if (now > at("a") + i * step) { const x = 125 + (i % 16) * 50.5, y = 560 + Math.floor(i / 16) * 60; dot(x, y - 9, 12, tone(i)); box(x - 16, y + 5, 32, 24, [14, 14, 0, 0], tone(i)); } };
const bars = (list, base, unit) => { box(100, base, 810, 12, 6, C.ink); list.forEach(([x, w, v, color, ref]) => { const h = v * unit * go(ref, 0.8); box(x - w / 2, base - h, w, h, [16, 16, 0, 0], color, 8); }); };

function scene() {
  if (during("hook", "a")) DECK.forEach((k, i) => card(235 + (i % 3) * 270, 465 + Math.floor(i / 3) * 312, 1.06, k, clamp((Math.sin(now * 2.1 - i * 1.3) + 0.45) * 3)));
  if (during("a", "b")) { text("11,430 people", 505, 430, 120, G); people(160, 0.012, (i) => [C.b, G, C.ink][i % 3]); text("6 weeks", 505, 1230, 90); source("Owen and colleagues, 2010, Nature", 1290); }
  if (during("b", "ask")) {
    [["b", "Group 1", "planning, reasoning", C.b, 0], ["b:memory-0.2", "Group 2", "memory, maths", G, 1], ["b:third-0.2", "Group 3", "looked up odd facts", O, 2]].forEach(([ref, a, b, color, i]) => about(505, 470 + i * 285, pop(ref), () => { box(-425, -115, 850, 240, 36, C.paper, 8); text(a, -190, -8, 82, color, "left"); text(b, -190, 75, 58, C.ink, "left", 700); if (i < 2) { card(-315, 5, 0.68, i, 1); } else { dot(-325, -15, 52, "#D9F1FF", 12); g.beginPath(); g.moveTo(-288, 24); g.lineTo(-245, 70); g.lineWidth = 22; g.lineCap = "round"; g.strokeStyle = C.ink; g.stroke(); } }));
    source("Owen and colleagues, 2010, Nature", 1230);
  }
  if (during("ask", "res")) { text("Who got sharper?", 505, 420, 106); student(200, 660, 1.05, C.b); student(505, 660, 1.05, G, { hair: "#C0762B" }); student(810, 660, 1.05, O); ["games", "games", "facts"].forEach((w, i) => text(w, 200 + i * 305, 935, 76, [C.b, G, O][i])); countdown("ask.end", 3, 505, 1110); }
  if (during("res", "but")) { text("At their own games", 505, 420, 96); for (let i = 0; i < 5; i++) { const h = (100 + i * 110) * go("res+" + (0.1 + i * 0.15).toFixed(2), 0.5); box(140 + i * 150, 1090 - h, 120, h, [18, 18, 0, 0], G, 8); } box(100, 1090, 810, 12, 6, C.ink); tag("res:better", "much better", 390, 620, 90, G, -0.05); source("Owen and colleagues, 2010, Nature", 1190); }
  if (during("but", "why")) { text("On tests they never", 505, 400, 88); text("practised", 505, 500, 88); bars([[230, 190, 0.8, C.b, "but:players-0.2"], [505, 190, 0.85, G, "but:players"], [780, 190, 0.8, O, "but:everyone-0.2"]], 1010, 130); text("games", 230, 1100, 70, C.b); text("games", 505, 1100, 70, G); text("facts", 780, 1100, 70, O); if (during("but:little-0.1")) text("hardly any gain", 505, 760, 100, C.a); source("Owen and colleagues, 2010, Nature", 1200); }
  if (during("why", "verdict")) { text("Remember one more", 505, 420, 88); [..."7294163"].forEach((d, i) => { box(88 + i * 104, 520, 92, 140, 18, C.paper, 7); text(d, 134 + i * 104, 620, 90); }); about(862, 590, pop("why:digit-0.2"), () => { box(-46, -70, 92, 140, 18, C.a, 7); text("8", 0, 32, 90, C.paper); }); about(505, 930, pop("why:almost"), () => { text("almost", 0, -90, 90); text("4 years", 0, 90, 200, C.a); text("of training", 0, 215, 90); }); source("Owen and colleagues, 2010, Nature", 1220); }
  if (during("verdict", "you")) verdict("NO SIGN OF IT", [["verdict:better", "Better at the game", "Not sharper all round.", C.a], ["verdict:practise", "Practise the thing", "you want to do.", G]]);
  if (during("you")) yourTurn(["What did the players", "get better at?"], "? ?", "The games", G, "That’s fine, if you like them.", 150);
}
