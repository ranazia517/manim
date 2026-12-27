// The numbers are from Lally, van Jaarsveld, Potts and Wardle (2010): 66 days on average, 18 to 254.
C.bg = "#CDBDFF";
const GOOD = "#138A5B";
// A calendar page that fills one day at a time.
function days(x, y, cols, size, from, to, color) {
  for (let i = from; i < Math.ceil(to); i++) {
    const cx = x + (i % cols) * size, cy = y + Math.floor(i / cols) * size;
    box(cx + 5, cy + 5, size - 10, size - 10, size * 0.18, i < 21 ? C.a : color, 5);
    right(cx + size / 2, cy + size / 2, size * 0.2, C.paper);
  }
}
const glass = (x, y, s, fill) => about(x, y, s, () => {
  g.beginPath(); g.moveTo(-70, -110); g.lineTo(-52, 110); g.lineTo(52, 110); g.lineTo(70, -110); g.closePath(); g.fillStyle = C.paper; g.fill();
  g.save(); g.clip(); g.fillStyle = "#4FB3FF"; g.fillRect(-80, 110 - 185 * fill + 5 * Math.sin(now * 5), 160, 300); g.restore(); g.lineWidth = 9; g.strokeStyle = C.ink; g.stroke();
});
function scene() {
  if (during("hook", "a")) {
    bubble(["“It takes 21 days", "to make a habit.”"], 505, 480, 88, 1);
    box(150, 720, 710, 330, 30, C.paper, 8); days(173, 742, 7, 95, 0, 21 * go("hook", 2.6), C.a);
    student(790, 1120, 0.8, C.b, { smile: 1.3 });
  }
  if (during("a", "b")) {
    text("1960", 505, 430, 150, C.a); 
    if (!during("a:not")) { student(290, 840, 1.35, "#EAF3FF", { hair: "#8A8AA0" }); text("a surgeon", 290, 1185, 60);
      about(725, 800, pop("a:patients"), () => { box(-150, -210, 300, 400, 150, "#EAF3FF", 14); student(0, 0, 1, C.b, { hair: "#5B3A29", smile: 0.4 }); }); if (during("a:patients")) text("a new face", 725, 1185, 60); }
    else { about(505, 760, 1, () => { box(-190, -260, 380, 520, 190, "#EAF3FF", 18); student(0, 0, 1.25, C.b, { hair: "#5B3A29", smile: 1.5 }); }, 0.03 * Math.sin(now * 3)); tag("a:mirror", "not a habit!", 505, 1130, 86, C.a, -0.04); }
  }
  if (during("b", "ask")) {
    text("Real habits, in London", 505, 410, 72);
    about(285, 730, pop("b:people"), () => { dot(0, 0, 160, C.paper, 9); dot(0, 0, 105, "#EAF3FF", 5); dot(0, 5, 62, "#FFF9E8", 5); dot(0, 5, 27, "#FFC21A"); }); 
    glass(725, 740, 1.4, go("b:water", 0.9));
    if (during("b:people")) text("after breakfast…", 285, 970, 52); if (during("b:glass")) text("a glass of water", 725, 970, 52);
    tag("b:every", "every day, for 12 weeks", 505, 1130, 66, C.b);
  }
  if (during("ask", "res")) {
    text("When does it feel", 505, 420, 84); text("automatic?", 505, 520, 100, C.b);
    about(285, 820, pop("ask"), () => { box(-190, -200, 380, 400, 44, C.a, 9); text("21", 0, 40, 210, C.paper); text("days", 0, 140, 72, C.paper); }, -0.025);
    about(725, 820, pop("ask:days"), () => { box(-190, -200, 380, 400, 44, C.b, 9); text("more", 0, 50, 130, C.paper); }, 0.025);
    countdown("ask.end", 3, 505, 1140);
  }
  if (during("res", "range")) {
    const n = 66 * go("res:sixty", 1.4);
    box(110, 420, 790, 452, 30, C.paper, 8); days(135, 445, 11, 67, 0, Math.max(21 * go("res", 0.7), n), C.b);
    text(`${Math.round(Math.max(n, 21 * go("res", 0.7)))} days`, 505, 1060, 150, C.b); source("Lally and colleagues, 2010", 1160);
  }
  if (during("range", "miss")) {
    text("From fast to slow", 505, 420, 84); box(80, 500, 850, 520, 40, C.paper, 8);
    const px = (d) => 140 + (d / 254) * 730;
    g.fillStyle = C.ink; g.fillRect(px(0), 780, 730 * go("range", 1.5), 12);
    for (const [d, ref, l, color, dy] of [[18, "range:eighteen", "18", GOOD, -110], [66, "range", "66", C.b, 120], [254, "range:two", "254", C.a, -110]]) about(px(d), 786, pop(ref), () => {
      dot(0, 0, 26, color, 7); text(l, d > 200 ? -50 : 0, dy + 15, 100, color); if (d === 66) text("average", 0, dy + 75, 48, C.ink, "center", 700); });
    source("Days until it felt automatic. 254 is a forecast.", 1100);
  }
  if (during("miss", "verdict")) {
    text("Miss one day?", 505, 420, 110); box(130, 500, 750, 540, 30, C.paper, 8);
    for (let i = 0; i < 28; i++) { const x = 155 + (i % 7) * 100, y = 540 + Math.floor(i / 7) * 118; box(x + 5, y + 5, 90, 90, 18, i === 16 ? C.paper : C.b, 5); if (i !== 16) right(x + 50, y + 50, 20, C.paper); else about(x + 50, y + 50, pop("miss:one"), () => wrong(0, 0, 26)); }
    tag("miss:almost", "Carry on.", 505, 1140, 86, GOOD, -0.03);
  }
  if (during("verdict", "you")) verdict("A MYTH", [["verdict:day", "Day 22 feels hard?", "That’s normal.", C.a], ["verdict:early", "You’re not failing", "You’re early.", C.b]]);
  if (during("you")) yourTurn(["Days to make a habit,", "on average:"], "? ?", "66", C.b, "Miss a day? Carry on.", 230);
}
