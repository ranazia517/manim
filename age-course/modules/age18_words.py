"""Age 18: the words of lessons 1 to 22. The bridge to university: analysis, linear maps, mechanics, waves and Maxwell."""
from kidkit import PLAN, script as base

T = ["age 18", "first year university", "undergraduate"]


def plan_title(slug):
    return next(p["title"] for p in PLAN if p["lesson"] == slug.split("-")[0])


def script(slug, title, yt, about, home, learn, text, sounds=(), tags=()):
    """text holds one line per thought, "id: words". Pauses follow from the length."""
    lines = []
    for row in text.strip().split("\n"):
        i, w = row.strip().split(": ", 1)
        lines.append((i, w, 5 if i == "you" else 1 if i == "end" else round(2.2 + min(0.9, len(w) / 300), 1)))
    base(slug, plan_title(slug), yt, about, home, learn, lines, sounds, list(tags) + T, speed=0.95, slower=1.25)


if __name__ == "__main__":
    import age18_words2  # noqa: F401  lessons 23 to 44

script("18.1-limits-done-properly", "Limits", "The Challenge Game Behind All of Calculus | Age 18 Math",
 "What does it really mean to get as close as you like? Mathematicians needed two hundred years to say it cleanly. Their answer is a game for two.",
 "play it with a friend: they name a tolerance, you name how close you must stay to keep it. Swap roles after each round.",
 ["The epsilon and delta game", "Proving a limit", "A function with no limit"], """
ask: For years, you have said, the slope is what we get when h goes to zero. But what does that mean, goes to? Newton himself could not say it cleanly.
old: A bishop called Berkeley made fun of it. He called those tiny pieces the ghosts of departed quantities. And he had a point.
gam: The answer came a hundred and fifty years later. It is a game, for two players. A doubter, and a defender.
fun: Take the line two x plus one. I claim that near x equals three, it gets near to seven. That is my limit.
eps: The doubter begins. She draws a band around seven, as narrow as she likes. Its half width is called epsilon. Say, nought point two.
del: Now I must answer. I choose a band around three. Its half width is delta. And I promise, whoever stays inside my band, stays inside yours.
fir: I say, nought point one. The slope is two, so an error of nought point one in x is only nought point two in y. It fits.
sec: But she is not satisfied. She says, nought point nought two. I say, nought point nought one. She says, a millionth. I say, half a millionth.
win: And here is the trick. I do not play a million rounds. I give a recipe. Delta is always half of epsilon. So I win every round, before it is played.
def: That is the whole definition. For every epsilon, there is a delta. No ghosts, no moving, no infinitely small things. Only an answer to every challenge.
hol: Notice this. The point three itself never plays. There may even be a hole. A limit asks only about the neighbours.
cur: With a curve it is the same. On a steep piece, my band must be narrower. That is all.
los: Can the defender lose? Oh yes. Take a step, that jumps from one up to two. I claim that the limit is one. She draws a band of a half. And however narrow I go, some neighbour is up there.
wil: Or sine of one over x. Near zero it swings up and down, faster and faster, without end. No band ever holds it. There is no limit.
use: Why so strict? Because feelings go wrong at infinity. With this one sentence, all of calculus stands on firm ground.
trap: The order matters. First the doubter speaks, then I answer. If I had to choose delta first, once and for all, I would nearly always lose.
you: Now you. The function is five x. The doubter says, nought point one. What is your delta?
yes: The slope is five. So a fifth of it. Nought point nought two.
end: As close as you like. Now you know exactly what that means.
""", [("fir:fits", "ding"), ("los:lose", "oops", .3), ("trap", "oops", .3), ("yes:fifth", "ding")], ["epsilon delta", "limits", "real analysis", "calculus"])

script("18.2-functions-of-many-variables", "Many variables", "One Function Can Be a Whole Landscape | Age 18 Math",
 "Two numbers go in, one comes out, and the graph is no longer a line but a country with hills, valleys and passes. A map with contour lines shows it all.",
 "look at a hiking map with contour lines and find a peak, a steep slope and a pass, before you check it on a photo.",
 ["Surfaces as graphs", "Contour lines", "Peaks, valleys and saddles"], """
ask: Until now, one number went in, and one came out. But the temperature in a room depends on where you stand. The price of a trip, on distance, and on fuel. The world has many inputs.
two: So we take two. x and y. They are a place on the floor. And the output, z, is a height above it.
sur: Do that for every place, and the heights join up. Not a curve any more. A surface. A landscape.
bow: The simplest one. x squared plus y squared. That is the distance from the middle, squared. A bowl, perfectly round.
cut: How do we understand a surface? We cut it. Hold y still, and walk only along x. What you see is an ordinary curve. An old friend.
con: Or we cut it flat, at one height, like the water of a lake. The shore line is a contour. All its points have the same z.
map: Draw many contours on the floor, and you have a map. Every hiker can read it.
ste: Where the lines lie close together, it is steep. Where they are far apart, it is nearly flat. And if you walk along a line, you go neither up nor down.
wea: You know such maps. Lines of equal pressure, in the weather report. Close together, a strong wind.
sad: Now a strange one. x squared minus y squared. Along x, a valley. Along y, a hill. Together, a saddle.
pas: In the mountains, that is a pass. The lowest point between two peaks, and the highest point between two valleys. Flat in the middle. And yet neither top nor bottom.
lim: A warning about limits. On a line, you can come only from the left, or from the right. On a surface, there are endless paths. And they must all agree.
exa: x y, over x squared plus y squared. Along the x axis, it is zero. Along the diagonal, always a half. So at the middle, there is no limit.
mor: And three inputs? Then the graph would need a fourth direction. We cannot draw it. But we can colour. Hot is red, cold is blue. A field.
use: A computer that learns has millions of inputs. Its error is a landscape with millions of directions. And learning means, to walk downhill.
trap: The contour is not the path of a ball that rolls down. A ball crosses the lines, at a right angle.
you: Now you. For the bowl, x squared plus y squared, what shape is the contour at height nine?
yes: x squared plus y squared is nine. A circle, with the radius three.
end: Next time, we find the steepest way up.
""", [("sur:surface", "tick"), ("sad:saddle", "tick"), ("trap", "oops", .3), ("yes:circle", "ding")], ["multivariable functions", "contour lines", "saddle point", "surfaces"])

script("18.3-partial-derivatives-and-the-gradient", "The gradient", "The Arrow That Always Points Uphill | Age 18 Math",
 "Stand on a slope in the fog. Feel the ground to the east and to the north. Two numbers are enough to know the steepest way up.",
 "on a sloping path, let water run or roll a ball and compare its direction with the direction that feels steepest.",
 ["Partial derivatives", "The gradient vector", "Gradient descent"], """
ask: You stand on a mountain, in thick fog. You see nothing but your own feet. How do you find the steepest way up?
eas: Feel with your foot. One step to the east. How much does it rise? That is a slope. The other direction, north, we simply keep still.
par: We call it a partial derivative. We write it with a curly d. Curly d f, by curly d x. And all the other letters are treated like plain numbers.
exa: Try it. f is x squared times y. By x, y is just a number. So two x y. By y, x squared is the number. So x squared. Done.
nor: Then one step to the north. Another slope. Two numbers, at each place.
gra: Now put them together into an arrow. The slope to the east, the slope to the north. That is the gradient. And its sign is a triangle that stands on its tip.
why: And this arrow has a wonderful property. It points the steepest way up. Let us see why.
any: Zoom in, until the ground looks like a flat, tilted board. A small step has a piece to the east, and a piece to the north. Each one adds its slope times its length.
dot: That is a dot product! The gradient, with your step. And a dot product is largest, when both arrows point the same way.
per: If your step is at a right angle to it, the product is zero. No up, no down. You walk along the contour. So the gradient always crosses the lines at a right angle.
len: And its length is the slope in that best direction. A long arrow, steep. A short arrow, gentle.
zer: And where it is zero? There it is flat in every direction. A top, a bottom, or a saddle.
bow: For our bowl, x squared plus y squared, it is two x, two y. All arrows point straight out from the middle.
dow: Turn it round, and you have the way down. Take a small step against the gradient. Look again. Another step. And you roll into the valley.
lea: That is how machines learn. The error is a landscape. Millions of slopes, one small step. And again. Gradient descent.
fie: And in physics? A force is the gradient of the potential energy, with a minus. Nature, too, pushes downhill.
trap: The gradient lies on the map, not on the slope. It is an arrow on the floor, with two parts. It says where to go, not how high you are.
you: Now you. f is x squared plus three y. What is the gradient at the point two, five?
yes: Two x is four. And by y, just three. So four, three.
end: Two slopes, one arrow. And you find your way, even in the fog.
""", [("gra:gradient", "tick"), ("dot:largest", "ding"), ("trap", "oops", .3), ("yes:four#2", "ding")], ["partial derivatives", "gradient", "gradient descent", "multivariable calculus"])

