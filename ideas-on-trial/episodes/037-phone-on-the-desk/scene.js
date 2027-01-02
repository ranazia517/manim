// Skowronek, Seifert and Lindberg (2023): 42 students aged 20 to 34, test of attention done at home on video call.
// Phone switched off and face down on the desk: 99.7 points; phone outside the room: 109. Accuracy did not differ. A repeat of an earlier study by others (Ruiz Pardo and Minda) found no difference.
C.bg = "#A9D3F0";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C";
const phone = (x, y, s, turn = 0) => about(x, y, s, () => { box(-60, -110, 120, 220, 24, "#33334D", 8); box(-42, -92, 44, 44, 12, C.ink); dot(-30, -80, 7, "#8FCBFF"); dot(-11, -62, 7, "#8FCBFF"); }, turn);
const desk = (x, y, w) => { box(x - w / 2, y, w, 34, 10, "#B8733A", 8); for (const k of [-1, 1]) box(x + k * (w / 2 - 40) - 12, y + 34, 24, 130, 4, C.ink); };
const door = (x, y, s) => about(x, y, s, () => { box(-90, -170, 180, 340, 10, O, 9); box(-60, -140, 120, 120, 8, "#FFB37C", 6); dot(58, 20, 12, C.ink); });
const letters = "dpddpdpddpdpdpddpdpddpdp";

function scene() {
  if (during("hook", "a")) { box(60, 620, 890, 560, 30, "#D9995B", 9); sheet(330, 900, 400, 440, 5 * go("hook", 6), C.b); phone(740, 890, 1.6, 0.12); if (during("hook:off-0.2")) tag("hook:off-0.2", "OFF", 740, 560, 100, C.a, 0.05); if (during("hook:down-0.2")) tag("hook:down-0.2", "face down", 330, 500, 84, P, -0.04); }
  if (during("a", "b")) {
    text("42 students", 505, 430, 130, P); box(80, 500, 850, 560, 36, C.paper, 9);
    [...letters].forEach((c, i) => { const x = 160 + (i % 8) * 98, y = 640 + Math.floor(i / 8) * 165; text(c, x, y, 110); for (let k = 0; k < (i * 7) % 3 + 1; k++) box(x - 22 + k * 20, y - 118, 8, 22, 3, C.ink); if (c === "d" && (i * 7) % 3 === 1 && now > at("a:find") + i * 0.09) { g.beginPath(); g.moveTo(x - 42, y + 20); g.lineTo(x + 42, y - 100); g.lineWidth = 12; g.lineCap = "round"; g.strokeStyle = C.a; g.stroke(); } });
    text("Find each d with two marks", 505, 1135, 60); source("Skowronek and others, 2023", 1225);
  }
  if (during("b", "ask")) {
    student(270, 560, 1.15, C.b, { look: 0.8 }); desk(270, 780, 400); sheet(210, 745, 110, 70, 3, C.grey, 3); phone(380, 725, 0.55, 0.1); text("on the desk", 270, 1030, 66, C.a);
    if (during("b:others-0.3")) { student(700, 560, 1.15, O, { look: 0.8, hair: "#C0762B" }); desk(700, 780, 400); sheet(700, 745, 110, 70, 3, C.grey, 3); text("outside", 700, 1030, 66, G); if (during("b:outside-0.3")) phone(895, 1000, 0.6 * pop("b:outside-0.3"), -0.2); }
    box(500, 420, 10, 660, 5, C.ink); source("Skowronek and others, 2023", 1200);
  }
  if (during("ask", "res")) { phone(270, 660, 1.5, -0.1); door(740, 660, 1.1); text("Same score?", 505, 1000, 130); countdown("ask.end", 3, 505, 1140, 84); }
  if (during("res", "but")) {
    [["res:phone-0.2", "Phone outside", 109, G, 560, "res:hundred"], ["res:phone#2-0.2", "Phone on the desk", 100, C.a, 900, "res:hundred#2"]].forEach(([ref, w, v, color, y, n]) => about(505, y, pop(ref), () => { box(-425, -150, 850, 300, 40, C.paper, 9); text(w, -385, -65, 66, color, "left"); const k = go(n + "-0.3", 0.8); box(-385, 0, 540, 90, 20, "#E9EAF2", 6); box(-385, 0, 540 * (v / 120) * k, 90, 20, color, 6); if (during(n)) text(v, 285, 82, 120, color); }));
    text("points", 505, 1130, 60); source("Skowronek and others, 2023", 1210);
  }
  if (during("but", "why")) { [["but+0.1", "Speed", "slower", C.a, 580], ["but:more-0.3", "Mistakes", "no more than others", G, 880]].forEach(([ref, a, b, color, y]) => about(505, y, pop(ref), () => { box(-425, -125, 850, 250, 40, C.paper, 9); text(a, -380, -15, 96, C.ink, "left"); text(b, -380, 80, 74, color, "left"); })); source("Skowronek and others, 2023", 1130); }
  if (during("why", "verdict")) { for (let i = 0; i < 42; i++) student(135 + (i % 7) * 123, 455 + Math.floor(i / 7) * 90, 0.33, i % 2 ? C.b : O, { hair: i % 3 ? C.ink : "#C0762B" }); if (during("why:others-0.3")) about(505, 1090, pop("why:others-0.3"), () => { box(-400, -85, 800, 170, 36, C.paper, 9); text("Another team:", 0, -12, 60); text("no difference", 0, 58, 74, C.a); }); }
  if (during("verdict", "you")) verdict("IT MIGHT", [["verdict:might-0.2", "The phone is off", "It may still slow you.", C.a], ["verdict:hour-0.4", "Your next hour", "Phone in another room.", G]]);
  if (during("you")) yourTurn(["Were the phones", "on, or off?"], "? ?", "Off", C.a, "And where is yours now?");
}
