// Brooks (2014). Study 1: 113 students sang on a karaoke game; score by voice recognition: "I am anxious" 53%, no words 69%, "I am excited" 81%.
// Study 2: 140 students gave a speech; "I am excited" was rated more persuasive, competent and confident than "I am calm".
C.bg = "#FFE94D";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C";
const mic = (x, y, s, turn = 0) => about(x, y, s, () => { box(-22, 40, 44, 210, 14, C.ink); dot(0, 0, 66, "#C9CCDA", 9); for (const k of [-1, 0, 1]) box(-58, k * 28 - 4, 116, 8, 4, C.ink); box(-62, 46, 124, 26, 8, C.a, 7); }, turn);
const note = (x, y, s, c) => about(x, y, s, () => { g.save(); g.rotate(-0.3); g.beginPath(); g.ellipse(0, 0, 32, 23, 0, 0, 7); g.fillStyle = c; g.fill(); g.restore(); box(22, -118, 11, 118, 4, c); box(22, -118, 52, 24, 6, c); });
const curtain = () => { for (let i = 0; i < 5; i++) { box(40 + i * 34, 300, 36, 880, [0, 0, 18, 18], i % 2 ? "#B51E33" : C.a); box(1010 - 40 - 36 - i * 34, 300, 36, 880, [0, 0, 18, 18], i % 2 ? "#B51E33" : C.a); } };
const beat = (x, y, w) => { g.beginPath(); for (let i = 0; i <= 120; i++) { const u = (i / 120 + now * 0.55) % 0.25, d = u > 0.1 && u < 0.15 ? Math.sin((u - 0.1) * 125) * 95 : 0; g[i ? "lineTo" : "moveTo"](x + (w * i) / 120, y - d); } g.lineWidth = 13; g.lineJoin = "round"; g.strokeStyle = C.a; g.stroke(); };

function scene() {
  if (during("hook", "a")) { curtain(); student(505, 780, 1.7, C.b, { smile: -0.9 }); mic(505, 1090, 0.7); beat(230, 510, 550); if (during("hook:calm-0.2")) tag("hook:calm-0.2", "“Calm down!”", 505, 390, 84, P, -0.03); }
  if (during("a", "b")) { text("113 singers", 505, 430, 130, P); student(330, 760, 1.7, O, { smile: 0.2 }); mic(640, 760, 1.1, -0.5); [C.b, C.a, G].forEach((c, i) => { const k = (now * 0.35 + i / 3) % 1; g.globalAlpha = Math.min(1, 3 - 3 * k); note(640 + k * 220, 690 - k * 130 + 30 * Math.sin(now * 3 + i), 0.9, c); g.globalAlpha = 1; }); source("Brooks, 2014", 1235); }
  if (during("b", "ask")) { text("Say it first:", 505, 420, 110); [["b:anxious-0.5", "“I am anxious.”", C.a], ["b:nothing-0.4", "(nothing)", C.grey], ["b:excited-0.5", "“I am excited.”", G]].forEach(([ref, t, c], i) => about(505, 570 + i * 220, pop(ref), () => { box(-400, -88, 800, 176, 44, C.paper, 9); text(t, 0, 32, 92, c); })); source("Brooks, 2014", 1200); }
  if (during("ask", "res")) { mic(505, 520, 1.5); text("3 words", 505, 1010, 120); countdown("ask.end", 3, 505, 1130, 84); }
  if (during("res", "but")) {
    text("Singing score", 505, 420, 110);
    [["res:fifty-0.4", 53, "anxious", C.a], ["res:sixty-0.4", 69, "nothing", C.grey], ["res:eighty-0.4", 81, "excited", G]].forEach(([ref, v, w, c], i) => { const x = 215 + i * 290, k = during(ref) ? go(ref, 0.7) : 0, n = Math.round((v / 100) * 12 * k); for (let j = 0; j < 12; j++) box(x - 95, 1010 - j * 41, 190, 33, 10, j < n ? c : "#FFF8C9", 5); text(w, x, 1110, 64, c); if (during(ref)) text(v + "%", x, 1195, 84, c); });
    source("Brooks, 2014", 1250);
  }
  if (during("but", "why")) { box(270, 760, 470, 360, 20, "#B8733A", 9); student(505, 600, 1.5, G, { smile: 1.2 }); box(270, 800, 470, 330, 20, "#B8733A", 9); mic(505, 870, 0.55); tag("but:calm-0.4", "calm", 215, 690, 74, C.grey, 0.06); tag("but:excited-0.2", "excited", 790, 480, 94, G, 0.05); source("Brooks, 2014: 140 speeches", 1210); }
  if (during("why", "verdict")) { beat(90, 560, 830); [["why:fear-0.2", "Fear", C.a, 280], ["why:excitement-0.2", "Excitement", G, 700]].forEach(([ref, w, c, x], i) => about(x, 850, pop(ref), () => { box(-(i ? 240 : 165), -80, i ? 480 : 330, 160, 40, c, 9); text(w, 0, 30, i ? 80 : 96, C.paper); })); if (during("why:step-0.3")) { const k = go("why:step-0.3", 0.8); student(290 + 330 * k, 1060 - 50 * Math.sin(k * 3.14), 0.75, C.b, { smile: -0.7 + 2 * k }); } }
  if (during("verdict", "you")) verdict("THERE’S A BETTER LINE", [["verdict:fight-0.2", "“Calm down”", "Hard with a racing heart.", C.a], ["verdict:excited-0.5", "“I am excited”", "Say it out loud.", G]]);
  if (during("you")) yourTurn(["Which three words", "helped the singers?"], "? ? ?", "I am excited", G, "Say it out loud.", 124);
}