script("18.4-double-integrals", "Double integrals", "How Much Space Is Under That Roof? | Age 18 Math",
 "Fill the hall under a curved roof with thin columns, add them all up, and let them get thinner. That is a double integral, and it even solves the bell curve.",
 "guess the volume of a heap of sand or rice by cutting it into slices in your mind, then pour it into a measuring jug.",
 ["Volume as a sum of columns", "Integrating twice", "Polar coordinates and the bell curve"], """
ask: A hall with a curved roof. How much air is in it? With a flat roof, it would be easy. Floor times height. But this one is a different height everywhere.
col: You know the trick. Cut it into small pieces. This time, into columns. Each one stands on a small square of the floor.
sum: Its volume is its height, times d x, times d y. Add them all. And make them thinner and thinner. In the end, the sum becomes the volume. A double integral. Two signs.
how: But how do you work it out? You add up in order. First, all the columns in one row. That gives a slice, like a slice of bread. Then you add all the slices.
exa: Try it. The floor is a square, from nought to one, and nought to one. The roof is x plus y.
one: First along x, while y stays still. The integral of x is a half. And y stays y. So the slice has an area of a half plus y.
two: Now along y. A half, plus a half. The volume is one.
ord: And if you begin with y? The same. A loaf stays a loaf, whether you slice it this way or that way.
edg: What if the floor is not a square? A triangle, perhaps. Then the edges of the inner integral move with the outer one. Draw the floor first. Always.
mas: It is not only for volumes. If the height stands for density, the sum is the mass of a plate. If it stands for a chance, it is a probability.
pol: Now a round floor. Squares do not fit well. So we use distance and angle. r and theta.
are: But careful. A small piece far out is wider than one near the middle. Its width is r times d theta. So its area is r, d r, d theta. That r is important.
bel: And now, one of the finest tricks in all of mathematics. The bell curve, e to the minus x squared. Nobody can write down its integral. How large is its area?
spi: Take it twice. Once along x, once along y, and multiply. That makes a round hill. e to the minus r squared.
rin: And a round hill is easy, in rings. Two pi r, times the height. The extra r is just what we need. The volume is pi.
roo: The area, squared, is pi. So the area is the root of pi. There is the circle, that hides in the bell curve.
trap: Never forget the r. Without it, you count the crowded pieces in the middle far too often.
you: Now you. A floor of two by three metres. The roof is flat, four metres high. What does the double integral give?
yes: Two times three times four. Twenty-four cubic metres.
end: Piece by piece, row by row. That is how you fill any space.
""", [("two:one", "ding"), ("roo:root", "ding"), ("trap", "oops", .3), ("yes:twenty-four", "ding")], ["double integral", "volume", "polar coordinates", "gaussian integral"])

script("18.5-vectors-as-a-space", "Vector spaces", "A Song Is a Vector Too | Age 18 Math",
 "Arrows, shopping lists, polynomials and sounds have something in common: you can add them and stretch them. That is all a vector needs.",
 "mix two colours of paint in different amounts and see which colours you can reach, and which you never will.",
 ["What makes something a vector", "Span, independence and basis", "Dimension"], """
ask: What is a vector? An arrow, you say. A list of numbers, says a programmer. A physicist says, something with a size and a direction. Who is right?
all: A mathematician looks at what you can do with it. Two things. You can add two of them. And you can stretch one by a number. That is all.
arr: Arrows can. Tip to tail. And twice as long.
lis: Lists can. Two apples and three eggs, plus one apple and four eggs. Three apples, seven eggs.
fun: And curves can! Add two curves, height by height. You get a new curve. Stretch it, a taller one. So functions are vectors, too.
sou: A sound is such a curve. Two notes together, that is a sum. Louder, that is a stretch. A song is a vector.
rul: A few rules must hold. The order does not matter. There is a zero. Each one has an opposite. Whatever obeys them all, lives in a vector space.
win: And why so abstract? Because you win every time. Prove something once, from the rules alone, and it is true for arrows, lists, sounds, and quantum states.
spa: Take two arrows. With stretching and adding, how far can you get? If they point in different directions, everywhere on the page. We say, they span the plane.
dep: But if both lie on one line, you stay on that line. The second one brings nothing new. It is dependent.
bas: A set that reaches everything, with nothing too many, is a basis. East and north are one. But two slanted ones work just as well.
coo: The same arrow gets other numbers in another basis. The arrow does not change. Only its description.
dim: And here is a small miracle. Every basis of one space has the same size. That number is the dimension. The page has two. The room has three.
pol: Polynomials up to x squared. The building blocks are one, x, and x squared. So three dimensions.
inf: And all functions? There, no finite number is enough. A space with infinitely many dimensions. That is where Fourier and quantum physics live.
sub: A plane through the middle of the room is itself a space. If you add two arrows in it, you stay in it. That is a subspace.
trap: A plane that misses the origin is not one. It has no zero. Add two arrows to it, and you fall out.
you: Now you. Can the arrows one, two, and two, four, reach every point of the plane?
yes: No. The second is just twice the first. You only get one line.
end: Do not ask what it is. Ask what it does. That is modern mathematics.
""", [("fun:vectors", "tick"), ("dim:dimension", "ding"), ("trap", "oops", .3), ("yes:twice", "ding")], ["vector space", "basis", "dimension", "linear algebra"])

