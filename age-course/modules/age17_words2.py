"""Age 17: the words of lessons 27 to 51. Complex plane, matrices, heat, quanta, stars, chance and exams."""
from age17_words import script

script("17.27-polar-form-and-de-moivre", "Polar form and De Moivre", "Multiplying Is Turning and Stretching | Age 17 Math",
 "Give a complex number a length and an angle. Then multiplying is a turn and a stretch, and powers become a walk around a spiral.",
 "draw the five fifth roots of one: points on a circle, 72 degrees apart. Join them, and you have a perfect pentagon.",
 ["Modulus and argument", "Multiplying in polar form, De Moivre and Euler", "Roots of a complex number"], """
ask: One plus i, to the power of ten. Multiply out nine times? Let us look at it from another side.
pol: Each point in the plane has a distance from nought, and an angle. The distance is r, the modulus. The angle is theta, the argument.
con: One plus i has the length root two, and stands at forty-five degrees. Pi over four.
wri: Across is r cosine theta. Up is r sine theta. So z is r, times cosine theta plus i sine theta.
mul: Now multiply two of them, and watch. The lengths are multiplied. And the angles are added! Multiplying is turning and stretching.
pow: So a power is easy. z to the n. The length to the n, and n times the angle. This is the theorem of De Moivre.
ten: One plus i to the ten. Root two to the ten is thirty-two. Ten times forty-five degrees is four hundred and fifty. That is once around, and ninety. So thirty-two i. Done!
spi: Look at all its powers. One, two, three. They walk outwards on a spiral.
eul: Euler found the most beautiful form. e to the i theta is cosine theta plus i sine theta. An exponential that runs around in a circle.
pii: Go half way round. e to the i pi is minus one. Five famous numbers in one line, if you bring the one across.
roo: And backwards? Which numbers give eight, when cubed? Two, of course. But also two more. Two, turned by a hundred and twenty degrees, and by two hundred and forty.
rin: The n roots of a number always sit on a circle, equally spaced. Like the corners of a regular shape.
tri: It gives you formulas for free. Square cosine plus i sine. The real part is cosine two theta. The other part is sine two theta.
use: Turning a picture on your phone, the signals of a mobile network, the waves of quantum physics. All of them turn with e to the i theta.
trap: Check the quadrant. Minus one minus i has the same tangent as one plus i. But it points in the opposite direction.
you: Now you. A number has the length two, and an angle of thirty degrees. What are the length and the angle of its cube?
yes: Eight, at ninety degrees. So eight i.
end: Times is a turn. Now you can see it.
""", [("ten:done", "ding"), ("pii:minus", "tick"), ("trap", "oops", .3), ("yes:eight", "ding")], ["polar form", "de moivre's theorem", "euler's formula", "roots of unity"])

script("17.28-matrices-and-determinants", "Matrices and determinants", "How Much Does the Square Grow? | Age 17 Math",
 "A matrix is a machine that moves the whole plane. Its determinant is one number that tells you how much every area grows.",
 "cut a square out of rubber or an old balloon, draw a grid on it, and pull it slantwise. You are doing what a matrix does.",
 ["A matrix as a movement of the plane", "Multiplying matrices", "The determinant and the inverse"], """
ask: A computer game turns a whole world, with thousands of corners, sixty times per second. What does it use? A small box with numbers.
mat: This is a matrix. Two rows, two columns. It takes a point, and gives back another one.
how: How? Look at just two arrows. One to the right, and one up. The first column says where the right arrow goes. The second column, where the up arrow goes.
all: And everything else just follows. The whole grid goes along. The lines stay straight, and nought stays where it is.
exa: Two, nought, nought, three. It stretches twice across, and three times up. Nought, one, minus one, nought. A quarter turn.
she: One, nought, one, one. A shear. The square becomes a leaning box.
pro: One after the other? Multiply the matrices. Row times column, and add. But mind the order! First turn, then shear is something else than first shear, then turn.
rig: And the first one stands on the right. As with functions.
det: Now watch the small square. It has the area one. After the matrix, it is a slanted box. How large is it? a d minus b c. This one number is the determinant.
all2: And all areas grow by it. Each circle, each cat, each country on the map.
neg: Is it negative? Then the plane has been turned over, like a page.
zer: Is it nought? Then everything has been squashed onto a line. And nobody can undo that. Out of a line, you cannot get your cat back.
inv: But if it is not nought, there is a way back. The inverse. Swap a and d, change the signs of b and c, and divide by the determinant.
sol: It solves equations. Two x plus y is five. x plus y is three. In one line, matrix times x is b. So x is the inverse times b. Two, and one.
thr: In three dimensions, the determinant is the volume of the box. Three slices, each with a small determinant.
trap: A times B is usually not B times A. Put on your socks, and then your shoes. Try it the other way round!
you: Now you. The matrix three, one, two, four. What is its determinant?
yes: Twelve minus two. Ten. Each area becomes ten times as large.
end: Four numbers move a whole world.
""", [("det:determinant", "tick"), ("sol:one#2", "ding"), ("trap", "oops", .3), ("yes:ten", "ding")], ["matrices", "determinant", "inverse matrix", "linear transformations"])

script("17.29-lines-and-planes-in-3d", "Lines and planes in 3D", "Will the Two Planes Collide? | Age 17 Math",
 "A plane in space needs one arrow that stands on it. With this arrow and the dot product, you find every angle and every distance.",
 "hold a sheet of card and stand a pencil upright on it. Tilt the card any way you like: the pencil always tells you which way it faces.",
 ["The equation of a plane from its normal", "Where a line meets a plane, and at what angle", "The distance of a point from a plane"], """
ask: A laser shines on a slanted mirror. Where does it hit? And at which angle? To answer that, a computer needs a sentence that describes a plane.
nor: Try to describe a table top. It has endless directions. But only one arrow stands upright on it. The normal. It says everything about how the plane lies.
dot: Take a point on the plane. From there to any other point of the plane, the arrow lies flat. So it is at a right angle to the normal. Their dot product is nought.
equ: That gives the equation. r dot n equals a dot n. Or written out. Two x plus y plus two z equals nine.
rea: You can read the normal straight off. The numbers in front. Two, one, two.
lin: Now the laser. A line. From one, nought, nought, in the direction one, two, two. After the time t, it is at one plus t, two t, two t.
hit: Put it into the plane. Two times one plus t, plus two t, plus four t, is nine. Eight t is seven. t is seven eighths. There it hits!
par: And if t drops out? Then the line is parallel to the plane. It never hits, or it lies inside.
ang: The angle. Dot the direction with the normal. That gives the angle to the normal. Ninety degrees minus that is the angle to the plane.
pla: Two planes meet in a line. Like two pages of an open book. The angle between them is the angle between their normals.
dis: How far is a point from a plane? The shortest way goes along the normal. Put the point into the equation, and divide by the length of n.
ex2: The origin, for our plane. Nought minus nine. The length of the normal is three. So the distance is three.
cro: And how do you find a normal, if you have two directions in the plane? The cross product. It gives an arrow that stands on both.
use: Pilots, robots, and surgeons with a navigation system, need just that. Air traffic control calculates how close two lines come to each other.
trap: The dot product with the normal gives the angle to the normal, not to the plane. Do not forget to subtract from ninety.
you: Now you. What is a normal of the plane x minus three y plus five z equals two?
yes: One, minus three, five.
end: To describe a plane, look at what stands on it.
""", [("hit:hits", "ding"), ("ex2:three#2", "tick"), ("trap", "oops", .3), ("yes:five", "ding")], ["vector equation of a plane", "normal vector", "distance from a point to a plane", "angle between planes"])

