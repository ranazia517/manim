// The numbers are from Rogowsky, Calhoun and Tallal (2015): scores out of 48 straight after,
// listeners 29.82 (audio) and 31.40 (text), readers 34.60 and 34.20. The instruction part had 61 adults.
C.bg = "#8FE3DB";
const phones = (x, y, s) => { g.beginPath(); g.arc(x, y - 4 * s, 82 * s, Math.PI, 0); g.lineWidth = 16 * s; g.strokeStyle = C.ink; g.stroke(); for (const k of [-1, 1]) box(x + k * 80 * s - 19 * s, y - 22 * s, 38 * s, 66 * s, 16 * s, C.a, 6); };
const book = (x, y, s, color = C.b) => about(x, y, s, () => {
  for (const k of [-1, 1]) { g.beginPath(); g.moveTo(0, -60); g.quadraticCurveTo(k * 70, -95, k * 145, -65); g.lineTo(k * 145, 75); g.quadraticCurveTo(k * 70, 45, 0, 85); g.closePath(); g.fillStyle = C.paper; g.fill(); g.lineWidth = 8; g.strokeStyle = color; g.stroke();
    for (let i = 0; i < 3; i++) box(k * 78 - 42, -45 + i * 34, 84, 9, 4, C.grey); }
});
const waves = (x, y) => { for (let i = 0; i < 3; i++) { const p = (now * 0.9 + i / 3) % 1; g.globalAlpha = 1 - p; g.beginPath(); g.arc(x, y, 30 + p * 110, -0.7, 0.7); g.lineWidth = 11; g.strokeStyle = C.a; g.stroke(); } g.globalAlpha = 1; };
const listener = (x, y, s) => { student(x, y, s, C.a, { smile: 1 }); phones(x, y, s); };
const reader = (x, y, s) => { student(x, y, s, C.b, { look: 1, hair: "#C0762B" }); book(x, y + 190 * s, 0.85 * s); };

function scene() {
  if (during("hook", "a")) { bubble(["“I can’t learn", "from books. I learn", "by listening.”"], 505, 530, 84); listener(330, 980, 1.35); waves(470, 980); book(740, 1060, 0.9, C.grey); wrong(740, 1060, 60); }
  if (during("a", "b")) {
    text("How do you learn best?", 505, 420, 74);
    about(285, 760, pop("a:asked"), () => { box(-190, -210, 380, 440, 44, C.paper, 9); listener(0, -20, 1.05); }); if (during("a:ear")) text("by ear", 285, 1080, 70, C.a);
    about(725, 760, pop("a:asked+0.3"), () => { box(-190, -210, 380, 440, 44, C.paper, 9); reader(0, -60, 1); }); if (during("a:reading")) text("by reading", 725, 1080, 70, C.b);
    source("Rogowsky, Calhoun & Tallal, 2015", 1190);
  }
  if (during("b", "ask")) {
    text("Same chapters", 505, 420, 100);
    about(505, 580, 1, () => { box(-210, -90, 420, 180, 20, "#8E44AD", 9); text("one book", 0, 25, 74, C.paper); });
    if (during("b:half")) { listener(270, 860, 1.1); waves(380, 860); text("half listened", 285, 1130, 58, C.a); }
    if (during("b:half#2")) { reader(735, 810, 0.95); text("half read", 735, 1130, 58, C.b); }
    tag("b:test", "then, a test", 505, 1216, 50, C.ink);
  }
  if (during("ask", "ear")) {
    listener(505, 560, 1.7); waves(690, 560);
    text("Better by listening?", 505, 960, 82);
    countdown("ask.end", 3, 505, 1130);
  }
  if (during("ear", "same")) {
    text("Points out of 48", 505, 370, 68);
    const row = (y, who, color, marks) => { box(80, y, 850, 350, 36, C.paper, 8); text(who, 505, y + 66, 54, color);
      marks.forEach(([l, v, ref, tone], i) => { const k = go(ref, 0.8); if (!during(ref)) return; const yy = y + 95 + i * 122; box(270, yy, 510 * (v / 48) * 1 * k, 100, 16, tone, 6); text(l, 250, yy + 66, 44, C.ink, "right", 700); text(Math.round(v * k), 290 + 510 * (v / 48) * k, yy + 78, 80, tone, "left"); }); };
    row(420, "Listeners", C.a, [["heard", 29.82, "ear:thirty", C.a], ["read", 31.4, "ear:thirty#2", C.b]]);
    if (during("eye")) row(800, "Readers", C.b, [["read", 34.2, "eye:thirty", C.b], ["heard", 34.6, "eye:thirty#2", C.a]]);
    source("Rogowsky and colleagues, 2015. 61 adults.", 1215);
  }
  if (during("same", "verdict")) {
    text("Matching your style?", 505, 430, 84);
    listener(270, 800, 1.2); reader(740, 740, 1.2); text("=", 505, 850, 200);
    tag("same:nothing", "No real difference", 505, 1160, 78, C.ink, -0.02);
  }
  if (during("verdict", "you")) verdict("DIDN’T WORK", [["verdict:favourite", "Favourite way", "isn’t the same as best way.", C.a], ["verdict:both", "Use both", "Read it. Hear it.", C.b]]);
  if (during("you")) yourTurn(["Listeners who listened:", "did it help them?"], "yes / no", "No", C.a, "30 points, against 31.", 230);
}
