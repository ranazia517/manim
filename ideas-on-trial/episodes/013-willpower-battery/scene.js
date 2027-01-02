// The numbers are from Hagger, Chatzisarantis and others (2016): 23 labs, 2,141 people, d = 0.04 [-0.07, 0.15].
// In 20 of 23 labs the interval for the main measure held zero. The 198 earlier tests are Hagger and others (2010), d = 0.62.
C.bg = "#9FD8F5";
const G = "#138A5B";
const battery = (x, y, s, level) => about(x, y, s, () => {
  box(-215, -110, 430, 220, 40, C.paper, 12); box(215, -45, 34, 90, [0, 14, 14, 0], C.ink); 
  const n = Math.ceil(level * 4); for (let i = 0; i < n; i++) box(-188 + i * 96, -84, 86, 168, 16, level > 0.5 ? G : level > 0.25 ? "#E07B00" : C.a);
});
const flask = (x, y, s, color, fill = 0.5) => about(x, y, s, () => {
  g.beginPath(); g.moveTo(-18, -60); g.lineTo(-18, -18); g.lineTo(-56, 50); g.quadraticCurveTo(-60, 66, -42, 66); g.lineTo(42, 66); g.quadraticCurveTo(60, 66, 56, 50); g.lineTo(18, -18); g.lineTo(18, -60); g.closePath(); g.fillStyle = C.paper; g.fill();
  g.save(); g.clip(); g.fillStyle = color; g.fillRect(-70, 66 - 125 * fill, 140, 130); g.restore(); g.lineWidth = 8; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke(); box(-26, -72, 52, 16, 8, C.ink);
});
const labs = (y, ref, step, tone) => { for (let i = 0; i < 23; i++) { const r = Math.floor(i / 6), last = r === 3; about(145 + (i % 6) * 144 + (last ? 72 : 0), y + r * 148, pop(ref + "+" + (i * step).toFixed(2), 0.3), () => flask(0, 0, 0.95, tone(i))); } };

function scene() {
  if (during("hook", "a")) {
    const level = 1 - clamp((now - at("hook:battery")) / 3.2);
    battery(495, 540, 1.7, level); student(505, 960, 1.5, C.b, { smile: 1.4 - 2.8 * (1 - level), look: 1 - level });
  }
  if (during("a", "b")) { text("23 labs", 505, 410, 140, C.a); labs(535, "a", 0.07, () => C.b); text("2,141 people", 505, 1170, 84); source("Hagger and colleagues, 2016", 1235); }
  if (during("b", "ask")) {
    const test = during("b:everyone");
    if (!test) {
      about(505, 560, pop("b"), () => { box(-425, -200, 850, 360, 40, C.paper, 8); text("tricky rules", -385, -125, 62, C.a, "left"); [..."MAZE"].forEach((c, i) => { box(-385 + i * 115, -85, 100, 120, 16, i === 3 ? C.a : "#EEF1F6", 5); text(c, -335 + i * 115, 3, 86, i === 3 ? C.paper : C.ink); }); text("Press for E. But not if…", -385, 115, 52, C.ink, "left", 700); }); if (during("b+0.3")) student(815, 560, 1, C.a, { smile: -1.3, look: 0.8 });
      about(505, 975, pop("b:other"), () => { box(-425, -200, 850, 360, 40, C.paper, 8); text("easy version", -385, -125, 62, G, "left"); [..."MAZE"].forEach((c, i) => { box(-385 + i * 115, -85, 100, 120, 16, i === 3 ? G : "#EEF1F6", 5); text(c, -335 + i * 115, 3, 86, i === 3 ? C.paper : C.ink); }); text("Press for every E.", -385, 115, 52, C.ink, "left", 700); }); if (during("b:other+0.3")) student(815, 975, 1, G, { smile: 1.3, hair: "#C0762B" });
    } else {
      text("Then, the same test", 505, 430, 88); student(270, 760, 1.5, C.a, { smile: -0.6, look: 1 }); student(740, 760, 1.5, G, { smile: 0.8, look: 1, hair: "#C0762B" });
      for (const x of [270, 740]) about(x, 1130, 1, () => { box(-150, -62, 300, 124, 22, C.ink); text(["221", "313", "233", "112"][Math.floor(now * 2.2) % 4], 0, 32, 92, C.bg); });
    }
  }
  if (during("ask", "res")) { battery(300, 560, 0.85, 0.2); battery(720, 560, 0.85, 1); student(290, 800, 1.2, C.a, { smile: -0.4 }); student(715, 800, 1.2, G, { smile: 1, hair: "#C0762B" }); text("Worse after the tricky task?", 505, 420, 66); countdown("ask.end", 3, 505, 1130); }
  if (during("res", "but")) {
    text("No clear difference", 505, 400, 92); labs(525, "res", 0.03, (i) => (during("res:twenty") && i < 20 ? C.b : during("res:twenty") ? "#E07B00" : C.grey));
    if (during("res:twenty")) text("in 20 of 23 labs", 505, 1175, 84, C.b); source("Hagger and colleagues, 2016", 1240);
  }
  if (during("but", "verdict")) {
    const small = during("but:many");
    text("Earlier tests", 505, 400, 100);
    for (let i = 0; i < 198; i++) if (now > at("but:nearly") + i * 0.006) { const x = 118 + (i % 18) * 45.5, y = 480 + Math.floor(i / 18) * 48; box(x - 18, y - 18, 36, 36, 9, G, 4); }
    text("198", 270, 1105, 130, G); text("together: yes", 640, 1095, 74);
    if (small) tag("but:many", "many were small", 505, 1190, 66, C.a, -0.02);
  }
  if (during("verdict", "you")) verdict("NOT PROVEN", [["verdict:one", "23 labs", "Almost no effect.", C.b], ["verdict:case", "One pair of tasks", "So the case stays open.", C.a]]);
  if (during("you")) yourTurn(["Of 23 labs, how many saw", "no clear difference?"], "? ?", "20", C.b, "One small test is only a hint.", 230);
}
