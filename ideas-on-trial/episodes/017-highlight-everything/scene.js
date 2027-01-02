// Fowler and Barker (1974): articles of about 8,000 words, one hour, a review and a 54-question test a week later.
// The grades are from Dunlosky and others (2013), who rated ten techniques: highlighting low, practice testing high.
C.bg = "#F7B7D2";
const G = "#138A5B", Y = "#FFE600", PK = "#FF6FB5";
const page = (x, y, s, marks, k = 1, turn = 0) => about(x, y, s, () => { box(-190, -240, 380, 480, 18, C.paper, 8); for (let i = 0; i < 9; i++) { const w = i % 3 === 2 ? 220 : 310, m = marks[i]; if (m) { const p = clamp(k * marks.filter(Boolean).length - marks.slice(0, i).filter(Boolean).length); box(-165, -212 + i * 50, (w + 16) * p, 36, 5, m); } box(-157, -200 + i * 50, w, 12, 6, C.ink); } }, turn);
const pen = (x, y, s, color, turn = 0.5) => about(x, y, s, () => { box(-28, -190, 56, 190, 12, color, 8); box(-20, 0, 40, 34, 4, C.ink); g.beginPath(); g.moveTo(-15, 34); g.lineTo(15, 34); g.lineTo(-3, 62); g.closePath(); g.fillStyle = color; g.fill(); g.lineWidth = 6; g.strokeStyle = C.ink; g.stroke(); }, turn);
const ALL = [Y, Y, Y, PK, Y, Y, Y, PK, Y], SOME = [Y, 0, 0, Y, Y, 0, 0, Y, 0], NONE = [0, 0, 0, 0, 0, 0, 0, 0, 0];

function scene() {
  if (during("hook", "a")) { const k = clamp((now - 0.2) / 3.4), i = Math.min(8, Math.floor(k * 9)), f = k * 9 - i; page(505, 790, 1.75, ALL, k); if (k < 1) pen(235 + f * 500, 390 + i * 87, 1.15, ALL[i]); }
  if (during("a", "b")) {
    text("1 hour, long articles", 505, 410, 80);
    if (!during("a:only")) { page(520, 745, 1.15, NONE, 1, 0.09); page(490, 740, 1.15, NONE, 1, -0.03); } if (during("a:only")) { page(280, 730, 1.02, NONE); text("read", 280, 1080, 80, C.b); } if (during("a:highlighted-0.3")) { page(735, 730, 1.02, SOME, go("a:highlighted-0.3", 1.2)); text("highlight", 735, 1080, 80, C.a); }
    source("Fowler & Barker, 1974", 1180);
  }
  if (during("b", "ask")) {
    if (!during("b:then-0.2")) { text("1 week later", 505, 410, 110); for (let i = 0; i < 7; i++) about(145 + i * 120, 760, pop("b+" + (0.1 + i * 0.13).toFixed(2), 0.3), () => { box(-50, -70, 100, 140, 16, C.paper, 7); box(-50, -70, 100, 40, [16, 16, 0, 0], i === 6 ? C.a : C.ink); text(i + 1, 0, 45, 72); }); }
    else { text("54", 505, 560, 260, C.a); text("questions", 505, 670, 100); for (let i = 0; i < 4; i++) { box(230, 745 + i * 105, 550, 80, 18, C.paper, 6); dot(275, 785 + i * 105, 20, i === 1 ? G : C.paper, 6); box(320, 779 + i * 105, 400 - 70 * (i % 2), 12, 6, C.ink); } }
  }
  if (during("ask", "res")) { student(280, 640, 1.45, C.b, { smile: 0.5, look: 1 }); student(735, 640, 1.45, C.a, { smile: 0.5, look: -1, hair: "#C0762B" }); text("read", 280, 1010, 84, C.b); text("highlight", 735, 1010, 84, C.a); text("Who won?", 505, 420, 120); countdown("ask.end", 3, 505, 1140); }
  if (during("res", "but")) {
    text("No better", 505, 420, 140, C.a); const k = go("res:they-0.3", 0.8);
    box(170, 1010 - 380 * k, 240, 380 * k, 0, C.b, 8); box(600, 1010 - 380 * k, 240, 380 * k, 0, Y, 8); box(110, 1010, 790, 12, 6, C.ink); if (k > 0.95) text("=", 505, 860, 150); text("read", 290, 1100, 74, C.b); text("highlight", 720, 1100, 74, C.a); source("Fowler & Barker, 1974", 1190);
  }
  if (during("but", "rank")) {
    text("The highlighters", 505, 410, 96); page(270, 780, 1.05, SOME);
    if (during("but:better")) { text("marked", 500, 660, 74, C.ink, "left"); tag("but:better", "better", 690, 750, 72, G, -0.03); } if (during("but:little")) { text("the rest", 500, 910, 74, C.ink, "left"); tag("but:little", "a bit worse", 710, 1000, 68, C.a, 0.03); } source("Fowler & Barker, 1974", 1190);
  }
  if (during("rank", "verdict")) {
    text("10 ways to study", 505, 410, 96);
    [["Highlighting", "rank:highlighting", "LOW", C.a, 560, 0.18], ["Testing yourself", "rank:testing", "HIGH", G, 860, 1]].forEach(([s, ref, grade, color, y, v]) => { if (!during(ref + "-0.2")) return; box(80, y - 60, 850, 240, 36, C.paper, 8); text(s, 120, y + 25, 76, C.ink, "left"); box(120, y + 65, 520, 70, 20, "#EEF1F6", 6); box(120, y + 65, 520 * v * go(ref, 0.7), 70, 20, color, 6); text(grade, 785, y + 130, 96, color); });
    source("Dunlosky and colleagues, 2013", 1190);
  }
  if (during("verdict", "you")) verdict("LOW MARKS", [["verdict:highlight", "Highlight less", "It didn’t raise the score.", C.a], ["verdict:ask", "Close the book", "Ask yourself what it said.", G]]);
  if (during("you")) yourTurn(["Which way to study", "got a high grade?"], "? ?", "Testing", G, "And you just did it.", 170);
}
