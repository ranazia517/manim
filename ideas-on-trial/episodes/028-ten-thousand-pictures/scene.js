// Standing (1973): 5 people saw 10,000 pictures, 5 s each, over five days. Two-choice test: about 83% right, about 6,600 kept.
// Other groups with 1,000 items: words 615 kept, normal pictures 770.
C.bg = "#FFDF8A";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C";
// Small pictures; k chooses which one.
const pic = (x, y, s, k, frame = true) => about(x, y, s, () => {
  box(-80, -80, 160, 160, 12, ["#BFE6FF", "#FFD3DF", "#D6F5C4", "#E3D8FF", "#FFE9B8", "#C9F0EA"][k % 6], frame ? 7 : 0);
  if (k % 8 === 0) { g.beginPath(); g.moveTo(-60, 55); g.lineTo(-10, -35); g.lineTo(20, 15); g.lineTo(35, -8); g.lineTo(62, 55); g.fillStyle = "#6B7A99"; g.fill(); dot(42, -45, 16, "#FFC21A"); }
  if (k % 8 === 1) { box(-42, -5, 84, 62, 4, C.paper, 5); g.beginPath(); g.moveTo(-56, 0); g.lineTo(0, -55); g.lineTo(56, 0); g.closePath(); g.fillStyle = C.a; g.fill(); box(-10, 22, 22, 35, 2, C.ink); }
  if (k % 8 === 2) { box(-7, 0, 14, 58, 4, "#8A5A2B"); dot(0, -18, 40, G); }
  if (k % 8 === 3) { g.beginPath(); g.ellipse(-6, 0, 44, 26, 0, 0, 7); g.fillStyle = O; g.fill(); g.beginPath(); g.moveTo(32, 0); g.lineTo(62, -26); g.lineTo(62, 26); g.closePath(); g.fill(); dot(-28, -6, 5, C.ink); }
  if (k % 8 === 4) { box(-38, -30, 62, 72, 10, C.b); g.beginPath(); g.arc(30, 4, 20, -1.4, 1.4); g.lineWidth = 10; g.strokeStyle = C.b; g.stroke(); }
  if (k % 8 === 5) { for (let i = 0; i < 6; i++) dot(26 * Math.cos(i * 1.047), -14 + 26 * Math.sin(i * 1.047), 17, C.a); dot(0, -14, 15, "#FFC21A"); box(-4, 28, 8, 34, 2, G); }
  if (k % 8 === 6) { g.beginPath(); g.moveTo(-52, 22); g.lineTo(52, 22); g.lineTo(32, 52); g.lineTo(-32, 52); g.closePath(); g.fillStyle = "#8A5A2B"; g.fill(); g.beginPath(); g.moveTo(-4, 14); g.lineTo(-4, -56); g.lineTo(44, 14); g.closePath(); g.fillStyle = C.paper; g.fill(); }
  if (k % 8 === 7) { dot(0, 12, 36, "#C0762B"); for (const q of [-1, 1]) { g.beginPath(); g.moveTo(q * 34, 0); g.lineTo(q * 30, -48); g.lineTo(q * 6, -20); g.closePath(); g.fillStyle = "#C0762B"; g.fill(); dot(q * 13, 6, 5, C.ink); } }
});
const wall = (top, rows, speed, s = 1) => { g.save(); g.beginPath(); g.rect(60, top, 900, rows * 178); g.clip(); for (let r = 0; r < rows; r++) for (let i = -1; i < 7; i++) { const off = ((now * speed * (r % 2 ? -1 : 1)) % 178 + 178) % 178; const base = Math.floor((now * speed * (r % 2 ? -1 : 1)) / 178); pic(60 + i * 178 + off + 60, top + 89 + r * 178, s, (((i - base) * 5 + r * 3) % 48 + 48) % 48); } g.restore(); };

function scene() {
  if (during("hook", "a")) { wall(330, 4, 90); tag("hook:twenty-0.2", "20?", 240, 1130, 90, C.b, -0.06); tag("hook:hundred-0.3", "100?", 640, 1140, 120, C.a, 0.05); }
  if (during("a", "b")) { text("10,000", 505, 450, 180, C.b); text("pictures", 505, 572, 96); wall(620, 1, 420); [0, 1, 2, 3, 4].forEach((i) => student(170 + i * 168, 940, 0.85, [C.b, P, G, O, C.a][i], { hair: i % 2 ? "#C0762B" : C.ink })); text("5 students, 5 days", 505, 1180, 84); source("Standing, 1973", 1245); }
  if (during("b", "ask")) { if (!during("b:one-0.2")) box(110, 570, 340, 340, 26, C.paper, 9); if (!during("b:one#2-0.2")) box(560, 570, 340, 340, 26, C.paper, 9); text("Which one is old?", 505, 440, 104); [["b:one-0.2", 280, 3], ["b:one#2-0.2", 730, 6]].forEach(([ref, x, k]) => pic(x, 740, 2.4 * pop(ref), k)); text("?", 505, 1110, 170); source("Standing, 1973", 1230); }
  if (during("ask", "res")) { text("How often right?", 505, 430, 110); dot(505, 720, 190, "#F5A300", 12); dot(505, 720, 150, "#FFC93C", 6); text("50%", 505, 755, 110); text("a coin", 505, 1000, 80); countdown("ask.end", 3, 505, 1150); }
  if (during("res", "but")) { text("83%", 505, 560, 300, G); if (during("res:six-0.4")) { box(150, 660, 710, 330, 28, C.paper, 9); for (let r = 0; r < 2; r++) for (let i = 0; i < 5; i++) pic(505 + (i - 2) * 132, 750 + r * 145, 0.74, i * 3 + r * 5); text("about 6,600 kept", 505, 1105, 96, C.b); } source("Standing, 1973", 1220); }
  if (during("but", "why")) { text("Kept out of 1,000", 505, 420, 92); box(150, 1010, 710, 12, 6, C.ink); [["but:six-0.4", 615, "words", O], ["but:seven-0.4", 770, "pictures", C.b]].forEach(([ref, v, w, color], i) => { const x = 325 + i * 370; text(w, x, 1105, 84, color); if (!during(ref)) return; const h = v * 0.55 * go(ref, 0.7); box(x - 130, 1010 - h, 260, h, [20, 20, 0, 0], color, 9); text(v, x, 1010 - h - 28, 124, color); }); source("Standing, 1973", 1220); }
  if (during("why", "verdict")) { [["why", "Know it again", 1, 520], ["why:not-0.2", "Draw it yourself", 0, 890]].forEach(([ref, w, ok, y]) => about(505, y, pop(ref), () => { box(-425, -150, 850, 300, 40, C.paper, 9); if (ok) pic(-280, 0, 1.35, 7); else { box(-388, -108, 216, 216, 14, C.paper, 7); g.beginPath(); g.arc(-280, 10, 48, 0.4, 5.4); g.lineWidth = 10; g.lineCap = "round"; g.strokeStyle = C.grey; g.stroke(); } text(w, -145, 0, 62, ok ? G : C.a, "left"); text(ok ? "this test" : "not tested", -145, 78, 58, C.ink, "left", 700); })); source("Standing, 1973", 1180); }
  if (during("verdict", "you")) verdict("MORE THAN YOU THINK", [["verdict:learn-0.3", "Something new?", "Look for a picture of it.", C.b], ["verdict:picture-0.2", "Pictures stuck", "better than words did.", G]]);
  if (during("you")) yourTurn(["10,000 pictures.", "How often were they right?"], "? ?", "83%", G, "Will you know this one tomorrow?");
}
