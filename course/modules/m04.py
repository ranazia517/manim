"""Module 4, Matrix decompositions: words and pictures of its ten lessons."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from build import *

STRANG = "Gilbert Strang, MIT 18.06 Linear Algebra (free lectures): https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/"

script("4.1-eigenvectors", title="Eigenvectors and eigenvalues", yt="Eigenvectors: The Arrows That Refuse to Turn | ML Math 4.1",
 about="A matrix pushes every arrow in the plane, and most of them get knocked off their line. A few do not turn at all: they only stretch or shrink. This lesson finds those arrows for one matrix, shows where the determinant equation comes from, and ends with the eigenvector behind Google's first ranking of web pages.",
 learn=["What an eigenvector is, and what its eigenvalue says", "How to read Av = λv", "Why eigenvalues solve det(A − λI) = 0", "Why a rotation has no real eigenvectors", "How PageRank uses an eigenvector"],
 refs=[MML + " (chapter 4.2)", STRANG + " (lecture 21)", "Brin and Page, The Anatomy of a Large-Scale Hypertextual Web Search Engine: https://research.google/pubs/the-anatomy-of-a-large-scale-hypertextual-web-search-engine/"], tags=["eigenvectors", "eigenvalues", "characteristic polynomial", "pagerank"],
 lines=[
 ("push","A matrix moves every point of the plane. Watch the grid.",1.4,"A matrix moves the plane"),
 ("turn","Most arrows get knocked off their line. This one turns.",.9),
 ("stay","But this one does not turn. It only stretches, to twice its length.",1,"The arrows that do not turn"),
 ("name","An arrow that stays on its own line is an eigenvector. The stretch, two, is its eigenvalue.",.9),
 ("other","There is a second one. It stays on its line too, but it shrinks to half.",1),
 ("eq","In symbols, A times v equals lambda times v. Along this line, the whole matrix acts like a single number.",.9,"A v equals lambda v"),
 ("find","How do you find lambda? Move everything to one side. A minus lambda I has to send v to zero.",.8,"How to find them"),
 ("det","Only a matrix that squashes the plane flat can do that. So its determinant must be zero.",.8),
 ("poly","Here, that gives lambda squared, minus two and a half lambda, plus one, equals zero. The answers are two, and one half.",1),
 ("none","Some matrices have no such arrow. A quarter turn knocks every arrow off its line.",1,"When there are none"),
 ("rank","Google's first ranking of web pages was an eigenvector. Let a crowd of surfers follow links, again and again. The crowd settles, and the busiest pages come out on top.",.9,"Google's eigenvector"),
 ("quiz","Your turn. This matrix doubles across, and triples up. What is the eigenvalue of the arrow pointing straight up?",4,"Your turn"),
 ("answer","Three. The arrow stays on its line, three times as long.",.8),
 ("end","An eigenvector stays on its line. Its eigenvalue is the stretch.",1)])
script("4.2-diagonalisation", title="Diagonalisation and matrix powers", yt="Matrix Powers Made Easy: Diagonalisation | ML Math 4.2",
 about="People move between a city and its suburbs every year. Where do they end up after ten years, or a hundred? Instead of multiplying by the same matrix over and over, this lesson splits the start into two eigenvectors, so every year becomes one easy multiplication.",
 learn=["How to write a vector as a mix of eigenvectors", "Why powers of a matrix become powers of numbers", "How to read A = VΛV⁻¹", "Which matrices cannot be diagonalised", "Why repeated layers make signals explode or vanish"],
 refs=[MML + " (chapter 4.4)", STRANG + " (lectures 22 and 24)", "Pascanu, Mikolov and Bengio, On the difficulty of training recurrent neural networks: https://arxiv.org/abs/1211.5063"], tags=["diagonalization", "matrix powers", "markov chain", "vanishing gradients"],
 lines=[
 ("city","Three hundred thousand people live in a city. The suburbs are still empty.",.6,"The city and the suburbs"),
 ("move","Every year, one in ten city people moves out, and two in ten suburb people move back in.",.8),
 ("matrix","One matrix carries everyone forward by a year. For ten years, you could multiply ten times.",1),
 ("eig","Or you could look for its eigenvectors. There are two. Two, one keeps its size. One, minus one gets multiplied by point seven.",.9,"Split into eigenvectors"),
 ("split","Now split the start into those two directions. This much of the first, plus this much of the second.",.9),
 ("each","From here, every year is easy. The red piece stays. The blue piece shrinks by the same factor each time.",2.2,"Every year is easy"),
 ("power","After ten years, the blue piece is point seven to the power ten. Less than three hundredths. Almost gone.",.9),
 ("settle","So the city settles at two hundred thousand, and the suburbs at one hundred thousand.",1),
 ("formula","This is diagonalisation. Switch to the eigenvector axes, stretch along each one, and switch back.",.9,"The formula"),
 ("cancel","Do it twice, and the middle cancels. So a power of A only needs powers of its eigenvalues.",1),
 ("warn","It does not always work. This shear has only one eigenvector direction, and you need two.",.9,"When it fails"),
 ("ml","In a neural network that repeats one matrix, this matters. Eigenvalues above one explode. Below one, they vanish.",.9,"Why ML cares"),
 ("quiz","Your turn. An eigenvalue is two. How much does its direction stretch after five steps?",4,"Your turn"),
 ("answer","Two to the power five. Thirty two times.",.8),
 ("end","Along its eigenvectors, a matrix power is just a number power.",1)])
script("4.3-spectral-theorem", title="The spectral theorem", yt="Why Symmetric Matrices Are So Nice: The Spectral Theorem | ML Math 4.3",
 about="Most matrices have eigenvectors at odd angles, or none at all. Symmetric matrices always have a full set, and they always meet at right angles. This lesson shows it on one ellipse, gives the short reason why, and explains the turn, stretch, turn back recipe behind principal component analysis.",
 learn=["What makes a matrix symmetric", "What the spectral theorem promises", "Why the eigenvectors are perpendicular", "How to read S = QΛQᵀ", "Why covariance matrices make PCA work"],
 refs=[MML + " (chapters 4.2, 4.4 and 10)", STRANG + " (lecture 25)"], tags=["spectral theorem", "symmetric matrix", "orthogonal eigenvectors", "pca"],
 lines=[
 ("circle","Push a circle through a matrix, and it comes out as an ellipse.",.8,"Circle in, ellipse out"),
 ("odd","For most matrices, the eigenvectors sit at some odd angle, and miss the axes of the ellipse.",1),
 ("sym","Now try this one: two, one, one, two. Flip it across its diagonal, and nothing changes. It is symmetric.",.9,"Symmetric matrices"),
 ("perp","Its eigenvectors meet at a right angle. And they lie exactly along the axes of the ellipse.",.9),
 ("nums","This way it stretches by three. The other way, by one.",.9),
 ("thm","That is no accident. The spectral theorem says every symmetric matrix has real eigenvalues, and a full set of perpendicular eigenvectors.",1,"The spectral theorem"),
 ("why","Why perpendicular? In a dot product, a symmetric matrix can act on either arrow, and the answer is the same.",.7,"Why a right angle"),
 ("so","Act on u, and you get three times u dot v. Act on v, and you get one times u dot v. Both can only be true if u dot v is zero.",1),
 ("turn","So a symmetric matrix does three simple things. Turn. Stretch along the axes. Turn back.",1.3,"Turn, stretch, turn back"),
 ("q","We write it Q, lambda, Q transpose. Q is a pure turn, so undoing it is free: just transpose.",.9),
 ("pca","Here is why it matters. The covariance matrix of your data is symmetric. Its eigenvectors point along the directions where the data spreads most. That is the idea behind P C A.",.9,"Why ML cares"),
 ("quiz","Your turn. Does this matrix have perpendicular eigenvectors?",4,"Your turn"),
 ("answer","Yes. Five matches five, so it is symmetric. No calculation needed.",.8),
 ("end","Symmetric means perpendicular eigenvectors, every time.",1)])
script("4.4-quadratic-forms", title="Quadratic forms and positive definite matrices", yt="Bowls, Saddles and Ridges: Positive Definite Matrices | ML Math 4.4",
 about="Put an arrow on both sides of a symmetric matrix and you get one number. Use it as a height, and every symmetric matrix becomes a landscape: a bowl, a saddle, a valley or a ridge. The eigenvalues tell you which one, and that is how we know what kind of flat point training has reached.",
 learn=["What the quadratic form xᵀSx is", "How eigenvalues decide the shape of the landscape", "What positive definite and semidefinite mean", "Why AᵀA is never negative", "Minimum or saddle: reading a flat point in training"],
 refs=[MML + " (chapters 3.2 and 4)", GBC + " (chapters 2.7 and 4.3)", "Dauphin et al., Identifying and attacking the saddle point problem in high-dimensional non-convex optimization: https://arxiv.org/abs/1406.2572"], tags=["quadratic form", "positive definite matrix", "saddle point", "hessian"],
 lines=[
 ("num","Take an arrow. Push it through a symmetric matrix, then dot the result with the arrow you started with. Out comes one number: six.",.8,"One number from an arrow"),
 ("land","Do that for every arrow, and use the number as a height. The matrix has become a landscape.",1.2,"The landscape"),
 ("bowl","This one is a bowl. Whichever way you walk from the centre, you go up.",.9),
 ("cut","Slice it along the eigenvectors. Each slice is a plain parabola. The eigenvalues, three and one, say how steep it is.",1),
 ("pd","When every eigenvalue is positive, you always get a bowl. We call the matrix positive definite.",.9,"Positive definite"),
 ("saddle","Make one eigenvalue negative, and the bowl turns into a saddle. Up one way, down the other.",1.1,"Saddles, valleys and ridges"),
 ("valley","Make it exactly zero, and you get a valley with a flat floor. That is called positive semidefinite.",.9),
 ("ridge","Turn the valley upside down, and it is a ridge.",1),
 ("gram","One fact worth keeping: A transpose times A can never dip below zero. Its height is the squared length of A x.",.9,"Why A transpose A is safe"),
 ("train","When training reaches a flat point, the loss around it can look like one of these. In a bowl, you have arrived. On a saddle, one nudge, and you roll on down.",1.2,"Why ML cares"),
 ("quiz","Your turn. The eigenvalues are four and minus one. Which landscape is it?",4,"Your turn"),
 ("answer","A saddle. One way up, one way down.",.8),
 ("end","The signs of the eigenvalues are the shape of the landscape.",1)])
script("4.5-lu-cholesky-qr", title="LU, Cholesky and QR", yt="LU, Cholesky and QR: Splitting a Hard Matrix Into Easy Ones | ML Math 4.5",
 about="Computers rarely invert a matrix. They split it into easy pieces first. This lesson solves two equations with LU, turns the pieces into mirror images with Cholesky and uses them to shape random data, then builds right angles with QR.",
 learn=["Why triangular systems are easy", "How elimination gives A = LU", "Cholesky as a square root for positive definite matrices", "QR: straightening the columns with shadows", "Which one to reach for"],
 refs=[STRANG + " (lectures 4 and 17)", MML + " (chapters 3.8 and 4.3)", "Boyd and Vandenberghe, Introduction to Applied Linear Algebra (free PDF, chapters 10 to 12): https://web.stanford.edu/~boyd/vmls/"], tags=["lu decomposition", "cholesky decomposition", "qr decomposition", "gram schmidt"],
 lines=[
 ("two","Two equations, two unknowns, all tangled together.",.6,"Untangling two equations"),
 ("elim","Take half of the first row away from the second. Now the last row has only y in it.",.9),
 ("back","So y is two. Put that into the row above, and x is one. A triangle of numbers is easy to solve.",.9),
 ("lu","Keep that one half in a second triangle, and nothing is lost. A equals L times U. Lower, times upper.",.9,"LU"),
 ("reuse","If the right side changes, you keep the same two triangles. Two quick sweeps, and you are done.",.9),
 ("chol","This matrix is symmetric and positive definite. So the two triangles can be mirror images: L times L transpose. That is Cholesky. It works like a square root.",1,"Cholesky"),
 ("cloud","It has a lovely use. Take a round cloud of random dots. Multiply each one by L, and the cloud takes the shape you asked for.",1.4),
 ("qr","The third split is about right angles. Here are the two columns of a matrix.",.6,"QR"),
 ("shadow","Keep the direction of the first. Take the second, and remove its shadow on the first. What is left stands at a right angle.",1),
 ("q","Q holds the clean directions. R is a triangle that remembers how to rebuild the originals.",.9),
 ("use","So use LU for a general square system, Cholesky when it is symmetric and positive definite, and QR for fitting data.",.9,"Which one to use"),
 ("quiz","Your turn. Two x plus y is seven, and three y is nine. What is x?",4.5,"Your turn"),
 ("answer","Start at the bottom. y is three, so two x is four, and x is two.",.8),
 ("end","Split a hard matrix into easy ones, then solve in steps.",1)])
script("4.6-svd", title="Singular value decomposition", yt="SVD: Every Matrix Is a Turn, a Stretch and a Turn | ML Math 4.6",
 about="Eigenvectors only work for some matrices. The singular value decomposition works for all of them. This lesson takes one messy looking matrix apart into a turn, a stretch and another turn, then shows where the pieces come from and what they say about rank.",
 learn=["How to read A = UΣVᵀ as three simple moves", "What singular values are", "The two perpendicular arrows that stay perpendicular", "How the SVD handles rectangular matrices", "How AᵀA gives you V and the singular values"],
 refs=[MML + " (chapter 4.5)", STRANG + " (lecture 29)", GBC + " (chapter 2.8)"], tags=["svd", "singular value decomposition", "singular values", "rank of a matrix"],
 lines=[
 ("mess","This matrix seems to do everything at once. It turns, it slants, it stretches.",1.2,"One messy matrix"),
 ("secret","But underneath, it makes just three simple moves.",.8),
 ("one","First, a turn.",1.2,"Turn, stretch, turn"),
 ("two","Then a stretch along the axes. More than three times this way, and just over one time that way.",1),
 ("three","Then another turn.",1.2),
 ("same","Exactly the same place as before.",.9),
 ("name","This is the singular value decomposition: U, sigma, V transpose. Read it from right to left. Turn, stretch, turn.",.9,"The formula"),
 ("sigma","The stretches are called singular values. They are never negative, and we list the biggest first.",.9),
 ("arrows","Look at it another way. Two arrows go in at a right angle, and they come out still at a right angle. Every matrix has such a set.",1,"Right angles in, right angles out"),
 ("rect","It even works when the matrix is not square. This one takes three numbers in, and gives two out.",1,"Any shape of matrix"),
 ("find","Where do the pieces come from? A transpose A is symmetric, so it has perpendicular eigenvectors. Those are the columns of V. The square roots of its eigenvalues are the singular values.",1,"Where the pieces come from"),
 ("ml","Count the singular values that are not zero, and you have the rank: how many directions really survive.",.9,"Reading the rank"),
 ("quiz","Your turn. The singular values are three and zero. What does the circle become?",4,"Your turn"),
 ("answer","A flat line. One direction is gone, so the rank is one.",.8),
 ("end","Every matrix is a turn, a stretch, and a turn.",1)])
script("4.7-low-rank", title="Low-rank approximation", yt="How to Compress a Picture With Math: Low-Rank Approximation | ML Math 4.7",
 about="A picture is a matrix of brightness numbers, and the singular value decomposition slices it into layers, strongest first. Keep the first few and throw the rest away, and the picture is still there. This lesson compresses one picture, says why no other method of that rank can do better, and shows the same idea shrinking the training of language models.",
 learn=["What a rank one matrix looks like", "How the SVD writes a matrix as a sum of layers", "How many numbers a rank k picture needs", "What the Eckart-Young theorem promises", "How LoRA uses low rank to adapt large models"],
 refs=[MML + " (chapter 4.6)", STRANG + " (lecture 29)", "Hu et al., LoRA: Low-Rank Adaptation of Large Language Models: https://arxiv.org/abs/2106.09685"], tags=["low rank approximation", "image compression", "eckart young", "lora"],
 lines=[
 ("pic","To a computer, this picture is a matrix. One hundred and twenty eight rows and columns of brightness. More than sixteen thousand numbers.",.9,"A picture is a matrix"),
 ("simple","The simplest kind of picture is one column times one row. Every row is the same pattern, only brighter or darker. That is rank one.",1,"Rank one"),
 ("sum","The singular value decomposition writes any picture as a sum of layers like that, strongest first.",.9,"A sum of layers"),
 ("layone","Keep one layer, and you get stripes.",.9),
 ("five","Keep five, and shapes appear.",.9),
 ("twenty","Keep twenty, and it is hard to see what is missing.",1),
 ("count","Each layer costs one column, one row, and one strength. Twenty layers take about five thousand numbers. Less than a third.",1,"What it costs"),
 ("bars","This works because the singular values drop quickly. The first few carry nearly all of the picture.",1),
 ("best","And you cannot do better. The Eckart Young theorem says that no other matrix of that rank gets closer to the original.",.9,"The best you can do"),
 ("lora","Language models use the same trick. To adapt a huge table of weights, a method called LoRA learns only a tall thin table, and a short wide one.",.7,"Why ML cares"),
 ("save","For a thousand by a thousand table at rank eight, that is sixteen thousand numbers in place of a million.",.9),
 ("quiz","Your turn. A picture has one hundred rows and one hundred columns. How many numbers do you store for one layer?",4.5,"Your turn"),
 ("answer","Two hundred and one. One column, one row, and one strength.",.8),
 ("end","Keep the strongest layers, and let the rest go.",1)])
script("4.8-pseudoinverse-and-norms", title="Pseudoinverse and matrix norms", yt="How Big Is a Matrix? Norms, Pseudoinverse and Condition Number | ML Math 4.8",
 about="Once you know the singular values of a matrix, you can answer three practical questions. How do I undo it, even when it cannot be fully undone? How big is it? And how much should I trust the answer it gives me? This lesson works through all three with one ellipse.",
 learn=["How to invert a matrix with its singular values", "What the pseudoinverse does when a direction is lost", "Why the pseudoinverse gives least squares", "Spectral, Frobenius and nuclear norms", "What the condition number warns you about"],
 refs=[MML + " (chapters 4.5 and 4.6)", GBC + " (chapters 2.5, 2.9 and 4.2)", "Boyd and Vandenberghe, Introduction to Applied Linear Algebra (free PDF, chapters 11 and 12): https://web.stanford.edu/~boyd/vmls/"], tags=["pseudoinverse", "matrix norm", "frobenius norm", "condition number"],
 lines=[
 ("undo","This matrix stretches one way by four, and the other way by two. To undo it, shrink by the same amounts: a quarter, and a half.",1.1,"Undoing a matrix"),
 ("flat","But what if it crushes one direction to nothing? What is lost stays lost. There is no inverse.",.9,"The pseudoinverse"),
 ("pinv","The pseudoinverse does the best it can. Flip every singular value that is not zero, and leave the zeros alone.",.9),
 ("fit","You have met it already. Too many dots for one line? The pseudoinverse gives the line with the smallest squared error.",1),
 ("size","Next question. How big is a matrix? There are three common answers, and all of them use the singular values.",.7,"Three ways to measure size"),
 ("spec","The spectral norm is the longest stretch. Four.",.8),
 ("frob","The Frobenius norm squares them, adds, and takes the root. About four and a half. Squaring every entry gives the same answer.",.9),
 ("nuc","The nuclear norm just adds them up. Six. Keep it small, and the matrix is pushed toward low rank.",.9),
 ("cond","Last question. Can you trust the answer? Divide the biggest singular value by the smallest. That is the condition number. Here it is two, which is healthy.",.9,"The condition number"),
 ("bad","When it is huge, the equations are nearly parallel. Nudge one line a tiny bit, and the answer jumps far away.",1.6),
 ("quiz","Your turn. The singular values are three and four. What is the Frobenius norm?",4.5,"Your turn"),
 ("answer","Nine plus sixteen is twenty five. The root is five.",.8),
 ("end","Singular values tell you how to undo a matrix, how big it is, and how far to trust it.",1)])
script("4.9-nmf-and-tensors", title="Non-negative and tensor factorisation", yt="Finding Hidden Parts: NMF, CP and Tucker | ML Math 4.9",
 about="A table of shopping baskets hides a few simple habits. Split the table into two thin tables with no negative numbers and the habits appear. This lesson does that by hand, then stacks tables into a block, a tensor, and takes it apart in two ways: CP and Tucker.",
 learn=["What non-negative matrix factorisation finds", "Why parts that only add are easy to read", "What a tensor is", "How CP and Tucker split a tensor", "How many numbers a factorisation saves"],
 refs=["Lee and Seung, Learning the parts of objects by non-negative matrix factorization: https://www.nature.com/articles/44565", "Kolda and Bader, Tensor Decompositions and Applications: https://www.kolda.net/publication/TensorReview.pdf", GBC + " (chapter 2)"], tags=["nmf", "tensor decomposition", "cp decomposition", "tucker decomposition"],
 lines=[
 ("table","Five shoppers, six groceries. Each number says how many they bought.",.8,"A table of baskets"),
 ("hidden","Behind this table, there are only two habits: breakfast, and pasta night.",.8),
 ("split","So split it into two thin tables. One says how much of each habit a shopper has. The other says what each habit buys.",1.1,"Splitting the table"),
 ("check","Take the last shopper. One breakfast, plus one pasta night, gives back the whole basket.",1.2),
 ("nonneg","Nothing here is below zero. Parts can only add up. They never cancel. That is why you can read them.",.8,"Parts that only add"),
 ("nmf","This is non-negative matrix factorisation. On photos of faces, it finds noses and eyes. On documents, it finds topics.",.9),
 ("tensor","Now keep a new table every week, and stack them up. A block of numbers like this is called a tensor.",1,"From tables to tensors"),
 ("cp","How do you split a block? One way is called CP. Each piece is one list of shoppers, times one list of groceries, times one list of weeks. Add up a few pieces.",1,"CP"),
 ("tucker","The other way is called Tucker. It keeps a small block in the middle, with one thin table for each side. The small block says how the habits mix.",1,"Tucker"),
 ("save","It saves a lot. A block of one hundred, by one hundred, by one hundred holds a million numbers. Ten CP pieces need only three thousand.",.9,"What it saves"),
 ("quiz","Your turn. A new shopper has three breakfasts, and no pasta nights. One breakfast buys three cereals. How many cereals?",4,"Your turn"),
 ("answer","Three times three. Nine.",.8),
 ("end","Behind a big table, look for a few simple parts that add up.",1)])
script("4.10-useful-identities", title="Useful identities", yt="Three Matrix Shortcuts: Schur, Woodbury, Kronecker | ML Math 4.10",
 about="Expert papers lean on a few matrix identities to avoid enormous calculations. This lesson shows what three of them are for: the Schur complement clears one block out of the way, the Woodbury identity updates an inverse instead of redoing it, and the Kronecker product builds a huge matrix out of two small ones.",
 learn=["What the Schur complement is, and where it appears", "How it gives the leftover uncertainty in a Gaussian", "How the Woodbury identity updates an inverse", "What a Kronecker product looks like", "Why its inverse is cheap"],
 refs=["Petersen and Pedersen, The Matrix Cookbook: https://www.math.uwaterloo.ca/~hwolkowi/matrixcookbook.pdf", MML + " (chapter 6.5, conditioning a Gaussian)", "Martens and Grosse, Optimizing Neural Networks with Kronecker-factored Approximate Curvature: https://arxiv.org/abs/1503.05671"], tags=["schur complement", "woodbury identity", "kronecker product", "matrix cookbook"],
 lines=[
 ("intro","Inverting a big matrix is slow. Here are three shortcuts that experts use to avoid it.",.7,"Three shortcuts"),
 ("block","First, cut the matrix into blocks. Now do elimination, but with whole blocks instead of numbers.",.9,"The Schur complement"),
 ("schur","The corner that is left is D, minus C, A inverse, B. It is called the Schur complement.",.9),
 ("small","Try it with plain numbers. Four, two, two, five. Five, minus two times a quarter times two, leaves four.",1),
 ("gauss","It has a meaning. Before you know x, the variance of y is five. Once you know x, only four is left.",1.1),
 ("wood","Second shortcut. You have already inverted a big matrix, and then it changes a little. Do you have to start again?",.7,"The Woodbury identity"),
 ("update","No. The Woodbury identity says: keep the old inverse, and subtract a small correction.",.9),
 ("cost","If the change has rank two, you only invert a two by two matrix. Even when the big one is a thousand by a thousand.",1),
 ("kron","Third, the Kronecker product. Take a small matrix. Replace every entry with a whole copy of another matrix, multiplied by that entry.",1.3,"The Kronecker product"),
 ("fractal","Do it again and again, and a tiny pattern grows into a huge one.",1.3),
 ("inv","To invert the huge matrix, just invert the small ones. Some optimisers use this to handle the curvature of a neural network.",.9),
 ("quiz","Your turn. A is two by two, and B is three by three. How big is their Kronecker product?",4.5,"Your turn"),
 ("answer","Six by six. Every entry of A became a three by three block.",.8),
 ("end","Do not fight the big matrix. Find the small one hiding inside it.",1)])

# ---------------------------------------------------------------- pictures
def mx(rows, style=""):
    """A matrix in brackets, for the right column."""
    return (f"<span class='mx' style='grid-template-columns:repeat({len(rows[0])},auto);{style}'>"
            + "".join(f"<span>{c}</span>" for r in rows for c in r) + "</span>")


CSS = """
.mx { display: inline-grid; position: relative; vertical-align: middle; gap: 0 0.42em; padding: 0 0.3em; margin: 0 0.06em; line-height: 1.08; text-align: center; }
.mx::before, .mx::after { content: ""; position: absolute; top: 4px; bottom: -2px; width: 14px; border: 5px solid; }
.mx::before { left: 0; border-right: 0; } .mx::after { right: 0; border-left: 0; }
#art text.tiny { font-size: 38px; }
"""
RED, BLUE, OCHRE = (lambda s: f"<span class='red'>{s}</span>"), (lambda s: f"<span class='blue'>{s}</span>"), (lambda s: f"<span class='shade'>{s}</span>")
T = "<sup>T</sup>"
INV = "<sup>−1</sup>"
OX = "<span style='font-size:.5em;vertical-align:.16em;margin:0 .1em'>⊗</span>"

# Drawing functions this module's lessons share.
KIT = r'''
const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b", PAPER = "#f4efe4", RULE = "#d9d1c0";
const I2 = [[1, 0], [0, 1]], mix = (A, B, s) => A.map((r, i) => r.map((v, j) => v + (B[i][j] - v) * s));
const mm = (A, B) => A.map((r) => B[0].map((_, j) => r.reduce((s, v, k) => s + v * B[k][j], 0)));
const ap = (M, [x, y]) => [M[0][0] * x + M[0][1] * y, M[1][0] * x + M[1][1] * y];
const rot = (d) => [[Math.cos(d * R), -Math.sin(d * R)], [Math.sin(d * R), Math.cos(d * R)]], diag = (a, b) => [[a, 0], [0, b]];
const poly = (pts, end = "") => "M" + pts.map(([x, y]) => `${x.toFixed(2)} ${y.toFixed(2)}`).join("L") + end;
add("path", { d: "M95 75H1025V1005H95Z" }, add("clipPath", { id: "frame" }));
// A plane whose drawings stay inside its frame.
const world = (r, o = {}) => {
  const g = add("g", {}), P = plane({ x: o.x || [-r, r], y: o.y || [-r, r], parent: g }), c = add("g", { "clip-path": "url(#frame)" }, g);
  return { g, c, X: P.X, Y: P.Y, path: P.path, to: (v) => [P.X(v[0]), P.Y(v[1])] };
};
// The grid after a matrix has moved it.
const warp = (W, col = BLUE, n = 9) => {
  const e = add("path", { fill: "none", stroke: col, "stroke-width": 3.5, "stroke-opacity": 0.45 }, W.c);
  return (M, o = 1) => { let d = ""; for (let i = -n; i <= n; i++) d += poly([[i, -n], [i, n]].map((v) => W.to(ap(M, v)))) + poly([[-n, i], [n, i]].map((v) => W.to(ap(M, v)))); set(e, { d, o, "stroke-width": 3.5 + 9 * Math.max(0, 1 - Math.abs(M[0][0] * M[1][1] - M[0][1] * M[1][0]) / 0.06) }); };
};
const vec = (W, col, w = 13) => { const e = add("path", { fill: col }, W.c); return (v, o = 1, from = [0, 0]) => set(e, { d: arrow(...W.to(from), ...W.to(v), w), o }); };
const ray = (W, col, w = 5) => { const e = add("line", { stroke: col, "stroke-width": w, "stroke-dasharray": "4 15", "stroke-linecap": "round" }, W.c); return ([x, y], o = 1) => { const k = 20 / Math.hypot(x, y), a = W.to([-x * k, -y * k]), b = W.to([x * k, y * k]); set(e, { x1: a[0], y1: a[1], x2: b[0], y2: b[1], o }); }; };
// A circle after a matrix has moved it.
const loop = (W, col, w = 9, fill = "none") => { const e = add("path", { fill, "fill-opacity": 0.13, stroke: col, "stroke-width": w, "stroke-linejoin": "round" }, W.c); return (M, o = 1, r = 1) => set(e, { d: poly(Array.from({ length: 97 }, (_, i) => W.to(ap(M, [r * Math.cos(i * 3.75 * R), r * Math.sin(i * 3.75 * R)]))), "Z"), o }); };
const word = (g, cls = "", anchor = "middle") => { const e = add("text", { class: cls, "text-anchor": anchor }, g); return (x, y, text, o = 1) => set(e, { x, y, text, o }); };
// A matrix of numbers in brackets: x, y is its top left corner, s the size of a cell.
const mat = (g, x, y, s, rows, cls = "lg", w = s) => {
  const n = rows.length, m = rows[0].length, box = add("g", {}, g);
  add("path", { d: `M${x + 22} ${y}H${x}V${y + n * s}H${x + 22}M${x + m * w - 22} ${y}H${x + m * w}V${y + n * s}H${x + m * w - 22}`, fill: "none", stroke: INK, "stroke-width": 6 }, box);
  return { box, t: rows.map((r, i) => r.map((v, j) => add("text", { x: x + (j + 0.5) * w, y: y + (i + 0.5) * s + 27, "text-anchor": "middle", class: cls, text: v }, box))) };
};
// Filled tiles, with a number in each if given.
const tiles = (g, x, y, s, rows, fill, cls = "on") => rows.map((r, i) => r.map((v, j) => {
  const c = add("g", {}, g), e = add("rect", { x: x + j * s + 3, y: y + i * s + 3, width: s - 6, height: s - 6, rx: Math.min(8, s / 8), fill: typeof fill === "function" ? fill(v, i, j) : fill }, c);
  return { c, e, t: add("text", { x: x + (j + 0.5) * s, y: y + (i + 0.5) * s + 18, "text-anchor": "middle", class: v === 0 ? cls.replace("on", "bare q") : cls, text: v }, c) };
}));
// The sign for a Kronecker product.
const ox = (g, x, y, r = 34) => add("path", { d: `M${x - r} ${y}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0M${x - r / 2} ${y - r / 2}l${r} ${r}M${x + r / 2} ${y - r / 2}l${-r} ${r}`, fill: "none", stroke: INK, "stroke-width": 6 }, g);
const block = (g, x, y, w, h, col, text = "", cls = "lg on") => { const b = add("g", {}, g); add("rect", { x, y, width: w, height: h, rx: 6, fill: col }, b); if (text) add("text", { x: x + w / 2, y: y + h / 2 + 26, "text-anchor": "middle", class: cls, "font-style": "italic", text }, b); return b; };
// Random dots that are the same every time.
const dice = (n, seed = 7) => { let s = seed; const u = () => (s = (s * 48271) % 2147483647) / 2147483647; for (let i = 0; i < 9; i++) u(); return Array.from({ length: n }, () => { const a = Math.sqrt(-2 * Math.log(u())), b = 2 * Math.PI * u(); return [a * Math.cos(b), a * Math.sin(b)]; }); };
'''


def draw(slug, title, first, side, quiz, answer, end, nxt, js, css=""):
    page(slug, title, first, side, quiz, answer, end, nxt, KIT + js, css=CSS + css)


# ---------------------------------------------------------------- 4.1
draw("4.1-eigenvectors", "Eigenvectors and eigenvalues", "turn-0.2",
 d(330,"eq","<i>A</i> = " + mx([["1.5","1"],["0.5","1"]]),"turn","eq-0.3")
 + d(590,"say","off its line","turn:one","stay-0.3") + d(590,"say",RED("same line, 2× as long"),"stay:only","name-0.3","white-space:nowrap")
 + d(590,"say",RED("eigenvector"),"name:eigenvector","eq-0.3") + d(680,"say",RED("eigenvalue 2"),"name:eigenvalue","eq-0.3")
 + d(800,"say",BLUE("eigenvalue ½"),"other:shrinks","eq-0.3")
 + d(330,"big","<i>A</i>" + RED("<i>v</i>") + " = <i>λ</i>" + RED("<i>v</i>"),"eq:a","find-0.3") + d(560,"say","on this line, the matrix is one number","eq:whole","find-0.3")
 + d(300,"eq","(<i>A</i> − <i>λI</i> )<i>v</i> = 0","find:move","none-0.3") + d(420,"eq","det(<i>A</i> − <i>λI</i> ) = 0","det:determinant","none-0.3") + d(540,"mid","<i>λ</i><sup>2</sup> − 2.5<i>λ</i> + 1 = 0","poly:lambda","none-0.3")
 + d(680,"eq","<i>λ</i> = <span class='shade' id='lam'></span>","find:minus","none-0.3") + d(800,"mid q","det = <span id='dt'></span>","det:determinant","none-0.3")
 + d(330,"eq",mx([["0","−1"],["1","0"]]),"none","rank-0.3") + d(590,"say","every arrow turns: no real eigenvectors","none:knocks","rank-0.3")
 + d(330,"say","PageRank","rank","quiz-0.4") + d(440,"mid","links = the matrix","rank:links","quiz-0.4") + d(520,"mid",RED("the settled crowd = an eigenvector"),"rank:settles","quiz-0.4"),
 [(380,"eq",mx([["2","0"],["0","3"]]))], [(660,"big","3","answer")],
 "An eigenvector stays on its line. Its eigenvalue is the stretch", "4.2 Diagonalisation and matrix powers", r'''
const A = [[1.5, 1], [0.5, 1]], W = world(5), grid = warp(W);
const r1 = ray(W, RED), r2 = ray(W, BLUE), r0 = ray(W, INK);
const a0 = vec(W, INK), a1 = vec(W, RED), a2 = vec(W, BLUE);
const lost = vec(W, "#9a968c", 9), n1 = word(W.g, "red"), n2 = word(W.g, "blue");
// Four web pages and their links.
const N = add("g", {}), at4 = [[250, 300], [820, 250], [560, 600], [240, 860]], links = [[0, 1], [0, 2], [1, 2], [2, 0], [3, 2]], out = [2, 1, 1, 1];
const steps = [[0.25, 0.25, 0.25, 0.25]];
for (let k = 0; k < 30; k++) { const p = steps[k], q = [0.0375, 0.0375, 0.0375, 0.0375]; links.forEach(([a, b]) => (q[b] += (0.85 * p[a]) / out[a])); steps.push(q); }
const wires = links.map(() => add("path", { fill: "#9a968c" }, N)), walkers = links.flatMap((l, i) => [0, 1, 2].map((k) => [l, k / 3 + i * 0.13, add("circle", { r: 11, fill: GOLD }, N)]));
const hubs = at4.map(([x, y]) => add("circle", { cx: x, cy: y, fill: RED }, N)), share = at4.map(([x, y]) => add("text", { x, y: y + 17, "text-anchor": "middle", class: "on" }, N));
lesson((t) => {
  const q = t > at("quiz-0.4"), B = q ? diag(2, 3) : A;
  const s = track(0, ["push:moves", 1.8, 1], ["turn-0.4", 0.5, 0], ["turn:this", 1.3, 1], ["stay-0.5", 0.5, 0], ["stay:only", 1.5, 1], ["other-0.5", 0.5, 0], ["other:shrinks", 1.3, 1], ["eq-0.4", 0.5, 0], ["eq:whole", 1.6, 1], ["quiz-0.6", 0.1, 0], ["answer", 1.5, 1]);
  const lam = track(0, ["det:squashes", 1.6, 0.5], ["poly:minus#1", 3.4, 2]), hunt = show("find", "none-0.7", 0.5);
  const spin = 90 * track(0, ["none:quarter", 1.6, 1]), noneO = show("none", "rank-0.3");
  let M = mix(I2, B, s);
  if (t > at("find") && t < at("none-0.2")) M = [[1.5 - lam, 1], [0.5, 1 - lam]];
  if (t > at("none-0.2") && !q) M = rot(spin);
  grid(M);
  set(W.g, { o: 1 - show("rank-0.3", "quiz-0.6") });
  // The arrow that turns, the two that do not.
  const o0 = show("turn", "stay-0.4"); r0([0, 1], o0); a0(ap(M, [0, 2]), Math.max(o0, noneO)); lost([0, 2], Math.max(o0, noneO) * 0.6);
  const o1 = show("stay", "find-0.3") + hunt, o2 = show("other", "eq-0.4") + hunt;
  r1(q ? [0, 1] : noneO ? [2, 1] : [2, 1], o1 + go("quiz:arrow", 0.4)); r2([1, -1], o2);
  a1(ap(M, q ? [0, 1] : noneO ? [2, 0] : [2, 1]), o1 + noneO + go("quiz:arrow", 0.4)); a2(ap(M, noneO ? [-1.5, -1.5] : [2, -2]), o2 + noneO);
  n1(W.X(3.4), W.Y(2.35), "×2", show("name:stretch", "eq-0.3")); n2(W.X(2.3), W.Y(-1.4), "×½", show("other:shrinks+0.8", "eq-0.3"));
  $("lam").textContent = fix(lam, 2); $("dt").textContent = fix(lam * lam - 2.5 * lam + 1, 2);
  set(N, { o: show("rank", "quiz-0.5") });
  const k = clamp(line("rank:follow", at("rank:busiest") - at("rank:follow"))) * 12, f = Math.floor(k), p = steps[f].map((v, i) => v + (steps[f + 1][i] - v) * (k - f)), rad = p.map((v) => 175 * Math.sqrt(v));
  hubs.forEach((e, i) => { set(e, { r: rad[i] }); set(share[i], { text: `${Math.round(p[i] * 100)}%`, o: rad[i] > 60 ? 1 : 0 }); });
  links.forEach(([a, b], i) => { const [x1, y1] = at4[a], [x2, y2] = at4[b], L = Math.hypot(x2 - x1, y2 - y1), c = (x2 - x1) / L, d = (y2 - y1) / L, sh = a + b === 2 && !(a * b) ? 26 : 0; wires[i].setAttribute("d", arrow(x1 + c * (rad[a] + 14) - d * sh, y1 + d * (rad[a] + 14) + c * sh, x2 - c * (rad[b] + 14) - d * sh, y2 - d * (rad[b] + 14) + c * sh, 7)); });
  walkers.forEach(([[a, b], ph, e]) => { const [x1, y1] = at4[a], [x2, y2] = at4[b], L = Math.hypot(x2 - x1, y2 - y1), u = (((t * 0.35 + ph) % 1) + 1) % 1, z = (rad[a] + (L - rad[a] - rad[b]) * u) / L, sh = a + b === 2 && !(a * b) ? 26 : 0; set(e, { cx: x1 + (x2 - x1) * z - ((y2 - y1) / L) * sh, cy: y1 + (y2 - y1) * z + ((x2 - x1) / L) * sh, o: show("rank:surfers", "quiz-0.5") }); });
});''')
# ---------------------------------------------------------------- 4.2
draw("4.2-diagonalisation", "<span style='font-size:112px'>Diagonalisation</span> and matrix powers", "matrix-0.3",
 d(330,"eq",mx([["0.9","0.2"],["0.1","0.8"]]),"matrix","split-0.3") + d(590,"say","year <span id='yr'>0</span>","matrix:year","eig-0.3")
 + d(590,"mid",RED(mx([["2"],["1"]]) + " × 1"),"eig:two#2","split-0.3") + d(770,"mid",BLUE(mx([["1"],["−1"]]) + " × 0.7"),"eig:minus","split-0.3")
 + d(330,"eq",mx([["3"],["0"]]) + " = " + RED(mx([["2"],["1"]])) + " + " + BLUE(mx([["1"],["−1"]])),"split:start","each-0.3") + d(590,"mid q","in units of 100,000 people","split:start","formula-0.3")
 + d(330,"eq",RED(mx([["2"],["1"]])) + " + " + BLUE("0.7<sup>n</sup> " + mx([["1"],["−1"]])),"each","formula-0.3") + d(700,"say","year <span id='yn'>0</span>","each","formula-0.3") + d(790,"say",BLUE("0.7<sup>n</sup> = <span id='pw'>1</span>"),"each:blue","formula-0.3")
 + d(330,"big","<i>A</i> = " + "<i>V</i>" + OCHRE("Λ") + "<i>V</i>" + INV,"formula:diagonalisation","warn-0.3","font-size:130px")
 + d(520,"say","1. to eigenvector axes","formula:switch","cancel-0.3") + d(610,"say",OCHRE("2. stretch"),"formula:stretch","cancel-0.3") + d(700,"say","3. switch back","formula:switch#2","cancel-0.3")
 + d(520,"big","<i>A</i><sup><i>n</i></sup> = <i>V</i>" + OCHRE("Λ<sup><i>n</i></sup>") + "<i>V</i>" + INV,"cancel:power","warn-0.3","font-size:130px")
 + d(330,"eq",mx([["1","1"],["0","1"]]),"warn","ml-0.3") + d(590,"say",RED("one direction") + " is not enough","warn:only","ml-0.3")
 + d(330,"say","the same matrix, step after step","ml","quiz-0.4") + d(560,"say",RED("1.1<sup>n</sup> explodes"),"ml:above","quiz-0.4") + d(660,"say",BLUE("0.9<sup>n</sup> vanishes"),"ml:below","quiz-0.4"),
 [(380,"eq","eigenvalue 2"),(480,"eq","five steps")], [(640,"big","32×","answer:thirty")],
 "Along its eigenvectors, a matrix power is a number power", "4.3 The spectral theorem", r'''
// Bars for the two places.
const C = add("g", {}), H = 190, bars = [[190, INK, "city"], [650, "#77736a", "suburbs"]].map(([x, col, name]) => { add("text", { x: x + 140, y: 960, "text-anchor": "middle", text: name }, C); return [x, add("rect", { x, width: 280, fill: col, rx: 6 }, C), add("text", { x: x + 140, "text-anchor": "middle", class: "lg" }, C)]; });
add("line", { x1: 130, x2: 990, y1: 880, y2: 880, stroke: INK, "stroke-width": 6 }, C);
const goOut = add("g", { "data-in": "move:one", "data-out": "matrix-0.2" }, C), goIn = add("g", { "data-in": "move:two", "data-out": "matrix-0.2" }, C);
add("path", { d: arrow(485, 480, 635, 480, 14), fill: RED }, goOut); add("text", { x: 560, y: 440, "text-anchor": "middle", class: "red", text: "1 in 10" }, goOut);
add("path", { d: arrow(635, 640, 485, 640, 14), fill: BLUE }, goIn); add("text", { x: 560, y: 720, "text-anchor": "middle", class: "blue", text: "2 in 10" }, goIn);
// The same numbers as arrows.
const W = world(0, { x: [-0.5, 3.5], y: [-1.75, 2.25] }), red = vec(W, RED, 16), blue = vec(W, BLUE, 16), sum = vec(W, INK, 9), dot = add("circle", { r: 19, fill: INK }, W.c);
word(W.g, "q", "end")(1010, W.Y(0) + 62, "city"); word(W.g, "q", "start")(W.X(0) + 22, 125, "suburbs");
// Three moves of the grid.
const F = world(4), fg = warp(F, BLUE, 12), fr = vec(F, RED), fb = vec(F, BLUE), V = [[2, -1], [1, 1]], Vi = [[1 / 3, 1 / 3], [-1 / 3, 2 / 3]];
// The chain that cancels.
const K = add("g", {}), names = ["V", "Λ", "V⁻¹", "V", "Λ", "V⁻¹"], links = names.map((n, i) => { const g = add("g", {}, K); add("rect", { x: -70, y: -70, width: 140, height: 140, rx: 10, fill: n === "Λ" ? GOLD : INK }, g); add("text", { x: 0, y: 26, "text-anchor": "middle", class: "lg on", "font-style": n === "Λ" ? "normal" : "italic", text: n[0], transform: n.length > 1 ? "translate(-18 0)" : "" }, g); if (n.length > 1) add("text", { x: 44, y: -14, "text-anchor": "middle", class: "sm on", text: "−1" }, g); return g; });
const two = word(K, "sm on"), S = world(4), sg = warp(S, BLUE, 12), sr = vec(S, RED), s1 = vec(S, INK), s2 = vec(S, "#9a968c", 9), sray = ray(S, RED);
const E = add("g", {}), Q = plane({ x: [0, 30], y: [0, 8], step: [5, 1], parent: E }), up = add("path", { fill: "none", stroke: RED, "stroke-width": 11 }, E), dn = add("path", { fill: "none", stroke: BLUE, "stroke-width": 11 }, E);
word(E, "q", "end")(1010, 985, "steps"); word(E, "q", "start")(115, 130, "size"); 
const D = add("g", {}), tall = [1, 2, 4, 8, 16, 32].map((v, i) => [v, add("rect", { x: 130 + i * 148, width: 110, rx: 6, fill: RED }, D), add("text", { x: 185 + i * 148, "text-anchor": "middle", class: "lg", text: v }, D)]);
add("line", { x1: 110, x2: 1010, y1: 940, y2: 940, stroke: INK, "stroke-width": 6 }, D);
lesson((t) => {
  // Years on the bars: one a step, ten in the "matrix" line.
  const y = Math.min(10, line("matrix:one", at("matrix.end+0.5") - at("matrix:one")) * 10), yf = Math.floor(y), ye = yf + go(at("matrix:one") + (yf * (at("matrix.end+0.5") - at("matrix:one"))) / 10, 0.3) * (yf < 10 ? 1 : 0);
  const city = 2 + 0.7 ** (t < at("matrix:one") ? 0 : ye);
  set(C, { o: show(0.2, "eig-0.2") }); $("yr").textContent = t < at("matrix:one") ? 0 : Math.min(10, Math.ceil(y));
  bars.forEach(([x, r, n], i) => { const v = (i ? 3 - city : city) * go(i ? 0.1 : "city:three", 0.9), h = v * H; set(r, { y: 880 - h, height: h }); set(n, { y: 856 - h, text: `${Math.round(v * 100)},000`.replace(/^0,000/, "0") }); });
  set(W.g, { o: show("eig", "formula-0.3") });
  const demo = t < at("split-0.2"), n = track(0, ["each:shrinks", 0.6, 1], ["each:factor", 0.6, 2], ["each:time", 0.6, 3], ["each.end+0.4", 0.6, 4], ["each.end+1.2", 0.6, 5], ["power", 2, 10], ["settle", 1.6, 25]), k = demo ? track(1, ["eig:multiplied", 1.2, 0.7]) : 0.7 ** n;
  red([2, 1], demo ? go("eig:eigenvectors") : go("split:much"));
  demo ? blue([k, -k], go("eig:are")) : blue([2 + k, 1 - k], go("split:plus") * (k > 0.015 ? 1 : 0), [2, 1]);
  sum([2 + k, 1 - k], demo ? 0 : show("split:start", "settle-0.2")); set(dot, { cx: W.X(2 + k), cy: W.Y(1 - k), o: demo ? 0 : go("split:start") });
  $("yn").textContent = Math.round(n); $("pw").textContent = fix(0.7 ** Math.round(n), n > 3.5 ? 3 : 2);
  set(F.g, { o: show("formula", "cancel-0.3") });
  const a = go("formula:switch", 1), b = go("formula:stretch", 1), c = go("formula:switch#2", 1.2), M = mm(mix(I2, V, c), mm(mix(I2, diag(1, 0.7), b), mix(I2, Vi, a)));
  fg(M); fr(ap(M, [2, 1])); fb(ap(M, [-2, 2]));
  set(K, { o: show("cancel", "warn-0.3") });
  const gone = go("cancel:middle", 0.8), join = go("cancel:middle+0.7", 0.9);
  links.forEach((g, i) => { const x0 = 560 + (i - 2.5) * 155, x1 = [405, 560, 715, 560, 560, 715][i]; const mid = i === 2 || i === 3; set(g, { transform: `translate(${mid ? x0 : x0 + ([405, 0, 0, 0, 0, 715][i] ? x1 - x0 : 560 - x0) * join} ${540 - (mid ? 150 * gone : 0)})`, o: mid ? 1 - gone : i === 4 ? 1 - go("cancel:middle+1.4", 0.2) : 1 }); });
  two(602, 520, "2", go("cancel:middle+1.4", 0.3));
  set(S.g, { o: show("warn", "ml-0.3") }); const Z = mix(I2, [[1, 1], [0, 1]], go("warn:shear", 1.3)); sg(Z); sray([1, 0], go("warn:only")); sr(ap(Z, [2, 0])); s2([0, 2], 0.6); s1(ap(Z, [0, 2]));
  set(E, { o: show("ml", "quiz-0.4") });
  set(up, { d: Q.path((x) => 1.1 ** x, 0, 30 * go("ml:above", 2)) }); set(dn, { d: Q.path((x) => 0.9 ** x, 0, 30 * go("ml:below", 2)) });
  set(D, { o: go("quiz") }); tall.forEach(([v, r, l], i) => { const h = 23 * v * (i ? go(`answer+${i * 0.35 - 0.3}`, 0.4) : go("quiz")); set(r, { y: 940 - h, height: h }); set(l, { y: 915 - h, o: h > 1 ? 1 : 0 }); });
});''')
# ---------------------------------------------------------------- 4.3
draw("4.3-spectral-theorem", "The spectral theorem", "odd-0.3",
 d(330,"eq",mx([["1.5","1"],["0.5","1"]]),"odd","sym-0.3") + d(590,"mid",RED("eigenvectors"),"odd:eigenvectors","sym-0.3") + d(670,"mid",OCHRE("axes of the ellipse"),"odd:axes","sym-0.3")
 + d(330,"eq","<i>S</i> = " + mx([["2",OCHRE("1")],[OCHRE("1"),"2"]]),"sym:two","thm-0.3") + d(590,"say",OCHRE("symmetric"),"sym:symmetric","perp-0.3")
 + d(590,"say","a right angle","perp:right","nums-0.3") + d(590,"say",RED("eigenvalue 3"),"nums:three","thm-0.3") + d(690,"say",BLUE("eigenvalue 1"),"nums:one","thm-0.3")
 + d(330,"say","every symmetric matrix:","thm","why-0.3") + d(470,"say","real eigenvalues","thm:real","why-0.3") + d(580,"say","a full set of perpendicular eigenvectors","thm:perpendicular","why-0.3")
 + d(330,"say","why perpendicular?","why","why:either-0.3") + d(330,"say","three simple moves","turn","turn:turn-0.3")
 + d(330,"eq","<i>S</i>" + RED("<i>u</i>") + " · " + BLUE("<i>v</i>") + " = " + RED("<i>u</i>") + " · <i>S</i>" + BLUE("<i>v</i>"),"why:either","turn-0.3") + d(480,"eq","3(" + RED("<i>u</i>") + "·" + BLUE("<i>v</i>") + ") = 1(" + RED("<i>u</i>") + "·" + BLUE("<i>v</i>") + ")","so:one","turn-0.3") + d(660,"eq","so " + RED("<i>u</i>") + " · " + BLUE("<i>v</i>") + " = 0","so:only","turn-0.3")
 + d(330,"say","1. turn","turn:turn","q-0.3") + d(430,"say",OCHRE("2. stretch"),"turn:stretch","q-0.3") + d(530,"say","3. turn back","turn:turn#2","q-0.3")
 + d(330,"big","<i>S</i> = <i>Q</i>" + OCHRE("Λ") + "<i>Q</i>" + T,"q","pca-0.3","font-size:130px") + d(540,"say","undo a turn: transpose","q:undoing","pca-0.3")
 + d(330,"say","covariance matrix: always symmetric","pca:covariance","quiz-0.4") + d(560,"say",RED("direction of most spread"),"pca:directions","quiz-0.4"),
 [(380,"say","perpendicular eigenvectors?")], [(660,"big","yes","answer")],
 "Symmetric means perpendicular eigenvectors", "4.4 Quadratic forms and positive definite matrices", r'''
const A = [[1.5, 1], [0.5, 1]], S = [[2, 1], [1, 2]], W = world(3.5), grid = warp(W, BLUE, 12), ring = loop(W, INK, 9, INK);
const ax = [ray(W, GOLD, 8), ray(W, GOLD, 8)], e1 = ray(W, RED, 6), e2 = ray(W, RED, 6), u = vec(W, RED, 15), v = vec(W, BLUE, 15), gu = vec(W, "#dd9583", 9), gv = vec(W, "#8fb0d3", 9), corner = add("path", { fill: "none", stroke: INK, "stroke-width": 6 }, W.c);
const lu = word(W.g, "red"), lv = word(W.g, "blue");
// Eigenvectors of a symmetric matrix, longest first.
const eig = ([[a, b], [, d]]) => { const th = 0.5 * Math.atan2(2 * b, a - d), m = (a + d) / 2, r = Math.hypot((a - d) / 2, b); return [th, m + r, m - r]; };
const dots = dice(230, 11).map((p) => ap(mm(mm(rot(45), diag(Math.sqrt(3), 1)), rot(-45)), p).map((x) => x * 0.62)).map((p) => add("circle", { cx: W.X(p[0]), cy: W.Y(p[1]), r: 8, fill: INK }, W.c));
// A big matrix that flips across its diagonal.
const B = add("g", {}), dg = add("line", { x1: 290, y1: 270, x2: 830, y2: 810, stroke: GOLD, "stroke-width": 8, "stroke-dasharray": "4 18", "stroke-linecap": "round" }, B), big = mat(B, 260, 240, 300, [["2", "1"], ["1", "2"]], "xl");
$("art").appendChild(B);
lesson((t) => {
  const thm = show("thm", "why-0.4", 0.6), wob = clamp((t - at("thm:no")) / 1.2), z = (t - at("thm")) * 0.9;
  let M = mix(I2, A, track(0, ["circle:push", 1.8, 1], ["sym-0.2", 0.1, 0]));
  if (t > at("sym-0.2")) M = mix(I2, S, track(1, ["turn-0.4", 0.4, 0]));
  if (thm && wob) M = [[2 + 0.7 * wob * Math.sin(z), 1 - 1.3 * wob * (1 - Math.cos(z * 0.8)) / 2], [0, 2 - 0.8 * wob * Math.sin(z * 1.3)]], (M[1][0] = M[0][1]);
  const tq = t > at("q") ? "q" : "turn", back = t > at("q") ? "q:pure" : "turn:turn", st = t > at("q") ? "q:pure+1.1" : "turn:stretch", en = t > at("q") ? "q:pure+2.2" : "turn:turn#2";
  if (t > at("turn-0.1") && t < at("pca")) { const a = go(back, 1), b = go(st, 0.9), c = go(en, 1); M = mm(rot(45 * c), mm(diag(1 + 2 * b, 1), rot(-45 * a))); }
  const flip = show("sym", "perp-0.2") + go("quiz-0.1"), pca = show("pca-0.2", "quiz-0.3");
  set(W.g, { o: 1 - flip }); set(B, { o: flip });
  const early = 1 - go("pca-0.2"); grid(M, t < at("sym") || t > at("turn-0.3") ? early : 0.5); ring(M, early);
  // The first matrix: eigenvectors and ellipse axes do not agree.
  const odd = show("odd:eigenvectors", "sym-0.3"); e1([2, 1], odd); e2([1, -1], odd);
  const [th] = eig(mm(A, [[1.5, 0.5], [1, 1]])), oa = show("odd:miss", "sym-0.3"); ax[0]([Math.cos(th), Math.sin(th)], oa); ax[1]([-Math.sin(th), Math.cos(th)], oa);
  // Symmetric ones: they do.
  const oe = show("perp:eigenvectors", "quiz-0.3") * (1 - pca) , sp = t > at("turn-0.4") && t < at("pca-0.2");
  let p, q;
  const h = Math.SQRT1_2;
  if (thm && wob) { const [a, l1, l2] = eig(M); p = [l1 * Math.cos(a), l1 * Math.sin(a)]; q = [-l2 * Math.sin(a), l2 * Math.cos(a)]; }
  else if (sp) { p = ap(M, [h, h]); q = ap(M, [-h, h]); }
  else { const actU = track(1, ["nums-0.2", 0.4, 1 / 3], ["nums:three", 0.9, 1], ["why-0.3", 0.5, 1 / 3], ["so:act", 0.9, 1], ["so:times", 0.9, 1 / 3], ["so:only", 0.6, 1 / 3]); p = [3 * h * actU, 3 * h * actU]; q = [-h, h]; }
  if (pca) { p = [2.5 * h, 2.5 * h]; q = [-1.25 * h, 1.25 * h]; }
  const oo = Math.max(oe, pca * go("pca:eigenvectors"));
  u(p, oo); v(q, oo);
  const n = (a) => { const l = Math.hypot(...a) || 1; return [a[0] / l, a[1] / l]; }, a = n(p), b = n(q), c = 0.28, right = (show("perp:right", "turn-0.4") + pca * go("pca:eigenvectors")) * oo;
  set(corner, { d: poly([[c * a[0], c * a[1]], [c * (a[0] + b[0]), c * (a[1] + b[1])], [c * b[0], c * b[1]]].map(W.to)), o: right });
  const lab = show("why", "turn-0.4"), num = show("nums:three", "thm-0.3");
  lu(W.X(p[0] + 0.32), W.Y(p[1] + 0.1), lab ? (p[0] > 1.4 ? "Su" : "u") : "×3", lab + num); lv(W.X(q[0] - 0.3), W.Y(q[1] + 0.12), lab ? "v" : "×1", lab + show("nums:one", "thm-0.3"));
  gu([0, 0], 0); gv([0, 0], 0);
  dots.forEach((e, i) => set(e, { o: pca * go(`pca+${0.2 + (i % 23) * 0.05}`, 0.3) }));
  // Flip across the diagonal.
  const f = go("sym:flip", 1.4), Q = t > at("quiz-0.2"), [x1, x2, y1, y2] = [410, 710, 417, 717], k = Q ? go("answer:five", 1.2) : f, val = Q ? ["1", "5", "5", "2"] : ["2", "1", "1", "2"], arc = 60 * Math.sin(Math.PI * k);
  [[0, 0], [0, 1], [1, 0], [1, 1]].forEach(([i, j], m) => { const e = big.t[i][j], off = i !== j; set(e, { text: val[m], x: off ? (j ? x2 - 300 * k + arc : x1 + 300 * k - arc) : j ? x2 : x1, y: off ? (i ? y2 - 300 * k - arc : y1 + 300 * k + arc) : i ? y2 : y1, class: off && (Q ? t > at("answer") : t > at("sym:flip")) ? "xl shade" : "xl" }); });
  set(dg, { o: Q ? go("answer") : go("sym:diagonal") });
});''')
# ---------------------------------------------------------------- 4.4
draw("4.4-quadratic-forms", "<span style='font-size:104px;display:block'>Quadratic forms and positive definite matrices</span>", "num:symmetric",
 d(300,"eq","<i>S</i> = " + mx([["2","1"],["1","2"]]),"num:symmetric","land-0.3") + d(540,"mid",RED("<i>x</i> = (2, −1)"),"num:symmetric","land-0.3") + d(620,"mid",BLUE("<i>Sx</i> = (3, 0)"),"num:result","land-0.3") + d(730,"eq",RED("<i>x</i>") + " · " + BLUE("<i>Sx</i>") + " = 6","num:six","land-0.3")
 + d(330,"eq","height = <i>x</i>" + T + "<i>Sx</i>","land:height","saddle-0.3") + d(480,"say",RED("eigenvalue 3: steep"),"cut:three","saddle-0.3") + d(570,"say",BLUE("eigenvalue 1: gentle"),"cut:one","saddle-0.3") + d(720,"say","positive definite","pd:definite","saddle-0.3")
 + d(330,"title","saddle","saddle:saddle","valley-0.3") + d(500,"say",RED("one +") + ", " + BLUE("one −"),"saddle:negative","valley-0.3")
 + d(330,"title","valley","valley:valley","ridge-0.3") + d(500,"say",RED("one +") + ", one 0","valley:flat","ridge-0.3") + d(620,"say","positive semidefinite","valley:semidefinite","ridge-0.3")
 + d(330,"title","ridge","ridge:ridge","gram-0.3") + d(500,"say",BLUE("one −") + ", one 0","ridge:ridge","gram-0.3")
 + d(330,"eq","<i>x</i>" + T + "(<i>A</i>" + T + "<i>A</i>)<i>x</i>","gram:transpose","train-0.3") + d(450,"eq","= |<i>Ax</i>|<sup>2</sup> ≥ 0","gram:squared","train-0.3")
 + d(400,"say","a flat point in training","train","train:bowl-0.3") + d(400,"say","bowl: arrived","train:bowl","train:saddle-0.3") + d(400,"say","saddle: keep rolling","train:saddle","quiz-0.4"),
 [(380,"eq","eigenvalues"),(480,"eq",RED("4") + " and " + BLUE("−1"))], [(660,"title","saddle","answer:saddle")],
 "The signs of the eigenvalues are the shape", "4.5 LU, Cholesky and QR", r'''
const W = world(4), x = vec(W, RED, 15), sx = vec(W, BLUE, 15), nx = word(W.g, "red"), ns = word(W.g, "blue");
// A landscape over a disc: height l1 p² + l2 q² along the two eigenvectors.
const G = add("g", {}), RN = 9, AN = 40, quads = Array.from({ length: RN * AN }, () => add("polygon", { "stroke-width": 2, "stroke-linejoin": "round" }, G));
const s1 = add("path", { fill: "none", stroke: RED, "stroke-width": 12, "stroke-linecap": "round" }, G), s2 = add("path", { fill: "none", stroke: BLUE, "stroke-width": 12, "stroke-linecap": "round" }, G), ball = add("circle", { r: 26, fill: INK }, G);
const shade = (h) => { const c = h >= 0 ? [200, 56, 26] : [31, 95, 168], a = 0.16 + 0.62 * Math.min(1, Math.abs(h) / 1.05), p = [244, 239, 228]; return `rgb(${c.map((v, i) => Math.round(p[i] + (v - p[i]) * a)).join()})`; };
const flat = add("path", { fill: "none", stroke: INK, "stroke-width": 5, "stroke-dasharray": "4 16", "stroke-linecap": "round" }, G); G.insertBefore(flat, G.firstChild);
lesson((t) => {
  set(W.g, { o: show(0.2, "land-0.2") });
  const a = go("num:push", 1.2); x([2, -1], go(0.6)); sx([2 + a, -1 + a], go("num:push", 0.3)); nx(W.X(1.7), W.Y(-1.35), "x", go(0.8)); ns(W.X(3.3), W.Y(0.35), "Sx", go("num:push+1"));
  set(G, { o: go("land-0.1", 0.5) });
  const q = t > at("quiz-0.5");
  const l1 = q ? track(0, ["answer", 1.4, 4]) : track(0, ["land:height", 1.8, 3], ["ridge", 1.5, -3], ["gram", 1.3, 3]);
  const l2 = q ? track(0, ["answer", 1.4, -1]) : track(0, ["land:height", 1.8, 1], ["saddle:negative", 1.4, -1.6], ["valley:zero", 1.3, 0], ["gram", 1.3, 1], ["train:saddle-0.3", 1, -1.6]);
  // Look from above at first, then from the side.
  const az = (-37 + 9 * (t - at("land")) * 0.55) * R, el = track(62, ["land:height", 1.8, 24]) * R, K = 400, bow = q ? 0 : track(0, ["land:height", 1.8, 1], ["saddle:negative", 1.4, 0], ["gram", 1.3, 1], ["train:saddle-0.3", 1, 0]), Z = (q ? 0.27 : 0.36) + 0.36 * bow, sp = 1 - 0.4 * bow, sq = 1 + 0.04 * bow, base = 560 + (l1 > 0 ? 150 : -110) * Math.min(1, Math.abs(l1) / 3) * (l2 < -0.2 ? 0.35 : 1);
  const put = (p0, r0) => { const p = p0 * sp, r = r0 * sq, h = (l1 * p * p + l2 * r * r) * Z, X = p * Math.cos(az) - r * Math.sin(az), Y = p * Math.sin(az) + r * Math.cos(az); return [560 + K * X, base + K * (Y * Math.sin(el) - h * Math.cos(el)), Y * Math.cos(el) + h * Math.sin(el), h]; };
  const N = []; for (let i = 0; i <= RN; i++) for (let j = 0; j < AN; j++) { const r = i / RN, b = (j / AN) * 2 * Math.PI; N.push(put(r * Math.cos(b), r * Math.sin(b))); }
  const list = []; for (let i = 0; i < RN; i++) for (let j = 0; j < AN; j++) { const c = [N[i * AN + j], N[i * AN + ((j + 1) % AN)], N[(i + 1) * AN + ((j + 1) % AN)], N[(i + 1) * AN + j]]; list.push([c.reduce((s, v) => s + v[2], 0) / 4, c]); }
  if (t > at("land-0.2")) list.sort((m, n) => m[0] - n[0]).forEach(([, c], i) => { const h = c.reduce((s, v) => s + v[3], 0) / 4, f = shade(h); set(quads[i], { points: c.map((v) => `${v[0].toFixed(1)},${v[1].toFixed(1)}`).join(" "), fill: f, stroke: "#f4efe4" }); });
  { const n = 72, f = Array.from({ length: n }, (_, i) => { const p = sp * Math.cos(i * 5 * R), r = sq * Math.sin(i * 5 * R); return [560 + K * (p * Math.cos(az) - r * Math.sin(az)), base + K * (p * Math.sin(az) + r * Math.cos(az)) * Math.sin(el)]; }); set(flat, { d: poly(f, "Z"), o: 0.5 }); }
  const cut = (f, m, w, e) => { const n = 40, k = go(m, 1.2); set(e, { d: k > 0.01 ? poly(Array.from({ length: n + 1 }, (_, i) => f((2 * i / n - 1) * k)).map((v) => [v[0], v[1]])) : "", o: w }); };
  const os = q ? go("answer") : show("cut:slice", "gram-0.3") ; cut((v) => put(v, 0), q ? "answer" : "cut:slice", os, s1); cut((v) => put(0, v), q ? "answer" : "cut:eigenvectors", os, s2);
  // The rolling ball.
  const inBowl = t < at("train:saddle-0.4"), tb = t - at("train:bowl-0.4"), bp = inBowl ? 0 : 0, br = inBowl ? 0.85 * Math.exp(-Math.max(0, tb) * 1.5) * Math.cos(Math.max(0, tb) * 3.2) : 0.97 * go("train:nudge", 2.2), c = put(bp, br);
  set(ball, { cx: c[0], cy: c[1] - 24, o: show("train:flat", "quiz-0.5") });
});''')
# ---------------------------------------------------------------- 4.5
draw("4.5-lu-cholesky-qr", "LU, Cholesky and QR", "elim-0.3",
 d(330,"eq",RED("4<i>x</i> + 2<i>y</i> = 8"),"elim","lu-0.3") + d(450,"eq",BLUE("2<i>x</i> + 5<i>y</i> = 12"),"elim","elim:now-0.3") + d(450,"eq",BLUE("4<i>y</i> = 8"),"elim:now","lu-0.3") + d(580,"mid q","row 2 − ½ × row 1","elim:half","lu-0.3")
 + d(690,"eq",BLUE("<i>y</i> = 2"),"back:two","lu-0.3") + d(790,"eq",RED("<i>x</i> = 1"),"back:one","lu-0.3")
 + d(330,"big","<i>A</i> = <i>LU</i>","lu:equals","chol-0.3") + d(530,"mid","<i>L</i> remembers the step","lu:lower","chol-0.3") + d(650,"mid","new right side <i>b</i>?","reuse","chol-0.3") + d(730,"mid","solve <i>Lc</i> = <i>b</i>, then <i>Ux</i> = <i>c</i>","reuse:two","chol-0.3")
 + d(330,"say","keep the ½","lu:keep","lu:equals-0.3") + d(330,"say","symmetric, positive definite","chol:symmetric","chol:transpose-0.3")
 + d(330,"big","<i>A</i> = <i>LL</i>" + T,"chol:transpose","qr-0.3") + d(530,"say","a square root for matrices","chol:square","cloud-0.3") + d(530,"say","round dots → <i>Lz</i>","cloud:multiply","qr-0.3") + d(630,"mid q","covariance becomes <i>A</i>","cloud:shape","qr-0.3")
 + d(330,"eq",mx([[RED("3"),BLUE("1")],[RED("4"),BLUE("3")]]),"qr:columns","q-0.3") + d(590,"say",OCHRE("shadow") + " removed: a right angle","shadow:remove","q-0.3")
 + d(330,"big","<i>A</i> = <i>QR</i>","q","use-0.3") + d(530,"mid","<i>Q</i> = " + mx([["0.6","−0.8"],["0.8","0.6"]]),"q:clean","use-0.3") + d(700,"mid","<i>R</i> = " + mx([["5","3"],["0","1"]]),"q:triangle","use-0.3")
 + d(400,"say","none of them inverts the matrix","use","quiz-0.4"),
 [(380,"eq","2<i>x</i> + <i>y</i> = 7"),(480,"eq","3<i>y</i> = 9")], [(640,"eq",BLUE("<i>y</i> = 3"),"answer:three"),(750,"eq",RED("<i>x</i> = 2"),"answer:two#2")],
 "Split a hard matrix into easy ones", "4.6 Singular value decomposition", r'''
const W = world(0, { x: [-1, 5], y: [-1, 5] }), l1 = add("line", { stroke: RED, "stroke-width": 10 }, W.c), l2 = add("line", { stroke: BLUE, "stroke-width": 10 }, W.c), drop = add("path", { fill: "none", stroke: GOLD, "stroke-width": 9, "stroke-dasharray": "4 16", "stroke-linecap": "round" }, W.c), hit = add("circle", { r: 21, fill: INK }, W.c), lab = word(W.g, "", "start");
for (const v of [1, 2, 3, 4]) { word(W.g, "sm q", "end")(W.X(v) - 10, W.Y(0) + 50, v); word(W.g, "sm q", "end")(W.X(0) - 14, W.Y(v) + 48, v); }
const straight = (e, a, b, c) => { const m = Math.hypot(a, b), k = c / m / m, p = [a * k, b * k], d = [(-b / m) * 20, (a / m) * 20], [x1, y1] = W.to([p[0] - d[0], p[1] - d[1]]), [x2, y2] = W.to([p[0] + d[0], p[1] + d[1]]); set(e, { x1, y1, x2, y2 }); };
// A = L U, then A = L Lᵀ.
const F = add("g", {}), eq = (x, s) => add("text", { x, y: 568, "text-anchor": "middle", class: "lg", text: s }, F), C = 118;
const mA = mat(F, 105, 540 - C, C, [["4", "2"], ["2", "5"]]), mL = mat(F, 445, 540 - C, C, [["1", "0"], ["½", "1"]]), mU = mat(F, 785, 540 - C, C, [["4", "2"], ["0", "4"]]);
eq(393, "="); eq(733, "×"); ["A", "L", "U"].forEach((s, i) => add("text", { x: [223, 563, 903][i], y: 380, "text-anchor": "middle", "font-style": "italic", class: "lg q", text: s, id: "nm" + i }, F));
// The cloud.
const D = world(7), pts = dice(320, 5), dots = pts.map(() => add("circle", { r: 7.5, fill: INK }, D.c)), egg = loop(D, RED, 8);
// Two columns and the shadow.
const V = world(0, { x: [-1.7, 4.3], y: [-0.9, 5.1] }), va = vec(V, RED, 15), vb = vec(V, BLUE, 15), sh = add("line", { stroke: GOLD, "stroke-width": 20 }, V.c), dr = add("line", { stroke: GOLD, "stroke-width": 6, "stroke-dasharray": "4 15", "stroke-linecap": "round" }, V.c), rest = vec(V, BLUE, 15), cn = add("path", { fill: "none", stroke: INK, "stroke-width": 6 }, V.c), ga = vec(V, RED, 9), gb = vec(V, BLUE, 9), q1 = word(V.g, "red"), q2 = word(V.g, "blue");
// Which one to use.
const U = add("g", {}); [["LU", "a general square system", "use:general"], ["LLᵀ", "symmetric, positive definite", "use:cholesky"], ["QR", "fitting data", "use:qr"]].forEach(([n, s, m], i) => { const g = add("g", { "data-in": m }, U), y = 210 + i * 270; add("rect", { x: 100, y, width: 200, height: 200, rx: 12, fill: [INK, RED, BLUE][i] }, g); add("text", { x: 200, y: y + 128, "text-anchor": "middle", class: "lg on", "font-style": "italic", text: n.replace("ᵀ", "") }, g); if (n.length > 2) add("text", { x: 262, y: y + 98, "text-anchor": "middle", class: "sm on", text: "T" }, g); add("text", { x: 335, y: y + 118, text: s }, g); });
lesson((t) => {
  const q = t > at("quiz-0.5"), s = 0.5 * track(0, ["elim:take", 2.2, 1]);
  set(W.g, { o: show(0.2, "lu-0.3") + go("quiz-0.3") });
  if (q) { straight(l1, 2, 1, 7); straight(l2, 0, 3, 9); } else { straight(l1, 4, 2, 8); straight(l2, 2 - 4 * s, 5 - 2 * s, 12 - 8 * s); }
  const [hx, hy] = q ? [2, 3] : [1, 2], d1 = q ? go("answer:three", 0.7) : go("back:y", 0.7), d2 = q ? go("answer:two#2", 0.7) : go("back:x", 0.8);
  set(l1, { o: q ? 1 : go(0.3) }); set(l2, { o: q ? 1 : go(1) });
  set(drop, { d: `M${W.X(hx * (1 - d1))} ${W.Y(hy)}H${W.X(hx)}`.replace(/^M.*?H/, `M${W.X(0)} ${W.Y(hy)}H`) + `V${W.Y(hy * (1 - d2))}`, o: Math.min(d1, 1) });
  set(hit, { cx: W.X(hx), cy: W.Y(hy), o: q ? go("answer:three") : show("two:tangled", "lu-0.3") });
  lab(W.X(hx) + 30, W.Y(hy) - 28, `(${hx}, ${hy})`, q ? d2 : d2);
  set(F, { o: show("lu", "cloud-0.3") });
  const ch = t > at("chol:mirror-0.3"), f = show("chol:mirror-0.8", "chol:mirror-0.3", 0.4), LL = ch ? [["2", "0"], ["1", "2"]] : [["1", "0"], ["½", "1"]], UU = ch ? [["2", "1"], ["0", "2"]] : [["4", "2"], ["0", "4"]], op = 1 - show("chol:mirror-0.7", "chol:mirror-0.2", 0.35);
  [[mL, LL], [mU, UU]].forEach(([m, r]) => m.t.forEach((row, i) => row.forEach((e, j) => set(e, { text: r[i][j], o: op, class: "lg" + (r[i][j] === "0" ? " q" : ch ? (i !== j ? " shade" : " red") : r[i][j] === "½" ? " shade" : "") }))));
  set("nm2", { text: ch ? "Lᵀ" : "U" }); set(mL.box, { o: go("lu:keep") }); set("nm1", { o: go("lu:keep") });
  set(D.g, { o: show("cloud", "qr-0.3") });
  const L = mix(I2, [[2, 0], [1, 2]], go("cloud:multiply", 2.2)); pts.forEach((p, i) => { const [x, y] = ap(L, p); set(dots[i], { cx: D.X(x), cy: D.Y(y), o: go(at("cloud") + 0.3 + (i % 20) * 0.05, 0.3) }); }); egg(L, go("cloud:dots"), 2);
  set(V.g, { o: show("qr", "use-0.3") });
  const k = go("q:clean", 1), away = go("shadow:left", 1), sd = go("shadow:shadow", 0.7);
  va([3 - 2.4 * k, 4 - 3.2 * k], go("qr+0.2")); vb([1, 3], go("qr+0.7") * (1 - 0.75 * away) * (1 - k));
  { const [x1, y1] = V.to([0, 0]), [x2, y2] = V.to([1.8 * sd, 2.4 * sd]), [x3, y3] = V.to([1, 3]), [x4, y4] = V.to([1.8, 2.4]); set(sh, { x1, y1, x2, y2, o: (1 - k) * go("shadow:shadow", 0.1) }); set(dr, { x1: x3, y1: y3, x2: x4, y2: y4, o: show("shadow:remove", "q:clean") }); }
  rest([1.8 * (1 - away) - 0.8, 2.4 * (1 - away) + 0.6], go("shadow:left", 0.2), [1.8 * (1 - away), 2.4 * (1 - away)]);
  const c = 0.26; set(cn, { d: poly([[0.6 * c, 0.8 * c], [-0.2 * c, 1.4 * c], [-0.8 * c, 0.6 * c]].map(V.to)), o: go("shadow:right") });
  ga([3, 4], 0.4 * go("q:rebuild")); gb([1, 3], 0.4 * go("q:rebuild"));
  q1(V.X(0.95), V.Y(0.75), "q₁", k); q2(V.X(-1.1), V.Y(0.65), "q₂", k);
  set(U, { o: show("use", "quiz-0.4") });
});''')
# ---------------------------------------------------------------- 4.6
draw("4.6-svd", "<span style='font-size:118px;display:block'>Singular value decomposition</span>", "secret-0.3",
 d(330,"eq","<i>A</i> = " + mx([["1.5","0"],["2","2.5"]]),"secret","name-0.3")
 + d(590,"say","1. turn","one:turn","name-0.3") + d(680,"say",OCHRE("2. stretch"),"two:stretch","name-0.3") + d(770,"say","3. turn again","three:another","name-0.3")
 + d(330,"big","<i>A</i> = <i>U</i>" + OCHRE("Σ") + "<i>V</i>" + T,"name:u","find-0.3","font-size:130px") + d(500,"mid q","turn, stretch, turn: read right to left","name:right","sigma-0.3")
 + d(520,"say","singular values","sigma:singular","rect-0.3") + d(620,"eq",RED("3.35") + "&ensp;" + BLUE("1.12"),"sigma:never","rect-0.3") + d(760,"mid","right angle in, right angle out","arrows:angle","rect-0.3")
 + d(520,"say","works for any shape","rect","find-0.3")
 + d(330,"eq","<i>A</i>" + T + "<i>A</i> = " + mx([["6.25","5"],["5","6.25"]]),"find","ml-0.3","font-size:84px") + d(580,"mid","its eigenvectors: columns of <i>V</i>","find:eigenvectors","ml-0.3","white-space:nowrap;font-size:52px") + d(680,"say",RED("√11.25 = 3.35"),"find:square","ml-0.3") + d(770,"say",BLUE("√1.25 = 1.12"),"find:square+0.8","ml-0.3")
 + d(330,"say","rank = singular values that are not zero","ml:rank","quiz-0.4") + d(560,"big",RED("rank 3"),"ml:how","quiz-0.4"),
 [(380,"eq","singular values"),(480,"eq",RED("3") + " and " + BLUE("0"))], [(660,"say","a flat line: rank 1","answer:flat")],
 "Every matrix is a turn, a stretch, and a turn", "4.7 Low-rank approximation", r'''
const A = [[1.5, 0], [2, 2.5]], s1 = Math.sqrt(11.25), s2 = Math.sqrt(1.25), b = 45, a = Math.atan2(3, 1) / R, h = Math.SQRT1_2;
const W = world(4), grid = warp(W, BLUE, 14), ghost = loop(W, "#9a968c", 6), ring = loop(W, INK, 9, INK), u = vec(W, RED, 15), v = vec(W, BLUE, 15), cn = add("path", { fill: "none", stroke: INK, "stroke-width": 6 }, W.c), lu = word(W.g, "red"), lv = word(W.g, "blue");
// Shapes of a wide matrix's three pieces.
const Q = add("g", {}), sq = (x, y, r, c, col, zero) => Array.from({ length: r }, (_, i) => Array.from({ length: c }, (_, j) => add("rect", { x: x + j * 74 + 3, y: y + i * 74 + 3, width: 68, height: 68, rx: 7, fill: zero && i !== j ? "#e3dac6" : zero ? (i ? BLUE : RED) : col }, Q)));
const part = (m) => add("g", { "data-in": m }, Q), lab = (x, y, s, g = Q) => add("text", { x, y, "text-anchor": "middle", class: "lg", "font-style": s.length < 3 ? "italic" : "normal", text: s }, g);
sq(449, 180, 2, 3, INK); lab(560, 400, "A"); lab(190, 620, "="); lab(560, 1000, "");
sq(250, 520, 2, 2, "#77736a"); sq(450, 520, 2, 3, "", true); sq(724, 520, 3, 3, "#77736a"); lab(324, 830, "U"); lab(561, 830, "Σ"); lab(835, 830, "V"); add("text", { x: 868, y: 800, class: "sm", text: "T" }, Q);
add("text", { x: 700, y: 290, class: "q", text: "3 in, 2 out" }, Q);
// Singular values as bars.
const B = add("g", {}), vals = [5, 3.2, 1.5, 0, 0], bars = vals.map((x, i) => [x, add("rect", { x: 140 + i * 175, width: 130, rx: 6, fill: RED }, B), add("text", { x: 205 + i * 175, "text-anchor": "middle", class: "lg", text: x }, B)]);
add("line", { x1: 110, x2: 1000, y1: 880, y2: 880, stroke: INK, "stroke-width": 6 }, B); add("text", { x: 555, y: 965, "text-anchor": "middle", class: "q", text: "singular values" }, B);
lesson((t) => {
  const q = t > at("quiz-0.5"), usv = (x, y, z, c1 = s1, c2 = s2) => mm(rot(a * z), mm(diag(1 + (c1 - 1) * y, 1 + (c2 - 1) * y), rot(-b * x)));
  let M;
  if (q) { const k = go("answer", 1.8); M = usv(1, k, 1, 3, 0); if (k === 0) M = I2; else M = mm(rot(a), diag(1 + 2 * k, 1 - k)); }
  else if (t < at("secret")) M = mix(I2, A, go("mess:everything", 2.2));
  else if (t < at("arrows-0.5")) M = t < at("one-0.3") ? mix(A, I2, go("secret:makes", 0.8)) : usv(go("one:turn", 1), go("two:stretch", 1.3), go("three:another", 1.2));
  else M = mix(A, usv(1, 1, 1), 0), M = t < at("arrows:go") ? mix(A, I2, go("arrows-0.4", 0.7)) : mix(I2, A, go("arrows:come", 1.6));
  set(W.g, { o: show(0.1, "rect-0.3") + show("find", "ml-0.3") + go("quiz-0.2") });
  grid(M, t > at("find-0.2") ? 0.6 : 1); ring(M); ghost(A, show("one", "same:exactly+1") * 0.8);
  const o = q ? 0 : Math.max(show("one-0.4", "same.end"), go("sigma"));
  const p = ap(M, [h, h]), r = ap(M, [-h, h]); u(p, o); v(r, o);
  const n = (z) => { const l = Math.hypot(...z) || 1; return z.map((x) => x / l); }, e = n(p), f = n(r), c = 0.3; set(cn, { d: poly([[c * e[0], c * e[1]], [c * (e[0] + f[0]), c * (e[1] + f[1])], [c * f[0], c * f[1]]].map(W.to)), o: q ? 0 : show("arrows:right", "arrows:come-0.1", 0.2) + go("arrows:come+1.6", 0.3) });
  const l = show("sigma:stretches", "arrows-0.4"); lu(W.X(p[0] + 0.85), W.Y(p[1] - 0.2), "3.35", l); lv(W.X(r[0] - 0.6), W.Y(r[1] + 0.05), "1.12", l);
  set(Q, { o: show("rect", "find-0.3") }); set(B, { o: show("ml", "quiz-0.4") });
  bars.forEach(([x, e, w], i) => { const y = x * 135 * go(`ml+${0.2 + i * 0.2}`, 0.6); set(e, { y: 880 - y, height: y }); set(w, { y: 856 - y, o: go(`ml+${0.2 + i * 0.2}`), class: x ? "lg" : "lg q" }); });
});''')


# ---------------------------------------------------------------- 4.7
def picture(folder):
    """Draws the lesson's picture, and saves it, its layers and its rank k versions."""
    import numpy as np
    from PIL import Image, ImageDraw
    n, z = 128, 8
    im = Image.new("L", (n * z, n * z))
    g = ImageDraw.Draw(im)
    for y in range(n * z):
        g.line([(0, y), (n * z, y)], fill=int(225 - 75 * y / (0.66 * n * z)) if y < 0.66 * n * z else int(120 - 50 * (y / (n * z) - 0.66) / 0.34))
    p = lambda pts: [(x * z, y * z) for x, y in pts]
    g.ellipse(p([(88, 16), (108, 36)]), fill=255)
    g.polygon(p([(0, 85), (0, 66), (22, 50), (40, 64), (58, 56), (84, 72), (106, 64), (128, 76), (128, 85)]), fill=115)
    for k, y in enumerate(range(92, 126, 7)):
        g.rectangle(p([(6 + 9 * (k % 3), y), (118 - 11 * ((k + 1) % 3), y + 1.4)]), fill=150)
    g.polygon(p([(28, 90), (92, 90), (82, 103), (38, 103)]), fill=25)
    g.rectangle(p([(57, 30), (59.5, 90)]), fill=25)
    g.polygon(p([(62, 34), (62, 85), (90, 85)]), fill=240)
    g.polygon(p([(55, 42), (55, 85), (34, 85)]), fill=205)
    a = np.asarray(im.resize((n, n), Image.LANCZOS)).astype(float) / 255
    U, s, V = np.linalg.svd(a)
    # Paper to ink, like the rest of the course.
    ink, paper = np.array([34, 37, 43]), np.array([250, 246, 236])
    def save(name, m):
        c = np.clip(m, 0, 1)[..., None]
        Image.fromarray((ink + (paper - ink) * c).round().astype("uint8")).save(folder / f"{name}.png", optimize=True)
    save("full", a)
    for k in (1, 5, 20):
        save(f"k{k}", (U[:, :k] * s[:k]) @ V[:k])
    norm = lambda m: (m - m.min()) / (m.max() - m.min())
    for i in range(4):
        save(f"layer{i + 1}", norm(np.outer(U[:, i], V[i]) * s[i]) if i else np.outer(U[:, 0], V[0]) * s[0])
    save("col", np.abs(U[:, :1]) / np.abs(U[:, 0]).max()), save("row", np.abs(V[:1]) / np.abs(V[0]).max())
    return s