script("17.30-proof-by-induction", "Proof by induction", "Dominoes That Prove Everything | Age 17 Math",
 "How do you prove something for endlessly many numbers? You knock over the first domino, and show that each one knocks over the next.",
 "set up a long row of dominoes. Now take one away in the middle. Which half of a proof is missing?",
 ["The base case and the step", "Proving a sum formula", "Proving divisibility, and what can go wrong"], """
ask: One. One plus three is four. Plus five is nine. Plus seven is sixteen. Always a square number! But always? You cannot test for ever.
dom: Think of dominoes. An endless row. Will all of them fall? You need to know only two things.
two: The first one falls. And if any one falls, it knocks over the next. Then all of them must fall. That is all.
bas: So a proof by induction has two parts. The base. Show it for n equals one. One is one squared. The first one is down.
ass: Then the step. Suppose it is true for some number k. The first k odd numbers make k squared.
nex: Now add the next odd number. Two k plus one. k squared plus two k plus one. But that is k plus one, all squared!
fal: So if it is true for k, it is also true for k plus one. The next domino falls. And so all of them do.
see: You can also see it. A square of dots. Put a new row on the right and on top, with a corner. Two k plus one dots. And you have the next larger square.
sum: The sum of one to n is n times n plus one, over two. Add n plus one, and take out the common factor. n plus one, times n plus two, over two. It fits.
div: It also works for division. Seven to the n, minus one, is always divisible by six. For one, it is six. Good.
di2: Suppose it is true for k. Then seven to the k plus one, minus one, is seven times the old one, plus six. Both parts are divisible by six. Done.
mor: With matrices, with slopes, with De Moivre. Whenever there is an n that runs through the whole numbers, think of dominoes.
his: And recursion, in a computer, is the same idea. A function calls itself with a smaller n. And at the bottom, there must be a floor.
trap: Never forget the first domino. Suppose n equals n plus one. Add one on both sides, and the step works perfectly! Only, the first one never falls. So it is all nonsense.
you: Now you. The sum of one, two, four, up to two to the n minus one, is two to the n minus one. What do you add in the step?
yes: The next power, two to the n. Twice that, minus one. It fits.
end: Two small steps, and you have reached infinity.
""", [("nex:squared#2", "tick"), ("fal:falls", "ding"), ("trap", "oops", .3), ("yes:fits", "ding")], ["proof by induction", "mathematical induction", "sum of odd numbers", "divisibility proof"])

script("17.31-maclaurin-series", "Maclaurin series", "How a Calculator Knows the Sine | Age 17 Math",
 "A calculator can only add and multiply. So how does it find a sine? With a polynomial that clings to the curve, one term at a time.",
 "work out 1 + 1 + 1/2 + 1/6 + 1/24 + 1/120 by hand. How close do you come to e = 2.71828?",
 ["Building a polynomial from derivatives at nought", "The series of e^x, sine and cosine", "Where a series works, and using it"], """
ask: Press sine on a calculator. In an instant, there is the answer. But inside, it can only add and multiply. So how does it know?
ide: It uses a polynomial, that looks just like the sine. How do we build one?
hei: Start at nought. First, the same height. For the cosine, that is one. A flat line. Good only at one point.
slo: Next, the same slope. Then the same bend. One minus a half x squared. Now it clings to the curve for a good piece.
mor: And go on. Each further derivative must fit, too. With each new term, the polynomial holds on a little longer.
for: The recipe. f of nought, plus f dash of nought times x, plus f two dash over two factorial, times x squared, and so on. This is the Maclaurin series.
fac: Why the factorials? If you differentiate x cubed three times, you get three times two times one. So you must divide by it, to come out right.
exx: The simplest of all. For e to the x, all derivatives at nought are one. So one, plus x, plus x squared over two, plus x cubed over six, and so on. For ever.
eee: Put in one. One plus one, plus a half, plus a sixth, plus a twenty-fourth. Two point seven one. Hello, e!
sin: The sine has only the odd powers. x, minus x cubed over six, plus x to the five over a hundred and twenty. Look, how it follows the waves.
sma: And now you see why sine x is almost x, for small angles. The next term is tiny. That is why the pendulum works.
eul: Put i x into the series of e to the x. The terms with i make the sine, those without make the cosine. That is where the formula of Euler comes from!
con: But not every series works everywhere. That of l n of one plus x only holds up to one. Beyond, the terms grow, and it explodes.
use: Physicists do this every day. Is a formula too hard? Take the first two terms. Einstein's energy, for slow things, becomes m c squared plus a half m v squared. There is Newton again.
trap: The angle must be in radians. With degrees, the series gives complete nonsense.
you: Now you. Use the first two terms for the cosine of nought point two.
yes: One minus nought point nought two. Nought point nine eight.
end: Adding and multiplying. That is enough to draw a wave.
""", [("eee:hello", "ding"), ("eul:euler", "tick"), ("trap", "oops", .3), ("yes:eight", "ding")], ["maclaurin series", "taylor series", "series for e", "small angle approximation"])

script("17.32-numerical-methods", "Numerical methods", "Newton's Tangents Race to the Root | Age 17 Math",
 "Most equations have no neat solution. So close in on it. Halve, repeat or slide down a tangent: three ways, and one of them is astonishingly fast.",
 "find the square root of 10 with Newton: start with 3, take the mean of your number and 10 divided by it, and repeat twice.",
 ["Sign change and halving", "Iteration and the cobweb", "Newton-Raphson and the trapezium rule"], """
ask: Cosine x equals x. It looks so harmless. But no trick in algebra can solve it. And most equations of real life are like this. So how do we get an answer?
sig: Look at cosine x minus x. At nought, it is plus. At one, it is minus. The curve has no gaps. So in between, it must pass through nought.
hal: Cut in the middle. Is it plus or minus there? Now you know which half. Cut again. And again. Each time, the net gets half as wide. After ten cuts, it is a thousand times smaller.
ite: The second way. Type any number into a calculator, and press cosine. Again and again. The number settles down. Nought point seven three nine.
cob: On the graph, you see why. Up to the curve, across to the diagonal, up to the curve. A cobweb, that is pulled in to the crossing.
whe: That works if the curve is flatter there than the diagonal. If it is steeper, the spider is thrown out.
new: And now the king. Newton. Start at a point near the root. Draw the tangent. Slide down it to the axis. That is your next, much better point.
for: As a formula. The new x is x minus f of x, over f dash of x. Height over slope.
roo: Try root two. x squared minus two. Start with one point five. Next, one point four one six seven. Next, one point four one four two one six. In two steps, five digits are right!
dou: Each step doubles the number of correct digits. Two, four, eight, sixteen.
fai: But where the tangent is flat, it shoots off to far away. So a good start matters. Always make a drawing first.
are: Areas also work without a formula. Cut it into strips, with a slanted top each. Trapeziums. More strips, less error. Twice as many, and the error is only a quarter.
use: This is how your phone finds its place, and how engineers test a wing before it is built.
trap: A change of sign only proves a root, if the curve has no jump. One over x changes its sign at nought. But there is no root there.
you: Now you. For x squared minus five, start at two. Where does Newton take you?
yes: Two, plus one over four. Two point two five. And root five is two point two three six.
end: You need not hit it. You only need to know how to get closer.
""", [("cob:cobweb", "tick"), ("roo:right", "ding"), ("trap", "oops", .3), ("yes:five", "ding")], ["newton raphson", "numerical methods", "cobweb iteration", "trapezium rule"])

script("17.33-ideal-gases", "Ideal gases", "Three Laws Meet in One | Age 17 Physics",
 "Squeeze a gas, heat it, add more of it. Three old laws become one short equation, and it works for the air in a tyre and the gas in a star.",
 "stretch a balloon over the neck of an empty bottle. Stand it in warm (not hot) water, then in cold water. Watch the balloon.",
 ["The three gas laws", "The equation pV = nRT", "Moles, and what makes a gas ideal"], """
ask: In the summer sun, a bicycle tyre gets hard. At the top of a mountain, a bag of crisps blows up like a balloon. What do the two have to do with each other?
boy: First, only squeeze. Push the piston in to half the volume. Twice the pressure. p times V stays the same. This is the law of Boyle.
cha: Second, only heat. Let the piston move freely. The gas grows, along a straight line.
abs: Follow the line backwards. All gases, whatever they are, point to the same place. Minus two hundred and seventy-three degrees. There, they would have no volume at all. That is absolute zero. Nought kelvin.
gay: Third, heat it in a closed can. Now the pressure rises. That is the tyre in the sun. And the reason why you never throw a spray can into a fire.
one: Three laws, and one equation. p V equals n R T. Pressure times volume is the amount, times a constant, times the temperature.
mol: The amount is counted in moles. One mole is six times ten to the twenty-three particles. For any gas, the same number. And R is eight point three one.
exa: How much space does one mole need, in your room? Eight point three one, times two hundred and ninety-three, over a hundred thousand. Nought point nought two four cubic metres. Twenty-four litres.
all: And it does not matter at all, if it is hydrogen or heavy carbon dioxide. Is that not strange?
bol: Count the single particles, and it reads p V equals N k T. k is the constant of Boltzmann. R, shared out among a mole.
sta: If nothing gets in or out, p V over T stays the same. Before, and after.
cri: So the bag of crisps. Up there, the air presses only with seven tenths. So the gas in the bag wants more room.
dai: A diver must know it, too. At ten metres deep, the pressure is twice as high. If you hold your breath on the way up, your lungs would swell to double. So divers always breathe out.
ide: Ideal means that the particles have no size, and do not attract each other. For air, that is almost true. But near the point where it becomes liquid, it is not.
trap: Always kelvin! From twenty to forty degrees is not twice as hot. It is from two hundred and ninety-three to three hundred and thirteen. Seven per cent more.
you: Now you. A gas is at three hundred kelvin. You heat it to six hundred, in a closed can. What does the pressure do?
yes: Twice the temperature, twice the pressure.
end: Four letters, and you know what the air will do.
""", [("one:equation", "ding"), ("exa:litres", "tick"), ("trap", "oops", .3), ("yes:twice#2", "ding")], ["ideal gas law", "pv = nrt", "boyle's law", "absolute zero", "mole"])

