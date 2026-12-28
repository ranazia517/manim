// The numbers are from Cepeda, Vul, Rohrer, Wixted and Pashler (2008), 1,354 people. Recall after 70 days, read from
// figure 3a: about 0.29 with no gap and 0.61 with 21 days (the text gives +111%). After 7 days with no gap: about 0.88.
C.bg = "#C9E86B";
const GREEN = "#138A5B", SNOW = "#EAF4FF";
const flakes = (x, y, w, h) => { for (let i = 0; i < 26; i++) dot(x + ((i * 137 + 14 * Math.sin(now * 1.3 + i)) % w + w) % w, y + (i * 83 + now * (50 + (i % 4) * 22)) % h, 5 + (i % 3) * 2, C.paper); };
const kipling = (x, y, s) => { student(x, y, s, "#7A5230", { smile: 0, hair: "#4A3021" }); about(x, y, s, () => {
  for (const k of [-1, 1]) { g.beginPath(); g.arc(k * 26, 9, 20, 0, 7); g.lineWidth = 6; g.strokeStyle = C.ink; g.stroke(); g.beginPath(); g.moveTo(0, 26); g.quadraticCurveTo(k * 26, 18, k * 42, 42); g.quadraticCurveTo(k * 18, 42, 0, 36); g.fillStyle = "#4A3021"; g.fill(); }
}); };
// A window onto a snowy golf course with a red ball rolling to the hole.
const golf = (x, y, w, h, roll) => {
  g.save(); g.beginPath(); g.roundRect(x, y, w, h, 40); g.clip();
  g.fillStyle = "#6FA8E8"; g.fillRect(x, y, w, h);
  g.beginPath(); g.moveTo(x, y + h * 0.62); g.quadraticCurveTo(x + w * 0.4, y + h * 0.45, x + w, y + h * 0.68); g.lineTo(x + w, y + h); g.lineTo(x, y + h); g.fillStyle = SNOW; g.fill();
  const fx = x + w * 0.82, fy = y + h * 0.84;
  g.beginPath(); g.ellipse(fx, fy, 36, 11, 0, 0, 7); g.fillStyle = C.ink; g.fill();
  box(fx - 5, fy - 230, 10, 230, 4, C.ink); g.beginPath(); g.moveTo(fx + 5, fy - 230); g.lineTo(fx + 100, fy - 195 + 8 * Math.sin(now * 5)); g.lineTo(fx + 5, fy - 155); g.fillStyle = C.b; g.fill();
  if (roll < 1) dot(x + w * 0.5 + (fx - x - w * 0.5) * roll, fy - 14, 22, C.a, 6);
  kipling(x + w * 0.27, y + h * 0.56, 1.15); flakes(x, y, w, h); g.restore();
  g.beginPath(); g.roundRect(x, y, w, h, 40); g.lineWidth = 9; g.strokeStyle = C.ink; g.stroke();
};
const day = (x, y, s, top, mark, color) => about(x, y, s, () => { box(-85, -85, 170, 180, 22, C.paper, 8); box(-85, -85, 170, 52, [22, 22, 0, 0], color, 8); text(top, 0, -46, 34, C.paper); mark(); });
const cards = (x, y, s) => about(x, y, s, () => { for (let i = 2; i >= 0; i--) box(-52 + i * 9, -36 - i * 9, 104, 78, 12, C.paper, 6); text("?", 0, 26, 64, C.b); });
// Ten facts; `n` of them are still known, the rest fade.
const facts = (x, y, n, ref, color) => { for (let i = 0; i < 10; i++) { const k = pop(ref + "+" + (i * 0.07).toFixed(2), 0.3), on = i < n; about(x + (i % 5) * 150, y + (i > 4 ? 132 : 0), k, () => { box(-62, -52, 124, 104, 16, on ? color : "#DDE3C8", on ? 7 : 0); if (on) right(0, 0, 30, C.paper); }); } };

