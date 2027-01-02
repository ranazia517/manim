// Kaminski, Hynds, Morris and Waller (2017): 24 family dogs, Leipzig. Woman facing or turned away, with or without food, 2 minutes each.
// More facial movement when she faced them. Inner eyebrow raise 0.121 v 0.056. No clear effect of food.
C.bg = "#DDEB9D";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C", F = "#C98A4B", D = "#8A5A33";
const dog = (x, y, s, { brow = 0, tongue = 0, tilt = 0, look = 0 } = {}) => about(x, y, s, () => {
  box(-90, 70, 180, 170, 70, F, 8);
  for (const k of [-1, 1]) { g.save(); g.scale(k, 1); g.beginPath(); g.moveTo(70, -92); g.quadraticCurveTo(170, -70, 142, 62); g.quadraticCurveTo(100, 76, 82, -8); g.closePath(); g.fillStyle = D; g.fill(); g.lineWidth = 8; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke(); g.restore(); }
  dot(0, 0, 112, F, 8);
  if (tongue) { box(-20, 62, 40, 30 + 46 * tongue, 20, "#F2708A", 6); }
  g.beginPath(); g.ellipse(0, 46, 62, 46, 0, 0, 7); g.fillStyle = "#F6E0C2"; g.fill(); g.lineWidth = 6; g.strokeStyle = C.ink; g.stroke();
  g.beginPath(); g.ellipse(0, 24, 25, 17, 0, 0, 7); g.fillStyle = C.ink; g.fill();
  g.beginPath(); g.moveTo(-24, 62); g.quadraticCurveTo(-10, 74, 0, 60); g.quadraticCurveTo(10, 74, 24, 62); g.lineWidth = 6; g.lineCap = "round"; g.stroke();
  for (const k of [-1, 1]) { const r = 17 + 7 * brow; dot(k * 44, -22 - 2 * brow, r, C.ink); dot(k * 44 + 5 + look * 4, -29 - 3 * brow, r * 0.36, C.paper); g.beginPath(); g.moveTo(k * 24, -58 - 26 * brow); g.quadraticCurveTo(k * 46, -62 - 8 * brow, k * 68, -50); g.lineWidth = 12; g.strokeStyle = "#5B3A1E"; g.stroke(); }
}, tilt);
const bone = (x, y, s, t = 0) => about(x, y, s, () => { for (const k of [-1, 1]) for (const j of [-1, 1]) dot(k * 62, j * 20, 27, "#F4E3C3", 7); box(-62, -22, 124, 44, 8, "#F4E3C3"); box(-62, -24, 124, 7, 0, C.ink); box(-62, 17, 124, 7, 0, C.ink); }, t);
const her = (x, y, s, o) => student(x, y, s, P, { hair: "#8A4B1F", ...o });
const turned = (x, y, s) => about(x, y, s, () => { box(-85, 62, 170, 130, 60, P, 7); dot(0, 0, 70, "#8A4B1F", 7); });

function scene() {
  const w = 0.5 + 0.5 * Math.sin(now * 3);
  if (during("hook", "a")) { dog(505, 755, 1.85, { brow: w, tilt: 0.06 * Math.sin(now * 2) }); if (during("hook:biscuit-0.4")) bone(780, 480, 1.3, 0.3); if (during("hook:talking-0.3") && !during("hook:biscuit-0.4")) bubble(["Hello, you!"], 640, 430, 80, -1); }
  if (during("a", "b")) { const away = during("a:turned-0.4"); dog(270, 690, 1.15, { brow: away ? 0 : 0.8, look: 1 }); (away ? turned : her)(740, 650, 1.4); text(away ? "turned away" : "facing the dog", 505, 1100, 100, away ? C.a : G); text("24 family dogs", 505, 440, 96, O); source("Kaminski and others, 2017", 1210); }
  if (during("b", "ask")) { const no = during("b:sometimes#2-0.2"), film = during("b:camera-0.3"); dog(300, 740, 1.3, { brow: w, look: 1 }); if (!film) { her(745, 600, 1.3); if (!no) bone(745, 955, 1.1, -0.2); text(no ? "no food" : "food", 745, 1110, 90, no ? C.a : G); } else about(740, 720, pop("b:camera-0.3"), () => { box(-120, -90, 240, 180, 24, C.ink); dot(-70, 0, 54, "#5AC8FA", 10); dot(80, -55, 16, Math.sin(now * 8) > 0 ? C.a : "#5a1a20"); for (const k of [-1, 0, 1]) box(k * 70 - 9, 90, 18, 200, 8, C.ink); }); source("Kaminski and others, 2017", 1210); }
  if (during("ask", "res")) { dog(505, 590, 1.35, { brow: 0.2 }); bone(230, 930, 1.3, -0.2); her(780, 900, 1); text("the food?", 225, 1085, 68, O); text("her face?", 785, 1160, 68, P); countdown("ask.end", 3, 505, 1120, 76); }
  if (during("res", "but")) { dog(260, 690, 1.15, { brow: w, tongue: w, look: 1 }); her(740, 560, 0.95); box(560, 800, 360, 0, 0, C.ink); text("the dog's face", 505, 440, 88); text("moved more", 285, 1070, 78, G); if (during("res:faced-0.3")) tag("res:faced-0.3", "when she looked", 690, 870, 58, P, -0.03); source("Kaminski and others, 2017", 1200); }
  if (during("but", "why")) { const k = during("but:pulled-0.2") ? w : 0; dog(505, 630, 1.5, { brow: k }); if (during("but:twice-0.3")) tag("but:twice-0.3", "about 2 x as often", 505, 1090, 88, C.a, -0.02); if (during("but:eyebrows-0.3")) { for (const q of [-1, 1]) { g.beginPath(); g.moveTo(505 + q * 250, 560); g.lineTo(505 + q * 250, 430); g.lineWidth = 18; g.lineCap = "round"; g.strokeStyle = C.a; g.stroke(); g.beginPath(); g.moveTo(505 + q * 250 - 34, 462); g.lineTo(505 + q * 250, 424); g.lineTo(505 + q * 250 + 34, 462); g.stroke(); } } source("Kaminski and others, 2017", 1228); }
  if (during("why", "verdict")) { dog(260, 660, 1.1, { brow: 0.3 }); bone(260, 995, 1); dog(750, 660, 1.1, { brow: 0.3 }); text("food", 260, 1130, 84, O); text("no food", 750, 1130, 84, C.b); if (during("why:no-0.2")) tag("why:no-0.2", "no clear difference", 505, 430, 84, C.ink, -0.02); source("Kaminski and others, 2017", 1210); }
  if (during("verdict", "you")) verdict("PARTLY FOR YOU", [["verdict:look-0.3", "You look", "The face gets busy.", G], ["verdict:plans-0.4", "A plan?", "That we can't say.", O]].sort((a, b) => at(a[0]) - at(b[0])));
  if (during("you")) yourTurn(["Which part of the face moved", "about twice as often?"], "? ?", "Eyebrows", C.a, "You never had a chance.", 150);
}
