// The numbers are from Macnamara, Hambrick and Oswald (2014): share of the variance in performance explained by
// deliberate practice, 88 studies, 11,135 people. The chess masters' hours are from Gobet and Campitelli (2007), cited there.
C.bg = "#EBD9A8";
const G = "#138A5B", V = "#8E44AD";
const pawn = (x, y, s, color = C.ink) => about(x, y, s, () => { g.fillStyle = color; g.beginPath(); g.arc(0, -52, 34, 0, 7); g.fill(); g.beginPath(); g.moveTo(-20, -28); g.lineTo(20, -28); g.lineTo(36, 48); g.lineTo(-36, 48); g.fill(); box(-54, 44, 108, 30, 10, color); });
const note = (x, y, s, color = C.ink) => about(x, y, s, () => { g.fillStyle = color; g.beginPath(); g.ellipse(-18, 46, 30, 22, -0.3, 0, 7); g.fill(); box(4, -70, 10, 118, 3, color); g.beginPath(); g.moveTo(9, -70); g.quadraticCurveTo(62, -50, 44, 0); g.lineWidth = 12; g.strokeStyle = color; g.stroke(); });
const ball = (x, y, s, color = C.ink) => about(x, y, s, () => { dot(0, 0, 58, C.paper, 8); dot(0, 0, 20, color); for (let i = 0; i < 5; i++) { const a = now * 1.5 + i * 1.257; g.beginPath(); g.moveTo(20 * Math.cos(a), 20 * Math.sin(a)); g.lineTo(54 * Math.cos(a), 54 * Math.sin(a)); g.lineWidth = 7; g.strokeStyle = color; g.stroke(); } });
const cap = (x, y, s, color = C.ink) => about(x, y, s, () => { g.fillStyle = color; box(-34, 0, 68, 42, 10, color); g.fillStyle = color; g.beginPath(); g.moveTo(0, -48); g.lineTo(80, -10); g.lineTo(0, 28); g.lineTo(-80, -10); g.fill(); box(60, -10, 7, 56, 3, color); });
const bag = (x, y, s, color = C.ink) => about(x, y, s, () => { box(-26, -58, 52, 40, 12, null, 10); box(-66, -34, 132, 90, 14, color); box(-66, 2, 132, 8, 0, C.bg); });
const clock = (x, y, r, turns) => { dot(x, y, r, C.paper, 11); for (let i = 0; i < 12; i++) dot(x + 0.82 * r * Math.sin(i * Math.PI / 6), y + 0.82 * r * Math.cos(i * Math.PI / 6), 6, C.ink); for (const [len, k, w] of [[0.7, 1, 12], [0.45, 1 / 12, 17]]) { const a = turns * k * 2 * Math.PI; g.beginPath(); g.moveTo(x, y); g.lineTo(x + len * r * Math.sin(a), y - len * r * Math.cos(a)); g.lineWidth = w; g.lineCap = "round"; g.strokeStyle = len > 0.5 ? C.a : C.ink; g.stroke(); } };
const pie = (x, y, r, part, color) => { dot(x, y, r, C.paper, 10); g.beginPath(); g.moveTo(x, y); g.arc(x, y, r - 5, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * part); g.closePath(); g.fillStyle = color; g.fill(); g.lineWidth = 7; g.strokeStyle = C.ink; g.stroke(); };

function scene() {
  if (during("hook", "a")) {
    clock(505, 540, 200, now * 1.4);
    text(Math.round(10000 * go("hook", 2.2)).toLocaleString("en"), 505, 920, 190, C.a); text("hours = expert?", 505, 1020, 84);
    student(505, 1160, 0.75, C.b, { smile: 1.4 });
  }
  if (during("a", "b")) {
    text("88 studies", 505, 410, 130, C.a); if (during("a:eleven")) text(Math.round(11135 * go("a:eleven", 1)).toLocaleString("en") + " people", 505, 510, 76);
    [[pawn, "chess", "a:chess", C.ink], [note, "music", "a:musicians", C.b], [ball, "sport", "a:athletes", C.a], [cap, "school", "a:students", G], [bag, "work", "a:workers", V]].forEach(([draw, s, ref, color], i) => about(i < 3 ? 220 + i * 285 : 362 + (i - 3) * 285, i < 3 ? 700 : 985, pop(ref), () => { box(-125, -120, 250, 245, 36, C.paper, 8); draw(0, -20, 0.95, color); text(s, 0, 100, 48); }));
    source("Macnamara, Hambrick & Oswald, 2014", 1190);
  }
  if (during("b", "ask")) {
    text("Why is one better?", 505, 420, 98);
    box(140, 1000, 300, 130, 14, C.b, 8); box(570, 760, 300, 370, 14, C.a, 8); student(290, 830, 1.05, C.b, { smile: 0.4 }); student(720, 590, 1.05, C.a, { smile: 1.5, hair: "#C0762B" });
    if (during("b:practice")) tag("b:practice", "practice?", 505, 1190, 84, C.ink, -0.03);
  }
  if (during("ask", "res")) { pawn(505, 545, 2.6); text("Games: how much", 505, 850, 90); text("is practice?", 505, 950, 90); countdown("ask.end", 3, 505, 1130); }
  if (during("res", "more")) {
    text("Games", 505, 410, 110); pie(505, 730, 260, 0.26 * go("res", 1.4), C.a); pawn(640, 660, 0.8); text("everything else", 505, 860, 50);
    text(Math.round(26 * go("res", 1.4)) + "%", 505, 1160, 170, C.a); 
  }
  if (during("more", "why")) {
    text("Comes from practice", 505, 390, 82);
    [[pawn, "Games", 26, "more", C.a], [note, "Music", 21, "more:music", C.b], [ball, "Sports", 18, "more:sports", "#D35400"], [cap, "School", 4, "more:school", G], [bag, "Jobs", 1, "more:jobs", V]].forEach(([draw, s, n, ref, color], i) => {
      const y = 480 + i * 145, k = go(ref, 0.6); if (!during(ref)) return;
      draw(150, y + 20, 0.72, color); box(235, y - 32, 690, 104, 20, C.paper, 6); box(235, y - 32, 690 * (n / 100) * k, 104, [20, 0, 0, 20], color, 6); text(n === 1 ? "under 1%" : n + "%", 905, y + 45, n === 1 ? 62 : 72, color, "right"); text(s, 440, y + 40, 54, C.ink, "left");
    });
    source("Macnamara, Hambrick & Oswald, 2014", 1215);
  }
  if (during("why", "verdict")) {
    text("Hours to chess master", 505, 410, 78);
    [[3000, "why:three", 300, C.b, 65], [23000, "why:others", 710, C.a, 500]].forEach(([n, ref, x, color, h]) => { const k = go(ref, 0.7); if (k > 0) box(x - 110, 1090 - h * k, 220, h * k, 0, color, 8); pawn(x, 1012 - h * k, 0.95); if (k > 0) text(Math.round(n * k).toLocaleString("en"), x, 1175, 90, color); });
    source("Gobet & Campitelli, 2007", 1240);
  }
  if (during("verdict", "you")) verdict("HALF TRUE", [["verdict:practice", "Practice helps", "So do other things.", G], ["verdict:magic", "10,000 hours", "Not a magic number.", C.a]]);
  if (during("you")) yourTurn(["In games, how much", "comes from practice?"], "? ?", "26%", C.a, "Don’t count the hours. Start.", 230);
}
