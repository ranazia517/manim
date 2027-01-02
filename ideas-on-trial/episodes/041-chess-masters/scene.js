// Chase and Simon (1973): three players looked at a board for 5 seconds. Middle-game positions with 24 to 26 pieces: master about 16 right, class A player 8, beginner 4.
// With pieces at random all three did worse than the beginner's 4. De Groot's masters (1965) placed 23 or 24 of 25.
C.bg = "#E6C79C";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C";
const POS = [["r", 0, 0], ["b", 2, 0], ["q", 3, 0], ["r", 5, 0], ["k", 6, 0], ["p", 0, 1], ["p", 1, 1], ["b", 4, 1], ["p", 5, 1], ["p", 6, 1], ["p", 7, 1], ["n", 2, 2], ["n", 5, 2], ["p", 3, 3], ["P", 3, 4], ["N", 2, 5], ["B", 3, 5], ["N", 5, 5], ["P", 0, 6], ["P", 1, 6], ["P", 5, 6], ["P", 6, 6], ["P", 7, 6], ["R", 0, 7], ["R", 5, 7], ["K", 6, 7]];
const MIX = POS.map((_, i) => { const k = (i * 27 + 11) % 64; return [k % 8, Math.floor(k / 8)]; });
const board = (x, y, s, mix = 0, show = 26, ring = 0) => about(x, y, s, () => {
  box(-344, -344, 688, 688, 14, C.ink); for (let i = 0; i < 64; i++) { g.fillStyle = (i + Math.floor(i / 8)) % 2 ? "#A8703F" : "#FFF3DC"; g.fillRect(-328 + (i % 8) * 82, -328 + Math.floor(i / 8) * 82, 82, 82); }
  if (ring) [[2.9, -0.05, 4.2, 2.1, C.a], [-0.05, 5.95, 2.1, 2.1, C.b], [4.95, 4.95, 3.1, 3.1, G]].forEach(([a, b, w, h, c]) => { g.globalAlpha = 0.45 * ring; box(-328 + a * 82, -328 + b * 82, w * 82, h * 82, 30, c); g.globalAlpha = 1; });
  POS.slice(0, show).forEach(([p, a, b], i) => { const X = -287 + (a + (MIX[i][0] - a) * mix) * 82, Y = -287 + (b + (MIX[i][1] - b) * mix) * 82, w = p !== p.toLowerCase(); piece(X, Y, p.toLowerCase(), w ? C.paper : "#2A2A44"); });
});
// Chess pieces drawn from simple shapes, 82 px squares.
const piece = (x, y, p, fill) => about(x, y, 1, () => {
  g.lineWidth = 5; g.lineJoin = "round"; g.strokeStyle = C.ink; g.fillStyle = fill; const draw = (f) => { g.beginPath(); f(); g.closePath(); g.fill(); g.stroke(); }, poly = (a) => draw(() => a.forEach(([u, v], i) => g[i ? "lineTo" : "moveTo"](u, v)));
  poly([[-25, 32], [25, 32], [20, 20], [-20, 20]]);
  if (p === "p") { poly([[-14, 20], [14, 20], [7, -4], [-7, -4]]); draw(() => g.arc(0, -12, 13, 0, 7)); }
  if (p === "r") poly([[-16, 20], [16, 20], [14, -10], [20, -10], [20, -30], [8, -30], [8, -22], [-8, -22], [-8, -30], [-20, -30], [-20, -10], [-14, -10]]);
  if (p === "n") poly([[-16, 20], [16, 20], [16, -10], [4, -32], [-2, -24], [-24, -6], [-18, 4], [-2, -2]]);
  if (p === "b") { poly([[-13, 20], [13, 20], [8, 0], [-8, 0]]); draw(() => g.ellipse(0, -13, 13, 18, 0, 0, 7)); }
  if (p === "q") poly([[-17, 20], [17, 20], [26, -24], [11, -8], [0, -32], [-11, -8], [-26, -24]]);
  if (p === "k") { poly([[-17, 20], [17, 20], [22, -10], [-22, -10]]); box(-4, -36, 8, 26, 2, C.ink); box(-12, -30, 24, 8, 2, C.ink); }
});

function scene() {
  if (during("hook", "a")) { const gone = during("hook:could"); board(505, 720, 1.12, 0, gone ? 0 : 26); const n = 5 - Math.floor(now - at("hook:five")); if (!gone && during("hook:five")) { dot(870, 370, 74, C.paper, 9); text(Math.max(1, n), 870, 402, 90, C.a); } if (gone) text("?", 505, 850, 360, C.a); }
  if (during("a", "b")) { [["a:master-0.2", "master", G, 215, "#8A8AA0"], ["a:good-0.2", "good player", C.b, 505, C.ink], ["a:beginner-0.2", "beginner", O, 795, "#C0762B"]].forEach(([ref, w, c, x, hair]) => about(x, 640, pop(ref), () => { student(0, 0, 1.25, c, { hair }); text(w, 0, 310, 50, c); })); text("5 seconds", 505, 440, 120); text("about 25 pieces", 505, 1100, 88, P); source("Chase & Simon, 1973", 1210); }
  if (during("b", "ask")) { text("A real game", 505, 415, 100); board(505, 675, 0.62); [["b:four-0.4", 4, "beginner", O], ["b:good-0.2", 8, "good", C.b], ["b:master-0.2", 16, "master", G]].forEach(([ref, v, w, c], i) => about(215 + i * 290, 1010, pop(ref), () => { box(-125, -90, 250, 190, 30, C.paper, 8); text(v, 0, 20, 110, c); text(w, 0, 78, 48, c); })); source("Chase & Simon, 1973", 1200); }
  if (during("ask", "res")) { text("At random", 505, 420, 120, C.a); board(505, 760, 0.86, go("ask:random-0.6", 1)); countdown("ask.end", 3, 505, 1150, 84); }
  if (during("res", "why")) { board(505, 580, 0.7, 1); tag("res:nobody-0.1", "nobody", 505, 940, 120, C.a, -0.03); if (during("res:three-0.3")) text("All three: fewer than 4", 505, 1110, 78); source("Chase & Simon, 1973", 1210); }
  if (during("why", "but")) { board(505, 720, 1.05, 0, 26, go("why:groups-0.4", 0.6)); if (during("why:groups-0.2")) text("Groups", 505, 1190, 110, G); }
  if (during("but", "verdict")) { [["but+0.1", "Only 3 players", "A very small study.", O, 600], ["but:fits-0.2", "Earlier study", "Masters: 23 or 24 of 25.", G, 900]].forEach(([ref, a, b, c, y]) => about(505, y, pop(ref), () => { box(-425, -130, 850, 260, 40, C.paper, 9); text(a, -380, -15, 90, c, "left"); text(b, -380, 75, 62, C.ink, "left", 700); })); source("Chase & Simon, 1973", 1130); }
  if (during("verdict", "you")) verdict("NOT A SUPER MEMORY", [["verdict:patterns-0.4", "They know patterns", "From thousands of games.", G], ["verdict:groups-0.4", "Learn in groups", "Not one by one.", C.b]]);
  if (during("you")) yourTurn(["Real game, one look:", "the master got how many?"], "? ?", "16", G, "A normal memory, well trained.");
}
