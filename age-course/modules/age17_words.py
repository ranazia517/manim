"""Age 17: the words of lessons 1 to 26. Deeper calculus, circles, gravity, oscillations and fields."""
from kidkit import PLAN, script as base

T = ["age 17", "grade 12", "year 13"]


def plan_title(slug):
    return next(p["title"] for p in PLAN if p["lesson"] == slug.split("-")[0])


def script(slug, title, yt, about, home, learn, text, sounds=(), tags=()):
    """text holds one line per thought, "id: words". Pauses follow from the length."""
    lines = []
    for row in text.strip().split("\n"):
        i, w = row.strip().split(": ", 1)
        lines.append((i, w, 5 if i == "you" else 1 if i == "end" else round(2.2 + min(0.9, len(w) / 300), 1)))
    base(slug, plan_title(slug), yt, about, home, learn, lines, sounds, list(tags) + T, speed=0.94, slower=1.25)


if __name__ == "__main__":
    import age17_words2  # noqa: F401  lessons 27 to 51

script("17.1-chain-product-and-quotient-rules", "Chain, product and quotient", "Three Rules That Differentiate Everything | Age 17 Math",
 "Gears that turn gears, and a rectangle that grows on two sides. Three rules, and suddenly you can differentiate almost anything.",
 "turn a bicycle pedal once by hand and count how often the back wheel turns. You have measured the first factor of a chain rule.",
 ["The chain rule, with gears", "The product rule, with a growing rectangle", "The quotient rule"], """
ask: You can find the slope of x squared, and of x cubed. But what about x squared plus one, all to the power of ten? Multiply out? Please not.
gea: Look at three gears. The first turns once. The second turns twice as fast. The third turns three times as fast as the second. So the third is six times as fast as the first. Rates multiply.
cha: A function inside a function is just this. x turns u, and u turns y. d y by d x is d y by d u, times d u by d x. The chain rule.
exa: So here. The inside is x squared plus one. Its slope is two x. The outside is u to the ten. Its slope is ten u to the nine. Multiply. Twenty x, times the bracket to the nine.
say: Say it like this. Differentiate the outside, leave the inside alone. Then times the slope of the inside.
pro: Next. Two functions, multiplied. Think of a rectangle with the sides u and v. Its area is u times v. Now both sides grow a little.
str: On the right, a strip appears. v times the little piece of u. On top, another one. u times the little piece of v. And in the corner, a tiny square.
cor: The corner is tiny times tiny. When the step shrinks, it vanishes first. What is left are two strips. That is the product rule. v u dash, plus u v dash.
ex2: Try x squared times e to the x. Two x times e to the x, plus x squared times e to the x. Done.
quo: And for a fraction? v u dash, minus u v dash, all over v squared. The bottom comes first, and the order matters, because of the minus.
why: Why the minus? If the bottom grows, the fraction gets smaller.
use: Nature loves these chains. A balloon is heated, so its radius grows, so its area grows, so it loses more heat. Each link has its own rate.
trap: The slope of a product is not the product of the slopes. Test it with x times x. One times one is one. But the slope of x squared is two x.
you: Now you. Differentiate three x plus one, all squared.
yes: Two times the bracket, times three. Six, times three x plus one.
end: Three rules. And nothing is too complicated any more.
""", [("exa:nine#2", "ding"), ("cor:rule", "tick"), ("trap", "oops", .3), ("yes:six", "ding")], ["chain rule", "product rule", "quotient rule", "differentiation"])

script("17.2-differentiating-sine-e-and-ln", "Slopes of sine, e and ln", "The Slope of Sine Is a Surprise | Age 17 Math",
 "Slide a little ruler along the sine curve, and write down its slope. A new curve appears, and you know it already.",
 "draw one wave of a sine on squared paper. Hold a ruler along the curve at seven points, and plot each slope below. Which curve do you get?",
 ["Why sine becomes cosine", "The function that is its own slope", "The slope of ln x"], """
ask: A swing is highest here, and fastest there. If its place is a sine, what is its speed?
sli: Slide a ruler along the sine curve. At nought, it climbs. The slope is one. At the top, it is flat. Nought. Then it falls. Minus one. And at the bottom, flat again.
cos: Plot these slopes. One, nought, minus one, nought, one. That is the cosine! The slope of sine is cosine.
nex: And the slope of the cosine? It starts at the top, flat, and then falls. Minus sine.
cyc: Go on. Sine, cosine, minus sine, minus cosine, and sine again. After four steps, you are back.
rad: But this only works in radians. For a tiny angle, the arc and the height are almost the same. So the slope at nought is exactly one. In degrees, an ugly factor would follow you everywhere.
eee: Next, the exponential. Two to the x has a slope that is nought point six nine times its height. Three to the x, one point one times. Somewhere between, the factor is exactly one.
two: There sits e. Two point seven one eight. The slope of e to the x is e to the x. At each point, its height tells you how steep it is.
kay: With the chain rule, e to the k x has the slope k times e to the k x. The more there is, the faster it grows. Or, with a minus, the faster it decays.
lnn: Now turn the picture over the diagonal. e to the x becomes l n x. Across and up change places. So the slopes turn into their reciprocals.
one: At x equals two, the slope is a half. At ten, a tenth. The slope of l n x is one over x.
tan: And the tangent? It is sine over cosine. With the quotient rule, cosine squared plus sine squared, over cosine squared. One over cosine squared.
use: These four carry half of physics. Swings, waves, currents, decay, and heat.
trap: e to the x is not a power rule. Its slope is not x times e to the x minus one. There, the base is the variable. Here, it is the exponent.
you: Now you. What is the slope of sine of two x, at x equals nought?
yes: Two times the cosine of nought. Two.
end: Some functions change into each other. And one stays itself.
""", [("cos:cosine", "ding"), ("two:sits", "tick"), ("trap", "oops", .3), ("yes:two#2", "ding")], ["derivative of sine", "derivative of e^x", "derivative of ln x", "radians"])

script("17.3-circular-motion", "Circular motion", "Cut the String. Where Does It Fly? | Age 17 Physics",
 "A ball on a string goes round and round. Then the string is cut. It does not fly outwards, and that tells you everything about circles.",
 "outside, swing a soft ball in a sock around on a string, and let go. Watch which way it leaves: always along the tangent.",
 ["Angular velocity", "Centripetal acceleration and force", "Why there is no outward force"], """
ask: A ball circles on a string. I cut the string. Now! Which way does it fly? Outwards? On along the curve?
cut: It flies straight ahead. Along the tangent. With no force, things go straight. So it was the string that bent its path, all the time.
ang: First, how fast does it turn? Omega is the angle per second, in radians. Once around is two pi. So omega is two pi over the period.
spe: The speed is omega times r. On a merry-go-round, all have the same omega. But the child at the edge moves fastest.
acc: Now the surprise. The speed stays the same. And still, the ball accelerates! Because the velocity is an arrow, and the arrow turns.
arr: Draw the arrow now, and a moment later. The difference points inwards. To the centre. It is v squared over r. Or omega squared times r.
for: And an acceleration needs a force. m v squared over r, always to the centre. Centripetal means, seeking the centre.
who: But it is not a new force. Something must provide it. The string pulls. Gravity holds the moon. And friction holds a car in the bend.
car: One thousand kilograms, at twenty metres per second, in a bend of fifty metres. A thousand times four hundred over fifty. Eight thousand newtons. All from four small patches of rubber.
fas: Twice as fast needs four times the force. On a wet road, it is not there. Then the car does what the ball did. It goes straight on.
ban: That is why race tracks and railways lean into the bend. Then the road itself pushes inwards.
loo: And in a looping? At the top, gravity already pulls to the centre. If you are just fast enough, it does the whole job. v squared equals g r. Then you feel weightless.
was: A washing machine turns twenty times per second. The drum pushes the clothes inwards. But it has holes, and the water goes straight on.
trap: In the bend, you feel pressed outwards. But nobody pushes you outwards. You want to go straight, and the door pushes you in.
you: Now you. A stone of one kilogram circles at two metres per second, on a string of half a metre. How strong is the pull?
yes: One times four, over a half. Eight newtons.
end: Going round means falling inwards. All the time.
""", [("cut:straight", "tick"), ("car:eight", "ding"), ("trap", "oops", .3), ("yes:eight", "ding")], ["circular motion", "centripetal force", "angular velocity"])