script("18.6-linear-maps", "Linear maps", "A Matrix Is a Movement | Age 18 Math",
 "Turn, stretch, shear or flatten the whole plane. To know where every point lands, you only have to watch two arrows.",
 "draw a grid on a piece of stretchy cloth or a balloon and pull it: the lines stay straight only for some ways of pulling.",
 ["What linear means", "Reading a matrix by its columns", "Determinant, kernel and inverse"], """
ask: A matrix looks like a box full of numbers. But it is really a movement. Of the whole plane, at once.
gri: Here is a grid. Now something pulls at it. It turns, it stretches, it leans. But the lines stay straight, the gaps stay even, and the middle stays where it is. Such a movement is called linear.
rul: In symbols, it is two rules. The map of a sum is the sum of the maps. And the map of a stretched arrow is the stretched map.
two: And from this follows something great. You need not follow every point. Only two arrows. The one to the east, and the one to the north.
why: Because every point is made of these two. Three east and two north. After the movement, it is three times the new east, and two times the new north.
col: So write down where the two land. The first one in the first column. The second in the second. There is your matrix. That is all it is.
rot: A quarter turn. East goes to north. So nought, one. North goes to west. So minus one, nought.
she: A shear, like a pack of cards that you push. East stays. North leans over, to one, one.
det: How much bigger do areas get? The little square turns into a slanted one. Its area is the determinant. a d minus b c.
exa: With the columns three, nought, and one, two, it is six. Every area becomes six times as large. Every one.
neg: And if it is negative? Then the plane has been turned over, like a page.
zer: And if it is zero? Then everything has been squashed flat, onto a line. And from the line, nobody finds the way back. There is no inverse.
ker: Some arrows then land at zero. They form the kernel. What is left is the image. And here is a law. The dimension of the kernel, plus the dimension of the image, is the dimension that you began with. Nothing gets lost in the books.
com: Two movements, one after the other? That is what multiplying matrices means. First turn, then shear. Read it from right to left.
ord: And now you see why the order matters. Turn, then shear. Shear, then turn. Two different pictures.
der: The best part. It works in every vector space. The derivative of a sum is the sum of the derivatives. So the derivative is a linear map!
use: Every picture in a video game goes through matrices like these. Millions of points, sixty times a second.
trap: A shift is not linear. The middle moves away. Two x plus one is a straight line, but it is not a linear map.
you: Now you. East lands on two, nought, and north lands on nought, five. How much do areas grow?
yes: Two times five. Ten times.
end: Watch two arrows, and you know the whole plane.
""", [("col:matrix", "ding"), ("zer:squashed", "oops", .3), ("trap", "oops", .3), ("yes:ten", "ding")], ["linear map", "matrix", "determinant", "kernel and image"])

script("18.7-eigenvectors", "Eigenvectors", "The Arrows That Refuse to Turn | Age 18 Math",
 "When a matrix moves the plane, almost every arrow turns. A few only get longer. They are the key to bridges, search engines and quantum physics.",
 "spin a book in the air around each of its three axes (a rubber band keeps it shut): two spins are calm, one always tumbles.",
 ["Eigenvectors and eigenvalues", "Finding them", "Diagonal form and powers"], """
ask: A matrix moves the whole plane. Nearly every arrow is turned out of its direction. Nearly every one.
loo: Look closely. Let an arrow go once round the circle, and watch where it lands. Here, turned. Here, turned. But here! Here it only gets longer. It stays on its own line.
nam: Such an arrow is an eigenvector. Eigen is a German word. It means, its own. And the number by which it stretches is its eigenvalue, lambda.
equ: In symbols, A times v is lambda times v. The whole matrix acts, for this one arrow, like a simple number.
fin: How do you find them? Bring all of it to one side. A minus lambda, times v, is zero. An arrow gets squashed to nothing. So the determinant must be zero.
exa: Try the matrix two, one, one, two. Two minus lambda, squared, minus one, is zero. So two minus lambda is plus or minus one.
val: Lambda is three, or one. Two numbers.
vec: Now the arrows. For three, it is one, one. The diagonal. For one, it is one, minus one. The other diagonal.
see: Look at the picture. Along one diagonal, everything is stretched three times. Along the other, nothing changes. Now you understand this matrix.
dia: So choose these two as your basis. Then the matrix is just three and one on the diagonal, and nothing else. All the mixing is gone.
pow: What is A to the power of a hundred? By hand, a nightmare. In this basis, just three to the hundred, and one.
fib: The Fibonacci numbers are such a power. And the eigenvalue is, one point six one eight. The golden ratio!
goo: And a search engine? Imagine somebody who clicks from page to page, on and on. In the end, the crowd settles down. That is an eigenvector, with the value one. Its largest entries are the best pages.
sha: Every bridge has directions in which it likes to swing. Eigenvectors. And the eigenvalues give the frequencies. An engineer must know them.
sym: If the matrix is symmetric, like ours, its eigenvectors always stand at right angles. This little fact carries half of physics.
non: And a rotation? It turns every arrow. No real one is left. But the equation still has solutions. Complex ones. That is how the numbers tell you, here something turns.
trap: The zero vector does not count. It never turns, that is true. But it tells you nothing.
you: Now you. A matrix has five and two on the diagonal, and zeros elsewhere. What are its eigenvalues?
yes: Five, and two. East and north stay on their lines.
end: Look for what does not turn. Then everything gets simple.
""", [("loo:longer", "ding"), ("val:three", "ding"), ("trap", "oops", .3), ("yes:five", "ding")], ["eigenvectors", "eigenvalues", "diagonalisation", "linear algebra"])

script("18.8-newton-with-calculus", "Newton with calculus", "One Equation Predicts Every Motion | Age 18 Physics",
 "F = ma looks harmless. Written as a differential equation, it turns the present into the future. A falling ball, a spring and a comet all obey it.",
 "throw a ball slowly across a room, film it, and mark its place in each tenth frame. Do the steps down grow evenly?",
 ["Force as a differential equation", "Initial conditions", "Three motions from one law"], """
ask: F is m a. You learned it when you were younger. But only now can you see how much is in it.
rea: Write it like this. m, times the second derivative of x, is the force. And the force may depend on the place, the speed, and the time. It is not a formula any more. It is a question.
que: The question is, which motion fits? The answer is not a number. It is a whole function. x of t.
sta: To answer, you need two more facts. Where is it now, and how fast? Two integrals, two constants.
fut: Then the future is fixed. Laplace dreamed of a mind that knows all places, and all speeds. For such a mind, nothing would be uncertain.
fal: First motion. The force is constant, minus m g. Integrate once. v is v nought minus g t. Once more. And there is the parabola. You need not learn that formula. It simply falls out.
spr: Second motion. A spring. The force is minus k x. Which function, taken twice, gives itself back, with a minus? Sine and cosine. So it swings. With omega, the root of k over m.
dra: Third motion. A force against the speed. Minus b v. Which function gives itself back, once? The exponential. So the speed dies away.
one: The same law, three times. Only the force was different. The force decides, the law does the rest.
vec: In space, it is an equation for vectors. Three equations at once. x, y, and z. For a ball, they do not even know of each other.
ene: And energy? Multiply the law by v, and integrate over time. On the left, the change of a half m v squared. On the right, the work. So the energy law is not a new law. It is hidden inside this one.
mom: And momentum? Newton really wrote, force is d p by d t. No force, no change. That is the conservation of momentum.
num: And if you cannot solve it? Most can not be solved. Then a computer takes small steps. Force, speed, place. And again.
con: Three stars pull at each other. No simple formula exists. But the steps still work.
lim: Where does it end? Near the speed of light. And inside an atom. There, other laws take over. But for bridges, planes and planets, it is enough.
trap: Do not put the force m a into your drawing. m a is not one more force. It is what all the forces together do.
you: Now you. The force on a body is zero. What does the equation say about its speed?
yes: The derivative of v is zero. So v is constant. Newton's first law!
end: Give me the force, and the present. And I give you the future.
""", [("spr:cosine", "ding"), ("ene:hidden", "tick"), ("trap", "oops", .3), ("yes:constant", "ding")], ["newton second law", "differential equations", "classical mechanics", "initial conditions"])

