"""Module 1, The language of math: words and pictures of its ten lessons."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from build import *

script("1.1-what-ml-does-with-math", title="What machine learning does with math", yt="What Machine Learning Actually Does With Math | ML Math 1.1",
 about="Machine learning can look like magic. Underneath, it is a function with adjustable knobs, a way to measure how wrong it is, and a rule for turning the knobs until it is less wrong. This lesson shows the whole idea on one small example: an ice cream shop guessing tomorrow's sales from the temperature.",
 learn=["What a model is: a function with adjustable numbers inside", "What the error, or loss, measures", "What \"training\" means", "Why the course needs algebra, vectors, calculus and probability"],
 refs=[MML + " (chapter 1 and chapter 8)", GBC + " (chapter 5)"], tags=["machine learning for beginners", "linear regression", "what is a model"],
 lines=[
 ("shop","You run an ice cream shop. On warm days you sell more.",.4,"The ice cream shop"),
 ("dots","Each dot is one day: how warm it was, and how many you sold.",.6),
 ("ask","Tomorrow will be thirty degrees. How many should you make?",.7),
 ("model","Draw a line through the dots, and read off the answer. That line is a model.",.5,"A model is a line with knobs"),
 ("knobs","It has two knobs. One tilts the line. The other slides it up and down.",.7),
 ("bad","Set the knobs badly, and the line misses.",.4,"Measuring the error"),
 ("gaps","Each gap is a mistake. Square the gaps, take their average, and you get one number: the error.",.7),
 ("learn","Now turn the knobs, and watch the error fall.",1.2,"Learning is turning the knobs"),
 ("best","When no small turn makes it smaller, stop. The machine has learned.",.6),
 ("predict","At thirty degrees, the line says about sixty five.",.8),
 ("big","A large language model does the same thing. It just has billions of knobs instead of two.",.8,"From two knobs to billions"),
 ("why","That is why we need math. Vectors hold the data. Calculus says which way to turn each knob. Probability handles what we cannot be sure of.",.8,"Where the math comes in"),
 ("quiz","Your turn. If the line sits above every dot, which way should you slide it?",3.5,"Your turn"),
 ("answer","Down. Every gap shrinks at once.",.7),
 ("end","Learning means turning knobs until the error is small.",1)])
script("1.2-numbers-variables-equations", title="Numbers, variables and equations", yt="Equations Are Balance Scales | ML Math 1.2",
 about="An equation says that two things weigh the same. Solving it means keeping the scale level while you clear everything away from the unknown. This lesson solves one with a taxi fare, then covers inequalities, the rule about flipping the sign, and absolute value as distance.",
 learn=["What a variable is", "How to solve a simple equation by doing the same thing to both sides", "What an inequality says, and why multiplying by a negative number flips it", "Absolute value as distance, and how ML uses it to measure error"],
 refs=[ALG + " (chapter 2)"], tags=["algebra basics", "solving equations", "inequalities", "absolute value"],
 lines=[
 ("taxi","A taxi costs two dollars to get in, and three dollars for every kilometre.",.5,"The taxi ride"),
 ("paid","You paid eleven. How far did you go?",.7),
 ("x","Call the distance x. A letter is just a number we do not know yet.",.6,"A letter for the unknown"),
 ("eqn","Three x plus two equals eleven. Think of it as a scale that balances.",.8,"Keep the scale balanced"),
 ("sub","Take two from both sides, and it still balances.",.8),
 ("div","Split both sides into three equal parts, and keep one. So x is three. Three kilometres.",.9),
 ("rule","That is all of algebra: do the same thing to both sides, until x stands alone.",.8),
 ("ineq","Now say you have at most fourteen dollars. The same steps give x is at most four. Not one answer, but a whole stretch.",.8,"Inequalities"),
 ("flip","One warning. Two is less than three. Multiply both by minus one, and the order flips. Minus two is greater than minus three.",.9),
 ("abs","The last idea is distance. These two bars mean how far a number is from zero, whichever side it is on.",.7,"Absolute value"),
 ("err","Machine learning uses it to measure a mistake. Guess ten when the truth is seven, or guess four. Both are wrong by three.",.8),
 ("quiz","Your turn. Two x minus one equals seven. What is x?",4,"Your turn"),
 ("answer","Add one: two x is eight. Halve it: x is four.",.8),
 ("end","An equation is a balance. Keep it level, and the unknown walks out.",1)])
script("1.3-functions-as-machines", title="Functions as machines", yt="Functions Are Machines: Input, Output, Repeat | ML Math 1.3",
 about="A function takes a number in and gives exactly one number out. This lesson builds one as a machine, turns its inputs and outputs into a graph, chains two machines together, and runs one backwards. A neural network is a long chain of machines like these.",
 learn=["What a function is, and how to read f(x)", "How a graph records a function's behaviour", "Domain and range", "Composition, and why order matters", "When a function has an inverse"],
 refs=[ALG + " (chapter 3)", GBC + " (chapter 6, networks as chains of functions)"], tags=["functions", "domain and range", "function composition", "inverse function"],
 lines=[
 ("machine","A function is a machine. A number goes in, and one number comes out.",.6,"The machine"),
 ("rule","This machine doubles its input, then adds one. We write f of x equals two x plus one.",.8),
 ("feed","Put in one, and out comes three. Put in two, and you get five. Put in three, and you get seven.",.8),
 ("graph","Mark every pair as a dot: input across, output up. Fill in all the inputs between, and you see the whole machine at once. This is its graph.",.9,"From machine to graph"),
 ("domain","The inputs it accepts are its domain. The outputs it can reach are its range.",.8,"Domain and range"),
 ("chain","Machines can be chained. The second one, g, squares whatever it gets.",.6,"Chaining machines"),
 ("two","Send in two. The first gives five. The second gives twenty five.",.8),
 ("order","Swap the order, and two becomes four, then nine. Order matters.",.9),
 ("inverse","Can you run a machine backwards? For f, yes. Take away one, then halve. Five goes back to two.",.8,"Running it backwards"),
 ("square","For squaring, no. Nine could have come from three, or from minus three. Two inputs share one output.",.9),
 ("net","A neural network is a long chain of simple machines, each one feeding the next.",.8,"Why ML cares"),
 ("quiz","Your turn. Send one through f, and then through g.",3.5,"Your turn"),
 ("answer","One becomes three. Three becomes nine.",.8),
 ("end","A function is a machine: one input, one output, and you can chain them.",1)])
script("1.4-lines-parabolas-polynomials", title="Lines, parabolas and polynomials", yt="Lines, Parabolas and Polynomials, Visually | ML Math 1.4",
 about="Slope is how much you climb for each step to the right. Add a squared term and the line bends into a parabola; add higher powers and you get more bends. This lesson shows what each number in the formula does to the picture, and why too many bends is a real problem in machine learning.",
 learn=["Slope and intercept", "What the squared term does to a line", "Roots: where a curve crosses zero", "How the degree limits the number of bends", "A first look at overfitting"],
 refs=[ALG + " (chapters 4 and 5)", MML + " (chapter 8, overfitting)"], tags=["linear functions", "parabola", "polynomials", "slope and intercept"],
 lines=[
 ("walk","Walk along a line. For every step right, how much do you climb? That number is the slope.",.6,"Slope and intercept"),
 ("two","Here you climb one for every two steps. The slope is one half.",.7),
 ("tilt","A bigger slope is steeper. Zero is flat. Negative goes downhill.",.9),
 ("cut","The other number says where the line crosses the vertical axis. It is called the intercept.",.9),
 ("bend","Now add x squared, and the line bends into a parabola.",.8,"The parabola"),
 ("sign","A positive number in front opens it upward. A negative one turns it over.",1),
 ("roots","Where does it cross zero? Those points are the roots. For x squared minus two x minus three, they are minus one and three.",.8,"Roots"),
 ("factor","You can see them in the formula. Write it as x plus one, times x minus three. Either piece at zero makes the whole thing zero.",.9),
 ("low","Halfway between the roots sits the lowest point. In machine learning, we are often hunting for exactly that.",.9),
 ("cubic","Add x cubed, and the curve can bend twice. Each higher power allows one more bend.",.8,"More powers, more bends"),
 ("fit","That sounds useful. But give a curve enough bends, and it will hit every dot, and swing wildly in between.",.8,"Too many bends"),
 ("over","That is called overfitting. It has memorised the dots, and missed the pattern.",.9),
 ("quiz","Your turn. Where does x squared minus four cross zero?",3.5,"Your turn"),
 ("answer","At two, and at minus two.",.8),
 ("end","Slope tilts, squares bend, and roots are where you hit zero.",1)])
script("1.5-exponentials-and-logarithms", title="Exponentials and logarithms", yt="Exponentials and Logarithms: Why ML Works in Logs | ML Math 1.5",
 about="Doubling starts slowly and then runs away. A logarithm asks the reverse question: how many doublings did that take? This lesson builds both from a spreading rumour, shows why logs turn multiplication into addition, and explains why machine learning code works with log-probabilities.",
 learn=["Exponential growth from repeated doubling", "What a logarithm asks", "Why log(a × b) = log a + log b", "What is special about e", "Why multiplying many small probabilities breaks a computer, and how logs fix it"],
 refs=[ALG + " (chapter 6)", GBC + " (chapter 4, overflow and underflow)"], tags=["exponential growth", "logarithms explained", "log rules", "log probability"],
 lines=[
 ("rumour","One person knows a secret. Every hour, everyone who knows it tells one more person.",.6,"A secret that doubles"),
 ("count","One. Two. Four. Eight. Sixteen.",.6),
 ("ten","After ten hours, more than a thousand people know. After twenty, more than a million.",.8),
 ("curve","This is exponential growth: two to the power of x. It looks flat, and then it explodes.",.9),
 ("ask","Now turn the question round. Eight people know. How many hours did that take?",.6,"The logarithm asks how many"),
 ("log","Three. That is a logarithm. The log, base two, of eight is three.",.9),
 ("mirror","Swap input and output, and the graph flips over this diagonal. The curve that exploded now barely climbs.",.9),
 ("magic","Here is the trick that matters. Four times eight is thirty two. In logs, two plus three is five.",.8,"Times becomes plus"),
 ("rule","Logs turn multiplying into adding.",.9),
 ("e","One base is special. It is called e, about two point seven one eight. On this curve, the slope at every point equals the height.",.9,"Why e is special"),
 ("prob","Why does machine learning love logs? A model multiplies many small probabilities. One tenth, a hundred times over, is so small that a standard thirty two bit number rounds it to zero.",.8,"Why ML works in logs"),
 ("save","Add the logs instead, and you get minus one hundred. A perfectly ordinary number.",.9),
 ("quiz","Your turn. What is the log, base two, of sixteen?",3.5,"Your turn"),
 ("answer","Four. Two times two times two times two is sixteen.",.8),
 ("end","Exponentials multiply. Logarithms count the multiplications.",1)])
script("1.6-sine-cosine-and-angles", title="Sine, cosine and angles", yt="Sine and Cosine From a Ferris Wheel | ML Math 1.6",
 about="Ride a Ferris wheel and record your height: the trace is a sine wave. Record how far across you are instead, and you get cosine. This lesson builds both from one turning point, explains radians, and shows how to stretch and squeeze a wave.",
 learn=["Sine as height and cosine as distance across", "What a radian is, and why a full turn is 2π", "Why sin² + cos² = 1", "Amplitude and frequency", "Where language models use waves"],
 refs=[ALG + " (chapters 7 and 8)", "Vaswani et al., Attention Is All You Need (section 3.5, positional encoding): https://arxiv.org/abs/1706.03762"], tags=["sine and cosine", "unit circle", "radians", "trigonometry"],
 lines=[
 ("ride","You are on a Ferris wheel. Its radius is one. How high are you?",.6,"The Ferris wheel"),
 ("sine","Your height above the centre is the sine of the angle.",.7,"Sine and cosine"),
 ("cosine","How far across you are is the cosine.",.8),
 ("trace","Now let the wheel turn, and draw your height as you go. Up, over, down, and back. The circle has become a wave.",2.2,"The circle becomes a wave"),
 ("cwave","Cosine is the same wave, but it starts at the top.",1),
 ("rad","We could measure the turn in degrees. Math prefers the wheel itself. Take the radius, and bend it along the edge. That angle is one radian.",.8,"Radians"),
 ("full","A full turn takes a little more than six of them. Two pi.",1),
 ("pyth","Look at the triangle. One side is cosine, the other is sine, and the long side is one. So their squares always add up to one.",.9,"The triangle inside"),
 ("amp","You can shape a wave. Multiply on the outside, and it gets taller.",.9,"Taller and faster waves"),
 ("freq","Multiply the angle inside, and it wiggles faster.",.9),
 ("ml","The first transformer used waves like these, slow ones and fast ones together, to tell the model where each word sits in a sentence.",.9,"Why ML cares"),
 ("quiz","Your turn. Half way round, what is the cosine?",3.5,"Your turn"),
 ("answer","Minus one. You are as far left as you can go.",.8),
 ("end","Sine is how high. Cosine is how far across.",1)])
script("1.7-sums-products-indices", title="Sums, products and indices", yt="Sigma Notation Is Just a Loop | ML Math 1.7",
 about="The big Greek letters in ML papers are short instructions: walk along a list and add, or walk along and multiply. This lesson reads sigma and pi notation one symbol at a time, then uses them to write a double sum and the mean squared error, one of the most common losses in machine learning.",
 learn=["What an index such as xᵢ means", "How to read Σ and Π", "Writing an average with Σ", "Double sums over a table", "How to read the mean squared error"],
 refs=[MML + " (table of symbols)", GBC + " (notation, and chapter 5)"], tags=["sigma notation", "summation", "pi notation", "mean squared error"],
 lines=[
 ("receipt","Here is a receipt: three, five, two and six.",.5,"A list and its index"),
 ("index","Give every price a number. x one, x two, x three, x four. That little number is the index.",.8),
 ("sigma","To add them all, we write one symbol. This is sigma, a Greek S, for sum.",.7,"Sigma: add them all"),
 ("read","Read it like a recipe. Start at i equals one. Stop at four. Add x i each time.",.7),
 ("walk","Three. Plus five is eight. Plus two is ten. Plus six is sixteen.",.9),
 ("mean","Divide by how many there are, and you have the average. Four.",.9),
 ("pi","Swap sigma for this symbol, a capital pi, and you multiply instead.",.6,"Pi: multiply them all"),
 ("chance","Three machines work with chance nine tenths, eight tenths, and one half. If they are independent, the chance that all three work is the product. Point three six.",.9),
 ("table","Now a table. Two indices: i picks the row, and j picks the column.",.7,"Double sums"),
 ("double","A double sum adds every cell. Go row by row, or column by column. The total is the same.",1),
 ("loss","Now you can read a real formula from machine learning.",.5,"Reading a real loss"),
 ("mse","For each example, take the guess minus the truth. Square it. Add them all up. Divide by n. That is the mean squared error.",.9),
 ("quiz","Your turn. Add up i, for i from one to four.",3.5,"Your turn"),
 ("answer","One, plus two, plus three, plus four. Ten.",.8),
 ("end","Sigma is a loop that adds. Pi is a loop that multiplies.",1)])
script("1.8-sets-logic-proof", title="Sets, logic and proof", yt="Sets, Logic and Proof in Pictures | ML Math 1.8",
 about="Expert math is written in the language of sets and proved with logic. This lesson sorts emails into sets, reads \"if, then\" as one set inside another, and shows three ways to settle a claim: a counterexample, a contradiction, and induction.",
 learn=["Membership, union, intersection and complement", "What \"if P then Q\" says, and what it does not say", "What \"if and only if\" means", "Disproof by counterexample", "Proof by contradiction and by induction"],
 refs=[BOP + " (chapters 1, 2, 6, 9 and 10)", MML + " (table of symbols)"], tags=["set theory", "logic", "proof by induction", "proof by contradiction"],
 lines=[
 ("inbox","Here is your inbox. A set is just a collection. These are the spam emails.",.6,"Sets"),
 ("link","And these are the ones with a link.",.6),
 ("and","In both sets: the intersection.",.8),
 ("or","In at least one of them: the union.",.8),
 ("not","And outside spam: the complement.",.9),
 ("ifthen","Now logic. If it is a square, then it is a rectangle. That means the squares sit inside the rectangles.",.8,"If, then"),
 ("conv","It does not work backwards. Plenty of rectangles are not squares.",.8),
 ("iff","When it works in both directions, we say if and only if. Then the two sets are the same.",.9),
 ("claim","How do we know something is always true? Trying examples is not enough. But one bad example can kill a claim.",.7,"Counterexamples"),
 ("prime","Every odd number is prime? Three, five, seven. Then nine. Dead.",.9),
 ("contra","To prove something, you can assume the opposite, and watch it break. Suppose there were a biggest number. Add one. Now it is not the biggest.",.9,"Contradiction"),
 ("ind","The other great tool is induction. It works like dominoes. Show that the first one falls. Show that each one knocks over the next. Then they all fall.",1,"Induction"),
 ("odd","Try it on odd numbers. One. Add three, and you have a two by two square. Add five: three by three. Each odd number wraps the square into the next one.",.9),
 ("quiz","Your turn. If it rains, the street gets wet. The street is wet. Did it rain?",4,"Your turn"),
 ("answer","Not necessarily. Someone may have washed the car.",.8),
 ("end","One counterexample kills a claim. Only a proof makes it certain.",1)])
script("1.9-counting", title="Counting", yt="Permutations and Combinations Without Formulas to Memorise | ML Math 1.9",
 about="Probability starts with counting. This lesson counts outfits, orders books on a shelf and picks a team, and each formula falls out of the picture. It ends with Pascal's triangle and the binomial theorem, which describe repeated coin flips.",
 learn=["The multiplication rule", "Factorials and permutations", "Combinations: dividing out the order", "Pascal's triangle and the binomial theorem", "How counting becomes probability"],
 refs=["OpenStax, Introductory Statistics 2e (free): https://openstax.org/details/books/introductory-statistics-2e (chapters 3 and 4)", BOP + " (chapter 3)"], tags=["permutations", "combinations", "pascals triangle", "binomial theorem"],
 lines=[
 ("shirts","Three shirts and two pairs of trousers. How many outfits?",.6,"Outfits: multiply the choices"),
 ("tree","Each shirt goes with both trousers. Three times two is six. When choices follow each other, multiply.",.9),
 ("books","Now put three books on a shelf. How many orders are there?",.6,"Orders: factorials"),
 ("slots","Three choices for the first place. Two are left for the second. One for the last. Six orders.",.7),
 ("fact","We write it three factorial. It grows fast. Ten books have more than three million orders.",.9),
 ("team","Now pick two people out of four, for a team.",.6,"Teams: order does not matter"),
 ("ordered","Four choices, then three. That makes twelve.",.7),
 ("twice","But Ann then Ben is the same team as Ben then Ann. Every team was counted twice. So there are six.",.9),
 ("choose","This is called four choose two. Count the orders, then divide out the ones that do not matter.",.9),
 ("pascal","These numbers live in a triangle. Each one is the sum of the two above it.",1,"Pascal's triangle"),
 ("square","They also appear when you multiply out a plus b, squared. One a squared, two a b, one b squared.",.9,"The binomial theorem"),
 ("coins","Now flip a fair coin four times. There are sixteen possible results. Six of them have exactly two heads.",.8,"From counting to probability"),
 ("prob","So the chance is six out of sixteen. Counting has turned into probability.",.9),
 ("quiz","Your turn. How many ways can you choose two from five?",4,"Your turn"),
 ("answer","Five times four, divided by two. Ten.",.8),
 ("end","Multiply the choices, then divide out the order you do not care about.",1)])
script("1.10-python-and-numpy", title="Python and NumPy for math", yt="NumPy for Math: Say It Once, Do It to Every Number | ML Math 1.10",
 about="Math on paper becomes math on a computer with a few lines of Python. This lesson turns the receipt from lesson 1.7 into a NumPy array, replaces a loop with one line, reads an array's shape, and draws a parabola.",
 learn=["What an array is", "Why one line replaces a loop, and why it is faster", "Indexing from zero", "Shapes, rows, columns and axis", "Plotting a function"],
 refs=["NumPy, the absolute basics for beginners: https://numpy.org/doc/stable/user/absolute_beginners.html", "Matplotlib, quick start guide: https://matplotlib.org/stable/users/explain/quick_start.html"], tags=["numpy tutorial", "python for math", "vectorization", "matplotlib"],
 lines=[
 ("list","Remember the receipt? Three, five, two, six. In Python, we put it in an array.",.8,"The first array"),
 ("import","The first line loads NumPy, the library that nearly all of machine learning in Python builds on.",.8),
 ("loop","To add the prices, you could write a loop: start at zero, and add one price at a time.",.8,"One line instead of a loop"),
 ("sum","Or write one line. Sum. That is the sigma from before.",.9),
 ("half","Want half price on everything? Divide the whole array by two. It happens to every number at once.",.9),
 ("fast","It is also much faster. On our test machine, adding ten million numbers this way was more than a hundred times faster than the loop.",.9),
 ("index","One thing to remember: Python counts from zero. So prices zero is the first price.",.9,"Counting from zero"),
 ("shape","Arrays can have rows and columns. This one has two rows and three columns. Ask for its shape, and it tells you.",.8,"Shapes"),
 ("axis","Sum along axis zero, and each column is squashed into one number. Along axis one, each row is.",1),
 ("plot","And you can draw. Make two hundred points between minus two and two. Square them all. Plot.",1.2,"Drawing a function"),
 ("ready","That is enough to test every idea in this course yourself.",.8),
 ("quiz","Your turn. What does this line give?",4.5,"Your turn"),
 ("answer","Two, four, six. Every number is doubled.",.8),
 ("end","Say it once, and it happens to every number.",1)])

M = "−"
# ---------------------------------------------------------------- 1.1
page("1.1-what-ml-does-with-math", "What ML does with math", "model",
 d(300,"mid","sales = <span class='red'>tilt</span> × temperature + <span class='blue'>height</span>","model:model","learn-0.4","white-space:nowrap; font-size:50px")
 + d(740,"mid","error","gaps:average","big-0.3") + d(800,"big","<span id='err'>0</span>","gaps:one","big-0.3")
 + d(250,"say","turn the knobs until the error is smallest","learn","predict-0.3")
 + d(300,"say","30° → <span class='shade'>65 sales</span>","predict:line","big-0.3")
 + d(400,"say","same idea, billions of knobs","big:billions","why")
 + d(330,"eq","vectors","why:vectors","quiz-0.4") + d(430,"mid q","hold the data","why:vectors","quiz-0.4")
 + d(530,"eq","calculus","why:calculus","quiz-0.4") + d(630,"mid q","which way to turn","why:calculus","quiz-0.4")
 + d(730,"eq","probability","why:probability","quiz-0.4") + d(830,"mid q","what we can’t be sure of","why:probability","quiz-0.4"),
 [(400,"say","Which way should you slide the line?")], [(620,"big","down","answer")],
 "Learning means turning knobs until the error is small", "1.2 Numbers, variables and equations", r'''
const data = [[14, 24], [16, 27], [18, 36], [20, 37], [22, 47], [24, 46], [26, 57], [28, 58], [31, 68]];
const n = data.length, mx = data.reduce((s, p) => s + p[0], 0) / n, my = data.reduce((s, p) => s + p[1], 0) / n;
const best = data.reduce((s, [x, y]) => s + (x - mx) * (y - my), 0) / data.reduce((s, [x]) => s + (x - mx) ** 2, 0);
add("g", { id: "scene" });
const P = plane({ x: [10, 35], y: [0, 80], step: [5, 20], parent: "scene" });
for (const x of [15, 20, 25, 30]) add("text", { x: P.X(x), y: 995, "text-anchor": "middle", class: "sm q", text: `${x}°` }, "scene");
for (const y of [20, 40, 60]) add("text", { x: 108, y: P.Y(y) + 14, class: "sm q", text: y }, "scene");
add("text", { x: 108, y: 935, class: "q", text: "temperature" }, "scene");
add("text", { x: 108, y: 125, class: "q", text: "ice creams sold" }, "scene");
const tomorrow = add("line", { x1: P.X(30), x2: P.X(30), y1: P.Y(0), stroke: "#e2a413", "stroke-width": 7, "stroke-dasharray": "4 16", "stroke-linecap": "round" }, "scene");
const mark = add("text", { x: P.X(30), "text-anchor": "middle", class: "lg shade", text: "?" }, "scene");
const gaps = data.map(() => add("line", { stroke: "#1f5fa8", "stroke-width": 7 }, "scene"));
const fit = add("line", { stroke: "#c8381a", "stroke-width": 10, "stroke-linecap": "round" }, "scene");
const dots = data.map(([x, y]) => add("circle", { cx: P.X(x), cy: P.Y(y), fill: "#22252b" }, "scene"));
const hit = add("circle", { cx: P.X(30), r: 18, fill: "#e2a413" }, "scene");
// Two dials.
const dial = (cx, name, cls, col) => {
  const g = add("g", {});
  add("circle", { cx, cy: 540, r: 90, fill: "none", stroke: "#22252b", "stroke-width": 6 }, g);
  const p = add("line", { x1: cx, y1: 540, stroke: col, "stroke-width": 14, "stroke-linecap": "round" }, g);
  add("text", { x: cx, y: 700, "text-anchor": "middle", class: cls, text: name }, g);
  return (o, turn) => { set(g, { o }); set(p, { x2: cx + 76 * Math.sin(turn), y2: 540 - 76 * Math.cos(turn) }); };
};
const d1 = dial(1260, "tilt", "red", "#c8381a"), d2 = dial(1560, "height", "blue", "#1f5fa8");
// The crowd of knobs.
const crowd = add("g", {}), many = [];
for (let r = 0; r < 14; r++) for (let c = 0; c < 14; c++) {
  const cx = 130 + c * 66, cy = 110 + r * 66;
  add("circle", { cx, cy, r: 24, fill: "none", stroke: "#22252b", "stroke-width": 3 }, crowd);
  many.push({ cx, cy, k: r * 14 + c, e: add("line", { x1: cx, y1: cy, stroke: (r + c) % 2 ? "#1f5fa8" : "#c8381a", "stroke-width": 5, "stroke-linecap": "round" }, crowd) });
}
lesson((t) => {
  const w = track(best, ["knobs:tilts", 0.9, 3.6], ["knobs:tilts+0.9", 0.8, best], ["bad", 1.2, 0.5], ["learn:turn", 4.2, best], ["quiz-0.5", 0.1, best]);
  const c = track(my, ["knobs:slides", 0.9, my + 14], ["knobs:slides+0.9", 0.8, my], ["bad", 1.2, my - 17], ["learn:turn", 3.2, my], ["quiz-0.5", 0.1, my + 11], ["answer", 1.6, my]);
  const f = (x) => c + w * (x - mx);
  const away = show("big:billions-0.6", "quiz-0.6");
  set("scene", { o: 1 - away });
  set(crowd, { o: away });
  many.forEach(({ cx, cy, k, e }) => { const a = Math.sin(k * 2.4) * 2.4 * (1 - 0.8 * go("big:billions", 5)) + 0.5 * Math.sin(k); set(e, { x2: cx + 19 * Math.sin(a), y2: cy - 19 * Math.cos(a) }); });
  dots.forEach((e, i) => set(e, { r: 13 * go(`dots+${0.2 + i * 0.22}`, 0.35) }));
  const grow = go("model", 1.1), xa = 11, xb = 11 + 23.5 * grow;
  set(fit, { x1: P.X(xa), y1: P.Y(f(xa)), x2: P.X(xb), y2: P.Y(f(xb)), o: grow > 0.01 ? 1 : 0 });
  const ask = show("ask", "bad-0.4") + show("predict", "big-0.5");
  set(tomorrow, { y2: P.Y(78 * Math.max(go("ask", 0.8), 0)), o: ask });
  set(mark, { y: P.Y(66), x: P.X(30) + 50, o: show("ask:how", "model:read") });
  set(hit, { cy: P.Y(f(30)), o: show("model:answer", "knobs-0.2") + show("predict:line", "big-0.5") });
  const g = go("gaps", 0.8) * (1 - show("predict-0.2", "quiz-0.6"));
  gaps.forEach((e, i) => { const [x, y] = data[i]; set(e, { x1: P.X(x), x2: P.X(x), y1: P.Y(y), y2: P.Y(y + (f(x) - y) * (t > at("quiz-0.6") ? 1 : g)), o: t > at("quiz-0.6") ? 1 : g }); });
  $("err").textContent = fix(data.reduce((s, [x, y]) => s + (f(x) - y) ** 2, 0) / n, 0);
  const k = show("knobs", "predict-0.3");
  d1(k, (w - best) * 0.75); d2(k, (c - my) * 0.09);
});''')
# ---------------------------------------------------------------- 1.2
page("1.2-numbers-variables-equations", "Numbers, variables and equations", "taxi:costs",
 d(330,"mid","<span class='red'>$2</span> to get in","taxi:two","x-0.3") + d(420,"mid","<span class='blue'>$3</span> for each km","taxi:three","x-0.3")
 + d(570,"say","How far did you go?","paid:how","x-0.3")
 + d(330,"mid","<i>x</i> = distance in km","x:x","ineq-0.3")
 + d(450,"eq","<span class='blue'>3<i>x</i></span> + <span class='red'>2</span> = 11","eqn","ineq-0.3")
 + d(560,"eq","<span class='blue'>3<i>x</i></span> = 9","sub:both","ineq-0.3") + d(670,"eq","<span class='blue'><i>x</i></span> = 3","div:so","ineq-0.3")
 + d(330,"eq","3<i>x</i> + 2 ≤ 14","ineq:fourteen","flip-0.3") + d(440,"eq","3<i>x</i> ≤ 12","ineq:same","flip-0.3") + d(550,"eq","<span class='shade'><i>x</i> ≤ 4</span>","ineq:x","flip-0.3")
 + d(330,"eq","<span class='blue'>2</span> &lt; <span class='red'>3</span>","flip:two","abs-0.3") + d(450,"mid q","multiply by −1","flip:multiply","abs-0.3") + d(540,"eq","<span class='blue'>−2</span> &gt; <span class='red'>−3</span>","flip:minus#2","abs-0.3")
 + d(330,"eq","|3| = 3","abs:two","err-0.3") + d(450,"eq","|−3| = 3","abs:whichever","err-0.3")
 + d(330,"mid q","|guess − truth|","err","quiz-0.4") + d(430,"eq","|10 − 7| = 3","err:ten","quiz-0.4") + d(550,"eq","|4 − 7| = 3","err:four","quiz-0.4"),
 [(400,"eq","2<i>x</i> − 1 = 7")], [(520,"eq","2<i>x</i> = 8","answer:two"),(630,"eq","<i>x</i> = 4","answer:x#2")],
 "An equation is a balance. Keep it level", "1.3 Functions as machines", r'''
// The taxi ride.
const ride = add("g", {});
add("line", { x1: 130, x2: 1000, y1: 640, y2: 640, stroke: "#22252b", "stroke-width": 8, "stroke-linecap": "round" }, ride);
const driven = add("line", { x1: 130, y1: 640, y2: 640, stroke: "#1f5fa8", "stroke-width": 14, "stroke-linecap": "round" }, ride);
const cab = add("g", {}, ride);
add("path", { d: "M-80 0V-42L-48 -50L-28 -88H34L58 -50L84 -42V0Z", fill: "#e2a413" }, cab);
for (const x of [-44, 48]) add("circle", { cx: x, cy: 0, r: 19, fill: "#22252b" }, cab);
const fare = add("text", { x: 560, y: 400, "text-anchor": "middle", class: "xl" }, ride);
const far = add("text", { x: 560, y: 740, "text-anchor": "middle", class: "lg blue", text: "? km" }, ride);
// The scale: three x-boxes and 2 on the left, 9 + 2 on the right.
const scale = add("g", {});
add("path", { d: "M560 470L500 880H620Z", fill: "#d9d1c0" }, scale);
const beam = add("g", {}, scale);
add("line", { x1: 130, x2: 990, y1: 470, y2: 470, stroke: "#22252b", "stroke-width": 14, "stroke-linecap": "round" }, beam);
const S = 72, box = (x, y, w, h, col, text) => {
  const g = add("g", {}, beam);
  add("rect", { x, y, width: w, height: h, rx: 6, fill: col, stroke: "#f4efe4", "stroke-width": 5 }, g);
  if (text) add("text", { x: x + w / 2, y: y + h / 2 + 26, "text-anchor": "middle", class: "lg on", "font-style": "italic", text }, g);
  return g;
};
const col = (side, i) => (side ? 700 : 160) + i * 92;
const xs = [0, 1, 2].map((i) => box(col(0, i), 463 - 3 * S, 86, 3 * S, "#1f5fa8", "x"));
const units = [0, 1, 2].map((i) => [0, 1, 2].map((j) => box(col(1, i) + 7, 463 - (j + 1) * S, S, S, "#22252b")));
const twoL = [0, 1].map((i) => box(col(0, i) + 7, 463 - 4 * S, S, S, "#c8381a"));
const twoR = [0, 1].map((i) => box(col(1, i) + 7, 463 - 4 * S, S, S, "#c8381a"));
// Number lines.
const g1 = add("g", {}), A = numline({ x0: 0, x1: 6, parent: g1 });
const upto = add("line", { x1: A(0), y1: 540, y2: 540, stroke: "#e2a413", "stroke-width": 26, "stroke-linecap": "round" }, g1);
const stop4 = add("circle", { cy: 540, r: 24, fill: "#e2a413", cx: A(4) }, g1);
const g2 = add("g", {}), B = numline({ x0: -4, x1: 4, parent: g2 });
const span = add("path", { fill: "none", stroke: "#e2a413", "stroke-width": 12 }, g2), span2 = add("path", { fill: "none", stroke: "#e2a413", "stroke-width": 12 }, g2);
const p2 = add("circle", { cy: 540, r: 24, fill: "#1f5fa8" }, g2), p3 = add("circle", { cy: 540, r: 24, fill: "#c8381a" }, g2);
const g3 = add("g", {}), C = numline({ x0: 0, x1: 12, step: 1, parent: g3 });
add("circle", { cx: C(7), cy: 540, r: 24, fill: "#22252b" }, g3);
add("text", { x: C(7), y: 690, "text-anchor": "middle", text: "truth" }, g3);
const guesses = [[10, "err:ten"], [4, "err:four"]].map(([v, m]) => {
  const g = add("g", { "data-in": m, "data-out": "quiz-0.4" }, g3);
  add("circle", { cx: C(v), cy: 540, r: 24, fill: "#c8381a" }, g);
  add("text", { x: C(v), y: 690, "text-anchor": "middle", class: "red", text: "guess" }, g);
  add("path", { d: `M${C(7)} 480V450H${C(v)}V480`, fill: "none", stroke: "#e2a413", "stroke-width": 12 }, g);
  add("text", { x: (C(7) + C(v)) / 2, y: 415, "text-anchor": "middle", class: "lg shade", text: "3" }, g);
});
const g4 = add("g", {}), D = numline({ x0: 0, x1: 6, parent: g4 }), sol = add("circle", { cy: 540, r: 26, fill: "#1f5fa8" }, g4);
lesson((t) => {
  set(ride, { o: 1 - go("eqn-0.4", 0.4) });
  const s = line("taxi:three", at("paid:eleven") - at("taxi:three")), px = 130 + 740 * s;
  set(cab, { transform: `translate(${px} 620)` }); set(driven, { x2: px });
  set(fare, { text: `$${Math.round(2 + 9 * s)}`, o: go("taxi:two") }); set(far, { o: go("paid:how") });
  far.textContent = t > at("x:x") ? "x km" : "? km";
  set(scale, { o: show("eqn", "ineq-0.3") });
  const gone = go("sub", 0.7), goneR = go("sub+0.7", 0.7);
  beam.setAttribute("transform", `rotate(${4 * (gone - goneR) + 1.2 * Math.exp(-Math.max(0, t - at("eqn")) * 1.2) * Math.sin((t - at("eqn")) * 5)} 560 470)`);
  twoL.forEach((e) => set(e, { o: 1 - gone, transform: `translate(0 ${-120 * gone})` }));
  twoR.forEach((e) => set(e, { o: 1 - goneR, transform: `translate(0 ${-120 * goneR})` }));
  const part = go("div:three", 0.7), drop = go("div:keep", 0.7);
  xs.forEach((e, i) => set(e, { o: i ? 1 - drop : 1, transform: `translate(${(i - 1) * 22 * part} 0)` }));
  units.forEach((c, i) => c.forEach((e) => set(e, { o: i ? 1 - drop : 1, transform: `translate(${(i - 1) * 22 * part} 0)` })));
  set(g1, { o: show("ineq", "flip-0.3") });
  set(upto, { x2: A(4 * go("ineq:x", 1.2)), o: go("ineq:x", 0.2) }); set(stop4, { o: go("ineq:x+1", 0.3) });
  set(g2, { o: show("flip", "err-0.3") });
  const m = go("flip:multiply", 1.6), abs = go("abs", 0.4);
  set(p2, { cx: B(2 - 4 * m), cy: 540 - 220 * Math.sin(Math.PI * m), o: go("flip:two") * (1 - abs) });
  set(p3, { cx: B(abs > 0.5 ? 3 : 3 - 6 * m), cy: 540 - (abs > 0.5 ? 0 : 330 * Math.sin(Math.PI * m)), o: go("flip:three") });
  set(span, { d: `M${B(0)} 480V450H${B(3 * go("abs:two", 0.8))}V480`, o: go("abs:two", 0.2) });
  set(span2, { d: `M${B(0)} 480V450H${B(-3 * go("abs:whichever", 0.8))}V480`, o: go("abs:whichever", 0.2) });
  if (abs > 0.5 && t > at("abs:whichever")) set(p2, { cx: B(-3), cy: 540, fill: "#c8381a", o: go("abs:whichever") }); else set(p2, { fill: "#1f5fa8" });
  set(g3, { o: show("err", "quiz-0.4") });
  set(g4, { o: go("quiz", 0.4) }); set(sol, { cx: D(4 * go("answer:x#2", 0.9)), o: go("answer:x#2", 0.2) });
});''')
# ---------------------------------------------------------------- 1.3
page("1.3-functions-as-machines", "Functions as machines", "rule",
 d(320,"eq","<i>f</i>(<i>x</i>) = 2<i>x</i> + 1","rule:f","chain-0.3")
 + "".join(d(470+i*95,"eq",f"<span class='blue'>{a}</span> → <span class='red'>{b}</span>",f"feed:{w}","domain-0.3") for i,(a,b,w) in enumerate([(1,3,"three"),(2,5,"five"),(3,7,"seven")]))
 + d(480,"say","<span class='blue'>domain</span>: what can go in","domain:domain","chain-0.3") + d(680,"say","<span class='red'>range</span>: what can come out","domain:range","chain-0.3")
 + d(320,"eq","<i>f</i>(<i>x</i>) = 2<i>x</i> + 1","chain","inverse-0.3") + d(430,"eq","<i>g</i>(<i>x</i>) = <i>x</i><sup>2</sup>","chain:squares","inverse-0.3")
 + d(610,"eq","<i>g</i>(<i>f</i>(2)) = 25","two:twenty","inverse-0.3") + d(720,"eq","<i>f</i>(<i>g</i>(2)) = 9","order:nine","inverse-0.3")
 + d(330,"eq","5 → 2","inverse:five","square-0.3") + d(460,"mid","<i>f</i><sup> −1</sup>(<i>y</i>) = (<i>y</i> − 1) ÷ 2","inverse:halve","square-0.3")
 + d(330,"eq","3<sup>2</sup> = 9","square:three","net-0.3") + d(440,"eq","(−3)<sup>2</sup> = 9","square:minus","net-0.3") + d(600,"say","two inputs, one output: no way back","square:two","net-0.3")
 + d(400,"say","a neural network is a long chain of functions","net","quiz-0.4"),
 [(400,"eq","<i>g</i>(<i>f</i>(1)) = ?")], [(600,"big","9","answer:nine")],
 "One input, one output, and you can chain them", "1.4 Lines, parabolas and polynomials", r'''
const single = add("g", {});
const box = (g, cx, w, name, what) => {
  add("rect", { x: cx - w / 2, y: 400, width: w, height: 280, rx: 16, fill: "#22252b" }, g);
  add("text", { x: cx, y: 530, "text-anchor": "middle", class: "xl on", "font-style": "italic", text: name }, g);
  return add("text", { x: cx, y: 630, "text-anchor": "middle", class: "on", text: what }, g);
};
const belt = (g) => add("line", { x1: 95, x2: 1025, y1: 610, y2: 610, stroke: "#d9d1c0", "stroke-width": 16, "stroke-linecap": "round" }, g);
belt(single);
const what = box(single, 560, 330, "f", "× 2, then + 1");
const pair = add("g", {}); belt(pair);
const fBox = add("g", {}, pair), gBox = add("g", {}, pair);
box(fBox, 0, 230, "f", "×2, +1"); box(gBox, 0, 230, "g", "square");
// A ball that carries a number along the belt; it hides behind the boxes.
const ball = add("g", {}), disc = add("circle", { cx: 0, cy: 0, r: 58, fill: "#1f5fa8" }, ball), num = add("text", { x: 0, y: 26, "text-anchor": "middle", class: "lg on" }, ball);
$("art").insertBefore(ball, single);
const carry = (stops, from, to) => {
  // stops: [x, value]; the value changes inside each box.
  const s = clamp((now - from) / (to - from)); let x = 0, v = stops[0][1];
  const xa = stops[0][0], xb = stops.at(-1)[0]; x = xa + (xb - xa) * s;
  stops.forEach(([p, val], i) => { if (x >= p) v = val; });
  set(ball, { transform: `translate(${x} 545)`, o: Math.min(1, s * 8) * (now < to + 0.9 ? 1 : Math.max(0, 1 - (now - to - 0.9) * 3)) });
  num.textContent = String(v).replace("-", "−"); disc.setAttribute("fill", v === stops[0][1] && x < stops[1][0] ? "#1f5fa8" : "#c8381a");
};
let now = 0;
const G = add("g", {}), P = plane({ x: [-1, 4], y: [-1, 9], parent: G });
for (const v of [1, 2, 3]) add("text", { x: P.X(v), y: P.Y(0) + 56, "text-anchor": "middle", class: "sm q", text: v }, G);
for (const v of [3, 5, 7]) add("text", { x: P.X(0) - 20, y: P.Y(v) + 15, "text-anchor": "end", class: "sm q", text: v }, G);
const dom = add("line", { y1: P.Y(0), y2: P.Y(0), stroke: "#1f5fa8", "stroke-width": 18 }, G), ran = add("line", { x1: P.X(0), x2: P.X(0), stroke: "#c8381a", "stroke-width": 18 }, G);
const curve = add("path", { fill: "none", stroke: "#22252b", "stroke-width": 9, "stroke-linecap": "round" }, G);
const dots = [[1, 3], [2, 5], [3, 7]].map(([x, y]) => add("circle", { cx: P.X(x), cy: P.Y(y), fill: "#22252b" }, G));
const H = add("g", {}), Q = plane({ x: [-4, 4], y: [-1, 10], parent: H });
for (const v of [-3, 3]) add("text", { x: Q.X(v), y: Q.Y(0) + 60, "text-anchor": "middle", class: "blue", text: fix(v) }, H);
add("text", { x: Q.X(0) + 16, y: Q.Y(9) - 16, class: "red", text: "9" }, H);
const para = add("path", { fill: "none", stroke: "#22252b", "stroke-width": 9 }, H);
const back = [1, -1].map((s) => add("path", { fill: "none", stroke: "#e2a413", "stroke-width": 9 }, H));
const N = add("g", {}), layers = [3, 5, 5, 5, 2], X = (i) => 150 + i * 205, Y = (i, j) => 540 + (j - (layers[i] - 1) / 2) * 170, wires = [], nodes = [];
layers.forEach((c, i) => { if (i) for (let a = 0; a < layers[i - 1]; a++) for (let b = 0; b < c; b++) wires.push([i, add("line", { x1: X(i - 1), y1: Y(i - 1, a), x2: X(i), y2: Y(i, b), "stroke-width": 4 }, N)]); });
layers.forEach((c, i) => { for (let j = 0; j < c; j++) nodes.push([i, add("rect", { x: X(i) - 38, y: Y(i, j) - 38, width: 76, height: 76, rx: 10 }, N)]); });
lesson((t) => {
  now = t;
  set(single, { o: show(0.2, "graph-0.2") + show("inverse", "square-0.3") });
  what.textContent = t > at("inverse-0.5") ? (t > at("inverse:take") ? "− 1, then ÷ 2" : "run backwards") : t > at("rule:doubles") ? "× 2, then + 1" : "";
  set(pair, { o: show("chain", "inverse-0.3") + go("quiz", 0.4) });
  const sw = t > at("quiz-0.5") ? 0 : go("order", 1.2);
  set(fBox, { transform: `translate(${340 + 440 * sw} ${-160 * Math.sin(Math.PI * sw)})` }); set(gBox, { transform: `translate(${780 - 440 * sw} ${160 * Math.sin(Math.PI * sw)})`, o: go("chain:second") });
  if (t < at("rule")) carry([[110, 1], [560, 3], [1000, 3]], at("machine:number"), at("machine.end"));
  else if (t < at("feed:two-0.35")) carry([[110, 1], [560, 3], [1000, 3]], at("feed"), at("feed:three"));
  else if (t < at("feed:three#2-0.75")) carry([[110, 2], [560, 5], [1000, 5]], at("feed:two-0.35"), at("feed:five"));
  else if (t < at("chain")) carry([[110, 3], [560, 7], [1000, 7]], at("feed:three#2-0.7"), at("feed:seven"));
  else if (t < at("order:two-0.2")) carry([[110, 2], [340, 5], [780, 25], [1000, 25]], at("two"), at("two:twenty"));
  else if (t < at("inverse")) carry([[110, 2], [340, 4], [780, 9], [1000, 9]], at("order:two-0.1"), at("order:nine"));
  else if (t < at("quiz")) carry([[1000, 5], [560, 2], [110, 2]].map(([x, v]) => [x, v]), at("inverse:five"), at("inverse:five") + 1);
  else carry([[110, 1], [340, 3], [780, 9], [1000, 9]], at("answer"), at("answer:nine"));
  if (t >= at("inverse") && t < at("quiz")) { // right to left
    const s = clamp((t - at("inverse:take")) / (at("inverse:two") - at("inverse:take"))), x = 1000 - 890 * s;
    set(ball, { transform: `translate(${x} 545)`, o: show("inverse:take", "square-0.3") }); num.textContent = x > 560 ? "5" : "2"; disc.setAttribute("fill", x > 560 ? "#c8381a" : "#1f5fa8");
  }
  set(G, { o: show("graph", "chain-0.3") });
  dots.forEach((e, i) => set(e, { r: 17 * go(`graph+${0.3 + i * 0.5}`, 0.4) }));
  set(curve, { d: P.path((x) => 2 * x + 1, -1, -1 + 5 * go("graph:fill", 2)) });
  const a = go("domain:domain", 0.9), b = go("domain:range", 0.9);
  set(dom, { x1: P.X(-1), x2: P.X(-1 + 5 * a), o: a > 0 ? 1 : 0 }); set(ran, { y1: P.Y(-1), y2: P.Y(-1 + 10 * b), o: b > 0 ? 1 : 0 });
  set(H, { o: show("square", "net-0.3") });
  set(para, { d: Q.path((x) => x * x, -3.16, -3.16 + 6.32 * go("square", 1.2)) });
  back.forEach((e, i) => { const s = i ? -1 : 1, k = go(i ? "square:minus" : "square:three", 0.9); set(e, { d: `M${Q.X(0)} ${Q.Y(9)}H${Q.X(3 * s * Math.min(1, k * 2))}V${Q.Y(9 - 9 * Math.max(0, k * 2 - 1))}`, o: k > 0 ? 1 : 0 }); });
  set(N, { o: show("net", "quiz-0.4") });
  const wave = line("net+0.6", 3.2) * 5;
  wires.forEach(([i, e]) => set(e, { stroke: wave > i - 0.3 ? "#c8381a" : "#d9d1c0" })); nodes.forEach(([i, e]) => set(e, { fill: wave > i ? "#c8381a" : "#22252b" }));
});''')
# ---------------------------------------------------------------- 1.4
page("1.4-lines-parabolas-polynomials", "Lines, parabolas and polynomials", "two-0.3",
 d(320,"eq","<i>y</i> = <span class='red' id='sl'>½</span><i>x</i> <span class='blue' id='ic'>+ 1</span>","two","bend-0.3") + d(470,"say","<span class='red'>slope</span>: climb per step","two:slope","bend-0.3") + d(650,"say","<span class='blue'>intercept</span>: where it crosses","cut:intercept","bend-0.3")
 + d(320,"eq","<i>y</i> = <i>a</i><span class='red'><i>x</i><sup>2</sup></span> + <i>b</i><i>x</i> + <i>c</i>","bend","roots-0.3") + d(470,"say","<i>a</i> &gt; 0 opens up","sign:positive","roots-0.3") + d(580,"say","<i>a</i> &lt; 0 opens down","sign:negative","roots-0.3")
 + d(320,"eq","<i>y</i> = <i>x</i><sup>2</sup> − 2<i>x</i> − 3","roots","cubic-0.3") + d(440,"eq","= (<i>x</i> + 1)(<i>x</i> − 3)","factor:write","cubic-0.3")
 + d(600,"say","<span class='blue'>roots</span>: −1 and 3","roots:minus#2","cubic-0.3") + d(710,"say","<span class='shade'>lowest point</span>: (1, −4)","low:lowest","cubic-0.3")
 + d(320,"eq","<i>y</i> = ½<span class='red'><i>x</i><sup>3</sup></span> − 2<i>x</i>","cubic","fit-0.3") + d(470,"say","one more power, up to one more bend","cubic:each","fit-0.3")
 + d(350,"say","<span class='red'>hits every dot</span>","fit:hit","quiz-0.4") + d(460,"say","swings in between","fit:swing","quiz-0.4") + d(640,"say","<span class='blue'>the real pattern</span>","over:missed","quiz-0.4"),
 [(400,"eq","<i>x</i><sup>2</sup> − 4 = 0")], [(600,"eq","<i>x</i> = 2 or −2","answer:minus")],
 "Slope tilts, squares bend, roots hit zero", "1.5 Exponentials and logarithms", r'''
const G = add("g", {}), P = plane({ x: [-4, 4], y: [-5, 5], parent: G });
const stairs = add("path", { fill: "none", stroke: "#e2a413", "stroke-width": 9 });
const curve = add("path", { fill: "none", stroke: "#22252b", "stroke-width": 10, "stroke-linecap": "round", "stroke-linejoin": "round" });
const cross = add("circle", { cx: P.X(0), r: 18, fill: "#1f5fa8" });
const walker = add("circle", { r: 20, fill: "#c8381a" });
const rootDots = [0, 1].map(() => add("circle", { cy: P.Y(0), r: 19, fill: "#1f5fa8" })), low = add("circle", { cx: P.X(1), cy: P.Y(-4), r: 19, fill: "#e2a413" });
const rl = ["−1", "3"].map((s, i) => add("text", { x: P.X(i ? 3 : -1) + (i ? 48 : -58), y: P.Y(0) - 26, "text-anchor": "middle", class: "blue", text: s }));
const pts = [[-3, -2.1], [-2, -0.3], [-1, -1.2], [0, 0.7], [1, -0.2], [2, 1.7], [3, 1.1]];
const wig = (x) => pts.reduce((s, [a, y], i) => s + y * pts.reduce((p, [b], j) => (j === i ? p : (p * (x - b)) / (a - b)), 1), 0);
const mx = 0, my = pts.reduce((s, p) => s + p[1], 0) / 7, sl = pts.reduce((s, [x, y]) => s + x * y, 0) / 28;
const wild = add("path", { fill: "none", stroke: "#c8381a", "stroke-width": 9, "stroke-linejoin": "round" }), real = add("path", { fill: "none", stroke: "#1f5fa8", "stroke-width": 9, "stroke-linecap": "round" });
const dots = pts.map(([x, y]) => add("circle", { cx: P.X(x), cy: P.Y(y), fill: "#22252b" }));
lesson((t) => {
  const a3 = track(0, ["cubic", 1.4, 0.5], ["quiz-0.6", 0.1, 0]);
  const a2 = track(0, ["bend:add", 1.6, 0.6], ["sign:negative", 1.6, -0.6], ["roots", 1.4, 1], ["cubic", 1.4, 0], ["quiz-0.6", 0.1, 1]);
  const a1 = track(0.5, ["tilt", 0.9, 2], ["tilt:zero", 0.7, 0], ["tilt:negative", 0.8, -1], ["cut-0.3", 0.8, 0.5], ["bend:add", 1.6, 0], ["roots", 1.4, -2], ["quiz-0.6", 0.1, 0]);
  const a0 = track(1, ["cut:where", 0.9, -2], ["cut:where+1.1", 0.9, 1], ["bend:add", 1.6, -2], ["sign:negative", 1.6, 2], ["roots", 1.4, -3], ["cubic", 1.4, 0], ["quiz-0.6", 0.1, -4]);
  const f = (x) => ((a3 * x + a2) * x + a1) * x + a0;
  set(curve, { d: P.path(f, -4, -4 + 8 * go(0.6, 1.8)), o: 1 - show("fit", "quiz-0.5") });
  $("sl").textContent = Math.abs(a1 - 0.5) < 0.01 ? "½" : fix(a1, 1); $("ic").textContent = `${a0 < 0 ? "−" : "+"} ${Math.abs(a0) % 1 < 0.01 || Math.abs(a0) % 1 > 0.99 ? Math.round(Math.abs(a0)) : Math.abs(a0).toFixed(1)}`;
  const wx = -3.6 + 6.8 * line("walk", at("two") - at("walk")); set(walker, { cx: P.X(wx), cy: P.Y(f(wx)), o: show("walk", "two") });
  const s = go("two", 0.7), u = go("two:climb+0.1", 0.7); set(stairs, { d: `M${P.X(0)} ${P.Y(1)}H${P.X(2 * s)}V${P.Y(1 + u)}`, o: show("two", "tilt-0.2") });
  set(cross, { cy: P.Y(f(0)), o: show("cut:where", "bend") });
  const q = t > at("quiz-0.5"), r = q ? show("answer") : show("roots:cross", "cubic-0.2");
  rootDots.forEach((e, i) => set(e, { cx: P.X(q ? (i ? 2 : -2) : i ? 3 : -1), o: r })); rl.forEach((e) => set(e, { o: show("roots:minus#2", "cubic-0.2") }));
  set(low, { o: show("low:sits", "cubic-0.2") });
  const d = show("fit", "quiz-0.5"); dots.forEach((e, i) => set(e, { r: 17 * go(`fit+${i * 0.12}`, 0.3), o: d }));
  set(wild, { d: P.path(wig, -3.25, -3.25 + 6.5 * go("fit:hit-0.8", 2.6), 300), o: d * (1 - 0.65 * go("over:missed")) });
  set(real, { d: P.path((x) => my + sl * x, -3.8, -3.8 + 7.6 * go("over:missed", 1)), o: d * go("over:missed", 0.1) });
});''')
# ---------------------------------------------------------------- 1.5
page("1.5-exponentials-and-logarithms", "Exponentials and logarithms", "count-0.3",
 d(330,"mid q"," after <span id='hr'>0</span> hours","count","ask-0.3") + d(410,"big","<span id='ppl'>1</span>","count","ask-0.3") + d(620,"say","people = 2<sup><i>x</i></sup>","curve:two","ask-0.3")
 + d(330,"say","2 to what power is 8?","ask:how","magic-0.3") + d(530,"eq","log<sub>2</sub> 8 = <span class='shade'>3</span>","log:log","magic-0.3") + d(700,"mid","<span class='red'>2<sup><i>x</i></sup></span> and <span class='blue'>log<sub>2</sub> <i>x</i></span> are mirror images","mirror","magic-0.3")
 + d(330,"eq","<span class='red'>4</span> × <span class='blue'>8</span> = 32","magic:four","e-0.3") + d(440,"eq","<span class='red'>2</span> + <span class='blue'>3</span> = 5","magic:two#2","e-0.3") + d(620,"mid","log(<i>a</i> × <i>b</i>) = log <i>a</i> + log <i>b</i>","rule","e-0.3")
 + d(330,"eq","<i>e</i> ≈ 2.718","e:two","prob-0.3") + d(490,"say","height <span id='ht' class='blue'>1</span>","e:slope-0.4","prob-0.3") + d(590,"say","slope <span id='sp' class='red'>1</span>","e:slope","prob-0.3")
 + d(330,"say","why does ML love logs?","prob","prob:multiplies-0.4") + d(330,"say","small numbers multiplied vanish","prob:multiplies","quiz-0.4") + d(560,"say","their logs just add up","save","quiz-0.4"),
 [(400,"eq","log<sub>2</sub> 16 = ?")], [(600,"big","4","answer")],
 "Exponentials multiply. Logs count the steps", "1.6 Sine, cosine and angles", r'''
// People as dots, filled so that every doubling makes a neat block.
const cells = Array.from({ length: 1024 }, (_, k) => { let x = 0, y = 0; for (let b = 0; b < 5; b++) { x |= ((k >> (2 * b)) & 1) << b; y |= ((k >> (2 * b + 1)) & 1) << b; } return [x, y]; });
const crowd = add("path", { stroke: "#1f5fa8", "stroke-linecap": "round", fill: "none" });
const G = add("g", {}), P = plane({ x: [0, 5], y: [0, 32], step: [1, 4], parent: G });
for (const v of [1, 2, 3, 4]) add("text", { x: P.X(v), y: 992, "text-anchor": "middle", class: "sm q", text: v }, G);
for (const v of [8, 16, 24]) add("text", { x: 108, y: P.Y(v) - 10, class: "sm q", text: v }, G);
const boom = add("path", { fill: "none", stroke: "#c8381a", "stroke-width": 10, "stroke-linecap": "round" }, G);
const find = add("path", { fill: "none", stroke: "#e2a413", "stroke-width": 9 }, G), spot = add("circle", { cx: P.X(3), cy: P.Y(8), r: 19, fill: "#e2a413" }, G);
const H = add("g", {}), Q = plane({ x: [-2, 8], y: [-2, 8], parent: H });
const diag = add("line", { x1: Q.X(-2), y1: Q.Y(-2), x2: Q.X(8), y2: Q.Y(8), stroke: "#e2a413", "stroke-width": 6, "stroke-dasharray": "4 16", "stroke-linecap": "round" }, H);
const up = add("path", { d: Q.path((x) => 2 ** x, -2, 3), fill: "none", stroke: "#c8381a", "stroke-width": 10 }, H), flip = add("path", { fill: "none", stroke: "#1f5fa8", "stroke-width": 10 }, H);
// A slide rule: distance along it is the logarithm.
const W = add("g", {}), S = (v) => 130 + v * 170;
add("line", { x1: 105, x2: 1005, y1: 600, y2: 600, stroke: "#22252b", "stroke-width": 5 }, W);
for (let v = 0; v <= 5; v++) { add("line", { x1: S(v), x2: S(v), y1: 585, y2: 615, stroke: "#22252b", "stroke-width": 5 }, W); add("text", { x: S(v), y: 675, "text-anchor": "middle", text: 2 ** v }, W); add("text", { x: S(v), y: 745, "text-anchor": "middle", class: "sm q", text: v }, W); }
add("text", { x: 105, y: 820, class: "sm q", text: "top row: the number. bottom row: its log" }, W);
const b1 = add("rect", { x: S(0), y: 470, height: 90, fill: "#c8381a" }, W), b2 = add("rect", { x: S(2), y: 470, height: 90, fill: "#1f5fa8" }, W);
const t1 = add("text", { x: S(1), y: 440, "text-anchor": "middle", class: "red", text: "log 4 = 2" }, W), t2 = add("text", { x: S(3.5), y: 440, "text-anchor": "middle", class: "blue", text: "log 8 = 3" }, W);
const hops = [0, 1, 2, 3].map(() => add("path", { fill: "none", stroke: "#e2a413", "stroke-width": 10, "stroke-linecap": "round" }, W));
const E = add("g", {}), T = plane({ x: [-2.5, 2.5], y: [0, 8], parent: E });
add("path", { d: T.path(Math.exp, -2.5, Math.log(8)), fill: "none", stroke: "#22252b", "stroke-width": 9 }, E);
const tall = add("line", { stroke: "#1f5fa8", "stroke-width": 12 }, E), tan = add("line", { stroke: "#c8381a", "stroke-width": 9, "stroke-linecap": "round" }, E), dot = add("circle", { r: 19, fill: "#22252b" }, E);
const V = add("g", {}), v1 = add("text", { x: 130, y: 300, class: "lg", text: "0.1 × 0.1 × 0.1 …" }, V), v2 = add("text", { x: 130, y: 400, class: "q" }, V), v3 = add("text", { x: 130, y: 500, class: "lg red" }, V);
const v4 = add("text", { x: 130, y: 680, class: "lg", text: "−1 − 1 − 1 …" }, V), v5 = add("text", { x: 130, y: 860, class: "xl blue" }, V), v6 = add("text", { x: 130, y: 750, class: "q", text: "adding the logs (base ten)" }, V);
let last = -1;
lesson((t) => {
  const words = ["one", "two", "four", "eight", "sixteen"]; let h = 0;
  words.forEach((w, i) => { if (t >= at(`count:${w}`)) h = i; });
  if (t > at("ten")) h = Math.min(10, 4 + Math.floor(line("ten", at("ten:thousand") - at("ten")) * 6.001));
  const n = 2 ** h, fast = t > at("ten:twenty") ? 20 : h;
  $("ppl").textContent = (2 ** fast).toLocaleString("en-US"); $("hr").textContent = fast; $("ppl").parentNode.style.fontSize = fast > 15 ? "130px" : "";
  const z = 32 / track(4, ["ten", 1.6, 32]), key = n + z;
  if (key !== last) { last = key; crowd.setAttribute("d", cells.slice(0, n).map(([x, y]) => `M${(95 + (x + 0.5) * 29 * z).toFixed(1)} ${(75 + (y + 0.5) * 29 * z).toFixed(1)}h0.01`).join("")); crowd.setAttribute("stroke-width", 21 * z); }
  set(crowd, { o: 1 - go("curve-0.2", 0.4) });
  set(G, { o: show("curve", "mirror-0.2") }); set(boom, { d: P.path((x) => 2 ** x, 0, 5 * go("curve", 2.4)) });
  const a = go("ask:eight", 1), b = go("ask:how", 1); set(find, { d: `M${P.X(0)} ${P.Y(8)}H${P.X(3 * a)}V${P.Y(8 - 8 * b)}`, o: a > 0 ? 1 : 0 }); set(spot, { o: a === 1 ? 1 : 0 });
  set(H, { o: show("mirror", "magic-0.3") });
  const m = go("mirror:flips", 1.6); set(diag, { o: go("mirror:graph") });
  // Reflect by sliding every point of 2^x across the diagonal.
  set(flip, { d: "M" + Array.from({ length: 101 }, (_, i) => { const x = -2 + i * 0.05, y = 2 ** x; return `${Q.X(x + (y - x) * m).toFixed(1)} ${Q.Y(y + (x - y) * m).toFixed(1)}`; }).join("L"), o: m > 0 ? 1 : 0 });
  const quiz = t > at("quiz-0.4");
  set(W, { o: show("magic", "e-0.3") + go("quiz", 0.4) });
  set(b1, { width: quiz ? 0 : 340 * go("magic:two#2-0.3", 0.8) }); set(b2, { width: quiz ? 0 : 510 * go("magic:three", 0.8) });
  set(t1, { o: quiz ? 0 : go("magic:two#2") }); set(t2, { o: quiz ? 0 : go("magic:three") });
  hops.forEach((e, i) => { const k = go(`answer+${i * 0.5}`, 0.45); set(e, { d: `M${S(i)} 570Q${S(i + 0.5 * k)} ${570 - 180 * k} ${S(i + k)} 570`, o: k > 0 ? 1 : 0 }); });
  set(E, { o: show("e", "prob-0.3") });
  const x = track(-1.6, ["e:curve", 1, 0], ["e:slope", at("e.end") - at("e:slope"), 1.6]), y = Math.exp(x), dx = Math.min(1.1, 1.6 / y), over = Math.min(dx, (8 - y) / y);
  set(tall, { x1: T.X(x), x2: T.X(x), y1: T.Y(0), y2: T.Y(y) }); set(dot, { cx: T.X(x), cy: T.Y(y) }); set(tan, { x1: T.X(x - Math.min(dx, 1)), y1: T.Y(y - y * Math.min(dx, 1)), x2: T.X(x + over), y2: T.Y(y + y * over), o: go("e:slope-0.3") });
  $("ht").textContent = $("sp").textContent = fix(y, 2);
  set(V, { o: show("prob:one", "quiz-0.5") });
  const c = Math.max(1, Math.round(100 * line("prob:hundred", 3))); v2.textContent = `${c} time${c > 1 ? "s" : ""}`; v3.textContent = c > 45 ? "stored as 0" : `10 to the power −${c}`;
  const s = go("save", 0.4); set(v4, { o: s }); set(v6, { o: s }); set(v5, { o: s, text: `−${Math.max(1, Math.round(100 * line("save:get-0.6", 1.6)))}` });
});''')
# ---------------------------------------------------------------- 1.6
page("1.6-sine-cosine-and-angles", "Sine, cosine and angles", "sine-0.3",
 d(330,"eq","sin <i>θ</i> = <span class='red' id='sv'>0</span>","sine:sine","trace-0.3") + d(440,"mid q","how high","sine:sine","trace-0.3")
 + d(570,"eq","cos <i>θ</i> = <span class='blue' id='cv'>0</span>","cosine:cosine","trace-0.3") + d(680,"mid q","how far across","cosine:across","trace-0.3")
 + d(400,"say","<span class='red'>sine</span>: starts at zero","trace:circle","rad-0.3") + d(510,"say","<span class='blue'>cosine</span>: starts at the top","cwave","rad-0.3")
 + d(330,"say","one <span class='shade'>radian</span>: a radius, bent along the edge","rad:radius","pyth-0.3") + d(620,"eq","full turn = 2π","full:two","pyth-0.3") + d(730,"mid q","about 6.28 radians","full:two","pyth-0.3")
 + d(400,"eq","<span class='blue'>cos</span><sup>2</sup><i>θ</i> + <span class='red'>sin</span><sup>2</sup><i>θ</i> = 1","pyth:squares","amp-0.3")
 + d(400,"eq","<span class='red' id='am'>1</span> × sin(<span class='blue' id='fr'>1</span> × <i>x</i>)","amp","ml-0.3") + d(540,"mid","<span class='red'>outside: taller</span>","amp:taller","ml-0.3") + d(620,"mid","<span class='blue'>inside: faster</span>","freq:faster","ml-0.3")
 + d(360,"say","each position gets its own mix of waves","ml:tell","quiz-0.4") + "".join(d(560+i*75,"mid",f"wave {i+1}: <span id='w{i}'>0</span>","ml:tell","quiz-0.4") for i in range(4)),
 [(400,"eq","cos(half a turn) = ?")], [(620,"big","−1","answer")],
 "Sine is how high. Cosine is how far across", "1.7 Sums, products and indices", r'''
const W = add("g", {}), INK = "#22252b", RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413";
const axis = add("path", { stroke: "#d9d1c0", "stroke-width": 4 }, W), ring = add("circle", { fill: "none", stroke: INK, "stroke-width": 7 }, W);
const spokes = add("path", { stroke: "#d9d1c0", "stroke-width": 5 }, W);
const arc = add("path", { fill: "none", stroke: INK, "stroke-width": 5 }, W);
const across = add("line", { stroke: BLUE, "stroke-width": 13, "stroke-linecap": "round" }, W), high = add("line", { stroke: RED, "stroke-width": 13, "stroke-linecap": "round" }, W);
const arm = add("line", { stroke: INK, "stroke-width": 8 }, W);
const bend = add("path", { fill: "none", stroke: GOLD, "stroke-width": 18, "stroke-linecap": "round" }, W), laps = [0, 1, 2, 3, 4, 5, 6].map((i) => add("path", { fill: "none", stroke: i % 2 ? "#805600" : GOLD, "stroke-width": 18 }, W));
const link = add("line", { stroke: RED, "stroke-width": 4, "stroke-dasharray": "4 12" }), rider = add("circle", { r: 24, fill: INK }, W);
const tS = add("text", { class: "red", text: "sin" }, W), tC = add("text", { class: "blue", "text-anchor": "middle", text: "cos" }, W), t1 = add("text", { "text-anchor": "middle", text: "1" }, W), th = add("text", { "font-style": "italic", "text-anchor": "middle", text: "θ" }, W);
const sw = add("path", { fill: "none", stroke: RED, "stroke-width": 9 }), cw = add("path", { fill: "none", stroke: BLUE, "stroke-width": 9 }), base = add("line", { x1: 530, x2: 1025, y1: 540, y2: 540, stroke: "#d9d1c0", "stroke-width": 4 });
const G = add("g", {}), P = plane({ x: [0, 4 * Math.PI], y: [-3, 3], step: [Math.PI, 1], parent: G }), shaped = add("path", { fill: "none", stroke: RED, "stroke-width": 10 }, G);
const M = add("g", {}), rows = [4, 2, 1, 0.5].map((f, i) => ({ f, y: 200 + i * 220, dot: null })), cur = add("line", { y1: 90, y2: 960, stroke: GOLD, "stroke-width": 8 }, M);
for (const r of rows) { add("path", { d: "M" + Array.from({ length: 301 }, (_, k) => `${(100 + k * 3.08).toFixed(1)} ${(r.y - 75 * Math.sin((k / 300) * 2 * Math.PI * r.f)).toFixed(1)}`).join("L"), fill: "none", stroke: BLUE, "stroke-width": 7 }, M); r.dot = add("circle", { r: 18, fill: GOLD }, M); }
lesson((t) => {
  const small = show("trace-0.5", "rad-0.6", 0.9), cx = 560 - 270 * small, r = 380 - 195 * small, cy = 540, deg = Math.PI / 180;
  const quiz = t > at("quiz-0.5");
  const a = quiz ? Math.PI * go("quiz:half", 1.2) : t < at("trace-0.3") ? track(0, ["ride", 2.6, 52 * deg]) : t < at("rad-0.6") ? track(52 * deg, ["trace-0.3", 0.8, 0]) + 2 * Math.PI * line("trace:let", at("trace.end") + 1.6 - at("trace:let")) : track(0, ["pyth-0.4", 1.2, 48 * deg]);
  const x = cx + r * Math.cos(a), y = cy - r * Math.sin(a);
  set(W, { o: show(0.1, "amp-0.3") + go("quiz", 0.4) });
  set(ring, { cx, cy, r }); set(axis, { d: `M${cx - r} ${cy}H${cx + r}M${cx} ${cy - r}V${cy + r}` });
  set(spokes, { d: [0, 1, 2, 3].map((k) => `M${cx + r * Math.cos(a + k * 45 * deg)} ${cy - r * Math.sin(a + k * 45 * deg)}L${cx - r * Math.cos(a + k * 45 * deg)} ${cy + r * Math.sin(a + k * 45 * deg)}`).join(""), o: 1 - go("sine-0.3") });
  set(rider, { cx: x, cy: y, r: 24 - 6 * small });
  const radian = show("rad", "pyth-0.4");
  set(arm, { x1: cx, y1: cy, x2: x, y2: y, o: quiz ? 1 - go("answer", 0.4) : show("sine-0.3", "rad-0.3") + go("pyth-0.4") });
  const sO = quiz ? 0 : show("sine:height", "rad-0.4") + go("pyth:other"), cO = quiz ? go("answer") : show("cosine", "trace-0.4") + go("pyth:cosine");
  set(high, { x1: x, x2: x, y1: cy, y2: y, o: sO }); set(across, { x1: cx, x2: x, y1: cy, y2: cy, o: cO });
  set(tS, { x: x + 22, y: (cy + y) / 2 + 14, o: sO * (1 - small) }); set(tC, { x: (cx + x) / 2, y: cy + 66, o: cO * (1 - small) });
  set(t1, { x: (cx + x) / 2 - 34, y: (cy + y) / 2 - 26, o: quiz ? 0 : go("pyth:long") });
  const n = 0.2 * r; set(arc, { d: `M${cx + n} ${cy}A${n} ${n} 0 ${a > Math.PI ? 1 : 0} 0 ${cx + n * Math.cos(a)} ${cy - n * Math.sin(a)}`, o: quiz ? 0 : (show("sine:angle", "trace-0.4") + go("pyth")) }); set(th, { x: cx + 1.55 * n * Math.cos(a / 2), y: cy - 1.55 * n * Math.sin(a / 2) + 14, o: quiz ? 0 : show("sine:angle", "trace-0.4") + go("pyth") });
  // The radius, standing at the edge, bends until it lies along the wheel.
  const k = go("rad:bend", 1.6), pts = Array.from({ length: 41 }, (_, i) => { const s = i / 40, q = Math.max(k, 1e-4); return `${(cx + r - (r * (1 - Math.cos(s * q))) / q).toFixed(1)} ${(cy - (r * Math.sin(s * q)) / q).toFixed(1)}`; });
  const lift = go("rad:take", 0.8);
  set(bend, { d: lift < 1 ? `M${cx + r * lift} ${cy}L${cx + r * lift + r * (1 - lift)} ${cy - r * lift}` : "M" + pts.join("L"), o: show("rad:take", "pyth-0.4") });
  laps.forEach((e, i) => { const s = i, f = Math.min(i + go(`full:turn+${i * 0.32}`, 0.3), 2 * Math.PI); set(e, { d: f > s ? `M${cx + r * Math.cos(s)} ${cy - r * Math.sin(s)}A${r} ${r} 0 0 0 ${cx + r * Math.cos(f)} ${cy - r * Math.sin(f)}` : "", o: i ? show("full", "pyth-0.4") : 0 }); });
  // The trace.
  const run = t < at("trace") ? 0 : t < at("rad") ? a : 0, wx = (v) => 530 + (v / (2 * Math.PI)) * 480, tr = show("trace", "rad-0.4");
  const wave = (f, to) => "M" + Array.from({ length: 121 }, (_, i) => { const v = (to * i) / 120; return `${wx(v).toFixed(1)} ${(cy - 185 * f(v)).toFixed(1)}`; }).join("L");
  set(sw, { d: wave(Math.sin, run), o: tr }); set(base, { o: tr }); set(cw, { d: wave(Math.cos, 2 * Math.PI * go("cwave", 1.8)), o: tr * go("cwave", 0.1) });
  set(link, { x1: x, y1: y, x2: wx(run), y2: y, o: tr * (1 - go("trace.end", 1.6)) });
  $("sv").textContent = fix(Math.sin(a), 2); $("cv").textContent = fix(Math.cos(a), 2);
  const A = track(1, ["amp:taller-0.5", 1.4, 2.5], ["freq", 0.9, 1]), F = track(1, ["freq:faster-0.6", 1.8, 3]);
  set(G, { o: show("amp", "ml-0.3") }); set(shaped, { d: P.path((v) => A * Math.sin(F * v), 0, 4 * Math.PI, 400) }); $("am").textContent = fix(A, 1); $("fr").textContent = fix(F, 1);
  set(M, { o: show("ml", "quiz-0.4") }); const c = 0.06 + 0.62 * line("ml:tell", 4.2); set(cur, { x1: 100 + 924 * c, x2: 100 + 924 * c, o: go("ml:tell") });
  rows.forEach((q, i) => { const v = Math.sin(c * 2 * Math.PI * q.f); set(q.dot, { cx: 100 + 924 * c, cy: q.y - 75 * v, o: go("ml:tell") }); $(`w${i}`).textContent = fix(v, 2); });
});''')
# ---------------------------------------------------------------- 1.7
page("1.7-sums-products-indices", "Sums, products and indices", "sigma-0.3",
 d(300,"eq",op("Σ","4","<i>i</i> = 1")+" <i>x</i><sub><i>i</i></sub>","sigma:one","mean-0.3","font-size:130px")
 + d(630,"mid","<span class='blue'>start at 1</span>","read:start","mean-0.3") + d(705,"mid","<span class='blue'>stop at 4</span>","read:stop","mean-0.3") + d(780,"mid","<span class='red'>add <i>x</i><sub><i>i</i></sub> each time</span>","read:add","walk") + d(780,"eq","<span class='red' id='run'>3</span>","walk","mean-0.3")
 + d(330,"eq","average = 16 ÷ 4 = 4","mean:divide","pi-0.3","font-size:80px") + d(500,"eq","<span class='op'><span style='border-bottom:5px solid;padding:0 14px'>1</span><span><i>n</i></span></span>"+op("Σ","<i>n</i>","<i>i</i> = 1")+" <i>x</i><sub><i>i</i></sub>","mean:average","pi-0.3")
 + d(300,"eq",op("Π","3","<i>i</i> = 1")+" <i>p</i><sub><i>i</i></sub>","pi:symbol","table-0.3","font-size:130px") + d(620,"eq","0.9 × 0.8 × 0.5","chance:nine","table-0.3") + d(740,"eq","= <span class='red'>0.36</span>","chance:point","table-0.3")
 + d(330,"eq","<i>x</i><sub><span class='blue'><i>i</i></span><span class='red'><i>j</i></span></sub>","table:two","loss-0.3","font-size:130px") + d(505,"mid","<span class='blue'><i>i</i>: row</span> &nbsp; <span class='red'><i>j</i>: column</span>","table:row","loss-0.3")
 + d(610,"eq","Σ<sub><i>i</i></sub> Σ<sub><i>j</i></sub> <i>x</i><sub><i>ij</i></sub>","double","loss-0.3") + d(740,"eq","total: <span id='dt'>0</span>","double:go","loss-0.3")
 + d(330,"eq","<span id='m4'><span class='op'><span style='border-bottom:5px solid;padding:0 14px'>1</span><span><i>n</i></span></span></span><span id='m3'>"+op("Σ","<i>n</i>","<i>i</i> = 1")+"</span> <span id='m2'>(</span><span id='m1'><span class='red'><i>ŷ</i><sub><i>i</i></sub></span> − <i>y</i><sub><i>i</i></sub></span><span id='m2b'>)<sup>2</sup></span>","loss","quiz-0.4","font-size:100px")
 + d(640,"mid","<span class='red'><i>ŷ</i></span> is the guess, <i>y</i> is the truth","mse:guess","quiz-0.4") + d(740,"eq","6 ÷ 4 = 1.5","mse:divide","quiz-0.4"),
 [(362,"eq",op("Σ","4","<i>i</i> = 1")+" <i>i</i> &nbsp;= ?")], [(620,"big","10","answer:ten")],
 "Σ is a loop that adds. Π is a loop that multiplies", "1.8 Sets, logic and proof", r'''
const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b", U = 95, floor = 830;
const mk = (vals, names) => {
  const g = add("g", {}), n = vals.length;
  add("line", { x1: 120, x2: 1000, y1: floor + 4, y2: floor + 4, stroke: INK, "stroke-width": 6 }, g);
  return { g, bars: vals.map((v, i) => ({ v, x: 170 + i * 210, r: add("rect", { x: 170 + i * 210, width: 150, rx: 6 }, g), t: add("text", { x: 245 + i * 210, "text-anchor": "middle", class: "lg", text: v }, g), n: add("text", { x: 245 + i * 210, y: floor + 80, "text-anchor": "middle", class: "blue" }, g) })) };
};
const A = mk([3, 5, 2, 6]), Q = mk([1, 2, 3, 4]);
[A, Q].forEach((S) => S.bars.forEach((b, i) => { b.n.innerHTML = S === A ? `<tspan font-style="italic">x</tspan><tspan dy="14" font-size="36">${i + 1}</tspan>` : `<tspan font-style="italic">i</tspan> = ${i + 1}`; }));
const level = add("line", { x1: 120, x2: 1000, y1: floor - 4 * U, y2: floor - 4 * U, stroke: GOLD, "stroke-width": 8, "stroke-dasharray": "4 18", "stroke-linecap": "round" }, A.g);
const C = add("g", {}), full = add("rect", { x: 130, y: 460, width: 860, height: 150, rx: 6, fill: "#d9d1c0" }, C), left = add("rect", { x: 130, y: 460, height: 150, rx: 6, fill: RED }, C);
const ct = add("text", { x: 130, y: 700, class: "lg" }, C); add("text", { x: 130, y: 420, class: "q", text: "chance that everything works so far" }, C);
const T = add("g", {}), num = [[2, 1, 4, 3], [5, 2, 1, 2], [1, 3, 2, 4]], cells = [];
num.forEach((r, i) => r.forEach((v, j) => { const c = add("rect", { x: 175 + j * 200, y: 230 + i * 200, width: 188, height: 188, rx: 8, stroke: "#d9d1c0", "stroke-width": 4 }, T); add("text", { x: 269 + j * 200, y: 350 + i * 200, "text-anchor": "middle", class: "lg bare", text: v }, T); cells.push({ i, j, v, c }); }));
[0, 1, 2].forEach((i) => add("text", { x: 130, y: 345 + i * 200, "text-anchor": "middle", class: "blue", text: i + 1 }, T)); [0, 1, 2, 3].forEach((j) => add("text", { x: 269 + j * 200, y: 200, "text-anchor": "middle", class: "red", text: j + 1 }, T));
const E = add("g", {}), P = plane({ x: [0, 5], y: [0, 10], step: [1, 1], parent: E }), ex = [[5, 4], [3, 3], [6, 8], [8, 7]].map(([g, y], i) => {
  const x = P.X(i + 1), s = Math.abs(g - y) * 93;
  return { g, y, sq: add("rect", { x, y: P.Y(Math.max(g, y)), width: s, height: s, fill: GOLD, "fill-opacity": 0.45 }, E), l: add("line", { x1: x, x2: x, y1: P.Y(g), y2: P.Y(y), stroke: GOLD, "stroke-width": 9 }, E), a: add("circle", { cx: x, cy: P.Y(y), r: 18, fill: INK }, E), b: add("circle", { cx: x, cy: P.Y(g), r: g === y ? 11 : 18, fill: RED }, E), t: add("text", { x: x + 14, y: P.Y(Math.min(g, y)) + 62, class: "shade", text: (g - y) ** 2 }, E) };
});
lesson((t) => {
  const words = ["three", "five", "two", "six"], steps = ["walk", "walk:five", "walk:two", "walk:six"], i = steps.filter((s) => t >= at(s)).length;
  set(A.g, { o: show(0.2, "pi-0.3") }); const m = go("mean:average", 1.1);
  A.bars.forEach((b, k) => { const h = (b.v + (4 - b.v) * m) * U * go(`receipt:${words[k]}`, 0.5); set(b.r, { y: floor - h, height: h, fill: t < at("mean") && t >= at("walk") && k < i ? RED : INK }); set(b.t, { y: floor - h - 24, o: go(`receipt:${words[k]}`), text: m > 0.5 ? 4 : b.v }); set(b.n, { o: go(["index:one", "index:two", "index:three", "index:four"][k]) }); });
  set(level, { o: go("mean:average") }); $("run").textContent = ["3", "3", "3 + 5 = 8", "8 + 2 = 10", "10 + 6 = 16"][i];
  set(C, { o: show("chance", "table-0.3") });
  const w = track(1, ["chance:nine", 0.8, 0.9], ["chance:eight", 0.8, 0.72], ["chance:one", 0.8, 0.36]); set(left, { width: 860 * w }); ct.textContent = fix(w, 2);
  set(T, { o: show("table", "loss-0.3") });
  const span = 2.6, r1 = Math.min(12, Math.floor(13 * line("double:row", span))), c0 = at("double:column") - 0.2, r2 = Math.min(12, Math.floor(13 * line(c0, span))), byCol = t >= c0; let sum = 0;
  cells.forEach(({ i, j, v, c }) => { const on = byCol ? j * 3 + i < r2 : i * 4 + j < r1; if (on) sum += v; const hr = t > at("table:row") && t < at("table:column") && i === 1, hc = t >= at("table:column") && t < at("double") && j === 2; c.setAttribute("fill", on ? (byCol ? "#eab4a6" : "#adc3dd") : hr ? "#adc3dd" : hc ? "#eab4a6" : "#f4efe4"); });
  $("dt").textContent = sum;
  set(E, { o: show("loss", "quiz-0.4") });
  ex.forEach((e, k) => { set(e.a, { o: go(`loss+${0.4 + k * 0.1}`) }); set(e.b, { o: go(`mse:guess+${k * 0.1}`) }); set(e.l, { o: go("mse:minus") }); set(e.sq, { o: go("mse:square") }); set(e.t, { o: go("mse:square+0.3") }); });
  const dim = (id, w) => { $(id).style.opacity = 0.22 + 0.78 * go(w); }; dim("m1", "mse:guess"); dim("m2", "mse:square"); dim("m2b", "mse:square"); dim("m3", "mse:add"); dim("m4", "mse:divide");
  set(Q.g, { o: go("quiz", 0.4) }); Q.bars.forEach((b, k) => { const h = b.v * U * go(`answer:${["one", "two", "three", "four"][k]}`, 0.5); set(b.r, { y: floor - h, height: h, fill: RED }); set(b.t, { y: floor - h - 24, o: go(`answer:${["one", "two", "three", "four"][k]}`) }); });
});''')
# ---------------------------------------------------------------- 1.8
page("1.8-sets-logic-proof", "Sets, logic and proof", "and-0.3",
 d(330,"eq","<i>S</i> ∩ <i>L</i>","and","ifthen-0.3") + d(440,"mid q","in both","and","ifthen-0.3") + d(540,"eq","<i>S</i> ∪ <i>L</i>","or","ifthen-0.3") + d(650,"mid q","in at least one","or","ifthen-0.3") + d(750,"eq","not <i>S</i>","not:complement","ifthen-0.3")
 + d(330,"say","if <span class='red'>square</span>, then <span class='blue'>rectangle</span>","ifthen:if","claim-0.3") + d(480,"eq","<span class='red'>P</span> ⇒ <span class='blue'>Q</span>","ifthen:inside","claim-0.3") + d(620,"say","not backwards","conv","iff-0.3") + d(620,"eq","<span class='red'>P</span> ⇔ <span class='blue'>Q</span>","iff:if","claim-0.3") + d(740,"mid q","if and only if","iff:if","claim-0.3")
 + d(330,"say","always true?","claim:always","contra-0.3") + d(450,"say","one bad example is enough to say no","claim:one","contra-0.3")
 + d(330,"say","assume the opposite","contra:assume","ind-0.3") + d(440,"say","watch it break","contra:break","ind-0.3") + d(600,"eq","<i>N</i> + 1 &gt; <i>N</i>","contra:add","ind-0.3")
 + d(330,"say","the first one falls","ind:first","odd-0.3") + d(440,"say","each knocks over the next","ind:each","odd-0.3") + d(620,"say","so they all fall","ind:they","odd-0.3")
 + d(330,"eq","1 = 1<sup>2</sup>","odd:one","quiz-0.4") + d(440,"eq","1 + 3 = 2<sup>2</sup>","odd:three","quiz-0.4") + d(550,"eq","1 + 3 + 5 = 3<sup>2</sup>","odd:five","quiz-0.4") + d(660,"eq","… = <i>n</i><sup>2</sup>","odd:each","quiz-0.4"),
 [(380,"say","rain ⇒ wet street"),(470,"say","Wet street. Rain?")], [(630,"say","not necessarily","answer")],
 "One counterexample kills a claim. Proof makes it certain", "1.9 Counting", r'''
const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b";
const defs = add("defs", {}); add("circle", { cx: 440, cy: 540, r: 280 }, add("clipPath", { id: "inS" }, defs));
const V = add("g", {}), out = add("path", { d: "M110 170H1010V910H110ZM440 260a280 280 0 1 0 0.1 0Z", "fill-rule": "evenodd", fill: GOLD, "fill-opacity": 0.55 }, V);
const uS = add("circle", { cx: 440, cy: 540, r: 280, fill: "#efd08c" }, V), uL = add("circle", { cx: 690, cy: 540, r: 280, fill: "#efd08c" }, V), both = add("circle", { cx: 690, cy: 540, r: 280, fill: "#efd08c", "clip-path": "url(#inS)" }, V);
add("rect", { x: 110, y: 170, width: 900, height: 740, rx: 14, fill: "none", stroke: INK, "stroke-width": 5 }, V);
const mails = []; for (let r = 0; r < 8; r++) for (let c = 0; c < 10; c++) { const x = 158 + c * 86 + (r % 2) * 30, y = 225 + r * 90; if (x < 985) mails.push(add("path", { d: `M${x - 20} ${y - 13}h40v26h-40zl20 15l20 -15`, fill: "none", stroke: "#5c5a55", "stroke-width": 3.5 }, V)); }
const S = add("circle", { cx: 440, cy: 540, fill: "none", stroke: RED, "stroke-width": 9 }, V), Lk = add("circle", { cx: 690, cy: 540, fill: "none", stroke: BLUE, "stroke-width": 9 }, V);
const lS = add("text", { x: 330, y: 138, class: "red", "text-anchor": "middle", text: "S: spam" }, V), lL = add("text", { x: 780, y: 138, class: "blue", "text-anchor": "middle", text: "L: has a link" }, V);
const N = add("g", {}), big = add("circle", { cx: 560, cy: 540, fill: "none", stroke: BLUE, "stroke-width": 9 }, N), small = add("circle", { fill: "none", stroke: RED, "stroke-width": 9 }, N);
const shapes = add("g", {}, N); for (const [x, y, w, h, q] of [[440, 560, 80, 80, 1], [560, 640, 60, 60, 1], [400, 680, 70, 70, 1], [500, 440, 50, 50, 1], [700, 300, 150, 70], [800, 480, 60, 150], [800, 720, 170, 60], [430, 225, 180, 60], [640, 830, 140, 60]]) add("rect", { x: x - w / 2, y: y - h / 2, width: w, height: h, fill: q ? RED : BLUE }, shapes);
const bl = add("text", { x: 560, y: 80, "text-anchor": "middle", class: "blue", text: "rectangles" }, N), sl = add("text", { x: 470, y: 326, "text-anchor": "middle", class: "red", text: "squares" }, N);
const Tr = add("g", {}), tries = Array.from({ length: 48 }, (_, i) => add("circle", { cx: 175 + (i % 8) * 110, cy: 265 + Math.floor(i / 8) * 110, r: 30, fill: INK }, Tr));
const O = add("g", {}), odds = [3, 5, 7, 9].map((v, i) => { const x = 215 + i * 230, g = add("g", {}, O); const c = add("circle", { cx: x, cy: 420, r: 88, fill: INK }, g); add("text", { x, y: 448, "text-anchor": "middle", class: "lg on", text: v }, g); return { c, g, k: add("text", { x, y: 610, "text-anchor": "middle", class: v === 9 ? "red" : "blue", text: v === 9 ? "3 × 3" : "prime" }, g) }; });
const B = add("g", {}); add("line", { x1: 110, x2: 1010, y1: 600, y2: 600, stroke: INK, "stroke-width": 5 }, B); add("path", { d: "M985 575L1015 600L985 625", fill: "none", stroke: INK, "stroke-width": 5 }, B);
const pN = add("g", { transform: "translate(560 600)" }, B); add("circle", { r: 26, fill: RED }, pN); add("text", { y: 100, "text-anchor": "middle", class: "lg red", "font-style": "italic", text: "N" }, pN); const crown = add("text", { x: 560, y: 400, "text-anchor": "middle", text: "the biggest?" }, B), strike = add("line", { y1: 385, y2: 385, x1: 420, stroke: RED, "stroke-width": 8 }, B);
const pM = add("g", { transform: "translate(760 600)" }, B); add("circle", { r: 26, fill: BLUE }, pM); add("text", { y: 100, "text-anchor": "middle", class: "lg blue", text: "N + 1" }, pM); const hop = add("path", { fill: "none", stroke: BLUE, "stroke-width": 9, "stroke-linecap": "round" }, B);
const D = add("g", {}); add("line", { x1: 100, x2: 1030, y1: 754, y2: 754, stroke: INK, "stroke-width": 8 }, D); const doms = Array.from({ length: 9 }, (_, i) => add("rect", { x: 0, y: -250, width: 32, height: 250, rx: 5, fill: i ? INK : RED }, D));
const K = add("g", {}), tiles = []; for (let i = 0; i < 6; i++) for (let j = 0; j < 6; j++) tiles.push({ k: Math.max(i, j), n: i >= j ? j : 2 * j - i, e: add("rect", { x: 130 + i * 142, y: 850 - j * 142, width: 134, height: 134, rx: 6, fill: Math.max(i, j) % 2 ? BLUE : RED }, K) });
const Z = add("g", {}); add("circle", { cx: 560, cy: 540, r: 400, fill: "none", stroke: BLUE, "stroke-width": 9 }, Z); add("circle", { cx: 470, cy: 600, r: 210, fill: "none", stroke: RED, "stroke-width": 9 }, Z); add("text", { x: 470, y: 616, "text-anchor": "middle", class: "red", text: "it rained" }, Z); add("text", { x: 560, y: 250, "text-anchor": "middle", class: "blue", text: "street is wet" }, Z);
const car = add("g", {}, Z); add("circle", { cx: 790, cy: 480, r: 24, fill: GOLD }, car); add("text", { x: 790, y: 560, "text-anchor": "middle", class: "shade", text: "car wash" }, car);
lesson((t) => {
  set(V, { o: show(0.2, "ifthen-0.3") });
  mails.forEach((e, i) => set(e, { o: go(0.4 + i * 0.012, 0.3) }));
  const a = go("inbox:spam", 0.8), b = go("link", 0.8); set(S, { r: 280 * a, o: a > 0 ? 1 : 0 }); set(Lk, { r: 280 * b, o: b > 0 ? 1 : 0 }); set(lS, { o: a }); set(lL, { o: b });
  set(both, { o: show("and", "or-0.2") }); const u = show("or", "not-0.2"); set(uS, { o: u }); set(uL, { o: u }); set(out, { o: go("not") });
  set(N, { o: show("ifthen", "claim-0.3") }); const same = go("iff:same-0.6", 1.2), k1 = go("ifthen:rectangle", 0.8), k2 = go("ifthen:square", 0.8);
  set(big, { r: 420 * k1, o: k1 > 0 ? 1 : 0 }); set(small, { cx: 480 + 80 * same, cy: 580 - 40 * same, r: (230 + 178 * same) * k2, o: k2 > 0 ? 1 : 0 }); set(shapes, { o: go("ifthen", 0.6) * (1 - go("iff-0.2")) }); set(bl, { o: k1 * (1 - go("iff-0.2")) }); set(sl, { o: k2 * (1 - go("iff-0.2")) });
  set(Tr, { o: show("claim", "prime-0.2") }); tries.forEach((e, i) => { set(e, { o: go(`claim:trying+${(i * 0.03).toFixed(2)}`, 0.2) }); e.setAttribute("fill", i === 29 && t > at("claim:bad") ? RED : INK); });
  set(O, { o: show("prime", "contra-0.3") }); odds.forEach((o, i) => { const w = ["prime:three", "prime:five", "prime:seven", "prime:nine"][i]; set(o.g, { o: go(w) }); set(o.k, { o: go(w + "+0.3") }); if (i === 3) o.c.setAttribute("fill", t > at("prime:dead") ? RED : INK); });
  set(B, { o: show("contra:suppose-0.3", "ind-0.3") }); set(pN, { o: go("contra:biggest") }); set(crown, { o: go("contra:biggest") }); const h = go("contra:add", 0.9); set(hop, { d: `M560 560Q${560 + 100 * h} ${560 - 170 * h} ${560 + 200 * h} 560`, o: h > 0 ? 1 : 0 }); set(pM, { o: go("contra:add+0.7") }); const s = go("contra:not", 0.5); set(strike, { x2: 420 + 280 * s, o: s > 0 ? 1 : 0 });
  set(D, { o: show("ind", "odd-0.3") });
  doms.forEach((e, i) => { const early = i < 1 ? go("ind:falls", 0.7) : 0, f = i < 1 ? early : go(`ind:each+${((i - 1) * 0.2).toFixed(1)}`, 0.9), rest = i === 8 ? 88 : 66; set(e, { transform: `translate(${135 + i * 80} 750) rotate(${(t < at("ind:each") && i < 1 ? 12 * early : rest * (i < 1 ? Math.max(12 / 66, go("ind:each", 0.9)) : f))} 32 0)` }); });
  set(K, { o: show("odd", "quiz-0.4") }); const ref = ["odd:one", "odd:three", "odd:five", "odd:each", "odd:each+0.9", "odd:each+1.8"]; tiles.forEach(({ k, n, e }) => set(e, { o: go(`${ref[k]}${ref[k].includes("+") ? "" : "+" + (n * 0.06).toFixed(2)}`, 0.3) }));
  set(Z, { o: go("quiz", 0.4) }); set(car, { o: go("answer:someone") });
});''')
# ---------------------------------------------------------------- 1.9
page("1.9-counting", "Counting", "tree-0.3",
 d(400,"eq","<span class='red'>3</span> × <span class='blue'>2</span> = 6","tree:three","books-0.3") + d(520,"mid q","choices in a row: multiply","tree:multiply","books-0.3")
 + d(330,"eq","3 × 2 × 1 = 6","slots:three","team-0.3") + d(480,"eq","3! = 6","fact","team-0.3") + d(620,"eq","10! = 3,628,800","fact:ten","team-0.3")
 + d(330,"eq","4 × 3 = 12","ordered","pascal-0.3") + d(440,"mid q","but each team twice","twice:every","pascal-0.3") + d(530,"eq","12 ÷ 2 = 6","twice:six","pascal-0.3") + d(690,"mid","“4 choose 2” = <span class='op'><span style='border-bottom:4px solid;padding:0 12px'>4!</span><span>2! 2!</span></span>","choose:called","pascal-0.3")
 + d(400,"say","each number is the sum of the two above","pascal:sum","square-0.3")
 + d(330,"eq","(<i>a</i> + <i>b</i>)<sup>2</sup> =","square:multiply","coins-0.3") + d(450,"eq","<span class='red'>1</span><i>a</i><sup>2</sup> + <span class='red'>2</span><i>ab</i> + <span class='red'>1</span><i>b</i><sup>2</sup>","square:one","coins-0.3")
 + d(330,"eq","2 × 2 × 2 × 2 = 16","coins:sixteen","quiz-0.4","font-size:84px") + d(460,"say","<span class='red'>6</span> have two heads","coins:six","quiz-0.4") + d(620,"eq","<span class='red'>6</span> ÷ 16 = 0.375","prob:six","quiz-0.4"),
 [(400,"eq","“5 choose 2” = ?")], [(620,"big","10","answer:ten"),(810,"mid q","5 × 4 ÷ 2","answer")],
 "Multiply the choices. Divide out the order", "1.10 Python and NumPy for math", r'''
const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b", hue = [RED, BLUE, GOLD, INK];
const shirt = (g, x, y, s, f) => add("path", { transform: `translate(${x} ${y}) scale(${s})`, d: "M-50 -45L-20 -58Q0 -40 20 -58L50 -45L72 -8L46 8L40 -4V58H-40V-4L-46 8L-72 -8Z", fill: f }, g);
const legs = (g, x, y, s, f) => add("path", { transform: `translate(${x} ${y}) scale(${s})`, d: "M-34 -55H34L42 60H10L0 -15L-10 60H-42Z", fill: f }, g);
const A = add("g", {}), sh = [], tr = [], ln = [];
[0, 1, 2].forEach((i) => { const y = 230 + i * 310; [0, 1].forEach((j) => { const y2 = y + (j ? 75 : -75), o = `tree+${(0.3 + (i * 2 + j) * 0.3).toFixed(1)}`; ln.push([o, add("path", { d: `M270 ${y}L560 ${y2}`, stroke: INK, "stroke-width": 6 }, A)]); const g = add("g", {}, A); shirt(g, 760, y2 - 2, 0.85, hue[i]); legs(g, 890, y2, 0.85, j ? "#8d8674" : INK); tr.push([o, g]); legs(g, 620, y2, 0.7, j ? "#8d8674" : INK); }); sh.push(shirt(A, 180, y, 1.3, hue[i])); });
const pants = [0, 1].map((j) => legs(A, 700 + j * 170, 540, 1.6, j ? "#8d8674" : INK));
const Bk = add("g", {}), perms = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]], book = (g, x, y, w, h, c) => add("rect", { x, y: y - h, width: w, height: h, rx: 5, fill: hue[c] }, g), H = [1, 0.84, 0.92];
const first = [0, 1, 2].map((c) => book(Bk, 0, 0, 90, 300 * H[c], c)); const shelf0 = add("line", { x1: 290, x2: 830, y1: 640, y2: 640, stroke: INK, "stroke-width": 10 }, Bk);
const all = perms.map((p, k) => { const g = add("g", {}, Bk), x = 190 + (k % 2) * 440, y = 330 + Math.floor(k / 2) * 300; p.forEach((c, i) => book(g, x + 30 + i * 80, y, 70, 210 * H[c], c)); add("line", { x1: x, x2: x + 290, y1: y + 5, y2: y + 5, stroke: INK, "stroke-width": 8 }, g); return g; });
const who = ["Ann", "Ben", "Cam", "Dee"], T = add("g", {}), person = (g, x, y, s, i) => { add("circle", { cx: x, cy: y - 34 * s, r: 22 * s, fill: hue[i] }, g); add("path", { d: `M${x - 40 * s} ${y + 44 * s}Q${x - 40 * s} ${y - 8 * s} ${x} ${y - 8 * s}T${x + 40 * s} ${y + 44 * s}Z`, fill: hue[i] }, g); };
const crew = who.map((n, i) => { const g = add("g", {}, T); person(g, 215 + i * 230, 520, 1.9, i); add("text", { x: 215 + i * 230, y: 680, "text-anchor": "middle", text: n }, g); return g; });
const pairs = []; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) if (i !== j) { const g = add("g", {}, T); add("rect", { x: -120, y: -75, width: 240, height: 150, rx: 12, fill: "none", stroke: "#d9d1c0", "stroke-width": 5 }, g); person(g, -52, 6, 1.1, i); person(g, 52, 6, 1.1, j); pairs.push({ i, j, g }); }
const teams = [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]];
const Pc = add("g", {}), tri = [], C = (n, k) => { let r = 1; for (let q = 0; q < k; q++) r = (r * (n - q)) / (q + 1); return Math.round(r); };
for (let n = 0; n <= 5; n++) for (let k = 0; k <= n; k++) { const x = 560 + (k - n / 2) * 160, y = 160 + n * 155; if (n) { if (k < n) add("line", { x1: x, y1: y, x2: x + 80, y2: y - 155, stroke: "#d9d1c0", "stroke-width": 5 }, Pc); if (k > 0) add("line", { x1: x, y1: y, x2: x - 80, y2: y - 155, stroke: "#d9d1c0", "stroke-width": 5 }, Pc); } }
for (let n = 0; n <= 5; n++) for (let k = 0; k <= n; k++) { const x = 560 + (k - n / 2) * 160, y = 160 + n * 155, g = add("g", {}, Pc), c = add("circle", { cx: x, cy: y, r: 56, stroke: INK, "stroke-width": 5 }, g), t = add("text", { x, y: y + 18, "text-anchor": "middle", class: "bare", text: C(n, k) }, g); tri.push({ n, k, g, c, t }); }
const Sq = add("g", {}), part = (x, y, w, h, f, s, at) => { const g = add("g", { "data-in": at }, Sq); add("rect", { x, y, width: w, height: h, fill: f, stroke: "#f4efe4", "stroke-width": 8 }, g); const e = add("text", { x: x + w / 2, y: y + h / 2 + 28, "text-anchor": "middle", class: "lg on", "font-style": "italic" }, g); e.innerHTML = s; };
const sup = '<tspan dy="-26" font-size="50" font-style="normal">2</tspan>';
part(230, 230, 420, 420, RED, "a" + sup, "square:one"); part(650, 230, 230, 420, BLUE, "ab", "square:two"); part(230, 650, 420, 230, BLUE, "ab", "square:two"); part(650, 650, 230, 230, "#805600", "b" + sup, "square:one#2");
for (const [x, y, s] of [[440, 200, "a"], [765, 200, "b"], [195, 455, "a"], [195, 780, "b"]]) add("text", { x, y, "text-anchor": "middle", class: "lg", "font-style": "italic", text: s }, Sq);
const Cn = add("g", {}), flips = Array.from({ length: 16 }, (_, m) => { const g = add("g", {}, Cn), x = 105 + (m % 2) * 480, y = 120 + Math.floor(m / 2) * 118, bits = [8, 4, 2, 1].map((b) => (m & b ? 1 : 0)), heads = bits.reduce((a, b) => a + b, 0); const f = add("rect", { x: x - 6, y: y - 50, width: 445, height: 104, rx: 12, fill: "#efd08c" }, g); bits.forEach((b, i) => { add("circle", { cx: x + 55 + i * 108, cy: y + 2, r: 43, fill: b ? RED : "#f4efe4", stroke: b ? RED : INK, "stroke-width": 4 }, g); add("text", { x: x + 55 + i * 108, y: y + 17, "text-anchor": "middle", class: b ? "sm on" : "sm bare", text: b ? "H" : "T" }, g); }); return { g, f, heads }; });
lesson((t) => {
  set(A, { o: show(0.2, "books-0.3") }); const early = 1 - go("tree", 0.4); pants.forEach((e) => set(e, { o: early * go("shirts:two") })); sh.forEach((e, i) => set(e, { o: go(0.3 + i * 0.25) })); [...ln, ...tr].forEach(([w, e]) => set(e, { o: go(w, 0.35) }));
  set(Bk, { o: show("books", "team-0.3") }); const lay = 1 - go("slots:six-0.5", 0.5), slot = ["slots:three", "slots:two", "slots:one"];
  first.forEach((e, c) => { const k = go(slot[c], 0.7), x = 170 + c * 330, x2 = 375 + c * 140; set(e, { x: x + (x2 - x) * k, y: 960 - 300 * H[c] + (635 - 960) * k - 90 * Math.sin(Math.PI * k), o: lay }); }); set(shelf0, { o: lay }); all.forEach((g, i) => set(g, { o: go(`slots:six+${(i * 0.13).toFixed(2)}`, 0.3) }));
  set(T, { o: show("team", "pascal-0.3") }); crew.forEach((g, i) => set(g, { o: (1 - go("ordered-0.2", 0.4)) * go(`team+${0.2 + i * 0.12}`) }));
  const mg = go("twice:every", 1.3); let c = 0;
  pairs.forEach((p, q) => { const lo = Math.min(p.i, p.j), hi = Math.max(p.i, p.j), h = teams.findIndex(([a, b]) => a === lo && b === hi), x0 = 170 + (q % 3) * 0 + (q % 4) * 262, y0 = 260 + Math.floor(q / 4) * 230, x1 = 260 + (h % 3) * 300, y1 = 420 + Math.floor(h / 3) * 240, swap = p.i > p.j; set(p.g, { transform: `translate(${x0 + (x1 - x0) * mg} ${y0 + (y1 - y0) * mg})`, o: go(`ordered+${(0.2 + q * 0.12).toFixed(2)}`, 0.3) * (swap ? 1 - go("twice:every+0.9", 0.4) : 1) });
    const ab = p.i + p.j === 1; p.g.firstChild.setAttribute("stroke", ab && t > at("twice:ann") && t < at("pascal") && mg < 0.99 ? RED : "#d9d1c0"); });
  const quiz = t > at("quiz-0.5"); set(Pc, { o: show("pascal", "square:two-0.3") + go("quiz", 0.4) });
  tri.forEach(({ n, k, g, c, t: tx }, i) => { const sumOn = !quiz && n === 4 && k === 2 && t > at("pascal:sum"), par = !quiz && n === 3 && (k === 1 || k === 2) && t > at("pascal:sum"), ans = quiz && n === 5 && k === 2 && t > at("answer:ten"), row = !quiz && n === 2 && t > at("square"); set(g, { o: quiz ? (n === 5 && t < at("answer:ten") ? 0.25 : 1) : go(`pascal+${(n * 0.32).toFixed(2)}`, 0.4) }); if (quiz) tx.textContent = n === 5 && t < at("answer:ten") ? "?" : C(n, k); else tx.textContent = C(n, k); c.setAttribute("fill", sumOn || ans ? GOLD : par || row ? "#efd08c" : "#f4efe4"); });
  set(Sq, { o: show("square:one-0.3", "coins-0.3") }); set(Cn, { o: show("coins", "quiz-0.4") });
  flips.forEach(({ g, f, heads }, m) => { const w = go("coins:six", 0.5); set(g, { o: go(m ? `coins:sixteen+${(m * 0.06).toFixed(2)}` : "coins+0.2", 0.3) * (heads === 2 ? 1 : 1 - 0.7 * w) }); set(f, { o: heads === 2 ? w : 0 }); });
});''')
# ---------------------------------------------------------------- 1.10
q = "quiz-0.4"
svg = ('<rect x="80" y="110" width="985" height="860" rx="18" fill="#fffdf7" stroke="#d9d1c0" stroke-width="4"/>'
 + code(215,"import numpy as np",0.6,"shape-0.3","q") + code(290,"prices = np.array([3, 5, 2, 6])","list:array","shape-0.3")
 + code(400,"total = 0","loop:start","index-0.3") + code(465,"for p in prices:","loop:add#2","index-0.3") + code(530,"    total = total + p","loop:add#2+0.4","index-0.3")
 + code(640,"prices.sum()","sum:one","index-0.3") + code(705,"16","sum:sigma","index-0.3","shade")
 + code(815,"prices / 2","half:divide","index-0.3") + code(880,"[1.5 2.5 1.  3. ]","half:every","index-0.3","shade")
 + code(400,"prices[0]","index:prices","shape-0.3") + code(465,"3","index:first","shape-0.3","shade")
 + code(215,"table = np.array([[1, 2, 3],","shape","plot-0.3") + code(280,"                  [4, 5, 6]])","shape","plot-0.3")
 + code(400,"table.shape","shape:ask","plot-0.3") + code(465,"(2, 3)","shape:tells","plot-0.3","shade")
 + code(585,"table.sum(axis=0)","axis:sum","plot-0.3") + code(650,"[5 7 9]","axis:squashed","plot-0.3","shade")
 + code(770,"table.sum(axis=1)","axis:along#2","plot-0.3") + code(835,"[ 6 15]","axis:each#2","plot-0.3","shade")
 + code(215,"import matplotlib.pyplot as plt","plot",q,"q") + code(330,"x = np.linspace(-2, 2, 200)","plot:make",q) + code(405,"y = x ** 2","plot:square",q) + code(480,"plt.plot(x, y)","plot:plot",q) + code(545,"plt.show()","plot:plot",q)
 + code(290,"np.array([1, 2, 3]) * 2","quiz",99) .replace(' data-out="99"',"") + code(400,"[2 4 6]","answer:six",99,"shade").replace(' data-out="99"',""))
page("1.10-python-and-numpy", "Python and NumPy", "loop-0.3",
 d(300,"mid","total: <span id='tot'>0</span>","loop:start","sum-0.2") + d(300,"mid","all at once","sum:one","fast-0.3")
 + d(280,"mid","adding ten million numbers","fast:adding","index-0.3") + d(400,"mid","loop: 2.4 s","fast:adding","index-0.3") + d(590,"mid","one line: 0.013 s","fast:way","index-0.3") + d(760,"small q","one run on our test machine","fast:way","index-0.3")
 + d(300,"mid","counting starts at 0","index:zero","shape-0.3")
 + d(250,"mid","2 rows, 3 columns","shape:two","axis-0.2"),
 [(400,"say","What does this line give?")], [(620,"eq","[2 4 6]","answer:six")],
 "Say it once, and it happens to every number", "2.1 What a vector is", r'''
const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b";
const tile = (g, x, y, w, v, f = INK) => { const h = add("g", {}, g), r = add("rect", { x, y, width: w, height: w, rx: 10, fill: f }, h), t = add("text", { x: x + w / 2, y: y + w / 2 + 26, "text-anchor": "middle", class: "lg on", text: v }, h); return { h, r, t, x, y }; };
const A = add("g", {}), v = [3, 5, 2, 6], row = v.map((n, i) => tile(A, 1150 + i * 168, 440, 154, n)), idx = v.map((_, i) => add("text", { x: 1227 + i * 168, y: 660, "text-anchor": "middle", class: "blue", text: i }, A));
const F = add("g", {}), slow = add("rect", { x: 1150, y: 485, height: 70, fill: INK }, F), quick = add("rect", { x: 1150, y: 675, height: 70, width: 5, fill: RED }, F);
const T = add("g", {}), cells = [1, 2, 3, 4, 5, 6].map((n, i) => ({ ...tile(T, 1150 + (i % 3) * 160, 380 + Math.floor(i / 3) * 160, 148, n), i: Math.floor(i / 3), j: i % 3 })), cs = [5, 7, 9].map((n, j) => add("text", { x: 1224 + j * 160, y: 790, "text-anchor": "middle", class: "lg red", text: n }, T)), rs = [6, 15].map((n, i) => add("text", { x: 1700, y: 480 + i * 160, "text-anchor": "middle", class: "lg blue", text: n }, T));
const G = add("g", {}), P = plane({ x: [-2, 2], y: [0, 4], box: [1160, 280, 640, 520], parent: G }), para = add("path", { fill: "none", stroke: RED, "stroke-width": 9 }, G);
lesson((t) => {
  set(A, { o: show("loop-0.1", "fast-0.3") + show("index", "shape-0.3") });
  const s = line("loop:one", at("loop.end") - at("loop:one") + 0.5), n = Math.min(4, Math.floor(s * 5)); const sum = t >= at("sum"), half = go("half:divide", 0.7) * (1 - go("fast"));
  $("tot").textContent = v.slice(0, n).reduce((a, b) => a + b, 0);
  row.forEach((e, i) => { const inx = t > at("index-0.3"); e.r.setAttribute("fill", inx ? (i === 0 && t > at("index:first") ? RED : INK) : sum ? (t > at("sum:one") ? RED : INK) : i < n ? RED : INK); e.t.textContent = half > 0.5 && !inx ? v[i] / 2 : v[i]; });
  idx.forEach((e) => set(e, { o: go("index:zero") }));
  set(F, { o: show("fast:adding", "index-0.3") }); set(slow, { width: 640 * line("fast:adding", 2.4) }); set(quick, { o: go("fast:way", 0.1) });
  set(T, { o: show("shape", "plot-0.3") });
  const a0 = t > at("axis:zero") && t < at("axis:along#2"), a1 = t >= at("axis:along#2"); cells.forEach((c) => c.r.setAttribute("fill", a0 ? ["#c8381a", "#8f2812", "#c8381a"][c.j] : a1 ? ["#1f5fa8", "#153f70"][c.i] : INK));
  cs.forEach((e, j) => set(e, { o: go(`axis:squashed+${j * 0.15}`) })); rs.forEach((e, i) => set(e, { o: go(`axis:each#2+${i * 0.2}`) }));
  set(G, { o: show("plot", "quiz-0.4") }); set(para, { d: P.path((x) => x * x, -2, -2 + 4 * go("plot:plot", 1.6)) });
});''', svg=svg)