function scene() {
  if (during("hook", "advice")) {
    text("Who invented", 505, 390, 92); text("snow golf?", 505, 485, 92);
    golf(80, 530, 850, 560, go("hook+0.5", 1.6));
    tag("hook:rudyard", "Rudyard Kipling", 505, 1165, 80, C.a, -0.03);
  }
  if (during("advice", "a")) { bubble(["“Study it all", "in one go.”"], 505, 520, 118); student(330, 950, 1.35, C.b, { look: 1 });
    for (let i = 0; i < 6; i++) { const k = pop("advice+" + (0.2 + i * 0.15).toFixed(2)); about(690 + 12 * Math.sin(i * 2), 1120 - i * 56, k, () => box(-150, -26, 300, 52, 10, [C.a, C.b, GREEN, "#8E44AD", "#E07B00", C.a][i], 7)); } }
  if (during("a", "b")) {
    text("32 odd facts", 505, 400, 110);
    for (let i = 0; i < 32; i++) about(130 + (i % 8) * 107, 510 + Math.floor(i / 8) * 122, pop("a+" + (0.6 + i * 0.05).toFixed(2), 0.3), () => { box(-44, -48, 88, 96, 14, i === 11 ? C.a : C.paper, 6); text(i === 11 ? "⛳" : "?", 0, 20, 54, i === 11 ? C.paper : C.grey); });
    tag("a:later", "then, go over them again", 505, 1070, 58, C.ink);
    source("Cepeda and colleagues, 2008. 1,354 people.", 1190);
  }
  if (during("b", "ask")) {
    text("When to go over it?", 505, 400, 86);
    box(80, 460, 850, 330, 40, C.paper, 8); text("in one go", 120, 535, 62, C.a, "left"); cards(230, 670, 1.2); cards(230 + 190 * go("b:minutes"), 670, 1.2); if (during("b:minutes")) text("minutes later", 520, 690, 56, C.ink, "left", 700);
    about(505, 985, pop("b:others"), () => { box(-425, -155, 850, 330, 40, C.paper, 8); text("with a gap", -385, -80, 62, C.b, "left"); });
    if (during("b:waited")) { cards(200, 1035, 1.2); const k = go("b:waited", 1); for (let i = 0; i < 3; i++) if (k > i / 3) { box(320 + i * 130, 985, 112, 96, 16, C.b, 7); text("week", 376 + i * 130, 1026, 34, C.paper); text(i + 1, 376 + i * 130, 1070, 44, C.paper); } if (k >= 1) cards(800, 1035, 1.2); }
  }
  if (during("ask", "one")) {
    text("10 weeks later", 505, 420, 110);
    student(270, 660, 1.35, C.a, { smile: 0.4 }); student(740, 660, 1.35, C.b, { smile: 0.4, hair: "#C0762B" }); sheet(505, 700, 150, 200, 0); text("?", 505, 740, 120, C.ink);
    text("one go", 270, 990, 62, C.a); text("with a gap", 740, 990, 62, C.b);
    countdown("ask.end", 3, 505, 1130);
  }
  if (during("one", "but")) {
    text("Facts remembered", 505, 370, 84);
    text("One go", 120, 470, 62, C.a, "left"); facts(205, 550, 3, "one:about", C.a); if (during("one:three")) text("about 3 in 10", 890, 470, 58, C.ink, "right");
    if (during("gap")) { text("3 week gap", 120, 850, 62, C.b, "left"); facts(205, 930, 6, "gap:about", C.b); if (during("gap:six")) text("about 6 in 10", 890, 850, 58, C.ink, "right"); }
    source("After 10 weeks. Cepeda and colleagues, 2008.", 1185);
  }
  if (during("but", "verdict")) {
    text("Test in one week?", 505, 420, 98);
    day(505, 600, pop("but:week"), "TEST", () => text("7", 0, 70, 100), C.a);
    text("One go", 505, 805, 70, C.a); facts(205, 890, 9, "but:did", C.a);
    if (during("but:nine")) text("almost 9 in 10", 505, 1160, 78);
  }
  if (during("verdict", "you")) verdict("NOT FOR LONG", [["verdict:fine", "In one go", "Fine for next week.", C.a], ["verdict:keep", "With a gap", "Better for months.", C.b]]);
  if (during("you")) yourTurn(["Who invented", "snow golf?"], "? ? ?", "Rudyard Kipling", C.a, "Ask yourself again tomorrow.", 100);
}
