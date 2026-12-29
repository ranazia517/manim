// Shared parts of every episode. A frame depends only on the time.
// Keep words and faces inside x 80 to 930 and y 200 to 1480: the Shorts buttons and title cover the rest.
const C = { bg: "#FFCB2E", ink: "#17172B", paper: "#FFFFFF", a: "#D7263D", b: "#1B4FD8", soft: "#F0B400", grey: "#8A8AA0" };
const cv = document.querySelector("canvas"), g = cv.getContext("2d");
let now = 0;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = (x) => (x < 0.5 ? 4 * x ** 3 : 1 - (2 - 2 * x) ** 3 / 2);
const back = (x) => 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2;
const at = (ref) => {
  const [, name, end, word, nth, shift] = /^(\w+)(\.end)?(?::([^#+]+?))?(?:#(\d+))?([+-][\d.]+)?$/.exec(ref);
  const [start, stop, words] = CUES[name];
  const t = end ? stop : word ? words.filter(([w]) => w === word)[(nth || 1) - 1][1] : start;
  return t + Number(shift || 0);
};
const go = (ref, d = 0.5) => ease(clamp((now - at(ref)) / d));
const pop = (ref, d = 0.4) => { const x = clamp((now - at(ref)) / d); return x ? back(x) : 0; };
const during = (from, to) => now >= at(from) && (!to || now < at(to));

const box = (x, y, w, h, r, fill, line) => {
  g.beginPath(); g.roundRect(x, y, w, h, r);
  if (fill) { g.fillStyle = fill; g.fill(); }
  if (line) { g.strokeStyle = C.ink; g.lineWidth = line; g.stroke(); }
};
const dot = (x, y, r, fill, line) => {
  g.beginPath(); g.arc(x, y, r, 0, 7); g.fillStyle = fill; g.fill();
  if (line) { g.strokeStyle = C.ink; g.lineWidth = line; g.stroke(); }
};
const text = (s, x, y, size, fill = C.ink, align = "center", weight = 800) => {
  g.font = `${weight} ${size}px "Inter Display", Inter`; g.textAlign = align; g.textBaseline = "alphabetic"; g.fillStyle = fill; g.fillText(s, x, y);
};
// Draw something scaled (and turned) about a point.
const about = (x, y, s, draw, turn = 0) => {
  if (s <= 0.001) return;
  g.save(); g.translate(x, y); g.rotate(turn); g.scale(s, s); draw(); g.restore();
};

// A student: head, shoulders, eyes that look down or ahead.
const student = (x, y, s, color, { look = 0, smile = 1, hair = C.ink } = {}) => about(x, y, s, () => {
  g.beginPath(); g.roundRect(-85, 62, 170, 130, [70, 70, 0, 0]); g.fillStyle = color; g.fill(); g.strokeStyle = C.ink; g.lineWidth = 7; g.stroke();
  dot(0, 0, 70, "#FFE3C4", 7);
  g.beginPath(); g.arc(0, -4, 73, Math.PI * 1.03, Math.PI * 1.97); g.quadraticCurveTo(0, -52, -72, -12); g.fillStyle = hair; g.fill();
  const blink = (now + x * 0.013) % 3.4 < 0.12 ? 0.15 : 1;
  for (const k of [-1, 1]) { g.beginPath(); g.ellipse(k * 25, 8 + look * 14, 8, 10 * blink, 0, 0, 7); g.fillStyle = C.ink; g.fill(); }
  g.beginPath(); g.lineWidth = 6; g.lineCap = "round"; g.strokeStyle = C.ink;
  g.moveTo(-17, 38); g.quadraticCurveTo(0, 38 + 15 * smile, 17, 38); g.stroke();
});

// A sheet of paper with lines of text; `ink` lines are written so far.
const sheet = (x, y, w, h, ink, color = C.grey, rows = 5) => {
  box(x - w / 2, y - h / 2, w, h, 12, C.paper, 7);
  for (let i = 0; i < rows; i++) {
    const part = clamp(ink - i), full = (w - 56) * (i % 3 === 2 ? 0.65 : 1);
    if (part) box(x - w / 2 + 28, y - h / 2 + ((i + 1) * h) / (rows + 1) - 6, full * part, 12, 6, color);
  }
};

// Seconds left to decide, as a ring that empties.
const countdown = (ref, seconds, x, y, r = 84) => {
  const left = seconds - (now - at(ref));
  if (left <= 0 || left > seconds) return;
  dot(x, y, r, C.paper, 9);
  g.beginPath(); g.moveTo(x, y); g.arc(x, y, r - 14, -Math.PI / 2, -Math.PI / 2 + (2 * Math.PI * left) / seconds); g.fillStyle = C.bg; g.fill();
  text(Math.ceil(left), x, y + 32, 92);
};

// A speech bubble as wide as its words; `tail` points down on the left (-1) or right (1).
const bubble = (lines, x, y, size, tail = -1) => about(x, y, 1, () => {
  g.font = `800 ${size}px "Inter Display", Inter`;
  const w = Math.max(...lines.map((l) => g.measureText(l).width)) + 110, h = lines.length * size * 1.18 + 66, k = tail * w * 0.22;
  box(-w / 2, -h / 2, w, h, 44, C.paper, 9);
  g.beginPath(); g.moveTo(k - 55, h / 2 - 5); g.lineTo(k + tail * 60, h / 2 + 88); g.lineTo(k + 55, h / 2 - 5); g.fillStyle = C.paper; g.fill();
  g.beginPath(); g.moveTo(k - 55, h / 2); g.lineTo(k + tail * 60, h / 2 + 88); g.lineTo(k + 55, h / 2); g.lineWidth = 9; g.lineJoin = "round"; g.strokeStyle = C.ink; g.stroke();
  lines.forEach((l, i) => text(l, 0, -h / 2 + 33 + (i + 0.86) * size * 1.18, size));
}, 0.012 * Math.sin(now * 2));

// A coloured label that pops in.
const tag = (ref, s, x, y, size, color, turn = 0) => about(x, y, pop(ref), () => {
  g.font = `800 ${size}px "Inter Display", Inter`;
  const w = g.measureText(s).width + size * 0.9;
  box(-w / 2, -size * 0.8, w, size * 1.6, size * 0.45, color, 8); text(s, 0, size * 0.36, size, C.paper);
}, turn);
const right = (x, y, s, color = "#138A5B") => { g.beginPath(); g.moveTo(x - s, y); g.lineTo(x - s * 0.3, y + s * 0.7); g.lineTo(x + s, y - s * 0.7); g.lineWidth = s * 0.5; g.lineCap = g.lineJoin = "round"; g.strokeStyle = color; g.stroke(); };
const wrong = (x, y, s, color = C.a) => { g.beginPath(); for (const k of [-1, 1]) { g.moveTo(x - s * 0.8, y - k * s * 0.8); g.lineTo(x + s * 0.8, y + k * s * 0.8); } g.lineWidth = s * 0.5; g.lineCap = "round"; g.strokeStyle = color; g.stroke(); };
const source = (s, y = 1245) => text(s, 505, y, 34, C.ink, "center", 700);

// The last two parts of an episode: the verdict with its reasons, and the question from memory.
const verdict = (word, cards) => {
  about(505, 460, pop("verdict", 0.3), () => {
    g.font = '800 104px "Inter Display", Inter'; const size = Math.min(104, (104 * 740) / g.measureText(word).width), w = (g.measureText(word).width * size) / 104 + 110;
    box(-w / 2, -92, w, 184, 24, C.ink); text(word, 0, size * 0.36, size, C.bg);
  }, -0.05);
  cards.forEach(([ref, a, b, color], i) => about(505, 750 + i * 270, pop(ref), () => {
    box(-425, -115, 850, 230, 36, C.paper, 8); text(a, -385, -15, 70, color, "left"); text(b, -385, 70, 60, C.ink, "left", 700);
  }));
};
const yourTurn = (question, hidden, answer, color, note, size = 200) => {
  const done = during("end");
  text("Your turn", 505, 400, 110);
  box(80, 470, 850, 560, 44, C.paper, 9);
  question.forEach((q, i) => text(q, 505, 568 + i * 70, 58));
  text(done ? answer : hidden, 505, 850, done ? size : 200, done ? color : C.grey);
  if (done) text(note, 505, 965, 46, C.ink, "center", 700);
  countdown("you.end", 3, 505, 1150);
};

const wrap = (words, size, width) => {
  g.font = `700 ${size}px "Inter Display", Inter`;
  const rows = [[]];
  for (const w of words) {
    if (rows.at(-1).length && g.measureText([...rows.at(-1), w].join(" ")).width > width) rows.push([]);
    rows.at(-1).push(w);
  }
  return rows;
};
// The same number of rows, as equal in width as they can be, so no word is left alone.
const even = (words, size, width) => {
  let rows = wrap(words, size, width);
  for (let w = width - 40; w > 200; w -= 40) { const next = wrap(words, size, w); if (next.length > rows.length) break; rows = next; }
  return rows;
};
// The words being spoken, in short pieces, with the current word marked.
const captions = () => {
  const id = Object.keys(CUES).findLast((k) => now >= CUES[k][0]);
  if (!id || now > CUES[id][1] + 0.25) return;
  const said = CUES[id][2].map(([, t]) => t), words = LINES[id].split(" ");
  // A new piece at each sentence, at a comma after a few words, and in the middle of anything long.
  const parts = [[]];
  words.forEach((w, i) => { parts.at(-1).push(i); if (/[.?!]”?$/.test(w) || (/,$/.test(w) && parts.at(-1).length > 2)) parts.push([]); });
  const pieces = parts.filter((p) => p.length).flatMap((p) => { const n = Math.ceil(p.length / 7), k = Math.ceil(p.length / n); return Array.from({ length: n }, (_, j) => p.slice(j * k, j * k + k)); });
  // Numbers such as sixty-one are one written word and two spoken ones.
  let n = 0;
  const when = words.map((w) => { const t = said[Math.min(n, said.length - 1)]; n += said.length > words.length && /-(one|two|three|four|five|six|seven|eight|nine)\W*$/.test(w) ? 2 : 1; return t; });
  const piece = pieces.findLast((p) => now >= when[p[0]] - 0.05) || pieces[0];
  const current = piece.findLast((i) => now >= when[i]) ?? piece[0];
  const size = 58, rows = even(piece.map((i) => words[i]), size, 800), h = rows.length * 76 + 44;
  const wide = Math.max(...rows.map((r) => g.measureText(r.join(" ")).width)) + 80;
  box(505 - wide / 2, 1375 - h / 2, wide, h, 30, C.ink);
  let i = piece[0];
  rows.forEach((r, k) => {
    let x = 505 - g.measureText(r.join(" ")).width / 2;
    for (const w of r) { text(w, x, 1375 - h / 2 + 78 + k * 76, size, i === current ? C.bg : C.paper, "left", 700); x += g.measureText(w + " ").width; i++; }
  });
};

const brand = () => { box(80, 205, 392, 66, 33, C.ink); text("IDEAS ON TRIAL", 276, 251, 40, C.bg, "center", 800); };

window.seek = (t) => {
  now = t;
  g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1;
  g.fillStyle = C.bg; g.fillRect(0, 0, 1080, 1920);
  brand(); scene(); captions();
};
