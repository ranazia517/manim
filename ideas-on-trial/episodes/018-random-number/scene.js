// Tversky and Kahneman (1974): a wheel gave 10 or 65, and the middle guesses for African countries in the UN were 25% and 45%.
// Today 54 of the 193 members of the United Nations are in Africa, about 28%.
C.bg = "#FF9E8A";
const G = "#138A5B", N = [65, 20, 90, 35, 10, 75, 50, 5, 85, 40], TONE = ["#FFD84D", C.paper, "#8FD3FF", C.paper, "#B9A7FF"];
const wheel = (x, y, s, turn) => about(x, y, s, () => {
  dot(0, 0, 300, C.ink);
  N.forEach((n, i) => { g.save(); g.rotate(turn + (i * Math.PI) / 5); g.beginPath(); g.moveTo(0, 0); g.arc(0, 0, 284, -Math.PI / 2 - Math.PI / 10, -Math.PI / 2 + Math.PI / 10); g.closePath(); g.fillStyle = TONE[i % 5]; g.fill(); g.lineWidth = 6; g.strokeStyle = C.ink; g.stroke(); text(n, 0, -185, 82); g.restore(); });
  dot(0, 0, 48, C.a, 8);
  g.beginPath(); g.moveTo(-42, -345); g.lineTo(42, -345); g.lineTo(0, -262); g.closePath(); g.fillStyle = C.a; g.fill(); g.lineWidth = 8; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke();
});
const spin = (ref, d, i, rounds) => { const k = 1 - (1 - clamp((now - at(ref)) / d)) ** 3; return -(i * Math.PI) / 5 + (k - 1) * rounds * 2 * Math.PI; };
const globe = (x, y, s) => about(x, y, s, () => {
  dot(0, 0, 190, "#8FD3FF", 9); g.beginPath();
  [[-70, -95], [-20, -112], [40, -100], [72, -48], [112, -38], [66, 28], [58, 82], [20, 132], [-8, 88], [-14, 22], [-62, 12], [-100, -36]].forEach(([a, b], i) => (i ? g.lineTo(a, b) : g.moveTo(a, b)));
  g.closePath(); g.fillStyle = G; g.fill(); g.lineJoin = "round"; g.lineWidth = 7; g.strokeStyle = C.ink; g.stroke();
});
const scale = (y, from, to, color, ref) => { box(110, y - 9, 790, 18, 9, C.ink); const k = go(ref, 0.8), x = (n) => 110 + n * 7.9; dot(x(from), y, 30, C.paper, 8); text(from, x(from), y - 60, 70); dot(x(from + (to - from) * k), y, 38, color, 8); if (k > 0.6) text(to + "%", x(to) + (to > from ? 40 : -60), y + 145, 116, color); };

function scene() {
  if (during("hook", "mine")) { const done = during("hook:now-0.2"); wheel(505, done ? 640 : 790, done ? 0.8 : 1.3, spin("hook", 1.5, 0, 3)); if (done) { globe(235, 1085, 0.8); text("More than 65%?", 685, 1065, 62, C.a); text("Or less?", 675, 1160, 64, C.b); } }
  if (during("mine", "a")) { globe(505, 640, 1.2); text("Your guess?", 505, 1010, 130); text("…%", 505, 1160, 130, C.a); }
  if (during("a", "b")) { wheel(505, 660, 0.9, now * 5); student(230, 1050, 0.85, C.b, { look: -0.8 }); student(505, 1050, 0.85, G, { look: -0.8, hair: "#C0762B" }); student(780, 1050, 0.85, C.a, { look: -0.8 }); source("Tversky & Kahneman, 1974", 1265); }
  if (during("b", "ask")) {
    wheel(280, 600, 0.66, spin("b", 0.8, 4, 1)); student(280, 930, 1.15, C.b, { look: -1 }); 
    if (during("b:others-0.1")) { wheel(735, 600, 0.66, spin("b:others", 0.9, 0, 1)); student(735, 930, 1.15, C.a, { look: -1, hair: "#C0762B" }); }
    source("Tversky & Kahneman, 1974", 1270);
  }
  if (during("ask", "res")) { text("Different guesses?", 505, 410, 96); wheel(270, 660, 0.55, -(4 * Math.PI) / 5); wheel(740, 660, 0.55, 0); text("saw 10", 270, 925, 84, C.b); text("saw 65", 740, 925, 84, C.a); countdown("ask.end", 3, 505, 1100); }
  if (during("res", "but")) { text("Countries in Africa", 505, 400, 92); if (during("res:ten-0.4")) { text("Saw 10, guessed", 110, 530, 60, C.b, "left"); scale(680, 10, 25, C.b, "res:twenty"); } if (during("res:five#2-0.6")) { text("Saw 65, guessed", 110, 910, 60, C.a, "left"); scale(1060, 65, 45, C.a, "res:forty"); } source("Middle guess. Tversky & Kahneman, 1974", 1265); }
  if (during("but", "verdict")) { about(505, 620, pop("but"), () => { for (let i = 0; i < 4; i++) box(-240 + i * 14, -140 + i * 20, 440, 220, 20, "#9BE3B4", 8); dot(22, 30, 72, C.paper, 8); text("$", 22, 66, 100, G); }); tag("but:fix-0.2", "Still fooled", 505, 990, 130, C.a, -0.04); source("Tversky & Kahneman, 1974", 1200); }
  if (during("verdict", "you")) verdict("IT CAN FOOL YOU", [["verdict:first", "The first number", "It pulls your guess.", C.a], ["verdict:make", "Guess first", "Then hear the others.", G]]);
  if (during("you")) yourTurn(["Saw 10, guessed 25%.", "Saw 65, guessed?"], "? ?", "45%", C.a, "The real answer today: about 28%", 230);
}
