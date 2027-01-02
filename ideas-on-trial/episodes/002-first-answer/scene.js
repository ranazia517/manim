// The numbers are from Kruger, Wirtz and Miller (2005), study 1: 1,561 students, 3,291 changes.
C.bg = "#7FDDB8";
const OK = "#138A5B";

// An answer sheet; `move` rubs out B on the third row and marks C.
function exam(x, y, s, move = 0) {
  about(x, y, s, () => {
    box(-250, -330, 500, 660, 18, C.paper, 8);
    for (let r = 0; r < 5; r++) {
      const cy = -235 + r * 118;
      text(r + 1, -195, cy + 18, 50);
      for (let c = 0; c < 4; c++) {
        const cx = -110 + c * 92, on = r === 2 ? (c === 1 ? 1 - clamp(move * 2) : c === 2 ? clamp(move * 2 - 1) : 0) : c === [0, 3, 1, 1, 2][r] ? 1 : 0;
        dot(cx, cy, 34, C.paper, 6);
        if (on) { g.globalAlpha = on; dot(cx, cy, 25, C.ink); g.globalAlpha = 1; } else text("ABCD"[c], cx, cy + 13, 36, C.grey);
      }
    }
    if (move > 0 && move < 0.5) about(-18 + 26 * Math.sin(now * 22), 30, 1, () => { box(-55, -34, 110, 68, 14, "#FF8FA8", 7); box(-55, -34, 40, 68, 14, C.b, 7); }, -0.4);
  });
}
const change = (x, y, a, b, color) => { box(x - 190, y - 170, 380, 340, 44, color, 9); a(x - 95, y - 20, 48, C.paper); b(x + 95, y - 20, 48, C.paper); text("→", x, y + 5, 74, C.paper); };

function scene() {
  if (during("hook", "a")) {
    bubble(["“Never change", "your first", "answer.”"], 505, 570, 100, 1);
    student(700, 960, 1.35, C.b, { look: 0.3, smile: -0.5, hair: "#5B3A29" });
    exam(290, 1040, 0.52);
  }
  if (during("a", "b")) {
    const n = go("a", 2.6);
    for (let i = 0; i < 14 * n; i++) about(505 + 22 * Math.sin(i * 5), 1110 - i * 27, 1, () => box(-300, -26, 600, 52, 8, C.paper, 6), 0.05 * Math.sin(i * 9));
    text(Math.round(1561 * n).toLocaleString("en"), 505, 480, 190, C.b); text("students’ exams", 505, 580, 72);
  }
  if (during("b", "ask")) {
    exam(505, 860, 1, clamp((now - at("b:rubbed") + 0.3) / 1.6));
    if (during("b:found")) text(Math.round(3291 * go("b:found", 1)).toLocaleString("en"), 505, 420, 120, C.a); text("changed answers", 505, 490, 54);
  }
  if (during("ask", "bad")) {
    text("When they changed it…", 505, 440, 76);
    about(285, 760, pop("ask"), () => { change(0, 0, right, wrong, C.a); text("right to wrong", 0, 125, 50, C.paper); }, -0.025);
    about(725, 760, pop("ask+0.3"), () => { change(0, 0, wrong, right, OK); text("wrong to right", 0, 125, 50, C.paper); }, 0.025);
    countdown("ask.end", 3, 505, 1130);
  }
  if (during("bad", "why")) {
    text("Out of every 100 changes", 505, 370, 60);
    const bad = 25 * go("bad", 1.2), good = 51 * go("good", 1.6);
    for (let i = 0; i < 100; i++) {
      const x = 160 + (i % 10) * 77, y = 445 + Math.floor(i / 10) * 60, green = i < 51 && i < good, red = i >= 75 && 100 - i <= bad;
      box(x - 30, y - 24, 60, 48, 10, green ? OK : red ? C.a : C.paper, 5);
      if (green) right(x, y, 13, C.paper); if (red) wrong(x, y, 13, C.paper);
    }
    tag("good", "51 wrong to right", 505, 1080, 54, OK); tag("bad", "25 right to wrong", 505, 1172, 44, C.a);
    source("Kruger, Wirtz & Miller, 2005", 1246);
  }
  if (during("why", "verdict")) {
    const hurt = during("why:hurts");
    text("What you remember", 505, 420, 80);
    student(505, 960, 1.7, C.b, { smile: hurt ? -1.6 : 0.2, hair: "#5B3A29" });
    about(250, 660, pop("why:throwing"), () => { box(-150, -110, 300, 220, 40, C.a, 9); wrong(0, 0, 55, C.paper); }, -0.06 + (hurt ? 0.03 * Math.sin(now * 30) : 0));
    const fade = 1 - 0.75 * go("why:forget", 0.8);
    g.globalAlpha = fade;
    for (let i = 0; i < 2; i++) about(700 + i * 130, 610 + i * 100, pop("why:throwing+0.3"), () => { box(-90, -70, 180, 140, 30, OK, 7); right(0, 0, 34, C.paper); }, 0.06);
    g.globalAlpha = 1;
  }
  if (during("verdict", "you")) verdict("BAD ADVICE", [["verdict:got", "Real reason?", "Change it.", OK], ["verdict:change#2", "51 beat 25", "The eraser wins, two to one.", C.b]]);
  if (during("you")) yourTurn(["Out of 100 changes,", "wrong to right:"], "? ?", "51", OK, "Trust the eraser.", 230);
}
