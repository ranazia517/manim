// Horstmann and Loth (2019): 24 people, a ruler between them and the picture, five zooms, three positions, two ruler distances.
// Line of gaze 15.4 degrees to the viewer's right, 27.9 cm at 66 cm. It shifted with the picture. The effect itself exists for other pictures.
C.bg = "#D9C08A";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C";
const lady = (x, y, s, e = 0, frame = true) => about(x, y, s, () => {
  if (frame) { box(-150, -190, 300, 380, 12, "#B8862B", 9); box(-122, -162, 244, 324, 6, "#7C9A6B", 6); }
  g.save(); g.beginPath(); g.rect(-119, -159, 238, 318); g.clip();
  g.fillStyle = "#3B2A20"; g.beginPath(); g.ellipse(0, -18, 84, 108, 0, 0, 7); g.fill(); g.fillRect(-84, -18, 168, 110);
  g.beginPath(); g.roundRect(-112, 78, 224, 130, 70); g.fillStyle = "#4A3B2A"; g.fill();
  g.beginPath(); g.ellipse(0, 82, 46, 38, 0, 0, 7); g.fillStyle = "#F1CFA0"; g.fill();
  g.beginPath(); g.ellipse(0, -14, 56, 74, 0, 0, 7); g.fill();
  for (const k of [-1, 1]) { g.beginPath(); g.ellipse(k * 24, -24, 16, 9, 0, 0, 7); g.fillStyle = C.paper; g.fill(); dot(k * 24 + e * 8, -24, 7.5, C.ink); }
  g.lineWidth = 4; g.lineCap = "round"; g.strokeStyle = "#8A5A33"; g.beginPath(); g.moveTo(-2, -14); g.lineTo(-7, 8); g.lineTo(4, 10); g.stroke();
  g.strokeStyle = "#9B4A3C"; g.lineWidth = 5; g.beginPath(); g.moveTo(-17, 27); g.quadraticCurveTo(0, 35, 18, 25); g.stroke(); g.restore();
});
const ray = (x1, y1, x2, y2, k, c) => { if (k <= 0) return; g.beginPath(); g.moveTo(x1, y1); g.lineTo(x1 + (x2 - x1) * k, y1 + (y2 - y1) * k); g.lineWidth = 13; g.lineCap = "round"; g.setLineDash([26, 26]); g.strokeStyle = c; g.stroke(); g.setLineDash([]); };
const ruler = (x, y, w) => { box(x, y, w, 62, 8, "#FFE08A", 7); for (let i = 1; i < 20; i++) box(x + i * (w / 20) - 2, y + 3, 4, i % 5 ? 20 : 36, 0, C.ink); };
// Seen from above: the picture at the top, the ruler, the viewer's head below.
const above = (px, gx, k, label) => { box(px - 130, 400, 260, 42, 6, "#B8862B", 8); ruler(130, 690, 750); dot(505, 1000, 62, "#FFE3C4", 8); g.beginPath(); g.arc(505, 1008, 64, 0.1, 3.04); g.fillStyle = C.ink; g.fill(); ray(px, 450, gx, 1000, k, C.a); text(label, 505, 1130, 64); };

function scene() {
  if (during("hook", "a")) { const e = Math.sin(now * 1.6); lady(505, 680, 1.75, e); student(505 + e * 300, 1110, 0.62, C.b, { hair: "#8A4B1F" }); }
  if (during("a", "b")) { box(150, 385, 710, 460, 24, C.ink); box(172, 407, 666, 416, 10, "#7C9A6B"); lady(505, 610, 1.15, 0.9); if (during("a:ruler-0.3")) about(505, 930, pop("a:ruler-0.3"), () => ruler(-400, -31, 800)); if (during("a:two#2-0.2")) text("2 metres", 505, 1060, 84, C.a); text("24 people", 505, 1155, 84, P); source("Horstmann & Loth, 2019", 1225); }
  if (during("b", "ask")) { const k = now < at("b:bigger-0.2") ? 0 : 1 + Math.floor((now - at("b:bigger-0.2")) / 0.55) % 4, s = [1.2, 1.6, 0.8, 1.2, 1.2][k], x = [505, 505, 505, 345, 665][k]; lady(x, 640, s, 0.9); ruler(105, 985, 800); dot(620 + [0, 0, 0, -130, 130][k], 1016, 24, C.a, 7); text("Which number?", 505, 1160, 90, C.b); source("Horstmann & Loth, 2019", 1225); }
  if (during("ask", "res")) { lady(505, 610, 1.35, 0.9); text("at you?", 255, 975, 88, G); text("past you?", 745, 975, 88, C.a); countdown("ask.end", 3, 505, 1115, 84); }
  if (during("res", "but")) { above(505, 760, go("res", 1.2), "you, from above"); if (during("res:fifteen-0.3")) tag("res:fifteen-0.3", "15°", 330, 560, 100, C.a, -0.05); if (during("res:nearly-0.3")) tag("res:nearly-0.3", "28 cm", 790, 905, 76, C.ink, 0.04); source("Horstmann & Loth, 2019", 1215); }
  if (during("but", "why")) { const d = 110 * Math.sin(clamp((now - at("but:moved-0.3")) / 3.4) * 6.28); above(505 + d, 760 + d, 1, "the line moves with her"); source("Horstmann & Loth, 2019", 1215); }
  if (during("why", "verdict")) { const e = Math.sin(now * 1.3); box(280, 400, 450, 500, 20, C.paper, 9); box(310, 430, 390, 400, 8, "#BFE3FF", 6); g.save(); g.beginPath(); g.rect(313, 433, 384, 394); g.clip(); student(505, 640, 1.35, O, { hair: "#C0762B" }); g.restore(); text("looks into the camera", 505, 975, 66, O); student(505 + e * 280, 1095, 0.5, C.b); if (during("why:real-0.3")) right(790, 480, 46, G); }
  if (during("verdict", "you")) verdict("WRONG LADY", [["verdict:screen-0.3", "On a screen", "Not in the museum.", O], ["verdict:past-0.3", "15 degrees off", "She looks past your ear.", C.a]]);
  if (during("you")) yourTurn(["Which way was she looking,", "to your left or your right?"], "? ?", "Right", C.a, "Don't take it personally.");
}
