// Zhao and Epley (2021), experiment 1: 52 pairs in a public park. One wrote three compliments and guessed the other's feelings, 0 to 10.
// Awkward: guessed 3.46, real 2.06. Good mood: guessed 7.79, real 8.81. How well the words were chosen: writer 6.62, reader 8.59. 52 more pairs gave no compliments.
C.bg = "#FFCAD4";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C", N = "#C0762B";
const tree = (x, y, s) => about(x, y, s, () => { box(-18, 0, 36, 150, 8, "#8A5A33", 7); for (const [a, b, r] of [[-60, -20, 70], [60, -20, 70], [0, -80, 85]]) dot(a, b, r, "#3FA46A", 7); dot(0, -25, 62, "#3FA46A"); });
const scale10 = (y, ref, v, c, label) => { text(label, 110, y - 55, 62, c, "left"); box(110, y - 30, 790, 90, 45, C.paper, 8); const k = go(ref, 0.8) * v / 10; if (k > 0.02) { g.save(); g.beginPath(); g.roundRect(114, y - 26, 782, 82, 41); g.clip(); g.fillStyle = c; g.fillRect(114, y - 26, 782 * k, 82); g.restore(); } if (during(ref)) text(v, 870, y - 55, 84, c, "right"); };

function scene() {
  if (during("hook", "a")) { student(280, 850, 1.75, C.b); student(745, 850, 1.75, O, { hair: N, look: 0.4 }); if (during("hook:nothing-0.5")) { bubble(["…"], 330, 600, 120); } else bubble(["You're great!"], 400, 560, 92); if (during("hook:awkward-0.3") && !during("hook:nothing-0.5")) tag("hook:awkward-0.3", "awkward?", 700, 420, 76, C.a, 0.06); }
  if (during("a", "b")) { tree(170, 560, 1.5); tree(850, 540, 1.3); box(80, 1010, 850, 26, 13, "#3FA46A"); [[330, C.b, C.ink], [470, C.a, N], [640, G, "#8A8AA0"], [780, P, C.ink]].forEach(([x, c, h], i) => now > at("a") + 0.3 + i * 0.2 && student(x, 860, 0.78, c, { hair: h })); text("friends, couples, family", 505, 1130, 76, P); source("Zhao & Epley, 2021", 1220); }
  if (during("b", "ask")) { box(150, 400, 710, 560, 24, C.paper, 9); ["You always listen.", "You're so funny.", "I trust you."].forEach((w, i) => { if (now > at("b:three-0.2") + i * 0.55) text(`${i + 1}. ${w}`, 205, 540 + i * 150, 62, [C.b, G, P][i], "left"); }); if (during("b:guessed-0.3")) tag("b:guessed-0.3", "How will they feel?", 505, 1070, 78, C.a, -0.03); source("Zhao & Epley, 2021", 1200); }
  if (during("ask", "res")) { student(505, 620, 2.1, O, { hair: N, smile: 0, look: 0.5 }); for (const k of [-1, 1]) { g.globalAlpha = 0.5; dot(505 + k * 88, 690, 26, C.a); g.globalAlpha = 1; } text("awkward?", 505, 430, 110, C.a); countdown("ask.end", 3, 505, 1150, 90); }
  if (during("res", "but")) { text("How awkward?", 505, 440, 116, C.a); scale10(660, "res:guessed-0.2", 3.5, C.grey, "the guess"); scale10(900, "res:real-0.2", 2.1, G, "the real answer"); source("0 = not at all, 10 = extremely", 1060); source("Zhao & Epley, 2021", 1120); }
  if (during("but", "why")) { text("How happy?", 505, 440, 120, G); scale10(660, "but:guessed-0.2", 7.8, C.grey, "the guess"); scale10(900, "but:eight-0.2", 8.8, G, "the real answer"); source("52 pairs in the park", 1060); source("Zhao & Epley, 2021", 1120); }
  if (during("why", "verdict")) { student(260, 620, 1.35, C.b, { smile: -0.5 }); bubble(["Are my words", "good enough?"], 640, 560, 64, -1); if (during("why:friends-0.3")) { student(750, 965, 1.1, O, { hair: N, smile: 1.5 }); bubble(["Lovely words!"], 385, 985, 72, 1); } source("Zhao & Epley, 2021", 1225); }
  if (during("verdict", "you")) verdict("SAY IT", [["verdict:perfect-0.4", "Not perfect", "The words matter less.", O], ["verdict:true-0.3", "But true", "Say what you really think.", G]]);
  if (during("you")) yourTurn(["How many kind things", "did each writer write?"], "? ?", "3", C.a, "Who gets one from you today?");
}