script("17.4-modulus-graphs", "Modulus graphs", "Fold the Graph Up | Age 17 Math",
 "The modulus throws away the minus sign. On a graph, that means: everything under the axis is folded up like paper.",
 "draw y = x minus 3 on thin paper, and fold it along the x axis. Hold it against the window: that is the graph of the modulus.",
 ["The modulus as a distance", "Drawing a modulus graph", "Equations and inequalities with a modulus"], """
ask: You are three steps to the left of the door, your friend is three steps to the right. Minus three, and plus three. But how far away are you both? Three.
mod: That is the modulus. Two straight lines around a number. It tells the distance from nought, and never the side. It is never negative.
def: For a positive number, it changes nothing. For a negative one, it turns the sign.
fol: What does that do to a graph? Take y equals x minus three. Left of three, it is below the axis. Now put the bars on. Everything below is folded up.
vee: A V, with its tip at three. The mirror is the x axis.
cur: It works with any curve. x squared minus four has a valley below the axis. Fold it, and there is a hill in the middle, between two sharp points.
sin: And the sine becomes a row of humps. That is just what an electrical rectifier does with alternating current. You will meet it soon.
ins: Now put the bars inside. f of the modulus of x. This is quite another thing. The left side is thrown away, and the right side is mirrored over.
equ: An equation. The modulus of x minus three is five. So x is five away from three. Two answers. Eight, and minus two.
dis: You see? The modulus of x minus a is the distance from a. Read it like this, and half the work is done.
ine: So the modulus of x minus three is less than two means, nearer than two to the number three. From one to five.
tol: Engineers write it like this. The modulus of d minus ten is less than nought point one. A bolt of ten millimetres, that is allowed to be a tenth off, to both sides.
two: Two moduli? The modulus of x minus one equals the modulus of x minus seven. Equally far from one and from seven. In the middle. Four.
trap: The modulus of a plus b is not always the sum of the two. Take five and minus three. Two is not eight. The sum can only be larger, or equal.
you: Now you. The modulus of two x minus six is four. What is x?
yes: Two x minus six is four, or minus four. So five, or one.
end: A minus sign has gone. And one line has become two.
""", [("vee:tip", "tick"), ("equ:eight", "ding"), ("trap", "oops", .3), ("yes:one", "ding")], ["modulus function", "absolute value", "inequalities"])

script("17.5-implicit-and-parametric-curves", "Implicit and parametric curves", "A Curve Drawn by Two Clocks | Age 17 Math",
 "A bug walks over a table. One clock drives it left and right, another up and down. The curve they draw can be anything, even a circle.",
 "with a friend, hold one pencil together. One of you moves only left and right, the other only up and down. Try to draw a circle.",
 ["Curves given by a parameter", "The slope of a parametric curve", "Implicit differentiation"], """
ask: A circle is not a function. At one x, there are two heights. So how do we find its slope? There are two beautiful ways.
bug: A bug walks over the table. One clock tells its x. Another clock tells its y. At each moment t, two numbers. That is a parametric curve.
cir: Let x be the cosine of t, and y the sine of t. Two swings, a quarter apart. And together, they draw a circle.
lis: Let y swing twice as fast, and an eight appears. Three to two, and it becomes a woven ribbon. Lissajous figures.
cyc: And here is the path of a stone in the tread of a tyre. x is t minus sine t. y is one minus cosine t. A cycloid. At the bottom, the stone really stands still for a moment.
slo: Now the slope. In a tiny time, the bug goes a little up, and a little across. So divide the two speeds. d y by d t, over d x by d t.
ex1: For the circle. Cosine t, over minus sine t. At forty-five degrees, minus one. Look at the tangent. It fits.
imp: The second way. x squared plus y squared equals twenty-five. x and y are tied together, but no one has solved for y. This is called implicit.
dif: Do not solve! Differentiate everything as it stands. x squared gives two x. And y squared? It is a chain. Two y, times d y by d x.
res: The twenty-five gives nought. So two x plus two y d y by d x is nought. The slope is minus x over y.
tes: At the point three, four, the slope is minus three quarters. And the radius there has the slope four thirds. Multiply. Minus one. A tangent is at a right angle to its radius. Always!
pow: With this trick, we can also catch a to the x. Take logs, differentiate, done. l n a, times a to the x.
use: Letters in your computer, ship hulls, and roads are drawn with parametric curves. Because a pen has no function. It has a time.
trap: When you differentiate y squared by x, do not forget the factor d y by d x. y is not just a letter. It changes, too.
you: Now you. x is t squared, y is t cubed. What is the slope at t equals two?
yes: Three t squared over two t. Twelve over four. Three.
end: Do not ask for y. Ask how it moves.
""", [("cir:circle", "ding"), ("tes:right", "tick"), ("trap", "oops", .3), ("yes:three#2", "ding")], ["parametric curves", "implicit differentiation", "cycloid", "lissajous"])

script("17.6-connected-rates-of-change", "Connected rates of change", "Why the Balloon Slows Down | Age 17 Math",
 "You blow into a balloon, always the same amount of air per second. At first it jumps in size, later it hardly grows. The chain rule tells you why.",
 "blow up a balloon with equal breaths, and measure around it after each one with a string. Plot it: the steps get smaller and smaller.",
 ["Linking two rates with the chain rule", "Setting up a problem step by step", "The balloon, the ladder and the cone"], """
ask: You blow into a balloon. Each second, the same amount of air. At first, it grows quickly. Then it seems to stop. But you blow just as hard!
lin: Two things change with time. The volume, and the radius. And they are tied together. V is four thirds pi r cubed.
cha: So their rates are tied together as well. By the chain rule. d V by d t is d V by d r, times d r by d t.
dvr: What is d V by d r? Four pi r squared. That is the surface of the ball! Of course. The new air lies on it like a thin coat of paint.
num: Let us blow a hundred cubic centimetres per second. At a radius of five, the surface is three hundred and fourteen. So the radius grows by nought point three two centimetres per second.
ten: At a radius of ten, the surface is four times as large. The same air, on four times the area. So only nought point nought eight.
rec: So here is the recipe. One. Name what changes. Two. Which rate do you know, and which one do you want? Three. Find the equation between them. Four. Differentiate by the time. And only then, five, put in the numbers.
lad: Next, a ladder. Five metres long, it leans at a wall. Its foot slides away at one metre per second. How fast does the top fall?
la2: x squared plus y squared is twenty-five. Differentiate by time. x times its rate, plus y times its rate, is nought.
la3: When the foot is three metres away, the top is at four. So it falls at three quarters. But when the foot is at four, the top is at three. Four thirds. It gets faster and faster!
con: Water runs into a cone. The deeper it gets, the wider the surface. So the level rises more and more slowly. An hourglass does it in reverse.
sha: And your shadow under a street lamp runs ahead of you, faster than you walk.
use: A doctor sees the vessel, but wants the flow. A radar sees the angle, but wants the speed. The chain rule goes in between.
trap: Do not put in the numbers too early. If you say at once, r is five, then nothing changes any more. And the derivative is nought.
you: Now you. The side of a square grows by two centimetres per second. How fast does the area grow, when the side is ten?
yes: Two times ten, times two. Forty square centimetres per second.
end: Nothing changes alone.
""", [("num:nought", "tick"), ("la3:faster", "ding"), ("trap", "oops", .3), ("yes:forty", "ding")], ["related rates", "connected rates of change", "chain rule"])

