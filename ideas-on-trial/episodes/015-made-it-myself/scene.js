// The numbers are from Norton, Mochon and Ariely (2012), experiments 1B and 3: average offers of $0.23 (makers), $0.05 (others),
// $0.27 (experts' origami); a finished box $1.46 against $0.59 for an unfinished one.
C.bg = "#A9E5BB";
const G = "#138A5B", P = "#4FBF6B", D = "#2E8F4A";
const poly = (pts, fill) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.fillStyle = fill; g.fill(); g.lineWidth = 7; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke(); };
// A folded paper frog seen from above. "messy" bends its corners, so an amateur's frog looks different from an expert's.
const frog = (x, y, s, messy = 1, hop = 0) => about(x, y - Math.abs(Math.sin(hop)) * 40 * s, s, () => {
  const m = (a) => a * messy;
  poly([[-60, 40], [-150 + m(14), 120], [-118, 150 - m(22)], [-20, 90]], D); poly([[60, 40], [150, 120 + m(16)], [112 + m(12), 150], [20, 90]], D);
  poly([[-55, -20], [-138, -62 + m(20)], [-120, -92], [-30, -60]], D); poly([[55, -20], [138 - m(18), -62], [120, -92 - m(14)], [30, -60]], D);
  poly([[0, -150], [82 - m(10), -46 + m(8)], [70, 100], [-70 + m(8), 100 - m(12)], [-82, -46]], P); poly([[0, -150], [0, 100 - m(6)], [70, 100], [82 - m(10), -46 + m(8)]], "#7ED957");
  for (const k of [-1, 1]) { dot(k * 32, -72 + (k > 0 ? m(10) : 0), 15, C.paper, 5); dot(k * 32, -72 + (k > 0 ? m(10) : 0), 6, C.ink); }
  if (messy) { g.beginPath(); g.moveTo(-50, 30); g.lineTo(-14, 52); g.lineTo(-40, 74); g.lineWidth = 5; g.stroke(); }
});
const bird = (x, y, s) => about(x, y, s, () => { poly([[-20, 40], [-150, -70], [-40, -40]], "#9DB8FF"); poly([[20, 40], [130, -110], [50, -20]], C.b); poly([[-60, 60], [60, 60], [20, -30], [-20, -30]], "#5F86F5"); poly([[-50, 50], [-130, 20], [-168, 44], [-120, 48], [-60, 80]], C.b); });
const coin = (x, y, r) => { dot(x, y, r, "#FFCB2E", 7); text("¢", x, y + r * 0.42, r * 1.2); };
const kit = (x, y, s, done) => about(x, y, s, () => { box(-130, -70, 260, 180, 12, "#D9A066", 9); if (done) { box(-150, -110, 300, 56, 12, "#C0762B", 9); } else { about(40, -140, 1, () => box(-150, -28, 300, 56, 12, "#C0762B", 9), 0.35); } box(-45, 10, 90, 26, 10, C.ink); });
const offer = (y, ref, s, n, color, draw) => { if (!during(ref)) return; const k = go(ref, 0.8); draw(175, y); text(s, 300, y - 32, 56, C.ink, "left"); box(300, y - 5, 610, 84, 20, C.paper, 7); box(300, y - 5, 610 * (n / 40) * k, 84, 20, color, 7); text(Math.round(n * k) + "¢", 895, y + 58, 74, color, "right"); };

function scene() {
  if (during("hook", "a")) {
    if (during("hook:the")) { text("“Mine!”", 505, 430, 130, C.a); student(505, 700, 1.75, C.a, { smile: 1.5 }); frog(505, 1060, 1.05, 1, now * 4); }
    else { text("How much?", 505, 430, 140); frog(505, 790, 1.75, 1, now * 3.2); coin(200, 1120, 58); coin(505, 1150, 58); coin(810, 1120, 58); }
  }
  if (during("a", "b")) {
    if (!during("a:then")) { const k = clamp((now - at("a")) / (at("a:then") - at("a"))); text("Fold it", 505, 420, 120); if (k < 0.3) poly([[245, 500], [765, 500], [765, 1020], [245, 1020]], P); else if (k < 0.6) { poly([[245, 1020], [765, 1020], [505, 500]], P); poly([[505, 500], [505, 1020], [765, 1020]], "#7ED957"); } else { frog(300, 760, 1.35); bird(740, 780, 1.25); } }
    else { text("Then make an offer", 505, 420, 88); student(280, 760, 1.6, C.a, { smile: 1.3, look: 1 }); frog(725, 720, 1.2); about(725, 1000, pop("a:money"), () => { box(-150, -60, 300, 120, 24, C.paper, 8); text("? ¢", 0, 32, 92, C.a); }); }
    source("Norton, Mochon & Ariely, 2012", 1220);
  }
  if (during("b", "ask")) {
    text("Same frog, other people", 505, 410, 74); frog(270, 600, 0.95); student(690, 565, 1.05, C.b, { look: -1, smile: 0.1, hair: "#C0762B" });
    if (during("b:perfect-0.3")) { text("Perfect frog", 505, 850, 74); frog(270, 1050, 0.95, 0); student(690, 1010, 1.05, G, { look: -1, smile: 0.8, hair: "#6B4226" }); }
  }
  if (during("ask", "res")) { text("Others", 270, 430, 74); text("Makers", 740, 430, 74); student(270, 640, 1.3, C.b, { hair: "#C0762B", smile: 0.1 }); student(740, 640, 1.3, C.a, { smile: 1.4 }); frog(270, 920, 0.65); frog(740, 920, 0.65); countdown("ask.end", 3, 505, 1130); }
  if (during("res", "but")) {
    text("Average offer", 505, 410, 96);
    offer(580, "res", "Other people", 5, C.b, (x, y) => student(x, y - 10, 0.78, C.b, { hair: "#C0762B", smile: 0.1 }));
    offer(810, "res:makers", "The makers", 23, C.a, (x, y) => student(x, y - 10, 0.78, C.a, { smile: 1.5 }));
    offer(1040, "exp:perfect", "Experts’ frogs", 27, G, (x, y) => frog(x, y + 15, 0.6, 0)); source("Norton, Mochon & Ariely, 2012", 1220);
  }
  if (during("but", "verdict")) {
    text("One catch", 505, 410, 110);
    kit(275, 720, 1.1, true); text("finished", 275, 930, 72, G); if (during("but:those")) { kit(735, 720, 1.1, false); text("not finished", 735, 930, 72, C.a); }
    if (during("but:less-0.2")) { text("$1.46", 275, 1080, 130, G); text("$0.59", 735, 1080, 130, C.a); } source("Norton, Mochon & Ariely, 2012", 1200);
  }
  if (during("verdict", "you")) verdict("TRUE", [["verdict:love", "You made it", "So it feels worth more.", C.a], ["verdict:if", "But finish it", "Or the effect goes away.", G]]);
  if (during("you")) yourTurn(["Others offered 5¢.", "What did the makers offer?"], "? ?", "23¢", C.a, "Ask someone who didn’t make it.", 230);
}
