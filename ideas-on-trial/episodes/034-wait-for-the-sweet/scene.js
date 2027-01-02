// Sperber, Vandell, Duncan and Watts (2024): 702 children tested at 54 months, up to 7 minutes; 56% waited it all; followed to age 26.
// Link with years of education: beta .17, falls to .04 (not significant) with family background counted.
C.bg = "#F5C0E8";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C";
const sweet = (x, y, s) => about(x, y, s, () => { box(-52, -38, 104, 84, 22, C.paper, 8); g.beginPath(); g.ellipse(0, -38, 52, 20, 0, 0, 7); g.fillStyle = "#FFF4F8"; g.fill(); g.lineWidth = 8; g.strokeStyle = C.ink; g.stroke(); });
const plate = (x, y, s, n) => about(x, y, s, () => { g.beginPath(); g.ellipse(0, 52, 165, 40, 0, 0, 7); g.fillStyle = "#BFE6FF"; g.fill(); g.lineWidth = 8; g.strokeStyle = C.ink; g.stroke(); if (n === 1) sweet(0, 0, 1); else { sweet(-58, 0, 1); sweet(58, 6, 1); } });
const clock = (x, y, s, k) => about(x, y, s, () => { dot(0, 0, 120, C.paper, 12); g.beginPath(); g.moveTo(0, 0); g.arc(0, 0, 98, -Math.PI / 2, -Math.PI / 2 + 6.283 * (7 / 60) * k); g.closePath(); g.fillStyle = O; g.fill(); for (let i = 0; i < 12; i++) dot(98 * Math.cos(i * 0.5236), 98 * Math.sin(i * 0.5236), 6, C.ink); dot(0, 0, 11, C.ink); });
const chain = (x, y, s) => about(x, y, s, () => { for (const k of [-1, 0, 1]) { g.beginPath(); g.ellipse(k * 62, 0, 48, 28, 0, 0, 7); g.lineWidth = 16; g.strokeStyle = C.ink; g.stroke(); g.lineWidth = 7; g.strokeStyle = G; g.stroke(); } });

function scene() {
  if (during("hook", "a")) { const l = Math.sin(now * 1.5); student(505, 600, 1.9, O, { look: 0.9, smile: 0.3 + l * 0.3, hair: "#8A4B1F" }); box(90, 960, 830, 40, 12, "#B8733A", 9); plate(280, 895, 1, 1); if (during("hook:two-0.2")) plate(730, 895, pop("hook:two-0.2"), 2); text("now", 280, 1095, 84, C.a); if (during("hook:two-0.2")) text("later", 730, 1095, 84, G); }
  if (during("a", "b")) { text("702 children", 505, 420, 124, P); text("aged 4½", 505, 520, 84); student(290, 740, 1.4, O, { look: 0.8, hair: "#8A4B1F" }); clock(730, 760, 1.25, go("a:seven#2-0.3", 1.2)); text("up to 7 minutes", 505, 1110, 92, O); source("Sperber and others, 2024", 1220); }
  if (during("b", "ask")) { text("56% waited", 505, 420, 116, G); for (let i = 0; i < 9; i++) student(140 + i * 91, 550, 0.46, i < 5 ? G : C.grey, { hair: i % 2 ? "#8A4B1F" : C.ink }); if (during("b:followed-0.2")) { box(150, 960, 710, 18, 9, C.ink); const k = go("b:followed", 1.8); dot(150 + 710 * k, 969, 30, P, 8); student(210, 790, 0.8, O, { hair: "#8A4B1F" }); if (k > 0.95) student(790, 775, 0.9, O, { hair: "#8A4B1F" }); text("4½", 170, 1075, 92); text("26 years", 780, 1075, 92, P); } source("Sperber and others, 2024", 1200); }
  if (during("ask", "res")) { text("Better at 26?", 505, 430, 124); plate(290, 680, 1.15, 1); plate(720, 680, 1.15, 2); text("ate it", 290, 860, 80, C.a); text("waited", 720, 860, 80, G); countdown("ask.end", 3, 505, 1090, 100); }
  if (during("res", "why")) {
    about(265, 560, 1, () => { box(-175, -120, 350, 240, 36, C.paper, 9); text("waited", 0, 28, 82, G); }); about(745, 560, 1, () => { box(-175, -120, 350, 240, 36, C.paper, 9); text("more", 0, -8, 78, P); text("school", 0, 75, 78, P); });
    const gone = during("but:gone-0.4"); if (!gone) chain(505, 560, 0.62 * pop("res:little-0.4")); else wrong(505, 560, 48);
    if (during("but")) [["but:home-0.3", "their home", O], ["but:family-0.2", "their family", C.b], ["but:early-0.3", "early skills", P]].forEach(([ref, w, color], i) => about(505, 790 + i * 145, pop(ref), () => { box(-330, -62, 660, 124, 28, color, 8); text(w, 0, 28, 84, C.paper); })); else text("a little", 505, 880, 120);
    source("Sperber and others, 2024", 1225);
  }
  if (during("why", "verdict")) { [["why:money-0.3", "Money"], ["why:trouble-0.3", "Trouble"], ["why:mood-0.3", "Mood"]].forEach(([ref, w], i) => about(505, 490 + i * 250, pop(ref), () => { box(-425, -105, 850, 210, 36, C.paper, 9); text(w, -370, 36, 110, [G, C.a, P][i], "left"); if (during("why:didn't")) text("no clear link", 390, 26, 56, C.ink, "right", 700); })); source("At age 26. Sperber and others, 2024", 1190); }
  if (during("verdict", "you")) verdict("NOT REALLY", [["verdict:one-0.2", "One sweet", "can’t tell the future.", C.a], ["verdict:let-0.2", "Home and family", "were part of the story.", G]]);
  if (during("you")) yourTurn(["How long did the", "children have to wait?"], "? ?", "7 min", O, "How long would you last?", 190);
}