script("17.7-gravitational-fields", "Gravitational fields", "Everything Pulls on Everything | Age 17 Physics",
 "An apple, the moon and you: all pull on each other. Newton's law of gravity, field lines, and how a man weighed the Earth in a shed.",
 "find out how far the International Space Station is above the ground, about 400 km. Work out g up there. Surprised that it is almost as large as down here?",
 ["Newton's law of gravitation", "The inverse square law", "Field strength and field lines"], """
ask: The apple falls. The moon does not. Or does it? Newton had a bold idea. It is the same force that holds both.
all: Everything that has mass pulls on everything else. You pull on the Earth as strongly as it pulls on you. It just does not care much.
law: The force is G, times one mass, times the other mass, over the distance squared. The distance goes from centre to centre.
inv: Why squared? Draw the lines of the field. They come in from all sides, and close in on the planet. Twice as far out, the same lines are spread over four times the area. A quarter as strong.
fie: The field strength g is the force on each kilogram. G M over r squared. Near the ground, nine point eight one. The lines look parallel there, as if the Earth were flat.
moo: The moon is sixty Earth radii away. So gravity must be sixty squared times weaker. Three thousand six hundred. Newton calculated how much the moon really falls towards us. It fitted!
sma: But G is tiny. Two people, a metre apart, pull on each other with less than a millionth of a newton. A grain of sand weighs more.
cav: In seventeen ninety-eight, Henry Cavendish measured it all the same. Two small balls on a thread, two large ones of lead beside them. The thread turned by a hair.
wei: With G, he could weigh the Earth. M is g r squared over G. Six times ten to the twenty-four kilograms. From inside a shed!
iss: And up in the space station? It is only four hundred kilometres up. There, g is still eight point seven. The astronauts are not without gravity. They are falling, all the time.
bet: Between Earth and moon, there is a place where both pull equally. Nine tenths of the way. There, the field is nought.
ins: And inside the Earth? In a tunnel to the centre, only the ball below you pulls. So g gets smaller, step by step, down to nought.
trap: r is the distance from the centre, not the height above the ground. Twice as high above the ground changes almost nothing. Twice as far from the centre changes a lot.
you: Now you. A planet has the same mass as the Earth, but only half the radius. What is g there?
yes: Half the distance, four times as strong. About thirty-nine.
end: The law that drops the apple also holds the moon.
""", [("moo:fitted", "ding"), ("wei:earth", "tick"), ("trap", "oops", .3), ("yes:four", "ding")], ["gravitational field", "newton's law of gravitation", "inverse square law", "cavendish"])

script("17.8-orbits-and-satellites", "Orbits and satellites", "Falling Without Landing | Age 17 Physics",
 "Shoot a cannonball so fast that the ground curves away beneath it. It falls for ever and never lands. That is an orbit.",
 "look up tonight when the space station passes over your town (there are free websites). It crosses the sky in about five minutes.",
 ["Newton's cannon", "Orbit speed and Kepler's third law", "Geostationary satellites"], """
ask: How does a satellite stay up? There is no engine running. No rope. Nothing holds it.
can: Newton imagined a cannon on a very high mountain. It shoots. The ball falls. Shoot faster, and it lands further away.
cur: But the Earth is round. The ground curves away. Shoot fast enough, and the ball falls just as much as the ground does. It never lands. It is in orbit.
eqn: Gravity is the only force. And it must be just the centripetal force. G M m over r squared equals m v squared over r.
spe: The m cancels. So a football and a space station need the same speed. v is the root of G M over r. Close to the Earth, about eight kilometres per second. Once around in ninety minutes.
far: Further out, gravity is weaker. So the speed is smaller, and the way is longer. The moon needs a whole month.
kep: How are they related? Put in two pi r over T, and tidy up. T squared is four pi squared over G M, times r cubed. Kepler had found it from the planets, long before, without knowing why.
use: The best thing about it. Watch any moon, measure r and T, and you know the mass of the planet. That is how we weigh Jupiter, the sun, and even black holes.
geo: Now find the orbit that takes one day. Forty-two thousand kilometres from the centre. Above the equator, the satellite turns with the Earth. It seems to hang still. Your T V dish points at it.
low: Others fly low, over the poles. The Earth turns beneath them. So within a day, they see it all. Weather, fields, floods.
gps: Navigation satellites are in between. Twenty thousand kilometres up, twice around per day. Your phone always listens to at least four.
fas: A strange thing. A satellite that is slowed down by thin air sinks lower. And there, it is faster!
tot: Its energy? The kinetic one is half as large as the potential one is negative. So the total is below nought. It is a prisoner of the Earth.
trap: Astronauts float. But not because there is no gravity. They, and the station, fall together. Like in a lift whose cable is cut.
you: Now you. A moon circles four times as far out as another one. How many times as long does it need?
yes: Four cubed is sixty-four. The root of it is eight. Eight times.
end: An orbit is a fall that never ends.
""", [("cur:orbit", "ding"), ("kep:cubed", "tick"), ("trap", "oops", .3), ("yes:eight", "ding")], ["orbits", "satellites", "kepler's third law", "geostationary orbit"])

script("17.9-gravitational-potential-and-escape", "Potential and escape speed", "How Fast to Leave for Ever? | Age 17 Physics",
 "Each planet sits at the bottom of a well. How deep is it, and how fast must you jump to climb out? The answer explains why the moon has no air.",
 "let a marble roll in a round bowl. Push it harder and harder. At one speed it just climbs over the rim: that is its escape speed.",
 ["Gravitational potential", "The potential well", "Escape velocity"], """
ask: Throw a stone up, and it comes back. Throw it harder, and it still comes back. Is there a speed at which it never returns?
mgh: Near the ground, the energy is m g h. But far away, g gets smaller. So this no longer works. We need the area under the force curve.
pot: So we agree on something. Infinitely far away, the energy is nought. Coming closer, you lose some. So everywhere else, it is negative.
for: The potential is the energy per kilogram. V is minus G M over r. With one r, not r squared.
wel: Draw it. A well, steep at the bottom, and almost flat further out. We sit down at the bottom. Sixty-three million joules deep, for each kilogram.
gra: And the slope of the well is the field. Where it is steep, gravity is strong. g is minus the gradient of V.
equ: Points of equal potential lie on spheres. If you move along one, it costs nothing. The field lines cross them at right angles.
esc: Now jump out! You need just enough kinetic energy to reach the rim. A half m v squared equals G M m over r.
spe: The m cancels again. v is the root of two G M over r. For the Earth, eleven point two kilometres per second. Forty thousand kilometres per hour.
roo: Compare it with the orbit. It is the root of two times as much. So if you already circle the Earth, you only need forty-one per cent more, and you are free.
moo: For the moon, it is only two point four. The molecules of a gas fly about as fast, in the sunshine. So the moon has lost its air, one molecule at a time.
jup: Jupiter has sixty. It held on to even the lightest gas, hydrogen. That is why it is so huge.
bla: And what if a star is so small and heavy that the escape speed is as great as light? Then nothing gets out. A black hole. The Earth would have to be as small as a marble.
trap: A rocket does not need this speed at the start. With a long-lasting engine, it could climb slowly like a lift. The escape speed is for a throw, without any engine.
you: Now you. A planet has four times the mass of the Earth, and the same radius. How large is its escape speed?
yes: The root of four is two. Twice as large. Twenty-two point four.
end: We all live at the bottom of a well. And we have learnt to climb.
""", [("spe:eleven", "ding"), ("bla:hole", "tick"), ("trap", "oops", .3), ("yes:twice", "ding")], ["gravitational potential", "escape velocity", "potential well", "black holes"])

script("17.10-integration-by-substitution", "Integration by substitution", "Stretch the Ruler Under the Curve | Age 17 Math",
 "Some integrals look impossible, until you measure them with another ruler. Substitution is the chain rule, running backwards.",
 "integrate x times (x squared + 3) to the power 4. Which part is the inside, and is its derivative there? Then check your answer by differentiating it.",
 ["The chain rule backwards", "Changing dx and the limits", "How to choose u"], """
ask: Integrate two x, times x squared plus one, to the power of five. Multiply it all out? Let us look for something better.
loo: Look closely. The inside is x squared plus one. And its slope is two x. It is standing right beside it! This was once a chain.
sub: So call the inside u. d u by d x is two x. So two x d x is d u. Swap both. And the monster becomes u to the five, d u.
int: That is easy. u to the six, over six. Put the inside back. x squared plus one, to the six, over six. Plus c.
pic: What happened in the picture? We measured along the bottom with another ruler. Where u runs faster than x, the ruler is stretched. The strips become wider, but lower. Each one keeps its area.
fac: So d x is not decoration. It is the width of the strip. If you change the ruler, you must change the width, too.
lim: With limits, change them, too. From x equals nought to one, u goes from one to two. Two to the six, minus one, over six. Sixty-three over six. Ten and a half. No need to go back to x.
lin: The simplest case. Cosine of three x. u is three x, so d x is a third of d u. A third of the sine of three x.
lnn: And one that you will see often. Two x over x squared plus one. On top is the slope of the bottom. That gives the logarithm. l n of x squared plus one.
tan: So the tangent can be integrated, too. Sine over cosine. Minus l n of the cosine.
tri: You can also go the other way. The root of one minus x squared. Let x be the sine of theta. Then the root is the cosine. And out comes, as the area of the quarter circle, pi over four.
how: How do you find u? Look for the inside. In a bracket, under a root, in an exponent, at the bottom. And see if its slope is there as well.
che: And you can always check. Differentiate your answer. You must get back to the start.
trap: Do not leave x and u mixed in one integral. Either all of it is x, or all of it is u.
you: Now you. Integrate three x squared, times e to the x cubed.
yes: u is x cubed. Its slope is there. So e to the x cubed, plus c.
end: The right ruler makes everything straight.
""", [("int:easy", "tick"), ("lim:ten", "ding"), ("trap", "oops", .3), ("yes:plus", "ding")], ["integration by substitution", "u substitution", "reverse chain rule"])

