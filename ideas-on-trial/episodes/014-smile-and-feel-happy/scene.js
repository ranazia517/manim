// The numbers are from Coles and others (2022): 3,878 people, 19 countries, happiness on a scale from 1 to 7.
// Copying a happy face against a blank one: +0.49 [0.36, 0.61]. Pen in the teeth against the lips: +0.04 [-0.07, 0.15].
C.bg = "#FFE169";
const G = "#138A5B", SKIN = ["#FFE3C4", "#C98A5E", "#F4C79B", "#8D5A3B"];
const face = (x, y, r, smile, { skin = SKIN[0], pen = false, teeth = true } = {}) => about(x, y, r / 100, () => {
  dot(0, 0, 100, skin, 9); const blink = (now + x * 0.01) % 3.2 < 0.12 ? 0.15 : 1;
  for (const k of [-1, 1]) { g.beginPath(); g.ellipse(k * 36, -18, 11, 15 * blink, 0, 0, 7); g.fillStyle = C.ink; g.fill(); if (smile > 0.6) { g.globalAlpha = 0.35; dot(k * 62, 22, 17, C.a); g.globalAlpha = 1; } }
  g.lineWidth = 9; g.lineCap = "round"; g.lineJoin = "round"; g.strokeStyle = C.ink;
  if (smile > 0.55 && teeth) { g.beginPath(); g.moveTo(-50, 26); g.quadraticCurveTo(0, 26 + 80 * smile, 50, 26); g.closePath(); g.fillStyle = C.paper; g.fill(); g.stroke(); }
  else { g.beginPath(); g.moveTo(-42, 38); g.quadraticCurveTo(0, 38 + 50 * smile, 42, 38); g.stroke(); }
  if (pen) { box(-95, 36, 190, 20, 8, C.b, 6); g.beginPath(); g.moveTo(95, 36); g.lineTo(124, 46); g.lineTo(95, 56); g.fillStyle = C.ink; g.fill(); }
});
const scale = (y, v, color, k = 1) => { for (let i = 1; i <= 7; i++) { dot(125 + (i - 1) * 127, y, 42, C.paper, 7); text(i, 125 + (i - 1) * 127, y + 18, 50); } if (v) { const x = 125 + (v - 1) * 127; g.beginPath(); g.moveTo(x, y - 52); g.lineTo(x - 28, y - 100); g.lineTo(x + 28, y - 100); g.closePath(); g.fillStyle = color; g.globalAlpha = k; g.fill(); g.lineWidth = 6; g.strokeStyle = C.ink; g.stroke(); g.globalAlpha = 1; } };

function scene() {
  if (during("hook", "a")) {
    const k = go("hook", 0.5); text(during("hook:do") ? "Happier?" : during("hook:now") ? "Hold it…" : "Smile!", 505, 430, 150, C.ink);
    face(505, 800, 285 + 6 * Math.sin(now * 5), 0.2 + 0.8 * k);
  }
  if (during("a", "b")) {
    bubble(["“Smile, and you’ll", "feel happier.”"], 505, 470, 92);
    for (let i = 0; i < 19; i++) { const r = i < 7 ? 0 : i < 13 ? 1 : 2, c = i < 7 ? i : i < 13 ? i - 7 : i - 13; about((r ? 187 : 124) + c * 127, 730 + r * 132, pop("a:nearly+" + (i * 0.06).toFixed(2), 0.3), () => face(0, 0, 54, 0.9, { skin: SKIN[i % 4] })); }
    text("3,878 people, 19 countries", 505, 1125, 62); source("Coles and colleagues, 2022", 1195);
  }
  if (during("b", "ask")) {
    const blank = during("b:they") && !during("b:each"), both = during("b:each");
    if (!both) { text("Copy this face", 505, 410, 100); about(300, 720, 1, () => { box(-190, -230, 380, 460, 20, C.paper, 9); face(0, -20, 140, blank ? 0 : 1); text("photo", 0, 195, 50, C.grey); }, -0.04); text("→", 520, 745, 110); face(740, 720, 160, blank ? 0 : go("b:copied", 0.6), { skin: SKIN[1] }); }
    else { text("How happy are you?", 505, 420, 92); face(285, 690, 150, 1, { skin: SKIN[1] }); face(725, 690, 150, 0, { skin: SKIN[1] }); scale(1010, 0); text("not at all", 80, 1115, 46, C.ink, "left", 700); text("a great deal", 930, 1115, 46, C.ink, "right", 700); }
  }
  if (during("ask", "res")) { text("Did the smile lift it?", 505, 430, 90); face(285, 730, 180, 0, { skin: SKIN[1] }); face(725, 730, 180, 1, { skin: SKIN[1] }); countdown("ask.end", 3, 505, 1090); }
  if (during("res", "pen")) {
    text("Yes", 505, 430, 160, G); face(505, 650, 145, go("res", 0.8), { skin: SKIN[1] });
    const x = 230, k = go("res:half", 0.9); text("+0.5", 505, 960, 150, G); box(x, 1010, 550, 74, 20, C.paper, 8); box(x, 1010, 550 * 0.0817 * k, 74, [20, 0, 0, 20], G, 8);
    text("the whole scale, 1 to 7", 505, 1150, 50, C.ink, "center", 700); source("Coles and colleagues, 2022", 1220);
  }
  if (during("pen", "verdict")) {
    text("A pen in the teeth", 505, 420, 96); face(505, 740, 225, 0.5, { skin: SKIN[2], pen: true, teeth: false });
    tag("pen:clear", "no clear difference", 505, 1090, 78, C.a, -0.02); source("Coles and colleagues, 2022", 1220);
  }
  if (during("verdict", "you")) verdict("A LITTLE", [["verdict:lift", "Copy a smile", "A small lift.", G], ["verdict:only", "Half a point of 7", "A step, not a leap.", C.b]]);
  if (during("you")) yourTurn(["On a scale of 7,", "how big was the lift?"], "? ?", "+0.5", G, "You can stop smiling now. Or not.", 230);
}
