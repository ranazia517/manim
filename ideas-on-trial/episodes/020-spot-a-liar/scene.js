// Bond and DePaulo (2006): 206 documents, 24,483 judges, 54% correct; 61% of truths and 47% of lies.
// Sound only 53%, picture only 51%.
C.bg = "#F6CF57";
const G = "#138A5B";
const face = (x, y, s, color, hair, o = {}) => student(x, y, s, color, { hair, look: 0.25 * Math.sin(now * 1.7 + x), smile: 0.5 + 0.4 * Math.sin(now * 1.1 + x), ...o });
const button = (x, y, s, label, color, down) => about(x, y, s, () => { box(-190, -70 + 16, 380, 150, 40, C.ink); box(-190, -70 + (down ? 12 : 0), 380, 140, 40, color, 8); text(label, 0, 28 + (down ? 12 : 0), 84, C.paper); });
const coin = (x, y, r, turn) => about(x, y, 1, () => { g.scale(Math.max(0.08, Math.abs(Math.cos(turn))), 1); dot(0, 0, r, "#FFE9A6", 10); dot(0, 0, r * 0.76, "#FFD84D", 6); text("50", 0, r * 0.3, r * 0.85); });

function scene() {
  if (during("hook", "a")) { face(280, 700, 1.75, C.b, C.ink); face(735, 700, 1.75, C.a, "#C0762B"); text("A", 280, 1195, 150, C.b); text("B", 735, 1195, 150, C.a); if (during("hook:which-0.2")) text("Who is lying?", 505, 430, 120); }
  if (during("a", "b")) { text("206 reports", 505, 430, 130, C.b); for (let i = 0; i < 40; i++) { const t = pop("a:two+" + (i * 0.03).toFixed(2), 0.3); about(150 + (i % 8) * 101, 545 + Math.floor(i / 8) * 108, t, () => { box(-32, -42, 64, 84, 8, C.paper, 6); for (let k = 0; k < 3; k++) box(-18, -22 + k * 18, k === 2 ? 22 : 36, 7, 3, C.grey); }); } if (during("a:twenty-0.2")) { text("24,483 people judging", 505, 1140, 78); } source("Bond & DePaulo, 2006", 1225); }
  if (during("b", "ask")) { const talk = Math.sin(now * 14) * 1.2; face(505, 760, 1.7, C.b, C.ink, { smile: talk }); about(505, 480, pop("b:talk-0.2"), () => bubble(["Blah blah blah"], 0, 0, 80, 1)); const t = Math.floor(now * 1.6) % 2; if (during("b:truth-0.2")) button(285, 1180, 1, "TRUTH", G, t === 0); if (during("b:lie-0.2")) button(725, 1180, 1, "LIE", C.a, t === 1); }
  if (during("ask", "res")) { text("How often right?", 505, 420, 110); coin(505, 720, 200, now * 3); text("A coin: 50%", 505, 1000, 92); countdown("ask.end", 3, 505, 1150); }
  if (during("res", "but")) { text("Correct answers", 505, 410, 100); box(110, 1060, 790, 12, 6, C.ink); box(170, 1060 - 500, 260, 500, [16, 16, 0, 0], "#FFE9A6", 8); const h = 540 * go("res", 0.9); box(580, 1060 - h, 260, h, [16, 16, 0, 0], C.b, 8); text("50%", 300, 700, 110); if (h > 500) text("54%", 710, 700, 110, C.paper); text("a coin", 300, 1150, 80); text("people", 710, 1150, 80, C.b); source("Bond & DePaulo, 2006", 1240); }
  if (during("but", "tip")) { text("They spotted", 505, 410, 100); [["but:sixty", "of the truths", 61, G, 480], ["but:forty", "of the lies", 47, C.a, 850]].forEach(([ref, s, n, color, y]) => { if (!during(ref + "-0.5")) return; const k = go(ref + "-0.3", 0.8); box(80, y, 850, 310, 40, C.paper, 8); text(n + "%", 125, y + 145, 140, color, "left"); text(s, 890, y + 130, 66, C.ink, "right"); box(125, y + 190, 760, 76, 22, "#EEF1F6", 6); box(125, y + 190, (760 * n * k) / 100, 76, 22, color, 6); }); source("Bond & DePaulo, 2006", 1230); }
  if (during("tip", "verdict")) { text("Which helps more?", 505, 410, 96);
    about(280, 700, pop("tip:hear-0.3"), () => { box(-190, -200, 380, 500, 40, C.paper, 8); for (let i = 0; i < 5; i++) { const h = 50 + 90 * Math.abs(Math.sin(now * 6 + i * 1.4)); box(-120 + i * 52, -50 - h / 2, 32, h, 16, G); } text("voice", 0, 135, 80); text("53%", 0, 250, 110, G); });
    about(730, 700, pop("tip:face-0.5"), () => { box(-190, -200, 380, 500, 40, C.paper, 8); student(0, -85, 0.85, C.b, { smile: 0.6 }); text("face only", 0, 150, 70); text("51%", 0, 255, 110, C.a); });
    source("Bond & DePaulo, 2006", 1100); }
  if (during("verdict", "you")) verdict("HARDLY", [["verdict:feeling-0.4", "A feeling", "It barely beats a coin.", C.a], ["verdict:check", "Check the facts", "They tell you more.", G]]);
  if (during("you")) yourTurn(["How often were", "people right?"], "? ?", "54%", C.b, "A coin gets 50%.", 230);
}