script("18.9-second-order-differential-equations", "Second-order equations", "A Spring, a Brake and a Push | Age 18 Math",
 "Car suspension, a swing and a radio obey one and the same equation. One guess, e to the power of something, solves them all.",
 "push a child's swing gently at just the right rhythm, then at a wrong one, and compare how high it gets.",
 ["The characteristic equation", "Three kinds of damping", "Driven motion and resonance"], """
ask: A car goes over a bump. It bounces. Once, twice, and then it is calm. Behind this is one of the most useful equations there is.
bui: Let us build it. The spring pulls back. Minus k x. The damper brakes. Minus b v. Together, they are m a.
equ: All on one side. m x two dash, plus b x dash, plus k x, is zero. We take numbers. One, two, and five.
gue: Now a brave guess. x is e to the r t. Why? Because each derivative only brings down another r. The function stays.
cha: Put it in. r squared, plus two r, plus five, all times e to the r t, is zero. The exponential is never zero. So the bracket must be.
qua: And there it is. A calculus problem has turned into a quadratic equation. You could solve that at fifteen.
com: r is minus one, plus or minus two i. Complex! What does that mean?
eul: Remember Euler. e to the two i t is a rotation. So it swings, with cosine and sine of two t. And the minus one? e to the minus t. The swing gets smaller.
und: The real part brakes. The imaginary part swings. That is under-damped.
ove: Now a strong damper. The roots are real, and negative. No swing at all. It only creeps back, slowly. Like a door with too strong a closer.
cri: And exactly between them, one double root. Back as fast as possible, without swinging over. Critical damping. That is what a good car wants.
sum: One more thing. If you have two solutions, their sum is one too. All solutions form a vector space. Its dimension is two. So two starting values.
pus: Now somebody pushes, in a steady rhythm. On the right side, there is a cosine. After a while, the system follows. The old swing dies out. What stays has the rhythm of the push.
res: How far does it swing? That depends on the rhythm. Near its own frequency, it gets huge. Resonance.
pha: And with less damping, the peak is higher, and sharper.
rad: Your radio does this. A coil, a capacitor, a resistor. The same equation, with other letters. Turn the knob, and only one station is in resonance.
trap: Two roots, two parts, two constants. If you write down only one, you cannot fit both the place and the speed.
you: Now you. x two dash plus nine x is zero. What does it do?
yes: r squared is minus nine. r is plus or minus three i. It swings, with omega three, for ever.
end: One guess, one quadratic, and you understand all that swings.
""", [("qua:quadratic", "ding"), ("cri:critical", "tick"), ("trap", "oops", .3), ("yes:swings", "ding")], ["second order differential equations", "damped oscillator", "resonance", "characteristic equation"])

script("18.10-coupled-oscillators", "Coupled oscillators", "Two Pendulums Pass One Swing Between Them | Age 18 Physics",
 "Start only the left pendulum. A minute later it stands still and the right one swings. Where did the motion go, and why does it come back?",
 "hang two equal keys on a string that is stretched between two chairs, start only one, and wait.",
 ["Exchange of energy", "Normal modes", "From two to very many"], """
ask: Two equal pendulums, with a weak spring between them. We start only the left one. And now, wait.
pas: The left gets tired. The right one wakes up. After a while, the left stands still, and the right has the whole swing. And then it comes all the way back.
con: It looks like magic. But the energy only walks through the spring, from one to the other. How can we describe that?
equ: Two equations, and each one contains both letters. The place of one pulls at the other. They are tangled.
try: So let us try something else. Start both together, side by side. The spring stays loose. They swing in step, for ever. No exchange.
opp: Or start them against each other. Now the spring helps each time. They swing a little faster. But again, for ever. No exchange.
mod: These two are the normal modes. The motions that keep their shape. Each one has a single frequency.
eig: Does that remind you of something? A matrix, and the directions that do not turn. Yes. The modes are its eigenvectors. The eigenvalues are the frequencies, squared.
new: So take new letters. The sum, and the difference. Suddenly, the equations have nothing to do with each other. Two simple swings.
mix: And our start, with only the left one? That is half of the first mode, plus half of the second. On the left, they add up. On the right, they cancel.
bea: But one is a little faster. After a while, they are in opposite step. Now they cancel on the left, and add up on the right. That is the whole secret. It is a beat.
wea: The weaker the spring, the closer the two frequencies. And the longer the walk takes.
thr: Three pendulums, three modes. A hundred, a hundred modes. And every motion, however wild, is a mixture of them.
mol: A molecule is balls and springs. Carbon dioxide has its own modes. One of them swallows infrared light. You know what follows from that.
bri: A building has modes too. In an earthquake, the engineers want to know them all.
str: And with infinitely many little balls on a string? Then the modes are the notes of a guitar. We come to that soon.
trap: The energy does not swing within one mode. It stays there. It only seems to walk, because you look at the pendulums, and not at the modes.
you: Now you. Both pendulums start with the same push, in the same direction. Will the energy walk?
yes: No. That is a pure mode. They stay in step.
end: Find the modes, and the tangle comes apart.
""", [("pas:wakes", "tick"), ("mod:modes", "ding"), ("trap", "oops", .3), ("yes:pure", "ding")], ["coupled oscillators", "normal modes", "beats", "coupled pendulums"])

script("18.11-rotational-dynamics", "Rotational dynamics", "Why the Skater Speeds Up | Age 18 Physics",
 "She pulls in her arms and spins faster, although nobody pushes her. Turning has its own mass, its own force and its own conservation law.",
 "roll a full can and an empty can (or a ball and a ring) down the same slope and guess which one wins.",
 ["Torque and moment of inertia", "The rolling race", "Conservation of angular momentum"], """
ask: A skater spins with her arms wide. She pulls them in, and becomes a blur. Nobody has pushed her. Where does the speed come from?
dic: Let us make a dictionary. For moving along, you have place, speed, and acceleration. For turning, there is the angle, omega, and alpha.
tor: Force becomes torque. Force, times the arm. That is why a door handle is far away from the hinge.
ine: And mass? Here it is more interesting. A mass far out is harder to turn than one near the middle. Each piece counts with m r squared.
sum: Add up all of them, and you have the moment of inertia, I. Not only how much mass. But where it sits.
law: Then Newton's law says, torque is I times alpha. The same sentence, in another language.
val: A ring has all of its mass outside. I is m r squared. A disc, half as much. A ball, two fifths. You get that with an integral.
rac: Now a race. A ring and a ball roll down a slope. Same mass, same size. Who wins?
ener: At the start, both have m g h. At the bottom, it is shared. One part for moving along, one part for turning. The ring spends half on turning. The ball, only two sevenths.
win: So the ball is faster. And look, the mass and the radius cancel. Every solid ball beats every ring. Always.
ang: Now back to the skater. The turning partner of momentum is the angular momentum. L is I times omega. And without a torque from outside, it stays.
ska: She pulls in her arms. I gets smaller. So omega must get larger. Half the inertia, double the speed.
wor: And her energy? It grows! A half I omega squared doubles. The work comes from her muscles. Pulling the arms in is hard, against the spin.
sta: The same thing on a huge scale. An old star collapses, from the size of the sun to twenty kilometres. Now it turns many times each second. A pulsar.
cat: And the cat, that always lands on its feet? It has no angular momentum at all. But it bends in the middle, and turns the front and the back, one after the other. Quite legal.
pro: A last word on direction. L is a vector. It points along the axis. Curl the fingers of your right hand with the spin. Your thumb shows it.
trap: The moment of inertia belongs to an axis. A stick is easy to turn round its middle, and four times as hard round its end.
you: Now you. A chair turns at one turn per second. You pull the weights in, and I falls to a third. How fast now?
yes: Three times as fast. Three turns per second.
end: It is not what you have, but where you hold it.
""", [("win:ball", "ding"), ("ska:double", "tick"), ("trap", "oops", .3), ("yes:three#2", "ding")], ["moment of inertia", "torque", "angular momentum", "rolling motion"])

