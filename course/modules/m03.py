"""Module 3, Matrices and linear systems: words and pictures of its twelve lessons."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from build import *

ILA = "Margalit and Rabinoff, Interactive Linear Algebra (free): https://textbooks.math.gatech.edu/ila/"
MIT = "Gilbert Strang, MIT 18.06 Linear Algebra (free lectures): https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/"
EOLA = "3Blue1Brown, Essence of Linear Algebra: https://www.3blue1brown.com/topics/linear-algebra"

script("3.1-a-matrix-moves-space", title="A matrix moves space", yt="A Matrix Is a Way to Move Space | ML Math 3.1",
 about="A matrix looks like a block of numbers. It is really an instruction for moving every point of the plane at once. This lesson takes hold of a sheet of graph paper, moves it, and shows that two arrows are enough to describe the whole move. Their landing spots are the columns of the matrix.",
 learn=["What makes a move linear", "Why the columns of a matrix are landing spots", "How to find where any point lands", "What stretches, rotations, shears and squashes look like", "What a matrix does in a neural network layer"],
 refs=[MML + " (chapter 2)", EOLA, ILA + " (chapter 3)"], tags=["matrix explained", "linear transformation", "matrices", "linear algebra"],
 lines=[
 ("grid","Here is a sheet of graph paper. Take hold of it, and move the whole thing.",.7,"Moving the whole plane"),
 ("rules","A move is linear when straight lines stay straight, parallel and evenly spaced, and the centre stays where it is.",.8),
 ("bad","Bend the lines, and it is not linear. Shift the centre, and it is not linear either.",.8),
 ("basis","To describe a linear move, watch just two arrows. Red, one step right. Blue, one step up.",.7,"Two arrows are enough"),
 ("land","After the move, red lands on two, one. Blue lands on minus one, one.",.8),
 ("matrix","Write the two landing spots side by side, as columns. That is a matrix.",.9,"The matrix"),
 ("point","Now take any point, such as two, one. To get there, you take two reds and one blue.",.8,"Where any point lands"),
 ("follow","Move the plane, and it is still two reds and one blue. Only now they are the new ones.",.8),
 ("sum","So it lands on three, three.",.9),
 ("stretch","Other columns give other moves. This one stretches.",.9,"Four common moves"),
 ("rotate","This one rotates.",.9),
 ("shear","This one leans everything over. It is called a shear.",.9),
 ("flat","And this one squashes the whole plane onto a line.",.9),
 ("ml","A layer of a neural network does this to your data: one matrix move, then usually a shift and a small bend.",.8,"Why ML cares"),
 ("quiz","Your turn. Red lands on zero, one, and blue lands on minus one, zero. What is the move?",4,"Your turn"),
 ("answer","Red points up, and blue points left. It is a quarter turn.",.8),
 ("end","The columns of a matrix are where the two arrows land.",1)])
script("3.2-matrix-multiplication", title="Matrix times vector, matrix times matrix", yt="Matrix Multiplication, Seen Four Ways | ML Math 3.2",
 about="Multiplying two matrices means doing one move after another. This lesson turns the plane, leans it over, and reads the product straight off the picture. Then it works out one small product in four different ways, and shows when the sizes of two matrices fit together.",
 learn=["Why a matrix product is one move after another", "Why it is read from right to left, and why order matters", "Four ways to see the same product: entries, columns, rows and layers", "How to tell which sizes fit"],
 refs=[MML + " (chapter 2)", MIT + " (lecture 3)", EOLA], tags=["matrix multiplication", "linear algebra", "composition of transformations", "outer product"],
 lines=[
 ("turn","Turn the plane by a quarter. Then lean it over, with a shear.",.7,"Two moves in a row"),
 ("one","Two moves. But the result is a single move too, so it has a matrix of its own.",.7),
 ("red","Follow red. The turn sends it to zero, one. The shear sends that to one, one.",.7),
 ("blue","Follow blue. The turn sends it to minus one, zero. The shear leaves it there.",.7),
 ("prod","Those two landing spots are the columns of the product. To multiply matrices is to do one move after another.",.8,"The product"),
 ("order","Read it from right to left. The move on the right happens first.",.7),
 ("swap","Order matters. Lean first and then turn, and you end up somewhere else.",.9),
 ("nums","Now the arithmetic. Here are two new matrices, and four ways to multiply them.",.6,"Four ways to multiply"),
 ("entry","One. Each number is a row dotted with a column. One, two, with two, one. That makes four.",.8),
 ("cols","Two. Work in columns. The left matrix moves each column of the right one.",.8),
 ("rows","Three. Work in rows. One of the first row plus two of the second is four, six.",.8),
 ("outer","Four. A column times a row fills a whole table. Make one for each pair, and add them.",1),
 ("size","The sizes have to fit. Two by three, times three by four. The threes meet and vanish, and two by four is left.",.8,"When sizes fit"),
 ("quiz","Your turn. What size is a five by two, times a two by seven?",3.5,"Your turn"),
 ("answer","The twos vanish. Five by seven.",.8),
 ("end","To multiply matrices is to do one move, and then another.",1)])
script("3.3-special-matrices", title="Special matrices", yt="6 Special Matrices You Can Recognise at a Glance | ML Math 3.3",
 about="A few kinds of matrix turn up again and again in machine learning, and each one is a simple move. This lesson looks at the identity, diagonal, triangular, permutation, orthogonal and symmetric matrices, one picture at a time.",
 learn=["What each special matrix does to the plane", "How to recognise it from its numbers", "Why diagonal and triangular matrices are cheap to work with", "Why orthogonal matrices are easy to undo", "Where symmetric matrices come from in ML"],
 refs=[MML + " (chapters 2 and 3)", MIT], tags=["identity matrix", "diagonal matrix", "orthogonal matrix", "symmetric matrix", "permutation matrix"],
 lines=[
 ("intro","Some matrices turn up again and again. Each one has a pattern, and each pattern is a simple move.",.7,"Identity"),
 ("ident","Ones on the diagonal, zeros everywhere else. This is the identity. It does nothing.",.8),
 ("diag","A diagonal matrix stretches along the axes. Here, twice as wide and half as tall.",.7,"Diagonal"),
 ("easy","It is the easiest kind to work with. Each number just scales its own coordinate.",.8),
 ("tri","A triangular matrix has only zeros on one side of the diagonal. It leans and stretches, but the red arrow keeps its direction.",.8,"Triangular"),
 ("perm","A permutation has a single one in every row and every column. It puts the coordinates in a new order. Here, x and y trade places.",.9,"Permutation"),
 ("orth","An orthogonal matrix turns or flips the plane, and never stretches it. Lengths and angles all survive.",.8,"Orthogonal"),
 ("undo","And it is easy to undo. Swap its rows and columns, and you have the move that takes you back.",.9),
 ("sym","A symmetric matrix is its own mirror image across the diagonal.",.7,"Symmetric"),
 ("axes","It stretches along directions that meet at a right angle. Here, it doubles along one, and leaves the other alone.",.9),
 ("ml","In machine learning, a covariance matrix records how features vary together. Height with weight is the same as weight with height, so it is always symmetric.",.8,"Why ML cares"),
 ("quiz","Your turn. Three and five on the diagonal, zeros elsewhere. What does it do?",4,"Your turn"),
 ("answer","It is diagonal. Three times wider, five times taller.",.8),
 ("end","Learn the pattern of the numbers, and you can see the move.",1)])
script("3.4-transpose-and-trace", title="Transpose and trace", yt="Transpose and Trace: Two Small Tools You Will Use Forever | ML Math 3.4",
 about="The transpose turns rows into columns. The trace adds up the diagonal. Both look too simple to matter, and both are everywhere in machine learning. This lesson uses three people rating two films to show what each one is for.",
 learn=["What the transpose does to a table", "Writing a dot product with a transpose", "What AᵀA compares, and why it is symmetric", "Why the transpose of a product swaps the order", "What the trace is, and why tr(AB) = tr(BA)"],
 refs=[MML + " (chapter 2, and chapter 4 for the trace)", "Petersen and Pedersen, The Matrix Cookbook: https://www2.imm.dtu.dk/pubdb/pubs/3274-full.html"], tags=["matrix transpose", "trace of a matrix", "gram matrix", "linear algebra"],
 lines=[
 ("table","Three people rate two films. Each person is a row, and each film is a column.",.7,"A table of ratings"),
 ("flip","Now flip the table over its diagonal. Films become rows, and people become columns. This is the transpose.",.8,"The transpose"),
 ("same","No number is lost. What was in row three, column one, is now in row one, column three.",.8),
 ("dot","It gives us a neat way to write a dot product. Lay the first vector on its side, multiply, and you get eight.",.8),
 ("gram","Now do that with the whole table. The transpose, times the table, dots every film with every film.",.8,"Comparing every pair"),
 ("symm","The result is always symmetric. Film one with film two is the same as film two with film one.",.8),
 ("rule","One rule to remember. When you transpose a product, the order swaps. The sizes only fit that way round.",.9,"Transposing a product"),
 ("trace","Next, the trace. Add up the diagonal. Forty two plus thirty is seventy two.",.8,"The trace"),
 ("mean","That is every rating, squared and added up. One number for the size of the whole table.",.8),
 ("cyc","Multiply in the other order, and you compare people instead. The table is bigger, and the numbers are different. But the trace is still seventy two.",.9),
 ("ml","You will meet both again. The transpose carries errors backwards through a neural network. The trace turns a whole matrix into one number.",.8,"Why ML cares"),
 ("quiz","Your turn. What is the trace of this matrix?",3.5,"Your turn"),
 ("answer","Two plus three is five. The nine and the seven do not count.",.8),
 ("end","The transpose swaps rows and columns. The trace adds the diagonal.",1)])
script("3.5-solving-linear-systems", title="Solving linear systems", yt="Solving Linear Systems: Elimination You Can See | ML Math 3.5",
 about="Two equations, two unknowns. Each equation is a line, and the answer is where they cross. This lesson shows what elimination does to the picture: the lines turn, but the crossing point never moves. Then it does the same with three unknowns, and shows how a system can have no answer, or endlessly many.",
 learn=["Why the solution is a crossing point", "What subtracting one row from another does to the picture", "Gaussian elimination and row echelon form", "Solving from the bottom up", "When there is no solution, one, or infinitely many"],
 refs=[MML + " (chapter 2)", ILA + " (chapter 1)", MIT + " (lectures 1 and 2)"], tags=["gaussian elimination", "row echelon form", "systems of equations", "linear systems"],
 lines=[
 ("menu","One coffee and one cake cost five. Three coffees and one cake cost nine. What does each one cost?",.7,"Two equations"),
 ("lines","Each equation is a line. It holds every pair of prices that fits.",.6),
 ("cross","The answer has to fit both, so it is the point where they cross.",.8),
 ("matrix","To solve it, write down only the numbers. The prices we want are left out, and the totals go on the right.",.7,"Elimination"),
 ("trick","Now subtract row one from row two, again and again. The second line turns. But it turns around the crossing point, so the answer never moves.",.8),
 ("elim","Take row one away three times, and the coffees are gone. Minus two cakes is minus six. So a cake costs three.",.8),
 ("back","Put that back into row one, and a coffee costs two.",.9),
 ("stairs","With three unknowns, do the same, one column at a time. Clear the numbers below the first corner. Then below the next.",.9,"Row echelon form"),
 ("ech","The zeros form a staircase. This is row echelon form. Now solve from the bottom up: three, then two, then one.",.9),
 ("none","It can go wrong. If the lines are parallel, they never cross. There is no answer.",.8,"None, one or infinitely many"),
 ("many","And if both equations give the same line, every point on it works.",.8),
 ("three","No answer, one answer, or infinitely many. A linear system has no other options.",.8),
 ("quiz","Your turn. x plus y is four, and x minus y is two. Find x and y.",4.5,"Your turn"),
 ("answer","Add them, and two x is six. So x is three, and y is one.",.8),
 ("end","Elimination turns the lines, and never moves the answer.",1)])
script("3.6-determinant", title="Determinant", yt="The Determinant Is Just Area | ML Math 3.6",
 about="The determinant is one number that says how much a matrix grows or shrinks area. This lesson measures it with a box and some scissors, finds the formula ad − bc, and then watches the number shrink to zero and turn negative.",
 learn=["Why the determinant is an area factor", "Where ad − bc comes from", "What a zero determinant means", "What a negative determinant means", "Volume in three dimensions, and how ML uses it for probability densities"],
 refs=[MML + " (chapter 4, and chapter 6 for change of variables)", EOLA, ILA + " (chapter 4)"], tags=["determinant", "determinant explained", "area of a parallelogram", "linear algebra"],
 lines=[
 ("square","Take one square of the grid. Its area is one.",.6,"One square of the grid"),
 ("move","Now apply a matrix. The square becomes a slanted shape. How big is it?",.8),
 ("box","Draw a box around it. Four by three is twelve. The pieces outside add up to seven. So five is left.",.8,"Measuring the area"),
 ("name","That is the determinant. This matrix makes every area five times bigger.",.8),
 ("rule","For a two by two, there is a short rule. Multiply along one diagonal, then subtract the other. Three times two, minus one times one. Five.",.9,"The formula"),
 ("slide","Now pull the blue arrow down towards the red one. The area shrinks.",.7,"Zero and negative"),
 ("zero","When they line up, it is zero. The plane has been squashed onto a line, and you cannot undo that.",.9),
 ("neg","Keep going, and it turns negative. The plane has been flipped over, like a sheet of paper.",1),
 ("three","In three dimensions, the same number tells you what happens to volume. Here, it doubles.",.9,"Three dimensions"),
 ("prod","Do one move after another, and their determinants multiply.",.8),
 ("ml","Some generative models rely on this. Stretch a cloud of probability to twice the area, and it must become half as dense.",.9,"Why ML cares"),
 ("quiz","Your turn. Two and three on the diagonal, zeros elsewhere. What is the determinant?",3.5,"Your turn"),
 ("answer","Six. Twice as wide, and three times as tall.",.8),
 ("end","The determinant is how many times bigger every area gets.",1)])
script("3.7-inverse", title="Inverse and when it fails", yt="The Inverse Matrix, and When It Does Not Exist | ML Math 3.7",
 about="The inverse of a matrix runs its move backwards. This lesson uses one to find where a point came from, then looks at what goes wrong: a matrix that squashes the plane flat has no inverse, and one that is nearly flat gives answers you should not trust.",
 learn=["What the inverse does", "How it solves Ax = b", "The recipe for a 2 × 2 inverse", "Why a zero determinant means there is no inverse", "Why nearly flat matrices are risky, and what software does instead"],
 refs=[MML + " (chapter 2)", ILA + " (chapter 3)", "NumPy, numpy.linalg.solve: https://numpy.org/doc/stable/reference/generated/numpy.linalg.solve.html"], tags=["inverse matrix", "singular matrix", "condition number", "linear algebra"],
 lines=[
 ("move","A matrix moves every point of the plane. Can you move them all back?",.8,"Running it backwards"),
 ("undo","Often, yes. The matrix that undoes the move is called the inverse.",.9),
 ("ident","Do the move, undo it, and nothing has changed. Together, they make the identity.",.8),
 ("solve","That solves equations. You know where a point landed: five, three. Where did it start?",.8,"Solving with it"),
 ("apply","Run the move backwards. It started at two, one.",.9),
 ("recipe","For a two by two, there is a recipe. Swap these two. Change the sign of these two. Then divide by the determinant.",.9,"The recipe"),
 ("fail","But what if the determinant is zero? Then the plane is squashed onto a line.",.7,"When it fails"),
 ("pile","These three points all land on the same spot. Now try to go back. Which one was it? Nobody can tell, so there is no inverse.",.9),
 ("near","Almost flat is risky too. These two lines are nearly the same, and they cross at one, one.",.6,"Nearly flat"),
 ("jump","Change one number by a tenth, and the crossing jumps to zero, two. A tiny error becomes a big one.",.9),
 ("code","That is one reason software seldom computes an inverse just to solve equations. It uses elimination instead.",.8,"What software does"),
 ("quiz","Your turn. A matrix doubles everything. What does its inverse do?",3.5,"Your turn"),
 ("answer","It halves everything.",.8),
 ("end","The inverse runs the move backwards, unless something was squashed flat.",1)])
script("3.8-rank-and-four-subspaces", title="Rank and the four fundamental subspaces", yt="Rank and the Four Subspaces, in One Picture | ML Math 3.8",
 about="Some matrices throw information away. Rank counts how many dimensions survive. This lesson follows one matrix that squashes the plane onto a line, and finds all four of its subspaces: where the outputs live, what gets lost, what the matrix listens to, and what it can never reach.",
 learn=["What rank counts", "Column space: everything the matrix can output", "Null space: everything it sends to zero", "Row space and left null space", "The rank-nullity theorem", "Why low rank saves memory in ML"],
 refs=[MML + " (chapter 2)", MIT + " (lecture 10)", "Hu et al., LoRA: Low-Rank Adaptation of Large Language Models: https://arxiv.org/abs/2106.09685"], tags=["matrix rank", "null space", "column space", "four fundamental subspaces", "low rank"],
 lines=[
 ("flat","On the left, every point you can put in. On the right, where the matrix sends it. This one squashes the whole plane onto a line.",.7,"What survives"),
 ("rank","Only one dimension is left. So the rank is one. Rank counts the dimensions that survive.",.8),
 ("col","The line where everything lands is the column space. It holds every output this matrix can give.",.8,"Column space"),
 ("null","So what was lost? Every point on this line is sent to zero. It is called the null space.",.8,"Null space"),
 ("slide","Move an input in that direction, and the output does not change at all.",.9),
 ("row","At a right angle to it is the row space. This is the only direction the matrix listens to.",.8,"Row space"),
 ("left","And on the output side, at a right angle to the column space, is the left null space. The matrix can never reach out there.",.8,"Left null space"),
 ("count","The dimensions always add up. Rank plus null space gives the number of columns. Rank plus left null space gives the number of rows.",.9,"Counting dimensions"),
 ("films","Now think of a thousand people rating five hundred films. If ten themes explain every rating, the rank is at most ten.",.8,"Why ML cares"),
 ("thin","So instead of half a million numbers, you can store two thin matrices, with fifteen thousand. Some methods for training large models use this trick.",.9),
 ("quiz","Your turn. The second row is three times the first. What is the rank?",3.5,"Your turn"),
 ("answer","One. The second row adds nothing new.",.8),
 ("end","Rank counts what survives. The null space is what gets lost.",1)])
script("3.9-change-of-basis", title="Change of basis", yt="Change of Basis: Same Point, New Numbers | ML Math 3.9",
 about="The numbers that describe a point depend on the grid you measure with. This lesson gives a friend a different grid, translates between the two with a matrix, and shows why a messy move can look simple when you pick the right basis.",
 learn=["Why coordinates depend on the basis", "How a matrix translates between two bases", "When to use P and when to use its inverse", "What P D P⁻¹ says, step by step", "Why a good basis makes a problem easier"],
 refs=[MML + " (chapter 2)", EOLA, ILA + " (chapter 5, similarity and diagonalization)"], tags=["change of basis", "basis vectors", "coordinates", "similar matrices"],
 lines=[
 ("point","Here is a point. How would you tell a friend where it is?",.6,"Two grids"),
 ("mine","You count steps on your own grid. Three right, three up.",.8),
 ("hers","But your friend uses a different grid. Their first step is the red arrow, and their second is the blue one.",.8),
 ("count","On that grid, the very same point is two reds and one blue. Two, one.",.8),
 ("same","The point has not moved. Only its description has changed.",.9),
 ("pmat","To translate, write your friend's two steps, measured on your grid, as the columns of a matrix. Call it P.",.8,"Translating"),
 ("fwd","P turns your friend's numbers into yours. Two, one becomes three, three.",.8),
 ("back","To go the other way, use the inverse of P.",.9),
 ("messy","Now look at this move. On your grid, its matrix is hard to read.",.8,"A simpler view"),
 ("clean","But follow your friend's arrows. Red gets twice as long. Blue gets half as long. On their grid, the matrix is diagonal.",.9),
 ("pdp","So here is a recipe. Translate to your friend's grid. Do the simple move. Translate back.",.9),
 ("ml","The right basis can make a hard problem easy. The next module is about how to find it.",.8,"Why ML cares"),
 ("quiz","Your turn. On your friend's grid, a point is at one, one. Where is it on yours?",4.5,"Your turn"),
 ("answer","One red plus one blue. That is one, two.",.8),
 ("end","Same point, new grid, new numbers.",1)])
script("3.10-orthogonality-and-gram-schmidt", title="Orthogonality and Gram-Schmidt", yt="Gram-Schmidt: Subtract the Shadow | ML Math 3.10",
 about="Arrows at right angles are the easiest to work with, but the ones you are given usually lean. Gram-Schmidt straightens them, one shadow at a time. This lesson does it by hand with friendly numbers, and ends with the QR decomposition.",
 learn=["What orthonormal means, and why it is useful", "The Gram-Schmidt steps: scale, find the shadow, subtract, scale", "How to check the result with a dot product", "What Q and R hold in the QR decomposition", "Why orthogonal matrices help deep networks"],
 refs=[MML + " (chapter 3)", MIT + " (lecture 17)", "Saxe, McClelland and Ganguli, Exact solutions to the nonlinear dynamics of learning in deep linear neural networks: https://arxiv.org/abs/1312.6120"], tags=["gram schmidt", "orthonormal basis", "qr decomposition", "orthogonality"],
 lines=[
 ("lean","These two arrows can reach every point of the plane. But they lean the same way, so part of what they say is said twice.",.8,"Arrows that overlap"),
 ("want","We would rather have two at a right angle, each with length one. Such a pair is called orthonormal.",.7),
 ("easy","Then finding coordinates is easy. Just take dot products, with no equations to solve.",.9),
 ("start","The recipe is called Gram-Schmidt. Start with the first arrow. Its length is five, so divide it by five.",.8,"The recipe"),
 ("shadow","Now the second arrow. Find its shadow on the first. The shadow is three long.",.8),
 ("sub","Subtract the shadow. What is left stands at a right angle.",.9),
 ("unit","It is four long, so divide by four. Done.",.8),
 ("check","Check with a dot product. Minus point four eight, plus point four eight. Zero.",.9),
 ("more","With a third arrow, do the same. Take away its shadow on the arrows you already have, and keep what stands up.",.9,"More dimensions"),
 ("qr","Written as matrices, this is the QR decomposition. Q holds the tidy arrows. R remembers the lengths and the shadows.",.9,"QR"),
 ("ml","Orthogonal matrices never stretch a signal. So some deep networks start from them, to stop signals from blowing up or fading away.",.8,"Why ML cares"),
 ("quiz","Your turn. Are two, one, and minus one, two, at a right angle?",4,"Your turn"),
 ("answer","Minus two, plus two. Zero. Yes, they are.",.8),
 ("end","Subtract the shadow, and what is left stands at a right angle.",1)])
script("3.11-least-squares", title="Least squares", yt="Least Squares: The Closest Answer When None Is Exact | ML Math 3.11",
 about="Real data almost never fits a formula exactly. Least squares finds the closest answer instead. This lesson fits a line to three measurements of a plant, first by watching the squares, and then by dropping a shadow onto a plane. Both give the same line, and that is linear regression.",
 learn=["Why more equations than unknowns usually have no exact solution", "What least squares makes as small as possible", "Why the best answer is a projection", "Where the normal equations come from", "How this becomes linear regression"],
 refs=[MML + " (chapters 3 and 9)", MIT + " (lectures 15 and 16)", ILA + " (chapter 6)"], tags=["least squares", "normal equations", "linear regression", "projection"],
 lines=[
 ("plant","You measure a plant every week. One centimetre, one again, and then four.",.7,"Three points, no line"),
 ("line","Can one straight line pass through all three? No. We need a start and a slope. That is two unknowns, with three equations.",.8),
 ("best","So ask for the closest line instead. Square every miss, add the squares, and make the total as small as you can.",.8,"The smallest squares"),
 ("tilt","Tilt the line, and watch the total. It is smallest here, at one point five.",.9),
 ("space","Now look again, with geometry. Three heights make one arrow, in three dimensions.",.7,"The shadow again"),
 ("plane","Every straight line gives three heights too. Together, they fill a flat plane.",.8),
 ("drop","Our arrow is not on the plane. The closest point is straight below it. Its shadow.",.8),
 ("right","So the miss is at a right angle to the plane. That is all we need.",.8),
 ("normal","Written down, it becomes the normal equations. A transpose A, times x, equals A transpose b.",.8,"The normal equations"),
 ("solve","Solve them. The plant starts at a half, and grows one and a half every week.",.9),
 ("ml","This is linear regression, one of the oldest tools in machine learning, and still one of the most used.",.8,"Why ML cares"),
 ("quiz","Your turn. You measure one thing three times: two, three and seven. Which single number is closest, in squares?",4.5,"Your turn"),
 ("answer","The average. Four.",.8),
 ("end","When nothing fits exactly, drop straight down to the closest thing that does.",1)])
script("3.12-tensors-broadcasting-einsum", title="Tensors, broadcasting and einsum", yt="Tensors, Broadcasting and Einsum Without the Headache | ML Math 3.12",
 about="In deep learning code, data comes in blocks with many axes. This lesson shows what a tensor's shape means, how broadcasting copies small arrays to fit big ones, and how einsum writes almost any product by naming its axes.",
 learn=["What an axis and a shape are", "Why a batch of photos has four axes", "The broadcasting rule, and when it fails", "How to read an einsum", "Matrix products, traces and transposes as einsums"],
 refs=["NumPy, broadcasting: https://numpy.org/doc/stable/user/basics.broadcasting.html", "NumPy, numpy.einsum: https://numpy.org/doc/stable/reference/generated/numpy.einsum.html", "Vaswani et al., Attention Is All You Need: https://arxiv.org/abs/1706.03762"], tags=["tensors", "numpy broadcasting", "einsum", "tensor shapes"],
 lines=[
 ("one","One number. A row of numbers. A table of numbers. Keep stacking, and you have a tensor.",.8,"Tensors and axes"),
 ("axes","Each direction you can count along is an axis. The shape says how long each axis is. Four, two, three.",.8),
 ("photo","A colour photo is a tensor: height, width, and three colours. A batch of thirty two photos adds one more axis.",.9),
 ("broad","Now add ten to a whole table. You do not have to build a table of tens. The ten is copied to every cell. This is broadcasting.",.9,"Broadcasting"),
 ("row","A row works too. It is copied down, to every row of the table.",.9),
 ("rule","The rule is this. Line the shapes up from the right. Each pair must be equal, or one of them must be one.",.8),
 ("bad","Here, three meets two. That does not fit, so you get an error.",.9),
 ("ein","Einsum is a way to write products with letters. Give every axis a name. A letter missing from the answer is summed away.",.9,"Einsum"),
 ("mat","This says i j, j k, to i k. The j is gone. That is matrix multiplication.",.9),
 ("more","The same idea gives you the dot product, the transpose, and the trace.",1.2),
 ("batch","Put a b in front, and it multiplies a whole batch at once. Attention, inside a language model, is often written this way.",.9,"Why ML cares"),
 ("quiz","Your turn. What does i j, to i, do to a table?",4.5,"Your turn"),
 ("answer","The j is gone, so it adds up every row.",.8),
 ("end","Know your axes, and name the ones you keep.",1)])

# ---------------------------------------------------------------- shared by the pages below
CSS = """.mat { display: inline-grid; gap: 0 0.42em; padding: 0.04em 0.24em; border: solid; border-width: 0 5px; border-radius: 16px; vertical-align: middle; text-align: center; line-height: 1.12; }
.on2 { color: var(--gold-ink); }"""


def mat(rows, cols=("red", "blue"), size=None):
    """A matrix in the right column. `cols` gives the colour of each column."""
    c = "".join(f"<span class='{cols[j] if j < len(cols) else ''}'>{str(v).replace('-', '−')}</span>" for r in rows for j, v in enumerate(r))
    return f"<span class='mat' style='grid-template-columns: repeat({len(rows[0])}, auto){f'; font-size: {size}px' if size else ''}'>{c}</span>"


col = lambda *v, c="": mat([[x] for x in v], (c,))

PRE = r'''
const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b", PAPER = "#f4efe4", RULE = "#d9d1c0", TR = "#eab4a6", TB = "#adc3dd", TG = "#f3d595";
const I2 = [[1, 0], [0, 1]], rot = (a) => [[Math.cos(a * R), -Math.sin(a * R)], [Math.sin(a * R), Math.cos(a * R)]];
const mul = (A, B) => A.map((r) => B[0].map((_, j) => r.reduce((s, v, k) => s + v * B[k][j], 0)));
const ap = (M, [x, y]) => [M[0][0] * x + M[0][1] * y, M[1][0] * x + M[1][1] * y];
const mix = (A, B, s) => A.map((r, i) => r.map((v, j) => v + (B[i][j] - v) * s));
// A matrix that goes from one keyframe to the next: [moment, seconds, matrix or function of 0..1].
const seq = (first, ...keys) => keys.reduce((M, [ref, d, to]) => { const s = go(ref, d); return s <= 0 ? M : typeof to === "function" ? to(s) : mix(M, to, s); }, first);
let count = 0;
// A plane with a second grid on top that can be moved.
const space = (parent = "art", x = [-5, 5], y = [-5, 5], box = [95, 75, 930, 930]) => {
  const g = add("g", {}, parent), P = plane({ x, y, box, parent: g }), id = "clip" + count++, K = 14;
  add("rect", { x: box[0], y: box[1], width: box[2], height: box[3] }, add("clipPath", { id }, g));
  const inside = add("g", { "clip-path": `url(#${id})` }, g), grid = add("path", { fill: "none", stroke: "#7f97b5", "stroke-width": 3 }, inside);
  const pt = ([a, b]) => `${P.X(a).toFixed(1)} ${P.Y(b).toFixed(1)}`;
  return {
    g, P, inside, pt,
    grid: (M, o = 1) => { let d = ""; for (let k = -K; k <= K; k++) d += `M${pt(ap(M, [k, -K]))}L${pt(ap(M, [k, K]))}M${pt(ap(M, [-K, k]))}L${pt(ap(M, [K, k]))}`; set(grid, { d, o }); },
    warp: (f, o = 1) => { let d = ""; for (let k = -8; k <= 8; k++) for (const flip of [0, 1]) for (let s = -8; s <= 8; s += 0.25) d += (s === -8 ? "M" : "L") + pt(flip ? f(s, k) : f(k, s)); set(grid, { d, o }); },
    vec: (fill, w = 14) => { const e = add("path", { fill }, g); return ([a, b], [c, e2] = [0, 0], o = 1) => set(e, { d: arrow(P.X(c), P.Y(e2), P.X(a), P.Y(b), w), o }); },
    dot: (fill, r = 17) => { const e = add("circle", { fill, r }, g); return ([a, b], o = 1) => set(e, { cx: P.X(a), cy: P.Y(b), o }); },
    poly: (fill, op = 0.45, stroke = "none") => { const e = add("path", { fill, "fill-opacity": op, stroke, "stroke-width": 5, "stroke-linejoin": "round" }, inside); return (pts, o = 1) => set(e, { d: "M" + pts.map(pt).join("L") + "Z", o }); },
    seg: (stroke, w = 8, dash) => { const e = add("line", { stroke, "stroke-width": w, "stroke-linecap": "round", ...(dash ? { "stroke-dasharray": dash } : {}) }, inside); return ([a, b], [c, d], o = 1) => set(e, { x1: P.X(a), y1: P.Y(b), x2: P.X(c), y2: P.Y(d), o }); },
    label: (text, cls = "", anchor = "middle") => { const e = add("text", { text, class: cls, "text-anchor": anchor }, g); return ([a, b], dx = 0, dy = 0, o = 1) => set(e, { x: P.X(a) + dx, y: P.Y(b) + dy, o }); },
  };
};
// A table of square cells.
const tab = (parent, x, y, w, vals, cls = "lg") => {
  const g = add("g", {}, parent), s = w + 8;
  const cells = vals.map((r, i) => r.map((v, j) => ({ v, r: add("rect", { x: x + j * s, y: y + i * s, width: w, height: w, rx: 8, fill: PAPER, stroke: RULE, "stroke-width": 4 }, g), t: add("text", { x: x + j * s + w / 2, y: y + i * s + w / 2 + (cls === "lg" ? 27 : 16), "text-anchor": "middle", class: cls + " bare", text: typeof v === "number" ? fix(v) : v }, g) })));
  return { g, cells, tint: (f) => cells.forEach((r, i) => r.forEach((c, j) => c.r.setAttribute("fill", f(i, j) || PAPER))), show: (f) => cells.forEach((r, i) => r.forEach((c, j) => set(c.t, { o: f(i, j) }))) };
};
const F = [[0.4, 0.3], [0.8, 0.3], [0.8, 1], [1.3, 1], [1.3, 1.35], [0.8, 1.35], [0.8, 1.75], [1.5, 1.75], [1.5, 2.1], [0.4, 2.1]], UNIT = [[0, 0], [1, 0], [1, 1], [0, 1]];
'''


def lesson(slug, title, first, side, quiz, answer, end, nxt, js, **k):
    page(slug, title, first, side, quiz, answer, end, nxt, PRE + js, css=CSS, **k)


Q = "quiz-0.4"
# ---------------------------------------------------------------- 3.1
lesson("3.1-a-matrix-moves-space", "A matrix moves space", "rules-0.3",
 d(330,"say","lines stay straight, parallel, evenly spaced","rules:straight","bad-0.3") + d(640,"say","the centre stays put","rules:centre","bad-0.3")
 + d(430,"eq","not linear","bad","basis-0.3")
 + d(330,"eq","<span class='red'>red</span>: (1, 0)","basis:red","land-0.2") + d(440,"eq","<span class='blue'>blue</span>: (0, 1)","basis:blue","land-0.2")
 + d(330,"eq","<span class='red'>red</span> → (2, 1)","land:two","point-0.3") + d(440,"eq","<span class='blue'>blue</span> → (−1, 1)","land:minus","point-0.3")
 + d(610,"eq",mat([[2,-1],[1,1]]),"matrix:write","point-0.3","font-size:110px")
 + d(330,"eq","(2, 1)","point:two","stretch-0.3") + d(440,"eq","2 <span class='red'>red</span> + 1 <span class='blue'>blue</span>","point:two#2","stretch-0.3")
 + d(600,"eq",mat([[2,-1],[1,1]])+" "+col(2,1)+" = "+col(3,3,c="shade"),"sum","stretch-0.3","font-size:84px")
 + "".join(d(300,"say",n,f"{i}:{w}",o) + d(430,"eq",mat(m),i,o,"font-size:110px") for n,m,i,w,o in [("stretch",[[2,0],[0,1]],"stretch","stretches","rotate-0.3"),("rotation",[[0,-1],[1,0]],"rotate","rotates","shear-0.3"),("shear",[[1,1],[0,1]],"shear","leans","flat-0.3"),("squash",[[1,1],["½","½"]],"flat","squashes","ml-0.3")])
 + d(300,"mid q","one layer of a network","ml:layer",Q) + d(400,"say","<span class='blue'>matrix move</span>","ml:matrix",Q) + d(500,"say","+ shift","ml:shift",Q) + d(600,"say","+ bend","ml:bend",Q),
 [(388,"eq",mat([[0,-1],[1,0]],size=82))], [(620,"say","a quarter turn","answer:quarter")],
 "The columns are where the two arrows land", "3.2 Matrix multiplication", r'''
const A = [[2, -1], [1, 1]], S = space(), face = S.poly(GOLD, 0.3), red = S.vec(RED), blue = S.vec(BLUE), red2 = S.vec(RED), blue2 = S.vec(BLUE), dot = S.dot(GOLD, 20);
const ln = S.label("(3, 3)", "shade", "start");
lesson((t) => {
  const M = seq(I2, ["grid:take", 1.4, A], ["grid.end+0.9", 1.2, I2], ["rules:parallel", 1.3, [[1, 1], [-0.5, 1]]], ["rules:centre", 1.2, I2], ["land", 1.8, A], ["point-0.4", 0.8, I2], ["follow", 1.8, A],
    ["stretch-0.4", 0.5, I2], ["stretch:stretches-0.2", 1.1, [[2, 0], [0, 1]]], ["rotate-0.4", 0.5, I2], ["rotate:rotates-0.2", 1.1, (s) => rot(90 * s)], ["shear-0.4", 0.5, I2], ["shear:leans-0.2", 1.1, [[1, 1], [0, 1]]], ["flat-0.4", 0.5, I2], ["flat:squashes", 1.2, [[1, 1], [0.5, 0.5]]],
    ["ml-0.4", 0.6, I2], ["ml:matrix", 1, [[1.2, -0.5], [0.4, 1.1]]], ["quiz-0.5", 0.5, I2], ["answer:red", 1.8, (s) => rot(90 * s)]);
  const bend = show("bad:bend", "bad:shift-0.5") + show("ml:bend", "quiz-0.5", 0.8), sh = show("bad:shift", "basis-0.6", 0.8) + show("ml:shift", "quiz-0.5", 0.8), sx = t > at("ml") ? 1 : 2, sy = t > at("ml") ? 1 : 1.4;
  if (bend + sh > 0) S.warp((x, y) => { const [a, b] = ap(M, [x, y]); return [a + sh * sx + 0.55 * bend * Math.sin(b * 1.1), b + sh * sy + 0.55 * bend * Math.sin(a * 0.9)]; });
  else S.grid(M);
  const o = t > at("ml-0.4") && t < at("quiz-0.4") ? 1 - go("ml-0.4", 0.4) : go("basis-0.1", 0.3), r = ap(M, [1, 0]), b = ap(M, [0, 1]);
  red(r, [0, 0], o * (t < at("quiz-0.4") && t < at("basis:red-0.1") ? 0 : 1) * go("basis:red", 0.3)); blue(b, [0, 0], o * go("basis:blue", 0.3));
  face(UNIT.map((p) => ap(M, p)), show("stretch-0.3", "ml-0.4") + go("quiz", 0.4));
  const p = show("point:two", "stretch-0.4"), p2 = show("point:reds", "stretch-0.4"), p3 = show("point:blue", "stretch-0.4");
  red2([2 * r[0], 2 * r[1]], r, p2); blue2([2 * r[0] + b[0], 2 * r[1] + b[1]], [2 * r[0], 2 * r[1]], p3);
  if (p3 > 0) blue(b, [0, 0], 1 - 0.75 * p3);
  dot(ap(M, [2, 1]), p); ln([3, 3], 26, -16, show("sum:three", "stretch-0.4"));
});''')
# ---------------------------------------------------------------- 3.2
lesson("3.2-matrix-multiplication", "Matrix multiplication", "red-0.3",
 d(310,"eq","<span class='red'>red</span> → (0, 1)","red:zero","prod-0.3","font-size:84px") + d(410,"eq","&nbsp; → (1, 1)","red:one","prod-0.3","font-size:84px")
 + d(560,"eq","<span class='blue'>blue</span> → (−1, 0)","blue:minus","prod-0.3","font-size:84px") + d(660,"eq","&nbsp; → (−1, 0)","blue:leaves","prod-0.3","font-size:84px")
 + d(330,"eq",mat([[1,1],[0,1]],())+" "+mat([[0,-1],[1,0]],())+" = "+mat([[1,-1],[1,0]]),"prod","swap-0.3","font-size:76px")
 + d(520,"mid q","<span style='position:absolute;left:18px'>shear</span><span style='position:absolute;left:215px'>turn</span>","prod","swap-0.3")
 + d(610,"mid shade","<span style='position:absolute;left:215px'>first</span>","order:right#2","swap-0.3") + d(610,"mid shade","<span style='position:absolute;left:10px'>second</span>","order:first","swap-0.3")
 + d(330,"eq",mat([[0,-1],[1,0]],())+" "+mat([[1,1],[0,1]],())+" = "+mat([[0,-1],[1,1]]),"swap:turn","nums-0.3","font-size:76px")
 + d(520,"mid q","<span style='position:absolute;left:28px'>turn</span><span style='position:absolute;left:215px'>shear</span>","swap:turn","nums-0.3") + d(660,"say","a different move","swap:somewhere","nums-0.3")
 + d(330,"say","four ways, one answer","nums:four","entry-0.3")
 + "".join(d(300,"say",n,i,o) for n,i,o in [("1. entry by entry","entry","cols-0.3"),("2. column by column","cols","rows-0.3"),("3. row by row","rows","outer-0.3"),("4. table by table","outer","size-0.3")])
 + d(440,"eq","1 × 2 + 2 × 1 = 4","entry:one#2","cols-0.3","font-size:84px")
 + d(440,"eq","2 "+col(1,3)+" + 1 "+col(2,1)+" = "+col(4,7,c="shade"),"cols:moves","rows-0.3","font-size:76px")
 + d(440,"eq","1 "+mat([[2,0]],())+" + 2 "+mat([[1,3]],()),"rows:one","outer-0.3","font-size:84px") + d(560,"eq","= "+mat([[4,6]],("shade","shade")),"rows:four","outer-0.3","font-size:84px")
 + d(440,"eq",mat([[2,0],[6,0]],("red","red")) + " + ","outer:fills","size-0.3","font-size:84px") + d(440,"eq",mat([[2,6],[1,3]],("blue","blue")),"outer:each","size-0.3","font-size:84px; left:300px") + d(670,"eq","= "+mat([[4,6],[7,3]],()),"outer:add","size-0.3","font-size:84px")
 + d(400,"eq","(2 × <span class='shade'>3</span>)(<span class='shade'>3</span> × 4)","size:two",Q) + d(530,"eq","→ 2 × 4","size:two#2",Q),
 [(400,"eq","(5 × 2)(2 × 7) = ?")], [(620,"big","5 × 7","answer:five")],
 "A matrix product is one move, then another", "3.3 Special matrices", r'''
const S = space(), H = [[1, 1], [0, 1]], T90 = rot(90), lean = (s) => [[1, s], [0, 1]], face = S.poly(GOLD, 0.45), red = S.vec(RED), blue = S.vec(BLUE);
const W = add("g", {}), A = tab(W, 130, 570, 180, [[1, 2], [3, 1]]), B = tab(W, 590, 150, 180, [[2, 0], [1, 3]]), C = tab(W, 590, 570, 180, [[4, 6], [7, 3]]);
const Z = add("g", {}), sizes = (g, w, x, y, r, c, f) => { for (let i = 0; i < r; i++) for (let j = 0; j < c; j++) add("rect", { x: x + j * w, y: y + i * w, width: w - 6, height: w - 6, rx: 6, fill: f }, g); };
const z1 = add("g", {}, Z), z2 = add("g", {}, Z), z3 = add("g", {}, Z);
sizes(z1, 100, 130, 250, 2, 3, RED); sizes(z2, 100, 560, 200, 3, 4, BLUE); sizes(z3, 100, 360, 680, 2, 4, INK);
const lab = (g, x, y, s, c) => add("text", { x, y, "text-anchor": "middle", class: c, text: s }, g);
lab(z1, 280, 190, "2 × 3", "red"); lab(z2, 757, 150, "3 × 4", "blue"); lab(z3, 557, 630, "2 × 4", "");
const Y = add("g", {}), y1 = add("g", {}, Y), y3 = add("g", {}, Y); sizes(y1, 70, 200, 170, 5, 2, RED); sizes(y1, 70, 420, 275, 2, 7, BLUE); sizes(y3, 70, 310, 630, 5, 7, INK);
lab(y1, 267, 130, "5 × 2", "red"); lab(y1, 662, 235, "2 × 7", "blue"); 
lesson((t) => {
  const SR = mul(H, T90), RS = mul(T90, H);
  const M = seq(I2, ["turn:turn", 1.2, (s) => rot(90 * s)], ["turn:lean", 1.2, (s) => mul(lean(s), T90)], ["red-0.4", 0.6, I2], ["red:turn", 1.1, (s) => rot(90 * s)], ["red:shear", 1.2, (s) => mul(lean(s), T90)],
    ["blue-0.4", 0.6, I2], ["blue:turn", 1.1, (s) => rot(90 * s)], ["blue:shear", 1.2, (s) => mul(lean(s), T90)], ["swap-0.3", 0.6, I2], ["swap:lean", 0.9, lean], ["swap:turn", 1.1, (s) => mul(rot(90 * s), H)]);
  set(S.g, { o: 1 - go("nums-0.4", 0.4) }); S.grid(M); face(F.map((p) => ap(M, p)), 1);
  const onR = t > at("blue-0.2") && t < at("prod") ? 0.25 : 1, onB = t > at("red-0.2") && t < at("blue-0.2") ? 0.25 : 1;
  red(ap(M, [1, 0]), [0, 0], onR); blue(ap(M, [0, 1]), [0, 0], onB);
  set(W, { o: show("nums", "size-0.4") });
  // Which cells are in play.
  const e = t >= at("entry") && t < at("cols-0.2"), k = t < at("entry.end") ? 0 : Math.min(3, 1 + Math.floor((t - at("entry.end")) / 0.32)), c = t >= at("cols") && t < at("rows-0.2") ? (t < at("cols.end-1") ? 0 : 1) : -1;
  const r = t >= at("rows") && t < at("outer-0.2") ? (t < at("rows.end+0.15") ? 0 : 1) : -1, u = t >= at("outer") ? (t < at("outer:each-0.1") ? 0 : t < at("outer:add") ? 1 : 2) : -1;
  const ei = k >> 1, ej = k & 1;
  A.tint((i, j) => (e && i === ei) ? TR : c >= 0 ? (j ? TB : TR) : r === i ? TR : u === j ? (u ? TB : TR) : 0);
  B.tint((i, j) => (e && j === ej) ? TB : c === j ? TG : r >= 0 ? (i ? TB : TR) : u === i ? (u ? TB : TR) : 0);
  C.tint((i, j) => (e && i === ei && j === ej && t > at("entry:four")) || c === j || r === i || u === 2 ? TG : u === 0 ? TR : u === 1 ? TB : 0);
  C.show((i, j) => { const n = i * 2 + j; return n === 0 ? go("entry:four", 0.3) : go(`entry.end+${((n - 1) * 0.32).toFixed(2)}`, 0.2); });
  const layer = u === 0 ? [[2, 0], [6, 0]] : u === 1 ? [[2, 6], [1, 3]] : [[4, 6], [7, 3]];
  C.cells.forEach((q, i) => q.forEach((x, j) => { x.t.textContent = layer[i][j]; }));
  set(Z, { o: show("size", "quiz-0.4") }); set(z1, { o: go("size:two") }); set(z2, { o: go("size:three#2") }); set(z3, { o: go("size:two#2") });
  set(Y, { o: go("quiz", 0.4) }); set(y3, { o: go("answer:five") });
});''')
# ---------------------------------------------------------------- 3.3
kinds = [("identity",mat([[1,0],[0,1]]),"ident","diag-0.3"),("diagonal",mat([[2,0],[0,"½"]]),"diag","tri-0.3"),("triangular",mat([["1½",1],[0,1]]),"tri","perm-0.3"),("permutation",mat([[0,1],[1,0]]),"perm","orth-0.3"),("orthogonal",mat([[0.87,-0.5],[0.5,0.87]]),"orth","undo-0.3")]
lesson("3.3-special-matrices", "Special matrices", "ident-0.3",
 "".join(d(290,"say",n,i,o) + d(410,"eq",m,i,o,"font-size:110px") for n,m,i,o in kinds)
 + d(730,"mid q","each number scales one coordinate","easy:each","tri-0.3") + d(730,"mid q","red keeps its direction","tri:red","perm-0.3") + d(730,"mid q","(<i>x</i>, <i>y</i>) → (<i>y</i>, <i>x</i>)","perm:here","orth-0.3")
 + d(730,"mid q","lengths and angles survive","orth:lengths","undo-0.3") + d(290,"say","swap rows and columns","undo","sym-0.3") + d(480,"eq",mat([[0.87,0.5],[-0.5,0.87]]),"undo:swap","sym-0.3","font-size:110px")
 + d(290,"say","symmetric","sym","ml-0.3") + d(410,"eq",mat([["1½","<span class='shade'>½</span>"],["<span class='shade'>½</span>","1½"]],()),"sym","ml-0.3","font-size:110px") + d(730,"mid q","× 2 along one, × 1 along the other","axes:doubles","ml-0.3")
 + d(330,"say","covariance","ml:covariance",Q) + d(450,"mid q","darker: varies together more","ml:records",Q) + d(620,"mid","<span class='shade'>height, weight</span> = <span class='shade'>weight, height</span>","ml:same",Q,"white-space:nowrap;font-size:52px"),
 [(388,"eq",mat([[3,0],[0,5]],size=82))], [(620,"say","diagonal","answer:diagonal"),(720,"mid","3 × wider, 5 × taller","answer:three")],
 "Learn the pattern, and you can see the move", "3.4 Transpose and trace", r'''
const S = space("art", [-6, 6], [-6, 6]), ax1 = S.seg(GOLD, 8, "4 18"), ax2 = S.seg(GOLD, 8, "4 18"), face = S.poly(GOLD, 0.6), sq = S.poly(GOLD, 0.45), red = S.vec(RED), blue = S.vec(BLUE), d1 = S.vec("#b57f00"), d2 = S.vec("#b57f00");
const names = ["height", "weight", "age"], C = add("g", {}), V = [[1, 0.7, 0.35], [0.7, 0.9, 0.2], [0.35, 0.2, 0.75]], cell = [];
V.forEach((r, i) => r.forEach((v, j) => cell.push({ i, j, e: add("rect", { x: 330 + j * 215, y: 260 + i * 215, width: 205, height: 205, rx: 8, fill: BLUE, "fill-opacity": v * 0.8, stroke: GOLD, "stroke-width": 0 }, C) })));
names.forEach((n, i) => { add("text", { x: 305, y: 378 + i * 215, "text-anchor": "end", text: n }, C); add("text", { x: 432 + i * 215, y: 225, "text-anchor": "middle", text: n }, C); });
lesson((t) => {
  const Y = [[1.5, 0.5], [0.5, 1.5]];
  const M = seq(I2, ["intro+0.6", 1.1, [[1.2, 0.8], [-0.3, 1.1]]], ["intro+2.4", 1.1, rot(-40)], ["ident-0.6", 0.8, I2], ["diag:stretches", 1.3, [[2, 0], [0, 0.5]]], ["tri-0.4", 0.6, I2], ["tri:leans", 1.4, [[1.5, 1], [0, 1]]], ["perm-0.4", 0.6, I2], ["perm:trade-0.8", 1.4, [[0, 1], [1, 0]]],
    ["orth-0.4", 0.6, I2], ["orth:turns", 1.4, (s) => rot(30 * s)], ["undo:move", 1.4, (s) => rot(30 - 30 * s)], ["sym-0.4", 0.4, I2], ["sym+0.3", 1.4, Y], ["axes-0.4", 0.5, I2], ["axes:doubles-0.3", 1.6, Y], ["quiz-0.6", 0.1, I2], ["answer:diagonal", 1.6, [[3, 0], [0, 5]]]);
  const c = show("ml", "quiz-0.4"); set(S.g, { o: 1 - c }); set(C, { o: c }); S.grid(M);
  const q = go("quiz-0.4", 0.1); face(F.map((p) => ap(M, p)), 1 - q); sq(UNIT.map((p) => ap(M, p)), q);
  const ax = show("axes:directions", "ml-0.3"); ax1([-6, -6], [6, 6], ax); ax2([-6, 6], [6, -6], ax);
  red(ap(M, [1, 0]), [0, 0], 1 - ax); blue(ap(M, [0, 1]), [0, 0], 1 - ax); d1(ap(M, [1, 1]), [0, 0], ax); d2(ap(M, [-1, 1]), [0, 0], ax);
  const m = go("ml:height", 0.3); cell.forEach(({ i, j, e }) => e.setAttribute("stroke-width", i + j === 1 ? 14 * m : 0));
});''')
# ---------------------------------------------------------------- 3.4
lesson("3.4-transpose-and-trace", "Transpose and trace", "flip:films-0.3",
 d(330,"eq","<i>A</i> → <i>A</i><sup>T</sup>","flip:films","dot-0.3","font-size:130px") + d(520,"mid","row 3, column 1","same:row","dot-0.3") + d(600,"mid","→ row 1, column 3","same:now","dot-0.3")
 + d(330,"eq","<i>a</i><sup>T</sup><i>b</i> = <i>a</i> · <i>b</i>","dot:neat","gram-0.3","font-size:120px") + d(520,"eq","3 × 2 + 1 × 2 = 8","dot:multiply","gram-0.3","font-size:84px")
 + d(330,"eq","<i>A</i><sup>T</sup><i>A</i>","gram:transpose","rule-0.3","font-size:130px") + d(520,"mid","every film with every film","gram:every","rule-0.3") + d(620,"mid","<span class='shade'>18 = 18</span>: symmetric","symm:symmetric","rule-0.3")
 + d(330,"eq","(<i>AB</i>)<sup>T</sup> = <i>B</i><sup>T</sup><i>A</i><sup>T</sup>","rule:transpose","trace-0.3","font-size:104px") + d(520,"mid","(4 × <span class='shade'>3</span>)(<span class='shade'>3</span> × 2) fits","rule:sizes","trace-0.3") 
 + d(300,"say","trace","trace:trace","ml-0.3") + d(410,"eq","42 + 30 = <span class='shade'>72</span>","trace:forty","cyc-0.3") + d(560,"mid","25 + 1 + 16 + 4 + 1 + 25","mean:every","cyc-0.3") + d(640,"mid","= <span class='shade'>72</span>","mean:added","cyc-0.3") + d(410,"mid","every person with every person","cyc:people","cyc:trace-0.3")
 + d(410,"eq","26 + 20 + 26 = <span class='shade'>72</span>","cyc:trace","ml-0.3","font-size:80px") + d(560,"eq","tr(<i>AB</i>) = tr(<i>BA</i>)","cyc:still","ml-0.3","font-size:80px")
 + d(330,"say","<span class='red'><i>W</i></span> carries signals forward","ml",Q) + d(540,"say","<span class='blue'><i>W</i><sup>T</sup></span> carries errors back","ml:carries",Q),
 [(400,"say","What is the trace?")], [(620,"eq","2 + 3 = 5","answer:two")],
 "Transpose flips the table, trace adds the diagonal", "3.5 Solving linear systems", r'''
const V = [[5, 1], [4, 2], [1, 5]], people = ["Ann", "Ben", "Cy"], films = ["film 1", "film 2"];
const one = add("g", {}), w = 170, s = w + 8, X0 = 350, Y0 = 300, A = tab(one, X0, Y0, w, V);
const pn = people.map((n) => add("text", { text: n, class: "red" }, one)), fn = films.map((n) => add("text", { text: n, class: "blue" }, one));
const two = add("g", {}), va = tab(two, 0, 0, 160, [[3], [1]]), vb = tab(two, 560, 350, 160, [[2], [2]]), eqs = add("text", { x: 770, y: 545, class: "lg", text: "=" }, two), eight = add("text", { x: 850, y: 560, class: "xl shade", text: "8" }, two);
// Two products, laid out so that every number sits where its row and column cross.
const T2 = V[0].map((_, j) => V.map((r) => r[j])), c1 = 128;
const three = add("g", {}), L1 = tab(three, 130, 580, c1, T2), U1 = tab(three, 575, 135, c1, V), G1 = tab(three, 575, 580, c1, [[42, 18], [18, 30]]);
const four = add("g", {}), L2 = tab(four, 130, 460, c1, V), U2 = tab(four, 440, 150, c1, T2), G2 = tab(four, 440, 460, c1, [[26, 22, 10], [22, 20, 14], [10, 14, 26]]);
[[three, 325, 545, "Aᵀ"], [three, 710, 110, "A"], [four, 262, 425, "A"], [four, 640, 125, "Aᵀ"]].forEach(([g, x, y, n]) => { add("text", { x, y, "text-anchor": "middle", "font-style": "italic", class: "q" }, g).innerHTML = n === "A" ? "A" : 'A<tspan dy="-18" font-size="34" font-style="normal">T</tspan>'; });
const five = add("g", {}), block = (g, x, y, r, c, f, n) => { const h = add("g", {}, g), k = 78; for (let i = 0; i < r; i++) for (let j = 0; j < c; j++) add("rect", { x: x + j * k, y: y + i * k, width: k - 6, height: k - 6, rx: 6, fill: f }, h); add("text", { x: x + (c * k) / 2 - 3, y: y - 28, "text-anchor": "middle", text: n }, h); return h; };
const b1 = add("g", {}, five), b2 = add("g", {}, five);
block(b1, 240, 230, 2, 3, RED, "2 × 3"); block(b1, 560, 190, 3, 4, BLUE, "3 × 4"); block(b2, 300, 600, 4, 3, BLUE, "4 × 3"); block(b2, 620, 640, 3, 2, RED, "3 × 2");
const net = add("g", {}), na = [260, 540, 820].map((y) => [300, y]), nb = [400, 680].map((y) => [820, y]), wires = na.flatMap((p) => nb.map((q) => [p, q]));
wires.forEach(([p, q]) => add("line", { x1: p[0], y1: p[1], x2: q[0], y2: q[1], stroke: RULE, "stroke-width": 7 }, net));
const pf = wires.map(() => add("circle", { r: 17, fill: RED }, net)), pb = wires.map(() => add("circle", { r: 17, fill: BLUE }, net)); [...na, ...nb].forEach(([cx, cy]) => add("circle", { cx, cy, r: 50, fill: INK }, net));
const last = add("g", {}), Z = tab(last, 330, 310, 230, [[2, 9], [7, 3]]);
lesson((t) => {
  set(one, { o: 1 - go("dot-0.4", 0.4) }); const f = go("flip:flip", 1.8), yy = Y0 + 60 * f, xx = X0 - 60 * f, hop = (i, j) => (i === j ? 0 : 1);
  A.cells.forEach((r, i) => r.forEach((c, j) => { const x = xx + (j + (i - j) * f) * s, y = yy + (i + (j - i) * f) * s; set(c.r, { x, y }); set(c.t, { x: x + w / 2, y: y + w / 2 + 27 }); }));
  A.tint((i, j) => (i === 2 && j === 0 && t > at("same:row") ? TG : 0)); A.show((i, j) => go(`table+${0.2 + (i * 2 + j) * 0.12}`, 0.3));
  pn.forEach((e, i) => set(e, { x: xx - 30 + (i * s + w / 2 + 30) * f, y: yy + (i * s + w / 2 + 18) * (1 - f) - 35 * f, "text-anchor": f > 0.5 ? "middle" : "end", o: go("table:person", 0.3) * Math.abs(1 - 2 * f) }));
  fn.forEach((e, j) => set(e, { x: xx + (j * s + w / 2) * (1 - f) - 30 * f, y: yy - 35 * (1 - f) + (j * s + w / 2 + 18) * f, "text-anchor": f > 0.5 ? "end" : "middle", o: go("table:film", 0.3) * Math.abs(1 - 2 * f) }));
  set(two, { o: show("dot", "gram-0.4") }); const l = go("dot:lay", 1.2);
  va.cells.forEach(([c], i) => { const x = 170 + 90 * (1 - l) + i * 168 * l, y = 350 + 84 * l + i * 168 * (1 - l); set(c.r, { x, y }); set(c.t, { x: x + 80, y: y + 107 }); }); va.tint(() => TR); vb.tint(() => TB);
  set(eqs, { o: go("dot:multiply") }); set(eight, { o: go("dot:eight") });
  set(three, { o: show("gram", "rule-0.4") + show("trace", "cyc-0.4") });
  const k = Math.floor(clamp((t - at("gram:dots")) / 2.2) * 3.99), sweeping = t > at("gram:dots") && t < at("symm"), gi = k >> 1, gj = k & 1, tr = t > at("trace:diagonal"), sq = t > at("mean:every");
  L1.tint((i) => (sweeping && i === gi ? TR : 0)); U1.tint((i, j) => (sweeping && j === gj ? TB : sq ? TG : 0));
  G1.tint((i, j) => (sweeping ? (i === gi && j === gj ? TG : 0) : tr ? (i === j ? TG : 0) : t > at("symm") && i !== j ? TG : 0)); G1.show((i, j) => (t < at("gram:dots") ? 0 : i * 2 + j <= k ? 1 : 0));
  set(five, { o: show("rule", "trace-0.4") }); set(b1, { o: go("rule") }); set(b2, { o: go("rule:swaps") });
  set(four, { o: show("cyc", "ml-0.4") }); G2.show((i, j) => go(`cyc:people+${(i + j) * 0.12}`, 0.3)); G2.tint((i, j) => (i === j && t > at("cyc:trace") ? TG : 0));
  set(net, { o: show("ml", "quiz-0.4") }); const back = t > at("ml:carries-0.2"), ph = back ? ((t - at("ml:carries-0.2")) / 1.5) % 1 : clamp((t - at("ml+0.2")) / 1.3);
  wires.forEach(([p, q], i) => { const u = back ? 1 - ph : ph; for (const [e, on] of [[pf[i], !back], [pb[i], back]]) set(e, { cx: p[0] + (q[0] - p[0]) * u, cy: p[1] + (q[1] - p[1]) * u, o: on ? 1 : 0 }); });
  set(last, { o: go("quiz", 0.4) }); Z.tint((i, j) => (i === j && t > at("answer:two") ? TG : 0)); Z.cells[0][1].t.style.opacity = Z.cells[1][0].t.style.opacity = 1 - 0.65 * go("answer:nine");
});''')
# ---------------------------------------------------------------- 3.5
aug = lambda rows, ids=False: "<span class='mat' style='grid-template-columns: repeat(3, auto)'>" + "".join(f"<span{f' id=c{i}{j}' if ids else ''}{' style=\"border-left:3px solid var(--quiet);padding-left:0.36em\"' if j == 2 else ''}>{v}</span>" for i, r in enumerate(rows) for j, v in enumerate(r)) + "</span>"
lesson("3.5-solving-linear-systems", "Solving linear systems", "lines-0.3",
 d(320,"eq","<span class='red'><i>x</i> + <i>y</i> = 5</span>","lines:line","matrix-0.3") + d(430,"eq","<span class='blue'>3<i>x</i> + <i>y</i> = 9</span>","lines:line+0.4","matrix-0.3") + d(590,"mid q","<i>x</i>: price of a coffee","lines:pair","matrix-0.3") + d(665,"mid q","<i>y</i>: price of a cake","lines:pair","matrix-0.3")
 + d(300,"eq",aug([[1,1,5],[3,1,9]],True),"matrix:numbers","stairs-0.3","font-size:110px")
 + d(600,"mid","row 2 − <span id='k'>0</span> × row 1","trick:subtract","back-0.2") + d(700,"eq","<span class='blue'>cake = 3</span>","elim:cake","stairs-0.3") + d(810,"eq","<span class='red'>coffee = 2</span>","back:coffee","stairs-0.3")
 + d(330,"mid q","<i>x</i> + <i>y</i> + <i>z</i> = 6","stairs","ech-0.3") + d(405,"mid q","<i>x</i> + 2<i>y</i> + 3<i>z</i> = 14","stairs","ech-0.3") + d(480,"mid q","2<i>x</i> + 3<i>y</i> + <i>z</i> = 11","stairs","ech-0.3")
 + d(300,"say","row echelon form","ech:row","none-0.3") + d(430,"eq","<i>z</i> = 3","ech:three","none-0.3") + d(540,"eq","<i>y</i> = 2","ech:two","none-0.3") + d(650,"eq","<i>x</i> = 1","ech:one","none-0.3")
 + d(330,"eq","<span class='red'><i>x</i> + <i>y</i> = 5</span>","none:parallel","three-0.3") + d(440,"eq","<span class='blue'><i>x</i> + <i>y</i> = 3</span>","none:parallel","many-0.3") + d(600,"say","no answer","none:no","many-0.3")
 + d(440,"eq","<span class='blue'>2<i>x</i> + 2<i>y</i> = 10</span>","many","three-0.3") + d(600,"say","every point works","many:every","three-0.3")
 + d(340,"say","no answer","three:no",Q) + d(450,"say","one answer","three:one",Q) + d(560,"say","infinitely many","three:infinitely",Q),
 [(378,"eq","<span class='red' style='font-size:84px'><i>x</i> + <i>y</i> = 4</span>"),(470,"eq","<span class='blue' style='font-size:84px'><i>x</i> − <i>y</i> = 2</span>")], [(630,"eq","<i>x</i> = 3, <i>y</i> = 1","answer:x")],
 "Elimination turns the lines, never the answer", "3.6 Determinant", r'''
const S = space("art", [-1, 6], [-1, 6]), P = S.P; S.grid(I2, 0);
for (const v of [1, 2, 3, 4, 5]) { add("text", { x: P.X(v), y: P.Y(0) + 56, "text-anchor": "middle", class: "sm q", text: v }, S.g); add("text", { x: P.X(0) - 22, y: P.Y(v) + 15, "text-anchor": "end", class: "sm q", text: v }, S.g); }
const nm = [add("text", { x: 1010, y: P.Y(0) - 22, "text-anchor": "end", class: "q", text: "coffee" }, S.g), add("text", { x: P.X(0) + 20, y: 122, class: "q", text: "cake" }, S.g)];
const e2 = S.seg(BLUE, 11), e1 = S.seg(RED, 11), dot = S.dot(GOLD, 23);
// The line a x + b y = c, drawn from one side of the box to the other.
const draw = (e, a, b, c, o) => { const n = a * a + b * b, x = (a * c) / n, y = (b * c) / n, k = 12 / Math.sqrt(n); e([x - b * k, y + a * k], [x + b * k, y - a * k], o); };
const T = tab("art", 145, 250, 190, [[1, 1, 1, 6], [1, 2, 3, 14], [2, 3, 1, 11]]), states = [[[1, 1, 1, 6], [1, 2, 3, 14], [2, 3, 1, 11]], [[1, 1, 1, 6], [0, 1, 2, 8], [0, 1, -1, -1]], [[1, 1, 1, 6], [0, 1, 2, 8], [0, 0, -3, -9]]];
["x", "y", "z", "total"].forEach((n, j) => add("text", { x: 240 + j * 198, y: 215, "text-anchor": "middle", class: "q", "font-style": j < 3 ? "italic" : "normal", text: n }, T.g));
const stair = add("path", { d: "M141 445H339V643H537V841H735", fill: "none", stroke: GOLD, "stroke-width": 12, "stroke-linejoin": "round", "stroke-linecap": "round" }, T.g);
const coins = add("g", {}), pic = (y, cups, cakes, total, m) => { const g = add("g", { "data-in": m }, coins); let x = 150; for (let i = 0; i < cups; i++, x += 150) { add("path", { d: `M${x} ${y}h84v60a30 30 0 0 1 -30 30h-24a30 30 0 0 1 -30 -30z`, fill: RED }, g); add("path", { d: `M${x + 84} ${y + 14}a22 22 0 0 1 0 44`, fill: "none", stroke: RED, "stroke-width": 11 }, g); } for (let i = 0; i < cakes; i++, x += 150) { add("path", { d: `M${x} ${y + 90}V${y + 40}L${x + 100} ${y}V${y + 90}Z`, fill: BLUE }, g); add("path", { d: `M${x} ${y + 62}H${x + 100}`, stroke: PAPER, "stroke-width": 9 }, g); } add("text", { x: 1000, y: y + 76, "text-anchor": "end", class: "lg", text: total }, g); };
pic(350, 1, 1, "= $5", "menu"); pic(610, 3, 1, "= $9", "menu:three");
lesson((t) => {
  set(coins, { o: 1 - go("lines-0.4", 0.4) });
  const tb = show("stairs", "none-0.4"); set(S.g, { o: go("lines-0.2", 0.4) * (1 - tb) }); set(T.g, { o: tb }); nm.forEach((e) => set(e, { o: 1 - go("quiz-0.4") }));
  // Row 2 minus k times row 1.
  const k = track(0, ["trick:subtract", 1, 1], ["trick:again", 1, 2], ["trick:turns", 1.4, 0.4], ["trick:crossing", 1.6, 2.6], ["trick.end+0.2", 0.7, 0], ["elim:three", 1.8, 3]), b = go("back:row", 1.4), late = t > at("none-0.4");
  if (!late) { draw(e1, 1, 1 - b, 5 - 3 * b, go("lines:line")); draw(e2, 3 - k, 1 - k, 9 - 5 * k, go("lines:line+0.4")); dot([2, 3], go("cross:cross")); }
  else if (t < at("quiz-0.4")) {
    const s = track(3, ["many", 1.2, 5], ["three", 0.8, 3], ["three:infinitely-0.1", 0.8, 5]), m = show("three:one-0.2", "three:infinitely-0.2", 0.8);
    draw(e1, 1, 1, 5, 1); draw(e2, 1 + 2 * m, 1, s + (9 - s) * m, 1); dot([2, 3], m);
  } else { const q = go("quiz-0.4", 0.4); draw(e1, 1, 1, 4, q); draw(e2, 1, -1, 2, q); dot([3, 1], go("answer:x")); }
  const n = t >= at("elim:three") ? Math.round(k) : t >= at("trick:again") && t < at("trick:turns") ? Math.min(2, Math.round(k)) : null, shown = n === null ? (t < at("trick:again") ? Math.round(k) : k) : n;
  const bb = t >= at("back:row") + 0.7, num = (v) => (Math.abs(v - Math.round(v)) < 0.02 ? fix(Math.round(v)) : fix(v, 1).replace(".0", ""));
  [3 - shown, 1 - shown, 9 - 5 * shown].forEach((v, j) => { $("c1" + j).textContent = bb ? [0, 1, 3][j] : num(v); }); [1, bb ? 0 : 1, bb ? 2 : 5].forEach((v, j) => { $("c0" + j).textContent = v; }); $("k").textContent = num(shown);
  const st = t >= at("stairs:next") + 0.5 ? 2 : t >= at("stairs:first") + 0.3 ? 1 : 0, ec = t >= at("ech:zeros"), wk = t >= at("stairs:clear") && !ec ? (t >= at("stairs:then") ? 1 : 0) : -1;
  T.cells.forEach((r, i) => r.forEach((c, j) => { c.t.textContent = fix(states[st][i][j]); })); T.tint((i, j) => (ec ? (i > j ? TG : 0) : wk === j && i === j ? TR : wk === j && i > j ? TB : 0)); set(stair, { o: go("ech:staircase") });
});''')
# ---------------------------------------------------------------- 3.6
lesson("3.6-determinant", "Determinant", "box-0.3",
 d(330,"eq","4 × 3 = 12","box:four","name-0.3") + d(440,"eq","− 7","box:seven","name-0.3") + d(550,"eq","= <span class='shade'>5</span>","box:five","name-0.3")
 + d(300,"say","determinant","name:determinant","slide-0.3") + d(410,"eq",mat([[3,1],[1,2]]),"name:matrix","slide-0.3","font-size:110px") + d(720,"say","every area × 5","name:five","rule-0.3")
 + d(690,"eq","<span data-in='rule:multiply'><i>ad</i></span> <span data-in='rule:subtract'>− <i>bc</i></span>","rule","slide-0.3") + d(800,"eq","<span data-in='rule:three'>3 × 2</span> <span data-in='rule:minus'>− 1 × 1</span> <span data-in='rule:five'>= <span class='shade'>5</span></span>","rule","slide-0.3","font-size:84px")
 + d(300,"say","determinant","slide","three-0.3") + d(400,"big","<span class='shade' id='det'>5.0</span>","slide","three-0.3") + d(640,"say","squashed flat","zero:squashed","neg-0.3") + d(640,"say","flipped over","neg:flipped","three-0.3")
 + d(330,"say","volume × 2","three:doubles","ml-0.3") + d(500,"eq","det(<i>AB</i>) =<br>det(<i>A</i>) · det(<i>B</i>)","prod","ml-0.3","font-size:88px")
 + d(330,"say","area × 2","ml:twice",Q) + d(450,"say","density ÷ 2","ml:half",Q),
 [(388,"eq",mat([[2,0],[0,3]],size=82))], [(620,"big","6","answer:six")],
 "The determinant says how much every area grows", "3.7 Inverse and when it fails", r'''
const S = space("art", [-1, 5], [-2, 4]), P = S.P, poly = (c, o) => S.poly(c, o), box = S.poly("none", 1, INK);
const pieces = [[[[0, 0], [3, 0], [3, 1]], "1½", [2.25, 0.3]], [[[4, 3], [1, 3], [1, 2]], "1½", [1.75, 2.7]], [[[0, 0], [0, 2], [1, 2]], "1", [0.33, 1.45]], [[[4, 3], [4, 1], [3, 1]], "1", [3.67, 1.5]], [[[3, 0], [4, 0], [4, 1], [3, 1]], "1", [3.5, 0.5]], [[[0, 2], [1, 2], [1, 3], [0, 3]], "1", [0.5, 2.5]]].map(([pts, n, c]) => [pts, S.poly("#c9c0ae", 0.75, PAPER), S.label(n, "bare"), c]);
const face = S.poly(GOLD, 0.6), eff = S.poly(INK, 0.75), red = S.vec(RED, 16), blue = S.vec(BLUE, 16), num = S.label("", "xl shade");
// A cube seen from one side; its corners are moved by a 3 by 3 matrix.
const Cb = add("g", {}), B3 = [[2, 0.5, 0.3], [0, 1, 0.4], [0, 0, 1]], J3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]], quads = [[0, 1, 3, 2], [0, 1, 5, 4], [0, 2, 6, 4], [1, 3, 7, 5], [2, 3, 7, 6], [4, 5, 7, 6]].map((q) => [q, add("path", { fill: GOLD, "fill-opacity": 0.2, stroke: INK, "stroke-width": 6, "stroke-linejoin": "round" }, Cb)]);
const e3 = [RED, BLUE, "#b57f00"].map((c) => add("path", { fill: c }, Cb)), vol = add("text", { x: 500, y: 940, "text-anchor": "middle", class: "lg shade" }, Cb);
const proj = ([x, y, z]) => [180 + 205 * x + 90 * y, 730 + 34 * x - 98 * y - 260 * z];
// A cloud of points in a square, spread evenly with a fixed seed.
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const D = add("g", {}), frame = add("rect", { y: 340, height: 400, fill: GOLD, "fill-opacity": 0.18, stroke: INK, "stroke-width": 5 }, D), pts = Array.from({ length: 180 }, (_, i) => [((i % 15) + 0.1 + 0.8 * rnd()) / 15, (Math.floor(i / 15) + 0.1 + 0.8 * rnd()) / 12]).map(([x, y]) => [x, add("circle", { cy: 340 + 400 * y, r: 8, fill: RED }, D)]);
lesson((t) => {
  const A = [[3, 1], [1, 2]], late = t > at("quiz-0.5"), y = track(2, ["slide:pull", 2.4, 0.95], ["zero:line", 1.2, 1 / 3], ["neg:negative", 1.8, -1]);
  let M = seq(I2, ["move:matrix", 1.6, A]); if (t > at("slide")) M = [[3, 1], [1, y]]; if (late) M = seq(I2, ["answer:six", 1.4, [[2, 0], [0, 3]]]);
  set(S.g, { o: 1 - show("three-0.4", "quiz-0.4") }); S.grid(M, 0.8);
  const bx = show("box:box", "name-0.2"); pieces.forEach(([pts2, e, l, c], i) => { const o = show(`box:pieces+${i * 0.08}`, "name-0.2"); e(pts2, o); l(c, 0, 18, o); });
  face(UNIT.map((p) => ap(M, p)), 1); box([[0, 0], [4, 0], [4, 3], [0, 3]], bx); eff(F.map(([a, b]) => ap(M, [a * 0.42 + 0.12, b * 0.4 + 0.02])), show("slide", "three-0.4"));
  red(ap(M, [1, 0])); blue(ap(M, [0, 1]));
  const lbl = t < at("move:matrix") ? "1" : t < at("box:five") ? "?" : "5", mid = ap(M, [0.5, 0.5]); S.g.lastChild.textContent = late ? "" : lbl; num(mid, 0, 44, (t < at("move:matrix") ? go("square:one#2") : go("move:how")) * (1 - go("slide-0.2")));
  $("det").textContent = fix(3 * y - 1, 1);
  set(Cb, { o: show("three", "ml-0.4") }); const M3 = mix(J3, B3, go("three:happens", 2)), C = [0, 1, 2, 3, 4, 5, 6, 7].map((n) => proj(mul(M3, [[n & 1], [(n >> 1) & 1], [n >> 2]]).map((v) => v[0])));
  quads.forEach(([q, e]) => set(e, { d: "M" + q.map((i) => C[i].map((v) => v.toFixed(1)).join(" ")).join("L") + "Z" })); [1, 2, 4].forEach((n, i) => set(e3[i], { d: arrow(...C[0], ...C[n], 13) }));
  vol.textContent = `volume ${fix(M3[0][0] * M3[1][1] * M3[2][2], 1)}`;
  set(D, { o: show("ml", "quiz-0.4") }); const w = 400 + 400 * go("ml:stretch", 1.8); set(frame, { x: 560 - w / 2, width: w }); pts.forEach(([x, e]) => set(e, { cx: 560 - w / 2 + w * x }));
});''')
# ---------------------------------------------------------------- 3.7
panel = '<g data-in="code" data-out="quiz-0.4"><rect x="80" y="180" width="985" height="720" rx="18" fill="#fffdf7" stroke="#d9d1c0" stroke-width="4"/>' + "".join(f'<text class="mono {c}" x="135" y="{y}" xml:space="preserve" data-in="{i}">{s}</text>' for y, s, i, c in [(290, "A = np.array([[1, 1], [1, 1.1]])", "code", ""), (365, "b = np.array([2, 2.1])", "code", ""), (500, "np.linalg.inv(A) @ b", "code:computes", "q"), (650, "np.linalg.solve(A, b)", "code:elimination", ""), (725, "[1. 1.]", "code:elimination+0.6", "shade")]) + "</g>"
lesson("3.7-inverse", "Inverse and when it fails", "ident-0.3",
 d(330,"eq","<i>A</i><sup>−1</sup><i>A</i> = <i>I</i>","ident:undo","solve-0.3","font-size:130px") + d(520,"say","move, undo, nothing changed","ident:nothing","solve-0.3")
 + d(310,"eq",mat([[2,1],[1,1]])+" "+col("?","?")+" = "+col(5,3,c="shade"),"solve:where","recipe-0.3","font-size:84px")
 + d(560,"eq",mat([[1,-1],[-1,2]])+" "+col(5,3,c="shade")+" = "+col(2,1),"apply:run","recipe-0.3","font-size:84px") + d(770,"mid q","the inverse","apply:run","recipe-0.3")
 + d(300,"mid","swap <i>a</i> and <i>d</i>","recipe:swap","fail-0.3") + d(385,"mid","change the signs of <i>b</i> and <i>c</i>","recipe:sign","fail-0.3") + d(470,"mid","divide by <i>ad</i> − <i>bc</i>","recipe:divide","fail-0.3") + d(610,"eq",frac("1","<i>ad</i> − <i>bc</i>")+" "+mat([["<i>d</i>","−<i>b</i>"],["−<i>c</i>","<i>a</i>"]],()),"recipe:divide","fail-0.3","font-size:84px")
 + d(330,"eq","det = 0","fail:zero","near-0.3") + d(480,"say","many points, one landing spot","pile:same","near-0.3") + d(700,"say","no inverse","pile:no","near-0.3")
 + d(330,"eq","<span class='red'><i>x</i> + <i>y</i> = 2</span>","near:risky","code-0.3") + d(440,"eq","<span class='blue'><i>x</i> + 1.1<i>y</i> = <span id='rhs'>2.1</span></span>","near:risky","code-0.3") + d(620,"eq","<span id='sol'>(1, 1)</span>","near:cross","code-0.3")
 + d(330,"mid q","inverse: more work, and usually less accurate","code:inverse",Q) + d(600,"say","solve, don’t invert","code:elimination",Q),
 [(388,"eq",mat([[2,0],[0,2]],size=82)+"<sup>−1</sup> = ?")], [(640,"eq",mat([["½",0],[0,"½"]]),"answer:halves")],
 "An inverse runs the move backwards", "3.8 Rank and the four subspaces", r'''
const A = [[2, 1], [1, 1]], S = space("art", [-6, 6], [-6, 6]), face = S.poly(GOLD, 0.55), red = S.vec(RED), blue = S.vec(BLUE), start = S.dot(INK, 12), dot = S.dot(GOLD, 22), piles = [RED, BLUE, INK].map((c) => S.dot(c, 22)), mark = S.label("?", "xl shade");
const N = space("art", [-1, 3], [-1, 3]), l2 = N.seg(BLUE, 10), l1 = N.seg(RED, 10), ghost = N.dot("#c9c0ae", 20), hit = N.dot(GOLD, 24), gl = [N.label("(1, 1)", "", "start"), N.label("(0, 2)", "shade", "start")]; N.grid(I2, 0);
for (const v of [1, 2]) { N.label(v, "sm q")([v, 0], 0, 56); N.label(v, "sm q", "end")([0, v], -22, 15); }
// The recipe, on tiles that move.
const Rg = add("g", {}), w = 230, X = [310, 554], Y = [270, 514], tile = (v, col) => { const g = add("g", {}, Rg); add("rect", { x: 0, y: 0, width: w, height: w, rx: 10, fill: col, stroke: RULE, "stroke-width": 4 }, g); return [g, add("text", { x: w / 2, y: w / 2 + 42, "text-anchor": "middle", class: "xl bare", text: v }, g)]; };
const [b, bt] = tile("1", TB), [c, ct] = tile("1", TB), [a] = tile("2", TR), [d] = tile("1", TR), div = add("text", { x: 552, y: 850, "text-anchor": "middle", class: "lg shade", text: "÷ (2 × 1 − 1 × 1)  =  ÷ 1" }, Rg);
const names = add("g", {}, Rg); [["a", 280, 400, "end"], ["b", 812, 400, "start"], ["c", 280, 644, "end"], ["d", 812, 644, "start"]].forEach(([n, x, y, an]) => add("text", { x, y, "text-anchor": an, "font-style": "italic", class: "q", text: n }, names));
lesson((t) => {
  const flat = [[2, 1], [1, 0.5]], q = t > at("quiz-0.5");
  const M = q ? seq([[2, 0], [0, 2]], ["answer:halves", 1.5, I2]) : seq(I2, ["move:moves", 1.4, A], ["undo:undoes", 1.4, I2], ["ident:move", 1, A], ["ident:undo", 1, I2], ["solve:landed-0.4", 1.4, A], ["apply:backwards-0.3", 1.8, I2], ["fail-0.5", 0.3, I2], ["fail:squashed", 1.6, flat]);
  set(S.g, { o: show(-2, "recipe-0.4") + show("fail-0.2", "near-0.4") + go("quiz-0.4", 0.4) }); S.grid(M);
  const pl = show("pile-0.1", "near-0.3"); face(F.map((p) => ap(M, p)), t > at("solve-0.3") && t < at("fail-0.3") ? 1 - go("solve-0.3") : t > at("fail-0.4") && !q ? 1 - go("pile-0.3") : 1); red(ap(M, [1, 0])); blue(ap(M, [0, 1]));
  dot(ap(t < at("apply") ? A : M, [2, 1]), show("solve:five-0.2", "recipe-0.4"));
  // The points spread out along the line they came from, then collapse again.
  const back = go("pile:back", 1.2), U = t > at("pile:land-0.6") ? mix(mix(I2, flat, go("pile:land-0.2", 1.2)), I2, 0) : I2;
  [[0, 2], [1, 0], [-1, 4]].forEach((p, i) => piles[i](ap(U, p), pl * (t > at("pile:back") ? 1 - 0 * back : 1))); if (pl > 0 && t > at("pile-0.4") && t < at("pile:land-0.2")) S.grid(mix(flat, I2, go("pile-0.4", 0.5))); else if (pl > 0) S.grid(U);
  if (pl > 0) { red(ap(U, [1, 0]), [0, 0], 0); blue(ap(U, [0, 1]), [0, 0], 0); } mark([2, 1], 20, -40, show("pile:which", "near-0.3"));
  start([0, 0], 0);
  set(N.g, { o: show("near", "code-0.4") }); const e = go("jump:tenth", 1.2), rhs = 2.1 + 0.1 * e, y = (rhs - 2) / 0.1, x = 2 - y;
  l1([-4, 6], [6, -4], go("near:risky")); l2([-4, (rhs + 4) / 1.1], [6, (rhs - 6) / 1.1], go("near:risky+0.3")); ghost([1, 1], go("jump:tenth")); hit([x, y], go("near:cross")); gl[0]([1, 1], 34, -14, go("near:one")); gl[1]([0, 2], 40, -30, go("jump:zero"));
  $("rhs").textContent = fix(rhs, 1); $("sol").textContent = e < 0.05 ? "(1, 1)" : `(${fix(x, 1).replace(".0", "")}, ${fix(y, 1).replace(".0", "")})`; $("sol").style.color = e < 0.05 ? INK : "#805600";
  set(Rg, { o: show("recipe", "fail-0.4") }); const s = go("recipe:swap", 1.4), arc = 90 * Math.sin(Math.PI * s), mv = (g, x, y) => g.setAttribute("transform", `translate(${x} ${y})`);
  mv(a, X[0] + 244 * s + arc, Y[0] + 244 * s - arc); mv(d, X[1] - 244 * s - arc, Y[1] - 244 * s + arc); mv(b, X[1], Y[0]); mv(c, X[0], Y[1]); set(names, { o: 1 - go("recipe:swap", 0.3) });
  bt.textContent = ct.textContent = t > at("recipe:sign") ? "−1" : "1"; set(div, { o: go("recipe:divide") });
});''', svg=panel)
# ---------------------------------------------------------------- 3.8
lesson("3.8-rank-and-four-subspaces", "Rank and the four subspaces", "flat:squashes-0.3",
 d(330,"eq",mat([[1,1],["½","½"]]),"flat:squashes","count-0.3","font-size:104px") + d(610,"eq","rank = 1","rank:rank","col-0.3")
 + d(610,"say","<span class='red'>column space</span>","col","null-0.3") + d(710,"mid q","all possible outputs","col:holds","null-0.3")
 + d(610,"say","<span class='blue'>null space</span>","null","row-0.3") + d(710,"mid q","everything sent to zero","null:zero","slide-0.3") + d(710,"mid q","the input moves, the output stays","slide:output","row-0.3")
 + d(610,"say","<span class='red'>row space</span>","row","left-0.3") + d(710,"mid q","the direction it listens to","row:only","left-0.3")
 + d(610,"say","<span class='blue'>left null space</span>","left:left","count-0.3") + d(710,"mid q","where it never reaches","left:never","count-0.3")
 + d(320,"say","<span class='red'>rank</span> + <span class='blue'>null space</span>","count:rank","films-0.3") + d(415,"mid","<span class='red'>1</span> + <span class='blue'>1</span> = 2 columns","count:columns","films-0.3") + d(570,"say","<span class='red'>rank</span> + <span class='blue'>left null space</span>","count:rank#2","films-0.3","font-size:66px;white-space:nowrap") + d(665,"mid","<span class='red'>1</span> + <span class='blue'>1</span> = 2 rows","count:rows","films-0.3")
 + d(330,"eq","rank ≤ 10","films:rank",Q) + d(480,"mid","1000 × 500 = 500,000","thin:half",Q) + d(570,"mid","1000 × 10 + 10 × 500","thin:thin",Q) + d(640,"mid","= <span class='shade'>15,000</span>","thin:fifteen",Q),
 [(388,"eq",mat([[1,2],[3,6]],(),82))], [(620,"eq","rank = 1","answer:one")],
 "Rank counts what survives a matrix", "3.9 Change of basis", r'''
const A = [[1, 1], [0.5, 0.5]], W = add("g", {}), S = space(W, [-4, 4], [-4, 4], [85, 310, 450, 450]), T = space(W, [-4, 4], [-4, 4], [595, 310, 450, 450]);
add("text", { x: 310, y: 270, "text-anchor": "middle", text: "what goes in" }, W); add("text", { x: 820, y: 270, "text-anchor": "middle", text: "what comes out" }, W); S.grid(I2);
const nul = S.seg(BLUE, 12), rw = S.seg(RED, 12), cl = T.seg(RED, 12), lf = T.seg(BLUE, 12), pts = []; for (let x = -2; x <= 2; x++) for (let y = -2; y <= 2; y++) pts.push([[x, y], S.dot(INK, 7), T.dot(INK, 7)]);
const p1 = S.dot(GOLD, 17), p2 = T.dot(GOLD, 17), zero = T.dot(BLUE, 17);
const Lr = add("g", {}), H = 560, y0 = 260, bl = (x, y, w, h, f) => add("rect", { x, y, width: w, height: h, fill: f }, Lr), big = bl(120, y0, 280, H, INK); const tag = (x, y, s, a = "middle") => add("text", { x, y, "text-anchor": a, text: s, class: "sm" }, Lr);
tag(260, 230, "500 films"); const side = tag(0, 0, "1000 people"); side.setAttribute("transform", `translate(88 ${y0 + H / 2}) rotate(-90)`);
const eq = [add("text", { x: 470, y: 560, "text-anchor": "middle", class: "lg", text: "=" }, Lr), bl(560, y0, 20, H, RED), bl(650, y0, 280, 20, BLUE), tag(570, 230, "1000 × 10"), tag(790, 230, "10 × 500")];
lesson((t) => {
  const q = t > at("quiz-0.5"), M = q ? seq(I2, ["answer:one", 1.4, [[1, 2], [3, 6]]]) : seq(I2, ["flat:squashes-0.2", 2, A]);
  set(W, { o: 1 - show("films-0.4", "quiz-0.4") }); T.grid(M); pts.forEach(([p, a, b]) => { const f = t > at("null-0.2") && !q ? 0.25 : 1; a(p, f); const r = ap(M, p); b(r, Math.max(...r.map(Math.abs)) > 4 ? 0 : f); });
  const all = q ? 1 - go("quiz-0.5", 0.1) : 1; cl([-6, -3], [6, 3], go("col:line", 0.6) * all); if (q) cl([-3, -9], [3, 9], go("answer:one+1"));
  nul([-6, 6], [6, -6], go("null:line", 0.6) * all); rw([-6, -6], [6, 6], go("row:row", 0.6) * all); lf([-3, 6], [3, -6], go("left:left", 0.6) * all); zero([0, 0], show("null:zero", "slide-0.2"));
  let p = [1.5, 0.5], o = 0;
  if (t > at("slide-0.1") && t < at("row-0.2")) { const s = track(-1.5, ["slide:move", 1.6, 2], ["slide:output", 1.8, -1.8]); p = [1 + s, 1 - s]; o = show("slide", "row-0.4"); }
  else if (t > at("row:only-0.2") && t < at("left-0.1")) { const s = track(-1.5, ["row:only", 1.4, 1.6], ["row:only+1.4", 1.2, 0.6]); p = [s, s]; o = show("row:only-0.1", "left-0.4", 0.3); }
  p1(p, o); p2(ap(A, p), o);
  set(Lr, { o: show("films", "quiz-0.4") }); eq.forEach((e) => set(e, { o: go("films:ten") }));
});''')
# ---------------------------------------------------------------- 3.9
PDP = "<i>A</i> = <span class='on2'><i>P</i></span> <span class='red'><i>D</i></span> <span class='blue'><i>P</i><sup>−1</sup></span>"
lesson("3.9-change-of-basis", "Change of basis", "mine-0.3",
 d(330,"say","your grid","mine","pmat-0.3") + d(420,"eq","(3, 3)","mine:three","pmat-0.3")
 + d(580,"say","your friend’s grid","hers:grid","pmat-0.3") + d(670,"eq","(2, 1)","count:two#2","pmat-0.3")
 + d(320,"eq","<i>P</i> = "+mat([[2,-1],[1,1]]),"pmat:columns","messy-0.3","font-size:104px")
 + d(610,"eq",mat([[2,-1],[1,1]])+" "+col(2,1)+" = "+col(3,3,c="shade"),"fwd","back-0.3","font-size:84px") + d(620,"eq","<i>P</i><sup>−1</sup> "+col(3,3,c="shade")+" = "+col(2,1),"back:inverse","messy-0.3","font-size:84px")
 + d(320,"say","on your grid","messy:your","pdp-0.3") + d(432,"eq",mat([["1½",1],["½",1]],()),"messy:matrix","pdp-0.3","font-size:80px")
 + d(640,"say","on your friend’s grid","clean:their","pdp-0.3") + d(752,"eq",mat([[2,0],[0,"½"]]),"clean:diagonal","pdp-0.3","font-size:80px")
 + d(320,"eq",PDP,"pdp",Q,"font-size:104px") + d(500,"mid","<span class='blue'><i>P</i><sup>−1</sup></span>: to your friend’s grid","pdp:translate",Q) + d(585,"mid","<span class='red'><i>D</i></span>: the simple move","pdp:simple",Q) + d(670,"mid","<span class='shade'><i>P</i></span>: back to yours","pdp:back",Q),
 [(400,"say","(1, 1) on your friend’s grid?")], [(640,"eq","(2, 1) + (−1, 1)","answer:red"),(750,"eq","= <span class='shade'>(1, 2)</span>","answer:two")],
 "Same point, new grid, new numbers", "3.10 Orthogonality and Gram-Schmidt", r'''
const P = [[2, -1], [1, 1]], A = [[1.5, 1], [0.5, 1]], S = space(), T = space("art"), face = S.poly(GOLD, 0.5), r0 = S.vec(INK), r1 = S.vec(INK), red = S.vec(RED), blue = S.vec(BLUE), red2 = S.vec(RED), blue2 = S.vec(BLUE), dot = S.dot(GOLD, 22);
$("art").insertBefore(T.g, S.g); S.P.g.remove(); // one set of axes behind both grids
lesson((t) => {
  const mineO = t < at("messy-0.4") ? 1 - 0.8 * go("hers:grid", 0.8) : show("messy-0.4", "clean-0.2", 0.5), q = t > at("quiz-0.5");
  const mv = go("messy:move", 1.4), run = t > at("pdp-0.2") ? go("pdp:simple", 1.4) : go("clean:red", 1.6), D = [[1 + run, 0], [0, 1 - 0.5 * run]];
  T.grid(t > at("messy-0.4") && t < at("clean") ? mix(I2, A, mv) : I2, q ? 0.2 : t > at("clean-0.1") ? 0.2 : mineO);
  const B = q || t < at("clean-0.2") ? P : mul(P, D), herO = show("hers:grid", "messy-0.4", 0.6) + go("clean-0.2", 0.6); S.grid(B, herO);
  face(F.map((p) => ap(mix(I2, A, mv), p)), show("messy-0.4", "clean-0.2"));
  const again = show("back", "back:inverse-0.2"), x3 = t > at("hers") ? 3 : 3 * go("mine:three", 0.7), y3 = t > at("hers") ? 3 : 3 * go("mine:three#2", 0.7); r0([x3, 0], [0, 0], show("mine:three", "hers-0.2") + again); r1([3, y3], [3, 0], show("mine:three#2", "hers-0.2") + again);
  const cnt = show("count:two", "pmat-0.2") + show("fwd:two", "back-0.2") + show("back:inverse", "messy-0.4"), one = show("count:one", "pmat-0.2") + show("fwd:one", "back-0.2") + show("back:inverse+0.4", "messy-0.4"), ar = show("hers:red", "messy-0.4") + go("clean-0.2");
  const u = ap(B, [1, 0]), v = ap(B, [0, 1]); red(u, [0, 0], ar); blue(v, [0, 0], (show("hers:blue", "messy-0.4") + go("clean-0.2")) * (1 - 0.75 * one) * (q ? 1 - 0.75 * go("answer:blue") : 1));
  if (q) { red2(u, [0, 0], 0); blue2([1, 2], u, go("answer:blue")); dot([1, 2], go("quiz:point")); } else { red2([4, 2], [2, 1], cnt); blue2([3, 3], [4, 2], one); dot([3, 3], show("point", "messy-0.4")); }
});''')
# ---------------------------------------------------------------- 3.10
q1, q2 = "<span class='red'><i>q</i><sub>1</sub></span>", "<span class='blue'><i>q</i><sub>2</sub></span>"
lesson("3.10-orthogonality-and-gram-schmidt", "Orthogonality and Gram-Schmidt", "want-0.3",
 d(330,"say","right angle","want:right","start-0.3") + d(425,"say","length one","want:length","start-0.3") + d(530,"say shade","orthonormal","want:orthonormal","start-0.3") + d(690,"eq","<i>p</i> · "+q1+" = 4","easy:dot","start-0.3") + d(800,"eq","<i>p</i> · "+q2+" = 2","easy:dot+0.5","start-0.3")
 + d(320,"eq","<span class='red'><i>a</i> = (4, 3)</span>","start:first","qr-0.3","font-size:80px") + d(410,"eq",q1+" = (0.8, 0.6)","start:divide","qr-0.3","font-size:80px")
 + d(550,"eq","<span class='blue'><i>b</i> = (0, 5)</span>","shadow:second","check-0.3","font-size:80px") + d(640,"eq","<span class='shade'><i>b</i> · "+q1.replace("class='red'","")+" = 3</span>","shadow:three","check-0.3","font-size:80px") + d(730,"eq","<i>b</i> − <span class='shade'>3"+q1.replace("class='red'","")+"</span> = (−2.4, 3.2)","sub:left","check-0.3","font-size:72px") + d(820,"eq",q2+" = (−0.6, 0.8)","unit:divide","check-0.3","font-size:80px")
 + d(550,"eq",q2+" = (−0.6, 0.8)","check","qr-0.3","font-size:80px") + d(690,"eq",q1+" · "+q2+" =","check:dot","more-0.3","font-size:80px") + d(790,"eq","−0.48 + 0.48 = 0","check:minus","more-0.3","font-size:80px")
 + d(690,"say","subtract every shadow, keep the rest","more:take","qr-0.3")
 + d(320,"eq","<i>A</i> = <i>Q R</i>","qr:matrices","ml-0.3","font-size:120px") + d(520,"eq",mat([[4,0],[3,5]],())+" = "+mat([[0.8,-0.6],[0.6,0.8]])+" "+mat([[5,3],[0,4]],("on2","on2")),"qr:decomposition","ml-0.3","font-size:62px")
 + d(730,"mid","<span class='red'><i>Q</i></span>: the tidy arrows","qr:q","ml-0.3") + d(810,"mid","<span class='shade'><i>R</i></span>: lengths and shadows","qr:r","ml-0.3")
 + d(330,"say","orthogonal layers keep the length","ml:orthogonal",Q),
 [(400,"eq","<span class='red'>(2, 1)</span> · <span class='blue'>(−1, 2)</span>")], [(640,"eq","−2 + 2 = 0","answer:minus")],
 "Subtract the shadow, keep the right angle", "3.11 Least squares", r'''
const S = space("art", [-3, 5], [-2, 6]), Pn = S.P, a = [4, 3], b = [0, 5], u = [0.8, 0.6], w = [-0.6, 0.8], sc = (k, v) => [k * v[0], k * v[1]]; S.grid(I2, 0);
const circ = add("circle", { cx: Pn.X(0), cy: Pn.Y(0), r: Pn.X(1) - Pn.X(0), fill: "none", stroke: "#b9b09c", "stroke-width": 4 }, S.g);
const sh = S.seg(GOLD, 24), drop = S.seg(GOLD, 8, "4 18"), red = S.vec(RED), blue = S.vec(BLUE), rest = S.vec(BLUE), pdot = S.dot(INK, 18), p1 = S.seg(GOLD, 9, "4 18"), p2 = S.seg(GOLD, 9, "4 18"), pl = S.label("p", "", "start"), cor = add("path", { fill: "none", stroke: INK, "stroke-width": 6 }, S.g); pl([2, 4], 26, -10, 0); S.g.querySelector("text:last-of-type").setAttribute("font-style", "italic");
// Three dimensions: a floor, two tidy arrows on it, and a third one above.
const E = add("g", {}), pr = ([x, y, z]) => [330 + 250 * x + 150 * y, 760 + 70 * x - 125 * y - 260 * z], ps = (v) => pr(v).map((n) => n.toFixed(1)).join(" "); add("path", { d: "M" + [[-0.5, -0.4, 0], [2, -0.4, 0], [2, 1.9, 0], [-0.5, 1.9, 0]].map(ps).join("L") + "Z", fill: "#e6dfcd", stroke: RULE, "stroke-width": 4 }, E);
const c = [1.15, 1.2, 1.7], flat = [1.15, 1.2, 0], g3 = add("line", { stroke: GOLD, "stroke-width": 20, "stroke-linecap": "round" }, E), dl = add("path", { d: `M${ps(c)}L${ps(flat)}`, stroke: GOLD, "stroke-width": 8, "stroke-dasharray": "4 18", "stroke-linecap": "round" }, E), arr = (f) => add("path", { fill: f }, E), a1 = arr(RED), a2 = arr(BLUE), a3 = arr(INK), a4 = arr(INK), O = pr([0, 0, 0]); set(a1, { d: arrow(...O, ...pr([1, 0, 0]), 16) }); set(a2, { d: arrow(...O, ...pr([0, 1, 0]), 16) }); set(a3, { d: arrow(...O, ...pr(c), 14) });
// How long a signal is after many layers.
const G = add("g", {}), Q = plane({ x: [0, 20], y: [0, 7], step: [5, 1], parent: G, box: [130, 130, 860, 760] }), lines = [[1.1, INK, "stretch by 1.1 each time", 6.3, 11.2], [1, RED, "orthogonal", 1.3, 13], [0.9, BLUE, "shrink by 0.9 each time", 0.35, 8]].map(([k, col, n, y, x]) => [k, add("path", { fill: "none", stroke: col, "stroke-width": 11, "stroke-linecap": "round" }, G), add("text", { x: k > 1 ? 660 : 985, y: k > 1 ? 250 : k === 1 ? Q.Y(1) - 30 : Q.Y(0) + 62, "text-anchor": "end", fill: col, text: n, class: k === 1 ? "red" : k < 1 ? "blue" : "" }, G)]);
add("text", { x: 135, y: 952, class: "q", text: "layers" }, G); add("text", { x: 145, y: 110, class: "q", text: "length of the signal" }, G);
const Z = space("art"), zr = Z.vec(RED, 16), zb = Z.vec(BLUE, 16), zc = add("path", { fill: "none", stroke: INK, "stroke-width": 6 }, Z.g); Z.grid(I2, 0);
const corner = (e, X, Y, o, d1, d2, s) => set(e, { d: `M${X + d1[0] * s} ${Y - d1[1] * s}L${X + (d1[0] + d2[0]) * s} ${Y - (d1[1] + d2[1]) * s}L${X + d2[0] * s} ${Y - d2[1] * s}`, o });
lesson((t) => {
  set(S.g, { o: 1 - go("more-0.4", 0.4) }); const pre = show("want:right", "start-0.4"), st = go("start-0.1", 0.4), l1 = track(5, ["start:divide", 1.2, 1]);
  set(circ, { o: show("want:length", "start-0.4") + go("start:divide") }); 
  if (t < at("start-0.4")) { red(mix([a], [u], go("want:right", 1.2))[0]); blue(mix([b], [w], go("want:right", 1.2))[0]); } else { red(sc(l1, u), [0, 0], Math.max(st, 0.01)); blue(b, [0, 0], show("start-0.2", "sub:subtract+0.4") * (t < at("shadow") ? 0.3 : 1)); }
  pdot([2, 4], show("easy", "start-0.4")); pl([2, 4], 26, -10, show("easy", "start-0.4")); p1([2, 4], sc(4, u), show("easy:dot", "start-0.4")); p2([2, 4], sc(2, w), show("easy:dot+0.5", "start-0.4"));
  const early = show("lean:part", "want-0.3"); sh([0, 0], sc(3 * (t < at("want") ? go("lean:part", 1) : go("shadow:shadow", 1)), u), early + show("shadow:shadow", "unit-0.2")); drop(b, sc(3, u), early + show("shadow:shadow", "unit-0.2"));
  // What is left: b minus its shadow, slid down to the origin, then scaled.
  const m = go("sub:left", 1.3), k = track(4, ["unit:divide", 1.2, 1]), from = sc(3 * (1 - m), u); rest([from[0] + w[0] * k, from[1] + w[1] * k], from, go("sub:subtract"));
  corner(cor, Pn.X(0), Pn.Y(0), pre * go("want:right+1.2") + go("sub:right"), u, w, 34);
  set(E, { o: show("more", "qr-0.4") }); const f = pr(flat), x = go("more:shadow", 1); set(g3, { x1: O[0], y1: O[1], x2: O[0] + (f[0] - O[0]) * x, y2: O[1] + (f[1] - O[1]) * x, o: go("more:shadow", 0.2) }); set(dl, { o: go("more:shadow") });
  const kp = go("more:keep", 1.2), base = pr(flat.map((v) => v * (1 - kp))), top = pr([flat[0] * (1 - kp), flat[1] * (1 - kp), 1.7]); set(a4, { d: arrow(...base, ...top, 16), o: go("more:keep", 0.3) }); set(a3, { o: 1 - 0.7 * go("more:keep") });
  if (t > at("qr-0.4")) { set(S.g, { o: show("qr-0.3", "ml-0.4") }); red(u); blue(b, [0, 0], 0); rest(w); }
  set(G, { o: show("ml", "quiz-0.4") }); lines.forEach(([k2, e, n], i) => { const s = go(["ml:blowing", "ml:orthogonal", "ml:fading"][i], 1.4); set(e, { d: Q.path((x2) => k2 ** x2, 0, 20 * s) }); set(n, { o: s }); });
  set(Z.g, { o: go("quiz", 0.4) }); zr([2, 1]); zb([-1, 2]); const n5 = Math.sqrt(5); corner(zc, Z.P.X(0), Z.P.Y(0), go("answer:zero"), [2 / n5, 1 / n5], [-1 / n5, 2 / n5], 40);
});''')
# ---------------------------------------------------------------- 3.11
lesson("3.11-least-squares", "Least squares", "line:start-0.6",
 d(320,"eq","start = 1","line:start","best-0.3","font-size:80px") + d(415,"eq","start + slope = 1","line:slope","best-0.3","font-size:80px") + d(510,"eq","start + 2 slope = 4","line:slope+0.6","best-0.3","font-size:80px") + d(660,"say","no exact answer","line:three#2","best-0.3")
 + d(330,"say","add up the squares","best:square","space:three-0.4") + d(430,"big","<span class='shade' id='sum'>0</span>","best:add","space:three-0.4")
 + d(330,"eq","<i>b</i> = (1, 1, 4)","space:arrow","normal-0.3") + d(470,"mid","the plane: heights any straight line can give","plane:line","normal-0.3") + d(650,"mid","<span class='shade'><i>p</i></span>: the closest one","drop:closest","normal-0.3") + d(735,"mid","<span class='blue'>the miss</span>: at a right angle","right:right","normal-0.3")
 + d(225,"mid q","the normal equations","normal:normal","ml-0.3") + d(720,"mid","<i>A</i> = "+mat([[1,0],[1,1],[1,2]],())+" &nbsp; <i>x</i> = (start, slope)","normal:transpose","solve-0.3","white-space:nowrap;font-size:54px")
 + d(300,"eq","<i>A</i><sup>T</sup><i>A x</i> = <i>A</i><sup>T</sup><i>b</i>","normal:transpose","ml-0.3","font-size:112px") + d(480,"eq",mat([[3,3],[3,5]],())+" <i>x</i> = "+col(6,9),"normal:equals","ml-0.3","font-size:84px") + d(720,"eq","start = <span class='shade'>½</span>","solve:half","ml-0.3") + d(825,"eq","slope = <span class='shade'>1½</span>","solve:one","ml-0.3")
 + d(330,"say","linear regression","ml:linear",Q) + d(450,"mid q","the same idea, with as many points as you like","ml:oldest",Q),
 [(400,"eq","2, 3, 7 → ?")], [(620,"big","4","answer:four")],
 "When nothing fits exactly, take the closest", "3.12 Tensors, broadcasting and einsum", r'''
const G = add("g", {}), P = plane({ x: [-0.5, 2.5], y: [-1, 5], step: [1, 1], parent: G }), U = 155, ys = [1, 1, 4]; [0, 1, 2].forEach((v) => add("text", { x: P.X(v) + (v ? 0 : -34), y: P.Y(0) + 56, "text-anchor": "middle", class: "sm q", text: v }, G)); add("text", { x: 1010, y: P.Y(0) + 115, "text-anchor": "end", class: "q", text: "weeks" }, G); add("text", { x: P.X(0) + 20, y: 122, class: "q", text: "height, cm" }, G);
const sq = ys.map(() => add("rect", { fill: GOLD, "fill-opacity": 0.4, stroke: GOLD, "stroke-width": 4 }, G)), miss = ys.map(() => add("line", { stroke: BLUE, "stroke-width": 9 }, G)), fit = add("line", { stroke: RED, "stroke-width": 11, "clip-path": "url(#plot)" }, G), dots = ys.map((y, x) => add("circle", { cx: P.X(x), cy: P.Y(y), fill: INK }, G));
add("rect", { x: 95, y: 75, width: 930, height: 930 }, add("clipPath", { id: "plot" }, G));
// The three heights as one arrow. Axes: along (1,1,1), along (-1,0,1), and straight up from the plane, so lengths and right angles are true before drawing.
const D = add("g", {}), pr = ([u, v, n]) => [165 + 145 * u + 72 * v, 800 + 14 * u - 88 * v - 195 * n], ps = (p) => pr(p).map((x) => x.toFixed(1)).join(" "), r3 = Math.sqrt(3), r2 = Math.SQRT2, r6 = Math.sqrt(6), B = [6 / r3, 3 / r2, 3 / r6], p = [6 / r3, 3 / r2, 0], O = pr([0, 0, 0]);
const floor = add("path", { d: "M" + [[-0.2, -0.6, 0], [4.6, -0.6, 0], [4.6, 2.7, 0], [-0.2, 2.7, 0]].map(ps).join("L") + "Z", fill: "#e6dfcd", stroke: RULE, "stroke-width": 4 }, D), tries = Array.from({ length: 12 }, (_, i) => { const c0 = 0.15 + (i % 4) * 0.33, m = -0.2 + Math.floor(i / 4) * 0.8; return add("circle", { r: 11, fill: "#b9b09c", cx: pr([r3 * (c0 + m), r2 * m, 0])[0], cy: pr([r3 * (c0 + m), r2 * m, 0])[1] }, D); });
const sha = add("path", { fill: GOLD, d: arrow(...O, ...pr(p), 15) }, D), e = add("line", { x1: pr(B)[0], y1: pr(B)[1], stroke: BLUE, "stroke-width": 11, "stroke-linecap": "round" }, D), arr = add("path", { fill: INK }, D), cor = add("path", { d: "M" + [[p[0], p[1], 0.18], [p[0] - 0.24, p[1] - 0.15, 0.18], [p[0] - 0.24, p[1] - 0.15, 0]].map(ps).join("L"), fill: "none", stroke: INK, "stroke-width": 6 }, D);
const bl = add("text", { x: pr(B)[0] + 24, y: pr(B)[1] - 10, class: "lg", "font-style": "italic", text: "b" }, D), pl = add("text", { x: pr(p)[0] + 26, y: pr(p)[1] + 40, class: "lg shade", "font-style": "italic", text: "p" }, D);
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, H = add("g", {}), Q = plane({ x: [0, 10], y: [0, 10], step: [2, 2], parent: H }), data = Array.from({ length: 60 }, (_, i) => { const x = 0.4 + (9.2 * (i + rnd())) / 60; return [x, 1.6 + 0.62 * x + (rnd() + rnd() + rnd() - 1.5) * 2.2]; });
const mx = data.reduce((s, d) => s + d[0], 0) / 60, my = data.reduce((s, d) => s + d[1], 0) / 60, sl = data.reduce((s, [x, y]) => s + (x - mx) * (y - my), 0) / data.reduce((s, [x]) => s + (x - mx) ** 2, 0), many = data.map(([x, y]) => add("circle", { cx: Q.X(x), cy: Q.Y(y), r: 11, fill: INK }, H)), reg = add("line", { x1: Q.X(0), y1: Q.Y(my - sl * mx), stroke: RED, "stroke-width": 11 }, H);
const N = add("g", {}), X = numline({ x0: 0, x1: 8, parent: N }); [2, 3, 7].forEach((v) => add("circle", { cx: X(v), cy: 540, r: 24, fill: INK }, N)); const av = add("circle", { cx: X(4), cy: 540, r: 26, fill: RED }, N), links = [2, 3, 7].map((v, i) => add("path", { d: `M${X(v)} ${505}V${440 - i * 45}H${X(4)}V505`, fill: "none", stroke: GOLD, "stroke-width": 8 }, N));
lesson((t) => {
  set(G, { o: show(-2, "space:three-0.4") + show("solve-0.2", "ml-0.4") });
  dots.forEach((c, i) => set(c, { r: 20 * go(["plant:one", "plant:one#2", "plant:four"][i], 0.4) }));
  const m = track(0, ["line", 1.4, 1.5], ["line.end-2.4", 1, 3], ["best-0.4", 1.2, 0.5], ["tilt:tilt", 1.8, 2.6], ["tilt:watch+0.7", 1.8, 1.5]), c0 = t < at("best-0.4") ? 1 : 2 - m + 0, c = track(1, ["best-0.4", 1.2, 1.5], ["tilt:tilt", 1.8, -0.6], ["tilt:watch+0.7", 1.8, 0.5]), f = (x) => c + m * x, g = go("line", 0.8);
  set(fit, { x1: P.X(-0.4), y1: P.Y(f(-0.4)), x2: P.X(-0.4 + 2.8 * g), y2: P.Y(f(-0.4 + 2.8 * g)), o: g > 0.01 ? 1 : 0 }); let s = 0;
  const so = go("best:square"); ys.forEach((y, x) => { const r = f(x) - y, w = Math.abs(r) * U; s += r * r; set(sq[x], { x: x === 2 ? P.X(x) - w : P.X(x), y: P.Y(Math.max(y, f(x))), width: w, height: w, o: so }); set(miss[x], { x1: P.X(x), x2: P.X(x), y1: P.Y(y), y2: P.Y(f(x)), o: go("best:square-0.3") }); });
  $("sum").textContent = fix(s, 1);
  set(D, { o: show("space:three-0.1", "solve-0.4") }); const ga = go("space:heights", 1.2), tb = pr(B); set(arr, { d: arrow(O[0], O[1], O[0] + (tb[0] - O[0]) * ga, O[1] + (tb[1] - O[1]) * ga, 15), o: ga > 0.02 ? 1 : 0 }); set(bl, { o: go("space:heights+1") });
  set(floor, { o: go("plane:flat") }); tries.forEach((q, i) => set(q, { o: go(`plane:line+${(i * 0.13).toFixed(2)}`, 0.3) * (1 - 0.7 * go("drop:closest")) }));
  const dr = go("drop:straight", 1.1), q = pr([p[0], p[1], B[2] * (1 - dr)]); set(e, { x2: q[0], y2: q[1], o: go("drop:straight", 0.1) }); set(sha, { o: go("drop:shadow") }); set(pl, { o: go("drop:shadow") }); set(cor, { o: go("right:right") });
  set(H, { o: show("ml", "quiz-0.4") }); many.forEach((q2, i) => set(q2, { o: go(`ml+${(i * 0.02).toFixed(2)}`, 0.2) })); const gr = go("ml:linear", 1.6); set(reg, { x2: Q.X(10 * gr), y2: Q.Y(my + sl * (10 * gr - mx)), o: gr > 0.01 ? 1 : 0 });
  set(N, { o: go("quiz", 0.4) }); set(av, { o: go("answer:average") }); links.forEach((l) => set(l, { o: go("answer:average+0.3") }));
});''')
# ---------------------------------------------------------------- 3.12
sh = lambda t, s, i, o, c="say": d(t, c + " mono", s, i, o, "font-size:64px")
lesson("3.12-tensors-broadcasting-einsum", "Tensors, broadcasting and einsum", "axes-0.3",
 d(320,"mid q","shape","axes:shape","photo-0.3") + sh(400,"(<span class='shade'>4</span>, <span class='blue'>2</span>, <span class='red'>3</span>)","axes:four","photo-0.3") + d(520,"mid","<span class='shade'>4 tables</span>","axes:four","photo-0.3") + d(600,"mid","<span class='blue'>2 rows</span>","axes:two","photo-0.3") + d(680,"mid","<span class='red'>3 columns</span>","axes:three","photo-0.3")
 + d(320,"mid q","one photo","photo:tensor","broad-0.3") + sh(400,"(224, 224, 3)","photo:height","broad-0.3") + d(560,"mid q","a batch","photo:batch","broad-0.3") + sh(640,"(<span class='shade'>32</span>, 224, 224, 3)","photo:batch","broad-0.3").replace("64px","56px")
 + d(330,"say","table + 10","broad:ten","row-0.3") + d(440,"mid q","the 10 is copied to every cell","broad:copied","row-0.3") + d(330,"say","table + row","row","rule-0.3") + d(440,"mid q","the row is copied down","row:copied","rule-0.3")
 + d(320,"say","line up from the right","rule:line","ein-0.3") + d(500,"mid","equal, or one of them is 1","rule:equal","ein-0.3") + d(620,"say","<span class='red'>3 and 2: error</span>","bad:fit","ein-0.3")
 + d(320,"eq","einsum","ein","mat-0.3") + d(470,"mid q","name every axis","ein:name","mat-0.3") + d(550,"mid q","a missing letter is summed away","ein:missing","mat-0.3")
 + sh(320,"ij,jk-&gt;ik","mat","more:dot-0.4").replace("64px","92px") + d(470,"mid","<span class='shade'><i>j</i></span> is summed away","mat:j#3","more:dot-0.4") + d(560,"say","matrix product","mat:matrix","more:dot-0.4")
 + "".join(sh(y,c,w,"batch-0.3") + d(y+82,"mid q",n,w,"batch-0.3") for y,c,n,w in [(200,"i,i-&gt;","dot product","more:dot"),(470,"ij-&gt;ji","transpose","more:transpose"),(740,"ii-&gt;","trace","more:trace")])
 + sh(330,"bij,bjk-&gt;bik","batch:b",Q).replace("64px","80px") + d(470,"mid q","one product for every <i>b</i>","batch:batch",Q),
 [(400,"eq mono","ij-&gt;i")], [(620,"say","add up every row","answer:adds")],
 "Know your axes, and name the ones you keep", "4.1 Eigenvectors and eigenvalues", r'''
const A = add("g", {}), one = add("g", {}, A), a0 = tab(one, 475, 455, 170, [[1]]), rowG = add("g", {}, A), a1 = tab(rowG, 297, 455, 170, [[1, 2, 3]]), stack = add("g", {}, A), sheets = [3, 2, 1, 0].map((k) => { const h = tab(stack, 210 + 78 * k, 500 - 95 * k, 170, [[1, 2, 3], [4, 5, 6]].map((r) => r.map((v) => (k ? "" : v)))); h.g.insertBefore(add("rect", { x: 206 + 78 * k, y: 496 - 95 * k, width: 534, height: 356, fill: PAPER }, h.g), h.g.firstChild); return [k, h]; });
const axl = [add("text", { x: 120, y: 700, class: "lg blue", "text-anchor": "middle", text: "2" }, A), add("text", { x: 475, y: 940, class: "lg red", "text-anchor": "middle", text: "3" }, A), add("text", { x: 285, y: 330, class: "lg shade", "text-anchor": "middle", text: "4" }, A)];
// A small picture, and the three layers it is made of.
const B = add("g", {}), px = 12, colour = (i, j) => { const sun = (i - 3.2) ** 2 + (j - 8) ** 2 < 4.2, hill = i > 8.2 - 2.2 * Math.sin(j * 0.55); return hill ? [70, 130, 80] : sun ? [245, 200, 70] : [120 + 6 * i, 170 + 3 * i, 225]; }, photo = (x, y, w, ch, g0 = B) => { const g = add("g", {}, g0), s = w / px; add("rect", { x: x - 6, y: y - 6, width: w + 12, height: w + 12, fill: PAPER }, g); for (let i = 0; i < px; i++) for (let j = 0; j < px; j++) { const c = colour(i, j), v = ch === undefined ? c : [0, 1, 2].map((k) => (k === ch ? c[k] : 0)); add("rect", { x: x + j * s, y: y + i * s, width: s + 0.6, height: s + 0.6, fill: `rgb(${v.join(",")})` }, g); } return g; };
const whole = photo(300, 280, 520), chans = [2, 1, 0].map((c, k) => photo(440 - 130 * k, 190 + 130 * k, 440, c)), batch = Array.from({ length: 5 }, (_, k) => photo(480 - 85 * k, 150 + 95 * k, 400));
const K = add("g", {}), t1 = tab(K, 398, 120, 104, [[1, 2, 3], [4, 5, 6]]), t2 = tab(K, 398, 430, 104, [[10, 10, 10], [10, 10, 10]]), t3 = tab(K, 398, 740, 104, [[11, 12, 13], [14, 15, 16]]); add("text", { x: 320, y: 560, "text-anchor": "middle", class: "xl", text: "+" }, K); add("text", { x: 320, y: 870, "text-anchor": "middle", class: "xl", text: "=" }, K);
const Rl = add("g", {}), ex = [[[2, 3], ["", 3], "fits", ""], [[2, 3], [2, 1], "fits: the 1 stretches", ""], [[2, 3], ["", 2], "error", "red"]].map(([p, q, n, c], k) => { const g = add("g", {}, Rl), h = tab(g, 150, 105 + k * 310, 112, [p, q]); h.cells[1].forEach((x, j) => { if (q[j] === "") x.r.remove(); }); add("text", { x: 440, y: 235 + k * 310, text: n, class: "lg " + c }, g); return [g, h]; });
// Blocks with a letter on each axis.
const blk = (g, x, y, r, c, k, f) => { for (let i = 0; i < r; i++) for (let j = 0; j < c; j++) add("rect", { x: x + j * k, y: y + i * k, width: k - 6, height: k - 6, rx: 6, fill: typeof f === "function" ? f(i, j) : f }, g); }, let_ = (g, x, y, s, c = "") => add("text", { x, y, "text-anchor": "middle", "font-style": "italic", class: "lg " + c, text: s }, g);
const Ei = add("g", {}), e1 = add("g", {}, Ei), e2 = add("g", {}, Ei), e3 = add("g", {}, Ei), deep = [];
[[e1, 170, 270, 2, 3, RED], [e2, 600, 220, 3, 4, BLUE], [e3, 400, 680, 2, 4, INK]].forEach(([g, x, y, r, c, f]) => { for (const z of [2, 1]) { const h = add("g", {}, g); blk(h, x + 26 * z, y - 26 * z, r, c, 95, f === RED ? "#dc8a78" : f === BLUE ? "#86a7cd" : "#85868a"); deep.push(h); } blk(g, x, y, r, c, 95, f); });
let_(e1, 130, 385, "i"); const j1 = let_(e1, 310, 520, "j"), j2 = let_(e2, 560, 380, "j"); let_(e2, 787, 565, "k"); let_(e3, 360, 795, "i"); let_(e3, 587, 935, "k");
const Mo = add("g", {}), m1 = add("g", {}, Mo), m2 = add("g", {}, Mo), m3 = add("g", {}, Mo), txt = (g, x, y, s) => add("text", { x, y, "text-anchor": "middle", class: "lg", text: s }, g);
blk(m1, 220, 215, 1, 3, 80, RED); txt(m1, 495, 275, "·"); blk(m1, 540, 215, 1, 3, 80, BLUE); txt(m1, 830, 275, "="); blk(m1, 880, 215, 1, 1, 80, GOLD); blk(m2, 220, 460, 2, 3, 80, (i) => (i ? "#dc8a78" : RED)); txt(m2, 530, 555, "→"); blk(m2, 610, 420, 3, 2, 80, (i, j) => (j ? "#dc8a78" : RED)); blk(m3, 220, 740, 3, 3, 80, (i, j) => (i === j ? GOLD : RULE)); txt(m3, 530, 875, "→"); blk(m3, 610, 820, 1, 1, 80, GOLD);
const Z = add("g", {}), z1 = tab(Z, 200, 330, 180, [[1, 2, 3], [4, 5, 6]]), z2 = tab(Z, 830, 330, 180, [[6], [15]]);
lesson((t) => {
  set(A, { o: 1 - go("photo-0.4", 0.4) }); set(one, { o: show(0.2, "one:row-0.3", 0.3) }); set(rowG, { o: show("one:row-0.1", "one:table-0.3", 0.3) });
  sheets.forEach(([k, h]) => { const on = k ? go(`one:stacking+${(k * 0.35).toFixed(2)}`, 0.5) : go("one:table-0.1", 0.3); set(h.g, { o: on, transform: `translate(${-50 * (1 - on) * (k ? 1 : 0)} ${60 * (1 - on) * (k ? 1 : 0)})` }); });
  axl.forEach((e, i) => set(e, { o: go(["axes:two", "axes:three", "axes:four"][i]) }));
  set(B, { o: show("photo", "broad-0.4") }); const sp = go("photo:three", 0.6), ba = go("photo:batch", 0.6); set(whole, { o: 1 - sp }); chans.forEach((g, k) => set(g, { o: sp * (1 - ba), transform: `translate(${(1 - sp) * (130 * k - 180)} ${(1 - sp) * (130 - 130 * k)})` })); batch.forEach((g, k) => set(g, { o: go(`photo:batch+${(0.2 + k * 0.18).toFixed(2)}`, 0.3) }));
  set(K, { o: show("broad", "rule-0.4") }); const rw = t > at("row-0.15"), row = [10, 20, 30];
  t2.cells.forEach((r, i) => r.forEach((c, j) => { const first = rw ? i === 0 : i === 0 && j === 0, on = first ? go(rw ? "row" : "broad:ten", 0.3) : rw ? go(`row:copied+${(j * 0.12).toFixed(2)}`) : go(`broad:copied+${((i * 3 + j) * 0.12).toFixed(2)}`); c.t.textContent = rw ? row[j] : 10; set(c.t, { o: on }); set(c.r, { o: on, fill: first ? TG : PAPER, "stroke-dasharray": first ? "none" : "10 8" }); }));
  t3.cells.forEach((r, i) => r.forEach((c, j) => { const v = i * 3 + j + 1; c.t.textContent = v + (rw ? row[j] : 10); set(c.t, { o: rw ? go(`row:copied+${(0.9 + j * 0.1).toFixed(2)}`) : go(`broad:cell+${(0.3 + (i * 3 + j) * 0.1).toFixed(2)}`) }); }));
  set(Rl, { o: show("rule", "ein-0.4") }); ex.forEach(([g, h], k) => { set(g, { o: go(["rule", "rule:one-0.2", "bad"][k]) }); const on = t > at(["rule:equal", "rule:one", "bad:three"][k]); h.tint((i, j) => (on ? (j === 1 ? (k === 2 ? TR : TG) : k === 1 ? TG : 0) : 0)); });
  set(Ei, { o: show("ein", "more:dot-0.4") + show("batch", "quiz-0.4") }); set(e1, { o: go("ein") }); set(e2, { o: go("ein+0.3") }); set(e3, { o: go("mat:to") }); deep.forEach((g, i) => set(g, { o: go("batch:b") })); [j1, j2].forEach((e) => { e.setAttribute("class", t > at("ein:missing") && t < at("batch-0.4") ? "lg shade" : "lg"); set(e, { o: 1 - 0.6 * show("mat:gone", "batch-0.4") }); });
  set(Mo, { o: show("more:dot-0.1", "batch-0.4") }); [[m1, "dot"], [m2, "transpose"], [m3, "trace"]].forEach(([g, w]) => set(g, { o: go("more:" + w) }));
  set(Z, { o: go("quiz", 0.4) }); z2.cells.forEach((r, i) => { set(r[0].r, { o: go(`answer:adds+${i * 0.3}`) }); set(r[0].t, { o: go(`answer:adds+${i * 0.3}`) }); }); z1.tint((i) => (t > at("answer:adds") ? (i ? TB : TR) : 0)); z2.tint((i) => (i ? TB : TR));
});''')