script("17.11-integration-by-parts", "Integration by parts", "The Product Rule, Read Backwards | Age 17 Math",
 "One rectangle, cut into two pieces. If you know one of them, you know the other one. That is integration by parts.",
 "integrate x cos x by parts, then differentiate your answer to check it.",
 ["The rule and its picture", "Choosing u and dv", "The integrals of x e^x and ln x"], """
ask: x times e to the x. Integrate each part, and multiply? That is wrong. There is no simple product rule for integrals. But there is a trick.
pic: Look at a curve in a plane of u and v. Below it is one area. The integral of v d u. To the left of it is another one. The integral of u d v.
rec: Together, they fill the rectangle. u times v. So one area is the rectangle, minus the other area.
rul: The integral of u d v is u v, minus the integral of v d u. That is the whole rule. It is the product rule, read backwards.
ide: The idea is a deal. You swap your integral for another one. And you hope that the new one is easier.
exa: Take x e to the x. Let u be x, because it gets simpler when you differentiate it. One. And d v is e to the x. It stays as it is.
ex2: So x e to the x, minus the integral of e to the x. And that is just e to the x. Done. x minus one, times e to the x. Plus c.
cho: Which part should be u? The one that becomes simpler. Logarithms first, then powers of x, then sine and cosine, and e to the x last.
lnx: Now a beautiful one. The integral of l n x. There is only one factor! So write a one beside it. u is l n x, and d v is one d x.
ln2: x l n x, minus the integral of x times one over x. That is only one! So x l n x, minus x.
twi: With x squared, do it twice. First x squared becomes two x, then two. Each round takes off one power.
rou: And with e to the x, times sine x? Do it twice, and the same integral comes back. Do not despair! Put both on one side, and divide by two.
use: Where do you need it? For the mean waiting time at a bus stop, for the centre of mass of a wing, and for each sound that is split into its frequencies.
trap: The wrong choice makes it worse. If you take u as e to the x, the x becomes x squared over two. If it grows, turn back.
you: Now you. Integrate x cosine x.
yes: x sine x, minus the integral of sine. So x sine x, plus cosine x. Plus c.
end: If you cannot get the piece, take the whole, and cut off the rest.
""", [("ex2:done", "ding"), ("ln2:minus#2", "tick"), ("trap", "oops", .3), ("yes:cosine", "ding")], ["integration by parts", "integral of ln x", "product rule backwards"])

script("17.12-partial-fractions", "Partial fractions", "One Hard Fraction, Two Easy Ones | Age 17 Math",
 "You learnt to add fractions. Now do it backwards: split one hard fraction into easy ones. Suddenly it can be integrated.",
 "add 1/2 and 1/3, then try to split 7/12 into quarters and thirds. That is the same idea with numbers.",
 ["Splitting a fraction", "Finding the numbers with the cover-up trick", "Using it to integrate"], """
ask: At age nine, you learnt to add fractions. One half plus one third is five sixths. Can you also go back? From five sixths to one half and one third?
bac: With algebra, it is often worth it. Three over x minus two, plus two over x plus one. Together, that is five x minus one, over the product of both.
int: And now try to integrate the big one. Terrible! But the two small ones? Just logarithms.
set: So we want to split. We write A over x minus two, plus B over x plus one. A and B are unknown.
mul: Multiply by the whole bottom. Five x minus one equals A times x plus one, plus B times x minus two. This must be true for each x.
cle: So choose x cleverly! Put in two. Then B disappears. Nine equals three A. A is three.
cl2: Put in minus one. Then A disappears. Minus six equals minus three B. B is two. There they are.
cov: Fast people cover it up. Put your finger on x minus two, set x to two in the rest. Nine over three. Three. It is the same thing.
res: So the integral is three l n of x minus two, plus two l n of x plus one. Plus c. The monster is tamed.
rep: What if a factor comes twice? Then it needs two fractions. One over x minus one, and one over x minus one squared.
top: And if the top has the same degree as the bottom, or a higher one? Then divide first. As with nine quarters. Two, and one quarter.
tel: And look at this long sum. One over one times two, plus one over two times three, plus one over three times four. Split each. One minus a half, plus a half minus a third.
te2: They eat each other up! Only the first and the last are left. Go on for ever, and the sum is exactly one.
use: In nature, you need this when growth has a limit. Fish in a lake, a rumour in a school, an illness in a town.
trap: Only split if you can factorise the bottom. x squared plus one has no real factors. It stays as it is.
you: Now you. One over x times x plus one. Split it.
yes: One over x, minus one over x plus one.
end: Taking things apart is an art, too.
""", [("cl2:there", "ding"), ("te2:exactly", "tick"), ("trap", "oops", .3), ("yes:minus", "ding")], ["partial fractions", "cover up rule", "telescoping sum"])

script("17.13-differential-equations", "Differential equations", "The Equation That Is a Map | Age 17 Math",
 "Little slope marks all over the paper, like grass in the wind. Drop a ball in anywhere, and it finds its curve. That is a differential equation.",
 "draw a 5 by 5 grid of points and at each one a short mark with slope x. Then draw a curve that follows the marks. You should get a parabola.",
 ["What a differential equation says", "Slope fields", "Separating the variables"], """
ask: Most laws of nature do not tell you where something is. They only tell you how it changes. How do you get from there to the future?
dif: Rabbits. The more there are, the more are born. d N by d t equals k N. In this equation, the unknown is not a number. It is a whole function.
sol: To solve it means to find a curve whose slope fits everywhere.
fie: And you can see it! At each point, the equation tells you a slope. Draw a little mark there. And everywhere else. A field, like grass in the wind.
dro: Now drop a ball in. It just follows the marks. Here is one solution. Start it somewhere else, and there is another.
ini: So there is a whole family of curves. The starting point picks out one of them. That is what the constant c is for.
sep: Now by calculation. d N by d t is k N. Bring all the N to one side, all the t to the other. One over N, d N, equals k d t.
int: Integrate both. l n N is k t plus c. So N is A times e to the k t. And A is how many there were at the start.
exa: Another one. d y by d x equals x over y. Separate. y d y equals x d x. y squared is x squared plus c. Hyperbolas!
lim: But rabbits do not grow for ever. The grass runs out. So we add a brake. k N, times one minus N over the maximum.
log: Now see the field. At first, it is steep. Then it bends, and all the curves end at the same line. An S.
set: Even if there are too many at the start, they come down to it. The field shows it without any calculation.
use: The heat in a wall, the current in a coil, a bridge in the wind, the price of a share, an epidemic. All of them are differential equations.
trap: Put in the c at once, when you integrate. Not at the very end. e to the k t plus c is something else than e to the k t, plus c.
you: Now you. d y by d x is two x, and the curve goes through nought, three. What is y?
yes: x squared plus c. And c is three.
end: Know the change, and the start. Then you know it all.
""", [("dro:follows", "tick"), ("int:start", "ding"), ("trap", "oops", .3), ("yes:three", "ding")], ["differential equations", "slope field", "separation of variables", "logistic growth"])

