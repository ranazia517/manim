// Przybylski and Weinstein (2019): 1,004 British 14 and 15 year olds and their carers; games coded with the official ratings; plan registered before the data.
// Hours in violent games did not add to the prediction of the carers' reports of aggressive behaviour in the past month.
C.bg = "#C9C4F4";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C";
const pad = (x, y, s, c, turn = 0) => about(x, y, s, () => {
  g.beginPath(); g.moveTo(-130, -80); g.lineTo(130, -80); g.quadraticCurveTo(200, -70, 220, 60); g.quadraticCurveTo(225, 135, 165, 120); g.quadraticCurveTo(120, 60, 80, 50); g.lineTo(-80, 50); g.quadraticCurveTo(-120, 60, -165, 120); g.quadraticCurveTo(-225, 135, -220, 60); g.quadraticCurveTo(-200, -70, -130, -80); g.closePath(); g.fillStyle = c; g.fill(); g.lineWidth = 11; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke();
  box(-150, -28, 84, 26, 6, C.ink); box(-121, -57, 26, 84, 6, C.ink); for (const [a, b, f] of [[108, -48, "#FFC21A"], [108, 14, G], [77, -17, C.b], [139, -17, C.a]]) dot(a, b, 15, f, 5); 
}, turn);
const label = (x, y, s, n, c) => about(x, y, s, () => { box(-75, -90, 150, 180, 16, c, 9); text(n, 0, 28, 100, C.paper); });

function scene() {
  if (during("hook", "a")) { box(150, 360, 710, 470, 30, C.ink); box(180, 390, 650, 410, 14, "#26305E"); for (let i = 0; i < 5; i++) { const a = i * 1.26 + now; dot(505 + 190 * Math.cos(a), 590 + 120 * Math.sin(a * 1.3), 26, [C.a, O, "#FFC21A"][i % 3], 6); } tag("hook:violent-0.2", "POW!", 505, 590, 120, C.a, 0.08 * Math.sin(now * 9)); pad(505, 1030, 1.15, C.paper, 0.05 * Math.sin(now * 7)); }
  if (during("a", "b")) { text("1,004 teenagers", 505, 430, 120, P); student(270, 700, 1.4, C.b, { look: 0.6 }); pad(270, 990, 0.7, C.paper); ["Game 1", "Game 2", "Game 3"].forEach((w, i) => { const ref = "a:games+" + (i * 0.35).toFixed(2); about(715, 580 + i * 190, pop(ref), () => { box(-200, -72, 400, 144, 28, C.paper, 8); text(w, 0, 26, 80, [O, G, P][i]); }); }); source("Przybylski & Weinstein, 2019", 1225); }
  if (during("b", "ask")) { [["3", G], ["7", G], ["12", "#D98200"], ["16", O], ["18", C.a]].forEach(([n, c], i) => label(145 + i * 180, 510, pop("b+" + (i * 0.1).toFixed(2)), n, c)); if (during("b:parent-0.3")) { student(290, 850, 1.45, O, { smile: 0.2, hair: "#8A8AA0" }); sheet(700, 890, 290, 330, 4 * go("b:parent", 2.2), C.a); text("parent", 290, 1190, 60); } source("Przybylski & Weinstein, 2019", 1245); }
  if (during("ask", "res")) { pad(250, 620, 0.72, C.paper); text("more hours", 250, 910, 72); about(505, 600, 1, () => text("=", 0, 60, 140)); student(745, 560, 1.4, C.a, { smile: -1.3 }); text("more trouble?", 725, 910, 64, C.a); countdown("ask.end", 3, 505, 1080, 110); }
  if (during("res", "but")) {
    text("No link", 505, 430, 150, G); box(140, 500, 760, 580, 24, C.paper, 9);
    const n = Math.floor(90 * go("res", 1.6)); for (let i = 0; i < n; i++) { const h = (k) => { const v = Math.sin(i * k + k) * 43758.5; return v - Math.floor(v); }, a = h(12.9898), b = h(78.233); dot(195 + a * 650, 1035 - b * b * 470, 12, [C.b, O, P][i % 3], 4); }
    text("hours in violent games", 520, 1145, 58); g.save(); g.translate(112, 790); g.rotate(-Math.PI / 2); text("aggression", 0, 0, 58); g.restore(); source("The idea, not the real dots", 1220);
  }
  if (during("but", "why")) { sheet(505, 650, 460, 480, 5, C.ink); tag("but:wrote-0.3", "OUR TEST", 505, 470, 80, P, -0.03); if (during("but:before-0.2")) about(700, 860, pop("but:before-0.2"), () => { dot(0, 0, 95, C.a, 9); text("1st", 0, 28, 84, C.paper); }, 0.15); text("Written before", 505, 1050, 84); text("they saw the answers", 505, 1135, 72); source("Przybylski & Weinstein, 2019", 1225); }
  if (during("why", "verdict")) { [["why+0.2", "1 month, 1 study", "Not the last word.", O], ["why:others-0.2", "Other studies", "Some found small links.", C.b], ["why:labels-0.4", "Age labels", "Still there for a reason.", C.a]].forEach(([ref, a, b, c], i) => about(505, 500 + i * 275, pop(ref), () => { box(-425, -118, 850, 236, 40, C.paper, 9); text(a, -380, -10, 86, c, "left"); text(b, -380, 74, 62, C.ink, "left", 700); })); }
  if (during("verdict", "you")) verdict("NO LINK FOUND", [["verdict:count-0.3", "Don’t just count hours", "Ask what they play.", O], ["verdict:round-0.3", "Play a round together", "And see for yourself.", G]]);
  if (during("you")) yourTurn(["Who described how", "the teenagers behaved?"], "? ?", "A parent", O, "So, who wins when you play?", 140);
}