script("17.34-kinetic-theory", "Kinetic theory", "One Particle Explains Pressure | Age 17 Physics",
 "Follow a single molecule as it bounces in a box. From its tiny kicks comes the pressure of the air, and the true meaning of temperature.",
 "shake a closed box with a handful of dry rice, slowly and then hard. The drumming on your palm is a model of gas pressure.",
 ["Pressure from collisions", "Temperature as mean kinetic energy", "The spread of speeds"], """
ask: The air presses on you with ten tonnes for each square metre. But air is almost empty. What is pressing there?
one: Take one single particle in a box. It flies to the wall, bounces off, flies back, and comes again.
mom: At the wall, its momentum turns from plus m v to minus m v. A change of two m v. So the wall gets a small kick.
tim: How often? To the other side and back is two L. So the time between two kicks is two L over v.
for: Kick over time is force. Two m v, over two L over v. m v squared over L. Look, v is in there twice. A faster one hits harder, and more often.
man: Now take N of them. They fly in all directions. Only a third of it counts for each direction. So p V is a third, N m, times the mean of v squared.
tog: And now put this beside the gas law. p V is N k T. Both must be equal. So a half m v squared, on average, is three halves k T.
mea: Read this slowly. Temperature is the mean kinetic energy of the particles. Nothing else. Hot means fast.
zer: So now you know why there is a lowest temperature. Slower than at rest is not possible.
spe: How fast are they in your room? Oxygen, about four hundred and eighty metres per second. Faster than sound! Hydrogen, four times as fast.
sme: But then why does it take so long until the smell of the food reaches you? Because each one hits others, some thousand million times per second. It goes in zigzag. A drunken walk.
bro: In eighteen twenty-seven, Robert Brown saw tiny grains tremble in water. Einstein explained it. They are kicked by molecules. It was the proof that atoms exist.
dis: Not all are equally fast. There is a hill. Few slow ones, many in the middle, and a long tail of fast ones. Heat it, and the hill gets flatter and wider.
eva: The fastest leave a wet skin first. What stays is slower, so cooler. That is why sweating helps.
trap: In a hot gas, the single particle has no temperature. It is just fast. Temperature only exists for the crowd.
you: Now you. Helium and oxygen are in the same room. Which has the larger mean kinetic energy?
yes: The same temperature. So the same energy. But helium is lighter, so it is faster.
end: The quiet air around you is a storm of tiny balls.
""", [("tog:equal", "tick"), ("mea:temperature", "ding"), ("trap", "oops", .3), ("yes:same#2", "ding")], ["kinetic theory", "temperature and kinetic energy", "brownian motion", "maxwell distribution"])

script("17.35-first-law-of-thermodynamics", "First law of thermodynamics", "Heat In, Work Out | Age 17 Physics",
 "Why does a bicycle pump get hot, and a spray can cold? Because heat and work are two ways to pay into the same account.",
 "pump up a tyre quickly and touch the end of the pump. Then let air stream out of the valve onto your finger. Hot, and cold.",
 ["Internal energy, heat and work", "The first law", "Four special changes on the pV graph"], """
ask: Pump up a bicycle tyre, quickly. The pump gets hot. There was no fire. Where did the heat come from?
int: Each thing has an inner energy. All the movement and all the bonds of its particles together. We call it U.
two: There are two ways to give it more. You can heat it. Or you can do work on it. Push the piston in, and it hits the particles, like a bat hits a ball. They fly back faster.
law: So the change of U is the heat that goes in, minus the work that the gas does. Delta U is Q minus W. That is the first law. It is the conservation of energy, with heat included.
bal: Think of a bank account. Two ways to pay in, two ways to take out. But no money from nowhere.
wor: How large is the work of a gas? Force times distance is pressure times change of volume. On a graph of p and V, it is the area under the curve.
con: Now four special cases. First, the volume stays. No work. All the heat goes inside.
iso: Second, the pressure stays. The gas pushes the piston out. A part of the heat does work, the rest makes it hotter.
tem: Third, the temperature stays. Slowly, in a bath of water. U does not change. So all the heat becomes work.
adi: Fourth, very fast, or well wrapped up. No heat goes in or out. That is adiabatic. If the gas grows now, it must pay for the work itself. So it cools down.
spr: That is why the spray can gets cold. And why there are clouds! Air rises, grows, cools down, and its water becomes drops.
die: And the other way round. A diesel engine squeezes the air so fast that it gets hotter than five hundred degrees. The fuel lights by itself. No spark needed.
joi: James Joule spent his honeymoon near a waterfall, with a thermometer. He wanted to know if the water below was warmer. By a tiny bit, it should be.
cyc: And after a full round, the gas is as it was before. So the change of U is nought. The area inside the loop is the work that you have won.
trap: Heat is not something that sits in a body. A body has inner energy. Heat is only the name for energy on its way from hot to cold.
you: Now you. A gas gets five hundred joules of heat, and does two hundred joules of work. How much does its inner energy grow?
yes: Five hundred minus two hundred. Three hundred joules.
end: Pay it in as you like. The account always balances.
""", [("law:energy", "tick"), ("spr:clouds", "ding"), ("trap", "oops", .3), ("yes:three", "ding")], ["first law of thermodynamics", "internal energy", "adiabatic", "work done by a gas"])

script("17.36-heat-engines-and-the-second-law", "Heat engines, second law", "Why No Engine Uses All Its Heat | Age 17 Physics",
 "A car throws away most of its fuel as heat. Not because engineers are lazy, but because nature forbids anything better than a certain limit.",
 "feel the back of a running fridge (carefully, not behind the grille). It is warm. The fridge pumps heat from inside to outside.",
 ["How a heat engine works", "The second law and Carnot's limit", "Fridges and heat pumps"], """
ask: A car burns five litres. But only the energy of about two moves it. The rest heats the air. Can we not build a better engine?
eng: Each heat engine has the same plan. Something hot. Something cold. Heat runs from one to the other. And on the way, we branch off some work.
wat: Like a water wheel. The water must be able to flow away at the bottom. Without a cold side, nothing flows. So some heat must always be given away.
eff: The efficiency is the work, over the heat that goes in. One minus the cold heat over the hot heat.
sec: And here is the second law. Heat runs from hot to cold by itself, never backwards. And no engine can turn heat completely into work.
car: How good can it be, at best? In eighteen twenty-four, a young Frenchman found out. Sadi Carnot. One minus the cold temperature over the hot one. In kelvin.
num: A power station. Steam of eight hundred kelvin, a river with three hundred. One minus three eighths. At most sixty-two per cent. Real ones reach a little over forty.
imp: So the engineers do not fail. Even a perfect engine could not do better. It is a wall.
how: What helps? Hotter steam, a colder river. That is why turbine blades today are made of single crystals. They glow, and must not give way.
und: And what if you use the lost heat as well? To heat houses, for example. Then more than eighty per cent of the fuel is of use.
rev: Now run it backwards. Put in work, and move heat from cold to hot. That is a fridge. Inside it takes the heat away, at the back it gives it out.
pum: And a heat pump takes heat from the cold garden, and brings it into the house. For one part of electricity, you get three or four parts of heat.
fre: Is that not against the first law? No. The heat was already there. It is only carried.
per: Again and again, people offer engines that run for ever. The first law says, you cannot win. And the second says, you cannot even break even.
trap: An open fridge does not cool the kitchen. At the back, more heat comes out than is taken away in front. The room gets warmer.
you: Now you. An engine works between six hundred and three hundred kelvin. What is its best efficiency?
yes: One minus a half. Fifty per cent.
end: The cold side is not the waste. Without it, nothing would turn.
""", [("car:carnot", "tick"), ("num:sixty-two", "ding"), ("trap", "oops", .3), ("yes:fifty", "ding")], ["heat engine", "second law of thermodynamics", "carnot efficiency", "heat pump"])