script("17.14-simple-harmonic-motion", "Simple harmonic motion", "The Shadow of a Circle | Age 17 Physics",
 "A spring, a swing, a tuning fork: they all move in the same way. And it is the way that the shadow of a wheel moves.",
 "stick a ball of clay on the edge of a turntable or a slowly turned bicycle wheel, and shine a torch from the side. Watch the shadow on the wall.",
 ["The condition for simple harmonic motion", "Its equations, from a circle", "Period of a spring and of a pendulum"], """
ask: A ball on a spring goes up and down. A swing. A guitar string. An atom in a crystal. Why do they all move in the same way?
con: They have one thing in common. Pull them out of the middle, and something pulls them back. And twice as far means twice as hard.
law: So the acceleration is minus a constant, times x. The minus says, back to the middle. We call the constant omega squared.
sha: And now the surprise. Let a ball go round in a circle. Shine a light from the side. Its shadow goes up and down. Next to it, the spring. They move together, exactly!
why: Why? In a circle, the acceleration is omega squared r, to the centre. And the shadow of it is omega squared x. The same law.
equ: So the place is A times the cosine of omega t. A is the amplitude, the furthest point. Omega is two pi over the period.
vel: The speed is its slope. Minus A omega, sine omega t. In the middle, it is fastest. A omega. At the ends, it stands still for a moment.
acc: And the acceleration is just the other way round. Nought in the middle, and largest at the ends.
exa: Amplitude five centimetres, period two seconds. Omega is pi. So the greatest speed is about sixteen centimetres per second.
spr: For a spring, omega squared is k over m. A stiff spring is quick, a heavy ball is slow. T is two pi, times the root of m over k.
pen: For a pendulum, T is two pi, times the root of l over g. No mass in it! One metre long gives two seconds.
amp: And look. In none of them is there an amplitude. A large swing takes just as long as a small one. It has further to go, but it is faster.
gal: The story goes that Galileo saw it in the cathedral of Pisa. He timed a swinging lamp with his own pulse. Soon, there were pendulum clocks.
wei: Astronauts cannot use scales. So they sit on a spring and swing. From the period, they know their mass.
trap: For a pendulum, it is only true for small angles. Below about ten degrees, sine theta is almost theta. A big swing takes a little longer.
you: Now you. A pendulum is made four times as long. What happens to its period?
yes: The root of four. It doubles.
end: Each quiet swing is hiding a circle.
""", [("sha:together", "ding"), ("pen:two#2", "tick"), ("trap", "oops", .3), ("yes:doubles", "ding")], ["simple harmonic motion", "pendulum", "mass on a spring", "shm"])

script("17.15-energy-in-oscillations", "Energy in oscillations", "Two Bars That Always Trade | Age 17 Physics",
 "In a swinging spring, energy runs back and forth between two forms. One bar rises, the other falls, and the sum never moves.",
 "let a small weight swing on a thread and mark how high it comes on each side. Same height? Then where does the energy go after fifty swings?",
 ["Kinetic and potential energy in SHM", "Total energy and the amplitude", "Speed at any place"], """
ask: At the end of its swing, the ball stands still. No movement at all. So where is the energy, that will soon make it fast again?
bar: Watch the two bars. One is the kinetic energy, the other one is stored in the spring. At the end, everything is stored.
mid: In the middle, the spring is relaxed. Everything is movement. Then it goes back again. They trade, twice in each period.
tot: But the sum? A flat line. It never moves.
spr: The energy in the spring is a half k x squared. The area under the force line. So a parabola, a valley.
val: Now it looks like a ball in a bowl. It rolls down, and up on the other side, exactly to the same height. No further.
max: At the furthest point, all of it is stored. So the total is a half k A squared. Twice the amplitude, four times the energy.
kin: What is left for the movement? The total, minus the stored part. A half k, times A squared minus x squared.
spe: So we know the speed at each place. v is omega, times the root of A squared minus x squared. No time in it at all.
exa: Omega is ten, the amplitude is five centimetres. How fast is it at three? Root of twenty-five minus nine. Four. Times ten. Forty centimetres per second.
hal: When are both bars equal? Not half way. x squared must be half of A squared. That is at seventy-one per cent of the way.
qua: Many things in nature are such valleys. Two atoms, bound to each other, sit at the bottom of one. Heat is their trembling.
qu2: And the world of quanta says, there, only certain steps are allowed. And the lowest is never nought. Nothing stands perfectly still.
ear: This is also why earthquakes are so different. The waves of a strong one swing ten times as far. But they carry a hundred times the energy, and more.
trap: The energy goes with the square of the amplitude. Not simply with the amplitude. A small extra push may cost a lot.
you: Now you. A swing has the amplitude A, and nine joules. How much energy does it have at a third of the amplitude?
yes: One ninth of it. One joule.
end: Nothing is lost. It only changes its clothes.
""", [("tot:flat", "tick"), ("exa:forty", "ding"), ("trap", "oops", .3), ("yes:one#2", "ding")], ["energy in shm", "potential energy", "oscillations"])

script("17.16-damping-and-resonance", "Damping and resonance", "Small Pushes, Giant Swings | Age 17 Physics",
 "Push a swing at the right moment, and tiny pushes make it fly. The same thing can break a glass, or a bridge. And how to stop it.",
 "hang three threads of different lengths, with a nut on each, from one stretched string, plus a fourth as long as one of them. Swing it: which one answers?",
 ["Light, critical and heavy damping", "Forced oscillation and resonance", "Where resonance helps and harms"], """
ask: A small child can make a heavy swing fly. A singer can break a glass. How can small pushes do that?
dam: First, let a swing alone. Friction eats its energy, and it dies away. The top points follow an exponential curve. Each swing loses the same fraction.
lig: This is light damping. In honey, it is different. Pull it out, and it creeps back without any swing. Heavy damping.
cri: And just in between, there is the fastest way home. No swing, no creeping. Critical damping. That is what a car needs after a bump, and a door that should not slam.
for: Now push from outside, with your own rhythm. A driving force. After a while, the swing follows your rhythm, not its own.
slo: Push very slowly, and it just goes along with you. Push very fast, and it hardly moves. It cannot follow.
res: But push at its own natural frequency, and each push comes at the right moment. Each one adds energy. The swing grows and grows. That is resonance!
cur: Plot the amplitude against the frequency. A mountain. With little damping, it is high and sharp. With more, it is low and wide.
lim: How high does it get? Until the friction eats as much as you put in.
pha: Something fine happens there. Below, both move together. At the peak, the swing is a quarter behind. Far above, they move against each other.
bri: In the year two thousand, the new Millennium Bridge opened in London. It swayed a little, and people walked in step with it. So it swayed even more. It was closed, and got dampers.
tal: Tall towers are at risk in the wind, and in earthquakes. In Taipei, a steel ball of six hundred and sixty tonnes hangs near the top. It swings against the tower, and calms it.
goo: But resonance is useful, too. A radio picks out one station with it. An M R I scanner makes the hydrogen in your body answer. And each flute lives on it.
trap: The Tacoma bridge, of nineteen forty, is in many books as resonance. But the wind did not blow in its rhythm. The swinging bridge itself made the whirls that drove it. It was a flutter.
you: Now you. A washing machine shakes wildly at one speed, but not when it runs faster. Why?
yes: At that speed, it meets its natural frequency. Above it, resonance is over.
end: Not strength. Timing.
""", [("res:resonance", "ding"), ("cri:critical", "tick"), ("trap", "oops", .3), ("yes:natural", "ding")], ["resonance", "damping", "forced oscillations", "natural frequency"])