script("18.12-gyroscopes", "Gyroscopes", "The Wheel That Will Not Fall | Age 18 Physics",
 "Hang a spinning wheel by one end of its axle. It should drop. Instead it walks calmly in a circle. One little arrow explains it.",
 "hold a bicycle wheel by its axle, let an adult spin it, and try to tilt it. Keep fingers and hair away from the spokes.",
 ["Torque changes the direction of L", "Precession", "Compasses, bikes and the Earth's axis"], """
ask: Here is a wheel on an axle. One end of the axle rests on a stand. The other end is free. Let go, and it falls. Of course.
spi: Now spin the wheel fast. And let go again. It does not fall! It floats, and walks slowly round in a circle. Is gravity switched off?
no: No. Gravity pulls as before. But the wheel has angular momentum. A long arrow, L, along the axle.
tor: Gravity makes a torque. The arm, times the weight. And torque is a vector too. The right-hand rule says, it points to the side. Level, and at a right angle to the axle.
cha: Torque is d L by d t. In a short time, a small arrow is added to L. And it is added sideways!
tip: So L does not get longer. It does not tip down. It turns to the side. And the axle follows. There it is.
aga: The next moment, the same again. The torque has turned with it. So the tip of the arrow walks round a circle. This is precession.
lik: You know this already. A satellite is pulled down, and does not fall in. The force only turns its speed. Here, the torque only turns the spin.
sti: And without the spin? Then L is zero at the start. The sideways arrow has nothing to turn. So it builds up its own rotation. And that is falling.
spe: How fast does it walk? The torque, divided by L. So the faster the spin, the slower the walk. When the wheel slows down, it wobbles more and more. Every spinning top shows you this.
sta: And with no torque at all, L does not change. The axis points for ever to the same star. That is a compass that needs no magnet. Planes and submarines use it.
hub: Space telescopes turn with wheels, too. Speed up a wheel inside, and the telescope turns slowly the other way.
pho: And in your phone there is a tiny one. It does not spin, it swings. But it feels each turn, in the same way.
ear: The largest gyroscope is under your feet. The sun and the moon pull at the thick belly of the Earth. A torque. So the axis walks. Once round takes twenty-six thousand years.
pol: Today, it points at the pole star. When the pyramids were built, it was another one.
bik: And your bicycle? The wheels help a little. But most of it is done by your steering. People have built bikes without this effect. They still stayed up.
trap: The wheel does not fight against gravity. It obeys, exactly. Only, the answer to a pull is a turn to the side.
you: Now you. The wheel spins twice as fast. What happens to the walk round the stand?
yes: L is twice as long. So it walks half as fast.
end: Do not ask where it is pulled. Ask where the arrow goes.
""", [("spi:floats", "tick"), ("tip:side", "ding"), ("trap", "oops", .3), ("yes:half", "ding")], ["gyroscope", "precession", "angular momentum", "torque"])

script("18.13-central-forces-and-kepler", "Central forces", "Why Planets Sweep Equal Areas | Age 18 Physics",
 "Kepler stared at numbers for years and found three laws. With calculus we get them on one page, and one of them holds for every force that points to a centre.",
 "draw an ellipse with two pins, a loop of string and a pencil, then move the pins apart and see how it changes.",
 ["Angular momentum and equal areas", "The effective potential", "Ellipses, parabolas and hyperbolas"], """
ask: Kepler had a mountain of numbers about Mars. After years of work, he found three laws. He did not know why they are true. Now you can find out.
cen: Begin with one fact only. The force points to the sun. Always. That is what we call a central force.
tor: Then its torque about the sun is zero. The force has no arm. So the angular momentum is conserved.
pla: L is a vector. If it stays the same, its direction does too. So the planet can never leave its plane. That is why an orbit is flat.
are: And its size? r times the sideways speed, times m. Now look at the thin triangle that the planet sweeps in a short time. A half r, times the sideways step. That is L over two m. Constant!
kep: Equal areas in equal times. Kepler's second law. And we have not used how strong the force is. It is true for every central force.
nea: So near the sun, the planet must hurry. Far away, it takes its time.
ene: Now energy. The speed has two parts. Inwards, and sideways. The sideways part we know from L. It gives L squared, over two m r squared.
eff: So put it with the potential. One term pushes out, one pulls in. Together, they make a valley. The effective potential. And our problem in the plane has become a ball in a valley.
cir: If the ball lies still at the bottom, r does not change. A circle.
ell: With more energy, it rolls to and fro. r gets smaller, and larger. Nearest point, farthest point. An ellipse.
esc: And with an energy above zero, it rolls in once, turns round, and never comes back. A hyperbola. A visitor from another star.
clo: But why does the ellipse close? The time for in and out is exactly one turn. That happens only for one over r squared. And for a spring. No other force does it.
mer: Mercury's ellipse does not quite close. It turns, by a tiny bit in each century. For fifty years, nobody knew why. Then came Einstein. Wait for lesson twenty-six.
thi: Kepler's third law. T squared over a cubed is the same for all. For a circle, you can do it in two lines. It holds for ellipses as well.
wei: With that, we weigh stars. Watch a planet, measure T and a. And you know the mass of the sun it circles.
dar: And in our galaxy, the stars far out move much too fast for this law. Something is there, that nobody sees.
trap: The sun is not in the middle of the ellipse. It sits in one focus. The other one is empty.
you: Now you. A comet is four times nearer to the sun than before. How much faster is it, sideways?
yes: r times v is constant. So four times as fast.
end: One thing is conserved, and three laws fall out.
""", [("are:constant", "ding"), ("eff:valley", "tick"), ("trap", "oops", .3), ("yes:four", "ding")], ["kepler's laws", "central force", "effective potential", "orbits"])

script("18.14-least-action", "Least action", "How Does the Ball Know Its Path? | Age 18 Physics",
 "Instead of pushing a ball from moment to moment, give every possible path a score. Nature's path stands out from all the others.",
 "race a friend along a beach or a lawn beside a path: which route is quickest, if you run faster on the path?",
 ["Every path gets a score", "Kinetic minus potential energy", "Fermat's light and Feynman's paths"], """
ask: A ball flies from here to there, in two seconds. Newton says, at each moment, the force pushes it a little. But there is a quite different way to tell this story.
all: Imagine all the ways it could go. Straight. High. In a zigzag. All of them start here, and all of them end there, after two seconds.
sco: Give each path a score. At each moment, take the kinetic energy, minus the potential energy. And add it up, over the whole time. The score is called the action, S.
cla: And now the claim. The real path is the one where the action does not change, if you bend it a little. Mostly, that is the smallest one.
hig: Let us feel that. High up, the potential energy is large. It is subtracted. So it pays to spend time up there.
fas: But to get up, and back, in two seconds, you must be fast. And that costs kinetic energy.
bal: So there is a balance. Not too low, not too high. And the best one is exactly the parabola. You can try it with numbers.
lig: Fermat knew something like it already. Light takes the path that needs the least time. From air into water, it bends. Like a lifeguard, who runs further on the sand, because there he is fast.
why: How do you find the best among endless paths? As with a function. At the lowest point, the slope is zero. A small step changes nothing, in the first order.
var: Here, the step is a small bend of the whole path. If the action is at its lowest, no small bend changes it. This idea is called the calculus of variations.
eul: And out of it comes an equation. In the simple case, it is, m a is minus the slope of the potential. Newton's law! We put in one sentence, and all of mechanics comes out.
two: So these are two languages for one world. From moment to moment, or the whole path at once.
kno: But how does the ball know in advance? Does it try out all the paths?
fey: Richard Feynman said, in a way, yes. In the quantum world, a particle takes every path. Each one carries a small arrow that turns with the action.
can: For the wild paths, neighbours point in all directions. They cancel. Only near the special path do the arrows agree. And that is the one we see.
use: Today, every theory in physics is written like this. One line, the action. Light, atoms, gravity. All of it.
trap: Least is not quite the right word. Sometimes it is not a minimum, but only a flat place. What counts is, that a small bend changes nothing.
you: Now you. A ball flies free, far away from all gravity. Which path does it take, and with what speed?
yes: Straight, and always equally fast. Each detour would cost more.
end: Nature does not search. But it looks as if it had chosen well.
""", [("bal:parabola", "ding"), ("eul:out", "tick"), ("trap", "oops", .3), ("yes:straight", "ding")], ["least action", "calculus of variations", "fermat", "feynman path integral"])