script("17.37-entropy", "Entropy", "Why Eggs Never Unbreak | Age 17 Physics",
 "Run a film backwards, and you notice at once. But every single atom could do it. So why does time have a direction? You only need to count.",
 "put 10 coins heads up in a box, shake, count the heads, and repeat 20 times. How often do you see all heads again?",
 ["Counting arrangements", "Entropy and the arrow of time", "Entropy, heat and life"], """
ask: An egg falls, and breaks. You have never seen it jump back together. But no law of motion forbids it! Each atom could just fly backwards. So why does it never happen?
box: Put four particles in a box with two halves. How often are all of them on the left?
cou: Count. Each one can be left or right. Two times two times two times two. Sixteen ways. Only one of them is, all left. But six of them are two and two.
hun: With a hundred, all of them on the left would come once in a million million million million million tries. And in a room, there are not a hundred, but a thousand million million million million.
eve: So the air never collects in one corner. It is not forbidden. It is only so rare, that nobody will ever see it.
mix: Pour milk into tea. It mixes. Because there are vastly more ways to be mixed than to be apart. Nothing pushes it. It is just a walk, that gets lost.
ent: Boltzmann gave this number a name. Entropy. S is k times the logarithm of W, the number of ways. It is written on his gravestone.
sec: So the second law reads like this. In a closed world, the entropy never gets smaller. The shuffled pack does not sort itself.
arr: And that gives time its arrow. Yesterday, there was less of it. Tomorrow, there will be more.
hea: What has this to do with heat? When heat Q flows in, at a temperature T, the entropy grows by Q over T.
flo: So a hundred joules go from hot, four hundred kelvin, to cold, three hundred. The hot side loses a quarter. The cold side wins a third. Together, it is a plus. That is why heat flows this way, and not the other.
lif: But life builds order! A tree, a brain, a city. Is that against the law? No. For we are not closed. We take in fine sunlight, and give out heat. Around us, the disorder grows even more.
cle: It is the same with your room. You can tidy it up. But you sweat, and the food you burn turns to heat. In total, there is more disorder than before.
end2: And at the very end? Perhaps one day, everything is equally warm, and nothing happens any more. But for that, there is an endless amount of time.
trap: Entropy is not simply dirt or chaos. It counts, in how many ways the same thing can look the same from outside.
you: Now you. Two coins. In how many ways do you get one head and one tail?
yes: Two ways. Head tail, and tail head. So it is twice as likely as two heads.
end: Nature does not want disorder. It only plays dice. And there is so much more of it.
""", [("ent:entropy", "tick"), ("flo:plus", "ding"), ("trap", "oops", .3), ("yes:two", "ding")], ["entropy", "arrow of time", "boltzmann", "second law"])

script("17.38-photons-and-the-photoelectric-effect", "The photoelectric effect", "Dim Blue Beats Bright Red | Age 17 Physics",
 "Bright red light does nothing, dim blue light works at once. Einstein understood why: light arrives in packets. For this he won his Nobel Prize.",
 "hold a glow-in-the-dark sticker under a red lamp, then under a blue one. Only one of them charges it up.",
 ["What the experiment shows", "Photons and E = hf", "Work function and stopping voltage"], """
ask: Shine light on a clean piece of metal, and electrons can jump out. So far, so good. But then came three riddles.
rid: Red light does nothing. No matter how bright. Blue light works, even if it is very dim. And it works at once. No waiting.
wav: If light were only a wave, that would be crazy. A strong red wave should shake the electron loose sooner or later. Like the sea shakes a post.
ein: In nineteen hundred and five, Einstein had the answer. Light comes in packets. We call them photons. And each one has the energy h times f.
hhh: h is the constant of Planck. Six point six times ten to the minus thirty-four. Tiny. That is why you do not notice the grains in light.
one: One photon meets one electron. It gives all it has, or nothing. A red one has too little. And a thousand red ones do not help, because each one comes alone.
coi: Like a machine that only takes a big coin. A pocketful of small ones is no use.
wor: How big must the coin be? To get out, the electron must pay a fee. The work function, phi. Each metal has its own.
equ: What is left is movement. The kinetic energy is h f, minus phi. A line on a graph!
gra: Plot energy against frequency. A straight line, with the gradient h. The same gradient for each metal. And where it meets the axis, is the threshold.
bri: And what does brighter mean? More photons. So more electrons. But not faster ones.
sto: How do you measure their speed? Set a voltage against them, until even the fastest one turns round. The stopping voltage. e times V is its energy.
exa: Violet light has photons of three electron volts. Sodium takes two point three. Nought point seven are left over.
use: Solar cells, the camera in your phone, an automatic door. All of them count photons.
mil: Robert Millikan did not believe a word of it. He measured for ten years, to prove Einstein wrong. And in the end, he had proved him right.
trap: Do not say that light is a particle, and not a wave after all. In the slits, it is a wave. At the metal, a particle. It is something that our words do not quite fit.
you: Now you. A metal takes four electron volts. Photons with three come in, but a million times as many. What happens?
yes: Nothing. Each one alone is too weak.
end: Not how much. How big each piece is.
""", [("ein:photons", "ding"), ("gra:threshold", "tick"), ("trap", "oops", .3), ("yes:nothing", "ding")], ["photoelectric effect", "photons", "planck constant", "work function"])

script("17.39-energy-levels-and-spectra", "Energy levels and spectra", "Each Atom Has Its Own Bar Code | Age 17 Physics",
 "Electrons in an atom stand on a ladder. They can be on a rung, but never in between. Each step down has its own colour.",
 "look at a street lamp or an energy-saving lamp in the shine of a CD. Do you see single stripes instead of a full rainbow?",
 ["Energy levels in an atom", "Lines from jumps, and dark lines", "Fluorescence, lasers and ionisation"], """
ask: Send the light of glowing hydrogen through a grating. There is no rainbow. Only four thin lines. Red, turquoise, blue, violet. Why just these?
lad: An electron in an atom cannot have any energy it likes. There is a ladder. It stands on this rung or on that one. But never in between.
gro: The lowest rung is the ground state. For hydrogen, minus thirteen point six electron volts. Then minus three point four. Then minus one point five. They get closer and closer.
neg: Negative, because the electron is bound. At nought, it is free.
jum: If it jumps down, energy is left over. It leaves as one photon. h f is the difference between the two rungs.
exa: From three to two. Three point four minus one point five. One point nine electron volts. That is red light. There is the red line!
all: All jumps to the second rung give the colours we see. Those to the lowest one are ultraviolet.
abs: And the other way round. White light goes through a cool gas. Exactly the photons that fit are swallowed. In the rainbow, dark lines are missing.
sun: In eighteen fourteen, Fraunhofer counted over five hundred such lines in sunlight. They tell us what the sun is made of.
hit: How does an electron get up there? It swallows a fitting photon. Or another electron runs into it. That is how a neon tube works.
flu: In a fluorescent lamp, mercury gives off ultraviolet. The white powder on the glass takes it, and gives it back in small steps. As visible light.
las: And a laser? Bring many electrons up, and let one photon fly past. It makes them fall together. And all their photons march in step.
ion: Give it more than thirteen point six, and it is out. The atom is ionised. And above nought, there is no ladder. There, any energy is allowed.
why: But why is there a ladder at all? Because the electron is also a wave. And only waves that fit around the atom can stay. You will see it in the next lesson.
trap: An atom does not swallow a photon that is a bit too large, and keep the change. It must fit exactly. Only free electrons may take any amount.
you: Now you. Three rungs. How many different colours can such an atom give out?
yes: Three to two, two to one, and three to one. Three colours.
end: The stars write with bar codes. And we can read them.
""", [("exa:red#2", "ding"), ("las:step", "tick"), ("trap", "oops", .3), ("yes:colours", "ding")], ["energy levels", "emission spectrum", "hydrogen spectrum", "laser"])

