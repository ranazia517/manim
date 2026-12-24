// M1: Numbers from the ground up
lesson({
  id: "M1.1", yt: "Why 720 Beats 702: Place Value From Zero",
  about: "Three digit cards, 2, 0 and 7. Which is the largest three-digit number they can make, and which is the smallest? The answer needs only one idea, place value, and it has a trap in it.",
  learn: ["What a number is, and what a digit is", "Ones, tens and hundreds, built from sticks", "How to build the largest and the smallest number from given digits"],
  tags: ["place value", "digits", "largest and smallest number"],
  thumb: { scene: 0, at: "g+1", words: "Largest? Smallest?", col: "#c8381a" },
  scenes: [
    { k: "puzzle", say: [
      "Hello, and welcome to the very first step on the road to the math olympiad. You do not need to know anything yet. We start from zero, with a puzzle.",
      "Here are three cards. A [a!pop]two, a [b!pop]zero, and a [c!pop]seven.",
      "Put the three cards side by side, and you get a three-digit number. For example, two, [e!whoosh]seven, zero. Two hundred and seventy.",
      "Now the question. [g!ding]What is the largest three-digit number you can make? And what is the [h!ding]smallest?"],
      try: ["Stop the video if you like, and try it. Guess first, a wrong guess is fine.", "Here is a small hint. Which of the three places is worth the most?"], hint: "which place is worth the most?",
      draw: (s) => {
        s.t(960, 230, "Welcome to the olympiad road", 92).in("1").out("a-0.3");
        s.ln("M200 860C500 760 620 960 900 820S1300 560 1700 420", "gold", 22, {}).in(1.2, "draw", 5).out("a-0.3");
        s.kid(330, 800, 1.3, "noor", (t) => ({ mood: "open", rh: s.K.wave(1) })).out("a-0.3");
        s.prop(1700, 420, "flag", 1.3).in("1+4").out("a-0.3");
        s.t(250, 940, "you are here", 52, { c: "q" }).in("1+1").out("a-0.3"); s.t(1560, 560, "olympiad", 60, { c: "r" }).in("1+4.4").out("a-0.3");
        const [a, b, c] = s.cards(960, 470, ["2", "0", "7"], 260);
        a.in("a"); b.in("b").mv("e", 1259, 470); c.in("c").mv("e", 960, 470); 
        s.t(960, 740, "two hundred and seventy", 70, { c: "q" }).in("e+1.4").out("4");
        s.t(560, 780, "{r:Largest} three-digit number: ?", 66).in("g"); s.t(1390, 780, "{b:Smallest}: ?", 66).in("h");
      } },
    { k: "idea", name: "What each place is worth", say: [
      "First, what is a number? It answers the question: how many? Here are some [a]sticks. How many are there?",
      "Counting them one by one is slow. So people had a clever idea. Tie [b!whoosh]ten sticks into one bundle. Now we see it at once. Two bundles, and four left over. Twenty-four.",
      "When we write it, the [c!pop]two counts bundles of ten, and the [d!pop]four counts single sticks.",
      "Two and four are called digits. There are only ten digits, zero to nine, and with them we can write every number in the world.",
      "Ten bundles of ten make a big bundle, [e!ding]one hundred. So a three-digit number has three places: [f]hundreds, [g]tens, and [h]ones.",
      "Look what happens to the digit seven when it moves. In the ones place it is worth [i!pop]seven. In the tens place, [j!pop]seventy. In the hundreds place, [k!pop]seven hundred.",
      "The same digit, but each step to the left makes it worth ten times more. That is place value."],
      draw: (s) => {
        // 24 loose sticks that gather into two bundles of ten and four singles
        const g = s.g(0, 0, (q) => { for (let i = 0; i < 24; i++) { const n = q.prop(260 + (i % 12) * 126, 330 + Math.floor(i / 12) * 260, "stick", 0.8); n.a = ((i * 37) % 50) - 25; n.in("a+" + (i * 0.04).toFixed(2)); const h = Math.floor(i / 10); n.mv("b+" + (0.03 * i).toFixed(2), h < 2 ? 420 + h * 380 + (i % 10) * 15 - 68 : 1180 + (i - 20) * 90, 440, 1).rot("b", -n.a, 1); } });
        g.out("5-0.3");
        for (const i of [0, 1]) s.box(420 + i * 380, 440, 180, 40, "red", { r: 10 }).in("b+1.6").out("5-0.3");
        s.t(610, 640, "2 bundles of ten", 60, { c: "b" }).in("b+2").out("5-0.3"); s.t(1320, 640, "4 single sticks", 60, { c: "g" }).in("b+2.6").out("5-0.3");
        s.t(850, 810, "2", 210, { c: "b" }).in("c", "pop").out("5-0.3"); s.t(975, 810, "4", 210, { c: "g" }).in("d", "pop").out("5-0.3");
        s.t(960, 985, "digits: 0 1 2 3 4 5 6 7 8 9", 60, { c: "q" }).in("4").out("5-0.3");
        // the hundred square and the three places
        s.grid(960, 470, 10, 10, 56, "green").in("5", "fill", 2.5).out("f"); s.t(960, 830, "10 bundles of ten = 100", 70).in("e").out("f");
        const X = [560, 960, 1360], W = [["Hundreds", "e"], ["Tens", "b"], ["Ones", "g"]], M = ["f", "g", "h"];
        X.forEach((x, i) => { s.box(x, 520, 370, 420, i % 2 ? "#fbf7ee" : "#efe7d6", { st: "rule", r: 6 }).in(M[i], "fade"); s.t(x, 250, W[i][0], 72, { c: W[i][1] }).in(M[i]); });
        s.t(1360, 520, "7", 330, { c: "r" }).in("i-0.6", "pop").mv("j-0.6", 960, 520).mv("k-0.6", 560, 520);
        s.t(1360, 830, "7", 100, { c: "r" }).in("i"); s.t(960, 830, "70", 100, { c: "r" }).in("j"); s.t(560, 830, "700", 100, { c: "r" }).in("k");
        s.arr(1250, 950, 1070, 950, "gold", 12).in("7+1"); s.arr(850, 950, 670, 950, "gold", 12).in("7+1.6"); s.t(1160, 1005, "× 10", 56, { c: "g" }).in("7+1"); s.t(760, 1005, "× 10", 56, { c: "g" }).in("7+1.6");
      } },
    { k: "solve", say: [
      "Back to the cards. Let us build the largest number. The hundreds place is worth the most, so the biggest digit goes there. [a!whoosh]Seven.",
      "Next, the tens place. We have two and zero left, and two is bigger. So [b!whoosh]two goes in the tens, and [c!whoosh]zero goes in the ones.",
      "Seven hundred and [d!ding]twenty. Nothing can beat it, because any other number starts with a smaller digit, or has a smaller digit in the tens. That is how olympiad children think: not only the answer, but also why nothing else can win.",
      "Now the smallest. This time we want the smallest digit in the hundreds. The smallest is [e!whoosh]zero.",
      "But look: zero, two, seven is just twenty-seven. That has only [f!oops]two digits, and we need three. A number cannot start with zero.",
      "So the hundreds place gets the next smallest digit, [g!whoosh]two. Now zero is allowed, so it goes in the [h!whoosh]tens, and [i!whoosh]seven takes the ones.",
      "Two hundred and [j!ding]seven. So the largest is seven hundred and twenty, and the smallest is two hundred and seven."],
      draw: (s) => {
        const X = [660, 960, 1260], N = ["Hundreds", "Tens", "Ones"];
        X.forEach((x, i) => { s.box(x, 430, 270, 320, "#fbf7ee", { st: "rule", r: 20 }).in("1", "fade"); s.t(x, 225, N[i], 60, { c: ["e", "b", "g"][i] }).in("1"); });
        const Y = 790, card = (v, x) => s.box(x, Y, 190, 220, "#fffdf7", { st: "gold", sw: 8, t: v, size: 150, tc: "k", r: 20 });
        const two = card("2", 660).in("1", "pop"), zero = card("0", 960).in("1+0.15", "pop"), seven = card("7", 1260).in("1+0.3", "pop");
        seven.mv("a", 660, 430); two.mv("b", 960, 430); zero.mv("c", 1260, 430);
        s.t(1640, 430, "720", 120, { c: "r" }).in("d", "pop").mv("4", 360, 960).sc("4", 0.7); s.t(1640, 330, "largest", 56, { c: "r" }).in("d").mv("4", 180, 960).out("7.end+5");
        two.mv("4", 660, Y); zero.mv("4", 960, Y); seven.mv("4", 1260, Y);
        zero.mv("e", 660, 430).shk("f").mv("6", 960, Y); s.t(960, 640, "{x:027} = 27, only two digits", 64, { c: "r" }).in("f").out("6");
        two.mv("g", 660, 430); zero.mv("h", 960, 430); seven.mv("i", 1260, 430);
        s.t(1640, 430, "207", 120, { c: "b" }).in("j", "pop"); s.t(1640, 330, "smallest", 56, { c: "b" }).in("j");
        s.stars("j", 1640, 430);
      } },
    { k: "trap", say: [
      "Here is the trap. Many people answer zero, two, seven for the smallest number. The zero looks so small that it jumps to the front. Easy to do, and everyone does it once.",
      "But the question said [a]three-digit number. In a contest, every word of the question is there for a reason. Read it [b!ding]twice."],
      draw: (s) => {
        const c = s.cards(960, 380, ["0", "2", "7"], 220); c.forEach((n, i) => n.in("1+" + i * 0.2)); s.no(1500, 380, 2).in("1+3.2", "draw", 0.6);
        s.t(960, 660, "the smallest {r:{@a:three-digit}} number", 92).in("2"); s.ln([[815, 715], [1205, 715]], "red", 10).in("a+0.4");
        s.t(960, 850, "Read the question twice.", 80, { c: "p" }).in("b");
      } },
  ],
  turn: [
    ["Digits 5, 1, 8: what is the largest three-digit number?", "Use the digits five, one and eight once each. What is the largest number?", "851"],
    ["Digits 4, 0, 9, 3: what is the smallest four-digit number?", "Use four, zero, nine and three. What is the smallest four-digit number?", "3049 (0 cannot stand in front, so 3 goes first, then 0)"],
    ["The digits of a two-digit number add up to 11. Swap them, and the number grows by 27. Find it.", "The two digits of a number add up to eleven. If you swap them, the number grows by twenty-seven. What is the number?", "47 (74 − 47 = 27, and 4 + 7 = 11)"],
  ],
  next: ["Adding in your head", "Next time: how to add all the numbers from one to ten without adding one at a time."],
});
lesson({
  id: "M1.2", yt: "Add 1 to 10 in Five Seconds", card: "Adding in your head",
  about: "One plus two plus three, all the way to ten. Adding one at a time is slow. Pairs of numbers make it quick, and a picture of two staircases shows why it always works.",
  learn: ["Making tens: the quickest way to add", "Taking away as a distance on the number line", "Adding a long row of numbers by pairing them"],
  tags: ["mental math", "making ten", "sum of 1 to 10", "gauss trick"], thumb: { scene: 0, at: "2.end", words: "Add them all, fast!", col: "#c8381a" },
  scenes: [
    { k: "puzzle", say: [
      "Look at these blocks. [a!pop]One, then two, then three, and so on, up to ten. They make a staircase.",
      "How many blocks are there altogether? One plus two plus three, all the way up to [b!ding]ten.",
      "You could count every block, or add one number after another. That works, but it is slow, and it is easy to slip. Can you find a [c]quicker way?"],
      try: ["Take a moment and try it now.", "A small hint. You do not have to add the numbers in the order they are written. Look for two numbers that go well together."], hint: "look for numbers that go well together",
      draw: (s) => {
        for (let i = 1; i <= 10; i++) { s.grid(480 + i * 88, 700 - i * 30, 1, i, 60, ["blue", "red", "gold", "green", "purple"][i % 5]).in("a+" + (i * 0.35).toFixed(2), "fill", 0.4); s.t(480 + i * 88, 760, i, 50, { c: "q" }).in("a+" + (i * 0.35).toFixed(2)); }
        s.t(960, 850, "1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10 = {r:?}", 70).in("2");
        s.kid(230, 880, 1.2, "sami", (t) => ({ mood: "hmm", look: [0.8, -0.4] }));
      } },
    { k: "idea", name: "Making tens", say: [
      "Here is the secret of quick adding. Ten is a friendly number. So we look for [a]tens.",
      "Take eight plus five. Eight needs [b!whoosh]two more to become ten. So we borrow two from the five. Now it is ten plus three. [c!ding]Thirteen.",
      "The number of dots did not change. We only moved them. That is why it is allowed.",
      "These are the pairs that make ten. [d!tick]One and nine. [e!tick]Two and eight. [f!tick]Three and seven. [g!tick]Four and six. [h!tick]Five and five. Learn them like the names of your friends.",
      "Taking away can be quick too. What is fifty-two take away thirty-eight? Think of it as a [i]distance. How far is it from thirty-eight to fifty-two?",
      "From thirty-eight, [j!boing]two steps bring us to forty. Then ten more to [k!boing]fifty. Then [l!boing]two more. Two, ten and two make [m!ding]fourteen."],
      draw: (s) => {
        s.t(960, 220, "8 + 5", 110).in("2").out("4-0.3"); 
        const g = s.g(0, 0, (q) => { for (const [ox, c] of [[560, "ink"], [1360, "ink"]]) for (let i = 0; i < 10; i++) q.box(ox + ((i % 5) - 2) * 110, 440 + Math.floor(i / 5) * 110, 104, 104, "#fffdf7", { st: "rule", r: 8, sw: 5 });
          for (let i = 0; i < 8; i++) q.dot(560 + ((i % 5) - 2) * 110, 440 + Math.floor(i / 5) * 110, 38, "blue").in("2+" + (i * 0.08).toFixed(2));
          for (let i = 0; i < 5; i++) { const n = q.dot(1360 + (i - 2) * 110, 440, 38, "red").in("2+" + (0.8 + i * 0.08).toFixed(2)); if (i < 2) n.mv("b+" + i * 0.3, 560 + (i + 1) * 110, 550, 1.2); } }).in("2", "fade").out("4-0.3");
        s.t(560, 690, "8", 90, { c: "b" }).in("2+0.5").out("b+1"); s.t(1360, 690, "5", 90, { c: "r" }).in("2+1").out("b+1"); s.t(560, 690, "10", 90, { c: "b" }).in("b+1.6").out("4-0.3"); s.t(1360, 690, "3", 90, { c: "r" }).in("b+1.6").out("4-0.3");
        s.t(960, 850, "10 + 3 = 13", 110, { c: "e" }).in("c").out("4-0.3");
        s.t(960, 130, "Pairs that make 10", 64, { c: "p" }).in("4").out("5-0.3"); ["d", "e", "f", "g", "h"].forEach((m, i) => { const y = 250 + i * 140; s.bar(460, y, [[(i + 1) * 100, i + 1, "red"], [(9 - i) * 100, 9 - i, "blue"]], 110).forEach((b) => b.in(m).out("5-0.3")); s.t(1540, y, "= 10", 70, { c: "q" }).in(m).out("5-0.3"); });
        s.t(960, 230, "52 − 38", 110).in("5"); const L = s.nl(260, 1660, 620, 36, 54, { step: 2 }); L.in("i"); s.dot(L.X(38), 620, 20, "blue").in("i+0.6"); s.dot(L.X(52), 620, 20, "red").in("i+1.4");
        L.jump("j", 38, 40, "2", "red", 60); L.jump("k", 40, 50, "10", "blue", 160); L.jump("l", 50, 52, "2", "red", 60);
        s.t(960, 860, "2 + 10 + 2 = {e:14}", 100).in("m");
      } },
    { k: "solve", say: [
      "Back to our staircase. Let us hunt for tens. [a!pop]One and nine. [b!pop]Two and eight. [c!pop]Three and seven. [d!pop]Four and six. Four tens so far.",
      "The [e!pop]ten itself makes five tens. That is fifty. And the [f!pop]five is left alone. Fifty and five make [g!ding]fifty-five.",
      "Now I will show you an even stronger way, because it works for any staircase, however tall.",
      "Take a second staircase, just the same. Turn it upside down, and [h!whoosh]push the two together.",
      "They make a perfect rectangle. It is [i]ten blocks wide. And how high? One and ten make [j]eleven. Two and nine make eleven. Every column is eleven high.",
      "So the rectangle has ten times eleven blocks, which is [k]one hundred and ten. Our staircase is exactly [l!ding]half of it. Fifty-five again.",
      "Two different roads, and the same answer. That is how you check yourself in a contest."],
      draw: (s) => {
        const x = (n) => 330 + (n - 1) * 140, P = { 1: "a", 9: "a", 2: "b", 8: "b", 3: "c", 7: "c", 4: "d", 6: "d", 10: "e", 5: "f" }, Cc = { a: "red", b: "blue", c: "green", d: "purple", e: "gold", f: "orange" };
        for (let n = 1; n <= 10; n++) s.box(x(n), 420, 118, 118, "#fffdf7", { st: "rule", t: n, size: 70, tc: "k" }).in("1", "fade").out("3-0.3"), s.box(x(n), 420, 118, 118, Cc[P[n]], { t: n, size: 70 }).in(P[n]).out("3-0.3");
        [[1, 9, "a", 150], [2, 8, "b", 118], [3, 7, "c", 86], [4, 6, "d", 54]].forEach(([a, b, m, h]) => s.ln(`M${x(a)} 355Q${(x(a) + x(b)) / 2} ${355 - h * 1.7} ${x(b)} 355`, Cc[m], 9).in(m, "draw").out("3-0.3"));
        s.t(960, 650, "{@a:10} {@b:+ 10} {@c:+ 10} {@d:+ 10} {@e:+ 10} {@f:+ 5}", 100).in("1").out("3-0.3"); s.t(960, 810, "= 55", 120, { c: "e" }).in("g", "pop").out("3-0.3");
        const z = 62, ox = 420, oy = 900; 
        for (let i = 0; i < 10; i++) { const X = ox + i * z; s.grid(X, oy - ((i + 1) * z) / 2, 1, i + 1, z, "blue").in("3+" + (i * 0.1).toFixed(1), "fill", 0.3); s.grid(X + 700, oy - 11 * z + ((10 - i) * z) / 2, 1, 10 - i, z, "red").in("4+" + (i * 0.1).toFixed(1), "fill", 0.3).mv("h", X, oy - 11 * z + ((10 - i) * z) / 2, 1.4); }
        s.brace(ox - 31, ox + 9 * z + 31, 912, "10", { size: 56 }).in("i"); s.t(ox - 90, oy - 5.5 * z, "11", 64, { c: "q" }).in("j");
        s.t(1420, 350, "10 × 11 = 110", 84).in("k"); s.t(1420, 500, "half of 110", 74, { c: "b" }).in("l-1"); s.t(1420, 640, "= 55", 130, { c: "e" }).in("l", "pop"); s.stars("l", 1420, 640);
      } },
    { k: "more", say: [
      "One more, straight from the style of a real contest. Add thirty-seven, forty-eight, sixty-three and fifty-two. Do not start from the left. [a]Look first.",
      "Look at the last digits. Seven and three make ten. So thirty-seven goes with [b!pop]sixty-three. That is one hundred.",
      "Eight and two make ten. Forty-eight goes with [c!pop]fifty-two. That is another hundred. The answer is [d!ding]two hundred.",
      "And here is a cousin of this trick. Ninety-nine plus ninety-nine plus ninety-nine. Each one is a hundred with one missing. Three hundred, take away [e!pop]three. [f!ding]Two hundred and ninety-seven."],
      draw: (s) => { const v = ["37", "48", "63", "52"], b = v.map((t, i) => s.box(480 + i * 320, 300, 240, 170, "#fffdf7", { st: "gold", t, tc: "k", size: 110, r: 20 }).in("1+" + i * 0.6)); [0, 1, 2].forEach((i) => s.t(640 + i * 320, 300, "+", 90, { c: "q" }).in("1+" + i * 0.6));
        [[0, 2, "b", "red", 1], [1, 3, "c", "blue", -1]].forEach(([i, j, m, c, d]) => { s.box(480 + i * 320, 300, 240, 170, c, { t: v[i], size: 110, r: 20 }).in(m); s.box(480 + j * 320, 300, 240, 170, c, { t: v[j], size: 110, r: 20 }).in(m); s.ln(`M${480 + i * 320} ${300 + d * -95}Q${800 + i * 320} ${300 - d * 230} ${480 + j * 320} ${300 - d * 95}`, c, 10).in(m); });
        s.t(960, 560, "{@b:{r:100}} {@c:+ {b:100}} {@d:= {e:200}}", 110).in("b"); s.t(960, 750, "99 + 99 + 99", 100).in("4"); s.t(960, 900, "300 − 3 {@f:= {e:297}}", 100).in("e"); } },
    { k: "trap", say: [
      "Now the trap. When you pair numbers, look carefully for one that has [a!oops]no partner.",
      "From one to nine, the five stands alone in the middle. Forget it, and your answer is five too small. Count it twice, and you are five too big. So after pairing, always ask: is anyone [b]left alone?"],
      draw: (s) => { const x = (n) => 480 + (n - 1) * 120; for (let n = 1; n <= 9; n++) { const b = s.box(x(n), 480, 104, 104, n === 5 ? "red" : "blue", { t: n, size: 64 }).in("1+" + n * 0.08); if (n === 5) b.pulse("a", 0.5).hop("a", 70).hop("b", 70); } for (let i = 1; i < 5; i++) s.ln(`M${x(i)} 420Q960 ${420 - (5 - i) * 85} ${x(10 - i)} 420`, "gold", 8).in("1+" + (1 + i * 0.3)); s.t(960, 700, "5 has no partner", 80, { c: "r" }).in("a+0.4"); s.t(960, 850, "Is anyone left alone?", 80, { c: "p" }).in("b"); } },
  ],
  turn: [["8 + 7 + 2 + 3 = ?   Look for tens first.", "Eight plus seven plus two plus three. Look for tens.", "20 (8 + 2 and 7 + 3)"], ["1 + 2 + 3 + ... + 20 = ?", "Add all the numbers from one to twenty.", "210 (half of 20 × 21)"], ["1 + 3 + 5 + 7 + ... + 19 = ?", "Add only the odd numbers, one, three, five, and so on, up to nineteen.", "100 (five pairs of 20)"]],
  next: ["Multiplication as a rectangle", "Next time, we multiply seventeen by thirteen with a pair of scissors."],
});
lesson({
  id: "M1.3", yt: "17 × 13 Without a Calculator: Cut the Rectangle", card: "Multiplication as a rectangle",
  about: "Seventeen rows of thirteen. Cut the rectangle into four easy pieces, add them, and big multiplications fit in your head.",
  learn: ["Multiplication counts the squares of a rectangle", "Why 3 × 5 and 5 × 3 are the same", "Splitting a hard multiplication into easy pieces"],
  tags: ["multiplication", "area model", "mental math"], thumb: { scene: 2, at: "e", words: "17 × 13 = ?", col: "#1f5fa8" },
  scenes: [
    { k: "puzzle", say: [
      "A garden is a rectangle. It has [a!pop]seventeen rows, and in every row there are thirteen flowers.",
      "How many flowers grow in the garden? That is seventeen times [b!ding]thirteen.",
      "You have no calculator, and no paper. Is there a way to do it in your [c]head?"],
      try: ["Try it now, with any method you know.", "Here is a hint. Seventeen is ten and seven. Thirteen is ten and three. And ten is easy to multiply by."], hint: "17 = 10 + 7 and 13 = 10 + 3",
      draw: (s) => { s.grid(700, 520, 13, 17, 44, "red", { dots: true }).in("a", "fill", 3); s.t(700, 95, "13 flowers in a row", 56, { c: "b" }).in("a+2"); s.t(300, 520, "17 rows", 56, { c: "g" }).in("a+1"); s.t(1420, 430, "17 × 13 = {r:?}", 120).in("b"); s.kid(1420, 890, 1.2, "noor", (t) => ({ mood: "hmm", look: [-0.8, -0.3] })); } },
    { k: "idea", name: "Counting a rectangle", say: [
      "What does multiplying mean? Three times five means three rows with five in each row. [a!pop]Five, [b!pop]ten, [c!pop]fifteen.",
      "Now turn the rectangle on its side. It becomes [d!whoosh]five rows of three. No square was added, and none was lost. So five times three is also fifteen.",
      "This is always true. You may swap the two numbers, whenever it helps you.",
      "Here comes the big idea. You may also [e!whoosh]cut the rectangle. Look at six times fourteen. Fourteen is a bit hard, so cut it into [f]ten and [g]four.",
      "The left piece is six times ten, [h!pop]sixty. The right piece is six times four, [i!pop]twenty-four. Together they make [j!ding]eighty-four.",
      "We changed one hard question into two easy questions. Remember this trick. Problem solvers use it every single day."],
      draw: (s) => {
        const z = 110, R3 = s.g(960, 480, (q) => { ["a", "b", "c"].forEach((m, j) => q.grid(0, (j - 1) * z, 5, 1, z, ["blue", "red", "gold"][j]).in(m, "fill", 0.5)); }); R3.rot("d", 90, 1.2).out("4-0.3");
        s.t(960, 850, "{@c:3 × 5 = 15} {@d+1:= 5 × 3}", 100).in("1").out("4-0.3");
        s.t(960, 190, "6 × 14", 110).in("4"); const w = 76; s.grid(960 - 2 * w, 510, 10, 6, w, "blue").in("4+0.3", "fill", 1).mv("e+0.2", 960 - 2 * w - 40, 510); s.grid(960 + 5 * w, 510, 4, 6, w, "red").in("4+0.8", "fill", 0.6).mv("e+0.2", 960 + 5 * w + 40, 510);
        s.t(768, 790, "10", 70, { c: "b" }).in("f"); s.t(1380, 790, "4", 70, { c: "r" }).in("g"); s.t(300, 510, "6", 70, { c: "q" }).in("f");
        s.t(768, 510, "60", 130, { c: "w", bg: "#174a84" }).in("h", "pop"); s.t(1380, 510, "24", 110, { c: "w", bg: "#982a14" }).in("i", "pop"); s.t(960, 930, "60 + 24 = {e:84}", 100).in("j");
      } },
    { k: "solve", say: [
      "Now the garden. It is seventeen by thirteen. Cut the long side into [a!whoosh]ten and seven. Cut the short side into [b!whoosh]ten and three. We get four pieces.",
      "The big piece is ten times ten. That is [c!pop]one hundred.",
      "The piece beside it is ten times three, which is [d!pop]thirty.",
      "Below, seven times ten is [e!pop]seventy.",
      "And in the corner sits the little piece, seven times three. That is [f!pop]twenty-one.",
      "Now add them up. One hundred and thirty is one hundred thirty. Plus seventy is [g!tick]two hundred. Plus twenty-one is [h!ding]two hundred and twenty-one.",
      "Seventeen times thirteen is two hundred and twenty-one. And you could do that in your head, because each piece was easy. Notice that I added in a friendly order. Thirty and seventy first, because they make a hundred."],
      draw: (s) => {
        const z = 46, x0 = 300, y0 = 170, pc = [[0, 0, 10, 10, "blue", "c", "100", 120], [10, 0, 3, 10, "red", "d", "30", 74], [0, 10, 10, 7, "green", "e", "70", 110], [10, 10, 3, 7, "gold", "f", "21", 74]];
        pc.forEach(([i, j, w, h, c, m, v, sz]) => { const cx = x0 + (i + w / 2) * z, cy = y0 + (j + h / 2) * z, g = s.grid(cx, cy, w, h, z, "#b9c6d6", { gap: 4 }).in("1", "fill", 0.8).color(m, c); g.mv("a", cx, cy + (j ? 30 : 0)).mv("b", cx + (i ? 30 : 0), cy + (j ? 30 : 0)); s.t(cx + (i ? 30 : 0), cy + (j ? 30 : 0), v, sz * 0.8, { c: "w", bg: ["#174a84", "#982a14", "#3d7530", "#a87708"][pc.findIndex((q) => q[5] === m)] }).in(m, "pop"); });
        s.t(250, 400, "10", 60, { c: "q" }).in("a"); s.t(250, 820, "7", 60, { c: "q" }).in("a"); s.t(530, 135, "10", 60, { c: "q" }).in("b"); s.t(860, 135, "3", 60, { c: "q" }).in("b");
        s.steps(1080, 250, [["c", "10 × 10 = {b:100}"], ["d", "10 × 3 = {r:30}"], ["e", "7 × 10 = {e:70}"], ["f", "7 × 3 = {g:21}"]], { size: 74, gap: 110 });
        s.t(1080, 720, "100 + 30 + 70 + 21", 74, { a: "left", w: 800 }).in("6"); s.t(1080, 860, "17 × 13 = {r:221}", 104, { a: "left", w: 800 }).in("h"); s.stars("h", 1600, 860);
      } },
    { k: "more", say: [
      "One more. What is [a!pop]ninety-eight times six? You could cut ninety-eight into ninety and eight. That works. But look for something nicer.",
      "Ninety-eight is almost [b]one hundred. So draw a rectangle that is a little too big, one hundred by six. That is [c!pop]six hundred.",
      "Then cut away the [d!whoosh]strip that is too much. The strip is two wide and six high, so it has twelve squares.",
      "Six hundred take away twelve is [e!ding]five hundred and eighty-eight.",
      "So cutting is not the only trick. Sometimes you make the rectangle bigger first, and then take a piece away. Always look for the friendliest number nearby."],
      draw: (s) => { s.t(960, 210, "98 × 6", 120).in("a-0.3"); s.box(900, 480, 1176, 280, "blue", { r: 4 }).in("2", "fade"); const p = s.box(1500, 480, 24, 280, "red", { r: 2 }).in("b", "fade").mv("d", 1640, 480); s.t(960, 690, "100", 70, { c: "q" }).in("b"); s.t(230, 480, "6", 80, { c: "q" }).in("2"); s.t(900, 480, "100 × 6 = 600", 100, { c: "w" }).in("c").out("d"); s.t(900, 480, "98 × 6", 100, { c: "w" }).in("d+0.4"); s.t(1640, 690, "2 × 6 = 12", 60, { c: "r" }).in("d+0.6"); s.t(960, 850, "600 − 12 = {e:588}", 120).in("e-1"); } },
    { k: "trap", say: [
      "Here is a trap that catches many people. They say: ten times ten is a hundred, seven times three is twenty-one, so the answer is [a!oops]one hundred and twenty-one.",
      "Look at the picture. They forgot [b]two whole pieces of the garden. When you cut both sides, there are always [c!ding]four pieces, not two. Draw the rectangle, and you will never forget one."],
      draw: (s) => { const pc = [[600, 360, 400, 400, "blue", "100", 0], [890, 360, 150, 400, "none", "30 ?", 1], [600, 730, 400, 300, "none", "70 ?", 1], [890, 730, 150, 300, "gold", "21", 0]]; pc.forEach(([x, y, w, h, c, t, miss]) => { s.box(x, y, w, h, c === "none" ? "#efe7d6" : c, { st: miss ? "rule" : c, t: miss ? "" : t, size: 80, r: 6 }).in("1", "fade"); if (miss) s.t(x, y, t, 56, { c: "r" }).in("b"), s.box(x, y, w, h, "red", { o: 0.12, st: "red", r: 6, sw: 8 }).in("b"); }); s.t(1420, 400, "100 + 21 = 121", 90).in("a-0.8"); s.no(1420, 530, 1.2).in("a+0.8"); s.t(1420, 680, "4 pieces, not 2", 90, { c: "p" }).in("c"); } },
  ],
  turn: [["14 × 6 = ?   Cut 14 into 10 and 4.", "Fourteen times six. Cut the fourteen into ten and four.", "84 (60 + 24)"], ["23 × 15 = ?", "Twenty-three times fifteen. Four pieces again.", "345 (200 + 100 + 30 + 15)"], ["Which is larger, 20 × 20 or 19 × 21, and by how much?", "Which is larger, twenty times twenty, or nineteen times twenty-one? And by how much?", "20 × 20 = 400 is larger than 19 × 21 = 399, by exactly 1"]],
  next: ["Division and what is left over", "Next time we share one hundred sweets, and we look at what is left over."],
});
lesson({
  id: "M1.4", yt: "100 Sweets, 7 Children: What Is Left Over?", card: "Division and what is left over",
  about: "Share 100 sweets fairly among 7 children. How many does each get, and how many are left? The leftovers, called the remainder, turn out to be one of the most useful ideas in contest math.",
  learn: ["Division as fair sharing, round by round", "What a remainder is, and why it is always smaller than the divisor", "Checking a division by multiplying back"],
  tags: ["division", "remainder", "sharing"], thumb: { scene: 0, at: "2.end", words: "How many are left?", col: "#2f7a3b" },
  scenes: [
    { k: "puzzle", say: [
      "It is a birthday party. There is a big jar with [a!pop]one hundred sweets, and there are [b!pop]seven children.",
      "The sweets are shared fairly. Every child gets the same number, and as many as possible.",
      "How many sweets does each child get? And how many are [c!ding]left in the jar?"],
      try: ["Try it now. You can draw it, or do it in your head.", "A hint. What if you give every child ten sweets first? How many sweets does that use?"], hint: "give everybody 10 sweets first",
      draw: (s) => { s.box(470, 520, 520, 560, "#e6f1f5", { st: "#8fb8c9", sw: 12, r: 60 }).in("1", "fade"); s.box(470, 215, 420, 60, "wood", { r: 16 }).in("1", "fade"); for (let i = 0; i < 100; i++) s.dot(262 + (i % 10) * 46, 752 - Math.floor(i / 10) * 46, 18, ["red", "blue", "gold", "green", "purple"][(i * 7) % 5]).in("a+" + (i * 0.015).toFixed(3)); s.t(470, 860, "100 sweets", 66).in("a"); for (let i = 0; i < 7; i++) s.kid(880 + (i % 4) * 250 + (i > 3 ? 125 : 0), i > 3 ? 815 : 490, 0.95, i % 2 ? "sami" : "noor", { mood: "smile" }).in("b+" + i * 0.1); s.t(1250, 880, "7 children", 66).in("b"); } },
    { k: "idea", name: "Sharing in rounds", say: [
      "Let us start small. Seventeen biscuits for [a!pop]five children. We share in rounds. In one round, every child gets one.",
      "Round [b!pop]one uses five biscuits. Round [c!pop]two, ten are gone. Round [d!pop]three, fifteen are gone. Now only [e]two biscuits are left.",
      "Can we do another round? No. Two is not enough for five children. So we [f!ding]stop.",
      "Each child has three, and two are left over. The leftover has a name. It is called the [g]remainder.",
      "We can write it like this. Seventeen equals five times three, [h!pop]plus two. This line is very useful, because it lets you check your sharing by multiplying back.",
      "And notice one rule. The remainder is always [i!ding]smaller than the number of children. If it were five or more, we could give out one more round."],
      draw: (s) => {
        for (let k = 0; k < 5; k++) s.box(460 + k * 250, 420, 220, 330, "#fbf7ee", { st: "gold", r: 24 }).in("a+" + k * 0.12);
        for (let i = 0; i < 17; i++) { const k = i % 5, r = Math.floor(i / 5), n = s.prop(330 + i * 78, 730, "cookie", 0.72).in("1+" + (i * 0.05).toFixed(2)); if (r < 3) n.mv(["b", "c", "d"][r] + "+" + (k * 0.12).toFixed(2), 460 + k * 250, 320 + r * 100, 0.6); else n.mv("e", 860 + (i - 15) * 110, 730, 0.6).hop("f", 40); }
        s.t(1240, 730, "2 left over", 66, { c: "r" }).in("e"); s.t(1240, 730, "2 = remainder", 66, { c: "r" }).in("g").o = 0; s.t(1560, 730, "= remainder", 66, { c: "p" }).in("g");
        s.t(960, 850, "17 = 5 × 3 {@h:{r:+ 2}}", 110).in("5"); s.t(960, 980, "remainder smaller than 5", 66, { c: "p" }).in("i");
      } },
    { k: "solve", say: [
      "Now, one hundred sweets and seven children. Fourteen rounds, one by one, would take long. So let us give many rounds at once.",
      "Ten rounds use seven times ten, that is [a!pop]seventy sweets. One hundred take away seventy leaves [b]thirty.",
      "How many more rounds fit in thirty? Seven times four is [c!pop]twenty-eight. Seven times five is thirty-five, and that is too many. So four more rounds.",
      "Thirty take away twenty-eight leaves [d!ding]two.",
      "Ten rounds and four rounds make [e!pop]fourteen sweets for every child, and two sweets are left in the jar.",
      "Now check. Seven times fourteen is ninety-eight. Plus two is [f!ding]one hundred. And two is smaller than seven, so no other round is possible. We can be sure."],
      draw: (s) => {
        const u = 14, x = 260, B = (w0, w, y, c, t, m) => s.box(x + (w0 + w / 2) * u, y, w * u - 6, 130, c, { t, size: 58, r: 10 }).in(m);
        s.box(x + 700, 260, 1400, 130, "#efe7d6", { st: "rule", t: "100 sweets", tc: "k", size: 64, r: 10 }).in("1", "fade").out("a");
        B(0, 70, 260, "blue", "7 × 10 = 70", "a"); s.box(x + 85 * u, 260, 30 * u - 6, 130, "#efe7d6", { st: "rule", t: "30 left", tc: "k", size: 54, r: 10 }).in("b").out("c"); B(70, 28, 260, "green", "7 × 4 = 28", "c"); s.box(x + 99 * u, 260, 2 * u - 4, 130, "red", { r: 4 }).in("c+0.3"); s.t(x + 99 * u, 370, "2 left", 54, { c: "r" }).in("d");
        s.steps(300, 500, [["2", "10 rounds: 100 − 70 = 30"], ["3", "4 rounds: 30 − 28 = 2"], ["e", "each child: 10 + 4 = {e:14},  left: {r:2}"]], { size: 72, gap: 120, w: 1500 });
        s.box(960, 910, 1100, 130, "#fffdf7", { st: "green", r: 24 }).in("6"); s.t(960, 910, "check: 7 × 14 + 2 = 98 + 2 {@f:{e:= 100}}", 70).in("6");
      } },
    { k: "more", say: [
      "Remainders are not only for sweets. Look at this string of beads. Red, blue, green, gold, and then [a]again red, blue, green, gold, on and on.",
      "What colour is bead number [b!ding]fifty? We do not want to draw fifty beads.",
      "The pattern repeats every four beads. So divide fifty by four. Four times [c!pop]twelve is forty-eight, and [d!pop]two are left over.",
      "That means twelve full patterns, and then two more beads. Red, [e!ding]blue. Bead number fifty is blue.",
      "Whenever something repeats, days of the week, hours on a clock, colours on a string, the remainder tells you where you are."],
      draw: (s) => { const c = ["red", "blue", "green", "gold"]; s.ln([[120, 330], [1800, 330]], "wood", 8).in("1"); for (let i = 0; i < 16; i++) { s.dot(170 + i * 105, 330, 46, c[i % 4]).in("1+" + (0.3 + i * 0.3).toFixed(1)); s.t(170 + i * 105, 420, i + 1, 44, { c: "q" }).in("1+" + (0.3 + i * 0.3).toFixed(1)); } s.t(960, 560, "bead number 50 ?", 90).in("b"); s.t(960, 700, "50 = 4 × {@c:12} {@d:+ {r:2}}", 110).in("3"); s.dot(860, 880, 60, "red", { t: "1", size: 60 }).in("e-0.7"); s.dot(1040, 880, 60, "blue", { t: "2", size: 60 }).in("e").pulse("e+0.6", 0.5); s.t(1330, 880, "blue!", 84, { c: "b" }).in("e"); } },
    { k: "trap", say: [
      "The trap is stopping too early. Someone says: thirteen each, and [a!oops]nine left over. Is that right?",
      "Seven times thirteen, plus nine, does make one hundred. But nine sweets are enough for one [b]more round! A remainder must be smaller than the number you divide by. If it is not, you have [c]not finished."],
      draw: (s) => { s.t(960, 260, "100 = 7 × 13 + 9", 110).in("1"); s.t(1500, 260, "?", 120, { c: "r" }).in("a+0.6", "pop"); for (let i = 0; i < 9; i++) { const n = s.dot(560 + i * 100, 480, 38, i < 7 ? "gold" : "red").in("a+" + (0.1 * i).toFixed(1)); if (i < 7) n.mv("b", 560 + i * 100, 640); } s.brace(520, 1200, 690, "one more round", { size: 60 }).in("b+0.6"); s.t(960, 930, "remainder < 7, always", 84, { c: "p" }).in("c"); } },
  ],
  turn: [["50 pencils are shared among 8 pupils. How many are left?", "Fifty pencils are shared among eight pupils. How many are left?", "2 (each gets 6, and 8 × 6 = 48)"], ["Today is Wednesday. Which day will it be in 100 days?", "Today is Wednesday. Which day of the week will it be in one hundred days?", "Friday (100 = 7 × 14 + 2, so two days after Wednesday)"], ["Find the smallest number above 1 that leaves remainder 1 when divided by 2, by 3, by 4 and by 5.", "Find the smallest number above one that leaves remainder one when you divide it by two, by three, by four, and by five.", "61 (60 is the smallest number that 2, 3, 4 and 5 all divide, then add 1)"]],
  next: ["Order of operations", "Next time: one line of numbers, and four different answers. It all depends on the brackets."],
});
lesson({
  id: "M1.5", yt: "One Sum, Four Answers: The Power of Brackets", card: "Order of operations",
  about: "2 + 3 × 4 − 1. Put brackets in different places and the answer changes. How many different answers can you make, and how do you know you have found them all?",
  learn: ["Why multiplication comes before addition", "What brackets do", "Finding every answer by going through the cases in order"],
  tags: ["order of operations", "brackets", "bodmas", "pemdas"], thumb: { scene: 0, at: "b+1", words: "4 answers?", col: "#7a4a9c" },
  scenes: [
    { k: "puzzle", say: [
      "Here is a line of numbers and signs. Two [a!pop]plus three times four minus one.",
      "You may put in [b!ding]brackets, anywhere you like. Brackets say: do this part first.",
      "How many different answers can you make? Find them all, and be [c]sure that you have found them all."],
      try: ["Try it now. Write each one down.", "Here is a hint. First work it out with no brackets at all. Then let the brackets hug two numbers that stand side by side."], hint: "first with no brackets, then hug two neighbours",
      draw: (s) => { const it = ["2", "+", "3", "×", "4", "−", "1"]; it.forEach((v, i) => (i % 2 ? s.t(480 + i * 160, 420, v, 130, { c: "r" }) : s.box(480 + i * 160, 420, 150, 170, "#fffdf7", { st: "gold", t: v, tc: "k", size: 120, r: 20 })).in("a-0.4").hop("a+" + i * 0.18, 40)); s.t(385, 415, "(", 200, { c: "b" }).in("b", "pop").mv("b+1.4", 707, 415).mv("b+2.8", 385, 415); s.t(893, 415, ")", 200, { c: "b" }).in("b", "pop").mv("b+1.4", 1213, 415).mv("b+2.8", 893, 415); s.t(960, 720, "How many different answers?", 86).in("3"); } },
    { k: "idea", name: "Which sign goes first", say: [
      "With no brackets, which sign goes first? Think of a picture. You have [a!pop]two coins on the table, and [b!pop]three bags with four coins in each.",
      "How much money is that? The bags hold three times four, that is [c]twelve. Plus the two on the table makes [d!ding]fourteen.",
      "You would never add the two coins to the three bags. Coins are not bags! So times goes [e]before plus. The same goes for divide.",
      "The rule is: first [f!tick]brackets, then [g!tick]times and divide, and then [h!tick]plus and minus. And when two signs have the same rank, we simply go from [i]left to right.",
      "Brackets can change the order. If I write [j!pop]two plus three in brackets, times four, that is five bags of four. Now the answer is [k!ding]twenty."],
      draw: (s) => {
        const q = s.g(0, 0, (q) => { for (let i = 0; i < 2; i++) q.dot(330 + i * 120, 470, 46, "gold", { t: "1", size: 54, st: "#b87d08" }).in("a+" + i * 0.2); for (let b = 0; b < 3; b++) q.g(790 + b * 330, 450, (w) => { w.ln("M-60 -120Q-160 40 -120 120H120Q160 40 60 -120Z", "wood", 9, { fill: "#eec98b", o: 0.8 }).in("b+" + b * 0.2); w.ln("M-66 -112H66", "red", 16).in("b+" + b * 0.2); for (let i = 0; i < 4; i++) w.dot(-48 + (i % 2) * 96, -10 + Math.floor(i / 2) * 82, 36, "gold", { t: "1", size: 44, st: "#b87d08" }).in("b+" + (0.4 + b * 0.2)); }); }).out("4-0.3");
        s.t(960, 740, "2 + 3 × 4", 130).in("b+1").out("4-0.3"); s.t(960, 890, "2 + {@c:12} {@d:{e:= 14}}", 110).in("c").out("4-0.3"); s.t(590, 460, "+", 130, { c: "r" }).in("b").out("4-0.3");
        [["4", "1.  ( )   brackets", "b"], ["g", "2.  ×  ÷", "r"], ["h", "3.  +  −", "e"]].forEach(([m, t, c], i) => { s.box(960, 260 + i * 170, 900, 140, "#fffdf7", { st: "gold", r: 24 }).in(m).out("5-0.3"); s.t(600, 260 + i * 170, t, 80, { a: "left", c }).in(m).out("5-0.3"); });
        s.t(960, 800, "same rank: left to right", 70, { c: "q" }).in("i").out("5-0.3"); s.arr(700, 880, 1220, 880, "gold", 16).in("i").out("5-0.3");
        s.t(960, 300, "(2 + 3) × 4", 140).in("5"); for (let r = 0; r < 5; r++) s.grid(960, 480 + r * 74, 4, 1, 74, r < 2 ? "red" : "blue", { dots: true }).in("j+" + (1 + r * 0.2), "fill", 0.3); s.t(1420, 630, "5 × 4 = {e:20}", 100).in("k");
      } },
    { k: "solve", say: [
      "Now let us find every answer, in order, so that we miss nothing. First, no brackets. Three times four is twelve. Two plus twelve minus one is [a!ding]thirteen.",
      "Next, brackets around the first pair, [b!pop]two plus three. That is five. Five times four is twenty, minus one is [c!ding]nineteen.",
      "Brackets around the middle pair, [d!pop]three times four. But times already goes first. So nothing changes. Thirteen again.",
      "Brackets around the last pair, [e!pop]four minus one. That is three. Three times three is nine, plus two is [f!ding]eleven.",
      "We can also use two pairs of brackets at once. Two plus three, times, [g!pop]four minus one. Five times three is [h!ding]fifteen.",
      "What about hugging three numbers? Two plus three times four in brackets, then minus one. Thirteen again. And three times four minus one, then plus two. [i]Thirteen once more.",
      "So there are exactly [j!ding]four different answers: eleven, thirteen, fifteen and nineteen. We can be sure, because we went through all the cases in order."],
      draw: (s) => {
        const L = [["1", "2 + 3 × 4 − 1", "a", "13"], ["b", "{b:(2 + 3)} × 4 − 1", "c", "19"], ["d", "2 + {b:(3 × 4)} − 1", "d+3", "13"], ["e", "2 + 3 × {b:(4 − 1)}", "f", "11"], ["g", "{b:(2 + 3)} × {b:(4 − 1)}", "h", "15"], ["6", "{b:(2 + 3 × 4)} − 1", "i-4", "13"], ["i-3", "2 + {b:(3 × 4 − 1)}", "i", "13"]], seen = {};
        L.forEach(([m, t, a, v], i) => { const y = 180 + i * 112, neu = !seen[v]; seen[v] = 1; s.t(260, y, t, 74, { a: "left", w: 900 }).in(m); s.t(900, y, "=", 74).in(a); s.box(1040, y, 170, 96, neu ? "green" : "#e6dcc6", { t: v, size: 70, tc: neu ? "w" : "q" }).in(a); });
        s.t(1500, 330, "Different answers", 66, { c: "q" }).in("j-0.6"); ["11", "13", "15", "19"].forEach((v, i) => s.box(1410 + (i % 2) * 190, 480 + Math.floor(i / 2) * 180, 160, 150, "red", { t: v, size: 92 }).in("j+" + i * 0.35)); s.stars("j", 1500, 560);
      } },
    { k: "more", say: [
      "One more game with signs. Take the numbers [a!pop]one, two, three and four. Use each of them once, with any signs and brackets, and make twenty-four.",
      "Do not guess wildly. Work [b]backwards. How can we reach twenty-four? For example, as six times four.",
      "We have a four. So can we make [c!pop]six from one, two and three? Yes. One plus two plus three is six.",
      "So the answer is one plus two plus three, in brackets, [d!ding]times four. The brackets are needed here. Without them, only the three would be multiplied.",
      "Working backwards from the goal is a real olympiad idea. We will use it again and again."],
      draw: (s) => { s.cards(960, 270, ["1", "2", "3", "4"], 170).forEach((n, i) => n.in("a+" + i * 0.35)); s.t(960, 500, "goal: 24", 90, { c: "r" }).in("1+7"); s.t(960, 650, "24 = 6 × 4", 100).in("b+1.5"); s.t(960, 790, "6 = 1 + 2 + 3", 90, { c: "b" }).in("c+1"); s.t(960, 940, "(1 + 2 + 3) × 4 = {e:24}", 120).in("d"); } },
    { k: "trap", say: [
      "The trap here is reading like a book, from left to right, when the signs have different ranks. Two plus three is five, times four is twenty, minus one is nineteen. That is [a!oops]wrong when there are no brackets.",
      "But there is a second trap. Ten minus four plus three. Plus and minus have the [b]same rank, so here you do go from left to right. Six, then [c!ding]nine. It is not ten minus seven."],
      draw: (s) => { s.t(700, 260, "2 + 3 × 4 − 1 = 19", 96).in("1"); s.no(1250, 260, 1.4).in("a"); s.t(1520, 260, "{e:13}", 110).in("a+0.8"); s.t(700, 560, "10 − 4 + 3", 96).in("2"); s.arr(480, 640, 930, 640, "gold", 14).in("b"); s.t(700, 740, "6 + 3 = {e:9}", 96).in("c"); s.t(1420, 560, "10 − 7 = 3", 84, { c: "q" }).in("c+1"); s.no(1700, 560, 1.2).in("c+2.4"); } },
  ],
  turn: [["20 − 3 × 5 = ?", "Twenty minus three times five.", "5"], ["Put one pair of brackets in 24 ÷ 4 + 2 × 3 so that the answer is 12.", "Put one pair of brackets into twenty-four divided by four plus two times three, so that the answer is twelve.", "24 ÷ (4 + 2) × 3 = 4 × 3 = 12"], ["Use four 4s and any signs and brackets to make 5.", "Use the number four, four times, with any signs and brackets you like, and make five.", "(4 × 4 + 4) ÷ 4 = 20 ÷ 4 = 5"]],
  next: ["Odd and even", "Next time: can five odd numbers add up to one hundred?"],
});
lesson({
  id: "M1.6", yt: "Can Five Odd Numbers Make 100?", card: "Odd and even",
  about: "Add five odd numbers and try to reach 100. Try as long as you like. This lesson shows, with a handful of dots, why it can never work: your first real proof.",
  learn: ["What odd and even mean, shown with pairs of dots", "What happens when you add odd and even numbers", "Why one clear reason beats a thousand tries"],
  tags: ["odd and even", "parity", "first proof"], thumb: { scene: 0, at: "2.end", words: "Is it possible?", col: "#c8381a" },
  scenes: [
    { k: "puzzle", say: [
      "Pick five odd numbers. For example, one, three, five, seven and nine. You may even use the [a]same number more than once.",
      "Add them up. Can you get exactly [b!ding]one hundred?",
      "Sami has been trying all morning. Fifteen plus twenty-five plus thirty-five plus eleven plus thirteen is [c!oops]ninety-nine. So close! Then he tried again and got [d!oops]one hundred and one.",
      "Is Sami unlucky? Or is something going on here?"],
      try: ["Try a few yourself, and watch what happens.", "A hint. Write down whether each answer is odd or even."], hint: "is each total odd or even?",
      draw: (s) => { s.cards(960, 300, ["?", "?", "?", "?", "?"], 170, { gap: 1.4 }).forEach((n, i) => n.in("1+" + i * 0.25)); [1, 2, 3, 4].forEach((i) => s.t(960 + (i - 2.5) * 238, 300, "+", 90, { c: "r" }).in("1+" + i * 0.25)); s.t(960, 480, "five odd numbers", 60, { c: "q" }).in("1+1"); s.t(960, 610, "= 100 ?", 120, { c: "b" }).in("b", "pop"); s.t(1050, 750, "15 + 25 + 35 + 11 + 13 = {@c:{r:99}}", 66).in("3"); s.t(1050, 850, "15 + 25 + 35 + 13 + 13 = {r:101}", 66).in("d"); s.kid(230, 970, 1.25, "sami", (t) => ({ mood: t > s.at("c") ? "sad" : "hmm", look: [0.8, -0.3] })); } },
    { k: "idea", name: "Pairs and a leftover", say: [
      "Let us look at numbers as dots. Take eight dots, and put them in [a]pairs. Everybody has a partner. A number like this is called [b!pop]even.",
      "Now take seven dots. Three pairs, and one dot is [c!oops]left alone. A number like this is called [d!pop]odd. An odd number always has exactly one lonely dot.",
      "What happens when we add two odd numbers? Each one brings a lonely dot. The two lonely dots [e!whoosh]find each other, and become a pair. So odd plus odd is [f!ding]even.",
      "Even plus even? Nobody is alone. Still [g!pop]even. Odd plus even? One dot stays alone. [h!pop]Odd.",
      "Look at what we did. We did not test one example. We found a [i]reason, and the reason works for every number, even numbers with a million digits. In mathematics, that is called a proof."],
      draw: (s) => {
        const D = (q, n, x, y, c, m) => { for (let i = 0; i < n; i++) q.dot(x + Math.floor(i / 2) * 100, y + (i % 2) * 100, 38, i === n - 1 && n % 2 ? "red" : c).in(m + "+" + (i * 0.07).toFixed(2)); };
        D(s.g(0, 0, (q) => D(q, 8, 420, 270, "blue", "1")).out("3-0.3") && s, 0, 0, 0, "blue", "1"); for (let i = 0; i < 4; i++) s.box(420 + i * 100, 320, 92, 204, "gold", { o: 0, st: "gold", r: 40 }).in("a+" + i * 0.2).out("3-0.3"); s.t(1150, 320, "8 is {b:even}", 90).in("b").out("3-0.3");
        s.g(0, 0, (q) => D(q, 7, 420, 650, "blue", "2")).out("3-0.3"); for (let i = 0; i < 3; i++) s.box(420 + i * 100, 700, 92, 204, "gold", { o: 0, st: "gold", r: 40 }).in("2+" + (1 + i * 0.2)).out("3-0.3"); s.t(1150, 700, "7 is {r:odd}", 90).in("d").out("3-0.3");
        s.g(0, 0, (q) => { for (let i = 0; i < 6; i++) q.dot(330 + Math.floor(i / 2) * 90, 220 + (i % 2) * 90, 34, "blue").in("3"); for (let i = 0; i < 4; i++) q.dot(1190 + Math.floor(i / 2) * 90, 220 + (i % 2) * 90, 34, "green").in("3"); q.dot(600, 220, 34, "red").in("3+0.4").mv("e", 850, 220, 1.2); q.dot(1100, 310, 34, "red").in("3+0.4").mv("e", 850, 310, 1.2); });
        const row = (y, a, b, c, m) => { s.t(960, y, `${a} + ${b} = {@${m}:${c}}`, 96).in(m === "f" ? "f-0.6" : m + "-1.4"); };
        row(470, "{r:odd}", "{r:odd}", "{b:even}", "f"); row(600, "{b:even}", "{b:even}", "{b:even}", "g"); row(730, "{r:odd}", "{b:even}", "{r:odd}", "h"); s.t(960, 910, "a reason that always works = a proof", 72, { c: "p" }).in("i");
      } },
    { k: "solve", say: [
      "Now let us help Sami. He adds five odd numbers. So there are five [a!pop]lonely dots, one from each number.",
      "The other dots are all in pairs, so we can forget about them. Only the lonely dots matter.",
      "The first two find each other, [b!whoosh]one pair. The next two find each other, [c!whoosh]another pair. And the fifth dot? It is [d!oops]alone.",
      "So the sum of five odd numbers always has one lonely dot. It is always [e!ding]odd.",
      "But one hundred is [f]even. So it is [g!ding]impossible. Not difficult. Impossible!",
      "Sami can stop trying now. He was not unlucky at all. Isn't it wonderful? With one small idea, we have answered a question about endless sums."],
      draw: (s) => { for (let i = 0; i < 5; i++) { s.box(400 + i * 280, 300, 220, 200, "#fbf7ee", { st: "gold", r: 26 }).in("1+" + i * 0.2); s.t(400 + i * 280, 240, "pairs", 50, { c: "q" }).in("1+" + i * 0.2).fd("2", 0.35); const X = [860, 860, 1060, 1060, 1260], Y = [540, 640, 540, 640, 590], n = s.dot(400 + i * 280, 340, 36, "red").in("a+" + i * 0.2).mv(i < 2 ? "b" : i < 4 ? "c" : "c+1", X[i] - 100, Y[i]); if (i === 4) n.hop("d", 60).pulse("e"); } for (const [x, m] of [[760, "b+0.9"], [960, "c+0.9"]]) s.box(x, 590, 100, 210, "gold", { o: 0, st: "gold", r: 46 }).in(m); s.t(1330, 590, "alone!", 70, { c: "r" }).in("d"); s.t(960, 780, "odd + odd + odd + odd + odd = {r:odd}", 80).in("e"); s.t(960, 910, "100 is {b:even}  {@g:→ impossible}", 90).in("f"); } },
    { k: "more", say: [
      "One more, and it is a famous one. Write the numbers from [a!pop]one to ten in a row. Between them, put a plus or a minus, as you like. Can the answer be [b!ding]zero?",
      "Here is the key. Changing a plus into a minus does [c]not change whether the answer is odd or even. Look: five plus three is eight, five minus three is two. Both even.",
      "So we can pretend that all signs are plus. And we know that sum. One to ten makes [d!pop]fifty-five, which is odd.",
      "So whatever signs you choose, the answer is [e!ding]odd. Zero is even. Impossible again.",
      "You just solved a problem that has appeared in real contests, in many shapes."],
      draw: (s) => { for (let i = 1; i <= 10; i++) { s.t(150 + i * 148, 260, i, 90).in("a+" + i * 0.1); if (i < 10) s.t(224 + i * 148, 260, i % 3 ? "+" : "−", 80, { c: i % 3 ? "e" : "r" }).in("a+" + (1.5 + i * 0.1)); } s.t(960, 400, "= 0 ?", 110, { c: "b" }).in("b", "pop"); s.t(960, 560, "5 + 3 = 8        5 − 3 = 2", 84).in("c+1.6"); s.t(960, 650, "both even: the sign does not matter", 56, { c: "q" }).in("c+4"); s.t(960, 790, "1 + 2 + ... + 10 = 55, {@e:always {r:odd}}", 84).in("d"); s.t(960, 930, "0 is even: impossible", 90, { c: "p" }).in("e+1"); } },
    { k: "trap", say: [
      "The trap in this lesson is a trap of thinking. If you try twenty examples and none works, that is [a!oops]not a proof. Maybe number twenty-one would work!",
      "To show that something is possible, [b!pop]one example is enough. To show that it is impossible, you need a [c!ding]reason."],
      draw: (s) => { s.box(600, 480, 660, 440, "#fffdf7", { st: "green", r: 30 }).in("b-1.8"); s.t(600, 370, "Possible?", 84, { c: "e" }).in("b-1.8"); s.t(600, 540, "One example\nis enough.", 78).in("b"); s.box(1320, 480, 660, 440, "#fffdf7", { st: "red", r: 30 }).in("c-2.4"); s.t(1320, 370, "Impossible?", 84, { c: "r" }).in("c-2.4"); s.t(1320, 540, "You need\na reason.", 78).in("c"); s.t(960, 200, "20 tries are not a proof", 90, { c: "p" }).in("a"); } },
  ],
  turn: [["Without adding: is 37 + 48 + 15 odd or even?", "Without working it out, is thirty-seven plus forty-eight plus fifteen odd or even?", "Even: two odd numbers make a pair, and 48 is even. (The sum is 100.)"], ["Can four odd numbers add up to 30?", "Can four odd numbers add up to thirty?", "Yes, for example 1 + 3 + 5 + 21 = 30"], ["1, 2, 3, ..., 9: put + or − between them. Can the answer be 0? Can it be 1?", "Write one to nine, with plus or minus between them. Can the answer be zero? Can it be one?", "Not 0: 1 + 2 + ... + 9 = 45 is odd, so every answer is odd. 1 is possible, for example 1 + 2 + 3 + 4 + 5 − 6 − 7 + 8 − 9 = 1"]],
  next: ["Factors and multiples", "Next time: how many rectangles have an area of thirty-six?"],
});
lesson({
  id: "M1.7", yt: "How Many Rectangles Have Area 36?", card: "Factors and multiples",
  about: "Thirty-six square tiles, and a rectangle with whole-number sides. How many different rectangles are there? Hunting for them in order teaches everything about factors.",
  learn: ["Factors and multiples, shown as rectangles of tiles", "How to find every factor and miss none", "Why square numbers are special"],
  tags: ["factors", "multiples", "factor pairs"], thumb: { scene: 0, at: "a+3", words: "How many rectangles?", col: "#2f7a3b" },
  scenes: [
    { k: "puzzle", say: [
      "I have thirty-six [a!pop]square tiles. I lay them all out to make one full rectangle, with no holes and no tile left over.",
      "Here is one. Four rows of [b!ding]nine.",
      "How many different rectangles can I make? If I only [c]turn a rectangle on its side, it does not count as a new one."],
      try: ["Try to find them all. Squared paper helps.", "A hint. How long can the rectangle be if it has just one row? Then try two rows, then three."], hint: "try 1 row, then 2 rows, then 3 rows ...",
      draw: (s) => { s.grid(960, 440, 9, 4, 100, "blue").in("a", "fill", 2.5); s.t(960, 720, "4 × 9 = 36", 90).in("b"); s.t(960, 850, "How many different rectangles?", 76, { c: "r" }).in("3"); } },
    { k: "idea", name: "Factors", say: [
      "Four rows of nine make thirty-six. We say that four and nine are [a!pop]factors of thirty-six. A factor is a number that divides it with nothing left over.",
      "Is [b]five a factor of thirty-six? Let us try. Five rows of seven make thirty-five. One tile is [c!oops]left over. No full rectangle. So five is not a factor.",
      "The word multiple goes the other way. [d!tick]Nine, [e!tick]eighteen, [f!tick]twenty-seven, [g!tick]thirty-six are multiples of nine. You get them by counting in nines.",
      "So nine is a factor of thirty-six, and thirty-six is a [h!ding]multiple of nine. Two ways to say the same thing.",
      "And look, factors come in [i]pairs. Four brings nine with it. So every factor pair is one rectangle. Finding rectangles means finding factor pairs."],
      draw: (s) => {
        s.grid(960, 380, 9, 4, 84, "blue").in("1", "fill", 0.8).out("2-0.3"); s.t(960, 620, "36 = {r:4} × {r:9}", 110).in("a").out("2-0.3"); s.t(960, 760, "4 and 9 are {r:factors} of 36", 76).in("a+1").out("2-0.3");
        s.grid(960, 420, 7, 5, 84, "blue").in("b", "fill", 1).out("3-0.3"); s.box(1330, 588, 78, 78, "red", { r: 8 }).in("c").hop("c+0.5", 60).out("3-0.3"); s.t(960, 760, "5 × 7 = 35, one left over", 80).in("c").out("3-0.3"); s.t(960, 880, "5 is not a factor", 76, { c: "r" }).in("c+1.6").out("3-0.3");
        const L = s.nl(260, 1660, 420, 0, 36, { step: 9, size: 64 }); L.in("3"); ["d", "e", "f", "g"].forEach((m, i) => L.jump(m, i * 9, (i + 1) * 9, "+9", "red", 100)); s.t(960, 620, "36 is a {b:multiple} of 9", 84).in("h"); s.t(960, 730, "9 is a {r:factor} of 36", 84).in("h-2.6"); s.t(960, 900, "4  ↔  9    a factor pair = one rectangle", 72, { c: "p" }).in("i");
      } },
    { k: "solve", say: [
      "Let us go through the rows in order. One row: one times [a!pop]thirty-six. A very long rectangle.",
      "Two rows: two times [b!pop]eighteen. Three rows: three times [c!pop]twelve. Four rows: four times [d!pop]nine.",
      "Five rows does not work. Six rows: six times [e!pop]six. This one is a square, and a square is a rectangle too.",
      "Seven? Seven times five is thirty-five. No. Eight? No. Nine rows: nine times four. But [f!oops]stop. We have seen that one already. It is just four times nine, turned on its side.",
      "After the square, everything repeats. So we can stop at six. That is a great saving. You only need to test numbers up to the [g]square.",
      "One, two, three, four, five. There are [h!ding]five different rectangles.",
      "And the factors of thirty-six are one, two, three, four, six, nine, twelve, eighteen and thirty-six. [i]Nine factors."],
      draw: (s) => {
        const z = 25, R = [[1, 36, "a", 190, "red"], [2, 18, "b", 270, "blue"], [3, 12, "c", 380, "green"], [4, 9, "d", 520, "gold"], [6, 6, "e", 700, "purple"]];
        R.forEach(([r, c, m, y, col], i) => { s.grid(200 + (c * z) / 2, y, c, r, z, col, { gap: 3 }).in(m, "fill", 0.8); s.t(1330, y, `${r} × ${c}`, 74, { c: "k" }).in(m); });
        s.grid(560, 740, 4, 9, z, "gold", { gap: 3 }).in("f-2", "fill", 0.8).out("5"); s.no(560, 740, 1.8).in("f").out("5"); s.t(760, 740, "9 × 4: the same!", 56, { c: "r" }).in("f").out("5").x = 830; s.t(1660, 700, "stop here", 56, { c: "p" }).in("g"); s.arr(1540, 700, 1450, 700, "purple", 10).in("g");
        s.t(1660, 420, "5", 230, { c: "r" }).in("h", "pop"); s.t(1660, 560, "rectangles", 60, { c: "q" }).in("h"); s.stars("h", 1660, 420); s.t(960, 950, "factors of 36:  1, 2, 3, 4, 6, 9, 12, 18, 36", 72).in("7");
      } },
    { k: "more", say: [
      "One more question. Thirty-six has nine factors. That is an [a]odd number. But factors come in pairs, so should there not be an even number of them?",
      "Look at the pairs. [b!tick]One and thirty-six. [c!tick]Two and eighteen. [d!tick]Three and twelve. [e!tick]Four and nine. And then [f!oops]six, whose partner is six itself.",
      "The six stands alone. It is its own partner. That is why the number of factors is odd.",
      "And this only happens for [g!ding]square numbers. One, four, nine, sixteen, twenty-five, thirty-six. Every other number has an even number of factors.",
      "Keep this in mind. It opens a famous puzzle that waits for you in a moment."],
      draw: (s) => { const f = [1, 2, 3, 4, 6, 9, 12, 18, 36], x = (i) => 320 + i * 160, m = ["b", "c", "d", "e"]; f.forEach((v, i) => { const b = s.box(x(i), 480, 130, 130, i === 4 ? "red" : "blue", { t: v, size: 70, r: 20 }).in("1+" + i * 0.12); if (i === 4) b.hop("f", 70).pulse("f+0.5"); }); m.forEach((r, i) => s.ln(`M${x(i)} 405Q960 ${405 - (4 - i) * 85} ${x(8 - i)} 405`, "gold", 9).in(r)); s.t(960, 620, "6 × 6", 64, { c: "r" }).in("f+0.5"); [1, 4, 9, 16, 25, 36].forEach((v, i) => { const n = i + 1; s.grid(300 + i * 264, 830, n, n, 24, "gold", { gap: 3 }).in("g+" + (1.2 + i * 0.5).toFixed(1), "fill", 0.4); s.t(300 + i * 264, 960, v, 60).in("g+" + (1.2 + i * 0.5).toFixed(1)); }); } },
    { k: "trap", say: [
      "The trap is jumping around. Three times twelve, then six times six, then two times eighteen, and you [a!oops]forget the long thin one, one times thirty-six.",
      "Go in order: one, two, three, four, and so on, until the pairs begin to repeat. Then you [b!ding]know that nothing is missing. Being orderly is a superpower in contests."],
      draw: (s) => { ["3 × 12", "6 × 6", "2 × 18", "4 × 9"].forEach((v, i) => s.t([420, 1400, 700, 1250][i], [300, 260, 460, 440][i], v, 84).at(1, [-8, 7, 5, -6][i]).in("1+" + i * 1.1)); s.t(960, 610, "1 × 36 ?", 100, { c: "r" }).in("a", "pop").shk("a+0.5"); s.t(960, 820, "1, 2, 3, 4, ... in order, until they repeat", 78, { c: "p" }).in("2"); s.ln([[420, 890], [1500, 890]], "purple", 9).in("b"); } },
  ],
  turn: [["Write down all the factors of 12.", "Write down all the factors of twelve.", "1, 2, 3, 4, 6, 12"], ["How many different rectangles with whole-number sides have area 48?", "How many different rectangles have an area of forty-eight?", "5 (1 × 48, 2 × 24, 3 × 16, 4 × 12, 6 × 8)"], ["100 closed doors. Person 1 changes every door, person 2 every 2nd door, person 3 every 3rd ... up to person 100. Which doors end open?", "There are one hundred closed doors. The first person changes every door, the second person every second door, the third every third door, up to person one hundred. Which doors are open at the end?", "The square numbers 1, 4, 9, 16, 25, 36, 49, 64, 81, 100. A door is changed once for each of its factors, and only squares have an odd number of factors."]], turnSize: 46,
  next: ["Prime numbers and the sieve", "Next time we meet the numbers that have only one rectangle, the primes."],
});
lesson({
  id: "M1.8", yt: "Find Every Prime Below 100 in Four Moves", card: "Primes and the sieve",
  about: "Cross out the multiples of 2, 3, 5 and 7, and every number that survives is a prime. An idea more than two thousand years old, and still the best way to find small primes.",
  learn: ["What a prime number is", "How the sieve finds all primes below 100", "Why you can stop crossing out after 7"],
  tags: ["prime numbers", "sieve of eratosthenes"], thumb: { scene: 2, at: "g", words: "25 primes, 4 moves", col: "#1f5fa8", top: 60 },
  scenes: [
    { k: "puzzle", say: [
      "Last time we made rectangles from tiles. Twelve tiles make [a!pop]three different rectangles. But what about [b!pop]seven tiles?",
      "Only one long row. Seven has just [c]two factors, one and seven itself.",
      "A number with exactly two factors is called a [d!ding]prime number. Two, three, five and seven are the first primes.",
      "Here is the challenge. Find [e!ding]every prime number below one hundred, and be sure that you have them all."],
      try: ["Think about how you would do it.", "A hint. Do not test every number. Instead, cross out the numbers that are not prime, many at a time."], hint: "cross out what is not prime",
      draw: (s) => { [[1, 12], [2, 6], [3, 4]].forEach(([r, c], i) => s.grid(620, 150 + [0, 90, 225][i], c, r, 52, "blue").in("a+" + i * 0.4, "fill", 0.5)); s.grid(1400, 270, 7, 1, 84, "red").in("b", "fill", 0.7); s.t(1400, 370, "7 = 1 × 7", 66).in("c"); s.t(960, 500, "{r:Prime}: exactly two factors, 1 and itself", 84).in("d"); s.cards(960, 655, [2, 3, 5, 7], 130).forEach((n, i) => n.in("d+" + (3 + i * 0.5))); s.t(960, 845, "Find every prime below 100", 76, { c: "b" }).in("e"); } },
    { k: "idea", name: "Crossing out", say: [
      "This idea is more than two thousand years old. It comes from a Greek scholar called Eratosthenes. We call it the [a]sieve, because it works like a kitchen sieve. The primes stay in, and everything else falls through.",
      "Try it with a small table, up to thirty. First, [b!oops]one is not a prime. It has only one factor. Cross it out.",
      "Two is prime. But every other multiple of two has two as a factor. So cross out four, six, eight, and [c!whoosh]so on.",
      "The next number standing is three. Prime. Cross out its [d!whoosh]multiples: six is gone already, nine, fifteen, and so on.",
      "Next is five. Prime. Cross out [e!whoosh]twenty-five. All the others are gone.",
      "What is left? Two, three, five, seven, eleven, thirteen, seventeen, nineteen, twenty-three, twenty-nine. [f!ding]Ten primes below thirty."],
      draw: (s) => {
        s.t(960, 190, "The sieve of Eratosthenes", 76, { c: "p" }).in("1");
        const X = (n) => 330 + ((n - 1) % 10) * 140, Y = (n) => 380 + Math.floor((n - 1) / 10) * 160, why = (n) => (n === 1 ? "b" : n > 2 && n % 2 === 0 ? "c" : n > 3 && n % 3 === 0 ? "d" : n === 25 ? "e" : ""), P = "red blue green purple".split(" ");
        for (let n = 1; n <= 30; n++) { const m = why(n), b = s.box(X(n), Y(n), 122, 136, "#fffdf7", { st: "rule", t: n, tc: "k", size: 66 }).in("a+" + (n * 0.05).toFixed(2)); if (m) { b.fd(m + "+" + (n * 0.05).toFixed(2), 0.35, 0.3); s.ln([[X(n) - 45, Y(n) + 50], [X(n) + 45, Y(n) - 50]], { b: "ink", c: "red", d: "blue", e: "green" }[m], 9).in(m + "+" + (n * 0.05).toFixed(2), "draw", 0.25); } else s.box(X(n), Y(n), 122, 136, "gold", { t: n, tc: "k", size: 66 }).in(n < 6 ? { 2: "3", 3: "4", 5: "5" }[n] : "6+" + (n * 0.12).toFixed(2)); }
        s.t(960, 900, "10 primes below 30", 84, { c: "e" }).in("f");
      } },
    { k: "solve", say: [
      "Now the big table, up to one hundred. Take out one. Then all the [a!whoosh]multiples of two. Half of the table is gone in one move!",
      "Then the multiples of [b!whoosh]three. Then the multiples of [c!whoosh]five. Then the multiples of [d!whoosh]seven. Only three new ones fall: forty-nine, seventy-seven and ninety-one.",
      "And now, [e!ding]stop. We are finished. But why? What about eleven?",
      "Look at the multiples of eleven. Two times eleven went with the twos. Three times eleven went with the threes. Up to ten times eleven, all are gone. The first new one would be eleven times eleven, one hundred and [f]twenty-one. That is outside the table.",
      "So four moves are enough. Every number still standing is a prime. Count them: there are [g!ding]twenty-five primes below one hundred.",
      "Notice the pattern. In the end you test only up to the number whose square is just past the edge. That saves an enormous amount of work."],
      draw: (s) => {
        const X = (n) => 180 + ((n - 1) % 10) * 92, Y = (n) => 165 + Math.floor((n - 1) / 10) * 88, why = (n) => (n === 1 ? "1+2" : n > 2 && n % 2 === 0 ? "a" : n > 3 && n % 3 === 0 ? "b" : n > 5 && n % 5 === 0 ? "c" : n > 7 && n % 7 === 0 ? "d" : ""), K = { a: "red", b: "blue", c: "green", d: "purple" };
        for (let n = 1; n <= 100; n++) { const m = why(n); if (m) s.box(X(n), Y(n), 82, 78, K[m] || "ink", { t: n, size: 44, r: 8 }).in(m.length > 1 ? m : m + "+" + (n * 0.012).toFixed(2), "fade").fd(m.length > 1 ? "a" : m + "+2", 0.22); else s.box(X(n), Y(n), 82, 78, "gold", { t: n, tc: "k", size: 46, r: 8 }).in("e+" + (n * 0.01).toFixed(2)); }
        for (let n = 1; n <= 100; n++) { const m = why(n) || "e+0.8"; s.box(X(n), Y(n), 82, 78, "#fffdf7", { st: "rule", t: n, tc: "k", size: 44, r: 8, sw: 4 }).in(0.05, "fade").out(m.length > 1 ? m : m + "+" + (n * 0.012).toFixed(2)); }
        [["a", "multiples of 2", "r"], ["b", "multiples of 3", "b"], ["c", "multiples of 5", "e"], ["d", "multiples of 7", "p"]].forEach(([m, t, c], i) => s.t(1200, 240 + i * 90, t, 68, { a: "left", c, w: 700 }).in(m)); s.t(1200, 640, "11 × 11 = 121\nis outside", 68, { a: "left", w: 700 }).in("f"); s.t(1200, 850, "{r:25} primes", 110, { a: "left", w: 700 }).in("g"); s.stars("g", 1450, 850);
      } },
    { k: "more", say: [
      "One more. Is [a!pop]ninety-seven a prime? You do not need the table for this.",
      "Test only small primes. Two? No, it is odd. [b!tick]Three? Three times thirty-two is ninety-six, one left. No. Five? It does not end in zero or five. No. [c!tick]Seven? Seven times thirteen is ninety-one, six left. No.",
      "The next prime is eleven, but eleven times eleven is already bigger than ninety-seven. So we can stop. Ninety-seven is [d!ding]prime.",
      "Why is that enough? If ninety-seven were a product of two numbers, the smaller one would have to be below ten. And we have tested those."],
      draw: (s) => { s.t(400, 300, "97", 260, { c: "r" }).in("a", "pop"); s.steps(760, 240, [["2+2", "2 ?   97 is odd"], ["b", "3 ?   3 × 32 = 96, one left"], ["c-4", "5 ?   does not end in 0 or 5"], ["c", "7 ?   7 × 13 = 91, six left"], ["3", "11 ?   11 × 11 = 121, too big: {r:stop}"]], { size: 66, gap: 108, w: 1100 }); s.t(960, 900, "97 is prime", 120, { c: "e" }).in("d"); } },
    { k: "trap", say: [
      "Three traps. First, [a!oops]one is not a prime. It has one factor, not two.",
      "Second, [b!ding]two is a prime, the only even one. People like to forget it.",
      "Third, some numbers look prime, but are not. [c!oops]Ninety-one is seven times thirteen. And [d!oops]fifty-one is three times seventeen. When a number looks prime, test it."],
      draw: (s) => { s.steps(420, 270, [["a", "1 is {r:not} prime"], ["b", "2 {e:is} prime, the only even one"], ["c", "91 = 7 × 13, {r:not} prime"], ["d", "51 = 3 × 17, {r:not} prime"]], { size: 92, gap: 170, w: 1400 }); } },
  ],
  turn: [["Which numbers between 20 and 30 are prime?", "Which numbers between twenty and thirty are prime?", "23 and 29"], ["Is 119 prime?", "Is one hundred and nineteen prime?", "No, 119 = 7 × 17"], ["3, 5, 7 are three primes with steps of 2. Is there another such triple? Why?", "Three, five and seven are three primes, two apart. Is there another triple like that? Why?", "No. Among n, n + 2 and n + 4 one is always a multiple of 3, and the only prime multiple of 3 is 3 itself."]],
  next: ["Quick tests for dividing", "Next time: how to see at once whether a huge number can be divided by nine."],
});
lesson({
  id: "M1.9", yt: "Which Digit Is Missing? The Magic Test for 9", card: "Quick tests for dividing",
  about: "47_2 can be divided by 9. Which digit is missing? Add the digits, and the answer jumps out. This lesson also shows why the test works, so you never have to just believe it.",
  learn: ["Quick tests for 2, 5, 10 and 4", "The digit sum test for 3 and 9, and why it works", "The plus and minus test for 11"],
  tags: ["divisibility rules", "divisible by 9", "digit sum"], thumb: { scene: 0, at: "b+1", words: "Which digit is missing?", col: "#7a4a9c" },
  scenes: [
    { k: "puzzle", say: [
      "Here is a four-digit number, but somebody has spilled [a!splash]ink on one digit. Four, seven, something, two.",
      "We know one more thing. The number can be divided by [b!ding]nine, with nothing left over.",
      "Which digit is hiding [c]under the ink?"],
      try: ["You could try all ten digits, and divide by nine each time. Is there a faster way?", "A hint. Write down the first few multiples of nine, and add up the digits of each one."], hint: "18, 27, 36, 45 ... add their digits",
      draw: (s) => { s.cards(960, 380, ["4", "7", "", "2"], 220).forEach((n, i) => n.in("1+" + i * 0.3)); s.ln("M1010 330C1040 270 1130 280 1150 340C1200 370 1170 450 1110 470C1060 500 990 470 1000 420C960 390 980 340 1010 330Z", "purple", 14, { fill: "purple", o: 1 }).in("a", "draw", 0.5); s.t(960, 680, "can be divided by {r:9}", 90).in("b"); s.t(1085, 385, "?", 130, { c: "w" }).in("c", "pop"); } },
    { k: "idea", name: "Quick tests", say: [
      "Some tests only need the end of the number. If the last digit is even, two divides it. If it ends in zero or five, [a!tick]five divides it. If it ends in zero, [b!tick]ten divides it.",
      "For four, look at the last [c!tick]two digits. Why? Because one hundred can be divided by four, so all the hundreds are fine. Only the last two digits matter.",
      "Now the magic one. For nine, add up [d!ding]all the digits. Take two hundred and thirty-four. Two plus three plus four is nine. So nine divides it.",
      "Why does this work? Look at one hundred. It is ninety-nine [e!pop]plus one. Ninety-nine can be shared by nine. One is left. So every hundred leaves one.",
      "Every ten is nine [f!pop]plus one. So every ten leaves one, too. Two hundreds leave two. Three tens leave three. And four ones are just four.",
      "So what is left over, all together, is two plus three plus four. The [g!ding]digit sum! If nine divides the digit sum, it divides the whole number. The same test works for [h!tick]three."],
      draw: (s) => {
        s.table(960, 230, [["divide by", "look at"], ["2", "last digit even"], ["5", "ends in 0 or 5"], ["10", "ends in 0"], ["4", "last two digits"]], { cw: [320, 700], rh: 130, size: 66, ins: ["", "1", "a", "b", "c"] }).out("3-0.3");
        s.t(960, 200, "{r:2}{b:3}{g:4}", 190).in("3"); s.t(1420, 200, "2 + 3 + 4 = 9", 80, { c: "e" }).in("d+2.5");
        const bar = (y, w, lab, m, c, n) => { for (let k = 0; k < n; k++) { s.box(720, y + k * 74, w, 62, c, { t: lab, size: 44, r: 6 }).in(m + "-0.8"); s.box(720 + w / 2 + 50, y + k * 74, 56, 62, "gold", { t: "1", size: 44, r: 6, tc: "k" }).in(m); } };
        bar(370, 900, "99", "e", "red", 2); bar(560, 200, "9", "f", "blue", 3); for (let k = 0; k < 4; k++) s.box(620 + k * 74, 830, 56, 62, "gold", { t: "1", size: 44, r: 6, tc: "k" }).in("f+3");
        s.t(1560, 480, "left: 2", 60, { c: "r" }).in("f+1"); s.t(1560, 640, "left: 3", 60, { c: "b" }).in("f+3"); s.t(1560, 830, "left: 4", 60, { c: "g" }).in("f+5"); s.t(960, 970, "what is left over = the digit sum", 76, { c: "e" }).in("g");
      } },
    { k: "solve", say: [
      "Back to our number with the ink. The digits we can see are [a!pop]four, seven and two. Together they make [b!ding]thirteen.",
      "The hidden digit must lift this sum to a multiple of nine. The next multiple of nine after thirteen is [c!pop]eighteen.",
      "Eighteen take away thirteen is [d!ding]five. So the hidden digit is five.",
      "Could there be another one? The multiple after that is [e]twenty-seven. For that we would need fourteen, and fourteen is not one digit. So five is the [f!ding]only answer.",
      "Check it. Four thousand seven hundred and fifty-two, divided by nine, is [g!ding]five hundred and twenty-eight. Exactly.",
      "We found it in a few seconds, without one long division."],
      draw: (s) => { const c = s.cards(960, 260, ["4", "7", "?", "2"], 180); c.forEach((n) => n.in("1", "fade")); [0, 1, 3].forEach((i, k) => c[i].pulse("a+" + k * 0.4)); s.box(1063, 260, 180, 207, "green", { t: "5", size: 135, r: 20 }).in("d"); s.t(960, 470, "4 + 7 + 2 {@b:= 13}", 100).in("a"); const L = s.nl(300, 1620, 680, 9, 27, { step: 9, size: 70 }); L.in("2"); s.dot(L.X(13), 680, 24, "blue").in("2+0.5"); s.t(L.X(13), 755, "13", 60, { c: "b" }).in("2+0.5"); L.jump("d-0.8", 13, 18, "+5", "green", 40); L.jump("e+0.5", 13, 27, "+14", "red", 85).out("f"); s.t(960, 910, "4752 ÷ 9 = {e:528}", 110).in("g-1"); s.stars("d", 1063, 260); } },
    { k: "more", say: [
      "One more test, for eleven. This one [a]dances. Plus, minus, plus, minus.",
      "Take [b!pop]nine hundred and eighteen. Nine, minus one, plus eight. That makes [c!pop]sixteen. Eleven does not divide sixteen, so it does not divide the number.",
      "Now [d!pop]nine hundred and seventy-nine. Nine, minus seven, plus nine. That is [e!ding]eleven. Yes! Eleven divides it. Eleven times eighty-nine.",
      "If the dance ends at zero, that is fine too. Take one thousand, three hundred and thirty-one. One, minus three, plus three, minus one, makes [f!ding]zero. And it is eleven times one hundred and twenty-one.",
      "Why does it work? Ten is one [g]less than eleven, and one hundred is one more than ninety-nine. So the places take turns, one less, one more."],
      draw: (s) => { const R = (y, d, m, res, mr, ok) => { d.forEach((v, i) => { s.t(330 + i * 190, y, v, 120).in(m + "+" + i * 0.25); s.t(330 + i * 190, y - 85, i % 2 ? "−" : "+", 70, { c: i % 2 ? "r" : "e" }).in(m + "+" + (0.4 + i * 0.25)); }); s.t(1290, y, res, 84, { c: ok ? "e" : "q" }).in(mr); (ok ? s.yes : s.no)(1700, y, 1.1).in(mr + "+0.8"); }; s.t(960, 130, "The test for 11", 70, { c: "p" }).in("1"); R(310, ["9", "1", "8"], "b", "9 − 1 + 8 = 16", "c"); R(550, ["9", "7", "9"], "d", "9 − 7 + 9 = 11", "e", 1); R(790, ["1", "3", "3", "1"], "4+2.5", "1 − 3 + 3 − 1 = 0", "f", 1); s.t(960, 960, "10 = 11 − 1        100 = 99 + 1", 70, { c: "b" }).in("g"); } },
    { k: "trap", say: [
      "The trap: the digit sum works for three and nine, and [a!oops]only for them. Twenty-six has digit sum eight, but eight does not divide twenty-six.",
      "And one more warning. Sometimes the ink hides two answers. If the other digits already add up to nine, the hidden digit can be zero [b!ding]or nine. Always ask: is there a second answer?"],
      draw: (s) => { s.t(960, 270, "26:   2 + 6 = 8,   but 26 ÷ 8 is not whole", 76).in("1+3"); s.no(960, 420, 1.3).in("a+4"); s.t(960, 620, "4 5 ?", 130).in("2"); s.t(700, 800, "4 5 {r:0}", 110).in("b-0.6"); s.t(1220, 800, "4 5 {r:9}", 110).in("b"); } },
  ],
  turn: [["Which of these can be divided by 3?   231, 232, 235", "Which of these can be divided by three? Two hundred and thirty-one, two hundred and thirty-two, or two hundred and thirty-five.", "231 (2 + 3 + 1 = 6)"], ["5_6 can be divided by 4. Which digits can be hidden?", "Five, something, six, can be divided by four. Which digits can be hidden?", "1, 3, 5, 7 or 9 (16, 36, 56, 76 and 96 are multiples of 4)"], ["The number 5a3b can be divided by 45. Find all possible digits a and b.", "The four-digit number five, A, three, B, can be divided by forty-five. Find all possible digits A and B.", "5130 and 5535. It must end in 0 or 5, and the digit sum must be a multiple of 9."]],
  next: ["Negative numbers", "Next time we go below zero."],
});
lesson({
  id: "M1.10", yt: "1 − 2 + 3 − 4 ... − 100: Solve It in One Look", card: "Negative numbers",
  about: "One minus two plus three minus four, all the way to minus one hundred. It looks endless, but pairs make it tiny. On the way we learn how to add and take away below zero.",
  learn: ["Numbers below zero, on a lift and on the number line", "Adding and taking away negative numbers", "Pairing terms in a long sum"],
  tags: ["negative numbers", "alternating sum", "number line"], thumb: { scene: 0, at: "a+2", words: "How low does it go?", col: "#1f5fa8" },
  scenes: [
    { k: "puzzle", say: [
      "Here is a long line. One, minus two, plus three, minus four, plus five, minus six. It goes on like this, all the way to plus ninety-nine, [a!ding]minus one hundred.",
      "What is the answer? Is it a big number? Is it [b]zero? Or is it something else?",
      "Nobody wants to work out one hundred steps. There must be a [c]pattern."],
      try: ["Look at the first few numbers, and try.", "A hint. Put your finger on one minus two. What is it? Now look at three minus four."], hint: "take the numbers two at a time",
      draw: (s) => { s.t(960, 330, "1 {r:− 2} + 3 {r:− 4} + 5 {r:− 6} + ... + 99 {r:− 100}", 110).in("1"); s.t(960, 560, "= ?", 190, { c: "b" }).in("a+0.8", "pop"); s.kid(300, 900, 1.2, "noor", { mood: "hmm", look: [0.6, -0.6] }); s.kid(1620, 900, 1.2, "sami", { mood: "hmm", look: [-0.6, -0.6] }); } },
    { k: "idea", name: "Below zero", say: [
      "First, what is a number below zero? Think of a lift in a tall building. The street is floor [a]zero. Above it are floors one, two, three. Below it, the car park has floors [b!pop]minus one, minus two, minus three.",
      "You are on floor two, and you go down five floors. Two, one, zero, minus one, minus two, [c!ding]minus three. So two minus five is minus three.",
      "Now you are on minus three, and you go up four. [d!ding]One. So minus three plus four is one.",
      "What does it mean to take away a negative number? Imagine you owe a friend four rupees. That is minus four. Now the friend says: [e]forget it. Your debt is taken away. You are four rupees better off!",
      "So taking away minus four is the same as [f!ding]adding four. Minus, minus becomes plus."],
      draw: (s) => {
        const Y = (v) => 560 - v * 108; for (let v = -3; v <= 3; v++) { s.box(520, Y(v), 460, 100, v > 0 ? "#dcebf5" : v ? "#e2d6c3" : "#f7e3a8", { st: "rule", r: 4 }).in(v < 0 ? "b+" + -v * 0.3 : v ? "a+" + (0.6 + v * 0.3) : "a-0.8"); s.t(820, Y(v), String(v).replace("-", "−"), 62, { c: v < 0 ? "r" : v ? "b" : "k" }).in(v < 0 ? "b+" + -v * 0.3 : v ? "a+" + (0.6 + v * 0.3) : "a-0.8"); }
        const lift = s.g(520, Y(0), (q) => { q.box(0, 0, 90, 88, "red", { r: 8 }); q.dot(0, -12, 13, "#c98f63"); q.box(0, 22, 40, 36, "gold", { r: 8 }); }).in("1"); lift.mv("2", 520, Y(2), 1).mv("2+3.5", 520, Y(-3), 3.5).mv("3+2", 520, Y(1), 2.5);
        s.t(1340, 260, "2 − 5 = {@c:{r:−3}}", 100).in("2+2"); s.t(1340, 400, "−3 + 4 = {@d:{b:1}}", 100).in("3"); s.box(1340, 610, 620, 150, "#fffdf7", { st: "gold", r: 14 }).in("4+3").fd("e", 0.35); s.t(1340, 610, "I owe 4 rupees:  −4", 60, { c: "r" }).in("4+3").fd("e", 0.35); s.no(1340, 610, 1.6).in("e"); s.t(1340, 830, "− (−4) = + 4", 110, { c: "e" }).in("f");
      } },
    { k: "solve", say: [
      "Back to the long line. Take the numbers two at a time. One minus two is [a!pop]minus one.",
      "Three minus four is [b!pop]minus one. Five minus six, [c!pop]minus one again. Every pair gives minus one!",
      "So the only question is: how many pairs are there? The numbers go from one to one hundred. Two in each pair. That makes [d!ding]fifty pairs.",
      "Fifty times minus one is [e!ding]minus fifty. That is the answer.",
      "A line of one hundred numbers became one small multiplication. We did not calculate more. We [f]looked better.",
      "A good habit is to check with a shorter line. One minus two plus three minus four. Two pairs, so minus two. And step by step: minus one, two, [g!ding]minus two. It fits."],
      draw: (s) => { const P = [["1 − 2", "a", 300], ["3 − 4", "b", 640], ["5 − 6", "c", 980], ["99 − 100", "c+1.5", 1560]]; P.forEach(([t, m, x], i) => { s.box(x, 280, i === 3 ? 400 : 300, 150, "#fffdf7", { st: "blue", r: 24, t, tc: "k", size: 84 }).in("1+" + i * 0.3); s.arr(x, 370, x, 440, "gold", 10).in(m); s.t(x, 500, "−1", 110, { c: "r" }).in(m, "pop"); }); s.t(1235, 280, "+ ...", 80, { c: "q" }).in("1+0.8"); [470, 810].forEach((x) => s.t(x, 280, "+", 80, { c: "q" }).in("1+0.8")); s.t(960, 660, "100 numbers = 50 pairs", 84).in("d"); s.t(960, 800, "50 × (−1) = {r:−50}", 120).in("e-0.6"); s.t(960, 960, "check:  1 − 2 + 3 − 4 = −2  {@g:{e:(2 pairs)}}", 70, { c: "q" }).in("6+2"); s.stars("e", 1230, 800); } },
    { k: "more", say: [
      "One more. What is the largest answer you can make from these three numbers: [a!pop]minus five, two, and minus three, if you may subtract one of them from another?",
      "Let us put them on the [b]number line. Minus five is far on the left. Two is on the right.",
      "Subtracting means finding the distance, with a direction. The largest distance is from minus five up to two. That is [c!ding]seven steps.",
      "So two minus minus five is [d!ding]seven. It is more than any other pair gives.",
      "Notice how a negative number can make an answer bigger. The largest answer often hides behind a minus, minus."],
      draw: (s) => { s.cards(960, 250, ["−5", "2", "−3"], 190, { size: 110 }).forEach((n, i) => n.in("a+" + i * 0.5)); const L = s.nl(260, 1660, 620, -6, 4, { size: 56 }); L.in("b-0.5"); [[-5, "red"], [2, "blue"], [-3, "green"]].forEach(([v, c], i) => s.dot(L.X(v), 620, 24, c).in("b+" + (0.5 + i * 0.6))); L.jump("c-0.6", -5, 2, "7", "gold", 130); s.t(960, 860, "2 − (−5) = 2 + 5 = {e:7}", 110).in("d-1"); } },
    { k: "trap", say: [
      "Two traps. The first: thinking that [a!oops]minus ten is bigger than minus two, because ten is bigger than two. On the lift, minus ten is far deeper. So minus ten is smaller.",
      "The second: counting one hundred pairs instead of [b!ding]fifty. One hundred numbers, two in each pair, fifty pairs. Always ask what you are counting."],
      draw: (s) => { const L = s.nl(260, 1660, 380, -12, 2, { step: 2, size: 56 }); L.in("1"); s.dot(L.X(-10), 380, 26, "red").in("1+2"); s.dot(L.X(-2), 380, 26, "blue").in("1+3.5"); s.t(960, 560, "−10 is {r:smaller} than −2", 90).in("a+2"); s.t(960, 800, "100 numbers = {p:50} pairs", 90).in("b"); } },
  ],
  turn: [["−7 + 12 = ?", "Minus seven plus twelve.", "5"], ["3 − 8 − (−5) = ?", "Three, minus eight, minus minus five.", "0 (3 − 8 = −5, and taking away −5 adds 5)"], ["1 − 2 + 3 − 4 + ... + 97 − 98 + 99 = ?", "One, minus two, plus three, minus four, and so on, but this time stop at plus ninety-nine.", "50 (49 pairs give −49, and 99 is left alone)"]],
  next: ["Powers and square roots", "Next time we double a number ten times, and it grows faster than you think."],
});
lesson({
  id: "M1.11", yt: "The Last Digit of 2 to the Power 100", card: "Powers and square roots",
  about: "What is the last digit of 2 to the power 10? And of 2 to the power 100, a number with 31 digits? The last digits walk in a circle, and that is all you need.",
  learn: ["What a power is, and how fast powers grow", "Squares and square roots as the area and side of a square", "Last digits repeat in a cycle"],
  tags: ["powers", "square root", "last digit", "exponents"], thumb: { scene: 2, at: "c+1", words: "What is the last digit?", col: "#2f7a3b" },
  scenes: [
    { k: "puzzle", say: [
      "Take a sheet of paper and fold it in half. Now it has two layers. Fold it again, [a!pop]four layers. Again, [b!pop]eight. The number doubles every time.",
      "After ten folds there would be two times two times two, ten times over. We write that as [c!ding]two to the power ten.",
      "Here is the question. What is the [d!ding]last digit of two to the power ten?",
      "And if that is too easy for you: what is the last digit of two to the power [e]one hundred?"],
      try: ["Try the first question now.", "A hint. Write down two, four, eight, sixteen, and keep doubling. Watch only the last digit."], hint: "keep doubling, and watch the last digit",
      draw: (s) => { for (let k = 0; k < 4; k++) { const n = 2 ** k, x = 360 + k * 400; for (let i = 0; i < n; i++) s.box(x, 420 - i * 22, 300 / (k ? 1.25 : 1) , 18, ["blue", "red", "gold", "green"][k], { r: 4 }).in(["1", "1+3", "a", "b"][k] + "+" + (i * 0.05).toFixed(2)); s.t(x, 500, n + (k ? " layers" : " layer"), 56, { c: "q" }).in(["1", "1+3", "a", "b"][k]); } s.t(960, 610, "2 × 2 × 2 × 2 × 2 × 2 × 2 × 2 × 2 × 2 = {r:2^10}", 72).in("2+2"); s.t(960, 730, "last digit of 2^10 = {r:?}", 90).in("d"); s.t(960, 845, "last digit of 2^{100} = {b:?}", 72).in("e"); } },
    { k: "idea", name: "What a power means", say: [
      "A power is a short way to write a long multiplication. Two to the power [a!pop]three means two times two times two. The small number tells you how many times.",
      "Some powers have a picture. [b!pop]Five to the power two is five times five. It fills a square with side five. So we say five squared. It is twenty-five.",
      "[c!pop]Three to the power three fills a cube with side three. So we say three cubed. It is twenty-seven.",
      "Now go backwards. I have a square made of [d!pop]forty-nine tiles. How long is its side? Seven, because seven times seven is forty-nine.",
      "The side of a square is called the [e!ding]square root. The square root of forty-nine is seven. It has its own sign, like a little roof.",
      "So squaring takes the side and gives the area. The square root takes the area and gives [f]the side back."],
      draw: (s) => {
        s.t(960, 170, "2^3 = 2 × 2 × 2 = 8", 90).in("a").out("4-0.3"); s.grid(560, 510, 5, 5, 80, "blue").in("b", "fill", 1).out("4-0.3"); s.t(560, 800, "5^2 = 25", 90, { c: "b" }).in("b+2").out("4-0.3"); const c = s.prop(1230, 660, "cubes", 1, 3, 3, 3, 88, "#c8381a"); c.in("c").out("4-0.3"); s.t(1400, 800, "3^3 = 27", 90, { c: "r" }).in("c+2").out("4-0.3");
        s.grid(560, 480, 7, 7, 78, "gold").in("4", "fill", 1.5); s.t(560, 830, "49 tiles", 70, { c: "g" }).in("d"); s.brace(290, 830, 185, "7", { up: true, size: 60 }).in("d+3"); s.t(1330, 330, "7^2 = 49", 110).in("d+4"); s.t(1330, 500, "{rt:49} = {r:7}", 130).in("e"); s.t(1330, 700, "side → area:  square", 64, { c: "b" }).in("6"); s.t(1330, 800, "area → side:  root", 64, { c: "r" }).in("f-1");
      } },
    { k: "solve", say: [
      "Now the last digit. Keep doubling. Two, four, eight, [a!pop]sixteen, thirty-two, sixty-four, one hundred and twenty-eight, two hundred and fifty-six, five hundred and twelve, one thousand and [b!pop]twenty-four.",
      "So two to the power ten is one thousand and twenty-four, and the last digit is [c!ding]four.",
      "But look at the last digits only. Two, four, eight, six. Then two, four, eight, six again! They walk around in a [d!whoosh]circle of four steps.",
      "Why must it repeat? The last digit of the next number depends only on the last digit [e]before it. After six comes two, because twice six is twelve. And then the circle starts again.",
      "So for two to the power one hundred, we do not need the huge number. One hundred divided by four is twenty-five, and [f!pop]nothing is left over. We finish at the end of a circle.",
      "The end of the circle is [g!ding]six. So two to the power one hundred ends in six. And that number has thirty-one digits!"],
      draw: (s) => { const v = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]; v.forEach((n, i) => { const t = String(n), x = 190 + i * 172, m = i < 3 ? "1+" + (1.6 + i * 0.6) : i === 9 ? "b" : "a+" + ((i - 3) * 1.15).toFixed(2); s.t(x, 220, `{q:2^{${i + 1}}}`, 50).in(m); s.t(x, 320, `${t.slice(0, -1)}{r:${t.slice(-1)}}`, 72).in(m); }); s.ring(190 + 9 * 172 + 50, 318, 38, 46, "red", 8).in("c");
        const cx = 560, cy = 720, R = 210, d = ["2", "4", "8", "6"], a = (i) => ((90 - i * 90) * Math.PI) / 180; s.ln(`M${cx} ${cy - R}A${R} ${R} 0 1 1 ${cx - 0.1} ${cy - R}`, "gold", 12).in("d", "draw", 1.5); d.forEach((t, i) => s.dot(cx + R * Math.cos(a(i)), cy - R * Math.sin(a(i)), 62, i === 3 ? "red" : "blue", { t, size: 70 }).in("d+" + i * 0.35)); const w = s.dot(cx, cy - R, 20, "ink", { o: 0 }); w.b.setAttribute("stroke", "#22252b"); w.in("5").fn((o, t) => { const u = Math.max(0, t - s.at("5")) * 1.6; const e = Math.min(u, 15); o.x = cx + (R + 88) * Math.cos(Math.PI / 2 - (e * Math.PI) / 2); o.y = cy - (R + 88) * Math.sin(Math.PI / 2 - (e * Math.PI) / 2); });
        s.t(1330, 560, "after 6 comes 2:  2 × 6 = 12", 64).in("e"); s.t(1330, 720, "100 = 4 × 25 + {r:0}", 90).in("f-2"); s.t(1330, 890, "2^{100} ends in {r:6}", 104).in("g"); } },
    { k: "more", say: [
      "One more. What is the last digit of [a!pop]three to the power two thousand and twenty-six?",
      "Find the circle. Three. Three times three is nine. Three times nine is twenty-seven, so seven. Three times seven is twenty-one, so one. And then three again. The circle is [b!pop]three, nine, seven, one.",
      "Four steps again. So divide the power by four. Two thousand and twenty-four is a multiple of four, so [c!pop]two steps are left over.",
      "Two steps into the circle: three, [d!ding]nine. The last digit is nine.",
      "Contests love to use the number of the year. Do not be afraid of it. Find the circle, divide, and look at the remainder."],
      draw: (s) => { s.t(960, 220, "last digit of 3^{2026}", 110).in("a-0.5"); ["3", "9", "7", "1"].forEach((t, i) => { const n = s.box(510 + i * 300, 470, 170, 170, i === 1 ? "green" : "blue", { t, size: 110, r: 30 }).in("2+" + (0.8 + i * 1.6)); if (i < 3) s.arr(610 + i * 300, 470, 710 + i * 300, 470, "gold", 12).in("2+" + (1.8 + i * 1.6)); if (i === 1) n.pulse("d", 0.4); }); s.ln("M1410 570Q960 730 510 570", "gold", 10).in("b"); s.t(960, 780, "2026 = 4 × 506 + {r:2}", 100).in("c-1.5"); s.t(960, 930, "two steps: 3, then {e:9}", 90).in("d-1.2"); } },
    { k: "trap", say: [
      "The trap: two to the power three is [a!oops]not two times three. Two times three is six. Two to the power three is eight.",
      "With small numbers you may not notice. But two times ten is twenty, and two to the power ten is one thousand and twenty-four. [b!ding]Powers explode."],
      draw: (s) => { s.t(620, 280, "2 × 3 = 6", 100, { c: "b" }).in("1+2"); s.t(1300, 280, "2^3 = 8", 100, { c: "r" }).in("a+3"); s.box(620, 850, 200, 14, "blue", { r: 2 }).in("2+2"); s.t(620, 930, "2 × 10 = 20", 66, { c: "b" }).in("2+2"); s.box(1300, 640, 200, 430, "red", { r: 4 }).in("2+4"); s.t(1300, 930, "2^{10} = 1024", 66, { c: "r" }).in("2+4"); } },
  ],
  turn: [["3^4 = ?", "Three to the power four.", "81"], ["{rt:144} + {rt:25} = ?", "The square root of one hundred and forty-four, plus the square root of twenty-five.", "17 (12 + 5)"], ["What is the last digit of 7^{50}?", "What is the last digit of seven to the power fifty?", "9. The circle is 7, 9, 3, 1, and 50 = 4 × 12 + 2, so we stop at the second place."]],
  next: ["Clever calculation", "Next time: ninety-nine times one hundred and one, in one breath."],
});
lesson({
  id: "M1.12", yt: "99 × 101 in One Breath: Clever Calculation", card: "Clever calculation",
  about: "99 × 101 and 25 × 37 × 4, in your head, in seconds. Contest problems are built so that a clever eye beats a fast hand. Here are the three moves you will use most.",
  learn: ["Changing the order to meet a friendly number", "Going to the nearest hundred and coming back", "Taking out what two products share"],
  tags: ["mental math", "calculation tricks", "distributive law"], thumb: { scene: 0, at: "2.end", words: "No paper allowed", col: "#c8381a" },
  scenes: [
    { k: "puzzle", say: [
      "Two questions, and no paper allowed. Ninety-nine times [a!pop]one hundred and one.",
      "And [b!pop]twenty-five times thirty-seven times four.",
      "If you start to calculate from the left, you will need a long time. But somebody who [c!ding]looks first needs about five seconds."],
      try: ["Look first. Then try.", "A hint. Ninety-nine is almost one hundred. And what is twenty-five times four?"], hint: "99 is almost 100, and 25 × 4 = ?",
      draw: (s) => { s.box(960, 330, 1100, 230, "#fffdf7", { st: "red", r: 40 }).in("1"); s.t(960, 330, "99 × 101", 150).in("a-0.5"); s.box(960, 640, 1100, 230, "#fffdf7", { st: "blue", r: 40 }).in("2-0.2"); s.t(960, 640, "25 × 37 × 4", 150).in("b"); } },
    { k: "idea", name: "Three clever moves", say: [
      "Move one. [a]Change the order. When you only multiply, you may multiply in any order. So look for friends. Two and five make ten. Four and twenty-five make [b!ding]one hundred. Eight and one hundred and twenty-five make one thousand.",
      "Move two. [c]Go to a round number, and come back. Forty-nine times six? Fifty times six is three hundred. That is one six too many. So [d!ding]two hundred and ninety-four.",
      "Move three. [e]Take out what is shared. Look at seven times eight, plus seven times two. That is eight sevens and two more sevens.",
      "Together that is [f!whoosh]ten sevens. [g!ding]Seventy! You can see it in the picture. Two rectangles of the same height, pushed together.",
      "Three moves: order, round, share. Before you calculate anything, ask which one fits."],
      draw: (s) => {
        [["a", "1. Change the order", "r"], ["c", "2. Go round, come back", "b"], ["e", "3. Take out what is shared", "e"]].forEach(([m, t, c], i) => s.t(120, 190 + i * 270, t, 72, { a: "left", c, w: 900 }).in(m));
        s.t(180, 290, "2 × 5 = 10    {@b-1:4 × 25 = 100}    {@b+1.5:8 × 125 = 1000}", 66, { a: "left" }).in("a+5"); s.t(180, 560, "49 × 6 = 50 × 6 − 6 {@d:= {b:294}}", 66, { a: "left" }).in("c+2"); s.t(180, 830, "7 × 8 + 7 × 2 {@f:= 7 × 10} {@g:= {e:70}}", 66, { a: "left", w: 1000 }).in("e+2");
        s.grid(1330, 770, 8, 7, 50, "green").in("3+4", "fill", 1); s.grid(1650, 770, 2, 7, 50, "gold").in("3+6", "fill", 0.6).mv("f", 1580, 770);
      } },
    { k: "solve", say: [
      "Now our two questions. Twenty-five times thirty-seven times four. Which move? [a!whoosh]Order. Bring the four next to the twenty-five.",
      "Twenty-five times four is one hundred. And one hundred times thirty-seven is [b!ding]three thousand seven hundred. Done.",
      "Next, ninety-nine times one hundred and one. Which move? Round, and come back. One hundred times one hundred and one is [c!pop]ten thousand one hundred.",
      "But we wanted only ninety-nine of them. So take one hundred and one away. That leaves [d!ding]nine thousand nine hundred and ninety-nine.",
      "What a beautiful answer. It is just one less than ten thousand. One less than one hundred times one hundred.",
      "Is that an accident? Remember nineteen times twenty-one: three hundred and ninety-nine, one less than twenty times twenty. The picture shows [e]why. Take a square. Cut a strip off the top, and turn it to the side. It fits, but one small [f!oops]corner sticks out. Always one less."],
      draw: (s) => {
        const a = s.t(760, 200, "25", 120, { c: "r" }).in("1"), b = s.t(1120, 200, "37", 120).in("1").mv("a", 1300, 200), c = s.t(1480, 200, "4", 120, { c: "r" }).in("1").mv("a", 1010, 200); a.x = 440; b.x = 720; c.x = 960; b.keys[0][2].x = 960; c.keys[0][2].x = 690; s.t(580, 200, "×", 100, { c: "q" }).in("1"); s.t(840, 200, "×", 100, { c: "q" }).in("1"); s.t(1400, 200, "= 100 × 37 = {r:3700}", 84, { w: 900 }).in("b-2");
        s.t(130, 400, "99 × 101 = 100 × 101 − 101", 84, { a: "left" }).in("3").out("6-0.2"); s.t(130, 540, "= {@c:10100 − 101} {@d:= {b:9999}}", 100, { a: "left" }).in("c-1").out("6-0.2"); s.t(130, 700, "9999 = 100 × 100 − 1", 84, { a: "left", c: "e" }).in("5+3").out("6-0.2");
        const z = 62, ox = 600, oy = 420; s.grid(ox + 3.5 * z, oy + 4 * z, 8, 7, z, "blue").in("6", "fill", 0.8); const st = s.grid(ox + 3.5 * z, oy, 8, 1, z, "red").in("6", "fill", 0.8); st.mv("e+3.5", ox + 8 * z + z * 0.2, oy + 4.5 * z, 1.6).rot("e+3.5", 90, 1.6); s.t(1420, 560, "8 × 8 = 64", 80).in("e"); s.t(1420, 690, "7 × 9 = 63", 80, { c: "r" }).in("f"); s.t(1420, 820, "one less!", 80, { c: "p" }).in("f+1.5"); s.box(ox + 8 * z + z * 0.2, oy + 8 * z, z, z, "red", { o: 0, st: "purple", sw: 9, r: 4 }).in("f").pulse("f+0.5", 0.4);
      } },
    { k: "more", say: [
      "One more, with move three. Work out thirty-six times forty-seven, plus thirty-six times [a!pop]fifty-three.",
      "Do not multiply yet! Both parts share the [b]thirty-six. So we have forty-seven of them, and then fifty-three more.",
      "Forty-seven and fifty-three make [c!ding]one hundred. So it is one hundred times thirty-six: [d!ding]three thousand six hundred.",
      "Whenever a problem in a contest shows you the same number twice, it is waving at you. It wants to be [e]taken out."],
      draw: (s) => { s.t(960, 230, "{r:36} × 47 + {r:36} × 53", 130).in("1"); s.box(715, 480, 658, 170, "blue", { t: "36 × 47", size: 76, r: 6 }).in("b"); s.box(1420, 480, 742, 170, "green", { t: "36 × 53", size: 76, r: 6 }).in("b+1.5"); s.t(960, 720, "= {r:36} × (47 + 53) {@c:= {r:36} × 100}", 96).in("3-0.3"); s.t(960, 890, "= {e:3600}", 130).in("d", "pop"); } },
    { k: "trap", say: [
      "The trap is starting too fast. Many children see numbers and begin to [a!oops]calculate at once. In a contest you may have ninety seconds for a question.",
      "Give the first five seconds to your [b!ding]eyes. Is there a friendly pair? A number close to one hundred? Something shared? Then calculate. The rule is: first look, then think, then do."],
      draw: (s) => { ["Look", "Think", "Do"].forEach((t, i) => { s.box(460 + i * 500, 480, 380, 260, ["red", "blue", "green"][i], { t, size: 120, r: 40 }).in("2+" + (1 + i * 0.8)); if (i < 2) s.arr(660 + i * 500, 480, 760 + i * 500, 480, "gold", 16).in("2+" + (1.5 + i * 0.8)); }); s.t(960, 800, "a pair?   close to 100?   something shared?", 72, { c: "q" }).in("b"); } },
  ],
  turn: [["5 × 17 × 2 = ?", "Five times seventeen times two.", "170 (5 × 2 = 10 first)"], ["98 × 25 = ?", "Ninety-eight times twenty-five.", "2450 (100 × 25 = 2500, take away 2 × 25 = 50)"], ["2026 × 2026 − 2025 × 2027 = ?", "Two thousand and twenty-six times itself, minus two thousand and twenty-five times two thousand and twenty-seven.", "1. It is the square picture again: (n − 1)(n + 1) is always one less than n × n."]],
  next: ["What a fraction is", "That is the end of the first module. Next we cut numbers into pieces: fractions."],
});
