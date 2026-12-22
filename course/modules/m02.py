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