script("17.40-matter-waves", "Matter waves", "Electrons Make Stripes | Age 17 Physics",
 "Shoot electrons one by one at two slits. Each makes one dot. But thousands of dots make stripes, as if each one had gone both ways.",
 "work out your own wavelength when you walk: 6.6 × 10⁻³⁴ divided by your mass and your speed. Compare it with an atom, 10⁻¹⁰ m.",
 ["De Broglie's wavelength", "The electron double slit", "Why we never see it for a ball"], """
ask: Light is a wave, and it also comes in grains. In nineteen twenty-four, a young prince in Paris asked, and what if it is also true the other way round?
deb: Louis de Broglie said, each particle has a wavelength. Lambda is h over m v. h, over the momentum.
tes: Three years later, it was seen. Electrons went through a crystal of nickel. And they made rings, just like waves.
fir: Now the most famous experiment. Two slits, and electrons. One at a time! Here comes the first one. A dot.
mor: A second, a third. They seem to land anywhere. Ten. A hundred.
str: But after thousands, there are stripes. Bright, dark, bright. Interference! But with whom? Each one was alone.
bot: So each one must somehow have gone through both slits. As a wave. And yet, it always arrives as one dot, in one place.
loo: Then somebody puts a detector at the slits, to see which way it goes. And the stripes vanish. If it is known, there are just two heaps.
pro: What is it that waves? Max Born said, the chance. Where the wave is large, the electron is likely to be found.
exa: How long is such a wave? An electron with a hundred volts. A tenth of a nanometre. As large as an atom.
bal: And a cricket ball? Ten to the minus thirty-four metres. No slit is so narrow. That is why nobody has ever seen a ball bend around a corner.
mic: Short waves see small things. Light cannot show anything smaller than about two hundred nanometres. An electron microscope shows single atoms.
ato: And now the ladder in the atom makes sense. The wave must close up around the nucleus. One, two, three waves. Two and a half do not fit.
hei: There is a price. If you know the place very well, you know little about the speed. That is Heisenberg. It is not because our tools are bad. It is how the world is.
big: People have even done it with molecules of two thousand atoms. They made stripes, too.
trap: The electron does not fly along a wavy line. It is not a small ball that wobbles. The wave tells you where it could be.
you: Now you. An electron becomes twice as fast. What happens to its wavelength?
yes: h over m v. Half as long.
end: The world is made of something that is both, and neither.
""", [("str:stripes", "ding"), ("ato:fit", "tick"), ("trap", "oops", .3), ("yes:half", "ding")], ["de broglie wavelength", "double slit electrons", "wave particle duality", "uncertainty principle"])

script("17.41-binding-energy", "Binding energy", "The Curve That Explains the Stars | Age 17 Physics",
 "Weigh a nucleus, and it is lighter than its parts. The missing mass became energy. One curve shows who can still give some, and why iron is the end.",
 "find the mass of the sun (2 × 10³⁰ kg) and that it loses 4 million tonnes each second. How many years would that take to use it all up?",
 ["Mass defect and E = mc²", "The binding energy curve", "Fission and fusion on the same curve"], """
ask: Weigh two protons and two neutrons, one by one. Then weigh a helium nucleus, which is made of just these four. It is lighter! Who has stolen something?
def: Nearly one per cent is missing. We call it the mass defect.
emc: Einstein knows where it went. E is m c squared. When the four came together, energy was given off. And energy has mass.
bin: It is the binding energy. So much you must put in, to pull them apart again. A debt, that holds them together.
con: One atomic mass unit is worth nine hundred and thirty-one million electron volts. For helium, twenty-eight million. Seven for each of the four.
com: Burn coal, and each atom gives you about four electron volts. In the nucleus, it is millions. That is why a gram of uranium does the work of three tonnes of coal.
cur: Now draw it for all nuclei. Across, how many particles. Up, the binding energy for each one.
cu2: It climbs steeply. Helium is a peak. Then slowly up to iron, the best bound of all. Eight point eight. And then gently down, to uranium.
hil: Turn it over, and it is a valley. Iron lies at the bottom. All the others would like to get there.
fis: From the right, by splitting. Uranium breaks into two middle ones. Each particle gains nearly one million electron volts. Two hundred in all. Fission.
fus: From the left, by joining. Hydrogen becomes helium. A much steeper way, so it gives even more, for each kilogram. Fusion.
sun: The sun does that. Each second, it becomes four million tonnes lighter. And it has enough for thousands of millions of years.
why: Why is this so? The strong force is mighty, but short. It only reaches the next neighbour. But all the protons push each other, over the whole nucleus. If it is too large, the pushing wins.
sta: In a heavy star, it goes on, up to iron. And there, it is over. No more energy. The star collapses, and explodes.
gol: Gold and uranium come from such catastrophes. The ring on a finger is older than the Earth.
trap: Large binding energy does not mean that there is a lot of energy inside. It means, a lot has already gone out. Iron is not a fuel. It is the ash.
you: Now you. Would you get energy out of splitting helium?
yes: No. You would have to climb down from the peak. It costs energy.
end: Everything rolls towards iron. And the light of the stars is the noise it makes.
""", [("cu2:iron", "tick"), ("fus:fusion", "ding"), ("trap", "oops", .3), ("yes:no", "ding")], ["binding energy", "mass defect", "fission and fusion", "e = mc squared"])

script("17.42-decay-equations", "Decay equations", "Chance for One, Certainty for a Billion | Age 17 Physics",
 "Nobody can say when one atom will decay. But for a billion of them, the curve is as exact as a clock, and it can date a mummy.",
 "throw 50 coins, take away all the heads, and throw the rest again. Plot what is left each time. You have made a decay curve.",
 ["The decay constant and activity", "N = N₀ e^(−λt) and the half-life", "Dating with carbon-14"], """
ask: Here is one radioactive atom. When will it decay? In a second? In a thousand years? Nobody knows. Not even the atom.
cha: It does not get old. It has no memory. In each second, it has the same small chance. We call this chance lambda, the decay constant.
man: But take many of them. If the chance is one in a hundred, then of a million, ten thousand go in each second. More or less exactly.
act: The activity is how many decay per second. A equals lambda N. Its unit is the becquerel. One decay per second.
equ: And each decay makes N smaller. So d N by d t is minus lambda N. You know the solution. N is N nought, times e to the minus lambda t.
hal: When is half of it gone? e to the minus lambda T is a half. So the half-life is l n two, over lambda. Nought point six nine three over lambda.
ran: The half-lives are very different. Polonium two hundred and twelve, less than a millionth of a second. Uranium two hundred and thirty-eight, as old as the Earth.
rul: So here is a rule. A short half-life means wild, but soon over. A long one means tame, but it stays for ages.
car: Now something beautiful. The air contains a little carbon fourteen. Each plant takes it in, each animal that eats it, and you. So all living things have the same share.
dea: When it dies, no new one comes in. The clock starts. Half of it is gone after five thousand seven hundred and thirty years.
exa: A piece of old cloth has only seventy per cent left. t is minus l n of nought point seven, over lambda. About two thousand nine hundred and fifty years. From the time of the pharaohs.
otz: This is how we know the age of the man from the ice, who was found in the Alps. Five thousand three hundred years.
roc: For rocks, one takes uranium and lead. The oldest crystals on Earth are four point four thousand million years old.
cou: But always subtract the background. Your counter also ticks without any source. From stones, from space, and from yourself.
bod: Yes, from you. About seven thousand atoms decay in your body each second. Mostly potassium. That is quite normal.
trap: After two half-lives, not everything is gone. There is a quarter left. Half, and then half of the half.
you: Now you. A source has eight hundred becquerels. Its half-life is three days. How much is left after nine days?
yes: Three half-lives. Four hundred, two hundred, one hundred.
end: One atom is chance. A billion are a clock.
""", [("exa:pharaohs", "ding"), ("hal:lambda#2", "tick"), ("trap", "oops", .3), ("yes:hundred#3", "ding")], ["radioactive decay", "half-life", "decay constant", "carbon dating"])

