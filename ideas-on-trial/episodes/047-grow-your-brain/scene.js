// Yeager and others (2019): 12,490 ninth-graders in 65 public schools in the United States; two online sessions of about 25 minutes on how the brain can grow, or on other brain facts.
// Lower-achieving students: share with a D or F average 41% instead of 46%. No average gain for higher achievers. Stronger where classmates' norms fitted the message.
C.bg = "#D6DDFB";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C";
const brain = (x, y, s, flex = 0) => about(x, y, s, () => {
  g.lineWidth = 11; g.lineJoin = g.lineCap = "round"; g.strokeStyle = C.ink;
  for (const k of [-1, 1]) { g.beginPath(); g.moveTo(k * 165, 40); g.lineTo(k * (250), 60); g.lineTo(k * (250 - 10 * flex), 60 - 120 * flex - 10); g.lineWidth = 52; g.stroke(); g.lineWidth = 32; g.strokeStyle = "#FF9DB5"; g.stroke(); g.strokeStyle = C.ink; g.lineWidth = 11; if (flex > 0.3) dot(k * 215, 28, 30 * flex, "#FF9DB5", 8); }
  const bumps = [[-110, -60, 78], [-30, -105, 82], [60, -100, 80], [130, -40, 74], [140, 40, 66], [70, 80, 78], [-30, 90, 80], [-120, 50, 78]]; bumps.forEach(([a, b, r]) => dot(a, b, r, "#FF9DB5", 11)); bumps.forEach(([a, b, r]) => dot(a, b, r - 6, "#FF9DB5")); dot(0, 0, 120, "#FF9DB5");
  for (const k of [-1, 1]) { dot(k * 48, -5, 17, C.ink); g.beginPath(); g.arc(k * 95, -70, 34, k > 0 ? 3.4 : 5, k > 0 ? 5.6 : 7.2); g.lineWidth = 8; g.stroke(); } g.beginPath(); g.moveTo(0, -165); g.quadraticCurveTo(-18, -120, 0, -80); g.stroke(); g.beginPath(); g.moveTo(-35, 38); g.quadraticCurveTo(0, 38 + 34 * (0.2 + flex), 35, 38); g.lineWidth = 11; g.stroke();
});

function scene() {
  if (during("hook", "a")) { about(505, 480, pop("hook"), () => { box(-425, -95, 850, 190, 60, C.paper, 9); text("“I’m just not clever.”", 0, 28, 84, C.a); dot(-60, 125, 20, C.paper, 7); }); student(505, 800, 1.9, C.b, { smile: -0.9 }); }
  if (during("a", "b")) { text("12,490 students", 505, 430, 116, P); for (let i = 0; i < 65; i++) { if (now < at("a:sixty-0.3") + i * 0.02) continue; const x = 105 + (i % 13) * 67, y = 540 + Math.floor(i / 13) * 74; box(x - 22, y - 12, 44, 38, 4, i % 2 ? O : C.b, 5); g.beginPath(); g.moveTo(x - 30, y - 12); g.lineTo(x, y - 36); g.lineTo(x + 30, y - 12); g.closePath(); g.fillStyle = C.ink; g.fill(); } text("65 schools", 505, 960, 96); if (during("a:two-0.2")) tag("a:two-0.2", "2 x 25 minutes", 505, 1095, 88, G); source("Yeager and others, 2019", 1225); }
  if (during("b", "ask")) { const f = 0.5 - 0.5 * Math.cos((now - at("b")) * 4); brain(505, 660, 1.3, during("b:muscle-0.6") ? f : 0.1); tag("b:stronger-0.2", "it can get stronger", 505, 1000, 84, G, -0.02); if (during("b:other-0.4")) text("other half: other brain facts", 505, 1140, 60); source("Yeager and others, 2019", 1225); }
  if (during("ask", "res")) { sheet(505, 620, 420, 440, 5, C.b); text("Better grades?", 505, 950, 110); countdown("ask.end", 3, 505, 1100, 100); }
  if (during("res", "but")) {
    text("In trouble at year’s end", 505, 420, 76); text("students with lower grades", 505, 490, 56, C.ink, "center", 700);
    [["res:six-0.4", 46, "without", C.a], ["res:one-0.4", 41, "with lesson", G]].forEach(([ref, v, w, c], i) => { const x = 285 + i * 440, k = during(ref) ? go(ref, 0.7) : 0; for (let j = 0; j < 100; j++) dot(x - 171 + (j % 10) * 38, 580 + Math.floor(j / 10) * 38, 15, j < v * k ? c : C.paper, 4); text(w, x, 1030, 64, c); if (during(ref)) text(v + "%", x, 1140, 110, c); });
    source("Yeager and others, 2019", 1225);
  }
  if (during("but", "why")) { student(270, 640, 1.4, C.b, { smile: 1.2 }); sheet(690, 700, 340, 400, 4, C.b); about(790, 860, 1, () => { dot(0, 0, 80, G, 9); text("A", 0, 34, 104, C.paper); }); text("no change", 505, 1070, 120, O); source("Yeager and others, 2019", 1190); }
  if (during("why", "verdict")) { [G, C.b, O, P].forEach((c, i) => student(165 + i * 227, 760 - 30 * Math.abs(Math.sin(now * 3 + i)), 1, c, { smile: 1.4, hair: i % 2 ? "#C0762B" : C.ink })); text("Friends who like", 505, 460, 96); text("a challenge", 505, 560, 96, G); text("The lesson helped more", 505, 1080, 76, P); source("Yeager and others, 2019", 1190); }
  if (during("verdict", "you")) verdict("A SMALL PUSH", [["verdict:magic-0.3", "It’s no magic", "But less than an hour.", O], ["verdict:next-0.2", "“I can’t… yet”", "One little word.", G]]);
  if (during("you")) yourTurn(["Which students did", "the lesson help?"], "? ?", "Lower grades", G, "And one little word: yet", 114);
}
