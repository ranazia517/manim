// The numbers are from Bushman (2002): 600 students, 200 a group, anger scores 29.78, 27.32 and 26.25.
C.bg = "#FFA366";
const flame = (x, y, s) => about(x, y, s, () => {
  const f = Math.sin(now * 9 + x) * 10;
  for (const [k, c] of [[1, C.a], [0.55, "#FFD23F"]]) {
    g.beginPath(); g.moveTo(0, 0); g.bezierCurveTo(-95 * k, -10, -80 * k, -95 * k, -25 * k, -125 * k); g.bezierCurveTo(-30 * k, -90 * k, 0, -100 * k, f * k, -200 * k);
    g.bezierCurveTo(30 * k, -120 * k, 95 * k, -90 * k, 0, 0); g.fillStyle = c; g.fill(); if (k === 1) { g.lineWidth = 8; g.strokeStyle = C.ink; g.stroke(); }
  }
});
// A punching bag; `swing` is its angle.
const bag = (x, y, s, swing) => about(x, y, s, () => {
  g.beginPath(); g.moveTo(0, 0); g.lineTo(0, 130); g.lineWidth = 12; g.strokeStyle = C.ink; g.stroke();
  box(-85, 125, 170, 380, 60, "#8E2F2F", 9); box(-85, 225, 170, 34, 0, C.paper, 6); box(-85, 375, 170, 34, 0, C.paper, 6);
}, swing);
const hit = () => 0.2 * Math.abs(Math.sin(now * 4.2));
function boxer(x, y, s, color, hair, face) {
  bag(x + 150 * s, y - 330 * s, s, -hit()); student(x - 130 * s, y, s, color, { hair, smile: face });
  const reach = 100 * s * (1 - Math.abs(Math.sin(now * 4.2))); dot(x - 20 * s + reach * 0.5, y + 100 * s, 38 * s, C.a, 7);
}
const thought = (x, y, w, h, draw) => { box(x - w / 2, y - h / 2, w, h, 60, C.paper, 7); dot(x - 40, y + h / 2 + 24, 15, C.paper, 6); dot(x - 62, y + h / 2 + 58, 9, C.paper, 5); about(x, y, 1, draw); };
const FACE = [["#8E44AD", C.ink], [C.b, "#C0762B"], ["#138A5B", "#5B3A29"]];

function scene() {
  if (during("hook", "a")) { bubble(["“Angry?", "Let it all out!”"], 505, 500, 108); boxer(505, 1040, 1.02, C.b, C.ink, -1); }
  if (during("a", "b")) {
    text("600 students", 505, 400, 96);
    about(505, 740, 1, () => { sheet(0, 0, 600, 560, 7 * go("a", 2), C.grey, 7);
      about(0, 20, pop("a:worst"), () => { box(-310, -130, 620, 250, 24, C.a, 9); text("“One of the worst", 0, -25, 66, C.paper); text("I have read!”", 0, 60, 66, C.paper); }, -0.09); }, -0.02);
    for (let i = 0; i < 5; i++) student(165 + i * 170, 1130, 0.62, [C.a, C.b, "#138A5B", "#8E44AD", C.grey][i], { hair: HAIRS[i], smile: during("a:worst") ? -1.6 : 0.7 });
  }
  if (during("b", "c")) {
    text("Group 1", 505, 380, 84); boxer(505, 960, 1.3, ...FACE[0], -1.6);
    about(290, 590, pop("b:thinking"), () => thought(0, 0, 330, 230, () => { student(0, -10, 0.72, C.a, { hair: "#5B3A29", smile: 0 }); }));
  }
  if (during("c", "ask")) {
    text("Group 2", 285, 390, 70); boxer(265, 900, 0.8, ...FACE[1], 0.4);
    about(210, 610, pop("c:thinking"), () => thought(0, 0, 220, 150, () => { box(-60, -9, 120, 18, 6, C.ink); for (const k of [-1, 1]) box(k * 62 - 15, -42, 30, 84, 8, C.b, 6); }));
    if (during("c:one#2")) { text("Group 3", 745, 390, 70); box(620, 1040, 250, 40, 12, "#A8683B", 7); student(745, 850, 1, ...[FACE[2][0]], { hair: FACE[2][1], smile: 0.2 });
      const left = 2 * (1 - clamp((now - at("c:just")) / 2.6)); text(`${Math.floor(left)}:${String(Math.round((left % 1) * 59)).padStart(2, "0")}`, 745, 660, 100, "#138A5B"); }
  }
  if (during("ask", "res")) {
    text("Who is most angry now?", 505, 420, 74);
    [["thinking", "of them"], ["thinking", "of fitness"], ["sitting", "still"]].forEach(([a, b], i) => about(210 + i * 295, 760, pop(`ask+${(i * 0.15).toFixed(2)}`), () => {
      box(-135, -240, 270, 480, 36, FACE[i][0], 8); student(0, -90, 0.95, C.paper, { hair: FACE[i][1], smile: -0.4 }); text(a, 0, 145, 50, C.paper); text(b, 0, 200, 50, C.paper); }));
    countdown("ask.end", 3, 505, 1130);
  }
  if (during("res", "verdict")) {
    text("Anger score afterwards", 505, 370, 66); box(80, 420, 850, 700, 40, C.paper, 8);
    [["hit it, thinking of them", 29.8, "res"], ["hit it, thinking of fitness", 27.3, "still"], ["sat still", 26.3, "still+0.3"]].forEach(([l, v, ref], i) => {
      const k = go(ref, 0.9), y = 480 + i * 210; if (!k) return;
      text(l, 130, y + 36, 46, C.ink, "left", 700); box(130, y + 60, v * 19 * k, 92, 16, FACE[i][0]); text(v.toFixed(1), 150 + v * 19 * k, y + 132, 72, FACE[i][0], "left"); });
    if (during("res", "still")) flame(505, 1060, 1.5 + 0.8 * go("res:kept", 1));
    source("Bushman, 2002. 200 students in each group.", 1200);
  }
  if (during("verdict", "you")) verdict("BAD ADVICE", [["verdict:letting", "Let it out", "and it keeps going.", C.a], ["verdict:two", "Two quiet minutes", "did better.", "#138A5B"]]);
  if (during("you")) yourTurn(["Which group had the", "lowest anger score?"], "? ? ?", "Sat still", "#138A5B", "Nothing beat something.", 150);
}
const HAIRS = [C.ink, "#C0762B", "#5B3A29", C.ink, "#C0762B"];
