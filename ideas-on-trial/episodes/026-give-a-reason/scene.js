// Langer, Blank and Chanowitz (1978): 120 people about to use a copy machine.
// 5 pages: no reason 60%, empty reason 93%, real reason 94%. 20 pages: 24%, 24%, 42%.
C.bg = "#8ED6C0";
const P = "#7A3FF2", O = "#E8590C";
const copier = (x, y, s, light = 0) => about(x, y, s, () => {
  box(-190, -20, 380, 300, 24, "#E9EAF2", 9); box(-215, -95, 430, 90, 20, C.b, 9); box(-160, -112, 320, 22, 8, C.ink);
  if (light) box(-150 + 260 * ((now * 0.7) % 1), -92, 40, 84, 6, "#FFF6B0"); box(-140, 60, 280, 26, 8, C.ink); box(90, 5, 70, 34, 8, "#7CE0A4", 5);
  const k = (now * 0.8) % 1; box(-105, 73, 210, 90 * k + 20, 6, C.paper, 6); box(-215, 270, 430, 26, 10, C.ink);
});
const pages = (x, y, n, s = 1) => about(x, y, s, () => { for (let i = 0; i < n; i++) box(-95 + (i % 3) * 4, -i * 13, 190, 24, 5, C.paper, 5); });
const bars = (list, y0 = 1020) => { box(90, y0, 830, 12, 6, C.ink); list.forEach(([ref, v, w1, w2, color], i) => { const x = 215 + i * 290; text(w1, x, y0 + 75, 54, color); text(w2, x, y0 + 135, 54, color); if (!during(ref)) return; const h = v * 4.6 * go(ref, 0.7); box(x - 95, y0 - h, 190, h, [18, 18, 0, 0], color, 8); text(v + "%", x, y0 - h - 28, 100, color); }); };

function scene() {
  if (during("hook", "a")) { copier(290, 560, 0.9, 1); [0, 1].forEach((i) => student(560 + i * 230, 760, 1.15, [C.b, P][i], { smile: -0.3, hair: i ? "#C0762B" : C.ink })); student(300, 1060, 1.3, O, { smile: 1.2 }); if (during("hook:because-0.3")) about(660, 1085, pop("hook:because-0.3"), () => { box(-250, -75, 500, 150, 40, C.paper, 9); g.beginPath(); g.moveTo(-248, -25); g.lineTo(-310, 5); g.lineTo(-248, 35); g.fillStyle = C.paper; g.fill(); g.lineWidth = 9; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke(); text("because…", 0, 28, 92, O); }); }
  if (during("a", "b")) { text("120 people", 505, 430, 140, C.b); copier(505, 720, 1.5, 1); source("Langer, Blank & Chanowitz, 1978", 1245); }
  if (during("b", "ask")) {
    pages(210, 460, 5); text("5 pages", 570, 465, 110); if (!during("b:no-0.2")) { copier(300, 760, 1, 1); student(700, 780, 1.6, O, { smile: 1.2 }); }
    [["b:no-0.2", "No reason", "“May I go first?”", C.a], ["b:rush-0.9", "A real reason", "“I’m in a rush.”", C.b], ["odd:because-0.3", "An empty reason", "“I have to make copies.”", O]].forEach(([ref, a, b, color], i) => about(505, 640 + i * 225, pop(ref), () => { box(-425, -98, 850, 200, 36, C.paper, 8); text(a, -385, -12, 72, color, "left"); text(b, -385, 65, 58, C.ink, "left", 700); }));
    source("Langer, Blank & Chanowitz, 1978", 1255);
  }
  if (during("ask", "res")) { student(505, 560, 1.7, O, { smile: 1 }); bubble(["Because I have", "to make copies."], 505, 940, 78, 0); countdown("ask.end", 3, 505, 1190); }
  if (during("res", "but")) { pages(210, 435, 5, 0.9); text("5 pages: said yes", 630, 440, 70); bars([["res:sixty-0.4", 60, "no", "reason", C.a], ["res:ninety-0.4", 93, "empty", "reason", O], ["res:ninety", 94, "real", "reason", C.b]]); source("Langer, Blank & Chanowitz, 1978", 1235); }
  if (during("but", "verdict")) { pages(190, 600, 20, 0.9); text("20 pages: said yes", 620, 440, 72); bars([["but:twenty#2-0.6", 24, "no", "reason", C.a], ["but:twenty#2-0.3", 24, "empty", "reason", O], ["but:twenty#2", 42, "real", "reason", C.b]]); source("Langer, Blank & Chanowitz, 1978", 1235); }
  if (during("verdict", "you")) verdict("SMALL FAVOURS ONLY", [["verdict:small-0.3", "A small favour", "Any “because” may do.", O], ["verdict:big-0.3", "A big favour", "Give a real reason.", C.b]]);
  if (during("you")) yourTurn(["5 pages, an empty reason.", "How many said yes?"], "? ?", "93%", O, "Because I asked you.");
}
