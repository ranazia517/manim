// Ross, Greene and House (1977), study 4: 80 students asked to walk around campus for 30 minutes wearing a sign.
// 48 agreed and guessed 62% of others would; 32 refused and guessed 33% would.
C.bg = "#FFB84D";
const G = "#0E7A4C", P = "#7A3FF2";
const board = (x, y, s, lines = ["EAT AT", "JOE’S"]) => about(x, y, s, () => { box(-150, -130, 300, 270, 14, C.paper, 9); lines.forEach((l, i) => text(l, 0, -10 + i * 88, 80, i ? C.a : C.ink)); for (const k of [-1, 1]) box(k * 90 - 9, -190, 18, 64, 4, C.ink); });
const half = (x, y, k, yes) => student(x, y, k, yes ? G : C.a, { smile: yes ? 1.2 : -0.7, hair: yes ? C.ink : "#C0762B" });
const bar = (y, v, color, ref) => { const k = go(ref, 0.8); box(100, y, 810, 130, 28, C.paper, 9); box(100, y, 810 * v * k, 130, 28, color, 9); };

function scene() {
  if (during("hook", "a")) { const step = Math.sin(now * 5) * 12, x = 505 + Math.sin(now * 0.9) * 60; student(x, 600 + step, 1.9, C.b, { smile: -0.4 }); board(x, 1000 + step, 1.3); text("30 min", 505, 420, 110); }
  if (during("a", "b")) { text("80 students", 505, 410, 124, C.b); for (let i = 0; i < 80; i++) { const yes = i < 48, r = Math.floor(i / 10), ref = yes ? "a:forty-0.2" : "a:thirty-0.2"; about(140 + (i % 10) * 81, 490 + r * 78, 1, () => { const on = during(ref); dot(0, 0, 32, on ? (yes ? G : C.a) : C.paper, 6); if (on) (yes ? right : wrong)(0, 0, 15, C.paper); }); } if (during("a:forty-0.2")) text("48 yes", 290, 1175, 100, G); if (during("a:thirty-0.2")) text("32 no", 730, 1175, 100, C.a); source("Ross, Greene & House, 1977", 1260); }
  if (during("b", "ask")) { about(505, 560, 1, () => bubble(["How many others", "would say yes?"], 0, 0, 88, 0)); half(290, 920, 1.5, true); half(720, 920, 1.5, false); source("Ross, Greene & House, 1977", 1260); }
  if (during("ask", "res")) { text("The same guess?", 505, 430, 110); half(290, 680, 1.6, true); half(720, 680, 1.6, false); text("said yes", 290, 1070, 76, G); text("said no", 720, 1070, 76, C.a); countdown("ask.end", 3, 505, 1190, 80); }
  if (during("res", "verdict")) { text("“They would say yes”", 505, 410, 78); half(180, 525, 0.75, true); text("People who said yes", 270, 560, 60, G, "left"); bar(690, 0.62, G, "res:sixty-0.4"); if (during("res:sixty")) text("62%", 850, 670, 92, G); if (during("but")) { half(180, 900, 0.75, false); text("People who said no", 270, 935, 60, C.a, "left"); bar(1065, 0.33, C.a, "but:thirty-0.4"); if (during("but:thirty-0.1")) text("33%", 850, 1045, 92, C.a); } source("Ross, Greene & House, 1977", 1250); }
  if (during("verdict", "you")) verdict("DON’T COUNT ON IT", [["verdict:own-0.2", "“Everyone thinks so”", "Often it just means: me.", C.a], ["verdict:ask-0.2", "Ask three people", "Then say it.", G]]);
  if (during("you")) yourTurn(["Both groups thought most", "people were like who?"], "? ?", "Like them", P, "So, would your friends wear it?", 160);
}