script("17.43-medical-physics", "Medical physics", "Four Ways to See Inside You | Age 17 Physics",
 "X-rays, CT, ultrasound and PET. Each one asks the body another question. Here is how each of them works, drawn from the inside.",
 "ask at home if somebody has an ultrasound picture of a baby. Find the bright lines: that is where the sound was sent back.",
 ["X-rays and how they are weakened", "CT and ultrasound", "PET, and which method fits when"], """
ask: How do you look into a person without opening them? For most of history, nobody could. Today, there are at least four ways. And all of them are physics.
xra: First, X-rays. Shoot electrons at a piece of metal. They stop suddenly, and give off light with a very short wave.
abs: It goes through skin and flesh. But bones have calcium, and hold it up. So on the picture, there is a shadow.
att: The deeper, the weaker. Each centimetre takes the same fraction. I is I nought, times e to the minus mu x. There is our curve again.
exa: If half gets through one centimetre, then through three, an eighth.
dos: X-rays can harm cells. So as few as possible. The dose is energy for each kilogram. One picture of a hand is less than a day of natural radiation.
ctt: But a shadow has no depth. So let the tube turn around you, and take a thousand shadows from all sides. A computer finds out which body fits all of them. C T. Slice by slice.
sou: Second, ultrasound. No radiation at all. A crystal sings, with millions of vibrations per second, and it listens for the echo.
ech: The echo comes from each border. Time there and back, times the speed of sound, over two. Fifteen hundred and forty metres per second. That gives the depth.
gel: Why the cold gel? Between air and skin, almost all of the sound is thrown back. The gel closes the gap.
dop: And if the blood moves, the echo changes its note. The Doppler effect. So one can see how the heart pumps.
pet: Third, P E T. You get a little sugar that sends out positrons. Each one meets an electron, and two gamma photons fly apart. Where two detectors ring at the same time, there it was.
wor: So P E T does not show how something looks. It shows where something works. A thinking brain. A hungry tumour.
mri: Fourth, M R I. A strong magnet lines up the hydrogen in your water. A radio pulse tips it over, and it answers. Soft parts become wonderfully clear.
whi: Which one is best? For a broken arm, X-rays. For a baby, ultrasound. For the brain, M R I. For a tumour somewhere, P E T.
trap: M R I and ultrasound do not use ionising radiation. X-rays, C T and P E T do. Do not mix them up.
you: Now you. An echo comes back after a hundred microseconds. The sound does fifteen hundred metres per second. How deep is the border?
yes: Fifteen centimetres there and back. So seven and a half.
end: Four questions to the body. And each time, it answers.
""", [("att:curve", "tick"), ("ech:depth", "ding"), ("trap", "oops", .3), ("yes:seven", "ding")], ["medical physics", "x-ray attenuation", "ultrasound", "ct scan", "pet scan", "mri"])

script("17.44-stars-as-black-bodies", "Stars as black bodies", "What the Colour of a Star Tells You | Age 17 Physics",
 "Nobody will ever visit Betelgeuse. But we know how hot it is, and how large. Its colour and its brightness are enough.",
 "on a clear winter evening, find Orion. Compare the reddish star at its shoulder, Betelgeuse, with the bluish one at its foot, Rigel.",
 ["The black-body curve and Wien's law", "Stefan's law, and the size of a star", "The Hertzsprung-Russell diagram"], """
ask: Look at Orion. One star at the shoulder is red. One at the foot is blue. Which one is hotter? And how could we ever measure it?
glo: Heat a piece of iron. First it glows dark red, then orange, then white. The colour tells the temperature.
bla: Everything that is warm gives off light. For a perfect black body, the curve depends only on its temperature. A hill, with a peak. And a star is almost one.
wie: The hotter it is, the further the peak moves to short waves. Lambda max times T is nought point nought nought two nine. The law of Wien.
sun: The sun has its peak at five hundred nanometres. So its surface has five thousand eight hundred kelvin. You have just measured the sun!
you2: And you yourself have about three hundred and ten. Your peak is at nine micrometres. Infrared. A thermal camera sees you shine in the dark.
ste: Second. The hotter, the brighter. And how! With the fourth power of T. Twice as hot, sixteen times as much, from each square metre.
lum: And a larger star has more square metres. So L is four pi r squared, times sigma T to the four. The law of Stefan.
dis: But we only see how bright it seems. That gets weaker with the distance squared. So first measure the distance. Then you know L.
siz: And now, everything is there. T from the colour, L from the brightness. So you can calculate r.
bet: Betelgeuse is red, so it is cool. Three thousand five hundred. And yet, it shines as bright as a hundred thousand suns. So it must be giant. In place of our sun, it would swallow Mars.
rig: Rigel is blue. Twelve thousand kelvin.
hrd: Now put all stars on one map. Across, the temperature. Up, the brightness. They do not lie anywhere. Most of them are on a band, the main sequence. There, they burn hydrogen, like our sun.
gia: At the top right, cool and bright, so large, are the giants. At the bottom left, hot and faint, so tiny, the white dwarfs. As large as the Earth, as heavy as the sun.
lif: And each star wanders over this map, during its life. The sun, too. In five thousand million years, it moves up to the right.
trap: On this map, the temperature runs backwards. Hot is on the left. And in the bathroom, blue means cold. In the sky, blue means hot.
you: Now you. A star is twice as hot as the sun, and just as large. How much brighter is it?
yes: Two to the four. Sixteen times.
end: A colour, and a brightness. That is enough to weigh up a sun.
""", [("sun:measured", "ding"), ("hrd:main", "tick"), ("trap", "oops", .3), ("yes:sixteen", "ding")], ["black body radiation", "wien's law", "stefan boltzmann", "hr diagram"])

script("17.45-hubble-and-the-expanding-universe", "The expanding universe", "The Age of Everything, From One Slope | Age 17 Physics",
 "The light of far galaxies is redder than it should be. Plot how much against how far, and the slope tells you the age of the universe.",
 "draw dots on a balloon and blow it up. Every dot sees all the others move away, and none of them is the centre.",
 ["Redshift", "Hubble's law and the age of the universe", "Evidence for the Big Bang"], """
ask: How old is everything? For a long time, people said, it was always there. Then somebody looked closely at the colour of the galaxies.
lin: You know the bar codes of the atoms. In the light of far galaxies, you find the same pattern. But all the lines are shifted. To the red.
red: The waves have become longer. z is the change of the wavelength, over the wavelength. For small speeds, it is v over c. So they are moving away from us.
hub: In nineteen twenty-nine, Edwin Hubble plotted it. Across, how far. Up, how fast. A straight line!
law: Twice as far, twice as fast. v is H times d. H is the constant of Hubble.
cen: So are we the centre, and all run away from us? No. Bake a cake with raisins. The dough rises. Each raisin sees all the others move away. And the furthest ones fastest.
spa: It is not that the galaxies fly through space. The space itself is growing. And the light in it is stretched.
bac: Now run the film backwards. Everything comes together. When? Distance over speed. And that is one over H.
num: H is about seventy kilometres per second, for each megaparsec. Turn it over. Fourteen thousand million years. The slope of a line tells the age of the universe!
bet: The exact value is thirteen point eight. For the speed was not always the same.
cmb: Is there a proof? In nineteen sixty-five, two men in America had a noise in their antenna. From all directions, day and night. They even chased away the pigeons.
cm2: It was the light of the beginning. Once glowing hot, now stretched, to two point seven kelvin. Microwaves. The whole sky is full of it.
hel: And there is a second proof. A quarter of all matter is helium. Just as much as a hot beginning must cook, in its first few minutes.
acc: In nineteen ninety-eight, a surprise. Far explosions of stars were fainter than expected. The universe is even speeding up! Something is pushing. We call it dark energy. And nobody knows what it is.
dar: And galaxies turn too fast for what we can see. So there must be more. Dark matter. All that we know is only five per cent.
trap: The Big Bang was not an explosion at one place in space. It was everywhere. Also here, where you are sitting.
you: Now you. A galaxy is a hundred megaparsecs away. H is seventy. How fast does it move away?
yes: Seventy times a hundred. Seven thousand kilometres per second.
end: The night sky has a birthday. And we have found it.
""", [("num:age", "ding"), ("cm2:beginning", "tick"), ("trap", "oops", .3), ("yes:seven", "ding")], ["hubble's law", "redshift", "big bang", "cosmic microwave background", "age of the universe"])

