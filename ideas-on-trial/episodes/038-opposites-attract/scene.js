// Horwitz and others (2023): review of 480 partner correlations for 22 traits, and up to 79,074 couples in the UK Biobank on 133 traits.
// 118 traits had a significant link: 115 positive, 3 negative. Morning or evening person: -0.18. Political values 0.58, extraversion 0.08.
C.bg = "#FFCFA0";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C", W = "#C0762B";
const heart = (x, y, s, fill) => about(x, y, s, () => { g.beginPath(); g.moveTo(0, 45); g.bezierCurveTo(-95, -15, -50, -80, 0, -35); g.bezierCurveTo(50, -80, 95, -15, 0, 45); g.closePath(); g.fillStyle = fill; g.fill(); g.lineWidth = 8; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke(); });
const magnet = (x, y, s, turn, c1, c2) => about(x, y, s, () => { box(-150, -55, 150, 110, [24, 0, 0, 24], c1, 9); box(0, -55, 150, 110, [0, 24, 24, 0], c2, 9); text("N", -75, 28, 78, C.paper); text("S", 75, 28, 78, C.paper); }, turn);
const pair = (x, y, s, c1, c2) => { student(x - 62 * s, y, 0.62 * s, c1); student(x + 62 * s, y, 0.62 * s, c2, { hair: W }); };

function scene() {
  if (during("hook", "a")) { const k = 90 * Math.abs(Math.sin(now * 1.6)); magnet(260 + 0.6 * (90 - k), 560, 1.1, 0, C.a, C.b); magnet(750 - 0.6 * (90 - k), 560, 1.1, 0, C.a, C.b); student(290, 900, 1.35, C.a, { smile: 1.3 }); student(720, 900, 1.35, C.b, { smile: 1.3, hair: W }); heart(505, 890, 1.1 + 0.1 * Math.sin(now * 5), C.a); }
  if (during("a", "b")) { text("79,074 couples", 505, 430, 112, P); for (let i = 0; i < 20; i++) about(185 + (i % 4) * 213, 540 + Math.floor(i / 4) * 126, pop("a+" + (0.1 + i * 0.07).toFixed(2)), () => pair(0, 0, 0.72, [O, C.a, P, G][i % 4], [C.b, G, C.a, P][(i + 1) % 4])); source("Horwitz and others, 2023", 1235); }
  if (during("b", "ask")) {
    text("133 things", 505, 430, 130, P); student(180, 660, 1, C.a); student(830, 660, 1, C.b, { hair: W });
    [["b:age-0.2", "age"], ["b:school-0.2", "school"], ["b:habits-0.2", "habits"], ["b:bedtime-0.2", "bedtime"]].forEach(([ref, w], i) => about(505, 560 + i * 155, pop(ref), () => { box(-190, -62, 380, 124, 30, C.paper, 8); text(w, 0, 24, 76, [O, G, P, C.b][i]); }));
    source("Horwitz and others, 2023", 1220);
  }
  if (during("ask", "res")) { tag("ask+0.3", "ALIKE", 505, 480, 120, G, -0.03); tag("ask:opposite-0.3", "OPPOSITE", 505, 740, 120, C.a, 0.03); countdown("ask.end", 3, 505, 1020, 110); }
  if (during("res", "but")) {
    text("118 clear links", 505, 420, 104);
    for (let i = 0; i < 118; i++) { const op = i > 114, x = 118 + (i % 12) * 70, y = 490 + Math.floor(i / 12) * 58, on = during("res:clear+" + (i * 0.012).toFixed(2)); if (on) dot(x, y, 24, during("res:hundred#2-0.3") ? (op ? C.paper : G) : C.grey, 5); }
    if (during("res:hundred#2-0.2")) text("115 alike", 505, 1170, 104, G); source("Horwitz and others, 2023", 1240);
  }
  if (during("but", "why")) {
    text("Only 3 opposite", 505, 430, 108, C.a);
    box(70, 500, 430, 620, 40, "#FFF3C4", 9); box(510, 500, 430, 620, 40, "#26305E", 9);
    const up = go("but:early-0.3", 1); dot(285, 690 - 70 * up, 62, "#FFC21A", 8); student(285, 890, 1.15, O, { smile: 1.4 }); dot(725, 620, 58, "#FFE9A8"); dot(752, 606, 50, "#26305E"); for (let i = 0; i < 8; i++) dot(560 + (i * 131) % 340, 540 + (i * 53) % 150, 5, C.paper); student(725, 890, 1.15, P, { smile: 1, hair: W });
    source("Horwitz and others, 2023", 1200);
  }
  if (during("why", "verdict")) {
    text("How alike?", 505, 430, 120);
    [["why+0.1", "Political views", 0.58, G], ["why:schooling-0.2", "Schooling", 0.48, C.b], ["why:personality-0.2", "Outgoing or quiet", 0.08, C.a]].forEach(([ref, w, v, color], i) => { if (!during(ref)) return; const y = 560 + i * 210; text(w, 100, y, 68, color, "left"); box(100, y + 28, 810, 76, 24, C.paper, 8); box(100, y + 28, 810 * v * go(ref, 0.7), 76, 24, color, 8); });
    source("Full bar = the same in every couple", 1160); source("Horwitz and others, 2023", 1220);
  }
  if (during("verdict", "you")) verdict("NOT REALLY", [["verdict:alike-0.3", "Couples are alike", "More than by chance.", G], ["verdict:perfect-0.3", "A perfect match?", "Nobody needs one.", C.a]]);
  if (during("you")) yourTurn(["Where did opposites", "really meet?"], "? ?", "Sleep", P, "So who makes the breakfast?");
}