script("17.17-electric-fields-and-coulombs-law", "Electric fields", "Gravity's Cousin Can Push | Age 17 Physics",
 "The electric force follows the same law as gravity. But it is enormously stronger, and it can push as well as pull.",
 "rub a balloon on your hair and bring it near a thin stream of water from the tap. The field bends the water.",
 ["Coulomb's law", "Field strength and field lines", "The uniform field between two plates"], """
ask: Rub a balloon, and it lifts your hair. The whole Earth pulls at the hair, with all its mass. And a balloon wins! How strong is this force?
cou: Coulomb measured it in seventeen eighty-five. Charge times charge, over the distance squared, times a constant k. It looks just like gravity.
dif: But there are two differences. First, there are two kinds of charge. So it can pull, and push. And second, it is huge.
com: Compare the two, for an electron and a proton. The electric force is stronger, by a number with thirty-nine noughts. Why do we not notice? Because plus and minus cancel almost perfectly.
fie: Around each charge, there is a field. Put a small positive charge there. The force on each coulomb is E. E is F over q.
lin: Draw the lines. Out of plus, into minus. Close together, the field is strong. They never cross.
two: Plus and minus side by side. The lines go from one to the other. Two pluses. They bend away, and in the middle there is a point with no field at all.
rad: For one charge, E is k Q over r squared. Twice as far, a quarter.
pla: Now two metal plates, one plus, one minus. Between them, the lines are straight, and equally spaced. The field is the same everywhere. A uniform field.
vol: And simple to calculate. E is the voltage over the distance. A thousand volts, over one centimetre. A hundred thousand volts per metre.
ele: Shoot an electron through. Sideways, it goes on as before. But it falls towards the plus plate, evenly faster. A parabola! Like a stone that is thrown.
lig: If the field in air gets too large, about three million volts per metre, the air itself breaks down. A spark. Or a lightning.
cag: Inside a metal box, there is no field. The charges in the metal arrange themselves, until it is nought. That is why you are safe in a car, in a thunderstorm.
use: In factories, such fields catch the dust in chimneys. And in a printer, they put the ink on the paper.
trap: The lines show the force on a positive charge. An electron goes the other way, against the arrows.
you: Now you. Two charges push each other with nine newtons. You triple their distance. How strong is the force now?
yes: A ninth of it. One newton.
end: The world holds together, because plus finds minus.
""", [("com:cancel", "tick"), ("ele:parabola", "ding"), ("trap", "oops", .3), ("yes:one", "ding")], ["electric field", "coulomb's law", "uniform field", "faraday cage"])

script("17.18-electric-potential", "Electric potential", "Hills and Valleys for Charges | Age 17 Physics",
 "Volts are heights. A plus charge is a mountain, a minus charge a hole. And charges roll downhill, like water.",
 "look at a hiking map with height lines, or draw a hill with rings. Where the lines are close, it is steep. That is also how a map of volts works.",
 ["Potential as energy per charge", "Equipotential lines", "The field as the slope of the potential"], """
ask: A battery has one point five volts. A power line has a hundred thousand. We say this word every day. But what is a volt, really?
hei: It is a height. Not for stones, but for charges. How much energy each coulomb has, at this place. One volt is one joule per coulomb.
hil: Around a positive charge, there is a mountain. V is k Q over r. If you bring another plus towards it, you must push it uphill.
val: Around a negative charge, there is a hole. A plus rolls in by itself.
lan: Put a plus and a minus side by side, and there is a whole landscape. A peak, a pit, and between them a slope.
map: Look at it from above, and draw the lines of equal height. Equipotentials. As on a hiking map.
ste: Where the lines are close together, it is steep. And there, the field is strong. E is minus the gradient of V.
rig: The field lines run straight downhill. So they always cross the height lines at right angles. And along a height line, a walk costs no energy.
pla: Between two plates, it is an even ramp. Twelve volts, over three centimetres. Four volts down, for each centimetre.
bal: So how does a bird sit on a high power line? Both feet are at the same height. No slope, so no current. Never touch one yourself! You stand on the ground, and that is the valley.
ene: Let an electron fall through a thousand volts. It gets a thousand electron volts of energy. Tiny in joules. But it flies at nineteen thousand kilometres per second.
add: Potentials are easy to work with. They are only numbers, no arrows. For three charges, just add three heights.
hea: Your heart makes little potentials on your skin, about a thousandth of a volt. An E C G draws them. The doctor reads a landscape.
gra: It is the same with gravity. But there, only holes exist. No mountains. Because there is no negative mass.
trap: A place can have a field of nought, but a potential that is not. Half way between two equal pluses, it is flat. But you are high up, on a pass.
you: Now you. Two plates, six centimetres apart, with three hundred volts. How strong is the field?
yes: Three hundred, over nought point nought six. Five thousand volts per metre.
end: Volts are heights. And charge is the water.
""", [("map:equipotentials", "tick"), ("ene:nineteen", "ding"), ("trap", "oops", .3), ("yes:five", "ding")], ["electric potential", "equipotential lines", "volt", "potential gradient"])

script("17.19-capacitors", "Capacitors", "A Bucket for Charge | Age 17 Physics",
 "Two plates and a gap. That is all. But they can store charge, light up a flash, start a heart and tell your phone where your finger is.",
 "watch the small lamp of a charger after you unplug it. If it fades slowly, you see a capacitor emptying.",
 ["Capacitance: charge per volt", "The energy as an area", "What makes a capacitor large, and combining them"], """
ask: The flash of a camera is brighter than any battery could make it. The battery works for some seconds, and then, all at once, flash! Who has collected it?
pla: Two metal plates, with a gap in between. Connect a battery. Electrons are pulled off one plate, and pushed onto the other. They cannot cross.
sto: Plus here, minus there. The charge sits and waits. This is a capacitor.
cap: The more volts, the more charge. Q is C times V. C is the capacitance, in farads. How many coulombs for each volt.
buc: Think of a bucket. The charge is the water, and the voltage is its height. A wide bucket takes more, for the same height.
far: One farad is huge. Usual ones have millionths or billionths of it.
wid: How do you make a wide bucket? Large plates. A small gap. And something in between that helps. C is epsilon A over d.
die: That something is the dielectric. In plastic or ceramic, the molecules turn a little, and weaken the field. So more charge fits on.
ene: Now the energy. The first charge is easy. The next one is pushed away by those that are there. So it is a ramp. The area under it is a triangle.
hal: So a half Q V. Or a half C V squared. Twice the voltage, four times the energy.
fla: A flash. A hundred microfarads, at three hundred volts. A half, times nought point nought nought nought one, times ninety thousand. Four and a half joules. In a thousandth of a second, that is four and a half kilowatts!
def: A defibrillator does the same for a heart. It gives it about two hundred joules, all at once.
par: Two side by side. The plates add up. So C one plus C two. In a row, it is the other way round. There, the gaps add up. Just the opposite of resistors!
fin: And your phone? Under the glass is a net of tiny capacitors. Your finger comes near, and changes the field. So it knows where you are.
trap: Do not open old televisions or flash units. Their capacitors can keep a dangerous charge, long after they are unplugged.
you: Now you. Ten microfarads, charged to six volts. How much charge is on it?
yes: Ten times six. Sixty microcoulombs.
end: Collected slowly, given away in a flash.
""", [("ene:triangle", "tick"), ("fla:joules", "ding"), ("trap", "oops", .3), ("yes:sixty", "ding")], ["capacitors", "capacitance", "energy stored in a capacitor", "dielectric"])

script("17.20-charging-and-discharging", "Charging and discharging", "The Curve That Never Quite Arrives | Age 17 Physics",
 "A capacitor empties like a bucket with a hole: quickly at first, then slower and slower. The time constant RC tells you how long.",
 "punch a small hole low in a plastic bottle, fill it, and mark the water level every ten seconds. Does it also fall more slowly at the end?",
 ["The discharge curve", "The time constant RC", "Charging, and straightening the curve with ln"], """
ask: You switch off the light inside a car. It does not go out at once. It fades. Fast at first, and then slower and slower. Which curve is this?
dis: A charged capacitor, and a resistor. Close the switch. The voltage drives a current. The current takes the charge away.
les: But less charge means less voltage. Less voltage means less current. So it empties more and more slowly. It stands in its own way.
law: The rate is proportional to what is left. You know that! d Q by d t is minus Q, over R C. So it is an exponential.
equ: Q is Q nought, times e to the minus t over R C. And the voltage and the current follow the same curve.
tau: R times C is a time. Really! Ohms times farads are seconds. We call it the time constant.
thi: After one time constant, thirty-seven per cent are left. After two, fourteen. After three, five. And after five, less than one per cent. Then we call it empty.
exa: Ten thousand ohms, and a hundred microfarads. One second. So after five seconds, it is over.
hal: The half-life is a little shorter. l n two, times R C. Sixty-nine per cent of it. As with radioactive atoms.
cha: And charging? Now the current starts strong, and dies away. The voltage climbs, and creeps up to the battery. V nought, times one minus e to the minus t over R C.
tan: Here is a nice trick. Draw the tangent at the start. If it went on at that rate, it would be finished after exactly one time constant.
log: How do you find R C from measurements? Take the logarithm. l n V against t is a straight line. Its gradient is minus one over R C.
use: This is how a computer waits. A pacemaker counts the seconds between two beats with it. Wipers pause with it. And a filter lets the bass through, but not the treble.
rad: The same equation again and again. Tea, medicine, atoms, charge. Learn it once, and you know it everywhere.
trap: A larger resistor does not lose any charge. In the end, everything flows off. It only takes longer.
you: Now you. A capacitor starts with twelve volts. How much is left after one time constant?
yes: Thirty-seven per cent of twelve. About four point four volts.
end: It never quite arrives. But soon, nobody can tell.
""", [("thi:thirty-seven", "tick"), ("log:straight", "ding"), ("trap", "oops", .3), ("yes:four", "ding")], ["rc circuit", "time constant", "capacitor discharge", "exponential decay"])

