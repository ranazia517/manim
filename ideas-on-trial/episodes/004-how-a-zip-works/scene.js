// The numbers are from Rozenblit and Keil (2002), study 2: 33 students, scores 3.89, 3.10 and 2.49 out of 7.
C.bg = "#8FCBFF";
const METAL = "#E9B949";
// A zip from y0 to y1; it is closed below the slider at `p`.
function zip(x, y0, y1, p, s = 1) {
  g.save(); g.beginPath(); g.rect(x - 330 * s, y0, 660 * s, y1 - y0); g.clip();
  const gap = (y) => 120 * s * clamp((p + 40 * s - y) / (330 * s)) ** 1.25;
  for (const k of [-1, 1]) {
    g.beginPath(); g.moveTo(x + k * 330 * s, y0);
    for (let y = y0; y <= y1; y += 10) g.lineTo(x + k * (gap(y) + 16 * s), y);
    g.lineTo(x + k * 330 * s, y1); g.closePath(); g.fillStyle = "#2F4B8F"; g.fill(); g.lineWidth = 7; g.strokeStyle = C.ink; g.stroke();
    const step = 52 * s;
    for (let y = y0 + (k > 0 ? step / 2 : 0); y < y1; y += step) box(x + k * gap(y) - (k > 0 ? 24 : 40) * s, y - 11 * s, 64 * s, 22 * s, 8 * s, METAL, 5);
  }
  g.restore();
  about(x, p, s, () => {
    g.beginPath(); g.moveTo(-105, -80); g.lineTo(105, -80); g.lineTo(66, 80); g.lineTo(-66, 80); g.closePath(); g.fillStyle = "#C9CDD8"; g.fill(); g.lineWidth = 8; g.strokeStyle = C.ink; g.lineJoin = "round"; g.stroke();
    box(-26, -20, 52, 190, 26, "#9CA3B5", 7); dot(0, 135, 12, C.bg, 5);
  });
}
const scale = (y, v, color) => { for (let i = 1; i <= 7; i++) { const x = 70 + i * 109, on = i <= Math.round(v); box(x - 48, y - 48, 96, 96, 22, on ? color : C.paper, 7); text(i, x, y + 20, 58, on ? C.paper : C.ink); } };

function scene() {
  if (during("hook", "try")) {
    zip(505, 300, 860, 580 + 170 * Math.sin(now * 1.6), 0.95);
    if (during("hook:from")) { text("How sure are you?", 505, 940, 60); scale(1010, 7 * clamp((now - at("hook:from")) / 1.2) * 1.01, C.b); }
    countdown("hook.end", 3, 505, 1170, 76);
  }
  if (during("try", "a")) {
    text("Explain it", 505, 420, 130); text("out loud", 505, 520, 90, C.a);
    zip(505, 600, 1010, 800, 0.75);
    countdown("try.end", 3, 505, 1140);
  }
  if (during("a", "b")) {
    text("33 students", 505, 420, 110); 
    about(230, 760, pop("a:students"), () => { box(-125, -190, 250, 380, 36, C.paper, 8); zip(0, -160, 160, 0, 0.35); });
    about(505, 760, pop("a:students+0.2"), () => { box(-125, -190, 250, 380, 36, C.paper, 8); g.beginPath(); g.arc(0, -30, 50, Math.PI, 0); g.lineWidth = 22; g.strokeStyle = C.ink; g.stroke(); box(-78, -30, 156, 130, 20, METAL, 7); dot(0, 25, 16, C.ink); box(-7, 25, 14, 42, 6, C.ink); });
    about(780, 760, pop("a:students+0.4"), () => { box(-125, -190, 250, 380, 36, C.paper, 8); box(-70, -120, 140, 110, 14, "#EAF3FF", 7); g.beginPath(); g.moveTo(-85, 5); g.lineTo(85, 5); g.quadraticCurveTo(80, 90, 35, 100); g.lineTo(35, 140); g.lineTo(-35, 140); g.lineTo(-35, 100); g.quadraticCurveTo(-80, 90, -85, 5); g.fillStyle = "#EAF3FF"; g.fill(); g.lineWidth = 7; g.strokeStyle = C.ink; g.stroke(); box(20, -100, 34, 16, 8, METAL, 5); });
    student(330, 1050, 0.7, C.a); student(505, 1050, 0.7, C.b, { hair: "#C0762B" }); student(680, 1050, 0.7, "#138A5B", { hair: "#5B3A29" });
    source("Rozenblit & Keil, 2002", 1236);
  }
  if (during("b", "ask")) {
    text("“I know how it works”", 505, 430, 74); scale(560, 3.9 * go("b:four", 0.8), C.b);
    if (during("b:four")) text("3.9 out of 7", 505, 690, 66);
    about(505, 940, pop("b:write"), () => sheet(0, 0, 560, 380, 5 * clamp((now - at("b:write")) / 1.5), C.b), -0.02);
  }
  if (during("ask", "res")) {
    text("After explaining it:", 505, 430, 84);
    for (const [x, k, label, color, ref] of [[285, -1, "up", C.b, "ask:up"], [725, 1, "down", C.a, "ask:down"]]) about(x, 770, pop(ref), () => {
      box(-180, -220, 360, 440, 44, color, 9); g.beginPath(); g.moveTo(0, k * 90 - 50); g.lineTo(-95, k * -30 - 50); g.lineTo(95, k * -30 - 50); g.closePath(); g.fillStyle = C.paper; g.fill(); text(label, 0, 165, 90, C.paper);
    });
    countdown("ask.end", 3, 505, 1130);
  }
  if (during("res", "zip")) {
    const v = 3.9 - 0.8 * go("res:three", 0.7) - 0.6 * go("res:two", 0.7);
    text("Their score", 505, 420, 84);
    box(80, 480, 850, 620, 40, C.paper, 8);
    [["before", 3.9, "res", C.b], ["after explaining", 3.1, "res:three", C.a], ["after a hard question", 2.5, "res:two", C.a]].forEach(([l, n, ref, color], i) => {
      const k = go(ref, 0.7), y = 540 + i * 185; if (!k) return;
      text(l, 130, y + 34, 48, C.ink, "left", 700); box(130, y + 54, (n / 7) * 750 * k, 76, 16, color); text(n.toFixed(1), 150 + (n / 7) * 750 * k, y + 114, 66, color, "left");
    });
    source("Scores out of 7. Rozenblit & Keil, 2002.", 1170);
  }
  if (during("zip", "verdict")) {
    const up = go("zip:up", 2.6), down = go("zip:down", 1.5);
    zip(505, 300, 1130, 1010 - 560 * up + 430 * down, 1.25);
    tag("zip:wedge", "a wedge", 770, 360, 66, C.a, 0.06);
    if (!during("zip:splits")) tag("zip:squeezes", "squeezes teeth together", 505, 1190, 58, C.b); else tag("zip:splits", "splits them apart", 505, 1190, 58, C.a);
  }
  if (during("verdict", "you")) verdict("NOT SO SURE", [["verdict:using", "Using it", "is easy.", C.b], ["verdict:understanding", "Understanding it", "To check, explain it.", C.a]]);
  if (during("you")) yourTurn(["What does the", "slider do?"], "? ? ?", "It’s a wedge", C.a, "It joins the teeth, and splits them.", 130);
}
