// The numbers are from Simons and Chabris (1999): 192 observers counted, 46% missed the unexpected event (on screen for 5 seconds).
// The game in the hook is ours: the red players pass seven times while a penguin in the dark team's colour walks across.
C.bg = "#D8C7F7";
const G = "#138A5B", DARK = "#2B2B3A";
const T0 = 3.5, STEP = 1.02, PASSES = 7;
const RED = [[215, 520], [775, 560], [505, 1010]], INK = [[480, 480], [215, 960], [795, 960]];
const spot = (list, i, t, k) => [list[i][0] + 50 * Math.sin(t * 1.1 + i * 2.1 + k), list[i][1] + 34 * Math.cos(t * 1.4 + i * 1.7 + k)];
const throwBall = (list, order, t, k, color) => { const n = Math.floor(clamp(t / STEP, 0, order.length - 1.001)), f = ease(clamp((clamp(t, 0, STEP * (order.length - 1)) - n * STEP) / (STEP * 0.75))); const a = spot(list, order[n], t, k), b = spot(list, order[Math.min(n + 1, order.length - 1)], t, k); dot(a[0] + (b[0] - a[0]) * f, a[1] + 80 + (b[1] - a[1]) * f - 90 * Math.sin(f * Math.PI), 32, color, 8); };
const penguin = (x, y, s, step = 0) => about(x, y, s, () => {
  for (const k of [-1, 1]) { g.beginPath(); g.ellipse(k * 32, 132 - 9 * Math.max(0, Math.sin(step + k * 1.57)), 30, 13, 0, 0, 7); g.fillStyle = "#F39C12"; g.fill(); }
  for (const k of [-1, 1]) { g.beginPath(); g.ellipse(k * 78, 34, 18, 58, k * -0.35 + 0.1 * Math.sin(step), 0, 7); g.fillStyle = DARK; g.fill(); }
  g.beginPath(); g.ellipse(0, 15, 82, 118, 0, 0, 7); g.fillStyle = DARK; g.fill(); g.beginPath(); g.ellipse(0, 40, 54, 82, 0, 0, 7); g.fillStyle = C.paper; g.fill();
  for (const k of [-1, 1]) { dot(k * 25, -50, 15, C.paper); dot(k * 25, -50, 7, C.ink); } g.beginPath(); g.moveTo(-17, -32); g.lineTo(17, -32); g.lineTo(0, -10); g.closePath(); g.fillStyle = "#F39C12"; g.fill();
}, 0.05 * Math.sin(step));
function game(t, { faint = false } = {}) {
  box(70, 360, 870, 850, 40, "#F4EEFF", 9); g.save(); g.beginPath(); g.roundRect(75, 365, 860, 840, 36); g.clip();
  INK.forEach((_, i) => { const [x, y] = spot(INK, i, t, 1); g.globalAlpha = faint ? 0.25 : 1; student(x, y, 0.95, DARK, { hair: "#6B4226" }); g.globalAlpha = 1; });
  const px = -120 + (t - 1.9) * 262; if (px > -110 && px < 1130) penguin(px, 770, faint ? 1.15 : 0.88, t * 9);
  RED.forEach((_, i) => { const [x, y] = spot(RED, i, t, 0); g.globalAlpha = faint ? 0.25 : 1; student(x, y, 0.95, C.a); g.globalAlpha = 1; });
  g.globalAlpha = faint ? 0.25 : 1; throwBall(INK, [0, 2, 1, 0, 1, 2, 0, 1], t + 0.3, 1, DARK); throwBall(RED, [0, 1, 2, 0, 2, 1, 0, 2], t, 0, "#F39C12"); g.globalAlpha = 1; g.restore();
}
const umbrella = (x, y, s) => about(x, y, s, () => { student(0, 60, 1, G, { hair: "#6B4226" }); box(66, -120, 9, 230, 3, C.ink); g.beginPath(); g.arc(70, -110, 130, Math.PI, 0); g.closePath(); g.fillStyle = "#F39C12"; g.fill(); g.lineWidth = 9; g.strokeStyle = C.ink; g.stroke(); });
const ape = (x, y, s) => about(x, y, s, () => { const B = "#4A3B35"; for (const k of [-1, 1]) { g.beginPath(); g.ellipse(k * 92, 70, 30, 92, k * -0.18, 0, 7); g.fillStyle = B; g.fill(); } g.beginPath(); g.ellipse(0, 75, 88, 105, 0, 0, 7); g.fillStyle = B; g.fill(); g.beginPath(); g.ellipse(0, 88, 50, 62, 0, 0, 7); g.fillStyle = "#7A655C"; g.fill(); dot(0, -62, 68, B); g.beginPath(); g.ellipse(0, -44, 46, 36, 0, 0, 7); g.fillStyle = "#A08A7F"; g.fill(); for (const k of [-1, 1]) { dot(k * 21, -72, 12, C.paper); dot(k * 21, -72, 6, C.ink); dot(k * 9, -46, 4, C.ink); } g.beginPath(); g.moveTo(-20, -28); g.quadraticCurveTo(0, -18, 20, -28); g.lineWidth = 6; g.strokeStyle = C.ink; g.stroke(); });