script("18.15-the-lagrangian", "The Lagrangian", "A Double Pendulum Without a Single Arrow | Age 18 Physics",
 "Rods, joints and slopes make force diagrams messy. Lagrange throws the arrows away and needs only two energies and one recipe.",
 "hang one ruler from another with a loose pin and swing it: even the best guess for its path soon fails.",
 ["Generalised coordinates", "The Euler-Lagrange equation", "Hidden conservation laws"], """
ask: A pendulum hangs from a pendulum. Try to draw all the forces. The rods pull, in directions that change all the time. A nightmare.
lag: Joseph Louis Lagrange was proud that his great book of mechanics had not a single picture in it. He did not need arrows.
lll: He needed only two things. The kinetic energy, T. The potential energy, V. And their difference. L is T minus V. You know it, from the action.
coo: First step. Choose the coordinates that fit. For a pendulum, not x and y. Just one angle. The rod is then built in. Its force never appears.
rec: Second step. The recipe. Take the slope of L by the speed. Differentiate it by time. That is equal to the slope of L by the place.
sim: Test it on a ball. L is a half m v squared, minus m g h. The slope by v is m v. By time, m a. The slope by h is minus m g. So m a is minus m g. It works.
pen: Now the pendulum, of length l. T is a half m, l squared, theta dash squared. V is minus m g l, cosine theta.
der: By the speed, then by time. m l squared, theta two dash. By the angle, minus m g l, sine theta.
res: Shorten it. Theta two dash is minus g over l, times sine theta. Done. No arrows, no force in the rod, no splitting into parts.
dou: And the double pendulum? Two angles. Two energies. The same recipe, twice. The equations get long, but you never have to think.
cha: Give them to a computer. And look at that. It is chaotic. But the recipe did not mind.
bea: The same with a bead on a turning hoop, with a robot arm, with a satellite. You only have to write down energies.
cyc: And now a gift. Suppose that one coordinate is missing in L. Then its slope is zero. So the other side does not change in time. Something is conserved!
exa: L of a free ball does not contain x. So m v stays. L of a planet does not contain the angle. So the angular momentum stays. You read it off, just like that.
nam: These letters are called generalised coordinates. Angles, distances, even charges in a circuit. The recipe is always the same.
fie: And it goes further. For fields as well. All of the particles that we know stand in one Lagrangian. It fits on a coffee cup.
trap: T minus V. Not plus! The sum is the energy. It is important as well. But it does not give you the equations.
you: Now you. L does not contain the height z. What is conserved?
yes: The momentum in the z direction.
end: Two energies, one recipe. Lagrange was right to be proud.
""", [("sim:works", "ding"), ("cyc:conserved", "tick"), ("trap", "oops", .3), ("yes:momentum", "ding")], ["lagrangian mechanics", "euler lagrange", "double pendulum", "generalised coordinates"])

script("18.16-fourier-series", "Fourier series", "Circles That Draw a Square | Age 18 Math",
 "Put a small spinning circle on a bigger one, and another on that. The pen at the end draws any repeating shape you like, even one with corners.",
 "blow across a bottle, pluck a string and sing the same note: the pitch is equal, the mixture of overtones is not.",
 ["Building waves from sines", "Finding the coefficients", "What happens at a jump"], """
ask: Can you build a square out of circles? That sounds like nonsense. But look.
one: One circle turns. We follow its height. That gives a sine wave. Smooth and round.
two: Now put a second one on its rim. It turns three times as fast, and is a third as large. The wave gets a dent.
mor: A third circle. Five times as fast, a fifth as large. Then seven, then nine. And the curve gets flatter at the top, and steeper at the sides.
squ: With a hundred of them, it is nearly a perfect square wave. Out of nothing but round things.
fou: In eighteen hundred and seven, Joseph Fourier claimed, that every repeating function is such a sum. The great mathematicians did not believe him. But he was right, apart from the small print.
how: But how do you know how much of each one you need? Here comes a beautiful idea. Think of functions as vectors.
bas: The sines are the basis. And how far does an arrow point to the east? You take the dot product, with east.
dot: The dot product of two functions? Multiply them at each place, and add it all up. That is an integral.
ort: And now a small wonder. Sine x times sine two x, over a full turn, gives zero. The hills and the valleys cancel. They stand at a right angle!
all: All of them do. So each sine can be measured on its own. The others do not disturb.
for: So b n is one over pi, times the integral of f times sine n x. For the square wave, you get four over pi n. And only for odd n.
ear: Your ear does that, too. A violin and a flute play the same note. The same ground tone. But another mixture above it.
mp3: And a music file leaves out the parts that you would not hear. That is why it is so small.
gib: One riddle is left. At the jump, the sum shoots over, by about nine percent. With more circles, the peak gets thinner. But never lower. That is called the Gibbs effect.
hea: Fourier only wanted to know how heat spreads in a metal rod. Now his idea is in every phone, and in every hospital.
trap: The function must repeat. A Fourier series only knows notes that fit into the period. For everything else, we need the next lesson.
you: Now you. In a square wave, the first circle has the radius one. How large is the one that turns nine times as fast?
yes: A ninth.
end: Everything that repeats, is made of circles.
""", [("squ:square", "ding"), ("ort:zero", "tick"), ("trap", "oops", .3), ("yes:ninth", "ding")], ["fourier series", "square wave", "orthogonality", "epicycles"])

script("18.17-the-fourier-transform", "The Fourier transform", "How to Unmix a Chord | Age 18 Math",
 "Three notes sound together and leave one wild line on the screen. Wind that line around a circle and the notes give themselves away.",
 "sing into a free spectrum app and watch the stripes. Whistle, then say aah: how many stripes has each?",
 ["Winding a signal around a circle", "Time and frequency", "Where it is used"], """
ask: Three notes sound at the same time. On the screen, you see only one line, wild and crooked. Which notes are in there?
mix: Mixing is easy. You just add. But unmixing? That is like getting the eggs back out of a cake.
win: Here is the trick. We wind the signal around a circle. Like a thread around a spool. Where it is high, the thread goes far out. Where it is low, it stays near the middle.
spe: How fast we wind, that is up to us. Turn the speed slowly up, and watch.
mos: With most speeds, the thread is spread evenly on all sides. Its centre of mass lies in the middle. Near zero.
hit: But now! We wind at just two turns per second. All of the hills fall on the same side. The centre jumps out. There is a two in the signal!
plo: So draw how far out the centre is, for each speed. You get zero, zero, a peak. Zero, a peak. Each peak is a note. The cake is unmixed.
for: As a formula. The integral of f of t, times e to the minus two pi i, nu t, d t. It looks terrible. But the e is just the winding. And the integral is the centre.
twi: So there are two pictures of the same thing. Over time, or over frequency. No information is lost. And with nearly the same formula, you go back.
fil: Now you can do things. A hiss is somewhere up here. Cut it off. Go back. And the recording is clean.
sho: One law is hidden here. A long, pure note has a sharp peak. A short click has a very wide one. You cannot have both short and sharp. Keep that in mind. It will come back in quantum physics.
pic: It works for pictures as well. Large shapes are low frequencies. Fine details are high ones. That is how photos are made small.
mri: In a hospital scanner, the machine does not see your knee. It hears radio signals. Only this formula turns them into a picture.
fft: For a computer, this would be slow. A thousand points, a million steps. But in nineteen sixty-five, a clever way became famous. Ten thousand steps are enough.
gau: Gauss had already found it, in eighteen hundred and five. He wrote it in Latin, in a notebook. And nobody noticed.
eve: Today, it runs in your phone, thousands of times each second. In each call, in each song.
trap: The peak is not at the time when the note sounds. The transform tells you which notes there are. But not when. For that, you must cut the song into short pieces.
you: Now you. A signal has peaks at a hundred hertz, and at three hundred. How many pure notes were mixed?
yes: Two. One with a hundred hertz, one with three hundred.
end: Wind it up, and it tells you what it is made of.
""", [("hit:jumps", "ding"), ("plo:unmixed", "tick"), ("trap", "oops", .3), ("yes:two", "ding")], ["fourier transform", "frequency spectrum", "signal processing", "fft"])

