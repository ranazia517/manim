import { om } from "./OM-kit.mjs";
om({
  yt: "Algebra: 7 Exam-Style Questions with the Marks",
  about: "Seven exam-style questions on the whole algebra unit, each with the marks: algebraic fractions, simultaneous equations, a quadratic from a word problem, sequences, proportion, graphs and functions. Pause, try, compare.",
  learn: ["Algebraic fractions", "Simultaneous equations", "A quadratic from a story", "Sequences and proportion", "Curves and functions"],
  tags: ["algebra exam questions", "past paper style", "O Level Mathematics", "4024 algebra"],
  thumb: { scene: 0, at: "2.end", words: ["7 exam", "questions"], view: [90, 110, 1750] },
  scenes: [
    { k: "hook", chapter: "How to use this lesson",
      say: ["Seven questions from the whole algebra unit. Thirty-four marks, so about thirty-eight [z]minutes in a real exam.", "Take paper. For every question: pause, try it yourself, then compare line by [a!pop]line. The small letters show where the marks come [b]from.", "M is for a correct method, A for a correct answer, B for a mark you get [c!ding*0.4]directly. Ready?"],
      draw: (s) => { const T = [["1", "Fractions", 4, "blue"], ["2", "Two equations", 4, "red"], ["3", "A story", 6, "green"], ["4", "Sequences", 5, "gold"], ["5", "Proportion", 4, "purple"], ["6", "A curve", 5, "teal"], ["7", "Functions", 6, "orange"]]; T.forEach(([n, t, k, c], i) => { const x = i < 4 ? 300 + i * 440 : 520 + (i - 4) * 440, y = i < 4 ? 330 : 590; s.box(x, y, 400, 210, "#fffdf7", { st: c, sw: 8, r: 26 }).in(0.3 + i * 0.35); s.t(x, y - 45, n, 84, { b: 1 }).in(0.3 + i * 0.35); s.t(x, y + 45, t, 54).in(0.3 + i * 0.35); }); [["M1", "method", 480], ["A1", "answer", 960], ["B1", "directly", 1440]].forEach(([a, b, x], i) => s.t(x, 860, a + "  " + b, 70, { c: ["b", "e", "g"][i] }).in(UP("3+0.4", i * 1.8))); } },
    { k: "exam", tag: "Question 1", chapter: "Question 1: algebraic fractions", q: r`(a) Simplify $\;\frac{x^2 - 9}{x^2 + 5x + 6}$.${"\n"}(b) Write as a single fraction $\;\frac{3}{x} - \frac{2}{x + 1}$.`, marks: "2 + 2",
      say: ["Factorise first, then cancel.", ["Pause the video.", 10], "Part a. The top is a difference of two squares: x minus three, x plus three. The bottom: x plus two, x plus [a]three.", "Cancel x plus three. x minus three over x plus [b!ding*0.4]two.", "Part b. The common bottom is x times x plus one. Three times x plus one, minus two [c]x.", "On top: three x plus three minus two x, that is x plus [d!ding*0.4]three."],
      work: [["a-4", r`\frac{(x - 3)(x + 3)}{(x + 2)(x + 3)}`, "M1"], ["b-1.4", r`!\frac{x - 3}{x + 2}`, "A1", "(a)"], ["c-2", r`\frac{3(x + 1) - 2x}{x(x + 1)}`, "M1"], ["d-1", r`!\frac{x + 3}{x(x + 1)}`, "A1", "(b)"]], lay: { size: 52, gap: 10 } },
    { k: "exam", tag: "Question 2", chapter: "Question 2: simultaneous equations", q: r`Five samosas and two juices cost $\char36 6.10$. Three samosas and four juices cost $\char36 6.50$. Find the price of one samosa and of one juice.`, marks: 4,
      say: ["Choose letters: s for a samosa, j for a juice, in [z]dollars.", ["Pause the video.", 10], "Two equations: five s plus two j is six point one. Three s plus four j is six point [a]five.", "Double the first one: ten s plus four j is twelve point two. Now subtract the second: seven s is five point [b!pop]seven.", "Hmm. Five point seven over seven is not a nice price. Check"] },
  ],
});
