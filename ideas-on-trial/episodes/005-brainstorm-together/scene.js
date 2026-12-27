// The numbers are from Diehl and Stroebe (1987), experiment 1, table 2, the mean of its two instructions:
// 27.995 and 74.495 different ideas, 2.5 and 9.495 good ones, for each four students.
C.bg = "#FFCB2E";
const HUES = [C.a, C.b, "#138A5B", "#8E44AD"], HAIR = [C.ink, "#C0762B", "#5B3A29", "#8A8AA0"];
const bulb = (x, y, s, lit = 1) => about(x, y, s, () => {
  dot(0, -10, 34, lit ? "#FFF3A8" : C.grey, 6); box(-17, 20, 34, 26, 7, "#C9CDD8", 6);
  g.beginPath(); g.moveTo(-10, -4); g.lineTo(0, 8); g.lineTo(10, -4); g.lineWidth = 5; g.strokeStyle = C.ink; g.stroke();
});
// Four students at one table; only `talk` speaks.
function table(y, talk) {
  [[180, -20], [395, -80], [615, -80], [830, -20]].forEach(([x, dy], i) => {
    student(x, y + dy, 1, HUES[i], { hair: HAIR[i], smile: i === talk ? 1.4 : -0.3 });
    if (i === talk) about(x + 20, y + dy - 165, 1 + 0.05 * Math.sin(now * 14), () => { box(-85, -65, 170, 120, 34, C.paper, 7); bulb(0, 0, 0.9); });
    else for (let k = 0; k < 3; k++) dot(x - 28 + k * 28, y + dy - 105, 8, C.ink);
  });
  box(80, y + 105, 850, 150, 60, "#A8683B", 9);
}
function rooms(y, busy) {
  for (let i = 0; i < 4; i++) {
    const x = 80 + (i % 2) * 435, yy = y + Math.floor(i / 2) * 380;
    g.save(); box(x, yy, 415, 360, 24, "#FFF4D0", 9); g.clip();
    student(x + 140, yy + 210, 1, HUES[i], { hair: HAIR[i], look: 1, smile: 1 }); box(x - 10, yy + 300, 435, 80, 0, "#A8683B", 8); g.restore();
    const n = Math.floor(clamp(busy - i * 0.06) * 6);
    for (let k = 0; k < n; k++) bulb(x + 262 + (k % 3) * 56, yy + 90 + Math.floor(k / 3) * 100, 0.72);
  }
}
// A heap of `n` bulbs, `cols` wide, growing up from y.
const heap = (x, y, n, cols, s) => { for (let i = 0; i < n; i++) bulb(x + (i % cols - (cols - 1) / 2) * 74 * s, y - Math.floor(i / cols) * 86 * s, 0.86 * s); };

function scene() {
  const turn = Math.floor(now / 1.1) % 4;
  if (during("hook", "a")) { bubble(["“Need ideas?", "Get everyone", "in a room.”"], 505, 510, 96); table(1000, -1); }
  if (during("a", "b")) { text("One table", 505, 420, 110); text("15 minutes", 505, 500, 60, C.a); table(830, turn); }
  if (during("b", "ask")) { text("Four rooms", 505, 385, 92); rooms(440, clamp((now - at("b:alone")) / 3.6)); }
  if (during("ask", "one")) {
    text("Who has more ideas?", 505, 430, 82);
    about(285, 770, pop("ask"), () => { box(-195, -220, 390, 440, 44, C.a, 9); box(-120, -60, 240, 60, 30, "#A8683B", 7); for (let i = 0; i < 4; i++) dot(-90 + i * 60, -95, 26, "#FFE3C4", 6); text("one table", 0, 150, 66, C.paper); }, -0.025);
    about(725, 770, pop("ask"), () => { box(-195, -220, 390, 440, 44, C.b, 9); for (let i = 0; i < 4; i++) { const x = -110 + (i % 2) * 115, y = -165 + Math.floor(i / 2) * 115; box(x, y, 105, 105, 14, C.paper, 6); dot(x + 52, y + 54, 26, "#FFE3C4", 6); } text("four rooms", 0, 150, 66, C.paper); }, 0.025);
    countdown("ask.end", 3, 505, 1130);
  }
  if (during("one", "why")) {
    box(80, 320, 850, 860, 40, C.paper, 8);
    const a = Math.round(28 * go("one:twenty", 0.9)), b = Math.round(74 * go("four:four", 1.4)), good = during("good");
    if (!good) { text("Different ideas", 505, 400, 58); heap(290, 1000, a, 8, 0.58); heap(715, 1000, b, 8, 0.58); if (a) text(a, 290, 1120, 110, C.a); if (b) text(b, 715, 1120, 110, C.b); }
    else { text("Good ideas", 505, 400, 58); [["2.5", 2.5, 290, C.a, "good"], ["9.5", 9.5, 715, C.b, "good:ideas"]].forEach(([s, n, x, color, ref]) => {
      if (!during(ref)) return; const k = go(ref, 0.8), h = n * 55 * k; box(x - 105, 990 - h, 210, h, [16, 16, 0, 0], color, 6); text(s, x, 1105, 100, color); }); }
    text("table", 290, 1160, 40, C.ink, "center", 700); text("rooms", 715, 1160, 40, C.ink, "center", 700);
    source("Diehl & Stroebe, 1987. 48 students, average of 4.", 1232);
  }
  if (during("why", "verdict")) {
    text("One talks.", 505, 410, 100); if (during("why:others")) text("Three wait.", 505, 515, 100, C.a);
    table(880, 1);
  }
  if (during("verdict", "you")) verdict("ALONE FIRST", [["verdict:think", "1. Think alone", "Write your own list.", C.b], ["verdict:then", "2. Then share", "Bring the lists together.", C.a]]);
  if (during("you")) yourTurn(["What slows", "the table down?"], "? ? ?", "Waiting", C.a, "Only one person can talk at a time.", 170);
}