script("18.18-the-wave-equation", "The wave equation", "Why a String Cannot Keep a Secret | Age 18 Physics",
 "Each point of a string only looks at its neighbours. From this simple rule come guitars, tsunamis and the speed of light.",
 "stretch a long rope between two people and flick it. Pull harder and flick again. Which pulse is faster?",
 ["Curvature makes acceleration", "Travelling and standing waves", "Speed from tension and mass"], """
ask: You pluck a string. A bump runs along it, to the end, and back. But nothing really travels. Each point only goes up and down. So what makes the bump run?
bea: Think of the string as many small beads, with springs between them. Each bead feels only its two neighbours.
str: If the three lie in a straight line, the pulls cancel. Even on a slope. Nothing happens.
ben: But if the bead is lower than the average of its neighbours, it is pulled up. If it is higher, it is pulled down.
cur: The more the string bends there, the stronger the pull. And bending is the second derivative, by x.
acc: And the answer of the bead is an acceleration. The second derivative, by t. That is all we need.
equ: So, curly d two y by d t squared, is c squared, times curly d two y by d x squared. The wave equation. In words, bending makes acceleration.
who: Who solves it? Any shape at all, that moves with the speed c. f of x minus c t. Try the chain rule. Two derivatives by time bring down c squared. It fits.
lef: And one that runs to the left does, too. And the sum of both. They go through each other, and nothing happens to them. Because the equation is linear.
spe: And c? The root of the tension, divided by the mass per metre. A tight, light string is fast. A heavy, loose one is slow.
sta: Now hold the ends tight. What runs to the right, comes back from the left. The sum stands still, and only swings. A standing wave.
not: Only waves that fit can live there. One half wave, two, three. Those are the notes. Now you see the modes of our coupled pendulums again. Only, there are infinitely many.
dru: On a drum, the bending goes in two directions. The equation gets one more term. And the patterns are more beautiful.
sou: In air, it is the pressure. In the ground, earthquakes. In the deep sea, a tsunami. It runs as fast as a plane.
lig: And in eighteen sixty-five, Maxwell found the same equation in electricity and magnetism. He read off the c. And it was the speed of light. More about that soon.
hea: Compare it with heat. There, the bending makes a speed, not an acceleration. So heat only spreads out. It never swings back.
trap: The speed of the wave is not the speed of the bead. c depends only on the string. The bead is faster if you pluck harder.
you: Now you. You make the string four times as tight. What happens to the speed of the wave?
yes: The root of four is two. So twice as fast.
end: Each one only asks its neighbour. And the news runs through the whole world.
""", [("equ:acceleration", "ding"), ("lig:light", "tick"), ("trap", "oops", .3), ("yes:twice", "ding")], ["wave equation", "standing waves", "partial differential equations", "string vibration"])

script("18.19-divergence-and-curl", "Divergence and curl", "Is There a Spring in This River? | Age 18 Math",
 "Drop a ring of leaves and a tiny paddle wheel into a river. The ring shows springs and drains. The wheel shows hidden whirlpools.",
 "sprinkle a little pepper on a bowl of water and stir with a spoon. Where does it spread, where does it spin?",
 ["Vector fields", "Divergence as a source", "Curl as a small paddle wheel"], """
ask: A river. At each point, the water has a speed, and a direction. An arrow, everywhere. That is a vector field.
qus: You cannot see to the ground. But you want to know two things. Is there a spring somewhere? And is there a whirlpool?
rin: For the first question, throw in a ring of leaves. A small one. And watch what happens to it.
div: If it gets wider, more water flows out than in. There must be a spring inside. If it shrinks, a drain. How much, that is the divergence.
for: You work it out like this. Does the arrow to the east grow, when you go east? Plus, does the arrow to the north grow, when you go north? Two partial derivatives, added.
exa: Take the field x, y. All arrows point outwards, and grow. One plus one. The divergence is two, at each point. Springs everywhere.
wat: Real water cannot be squeezed. So what flows in, must flow out. Its divergence is zero.
whe: Now the second question. We take a tiny paddle wheel, and hold it in the river. Does it turn?
cur: If the water on the right side goes faster than on the left, the wheel turns. That is the curl.
wor: How does the north arrow change, when you go east? Minus, how does the east arrow change, when you go north? That difference is the curl.
rot: Take the field minus y, x. It goes round in a circle. One minus minus one. The curl is two. And the divergence is zero. It only turns.
sur: Now a surprise. A river, straight as a string, but faster in the middle. No whirl to be seen. And yet, near the bank, the wheel turns. One side is pushed more.
rev: And the other way round. Water circles a drain, faster and faster near the middle. Hold the wheel away from the middle, and it may not turn at all. It goes round, but it does not spin.
tri: In space, the curl is an arrow itself. It points along the axis of the wheel. And the triangle sign from the gradient comes back. With a dot, it is the divergence. With a cross, the curl.
law: Two laws come for free. The curl of a gradient is always zero. On a landscape, you cannot walk uphill all the way round. And the divergence of a curl is zero, as well.
use: Weather forecasts, planes, the heart. Whoever studies flow, needs these two numbers. And soon, we will use them for light.
trap: Both of them are local. They tell you about one point, and its closest neighbours. Not about the big picture.
you: Now you. The field is three x, nought. What is its divergence?
yes: Three, plus nought. Three. A spring at each point.
end: One ring, one wheel. And the river has no more secrets.
""", [("div:divergence", "tick"), ("cur:curl", "tick"), ("trap", "oops", .3), ("yes:three#2", "ding")], ["divergence", "curl", "vector calculus", "vector fields"])

