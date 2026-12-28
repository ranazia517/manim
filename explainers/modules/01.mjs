video({
  title: "What happens if you fall into a black hole?", subject: "Physics",
  yt: "What Happens If You Fall Into a Black Hole? (Two True Stories)",
  about: "You fall into a black hole. Do you feel the edge? Do you get stretched? And why would a friend watching from far away never see you go in? This video answers with pictures and almost no formulas. You need to know nothing before you start.",
  learn: ["What a black hole is, and what its edge is", "Why a small black hole is more dangerous at the edge than a giant one", "Why your friend sees you slow down, turn red and fade", "What we know about the centre, and what nobody knows"],
  refs: ["NASA, Black holes: https://science.nasa.gov/universe/black-holes/", "NASA, New visualization takes viewers beyond the brink of a black hole (2024): https://science.nasa.gov/supermassive-black-holes/new-nasa-black-hole-visualization-takes-viewers-beyond-the-brink/", "Event Horizon Telescope, first pictures of black holes (2019, 2022): https://eventhorizontelescope.org/", "LIGO, first detection of gravitational waves (2015): https://www.ligo.caltech.edu/page/detection", "Nobel Prize in Physics 2020, black holes: https://www.nobelprize.org/prizes/physics/2020/summary/", "A. Hamilton and J. Lisle, The river model of black holes: https://arxiv.org/abs/gr-qc/0411060"],
  tags: ["black hole", "what happens if you fall into a black hole", "inside a black hole", "event horizon", "spaghettification", "time dilation", "space"],
  thumb: { scene: 0, at: "3.end", view: [330, 190, 1520], y: 416, size: 112, words: ["You fall in.", "Then what?"] },
  scenes: [
    { k: "ask", night: true, chapter: "The question",
      say: ["You are floating in space, and in front of you is a black hole.", "It is perfectly dark. And slowly, you start to fall in.", "What happens to you?", "The answer depends on two things. [a!pop]How big the black hole is, and [b!pop]who is watching.", "In one story, you cross the edge, and you [c!ding*0.6]feel nothing at all.", "In the other story, told by a friend who watches from far away, you [d!ding*0.6]never cross the edge.", "The surprise is this. [e]Both stories are true."],
      draw: (s) => {
        s.sky(110, 1); s.hole(1380, 500, 190);
        const k = s.lerp("1", 26, 0, 1); s.astro(0, 0, 1.15, { hand: 1 }).fn((v, t) => { const q = k(t); v.x = 520 + 330 * q; v.y = 400 + 40 * q + 10 * Math.sin(t * 0.9); v.a = -12 + 26 * q + 3 * Math.sin(t * 0.5); });
        s.t(520, 860, "1   {g:How big} is it?", 76, { w: 900 }).in("a").out("5-0.3"); s.t(1300, 860, "2   {b:Who} is watching?", 76, { w: 900 }).in("b").out("5-0.3");
        s.t(520, 830, "Your story", 52, { c: "q", w: 800 }).in("5"); s.t(520, 905, "You {g:feel nothing} at the edge", 64, { w: 900 }).in("c");
        s.t(1400, 830, "Your friend's story", 52, { c: "q", w: 800 }).in("6"); s.t(1400, 905, "You {b:never cross} the edge", 64, { w: 900 }).in("d");
        s.t(960, 1005, "Both are true", 72, { c: "g" }).in("e");
      } },
    { k: "show", tag: "What is a black hole?", chapter: "What a black hole is",
      say: ["First, what is a black hole?", "Throw a ball [a!whoosh*0.3]up. It comes back down.", "Throw it [b!whoosh*0.3]harder. It goes higher, and it still comes back.", "But at eleven kilometres per second, it [c!whoosh*0.5]never comes back. That is called the escape speed of the Earth."],
      draw: (s) => {
        s.box(960, 1000, 1920, 260, "#94c973", { r: 0, st: "#5da34b" }); s.ln([[0, 870], [1920, 870]], "#4c8f3e", 10);
        const g = 420, throwAt = (ref, x, H, c) => { const f = s.since(ref), T = 2 * Math.sqrt((2 * H) / g); s.dot(x, 838, 32, c, { st: "ink" }).fn((v, t) => { const u = f(t); v.y = u < T ? 838 - Math.sqrt(2 * g * H) * u + (g / 2) * u * u : 838; }); };
        throwAt("a", 420, 190, "red"); throwAt("b", 900, 470, "gold"); const f = s.since("c"); s.dot(1400, 838, 32, "blue", { st: "ink" }).fn((v, t) => { v.y = 838 - 620 * f(t); });
        s.t(420, 950, "slow", 60, { w: 400 }).in("a"); s.t(900, 950, "faster", 60, { w: 400 }).in("b"); s.t(1400, 950, "11 km every second", 60, { w: 600 }).in("c");
        s.ln([[1400, 800], [1400, 150]], "blue", 6, { dash: "6 22" }).in("c+0.3", "fade"); s.t(1660, 420, "it {b:never}\ncomes back", 66, { w: 440 }).in("c+0.8"); s.t(1400, 1025, "escape speed", 50, { c: "b", w: 600 }).in("4.end-1.4");
      } },
    { k: "show", tag: "Squeeze the Earth", chapter: "Squeeze the Earth",
      say: ["Now do something impossible. [a!slide*0.4]Squeeze the whole Earth into a smaller ball, and lose none of it.", "The ground is now closer to the centre, so gravity there is stronger, and the escape speed goes up.", "Keep squeezing. When the whole Earth is as [m!pop]small as a marble, the escape speed reaches the [b!ding]speed of light.", "Nothing can go faster than light. So nothing gets out. Not a ball, not a rocket, [c]not even light itself.", "That is a [d!thud]black hole. It is not a hole in anything. It is a lot of stuff, squeezed into a tiny space."],
      draw: (s) => {
        const a = s.at("a"), b = s.at("b"), L0 = Math.log10(6371e6), L1 = Math.log10(8.87), k = (t) => { const u = Math.min(1, Math.max(0, (t - a) / (b - a))); return u; }, mm = (t) => 10 ** (L0 + (L1 - L0) * k(t));
        const X = 1330, Y = 560, r = (t) => 300 - 270 * k(t); s.earth(X, Y, 300).fn((v, t) => { v.s = r(t) / 300; if (t > b + 0.2) v.o = 0; });
        s.dot(X, Y, 30, "#000000", { st: "gold", sw: 5 }).in("b+0.2", "fade", 0.2);
        const say = (x) => (x > 2e6 ? `${Math.round(x / 1e6).toLocaleString("en")} km` : x > 2000 ? `${Math.round(x / 1000).toLocaleString("en")} m` : x > 20 ? `${Math.round(x / 10)} cm` : `${Math.round(x)} mm`);
        s.t(150, 300, "From the centre to the ground", 52, { a: "left", w: 800, c: "q" }).in(0.6); s.num(150, 385, (t) => say(mm(t)), 104, { a: "left", w: 800 }).in(0.8);
        s.t(150, 560, "Escape speed", 52, { a: "left", w: 800, c: "q" }).in("2"); s.num(150, 645, (t) => `{r:${Math.round(k(t) >= 1 ? 299792 : 11.186 * Math.sqrt(6371e6 / mm(t))).toLocaleString("en")}} km/s`, 104, { a: "left", w: 900 }).in("2+0.2");
        s.t(150, 760, "the speed of light", 64, { a: "left", w: 800, c: "r" }).in("b+0.3");
        s.arr(X, Y - 40, X, Y - 190, "gold", 12).in("c").out("c+1.6");
        s.no(X, Y - 235, 1).in("c+0.7"); s.t(X + 190, Y - 230, "light", 60, { w: 300, c: "g" }).in("c+0.2");
        s.t(X, Y + 150, "a black hole with\nthe mass of the Earth", 60, { w: 800 }).in("d");
      } },
    { k: "show", tag: "The edge", chapter: "The edge, and a river",
      say: ["The edge of a black hole is called the event horizon. And it is not a wall. There is nothing there to touch.", "Think of a river that runs to a [a]waterfall. Far away, the water is slow. Near the fall, it is fast.", "Now put in some [b!plop]fish. This one is far away. It swims harder than the water flows, and it gets away.", "But at one [c]line, the water runs exactly as fast as the best fish can swim.", "Any fish behind that line is [d!splash*0.4]carried over, however hard it swims. It passed the line, and it felt nothing special there.", "Near a black hole, space itself acts like that river. The fastest fish is [e!ding*0.6]light. And the line is the [f]event horizon."],
      draw: (s) => {
        const X = 1560, W = 1560, T = 10, y0 = 330, y1 = 720, vel = (r) => ((2 / 3) * (W / T)) * Math.sqrt(W / Math.max(r, 30)), F = 175, rh = W * (((2 / 3) * (W / T)) / F) ** 2;
        s.poly([[0, y0], [X, y0], [X, y1], [0, y1]], "#8cc4e6", { o: 1, st: "none", sw: 0 }).in(0.2); s.poly([[X - 1, y0], [X + 60, y0 + 40], [X + 90, y0 + 150], [X + 90, 1080], [X - 1, 1080]], "#6fb0da", { o: 1, st: "none", sw: 0 }).in(0.2);
        s.box(X / 2, 900, X, 360, "#b98d5a", { r: 0, st: "#8a5a33" }).in(0.2, "fade");
        for (let i = 0; i < 44; i++) { const lane = y0 + 24 + ((i * 0.618) % 1) * (y1 - y0 - 48); s.box(0, lane, 60, 6, "#ffffff", { r: 3 }).in(0.2, "fade").fn((v, t) => { const u = (t / T + i / 44) % 1, r = W * (1 - u) ** (2 / 3); v.x = X - r; v.sx = vel(r) / 160; v.o = Math.min(1, u * 8, (1 - u) * 30); }); }
        for (let i = 0; i < 12; i++) s.box(X + 14 + (i % 4) * 19, 0, 7, 70, "#ffffff", { r: 3, o: 0.7 }).in(0.2, "fade").fn((v, t) => { v.y = y0 + 90 + ((t * 620 + i * 71) % 760); });
        s.t(330, 240, "slow water", 58, { w: 500, c: "b" }).in("a+0.8"); s.t(1390, 240, "fast water", 58, { w: 500, c: "b" }).in("a+1.8").out("4-0.3");
        // each fish swims to the left at speed F against the water
        const path = (x0, ref, y, z = 1) => { const a = s.at(ref), P = [X - x0]; for (let i = 0; i < 3000; i++) { const r = P[i]; P.push(r <= 0 ? r - 6 : r + (F - vel(r)) / 60); } return s.fish(x0, y, z).in(ref).fn((v, t) => { const i = Math.min(2999, Math.max(0, Math.round((t - a) * 60))), r = P[i]; v.x = X - r + 3 * Math.sin(t * 14); v.y += r <= 0 ? Math.min(900, 0.6 * r * r * 0.02) : 0; if (r <= 0) v.a = -70; v.x = Math.min(v.x, X + 48); }); };
        path(X - rh - 330, "b", 440); s.arr(X - rh - 420, 380, X - rh - 600, 380, "e", 13).in("b+1.5").out("4-0.2");
        s.ln([[X - rh, y0 - 40], [X - rh, y1 + 60]], "red", 12, { dash: "26 20" }).in("c", "fade"); s.t(X - rh, y0 - 90, "as fast as the best fish", 58, { c: "r", w: 700 }).in("c+0.3").out("f-0.2"); s.t(X - rh, y0 - 90, "the event horizon", 72, { c: "r", w: 700 }).in("f");
        s.fish(X - rh, 530, 1, "#e0662a").in("c+0.8").fn((v, t) => { v.x += 3 * Math.sin(t * 14); });
        path(X - rh + 60, "d-2.2", 640);
        s.t(X / 2, 850, "water = {b:space}      best fish = {g:light}", 74, { bg: "paper", w: 1400 }).in("e");
      } },
    { k: "myth", night: true, tag: "A common mistake", chapter: "Not a vacuum cleaner",
      say: ["One thing films get wrong. A black hole does not suck everything in like a vacuum cleaner.", "Here is the Sun, and the Earth goes round it. Now [a!pop]swap the Sun for a black hole with the same mass.", "It would get dark and very cold here. But the Earth would [b!ding*0.6]keep going round, on the same path as before.", "From far away, a black hole pulls just like any other thing with that mass. To fall in, you have to come close."],
      draw: (s) => {
        s.sky(100, 2); const C0 = [960, 560], A = 620, B = 280, y = (d) => [C0[0] + A * Math.cos(d), C0[1] + B * Math.sin(d)]; s.ring(C0[0], C0[1], A, B, "rule", 5).in(0.2, "fade");
        s.sun(...C0, 120).out("a", 0.3); s.hole(C0[0], C0[1], 16, { disc: false }).in("a+0.1");
        s.t(960, 690, "the same mass, only 6 km wide", 56, { w: 900 }).in("a+0.8");
        s.earth(0, 0, 48).fn((v, t) => { [v.x, v.y] = y(t * 0.42 + 2.6); }); s.dot(0, 0, 50, "#060a18", { o: 0.62 }).in("a+0.9", "fade", 1).fn((v, t) => { [v.x, v.y] = y(t * 0.42 + 2.6); });
        s.t(960, 960, "Same pull, same path", 76, { c: "e" }).in("b");
      } },
    { k: "show", night: true, tag: "A small black hole", chapter: "Falling into a small one",
      say: ["So let us come close. First, a small black hole. It has the mass of ten Suns, and it is only sixty kilometres wide.", "You fall with your feet first. Your [f]feet are nearer than your head, so your feet are pulled [a!pop]harder.", "On Earth you never notice this. The difference is tiny. But here it grows and grows as you fall.", "About four thousand kilometres away, it is like hanging from a bar with [w!pop]ten times your own weight.", "And it only gets worse. You are [s!slide*0.6]pulled long, like dough, and squeezed thin.", "Scientists really do call this [n!pop]spaghettification. You would be gone long before you reached the edge."],
      draw: (s) => {
        s.sky(100, 3); s.hole(960, 1010, 60, { disc: false });
        const a = s.at("s"), g = (t) => { const k = Math.min(1, Math.max(0, (t - a) / 5)); return k * k * (3 - 2 * k); };
        s.astro(960, 380, 1.45).fn((v, t) => { v.y = 330 + 60 * Math.min(1, t / 60) + 95 * g(t); v.sy = 1 + 1.35 * g(t); v.sx = 1 - 0.62 * g(t); v.x = 960 + (g(t) > 0.02 ? 1.5 * Math.sin(t * 40) * (1 - g(t)) : 0); });
        const H = s.arr(1190, 250, 1190, 340, "b", 16).in("f+0.6").out("s"), Q = s.arr(1190, 460, 1190, 660, "r", 22).in("a").out("s"); const gr = s.lerp("3", 12, 0, 1); s.each((t) => { H.to[3] = 340 + 10 * gr(t); Q.to[3] = 640 + 170 * gr(t); });
        s.t(1450, 290, "head: smaller pull", 60, { c: "b", w: 480 }).in("f+0.8").out("s"); s.t(1450, 540, "feet: bigger pull", 60, { c: "r", w: 480 }).in("a+0.3").out("s");
        s.t(420, 400, "10 Suns", 84, { c: "g", w: 600 }).in("1+2.5"); s.t(420, 490, "60 km wide", 60, { w: 600 }).in("1+5");
        s.t(420, 680, "4,000 km away:\n{r:10 × your weight}", 64, { w: 640 }).in("w").out("n-0.2"); s.t(430, 690, "spaghettification", 92, { c: "r", w: 760 }).in("n");
      } },
    { k: "ask", night: true, chapter: "Small or giant?", tag: "Which one is safer?",
      say: ["Now a choice. On the left, a small [a!pop]black hole, with the mass of ten Suns.", "On the right, the [b!pop]giant in the middle of our own galaxy. It has the mass of four million Suns."], try: ["At which edge are you still in one piece? Take a few seconds."], wait: 6,
      hint: "how far is the edge from the centre?",
      draw: (s) => {
        s.sky(90, 4); s.panel(500, 520, 760, 660).in(0.2, "fade"); s.panel(1420, 520, 760, 660).in(0.2, "fade");
        s.hole(500, 450, 34, { disc: true }).in("a"); s.hole(1420, 450, 118, { disc: true }).in("b");
        s.t(500, 690, "10 Suns", 76, { c: "g", w: 700 }).in("a+0.3"); s.t(500, 775, "edge 30 km from the centre", 50, { w: 700 }).in("a+0.8"); s.t(1420, 690, "4 million Suns", 76, { c: "g", w: 700 }).in("b+0.3"); s.t(1420, 775, "edge 12 million km from the centre", 50, { w: 740 }).in("b+0.8");
      } },
    { k: "show", night: true, tag: "A giant black hole", chapter: "Falling into a giant one",
      say: ["The answer is the [a!ding]giant one.", "Its edge is twelve million kilometres from the centre. So your head and your feet are [b]almost equally far away, and they are pulled almost the same.", "The difference is about one [c!pop]ten-thousandth of your weight on Earth. You do not feel it.", "You drift over the edge. No [d!whoosh*0.4]bump, no flash, no sign.", "This is the first story. For you, crossing is quiet. You could be reading a book."],
      draw: (s) => {
        s.sky(100, 5); s.glow(1960, 620, 1150, [[0.8, "#ff9a4a", 0.35], [0.9, "#c8502a", 0.12], [1, "#c8502a", 0]]); s.dot(1960, 620, 880, "#000000"); const e = s.ring(1960, 620, 880, 880, "o", 8); e.in("a", "fade");
        const k = s.lerp("4", 9, 0, 1), x = (t) => 760 + 60 * Math.min(1, s.since("1")(t) / 25) + 600 * k(t); s.astro(0, 500, 1).fn((v, t) => { v.x = x(t); v.y = 520 + 8 * Math.sin(t); v.a = -80; });
        const p = [s.arr(0, 0, 1, 1, "b", 13).in("b").out("4"), s.arr(0, 0, 1, 1, "r", 13).in("b+0.5").out("4")]; s.each((t) => { p[0].to = [x(t) - 95, 390, x(t) + 45, 390]; p[1].to = [x(t) + 70, 390, x(t) + 211, 390]; });
        s.t(560, 300, "head and feet: the same pull", 58, { w: 900 }).in("b+0.8").out("4");
        s.t(560, 760, "difference: {g:1 / 10,000} of your weight", 58, { w: 1000 }).in("c").out("4");
        s.t(560, 780, "You feel nothing", 96, { c: "g", w: 900 }).in("d"); s.t(1560, 900, "inside", 64, { c: "q", w: 400 }).in("d"); s.t(700, 960, "outside", 64, { c: "q", w: 400 }).in("d");
      } },
    { k: "show", night: true, tag: "Your friend's story", chapter: "What your friend sees",
      say: ["Now the second story. Your [a]friend stays far away with a telescope, and you send a [b!pop]flash of light every second.", "Heavy things slow time down. We have measured it. Clocks in GPS satellites run a little faster than clocks on the ground, because gravity is weaker up there.", "Near a black hole the effect is huge. Your own clock says: [c]flash, flash, flash, one every second.", "But the light has to climb out, against the river. Your friend waits one second, then two, then ten, then an hour.", "The flash you send exactly at the edge [d!thud]never arrives."],
      draw: (s) => {
        s.sky(90, 6); s.ship(330, 330, 0.95); s.hole(1660, 330, 105); s.t(330, 200, "your friend", 50, { c: "q", w: 500 }).in("a");
        const S0 = s.at("b"), A = s.lerp("1", 45, 1150, 1500); s.astro(0, 330, 0.62, { hand: 1 }).fn((v, t) => { v.x = A(t); v.a = -80; });
        // flashes travel to the ship; the later ones are sent nearer to the edge and come through more slowly
        for (let i = 0; i < 26; i++) { const t0 = S0 + i * 1.6, slow = 1 + 0.02 * i ** 1.7; s.dot(0, 330, 11, "gold").fn((v, t) => { const u = t - t0, x = A(t0) - 70 - (520 / slow) * u; v.x = x; v.o = u > 0 && x > 520 ? Math.min(1, u * 6) : 0; }); }
        s.panel(960, 760, 1720, 480).in("2", "fade");
        s.t(150, 660, "You send", 58, { a: "left", w: 420, c: "g" }).in("c-1"); s.t(150, 860, "Your friend sees", 58, { a: "left", w: 460, c: "b" }).in("4-0.2");
        s.ln([[600, 660], [1760, 660]], "rule", 6).in("c-1"); s.ln([[600, 860], [1760, 860]], "rule", 6).in("4-0.2");
        const c = s.at("c"); for (let i = 0; i < 8; i++) s.dot(640 + i * 78, 660, 17, i < 7 ? "gold" : "r").in(`c+${(i * 0.55).toFixed(2)}`);
        const X = [640, 722, 824, 965, 1180, 1530]; X.forEach((x, i) => { s.dot(x, 860, 17, "gold").in(`4+${(0.4 + i * (0.5 + i * 0.28)).toFixed(2)}`); });
        s.t(1230, 740, "one every second", 46, { c: "q", w: 600 }).in("c+3.5"); s.t(1140, 940, "longer and longer gaps", 46, { c: "q", w: 700 }).in("4.end-1.5");
        s.dot(1186, 660, 17, "r").in("d"); s.t(1530, 660, "the flash at the edge", 48, { c: "r", w: 560, bg: "panel" }).in("5+0.4"); s.t(1660, 940, "never", 66, { c: "r", w: 300 }).in("d");
      } },
    { k: "show", night: true, tag: "Through the telescope", chapter: "Slower, redder, darker",
      say: ["So this is what your friend sees through the telescope.", "You move [a]slower and slower. Your waving hand almost stops.", "You turn [b]red, because the light loses energy on its way up, and tired light is red light.", "And you get [c]darker, because less and less of your light gets through.", "In the end you hang there, frozen just above the edge, until you [d]fade to black. Your friend never sees you go in."],
      draw: (s) => {
        s.dot(1120, 580, 430, "#070b1a", { st: "#aeb6c6", sw: 30 }); s.sky(0); for (let i = 0; i < 26; i++) { const a = i * 2.4, r = 60 + ((i * 97) % 340); s.dot(1120 + r * Math.cos(a), 580 + r * Math.sin(a), 2.4, "#ffffff", { o: 0.7 }); }
        s.ln(`M${1120 - 398} 700A1100 1100 0 0 1 ${1120 + 398} 700A414 414 0 0 1 ${1120 - 398} 700Z`, "o", 7, { fill: "#000000", o: 1 });
        const t0 = s.at("1"), y = (t) => 640 - 330 * Math.exp(-(t - t0) / 7), red = s.lerp("b-0.3", 5, 0, 1), dark = s.lerp("c", 11, 1, 0), rate = (t) => { let p = 0; const u = Math.max(0, t - t0); p = 5 * (1 - Math.exp(-u / 5)); return p; };
        s.astro(1120, 0, 0.72, { hand: 1 }).fn((v, t) => { v.y = Math.min(562, y(t)); v.a = 10 * Math.sin(rate(t) * 6); v.o = (1 - red(t)) * dark(t); });
        s.astro(1120, 0, 0.72, { hand: 1, c: "#c9402a", band: "#7d1f12" }).fn((v, t) => { v.y = Math.min(562, y(t)); v.a = 10 * Math.sin(rate(t) * 6); v.o = red(t) * dark(t); });
        s.steps(150, 380, [["a", "slower"], ["b", "{r:redder}"], ["c", "{q:darker}"]], { size: 92, gap: 150, w: 480 });
        s.t(330, 900, "you never cross", 72, { c: "b", w: 640 }).in("d");
      } },
    { k: "idea", night: true, tag: "Who is right?", chapter: "How both can be true",
      say: ["So did you fall in, or not? You did. You really are inside.", "Think of a traveller who sends [a!pop]letters home. The farther the road, the longer each letter takes.", "The last letter is still on its way, and the family thinks the traveller is still on the road. But the traveller [b!ding*0.6]arrived long ago.", "Your friend is not wrong. Your friend can only see the light that comes out, and that light is late.", "And no, while you fall, you do not see the whole [c]future of the universe go by. You reach the centre too soon for that."],
      draw: (s) => {
        s.sky(90, 7); s.panel(480, 520, 760, 600, "b").in(0.3, "fade"); s.panel(1440, 520, 760, 600, "g").in(0.3, "fade");
        s.t(480, 290, "Your friend", 62, { c: "b", w: 700 }).in(0.4); s.t(1440, 290, "You", 62, { c: "g", w: 700 }).in(0.4);
        s.ship(400, 480, 0.9).in(0.4); s.hole(1500, 510, 90).in(0.6); s.astro(1500, 512, 0.32).in("1+3");
        const L = [["a", 7], ["a+1.6", 13], ["a+3.2", 60]]; L.forEach(([r, d], i) => { const f = s.since(r); s.g(0, 0, (g) => { g.box(0, 0, 92, 62, "#fffdf7", { st: "#2b3350", sw: 5, r: 6 }); g.ln([[-42, -26], [0, 8], [42, -26]], "#2b3350", 5); }).fn((v, t) => { const k = Math.min(1, f(t) / d); v.x = 1300 - 720 * k; v.y = 600 + i * 14 - 60 * Math.sin(k * 3.14); v.o = f(t) > 0 && k < 1 ? 1 : 0; }); });
        s.t(480, 740, "“still on the road”", 60, { w: 700 }).in("3+1"); s.t(1440, 740, "arrived long ago", 60, { w: 700 }).in("b");
        s.t(960, 930, "The light is late. The trip is over.", 76, { c: "g" }).in("4+1").out("c-0.3"); s.t(960, 930, "You do {r:not} see the whole future go by", 68).in("c");
      } },
    { k: "show", night: true, tag: "Inside", chapter: "Inside the black hole",
      say: ["What is it like inside?", "Outside, you can send light in [a]every direction, and some of it gets away.", "Inside, the river is faster than light. Light that you aim [b]outward still moves inward. Every path leads to the centre.", "So the centre is not really a place in front of you. It is more like [c!pop]tomorrow. You can turn around, but you cannot turn away from tomorrow.", "In the giant black hole of our galaxy, that takes about [d!pop]one minute, at the most.", "Near the centre the pull tears you apart, here too. The giant one only made you wait."],
      draw: (s) => {
        s.sky(80, 8); const O = [1330, 540]; s.dot(...O, 330, "#000000", { st: "o", sw: 8 }); s.dot(...O, 12, "#ffffff"); 
        const burst = (x, y, ref, drift, c) => { for (let i = 0; i < 12; i++) { const a = i * 30 * Math.PI / 180, d = [Math.cos(a) * 125, Math.sin(a) * 125], q = [O[0] - x, O[1] - y], n = Math.hypot(...q), e = [d[0] + (q[0] / n) * drift, d[1] + (q[1] / n) * drift]; s.arr(x + e[0] * 0.12, y + e[1] * 0.12, x + e[0], y + e[1], c, 8).in(ref); } };
        burst(620, 300, "a", 20, "g"); s.t(620, 480, "outside", 54, { c: "q", w: 400 }).in("a"); burst(1130, 400, "b-1", 150, "r"); s.dot(620, 300, 14, "k").in("a"); s.dot(1130, 400, 14, "k").in("b-1");
        s.t(1450, 690, "inside", 54, { c: "q", w: 400 }).in("b-1");
        s.t(480, 680, "the centre is {g:a time},\nnot a place", 74, { w: 860 }).in("c"); s.t(480, 890, "about {r:1 minute} left", 74, { w: 860 }).in("d");
      } },
    { k: "show", tag: "The centre", chapter: "What nobody knows",
      say: ["And at the centre itself? If you ask Einstein's equations, they give you [a!pop]infinity. All the stuff, in no space at all.", "Most physicists do not believe that. When the answer is infinity, it usually means that the [b]theory has stopped working.", "To know more, we need a theory that joins [c]gravity with the physics of very [d]small things. We do not have it yet.", "So the honest answer is: [e!ding*0.6]nobody knows."],
      draw: (s) => {
        s.t(960, 330, "∞", 380, { c: "r" }).in("a").out("3-0.2"); s.t(960, 560, "infinitely dense?", 72).in("a+0.8").out("3-0.2"); s.t(960, 720, "a sign that the theory stops here", 68, { c: "q" }).in("b").out("3-0.2");
        s.box(560, 420, 620, 260, "blue", { t: "gravity", size: 84, r: 30 }).in("c"); s.box(1360, 420, 620, 260, "purple", { t: "the very small", size: 78, r: 30 }).in("d"); s.t(960, 415, "+", 130, { w: 200 }).in("d"); s.arr(960, 570, 960, 700, "ink", 14).in("d+0.8"); s.t(960, 800, "?", 230, { c: "r" }).in("d+1.2"); s.t(960, 980, "Nobody knows yet", 82).in("e");
      } },
    { k: "proof", night: true, name: "How do we know?", chapter: "How we know",
      say: ["Nobody has ever fallen into a black hole. So how can we know all this?", "In the middle of our galaxy, stars [a]race around something that we cannot see. It is four million times as heavy as the Sun.", "In 2015, detectors felt two black holes [b!roll*0.4]crash together. Space itself shook for a moment.", "And in 2019 we got the first [c!ding*0.6]picture: a bright ring, with a dark shadow in the middle.", "All three fit what Einstein's equations say about the outside. The [d]inside, nobody can check."],
      draw: (s) => {
        s.sky(60, 9); [360, 960, 1560].forEach((x, i) => { s.panel(x, 490, 560, 660).in(["2", "3", "4"][i], "fade"); });
        const f = s.since("2"); [[128, 52, 20, 3.2, "#9cc3ea"], [118, 72, 100, 4.6, "#ffd257"], [140, 40, -50, 7.4, "#ffffff"]].forEach(([A, B, w, T, c]) => { const e = Math.sqrt(1 - (B / A) ** 2), W = w * Math.PI / 180, at = (E) => { const x = A * (Math.cos(E) - e) * 0.95, y = B * Math.sin(E); return [360 + x * Math.cos(W) - y * Math.sin(W), 440 + x * Math.sin(W) + y * Math.cos(W)]; }; const P = []; for (let i = 0; i <= 60; i++) P.push(at(i * Math.PI / 30)); s.ln(P, "rule", 4).in("a", "fade"); s.dot(0, 0, 13, c).in("a").fn((v, t) => { const M = (2 * Math.PI * f(t)) / T; let E = M; for (let i = 0; i < 25; i++) E -= (E - e * Math.sin(E) - M) / (1 - e * Math.cos(E)); [v.x, v.y] = at(E); }); });
        s.t(360, 730, "stars race round\nnothing we can see", 48, { w: 520 }).in("a+0.5");
        const b = s.at("b"), m = b + 1.2, ang = (t) => (t < m ? 6 * (1 - Math.max(0, (m - t) / (m - s.at("3"))) ** 0.55) * 6.28 : 0), sep = (t) => (t < m ? 100 * Math.max(0, (m - t) / (m - s.at("3"))) ** 0.3 : 0);
        [0, 1].forEach((i) => s.dot(0, 0, 34, "#000000", { st: "o", sw: 6 }).in("3+0.2").fn((v, t) => { const a = ang(t) + i * Math.PI; v.x = 960 + sep(t) * Math.cos(a); v.y = 370 + sep(t) * 0.6 * Math.sin(a); v.s *= t > m ? 1.25 : 1; }));
        s.wave((x, t) => 590 - 46 * Math.exp(-(((x - 1080) / 60) ** 2) * (x > 1080 ? 4 : 0.35)) * Math.sin(((x - 720) / 26) ** 1.45), 720, 1200, "b", "b", 6, 260); s.t(960, 730, "2015: two black holes\ncrash together", 48, { w: 520 }).in("b+0.6");
        s.g(1560, 420, (g) => { g.glow(0, 0, 230, [[0.32, "#2a0d05", 0.9], [0.5, "#ff9a3c", 0.95], [0.62, "#ff7a2c", 0.8], [1, "#c8401a", 0]]); g.glow(-10, 74, 120, [[0, "#ffe9b0", 0.95], [1, "#ffb050", 0]]); g.dot(0, -4, 78, "#140603", { o: 0.93 }); }).in("c", "fade", 1); s.t(1560, 730, "2019: the first picture\n(our drawing of it)", 48, { w: 540 }).in("c+0.6");
        s.t(960, 920, "The outside: tested.   The inside: {r:nobody can look.}", 66).in("d");
      } },
    { k: "end", night: true, chapter: "The short answer",
      say: ["So, what happens if you fall into a black hole?", "If it is [a!pop]small, it tears you apart before you reach the edge.", "If it is [b!pop]giant, you cross the edge and feel nothing. About a minute later, it is over.", "Your friend sees you [c!pop]slow down, turn red and fade, and never sees you cross.", "And at the [d!pop]centre, our best theory stops.", "Do not worry. The nearest black holes we know of are more than a thousand light years away.", "Now tell me in the comments. Which one would you choose, the small one or the giant?"],
      draw: (s) => {
        s.sky(100, 10); s.hole(1490, 520, 150); const f = s.lerp("1", 40, 0, 1); s.astro(1130, 330, 0.7, { hand: 1 }).fn((v, t) => { v.x = 1110 + 60 * f(t); v.y = 300 + 60 * f(t) + 6 * Math.sin(t); v.a = 15 * Math.sin(t * 0.5); });
        [["a", "Small: {r:torn apart} before the edge"], ["b", "Giant: you cross and {g:feel nothing}"], ["c", "Your friend sees you {b:freeze and fade}"], ["d", "The centre: {q:nobody knows}"]].forEach(([r, w], i) => s.t(130, 270 + i * 140, `${i + 1}   ${w}`, 62, { a: "left", w: 1000 }).in(r));
        s.t(960, 900, "Small or giant? Which one would you choose?", 72, { c: "g" }).in("7+1.5");
      } },
  ],
});
