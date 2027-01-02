// Saito, Shinozuka, Ito and Hasegawa (2019). Experiment 1: 16 pet cats heard four everyday words and then their own name in the owner's voice.
// 11 cats reacted less and less to the words; 9 of those 11 reacted more to the name. Experiment 4, a stranger's voice: 13 of 20.
C.bg = "#B9E6DF";
const G = "#0E7A4C", P = "#7A3FF2", O = "#E8590C", FUR = "#F2A65A";
// A sitting cat; ear 0 to 1 turns one ear, head tilts, eyes 0 shut to 1 open.
const cat = (x, y, s, { ear = 0, head = 0, eyes = 1, fur = FUR, tail = 1 } = {}) => about(x, y, s, () => {
  g.lineWidth = 9; g.lineJoin = g.lineCap = "round"; g.strokeStyle = C.ink; const shape = (f, c = fur) => { g.beginPath(); f(); g.closePath(); g.fillStyle = c; g.fill(); g.stroke(); };
  g.beginPath(); g.moveTo(70, 210); g.quadraticCurveTo(210, 210, 175, 90 + 14 * Math.sin(now * 2) * tail); g.lineWidth = 40; g.stroke(); g.lineWidth = 24; g.strokeStyle = fur; g.stroke(); g.lineWidth = 9; g.strokeStyle = C.ink;
  shape(() => { g.moveTo(-105, 230); g.quadraticCurveTo(-110, 20, 0, 20); g.quadraticCurveTo(110, 20, 105, 230); });
  for (const k of [-1, 1]) shape(() => g.ellipse(k * 42, 224, 36, 20, 0, 0, 7), C.paper);
  about(0, -45, 1, () => {
    for (const k of [-1, 1]) about(k * 62, -62, 1, () => shape(() => { g.moveTo(-38, 26); g.lineTo(k * 14, -66); g.lineTo(38, 26); }), k > 0 ? ear * 0.75 : 0);
    shape(() => g.ellipse(0, 0, 112, 90, 0, 0, 7));
    for (const k of [-1, 1]) { if (eyes > 0.5) { dot(k * 44, -6, 19, "#D9F27A", 6); g.beginPath(); g.ellipse(k * 44, -6, 5, 14, 0, 0, 7); g.fillStyle = C.ink; g.fill(); } else { g.beginPath(); g.moveTo(k * 44 - 20, -4); g.quadraticCurveTo(k * 44, 10, k * 44 + 20, -4); g.lineWidth = 7; g.stroke(); } for (const j of [-1, 1]) { g.beginPath(); g.moveTo(k * 68, 30 + j * 6); g.lineTo(k * 140, 26 + j * 18); g.lineWidth = 5; g.stroke(); } }
    g.beginPath(); g.moveTo(-10, 22); g.lineTo(10, 22); g.lineTo(0, 34); g.closePath(); g.fillStyle = C.a; g.fill(); g.beginPath(); g.moveTo(-20, 48); g.quadraticCurveTo(-8, 56, 0, 36); g.quadraticCurveTo(8, 56, 20, 48); g.lineWidth = 6; g.stroke();
  }, head);
});
const speaker = (x, y, s, on) => about(x, y, s, () => { box(-80, -110, 160, 220, 22, "#33334D", 9); dot(0, 35, 48, C.grey, 8); dot(0, 35, 16, C.ink); dot(0, -60, 24, C.grey, 7); if (on) for (let i = 0; i < 3; i++) { g.globalAlpha = 1 - ((now * 1.5 + i / 3) % 1); g.beginPath(); g.arc(80, 0, 40 + 90 * ((now * 1.5 + i / 3) % 1), -0.7, 0.7); g.lineWidth = 10; g.strokeStyle = C.a; g.stroke(); g.globalAlpha = 1; } });

function scene() {
  if (during("hook", "a")) { cat(640, 880, 1.6, { eyes: 0 }); if (during("hook:call-0.2")) about(300, 470, pop("hook:call-0.2"), () => { box(-210, -85, 420, 165, 60, C.paper, 9); text("Mochi!", 0, 25, 110, C.a); dot(120, 110, 18, C.paper, 7); }); tag("hook:nothing-0.2", "nothing", 260, 720, 80, C.grey, -0.05); }
  if (during("a", "b")) { text("16 cats at home", 505, 430, 118, P); speaker(210, 800, 1.1, true); cat(660, 780, 1.4, { ear: 0.5 }); source("Saito and others, 2019", 1220); }
  if (during("b", "ask")) {
    const n = during("b:fifth-0.4") ? 5 : clamp(Math.floor((now - at("b")) / 1.05) + 1, 1, 4); speaker(180, 620, 0.85, true); cat(690, 690, 1.25, { ear: clamp(1.1 - n * 0.3), eyes: n < 3 ? 1 : 0 });
    ["word", "word", "word", "word", "NAME"].forEach((w, i) => { if (i < n) about(147 + i * 180, 1090, 1, () => { box(-82, -62, 164, 124, 24, i > 3 ? C.a : C.paper, 8); text(w, 0, 18, i > 3 ? 46 : 54, i > 3 ? C.paper : C.ink); }); });
    source("Saito and others, 2019", 1220);
  }
  if (during("ask", "res")) { cat(505, 640, 1.5, { eyes: 0 }); text("?", 850, 500, 200, C.a); countdown("ask.end", 3, 505, 1135, 90); }
  if (during("res", "but")) {
    const up = go("res:ear-0.3", 0.4), hd = go("res:head-0.3", 0.4); cat(505, 745, 1.12, { ear: up, head: -0.28 * hd });
    text("9 of 11", 505, 420, 130, G); for (let i = 0; i < 11; i++) dot(130 + i * 75, 1060, 28, during("res:nine+" + (i * 0.08).toFixed(2)) && i < 9 ? G : C.paper, 7); text("bored cats that woke up", 505, 1160, 66); source("Saito and others, 2019", 1230);
  }
  if (during("but", "why")) { student(260, 640, 1.4, P, { look: 0.8, smile: 1.2, hair: "#C0762B" }); about(330, 420, pop("but:stranger-0.2"), () => { box(-170, -65, 340, 125, 50, C.paper, 8); text("Mochi!", 0, 22, 84, C.a); }); cat(710, 790, 1.2, { ear: 1, head: -0.2, fur: C.grey }); text("a stranger", 260, 1010, 70, P); text("13 of 20 bored cats", 505, 1160, 84, G); source("Saito and others, 2019", 1230); }
  if (during("why", "verdict")) { cat(505, 960, 1.05, { ear: 0.6 }); [["why:tell-0.3", "This sound is different", G, 480], ["why:thinks-0.3", "“That’s me!”   Not shown", C.a, 660]].forEach(([ref, w, c, y]) => about(505, y, pop(ref), () => { box(-425, -78, 850, 156, 40, C.paper, 9); text(w, 0, 24, 64, c); })); }
  if (during("verdict", "you")) verdict("THEY KNOW THE SOUND", [["verdict:come-0.3", "They hear you", "They may not come.", C.a], ["verdict:try-0.2", "Try it at home", "4 boring words, then name.", G]]);
  if (during("you")) yourTurn(["What moved when they", "heard their name?"], "? ?", "Ears and heads", O, "Hardly ever the feet.", 104);
}
