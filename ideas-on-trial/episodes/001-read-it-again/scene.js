// The numbers are from Roediger and Karpicke (2006), experiment 2, figure 2.
const SCORE = { a: [83, 40], b: [71, 61] };

const group = (x, name, color, look, smile) => {
  [[-125, 25, 0.82, "#5B3A29"], [125, 25, 0.82, "#C0762B"], [0, 60, 1, C.ink]].forEach(([dx, dy, s, hair], i) =>
    student(x + dx, 860 + dy + 5 * Math.sin(now * 2.2 + i * 2 + x), s, color, { look, smile, hair }));
  box(x - 120, 1110, 240, 76, 38, color, 7); text(name, x, 1165, 50, C.paper);
};

function bars() {
  const later = go("week:flips", 1.1), base = 1130;
  box(80, 330, 850, 880, 40, C.paper, 8);
  text("How much they remembered", 505, 412, 52);
  text("Roediger & Karpicke, 2006. 180 students.", 505, 1258, 36, C.ink, "center", 700);
  const label = (s, o) => { g.globalAlpha = o; box(300, 440, 410, 78, 39, C.ink); text(s, 505, 496, 48, C.bg); g.globalAlpha = 1; };
  const swap = go("week:one", 0.4);
  label("5 minutes later", 1 - swap); label("1 week later", swap);
  g.fillStyle = C.ink; g.fillRect(150, base, 710, 8);
  for (const [k, x, color, name, from] of [["a", 240, C.a, "A: read again", "five:eighty"], ["b", 560, C.b, "B: recalled", "five:seventy"]]) {
    const [p, q] = SCORE[k], v = p * go(from, 0.7) + (q - p) * later, h = v * 5.6;
    if (later) { g.setLineDash([14, 12]); g.lineWidth = 5; g.strokeStyle = C.grey; g.strokeRect(x, base - p * 5.6, 210, p * 5.6); g.setLineDash([]); }
    if (h > 1) box(x, base - h, 210, h, [16, 16, 0, 0], color);
    if (v > 1) text(`${Math.round(v)}%`, x + 105, h > 110 ? base - h + 84 : base - h - 20, 78, C.paper);
    text(name, x + 105, base + 58, 42, color);
  }
}

function scene() {
  if (during("hook", "a")) {
    about(505, 640, 1, () => {
      box(-390, -270, 780, 430, 44, C.paper, 9);
      g.beginPath(); g.moveTo(-170, 156); g.lineTo(-230, 250); g.lineTo(-60, 156); g.fillStyle = C.paper; g.fill(); g.lineWidth = 9; g.strokeStyle = C.ink;
      g.beginPath(); g.moveTo(-170, 160); g.lineTo(-230, 250); g.lineTo(-60, 160); g.stroke();
      text("“Read it again,", 0, -120, 96); text("and you’ll", 0, -5, 96); text("remember it.”", 0, 110, 96);
    }, 0.012 * Math.sin(now * 2));
    const p = pop("hook:good");
    about(300, 1040, p, () => { box(-180, -75, 360, 150, 40, C.b, 8); text("TRUE", 0, 28, 80, C.paper); }, -0.04);
    about(710, 1040, p, () => { box(-180, -75, 360, 150, 40, C.a, 8); text("FALSE", 0, 28, 80, C.paper); }, 0.04);
  }
  if (during("a", "ask")) {
    const b = during("b"), slide = go("b", 0.5);
    if (slide < 1) { g.save(); g.translate(-1080 * slide, 0);
      const n = Math.max(1, Math.round(14 * clamp((now - at("a:reads")) / (at("a.end") - at("a:reads")))));
      text("Times read", 505, 400, 56); text(n, 505, 640, 250, C.a);
      group(505, "Group A", C.a, 1, 0.5);
      sheet(505, 1010, 250, 150, 5); g.restore(); }
    if (b) { g.save(); g.translate(1080 * (1 - slide), 0);
      const put = go("b:put", 0.6), wrote = 5 * clamp((now - at("b:write")) / (at("b.end") - at("b:write")));
      const n = Math.max(1, Math.round(3 * clamp((now - at("b:reads")) / 0.9)));
      if (put < 1) { g.globalAlpha = 1 - put; text("Times read", 505, 400, 56); text(n === 3 ? "3 to 4" : n, 505, 610, 190, C.b); g.globalAlpha = 1; }
      group(505, "Group B", C.b, 1, 0.8);
      if (put < 1) sheet(505 + 900 * put, 1010, 250, 150, 5);
      if (put > 0) about(505, 520, put, () => { sheet(0, 0, 560, 330, wrote, C.b); }, -0.02);
      g.restore(); }
  }
  if (during("ask", "five")) {
    text("One week later:", 505, 420, 84); text("who remembers more?", 505, 520, 76);
    const p = pop("ask");
    for (const [x, k, color, l] of [[285, "A", C.a, "read again"], [725, "B", C.b, "recalled it"]])
      about(x, 830, p, () => { box(-190, -220, 380, 440, 44, color, 9); text(k, 0, 70, 260, C.paper); text(l, 0, 165, 58, C.paper); }, (x < 505 ? -1 : 1) * 0.025);
    countdown("ask.end", 3, 505, 1190);
  }
  if (during("five", "sure")) bars();
  if (during("sure", "verdict")) {
    text("“I’ll remember this.”", 505, 420, 80);
    group(285, "Group A", C.a, 0, 1.3); group(745, "Group B", C.b, 0, -0.5);
    about(285, 640, pop("sure:group"), () => { box(-170, -80, 340, 160, 40, C.paper, 8); text("Sure!", 0, 32, 96, C.a); }, -0.05);
    about(745, 640, pop("sure:group+0.25"), () => { box(-170, -80, 340, 160, 40, C.paper, 8); text("Hmm…", 0, 32, 96, C.b); }, 0.04);
  }
  if (during("verdict", "you")) {
    about(505, 480, pop("verdict", 0.3), () => { box(-330, -95, 660, 190, 24, C.ink); text("HALF TRUE", 0, 40, 112, C.bg); }, -0.05);
    about(505, 780, pop("verdict:reading"), () => { box(-425, -115, 850, 230, 36, C.paper, 8); text("Read again", -385, -15, 76, C.a, "left"); text("works for tonight", -385, 70, 66, C.ink, "left", 700); });
    about(505, 1060, pop("verdict:recalling"), () => { box(-425, -115, 850, 230, 36, C.paper, 8); text("Recall it", -385, -15, 76, C.b, "left"); text("works for next week", -385, 70, 66, C.ink, "left", 700); });
  }
  if (during("you")) {
    const done = during("end");
    text("Your turn", 505, 400, 110);
    box(80, 470, 850, 560, 44, C.paper, 9);
    text("Group B, one week later:", 505, 570, 62);
    text(done ? "61%" : "? ? %", 505, 850, 230, done ? C.b : C.grey);
    if (done) text("You recalled it. That’s the trick.", 505, 965, 48, C.ink, "center", 700);
    countdown("you.end", 3, 505, 1150);
  }
}