script("17.46-the-normal-distribution", "The normal distribution", "The Bell That Is Everywhere | Age 17 Math",
 "Heights, errors, apples and exam marks: many small chances add up to the same bell. Learn its three magic numbers.",
 "measure the length of 30 leaves from one tree and draw a bar chart. Do you see a bell growing?",
 ["Why the bell appears", "Mean, standard deviation and 68-95-99.7", "Standardising with z"], """
ask: The height of people. The weight of apples. The errors of a measurement. Why do they all make the same hill?
sum: Throw one dice. All numbers are equally likely. Flat. Add two dice. A roof. Add five, and there it is. A bell.
why: Many small chances, added up. To be very large, all of them must be large. That is rare. In the middle, there are many ways. That is the secret of the bell.
hei: Your height comes from hundreds of genes, from food, from sleep. Some push it up, some down. So together, a bell.
two: Two numbers describe it completely. Mu, the mean, says where it stands. Sigma, the standard deviation, says how wide it is.
inf: Sigma is also easy to see. There, the curve changes from a right bend to a left bend.
are: It is not the height that counts, but the area. All of it is one. The probability of a range is the area above it.
six: And now three magic numbers. Within one sigma, sixty-eight per cent. Within two, ninety-five. Within three, ninety-nine point seven. For each bell in the world.
exa: Say, the men of a town are a hundred and seventy-five centimetres tall, with a sigma of seven. Then ninety-five of a hundred are between a hundred and sixty-one, and a hundred and eighty-nine.
zed: What about other values? Count in sigmas. z is x minus mu, over sigma. That turns each bell into the same one. Mean nought, sigma one.
ex2: Who is taller than a hundred and eighty-two? z is seven over seven. One. So sixteen per cent. The half of what is outside.
bac: It also goes backwards. A door should be high enough for ninety-nine per cent. z is two point three three. So a hundred and seventy-five, plus sixteen. A hundred and ninety-one.
bin: And the binomial distribution with many tries becomes a bell, too. n p for the mean, the root of n p q for the sigma.
gau: The formula has e in it, and pi. e to the minus x squared. What has a circle to do with the height of people? Turn the bell around its axis, and there are the circles.
trap: Not everything is a bell. Incomes are not. There, a few are extremely large. With a bell, you would never expect a millionaire. So always look at the data first.
you: Now you. Bags of rice have a mean of a thousand grams, and a sigma of five. How many are lighter than nine hundred and ninety?
yes: Two sigma below. Five per cent are outside. Half of it. Two and a half per cent.
end: One dice is a mood. Many are a law.
""", [("sum:bell", "ding"), ("six:magic", "tick"), ("trap", "oops", .3), ("yes:two#2", "ding")], ["normal distribution", "standard deviation", "68 95 99.7 rule", "z score"])

script("17.47-testing-with-the-normal-distribution", "Testing with the bell", "How Far Is Too Far? | Age 17 Math",
 "A bakery promises 500 grams. You weigh nine loaves, and they are a bit light. Bad luck, or cheating? The bell curve decides.",
 "weigh five packs of the same food and compare the mean with the number on the pack. Is it further away than you would expect?",
 ["The distribution of a sample mean", "A hypothesis test for a mean", "Testing a correlation"], """
ask: The bakery promises five hundred grams. You weigh nine loaves. On average, four hundred and ninety-two. Are they cheating? Or is it just chance?
one: A single loaf varies. Say, with a sigma of twelve grams. So one loaf with four hundred and ninety-two means nothing.
mea: But the mean of nine? High and low cancel out. Means vary much less than single loaves.
roo: How much less? By the root of n. Sigma over root nine. Twelve over three. Four grams.
see: Look at both bells. The wide one for single loaves. And the narrow one for means of nine.
nul: Now the test. H nought. The mean is five hundred, the bakery is honest. H one. It is less.
zed: How far away are we? Minus eight grams, over four. z is minus two. Two sigmas below.
pro: How likely is that, if they are honest? Look at the tail on the left. Two point three per cent.
dec: Our level is five per cent. We are below. So we reject H nought. The loaves are really too light.
cri: You can also say it before. At five per cent, the border is at z equals minus one point six four. So four hundred and ninety-three point four grams. Anything below makes us doubt.
sam: What if you had weighed only four loaves? Sigma over two. Six grams. Then z is minus one point three. That is not enough. The same mean, but no proof!
lar: So more data sees finer differences. But four times the work only gives twice the sharpness.
cor: The same idea tests a correlation. Ten points with r equal to nought point five. Could that be chance? For ten points, the border is nought point five five. So yes, it could.
sig: Physicists are stricter. Five sigmas. One in three and a half million. Only then did CERN say, we have found the Higgs.
two: If you ask, is it different, and not, is it less, then share the five per cent. Two and a half on each side.
trap: Significant does not mean important. With a million loaves, you would find half a gram. True, but nobody would care.
you: Now you. Sigma is twenty, and you take a hundred measurements. How much does their mean vary?
yes: Twenty over root a hundred. Two.
end: Do not ask if there is a difference. Ask if chance could do it, too.
""", [("dec:reject", "ding"), ("roo:four", "tick"), ("trap", "oops", .3), ("yes:two", "ding")], ["hypothesis testing", "sample mean", "standard error", "five sigma"])

script("17.48-mechanics-with-calculus", "Mechanics with calculus", "When the Force Depends on Speed | Age 17 Math",
 "The famous formulas of motion only work if the acceleration stays the same. For a parachute, a bullet or a planet, you need something stronger.",
 "drop a paper cake case, then two inside each other, then four. How do their final speeds compare? You are testing the last formula.",
 ["Three ways to write acceleration", "Forces that depend on time, place or speed", "Terminal speed, by integration"], """
ask: v equals u plus a t. You have used it for two years. But a parachute brakes harder, the faster it falls. a changes all the time! So the formula is dead. What now?
bac: Go back to the beginning. Acceleration is the slope of the speed. a is d v by d t. That is always true.
thr: But there are three ways to write it. d v by d t. Or the second derivative of x. And one that is surprising. v times d v by d x.
why: Where does this one come from? From the chain rule. d v by d t is d v by d x, times d x by d t. And that last one is v.
whi: Which one do you take? Look at the force. Does it depend on the time? Take the first. On the place? Take the last. On the speed? Both work.
tim: First example. The force grows with time. a is six t. Integrate. v is three t squared. Once more. x is t cubed. After two seconds, eight metres.
pla: Second. A spring. a is minus omega squared x. So v d v is minus omega squared x d x. Integrate, and you get the energy. Without wanting to!
spe: Third. A boat turns its engine off. The water brakes it, with k times v. So d v by d t is minus k v. You know the answer. v dies away exponentially.
how: But how far does it get? Take the other form. v d v by d x is minus k v. The v cancels! So v falls evenly with the distance. It stops after v nought over k.
odd: Funny, is it not? It needs an endless time, and still does not get further than that.
par: Now the parachute. g minus k v. The slope starts at g, and gets smaller. When k v is as large as g, nothing changes any more. The terminal speed is g over k.
sol: Separate and integrate. v is g over k, times one minus e to the minus k t. The curve of the capacitor!
num: Without a parachute, a person falls with about two hundred kilometres per hour. With one, at twenty. The same weight, only another k.
var: Often, the drag goes with the square of the speed. Then the calculation is longer. But the idea is the same.
trap: Do not forget the sign. Choose at the start which way is plus. The drag always points against the speed, not always upwards.
you: Now you. a is four times x. The force depends on the place. Which form of the acceleration do you take?
yes: The one with x in it. v times d v by d x.
end: Formulas are for the easy cases. Calculus is for the world.
""", [("sol:capacitor", "ding"), ("pla:energy", "tick"), ("trap", "oops", .3), ("yes:times", "ding")], ["variable acceleration", "terminal velocity", "differential equations in mechanics"])