script("17.21-exponential-models", "Exponential models", "Tea, Medicine and One Equation | Age 17 Math",
 "Hot tea, a pill in the blood, a charged capacitor. Three stories, one equation. Learn how to build such a model, and how to test it.",
 "measure the temperature of a cup of hot tea every two minutes for half an hour, with an adult. Subtract the room temperature and plot it.",
 ["Building a model from a rate", "Finding the constants from data", "Checking the limits of a model"], """
ask: A cup of tea. A pill in your blood. A capacitor. What do these three have in common?
rat: In each one, the rate depends on how much there is. The hotter the tea, the faster it cools. The more medicine, the faster the body removes it.
new: Take the tea. Newton said, the rate is proportional to the difference from the room. Not to the temperature itself. For at room temperature, it stops.
equ: So let D be the difference. d D by d t is minus k D. And D is D nought, times e to the minus k t.
dat: Now we need the numbers. The room has twenty degrees. The tea starts at ninety. So D nought is seventy. After ten minutes, it has fifty-five. D is thirty-five. Just half!
kay: So the half-life is ten minutes. k is l n two, over ten. Nought point nought six nine.
pre: And now, the model can look ahead. After twenty minutes, half again. Seventeen and a half above the room. So thirty-seven and a half degrees. Drink up!
det: A detective can also look back. With the temperature of a cup of tea in the empty room, you know when somebody poured it.
med: Now the medicine. You take a pill of a hundred milligrams each eight hours. And in eight hours, the body removes half of it.
me2: A hundred. Down to fifty. The next pill, a hundred and fifty. Down to seventy-five. A hundred and seventy-five. And so on. Where does this end?
lim: At two hundred. There, half of it is exactly one pill. So the level settles by itself. Doctors plan with this.
gro: With a plus, it is growth. Bacteria double each twenty minutes. After ten hours, one has become a thousand million. After two days, they would weigh more than the Earth. So something is wrong!
bou: Each model has its limits. Food runs out. Then you need the brake of the S curve. Ask, where does my model stop being true?
tes: And how do you test it? Plot the logarithm of your data. If it is a straight line, the model fits.
trap: Do not forget the room. The tea does not cool down to nought. If you leave out the twenty degrees, all your numbers are wrong.
you: Now you. A medicine has a half-life of six hours. How much of eighty milligrams is left after a day?
yes: Four half-lives. Forty, twenty, ten, five. Five milligrams.
end: Understand one of them, and you understand them all.
""", [("dat:half", "tick"), ("lim:two", "ding"), ("trap", "oops", .3), ("yes:five#2", "ding")], ["exponential models", "newton's law of cooling", "half-life of medicine"])

script("17.22-magnetic-force-on-moving-charges", "Magnetic force on charges", "Curl a Beam Into a Circle | Age 17 Physics",
 "A magnetic field pushes moving charges sideways, always sideways. So their path curls into a circle. That makes the northern lights, and finds new atoms.",
 "if you find an old compass, hold it near a wire that joins a small battery and a lamp, and switch on and off. The needle feels moving charges.",
 ["The force F = BQv and its direction", "Why the path is a circle", "Mass spectrometer and cyclotron"], """
ask: In the far north, green curtains hang in the night sky. They come from the sun. But why only there, and not above us?
for: The sun sends out charged particles. And a magnetic field does something odd to them. It does not pull them, and it does not push them back. It pushes them sideways.
law: The force is B times Q times v, at a right angle to both. A charge at rest feels nothing at all. And one that flies along the lines feels nothing, either.
han: The direction comes from your left hand. First finger, the field. Second finger, the current. Thumb, the force. But for an electron, the current points backwards!
cir: A force that is always sideways. What does that do? It never makes the particle faster or slower. It only turns it. Again and again. A circle!
rad: B Q v is m v squared over r. So r is m v over B Q. Fast and heavy ones make large circles. A strong field makes small ones.
spi: If the particle also moves along the line, it becomes a spiral. So the Earth's field leads the particles down to the poles. There, they hit the air, and it glows.
mas: Now use it. Send atoms, charged and equally fast, into a field. The heavier ones make a larger bend. They land in different places. So you can sort atoms by mass.
ma2: This is a mass spectrometer. It finds a trace of poison, the age of a bone, and what the air on Mars is made of.
sel: How do you get them equally fast? With an electric field across the magnetic one. Only at v equals E over B do both forces cancel. The others are thrown out.
tim: Now something remarkable. A faster particle makes a larger circle, but it needs the same time. T is two pi m over B Q. There is no v in it!
cyc: So Ernest Lawrence had an idea. Give it a small push after each half turn, always at the same beat. It spirals outwards, faster and faster. The cyclotron. His first one fitted into a hand.
hos: Today, hospitals have them, to make short-lived tracers for P E T scans, and to shoot protons at tumours.
cer: At CERN, the ring is twenty-seven kilometres long. The faster the protons, the stronger the magnets must be.
trap: The magnetic force does no work. It cannot speed anything up. The energy in the cyclotron comes from the electric push.
you: Now you. Two particles have the same speed and charge. One is twice as heavy. Compare the circles.
yes: r grows with the mass. Its circle is twice as large.
end: Always sideways. And so, always round.
""", [("cir:circle", "ding"), ("cyc:cyclotron", "tick"), ("trap", "oops", .3), ("yes:twice", "ding")], ["magnetic force", "cyclotron", "mass spectrometer", "aurora"])

script("17.23-flux-and-faradays-law", "Flux and Faraday's law", "Voltage Out of Nothing But Change | Age 17 Physics",
 "Push a magnet into a coil, and there is a voltage. Hold it still, and there is none. Faraday's law runs every power station on Earth.",
 "drop a strong magnet through a copper or aluminium pipe (an adult keeps the magnet). It falls as slowly as through honey.",
 ["Magnetic flux and flux linkage", "Faraday's law", "Lenz's law, and why there is a minus"], """
ask: A magnet, and a coil. No battery anywhere. Push the magnet in. The needle jumps! Hold it still. Nothing. Where does the voltage come from?
flu: Count the field lines that go through the loop. That is the magnetic flux. B times A.
ang: Turn the loop, and fewer lines get through. So there is a cosine in it. Edge on, it is nought.
law: Faraday found it in eighteen thirty-one. What counts is not the flux. It is the change of the flux. The faster it changes, the larger the voltage.
enn: And each turn of the coil helps. So the voltage is N, times the change of the flux, over the time.
exa: A hundred turns. The flux falls from two thousandths to nought, within a tenth of a second. A hundred times nought point nought two. Two volts.
way: There are three ways to change it. Change the field. Change the area. Or turn the coil. The third one is each generator.
len: And in which direction does the current flow? Lenz found it. Always so, that it works against its own cause.
le2: Push in a north pole, and the coil makes a north pole against it. It pushes back. Pull it out, and it holds on to it.
why: It must be so. If it helped you, the magnet would get faster by itself. You would get energy for nothing. The minus sign in the law is the conservation of energy.
pip: Let a magnet fall through a copper pipe. Copper is not magnetic. But rings of current appear in it, and brake the fall. It floats down as if through honey.
bra: Trains and roller coasters brake in just this way. No contact, no wear. And they work without any electricity.
coo: An induction cooker changes its field twenty thousand times and more, each second. The currents run in the bottom of the pot itself. The plate stays almost cool.
tra: And a transformer. One coil makes a changing flux, and a second one, on the same iron, feels it. That is why we use alternating current.
gra: On a graph, the voltage is the slope of the flux. Where the flux is greatest, its slope is nought. And so is the voltage.
trap: A large flux gives no voltage, if it stays the same. Only change counts. The strongest magnet in the world, at rest in a coil, does nothing.
you: Now you. The flux through one loop goes from nought to six webers, in two seconds. What is the voltage?
yes: Six over two. Three volts.
end: Not the field. The change.
""", [("exa:volts", "ding"), ("why:energy#2", "tick"), ("trap", "oops", .3), ("yes:three", "ding")], ["magnetic flux", "faraday's law", "lenz's law", "induction"])

