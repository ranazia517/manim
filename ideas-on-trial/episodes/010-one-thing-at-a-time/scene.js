// The numbers are from Kornell and Bjork (2008), experiment 1a: 35% and 61% right; 78% rated "in a row" as good or better.
C.bg = "#FFB37C";
const G = "#138A5B";
// Small paintings by three made-up painters; `n` changes the picture, not the style.
function painting(x, y, s, who, n) {
  about(x, y, s, () => {
    box(-85, -85, 170, 170, 8, "#8D5A34", 7); g.save(); g.beginPath(); g.rect(-66, -66, 132, 132); g.clip();
    if (who === 0) { g.fillStyle = "#BDE3FF"; g.fillRect(-66, -66, 132, 132); for (let i = 0; i < 60; i++) dot(((i * 37 + n * 23) % 132) - 66, ((i * 61 + n * 41) % 132) - 66, 9, ["#1B4FD8", "#3FA7D6", "#FFD23F", "#FFFFFF"][(i + n) % 4]); }
    if (who === 1) { g.fillStyle = "#FFF1D6"; g.fillRect(-66, -66, 132, 132); for (let i = 0; i < 5; i++) { g.fillStyle = [C.a, C.ink, "#FFC21A"][(i + n) % 3]; g.fillRect(-60 + ((i * 47 + n * 29) % 95), -60 + ((i * 31 + n * 37) % 90), 42, 34); } g.fillStyle = C.ink; g.fillRect(-66 + ((n * 31) % 90) + 16, -66, 8, 132); g.fillRect(-66, -66 + ((n * 43) % 90) + 16, 132, 8); }
    if (who === 2) { g.fillStyle = "#CDE8C9"; g.fillRect(-66, -66, 132, 132); for (let i = 0; i < 6; i++) { g.beginPath(); for (let k = 0; k <= 22; k++) { const xx = -70 + k * 6.4, yy = -50 + i * 21 + 13 * Math.sin(k * 0.5 + n * 1.7 + i * 0.6); k ? g.lineTo(xx, yy) : g.moveTo(xx, yy); } g.lineWidth = 11; g.strokeStyle = ["#138A5B", "#8E44AD", "#2E6F40"][i % 3]; g.stroke(); } }
    g.restore();
  });
}
const MIX = [0, 2, 1, 1, 0, 2, 2, 1, 0], wall = (y, s, mixed, ref, pace) => { for (let i = 0; i < 9; i++) painting(505 + (i % 3 - 1) * 230 * s, y + Math.floor(i / 3) * 215 * s, 1.15 * s * clamp((now - at(ref) - i * pace) / 0.22), mixed ? MIX[i] : Math.floor(i / 3), i + 1); };

function scene() {
  if (during("hook", "a")) { bubble(["“Learn one thing", "at a time.”"], 505, 480, 92); for (let i = 0; i < 4; i++) painting(170 + i * 224, 960, 1.2 * pop(`hook+${(0.3 + i * 0.25).toFixed(2)}`), 0, i + 1); }
  if (during("a", "b")) { 
    if (during("a", "a:six")) { text("12 painters", 505, 420, 110); for (let i = 0; i < 3; i++) { const p = pop(`a:spot+${(i * 0.3).toFixed(1)}`); painting(235 + i * 270, 760, 1.42 * p, i, 3); if (p) text(["dots", "blocks", "waves"][i], 235 + i * 270, 960, 60); } }
    else { text("In a row", 505, 400, 110, C.a); wall(560, 1, false, "a:every", 0.28); } }
  if (during("b", "ask")) { text("Mixed up", 505, 400, 110, C.b); wall(560, 1, true, "b", 0.4); }
  if (during("ask", "row")) {
    text("Who painted this?", 505, 420, 96); painting(505, 660, 2.1, 2, 11 + Math.floor(now * 1.2));
    tag("ask:which", "In a row?", 285, 950, 72, C.a, -0.03); tag("ask:which+0.3", "Mixed up?", 725, 950, 72, C.b, 0.03);
    countdown("ask.end", 3, 505, 1130);
  }
  if (during("row", "sure")) {
    text("New paintings named right", 505, 370, 60); box(80, 420, 850, 720, 40, C.paper, 8);
    [["In a row", 35, "row", C.a], ["Mixed up", 61, "mix", C.b]].forEach(([l, v, ref, color], i) => {
      if (!during(ref)) return; const k = go(ref, 1), y = 460 + i * 340, w = v * 7.7 * k;
      text(l, 125, y + 60, 64, color, "left"); text(`${Math.round(v * k)}%`, 885, y + 62, 90, color, "right");
      g.save(); g.beginPath(); g.roundRect(125, y + 90, 770, 180, 16); g.fillStyle = "#EFE6DC"; g.fill(); g.beginPath(); g.rect(125, y + 90, w, 180); g.clip();
      for (let c = 0; c < 5; c++) painting(125 + 78 + c * 154, y + 180, 0.88, i ? MIX[c] : 0, c + 1 + i * 5); g.restore(); });
    source("Kornell & Bjork, 2008. 120 students.", 1212);
  }
  if (during("sure", "verdict")) {
    text("“In a row was as good,", 505, 410, 76); text("or better!”", 505, 495, 76);
    for (let i = 0; i < 9; i++) student(235 + (i % 3) * 270, 640 + Math.floor(i / 3) * 175, 0.68, i < 7 ? C.a : C.b, { hair: [C.ink, "#C0762B", "#5B3A29"][(i * 2) % 3], smile: i < 7 ? 1.4 : 0 });
    tag("sure:most", "78% said so", 505, 1205, 64, C.a, -0.02);
  }
  if (during("verdict", "you")) verdict("MIX IT UP", [["verdict:feels", "It feels messy", "That’s fine.", C.a], ["verdict:see", "But you see", "what is different.", C.b]]);
  if (during("you")) yourTurn(["Which felt better?", "Which worked better?"], "? / ?", "Mixed worked", C.b, "In a row only felt better.", 118);
}
