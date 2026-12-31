// Gruber, Gelman and Ranganath (2014): people rated how curious they were about trivia questions, then waited for each answer.
// Surprise test a day later (second group): 46% of answers to curious questions, 28% of the others. Faces shown while waiting were also remembered a little better.
C.bg = "#FFF08A";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C";
const dino = (x, y, s, step = 0) => about(x, y, s, () => {
  g.lineWidth = 10; g.lineJoin = "round"; g.strokeStyle = C.ink; for (const [k, f] of [[-50, 1], [40, -1]]) box(k + 10 * step * f, 90, 48, 110, [0, 0, 14, 14], "#3E8E5A", 9);
  g.beginPath(); g.moveTo(-300, 60); g.quadraticCurveTo(-170, 20, -110, -40); g.quadraticCurveTo(-20, -110, 60, -90); g.quadraticCurveTo(110, -110, 110, -210); g.quadraticCurveTo(110, -290, 190, -290); g.lineTo(290, -270); g.quadraticCurveTo(320, -230, 285, -210); g.lineTo(200, -190); g.quadraticCurveTo(190, 60, 90, 110); g.quadraticCurveTo(-60, 150, -300, 60); g.closePath(); g.fillStyle = "#58B87A"; g.fill(); g.stroke();
  dot(195, -245, 15, C.paper, 6); dot(199, -245, 5, C.ink); g.beginPath(); g.moveTo(170, -60); g.lineTo(225, -40); g.lineTo(215, -20); g.lineWidth = 12; g.lineCap = "round"; g.stroke(); for (let i = 0; i < 4; i++) dot(-120 + i * 50, 20 - i * 14, 12, "#3E8E5A");
});
const card = (x, y, s, q, c, turn = 0) => about(x, y, s, () => { box(-110, -140, 220, 280, 24, C.paper, 9); text(q, 0, 50, 170, c); }, turn);

function scene() {
  if (during("hook", "a")) { dino(500, 760, 1.25, Math.sin(now * 5)); if (during("hook:dinosaur-0.2")) text("dino-saur = ?", 505, 1150, 120, C.a); }
  if (during("a", "b")) { card(505, 580, 1.25, "?", P); text("How curious are you?", 505, 870, 84); for (let i = 0; i < 6; i++) box(130 + i * 127, 1070 - i * 26, 100, 60 + i * 26, 14, now > at("a:curious") + i * 0.12 ? ["#FFD2B8", "#FFB48A", "#FF985E", "#F97C38", O, C.a][i] : C.paper, 8); source("Gruber and others, 2014", 1220); }
  if (during("b", "ask")) { const k = go("b", 1.4); box(90, 400, 830, 420, 40, k < 0.5 ? "#26305E" : "#8FCBFF", 9); const a = Math.PI * (1.05 + 0.5 * k); dot(505 + 340 * Math.cos(a), 790 + 330 * Math.sin(a), 56, k < 0.5 ? "#FFE9A8" : "#FFC21A", 8); text("1 day later", 505, 730, 120, C.paper); tag("b:surprise-0.2", "surprise test!", 505, 960, 104, C.a, -0.04); source("Gruber and others, 2014", 1180); }
  if (during("ask", "res")) { card(280, 620, 1.2, "?", O, -0.06); card(730, 620, 1.2, "?", C.grey, 0.06); text("curious", 280, 890, 84, O); text("not curious", 730, 890, 76); countdown("ask.end", 3, 505, 1080, 110); }
  if (during("res", "but")) {
    text("Answers remembered", 505, 420, 80); [["res:twenty-0.4", 28, "not curious", C.grey], ["res:forty-0.4", 46, "curious", O]].forEach(([ref, v, w, c], i) => { const x = 285 + i * 440, k = go(ref, 0.7), h = v * 11 * k; box(x - 130, 1060 - h, 260, h + 4, [20, 20, 0, 0], c, 9); text(w, x, 1140, 72, c === C.grey ? C.ink : c); if (during(ref)) text(v + "%", x, 1030 - h, 120, c === C.grey ? C.ink : c); });
    box(90, 1056, 830, 12, 6, C.ink); source("Gruber and others, 2014", 1225);
  }
  if (during("but", "why")) { [["#7A1F3D", G], [C.ink, C.b], ["#C0762B", P]].forEach(([hair, c], i) => { box(75 + i * 295, 500, 270, 400, 24, C.paper, 9); student(210 + i * 295, 660, 1.05, c, { hair, smile: 0.6 }); }); text("Faces too", 505, 440, 120, P); tag("but:better-0.6", "a little better", 505, 1030, 96, G, -0.03); source("Gruber and others, 2014", 1190); }
  if (during("why", "verdict")) { for (let i = 0; i < 27; i++) student(140 + (i % 9) * 91, 480 + Math.floor(i / 9) * 125, 0.4, [G, C.b, P][i % 3], { hair: i % 2 ? C.ink : "#C0762B" }); text("small groups", 505, 890, 90, C.a); if (during("why:earlier-0.2")) tag("why:earlier-0.2", "earlier study: the same", 505, 1060, 66, G); }
  if (during("verdict", "you")) verdict("IT REALLY HELPS", [["verdict:read-0.3", "Before you read", "Ask a question.", O], ["verdict:answered-0.4", "A real question", "One you want answered.", G]]);
  if (during("you")) yourTurn(["Which answers did", "people remember?"], "? ?", "Curious ones", O, "Dinosaur = terrible lizard", 116);
}