script("17.24-alternating-current", "Alternating current", "Why 230 Volts Is Really 325 | Age 17 Physics",
 "A coil turns in a field, and out comes a wave. How big is a voltage that is nought a hundred times per second? It depends on how you ask.",
 "read the labels of three chargers at home without opening them. Find the input: voltage, and 50 or 60 Hz. What do they give out?",
 ["How a turning coil makes a sine", "Peak and rms values", "Why power lines use high voltage"], """
ask: The socket has two hundred and thirty volts. But a hundred times per second, it has nought. So what does the number mean?
gen: Turn a coil in a magnetic field. The flux through it is a cosine. The voltage is its slope. So a sine! It swings to plus, to minus, and to plus.
fre: Fifty turns per second make fifty hertz. The current runs forwards and backwards. The electrons only tremble on the spot.
mea: So what is the average? Nought! As much plus as minus. But your kettle gets hot all the same. For heat does not care about the direction.
pow: The power is V squared over R. Square the wave. Now everything is above the axis. Humps, twice as many.
hal: And the mean of these humps is easy to see. Cut off the tops, turn them over, they fill the valleys. Exactly half of the peak.
rms: So take half of V squared, and then the root. The peak over the root of two. That is the r m s value. Root, mean, square.
num: Two hundred and thirty is r m s. The peak is root two times as much. Three hundred and twenty-five volts.
say: r m s says, which direct voltage would heat just as well? So you can calculate with it as before. P is V times I.
ket: A kettle with two thousand three hundred watts. Ten amperes, r m s. At its peak, fourteen.
osc: On an oscilloscope, you see the wave. Up, you read the peak. Across, the period. Twenty milliseconds. One over it, fifty hertz.
lin: Why do we have alternating current at all? Because a transformer can change it. And that saves the energy on the long way.
los: In the wires, the loss is I squared R. Send the same power with a hundred times the voltage, and the current is a hundred times smaller. The loss, ten thousand times!
war: In the eighteen eighties, Edison fought for direct current, and Tesla for alternating current. The transformer decided it.
now: But today, for very long lines, direct current is coming back. Electronics can now change it, too.
trap: The mean of the voltage is nought. But the mean of the power is not. First square, then take the mean. Not the other way round.
you: Now you. A wave has a peak of ten volts. What is its r m s value?
yes: Ten over one point four one. About seven point one volts.
end: Ask the kettle. It knows the honest average.
""", [("rms:root#2", "tick"), ("num:three", "ding"), ("trap", "oops", .3), ("yes:seven", "ding")], ["alternating current", "rms voltage", "peak voltage", "transformer"])

script("17.25-rectifying-and-smoothing", "Rectifying and smoothing", "Inside Every Charger | Age 17 Physics",
 "Your phone needs a steady push, but the socket shakes back and forth. Four diodes and a capacitor turn the one into the other.",
 "count how many chargers and power supplies there are in your home. Each one of them has a rectifier inside. Do not open them.",
 ["The diode as a one-way valve", "Half-wave and full-wave rectifying", "Smoothing with a capacitor"], """
ask: The socket changes its direction a hundred times per second. Your phone would die of it. It wants plus here, minus there, and always the same. Who puts this in order?
dio: First, a one-way street for current. The diode. Forwards, it opens. Backwards, it blocks.
hal: Put one into the circuit. The upper humps come through. The lower ones are cut off. Half-wave rectifying. But half of the time, there is nothing.
bri: Four diodes do it better. Arranged like a diamond. This is a bridge.
pos: Now the upper wire is plus. The current finds its way. Through this diode, through the phone, from top to bottom, and through that one back.
neg: Half a wave later, everything is turned round. Now the other two open. But look at the phone! The current still goes from top to bottom.
ful: So the lower humps are folded up. That is the modulus of the sine. Full-wave rectifying.
rip: It is never negative now. But it is still bumpy. It falls to nought, a hundred times per second. How do we fill the gaps?
cap: With a bucket! Put a capacitor beside the phone. At the peak, it is filled. In the gap, it gives its charge away.
smo: So the voltage only sinks a little, until the next hump fills it up again. What is left is a small ripple.
tau: How small? That depends on the time constant. R times C should be much longer than the gap between the humps. Ten milliseconds.
exa: A thousand microfarads, and a hundred ohms. That is a tenth of a second. Ten times the gap. So the ripple is about ten per cent.
mor: Twice the capacitor, half the ripple. But twice the current, and twice the ripple. The bucket empties faster.
led: Each diode also takes a toll. About nought point seven volts. In a bridge, there are two in the way. So one point four.
hum: If you hear a deep hum in an old loudspeaker, that is it. A hundred hertz. The capacitor has got old, and the ripple comes through.
mod: A modern charger does all this twice. It chops the current up, a hundred thousand times per second. So the transformer can be tiny.
trap: The bridge does not make the voltage steady. It only turns the lower half up. Smoothing is the job of the capacitor.
you: Now you. The mains has fifty hertz. How many humps per second come out of a bridge?
yes: Two for each wave. A hundred.
end: Four valves and a bucket. And the phone is happy.
""", [("ful:modulus", "ding"), ("smo:ripple", "tick"), ("trap", "oops", .3), ("yes:hundred", "ding")], ["rectifier", "diode bridge", "smoothing capacitor", "phone charger"])

script("17.26-complex-numbers", "Complex numbers", "The Number Line Gets a Second Direction | Age 17 Math",
 "What is the square root of minus one? For centuries, people called it impossible. Then someone turned the number line by a quarter turn.",
 "draw a cross with the numbers 1, i, minus 1 and minus i at its ends. Multiply 1 by i again and again, and follow it with your finger.",
 ["What i is, as a quarter turn", "Adding and multiplying complex numbers", "The conjugate, and solving every quadratic"], """
ask: x squared equals minus one. Is there such a number? Each square is positive. So, no? People also once said no to minus three. And to nought.
tur: Look at multiplication as a movement. Times minus one turns the number line by half a turn. Now, what would you have to do twice, to turn it by half?
qua: A quarter turn! So we call it i. Times i is a quarter turn. And twice, that is minus one. i squared is minus one. Nothing mysterious about it.
pla: But the quarter turn leads out of the line. Upwards. So numbers now live in a plane. Across, the real part. Up, the imaginary part.
zed: Three plus four i. Three across, four up. One number, with two parts. We call it z.
add: To add, put the arrows one after the other. Real to real, imaginary to imaginary. It is like vectors.
mul: And to multiply, just expand the brackets. Two plus i, times three plus two i. Six, plus four i, plus three i, plus two i squared. But that is minus two. So four, plus seven i.
con: Mirror z at the real axis, and you get its partner. Three minus four i. The conjugate.
co2: Multiply both. Nine plus sixteen. Twenty-five. The i is gone! And the root of it is the length. Five. The modulus.
div: With this, we can also divide. Multiply top and bottom by the partner of the bottom. Then the bottom is a normal number.
quad: And now each quadratic has a solution. x squared minus four x plus thirteen. Under the root is minus thirty-six. So six i. Two plus three i, and two minus three i. A pair of mirror images.
par: Where are they on the graph? The parabola floats above the axis, and never touches it. The real part, two, is its lowest place. And the three tells you how high it floats.
fun: Gauss proved that you need no further numbers. A polynomial of degree n has n roots in this plane. All of them.
use: And it is useful! An alternating current has a size and a phase. That is just one complex number. And without i, there is no quantum physics.
trap: Imaginary does not mean, not real. It is only an unlucky name. Minus three sheep do not exist, either. But minus three degrees do.
you: Now you. What is i to the power of four?
yes: Four quarter turns. Once around. One.
end: When the line was too narrow, mathematics turned, and found a plane.
""", [("qua:quarter", "ding"), ("quad:pair", "tick"), ("trap", "oops", .3), ("yes:one", "ding")], ["complex numbers", "imaginary number", "argand diagram", "complex conjugate"])