SV = picture(ROOT / "4.7-low-rank/assets")
E20 = (SV[20:] ** 2).sum() ** 0.5 / (SV ** 2).sum() ** 0.5
draw("4.7-low-rank", "<span style='font-size:116px;display:block'>Low-rank approximation</span>", "simple-0.3",
 d(330,"say","one column × one row","simple:one","sum-0.3") + d(500,"say",RED("rank one"),"simple:rank","sum-0.3")
 + d(330,"say","a sum of layers, strongest first","sum","layone-0.3") + d(560,"mid","layer = <i>σ</i> · <i>u v</i>" + T,"sum:layers","layone-0.3")
 + d(330,"say","layers kept","layone","bars-0.3") + d(410,"big",RED("<span id='kn'>1</span>"),"layone","bars-0.3") + d(620,"say","numbers stored","count","bars-0.3") + d(710,"eq","20 × 257 = 5,140","count:twenty","bars-0.3","font-size:84px") + d(820,"mid q","instead of 16,384","count:less","bars-0.3")
 + d(330,"say","singular values drop fast","bars:singular","best-0.3") + d(560,"say",RED("first 20 kept"),"bars:first","best-0.3")
 + d(330,"say","no rank 20 matrix gets closer","best:better","lora-0.3") + d(560,"eq",f"{E20 * 100:.1f}% off","best:closer","lora-0.3") + d(720,"mid q","Eckart–Young theorem","best:theorem","lora-0.3")
 + d(330,"say","adapting a language model","lora","lora:lora-0.3") + d(330,"title","LoRA","lora:lora","quiz-0.4") + d(500,"say","1000 × 1000 = 1,000,000","save:thousand","quiz-0.4","font-size:60px") + d(600,"say",RED("8 × 2000 = 16,000"),"save:sixteen","quiz-0.4","font-size:60px"),
 [(380,"eq","100 × 100"),(480,"eq","one layer")], [(660,"big","201","answer")],
 "Keep the strongest layers, and let the rest go", "4.8 Pseudoinverse and matrix norms", f"const SV = {[round(float(x), 3) for x in SV[:40]]};" + r'''
const img = (name, x, y, w, h, g = "art") => add("image", { href: `assets/${name}.png`, x, y, width: w, height: h, preserveAspectRatio: "none", style: "image-rendering: pixelated" }, g);
const big = add("g", {}), pics = ["full", "k1", "k5", "k20"].map((n) => img(n, 95, 75, 930, 930, big));
// The numbers behind the picture.
const net = add("g", {}, big), zoom = add("path", { d: Array.from({ length: 129 }, (_, i) => `M${95 + i * 930 / 128} 75V1005M95 ${75 + i * 930 / 128}H1025`).join(""), stroke: PAPER, "stroke-width": 1.6, "stroke-opacity": 0.55 }, net);
// One column times one row.
const O = add("g", {}), col = img("col", 100, 300, 70, 640, O), row = img("row", 300, 130, 640, 70, O), prod = img("layer1", 300, 300, 640, 640, O), hide = add("rect", { x: 298, width: 644, fill: PAPER }, O);
add("rect", { x: 100, y: 300, width: 70, height: 640, fill: "none", stroke: INK, "stroke-width": 4 }, O); add("rect", { x: 300, y: 130, width: 640, height: 70, fill: "none", stroke: INK, "stroke-width": 4 }, O);
add("text", { x: 235, y: 640, "text-anchor": "middle", class: "lg", text: "×" }, O);
// A sum of layers.
const S = add("g", {}), lay = [[95, 95], [590, 95], [95, 570], [590, 570]].map(([x, y], i) => { const g = add("g", {}, S); img(`layer${i + 1}`, x, y, 400, 400, g); add("text", { x: x + 200, y: y + 455, "text-anchor": "middle", class: "sm q", text: `strength ${SV[i].toFixed(1)}` }, g); if (i) add("text", { x: x - 47, y: y + 225, "text-anchor": "middle", class: "lg", text: "+" }, g); return g; });
// How fast the strengths fall.
const B = add("g", {}), bars = SV.map((v, i) => add("rect", { x: 100 + i * 23, width: 18, fill: i < 20 ? RED : "#9a968c" }, B)); add("line", { x1: 95, x2: 1025, y1: 940, y2: 940, stroke: INK, "stroke-width": 5 }, B);
add("text", { x: 135, y: 170, text: SV[0].toFixed(0) }, B); add("text", { x: 100, y: 1005, class: "sm q", text: "layer 1" }, B); add("text", { x: 1025, y: 1005, "text-anchor": "end", class: "sm q", text: "layer 40" }, B);
// Side by side.
const D = add("g", {}); img("full", 95, 300, 445, 445, D); img("k20", 580, 300, 445, 445, D); add("text", { x: 317, y: 820, "text-anchor": "middle", text: "original" }, D); add("text", { x: 802, y: 820, "text-anchor": "middle", class: "red", text: "20 layers" }, D);
const Lo = add("g", {}); block(Lo, 100, 290, 400, 400, INK, "1000 × 1000", "on"); const thin = add("g", {}, Lo); block(thin, 620, 290, 24, 400, RED); block(thin, 680, 290, 330, 24, RED); add("text", { x: 560, y: 510, "text-anchor": "middle", class: "lg", text: "≈" }, thin); add("text", { x: 632, y: 760, "text-anchor": "middle", class: "red", text: "1000 × 8" }, thin); add("text", { x: 850, y: 385, "text-anchor": "middle", class: "red", text: "8 × 1000" }, thin); add("text", { x: 300, y: 250, "text-anchor": "middle", class: "q", text: "the change" }, Lo);
const Z = add("g", {}); block(Z, 330, 300, 600, 600, RULE); const zc = block(Z, 220, 300, 50, 600, RED), zr = block(Z, 330, 190, 600, 50, BLUE), zs = add("rect", { x: 220, y: 190, width: 50, height: 50, rx: 6, fill: GOLD }, Z), z1 = add("text", { x: 200, y: 620, "text-anchor": "end", class: "red", text: "100" }, Z), z2 = add("text", { x: 630, y: 165, "text-anchor": "middle", class: "blue", text: "100" }, Z), z3 = add("text", { x: 200, y: 232, "text-anchor": "end", class: "shade", text: "1" }, Z);
lesson((t) => {
  const k = t < at("layone") ? 0 : t < at("five") ? 1 : t < at("twenty") ? 2 : 3;
  set(big, { o: show(0.1, "simple-0.2") + show("layone-0.2", "bars-0.2") });
  const f = [1, go("layone-0.3", 0.1), go("five", 0.5), go("twenty", 0.5)]; pics.forEach((e, i) => set(e, { o: f[i] })); set(net, { o: show("pic:matrix", "simple-0.2") });
  $("kn").textContent = [1, 1, 5, 20][k];
  set(O, { o: show("simple", "sum-0.2") }); set(col, { o: go("simple:column") }); set(row, { o: go("simple:row") });
  const w = line("simple:every", 2.6); set(hide, { y: 298 + 644 * w, height: 646 * (1 - w) });
  set(S, { o: show("sum", "layone-0.2") }); lay.forEach((g, i) => set(g, { o: go(`sum+${0.4 + i * 0.9}`) }));
  set(B, { o: show("bars", "best-0.2") }); bars.forEach((e, i) => { const h = (SV[i] / SV[0]) * 760 * go(`bars+${0.2 + i * 0.05}`, 0.5); set(e, { y: 940 - h, height: h }); });
  set(D, { o: show("best", "lora-0.2") });
  set(Lo, { o: show("lora", "quiz-0.3") }); set(thin, { o: go("lora:learns") });
  set(Z, { o: go("quiz") }); set(zc, { o: go("answer:column") }); set(z1, { o: go("answer:column") }); set(zr, { o: go("answer:row") }); set(z2, { o: go("answer:row") }); set(zs, { o: go("answer:strength") }); set(z3, { o: go("answer:strength") });
});''')
# ---------------------------------------------------------------- 4.8
draw("4.8-pseudoinverse-and-norms", "Pseudoinverse and matrix norms", "undo:undo-0.3",
 d(330,"eq",RED("× 4") + " → " + RED("× ¼"),"undo:undo","flat-0.3") + d(450,"eq",BLUE("× 2") + " → " + BLUE("× ½"),"undo:shrink","flat-0.3")
 + d(330,"eq",RED("× 4") + "&ensp;" + BLUE("× 0"),"flat","fit-0.3") + d(450,"say","no inverse","flat:no","pinv-0.3")
 + d(450,"eq",RED("4 → ¼"),"pinv:flip","fit-0.3") + d(560,"eq",BLUE("0 → 0"),"pinv:zeros","fit-0.3") + d(710,"big","<i>A</i><sup>+</sup>","pinv:pseudoinverse","fit-0.3")
 + d(330,"say","too many dots for one line","fit","fit:pseudoinverse-0.3") + d(330,"eq","best line = <i>A</i><sup>+</sup><i>y</i>","fit:pseudoinverse","size-0.3") + d(470,"say","least squares","fit:squared","size-0.3")
 + d(330,"say","how big is it?","size","spec-0.3")
 + d(330,"say","spectral: the longest","spec","cond-0.3","font-size:64px") + d(410,"eq",RED("4"),"spec:four","cond-0.3") + d(530,"say","Frobenius: √(4² + 2²)","frob","cond-0.3","font-size:64px") + d(610,"eq",OCHRE("4.47"),"frob:about","cond-0.3") + d(730,"say","nuclear: 4 + 2","nuc","cond-0.3","font-size:64px") + d(810,"eq","6","nuc:six","cond-0.3")
 + d(330,"say","can you trust the answer?","cond","cond:divide-0.3") + d(330,"say","condition number","cond:divide","quiz-0.4") + d(430,"eq",RED("4") + " ÷ " + BLUE("2") + " = 2","cond:here","bad-0.3") + d(430,"eq","about 43","bad:huge","quiz-0.4") + d(580,"say",RED("tiny nudge, big jump"),"bad:nudge","quiz-0.4"),
 [(380,"eq",RED("3") + " and " + BLUE("4")),(480,"say","Frobenius norm?")], [(640,"eq","√(9 + 16)","answer:nine"),(750,"big","5","answer:five#2")],
 "Singular values: how to undo it, how big it is, how far to trust it", "4.9 Non-negative and tensor factorisation", r'''
// This matrix stretches by 4 toward (0.6, 0.8) and by 2 across it.
const A = [[2.4, -1.6], [3.2, 1.2]], F0 = [[2.4, 0], [3.2, 0]], W = world(5), grid = warp(W, BLUE, 12), ring = loop(W, INK, 9, INK), u = vec(W, RED, 15), v = vec(W, BLUE, 15);
// A line through dots.
const Ln = world(0, { x: [-0.5, 5.5], y: [-0.5, 5.5] }), pts = [[0.5, 1.3], [1.2, 1.1], [2, 2.6], [2.8, 2.2], [3.6, 3.7], [4.4, 3.4], [5, 4.5]], n = pts.length, mx = pts.reduce((s, p) => s + p[0], 0) / n, my = pts.reduce((s, p) => s + p[1], 0) / n, k = pts.reduce((s, [x, y]) => s + (x - mx) * (y - my), 0) / pts.reduce((s, [x]) => s + (x - mx) ** 2, 0);
const sq = pts.map(() => add("rect", { fill: GOLD, "fill-opacity": 0.4 }, Ln.c)), fit = add("line", { stroke: RED, "stroke-width": 11 }, Ln.c); pts.forEach((p) => add("circle", { cx: Ln.X(p[0]), cy: Ln.Y(p[1]), r: 16, fill: INK }, Ln.c));
// Three measures of the same two numbers.
const N = add("g", {}), nr = add("path", { fill: "none", stroke: RED, "stroke-width": 26, "stroke-linecap": "round" }, N), nb = add("path", { fill: "none", stroke: BLUE, "stroke-width": 26, "stroke-linecap": "round" }, N), hy = add("path", { fill: "none", stroke: GOLD, "stroke-width": 20, "stroke-linecap": "round" }, N), t1 = word(N, "lg red"), t2 = word(N, "lg blue"), t3 = word(N, "lg shade");
// Two nearly parallel lines.
const C = world(4), c1 = add("line", { stroke: RED, "stroke-width": 8 }, C.c), c2 = add("line", { stroke: BLUE, "stroke-width": 8 }, C.c), old = add("circle", { r: 20, fill: "none", stroke: INK, "stroke-width": 6 }, C.c), hit = add("circle", { r: 20, fill: INK }, C.c), jump = vec(C, GOLD, 12);
const lineOf = (e, w, m, c) => set(e, { x1: w.X(-9), y1: w.Y(-9 * m + c), x2: w.X(9), y2: w.Y(9 * m + c) });
lesson((t) => {
  const q = t > at("quiz-0.5");
  let M = mix(I2, A, track(0, ["undo", 1.6, 1], ["undo:shrink", 1.8, 0]));
  if (t > at("flat")) M = mix(I2, F0, track(0, ["flat", 1.7, 1]));
  // The pseudoinverse brings the flat ellipse back to a piece of the first axis.
  if (t > at("pinv")) M = mm(mix(I2, [[0.15, 0.2], [0, 0]], go("pinv:flip", 1.8)), F0);
  if (t > at("cond-0.4")) M = A;
  set(W.g, { o: show(0.1, "fit-0.3") + show("cond", "bad-0.3") }); grid(M); ring(M); u(ap(M, [1, 0])); v(ap(M, [0, 1]), t > at("flat") && t < at("cond-0.4") ? 1 - go("flat:nothing", 0.4) : 1);
  set(Ln.g, { o: show("fit", "size-0.3") });
  const g = go("fit:line", 1.6), m = -0.3 + (k + 0.3) * g, c = my - m * mx; lineOf(fit, Ln, m, c); set(fit, { o: go("fit:one") });
  pts.forEach(([x, y], i) => { const e = Ln.X(0) - Ln.X(0), d = Ln.Y(m * x + c) - Ln.Y(y), s = Math.abs(d); set(sq[i], { x: Ln.X(x), y: Math.min(Ln.Y(y), Ln.Y(m * x + c)), width: s, height: s, o: go("fit:smallest-0.8") }); });
  set(N, { o: show("size", "cond-0.3") + go("quiz-0.2") });
  const S = q ? 170 : 145, a = (q ? 3 : 4) * S, b = (q ? 4 : 2) * S, x0 = q ? 260 : 125, y0 = q ? 880 : 640, turn = q ? 0 : go("nuc:adds", 1.1), ex = x0 + a + b * Math.sin(turn * 90 * R), ey = y0 - b * Math.cos(turn * 90 * R), on = q ? 1 : 0;
  set(nr, { d: `M${x0} ${y0}H${x0 + a}` }); set(nb, { d: `M${x0 + a} ${y0}L${ex} ${ey}`, o: q ? 1 : 1 - 0.75 * show("spec", "frob-0.3") });
  const f = q ? go("answer:root", 1) : show("frob:root", "nuc:adds"), z = q ? f : go("frob:root", 1); set(hy, { d: `M${x0} ${y0}L${x0 + a * z} ${y0 - b * z}`, o: f > 0 ? Math.min(1, f * 4) : 0 });
  t1(x0 + a / 2, y0 + 105, q ? "3" : "4"); t2(q ? x0 + a + 60 : x0 + a + 60 + (b / 2 - 60) * turn, q ? y0 - b / 2 + 26 : y0 - (b / 2) * (1 - turn) + 26 + 79 * turn, q ? "4" : "2"); t3(x0 + a / 2 - (q ? 80 : 40), y0 - b / 2 - 40, q ? "5" : "4.47", q ? go("answer:five#2") : show("frob:about", "nuc:adds"));
  set(C.g, { o: show("bad", "quiz-0.3") });
  const w = go("bad:nudge", 2), m1 = 0.5, m2 = 0.56, k1 = 0.2, k2 = 0.29 - 0.18 * w, X = (k1 - k2) / (m2 - m1); lineOf(c1, C, m1, k1); lineOf(c2, C, m2, k2);
  const P0 = [(0.2 - 0.29) / 0.06, 0]; P0[1] = m1 * P0[0] + k1; set(old, { cx: C.X(P0[0]), cy: C.Y(P0[1]) }); set(hit, { cx: C.X(X), cy: C.Y(m1 * X + k1) });
  jump([X, m1 * X + k1 - 0.75], go("bad:jumps"), [P0[0], P0[1] - 0.75]);
});''')
# ---------------------------------------------------------------- 4.9
draw("4.9-nmf-and-tensors", "<span style='font-size:112px;display:block'>Non-negative and tensor factorisation</span>", "hidden-0.3",
 d(330,"say","two hidden habits","hidden","split-0.3") + d(450,"say",RED("breakfast"),"hidden:breakfast","split-0.3") + d(540,"say",BLUE("pasta night"),"hidden:pasta","split-0.3")
 + d(330,"say","left: how much of each habit","split:one","check-0.3") + d(530,"say","top: what each habit buys","split:other","check-0.3")
 + d(330,"eq",RED("2 3 1 0 0 0"),"check:breakfast","nonneg-0.3","word-spacing:20px") + d(440,"eq",BLUE("0 0 1 3 2 1"),"check:plus","nonneg-0.3","word-spacing:20px") + d(570,"eq","2 3 2 3 2 1","check:gives","nonneg-0.3","word-spacing:20px;border-top:5px solid;width:460px")
 + d(330,"say","parts only add, never cancel","nonneg","nmf-0.3") + d(330,"title","NMF","nmf:non-negative","tensor-0.3") + d(500,"say","faces: eyes and noses","nmf:photos","tensor-0.3") + d(600,"say","documents: topics","nmf:documents","tensor-0.3")
 + d(330,"title","tensor","tensor","cp-0.3") + d(500,"say","shoppers × groceries × weeks","tensor:block","cp-0.3")
 + d(330,"title","CP","cp:cp","tucker-0.3") + d(500,"say","each piece: three lists multiplied","cp:piece","tucker-0.3")
 + d(330,"title","Tucker","tucker:tucker","save-0.3") + d(500,"say",OCHRE("small core") + ", one thin table per side","tucker:small","save-0.3")
 + d(330,"say","the whole block","save:block","quiz-0.4") + d(420,"eq","1,000,000","save:million","quiz-0.4") + d(580,"say","ten CP pieces","save:ten","quiz-0.4") + d(670,"eq",RED("3,000"),"save:three","quiz-0.4"),
 [(380,"say","3 breakfasts, no pasta nights"),(550,"say","") ], [(660,"big","9","answer:nine")],
 "Behind a big table, look for simple parts that add up", "4.10 Useful identities", r'''
const Wm = [[1, 0], [2, 0], [0, 1], [0, 2], [1, 1]], Hm = [[2, 3, 1, 0, 0, 0], [0, 0, 1, 3, 2, 1]], Vm = mm(Wm, Hm), S = 108, X0 = 372, Y0 = 420;
const G = add("g", {}), items = ["milk", "cereal", "eggs", "pasta", "tomato", "cheese"].map((s, j) => add("text", { x: X0 + (j + 0.5) * S, "text-anchor": "middle", class: "tiny q", text: s }, G));
// A cell's colour is its share of the two habits.
const tint = (a, b) => (a + b === 0 ? "#e6dfcf" : `rgb(${[0, 1, 2].map((i) => Math.round(([200, 56, 26][i] * a + [31, 95, 168][i] * b) / (a + b))).join()})`);
const V = tiles(G, X0, Y0, S, Vm, INK), Wt = tiles(G, 130, Y0, S, Wm, (v, i, j) => (v ? [RED, BLUE][j] : "#e6dfcf")), Ht = tiles(G, X0, 132, S, Hm, (v, i) => (v ? [RED, BLUE][i] : "#e6dfcf"));
const names = [0, 1, 2, 3, 4].map((i) => add("text", { x: X0 - 22, y: Y0 + (i + 0.5) * S + 14, "text-anchor": "end", class: "tiny q", text: `shopper ${i + 1}` }, G));
const hn = ["breakfast", "pasta night"].map((s, i) => add("text", { x: X0 - 18, y: 132 + (i + 0.5) * S + 14, "text-anchor": "end", class: "tiny " + ["red", "blue"][i], text: s }, G));
const pick = add("rect", { x: 122, y: Y0 + 4 * S - 5, width: 906, height: S + 10, rx: 12, fill: "none", stroke: GOLD, "stroke-width": 10 }, G);
// Faces made of parts.
const F = add("g", {}), face = (x, y, z, parts) => { const g = add("g", { transform: `translate(${x} ${y}) scale(${z})` }, F); add("ellipse", { cx: 0, cy: 0, rx: 100, ry: 128, fill: "none", stroke: parts === 7 ? INK : "#cfc6b2", "stroke-width": 7 }, g); if (parts & 1) for (const s of [-1, 1]) { add("circle", { cx: 40 * s, cy: -32, r: 13, fill: RED }, g); add("path", { d: `M${40 * s - 24} -58Q${40 * s} -76 ${40 * s + 24} -58`, fill: "none", stroke: RED, "stroke-width": 9, "stroke-linecap": "round" }, g); } if (parts & 2) add("path", { d: "M4 -18L-16 30H12", fill: "none", stroke: BLUE, "stroke-width": 10, "stroke-linecap": "round", "stroke-linejoin": "round" }, g); if (parts & 4) add("path", { d: "M-40 66Q0 100 40 66", fill: "none", stroke: GOLD, "stroke-width": 12, "stroke-linecap": "round" }, g); return g; };
const faces = [face(215, 300, 1, 1), face(560, 300, 1, 2), face(905, 300, 1, 4), face(560, 780, 1.5, 7)]; for (const x of [387, 732]) add("text", { x, y: 325, "text-anchor": "middle", class: "lg", text: "+" }, F); const same = add("text", { x: 560, y: 545, "text-anchor": "middle", class: "lg", text: "=", transform: "rotate(90 560 520)" }, F);
// A box drawn in perspective: width, height and depth in pixels.
const cube = (g, x, y, w, h, dp, col, o = 1) => { const b = add("g", { o }, g), k = dp * 0.62, s = { stroke: PAPER, "stroke-width": 3, "stroke-linejoin": "round" }; add("path", { d: `M${x} ${y}h${w}v${h}h${-w}Z`, fill: col, ...s }, b); add("path", { d: `M${x} ${y}l${k} ${-k}h${w}l${-k} ${k}Z`, fill: col, "fill-opacity": 0.72, ...s }, b); add("path", { d: `M${x + w} ${y}l${k} ${-k}v${h}l${-k} ${k}Z`, fill: col, "fill-opacity": 0.5, ...s }, b); return b; };
const T = add("g", {}), weeks = [3, 2, 1, 0].map((w) => { const g = add("g", {}, T); add("rect", { x: 150 - 6, y: 380 - 6, width: 6 * 92 + 12, height: 5 * 92 + 12, rx: 8, fill: PAPER }, g); tiles(g, 150, 380, 92, Vm.map((r, i) => r.map((v, j) => (w ? "" : v))), (v, i, j) => tint(Wm[i][0] * Hm[0][j], Wm[i][1] * Hm[1][j])); return [w, g]; });
const cap = (x, y, s, g, c = "tiny q", a = "middle") => add("text", { x, y, "text-anchor": a, class: c, text: s }, g);
cap(426, 905, "groceries", T, "q"); add("text", { x: 0, y: 0, "text-anchor": "middle", class: "q", text: "shoppers", transform: "translate(125 610) rotate(-90)" }, T); const wk = cap(905, 800, "weeks", T, "q");
// CP: a block as a sum of pieces, each made of three bars.
const P = add("g", {}); cube(P, 110, 250, 200, 200, 130, INK); cap(480, 345, "=", P, "lg");
const pieces = [0, 1, 2].map((i) => { const g = add("g", {}, P), x = [590, 130, 590][i], y = [250, 690, 690][i], c = [RED, BLUE, "#77736a"][i]; cube(g, x, y, 34, 200, 0, c); cube(g, x + 50, y - 16, 200, 34, 0, c); add("path", { d: `M${x} ${y - 16}l90 -90h34l-90 90Z`, fill: c }, g); if (i) cap(x - 60 + (i === 1 ? 0 : 0), y + 95, "+", g, "lg"); return g; });
cap(590 + 17, 505, "shoppers", pieces[0]); cap(590 + 215, 305, "groceries", pieces[0]); cap(590 + 145, 155, "weeks", pieces[0], "tiny q", "start");
// Tucker: a small core and a thin table for each side.
const U = add("g", {}); cube(U, 110, 250, 200, 200, 130, INK); cap(470, 345, "=", U, "lg");
const core = cube(U, 560, 560, 110, 110, 80, GOLD), arms = [cube(U, 420, 560, 110, 260, 0, RED), cube(U, 740, 560, 260, 110, 0, BLUE), add("path", { d: "M640 480l150 -150h110l-150 150Z", fill: "#77736a" }, U)];
[["core", 615, 725, "shade"], ["shoppers", 475, 870, "red"], ["groceries", 870, 725, "blue"], ["weeks", 900, 400, "q"]].forEach(([s, x, y, c], i) => { const e = cap(x, y, s, i ? U : core, "tiny " + c); if (i) arms[i - 1].lbl = e; });
// The new shopper.
const N = add("g", {}); ["milk", "cereal", "eggs", "pasta", "tomato", "cheese"].forEach((s, j) => cap(X0 + (j + 0.5) * S, 330, s, N)); cap(X0 - 18, 415, "one breakfast", N, "tiny red", "end"); cap(X0 - 18, 645, "new shopper", N, "tiny q", "end");
tiles(N, X0, 350, S, [Hm[0]], (v) => (v ? RED : "#e6dfcf")); const newR = tiles(N, X0, 580, S, [Hm[0].map((v) => 3 * v)], (v) => (v ? RED : "#e6dfcf")), times = add("text", { x: X0 + 1.5 * S, y: 535, "text-anchor": "middle", class: "red", text: "× 3" }, N), box = add("rect", { x: X0 + S, y: 580, width: S, height: S, rx: 10, fill: "none", stroke: GOLD, "stroke-width": 9 }, N);
lesson((t) => {
  set(G, { o: show(0.1, "nmf-0.2") });
  const sp = go("split:thin", 1), hid = go("hidden:breakfast", 0.4);
  items.forEach((e) => set(e, { y: Y0 - 18 - (Y0 - 132) * sp }));
  V.forEach((r, i) => r.forEach(({ c, e, t: txt }, j) => { const a = Wm[i][0] * Hm[0][j], b = Wm[i][1] * Hm[1][j], on = a + b > 0; set(c, { o: go(0.2 + (i * 6 + j) * 0.05, 0.3) }); const lit = (a && t > at("hidden:breakfast")) || (b && t > at("hidden:pasta")) || (t > at("hidden:pasta")); set(e, { fill: on ? (lit ? tint(t > at("hidden:breakfast") ? a : 0, t > at("hidden:pasta") ? b : 0) : INK) : "#e6dfcf" }); set(txt, { class: on ? "on" : "bare q" }); }));
  Wt.forEach((r, i) => r.forEach(({ c, t: x }, j) => set(c, { o: go(`split:one+${0.1 * i}`), transform: `translate(${60 * (1 - go(`split:one+${0.1 * i}`))} 0)` }))); Ht.forEach((r) => r.forEach(({ c }, j) => set(c, { o: go(`split:other+${0.06 * j}`), transform: `translate(0 ${60 * (1 - go(`split:other+${0.06 * j}`))})` })));
  [Wt, Ht].forEach((m) => m.forEach((r) => r.forEach(({ t: x }) => { if (x.textContent === "0") set(x, { class: "bare q" }); })));
  names.forEach((e) => set(e, { o: 1 - go("split:thin", 0.4) })); hn.forEach((e) => set(e, { o: go("split:other") }));
  set(pick, { o: show("check:last", "nonneg-0.2") });
  set(F, { o: show("nmf", "tensor-0.3") }); faces.forEach((g, i) => set(g, { o: go(i < 3 ? at("nmf") - 0.3 + i * 0.4 : "nmf:faces") })); set(same, { o: go("nmf:faces") });
  set(T, { o: show("tensor", "cp-0.3") }); weeks.forEach(([w, g]) => { const k = w ? go(`tensor:stack+${((w - 1) * 0.35).toFixed(2)}`, 0.7) : 1; set(g, { transform: `translate(${w * 62 * k} ${-w * 62 * k})`, o: w ? Math.min(1, k * 3) : 1 }); }); set(wk, { o: go("tensor:stack") });
  set(P, { o: show("cp", "tucker-0.3") + show("save", "quiz-0.4") }); const late = t > at("save-0.3"); pieces.forEach((g, i) => set(g, { o: late ? 1 : go(i ? `cp:few+${i * 0.4}` : "cp:piece") }));
  set(U, { o: show("tucker", "save-0.3") }); set(core, { o: go("tucker:small") }); arms.forEach((g, i) => { const o = go(`tucker:thin+${i * 0.35}`); set(g, { o }); if (g.lbl) set(g.lbl, { o }); });
  set(N, { o: go("quiz-0.1") }); newR[0].forEach(({ c, t: x }, j) => { set(c, { o: j === 1 ? go("answer:nine") : go("answer:nine+0.6") }); if (x.textContent === "0") set(x, { class: "bare q" }); }); set(times, { o: go("quiz:three") }); set(box, { o: 1 });
});''')
# ---------------------------------------------------------------- 4.10
draw("4.10-useful-identities", "Useful identities", "block-0.3",
 d(330,"eq",mx([[RED("<i>A</i>"),"<i>B</i>"],["<i>C</i>",BLUE("<i>D</i>")]]),"block","schur-0.3") + d(590,"say","eliminate whole blocks","block:elimination","schur-0.3")
 + d(330,"eq",BLUE("<i>D</i>") + " − <i>C</i>" + RED("<i>A</i>" + INV) + "<i>B</i>","schur:d","gauss-0.3") + d(450,"say","Schur complement","schur:called","gauss-0.3") + d(620,"eq","5 − 2 · ¼ · 2 = " + BLUE("4"),"small:minus","gauss-0.3","font-size:84px")
 + d(330,"say","variance of <i>y</i>","gauss:variance","wood-0.3") + d(420,"eq",OCHRE("5"),"gauss:five","wood-0.3") + d(570,"say","once you know <i>x</i>","gauss:once","wood-0.3") + d(660,"eq",BLUE("4"),"gauss:four","wood-0.3")
 + d(330,"say","second shortcut","wood","wood:changes-0.3") + d(330,"say","a small change: start again?","wood:changes","update-0.3") + d(330,"say","Woodbury identity","update:woodbury","kron-0.3")
 + d(450,"mid","(<i>A</i> + <i>UCV</i> )" + INV + " =","update:keep","kron-0.3") + d(530,"mid","<i>A</i>" + INV + " − <i>A</i>" + INV + "<i>U</i>" + RED("<i>M</i>" + INV) + "<i>VA</i>" + INV,"update:keep","kron-0.3") + d(610,"mid q","<i>M</i> = <i>C</i>" + INV + " + <i>VA</i>" + INV + "<i>U</i>","update:small","kron-0.3") + d(740,"say","invert only " + RED("2 × 2"),"cost:only","kron-0.3")
 + d(330,"big","<i>A</i> " + OX + " <i>B</i>","kron","quiz-0.4") + d(530,"say","every entry of <i>A</i> times all of <i>B</i>","kron:replace","fractal-0.3") + d(530,"say","again and again","fractal","inv-0.3")
 + d(530,"mid","(<i>A</i> " + OX + " <i>B</i>)" + INV + " = <i>A</i>" + INV + " " + OX + " <i>B</i>" + INV,"inv:invert","quiz-0.4","white-space:nowrap;font-size:56px") + d(640,"say","K-FAC uses this","inv:optimisers","quiz-0.4"),
 [(380,"eq","2 × 2 " + OX + " 3 × 3")], [(640,"big","6 × 6","answer")],
 "Find the small matrix hiding inside the big one", "5.1 Limits and continuity", r'''
// A big matrix of random tiles, with a small one inside.
const I = add("g", {}), rnd = dice(400, 3), pale = rnd.map((p, k) => add("rect", { x: 100 + (k % 20) * 46 + 2, y: 80 + Math.floor(k / 20) * 46 + 2, width: 42, height: 42, rx: 5, fill: INK, "fill-opacity": (0.25 + 0.6 * Math.abs(Math.sin(p[0] * 3))).toFixed(2) }, I)), small = [];
for (const i of [9, 10]) for (const j of [9, 10]) small.push(pale[i * 20 + j]);
// Blocks.
const B = add("g", {}), bk = [["A", 100, 80, 560, 560, RED], ["B", 675, 80, 330, 560, "#9a968c"], ["C", 100, 655, 560, 330, "#9a968c"], ["D", 675, 655, 330, 330, BLUE]].map(([n, x, y, w, h, c]) => { const g = add("g", {}, B); add("rect", { x, y, width: w, height: h, rx: 10, fill: c }, g); const l = add("text", { x: x + w / 2, y: y + h / 2 + 42, "text-anchor": "middle", class: "xl on", "font-style": "italic", text: n }, g); return [g, l, n]; });
const zero = add("text", { x: 380, y: 862, "text-anchor": "middle", class: "xl q", text: "0" }, B), left = add("text", { x: 840, y: 838, "text-anchor": "middle", class: "on", "font-style": "italic", text: "" }, B);
add("tspan", { text: "D − CA" }, left); const m1 = add("tspan", { dy: -18, "font-size": 34, "font-style": "normal", text: "−1" }, left); add("tspan", { dy: 18, text: "B" }, left);
// A cloud with covariance [[4, 2], [2, 5]], and a slice of it.
const W = world(7), dots = dice(420, 21).map((p) => ap([[2, 0], [1, 2]], p)).map(([x, y]) => [x, add("circle", { cx: W.X(x), cy: W.Y(y), r: 7, fill: INK }, W.c)]), cut = add("line", { x1: W.X(2), x2: W.X(2), y1: 75, y2: 1005, stroke: BLUE, "stroke-width": 7, "stroke-dasharray": "4 15", "stroke-linecap": "round" }, W.c), all = add("line", { x1: W.X(-6), x2: W.X(-6), stroke: GOLD, "stroke-width": 24, "stroke-linecap": "round" }, W.g), some = add("line", { x1: W.X(2), x2: W.X(2), stroke: BLUE, "stroke-width": 24, "stroke-linecap": "round" }, W.g);
word(W.g, "q", "end")(1010, W.Y(0) + 56, "x"); word(W.g, "q", "start")(W.X(0) + 20, 125, "y");
// The old inverse, less a small correction.
const O = add("g", {}), old = add("g", {}, O); block(old, 0, 0, 400, 400, INK); add("text", { x: 190, y: 226, "text-anchor": "middle", class: "xl on", "font-style": "italic", text: "A" }, old); const oi = add("text", { x: 262, y: 160, "text-anchor": "middle", class: "on", text: "−1" }, old);
const chg = add("g", {}, O); block(chg, 640, 340, 40, 400, RED); block(chg, 700, 340, 320, 40, RED); add("text", { x: 570, y: 565, "text-anchor": "middle", class: "lg", text: "+" }, chg); add("text", { x: 860, y: 450, "text-anchor": "middle", class: "red", text: "small change" }, chg);
const cor = add("g", {}, O); add("text", { x: 550, y: 565, "text-anchor": "middle", class: "lg", text: "−" }, cor); block(cor, 610, 340, 40, 400, "#77736a"); const core = block(cor, 665, 340, 40, 40, RED); block(cor, 720, 340, 300, 40, "#77736a"); const two = add("text", { x: 685, y: 310, "text-anchor": "middle", class: "red", text: "2 × 2" }, cor), th = add("text", { x: 300, y: 800, "text-anchor": "middle", class: "q", text: "1000 × 1000" }, O);
// Kronecker: each entry becomes a block.
const K = add("g", {}), Am = [[1, 2], [3, 4]], Bm = [[1, 0], [1, 1]], cols = [[RED, BLUE], [GOLD, "#77736a"]], sA = tiles(K, 0, 0, 180, Am, (v, i, j) => cols[i][j], "lg on"), sB = add("g", {}, K), big = add("g", {}, K);
tiles(sB, 645, 65, 160, Bm, (v) => (v ? INK : "#e6dfcf"), "lg on"); ox(sB, 575, 225);
const quad = Am.map((r, i) => r.map((a, j) => { const g = add("g", {}, big); tiles(g, 280 + j * 290, 440 + i * 290, 140, Bm.map((q) => q.map((v) => a * v)), (v) => (v ? cols[i][j] : "#e6dfcf"), "lg on").flat().forEach(({ t }) => { if (t.textContent === "0") set(t, { class: "lg bare q" }); }); return g; }));
// The pattern [[1, 0], [1, 1]] multiplied by itself, up to 128 by 128.
const Fr = add("g", {}), pow = [1, 2, 3, 4, 5, 6, 7].map((n) => { const N = 2 ** n, s = 900 / N, gap = Math.min(4, s * 0.08); let d = ""; for (let i = 0; i < N; i++) for (let j = 0; j <= i; j++) if ((i & j) === j) d += `M${(110 + j * s + gap).toFixed(1)} ${(90 + i * s + gap).toFixed(1)}h${(s - 2 * gap).toFixed(1)}v${(s - 2 * gap).toFixed(1)}h${(2 * gap - s).toFixed(1)}Z`; return add("path", { d, fill: RED }, Fr); });
const fn = add("text", { x: 1010, y: 150, "text-anchor": "end", class: "lg q" }, Fr);
const Z = add("g", {}); tiles(Z, 110, 130, 110, [["", ""], ["", ""]], RED); ox(Z, 425, 240); tiles(Z, 520, 75, 110, [["", "", ""], ["", "", ""], ["", "", ""]], BLUE);
const six = [0, 1].map((i) => [0, 1].map((j) => { const g = add("g", {}, Z); tiles(g, 275 + j * 290, 440 + i * 290, 92, [["", "", ""], ["", "", ""], ["", "", ""]], (v, a, b) => BLUE); return g; }));
lesson((t) => {
  set(I, { o: show(0.1, "block-0.2") }); const f = go("intro:shortcuts", 1); pale.forEach((e) => { if (!small.includes(e)) e.style.opacity = (1 - 0.75 * f) * go(0.2, 0.8); }); small.forEach((e) => set(e, { fill: f > 0.5 ? RED : INK, "fill-opacity": f > 0.5 ? 1 : 0.6 }));
  set(B, { o: show("block", "gauss-0.3") });
  const e1 = go("block:elimination", 1.4), num = t > at("small:four-0.1"), el2 = go("small:leaves", 0.8), gone = num ? el2 : e1;
  bk.forEach(([g, l, n]) => { const v = { A: "4", B: "2", C: "2", D: el2 > 0.5 ? "4" : "5" }[n]; l.textContent = num ? v : n; if (num) l.removeAttribute("font-style"); else l.setAttribute("font-style", "italic"); set(g, { o: n === "C" ? 1 - 0.82 * gone : 1 }); set(l, { o: n === "C" ? 1 - gone : n === "D" && !num ? 1 - go("schur:d-0.3", 0.3) : 1 }); });
  set(zero, { o: gone }); set(left, { o: num ? 0 : go("schur:d") });
  set(W.g, { o: show("gauss", "wood-0.3") }); const know = go("gauss:once", 0.8);
  dots.forEach(([x, e], i) => set(e, { o: go(`gauss+${(i % 20) * 0.03}`, 0.3) * (1 - 0.85 * know * (Math.abs(x - 2) < 0.35 ? 0 : 1)) })); set(cut, { o: know });
  const r5 = Math.sqrt(5) * go("gauss:five", 0.8), r4 = 2 * go("gauss:four", 0.8); set(all, { y1: W.Y(-r5), y2: W.Y(r5), o: go("gauss:five", 0.2) }); set(some, { y1: W.Y(1 - r4), y2: W.Y(1 + r4), o: go("gauss:four", 0.2) });
  set(O, { o: show("wood", "kron-0.3") }); set(old, { transform: "translate(100 340)" }); set(oi, { o: t < at("wood:changes") ? go("wood:inverted") : t < at("update:keep") ? 1 - go("wood:changes", 0.3) : go("update:keep") });
  set(chg, { o: show("wood:changes", "update:keep-0.4") }); set(cor, { o: go("update:subtract") }); set(two, { o: go("cost:two#2") }); set(core, { transform: "" }); set(th, { o: go("cost:thousand") });
  set(K, { o: show("kron", "fractal-0.2") });
  const mv = go("kron:replace", 1); sA.forEach((r, i) => r.forEach(({ c }, j) => set(c, { transform: "translate(140 45)", o: go("kron:kronecker-0.3") }))); set(sB, { o: go("kron:replace") });
  quad.forEach((r, i) => r.forEach((g, j) => { const k = go(at("kron:copy") - 0.3 + (i * 2 + j) * 0.55, 0.7); set(g, { o: Math.min(1, 2 * k), transform: `translate(${(1 - k) * (230 + j * 180 - 420 - j * 290)} ${(1 - k) * (135 + i * 180 - 580 - i * 290)})` }); }));
  set(Fr, { o: show("fractal", "quiz-0.4") }); const n = Math.min(6, Math.floor(Math.max(0, (t - at("fractal") - 0.2) / 0.85))); pow.forEach((e, i) => set(e, { o: i === n ? 1 : 0 })); set(fn, { text: `${2 ** (n + 1)} × ${2 ** (n + 1)}` });
  set(Z, { o: go("quiz") }); six.forEach((r, i) => r.forEach((g, j) => set(g, { o: go(`answer+${(i * 2 + j) * 0.3}`) })));
});''')
