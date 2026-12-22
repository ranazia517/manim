"""Module 2, Vectors and geometry: words and pictures of its lessons.

2.4 The dot product was the course's first sample and has its own page.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from build import *

VMLS = "Boyd and Vandenberghe, Introduction to Applied Linear Algebra (free PDF): https://web.stanford.edu/~boyd/vmls/"
EOLA = "3Blue1Brown, Essence of linear algebra (video series): https://www.3blue1brown.com/topics/linear-algebra"
AXLER = "Sheldon Axler, Linear Algebra Done Right (free PDF): https://linear.axler.net/"

script("2.1-what-a-vector-is", "What a vector is", yt="What Is a Vector? An Arrow, a List and a Data Point | ML Math 2.1",
 about="A vector is an arrow you can walk along, a list of numbers you can compute with, and a data point you can compare with others. This lesson moves between the three views, from a walk across town to songs and tiny pictures, and shows why machine learning turns everything into vectors.",
 learn=["Vectors as arrows and as lists of numbers", "Why it does not matter where an arrow starts", "How songs and pictures become vectors", "What nine dimensions means in practice"],
 refs=[MML + " (chapter 2)", VMLS + " (chapter 1)", EOLA], tags=["what is a vector", "vectors explained", "linear algebra", "feature vectors"], lines=[
 ("walk","Leave home. Go three blocks east, and two blocks north.",.6,"A walk across town"),
 ("arrow","Draw it as one arrow. That is a vector.",.8),
 ("list","Write it as a list: three, two. First how far across, then how far up.",.9),
 ("place","It does not matter where the arrow starts. Three across and two up is the same vector everywhere.",.9),
 ("back","Walk the other way, and the numbers turn negative. Minus three, minus two.",.9),
 ("data","Now the leap that makes machine learning work. The numbers do not have to be streets.",.7,"Songs as vectors"),
 ("song","Take songs. Across is energy. Up is mood. Every song becomes a point.",.8),
 ("near","Similar songs land close together. So finding music you might like becomes finding nearby points.",1),
 ("pixels","This tiny picture has nine squares, light or dark. Read them off in a row, and you get nine numbers. One vector, in nine dimensions.",.9,"A picture as a vector"),
 ("dims","Nobody can picture nine dimensions. The arithmetic does not mind.",.9),
 ("quiz","Your turn. This arrow goes from one, one to four, three. Which vector is it?",4,"Your turn"),
 ("answer","Three, two. Only the change counts. It is the same walk as before.",.8),
 ("end","An arrow, a list, a data point. Three views of one thing.",1)])

script("2.2-adding-and-scaling", "Adding and scaling", yt="Vector Addition and Linear Combinations, Visually | ML Math 2.2",
 about="A boat's engine pushes one way and the river pushes another. Adding the two arrows tells you where the boat ends up. This lesson builds vector addition and scaling from that picture, then turns two dials to show what a linear combination can reach, and when it gets stuck.",
 learn=["Adding vectors tip to tail, and entry by entry", "Why the order does not matter", "Stretching, shrinking and flipping a vector", "What a linear combination is", "Why two arrows on one line cannot reach the plane"],
 refs=[MML + " (chapter 2)", VMLS + " (chapter 1)", EOLA], tags=["vector addition", "linear combination", "scalar multiplication", "linear algebra"], lines=[
 ("boat","A boat's engine pushes it three across and one up.",.6,"Adding two pushes"),
 ("river","The river pushes it one back and two up.",.6),
 ("add","Do both. Put the second arrow at the tip of the first. The boat ends at two, three.",.9),
 ("num","In numbers, add the matching entries. Three minus one is two. One plus two is three.",.9),
 ("order","Swap the order, and you still end at the same place.",.9),
 ("scale","Now run the engine harder. Twice the vector is twice as long, in the same direction.",.8,"Scaling"),
 ("half","Half is half as long. Times minus one, and it points backwards.",.9),
 ("combo","Put the two moves together. Some amount of the engine, plus some amount of the river. That is a linear combination.",.9,"Linear combinations"),
 ("target","To reach one, five, take one of the engine and two of the river.",.9),
 ("reach","Turn the two dials, and you can steer to any point at all.",1),
 ("stuck","But if both arrows lie along the same line, you are stuck on that line.",1),
 ("ml","Machine learning is full of this. Weights times inputs, added up: that is a linear combination.",.9),
 ("quiz","Your turn. Two times the vector one, two, plus the vector three, zero. What do you get?",4.5,"Your turn"),
 ("answer","Five, four. Scale first, then add.",.8),
 ("end","Scale and add. All of linear algebra grows from those two moves.",1)])

script("2.3-length-and-distance", "Length and distance", yt="L1, L2 and Max Norm: A Bird, a Taxi and a Crane | ML Math 2.3",
 about="How far away is your friend's house? A bird, a taxi and a crane give three different answers, and machine learning uses all three. This lesson builds the L2, L1 and max norms from one trip, shows the shape of distance one for each, and ends with unit vectors.",
 learn=["The L2 norm as straight-line length", "The L1 norm as distance along streets", "The max norm", "Distance between two points as the length of a difference", "Unit vectors", "Why the choice of norm matters for errors"],
 refs=[MML + " (chapter 3)", VMLS + " (chapter 3)"], tags=["L1 and L2 norm", "vector norm", "euclidean distance", "manhattan distance", "unit vector"], lines=[
 ("trip","Your friend lives three blocks east and four blocks north. How far is that?",.7,"Three answers"),
 ("bird","A bird flies straight. This is a right triangle, so square both sides, and add. Nine plus sixteen is twenty five. The root is five.",.8),
 ("l2","That is the L two norm, the everyday length of a vector.",.9),
 ("taxi","A taxi has to follow the streets. Three plus four is seven. That is the L one norm.",.9),
 ("crane","A crane moves both ways at the same time, so only the longer part counts. Four. That is the max norm.",1),
 ("circle","Now mark every point at distance one. For the bird, it is a circle. For the taxi, a diamond. For the crane, a square.",1.1,"The shape of distance one"),
 ("dist","The distance between two points is the length of the arrow between them. Subtract, then measure.",1,"Distance and unit vectors"),
 ("unit","Divide a vector by its length, and you get a unit vector. The same direction, with length one.",1),
 ("why","The choice matters. Here are four errors. Square them, and the one big miss takes over. Without squaring, it counts, but it does not shout.",1,"Why ML cares"),
 ("quiz","Your turn. How long is the vector five, twelve, for the bird?",5,"Your turn"),
 ("answer","Thirteen. Twenty five plus one hundred and forty four is one hundred and sixty nine.",.8),
 ("end","Length is a choice. Pick the one that fits the problem.",1)])

script("2.5-projection", "Projection", yt="Projection: The Closest Point on a Line | ML Math 2.5",
 about="A dog is somewhere on the grass and you are on a straight path. Which spot on the path is closest? The answer is a projection, the shadow of one vector on another. This lesson finds it with two dot products and shows why what is left over always sits at a right angle.",
 learn=["Projection as the closest point on a line", "Why the shortest link meets the line at a right angle", "Computing a projection with two dot products", "Splitting a vector into a part along and a part across", "Why fitting a model is a projection"],
 refs=[MML + " (chapter 3, orthogonal projections)", VMLS + " (chapters 5 and 12)", EOLA], tags=["vector projection", "orthogonal projection", "dot product", "least squares"], lines=[
 ("path","You are on a straight path. Your dog is on the grass. Which spot on the path is closest to it?",.7,"The closest spot"),
 ("slide","Slide along the path, and watch the distance. It shrinks, and then it grows again.",1),
 ("right","The closest spot is where the line to the dog meets the path at a right angle.",.9),
 ("shadow","That spot is the projection: the shadow of the dog's arrow on the path.",1),
 ("how","How do we compute it? The path points along two, one. The dog is at three, four.",.7,"Computing the shadow"),
 ("dot","Take the dot product. Two times three, plus one times four, is ten.",.7),
 ("div","Divide by the path's arrow dotted with itself. Four plus one is five. Ten over five is two.",.8),
 ("spot","So the shadow is two steps along the arrow. Four, two.",1),
 ("left","What is left over goes from the path to the dog. Minus one, two. Dot it with the path, and you get zero.",.9,"What is left over"),
 ("split","So every vector splits into a part along the path, and a part straight across.",1),
 ("ml","This is how a line gets fitted to data. The best guess is the shadow of the data on what the model is able to say.",1),
 ("quiz","Your turn. Project three, five onto the flat axis. What is the shadow?",4,"Your turn"),
 ("answer","Three, zero. Keep the part along the axis, and drop the rest.",.8),
 ("end","A projection is the closest you can get. The rest is at a right angle.",1)])

script("2.6-span-basis-dimension", "Span, basis and dimension", yt="Span, Independence, Basis and Dimension in One Picture | ML Math 2.6",
 about="With one arrow you can reach a line. With two, the whole plane. With a third, nothing new. That short story contains four of the most important words in linear algebra: span, independence, basis and dimension. This lesson tells it in pictures, and shows why a point can have more than one address.",
 learn=["Span: everything a set of vectors can reach", "Dependent and independent vectors", "What a basis is, and why it gives every point one address", "Dimension as the number of vectors in a basis", "Why high-dimensional data can still be simple"],
 refs=[MML + " (chapter 2)", AXLER + " (chapter 2)", EOLA], tags=["span", "linear independence", "basis vectors", "dimension", "linear algebra"], lines=[
 ("one","Here is one arrow. Stretch it, shrink it, flip it. You can reach every point on a line.",.7,"Span"),
 ("span","Everything you can reach is called the span.",.8),
 ("two","Add a second arrow, in a new direction. Now you can reach the whole plane.",1),
 ("third","Add a third arrow. Nothing new. You could already get there with the first two.",.9,"Independence"),
 ("dep","So the three together are dependent. One of them is a combination of the others.",.9),
 ("indep","The first two are independent. Neither can copy the other.",.9),
 ("basis","Independent arrows that reach everything are a basis. Now every point has exactly one address.",.8,"A basis gives addresses"),
 ("addr","This point is two of the first, and three of the second.",1),
 ("std","With the usual basis, the same point is one, five. One point, two addresses.",1),
 ("dim","Every basis of the plane has two arrows. That count is the dimension. One for a line. Two for a plane. Three for a room.",1,"Dimension"),
 ("ml","A table can have a hundred columns, and its rows can still lie close to a flat sheet. Find the sheet, and the problem gets smaller.",1),
 ("quiz","Your turn. Are two, one and four, two independent?",4,"Your turn"),
 ("answer","No. The second is twice the first. Together, they still only reach a line.",.8),
 ("end","A basis: the fewest arrows that still reach everything.",1)])

script("2.7-lines-planes-hyperplanes", "Lines, planes and hyperplanes", yt="Hyperplanes and Normal Vectors: How a Classifier Cuts | ML Math 2.7",
 about="Some emails are spam and some are not. Draw a line between them, and you have a classifier. This lesson shows how one arrow and one number describe that line, how the same rule cuts a room with a plane, and what a hyperplane is.",
 learn=["The normal vector of a line", "Telling the two sides apart with a dot product", "How changing the normal or the number moves the line", "Planes, hyperplanes and half-spaces", "What a linear classifier learns"],
 refs=[MML + " (chapters 2 and 12)", VMLS + " (chapter 14)"], tags=["hyperplane", "normal vector", "linear classifier", "decision boundary", "half space"], lines=[
 ("mail","Some emails are spam, and some are not. Each one is a point. Exclamation marks across, links up.",.6,"Cutting with a line"),
 ("cut","Draw a line between them. One side spam, the other side not.",.7),
 ("how","How do you tell a computer which side a point is on?",.6),
 ("normal","Give the line an arrow that points straight out of it. That is its normal vector. Here, one, two.",.9,"The normal vector"),
 ("score","Dot any email with the normal. Every point on the line gives the same number. Eight.",.9),
 ("side","More than eight, and you are on the spam side. Less, and you are not.",.9),
 ("test","Try six marks and three links. Six, plus two times three, is twelve. Spam.",1),
 ("turn","Turn the normal, and the line turns with it. Change the number, and the line slides.",1,"Moving the cut"),
 ("plane","With three measurements, the points fill a room, and the cut is a flat plane.",.9,"Planes and hyperplanes"),
 ("hyper","With a hundred, nobody can draw it, but the rule is the same. The flat cut is a hyperplane, and each side is a half-space.",1),
 ("ml","Training a simple classifier means finding a good arrow, and a good number.",.9),
 ("quiz","Your turn. Two marks and two links. Which side?",4.5,"Your turn"),
 ("answer","Two plus four is six. Less than eight, so not spam.",.8),
 ("end","A flat cut is one arrow and one number.",1)])

script("2.8-vector-spaces", "Vector spaces and subspaces", yt="Sounds Are Vectors Too: Vector Spaces, Visually | ML Math 2.8",
 about="A vector does not have to be an arrow. Anything you can add and scale will do, even a sound wave. This lesson explains vector spaces and subspaces, shows two waves that meet at a right angle, and ends with the two rules that hold in every inner product space: Cauchy-Schwarz and the triangle inequality.",
 learn=["What makes something a vector", "Vector spaces and subspaces", "Why a subspace must contain zero", "Inner products beyond the dot product", "The Cauchy-Schwarz and triangle inequalities"],
 refs=[MML + " (chapters 2 and 3)", AXLER + " (chapters 1 and 6)", EOLA], tags=["vector space", "subspace", "inner product", "cauchy schwarz inequality", "triangle inequality"], lines=[
 ("what","What makes a vector a vector? Not the arrow. You can add two of them, and you can scale one, and the result is still a vector.",.8,"What counts as a vector"),
 ("wave","Sounds pass the test. Add two waves, and you get a wave. Halve the volume, and it is still a wave.",.9),
 ("space","A collection where adding and scaling never lead you out is a vector space.",1),
 ("sub","Inside the plane, take a line through the origin. Add or scale, and you never leave the line. That is a subspace.",.9,"Subspaces"),
 ("shift","Slide the line off the origin, and it fails. Shrink any arrow all the way down to zero, and you have left the line.",1),
 ("inner","To speak of angles, you need an inner product. The dot product is one. For waves, multiply them point by point, and add up the area.",.8,"Waves at a right angle"),
 ("orth","These two give zero. The areas cancel. The waves are at a right angle.",1),
 ("cs","Two rules always hold. One: the inner product is never bigger than the two lengths multiplied. That is Cauchy Schwarz.",1,"Two rules that always hold"),
 ("tri","Two: a detour is never shorter than going straight. That is the triangle inequality.",1),
 ("ml","Thanks to these rules, we can compare texts, pictures and sounds with the same geometry.",.9),
 ("quiz","Your turn. One arrow has length two, the other length three. Can their dot product be seven?",4,"Your turn"),
 ("answer","No. Two times three is six, and it can never pass that.",.8),
 ("end","If you can add it and scale it, it is a vector.",1)])

script("2.9-many-dimensions", "Life in many dimensions", yt="Why High-Dimensional Space Is So Strange | ML Math 2.9",
 about="Machine learning lives in hundreds or thousands of dimensions, where our intuition is wrong about almost everything. Boxes multiply, balls vanish, oranges are nearly all skin, and random arrows meet at right angles. This lesson shows each surprise with an exact number, and why it matters.",
 learn=["The curse of dimensionality", "Why a ball fills almost none of a high-dimensional box", "Why volume gathers near the surface", "Why random vectors are nearly at right angles", "Why real data is easier than the worst case"],
 refs=["Blum, Hopcroft and Kannan, Foundations of Data Science (chapter 2, free PDF): https://www.cs.cornell.edu/jeh/book.pdf", "Elhage et al., Toy Models of Superposition (2022): https://transformer-circuits.pub/2022/toy_model/index.html", GBC + " (chapter 5, curse of dimensionality and manifolds)"], tags=["curse of dimensionality", "high dimensional space", "hypersphere volume", "manifold hypothesis"], lines=[
 ("grid","Ten boxes cover a line. For a square, you need a hundred. For a cube, a thousand. Every new dimension multiplies by ten.",.8,"The curse of dimensionality"),
 ("empty","In ten dimensions, that is ten billion boxes. Whatever data you have, almost all of them stay empty.",1),
 ("ball","Now put a ball in a box. In two dimensions, it fills seventy nine percent. In three, fifty two. In ten, a quarter of one percent.",.8,"The vanishing ball"),
 ("corner","Nearly all the space has gone into the corners.",1),
 ("skin","Peel an orange. Say the skin is one tenth of the way in. In three dimensions, it holds twenty seven percent. In a hundred, it holds nearly everything.",1.1,"All skin, no fruit"),
 ("angle","Pick two arrows at random. In the plane, every angle is equally likely. In a thousand dimensions, they almost always meet close to a right angle.",1.1,"Everything is at right angles"),
 ("room","That leaves room for a huge number of directions that barely touch. Researchers think language models use that room to store ideas.",1),
 ("kind","And real data is kinder. Out of all possible pictures, the ones that look like faces fill only a thin, curved sheet.",1,"Why it still works"),
 ("quiz","Your turn. Ten boxes along each side, in six dimensions. How many boxes?",4.5,"Your turn"),
 ("answer","A million. Ten, multiplied by itself six times.",.8),
 ("end","High dimensions: mostly empty, mostly corners, mostly right angles.",1)])

C = 'const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b", PALE = "#d9d1c0";\n'
r = lambda s: f"<span class='red'>{s}</span>"
b = lambda s: f"<span class='blue'>{s}</span>"
g = lambda s: f"<span class='shade'>{s}</span>"
# A box seen from above and one side: turns (x, y, z) from 0 to 1 into pixels.
ISO = "const iso = (x, y, z) => [560 + (x - y) * 390, 790 + (x + y - 1) * 170 - z * 480], isoPath = (ps) => 'M' + ps.map((p) => iso(...p).map((v) => v.toFixed(1)).join(' ')).join('L');\n"

# ---------------------------------------------------------------- 2.1
page("2.1-what-a-vector-is", "What a vector is", "list-0.3",
 d(330,"eq",r("(3, 2)"),"list:three","data-0.3") + d(440,"mid q","3 across, 2 up","list:first","data-0.3")
 + d(570,"say","the same vector, anywhere","place:same","back-0.2") + d(570,"eq",b("(−3, −2)"),"back:minus","data-0.3") + d(680,"mid q","the walk back","back:minus","data-0.3")
 + d(360,"say","the numbers can measure anything","data:numbers","pixels-0.3") + d(600,"say",f"similar songs are {r('nearby points')}","near:nearby","pixels-0.3")
 + d(360,"say","9 squares,<br>9 numbers","pixels:nine","quiz-0.4") + d(590,"say","one vector in 9 dimensions","pixels:vector","quiz-0.4"),
 [(400,"say","Which vector is it?")], [(640,"eq","(3, 2)","answer:three")],
 "An arrow, a list, a data point: one thing", "2.2 Adding and scaling", C + r'''
const G = add("g", {}), P = plane({ x: [-4, 4], y: [-4, 4], parent: G }), trail = add("path", { fill: "none", stroke: GOLD, "stroke-width": 12, "stroke-linejoin": "round" }, G);
const home = add("circle", { cx: P.X(0), cy: P.Y(0), r: 17, fill: INK }, G), hl = add("text", { x: P.X(0) - 20, y: P.Y(0) + 62, "text-anchor": "end", class: "q", text: "home" }, G);
const rev = add("path", { fill: BLUE }, G), copies = [[-3.5, 1], [-3.5, -3.5], [0.5, -3]].map(() => add("path", { fill: RED }, G)), spots = [[-3.5, 1], [-3.5, -3.5], [0.5, -3]], main = add("path", { fill: RED }, G);
const D = add("g", {}), Q = plane({ x: [0, 10], y: [0, 10], step: [2, 2], parent: D });
add("text", { x: 1010, y: 985, "text-anchor": "end", class: "q", text: "energy" }, D); add("text", { x: 115, y: 130, class: "q", text: "mood" }, D);
const songs = [[1.4, 6.4], [2.2, 5.6], [2.1, 7], [1.8, 1.9], [2.7, 2.6], [1.2, 2.8], [8.9, 2.4], [8.1, 1.8], [9.1, 3.4], [7.9, 7.9], [8.6, 7.2], [7.3, 7.1], [8.5, 8.6], [5, 5.2], [4.6, 4.1]].map(([x, y], i) => add("circle", { cx: Q.X(x), cy: Q.Y(y), fill: i === 9 ? RED : INK }, D));
const near = add("circle", { cx: Q.X(7.9), cy: Q.Y(7.9), fill: "none", stroke: RED, "stroke-width": 8 }, D);
const names = [["lullaby", 2, 4.6], ["sad ballad", 2.2, 0.9], ["metal", 7.0, 2.1], ["party song", 7.9, 5.45]].map(([s, x, y]) => add("text", { x: Q.X(x), y: Q.Y(y) + 14, "text-anchor": "middle", class: "q", text: s }, D));
const X = add("g", {}), bits = [1, 0, 0, 1, 0, 0, 1, 1, 1], px = bits.map((v) => ({ r: add("rect", { fill: v ? INK : "#fffdf7", stroke: INK, "stroke-width": 5 }, X), t: add("text", { "text-anchor": "middle", class: "lg", text: v }, X) }));
const K = add("g", {}), S = plane({ x: [0, 5], y: [0, 5], parent: K }), legs = add("path", { fill: "none", stroke: GOLD, "stroke-width": 12 }, K), qa = add("path", { fill: RED, d: S.vec(1, 1, 4, 3) }, K);
add("text", { x: S.X(1) - 12, y: S.Y(1) + 70, "text-anchor": "middle", text: "(1, 1)" }, K); add("text", { x: S.X(4) + 10, y: S.Y(3) - 34, "text-anchor": "middle", text: "(4, 3)" }, K);
lesson((t) => {
  set(G, { o: show(0.1, "data-0.3") }); const a = go("walk:three", 1.1), c = go("walk:two", 0.9);
  set(trail, { d: `M${P.X(0)} ${P.Y(0)}H${P.X(3 * a)}V${P.Y(2 * c)}`, o: 1 - 0.7 * go("place") }); set(hl, { o: 1 - go("place") });
  const m = go("arrow:draw", 1); set(main, { d: P.vec(0, 0, 3 * m, 2 * m, 20) });
  spots.forEach(([x, y], i) => { const k = go(`place:starts+${i * 0.5}`, 0.9); set(copies[i], { d: P.vec(x * k, y * k, x * k + 3, y * k + 2, 14), o: k * 0.55 * (1 - go("back-0.2")) }); });
  const w = go("back:walk", 1.1); set(rev, { d: P.vec(0, 0, -3 * w, -2 * w, 20) });
  set(D, { o: show("data:numbers", "pixels-0.3") }); songs.forEach((e, i) => set(e, { r: (i === 9 ? 20 + 6 * go("near") : 18) * go(`song:every+${(i * 0.07).toFixed(2)}`, 0.3) })); names.forEach((e, i) => set(e, { o: go(`song:point+${0.2 + i * 0.15}`) }));
  set(near, { r: 175 * go("near:close", 0.8), o: go("near:close", 0.2) });
  set(X, { o: show("pixels", "quiz-0.4") });
  px.forEach((p, i) => { const k = go(`pixels:read+${(i * 0.13).toFixed(2)}`, 0.8), x0 = 300 + (i % 3) * 175, y0 = 250 + Math.floor(i / 3) * 175, x1 = 100 + i * 104, w = 165 - 71 * k; set(p.r, { x: x0 + (x1 - x0) * k, y: y0 + (440 - y0) * k, width: w, height: w }); set(p.t, { x: x1 + 47, y: 640, o: go(`pixels:nine#2+${(i * 0.08).toFixed(2)}`, 0.3) }); });
  set(K, { o: go("quiz", 0.4) }); const q = go("answer:three", 0.7), q2 = go("answer:two", 0.7); set(legs, { d: `M${S.X(1)} ${S.Y(1)}H${S.X(1 + 3 * q)}V${S.Y(1 + 2 * q2)}` });
});''')
# ---------------------------------------------------------------- 2.2
page("2.2-adding-and-scaling", "Adding and scaling", "boat:three-0.4",
 d(330,"eq",r("(3, 1)"),"boat:three","scale-0.3") + d(440,"eq","+ " + b("(−1, 2)"),"river:one","scale-0.3") + d(550,"eq","= (2, 3)","add:two","scale-0.3") + d(700,"say","either order works","order:end","scale-0.3")
 + d(400,"eq",r("<span id='k'>2</span>") + " × (3, 1)","scale:twice","combo-0.3") + d(510,"eq","= (<span id='kx'>6</span>, <span id='ky'>2</span>)","scale:twice","combo-0.3")
 + d(330,"eq","<span id='ca'>1</span> × " + r("engine"),"combo:some","ml-0.3") + d(440,"eq","+ <span id='cb'>1</span> × " + b("river"),"combo:some#2","ml-0.3") + d(590,"eq","= (1, 5)","target:one","reach-0.3") + d(590,"say","every point is in reach","reach:steer","stuck-0.3") + d(590,"say","only this line is in reach","stuck:stuck","ml-0.3")
 + d(400,"say","weights × inputs, added up","ml:weights","quiz-0.4"),
 [(385,"eq","<span style='font-size:82px'>2 × (1, 2) + (3, 0)</span>")], [(640,"eq","(5, 4)","answer")],
 "Scale and add: the two moves of linear algebra", "2.3 Length and distance", C + r'''
const G = add("g", {}), P = plane({ x: [-4, 7], y: [-3, 8], parent: G }), all = add("path", { stroke: GOLD, "stroke-width": 9, "stroke-dasharray": "4 18", "stroke-linecap": "round" }, G), dots = [];
for (let a = -3; a <= 3; a++) for (let c = -3; c <= 4; c++) { const x = 3 * a - c, y = a + 2 * c; if (x >= -4 && x <= 7 && y >= -3 && y <= 8) dots.push(add("circle", { cx: P.X(x), cy: P.Y(y), r: 11, fill: GOLD }, G)); }
const goal = add("circle", { cx: P.X(1), cy: P.Y(5), r: 26, fill: "none", stroke: GOLD, "stroke-width": 9 }, G);
const gu = add("path", { fill: RED, "fill-opacity": 0.4 }, G), gv = add("path", { fill: BLUE, "fill-opacity": 0.4 }, G), sum = add("path", { fill: INK }, G), U = add("path", { fill: RED }, G), V = add("path", { fill: BLUE }, G);
const N = add("g", {}), ins = [[2, "0.5"], [1, "−1"], [3, "2"]].map(([v, w], i) => { const y = 260 + i * 280; add("path", { d: `M230 ${y}L780 540`, stroke: INK, "stroke-width": 6 }, N); add("circle", { cx: 220, cy: y, r: 78, fill: INK }, N); add("text", { x: 220, y: y + 28, "text-anchor": "middle", class: "lg on", text: v }, N); return add("text", { x: 470, y: y + (540 - y) * 0.43 + [-62, -26, 82][i], "text-anchor": "middle", class: "red", text: `× ${w}` }, N); });
add("circle", { cx: 800, cy: 540, r: 105, fill: "#f4efe4", stroke: INK, "stroke-width": 8 }, N); const out = add("text", { x: 800, y: 570, "text-anchor": "middle", class: "lg bare", text: "6" }, N), plus = add("text", { x: 800, y: 570, "text-anchor": "middle", class: "lg bare", text: "+" }, N);
const H = add("g", {}), E = plane({ x: [-1, 6], y: [-1, 6], parent: H }), q1 = add("path", { fill: RED }, H), q2 = add("path", { fill: BLUE }, H), q3 = add("circle", { cx: E.X(5), cy: E.Y(4), r: 20, fill: INK }, H);
lesson((t) => {
  set(G, { o: show(0.1, "ml-0.3") }); set(H, { o: go("quiz", 0.4) }); const first = t < at("scale-0.2"), second = t < at("combo-0.2");
  // How much of each arrow, and how far the second one has turned on to the line.
  const s = t - at("reach:turn"), env = s > 0 ? Math.min(1, s / 0.6) * (1 - go("reach.end", 0.8)) : 0, s2 = t - at("stuck:stuck"), e2 = s2 > 0 ? Math.min(1, s2 / 0.6) : 0;
  let a = 1, c = 1;
  if (first) { a = go("boat:pushes", 1); c = go("river:pushes", 1); } else if (second) { a = track(1, ["scale:twice", 1, 2], ["half", 0.8, 0.5], ["half:minus", 1, -1]); c = 0; }
  else { a = track(-1, ["combo-0.2", 0.7, 1]) + env * 1.1 * Math.sin(1.5 * s) + e2 * 0.8 * Math.sin(1.3 * s2); c = track(0, ["combo:some#2", 0.8, 1], ["target:two", 0.9, 2], ["stuck", 0.9, 1]) - env * 1.2 * (1 - Math.cos(1.2 * s)) + e2 * 1.2 * Math.sin(2.1 * s2); }
  const flat = go("stuck:lie", 1.1), vx = -1 + 2.5 * flat, vy = 2 - 1.5 * flat, slide = first ? go("add:put", 1.1) : 1;
  const ux = 3 * a, uy = a; set(U, { d: P.vec(0, 0, ux, uy, 18) }); set(V, { d: P.vec(ux * slide, uy * slide, ux * slide + vx * c, uy * slide + vy * c, 18) });
  const o = go("order", 0.6) * (1 - go("scale-0.3")); set(gv, { d: P.vec(0, 0, -1, 2, 14), o }); set(gu, { d: P.vec(-1, 2, 2, 3, 14), o });
  const m = first || t < at("scale+0.5") ? go("add:ends", 0.9) * (1 - go("scale-0.3")) : show("combo:some#2+0.6", "ml"), ex = first || t < at("scale+0.5") ? 2 * m : ux + vx * c, ey = first || t < at("scale+0.5") ? 3 * m : uy + vy * c; set(sum, { d: P.vec(0, 0, ex, ey, 14), o: m > 0 ? Math.min(1, m * 4) : 0 });
  dots.forEach((e, i) => set(e, { o: 0.85 * go(`reach:any+${(i * 0.02).toFixed(2)}`, 0.4) * (1 - go("stuck")) })); set(goal, { o: show("target:one", "reach-0.2") });
  set(all, { d: `M${P.X(-4)} ${P.Y(-4 / 3)}L${P.X(7)} ${P.Y(7 / 3)}`, o: go("stuck:line") });
  const a1 = Math.round(a * 10) / 10 || 0, num = (v) => fix(v, Number.isInteger(+v.toFixed(3)) ? 0 : 1); $("k").textContent = num(a1); $("kx").textContent = num(3 * a1); $("ky").textContent = num(a1);
  const say = (v) => fix(Math.round(v * 10) / 10 || 0, Math.abs(v - Math.round(v)) < 1e-6 ? 0 : 1); $("ca").textContent = say(a); $("cb").textContent = say(c);
  set(N, { o: show("ml", "quiz-0.4") }); ins.forEach((e, i) => set(e, { o: go(`ml:weights+${i * 0.2}`) })); const f = go("ml:added", 0.4); set(out, { o: f }); set(plus, { o: 1 - f });
  const p = go("answer", 0.9), q = go("answer+0.8", 0.8); set(q1, { d: E.vec(0, 0, 2 * p, 4 * p, 18) }); set(q2, { d: E.vec(2, 4, 2 + 3 * q, 4, 18) }); set(q3, { o: go("answer+1.5", 0.3) });
});''')
# ---------------------------------------------------------------- 2.3
norm = lambda name, n, col: f"{col(name)} {n}"
page("2.3-length-and-distance", "Length and distance", "bird:nine-0.4",
 d(300,"eq",norm("bird",5,r),"bird:five#2","circle-0.3") + d(405,"mid q","√(3² + 4²), the <b>L2</b> norm","bird:nine","circle-0.3") + d(510,"eq",norm("taxi",7,b),"taxi:seven","circle-0.3") + d(615,"mid q","3 + 4, the <b>L1</b> norm","taxi:three","circle-0.3") + d(720,"eq",norm("crane",4,g),"crane:four","circle-0.3") + d(825,"mid q","the longer part, the <b>max</b> norm","crane:longer","circle-0.3")
 + d(330,"say","every point at distance 1","circle:every","dist-0.3") + d(560,"eq",r("L2") + " circle","circle:circle","dist-0.3") + d(665,"eq",b("L1") + " diamond","circle:diamond","dist-0.3") + d(770,"eq",g("max") + " square","circle:square","dist-0.3")
 + d(330,"eq","(5, 4) − (1, 1)","dist:subtract","unit-0.3") + d(440,"eq","= (4, 3)","dist:subtract+0.5","unit-0.3") + d(600,"eq","distance 5","dist:measure","unit-0.3")
 + d(330,"eq","(4, 3) ÷ 5","unit:divide","why-0.3") + d(440,"eq","= " + r("(0.8, 0.6)"),"unit:unit","why-0.3") + d(600,"say","same direction, length 1","unit:same","why-0.3")
 + d(330,"say","<span id='mode'>errors</span>","why:here","quiz-0.4") + d(480,"mid q","the big miss is","why:one","quiz-0.4") + d(550,"big",r("<span id='sh'>56</span>%"),"why:one","quiz-0.4") + d(740,"mid q","of the total","why:one","quiz-0.4"),
 [(385,"say","How long is (5, 12)?")], [(640,"big","13","answer")],
 "Length is a choice: pick what fits", "2.4 The dot product", C + r'''
const G = add("g", {}), P = plane({ x: [-1, 6], y: [-1, 6], parent: G }), leg = add("path", { fill: "none", stroke: INK, "stroke-width": 7, "stroke-dasharray": "4 16", "stroke-linecap": "round" }, G);
const taxi = add("path", { fill: "none", stroke: BLUE, "stroke-width": 16, "stroke-linejoin": "round", "stroke-linecap": "round" }, G), crane = add("path", { fill: "none", stroke: GOLD, "stroke-width": 20, "stroke-linecap": "round" }, G), bird = add("path", { fill: RED }, G);
for (const [x, y, s, dx, dy, a] of [[0, 0, "home", -14, 66, "middle"], [3, 4, "friend", 0, -40, "middle"]]) { add("rect", { x: P.X(x) - 20, y: P.Y(y) - 20, width: 40, height: 40, rx: 6, fill: INK }, G); add("text", { x: P.X(x) + dx, y: P.Y(y) + dy, "text-anchor": a, text: s }, G); }
const n3 = add("text", { x: P.X(1.5), y: P.Y(0) + 66, "text-anchor": "middle", class: "q", text: "3" }, G), n4 = add("text", { x: P.X(3) + 30, y: P.Y(2) + 18, class: "q", text: "4" }, G);
const C1 = add("g", {}), Q = plane({ x: [-1.5, 1.5], y: [-1.5, 1.5], step: [0.5, 0.5], parent: C1 }), shape = (col) => add("path", { fill: "none", stroke: col, "stroke-width": 12, "stroke-linejoin": "round" }, C1), sq = shape(GOLD), ci = shape(RED), di = shape(BLUE);
const D = add("g", {}), S = plane({ x: [0, 6], y: [0, 6], parent: D }), far = add("path", { fill: INK }, D); for (const [x, y, s] of [[1, 1, "(1, 1)"], [5, 4, "(5, 4)"]]) { add("circle", { cx: S.X(x), cy: S.Y(y), r: 20, fill: INK }, D); add("text", { x: S.X(x), y: S.Y(y) + (x > 2 ? -44 : 76), "text-anchor": "middle", text: s }, D); }
const N = add("g", {}), T = plane({ x: [-1.5, 4.5], y: [-1.5, 4.5], parent: N }), ring = add("circle", { cx: T.X(0), cy: T.Y(0), r: 155, fill: "none", stroke: GOLD, "stroke-width": 9 }, N), ghost = add("path", { fill: INK, "fill-opacity": 0.2, d: T.vec(0, 0, 4, 3, 18) }, N), unit = add("path", { fill: RED }, N);
const W = add("g", {}), er = [1, 2, 1, 5]; add("line", { x1: 120, x2: 1000, y1: 900, y2: 900, stroke: INK, "stroke-width": 6 }, W); const bars = er.map((v, i) => ({ r: add("rect", { x: 160 + i * 215, width: 155, rx: 6, fill: i === 3 ? RED : INK }, W), t: add("text", { x: 238 + i * 215, "text-anchor": "middle", class: "lg" }, W) }));
const H = add("g", {}), E = plane({ x: [0, 13], y: [0, 13], step: [1, 1], parent: H }), ql = add("path", { d: `M${E.X(0)} ${E.Y(0)}H${E.X(5)}V${E.Y(12)}`, fill: "none", stroke: INK, "stroke-width": 7, "stroke-dasharray": "4 16", "stroke-linecap": "round" }, H); add("path", { fill: RED, d: E.vec(0, 0, 5, 12, 18) }, H); add("text", { x: E.X(2.5), y: E.Y(0) - 24, "text-anchor": "middle", text: "5" }, H); add("text", { x: E.X(5) + 28, y: E.Y(6), text: "12" }, H);
const ring2 = (p) => "M" + Array.from({ length: 241 }, (_, i) => { const a = (i / 240) * 2 * Math.PI, c = Math.cos(a), s = Math.sin(a), k = p === 2 ? 1 : p === 1 ? 1 / (Math.abs(c) + Math.abs(s)) : 1 / Math.max(Math.abs(c), Math.abs(s)); return [Q.X(c * k), Q.Y(s * k)]; }).map((v) => v.map((x) => x.toFixed(1)).join(" ")).join("L");
const draw = (e, d, w) => { if (!e.getAttribute("d")) set(e, { d, pathLength: 1 }); const k = go(w, 1.2); set(e, { "stroke-dasharray": `${k} 1`, o: k > 0 ? 1 : 0 }); };
lesson((t) => {
  set(G, { o: show(0.1, "circle-0.3") }); const a = go("trip:three", 0.8), c = go("trip:four", 0.8);
  set(leg, { d: `M${P.X(0)} ${P.Y(0)}H${P.X(3 * a)}V${P.Y(4 * c)}` }); set(n3, { o: a }); set(n4, { o: c });
  const f = go("bird:flies", 1); set(bird, { d: P.vec(0, 0, 3 * f, 4 * f, 18) });
  // The taxi drives block by block.
  const stops = [[0, 0], [1, 0], [1, 1], [1, 2], [2, 2], [2, 3], [3, 3], [3, 4]], m = 7 * line("taxi:follow", 2.6), n = Math.floor(m); let d = "M" + stops.slice(0, n + 1).map(([x, y]) => `${P.X(x)} ${P.Y(y)}`).join("L"); if (n < 7) { const [x, y] = stops[n], [x2, y2] = stops[n + 1]; d += `L${P.X(x + (x2 - x) * (m - n))} ${P.Y(y + (y2 - y) * (m - n))}`; } set(taxi, { d, o: m > 0 ? 1 - 0.55 * go("crane") : 0 });
  const z = go("crane:longer", 0.9); set(crane, { d: `M${P.X(3)} ${P.Y(0)}V${P.Y(4 * z)}`, o: z > 0 ? 1 : 0 });
  set(C1, { o: show("circle", "dist-0.3") }); draw(ci, ring2(2), "circle:circle"); draw(di, ring2(1), "circle:diamond"); draw(sq, ring2(0), "circle:square");
  set(D, { o: show("dist", "unit-0.3") }); const h = go("dist:arrow", 1); set(far, { d: S.vec(1, 1, 1 + 4 * h, 1 + 3 * h, 18) });
  set(N, { o: show("unit", "why-0.3") }); const u = 1 - 0.8 * go("unit:divide", 1.4); set(unit, { d: T.vec(0, 0, 4 * u, 3 * u, 18) }); set(ring, { o: go("unit:unit") }); set(ghost, { o: go("unit:divide") });
  set(W, { o: show("why:here", "quiz-0.4") }); const s = go("why:square", 1) * (1 - go("why:without", 1)); let tot = 0; er.forEach((v) => (tot += v + (v * v - v) * s));
  bars.forEach((e, i) => { const v = er[i], y = (v * 110 + (v * v * 28 - v * 110) * s) * go(`why:errors+${i * 0.12}`, 0.5); set(e.r, { y: 900 - y, height: y }); set(e.t, { y: 876 - y, text: s > 0.5 ? v * v : v }); }); $("mode").textContent = s > 0.5 ? "errors, squared" : "errors"; $("sh").textContent = Math.round((100 * (5 + 20 * s)) / tot);
  set(H, { o: go("quiz", 0.4) }); set(ql, { o: go("quiz:five") });
});''')
# ---------------------------------------------------------------- 2.5
page("2.5-projection", "Projection", "slide-0.3",
 d(360,"mid q","distance to the dog","slide","shadow-0.3") + d(430,"big","<span id='dist'>0</span>","slide","shadow-0.3") + d(660,"say","closest at a right angle","right:closest","shadow-0.3")
 + d(400,"say",g("projection") + ": the shadow on the path","shadow:projection","how-0.3")
 + d(230,"eq","path " + r("(2, 1)"),"how:two","left-0.3") + d(335,"eq","dog " + b("(3, 4)"),"how:three","left-0.3") + d(480,"eq","2×3 + 1×4 = 10","dot:two","left-0.3") + d(585,"eq","2×2 + 1×1 = 5","div:four","left-0.3") + d(690,"eq","10 ÷ 5 = 2","div:ten","left-0.3") + d(835,"eq","shadow " + g("(4, 2)"),"spot:four","left-0.3")
 + d(330,"eq","left over (−1, 2)","left:minus","ml-0.3") + d(440,"eq","−1×2 + 2×1 = 0","left:dot","ml-0.3") + d(600,"say",g("along") + " + across","split:along","ml-0.3")
 + d(400,"say","the best guess is a " + g("shadow"),"ml:best","quiz-0.4"),
 [(385,"say","Project (3, 5) onto the flat axis")], [(640,"eq",g("(3, 0)"),"answer:three")],
 "Closest you can get, and the rest at a right angle", "2.6 Span, basis and dimension", C + r'''
const G = add("g", {}), P = plane({ x: [-1, 6], y: [-1, 6], parent: G });
const road = add("path", { d: `M${P.X(-1)} ${P.Y(-0.5)}L${P.X(6)} ${P.Y(3)}`, stroke: PALE, "stroke-width": 34 }, G), shade = add("path", { stroke: GOLD, "stroke-width": 34 }, G);
const gap = add("path", { stroke: INK, "stroke-width": 8, "stroke-dasharray": "4 15", "stroke-linecap": "round" }, G), corner = add("path", { fill: "none", stroke: INK, "stroke-width": 6 }, G), toDog = add("path", { fill: BLUE }, G), u2 = add("path", { fill: RED, "fill-opacity": 0.55 }, G), u1 = add("path", { fill: RED }, G), rest = add("path", { fill: INK }, G);
const you = add("circle", { r: 22, fill: RED }, G), dog = add("circle", { cx: P.X(3), cy: P.Y(4), r: 24, fill: BLUE }, G), dl = add("text", { x: P.X(3), y: P.Y(4) - 42, "text-anchor": "middle", class: "blue", text: "dog" }, G), yl = add("text", { "text-anchor": "middle", class: "red", text: "you" }, G);
const M = add("g", {}); add("path", { d: "M110 760L420 480L1010 560L700 880Z", fill: "#efd08c", "fill-opacity": 0.6, stroke: GOLD, "stroke-width": 5 }, M); const ms = add("path", { fill: GOLD }, M), md = add("path", { stroke: INK, "stroke-width": 8, "stroke-dasharray": "4 15", "stroke-linecap": "round", d: "M760 190V640" }, M), my = add("path", { fill: BLUE }, M);
add("text", { x: 560, y: 960, "text-anchor": "middle", class: "shade", text: "what the model can say" }, M); add("text", { x: 740, y: 160, "text-anchor": "middle", class: "blue", text: "the data" }, M); const mt = add("text", { x: 790, y: 700, "text-anchor": "middle", text: "best guess" }, M);
const H = add("g", {}), Q = plane({ x: [-1, 6], y: [-1, 6], parent: H }), qs = add("path", { stroke: GOLD, "stroke-width": 30 }, H), qd = add("path", { stroke: INK, "stroke-width": 8, "stroke-dasharray": "4 15", "stroke-linecap": "round" }, H); add("path", { fill: BLUE, d: Q.vec(0, 0, 3, 5, 18) }, H); add("text", { x: Q.X(3), y: Q.Y(5) - 28, "text-anchor": "middle", class: "blue", text: "(3, 5)" }, H);
lesson((t) => {
  set(G, { o: show(0.1, "ml-0.3") }); const s = track(0.4, ["slide:along", 2.6, 2.8], ["right", 1.1, 2]), x = 2 * s, y = s, near = go("how", 0.5);
  set(you, { cx: P.X(x), cy: P.Y(y), o: go(0.5) * (1 - near) }); set(yl, { x: P.X(x) + 34, y: P.Y(y) + 74, o: go(0.5) * (1 - go("shadow")) }); set(dog, { r: 24 * go("path:dog", 0.4) }); set(dl, { o: go("path:dog") });
  set(gap, { d: `M${P.X(x)} ${P.Y(y)}L${P.X(3)} ${P.Y(4)}`, o: go("path:closest") * (1 - go("left:from")) }); $("dist").textContent = Math.hypot(3 - x, 4 - y).toFixed(2);
  const c = 0.32, e = [2 / Math.sqrt(5), 1 / Math.sqrt(5)], n = [-e[1], e[0]]; set(corner, { d: `M${P.X(4 - c * e[0])} ${P.Y(2 - c * e[1])}L${P.X(4 - c * e[0] + c * n[0])} ${P.Y(2 - c * e[1] + c * n[1])}L${P.X(4 + c * n[0])} ${P.Y(2 + c * n[1])}`, o: go("right:angle") });
  const a = go("shadow:projection-0.5", 0.8); set(toDog, { d: P.vec(0, 0, 3 * a, 4 * a, 16) }); const h = go("shadow:shadow", 1.1); set(shade, { d: `M${P.X(0)} ${P.Y(0)}L${P.X(4 * h)} ${P.Y(2 * h)}`, o: h > 0 ? 1 : 0 });
  const p = go("how:path", 0.8), q = go("spot:two", 0.8); set(u1, { d: P.vec(0, 0, 2 * p, p, 14), o: 1 - go("split") }); set(u2, { d: P.vec(2, 1, 2 + 2 * q, 1 + q, 14), o: 1 - go("split") });
  const l = go("left:from", 1); set(rest, { d: P.vec(4, 2, 4 - l, 2 + 2 * l, 16) });
  set(M, { o: show("ml", "quiz-0.4") }); const k = go("ml:data", 0.9), z = go("ml:shadow", 1); set(my, { d: arrow(330, 670, 330 + 430 * k, 670 - 480 * k, 18) }); set(ms, { d: arrow(330, 670, 330 + 430 * z, 670 - 25 * z, 22) }); set(md, { o: z }); set(mt, { o: z });
  set(H, { o: go("quiz", 0.4) }); const w = go("answer", 0.9); set(qd, { d: `M${Q.X(3)} ${Q.Y(5)}V${Q.Y(5 - 5 * w)}`, o: w > 0 ? 1 : 0 }); set(qs, { d: `M${Q.X(0)} ${Q.Y(0)}H${Q.X(3 * go("answer+0.6", 0.8))}`, o: go("answer+0.6", 0.1) });
});''')
# ---------------------------------------------------------------- 2.6
page("2.6-span-basis-dimension", "Span, basis and dimension", "span-0.3",
 d(330,"say",g("span") + ": everything you can reach","span:span","basis-0.3") + d(560,"eq","<b>w</b> = " + r("<b>u</b>") + " + " + b("<b>v</b>"),"third:first","indep-0.2") + d(680,"say","dependent","dep:dependent","indep-0.2") + d(560,"say","independent: no copies","indep:independent","basis-0.3")
 + d(330,"say","a " + g("basis") + ": one address for each point","basis:basis","dim-0.3") + d(590,"eq",r("2") + " and " + b("3"),"addr:two","dim-0.3") + d(695,"mid q","of u and v","addr:two","dim-0.3") + d(790,"eq","1 and 5","std:one","dim-0.3") + d(895,"mid q","across and up","std:one","dim-0.3")
 + d(330,"say",g("dimension") + ": arrows in a basis","dim:count","ml-0.3") + d(400,"say","100 columns, but nearly flat","ml:hundred","quiz-0.4"),
 [(385,"eq","(2, 1) and (4, 2)"),(490,"say","independent?")], [(640,"big","no","answer")],
 "A basis: the fewest arrows that reach everything", "2.7 Lines, planes and hyperplanes", C + ISO + r'''
const G = add("g", {}), cp = add("clipPath", { id: "box" }, G); add("rect", { x: 95, y: 75, width: 930, height: 930 }, cp); const P = plane({ x: [-4, 5], y: [-3, 6], parent: G });
const mesh = add("g", { "clip-path": "url(#box)" }, G); for (let k = -9; k <= 9; k++) { add("path", { d: `M${P.X(-k - 20)} ${P.Y(k - 10)}L${P.X(-k + 20)} ${P.Y(k + 10)}`, stroke: GOLD, "stroke-width": 4 }, mesh); add("path", { d: `M${P.X(2 * k - 12)} ${P.Y(k + 12)}L${P.X(2 * k + 12)} ${P.Y(k - 12)}`, stroke: GOLD, "stroke-width": 4 }, mesh); }
const track1 = add("path", { stroke: GOLD, "stroke-width": 16 }, G), pr = add("path", { fill: "none", stroke: INK, "stroke-width": 7, "stroke-dasharray": "4 15", "stroke-linecap": "round" }, G);
const W = add("path", { fill: INK }, G), steps = [0, 1, 2, 3, 4].map((i) => add("path", { fill: i < 2 ? RED : BLUE, "fill-opacity": 0.65 }, G)), v = add("path", { fill: BLUE }, G), u = add("path", { fill: RED }, G), pt = add("circle", { cx: P.X(1), cy: P.Y(5), r: 22, fill: INK }, G);
const tu = add("text", { x: P.X(2) + 20, y: P.Y(1) + 56, class: "red", "font-weight": 600, text: "u" }, G), tv = add("text", { x: P.X(-1) - 46, y: P.Y(1) - 14, class: "blue", "font-weight": 600, text: "v" }, G), tw = add("text", { x: P.X(1) + 26, y: P.Y(2) - 14, "font-weight": 600, text: "w" }, G);
const Dm = add("g", {}), row = (y, n, name, w, draw) => { const e = add("g", { "data-in": w }, Dm); draw(e); add("text", { x: 620, y: y + 28, class: "lg", text: n }, e); add("text", { x: 700, y: y + 24, class: "q", text: name }, e); return e; };
row(190, 1, "a line", "dim:one", (e) => { add("path", { d: "M130 190H560", stroke: PALE, "stroke-width": 8 }, e); add("path", { d: arrow(345, 190, 520, 190, 16), fill: RED }, e); });
row(480, 2, "a plane", "dim:two#2", (e) => { add("path", { d: "M130 580L260 390H560L430 580Z", fill: "none", stroke: PALE, "stroke-width": 8 }, e); add("path", { d: arrow(300, 510, 460, 510, 16), fill: RED }, e); add("path", { d: arrow(300, 510, 390, 410, 16), fill: BLUE }, e); });
row(820, 3, "a room", "dim:three", (e) => { add("path", { d: "M170 960V760H430V960ZM170 760L270 680H530L430 760M530 680V880L430 960", fill: "none", stroke: PALE, "stroke-width": 8 }, e); add("path", { d: arrow(250, 900, 400, 900, 16), fill: RED }, e); add("path", { d: arrow(250, 900, 330, 835, 16), fill: BLUE }, e); add("path", { d: arrow(250, 900, 250, 770, 16), fill: GOLD }, e); });
const M = add("g", {}), sheet = add("path", { d: isoPath([[0, 0, 0.25], [1, 0, 0.55], [1, 1, 0.85], [0, 1, 0.55]]) + "Z", fill: "#efd08c", "fill-opacity": 0.55, stroke: GOLD, "stroke-width": 5 }, M), cloud = [];
for (const e of [[[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1], [0, 0, 1]], [[1, 0, 0], [1, 0, 1]], [[1, 1, 0], [1, 1, 1]], [[0, 1, 0], [0, 1, 1]]]) add("path", { d: isoPath(e), fill: "none", stroke: PALE, "stroke-width": 4 }, M);
for (let i = 0; i < 46; i++) { const a = (i * 0.618034 + 0.1) % 1, c = (i * 0.754878 + 0.3) % 1, z = 0.25 + 0.3 * a + 0.3 * c + 0.05 * Math.sin(i * 7.3), [x, y] = iso(0.05 + 0.9 * a, 0.05 + 0.9 * c, z); cloud.push(add("circle", { cx: x, cy: y, r: 12, fill: INK }, M)); }
const H = add("g", {}), Q = plane({ x: [-1, 6], y: [-1, 6], parent: H }), ql = add("path", { d: `M${Q.X(-1)} ${Q.Y(-0.5)}L${Q.X(6)} ${Q.Y(3)}`, stroke: GOLD, "stroke-width": 14 }, H); add("path", { fill: BLUE, d: Q.vec(0, 0, 4, 2, 20) }, H); add("path", { fill: RED, d: Q.vec(0, 0, 2, 1, 20) }, H);
lesson((t) => {
  set(G, { o: show(0.1, "dim-0.3") }); const k = track(1, ["one:stretch", 0.8, 2], ["one:shrink", 0.6, 0.5], ["one:flip", 0.8, -1.5], ["span", 0.8, 1]);
  const a0 = go(0.4, 0.8), inv = go("std", 0.6); set(u, { d: P.vec(0, 0, 2 * k * a0, k * a0, 20), o: 1 - inv }); const l = go("one:reach", 1.2); set(track1, { d: `M${P.X(0 - 4 * l)} ${P.Y(-2 * l)}L${P.X(5 * l)} ${P.Y(2.5 * l)}`, o: l > 0 ? 0.75 * (1 - go("two:plane", 0.8)) : 0 });
  const b = go("two:second", 1); set(v, { d: P.vec(0, 0, -b, b, 20), o: 1 - inv }); set(mesh, { o: 0.75 * go("two:whole", 1) * (1 - inv) });
  const c = go("third:third", 1); set(W, { d: P.vec(0, 0, c, 2 * c, 20), o: 1 - go("indep") }); set(pr, { d: `M${P.X(2)} ${P.Y(1)}L${P.X(1)} ${P.Y(2)}L${P.X(-1)} ${P.Y(1)}`, o: show("third:first", "indep") });
  set(tu, { o: show("two:second", "addr") }); set(tv, { o: show("two:second+0.6", "addr") }); set(tw, { o: show("third:third+0.6", "indep") });
  // Walk to the point: two of u, three of v; then one across and five up.
  set(pt, { o: go("basis:every") }); steps.forEach((e, i) => { const s = go(i < 2 ? `addr:two+${i * 0.45}` : `addr:three+${(i - 2) * 0.4}`, 0.5), x = i < 2 ? 2 * i : 4 - (i - 2), y = i < 2 ? i : i, dx = i < 2 ? 2 : -1; const m = go("std:one", 0.8), n = go("std:five", 1); if (t < at("std")) set(e, { d: P.vec(x, y, x + dx * s, y + s, 16), o: s > 0 ? 1 : 0 }); else set(e, { d: i === 0 ? P.vec(0, 0, m, 0, 16) : i === 4 ? P.vec(1, 0, 1, 5 * n, 16) : "", o: 1 }); });
  set(Dm, { o: show("dim:basis", "ml-0.3") }); set(M, { o: show("ml", "quiz-0.4") }); cloud.forEach((e, i) => set(e, { o: go(`ml:rows+${(i * 0.02).toFixed(2)}`, 0.3) })); set(sheet, { o: go("ml:sheet", 0.8) });
  set(H, { o: go("quiz", 0.4) }); set(ql, { o: go("answer:second") });
});''')
# ---------------------------------------------------------------- 2.7
page("2.7-lines-planes-hyperplanes", "Lines, planes and hyperplanes", "normal-0.3",
 d(230,"eq","normal " + r("(1, 2)"),"normal:one","turn-0.3") + d(335,"eq","1<i>x</i> + 2<i>y</i> = 8","score:every","turn-0.3") + d(490,"say",r("more than 8:<br>spam"),"side:more","turn-0.3") + d(670,"say",b("less than 8:<br>not spam"),"side:less","turn-0.3") + d(860,"eq","6 + 2×3 = 12","test:six#2","turn-0.3")
 + d(330,"say",r("normal") + ": which way the line faces","turn:normal","plane-0.3") + d(560,"say","number: where the line sits","turn:number","plane-0.3")
 + d(330,"say","3 measurements: a plane","plane:three","ml-0.3") + d(560,"say","100: a " + r("hyperplane"),"hyper:hyperplane","ml-0.3") + d(760,"eq","<b>w</b> · <b>x</b> = <i>c</i>","hyper:rule","ml-0.3")
 + d(400,"say","training: find a good arrow and a good number","ml:finding","quiz-0.4"),
 [(385,"say","2 marks, 2 links.<br>Which side?")], [(640,"eq","2 + 2×2 = 6","answer:two"),(760,"say",b("not spam"),"answer:spam")],
 "A flat cut is one arrow and one number", "2.8 Vector spaces and subspaces", C + ISO + r'''
const G = add("g", {}), cp = add("clipPath", { id: "box" }, G); add("rect", { x: 95, y: 75, width: 930, height: 930 }, cp); const wash = add("g", { "clip-path": "url(#box)" }, G), hot = add("path", { fill: RED, "fill-opacity": 0.14 }, wash), cold = add("path", { fill: BLUE, "fill-opacity": 0.14 }, wash);
const P = plane({ x: [0, 9], y: [0, 9], parent: G }), clip = add("g", { "clip-path": "url(#box)" }, G), cut = add("path", { stroke: INK, "stroke-width": 11 }, clip), nor = add("path", { fill: RED }, G);
add("text", { x: 1010, y: 985, "text-anchor": "end", class: "q", text: "exclamation marks" }, G); add("text", { x: 115, y: 130, class: "q", text: "links" }, G);
const spam = [[4, 5], [7, 5], [3, 7], [8, 3], [5, 7.4], [2, 5.6], [7.4, 7.2], [5.4, 4]], ham = [[1, 1.2], [2.6, 1.6], [3.4, 0.9], [0.8, 2.9], [5, 0.8], [1.7, 2.6]];
const dots = [...spam.map((p) => [...p, RED]), ...ham.map((p) => [...p, BLUE])].map(([x, y, f]) => add("circle", { cx: P.X(x), cy: P.Y(y), fill: f }, G));
const eights = [[2, 3], [4, 2], [6, 1]].map(([x, y]) => { const e = add("g", {}, G); add("circle", { cx: P.X(x), cy: P.Y(y), r: 13, fill: GOLD }, e); add("text", { x: P.X(x) - 14, y: P.Y(y) + 62, "text-anchor": "middle", class: "shade", text: "8" }, e); return e; });
const probe = (x, y) => { const e = add("g", {}, G); add("circle", { cx: P.X(x), cy: P.Y(y), r: 30, fill: "#f4efe4", stroke: INK, "stroke-width": 9 }, e); add("text", { x: P.X(x), y: P.Y(y) + 17, "text-anchor": "middle", class: "sm bare", text: "?" }, e); return [e, e.firstChild, e.lastChild]; }, p1 = probe(6, 3), p2 = probe(2, 2);
const B = add("g", {}), lines3 = [[[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1], [0, 0, 1]], [[1, 0, 0], [1, 0, 1]], [[1, 1, 0], [1, 1, 1]], [[0, 1, 0], [0, 1, 1]]]; for (const e of lines3) add("path", { d: isoPath(e), fill: "none", stroke: PALE, "stroke-width": 5 }, B);
const pts3 = [[0.2, 0.2, 0.3], [0.5, 0.2, 0.2], [0.15, 0.6, 0.15], [0.4, 0.45, 0.1], [0.1, 0.3, 0.6], [0.3, 0.1, 0.55], [0.9, 0.8, 0.7], [0.7, 0.9, 0.5], [0.8, 0.5, 0.9], [0.5, 0.9, 0.8], [0.95, 0.6, 0.4], [0.7, 0.7, 0.95]], under = [], over = [];
const point = (p, col) => { const [x, y] = iso(...p); return add("circle", { cx: x, cy: y, r: 17, fill: col }, B); }; pts3.slice(0, 6).forEach((p) => under.push(point(p, BLUE)));
const wall = add("path", { d: isoPath([[1, 0.5, 0], [0.5, 1, 0], [0, 1, 0.5], [0, 0.5, 1], [0.5, 0, 1], [1, 0, 0.5]]) + "Z", fill: "#efd08c", "fill-opacity": 0.75, stroke: INK, "stroke-width": 7 }, B); pts3.slice(6).forEach((p) => over.push(point(p, RED)));
lesson((t) => {
  const quiz = t > at("quiz-0.4"); set(G, { o: show(0.1, "plane-0.3") + go("ml", 0.4) });
  dots.forEach((e, i) => set(e, { r: 19 * go(`mail:point+${(i * 0.06).toFixed(2)}`, 0.3) }));
  const th = track(Math.atan2(2, 1), ["turn", 1.1, 0.45], ["turn:turns", 1.1, 1.9], ["turn:change-0.4", 0.7, Math.atan2(2, 1)], ["ml-0.2", 0.1, 0.2], ["ml:finding-0.6", 1.8, Math.atan2(2, 1)]), c = track(8 / Math.sqrt(5), ["turn:line#2-0.3", 0.9, 5.6], ["turn:line#2+0.7", 0.9, 8 / Math.sqrt(5)], ["ml-0.2", 0.1, 6], ["ml:finding-0.6", 1.8, 8 / Math.sqrt(5)]);
  const n = [Math.cos(th), Math.sin(th)], mid = [n[0] * c, n[1] * c], far = (s, d) => [P.X(mid[0] - n[1] * s + n[0] * d), P.Y(mid[1] + n[0] * s + n[1] * d)].map((v) => v.toFixed(1)).join(" "), k = 14 * go("cut:line", 1);
  set(cut, { d: `M${far(-k, 0)}L${far(k, 0)}`, o: k > 0 ? 1 : 0 }); set(hot, { d: `M${far(-20, 0)}L${far(20, 0)}L${far(20, 20)}L${far(-20, 20)}Z`, o: go("cut:side") }); set(cold, { d: `M${far(-20, 0)}L${far(20, 0)}L${far(20, -20)}L${far(-20, -20)}Z`, o: go("cut:side") });
  // The normal starts where the line passes (4, 2) when it is x + 2y = 8.
  const off = track(-0.894, ["turn", 0.8, 0]), q = [mid[0] - n[1] * off, mid[1] + n[0] * off]; set(nor, { d: P.vec(q[0], q[1], q[0] + n[0] * m, q[1] + n[1] * m, 18), o: m > 0 ? 1 : 0 });
  eights.forEach((e, i) => set(e, { o: show(`score:every+${i * 0.25}`, "side") }));
  const seen = go("test:spam", 0.3); set(p1[0], { o: show("test:six", "turn") }); set(p1[1], { fill: seen > 0.5 ? RED : "#f4efe4" }); set(p1[2], { o: 1 - seen });
  const no = go("answer:spam", 0.3); set(p2[0], { o: go("quiz:two") }); set(p2[1], { fill: no > 0.5 ? BLUE : "#f4efe4" }); set(p2[2], { o: 1 - no });
  set(B, { o: show("plane", "ml-0.3") }); set(wall, { o: go("plane:cut", 0.8) });
});''')
# ---------------------------------------------------------------- 2.8
page("2.8-vector-spaces", "Vector spaces and subspaces", "wave-0.3",
 d(330,"say",r("wave") + " + " + b("wave") + " = wave","wave:add","sub-0.3") + d(440,"say","½ × wave = wave","wave:halve","sub-0.3") + d(600,"say",g("vector space") + ": add, scale, never leave","space:collection","sub-0.3")
 + d(330,"say",g("subspace") + ": a smaller space inside","sub:subspace","inner-0.3") + d(600,"say","no zero, no subspace","shift:zero","inner-0.3")
 + d(330,"say",r("wave") + " × " + b("wave"),"inner:multiply","cs-0.3") + d(440,"say","add up the area","inner:add","cs-0.3") + d(600,"eq","total = 0","orth:zero","cs-0.3") + d(710,"say","a right angle","orth:right","cs-0.3")
 + d(300,"eq","|<b>u</b> · <b>v</b>| ≤ 3 × 2","cs:never","tri-0.3") + d(410,"mid q","Cauchy-Schwarz","cs:cauchy","tri-0.3") + d(540,"mid q","<b>u</b> · <b>v</b> now","cs:inner","tri-0.3") + d(610,"big","<span id='ip'>0</span>","cs:inner","tri-0.3")
 + d(330,"say","detour " + b("<span id='de'>0</span>"),"tri:detour","ml-0.3") + d(440,"say","straight " + r("<span id='st'>0</span>"),"tri:straight","ml-0.3") + d(600,"say","the triangle inequality","tri:triangle","ml-0.3")
 + d(400,"say","one geometry for texts, pictures and sounds","ml:compare","quiz-0.4"),
 [(385,"say","Lengths 2 and 3: can the dot product be 7?")], [(660,"eq","no: at most 6","answer")],
 "Can you add it and scale it? It is a vector", "2.9 Life in many dimensions", C + r'''
const A = add("g", {}), P = plane({ x: [-1, 6], y: [-1, 6], parent: A }), s1 = add("path", { fill: INK }, A), a1 = add("path", { fill: RED }, A), a2 = add("path", { fill: BLUE }, A);
const wav = (f, y0, h, n = 240) => "M" + Array.from({ length: n + 1 }, (_, i) => `${(110 + (900 * i) / n).toFixed(1)} ${(y0 - h * f((i / n) * 2 * Math.PI)).toFixed(1)}`).join("L");
const W = add("g", {}), f1 = Math.sin, f2 = (x) => 0.6 * Math.sin(5 * x), w1 = add("path", { d: wav(f1, 220, 105), fill: "none", stroke: RED, "stroke-width": 10 }, W), w2 = add("path", { d: wav(f2, 500, 105), fill: "none", stroke: BLUE, "stroke-width": 10 }, W), w3 = add("path", { fill: "none", stroke: INK, "stroke-width": 10 }, W);
const S = add("g", {}), Q = plane({ x: [-4, 4], y: [-4, 4], parent: S }), ln = add("path", { stroke: GOLD, "stroke-width": 16 }, S), v1 = add("path", { fill: RED }, S), v2 = add("path", { fill: BLUE }, S), zero = add("circle", { cx: Q.X(0), cy: Q.Y(0), r: 18, fill: INK }, S), zt = add("text", { x: Q.X(0) + 30, y: Q.Y(0) + 66, text: "zero" }, S);
const I = add("g", {}), g1 = Math.sin, g2 = (x) => Math.sin(2 * x); add("path", { d: "M110 300H1010M110 760H1010", stroke: INK, "stroke-width": 4 }, I); const i1 = add("path", { d: wav(g1, 300, 170), fill: "none", stroke: RED, "stroke-width": 10 }, I), i2 = add("path", { d: wav(g2, 300, 170), fill: "none", stroke: BLUE, "stroke-width": 10 }, I);
const area = (sg) => { let d = `M110 760`; for (let i = 0; i <= 480; i++) { const x = (i / 480) * 2 * Math.PI, y = g1(x) * g2(x); d += `L${(110 + (900 * i) / 480).toFixed(1)} ${(760 - 200 * (y * sg > 0 ? y : 0)).toFixed(1)}`; } return d + "L1010 760Z"; };
const up = add("path", { d: area(1), fill: GOLD }, I), dn = add("path", { d: area(-1), fill: INK, "fill-opacity": 0.55 }, I), prod = add("path", { d: wav((x) => g1(x) * g2(x), 760, 200), fill: "none", stroke: INK, "stroke-width": 8, pathLength: 1 }, I);
const plus = [0, 1].map((i) => add("text", { x: 110 + 900 * (i ? 0.848 : 0.152), y: 700, "text-anchor": "middle", class: "lg bare", text: "+" }, I)), minus = [0, 1].map((i) => add("text", { x: 110 + 900 * (i ? 0.652 : 0.348), y: 870, "text-anchor": "middle", class: "lg on", text: "−" }, I));
const K = add("g", {}), base = add("circle", { cx: 300, cy: 540, r: 12, fill: INK }, K), sh = add("path", { stroke: GOLD, "stroke-width": 24 }, K), ku = add("path", { fill: RED, d: arrow(300, 540, 960, 540, 20) }, K), kv = add("path", { fill: BLUE }, K); add("text", { x: 850, y: 625, "text-anchor": "middle", class: "red", text: "u, length 3" }, K); const kt = add("text", { "text-anchor": "middle", class: "blue", text: "v, length 2" }, K);
const T = add("g", {}), t1 = add("path", { stroke: RED, "stroke-width": 12, d: "M160 780H960" }, T), t2 = add("path", { fill: "none", stroke: BLUE, "stroke-width": 12, "stroke-linejoin": "round" }, T), tb = add("circle", { r: 22, fill: BLUE }, T); for (const x of [160, 960]) add("circle", { cx: x, cy: 780, r: 22, fill: INK }, T);
const M = add("g", {}), three = [[260, 760, "text", "ml:texts"], [560, 250, "picture", "ml:pictures"], [880, 640, "sound", "ml:sounds"]], tl = add("path", { d: "M260 760L560 250L880 640Z", fill: "none", stroke: GOLD, "stroke-width": 9, "stroke-dasharray": "4 18", "stroke-linecap": "round" }, M); for (const [x, y, s, w] of three) { const e = add("g", { "data-in": w }, M); add("circle", { cx: x, cy: y, r: 30, fill: INK }, e); add("text", { x, y: y + (y < 400 ? -56 : 100), "text-anchor": "middle", class: "lg", text: s }, e); }
lesson((t) => {
  set(A, { o: show(0.1, "wave-0.3") }); const p = go("what:arrow", 0.8), q = go("what:add", 0.8), sl = go("what:add+0.8", 0.8), h = track(1, ["what:scale", 0.9, 0.5]), m = go("what:two+0.6", 0.8);
  set(a1, { d: P.vec(0, 0, 3 * p, p, 18), o: 1 - go("what:scale", 0.4) }); set(a2, { d: P.vec(3 * sl, sl, 3 * sl + q, sl + 3 * q, 18), o: 1 - go("what:scale", 0.4) }); set(s1, { d: P.vec(0, 0, 4 * m * h, 4 * m * h, 18) });
  set(W, { o: show("wave", "sub-0.3") }); const z = go("wave:get", 1.2), amp = track(1, ["wave:halve", 1, 0.5]); set(w3, { d: wav((x) => (f1(x) + f2(x)) * amp, 820, 105), "stroke-dasharray": "", o: z }); set(w1, { o: go("wave:sounds") }); set(w2, { o: go("wave:add") });
  set(S, { o: show("sub", "inner-0.3") }); const off = 2 * go("shift:slide", 1), ll = go("sub:line", 1); set(ln, { d: `M${Q.X(-4 * ll)} ${Q.Y(-2 * ll + off)}L${Q.X(4 * ll)} ${Q.Y(2 * ll + off)}` });
  const c = track(0, ["sub:line+0.6", 0.8, 1], ["sub:add", 0.7, 1.7], ["sub:scale", 0.8, -1.5], ["sub:leave", 0.8, 1]), dead = track(1, ["shift:shrink", 1.8, 0]); set(v1, off > 0.01 ? { d: Q.vec(0, 0, 2 * dead, 3 * dead, 18), o: go("shift:fails") } : { d: Q.vec(0, 0, 2 * c, c, 18), o: 1 }); set(v2, { o: 0 }); set(zt, { o: go("shift:zero") }); set(zero, { r: 18 + 10 * go("shift:zero"), fill: t > at("shift:zero") ? RED : INK });
  set(I, { o: show("inner", "cs-0.3") }); set(i1, { o: go("inner:waves") }); set(i2, { o: go("inner:waves+0.3") }); set(prod, { "stroke-dasharray": `${go("inner:multiply", 1.6)} 1`, o: go("inner:multiply", 0.1) }); const ar = go("inner:area", 0.7); set(up, { o: ar }); set(dn, { o: ar }); [...plus, ...minus].forEach((e) => set(e, { o: go("orth:areas") }));
  const quiz = t > at("quiz-0.5"); set(K, { o: show("cs", "tri-0.3") + go("quiz", 0.4) }); const w = quiz ? track(1.1, ["answer:two", 1.4, 0]) : track(1.35, ["cs:never", 1.4, 0.5], ["cs:bigger", 1.2, 0], ["cs:multiplied", 1.4, 1]), kx = 300 + 440 * Math.cos(w), ky = 540 - 440 * Math.sin(w);
  set(kv, { d: arrow(300, 540, kx, ky, 20) }); set(kt, { x: 300 + 300 * Math.cos(w) - 60 * Math.sin(w), y: 540 - 300 * Math.sin(w) - 60 - 20 * Math.cos(w), o: w > 1.15 ? 1 : 1 }); set(sh, { d: `M300 540H${kx}` }); $("ip").textContent = fix(6 * Math.cos(w), 1);
  set(T, { o: show("tri", "ml-0.3") }); const bx = 460 + 160 * go("tri:straight", 1.6), by = track(300, ["tri:going", 1.6, 700], ["tri:that", 1.4, 420]), r = go("tri:detour", 1); set(t2, { d: `M160 780L${bx} ${by}L960 780`, o: r }); set(tb, { cx: bx, cy: by, o: r }); $("de").textContent = ((Math.hypot(bx - 160, by - 780) + Math.hypot(960 - bx, by - 780)) / 100).toFixed(1); $("st").textContent = "8.0";
  set(M, { o: show("ml", "quiz-0.4") }); set(tl, { o: go("ml:geometry") });
});''')
# ---------------------------------------------------------------- 2.9
page("2.9-many-dimensions", "Life in many dimensions", "grid:hundred-0.4",
 d(330,"eq","line: 10","grid:hundred","ball-0.3") + d(440,"eq","square: 100","grid:hundred","ball-0.3") + d(550,"eq","cube: 1,000","grid:thousand","ball-0.3") + d(690,"eq","10 dimensions:","empty:ten","ball-0.3") + d(800,"eq",r("10,000,000,000"),"empty:billion","ball-0.3")
 + d(330,"eq","2: 79%","ball:seventy","skin-0.3") + d(440,"eq","3: 52%","ball:fifty","skin-0.3") + d(550,"eq","10: " + r("0.25%"),"ball:quarter","skin-0.3") + d(655,"mid q","how much of the box the ball fills, by dimension","ball:percent","skin-0.3") + d(840,"say",g("the rest is corners"),"corner:corners","skin-0.3")
 + d(330,"mid q","share held by the skin","skin:holds","angle-0.3") + d(410,"eq","3: 27%","skin:twenty","angle-0.3") + d(520,"eq","100: " + r("99.997%"),"skin:nearly","angle-0.3")
 + d(330,"mid q","angle between two random arrows","angle:random","room-0.3") + d(520,"eq","<span id='dm'>2</span> dimensions","angle:plane","room-0.3") + d(630,"say","almost always near 90°","angle:close","room-0.3")
 + d(400,"say","room for many directions","room:leaves","kind-0.3") + d(400,"say","real data fills only a " + g("thin sheet"),"kind:possible","quiz-0.4"),
 [(385,"say","10 boxes a side, 6 dimensions")], [(640,"eq","1,000,000","answer:million")],
 "Mostly empty, mostly corners, mostly right angles", "3.1 A matrix moves space", C + ISO + r'''
const A = add("g", {}), cell = (g, x, y) => add("rect", { x, y, width: 30, height: 30, rx: 4, fill: INK }, g), a1 = add("g", {}, A), a2 = add("g", {}, A), a3 = add("g", {}, A); for (let i = 0; i < 10; i++) cell(a1, 120 + i * 36, 170); const sq = []; for (let j = 0; j < 10; j++) for (let i = 0; i < 10; i++) sq.push([j, cell(a2, 120 + i * 36, 330 + j * 36)]);
const cu = (x, y, z) => [800 + (x - y) * 20, 640 + (x + y - 10) * 10 - z * 24]; for (const [f, m] of [["#22252b", (i, j) => [[i, 10, j], [i + 1, 10, j], [i + 1, 10, j + 1], [i, 10, j + 1]]], ["#4a4e57", (i, j) => [[10, i, j], [10, i + 1, j], [10, i + 1, j + 1], [10, i, j + 1]]], ["#7a7f8a", (i, j) => [[i, j, 10], [i + 1, j, 10], [i + 1, j + 1, 10], [i, j + 1, 10]]]]) for (let i = 0; i < 10; i++) for (let j = 0; j < 10; j++) add("path", { d: "M" + m(i, j).map((p) => cu(...p).join(" ")).join("L") + "Z", fill: f, stroke: "#f4efe4", "stroke-width": 3 }, a3);
const B = add("g", {}), corn = add("path", { d: "M330 110H790V570H330ZM560 110a230 230 0 1 0 0.1 0Z", "fill-rule": "evenodd", fill: GOLD }, B); add("rect", { x: 330, y: 110, width: 460, height: 460, fill: "none", stroke: INK, "stroke-width": 8 }, B); const disc = add("circle", { cx: 560, cy: 340, fill: BLUE }, B);
const vol = (d) => { let v = d % 2 ? 2 : Math.PI; for (let k = d % 2 ? 3 : 4; k <= d; k += 2) v *= (2 * Math.PI) / k; return v / 2 ** d; }; add("line", { x1: 130, x2: 1000, y1: 930, y2: 930, stroke: INK, "stroke-width": 5 }, B);
const bars = [2, 3, 4, 5, 6, 7, 8, 9, 10].map((n, i) => { add("text", { x: 185 + i * 95, y: 985, "text-anchor": "middle", class: "sm q", text: n }, B); return { n, r: add("rect", { x: 150 + i * 95, width: 70, fill: BLUE }, B) }; });
const O = add("g", {}); add("circle", { cx: 560, cy: 540, r: 380, fill: GOLD }, O); const fruit = add("circle", { cx: 560, cy: 540, r: 342, fill: "#f7dfa8" }, O), core = add("circle", { cx: 560, cy: 540, r: 10, fill: INK }, O); add("path", { d: "M560 540H902", stroke: INK, "stroke-width": 5 }, O); add("path", { d: "M902 540H940", stroke: RED, "stroke-width": 16 }, O); add("text", { x: 730, y: 515, "text-anchor": "middle", class: "bare", text: "0.9" }, O); add("text", { x: 985, y: 557, "text-anchor": "middle", class: "red", text: "0.1" }, O);
const N = add("g", {}), X = (v) => 120 + (v / 180) * 880; for (const v of [0, 90, 180]) add("text", { x: X(v), y: 930, "text-anchor": "middle", class: "q", text: `${v}°` }, N); add("line", { x1: 120, x2: 1000, y1: 850, y2: 850, stroke: INK, "stroke-width": 6 }, N); const hill = add("path", { fill: BLUE, "fill-opacity": 0.85 }, N);
const F = add("g", {}), rays = Array.from({ length: 48 }, (_, i) => { const a = (i * 137.508 * Math.PI) / 180, l = 270 + 130 * ((i * 0.618034) % 1); return add("path", { d: arrow(560, 540, 560 + l * Math.cos(a), 540 + l * Math.sin(a), 8), fill: [RED, BLUE, GOLD, INK][i % 4] }, F); });
const Z = add("g", {}); for (const e of [[[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1], [0, 0, 1]], [[1, 0, 0], [1, 0, 1]], [[1, 1, 0], [1, 1, 1]], [[0, 1, 0], [0, 1, 1]]]) add("path", { d: isoPath(e), fill: "none", stroke: PALE, "stroke-width": 5 }, Z);
const surf = (x, y) => [x, y, 0.5 + 0.26 * Math.sin(2 * Math.PI * x) * (0.6 + 0.4 * y)], net = add("g", {}, Z); for (let k = 0; k <= 10; k++) { const s = Array.from({ length: 41 }, (_, i) => i / 40); add("path", { d: isoPath(s.map((v) => surf(v, k / 10))), fill: "none", stroke: GOLD, "stroke-width": 5 }, net); add("path", { d: isoPath(s.map((v) => surf(k / 10, v))), fill: "none", stroke: GOLD, "stroke-width": 5 }, net); }
const faces = Array.from({ length: 30 }, (_, i) => { const [x, y] = iso(...surf((i * 0.618034 + 0.07) % 1, (i * 0.754878 + 0.2) % 1)); return add("circle", { cx: x, cy: y, r: 14, fill: RED }, Z); });
const J = add("g", {}), tens = Array.from({ length: 6 }, (_, i) => add("text", { x: 250 + (i % 3) * 310, y: 460 + Math.floor(i / 3) * 210, "text-anchor": "middle", class: "xl", text: i ? "× 10" : "10" }, J));
lesson((t) => {
  set(A, { o: show(0.1, "ball-0.3") }); set(a1, { o: go(0.5) }); sq.forEach(([j, e]) => set(e, { o: go(`grid:square+${(j * 0.09).toFixed(2)}`, 0.3) })); set(a3, { o: go("grid:cube", 0.8) });
  set(B, { o: show("ball", "skin-0.3") }); set(disc, { r: 230 * go("ball:ball", 0.8) }); set(corn, { o: go("corner:corners") });
  bars.forEach(({ n, r }, i) => { const h = 300 * vol(n) * go(n === 2 ? "ball:seventy" : n === 3 ? "ball:fifty" : `ball:ten+${((i - 2) * 0.12).toFixed(2)}`, 0.6); set(r, { y: 928 - h, height: h, fill: n === 10 ? RED : BLUE }); });
  set(O, { o: show("skin", "angle-0.3") });
  set(N, { o: show("angle", "room-0.3") }); const dim = Math.round(track(Math.log(2), ["angle:thousand-0.3", 3, Math.log(1000)]) * 1e6) / 1e6, dd = Math.exp(dim); $("dm").textContent = Math.round(dd).toLocaleString("en-US");
  let d = "M120 850"; for (let i = 0; i <= 360; i++) { const s = Math.sin((i / 360) * Math.PI); d += `L${X(i / 2).toFixed(1)} ${(850 - 620 * go("angle:every", 0.8) * (s <= 0 ? (dd < 2.001 ? 1 : 0) : Math.exp((dd - 2) * Math.log(s)))).toFixed(1)}`; } set(hill, { d: d + "L1000 850Z" });
  set(F, { o: show("room", "kind-0.3") }); rays.forEach((e, i) => set(e, { o: go(`room:room+${(i * 0.04).toFixed(2)}`, 0.3) }));
  set(Z, { o: show("kind", "quiz-0.4") }); set(net, { o: go("kind:thin", 0.8) }); faces.forEach((e, i) => set(e, { o: go(`kind:faces+${(i * 0.03).toFixed(2)}`, 0.3) }));
  set(J, { o: go("quiz", 0.4) }); tens.forEach((e, i) => set(e, { o: i ? go(`answer:multiplied+${(i * 0.18).toFixed(2)}`, 0.3) : go("quiz:ten") }));
});''')
