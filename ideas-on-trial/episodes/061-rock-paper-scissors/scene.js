// Wang, Xu and Zhou (2014): 360 students in Zhejiang, 60 groups of 6, 300 rounds, paid by points. Rock 36%, paper 33%, scissors 32%.
// Winners were more likely to repeat. In four of the five payoff settings losers mostly shifted rock to scissors, scissors to paper, paper to rock.
C.bg = "#A7E3F0";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C", SK = "#FFD3A8";
const finger = (x1, y1, x2, y2, w = 40) => { for (const [c, k] of [[C.ink, 14], [SK, 0]]) { g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2, y2); g.lineWidth = w + k; g.lineCap = "round"; g.strokeStyle = c; g.stroke(); } };
// Fists seen from the side: R, P or S.
const hand = (x, y, s, k, c = P, turn = 0) => about(x, y, s, () => {
  box(-46, 70, 92, 120, 14, c, 8);
  if (k === "P") for (let i = 0; i < 4; i++) finger(-54 + i * 36, 0, -62 + i * 41, -112 - (i % 3 ? 18 : 0), 30);
  if (k === "S") { finger(-22, 0, -62, -128, 34); finger(22, 0, 62, -128, 34); }
  box(-76, -40, 152, 124, 46, SK, 8);
  if (k === "R") for (let i = 0; i < 4; i++) { box(-74 + i * 37, -62, 38, 74, 18, SK, 7); }
  if (k === "S") for (let i = 0; i < 2; i++) box(0 + i * 36, -10, 37, 62, 17, SK, 6);
  if (k === "P") finger(-62, 40, -116, 2, 30);
}, turn);
const arrow = (x1, y1, x2, y2, c, k = 1) => { if (k <= 0) return; const a = Math.atan2(y2 - y1, x2 - x1), x = x1 + (x2 - x1) * k, y = y1 + (y2 - y1) * k; g.strokeStyle = c; g.fillStyle = c; g.lineWidth = 18; g.lineCap = "round"; g.beginPath(); g.moveTo(x1, y1); g.lineTo(x, y); g.stroke(); about(x, y, 1, () => { g.beginPath(); g.moveTo(34, 0); g.lineTo(-22, -34); g.lineTo(-22, 34); g.fill(); }, a); };

function scene() {
  if (during("hook", "a")) { const b = -26 * Math.abs(Math.sin(now * 4)); if (!during("hook:pure-0.2")) [["hook", "R", 230, P], ["hook:paper-0.2", "P", 505, O], ["hook:scissors-0.2", "S", 780, G]].forEach(([r, k, x, c]) => { if (during(r)) hand(x, 720, 1.12 * pop(r), k, c); }); else { hand(280, 740 + b, 1.7, "R", P, 0.1); hand(730, 740 + b, 1.7, "R", O, -0.1); } if (during("hook:pure-0.2")) tag("hook:pure-0.2", "pure luck?", 505, 1140, 104, C.a, -0.03); }
  if (during("a", "b")) { hand(260, 560, 1.15, "P", P); text("vs", 505, 600, 90); hand(750, 560, 1.15, "S", G); text("360 students", 505, 920, 120, P); if (during("a:three#2-0.3")) text("300 rounds each", 505, 1050, 96, O); if (during("a:money-0.3")) for (let i = 0; i < 4; i++) { dot(370 + i * 90, 1135, 34, "#FFCB2E", 7); text("¥", 370 + i * 90, 1152, 46); } source("Wang, Xu & Zhou, 2014", 1228); }
  if (during("b", "ask")) { box(90, 400, 830, 330, 36, C.paper, 9); box(90, 790, 830, 330, 36, C.paper, 9); text("after a win", 130, 590, 84, G, "left"); text("after a loss", 130, 980, 84, C.a, "left"); if (during("b:win-0.3")) text("?", 760, 630, 190, G); if (during("b:lose-0.3")) text("?", 760, 1020, 190, C.a); source("Wang, Xu & Zhou, 2014", 1190); }
  if (during("ask", "res")) { const k = "RPS"[Math.floor(now * 5) % 3]; hand(505, 620, 1.6, k, O); text("a pattern?", 270, 1015, 76, P); text("random?", 755, 1015, 76, C.b); countdown("ask.end", 3, 505, 1130, 80); }
  if (during("res", "but")) { text("You win?", 505, 440, 130, G); hand(260, 730, 1.35, "P", P); arrow(420, 760, 560, 760, C.ink, go("res:win-0.2", 0.5)); if (during("res:same-0.4")) hand(750, 730, 1.35 * pop("res:same-0.4"), "P", P); if (during("res:again-0.3")) tag("res:again-0.3", "play it again", 505, 1085, 100, G, -0.03); source("Wang, Xu & Zhou, 2014", 1232); }
  if (during("but", "why")) { text("You lose?", 505, 430, 130, C.a); const q = [["R", 505, 600], ["S", 760, 930], ["P", 250, 930]]; q.forEach(([k, x, y], i) => hand(x, y, 0.95, k, [P, G, O][i])); const k = go("but:favourite-0.3", 0.8); arrow(620, 680, 690, 755, C.a, k); arrow(620, 965, 400, 965, C.a, k); arrow(310, 790, 385, 690, C.a, k); source("The most common switch", 1165); source("Wang, Xu & Zhou, 2014", 1220); }
  if (during("why", "verdict")) { hand(180, 600, 0.9, "R", P); text("lost to", 345, 600, 48); hand(560, 600, 0.9, "P", O); if (during("why:scissors-0.3")) { text("so", 720, 600, 56); hand(840, 600, 0.9 * pop("why:scissors-0.3"), "S", G); } text("rock", 180, 870, 72, P); text("paper", 560, 870, 72, O); if (during("why:scissors-0.3")) text("scissors", 825, 870, 68, G); student(505, 1060, 0.85, C.b, { look: -0.6, smile: 0.4 }); }
  if (during("verdict", "you")) verdict("NOT PURE LUCK", [["verdict:habit-0.3", "A habit", "Not a magic trick.", G], ["verdict:total-0.3", "1 in 3", "Each move, over all rounds.", C.b]]);
  if (during("you")) yourTurn(["You lose with rock. What", "does your hand want next?"], "? ?", "Scissors", G, "So surprise them.", 150);
}