function scene() {
  if (during("hook", "q")) { text("Count the red passes", 505, 342, 74, C.a); game(clamp(now - T0, 0, PASSES * STEP)); if (now < T0) { const n = Math.ceil(T0 - now); if (n <= 1) tag("hook+2.6", "Go!", 505, 790, 120, C.a); } }
  if (during("q", "again")) { if (during("q:but")) { text("Did you see…", 505, 430, 110); penguin(505, 780, 2.1, now * 8); } else { text("Passes:", 505, 520, 120); text("7", 505, 960, 420, C.a); } }
  if (during("again", "a")) { text("Watch again", 505, 342, 74); game(2.1 + (now - at("again")) * 0.92, { faint: true }); }
  if (during("a", "b")) {
    bubble(["“I’d notice something", "strange.”"], 505, 460, 78);
    if (during("a:famous-0.5")) { about(505, 900, pop("a:famous-0.5"), () => { box(-330, -230, 660, 430, 34, C.ink); box(-300, -200, 600, 370, 20, "#F4EEFF"); student(-180, -20, 0.95, DARK, { hair: "#6B4226" }); student(180, -20, 0.95, C.grey); const f = (Math.sin(now * 3) + 1) / 2; dot(-120 + 240 * f, 60 - 70 * Math.sin(f * Math.PI), 30, "#F39C12", 7); }); source("Simons & Chabris, 1999", 1210); }
  }
  if (during("b", "res")) {
    text("Then, for 5 seconds…", 505, 410, 84); if (during("b:woman-0.2")) about(265, 715, pop("b:woman-0.2"), () => umbrella(0, 0, 1.2)); if (during("b:gorilla-0.2")) about(735, 790, pop("b:gorilla-0.2"), () => ape(0, 0, 1.45));
    if (during("b:woman")) text("umbrella", 285, 1135, 70); if (during("b:gorilla")) text("gorilla suit", 735, 1135, 70); source("Simons & Chabris, 1999", 1210);
  }
  if (during("res", "verdict")) {
    text("192 people", 505, 410, 100); const k = go("res:forty", 0.9);
    for (let i = 0; i < 50; i++) { const missed = i < 23 && k * 23 > i; dot(135 + (i % 10) * 82, 500 + Math.floor(i / 10) * 82, 31, missed ? C.a : "#F4EEFF", 7); }
    if (during("res:forty")) { text(Math.round(46 * k) + "%", 505, 1085, 200, C.a); text("missed it", 505, 1165, 72); } source("Simons & Chabris, 1999", 1230);
  }
  if (during("verdict", "you")) verdict("NOT ALWAYS", [["verdict:look", "Looking hard at one", "You can miss another.", C.a], ["verdict:miss", "46% missed it", "For 5 whole seconds.", C.b]]);
  if (during("you")) yourTurn(["How many people", "missed it?"], "? ?", "46%", C.a, "“I would have seen it.” Would you?", 230);
}