script("18.20-flux-and-circulation-theorems", "The big theorems", "What Happens Inside Shows at the Edge | Age 18 Math",
 "Want to know how much rises inside a lake? Just stand at the shore and measure what leaves. Four famous theorems are really one idea.",
 "count the people who walk in and out of a room for ten minutes. Without looking inside, how has the number changed?",
 ["Gauss's divergence theorem", "Stokes's theorem", "One idea behind all of them"], """
ask: A room full of people. You want to know if the number changes. Do you have to go in and count? No. You just stand at the door.
old: You already know this idea. The integral of f dash, from a to b, is f of b, minus f of a. All the small changes inside. And it is enough to look at the two ends.
now: Today, we take it up into the plane, and into space. The inside, and its edge.
flu: First, flux. How much flows out through an edge? At each small piece, take only the part of the arrow that goes straight through. And add it all up.
cel: Now cut the area into small cells. In each one, the divergence says how much comes up. What happens if you add up all the cells?
can: Between two neighbours, there is a wall. What leaves the left cell, enters the right. Plus and minus. It cancels. At every inner wall.
gau: Only the outer edge is left. So, the sum of the divergence inside is the flux through the edge. This is the theorem of Gauss.
exa: A test. The field x, y, has the divergence two. In a circle of radius one, two times pi. At the edge, the arrow has the length one, and points straight out. One times two pi. The same!
cur: Now the same game with little wheels. In each cell, a curl. A small circulation.
sto: At each inner wall, two neighbours turn against each other. One goes up, the other goes down. They cancel. And again, only the edge is left.
tho: The sum of the curl inside is the circulation along the edge. This is the theorem of Stokes.
sou: In space, the edge of an area is a loop. And the area may bulge, like a soap film. As long as the loop is the same, the answer is the same.
ele: Why is that so useful? Take a charge. Put a sphere around it. The flux out of it tells you how much charge is inside. No matter how large the sphere.
fal: The area of a sphere grows with r squared. So the field must fall with one over r squared. There is the law of Coulomb. You get it for free.
gra: The same for gravity. That is why you may treat the Earth as if all of its mass sat at the centre.
one: Three theorems, one sentence. What changes inside, adds up to what you see at the edge.
trap: The edge must be closed. If your fence has a hole, or your loop is open, the theorem says nothing at all.
you: Now you. No springs and no drains inside. Five litres flow in on the left each second. How much flows out in total?
yes: Five litres. The flux through the whole edge is zero.
end: Watch the border, and you know the country.
""", [("gau:theorem", "ding"), ("tho:theorem", "ding"), ("trap", "oops", .3), ("yes:five", "ding")], ["divergence theorem", "stokes theorem", "flux", "vector calculus"])

script("18.21-maxwells-equations", "Maxwell's equations", "Four Pictures That Run the World | Age 18 Physics",
 "Every motor, every radio, every ray of light follows four short equations. Each one is really a picture you can draw.",
 "hold a compass near a wire that a battery lights a small bulb with. Switch it on and off and watch the needle.",
 ["Two laws about sources", "Two laws about circles", "Maxwell's missing piece"], """
ask: Lightning, magnets, motors, radio, light. For thousands of years, these were different things. Then four equations made them one.
two: There are two fields. E, the electric one. And B, the magnetic one. And you have two questions for each. Does it have springs? Does it have whirls?
fir: The first picture. A charge. Field lines come out of a plus, and end in a minus. So the springs of E are charges. The divergence of E is the charge density, over epsilon nought.
gau: That is all there is in Coulomb's law. And in each lightning flash, and each capacitor.
sec: The second picture. A magnet. Break it in two, and you get two magnets. There is never a north pole alone. All lines are closed. The divergence of B is zero.
mon: People have searched for a single pole for a long time. Nobody has found one yet.
thi: The third picture. A magnet moves into a coil. A current flows. So a changing B makes a whirl of E around it. The curl of E is minus d B by d t. That is Faraday.
pow: Every power station lives on this one line. And the minus says, that nature fights against the change.
fou: The fourth picture. A wire with a current. Around it, B goes round in circles. The curl of B is mu nought times the current. That is Ampere.
gap: But here Maxwell found a hole. Charge up a capacitor. In the wire, a current flows. In the gap, none. Does the magnetic field simply stop there? That cannot be.
fix: But in the gap, the electric field is growing. So Maxwell added a term. A changing E makes a whirl of B, too. Nobody had ever seen it.
sym: Now look at the last two together. A changing B makes E. A changing E makes B. Each one makes the other. Do you feel what is coming?
emp: Take away all charges, and all currents. Empty space. And still, something can live there. That is our next lesson.
for: And how do the fields act on things? F is q, times E plus v cross B. With this, the story is complete.
hea: Maxwell himself wrote twenty equations. Oliver Heaviside, who had left school at sixteen, made four out of them.
tel: Everything in your phone, except the inside of the atoms, is these four lines. The screen, the antenna, the speaker.
trap: The four are laws of nature, not of mathematics. Nobody can prove them. They are here because each experiment agrees with them.
you: Now you. Somebody shows you a drawing. Magnetic field lines all run out of one point. What is wrong?
yes: The divergence of B must be zero. A single pole like that has never been seen.
end: Two springs, two whirls. And the whole world lights up.
""", [("fir:charges", "tick"), ("fix:added", "ding"), ("trap", "oops", .3), ("yes:zero", "ding")], ["maxwell's equations", "electromagnetism", "displacement current", "faraday"])

script("18.22-light-from-maxwell", "Light from Maxwell", "The Day Light Was Explained | Age 18 Physics",
 "Two numbers from the laboratory, one for charges and one for magnets. Multiply, take the root, turn it over, and out comes the speed of light.",
 "look at a phone screen through polarising sunglasses, and slowly turn the glasses. Never look at the sun with them.",
 ["Fields that push each other", "Deriving the speed of light", "The whole spectrum"], """
ask: Take empty space. No charges, no wires, no magnets. Can there still be an electric field?
wig: Somewhere, a charge wiggles. The field near it changes. A changing E makes a B. That one changes as well, and makes an E, a little further on. And so it runs away, for ever.
pai: Two fields, that carry each other. Like somebody who climbs a rope, hand over hand.
mat: Let us do it with the equations. The curl of E is minus d B by d t. Take the curl of both sides once more.
sub: On the right, there is now the curl of B. And that, says the fourth law, is mu nought, epsilon nought, times d E by d t.
lef: On the left, a rule helps. In empty space, the curl of the curl is just minus the bending of E. The minus signs cancel.
wav: So. The bending of E, is mu nought, epsilon nought, times the second derivative by time. Do you know that? It is the wave equation!
spe: And in the wave equation, that number is one over c squared. So c is one, over the root of mu nought times epsilon nought.
num: Both had been measured, with coils and capacitors on a table. No light anywhere. Put them in.
res: Three hundred thousand kilometres per second. And astronomers had known this number for a long time. It was the speed of light!
max: Maxwell wrote, that we can hardly avoid the conclusion. Light itself is a wave of electricity and magnetism.
sha: How does it look? E swings up and down. B swings to the side. And both at a right angle to the way it runs. They grow and shrink together, in step.
pol: The direction of E is the polarisation. Some sunglasses let only one direction through. The glare from water swings the other way. So it is gone.
all: And the equation allows every wavelength. So there must be light that we do not see. Heinrich Hertz made some, twenty years later. Radio waves.
spc: Radio, microwaves, infrared, a thin strip for our eyes, ultraviolet, X-rays, gamma. All of it the same thing. Only the wavelength is different.
ene: The wave carries energy. Each square metre in the sun gets about a thousand watts. It even pushes, a very little bit. There are space sails that use this.
rid: And one riddle was left. Three hundred thousand kilometres per second. But compared with what? The equations do not say. A young man in Bern thought about that for years. That is our next lesson.
trap: Nothing is swinging like a string. There is no matter that moves. What swings is the field itself. That is why light can cross empty space.
you: Now you. In glass, light is slower, by a factor of one point five. How fast is it there?
yes: Three hundred thousand, over one point five. Two hundred thousand kilometres per second.
end: Two numbers from a table, and suddenly it was light.
""", [("wav:wave", "tick"), ("res:light", "ding"), ("trap", "oops", .3), ("yes:two", "ding")], ["speed of light", "electromagnetic waves", "maxwell", "polarisation"])
