// Asch (1956): 123 students, 12 rounds with a wrong majority. 76% erred at least once; 36.8% of answers were wrong; 24% never yielded.
// A control group made less than 1% errors.
C.bg = "#C5B3F5";
const G = "#0E7A4C", O = "#F58220";
const LINES3 = [["A", 300], ["B", 420], ["C", 230]];
const board = (y, k = 1, mark) => { box(90, y, 260, 560, 28, C.paper, 9); box(208, y + 500 - 420 * k, 24, 420 * k, 6, C.ink); box(390, y, 540, 560, 28, C.paper, 9); LINES3.forEach(([n, h], i) => { const x = 485 + i * 175; box(x - 12, y + 470 - h * k, 24, h * k, 6, mark === n ? (n === "B" ? G : C.a) : C.ink); text(n, x, y + 538, 60, mark === n ? (n === "B" ? G : C.a) : C.ink); }); };
const says = (x, y, s, w, color) => about(x, y, s, () => { box(-52, -56, 104, 100, 26, C.paper, 6); g.beginPath(); g.moveTo(-16, 42); g.lineTo(0, 68); g.lineTo(16, 42); g.fillStyle = C.paper; g.fill(); g.lineWidth = 6; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke(); text(w, 0, 22, 74, color); });
const row = (y, ref, step, you) => { for (let i = 0; i < 6; i++) { const x = 130 + i * 150, me = i === 5; student(x, y, 0.8, me ? O : C.b, { hair: me ? "#C0762B" : C.ink, look: me ? 0.2 : 0, smile: me ? -0.8 : 0.6 }); if (!me) says(x, y - 135, pop(ref + "+" + (i * step).toFixed(2), 0.25), "A", C.a); else if (you) says(x, y - 135, pop(ref + "+" + (5 * step + 0.2).toFixed(2), 0.25), "?", O); } };

function scene() {
  if (during("hook", "a")) { board(330, clamp(0.35 + now * 1.6)); if (during("hook:now-0.2")) row(1095, "hook:everyone", 0.13, true); }
  if (during("a", "b")) { about(505, 520, pop("a"), () => bubble(["I’d never just", "follow the group."], 0, 0, 82, 1)); student(660, 830, 1.5, O, { hair: "#C0762B", smile: 1 }); if (during("a:hundred-0.3")) { text("123", 270, 930, 170, C.b); text("students", 270, 1020, 80, C.b); } source("Asch, 1956", 1200); }
  if (during("b", "ask")) { row(600, "b:they", 0.12, true); if (during("b:twelve-0.2")) { text("12 rounds", 505, 910, 100); for (let i = 0; i < 12; i++) about(150 + (i % 6) * 142, 1000 + Math.floor(i / 6) * 125, pop("b:twelve+" + (i * 0.12).toFixed(2), 0.25), () => { box(-54, -52, 108, 104, 20, C.a, 7); text("A", 0, 28, 76, C.paper); }); } source("Asch, 1956", 1235); }
  if (during("ask", "res")) { text("How many went along?", 505, 420, 84); student(505, 680, 1.8, O, { hair: "#C0762B", look: Math.sin(now * 3) * 0.6, smile: -0.5 }); countdown("ask.end", 3, 505, 1160); }
  if (during("res", "but")) { text("3 out of 4", 505, 430, 160, C.a); for (let i = 0; i < 4; i++) { const x = 170 + i * 223, w = i < 3 && during("res+" + (0.1 + i * 0.15).toFixed(2)); student(x, 760, 1.15, w ? C.a : i === 3 ? G : C.grey, { hair: i % 2 ? "#C0762B" : C.ink, smile: w ? -0.6 : 0.8 }); if (w) says(x, 600, 1, "A", C.a); } text("at least once", 505, 1130, 96); source("Asch, 1956", 1220); }
  if (during("but", "alone")) { text("All their answers", 505, 410, 100); const k = go("but:nearly", 0.8); box(80, 490, 850, 170, 30, C.a, 9); box(80, 490, 850 * 0.632 * k, 170, 30, G, 9); if (k > 0.8) { text("63% right", 350, 600, 88, C.paper); text("37%", 775, 600, 88, C.paper); } if (during("but:one-0.2")) { for (let i = 0; i < 4; i++) student(170 + i * 223, 840, 1, i === 3 ? G : C.grey, { smile: i === 3 ? 1.3 : 0 }); text("1 in 4 never gave in", 505, 1150, 86, G); } source("Asch, 1956", 1235); }
  if (during("alone", "verdict")) { board(400, 1, "B"); text("Alone:", 505, 1090, 100); text("under 1% wrong", 505, 1200, 100, G); source("Asch, 1956", 1270); }
  if (during("verdict", "you")) verdict("MAYBE YOU WOULD", [["verdict:write", "Write it down", "Your answer, first.", G], ["verdict:hear", "Then listen", "And see what changes.", C.b]]);
  if (during("you")) yourTurn(["How many went along", "at least once?"], "? ?", "3 in 4", C.a, "And the right line was B.", 220);
}
