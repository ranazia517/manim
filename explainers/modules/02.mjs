video({
  title: "How do airplanes really fly?", subject: "Physics", card: "How do airplanes really fly?",
  yt: "How Do Airplanes Really Fly? (The School Answer Is Wrong)",
  about: "A big jet weighs as much as about fifty elephants, and only air holds it up. Many of us learned an explanation at school that is wrong. Here is the real one, in pictures: the wing pushes air down, and the air pushes the wing up. You need to know nothing before you start.",
  learn: ["The real reason a wing gets lift, and how to feel it with your own hand", "Why the famous answer about the longer path is wrong", "How a plane can fly upside down", "What a stall is, and what happens when the engines stop"],
  refs: ["NASA Glenn Research Center, What is lift?: https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/what-is-lift/", "NASA Glenn, Incorrect lift theory: https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/foilw1/", "University of Cambridge, How wings really work (H. Babinsky): https://www.cam.ac.uk/research/news/how-wings-really-work", "H. Babinsky, How do wings work? Physics Education 38, 497 (2003): https://doi.org/10.1088/0031-9120/38/6/001", "D. McLean, Understanding Aerodynamics, Wiley (2012)"],
  tags: ["how do airplanes fly", "how do planes fly", "lift", "aerodynamics", "airplane wing", "Bernoulli", "stall"],
  thumb: { scene: 0, at: "2", view: [0, 100, 1700], words: ["How planes", "REALLY fly"], y: 425, size: 112, col: "#1f5fa8" },
  scenes: [
    { k: "ask", chapter: "The question",
      say: ["A big jet can weigh two hundred and forty tonnes. That is [a!pop]about fifty elephants.", "And under it, there is only [b]air.", "So what holds it up?", "Maybe you learned an answer at school, about a curved wing and a longer path. That answer is [c!oops*0.6]wrong.", "The real answer is simpler. You can feel it with [d!ding*0.6]your own hand."],
      draw: (s) => {
        s.day(); const f = s.lerp("1", 30, 0, 1); s.jet(900, 450, 1.35).fn((v, t) => { v.x = 760 + 260 * f(t); v.y = 440 + 10 * Math.sin(t * 0.8); v.a = -4; });
        s.t(960, 800, "240 tonnes  =  about 50 elephants", 76, { w: 1500 }).in("a").out("4-0.2"); s.t(960, 910, "held up by air", 76, { c: "b" }).in("b").out("4-0.2");
        s.t(960, 820, "“The air on top has a longer way to go”", 68, { w: 1500 }).in("4+1"); s.no(960, 820, 2.6).in("c"); s.t(960, 960, "Feel it with your own hand", 72, { c: "b" }).in("d");
      } },
    { k: "show", tag: "Four pushes", chapter: "Four pushes on a plane",
      say: ["Four things push on a plane in the air.", "[a!pop]Weight pulls it down. The engines [b!pop]push it forward. The air [c!pop]holds it back.", "And something pushes it [d!pop]up. That push is called lift.", "When a plane flies level, the lift is exactly as big as the weight. So the whole question is: [e]where does the lift come from?"],
      draw: (s) => {
        s.day(); s.jet(960, 540, 1.1).fn((v, t) => { v.y = 540 + 6 * Math.sin(t); });
        s.arr(960, 610, 960, 880, "ink", 26).in("a"); s.t(1120, 850, "weight", 70, { w: 400 }).in("a"); s.arr(1320, 540, 1560, 540, "e", 22).in("b"); s.t(1450, 460, "engines", 62, { c: "e", w: 400 }).in("b"); s.arr(580, 540, 340, 540, "o", 22).in("c"); s.t(430, 460, "drag", 62, { c: "o", w: 400 }).in("c");
        s.arr(960, 470, 960, 200, "r", 26).in("d"); s.t(1090, 230, "lift", 84, { c: "r", w: 300 }).in("d"); s.t(960, 990, "Where does the {r:lift} come from?", 76).in("e");
      } },
    { k: "show", tag: "Try it with your hand", chapter: "Your hand in the wind",
      say: ["Imagine that you sit in a car, and you hold your flat hand out into the wind.", "Keep it [a]level. The wind just slips past.", "Now tilt the front edge [b!whoosh*0.4]up a little. Your hand jumps up!", "Why? Look at the air. It came in straight. Your hand [c!pop]turned it, and now it goes down.", "You pushed the air down. And the air [d!ding*0.6]pushed your hand up."],
      draw: (s) => {
        s.day(); const k = s.lerp("b", 0.7, 0, 1), Y = (t) => 560 - 130 * k(t), A = (t) => -17 * k(t);
        for (let i = 0; i < 7; i++) { const l = s.ln([[0, 0], [1, 1]], "blue", 7).in(0.4, "fade"), y0 = 380 + i * 58, near = Math.exp(-(((i - 3) / 2.2) ** 2)); s.each((t) => { const q = k(t), P = []; for (let x = 160; x <= 1760; x += 20) { const u = 1 / (1 + Math.exp(-(x - 960) / 90)); P.push([x, y0 - 130 * q * near * Math.exp(-(((x - 900) / 260) ** 2)) + q * (0.35 + near) * u * Math.max(0, x - 900) * 0.24]); } l.d("M" + P.map((p) => p.map((v) => v.toFixed(1)).join(" ")).join("L")); });
          for (let j = 0; j < 4; j++) s.dot(0, 0, 9, "blue").in(0.4, "fade").fn((v, t) => { const x = 160 + ((t * 420 + j * 400 + i * 57) % 1600), q = k(t), u = 1 / (1 + Math.exp(-(x - 960) / 90)); v.x = x; v.y = y0 - 130 * q * near * Math.exp(-(((x - 900) / 260) ** 2)) + q * (0.35 + near) * u * Math.max(0, x - 900) * 0.24; }); }
        s.g(960, 560, (g) => { const st = { st: "#8a5a33", sw: 6, r: 24 }; g.box(-130, 0, 190, 40, "#d9a176", st); g.box(20, 0, 190, 62, "#d9a176", { ...st, r: 28 }); g.box(-10, 34, 110, 30, "#d9a176", { ...st, r: 15 }); g.box(175, 6, 180, 62, "#c8381a", { st: "#7d1f12", sw: 6, r: 10 }); }).fn((v, t) => { v.y = Y(t); v.a = -A(t); });
        s.t(960, 880, "level: nothing happens", 68, { w: 900 }).in("a").out("b-0.2");
        s.arr(860, 300, 860, 170, "r", 24).in("d"); s.t(1090, 220, "hand goes up", 64, { c: "r", w: 500 }).in("d"); s.arr(1560, 780, 1610, 930, "b", 24).in("c"); s.t(1270, 900, "air goes down", 64, { c: "b", w: 500 }).in("c");
      } },
    { k: "idea", tag: "The real reason", chapter: "The real reason",
      say: ["This is a rule of nature, and Isaac Newton wrote it down. If you push something, it pushes you back, just as hard.", "Stand on a skateboard and [a!whoosh*0.4]throw a heavy ball. The ball goes one way, and you roll the other way.", "A helicopter does the same thing. It throws air down, and the air pushes it [b!pop]up.", "And a wing? A wing is a [c]machine that throws air down while it moves forward."],
      draw: (s) => {
        s.t(960, 200, "Push something, and it pushes you back", 72).in(0.4).out("a-0.3"); const f = s.since("a");
        s.box(960, 900, 1920, 8, "q", { r: 0 }).in(0.5, "fade");
        s.g(480, 700, (g) => { g.box(0, 160, 210, 20, "#c8381a", { st: "ink", r: 10 }); g.dot(-66, 182, 17, "ink"); g.dot(66, 182, 17, "ink"); g.ln([[-20, 60], [-34, 148]], "ink", 20); g.ln([[14, 60], [30, 148]], "ink", 20); g.box(0, 10, 76, 120, "#1f5fa8", { r: 26 }); g.dot(0, -88, 40, "#d9a176", { st: "ink" }); g.ln([[20, -26], [78, -30]], "ink", 18); }).in(0.5, "fade").fn((v, t) => { v.x = 480 - 220 * (1 - Math.exp(-f(t) / 2.2)); });
        s.dot(590, 670, 34, "gold", { st: "ink" }).in(0.6, "fade").fn((v, t) => { const u = f(t); v.x = 590 + 430 * Math.min(u, 1.05); v.y = Math.min(866, 670 - 60 * u + 230 * u * u); });
        s.arr(430, 470, 270, 470, "r", 18).in("a+0.8"); s.arr(620, 470, 830, 470, "b", 18).in("a+0.5");
        s.g(1430, 470, (g) => { g.dot(0, 0, 82, "#5da34b", { st: "ink" }); g.poly([[60, -24], [280, -40], [280, -10], [60, 30]], "#5da34b", { o: 1, st: "ink" }); g.dot(-34, -12, 36, "#cfe6f5", { st: "ink" }); g.box(0, -106, 12, 50, "ink", { r: 0 }); g.ln([[-70, 108], [70, 108]], "ink", 12); g.ln([[-40, 74], [-46, 106]], "ink", 9); g.ln([[40, 74], [46, 106]], "ink", 9); }).in("3").fn((v, t) => { v.y = 480 - 50 * (1 - Math.exp(-s.since("b")(t))); });
        s.box(1430, 350, 460, 14, "ink", { r: 7 }).in("3").fn((v, t) => { v.y = 352 - 50 * (1 - Math.exp(-s.since("b")(t))); v.sx = Math.max(0.12, Math.abs(Math.cos(t * 21))); });
        for (let i = 0; i < 4; i++) s.arr(1290 + i * 95, 620, 1290 + i * 95, 780, "b", 14).in(`3+${1.4 + i * 0.12}`); s.arr(1720, 480, 1720, 300, "r", 20).in("b");
        s.t(960, 990, "A wing throws {b:air down}, so the air pushes the {r:wing up}", 68).in("c");
      } },
    { k: "show", tag: "Air around a wing", chapter: "How the air really moves",
      say: ["Here is a wing, cut through and seen from the side. It is [a]tilted a little, like your hand. The wind comes from the left.", "Look at the air [b]under the wing. The wing pushes it down. That is easy to see.", "But most of the work happens [c]on top. The air there follows the curved surface, and it leaves the wing pointing down as well.", "So behind the wing, the whole stream of air is going [d!ding*0.6]down.", "And there is a lot of it. A big jet turns roughly three hundred [e!pop]tonnes of air every second."],
      draw: (s) => {
        s.bg(); const w = s.wing(900, 520, 9, 165), ys = [-1.5, -1.15, -0.8, -0.45, -0.1, 0.25, 0.6, 0.95, 1.3, 1.65]; s.wind(w, ys, 0.3);
        const lines = (list, ref, c) => list.forEach((y) => s.ln(w.path(y).filter((_, i) => i % 3 === 0), c, 9).in(ref, "fade")); lines([-1.15, -0.8], "b", "o"); lines([-0.45, -0.1, 0.25], "c", "r");
        s.poly(w.shape, "#c9d3e0", { o: 1, st: "ink", sw: 7 });
        s.arr(1500, 600, 1640, 700, "ink", 26).in("d"); s.t(1690, 760, "air goes down", 58, { w: 440, bg: "paper" }).in("d"); s.arr(840, 440, 840, 210, "r", 28).in("d+0.8"); s.t(985, 250, "lift", 78, { c: "r", w: 260, bg: "paper" }).in("d+0.8");
        s.t(960, 970, "about 300 tonnes of air, every second", 72, { bg: "paper" }).in("e");
      } },
    { k: "show", tag: "The same thing, close up", chapter: "The pressure picture",
      say: ["How does the air push on the wing? Air is made of tiny [a]bits that fly around and hit everything. All those hits together are called pressure.", "Under the wing, the air is squeezed, so the hits are a bit [b!pop]stronger. On top, the air has to bend round the curve, and the pressure is [c!pop]lower.", "Strong push from below, weak push from above. The [d]difference lifts the plane.", "It does not have to be big. At take-off, a difference of about [e!ding*0.6]seven percent is enough for the whole jet.", "Some people say it is the pressure. Some say it is the air thrown down. They are both right. It is the [f]same story, told in two ways."],
      draw: (s) => {
        s.bg(); const w = s.wing(960, 520, 9, 200); s.poly(w.shape, "#c9d3e0", { o: 1, st: "ink", sw: 7 });
        for (let i = 0; i < 60; i++) { const top = i % 2, x0 = 420 + ((i * 0.618) % 1) * 1080, r = (i * 0.37) % 1; s.dot(0, 0, 8, top ? "blue" : "o").in("a", "fade").fn((v, t) => { const u = Math.abs((((t * (top ? 0.7 : 1.05) + r) * 1.3) % 2) - 1); v.x = x0 + 26 * Math.sin(t * 1.7 + i); const sl = (v.x - 960) * 0.16; v.y = top ? 330 + sl * (v.x > 960 ? 1.2 : 0) - 150 * u + (v.x < 700 ? (700 - v.x) * 0.3 : 0) : 660 + sl * 0.7 + 190 * u; }); }
        for (let i = 0; i < 7; i++) { const x = 640 + i * 110, sl = (x - 960) * 0.12; s.arr(x, 900 + sl, x, 660 + sl, "o", 18).in("b"); s.arr(x, 170 + sl, x, 270 + sl + (x < 800 ? 40 : 0), "b", 12).in("c"); }
        s.t(300, 800, "strong push", 62, { c: "o", w: 440 }).in("b"); s.t(300, 230, "weak push", 62, { c: "b", w: 440 }).in("c");
        s.t(1660, 500, "difference:\n{r:about 7%}", 66, { w: 440 }).in("e"); s.t(960, 1000, "lower pressure on top  =  air thrown down", 66, { bg: "paper" }).in("f");
      } },
    { k: "myth", tag: "The famous mistake", chapter: "The famous wrong answer",
      say: ["Now the famous wrong answer. It goes like this.", "Two bits of air split at the front of the wing. The [a]upper one has a longer way. Both must [b]arrive at the back at the same time. So the upper one must hurry.", "But who says that they must arrive together? [c!oops*0.5]Nobody. The two bits never made a deal to meet again.", "Watch what really [d]happens. Here, puffs of air start side by side.", "The upper air is so fast that it [e!ding*0.6]wins the race. It gets to the back long before the lower air, and the two never meet.", "So the air on top really is faster. But not because of the longer path."],
      draw: (s) => {
        s.bg(); const w = s.wing(900, 540, 9, 165), up = w.path(0.02), lo = w.path(-0.5), low = s.at("d"); s.poly(w.shape, "#c9d3e0", { o: 1, st: "ink", sw: 7 });
        // the false story: both dots get to the back together
        const F = "M552 490C600 350 900 400 1240 590", E = "M552 506C640 580 950 580 1240 606"; s.ln(F, "red", 8).in("a").out("d-0.4"); s.ln(E, "blue", 8).in("a+0.5").out("d-0.4");
        const f = s.lerp("b-1.5", 2.4, 0, 1), cub = (a, b, c, d, k) => [0, 1].map((i) => (1 - k) ** 3 * a[i] + 3 * (1 - k) ** 2 * k * b[i] + 3 * (1 - k) * k * k * c[i] + k ** 3 * d[i]);
        s.dot(0, 0, 20, "red", { st: "ink" }).in("2").out("d-0.4").fn((v, t) => { [v.x, v.y] = cub([552, 490], [600, 350], [900, 400], [1240, 590], f(t)); }); s.dot(0, 0, 20, "blue", { st: "ink" }).in("2").out("d-0.4").fn((v, t) => { [v.x, v.y] = cub([552, 506], [640, 580], [950, 580], [1240, 606], f(t)); });
        s.t(960, 900, "“They must meet again”", 74).in("b").out("d-0.4"); s.no(960, 900, 2).in("c").out("d-0.4");
        // the true flow
        const ys = [-1.7, -1.35, -1, -0.5, -0.2, 0.15, 0.5, 0.9, 1.3], a = s.at("d"), T = 9.5; ys.forEach((y) => { const p = w.path(y), top = y > -0.7; s.ln(p.filter((_, i) => i % 3 === 0), "rule", 3).in("d", "fade"); for (let k = 0; k < 9; k++) s.dot(0, 0, 13, top ? "red" : "blue").in("d", "fade").fn((v, t) => { const u = (t - a) * 0.9 - k * 1.1; const c = ((u % 9.9) + 9.9) % 9.9; [v.x, v.y] = p.at(c + 1.5); if (t < a + 0.01 || c > T || (u < 0)) v.o = 0; }); });
        s.poly(w.shape, "#c9d3e0", { o: 1, st: "ink", sw: 7 }).in("d", "fade");
        s.t(700, 960, "{r:Upper} air wins the race.", 70, { w: 900 }).in("e"); s.t(1390, 960, "They never meet.", 70, { w: 700 }).in("e+1.5");
      } },
    { k: "ask", chapter: "Can a plane fly upside down?", tag: "What do you think?",
      say: ["Here is a test for the wrong answer. At air shows, planes fly [a!whoosh*0.4]upside down. The curved side is now below."], try: ["If only the curved top made the lift, that plane would be pushed into the ground. So how can it stay up?"], wait: 7, hint: "think of your hand in the wind",
      draw: (s) => { s.day(); s.jet(960, 480, 1.3).fn((v, t) => { v.sy = Math.cos(Math.PI * s.go("a", 1.6)); v.y = 480 + 8 * Math.sin(t); }); s.t(960, 780, "How does it stay up?", 84, { c: "r" }).in("2+4"); } },
    { k: "show", tag: "Upside down", chapter: "The tilt matters most",
      say: ["The pilot points the nose [a]up a little more. Then the wing still meets the air at a tilt.", "So it still throws the air [b!pop]down, and the plane stays up.", "That is why a [c]paper plane with completely flat wings can fly too.", "The curved shape is useful. It gives more lift with less drag. But the [d!ding*0.6]tilt is what matters most."],
      draw: (s) => {
        s.bg(); const w = s.wing(720, 430, 15, 130, { m: [-0.1, -0.1] }); s.wind(w, [-1.5, -1.1, -0.7, -0.3, 0.1, 0.5, 0.9, 1.3], 0.3);
        s.t(560, 170, "the same wing, upside down", 58, { w: 900, bg: "paper" }).in(0.5); s.arr(1100, 540, 1200, 645, "ink", 24).in("b"); s.t(940, 750, "air still goes down", 60, { w: 600, bg: "paper" }).in("b"); s.arr(690, 350, 690, 210, "r", 24).in("b+0.6");
        s.panel(1570, 780, 620, 380, "q", "paper").in("c", "fade"); s.g(1590, 720, (g) => { g.poly([[-210, 20], [190, -30], [-170, -80]], "#ffffff", { o: 1, st: "ink", sw: 6 }); g.poly([[-210, 20], [190, -30], [-150, 60]], "#dfe6ee", { o: 1, st: "ink", sw: 6 }); }).in("c").fn((v, t) => { v.a = -6 + 4 * Math.sin(t * 1.4); v.y = 740 + 14 * Math.sin(t * 1.1); }); s.t(1570, 905, "flat wings fly too", 56, { w: 500 }).in("c+0.4");
        s.t(640, 930, "The {r:tilt} matters most", 88, { w: 1100 }).in("d");
      } },
    { k: "show", tag: "Too much tilt", chapter: "What a stall is",
      say: ["So, more tilt, more lift? Yes, but only up to a point.", "At about [a]fifteen degrees, the air on top cannot follow the wing any more. It [b!sizzle*0.5]breaks away and starts to swirl.", "Now most of the lift is [c!thud]gone. This is called a stall. It has nothing to do with the engine.", "Every pilot learns what to do: push the nose [d!ding*0.6]down, so that the air can follow the wing again."],
      draw: (s) => {
        s.bg(); const w = s.wing(860, 540, 9, 160); const tilt = s.lerp("a-1.5", 2, 0, 14), back = s.lerp("d", 1.4, 0, 14), q = (t) => tilt(t) - back(t);
        const base = s.wing(860, 540, 9, 160); [-1.5, -1.1, -0.7, -0.3, 0.1, 0.5, 0.9, 1.3].forEach((y) => { const A = base.path(y).filter((_, i) => i % 4 === 0), l = s.ln([[0, 0], [1, 1]], "blue", 5).in(0.3, "fade"); s.each((t) => { const k = q(t) / 14; l.d("M" + A.map(([x, Y]) => { const u = Math.max(0, x - 640) / 500; let d = 0; if (y > -0.35 && k > 0) d = -k * (Math.min(1.4, u) * (150 * Math.exp(-(y + 0.3) / 1.1))) + k * Math.min(1, u) * 16 * Math.sin(x / 45 - t * 7 + y * 3) * (y < 0.7 ? 1 : 0.2); else if (k > 0) d = k * Math.min(1.2, u) * 70; return `${x.toFixed(1)} ${(Y + d).toFixed(1)}`; }).join("L")); }); });
        s.g(860, 540, (g) => { g.poly(w.shape.map(([x, y]) => [x - 860, y - 540]), "#c9d3e0", { o: 1, st: "ink", sw: 7 }); }).fn((v, t) => { v.a = q(t); });
        for (let i = 0; i < 5; i++) { const P = []; for (let a = 0; a < 5.2; a += 0.2) P.push([(8 + a * 9) * Math.cos(a * 2), (8 + a * 9) * Math.sin(a * 2)]); s.g(0, 0, (g) => g.ln(P, "red", 7)).in("b", "fade").out("d+0.4").fn((v, t) => { const u = (t * 0.28 + i / 5) % 1; v.x = 860 + 720 * u; v.y = 470 + 130 * u + 24 * Math.sin(i * 2 + t); v.a = t * 230; v.s = 0.55 + 0.6 * u; v.o = Math.min(1, u * 6, (1 - u) * 5); }); }
        s.arr(780, 400, 780, 190, "r", 28).in(0.8).out("c"); s.arr(780, 400, 780, 335, "r", 20).in("c").out("d+0.8"); s.arr(780, 400, 780, 190, "r", 28).in("d+1"); s.t(910, 230, "lift", 74, { c: "r", w: 260, bg: "paper" }).in(0.8);
        s.t(300, 880, "about 15° of tilt", 66, { w: 560 }).in("a"); s.t(1330, 950, "Stall: the air breaks away", 74, { c: "r", w: 1000 }).in("c").out("d"); s.t(1330, 950, "Nose down, and the air follows again", 66, { c: "e", w: 1100 }).in("d+0.4");
      } },
    { k: "show", tag: "What the engines do", chapter: "What the engines are for",
      say: ["Then what are the engines for? They do not hold the plane up. They keep it [a!pop]moving, so that new air always meets the wing.", "For every eighteen tonnes of weight, the engines push with only about [b!pop]one tonne. The wings do the hard part.", "And if all the engines stop? The plane does not fall like a stone. It becomes a [c]glider.", "In 2001, a full passenger jet lost both engines over the Atlantic. It glided for about [d!ding*0.6]one hundred and twenty kilometres and landed safely."],
      draw: (s) => {
        s.day(); const g = s.at("c"); const k = s.lerp("c", 16, 0, 1); s.jet(700, 380, 0.9).fn((v, t) => { v.x = 620 + 960 * k(t); v.y = 380 + 480 * k(t) + 5 * Math.sin(t); v.a = 14 * Math.min(1, k(t) * 12); });
        s.arr(960, 380, 1090, 380, "e", 18).in("a").out("c-0.4"); s.t(1230, 330, "1 tonne", 62, { c: "e", w: 400 }).in("b").out("c-0.4"); s.arr(620, 320, 620, 130, "r", 40).in("b").out("c-0.4"); s.t(450, 190, "18 tonnes", 62, { c: "r", w: 340 }).in("b+0.5").out("c-0.4");
        s.ln([[640, 400], [1580, 870]], "q", 6, { dash: "10 20" }).in("c", "fade"); s.box(960, 1010, 1920, 160, "#6fb0da", { r: 0 }); s.box(1660, 940, 520, 60, "#94c973", { r: 26, st: "#5da34b" });
        s.t(560, 800, "2001: 120 km without engines", 70, { w: 1100 }).in("d");
      } },
    { k: "show", tag: "Take-off", chapter: "Why planes need a runway",
      say: ["This also tells you why a plane needs a long [a]runway.", "A wing that stands still throws no air at all. So there is no lift.", "Go twice as fast, and two things happen. The wing meets twice as much air every second, and it throws that air down [b!pop]twice as hard.", "Two times two is four. Twice the speed gives [c!ding*0.6]four times the lift.", "At around three hundred kilometres per hour, the lift is bigger than the weight. The pilot lifts the nose, the tilt grows, and the plane [d!whoosh*0.5]leaves the ground.", "For landing, the plane must fly slowly. So the wings open [e!slide*0.4]flaps at the back. The wing gets bigger and more curved, and it throws enough air down, even at low speed."],
      draw: (s) => {
        s.day(); s.box(960, 1010, 1920, 180, "#8f98a5", { r: 0 }); s.box(960, 922, 1920, 12, "#5da34b", { r: 0 }); for (let i = 0; i < 9; i++) s.box(110 + i * 220, 1010, 110, 12, "#ffffff", { r: 0 });
        const k = s.lerp("2", s.at("d") - s.at("2") + 3, 0, 1, 1), up = s.since("d"); s.jet(0, 0, 0.62).fn((v, t) => { const q = k(t); v.x = 230 + 1150 * q * q; v.y = 866 - 26 * Math.min(9, up(t)) ** 1.35; v.a = -9 * Math.min(1, up(t) / 1.5); }).out("e-0.5");
        const p = s.plot(230, 260, 620, 430, { x: [0, 2, 1], y: [0, 4, 1], xl: "speed", yl: "lift", size: 44 }); p.in("3").out("e-0.5"); p.curve((x) => x * x, 0, 2, "red", 11).in("3+1", "draw", 4).out("e-0.5"); p.pt(1, 1, "blue", 18).in("3+2").out("e-0.5"); p.pt(2, 4, "blue", 18).in("c").out("e-0.5"); s.t(1080, 300, "2 × speed\n{r:4 × lift}", 72, { w: 500 }).in("c").out("e-0.4");
        const W = (a) => { const o = s.wing(1370, 520, 4, 110); return o.shape; }; s.poly(W(), "#c9d3e0", { o: 1, st: "ink", sw: 7 }).in("e-0.4", "fade"); s.poly([[1560, 545], [1590, 520], [1760, 660], [1745, 676]], "red", { o: 0.9, st: "ink", sw: 6 }).in("e", "up"); s.t(1640, 740, "flap", 62, { c: "r", w: 300 }).in("e");
      } },
    { k: "myth", tag: "Is it still a mystery?", chapter: "Is it still a mystery?",
      say: ["You may have read that nobody knows why planes fly. That is [a!oops*0.5]not true.", "Engineers have equations for moving air, and wind tunnels to test them. They know how much a new wing will lift [b!pop]before the plane is ever built.", "What people argue about is something else: which [c]simple story tells it best. Every short story leaves something out.", "For example: why does the air follow the top of the wing at all? Because if it left a gap there, the gap would be almost [d!pop]empty, and the air around would be pushed right back into it."],
      draw: (s) => {
        s.bg(); s.t(960, 230, "“Nobody knows why planes fly”", 80).in(0.6).out("b-0.3"); s.no(960, 230, 2.4).in("a").out("b-0.3");
        s.t(520, 230, "equations  +  wind tunnel", 66, { w: 900 }).in("b").out("c-0.2"); s.t(1390, 230, "=  the right answer", 66, { c: "e", w: 800 }).in("b+0.8").out("c-0.2"); s.t(960, 230, "A short story always leaves something out", 70).in("c").out("4-0.3");
        const w = s.wing(900, 600, 9, 165); s.wind(w, [-1.5, -1.15, -0.8, -0.45, -0.1, 0.25, 0.6, 0.95], 0.3);
        s.poly([[760, 548], [900, 500], [1080, 560], [1200, 690], [1060, 640], [900, 580]], "#ffffff", { o: 0.95, st: "red", sw: 6 }).in("d-1", "fade").out("d+2.6", 0.8); s.t(1000, 380, "a gap?", 66, { c: "r", w: 300, bg: "paper" }).in("d-1").out("d+2.6"); for (let i = 0; i < 4; i++) s.arr(830 + i * 105, 400 + i * 34, 850 + i * 95, 500 + i * 42, "b", 16).in(`d+${1 + i * 0.12}`).out("d+3.2");
        s.t(960, 230, "The air around it pushes back in", 70).in("d+1");
      } },
    { k: "end", chapter: "The short answer",
      say: ["So, how do airplanes really fly?", "The [a!pop]engines push the plane forward, into new air.", "The tilted wings throw that air [b!pop]down.", "And the air pushes the wings [c!pop]up, just as hard.", "The curved shape [d!pop]helps, but nothing has to meet at the back of the wing.", "Next time you are in a car, put your hand flat in the wind, if it is safe. Tilt it a little. You will feel what [e!ding*0.6]holds up a jet.", "Which explanation did you learn at school? Tell me in the comments."],
      draw: (s) => {
        s.day(); s.jet(1420, 400, 0.95).fn((v, t) => { v.y = 400 + 8 * Math.sin(t); v.a = -5; }); for (let i = 0; i < 4; i++) s.arr(1260 + i * 90, 560, 1230 + i * 90, 740, "b", 16).in("b"); s.arr(1400, 290, 1400, 150, "r", 26).in("c");
        [["a", "Engines: {e:forward}"], ["b", "Wings throw air {b:down}"], ["c", "Air pushes wings {r:up}"], ["d", "The curve only helps"]].forEach(([r, w], i) => s.t(150, 250 + i * 140, `${i + 1}   ${w}`, 70, { a: "left", w: 1000 }).in(r));
        s.t(960, 920, "Try it with your hand in the wind", 78, { bg: "paper" }).in("e");
      } },
  ],
});
