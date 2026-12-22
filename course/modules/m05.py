"""Module 5, Single-variable calculus: words and pictures of its nine lessons."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from build import *

CALC1 = "OpenStax, Calculus Volume 1 (free): https://openstax.org/details/books/calculus-volume-1"
CALC2 = "OpenStax, Calculus Volume 2 (free): https://openstax.org/details/books/calculus-volume-2"
BLUE1 = "3Blue1Brown, Essence of calculus: https://www.3blue1brown.com/topics/calculus"

script("5.1-limits-and-continuity", title="Limits and continuity", yt="Limits: What Happens Right Next to a Hole | ML Math 5.1",
 about="A formula can break at a single point and still make perfect sense everywhere around it. A limit is the value the graph is heading for as you get close. This lesson finds one by creeping up from both sides, says precisely what \"close\" means, shows a jump where no limit exists, and explains why machine learning likes functions you can draw without lifting the pen.",
 learn=["What a limit is, and why 0/0 is not an answer", "Approaching from the left and from the right", "What \"as close as you like\" means", "When a limit does not exist", "Continuity, and limits far out at infinity"],
 refs=[CALC1 + " (chapter 2)", BLUE1], tags=["limits", "continuity", "calculus basics", "epsilon delta"],
 lines=[
 ("hole","Here is a graph with one point missing. At x equals one, there is a hole.",.6,"A graph with a hole"),
 ("zero","The formula says why. Put in one, and you get zero over zero. That is not a number.",.8),
 ("near","So don't stand on the hole. Walk up to it. At zero point nine, the height is one point nine. At zero point nine nine, it is one point nine nine.",.8,"Walk up to it"),
 ("right","Come from the other side, and you get two point one, then two point zero one.",.7),
 ("limit","Both sides head for two. We say the limit, as x goes to one, is two.",.9),
 ("close","How close is close? Pick any band around two, as thin as you like. I can always find a stretch around one where the graph stays inside it.",.9,"How close is close?"),
 ("jump","Sometimes it fails. Here the left side heads for one, and the right side heads for three. They disagree, so there is no limit.",.9,"When there is no limit"),
 ("cont","When the limit exists, and the point is right where the limit says, the function is continuous. You can draw it without lifting your pen.",.8,"Continuity"),
 ("inf","Limits also work far away. This S curve, the sigmoid, climbs towards one for ever, and never touches it.",.8,"Limits at infinity"),
 ("ml","Machine learning likes continuous functions. A tiny turn of a knob should make a tiny change, not a sudden jump.",.8,"Why ML cares"),
 ("quiz","Your turn. This graph has a hole at three. What is the limit there?",4,"Your turn"),
 ("answer","Six. Both sides head for it, even though the point is missing.",.8),
 ("end","A limit is where the graph is heading, not where it is.",1)])
script("5.2-the-derivative", title="The derivative", yt="The Derivative: Zoom In Until a Curve Is Straight | ML Math 5.2",
 about="How fast is something moving at one single instant? Zoom in on any smooth curve and it turns into a straight line, and a straight line has a slope. That slope is the derivative. This lesson finds it for a rolling bike, turns it into a formula, and shows what it tells a machine that is learning.",
 learn=["Average speed as the slope between two points", "The derivative as a limit of those slopes", "Why smooth curves look straight up close", "The derivative as a new function", "Where a derivative does not exist"],
 refs=[CALC1 + " (chapter 3)", MML + " (section 5.1)", BLUE1], tags=["derivative", "what is a derivative", "tangent line", "slope of a curve"],
 lines=[
 ("bike","A bike rolls down a hill. After one second it has gone one metre. After two, four metres. After three, nine.",.6,"A bike on a hill"),
 ("ask","How fast is it going at exactly one second?",.7),
 ("avg","From one second to two, it covers three metres. So its average speed is three. That is the slope of this line.",.8,"Average speed is a slope"),
 ("shrink","Now shorten the wait. Half a second gives two point five. A tenth of a second gives two point one. The slopes are heading for two.",.9,"Shrinking the gap"),
 ("zoom","You can see it another way. Zoom in on the curve, and it gets straighter, and straighter, until it is a line. Its slope is two.",1,"Zoom in"),
 ("def","That slope is the derivative. Take a small step h. Divide the climb by h, and let h go to zero.",.9,"The definition"),
 ("algebra","For t squared, at one second, the slope is two plus h. When h vanishes, two is left.",.9),
 ("all","Do this at every moment, and the slopes make a new function: two t. The speed keeps growing.",.9,"The derivative is a function too"),
 ("corner","It does not always work. Zoom in on a corner, and it stays a corner. There, the derivative does not exist.",.9,"Corners"),
 ("ml","In machine learning, the curve is the error, and x is a knob. The slope says which way is uphill. So turn the knob the other way.",.9,"Why ML cares"),
 ("quiz","Your turn. How fast is the bike going at three seconds?",3.5,"Your turn"),
 ("answer","Two times three. Six metres per second.",.8),
 ("end","The derivative is the slope you see when you zoom all the way in.",1)])
script("5.3-derivative-rules", title="Derivative rules", yt="Derivative Rules You Can See, Not Memorise | ML Math 5.3",
 about="You could find every derivative from the definition, but a handful of rules does nearly all the work. This lesson shows where they come from: a square that grows two strips, a rectangle that grows one strip on each side, and the slopes of exponential, logarithm, sine and cosine curves.",
 learn=["Why the derivative of x² is 2x", "The power rule and the sum rule", "The product rule from a growing rectangle", "The quotient rule", "Derivatives of the exponential, the logarithm, sine and cosine"],
 refs=[CALC1 + " (chapter 3)", MML + " (section 5.1)", BLUE1], tags=["derivative rules", "power rule", "product rule", "quotient rule"],
 lines=[
 ("square","This square has side x, so its area is x squared. Make the side a little longer. What does the area gain?",.7,"A growing square"),
 ("strips","Two thin strips, each one x long. There is a tiny corner too, but it is so small that it vanishes in the limit.",.8),
 ("two","So the derivative of x squared is two x.",.8),
 ("cube","A cube grows three slabs, each of area x squared. That makes three x squared.",.8,"The power rule"),
 ("power","See the pattern? Bring the power down to the front, and take one off it.",.9),
 ("sum","Added pieces are easy. Take the slope of each one, and add them up.",.8,"Sums"),
 ("prod","Products need care. Think of a rectangle, f wide and g tall, with both sides growing. It gains a strip on the side, and a strip on top.",.8,"The product rule"),
 ("prule","So the rule is: the slope of f times g, plus f times the slope of g.",.9),
 ("quot","Division has a rule too. Bottom times slope of top, minus top times slope of bottom, all over the bottom squared.",.9,"The quotient rule"),
 ("exp","Some functions are famous. The slope of e to the x is itself.",.7,"Exponentials, logs and waves"),
 ("ln","The slope of the natural log is one over x. Steep at first, then flatter and flatter.",.8),
 ("sin","And the slope of sine is cosine. Where sine peaks, cosine crosses zero. The slope of cosine is minus sine.",1),
 ("quiz","Your turn. What is the derivative of x to the power of five?",3.5,"Your turn"),
 ("answer","Five x to the power of four.",.8),
 ("end","A few rules, all of them pictures, and you can differentiate almost anything.",1)])
script("5.4-the-chain-rule", title="The chain rule", yt="The Chain Rule: The Idea Behind Backpropagation | ML Math 5.4",
 about="If one gear turns the next, their speeds multiply. That is the chain rule, and it is how neural networks learn. This lesson goes from gears to a formula, checks it with real numbers, and follows a long chain backwards to see why deep networks can struggle to train.",
 learn=["Why slopes multiply along a chain", "How to use the chain rule on a function inside a function", "How to check a derivative with a small nudge", "What backpropagation does", "Why gradients can vanish in deep networks"],
 refs=[CALC1 + " (section 3.6)", GBC + " (section 6.5, backpropagation)", "Baydin et al., Automatic Differentiation in Machine Learning, a Survey: https://arxiv.org/abs/1502.05767"], tags=["chain rule", "backpropagation", "vanishing gradient", "derivative of composition"],
 lines=[
 ("gears","Three gears in a row. Turn the first one once, and the second turns twice.",.6,"Gears"),
 ("second","For every turn of the second, the third turns three times.",.6),
 ("six","So one turn of the first gives six turns of the last. Two times three. The rates multiply.",.9),
 ("chain","Functions chain in the same way. Double x and add one. Then square the result.",.8,"Functions in a chain"),
 ("nums","Start at x equals one. The first machine gives three. The second gives nine.",.8),
 ("nudge","Now nudge x a little. The first machine makes the nudge two times bigger. The second has slope two times three, so it makes it six times bigger again.",.8,"Follow a nudge"),
 ("twelve","Altogether, twelve times. That is the slope of the whole chain.",.8),
 ("rule","This is the chain rule. Outer slope times inner slope. Take the outer slope at the value that arrives there.",1,"The rule"),
 ("net","A neural network is a long chain that ends in one number: the error.",.6,"Backpropagation"),
 ("back","Start at the error, walk backwards, and multiply the slopes as you go. Every knob learns how much it matters. That is backpropagation.",1),
 ("vanish","It has a weak spot. Multiply ten slopes of one quarter, and you get about one in a million. The early knobs barely feel anything.",.9,"Vanishing gradients"),
 ("quiz","Your turn. What is the slope of sine of three x, at x equals zero?",4,"Your turn"),
 ("answer","Cosine of zero is one. Times three, the inner slope. The answer is three.",.8),
 ("end","Along a chain, slopes multiply.",1)])
script("5.5-maxima-minima-curvature", title="Maxima, minima and curvature", yt="Finding the Bottom of a Curve: Maxima, Minima, Curvature | ML Math 5.5",
 about="At the top of a hill and at the bottom of a valley, the ground is flat. So to find them, look for slope zero. The second derivative then tells you which one you found, and how sharply the curve bends. This is the heart of training: finding the lowest point of the error.",
 learn=["Why the slope is zero at a maximum or minimum", "How the second derivative tells a hill from a valley", "Inflection points, and flat places that are neither", "Local and global minima", "What curvature says about step size"],
 refs=[CALC1 + " (chapter 4)", GBC + " (section 4.3)", MML + " (chapter 7)"], tags=["maxima and minima", "second derivative test", "curvature", "optimization"],
 lines=[
 ("walk","Walk along this path. Up you go, over the top, down into a valley, and up again.",.6,"Hills and valleys"),
 ("flat","At the very top, the ground is flat. At the very bottom, it is flat too.",.7),
 ("solve","So look for slope zero. For x cubed minus three x, the slope is three x squared minus three. It is zero at minus one, and at one.",.9,"Look for slope zero"),
 ("which","But which one is the hill? Watch the slope itself. Over the hill, it falls, from plus to minus. Through the valley, it rises.",.9,"Hill or valley?"),
 ("second","The slope of the slope is called the second derivative. Here it is six x. Negative means a hill. Positive means a valley.",.9,"The second derivative"),
 ("inflect","Where it is zero, in the middle, the curve switches from bending down to bending up.",.9),
 ("trap","Be careful. Flat is not always a top or a bottom. X cubed is flat at zero, and then just keeps climbing.",.9,"A flat place that is neither"),
 ("local","And a valley may not be the lowest one. This one is only a local minimum. The global minimum is over there.",.9,"Local and global"),
 ("curv","The second derivative also says how sharp the bend is. In a narrow valley, take small steps, or you will jump right over. In a wide one, you can take big ones.",.9,"Curvature and step size"),
 ("quiz","Your turn. Where is the lowest point of x squared minus six x?",4,"Your turn"),
 ("answer","The slope is two x minus six. It is zero at three. The second derivative is two, so it is a valley.",.8),
 ("end","Slope zero finds the flat spots. Curvature tells you what they are.",1)])
script("5.6-taylor-series", title="Taylor series", yt="Taylor Series: Copying Any Curve With Simple Pieces | ML Math 5.6",
 about="How does a calculator know the cosine of one half? It can copy the curve with plain powers of x. Match the height, then the slope, then the bend, and the copy gets better each time. This lesson builds the Taylor series for cosine, shows the general recipe, shows where copies fail, and explains why optimisers use the first two terms.",
 learn=["How to copy a curve near a point with a polynomial", "Where the factorials come from", "The series for cosine and for the exponential", "That a series may only work close by", "How gradient descent and Newton's method use Taylor's idea"],
 refs=[CALC2 + " (chapter 6)", MML + " (section 5.1.1)", GBC + " (section 4.3)", BLUE1], tags=["taylor series", "taylor polynomial", "maclaurin series", "approximation"],
 lines=[
 ("ask","How would you work out the cosine of one half by hand? You can only add and multiply.",.6,"Cosine by hand"),
 ("one","Make a copy of the curve near zero. First, match its height. Cosine of zero is one, so start with one.",.8,"Match the height"),
 ("two","Next, match the slope. At zero, cosine is flat. So nothing to add.",.7,"Match the slope and the bend"),
 ("three","Then match the bend. Its second derivative is minus one. Take away half of x squared, and the copy bends the same way.",.9),
 ("four","Keep going. Add x to the fourth, over twenty four, and the copy hugs the curve for longer.",.9),
 ("more","Every new term matches one more derivative, and the copy reaches further out.",.9),
 ("half","Now try one half. Three terms give zero point eight seven seven six. That is right to four decimal places.",.9,"Try it"),
 ("rule","Here is the recipe. Take the n-th derivative at zero, divide by n factorial, and multiply by x to the n.",.9,"The recipe"),
 ("why","Why the factorial? Differentiate x cubed three times, and you are left with three times two times one. Dividing cancels it.",.9),
 ("limit","Some copies only work close by. For the log of one plus x, the copy goes wild beyond one, however many terms you add.",.9,"Where it fails"),
 ("ml","Machine learning uses the first few terms. Gradient descent trusts the straight line copy. Newton's method uses the parabola, and jumps to its lowest point.",.9,"Why ML cares"),
 ("quiz","Your turn. What is the best straight line copy of e to the x, at zero?",4,"Your turn"),
 ("answer","Height one, slope one. So, one plus x.",.8),
 ("end","Match enough derivatives at one point, and a polynomial can copy the curve around it.",1)])
script("5.7-the-integral", title="The integral", yt="The Integral: Area Is Adding Up Change | ML Math 5.7",
 about="If you know your speed at every moment, how far did you go? Cut time into thin slices, multiply speed by time in each, and add. That sum is an area, and in the limit it is the integral. This lesson shows why undoing a derivative gives the same answer: the fundamental theorem of calculus.",
 learn=["Area under a speed graph as distance", "The integral as a limit of thin bars", "Why area below the axis counts as negative", "The fundamental theorem of calculus", "Why probability is an area"],
 refs=[CALC1 + " (chapter 5)", MML + " (chapter 6, probability densities)", BLUE1], tags=["integral", "riemann sum", "fundamental theorem of calculus", "area under a curve"],
 lines=[
 ("speed","A bike speeds up steadily. After one second, two metres per second. After three seconds, six. How far has it gone?",.7,"How far did it go?"),
 ("const","If the speed never changed, it would be easy. Speed times time. That is the area of a rectangle.",.8,"Distance is an area"),
 ("bars","So cut the time into slices, and pretend the speed is constant in each one. Three bars give six metres. Too low.",.8,"Thinner and thinner bars"),
 ("thin","Use thinner bars. Six give seven and a half. Twelve give eight and a quarter. The gaps close, and the total heads for nine.",.9),
 ("int","That limit is the integral. The long S stands for sum. Add up speed, times a sliver of time, from zero to three.",.9,"The integral"),
 ("neg","If the bike rolls backwards, count its speed as negative. Area below the axis is taken away.",.9),
 ("ftc","Now a small miracle. Let the area grow to the right. How fast does it grow? In each sliver, it gains the height times the width.",.8,"The fundamental theorem"),
 ("rate","So the slope of the area is the height of the curve. Integrating undoes differentiating.",.9),
 ("use","No bars needed, then. Which function has slope two t? T squared. Nine at three, zero at zero. The distance is nine.",.9),
 ("prob","In machine learning, probability is an area. The chance of landing between two values is the area above that stretch.",.9,"Why ML cares"),
 ("quiz","Your turn. What is the area under three x squared, from zero to two?",4.5,"Your turn"),
 ("answer","X cubed has slope three x squared. At two it is eight. At zero it is zero. So the area is eight.",.8),
 ("end","An integral adds up tiny changes. Undo the derivative, and you have the total.",1)])
script("5.8-integration-techniques", title="Integration techniques", yt="Four Integration Tricks, Ending With the Gaussian | ML Math 5.8",
 about="Not every integral gives in at once. Substitution changes the ruler, integration by parts splits a rectangle in two, and improper integrals reach all the way to infinity. Together they lead to the most famous integral in machine learning: the area under the bell curve, which turns out to be the square root of pi.",
 learn=["Substitution as the chain rule in reverse", "Integration by parts as a rectangle in two pieces", "When an endless region has a finite area", "Why the Gaussian integral equals √π"],
 refs=[CALC2 + " (chapter 3)", MML + " (section 6.5, Gaussian distribution)", GBC + " (section 3.9.3)"], tags=["integration by substitution", "integration by parts", "improper integral", "gaussian integral"],
 lines=[
 ("bell","The bell curve is everywhere in machine learning. But what is the area under it? We need a few tricks to find out.",.7,"The area under the bell"),
 ("sub","First trick, substitution. This one looks nasty. But two x is exactly the slope of x squared.",.8,"Substitution"),
 ("u","So measure along u equals x squared instead. Each bar changes its shape, but keeps its area. What is left is easy.",1),
 ("parts","Second trick, by parts. It is the product rule, backwards. This curve cuts a rectangle into two pieces.",.8,"Integration by parts"),
 ("piece","One piece is the integral of u d v. The other is the integral of v d u. If one is hard, take the other away from the whole.",1),
 ("imp","Third, endless regions. Under one over x squared, starting at one, the tail goes on for ever. Yet the whole area is just one.",.8,"All the way to infinity"),
 ("harm","Under one over x, the tail is a little fatter, and the area has no limit at all.",.9),
 ("gauss","Now, the bell. Call its area A. Spin the bell round into a hill. The volume of that hill is A times A.",.9,"The Gaussian integral"),
 ("ring","Cut the hill into thin rings. A ring of radius r is two pi r around. And that extra r is just what our first trick needs.",.9),
 ("pi","The volume comes out as pi. So the area of the bell is the square root of pi.",1),
 ("quiz","Your turn. What is the whole area under e to the minus x, from zero to infinity?",4.5,"Your turn"),
 ("answer","The area up to b is one, minus e to the minus b. That last part fades to zero. So the area is one.",.8),
 ("end","Change the ruler, swap the pieces, or spin it round, until the integral is one you know.",1)])
script("5.9-sequences-and-series", title="Sequences and series", yt="Infinitely Many Numbers, One Finite Sum | ML Math 5.9",
 about="Colour half a square, then half of what is left, then half again. You add infinitely many pieces and never pass one. This lesson explains when an endless sum settles down and when it does not, gives the one formula to remember, the geometric series, and shows how reinforcement learning uses it to weigh the future.",
 learn=["The difference between a sequence and a series", "What it means to converge", "The geometric series and why its sum is 1/(1 − r)", "Why the harmonic series grows without limit", "Discounted rewards in reinforcement learning"],
 refs=[CALC2 + " (chapter 5)", "Sutton and Barto, Reinforcement Learning: An Introduction (free, section 3.3): http://incompleteideas.net/book/the-book-2nd.html"], tags=["infinite series", "geometric series", "convergence", "harmonic series"],
 lines=[
 ("fill","Colour half of this square. Then half of what is left. Then half again, and again.",.7,"Filling a square"),
 ("never","You can go on for ever, and never run out of steps. Yet you never colour more than one square.",.8),
 ("seq","The list of pieces is a sequence. One half, one quarter, one eighth. Add them up, and you have a series.",.9,"Sequence and series"),
 ("conv","Watch the running total. It climbs towards one, and gets as close as you like. We say the series converges to one.",.9,"Convergence"),
 ("geo","When each piece is the last one times r, it is a geometric series. One, plus r, plus r squared, and so on.",.8,"The geometric series"),
 ("trick","Call the sum S. Multiply it by r, and everything shifts along by one place. Subtract, and only the one is left.",.9),
 ("form","So S is one, over one minus r. It works when r is smaller than one in size.",.9),
 ("big","When r is one or more, the pieces never shrink, and the total runs away.",.8),
 ("harm","But shrinking is not enough. One, plus a half, plus a third, plus a quarter. It passes every number, just very slowly. It takes over twelve thousand pieces to pass ten.",.9,"Shrinking is not enough"),
 ("rl","A robot that learns from rewards uses this. It counts a reward one step later at nine tenths of its value. Then a point at every step, for ever, is worth only ten.",.9,"Why ML cares"),
 ("quiz","Your turn. One, plus one third, plus one ninth, and so on. What is the sum?",4.5,"Your turn"),
 ("answer","One, over one minus a third. That is one and a half.",.8),
 ("end","An endless sum can have a finite answer, if its pieces shrink fast enough.",1)])

# Shared by the pages below.
K = r'''
const INK = "#22252b", RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", RULE = "#d9d1c0", PAPER = "#f4efe4", BOX = [130, 75, 880, 860];
const pen = (stroke, w, p = "art") => add("path", { fill: "none", stroke, "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round" }, p);
const dash = (stroke, w, p = "art") => add("path", { fill: "none", stroke, "stroke-width": w, "stroke-dasharray": "4 16", "stroke-linecap": "round" }, p);
const fill = (c, o, p = "art") => add("path", { fill: c, "fill-opacity": o }, p);
const dot = (c, p = "art", r = 19) => add("circle", { r, fill: c }, p);
const ring = (c, p = "art", r = 17) => add("circle", { r, fill: PAPER, stroke: c, "stroke-width": 8 }, p);
const txt = (x, y, s, cls = "", p = "art", a = "middle") => { const e = add("text", { x, y, "text-anchor": a, class: cls }, p); e.innerHTML = s; return e; };
const poly = (a) => "M" + a.map(([x, y]) => `${x.toFixed(1)} ${y.toFixed(1)}`).join("L");
const under = (P, f, a, b, n = 120) => (b - a < 1e-6 ? "" : poly([[P.X(a), P.Y(0)], ...Array.from({ length: n + 1 }, (_, i) => { const x = a + ((b - a) * i) / n; return [P.X(x), P.Y(f(x))]; }), [P.X(b), P.Y(0)]]) + "Z");
const ticks = (P, xs, ys, y0 = 0, x0 = 0) => { for (const v of xs) txt(P.X(v), P.Y(y0) + 58, String(v).replace("-", "−"), "sm q", P.g); for (const v of ys) txt(P.X(x0) - 18, P.Y(v) + 15, String(v).replace("-", "−"), "sm q", P.g, "end"); };
// A straight piece through (x, y) with the given slope, half-length h pixels.
const touch = (P, x, y, m, h) => { const dx = P.X(1) - P.X(0), dy = (P.Y(1) - P.Y(0)) * m, l = Math.hypot(dx, dy); return poly([[P.X(x) - (dx / l) * h, P.Y(y) - (dy / l) * h], [P.X(x) + (dx / l) * h, P.Y(y) + (dy / l) * h]]); };
'''
lim = lambda s: f"<span class='op'><span>lim</span><small style='margin-top:4px'>{s}</small></span>"
INT = lambda a, b: f"<span style='font-size:1.35em;line-height:0;vertical-align:-0.08em'>∫</span><span style='display:inline-flex;flex-direction:column;justify-content:space-between;height:2.9em;vertical-align:middle;font-size:0.42em;line-height:1;margin-right:10px'><span style='padding-left:8px'>{b}</span><span>{a}</span></span>"
# A fraction with room for letters that hang below the line.
frac = lambda a, b: f"<span class='op'><span style='border-bottom:5px solid;padding:0 14px 0.12em'>{a}</span><span>{b}</span></span>"
left = "left: -1020px; "  # puts words in the art area

# ---------------------------------------------------------------- 5.1
page("5.1-limits-and-continuity", "Limits and continuity", "zero-0.3",
 d(300,"eq","<i>f</i>&hairsp;(<i>x</i>) = " + frac("<i>x</i><sup>2</sup> − 1","<i>x</i> − 1"),"zero","close-0.3") + d(560,"eq","<i>f</i>&hairsp;(1) = " + frac("0","0"),"zero:zero","near-0.3")
 + d(530,"mid q","from the left","near:walk","limit-0.3") + d(600,"mid","0.9 → <span class='red'>1.9</span>","near:height","limit-0.3") + d(670,"mid","0.99 → <span class='red'>1.99</span>","near:nine#4","limit-0.3")
 + d(530,"mid q","from the right","right:other","limit-0.3","left:360px;width:320px") + d(600,"mid","1.1 → <span class='blue'>2.1</span>","right:one","limit-0.3","left:360px;width:320px") + d(670,"mid","1.01 → <span class='blue'>2.01</span>","right:zero","limit-0.3","left:360px;width:320px")
 + d(560,"eq",lim("<i>x</i> → 1") + " <i>f</i>&hairsp;(<i>x</i>) = 2","limit:limit","close-0.3")
 + d(330,"say","<span class='blue'>pick any band around 2</span>","close:pick","jump-0.3") + d(540,"say","<span class='shade'>there is a stretch around 1 that stays inside</span>","close:always","jump-0.3")
 + d(330,"say","from the left: <span class='red'>1</span>","jump:one","cont-0.3") + d(430,"say","from the right: <span class='blue'>3</span>","jump:three","cont-0.3") + d(600,"say","no limit at the jump","jump:disagree","cont-0.3")
 + d(330,"eq","continuous","cont:continuous","inf-0.3") + d(470,"say","limit = actual value","cont:continuous","inf-0.3") + d(620,"mid q","no holes, no jumps, no lifting the pen","cont:draw","inf-0.3")
 + d(330,"say","sigmoid","inf:curve","ml-0.3") + d(450,"eq",lim("<i>x</i> → ∞") + " <i>σ</i>(<i>x</i>) = 1","inf:climbs","ml-0.3")
 + d(200,"say","small turn, <span class='red'>small change</span>","ml:tiny","quiz-0.4") + d(700,"say","small turn, <span class='blue'>sudden jump</span>","ml:sudden","quiz-0.4"),
 [(370,"say",lim("<i>x</i> → 3") + frac("<i>x</i><sup>2</sup> − 9","<i>x</i> − 3"))], [(640,"big","6","answer")],
 "A limit is where the graph is heading", "5.2 The derivative", K + r'''
const G = add("g", {}), P = plane({ x: [-1, 3], y: [-0.5, 3.5], parent: G }); ticks(P, [1, 2], [2, 3]);
const band = add("rect", { x: 95, width: 930, fill: BLUE, "fill-opacity": 0.2 }, G), zone = add("rect", { y: 75, height: 930, fill: GOLD, "fill-opacity": 0.3 }, G);
const ln = pen(INK, 10, G), redo = pen(RED, 12, G), gl = dash(GOLD, 7, G), hole = ring(INK, G), full = dot(INK, G), a = dot(RED, G), b = dot(BLUE, G);
for (const e of [hole, full]) set(e, { cx: P.X(1), cy: P.Y(2) });
const f = (x) => x + 1;
const J = add("g", {}), Q = plane({ x: [-1, 3], y: [-0.5, 3.5], parent: J }); ticks(Q, [1, 2], [1, 2, 3]);
set(pen(INK, 10, J), { d: Q.path((x) => 0.5 * x + 0.5, -1, 1) }); set(pen(INK, 10, J), { d: Q.path((x) => 0.2 * x + 2.8, 1, 3) });
set(dot(INK, J), { cx: Q.X(1), cy: Q.Y(1) }); set(ring(INK, J), { cx: Q.X(1), cy: Q.Y(3) }); const ja = dot(RED, J), jb = dot(BLUE, J);
const S = add("g", {}), W = plane({ x: [-6, 6], y: [-0.2, 1.2], step: [2, 0.5], parent: S }), sig = (x) => 1 / (1 + Math.exp(-x)); txt(W.X(0) - 18, W.Y(1) - 18, "1", "sm q", S, "end");
set(dash(GOLD, 8, S), { d: `M95 ${W.Y(1)}H1025` }); const sc = pen(RED, 10, S);
const M = add("g", {}), U = plane({ x: [-3, 3], y: [-0.2, 1.2], step: [1, 0.5], box: [95, 75, 930, 420], parent: M }), V = plane({ x: [-3, 3], y: [-0.2, 1.2], step: [1, 0.5], box: [95, 585, 930, 420], parent: M });
set(pen(INK, 9, M), { d: U.path(sig, -3, 3) }); set(pen(INK, 9, M), { d: V.path(() => 0, -3, 0) }); set(pen(INK, 9, M), { d: V.path(() => 1, 0, 3) }); const m1 = dot(RED, M, 22), m2 = dot(BLUE, M, 22);
const Z = add("g", {}), T = plane({ x: [0, 5], y: [0, 9], step: [1, 1], box: BOX, parent: Z }); ticks(T, [1, 2, 3, 4], [2, 4, 6, 8]);
set(pen(INK, 10, Z), { d: T.path((x) => x + 3, 0, 5) }); const zl = dash(GOLD, 8, Z); const zh = ring(INK, Z); set(zh, { cx: T.X(3), cy: T.Y(6) });
lesson((t) => {
  set(G, { o: show(0.1, "jump-0.3") + show("cont", "inf-0.3") });
  set(ln, { d: P.path(f, -1, -1 + 3.5 * go(0.3, 1.8)) }); set(hole, { o: go(1.1) });
  const xa = track(-0.4, ["near:walk", 1.8, 0.75], ["near:nine", 0.8, 0.9], ["near:nine#4", 0.8, 0.99], ["close-0.2", 0.6, 0.99]), xb = track(2.4, ["right", 1.4, 1.1], ["right:zero", 0.8, 1.01]);
  set(a, { cx: P.X(xa), cy: P.Y(f(xa)), o: show("near", "limit:both") }); set(b, { cx: P.X(xb), cy: P.Y(f(xb)), o: show("right", "limit:both") });
  set(gl, { d: `M${P.X(0)} ${P.Y(2)}H${P.X(1)}V${P.Y(0)}`, o: show("limit", "close:pick") });
  const e = track(1, ["close:thin-0.5", 1.6, 0.4], ["close:stays", 1.2, 0.15]);
  set(band, { y: P.Y(2 + e), height: P.Y(2 - e) - P.Y(2 + e), o: show("close:pick", "jump-0.4") }); set(zone, { x: P.X(1 - e), width: P.X(1 + e) - P.X(1 - e), o: show("close:always", "jump-0.4") });
  set(full, { o: go("cont:right", 0.5) }); set(redo, { d: P.path(f, -1, -1 + 3.5 * go("cont:draw", 1.6)), o: go("cont:draw", 0.1) });
  set(J, { o: show("jump", "cont-0.3") }); const ka = -0.8 + 1.8 * go("jump:left", 1.4), kb = 2.8 - 1.76 * go("jump:right", 1.4);
  set(ja, { cx: Q.X(ka), cy: Q.Y(0.5 * ka + 0.5), o: go("jump:left", 0.3) }); set(jb, { cx: Q.X(kb), cy: Q.Y(0.2 * kb + 2.8), o: go("jump:right", 0.3) });
  set(S, { o: show("inf", "ml-0.3") }); set(sc, { d: W.path(sig, -6, -6 + 12 * line("inf:curve", 3.6)) });
  set(M, { o: show("ml", "quiz-0.4") }); const w = 0.45 * Math.sin((t - at("ml")) * 1.7); set(m1, { cx: U.X(w), cy: U.Y(sig(w)) }); set(m2, { cx: V.X(w), cy: V.Y(w < 0 ? 0 : 1) });
  set(Z, { o: go("quiz") }); set(zl, { d: `M${T.X(3)} ${T.Y(0)}V${T.Y(6)}H${T.X(0)}`, o: go("answer") }); set(zh, { stroke: t > at("answer") ? RED : INK });
});''')
# ---------------------------------------------------------------- 5.2
page("5.2-the-derivative", "The derivative", "avg-0.3",
 d(330,"mid q","average speed","avg","zoom-0.3") + d(410,"mid","<span class='shade'><span id='rise'>3.00</span> metres ÷ <span id='run'>1.00</span> s</span>","avg:three","zoom-0.3") + d(500,"big","<span class='red' id='sl'>3.00</span>","avg:three","zoom-0.3") + d(720,"say","heading for 2","shrink:heading","zoom-0.3")
 + d(400,"mid q","zoomed in","zoom","def-0.3") + d(470,"big","× <span id='zm'>1</span>","zoom","def-0.3") + d(700,"say","slope <span class='red'>2</span>","zoom:slope","def-0.3")
 + d(290,"eq","<i>f</i>&thinsp;&hairsp;′(<i>x</i>) =","def:derivative","algebra-0.3") + d(410,"mid",lim("<i>h</i> → 0") + frac("<span class='red'><i>f</i>&hairsp;(<i>x</i> + <i>h</i>) − <i>f</i>&hairsp;(<i>x</i>)</span>","<span class='shade'><i>h</i></span>"),"def:climb","algebra-0.3","font-size:72px;white-space:nowrap")
 + d(330,"mid",frac("(1 + <i>h</i>)<sup>2</sup> − 1","<i>h</i>") + " = 2 + <i>h</i>","algebra:squared","all-0.3","font-size:80px;white-space:nowrap") + d(580,"eq","→ <span class='red'>2</span>","algebra:vanishes","all-0.3")
 + d(330,"eq","<i>f</i>&hairsp;(<i>t</i>) = <i>t</i><sup>2</sup>","all","corner-0.3") + d(450,"eq","<i>f</i>&thinsp;&hairsp;′(<i>t</i>) = <span class='blue'>2<i>t</i></span>","all:two","corner-0.3") + d(620,"say","slope <span class='red' id='mv'>0</span>","all:moment","corner-0.3")
 + d(330,"say","zoom in on a corner","corner:always","corner:stays-0.3") + d(330,"say","the error, for every setting of one knob","ml:curve","ml:slope-0.3") + d(330,"say","still a corner","corner:stays","ml-0.3") + d(480,"say","<span class='red'>slope −1</span>","corner:stays","ml-0.3") + d(570,"say","<span class='blue'>slope 1</span>","corner:stays","ml-0.3") + d(720,"say","no derivative here","corner:derivative","ml-0.3")
 + d(330,"say","slope <span class='red' id='es'>0</span>","ml:slope","quiz-0.4") + d(480,"say","step the other way, and the error falls","ml:uphill","quiz-0.4"),
 [(400,"say","distance = <i>t</i><sup>2</sup>"),(490,"say","speed at <i>t</i> = 3?")], [(640,"say","2 × 3 = 6 metres per second","answer")],
 "The derivative is the slope up close", "5.3 Derivative rules", K + r'''
const G = add("g", {}), P = plane({ x: [0, 3.5], y: [0, 10], step: [1, 2], box: BOX, parent: G }); ticks(P, [1, 2], [2, 4, 6, 8]); txt(P.X(3), P.Y(0) + 58, "3", "sm q", G);
txt(152, 128, "metres", "sm q", G, "start"); txt(1010, 918, "seconds", "sm q", G, "end");
const f = (x) => x * x, cv = pen(INK, 10, G), stairs = pen(GOLD, 9, G), Sg = add("g", { "clip-path": "url(#cl)" }, G), sec = pen(RED, 9, Sg), dl = pen(BLUE, 9, G), marks = [1, 2, 3].map((v) => set(dot(INK, G), { cx: P.X(v), cy: P.Y(v * v) })), far = dot(RED, G), run = dot(RED, G), bl = txt(0, 0, "2<tspan font-style='italic'>t</tspan>", "blue", G), hl = txt(0, 0, "h", "shade", G), one = dot(INK, G);
hl.setAttribute("font-style", "italic");
const clip = add("clipPath", { id: "cl" }); add("rect", { x: 95, y: 75, width: 930, height: 930 }, clip);
const Zm = add("g", { "clip-path": "url(#cl)" }); add("rect", { x: 97, y: 77, width: 926, height: 926, fill: "none", stroke: RULE, "stroke-width": 4 }, Zm);
const zc = pen(INK, 10, Zm), zs = pen(GOLD, 9, Zm), zd = dot(RED, Zm), z1 = txt(0, 0, "1", "shade", Zm), z2 = txt(0, 0, "2", "shade", Zm);
const C = add("g", { "clip-path": "url(#cl)" }), cg = add("path", { fill: "none", stroke: RULE, "stroke-width": 3 }, C); set(pen(RED, 11, C), { d: "M-40 100L560 700" }); set(pen(BLUE, 11, C), { d: "M560 700L1160 100" });
const E = add("g", {}), B = plane({ x: [-3, 3], y: [0, 7], parent: E }), err = (x) => 0.6 * (x - 0.6) ** 2 + 0.9; set(pen(INK, 10, E), { d: B.path(err, -3, 3) });
txt(580, 125, "error", "sm q", E, "start"); txt(1015, 985, "knob", "sm q", E, "end"); const et = pen(RED, 9, add("g", { "clip-path": "url(#cl)" }, E)), ar = add("path", { fill: BLUE }, E), ed = dot(INK, E, 22);
lesson((t) => {
  const quiz = t > at("quiz-0.5");
  set(G, { o: show(0.1, "zoom-0.1", 0.3) + show("def", "corner-0.3") + go("quiz") }); set(cv, { d: P.path(f, 0, 0.001 + 3.161 * go(0.3, 1.6)) });
  marks.forEach((e, i) => set(e, { o: quiz ? (i === 2 ? 1 : 0) : show(`bike:${["one", "two", "three"][i]}`, i ? "avg-0.2" : "def-0.2", 0.3) }));
  set(one, { cx: P.X(1), cy: P.Y(1), r: 19 + 8 * show("ask:exactly", "avg", 0.3), o: show("def-0.2", "all-0.2") });
  const h = track(1, ["shrink:half", 1, 0.5], ["shrink:tenth", 1.2, 0.1], ["def-0.1", 0.1, 1.4], ["def:zero", 1.6, 0.35], ["algebra", 0.5, 1], ["algebra:vanishes-0.6", 1.8, 0.001]), so = show("avg", "zoom-0.1", 0.3) + show("def:step", "all-0.2");
  const m = 2 + h, x1 = 1 + h;
  set(sec, quiz ? { d: touch(P, 3, 9, 6, 300), o: go("answer") } : t > at("all-0.2") ? { d: "", o: 1 } : t < at("def") ? { d: touch(P, 1 + h / 2, (1 + x1 * x1) / 2, m, 420), o: show("avg:slope", "zoom-0.1", 0.4) } : { d: touch(P, 1 + h / 2, (1 + x1 * x1) / 2, m, 420), o: so });
  const c1 = go("avg:second", 0.9), c2 = go("avg:three", 0.9); set(stairs, { d: `M${P.X(1)} ${P.Y(1)}H${P.X(1 + h * c1)}${c2 > 0 ? `V${P.Y(1 + (x1 * x1 - 1) * c2)}` : ""}`, o: so }); set(far, { cx: P.X(x1), cy: P.Y(x1 * x1), o: so });
  set(hl, { x: P.X(1 + h / 2), y: P.Y(1) + 52, o: h > 0.3 ? show("def:step", "algebra-0.2") : 0 });
  $("rise").textContent = fix(x1 * x1 - 1, 2); $("run").textContent = fix(h, 2); $("sl").textContent = fix(m, 2);
  const s = 3.1 * line("all:every", at("all.end") - at("all:every")), ao = show("all", "corner-0.3");
  if (ao && !quiz) { set(run, { cx: P.X(s), cy: P.Y(s * s), o: ao }); set(sec, { d: touch(P, s, s * s, 2 * s, 170), o: ao }); } else set(run, { o: 0 });
  set(dl, { d: P.path((x) => 2 * x, 0, s), o: ao }); set(bl, { x: P.X(3.2), y: P.Y(5.3), o: ao * go("all:two") }); $("mv").textContent = fix(2 * s, 1);
  // Zoom in on the point (1, 1), which slides to the middle of the frame.
  const z = Math.exp(Math.log(60) * line("zoom:zoom", 6)), k = Math.min(1, Math.log(z) / Math.log(4)), cx = P.X(1) + (560 - P.X(1)) * k, cy = P.Y(1) + (540 - P.Y(1)) * k, sx = (880 / 3.5) * z, sy = 86 * z;
  set(Zm, { o: show("zoom-0.1", "def-0.3", 0.3) });
  const lo = Math.max(0, 1 - 700 / sx), hi = Math.min(3.17, 1 + 700 / sx); set(zc, { d: poly(Array.from({ length: 121 }, (_, i) => { const x = lo + ((hi - lo) * i) / 120; return [cx + (x - 1) * sx, cy - (x * x - 1) * sy]; })) }); set(zd, { cx, cy });
  const u = go("zoom:slope", 0.8), rr = 300, up = rr * 2 * (86 / (880 / 3.5)); set(zs, { d: `M${cx} ${cy}H${cx + rr * u}V${cy - up * u}`, o: u > 0 ? 1 : 0 }); set(z1, { x: cx + rr / 2, y: cy + 62, o: u }); set(z2, { x: cx + rr + 40, y: cy - up / 2 + 15, o: u }); $("zm").textContent = Math.round(z);
  set(C, { o: show("corner", "ml-0.3") }); const g = 170 * 2 ** ((2.2 * line("corner:zoom", 5)) % 1); let q = ""; for (let i = -8; i <= 8; i++) q += `M${560 + i * g} 75V1005M95 ${700 + i * g}H1025`; set(cg, { d: q });
  set(E, { o: show("ml", "quiz-0.4") }); const x = track(2.8, ["ml:turn", 0.9, 1.7], ["ml:turn+0.9", 0.8, 1.15], ["ml:turn+1.7", 0.7, 0.8]), sl = 1.2 * (x - 0.6);
  set(ed, { cx: B.X(x), cy: B.Y(err(x)) }); set(et, { d: touch(B, x, err(x), sl, 190), o: go("ml:slope") }); set(ar, { d: arrow(B.X(2.8), 900, B.X(2.8) - 260 * go("ml:turn", 0.8), 900, 16), o: go("ml:turn", 0.2) }); $("es").textContent = fix(sl, 1);
});''')
# ---------------------------------------------------------------- 5.3
row = lambda y, a, b, i, o, c="": d(y,"eq",a,i,o,left+"width:360px;text-align:right") + d(y,"eq","→",i,o,"left:-610px;width:100px") + d(y,"eq",f"<span class='red'>{b}</span>",i,o,"left:-470px;width:400px")
page("5.3-derivative-rules", "Derivative rules", "strips-0.3",
 d(350,"say","gain = <span class='red'>two strips</span> + <span class='shade'>a tiny corner</span>","strips","two-0.2") + d(330,"eq","(<i>x</i><sup>2</sup>)′ = <span class='red'>2<i>x</i></span>","two","power-0.3") + d(470,"eq","(<i>x</i><sup>3</sup>)′ = <span class='red'>3<i>x</i><sup>2</sup></span>","cube:three#2","power-0.3")
 + row(190,"<i>x</i><sup>2</sup>","2<i>x</i>","power","sum-0.3") + row(330,"<i>x</i><sup>3</sup>","3<i>x</i><sup>2</sup>","power+0.4","sum-0.3") + row(470,"<i>x</i><sup>4</sup>","4<i>x</i><sup>3</sup>","power:pattern","sum-0.3") + row(680,"<i>x</i><sup><i>n</i></sup>","<i>n</i>&thinsp;<i>x</i><sup><i>n</i>−1</sup>","power:bring","sum-0.3")
 + d(400,"say","power rule","power","sum-0.3") + d(500,"mid q","bring the power down, then take one off it","power:bring","sum-0.3")
 + d(330,"eq","<span class='red'><i>x</i><sup>2</sup></span> + <span class='blue'>3<i>x</i></span>","sum","prod-0.3",left+"top:330px;font-size:130px") + d(560,"eq","<span class='red'>2<i>x</i></span> + <span class='blue'>3</span>","sum:slope","prod-0.3",left+"top:560px;font-size:130px") + d(500,"mid q","slope","sum:slope","prod-0.3",left+"top:495px")
 + d(400,"eq","(<i>f</i> + <i>g</i>)′ = <span class='red'><i>f</i>&thinsp;&hairsp;′</span> + <span class='blue'><i>g</i>′</span>","sum:slope","prod-0.3")
 + d(380,"eq","(<i>f g</i>)′ =","prule","quot-0.3") + d(490,"eq","<span class='red'><i>f</i>&thinsp;&hairsp;′<i>g</i></span> + <span class='blue'><i>f g</i>′</span>","prule:slope","quot-0.3")
 + d(300,"eq","(<i>f</i> / <i>g</i>)′ =","quot:bottom","exp-0.3") + d(420,"mid",frac("<i>g f</i>&thinsp;&hairsp;′ − <i>f g</i>′","<i>g</i><sup>2</sup>"),"quot:bottom","exp-0.3","font-size:88px;white-space:nowrap") + d(700,"mid q","for example","quot:all","exp-0.3") + d(780,"say","(1 / <i>x</i>)′ = <span class='red'>−1 / <i>x</i><sup>2</sup></span>","quot:all","exp-0.3")
 + d(330,"eq","(<i>e<sup>x</sup></i>)′ = <span class='red'><i>e<sup>x</sup></i></span>","exp:slope","ln-0.3") + d(480,"say","height <span id='eh' class='blue'>0</span>","exp:slope","ln-0.3") + d(570,"say","slope <span id='es' class='red'>0</span>","exp:slope","ln-0.3")
 + d(300,"eq","(ln <i>x</i>)′ = <span class='red'>" + frac("1","<i>x</i>") + "</span>","ln:slope","sin-0.3") + d(570,"say","at <i>x</i> = <span id='lx'>0</span>","ln:slope","sin-0.3") + d(660,"say","slope <span id='ls' class='red'>0</span>","ln:slope","sin-0.3")
 + d(230,"eq","(sin <i>x</i>)′ = <span class='red'>cos <i>x</i></span>","sin:slope","quiz-0.4") + d(740,"eq","(cos <i>x</i>)′ = −sin <i>x</i>","sin:slope#2","quiz-0.4")
 + row(190,"<i>x</i><sup>2</sup>","2<i>x</i>","quiz",None) + row(330,"<i>x</i><sup>3</sup>","3<i>x</i><sup>2</sup>","quiz",None) + row(470,"<i>x</i><sup>4</sup>","4<i>x</i><sup>3</sup>","quiz",None) + d(680,"eq","<i>x</i><sup>5</sup>","quiz",None,left+"width:360px;text-align:right") + d(680,"eq","→","quiz",None,"left:-610px;width:100px") + d(680,"eq","?","quiz","answer-0.2","left:-470px;width:300px") + d(680,"eq","<span class='red'>5<i>x</i><sup>4</sup></span>","answer",None,"left:-470px;width:300px"),
 [(400,"eq","(<i>x</i><sup>5</sup>)′ = ?")], [(620,"big","5<i>x</i><sup>4</sup>","answer")],
 "Most rules are pictures", "5.4 The chain rule", K + r'''
const Sq = add("g", {}), base = add("rect", { x: 200, y: 380, width: 480, height: 480, fill: RULE, stroke: INK, "stroke-width": 7 }, Sq);
const s1 = add("rect", { y: 380, x: 683.5, height: 480, fill: RED }, Sq), s2 = add("rect", { x: 200, width: 480, fill: RED }, Sq), s3 = add("rect", { x: 683.5, fill: GOLD }, Sq);
const it = (s) => `<tspan font-style="italic">${s}</tspan>`; txt(440, 930, it("x"), "", Sq); txt(165, 635, it("x"), "", Sq); txt(440, 635, it("x") + "<tspan dy='-20' font-size='60%'>2</tspan>", "lg bare", Sq);
const w1 = txt(0, 930, "d" + it("x"), "shade", Sq), w2 = txt(0, 0, "d" + it("x"), "shade", Sq);
// A cube in slanted projection, and the slabs that grow on it.
const Cu = add("g", {}), pj = (x, y, z) => [210 + x + 0.42 * z, 880 - y - 0.36 * z];
const block = (c) => { const g = add("g", {}, Cu), e = c.map((k) => add("path", { fill: k, stroke: PAPER, "stroke-width": 4, "stroke-linejoin": "round" }, g)); return (x, y, z, a, b, d, o = 1) => { const F = (...p) => poly(p.map((q) => pj(...q))) + "Z"; set(g, { o }); set(e[0], { d: F([x, y, z], [x + a, y, z], [x + a, y + b, z], [x, y + b, z]) }); set(e[1], { d: F([x, y + b, z], [x + a, y + b, z], [x + a, y + b, z + d], [x, y + b, z + d]) }); set(e[2], { d: F([x + a, y, z], [x + a, y, z + d], [x + a, y + b, z + d], [x + a, y + b, z]) }); }; };
const reds = ["#c8381a", "#de7a63", "#8f2812"], cube = block(["#d9d1c0", "#e8e2d3", "#b9b09c"]), slabT = block(reds), side = block(reds), front = block(reds);
const R0 = add("g", {}); add("rect", { x: 200, y: 400, width: 560, height: 420, fill: RULE, stroke: INK, "stroke-width": 7 }, R0); txt(480, 895, it("f"), "", R0); txt(155, 625, it("g"), "", R0); txt(480, 630, it("f g"), "lg bare", R0);
const r1 = add("rect", { x: 763.5, y: 400, height: 420, fill: RED }, R0), r2 = add("rect", { x: 200, width: 560, fill: BLUE }, R0), l1 = txt(868, 625, it("f") + " ′" + it("g"), "red", R0, "start"), l2 = txt(480, 280, it("f g") + "′", "blue", R0);
const cur = (o, f, a, b, xs = [], ys = []) => { const g = add("g", {}), P = plane({ ...o, parent: g }); set(pen(INK, 10, g), { d: P.path(f, a, b, 300) }); const tn = pen(RED, 9, g), dt = dot(INK, g); return { g, P, at: (x, m, h = 190) => { set(tn, { d: touch(P, x, f(x), m, h) }); set(dt, { cx: P.X(x), cy: P.Y(f(x)) }); } }; };
const Qu = cur({ x: [0, 4], y: [0, 4] }, (x) => 1 / x, 0.25, 4), Ex = cur({ x: [-2.5, 2.5], y: [0, 8] }, Math.exp, -2.5, Math.log(8)), Ln = cur({ x: [0, 6], y: [-3, 3] }, Math.log, 0.05, 6), eh = pen(BLUE, 11, Ex.g);
const Si = cur({ x: [0, 7], y: [-1.3, 1.3], step: [Math.PI / 2, 1], box: [95, 75, 930, 420] }, Math.sin, 0, 7), Co = plane({ x: [0, 7], y: [-1.3, 1.3], step: [Math.PI / 2, 1], box: [95, 585, 930, 420], parent: Si.g }), cc = pen(RED, 10, Si.g), cd = dot(RED, Si.g), link = dash(GOLD, 6, Si.g);
txt(1015, 120, "sine", "sm", Si.g, "end"); txt(1015, 975, "slope of sine", "sm red", Si.g, "end");
lesson((t) => {
  set(Sq, { o: show(0.1, "cube-0.3") }); const w = track(0, ["square:longer-0.4", 1.2, 90], ["strips:vanishes-0.6", 1.8, 22]);
  set(s1, { width: w }); set(s2, { y: 376.5 - w, height: w }); set(s3, { width: w, y: 376.5 - w, height: w }); set(w1, { x: 684 + w / 2, o: go("square:longer") }); set(w2, { x: 150, y: 392 - w / 2, o: go("square:longer") });
  const mk = go("strips:each", 0.5); set(s3, { o: 1 - 0.7 * go("strips:vanishes", 1) });
  set(Cu, { o: show("cube", "power-0.3") }); const s = 430, th = 38 * go("cube:grows-0.2", 0.7), gap = 34 * go("cube:slabs", 0.8);
  cube(0, 0, 0, s, s, s); slabT(0, s + gap, 0, s, th, s, th > 0 ? 1 : 0); side(s + gap, 0, 0, th, s, s, th > 0 ? 1 : 0); front(0, 0, -(th + gap * 3), s, s, th, th > 0 ? 0.88 : 0);
  set(R0, { o: show("prod", "quot-0.3") }); const v = 70 * go("prod:growing-0.3", 1); set(r1, { width: v }); set(r2, { y: 396.5 - v, height: v }); set(l1, { o: go("prule:slope") }); set(l2, { o: go("prule:plus") });
  set(Qu.g, { o: show("quot", "exp-0.3") }); const x0 = 0.45 + 2.6 * line("quot", at("quot.end") - at("quot")); Qu.at(x0, -1 / x0 ** 2);
  set(Ex.g, { o: show("exp", "ln-0.3") }); const x = track(-1.6, ["exp:slope-0.3", 2.6, 1.6]), y = Math.exp(x); Ex.at(x, y, 170); set(eh, { d: `M${Ex.P.X(x)} ${Ex.P.Y(0)}V${Ex.P.Y(y)}` }); $("eh").textContent = $("es").textContent = fix(y, 2);
  set(Ln.g, { o: show("ln", "sin-0.3") }); const l = 0.35 + 4.65 * line("ln:slope", at("ln.end") - at("ln:slope")); Ln.at(l, 1 / l); $("lx").textContent = fix(l, 1); $("ls").textContent = fix(1 / l, 2);
  set(Si.g, { o: show("sin", "quiz-0.4") }); const q = 6.8 * line("sin", at("sin.end") - at("sin")); Si.at(q, Math.cos(q), 130); set(cc, { d: Co.path(Math.cos, 0, q) }); set(cd, { cx: Co.X(q), cy: Co.Y(Math.cos(q)) }); set(link, { d: `M${Co.X(q)} ${Si.P.Y(Math.sin(q))}V${Co.Y(Math.cos(q))}` });
});''')
# ---------------------------------------------------------------- 5.4
at_ = lambda x, y, s, i, o, c="mid", w=300: d(y, c, s, i, o, f"left:{x - 1150 - w // 2}px;width:{w}px;text-align:center;white-space:nowrap")
page("5.4-the-chain-rule", "The chain rule", "second-0.3",
 d(380,"say","first to second: <span class='red'>× 2</span>","second","chain-0.3") + d(480,"say","second to third: <span class='blue'>× 3</span>","second:three","chain-0.3") + d(620,"eq","<span class='red'>2</span> × <span class='blue'>3</span> = 6","six:two","chain-0.3")
 + at_(410,240,"2<i>x</i> + 1","chain:double","net-0.3") + at_(765,240,"(&nbsp;&nbsp;)<sup>2</sup>","chain:square","net-0.3")
 + d(340,"eq","(2<i>x</i> + 1)<sup>2</sup>","chain:square","rule-0.3") + d(500,"say","first slope: <span class='red'>2</span>","nudge:two","rule-0.3") + d(590,"say","second slope: <span class='blue'>2 × 3 = 6</span>","nudge:two#2","rule-0.3") + d(730,"eq","<span class='red'>2</span> × <span class='blue'>6</span> = 12","twelve","rule-0.3")
 + d(330,"eq","<i>f</i>&hairsp;(<i>g</i>(<i>x</i>))′ =","rule","net-0.3") + d(450,"eq","<span class='blue'><i>f</i>&thinsp;&hairsp;′(<i>g</i>(<i>x</i>))</span> · <span class='red'><i>g</i>′(<i>x</i>)</span>","rule:outer","net-0.3") + d(620,"mid q","outer slope, taken at the value that arrives, times inner slope","rule:take","net-0.3")
 + d(350,"say","slopes all along the chain","net:long","back:multiply-0.3") + d(350,"say","start at the error, and multiply the slopes going back","back:multiply","vanish-0.3") + d(660,"say","<span class='red'>backpropagation</span>","back:backpropagation","vanish-0.3")
 + d(380,"eq","0.25<sup id='vk'>1</sup>","vanish:multiply","quiz-0.4") + d(500,"eq","= <span class='red' id='vv'>0.25</span>","vanish:multiply","quiz-0.4","font-size:80px") + d(660,"say","early knobs barely learn","vanish:early","quiz-0.4"),
 [(400,"eq","sin(3<i>x</i>) at 0")], [(600,"eq","cos(0) × 3","answer"),(730,"big","3","answer:answer")],
 "Along a chain, slopes multiply", "5.5 Maxima, minima and curvature", K + r'''
const G = add("g", {}), Cc = 7.3, gear = (N, col, cx, cy) => { const R = N * Cc, g = add("g", {}, G), p = []; for (let i = 0; i < N; i++) for (const [a, r] of [[-0.3, -9], [-0.17, 9], [0.17, 9], [0.3, -9]]) { const q = ((i + a) * 2 * Math.PI) / N; p.push([(R + r) * Math.cos(q), (R + r) * Math.sin(q)]); } add("path", { d: poly(p) + "Z", fill: col, stroke: col, "stroke-width": 3, "stroke-linejoin": "round" }, g); add("circle", { r: Math.max(8, R * 0.12), fill: PAPER }, g); add("circle", { cy: -R * 0.68, r: Math.max(7, R * 0.09), fill: GOLD }, g); return (a) => g.setAttribute("transform", `translate(${cx} ${cy}) rotate(${a})`); };
const R1 = 36 * Cc, R2 = 18 * Cc, R3 = 6 * Cc, c1 = 110 + R1, c2 = c1 + R1 + R2, c3 = c2 + R2 + R3, g1 = gear(36, INK, c1, 520), g2 = gear(18, RED, c2, 520), g3 = gear(6, BLUE, c3, 520), n1 = txt(c1, 880, "", "", G), n2 = txt(c2, 880, "", "red", G), n3 = txt(c3, 880, "", "blue", G); txt(c1, 940, "turns", "sm q", G);
const H = add("g", {}), arr = (x1, x2) => add("path", { d: arrow(x1, 275, x2, 275, 12), fill: INK }, H), vals = [175, 588, 985];
arr(205, 270); add("rect", { x: 285, y: 190, width: 250, height: 170, rx: 18, fill: "none", stroke: RED, "stroke-width": 8 }, H); const h2 = add("g", {}, H); arr(548, 635); add("rect", { x: 650, y: 190, width: 230, height: 170, rx: 18, fill: "none", stroke: BLUE, "stroke-width": 8 }, H); arr(893, 960);
const nx = txt(160, 292, "<tspan font-style='italic'>x</tspan>", "", H), nv = ["1", "3", "9"].map((s, i) => txt([160, 592, 1000][i], 440, s, "lg", H)), bars = [INK, RED, BLUE].map((c, i) => add("rect", { x: [125, 557, 965][i], width: 70, fill: c }, H)), bl = ["1", "2", "12"].map((s, i) => txt([160, 592, 1000][i], 985, s, "", H)), mu = [txt(376, 800, "× 2", "red", H), txt(796, 800, "× 6", "blue", H)]; add("line", { x1: 105, x2: 1035, y1: 930, y2: 930, stroke: INK, "stroke-width": 4 }, H); const nl = txt(270, 700, "size of the nudge", "sm q", H, "middle");
const N = add("g", {}), sx = [160, 360, 560, 760, 960], sl = [2, 0.5, 3, 1.5], pr = [4.5, 2.25, 4.5, 1.5];
const fw = sl.map((v, i) => [add("path", { d: arrow(sx[i] + 52, 420, sx[i + 1] - 52, 420, 10), fill: INK }, N), txt(sx[i] + 100, 375, "× " + v, "sm", N)]);
const nodes = sx.map((x, i) => add("circle", { cx: x, cy: 420, r: 44, fill: i === 4 ? INK : PAPER, stroke: INK, "stroke-width": 7 }, N)); sx.forEach((x, i) => txt(x, 315, i === 4 ? "error" : "knob", "sm q", N));
const bw = sl.map((v, i) => [add("path", { fill: RED }, N), txt(sx[i], 690, fix(pr[i], 2), "red", N)]); const el = txt(sx[4], 690, "1", "red", N); const slab = txt(560, 780, "how much each one matters", "sm q", N);
const V = add("g", {}); add("line", { x1: 95, x2: 1025, y1: 900, y2: 900, stroke: INK, "stroke-width": 5 }, V); const vb = Array.from({ length: 11 }, (_, k) => add("rect", { x: 940 - k * 83, width: 62, y: 900 - 700 * 0.25 ** k, height: 700 * 0.25 ** k, fill: k ? RED : INK }, V)); txt(971, 960, "error", "sm q", V); txt(141, 960, "early", "sm q", V);
const Z = add("g", {}), P = plane({ x: [-2, 2], y: [-2, 2], parent: Z }); set(pen(INK, 10, Z), { d: P.path((x) => Math.sin(3 * x), -2, 2) }); const zt = pen(RED, 10, Z), zd = set(dot(INK, Z), { cx: P.X(0), cy: P.Y(0) }), zs = pen(GOLD, 9, Z);
lesson((t) => {
  set(G, { o: show(0.1, "chain-0.3") });
  // One turn, then half a turn (one turn of the second gear), then one turn again.
  const e = at("second-0.2"), s = at("six-0.1"), a = t < e ? 360 * line("gears:turn", e - 0.3 - at("gears:turn")) : t < s ? 180 * line("second", 3) : 360 * line("six", 3.2);
  g1(a); g2(10 - 2 * a); g3(6 * a); n1.textContent = fix(a / 360, 1); n2.textContent = fix(a / 180, 1); n3.textContent = fix(a / 60, 1); set(n3, { o: go("second") });
  set(H, { o: show("chain", "net-0.3") }); nv.forEach((x, i) => set(x, { o: go(["nums:one", "nums:three", "nums:nine"][i]) }));
  const hs = [go("nudge:nudge", 0.6), go("nudge:two", 0.8), go("nudge:six", 1)]; bars.forEach((b, i) => { const h = [28, 56, 336][i] * hs[i]; set(b, { y: 930 - h, height: h }); set(bl[i], { o: hs[i] }); }); mu.forEach((x, i) => set(x, { o: hs[i + 1] })); set(nl, { o: show("nudge:nudge", "nudge:two") });
  set(N, { o: show("net", "vanish-0.3") }); nodes.forEach((n, i) => set(n, { o: go(`net+${i * 0.25}`) })); fw.forEach((p, i) => p.forEach((q) => set(q, { o: go(`net+${0.2 + i * 0.25}`) })));
  set(el, { o: go("back:error") }); set(slab, { o: go("back:knob") }); bw.forEach(([p, q], i) => { const b = at("back:backwards"), k = go(b + (3 - i) * 0.9, 0.7); set(p, { d: arrow(sx[i + 1] - 20, 560, sx[i + 1] - 20 - 160 * k, 560, 13), o: k > 0 ? 1 : 0 }); set(q, { o: go(b + 0.5 + (3 - i) * 0.9) }); });
  set(V, { o: show("vanish", "quiz-0.4") }); const k = Math.min(10, 1 + Math.floor(line("vanish:multiply", 3) * 9.01)); vb.forEach((b, i) => set(b, { o: i <= (t > at("vanish:multiply") ? k : 0) ? 1 : 0 })); $("vk").textContent = k; $("vv").textContent = k < 5 ? String(0.25 ** k) : (0.25 ** k).toFixed(k > 7 ? 7 : 5);
  set(Z, { o: go("quiz") }); set(zt, { d: touch(P, 0, 0, 3, 430), o: go("answer") }); const u = go("answer:three", 0.8); set(zs, { d: `M${P.X(0)} ${P.Y(0)}H${P.X(0.5 * u)}V${P.Y(1.5 * u)}`, o: u > 0 ? 1 : 0 });
});''')
# ---------------------------------------------------------------- 5.5
page("5.5-maxima-minima-curvature", "Maxima, minima and curvature", "solve-0.3",
 d(300,"eq","<i>f</i>&hairsp; = <i>x</i><sup>3</sup> − 3<i>x</i>","solve:cubed","trap-0.3") + d(410,"eq","<i>f</i>&thinsp;&hairsp;′ = <span class='red'>3<i>x</i><sup>2</sup> − 3</span>","solve:three#2","trap-0.3") + d(550,"say","zero at −1 and 1","solve:zero#2","second-0.3")
 + d(680,"say","slope <span class='red' id='sl'>0</span>","which:watch","second-0.3")
 + d(520,"eq","<i>f</i>&thinsp;&hairsp;″ = <span class='blue'>6<i>x</i></span>","second:six","trap-0.3") + d(660,"say","negative: hill","second:negative","trap-0.3") + d(745,"say","positive: valley","second:positive","trap-0.3") + d(860,"mid","<span class='shade'>zero: the bend switches</span>","inflect:switches","trap-0.3")
 + d(330,"eq","<i>f</i>&hairsp; = <i>x</i><sup>3</sup>","trap:cubed","local-0.3") + d(460,"say","flat at 0, but not a top and not a bottom","trap:flat#2","local-0.3")
 + d(380,"say","<span class='blue'>local minimum</span>","local:local","curv-0.3") + d(470,"mid q","lowest nearby","local:local","curv-0.3") + d(620,"say","<span class='red'>global minimum</span>","local:global","curv-0.3") + d(710,"mid q","lowest of all","local:global","curv-0.3")
 + d(330,"say","narrow valley: big <i>f</i>&thinsp;&hairsp;″, <span class='red'>small steps</span>","curv:narrow","quiz-0.4") + d(560,"say","wide valley: small <i>f</i>&thinsp;&hairsp;″, <span class='blue'>big steps</span>","curv:wide","quiz-0.4"),
 [(400,"eq","<i>x</i><sup>2</sup> − 6<i>x</i>")], [(590,"eq","2<i>x</i> − 6 = 0","answer:two"),(710,"eq","<i>x</i> = <span class='red'>3</span>","answer:three"),(850,"mid","<i>f</i>&thinsp;&hairsp;″ = 2, a valley","answer:second")],
 "Slope zero, then check the bend", "5.6 Taylor series", K + r'''
const cl = add("clipPath", { id: "cl" }); add("rect", { x: 95, y: 75, width: 930, height: 930 }, cl);
const G = add("g", {}), P = plane({ x: [-2.3, 2.3], y: [-4, 4], parent: G }), f = (x) => x ** 3 - 3 * x, cv = pen(INK, 10, G), hill = pen(RED, 13, G), dale = pen(BLUE, 13, G);
txt(P.X(-1), P.Y(0) + 62, "−1", "sm q", G); txt(P.X(1), P.Y(0) - 26, "1", "sm q", G);
const f1 = set(pen(GOLD, 9, G), { d: touch(P, -1, 2, 0, 140) }), f2 = set(pen(GOLD, 9, G), { d: touch(P, 1, -2, 0, 140) }), tn = pen(RED, 9, G), w = dot(RED, G, 21), mid = set(dot(GOLD, G), { cx: P.X(0), cy: P.Y(0) });
const s1 = txt(P.X(-1), P.Y(2) - 45, "6 × (−1) = −6", "red", G), s2 = txt(P.X(1), P.Y(-2) + 85, "6 × 1 = 6", "blue", G);
const T = add("g", {}), Q = plane({ x: [-2, 2], y: [-4, 4], parent: T }); set(pen(INK, 10, T), { d: Q.path((x) => x ** 3, -2, 2) }); const tt = pen(RED, 9, add("g", { "clip-path": "url(#cl)" }, T)), td = dot(RED, T, 21);
const L0 = add("g", {}), B = plane({ x: [-2.3, 2.3], y: [-4, 4], parent: L0 }), g = (x) => 0.5 * x ** 4 - 2 * x * x + 0.6 * x; set(pen(INK, 10, L0), { d: B.path(g, -2.3, 2.3) });
const root = (x) => { for (let i = 0; i < 30; i++) x -= (2 * x ** 3 - 4 * x + 0.6) / (6 * x * x - 4); return x; }, lo = root(1.3), gl = root(-1.5), ld = set(dot(BLUE, L0, 23), { cx: B.X(lo), cy: B.Y(g(lo)) }), gd = set(dot(RED, L0, 23), { cx: B.X(gl), cy: B.Y(g(gl)) });
const C = add("g", {}), side = (l, k) => { const p = plane({ x: [-2, 2], y: [0, 4], box: [l, 280, 440, 560], parent: C }), h = (x) => (k * x * x) / 2; set(pen(INK, 9, C), { d: p.path(h, -2, 2) }); return { p, h }; };
const N = side(95, 8), W = side(585, 1.6); txt(315, 910, "narrow", "sm q", C); txt(805, 910, "wide", "sm q", C);
// Steps of gradient descent: x moves by minus eta times the slope.
const hops = (S, k, eta, x0, n, c) => { const xs = [x0]; for (let i = 0; i < n; i++) xs.push(xs[i] * (1 - eta * k)); const tr = pen(c, 6, C), ds = xs.map((x) => set(dot(c, C, 15), { cx: S.p.X(x), cy: S.p.Y(S.h(x)) })); return (u, o) => { const m = u * n, i = Math.min(n - 1, Math.floor(m)), q = m - i, a = xs.slice(0, i + 1).map((x) => [S.p.X(x), S.p.Y(S.h(x))]); if (q > 0) a.push([S.p.X(xs[i] + (xs[i + 1] - xs[i]) * q), S.p.Y(S.h(xs[i]) + (S.h(xs[i + 1]) - S.h(xs[i])) * q)]); set(tr, { d: poly(a), o }); ds.forEach((e, j) => set(e, { o: j <= m + 1e-6 ? o : 0 })); }; };
const small = hops(N, 8, 0.05, -0.95, 5, RED), over = hops(N, 8, 0.238, -0.95, 5, RED), big = hops(W, 1.6, 0.4, -1.9, 4, BLUE);
const Z = add("g", {}), V = plane({ x: [-1, 7], y: [-10, 4], step: [1, 2], parent: Z }); const q = (x) => x * x - 6 * x; set(pen(INK, 10, Z), { d: V.path(q, -1, 7, 300) }); const zd = set(dot(RED, Z, 22), { cx: V.X(3), cy: V.Y(-9) }), zf = set(pen(GOLD, 9, Z), { d: touch(V, 3, -9, 0, 140) }), zl = txt(V.X(3), V.Y(0) - 28, "3", "red", Z), zg = set(dash(GOLD, 7, Z), { d: `M${V.X(3)} ${V.Y(0)}V${V.Y(-8.6)}` });
lesson((t) => {
  set(G, { o: show(0.1, "trap-0.3") }); set(cv, { d: P.path(f, -2.2, -2.2 + 4.4 * go(0.1, 1.2)) });
  const x = t < at("which") ? -2.15 + 4.3 * line("walk", at("flat") - 0.2 - at("walk")) : t < at("which:through") - 0.3 ? track(-1.7, ["which:over", at("which:through") - 0.5 - at("which:over"), -0.3]) : track(0.3, ["which:through", 2.2, 1.7]);
  const sh = show("walk-0.4", "flat-0.1", 0.3) + show("which", "second-0.3"); set(w, { cx: P.X(x), cy: P.Y(f(x)), o: sh }); set(tn, { d: touch(P, x, f(x), 3 * x * x - 3, 150), o: show("which", "second-0.3") }); $("sl").textContent = fix(3 * x * x - 3, 1);
  const fo = 1 - 0.99 * go("which-0.2") ; set(f1, { o: go("flat:top") * (t > at("which-0.2") ? fo : 1) }); set(f2, { o: go("flat:bottom") * (t > at("which-0.2") ? fo : 1) });
  set(hill, { d: P.path(f, -2.2, -2.2 + 2.2 * go("second:negative-0.2", 0.9)), o: go("second:negative-0.2", 0.1) }); set(dale, { d: P.path(f, 0, 2.2 * go("second:positive-0.2", 0.9)), o: go("second:positive-0.2", 0.1) }); set(s1, { o: go("second:negative") }); set(s2, { o: go("second:positive") }); set(mid, { o: go("inflect:middle") });
  set(T, { o: show("trap", "local-0.3") }); const y = track(-1.45, ["trap:flat#2-0.8", 1, 0], ["trap:keeps-0.3", 1.4, 1.5]); set(td, { cx: Q.X(y), cy: Q.Y(y ** 3) }); set(tt, { d: touch(Q, y, y ** 3, 3 * y * y, 170) });
  set(L0, { o: show("local", "curv-0.3") }); set(ld, { o: go("local:local", 0.4) }); set(gd, { o: go("local:global", 0.4) });
  set(C, { o: show("curv", "quiz-0.4") }); const jump = t > at("curv:jump-0.5"); small(line("curv:take", 1.6), t > at("curv:narrow") && !jump ? 1 : 0); over(line("curv:jump-0.4", 2), jump ? 1 : 0); big(line("curv:wide", 2), go("curv:wide", 0.3));
  set(Z, { o: go("quiz") }); const u = go("answer:three", 0.5); for (const e of [zd, zf, zl, zg]) set(e, { o: u });
});''')
# ---------------------------------------------------------------- 5.6
page("5.6-taylor-series", "Taylor series", "one-0.3",
 d(330,"mid q","the copy","one","half-0.3") + d(410,"eq","<span class='red'>1</span>","one:start","half-0.3")
 + d(520,"say","+ 0 · <i>x</i>","two:nothing","three:take-0.3") + d(520,"eq","<span class='red'>− <i>x</i><sup>2</sup> / 2</span>","three:take","half-0.3") + d(630,"eq","<span class='red'>+ <i>x</i><sup>4</sup> / 24</span>","four:add","half-0.3") + d(740,"eq","<span class='red'>− <i>x</i><sup>6</sup> / 720 …</span>","more","half-0.3")
 + d(300,"say","copy at <i>x</i> = ½","half","rule-0.3") + d(410,"say","1 − 0.125 + 0.0026","half:three","rule-0.3") + d(510,"eq","= <span class='red'>0.8776</span>","half:zero","rule-0.3") + d(680,"mid q","the true cosine","half:right","rule-0.3") + d(750,"eq","0.87758…","half:right","rule-0.3")
 + d(300,"mid","<i>f</i>&hairsp;(<i>x</i>) = " + op("Σ","∞","<i>n</i> = 0") + frac("<i>f</i>&thinsp;<sup>(<i>n</i>)</sup>(0)","<i>n</i>!") + " <i>x<sup>n</sup></i>","rule","limit-0.3","font-size:80px;white-space:nowrap") + d(600,"mid q","<i>f</i>&thinsp;<sup>(<i>n</i>)</sup> is the <i>n</i>-th derivative","rule:n-th","limit-0.3") + d(680,"mid q","3! = 3 × 2 × 1","why:three#2","limit-0.3")
 + "".join(d(y,"eq",s,i,"limit-0.3",left+"width:930px;text-align:center;font-size:120px") for y,s,i in [(170,"<i>x</i><sup>3</sup>","why:differentiate"),(380,"3<i>x</i><sup>2</sup>","why:differentiate+0.7"),(590,"3 × 2 <i>x</i>","why:differentiate+1.4"),(800,"<span class='red'>3 × 2 × 1</span>","why:three#2")])
 + "".join(d(y,"mid q","↓ derivative",i,"limit-0.3",left+"width:930px;text-align:center") for y,i in [(310,"why:differentiate+0.7"),(520,"why:differentiate+1.4"),(730,"why:three#2")])
 + d(330,"eq","ln(1 + <i>x</i>)","limit:log","ml-0.3") + d(480,"say","<span class='red'><span id='nt'>2</span> terms</span>","limit:log","ml-0.3") + d(620,"say","no copy works past 1","limit:beyond","ml-0.3")
 + d(330,"say","<span class='red'>line copy</span>: which way is down","ml:gradient","quiz-0.4") + d(560,"say","<span class='blue'>parabola copy</span>: jump to its lowest point","ml:newton's","quiz-0.4"),
 [(400,"say","line copy of <i>e<sup>x</sup></i> at 0?")], [(640,"eq","1 + <i>x</i>","answer:one#3")],
 "Match the derivatives, copy the curve", "5.7 The integral", K + r'''
const cl = add("clipPath", { id: "cl" }); add("rect", { x: 95, y: 75, width: 930, height: 930 }, cl);
const fac = (n) => (n < 2 ? 1 : n * fac(n - 1)), T = (x, n) => { let s = 0; for (let k = 0; k <= n; k += 2) s += ((k % 4 ? -1 : 1) * x ** k) / fac(k); return s; };
const G = add("g", {}), P = plane({ x: [-6, 6], y: [-3, 3], parent: G }), cv = set(pen(INK, 10, G), { d: P.path(Math.cos, -6, 6, 300) }), copy = pen(RED, 10, G), zd = set(dot(RED, G, 21), { cx: P.X(0), cy: P.Y(1) }), qx = set(dash(GOLD, 8, G), { d: `M${P.X(0.5)} ${P.Y(0)}V${P.Y(Math.cos(0.5))}` });
txt(P.X(0.35), P.Y(1.5), "cos <tspan font-style='italic'>x</tspan>", "", G, "start"); const ql = txt(P.X(0.5) + 6, P.Y(0) + 62, "½", "shade", G);
// Close up near one half.
const H = add("g", {}), Q = plane({ x: [0, 1], y: [0.5, 1.1], step: [0.5, 0.1], box: BOX, parent: H }); txt(Q.X(0.5), Q.Y(0.5) + 58, "½", "sm q", H); txt(Q.X(1), Q.Y(0.5) + 58, "1", "sm q", H, "end"); for (const v of [0.6, 0.8, 1]) txt(112, Q.Y(v) + 15, v.toFixed(1), "sm q", H, "end");
set(pen(INK, 18, H), { d: Q.path(Math.cos, 0, 1) }); const hc = pen(RED, 8, H), hl = pen(GOLD, 8, H), hd = set(dot(RED, H, 21), { cx: Q.X(0.5), cy: Q.Y(T(0.5, 4)) });
const M = add("g", {}), L0 = plane({ x: [-1.5, 3], y: [-3, 3], parent: M }); add("rect", { x: L0.X(1), y: 75, width: L0.X(3) - L0.X(1), height: 930, fill: GOLD, "fill-opacity": 0.2 }, M); txt(L0.X(1) + 28, L0.Y(0) + 58, "1", "sm q", M); set(pen(INK, 10, M), { d: L0.path(Math.log1p, -0.999, 3, 400) });
const ln = [2, 3, 5, 9, 16].map((n) => ({ n, p: set(pen(RED, 9, M), { d: L0.path((x) => { let s = 0; for (let k = 1; k <= n; k++) s -= (-x) ** k / k; return s; }, -1, 3, 800) }) }));
const E = add("g", {}), B = plane({ x: [-2.5, 3], y: [0, 6], parent: E }), f = (x) => 0.1 * x ** 4 + 0.3 * x * x - 0.3 * x + 1, a = 2, d1 = 0.4 * a ** 3 + 0.6 * a - 0.3, d2 = 1.2 * a * a + 0.6, nw = a - d1 / d2, par = (x) => f(a) + d1 * (x - a) + (d2 / 2) * (x - a) ** 2;
set(pen(INK, 10, E), { d: B.path(f, -2.5, 3) }); txt(115, 985, "error", "sm q", E, "start"); const l1 = set(pen(RED, 9, E), { d: B.path((x) => f(a) + d1 * (x - a), -2.5, 3, 400) }), pb = set(pen(BLUE, 9, E), { d: B.path(par, -2.5, 3, 400) }), ed = dot(INK, E, 21), lp = set(dot(BLUE, E, 19), { cx: B.X(nw), cy: B.Y(par(nw)) });
const Z = add("g", {}), V = plane({ x: [-2.5, 2], y: [-1, 6], parent: Z }); set(pen(INK, 10, Z), { d: V.path(Math.exp, -2.5, 2) }); set(dot(INK, Z), { cx: V.X(0), cy: V.Y(1) }); const zt = pen(RED, 10, Z);
const tw = set(pen(GOLD, 11, G), { d: touch(P, 0, 1, 0, 130) });
lesson((t) => {
  set(tw, { o: show("two:slope", "three:take") }); set(G, { o: show(0.1, "half-0.3") }); set(qx, { o: show("ask:one", "one") }); set(ql, { o: show("ask:one", "one") }); set(zd, { o: show("one:height", "half") });
  const u = go("one:start", 0.8), stages = [["three:take", 0, 2], ["four:add", 2, 4], ["more", 4, 6], ["more:one", 6, 8], ["more:further", 8, 10]]; let y = (x) => 1;
  for (const [m, p, n] of stages) { const k = go(m, 1); if (k > 0) y = (x) => T(x, p) + (T(x, n) - T(x, p)) * k; }
  set(copy, { d: P.path(y, -6 * u, 6 * u, 400), o: u > 0 ? 1 : 0 });
  set(H, { o: show("half", "why-0.3") }); set(hc, { d: Q.path((x) => T(x, 4), 0, go("half:three", 1.2)), o: go("half:three", 0.2) }); set(hd, { o: go("half:zero") }); set(hl, { d: `M${Q.X(0.5)} ${Q.Y(0.5)}V${Q.Y(T(0.5, 4))}H${Q.X(0)}`, o: go("half:try") });
  set(M, { o: show("limit", "ml-0.3") }); const s0 = at("limit:log"), i = Math.min(4, Math.floor(clamp((t - s0) / (at("limit:add") + 0.8 - s0)) * 4.01)); ln.forEach((e, j) => set(e.p, { o: j === i && t > s0 ? 1 : 0 })); $("nt").textContent = ln[i].n;
  set(E, { o: show("ml", "quiz-0.4") }); const x = track(a, ["ml:jumps", 0.9, nw]); set(ed, { cx: B.X(x), cy: B.Y(f(x)) }); set(l1, { o: go("ml:gradient") * (1 - 0.7 * go("ml:newton's")) }); set(pb, { o: go("ml:newton's") }); set(lp, { o: go("ml:lowest") });
  set(Z, { o: go("quiz") }); const z = 3 * go("answer:slope", 0.9); set(zt, { d: V.path((v) => 1 + v, -2 * z / 3, 2 * z / 3), o: z > 0 ? 1 : 0 });
});''')
# ---------------------------------------------------------------- 5.7
page("5.7-the-integral", "The integral", "const:speed-0.3",
 d(380,"say","distance = speed × time","const:speed","bars-0.3") + d(520,"eq","4 × 3 = <span class='red'>12</span>","const:area","bars-0.3") + d(630,"mid q","metres, at a steady 4","const:area","bars-0.3")
 + d(380,"say","<span id='nb'>3</span> bars","bars:three","int-0.3") + d(470,"big","<span id='tb' class='red'>6.00</span>","bars:six","int-0.3") + d(680,"say","heading for 9","thin:heads","int-0.3")
 + d(340,"eq",INT("0","3") + "2<i>t</i> <span class='shade'>d<i>t</i></span> = <span class='red'>9</span>","int","neg-0.3","font-size:110px") + d(640,"mid q","add up speed × a sliver of time","int:add","neg-0.3")
 + d(400,"say","<span class='red'>above: added</span>","neg","ftc-0.3") + d(500,"say","<span class='blue'>below: taken away</span>","neg:below","ftc-0.3")
 + d(330,"say","new area = <span class='blue'>height</span> × <span class='shade'>width</span>","ftc:gains","use-0.3") + d(560,"say","slope of the area = <span class='blue'>height</span>","rate:slope","use-0.3") + d(780,"mid q","the fundamental theorem of calculus","rate:integrating","use-0.3")
 + d(330,"say","what has slope 2<i>t</i>?","use:which","prob-0.3") + d(440,"eq","<i>F</i>(<i>t</i>) = <i>t</i><sup>2</sup>","use:squared","prob-0.3") + d(580,"eq","3<sup>2</sup> − 0<sup>2</sup> = <span class='red'>9</span>","use:nine","prob-0.3")
 + d(400,"say","probability = <span class='red'>area</span>","prob","quiz-0.4") + d(500,"mid q","the whole area is 1","prob:between","quiz-0.4"),
 [(370,"eq",INT("0","2") + "3<i>x</i><sup>2</sup> d<i>x</i>")], [(660,"eq","2<sup>3</sup> − 0<sup>3</sup> = <span class='red'>8</span>","answer:eight")],
 "An integral adds up tiny changes", "5.8 Integration techniques", K + r'''
const G = add("g", {}), P = plane({ x: [0, 3.6], y: [0, 7], box: BOX, parent: G }); ticks(P, [1, 2, 3], [2, 4, 6]); txt(152, 128, "metres per second", "sm q", G, "start"); txt(1010, 918, "s", "sm q", G, "end");
const v = (x) => 2 * x, flat = add("rect", { x: P.X(0), y: P.Y(4), height: P.Y(0) - P.Y(4), fill: RED, "fill-opacity": 0.35 }, G), fl = pen(INK, 9, G), bars = add("path", { fill: RED, "fill-opacity": 0.45, stroke: PAPER, "stroke-width": 3 }, G), ar = fill(RED, 0.45, G), cv = pen(INK, 10, G), ds = [1, 3].map((x) => set(dot(INK, G), { cx: P.X(x), cy: P.Y(2 * x) }));
const S = add("g", {}), Q = plane({ x: [0, 4], y: [-3, 3], parent: S }), w = (x) => 2.4 * Math.sin((Math.PI * x) / 2), up = fill(RED, 0.45, S), dn = fill(BLUE, 0.45, S); set(pen(INK, 10, S), { d: Q.path(w, 0, 4) }); const pl = txt(Q.X(1), Q.Y(0.75), "+", "lg bare", S), mi = txt(Q.X(3), Q.Y(-1.1), "−", "lg bare", S); txt(1015, Q.Y(0) - 20, "time", "sm q", S, "end"); txt(115, 125, "speed", "sm q", S, "start");
const F = add("g", {}), A = plane({ x: [0, 5], y: [0, 5], parent: F }), g = (x) => 2.6 + 1.1 * Math.sin(1.3 * x) + 0.15 * x, fa = fill(RED, 0.4, F), sl = add("rect", { fill: GOLD }, F); set(pen(INK, 10, F), { d: A.path(g, 0, 5) }); const hh = pen(BLUE, 11, F), aw = txt(0, 960, "area", "bare", F);
const N = add("g", {}), B = plane({ x: [-3.5, 3.5], y: [0, 0.45], step: [1, 0.1], parent: N }), nd = (x) => Math.exp((-x * x) / 2) / Math.sqrt(2 * Math.PI), nf = fill(RED, 0.5, N); set(pen(INK, 10, N), { d: B.path(nd, -3.5, 3.5) }); const nl = pen(RED, 8, N);
const Z = add("g", {}), V = plane({ x: [0, 2.4], y: [0, 14], step: [1, 2], box: BOX, parent: Z }); ticks(V, [1, 2], [4, 8, 12]); const za = fill(RED, 0.45, Z); set(pen(INK, 10, Z), { d: V.path((x) => 3 * x * x, 0, 2.16) });
lesson((t) => {
  set(G, { o: show(0.1, "neg-0.3") + show("use", "prob-0.3") }); set(cv, { d: P.path(v, 0, 0.001 + 3.499 * go(0.3, 1.6)), o: 1 - 0.8 * show("const", "bars-0.3") }); ds.forEach((e, i) => set(e, { o: show(["speed:one", "speed:three"][i], "const-0.2") }));
  const co = show("const", "bars-0.3"); set(fl, { d: `M${P.X(0)} ${P.Y(4)}H${P.X(3 * go("const", 0.8))}`, o: co }); set(flat, { width: P.X(3 * go("const:area-0.4", 1)) - P.X(0), o: co });
  const n = t < at("thin:six") ? 3 : t < at("thin:twelve") ? 6 : t < at("thin:gaps") ? 12 : t < at("thin:total") ? 24 : t < at("thin:heads") ? 48 : 96; let s = 0, p = "";
  for (let i = 0; i < n; i++) { const x = (3 * i) / n, u = 3 / n; s += v(x) * u; p += `M${P.X(x).toFixed(1)} ${P.Y(0)}V${(P.Y(v(x)) - (x > 0 ? 0 : 6)).toFixed(1)}H${P.X(x + u).toFixed(1)}V${P.Y(0)}Z`; }
  set(bars, { d: p, "stroke-width": n > 40 ? 0 : 3, o: show("bars:cut", "int-0.3") }); $("nb").textContent = n; $("tb").textContent = fix(s, 2);
  const late = t > at("use-0.4"); set(ar, { d: under(P, v, 0, late ? 3 * go("use:nine-0.6", 1) : 3), o: late ? 1 : show("int-0.3", "neg-0.3") });
  set(S, { o: show("neg", "ftc-0.3") }); set(up, { d: under(Q, w, 0, 2 * go("neg", 1)) }); set(dn, { d: under(Q, w, 2, 2 + 2 * go("neg:below-0.6", 1)) }); set(pl, { o: go("neg", 1) }); set(mi, { o: go("neg:below") });
  set(F, { o: show("ftc", "use-0.3") }); const x = track(0.6, ["ftc:grow", 2.6, 2.4], ["rate", 3, 4.3]), k = show("ftc:sliver-0.4", "rate:slope"), dw = 0.22; set(fa, { d: under(A, g, 0, x) }); set(sl, { x: A.X(x), width: A.X(dw) - A.X(0), y: A.Y(g(x)), height: A.Y(0) - A.Y(g(x)), o: k }); set(hh, { d: `M${A.X(x)} ${A.Y(0)}V${A.Y(g(x))}`, o: go("ftc:height") }); set(aw, { x: A.X(x / 2) });
  set(N, { o: show("prob", "quiz-0.4") }); set(nf, { d: under(B, nd, -0.5, -0.5 + 1.7 * go("prob:between-0.5", 1.2)), o: go("prob:between-0.5", 0.2) }); set(nl, { d: `M${B.X(-0.5)} ${B.Y(0)}V${B.Y(nd(0.5))}M${B.X(1.2)} ${B.Y(0)}V${B.Y(nd(1.2))}`, o: go("prob:between") });
  set(Z, { o: go("quiz") }); set(za, { d: under(V, (y) => 3 * y * y, 0, 2 * go("answer", 1.6)) });
});''')
# ---------------------------------------------------------------- 5.8
page("5.8-integration-techniques", "Integration techniques", "sub-0.3",
 d(330,"eq","∫ <span class='red'>2<i>x</i></span> <i>e</i><sup>−<i>x</i>²</sup> <span class='red'>d<i>x</i></span>","sub:one","parts-0.3") + d(480,"say","<i>u</i> = <i>x</i><sup>2</sup>, <span class='red'>d<i>u</i> = 2<i>x</i> d<i>x</i></span>","sub:slope","parts-0.3") + d(610,"eq","= ∫ <i>e</i><sup>−<i>u</i></sup> <span class='red'>d<i>u</i></span>","u:left","parts-0.3")
 + d(330,"eq","<span class='red'>∫ <i>u</i> d<i>v</i></span> + <span class='blue'>∫ <i>v</i> d<i>u</i></span>","piece","imp-0.3") + d(440,"eq","= <i>u v</i>","piece:whole-1.5","imp-0.3") + d(620,"say","<span class='red'>∫ <i>u</i> d<i>v</i></span> = <i>u v</i> − <span class='blue'>∫ <i>v</i> d<i>u</i></span>","piece:take","imp-0.3","white-space:nowrap")
 + d(330,"eq","<span class='red'>1 / <i>x</i><sup>2</sup></span>","imp:squared","gauss-0.3") + d(440,"say","area → <span id='a1'>0</span>","imp:tail","gauss-0.3") + d(600,"eq","<span class='blue'>1 / <i>x</i></span>","harm:one","gauss-0.3") + d(710,"say","area → <span id='a2'>0</span>","harm:tail","gauss-0.3") + d(850,"mid q","up to <i>x</i> = <span id='bx'>1</span>","imp:tail","gauss-0.3")
 + d(330,"eq","volume = <i>A</i> × <i>A</i>","gauss:volume","quiz-0.4") + d(450,"mid","a ring: <span class='shade'>2π<i>r</i></span> · <i>e</i><sup>−<i>r</i>²</sup> · d<i>r</i>","ring:two","quiz-0.4") + d(550,"eq",INT("0","∞") + "<span class='shade'>2π<i>r</i></span> <i>e</i><sup>−<i>r</i>²</sup> d<i>r</i> = π","pi","quiz-0.4","font-size:76px") + d(790,"eq","<i>A</i> = <span class='red'>√π</span> ≈ 1.772","pi:square","quiz-0.4"),
 [(370,"eq",INT("0","∞") + "<i>e</i><sup>−<i>x</i></sup> d<i>x</i>")], [(640,"eq","1 − <i>e</i><sup>−<i>b</i></sup> → <span class='red'>1</span>","answer:one")],
 "Turn it into an integral you know", "5.9 Sequences and series", K + r'''
const G = add("g", {}), P = plane({ x: [-3, 3], y: [0, 1.2], step: [1, 0.2], parent: G }), bell = (x) => Math.exp(-x * x), ga = fill(RED, 0.4, G), gc = pen(INK, 10, G), gq = txt(560, 700, "<tspan font-style='italic'>A</tspan> = ?", "lg", G);
// Bars under 2x exp(-x^2) that turn into bars of equal area under exp(-u).
const S = add("g", {}), Q = plane({ x: [0, 4.2], y: [0, 1.1], step: [1, 0.2], box: BOX, parent: S }), n = 12, bars = add("path", { fill: RED, "fill-opacity": 0.45, stroke: PAPER, "stroke-width": 4 }, S), hot = fill(GOLD, 1, S), c1 = set(pen(INK, 10, S), { d: Q.path((x) => 2 * x * bell(x), 0, 4.2, 300) }), c2 = set(pen(BLUE, 10, S), { d: Q.path((u) => Math.exp(-u), 0, 4.2, 300) }), ax = txt(1010, 993, "", "", S, "end"), ax2 = txt(1010, 993, "", "", S, "end"); ax.innerHTML = "<tspan font-style='italic'>x</tspan>"; ax2.innerHTML = "<tspan font-style='italic'>u</tspan> = <tspan font-style='italic'>x</tspan>²";
// By parts: a curve from one corner of a rectangle to the other.
const H = add("g", {}), X = (v) => 190 + 760 * v, Y = (u) => 850 - 640 * u, cr = (v) => 0.4 * v + 0.6 * v ** 2.4, pts = Array.from({ length: 81 }, (_, i) => [X(i / 80), Y(cr(i / 80))]);
const lo = set(fill(RED, 0.45, H), { d: poly([[X(0), Y(0)], ...pts, [X(1), Y(0)]]) + "Z" }), hi = set(fill(BLUE, 0.4, H), { d: poly([[X(0), Y(0)], ...pts, [X(0), Y(1)]]) + "Z" }), hc = pen(INK, 10, H); add("rect", { x: X(0), y: Y(1), width: 760, height: 640, fill: "none", stroke: INK, "stroke-width": 6 }, H);
const I = (s) => `<tspan font-style="italic">${s}</tspan>`; txt(570, 925, I("v"), "", H); txt(145, 545, I("u"), "", H); const ll = txt(720, 740, "∫ " + I("u") + " d" + I("v"), "bare", H), hl = txt(400, 380, "∫ " + I("v") + " d" + I("u"), "bare", H);
const T = add("g", {}), B = plane({ x: [0, 9], y: [0, 1.2], step: [1, 0.2], box: BOX, parent: T }); txt(B.X(1), 993, "1", "sm q", T); const a2 = fill(BLUE, 0.3, T), a1 = fill(RED, 0.5, T), t1 = set(pen(RED, 9, T), { d: B.path((x) => 1 / x ** 2, 0.9, 9, 400) }), t2 = set(pen(BLUE, 9, T), { d: B.path((x) => 1 / x, 0.84, 9, 400) });
// The hill, as stacked rings seen from above at a slant.
const M = add("g", {}), RX = 175, HH = 520, cy = 740, rs = Array.from({ length: 27 }, (_, i) => 2.6 - i * 0.1), hill = rs.map((r) => add("ellipse", { cx: 560, fill: PAPER, stroke: RED, "stroke-width": 4 }, M)), prof = pen(INK, 9, M), rg = add("ellipse", { cx: 560, fill: "none", stroke: GOLD, "stroke-width": 20 }, M), rl = pen(INK, 6, M), rt = txt(0, 0, I("r"), "", M);
const Z = add("g", {}), V = plane({ x: [0, 6], y: [0, 1.2], step: [1, 0.2], box: BOX, parent: Z }), za = fill(RED, 0.45, Z); set(pen(INK, 10, Z), { d: V.path((x) => Math.exp(-x), 0, 6) }); const zb = txt(0, 993, I("b"), "", Z);
lesson((t) => {
  set(G, { o: show(0.1, "sub-0.3") }); set(gc, { d: P.path(bell, -3, -3 + 6 * go(0.3, 1.8)) }); set(ga, { d: under(P, bell, -3, -3 + 6 * go("bell:area-0.4", 1.2)) }); set(gq, { o: go("bell:area") });
  set(S, { o: show("sub", "parts-0.3") }); const k = go("u:along", 2.2); let p = "", hp = "";
  for (let i = 0; i < n; i++) { const a = (2 * i) / n, b = (2 * (i + 1)) / n, ar = bell(a) - bell(b), l = a + (a * a - a) * k, r = b + (b * b - b) * k, h = ar / (r - l), s = `M${Q.X(l).toFixed(1)} ${Q.Y(0)}V${Q.Y(h).toFixed(1)}H${Q.X(r).toFixed(1)}V${Q.Y(0)}Z`; if (i === 7) hp = s; p += s; }
  set(bars, { d: p, o: go("sub:exactly") }); set(hot, { d: hp, o: go("u", 0.4) }); set(c1, { o: 1 - go("u:along", 0.6) }); set(c2, { o: go("u:along+1.6", 0.6) }); set(ax, { o: 1 - go("u:along", 0.3) }); set(ax2, { o: go("u:along+0.4", 0.4) });
  set(H, { o: show("parts", "imp-0.3") }); const c = go("parts:curve", 1.4); set(hc, { d: poly(pts.slice(0, 1 + Math.round(80 * c))) }); const lq = go("piece:integral"), hq = go("piece:other"); set(lo, { o: lq }); set(ll, { o: lq }); set(hi, { o: hq * (1 - 0.65 * go("piece:take", 1)) }); set(hl, { o: hq * (1 - 0.65 * go("piece:take", 1)) });
  set(T, { o: show("imp", "gauss-0.3") }); const at1 = at("imp:tail"), b = t < at("harm") ? 10 ** (3 * line("imp:tail", at("imp.end") - at1)) : 10 ** (6 * line("harm:tail", at("harm.end") - at("harm:tail") + 0.4)), e = Math.min(9, b);
  set(a1, { d: under(B, (x) => 1 / x ** 2, 1, t < at("harm") ? e : 9, 300) }); set(a2, { d: t < at("harm") ? "" : under(B, (x) => 1 / x, 1, e, 300) }); set(t2, { o: go("harm") });
  $("a1").textContent = fix(t < at("harm") ? 1 - 1 / b : 1, 3); $("a2").textContent = fix(Math.log(b), 1); $("bx").textContent = Math.round(b).toLocaleString("en-US");
  set(M, { o: show("gauss", "quiz-0.4") }); const sp = 0.34 * go("gauss:spin", 1.6), z = (r) => cy - HH * bell(r);
  hill.forEach((q, i) => set(q, { cy: z(rs[i]), rx: Math.max(1, rs[i] * RX), ry: Math.max(0.5, rs[i] * RX * sp), o: go("gauss:spin", 0.3) })); set(prof, { d: poly(Array.from({ length: 105 }, (_, i) => { const r = -2.6 + i * 0.05; return [560 + r * RX, z(r)]; })), o: 1 - go("gauss:spin+0.8", 0.8) });
  const r = track(1.7, ["ring:radius", 1.4, 1.1], ["ring:first", 1.4, 0.6], ["pi", 2, 2.2]), ro = show("ring:rings-0.3", "pi:square"); set(rg, { cy: z(r), rx: r * RX, ry: r * RX * 0.34, o: ro }); set(rl, { d: `M560 ${z(r)}H${560 + r * RX}`, o: show("ring:radius", "pi") }); set(rt, { x: 560 + r * RX + 42, y: z(r) + 14, o: show("ring:radius", "pi") });
  set(Z, { o: go("quiz") }); const y = 5.7 * go("answer", 2.4); set(za, { d: under(V, (x) => Math.exp(-x), 0, y) }); set(zb, { x: V.X(y), o: show("answer:b", "answer:fades") });
});''')
# ---------------------------------------------------------------- 5.9
page("5.9-sequences-and-series", "Sequences and series", "seq-0.3",
 d(330,"mid q","sequence","seq:sequence","geo-0.3") + d(400,"say","½, ¼, ⅛, …","seq:half","geo-0.3") + d(540,"mid q","series","seq:series-0.4","geo-0.3") + d(610,"say","½ + ¼ + ⅛ + …","seq:add","geo-0.3") + d(740,"eq","= <span class='red'>1</span>","conv:converges","geo-0.3")
 + d(330,"say","<span class='red'><i>S</i></span> = 1 + <i>r</i> + <i>r</i><sup>2</sup> + …","geo:one","big-0.3") + d(450,"say","<i>S</i> − <i>r S</i> = 1","trick:subtract","big-0.3") + d(570,"eq","<i>S</i> = " + frac("1","1 − <i>r</i>"),"form","big-0.3") + d(820,"mid","only when −1 &lt; <i>r</i> &lt; 1","form:works","big-0.3")
 + d(330,"eq","<i>r</i> = <span class='red' id='rr'>1</span>","big","harm-0.3") + d(460,"say","the total runs away","big:total","harm-0.3")
 + d(330,"say","1 + ½ + ⅓ + ¼ + …","harm:one","rl-0.3") + d(470,"say","pieces: <span id='hn'>1</span>","harm:passes","rl-0.3") + d(560,"say","total: <span class='red' id='hs'>1.00</span>","harm:passes","rl-0.3") + d(720,"mid q","it never settles","harm:slowly","rl-0.3")
 + d(330,"say","later rewards count for less","rl:robot","rl:nine-0.3") + d(330,"say","1 + 0.9 + 0.9<sup>2</sup> + …","rl:nine","quiz-0.4") + d(460,"eq","= " + frac("1","1 − 0.9") + " = <span class='red'>10</span>","rl:worth","quiz-0.4"),
 [(400,"say","1 + ⅓ + <sup>1</sup>⁄<sub>9</sub> + … = ?")], [(620,"say",frac("1","1 − ⅓") + " = <span class='red'>1.5</span>","answer")],
 "Endless pieces can have a finite sum", "6.1 Functions as landscapes", K + r'''
const F = add("g", {}), cols = [RED, BLUE, GOLD], sq = []; { let x = 130, y = 110, w = 860, h = 860; for (let i = 0; i < 16; i++) { const v = i % 2 === 0; const r = v ? [x, y, w / 2, h] : [x, y, w, h / 2]; if (v) { x += w / 2; w /= 2; } else { y += h / 2; h /= 2; } sq.push({ r: add("rect", { x: r[0], y: r[1], width: r[2], height: r[3], fill: cols[i % 3] }, F), l: i < 5 ? txt(r[0] + r[2] / 2, r[1] + r[3] / 2 + [40, 28, 20, 16, 14][i], ["½", "¼", "⅛", "<tspan dy='-10' font-size='70%'>1</tspan><tspan dy='10'>⁄</tspan><tspan dy='6' font-size='70%'>16</tspan>", ""][i], ["xl on", "lg on", "lg bare", "sm on", ""][i], F) : null }); } }
add("rect", { x: 130, y: 110, width: 860, height: 860, fill: "none", stroke: INK, "stroke-width": 7 }, F);
const C = add("g", {}), P = plane({ x: [0, 10.5], y: [0, 1.15], step: [1, 0.25], box: BOX, parent: C }); ticks(P, [2, 4, 6, 8, 10], []); txt(112, P.Y(1) + 15, "1", "sm q", C, "end"); txt(112, P.Y(0.5) + 15, "½", "sm q", C, "end");
const pb = Array.from({ length: 10 }, (_, i) => [add("rect", { x: P.X(i + 1) - 28, width: 56, fill: RULE }, C), add("rect", { x: P.X(i + 1) - 28, width: 56, fill: cols[i % 3] }, C)]), one = set(dash(INK, 7, C), { d: `M130 ${P.Y(1)}H1010` });
// Two rows of tiles: S, and r times S, shifted by one.
const W = add("g", {}), I = (s) => `<tspan font-style="italic">${s}</tspan>`, name = (k) => (k === 0 ? "1" : k === 1 ? I("r") : `${I("r")}<tspan dy="-20" font-size="62%">${k}</tspan>`), tx = (k) => 215 + k * 165;
const tile = (k, y, c) => { const g = add("g", {}, W); add("rect", { x: tx(k), y, width: 145, height: 145, rx: 14, fill: c }, g); txt(tx(k) + 72, y + 95, name(k), "on lg", g); return g; }, r1 = [0, 1, 2, 3, 4].map((k) => tile(k, 330, RED)), r2 = [1, 2, 3, 4].map((k) => tile(k, 560, BLUE)), n1 = txt(140, 425, I("S"), "lg red", W), n2 = txt(130, 655, I("r S"), "lg blue", W), mi = txt(140, 540, "−", "lg", W);
const G = add("g", {}), Q = plane({ x: [0, 12], y: [0, 14], step: [2, 2], box: BOX, parent: G }); ticks(Q, [2, 4, 6, 8, 10], [4, 8, 12]); const gd = Array.from({ length: 12 }, () => dot(RED, G, 15)), gl = pen(RED, 6, G); txt(152, 128, "running total", "sm q", G, "start");
const Hm = [0]; for (let i = 1; i <= 13000; i++) Hm.push(Hm[i - 1] + 1 / i);
const K0 = add("g", {}), H = plane({ x: [0, 13000], y: [0, 11], step: [2000, 2], box: BOX, parent: K0 }); ticks(H, [], [2, 4, 6, 8, 10]); for (const v of [4, 8, 12]) txt(H.X(v * 1000), 993, `${v},000`, "sm q", K0); const hc = pen(RED, 10, K0), hd = dot(INK, K0), ten = set(dash(GOLD, 8, K0), { d: `M130 ${H.Y(10)}H1010` });
const Hb = add("g", {}), hb = Array.from({ length: 20 }, (_, k) => add("rect", { x: 130 + k * 45, width: 34, y: 900 - 640 / (k + 1), height: 640 / (k + 1), fill: RED }, Hb)), hf = ["1", "½", "⅓", "¼"].map((s, k) => txt(147 + k * 45, 875 - 640 / (k + 1), s, "sm", Hb)); add("line", { x1: 105, x2: 1035, y1: 900, y2: 900, stroke: INK, "stroke-width": 5 }, Hb);
const Rw = add("g", {}), rb = Array.from({ length: 40 }, (_, k) => add("rect", { x: 130 + k * 22.4, width: 18, y: 900 - 640 * 0.9 ** k, height: 640 * 0.9 ** k, fill: k % 2 ? "#de7a63" : RED }, Rw)); add("line", { x1: 105, x2: 1035, y1: 900, y2: 900, stroke: INK, "stroke-width": 5 }, Rw); txt(130, 965, "now", "sm q", Rw, "start"); txt(1025, 965, "later", "sm q", Rw, "end"); txt(560, 200, "what each point is worth today", "sm q", Rw);
const Z = add("g", {}), X = (v) => 130 + v * 430; add("line", { x1: 105, x2: 1015, y1: 620, y2: 620, stroke: INK, "stroke-width": 5 }, Z); for (const v of [0, 1, 2]) { add("line", { x1: X(v), x2: X(v), y1: 605, y2: 635, stroke: INK, "stroke-width": 5 }, Z); txt(X(v), 700, String(v), "q", Z); }
let zx = 0; const zb = Array.from({ length: 9 }, (_, i) => { const w = 3 ** -i, e = add("rect", { x: X(zx), y: 490, width: 430 * w, height: 100, fill: cols[i % 3] }, Z); zx += w; return e; }), zm = set(pen(RED, 8, Z), { d: `M${X(1.5)} 440V640` }), zt = txt(X(1.5), 415, "1.5", "red", Z), zl = [txt(X(0.5), 460, "1", "", Z), txt(X(1 + 1 / 6), 460, "⅓", "", Z)];
lesson((t) => {
  set(F, { o: show(0.1, "seq-0.3") }); const T = [at("fill"), at("fill:half#2-0.6"), at("fill:half#3-0.4"), at("fill:again#2-0.2")]; sq.forEach((q, i) => { const o = go(i < 4 ? T[i] : at("never") + (i - 4) * 0.42, 0.5); set(q.r, { o }); if (q.l) set(q.l, { o }); });
  set(C, { o: show("seq", "geo-0.3") }); pb.forEach(([a, b], i) => { const cum = go(at("seq:add") + i * 0.55, 0.8), p = 0.5 ** (i + 1), base = (1 - 2 * p) * cum, o = go(t < at("seq:add") ? at("seq") + i * 0.35 : at("seq"), 0.4); set(b, { y: P.Y(base + p), height: P.Y(0) - P.Y(p), o }); set(a, { y: P.Y(base), height: Math.max(0, P.Y(0) - P.Y(base)), o }); }); set(one, { o: go("conv") });
  set(W, { o: show("geo", "form-0.3") }); r1.forEach((e, k) => { const u = go(["geo:one", "geo:plus", "geo:squared", "geo:so", "geo:on"][k], 0.4), gone = k ? go(`trick:subtract+${k * 0.2}`, 0.5) : 0; set(e, { o: u * (1 - 0.9 * gone) }); }); set(n1, { o: go("trick:sum-0.3") }); set(n2, { o: go("trick:multiply") }); set(mi, { o: go("trick:subtract") });
  r2.forEach((e, k) => { const u = go(`trick:multiply+${k * 0.15}`, 0.5), sh = go("trick:shifts", 0.8); e.setAttribute("transform", `translate(${-165 * (1 - sh)} 0)`); set(e, { o: u * (1 - 0.9 * go(`trick:subtract+${(k + 1) * 0.2}`, 0.5)) }); });
  const r = track(0.5, ["form:works", 1.6, 0.8], ["big-0.2", 0.7, 1], ["big:more", 1.6, 1.15]); set(G, { o: show("form", "harm-0.3") }); let s = 0, term = 1; const ps = gd.map((e, i) => { s += term; term *= r; const ok = s <= 14; set(e, { cx: Q.X(i + 0.5), cy: Q.Y(Math.min(s, 14)), o: ok ? 1 : 0 }); return [Q.X(i + 0.5), Q.Y(s), ok]; }).filter((p) => p[2]); set(gl, { d: poly(ps) }); $("rr").textContent = fix(r, 2);
  set(Hb, { o: show("harm", "harm:passes-0.4") }); hb.forEach((e, k) => { const o = go(k < 4 ? at(["harm:one", "harm:half", "harm:third", "harm:quarter"][k]) : at("harm:quarter") + (k - 3) * 0.08, 0.3); set(e, { o }); if (k < 4) set(hf[k], { o }); }); set(K0, { o: show("harm:passes-0.3", "rl-0.3") }); const hn = Math.round(Math.exp(Math.log(12367) * line("harm:passes", at("harm:ten") + 0.3 - at("harm:passes")))); set(hc, { d: poly(Array.from({ length: 101 }, (_, i) => { const m = Math.max(1, Math.round(hn * (i / 100) ** 3)); return [H.X(m), H.Y(Hm[m])]; })) }); set(hd, { cx: H.X(hn), cy: H.Y(Hm[hn]) }); set(ten, { o: go("harm:takes") }); $("hn").textContent = hn.toLocaleString("en-US"); $("hs").textContent = Hm[hn].toFixed(2);
  set(Rw, { o: show("rl", "quiz-0.4") }); rb.forEach((e, k) => set(e, { o: go(at("rl") + k * 0.12, 0.3) }));
  set(Z, { o: go("quiz") }); zb.forEach((e, i) => set(e, { o: i < 3 ? go(at("quiz:one") + i * 0.7, 0.4) : go(at("answer") + (i - 3) * 0.2, 0.3) })); zl.forEach((e, i) => set(e, { o: go(at("quiz:one") + i * 0.7) })); set(zm, { o: go("answer:half") }); set(zt, { o: go("answer:half") });
});''')
