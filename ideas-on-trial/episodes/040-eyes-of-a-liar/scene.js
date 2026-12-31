// Wiseman and others (2012). Study 1: 32 right-handed people filmed once lying, once telling the truth; short looks up to the right: 0.047 a second when lying, 0.044 when truthful.
// Study 2: 50 people judged the films; those taught the eye trick did no better. Study 3: 52 filmed public appeals, 26 of them lies: no difference.
C.bg = "#BFE3C0";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C";
// A big face whose eyes can look anywhere; right is the person's own right.
const face = (x, y, s, dx, dy, mouth = 1) => about(x, y, s, () => {
  dot(0, 0, 250, "#FFE3C4", 12); g.beginPath(); g.arc(0, -10, 256, Math.PI * 1.05, Math.PI * 1.95); g.quadraticCurveTo(0, -190, -245, -60); g.fillStyle = C.ink; g.fill();
  for (const k of [-1, 1]) { g.beginPath(); g.ellipse(k * 95, 10, 72, 58, 0, 0, 7); g.fillStyle = C.paper; g.fill(); g.lineWidth = 9; g.strokeStyle = C.ink; g.stroke(); dot(k * 95 + dx * 34, 10 + dy * 24, 27, C.b, 7); }
  g.beginPath(); g.moveTo(-60, 135); g.quadraticCurveTo(0, 135 + 45 * mouth, 60, 135); g.lineWidth = 13; g.lineCap = "round"; g.strokeStyle = C.ink; g.stroke();
});
const phone = (x, y, s, turn = 0) => about(x, y, s, () => { box(-60, -110, 120, 220, 24, "#33334D", 8); box(-46, -88, 92, 160, 8, "#8FCBFF"); }, turn);
const film = (x, y, w, h, draw) => { box(x - w / 2, y - h / 2, w, h, 20, C.ink); box(x - w / 2 + 20, y - h / 2 + 44, w - 40, h - 88, 10, "#E8EEFF"); for (let i = 0; i < Math.floor(w / 50); i++) for (const k of [-1, 1]) box(x - w / 2 + 20 + i * 50, y + k * (h / 2 - 22) - 10, 26, 20, 5, C.paper); draw(); };

function scene() {
  if (during("hook", "a")) { const k = go("hook:up-0.2", 0.5); face(505, 720, 1.35, -k, -k, 0.3); if (during("hook:lying-0.3")) tag("hook:lying-0.3", "LIAR?", 505, 1160, 110, C.a, -0.04); }
  if (during("a", "b")) { text("32 people, 2 films", 505, 420, 96, P); film(280, 740, 400, 460, () => student(280, 700, 1.15, O, { smile: 1 })); film(730, 740, 400, 460, () => { student(730, 700, 1.15, O, { smile: 0.2 }); if (during("a:phone-0.2")) phone(840, 830, 0.5 * pop("a:phone-0.2"), 0.2); }); text("truth", 280, 1060, 84, G); text("lie", 730, 1060, 84, C.a); source("Wiseman and others, 2012", 1220); }
  if (during("b", "ask")) { const u = (now - at("b")) % 1.6 < 0.7 ? 1 : 0; film(505, 720, 760, 660, () => face(505, 710, 0.85, -u, -u, 0.6)); tag("b:sound-0.2", "sound off", 505, 1125, 80, C.ink); source("Wiseman and others, 2012", 1248); }
  if (during("ask", "res")) { face(280, 600, 0.72, -1, -1, 0.5); face(730, 600, 0.72, 0, 0, 0.8); text("lie", 280, 890, 90, C.a); text("truth", 730, 890, 90, G); countdown("ask.end", 3, 505, 1080, 110); }
  if (during("res", "but")) {
    text("Quick looks up right", 505, 420, 84); text("in a minute", 505, 500, 70, C.ink, "center", 700);
    [["res:three-0.6", "lie", C.a, 690], ["res:three#2-0.6", "truth", G, 980]].forEach(([ref, w, c, y]) => about(505, y, pop(ref), () => { box(-425, -125, 850, 250, 40, C.paper, 9); text(w, -375, 32, 96, c, "left"); for (let i = 0; i < 3; i++) { const X = 20 + i * 150; g.beginPath(); g.ellipse(X, 0, 64, 50, 0, 0, 7); g.fillStyle = "#E8EEFF"; g.fill(); g.lineWidth = 8; g.strokeStyle = C.ink; g.stroke(); dot(X - 24, -16, 22, c, 6); } }));
    source("Wiseman and others, 2012", 1205);
  }
  if (during("but", "why")) { text("50 judges", 505, 430, 130, P); [["but+0.2", "Knew the eye trick", O, 620], ["but:learned", "Did not know it", C.b, 830]].forEach(([ref, w, c, y]) => about(505, y, pop(ref), () => { box(-425, -85, 850, 170, 36, C.paper, 9); student(-330, -25, 0.55, c); text(w, -220, 25, 70, c, "left"); })); tag("but:help-0.3", "no difference", 505, 1050, 104, C.a, -0.03); source("Wiseman and others, 2012", 1205); }
  if (during("why", "verdict")) { box(150, 420, 710, 520, 30, C.ink); box(180, 450, 650, 460, 14, "#8FCBFF"); student(505, 650, 1.4, G, { smile: -0.4 }); box(180, 830, 650, 80, 0, C.a); text("NEWS", 300, 890, 62, C.paper); text("52 real appeals", 505, 1060, 104, P); if (during("why:nothing-0.2")) tag("why:nothing-0.2", "again, nothing", 505, 1170, 74, C.a); }
  if (during("verdict", "you")) verdict("DON’T BET ON IT", [["verdict:eyes-0.3", "The eyes", "Don’t give it away.", C.a], ["verdict:story-0.4", "The story", "That you can check.", G]]);
  if (during("you")) yourTurn(["Did the eye trick help", "people spot lies?"], "? ?", "No", C.a, "So look where you like.");
}