script("17.49-physics-of-the-climate", "Physics of the climate", "The Earth Wears a Blanket | Age 17 Physics",
 "Energy comes in as sunlight, and goes out as heat. From one simple balance you can work out the temperature of the Earth, and why it is changing.",
 "put a thermometer in two jars in the sun, one closed with a lid, one open. Read both after 20 minutes. A model, not a proof: think about how it differs from the real air.",
 ["The energy balance of the Earth", "The greenhouse effect, molecule by molecule", "Feedback, and what the measurements say"], """
ask: Why is it not freezing cold on Earth? Or boiling hot? The sun shines all the time. Yet the temperature stays almost the same. Something must balance.
inn: The sun sends one thousand three hundred and sixty watts to each square metre, out there in space. But the Earth is a ball. So on average, it is only a quarter. Three hundred and forty.
alb: Thirty per cent are thrown back, by clouds, ice and deserts. This is the albedo. Two hundred and forty stay here.
out: And they must go out again. For the Earth also shines. In infrared, with sigma T to the four. The warmer, the more. So it settles, where in is equal to out.
cal: Calculate it. T is two hundred and fifty-five kelvin. Minus eighteen degrees! Everything would be ice. But really, it is plus fifteen. What is missing?
bla: A blanket. The air lets sunlight in. But it does not let all the infrared out. Water vapour, carbon dioxide and methane swallow it, and send a part of it back down.
why: Why just these? A C O two molecule can bend and swing. Its rhythm fits infrared. Oxygen and nitrogen do not have the right swing. So they let it pass.
nat: This is the greenhouse effect. And it is good! Without it, we would not be here. Thirty-three degrees warmer.
mor: But a thicker blanket makes it warmer. Before the factories, there were two hundred and eighty parts of C O two in a million. Now, there are more than four hundred and twenty.
how: How do we know that it comes from us? From the fingerprint. Old coal has no carbon fourteen. And its share in the air is falling.
mea: And it has already got warmer. More than one degree, since about eighteen fifty. That sounds small. But at the end of the last ice age, the world was only about five or six degrees colder.
fee: Then there are feedbacks. White ice melts, dark sea appears. It swallows more sun. So it gets warmer, and more ice melts.
fe2: And warm air holds more water vapour. Seven per cent more, for each degree. That is also a blanket. And it brings heavier rain.
bra: There is also a brake. The warmer it gets, the more it shines out. T to the four. So there is a new balance. The question is only, where.
sea: The sea takes up nine tenths of the extra heat. Water expands when it gets warm. And melting glaciers flow into it. So it rises.
mod: Climate models are the laws of this course. Gases, radiation, water, currents. Calculated in millions of boxes. Even the simple ones, of fifty years ago, were quite right.
trap: Weather is not climate. A cold winter proves nothing. Climate is the mean of thirty years. And the hole in the ozone layer is another problem.
you: Now you. The Earth would lose half of its ice. Does its albedo go up or down? And what does the temperature do?
yes: Less white, less is thrown back. The albedo goes down, and it gets warmer.
end: Energy in, energy out. And in between, a thin blue blanket. Ours.
""", [("cal:missing", "tick"), ("nat:good", "ding"), ("trap", "oops", .3), ("yes:down", "ding")], ["climate physics", "greenhouse effect", "albedo", "energy balance", "feedback"])

script("17.50-choosing-a-method", "Choosing a method", "Six Problems. Which Tool Fits? | Age 17 Math",
 "In an exam, nobody tells you which chapter a problem comes from. The real skill is to look at it for ten seconds and see the tool.",
 "take ten old exam problems. Do not solve them. Only write down, for each, which method you would use and why. Then check.",
 ["Reading the signs in a problem", "Six examples and their tools", "What to do when you are stuck"], """
ask: You know a hundred tools now. In a chapter, the title tells you which one to use. In an exam, nobody does. So how do you see it?
loo: First rule. Do not calculate yet. Look at it for ten seconds. What is given? What is wanted? Which shape does it have?
on1: Problem one. Integrate x, times e to the x squared. Two things multiplied. By parts? Wait! The slope of the inside is standing beside it. Substitution. Done in one line.
on2: Problem two. Integrate x times e to the three x. It looks almost the same. But here, there is no inside with its slope. x gets simpler when you differentiate it. By parts.
on3: Problem three. Integrate one, over x squared minus four. The bottom can be factorised. Partial fractions.
sig: Do you see? They are all integrals. But small signs decide. So learn the signs, not only the tools.
on4: Problem four. What is the largest box from a sheet of card? The word, largest. So find a function, and set its slope to nought.
on5: Problem five. Prove that something is true for all n. All n! Dominoes. Induction. And if it says, prove that it is impossible, think of a contradiction.
on6: Problem six. Two sides and the angle between them. The cosine rule. Two angles and one side. The sine rule.
wor: Certain words are signposts. Rate means a derivative. Total, an integral. At least one, take one minus none. Closest means a right angle.
dra: Second rule. Draw it. A sketch shows how many solutions there are, and about how large they are.
bac: Third rule. If you are stuck, begin at the end. What would I need, just before the answer?
sim: Or make it smaller. n equals three instead of n. Numbers instead of letters. And then look for the pattern.
par: And leave nothing empty. Write down what you know. A drawing, a formula, a first step. That often gives marks. And even more often, the next idea.
che: At the end, thirty seconds. Is the sign right? The size? Put it in, and see if it fits.
trap: Do not take the tool that you like best. Take the one that fits. With a hammer in the hand, everything looks like a nail.
you: Now you. Integrate cosine x, times sine x to the four. Which tool?
yes: The slope of sine is standing beside it. Substitution. Sine to the five, over five.
end: Knowing is good. Knowing when is better.
""", [("on1:substitution", "tick"), ("on5:induction", "ding"), ("trap", "oops", .3), ("yes:substitution", "ding")], ["exam technique", "integration methods", "problem solving", "a level maths"])

script("17.51-reading-an-exam-problem", "Reading an exam problem", "Draw It Before You Calculate | Age 17 Physics",
 "One long exam question, half a page of text. We do not touch a formula until the picture is finished. Then it almost solves itself.",
 "take one long physics problem and only draw it: arrows, numbers, units, a question mark. Give the drawing to a friend. Can they tell you the problem?",
 ["Turning a text into a drawing", "Finding the principle before the formula", "Checking units, size and limits"], """
ask: Half a page of text. Ten numbers. A clock that ticks. Many begin at once to look for a formula. Let us do it in another way.
tex: Here is the problem. A block of two kilograms slides down a smooth ramp, from a height of one point two five metres. At the bottom, it hits a block of three kilograms, and sticks to it. Both run against a spring, with a k of two hundred. How far is it pressed in?
rea: Read it twice. The first time, for the story. The second time, with a pencil in your hand.
dra: Then draw. A ramp. A block, two kilograms. Its height. A second block. A spring. And at the end, a question mark.
cut: Now cut the story into scenes. One, it slides. Two, it hits. Three, it presses the spring. Three scenes, three pieces of physics.
pri: And for each one, ask, what stays the same? Not, which formula. In the first, there is no friction. So energy stays.
sc1: m g h becomes a half m v squared. The mass cancels. v is the root of two times ten, times one point two five. Five metres per second.
sc2: The second scene. They stick together. So energy does not stay! But momentum does. Two times five is ten. Five kilograms together. So two metres per second.
sc3: The third. Now energy again. A half times five times four. Ten joules. That is a half k x squared. x squared is nought point one. Nought point three two metres.
uni: Check the units. Joules over newtons per metre. Metres squared. The root, metres. Good.
siz: Check the size. Thirty-two centimetres, for a spring. That can be. Three kilometres would not.
lim: And try an extreme. If the second block were enormous, almost nothing would move. Does our formula say so? Yes.
let: One more tip. Calculate with letters as long as you can. Numbers only at the end. Then things cancel, and you see mistakes.
tim: And your time? As many minutes as there are marks. If you are stuck, go on to the next one. Come back later. Your head goes on working.
sho: Write so that somebody can follow you. The principle, the equation, the numbers, the unit. Then a slip only costs one mark.
trap: The classic mistake. Energy from start to end, straight through the crash. But there, energy goes into heat. That is why we cut it into scenes.
you: Now you. How much energy was lost in the crash? Before, there were twenty-five joules.
yes: After, ten. So fifteen joules have become heat.
end: First the picture, then the principle, then the numbers. Good luck!
""", [("sc3:metres", "ding"), ("cut:scenes", "tick"), ("trap", "oops", .3), ("yes:fifteen", "ding")], ["physics exam technique", "problem solving", "conservation of energy", "conservation of momentum"])
