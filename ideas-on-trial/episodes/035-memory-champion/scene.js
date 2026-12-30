// Dresler and others (2017): 17 memory athletes 70.8 of 72 words after 20 minutes, matched people 39.9.
// 51 beginners; one group trained 40 x 30 minutes with a walk through a known place: 16.6 to 42.3 words in five minutes. Gain still there after four months.
C.bg = "#A3D977";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C";
const cup = (x, y, s) => about(x, y, s, () => { for (const k of [-1, 1]) { g.beginPath(); g.arc(k * 78, -40, 40, 0, 7); g.lineWidth = 26; g.strokeStyle = C.ink; g.stroke(); g.lineWidth = 12; g.strokeStyle = "#FFC21A"; g.stroke(); } g.beginPath(); g.moveTo(-90, -100); g.lineTo(90, -100); g.quadraticCurveTo(85, 45, 0, 60); g.quadraticCurveTo(-85, 45, -90, -100); g.fillStyle = "#FFC21A"; g.fill(); g.lineWidth = 9; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke(); box(-16, 58, 32, 50, 2, "#FFC21A", 8); box(-70, 104, 140, 36, 8, C.ink); });
const milk = (x, y, s) => about(x, y, s, () => { g.beginPath(); g.moveTo(-42, -50); g.lineTo(-24, -95); g.lineTo(24, -95); g.lineTo(42, -50); g.closePath(); g.fillStyle = C.b; g.fill(); g.lineWidth = 7; g.strokeStyle = C.ink; g.stroke(); box(-42, -50, 84, 120, 4, C.paper, 7); text("MILK", 0, 25, 30, C.b); });
const eggs = (x, y, s) => about(x, y, s, () => { for (const k of [-1, 0, 1]) { g.beginPath(); g.ellipse(k * 48, 0, 26, 34, 0, 0, 7); g.fillStyle = "#FFF6E6"; g.fill(); g.lineWidth = 6; g.strokeStyle = C.ink; g.stroke(); } box(-90, 14, 180, 36, 10, "#B8733A", 6); });
const bread = (x, y, s) => about(x, y, s, () => { box(-75, -45, 150, 90, [50, 50, 12, 12], "#D98B3A", 7); for (const k of [-1, 0, 1]) box(k * 42 - 4, -28, 8, 34, 4, "#8A5A2B"); });
// A house cut open: door, sofa, stairs to a bed; words appear at the stops.
const house = (y, refs) => {
  g.beginPath(); g.moveTo(60, y + 190); g.lineTo(505, y - 40); g.lineTo(950, y + 190); g.closePath(); g.fillStyle = C.a; g.fill(); g.lineWidth = 10; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke();
  box(100, y + 190, 810, 550, 0, "#FFF3DC", 10); box(100, y + 455, 810, 14, 0, C.ink);
  box(150, y + 510, 150, 226, [16, 16, 0, 0], O, 8); dot(272, y + 625, 9, C.ink); box(135, y + 722, 190, 20, 6, G, 5);
  box(500, y + 610, 330, 110, 24, P, 8); box(520, y + 545, 290, 80, 20, P, 8); box(560, y + 370, 260, 60, 14, C.b, 8); box(560, y + 335, 90, 50, 14, C.paper, 7); box(545, y + 300, 22, 150, 4, C.ink); box(815, y + 340, 22, 110, 4, C.ink);
  [[milk, 235, y + 655, 1], [eggs, 665, y + 575, 1], [bread, 735, y + 322, 1]].forEach(([f, x, Y, s], i) => { if (refs[i]) f(x, Y, s * pop(refs[i])); });
};

function scene() {
  if (during("hook", "a")) { student(505, 860, 1.7, C.b, { smile: 1.4 }); cup(800, 1020, 1.1); const W = ["river", "lamp", "onion", "ticket", "horse", "button", "cloud", "spoon"]; W.forEach((w, i) => { const a = (i / 8) * 6.283 + now * 0.35; about(505 + 330 * Math.cos(a), 530 + 130 * Math.sin(a), 0.9, () => { box(-105, -45, 210, 90, 20, C.paper, 6); text(w, 0, 18, 54, [C.b, O, P, C.a][i % 4]); }); }); student(505, 860, 1.7, C.b, { smile: 1.4 }); }
  if (during("a", "b")) { text("72 words, 20 minutes later", 505, 420, 66); box(150, 1010, 710, 12, 6, C.ink); [["a:top-0.3", 71, "athletes", O], ["a:forty-0.4", 40, "others", C.b]].forEach(([ref, v, w, color], i) => { const x = 325 + i * 370; text(w, x, 1105, 80, color); if (!during(ref)) return; const h = v * 5.6 * go(ref, 0.7); box(x - 130, 1010 - h, 260, h, [20, 20, 0, 0], color, 9); text(v, x, 1010 - h - 28, 124, color); }); source("Dresler and others, 2017", 1220); }
  if (during("b", "trick")) { text("No training before", 505, 420, 88); for (let i = 0; i < 40; i++) { const x = 145 + (i % 10) * 80, y = 540 + Math.floor(i / 10) * 95; about(x, y, 1, () => { const on = during("b:half+" + (i * 0.05).toFixed(2)); box(-32, -36, 64, 72, 12, on ? G : C.paper, 6); if (on) right(0, 0, 16, C.paper); }); } text("40 × 30 minutes", 505, 1040, 100, G); source("Dresler and others, 2017", 1150); }
  if (during("trick", "ask")) { house(420, ["trick:put", "trick:one", "trick:every"]); source("The old trick: a walk in your mind", 1265); }
  if (during("ask", "res")) { text("Did it work?", 505, 430, 130); [C.b, O, P].forEach((c, i) => student(215 + i * 290, 720, 1.15, c, { hair: i === 1 ? "#C0762B" : C.ink, smile: 0.4 })); countdown("ask.end", 3, 505, 1100, 100); }
  if (during("res", "but")) { text("Words in 5 minutes", 505, 420, 88); box(150, 1010, 710, 12, 6, C.ink); [["res:seventeen-0.5", 17, "start", C.b], ["res:forty-0.5", 42, "6 weeks", G]].forEach(([ref, v, w, color], i) => { const x = 325 + i * 370; text(w, x, 1105, 84, color); if (!during(ref)) return; const h = v * 10 * go(ref, 0.7); box(x - 130, 1010 - h, 260, h, [20, 20, 0, 0], color, 9); text(v, x, 1010 - h - 28, 130, color); }); source("Dresler and others, 2017", 1220); }
  if (during("but", "verdict")) { for (let i = 0; i < 4; i++) about(505 + (i - 1.5) * 205, 560, pop("but+" + (0.1 + i * 0.2).toFixed(1)), () => { box(-85, -90, 170, 180, 18, C.paper, 8); box(-85, -90, 170, 50, [18, 18, 0, 0], C.a, 8); text(i + 1, 0, 65, 100); }); text("4 months later", 505, 790, 110); tag("but:still-0.2", "still working", 505, 960, 120, G, -0.03); source("Dresler and others, 2017", 1150); }
  if (during("verdict", "you")) { if (during("verdict:milk-0.3")) { house(420, ["verdict:milk-0.2", "verdict:eggs-0.2", "verdict:sofa+5"]); } else verdict("MOSTLY PRACTICE", [["verdict:try-0.2", "Your shopping list", "Walk it through your home.", G]]); }
  if (during("you")) yourTurn(["Where do you put", "the words?"], "? ?", "A known place", G, "So, where did we put the milk?", 112);
}
