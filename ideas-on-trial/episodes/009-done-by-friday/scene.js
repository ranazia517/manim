// The numbers are from Buehler, Griffin and Ross (1994), study 1: 33.9 guessed, 48.6 at worst, 55.5 real days.
C.bg = "#FFD66B";
const G = "#138A5B", px = (d) => 130 + d * 13.2;
// The track the days run along, with a runner at day `d`.
function track(y, d) {
  box(px(0) - 20, y, 790, 34, 17, C.paper, 7); if (d > 0) box(px(0) - 20, y, d * 13.2 + 20, 34, 17, C.ink);
  about(px(d), y - 110 - 12 * Math.abs(Math.sin(now * 9)) * (d > 0 && d < 55.4 ? 1 : 0), 1, () => { student(0, 0, 0.7, C.b, { smile: d > 48.6 ? -1.5 : d > 33.9 ? -0.4 : 1.2 }); });
}
const flag = (d, y, ref, label, color, h) => about(px(d), y, pop(ref), () => { box(-5, -h, 10, h, 0, C.ink); g.beginPath(); g.moveTo(5, -h); g.lineTo(-150, -h); g.lineTo(-120, -h + 45); g.lineTo(-150, -h + 90); g.lineTo(5, -h + 90); g.closePath(); g.fillStyle = color; g.fill(); g.lineWidth = 7; g.strokeStyle = C.ink; g.stroke(); text(label, -55, -h + 68, 62, C.paper); });

function scene() {
  if (during("hook", "a")) {
    bubble(["“I’ll be done", "by Friday.”"], 505, 500, 120);
    student(300, 960, 1.4, C.b, { smile: 1.4 });
    const day = Math.floor(clamp((now - 0.6) / 3.2) * 4.99);
    about(715, 960, 1, () => { box(-160, -170, 320, 340, 26, C.paper, 9); box(-160, -170, 320, 96, [26, 26, 0, 0], C.a, 9); text(["Fri", "Sat", "Sun", "Mon", "Tue"][day], 0, 75, 130, day ? C.a : G); }, 0.04);
  }
  if (during("a", "ask")) {
    text(during("b") ? "If everything goes wrong?" : "When will you finish?", 505, 410, during("b") ? 64 : 72);
    about(505, 620, 1, () => sheet(0, 0, 300, 330, 5 * go("a", 3), C.b, 6), -0.04); student(200, 680, 0.95, C.b, { look: 0.6 }); student(810, 680, 0.95, C.a, { look: 0.6, hair: "#C0762B" });
    flag(33.9, 1130, "a:thirty", "34", G, 170); flag(48.6, 1130, "b:forty", "49", C.a, 240);
    box(px(0) - 20, 1130, 790, 34, 17, C.paper, 7); source("Buehler, Griffin & Ross, 1994. 33 students.", 1225);
  }
  if (during("ask", "res")) {
    text("The real number", 505, 430, 100); text("of days?", 505, 540, 100);
    flag(33.9, 940, "ask", "34", G, 220); flag(48.6, 940, "ask", "49", C.a, 300); track(940, 0);
    countdown("ask.end", 3, 505, 1110);
  }
  if (during("res", "few")) {
    const d = 55.5 * clamp((now - at("res")) / 2.2);
    text(d < 55.5 ? Math.floor(d) : "55.5", 505, 570, 250, d > 48.6 ? C.a : d > 33.9 ? "#D35400" : G); text("days", 505, 660, 70);
    flag(33.9, 1060, "res-0.5", "34", G, 290); flag(48.6, 1060, "res-0.5", "49", C.a, 370); track(1060, d);
    source("Average. Buehler, Griffin & Ross, 1994.", 1190);
  }
  if (during("few", "why")) {
    text("Done by their own date", 505, 430, 78);
    for (let i = 0; i < 10; i++) student(165 + (i % 5) * 170, 620 + Math.floor(i / 5) * 270, 0.78, i < 3 ? G : C.grey, { hair: [C.ink, "#C0762B", "#5B3A29"][i % 3], smile: i < 3 ? 1.5 : during("few:three") ? -1.4 : 0 });
    tag("few:one", "3 in 10", 505, 1175, 90, G);
  }
  if (during("why", "verdict")) {
    student(505, 1020, 1.5, C.b, { smile: during("why:forget") ? -0.8 : 1.4 });
    about(285, 590, pop("why:picture"), () => { box(-190, -190, 380, 380, 60, C.paper, 8); g.beginPath(); g.moveTo(-130, 60); g.lineTo(130, -110); g.lineWidth = 18; g.strokeStyle = G; g.lineCap = "round"; g.stroke(); right(90, 50, 34); text("the plan", 0, 160, 50, C.ink); });
    about(725, 590, pop("why:forget"), () => { box(-190, -190, 380, 380, 60, C.paper, 8); g.beginPath(); g.moveTo(-130, 50); for (let i = 1; i <= 26; i++) g.lineTo(-130 + i * 10, 40 - i * 5 + 45 * Math.sin(i * 0.9)); g.lineWidth = 18; g.strokeStyle = C.a; g.lineJoin = "round"; g.stroke(); text("last time", 0, 160, 50, C.ink); });
  }
  if (during("verdict", "you")) verdict("NOT LIKELY", [["verdict:how", "Don’t ask", "“How long should it take?”", C.a], ["verdict:how#2", "Ask", "“How long last time?”", G]]);
  if (during("you")) yourTurn(["They guessed 34 days.", "It really took:"], "? ?", "55.5", C.a, "So, when will you really be done?", 230);
}
