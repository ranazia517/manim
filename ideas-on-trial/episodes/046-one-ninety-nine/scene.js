// Fenneman and others (2022): 266 people, 4,788 choices to buy a lottery-like ticket with play money at 1.99, 2.00, 2.01 to 2.06 and so on.
// Bought: 47.1% just under the round price, 45.9% at the round price, 45.3% just above; the difference could be chance.
C.bg = "#9EE6C1";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C";
const price = (x, y, s, t, c, turn = 0) => about(x, y, s, () => { g.beginPath(); g.moveTo(-230, 0); g.lineTo(-150, -110); g.lineTo(230, -110); g.lineTo(230, 110); g.lineTo(-150, 110); g.closePath(); g.fillStyle = c; g.fill(); g.lineWidth = 11; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke(); dot(-155, 0, 18, C.paper, 7); text(t, 45, 45, 130, C.paper); }, turn);
const ticket = (x, y, s, t, c) => about(x, y, s, () => { box(-190, -85, 380, 170, 20, c, 9); for (const k of [-1, 1]) dot(k * 190, 0, 26, C.bg, 8); text(t, 0, 32, 92, C.paper); });

function scene() {
  if (during("hook", "a")) { price(505, 560, 1.35, "1.99", C.a, 0.05 * Math.sin(now * 3)); if (during("hook:two-0.2")) price(505, 920, 1.35 * pop("hook:two-0.2"), "2.00", C.b, -0.05 * Math.sin(now * 3)); }
  if (during("a", "b")) { text("266 people", 505, 430, 130, P); student(270, 710, 1.5, O); for (let i = 0; i < 6; i++) dot(150 + (i % 3) * 110, 1040 + Math.floor(i / 3) * 70, 34, "#FFC21A", 7); ["ticket", "ticket", "ticket"].forEach((w, i) => { const ref = "a:tickets+" + (i * 0.2).toFixed(2); if (during(ref)) ticket(715, 590 + i * 210, pop(ref), w, [G, P, C.b][i]); }); source("Fenneman and others, 2022", 1220); }
  if (during("b", "ask")) { text("Same kind of ticket", 505, 430, 92); [["b+0.4", "1.99", C.a], ["b:price-0.3", "2.00", C.b], ["b:changed-0.1", "2.03", P]].forEach(([ref, t, c], i) => about(505, 590 + i * 230, pop(ref), () => ticket(0, 0, 1.15, t, c))); source("Fenneman and others, 2022", 1220); }
  if (during("ask", "res")) { price(505, 600, 1.4, "1.99", C.a); text("More people buy?", 505, 930, 104); countdown("ask.end", 3, 505, 1090, 104); }
  if (during("res", "but")) { text("How often they bought", 505, 420, 80); [["res:forty-0.4", 47, "1.99", C.a], ["res:six-0.4", 46, "2.00", C.b], ["res:five-0.4", 45, "2.01+", P]].forEach(([ref, v, w, c], i) => { const x = 215 + i * 290, h = v * 9.6 * go(ref, 0.6); box(x - 105, 1050 - h, 210, h + 4, [20, 20, 0, 0], c, 9); text(w, x, 1135, 80, c); if (during(ref)) text(v + "%", x, 1020 - h, 104, c); }); box(90, 1046, 830, 12, 6, C.ink); source("Fenneman and others, 2022", 1225); }
  if (during("but", "why")) { box(150, 620, 710, 540, 10, "#FFF6DC", 10); for (let i = 0; i < 6; i++) box(120 + i * 129, 500, 128, 140, [0, 0, 60, 60], i % 2 ? C.paper : C.a, 9); price(505, 830, 1.15, "2.99", C.a, 0.05); text("SHOP", 505, 460, 90); tag("but:more-0.2", "sold more", 505, 1070, 92, G, -0.03); source("Some older studies", 1230); }
  if (during("why", "verdict")) { [["why+0.2", "We know the trick?", C.b], ["why:works-0.3", "Only side by side?", O]].forEach(([ref, w, c], i) => about(505, 590 + i * 330, pop(ref), () => { box(-425, -130, 850, 260, 44, C.paper, 9); text(w, 0, 32, 80, c); })); source("Ideas, not tested here", 1120); }
  if (during("verdict", "you")) verdict("NOT THIS TIME", [["verdict:trick-0.2", "The .99 trick", "Weaker than people say?", C.a], ["verdict:round-0.2", "Round it up", "1.99 is just 2.", G]]);
  if (during("you")) yourTurn(["How many bought", "at one ninety-nine?"], "? ?", "47%", C.a, "At two: 46%");
}
