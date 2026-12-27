// The numbers are from Iyengar and Lepper (2000), study 1, and Scheibehenne, Greifeneder and Todd (2010).
C.bg = "#FFA9BC";
const JAM = ["#C2185B", "#7B1FA2", "#E65100", "#B71C1C", "#F9A825", "#33691E"];
const jar = (x, y, s, i) => about(x, y, s, () => {
  box(-34, -40, 68, 84, 14, JAM[i % 6], 6); box(-38, -62, 76, 26, 8, C.paper, 6); box(-22, -14, 44, 32, 5, C.paper);
});
// A stall with `n` jars of jam, twelve in a row at most.
function stall(x, y, s, n, cols, ref) {
  about(x, y, s, () => {
    const rows = Math.ceil(n / cols);
    for (let i = 0; i < n; i++) jar((i % cols - (cols - 1) / 2) * 90, -52 - (rows - 1 - Math.floor(i / cols)) * 112, clamp((now - at(ref) - i * 0.035) / 0.25), i);
    const w = Math.max(cols * 90 + 60, 420);
    box(-w / 2, 0, w, 46, 10, "#8D5A34", 8);
    for (let k = 0; k < 7; k++) box(-w / 2 + (k * w) / 7, 46, w / 7, 90, [0, 0, 26, 26], k % 2 ? C.paper : C.a, 6);
  });
}
function scene() {
  if (during("hook", "a")) {
    bubble(["“The more", "choice,", "the better.”"], 505, 560, 112);
    for (let i = 0; i < 8; i++) jar(170 + i * 96, 1130 + 10 * Math.sin(now * 3 + i), 1.05 * pop(`hook+${(0.1 + i * 0.12).toFixed(2)}`), i);
  }
  if (during("a", "ask")) {
    const small = during("a:six") || during("b");
    stall(505, small ? 625 : 860, small ? 0.8 : 1, 24, 8, "a:jam");
    if (small) stall(505, 1060, 0.72, 6, 6, "a:six");
    if (!small) text("24 jams", 505, 420, 130, C.a);
    if (during("b")) {
      tag("b:sixty", "60% stop", 505, 815, 62, C.b, -0.02); tag("b:forty", "40% stop", 505, 1228, 62, C.b, 0.02);
    }
  }
  if (during("ask", "big")) {
    text("Who sells more jam?", 505, 430, 86);
    about(285, 790, pop("ask"), () => { box(-195, -240, 390, 480, 44, C.a, 9); text("24", 0, 60, 240, C.paper); text("jams", 0, 160, 76, C.paper); }, -0.025);
    about(725, 790, pop("ask"), () => { box(-195, -240, 390, 480, 44, C.b, 9); text("6", 0, 60, 240, C.paper); text("jams", 0, 160, 76, C.paper); }, 0.025);
    countdown("ask.end", 3, 505, 1150);
  }
  if (during("big", "but")) {
    text("Buyers in every 100 who stopped", 505, 370, 54);
    box(80, 420, 850, 720, 40, C.paper, 8);
    for (let i = 0; i < 3; i++) jar(205 + i * 82, 960, 1.05 * pop(`big+${0.5 + i * 0.2}`), i);
    for (let i = 0; i < 30; i++) jar(520 + (i % 5) * 82, 960 - Math.floor(i / 5) * 92, 0.8 * clamp((now - at("small") - i * 0.03) / 0.2), i);
    g.fillStyle = C.ink; g.fillRect(130, 1006, 750, 8);
    text("24 jams: 3", 287, 1090, 60, C.a); if (during("small")) text("6 jams: 30", 684, 1090, 60, C.b);
    source("Iyengar & Lepper, 2000. 249 shoppers stopped.", 1210);
  }
  if (during("but", "verdict")) {
    const n = Math.round(50 * go("but:fifty", 1.2));
    text("But wait…", 505, 400, 100);
    if (during("but:fifty-0.1")) { text(n, 505, 620, 220, C.b); text("experiments together", 505, 700, 60); }
    const settle = go("but:average", 1.6), tilt = 0.24 * Math.cos((now - at("but")) * 3.2) * (1 - settle);
    g.beginPath(); g.moveTo(505, 930); g.lineTo(425, 1120); g.lineTo(585, 1120); g.closePath(); g.fillStyle = C.paper; g.fill(); g.lineWidth = 8; g.strokeStyle = C.ink; g.stroke();
    about(505, 925, 1, () => {
      box(-370, -12, 740, 26, 13, C.ink);
      box(-370, -118, 210, 106, 22, C.a, 7); text("24", -265, -42, 72, C.paper); box(160, -118, 210, 106, 22, C.b, 7); text("6", 265, -42, 72, C.paper);
    }, tilt);
    tag("but:almost", "almost no difference", 505, 1168, 54, C.ink);
    source("Scheibehenne, Greifeneder & Todd, 2010", 1244);
  }
  if (during("verdict", "you")) verdict("IT DEPENDS", [["verdict:freeze", "Too much choice", "can freeze people.", C.a], ["verdict:always", "But not always", "and not everywhere.", C.b]]);
  if (during("you")) yourTurn(["The 24-jam table:", "how many in 100 bought?"], "?", "3", C.a, "One study is never the whole story.", 240);
}
