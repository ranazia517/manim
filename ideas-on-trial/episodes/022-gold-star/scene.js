// Lepper, Greene and Nisbett (1973): 51 nursery school children who already liked drawing.
// Share of free time spent drawing one to two weeks later: promised award 8.6%, no award 16.7%, surprise award 18.1%.
C.bg = "#FFC1DE";
const G = "#138A5B", P = "#7A3FF2", GOLD = "#FFC21A";
const star = (x, y, s, turn = 0) => about(x, y, s, () => { g.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 42 : 92, a = -Math.PI / 2 + (i * Math.PI) / 5; g.lineTo(r * Math.cos(a), r * Math.sin(a)); } g.closePath(); g.fillStyle = GOLD; g.fill(); g.lineJoin = "round"; g.lineWidth = 9; g.strokeStyle = C.ink; g.stroke(); }, turn);
const gift = (x, y, s) => about(x, y, s, () => { box(-80, -40, 160, 120, 12, P, 8); box(-95, -75, 190, 45, 12, P, 8); box(-16, -75, 32, 155, 0, GOLD, 5); for (const k of [-1, 1]) { g.beginPath(); g.ellipse(k * 32, -98, 34, 20, k * -0.4, 0, 7); g.fillStyle = GOLD; g.fill(); g.lineWidth = 7; g.strokeStyle = C.ink; g.stroke(); } });
const none = (x, y, s) => about(x, y, s, () => { g.beginPath(); g.arc(0, 0, 74, 0, 7); g.lineWidth = 9; g.setLineDash([22, 18]); g.strokeStyle = C.ink; g.stroke(); g.setLineDash([]); });
// A child's drawing that appears stroke by stroke; k runs from 0 to 1.
const PATHS = [["#1B4FD8", [[-230, 170], [-120, 150], [0, 172], [120, 150], [230, 170]]], [C.a, [[-150, 160], [-150, 10], [-50, -80], [50, 10], [50, 160]]], [C.a, [[-150, 10], [50, 10]]], [P, [[-80, 160], [-80, 70], [-20, 70], [-20, 160]]], ["#138A5B", [[150, 160], [150, 40]]], ["#138A5B", [[150, 45], [95, 20], [110, -50], [160, -75], [210, -40], [205, 15], [150, 45]]], ["#F5A300", [[-205, -110], [-180, -145], [-140, -140], [-125, -105], [-145, -75], [-185, -75], [-205, -110]]]];
const drawing = (x, y, s, k) => about(x, y, s, () => {
  box(-280, -200, 560, 420, 16, C.paper, 9); let tip = null;
  PATHS.forEach(([color, pts], i) => { const p = clamp(k * PATHS.length - i) * (pts.length - 1); if (p <= 0) return; g.beginPath(); g.moveTo(...pts[0]); for (let j = 1; j < pts.length; j++) { const f = clamp(p - j + 1); if (f <= 0) break; const q = [pts[j - 1][0] + (pts[j][0] - pts[j - 1][0]) * f, pts[j - 1][1] + (pts[j][1] - pts[j - 1][1]) * f]; g.lineTo(...q); tip = [q, color]; } g.lineWidth = 16; g.lineCap = g.lineJoin = "round"; g.strokeStyle = color; g.stroke(); });
  if (tip && k < 1) about(tip[0][0], tip[0][1], 1, () => { box(-20, -190, 40, 165, 12, tip[1], 7); box(-11, -26, 22, 26, 6, C.ink); }, 0.45);
});
const kid = (x, y, s, color, o) => student(x, y, s, color, o);

function scene() {
  if (during("hook", "a")) { drawing(505, 650, 1.45, clamp((now - 0.1) / 3.6)); if (during("hook:prize-0.2")) star(810, 1030, 1.7 * pop("hook:prize-0.2"), 0.15 * Math.sin(now * 3)); if (during("hook:prize")) text("Prize?", 400, 1130, 150, P); }
  if (during("a", "b")) { text("51 children", 505, 420, 130, P); for (let i = 0; i < 51; i++) { const r = Math.floor(i / 9), x = 130 + (i % 9) * 94 + (r === 5 ? 94 : 0); about(x, 550 + r * 118, pop("a+" + (i * 0.025).toFixed(2), 0.3), () => student(0, 0, 0.4, [C.b, P, G, C.a][i % 4], { hair: i % 3 ? C.ink : "#C0762B" })); } source("Lepper, Greene & Nisbett, 1973", 1270); }
  if (during("b", "ask")) { [["b", star, "Promised a star", "before they drew", C.a], ["b:surprise-0.6", gift, "A surprise star", "after they drew", P], ["b:nothing-0.6", none, "Nothing", "just drawing", G]].forEach(([ref, pic, a, b, color], i) => about(505, 470 + i * 285, pop(ref), () => { box(-425, -120, 850, 245, 36, C.paper, 8); pic(-305, 5, 0.95); text(a, -185, -10, 70, color, "left"); text(b, -185, 72, 58, C.ink, "left", 700); })); source("Lepper, Greene & Nisbett, 1973", 1240); }
  if (during("ask", "res")) { text("Who drew the least?", 505, 420, 92); [["promised", star, C.a], ["surprise", gift, P], ["nothing", none, G]].forEach(([w, pic, color], i) => { const x = 195 + i * 310; pic(x, 590, 0.9); kid(x, 780, 0.95, color, { hair: i === 1 ? "#C0762B" : C.ink }); text(w, x, 1035, 62, color); }); countdown("ask.end", 3, 505, 1160); }
  if (during("res", "why")) { text("Free time spent drawing", 505, 410, 76); box(90, 1010, 830, 12, 6, C.ink); [["res:promised", 8.6, "9%", "promised", C.a, star], ["but:seventeen-0.5", 16.7, "17%", "nothing", G, none], ["but:eighteen-0.5", 18.1, "18%", "surprise", P, gift]].forEach(([ref, v, n, w, color, pic], i) => { const x = 215 + i * 290; pic(x, 1105, 0.62); text(w, x, 1225, 58, color); if (!during(ref)) return; const h = v * 25 * go(ref, 0.7); box(x - 95, 1010 - h, 190, h, [18, 18, 0, 0], color, 8); text(n, x, 1010 - h - 30, 104, color); }); source("Lepper, Greene & Nisbett, 1973", 1285); }
  if (during("why", "verdict")) { const w = during("why:work-0.2"); drawing(505, 740, 1.3, 1); if (!w) tag("why", "PLAY", 505, 1080, 150, G, -0.05); else { tag("why:work-0.2", "WORK?", 505, 1080, 150, C.a, 0.05); star(800, 510, 1.1, 0.2); } }
  if (during("verdict", "you")) verdict("IT CAN BACKFIRE", [["verdict:promise-0.5", "They love it already?", "Don’t promise a prize.", C.a], ["verdict:surprise", "A surprise", "It did no harm here.", G]]);
  if (during("you")) yourTurn(["Which children", "drew the least?"], "? ?", "Promised", C.a, "Sometimes, just let them play.", 160);
}
