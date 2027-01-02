// Boothby, Cooney, Sandstrom and Clark (2018), study 1: 36 people talked in pairs for five minutes; 34 analysed.
// On a 7-point scale they liked their partner 5.82 and thought the partner liked them 5.17. Gap 1.14 for the shyest third, 0.25 for the least shy.
C.bg = "#FFB3B0";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C", W = "#C0762B";
const heart = (x, y, s, fill, part = 1) => about(x, y, s, () => {
  const path = () => { g.beginPath(); g.moveTo(0, 45); g.bezierCurveTo(-95, -15, -50, -80, 0, -35); g.bezierCurveTo(50, -80, 95, -15, 0, 45); g.closePath(); };
  path(); g.fillStyle = C.paper; g.fill(); g.save(); path(); g.clip(); g.fillStyle = fill; g.fillRect(-70, -80, 140 * part, 140); g.restore(); path(); g.lineWidth = 8; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke();
});
const hearts = (y, v, color) => { for (let i = 0; i < 7; i++) heart(150 + i * 118, y, 1, color, clamp(v - i)); };
const table = (y) => { box(150, y, 710, 40, 12, "#B8733A", 8); for (const x of [210, 770]) box(x, y + 40, 30, 110, 4, C.ink); };

function scene() {
  if (during("hook", "a")) {
    box(60, 330, 890, 860, 50, "#26305E", 9); dot(790, 460, 62, "#FFE9A8"); for (let i = 0; i < 14; i++) dot(120 + (i * 173) % 780, 370 + (i * 97) % 260, 5, C.paper);
    const step = Math.abs(Math.sin(now * 4)) * 14; student(420, 900 - step, 1.55, O, { look: 0.8, smile: -0.8 }); box(60, 1140, 890, 60, 0, "#3E4C8A");
    if (during("hook:they-0.3")) about(500, 600, pop("hook:they-0.3"), () => { box(-300, -90, 600, 175, 70, C.paper, 8); text("They didn’t like me…", 0, 20, 56); dot(-60, 115, 20, C.paper, 7); dot(-80, 165, 12, C.paper, 6); });
  }
  if (during("a", "b")) { text("5 minutes", 505, 430, 140, P); student(290, 700, 1.6, O, { smile: 1.2 }); student(720, 700, 1.6, C.b, { smile: 1.2, hair: W }); table(990); source("Boothby and others, 2018", 1235); }
  if (during("b", "ask")) {
    text("36 people", 505, 420, 120, P); box(500, 480, 10, 700, 5, C.ink); student(280, 620, 1.2, O); student(730, 620, 1.2, C.b, { hair: W });
    [["b:how-0.2", "I like them", 900], ["b:how#2-0.2", "They like me", 1070]].forEach(([ref, t, y], i) => { for (const x of [280, 730]) about(x, y, pop(ref), () => { box(-195, -70, 390, 140, 30, C.paper, 8); text(t, 0, -5, 58, i ? C.a : G); text("1 to 7?", 0, 50, 44, C.ink, "center", 700); }); });
    source("Boothby and others, 2018", 1230);
  }
  if (during("ask", "res")) { text("They like me:", 505, 420, 110); tag("ask:high-0.2", "TOO HIGH", 505, 570, 90, C.b); tag("ask:low-0.2", "TOO LOW", 505, 750, 90, C.a); tag("ask:right-0.2", "JUST RIGHT", 505, 930, 90, G); countdown("ask.end", 3, 505, 1130); }
  if (during("res", "but")) {
    text("The guess", 505, 440, 90, C.a); hearts(560, 5.2 * go("res:five-0.4", 0.8), C.a); if (during("res:five")) text("5.2", 505, 730, 110, C.a);
    if (during("res:real-0.3")) { text("The real answer", 505, 880, 90, G); hearts(1000, 5.8 * go("res:real", 1.2), G); if (during("res:five#2-0.2")) text("5.8", 505, 1165, 110, G); }
    source("Boothby and others, 2018", 1235);
  }
  if (during("but", "why")) {
    text("The mistake", 505, 430, 120);
    [["but+0.2", 0.25, "least shy", G], ["but:shyer", 0.55, "in between", O], ["but:bigger", 1.14, "most shy", C.a]].forEach(([ref, v, w, color], i) => { const x = 220 + i * 285, h = v * 340 * go(ref, 0.6); box(x - 95, 1060 - h, 190, h, [18, 18, 0, 0], color, 8); student(x, 1060 - h - 140, 0.7, color, { smile: 1 - i, look: i * 0.4 }); text(w, x, 1130, 52, color); });
    box(90, 1056, 830, 12, 6, C.ink); source("Boothby and others, 2018", 1220);
  }
  if (during("why", "verdict")) { box(230, 380, 550, 400, 30, C.ink); box(255, 405, 500, 350, 16, "#CFE3FF"); student(390, 560, 0.95, O, { smile: 1.4 }); student(630, 560, 0.95, C.b, { smile: 1.4, hair: W }); student(505, 960, 1.4, P, { smile: 0.8, hair: "#7A1F3D" }); if (during("why:see-0.2")) about(780, 890, pop("why:see-0.2"), () => { heart(0, 0, 1.6, C.a); }); }
  if (during("verdict", "you")) verdict("THEY PROBABLY DID", [["verdict:probably-0.2", "“They didn’t like me”", "Add half a point.", C.a], ["verdict:send-0.2", "Say hello again", "Send the first message.", G]]);
  if (during("you")) yourTurn(["Who got it wrong", "the most?"], "? ?", "Shy people", P, "If that’s you: +0.5", 140);
}
