"""Module 10, Optimization: words and pictures of its sixteen lessons."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).parents[1]), str(Path(__file__).parent)]
from build import *
from drawing import *

BV = "Boyd and Vandenberghe, Convex Optimization (free PDF): https://web.stanford.edu/~boyd/cvxbook/"
BUB = "Sébastien Bubeck, Convex Optimization, Algorithms and Complexity: https://arxiv.org/abs/1405.4980"
BCN = "Bottou, Curtis and Nocedal, Optimization Methods for Large-Scale Machine Learning: https://arxiv.org/abs/1606.04838"
GOH = "Gabriel Goh, Why Momentum Really Works: https://distill.pub/2017/momentum/"

script("10.1-what-it-means-to-optimise", title="What it means to optimise", yt="Local Minima, Global Minima and Saddle Points | ML Math 10.1",
 about="Training a model, setting a price and planning a route are the same kind of problem: turn some knobs until one number is as small as it can be. This lesson names the parts of that problem, and shows the places where a search can come to rest: the global minimum, local minima and saddle points.",
 learn=["What an objective is", "The difference between a local and a global minimum", "Why a slope of zero is not enough", "What a saddle point is, and why it matters in high dimensions"],
 refs=[MML + " (chapter 7)", GBC + " (chapters 4.3 and 8.2)", "Dauphin et al., Identifying and Attacking the Saddle Point Problem: https://arxiv.org/abs/1406.2572"], tags=["optimization", "local minimum", "global minimum", "saddle point"],
 lines=[
 ("knob","Here is a machine with one knob. The height of this curve says how wrong the machine is at each setting.",.6,"One knob, one number"),
 ("goal","To optimise is to find the setting where the curve is lowest. The number we want to make small is called the objective.",.9),
 ("ball","If you cannot see the curve, you can still feel the slope under you. So walk downhill until it is flat.",1.2,"Walk downhill"),
 ("local","You stop here. Every small move goes up. But this is only a local minimum.",.8,"Local and global"),
 ("glob","Start on the other side of the hill, and you reach a deeper valley. That is the global minimum, the lowest point of all.",1),
 ("top","The slope is zero in three places: two valleys, and the top of the hill. So a flat spot may not be a minimum.",.9,"Three flat spots"),
 ("two","With two knobs there is another kind of flat spot. Along one line it is a valley. Along the other it is a hilltop. This is a saddle.",1,"Saddles"),
 ("ml","A network has millions of knobs. For a flat spot to be a true minimum, every direction must curve up. Far more often, some curve down.",.9,"Why ML cares"),
 ("quiz","Your turn. The objective is x squared, minus four x, plus seven. Which x is best?",4.5,"Your turn"),
 ("answer","The slope is two x minus four. It is zero at x equals two, and the objective there is three.",.9),
 ("end","Pick an objective, then search for its lowest point. And know where you can get stuck.",1)])
script("10.2-convex-sets-and-functions", title="Convex sets and convex functions", yt="Convexity: When Every Local Minimum Is Global | ML Math 10.2",
 about="Some problems have no traps at all. They are the convex ones, and one simple picture tells you which they are: join two points with a straight line. This lesson tests sets and functions with that line, and shows why every local minimum of a convex function is a global one.",
 learn=["How to test a set for convexity", "How to test a function with a chord", "Why a convex function has no false valleys", "Which machine learning problems are convex"],
 refs=[BV + " (chapters 2 and 3)", MML + " (section 7.3)"], tags=["convex function", "convex set", "convex optimization"],
 lines=[
 ("shape","Take any two points in this shape, and join them with a straight line. The line stays inside.",.6,"Convex sets"),
 ("bent","Now bend the shape. For some pairs, the line leaves it. The first shape is convex, and this one is not.",.9),
 ("func","The same test works for functions. Pick two points on this curve, and join them.",.6,"Convex functions"),
 ("chord","The line never goes below the curve, whichever two points you choose. So the function is convex.",1.2),
 ("wavy","On this wavy curve, the line cuts through a bump. This function is not convex.",.9),
 ("why","Here is the reward. Say you rest in a valley, and somewhere else is lower. Join the two points with a line.",.7,"No false valleys"),
 ("trap","The line goes down at once, and a convex curve must stay under it. So you were not in a valley at all.",1),
 ("so","In a convex function, every local minimum is a global minimum. Walk downhill, and you cannot be trapped.",.9),
 ("ml","Linear regression and logistic regression are convex. Neural networks are not, but the convex case is where our methods come from.",.9,"Why ML cares"),
 ("quiz","Your turn. A convex function is two at x equals zero, and six at x equals ten. How high can it be at five?",4.5,"Your turn"),
 ("answer","Four at most. The line passes through four there, and the curve is never above it.",.9),
 ("end","Join two points. If the line never dips under the curve, there are no traps.",1)])
script("10.3-gradient-descent", title="Gradient descent and the learning rate", yt="Gradient Descent and the Learning Rate | ML Math 10.3",
 about="Gradient descent is one line of arithmetic, repeated: take a step against the slope. How well it works depends on one number, the learning rate. This lesson runs it on x squared, where every step can be worked out by hand, and shows it creep, land, bounce and blow up.",
 learn=["The gradient descent update", "How to work out a step by hand", "What a learning rate that is too small or too large does", "How the rule looks with many knobs"],
 refs=[MML + " (section 7.1)", GBC + " (chapter 4.3)", BCN], tags=["gradient descent", "learning rate", "optimization"],
 lines=[
 ("start","The error is x squared, and you stand at four. Which way is down, and how far should you go?",.6,"Which way, how far?"),
 ("slope","The slope here is two times four, which is eight. It is positive, so down is to the left.",.7),
 ("rule","The rule is this. New x is old x, minus the learning rate times the slope.",.9,"The rule"),
 ("step","Take a learning rate of one quarter. A quarter of eight is two, so you move from four to two.",.8),
 ("again","Now the slope is only four, so the next step is shorter. Two, one, one half. The steps shrink by themselves.",1.2),
 ("small","Make the learning rate tiny, one hundredth. It still works, but it crawls.",1.6,"Too small, too large"),
 ("bounce","Make it one. You jump from four to minus four, and back again, for ever.",1.2),
 ("blow","Any larger, and each jump is longer than the last. The error explodes.",1.4),
 ("many","With many knobs, the slope becomes the gradient, and the rule stays the same. This is how networks are trained.",1.4,"Many knobs"),
 ("quiz","Your turn. Same function. You are at three, and the learning rate is one half. Where does one step take you?",4.5,"Your turn"),
 ("answer","The slope is six, and half of six is three. You land on zero, the minimum.",.9),
 ("end","Step against the slope. The learning rate decides whether you crawl, land, or blow up.",1)])
script("10.4-convergence-rates", title="Convergence rates", yt="Why Narrow Valleys Are Slow: Condition Numbers | ML Math 10.4",
 about="Why does gradient descent finish in one step on one problem, and take hundreds on another? The answer is the shape of the valley. This lesson measures it with one number, the condition number, and turns it into a count of steps.",
 learn=["What smoothness and strong convexity measure", "What the condition number is", "How it sets the speed of gradient descent", "Why scaling your inputs helps"],
 refs=[BV + " (section 9.3)", GOH, BUB + " (chapter 3)"], tags=["convergence rate", "condition number", "strong convexity", "smoothness"],
 lines=[
 ("round","This valley is perfectly round. Gradient descent points straight at the bottom, and one good step lands on it.",.8,"Round or narrow"),
 ("narrow","Squeeze the valley, so one direction is ten times as curved as the other. Now it zigzags.",1.6),
 ("why","The steep walls limit the step size. But along the flat floor, that step is far too short.",.9),
 ("kappa","The largest curvature is called the smoothness, L. The smallest is the strong convexity, mu. Divide them, and you get the condition number.",.9,"The condition number"),
 ("rate","With the best step size, each step multiplies the distance by this fraction. For a condition number of ten, that is nine elevenths.",1),
 ("log","Shrinking by a fixed fraction each time is called linear convergence. On a log scale, it is a straight line.",1,"Counting the steps"),
 ("count","To get a thousand times closer takes thirty five steps. With a condition number of one hundred, it takes three hundred and forty six.",1),
 ("ml","This is why we scale the inputs of a model. If one feature is in metres and another in millimetres, the valley is terribly narrow.",.9,"Why ML cares"),
 ("quiz","Your turn. The curvatures of a valley run from two to fifty. What is its condition number?",4,"Your turn"),
 ("answer","Fifty divided by two. Twenty five.",.9),
 ("end","Round valleys are fast, and narrow ones are slow. The condition number tells you by how much.",1)])
script("10.5-stochastic-gradient-descent", title="Stochastic gradient descent", yt="Stochastic Gradient Descent: Why Noisy Steps Win | ML Math 10.5",
 about="A real gradient needs every example in the data, for every single step. Stochastic gradient descent looks at a small random handful, takes a rough step, and gets there far sooner. This lesson shows where the noise comes from, how the batch size controls it, and how to calm it at the end.",
 learn=["Why a small batch gives a fair guess of the gradient", "How the noise depends on batch size", "What an epoch is", "Why the learning rate is lowered over time"],
 refs=[BCN, GBC + " (chapter 8.1)"], tags=["stochastic gradient descent", "SGD", "mini-batch", "epoch"],
 lines=[
 ("data","Each blue dot is one training example, and each has its own opinion about which way to go.",.7,"Many opinions"),
 ("mean","The true gradient is the average of all these arrows. With a million examples, that is a million calculations for one step.",.9),
 ("batch","So take a few at random, and average only those. This is a mini batch. Its arrow is a bit wrong, but it is cheap.",1.1,"A rough guess"),
 ("fair","Another batch gives another arrow. Some lean left, some lean right. On average, they are exactly right.",1.2),
 ("walk","Full gradient descent walks a smooth path. The stochastic path is shaky, but it takes many steps for the price of one.",1.6,"The shaky path"),
 ("size","Larger batches are steadier, but the gain is slow. Four times the batch only halves the noise.",1),
 ("jitter","Near the bottom, the noise wins. With a fixed learning rate, you keep wandering around the minimum.",1.4,"Settling down"),
 ("decay","Lower the learning rate as you go, and the cloud shrinks to a point.",1.2),
 ("epoch","One pass through all the data is an epoch. A thousand examples in batches of fifty make twenty steps.",.9,"Why ML cares"),
 ("quiz","Your turn. You make the batch one hundred times larger. How much smaller is the noise?",4,"Your turn"),
 ("answer","Ten times. The noise falls with the square root of the batch size.",.9),
 ("end","Many rough steps beat one perfect step.",1)])
script("10.6-momentum-and-nesterov", title="Momentum and Nesterov acceleration", yt="Momentum and Nesterov, Explained Visually | ML Math 10.6",
 about="Plain gradient descent forgets everything after each step. Give it a memory of its own speed, and it stops zigzagging and races along the valley floor. This lesson builds momentum from that idea, adds Nesterov's look ahead, and counts the steps saved.",
 learn=["The momentum update", "Why momentum cancels zigzags and builds speed", "What Nesterov's method does differently", "Why the cost goes from the condition number to its square root"],
 refs=[GOH, GBC + " (section 8.3)", BUB + " (section 3.7)"], tags=["momentum", "Nesterov", "accelerated gradient", "gradient descent"],
 lines=[
 ("zig","In a narrow valley, gradient descent wastes its effort. Left, right, left, right, and hardly any progress.",1.2,"The zigzag again"),
 ("ball","Now think of a heavy ball. It keeps most of its speed, and the slope only nudges it.",1.4,"A heavy ball"),
 ("rule","So we store a velocity. Keep nine tenths of the old velocity, and add the new push downhill.",.9,"The rule"),
 ("cancel","The pushes left and right cancel. The pushes along the valley always agree, so they add up.",1),
 ("ten","On a steady slope, the speed grows until it is ten times one push. That is one, divided by one minus nine tenths.",1.1),
 ("nest","A heavy ball can overshoot. Nesterov's idea is to look ahead. First move with the velocity, then measure the slope there, and correct.",1.1,"Nesterov looks ahead"),
 ("fast","For a condition number of one hundred, plain descent needed three hundred and forty six steps. Well tuned momentum shrinks the distance at the rate we had for ten.",1.1,"The square root"),
 ("root","Ten is the square root of one hundred. On quadratic valleys, that is the prize: the square root of the condition number.",.9),
 ("quiz","Your turn. You keep ninety nine hundredths of the velocity. How many times faster can you go on a steady slope?",4.5,"Your turn"),
 ("answer","One divided by one hundredth. A hundred times.",.9),
 ("end","Remember your speed. Zigzags cancel, and progress adds up.",1)])
script("10.7-adaptive-methods", title="Adaptive methods", yt="AdaGrad, RMSProp, Adam and AdamW in Two Minutes | ML Math 10.7",
 about="One learning rate for a million weights is a poor fit: some gradients are huge, others tiny. Adaptive methods give every weight its own step size. This lesson goes from AdaGrad to RMSProp to Adam and AdamW, adding one idea at a time.",
 learn=["Why one learning rate does not fit every weight", "What AdaGrad and RMSProp divide by", "How Adam joins momentum and scaling", "What AdamW changes"],
 refs=["Duchi, Hazan and Singer, Adaptive Subgradient Methods (AdaGrad): https://jmlr.org/papers/v12/duchi11a.html", "Kingma and Ba, Adam: https://arxiv.org/abs/1412.6980", "Loshchilov and Hutter, Decoupled Weight Decay Regularization (AdamW): https://arxiv.org/abs/1711.05101", GBC + " (section 8.5)"], tags=["Adam", "AdamW", "RMSProp", "AdaGrad", "optimizer"],
 lines=[
 ("two","Two weights share one learning rate. One has gradients around ten, the other around one tenth.",.7,"One size does not fit all"),
 ("prob","If the first moves well, the second hardly moves. If the second moves well, the first flies off.",1),
 ("idea","So give each weight its own scale. Divide its step by the usual size of its gradients.",.9,"Divide by the usual size"),
 ("ada","AdaGrad adds up all the squared gradients so far, and divides by the root of that sum. But the sum only grows, so the steps keep shrinking.",1),
 ("rms","RMSProp uses a running average instead. Old gradients fade away, and the steps stay alive.",1),
 ("adam","Adam keeps two running averages. One of the gradients, which is momentum. One of their squares, which is the scale. Then it divides the first by the root of the second.",1.1,"Adam"),
 ("same","Look at the result. Both weights now move at about the same speed, whatever the size of their gradients.",1.3),
 ("fix","Both averages start at zero, so early on they are too small. Adam corrects for that.",.9),
 ("w","AdamW adds one more touch. It shrinks every weight a little at each step, outside the division. It is a standard choice for training large language models.",.9,"AdamW"),
 ("quiz","Your turn. Adam takes its very first step. The gradient is five hundred, and the learning rate is one thousandth. How big is the step?",5,"Your turn"),
 ("answer","About one thousandth. Five hundred, divided by the root of five hundred squared, is one.",.9),
 ("end","Give each weight a step of its own size.",1)])
script("10.8-newton-and-friends", title="Newton, Gauss-Newton, BFGS and conjugate gradient", yt="Newton's Method, BFGS and Conjugate Gradient | ML Math 10.8",
 about="Gradient descent knows only the slope. Newton's method also uses the curvature, so it can jump straight to the bottom of the best fitting parabola. This lesson runs it by hand, shows why it is too expensive for large models, and introduces three cheaper relatives.",
 learn=["How Newton's method picks its step", "Why it converges so fast near a minimum", "Why the Hessian is too big for large models", "What Gauss-Newton, BFGS and conjugate gradient do instead"],
 refs=[BV + " (section 9.5)", "Jonathan Shewchuk, An Introduction to the Conjugate Gradient Method Without the Agonizing Pain: https://www.cs.cmu.edu/~quake-papers/painless-conjugate-gradient.pdf", GBC + " (section 8.6)"], tags=["Newton's method", "BFGS", "conjugate gradient", "Gauss-Newton", "Hessian"],
 lines=[
 ("curve","We want the bottom of this curve, and we stand at zero. The slope says go right. But how far?",.6,"How far?"),
 ("fit","Use the curvature too. Fit a parabola that matches the curve here, in height, slope and bend.",.9,"Fit a parabola"),
 ("jump","Then jump to the bottom of the parabola. That takes us to one.",.8),
 ("rep","Do it again. Zero point seven three six. Again, zero point six nine four. Three jumps, and we are within a thousandth.",1.2),
 ("rule","The step is the slope divided by the curvature. With many knobs, it is the inverse Hessian times the gradient.",.9,"The rule"),
 ("valley","In a narrow valley, gradient descent zigzags. Newton goes straight to the bottom of a quadratic, in one step.",1.3),
 ("cost","The trouble is size. A million weights give a Hessian with a million million entries.",.9,"The price"),
 ("gn","So we approximate. For squared errors, Gauss-Newton builds the curvature from first derivatives only.",.8,"Three cheaper relatives"),
 ("bfgs","BFGS watches how the gradient changes from step to step, and learns the curvature as it goes.",.8),
 ("cg","Conjugate gradient picks directions that never undo each other. On a quadratic with two knobs, it is done in two steps.",1.1),
 ("quiz","Your turn. You are at five. The slope is eight, and the curvature is four. Where does Newton jump?",4.5,"Your turn"),
 ("answer","Eight divided by four is two. Five minus two is three.",.9),
 ("end","The slope gives the direction. The curvature gives the distance.",1)])
script("10.9-lagrange-multipliers", title="Constraints and Lagrange multipliers", yt="Lagrange Multipliers, Visually | ML Math 10.9",
 about="Often you cannot go anywhere you like: there is a budget, or probabilities must add to one. This lesson walks along a constraint until the contour lines just touch it, finds that two gradients line up there, and explains what the multiplier is worth.",
 learn=["What a constraint does to a problem", "Why contours touch the constraint at the best point", "How to use the Lagrange condition", "What the multiplier means"],
 refs=[MML + " (section 7.2)", "OpenStax, Calculus Volume 3, section 4.8 (free): https://openstax.org/details/books/calculus-volume-3", BV + " (chapter 5)"], tags=["Lagrange multipliers", "constrained optimization", "gradient"],
 lines=[
 ("budget","You have ten metres of wood for two sides of a frame, x and y. You want the area, x times y, to be as large as possible.",.7,"A budget"),
 ("line","So you must stay on this line, where x plus y is ten. The curves show equal area, and it grows this way.",.9),
 ("walk","Walk along the line. As long as you cross the curves, you can still do better by going on.",1.6,"Walk along the line"),
 ("touch","At the best point there is nothing left to cross. The curve and the line just touch. Here that is five and five.",1),
 ("grad","Touching means that the two gradients point along the same line. The gradient of the area, and the gradient of the constraint.",1,"Two gradients line up"),
 ("eq","So one is a multiple of the other. The multiple is called lambda, the Lagrange multiplier.",.9),
 ("solve","The area has gradient y, x. The constraint has gradient one, one. So y is lambda, and x is lambda. They are equal, and both are five.",1),
 ("price","Lambda is also a price. It says how much better you could do with a little more budget. One extra metre is worth about five.",1,"What lambda is worth"),
 ("ml","In machine learning, this is how we handle probabilities that must add up to one, or weights that must stay small.",.9,"Why ML cares"),
 ("quiz","Your turn. Which point on the line x plus y equals four is closest to the origin?",4.5,"Your turn"),
 ("answer","Two, two. There, a circle around the origin just touches the line.",.9),
 ("end","At the best allowed point, the two gradients line up.",1)])
script("10.10-duality-and-kkt", title="Duality and the KKT conditions", yt="Duality and the KKT Conditions, Visually | ML Math 10.10",
 about="A constraint such as x is at least one acts like a wall. This lesson replaces the wall by a price, finds that every price gives a lower bound, and shows that the best bound meets the true answer. The rules that hold at that meeting point are the KKT conditions.",
 learn=["How to replace a constraint by a price", "Why the dual gives a lower bound", "What strong duality says", "The KKT conditions, and why a wall you do not touch has price zero"],
 refs=[BV + " (chapter 5)", MML + " (sections 7.2 and 12.3)"], tags=["duality", "KKT conditions", "Lagrangian", "support vector machine"],
 lines=[
 ("wall","Make x squared as small as you can. But there is a wall: x must be at least one.",.6,"A wall"),
 ("best","The best you can do is stand against the wall, at one. The value there is one.",.8),
 ("price","Now take the wall away, and charge a price instead. You pay lambda for each unit you go past the wall, and you earn it back on the other side.",1,"A price instead of a wall"),
 ("tilt","Each price tilts the curve. And the lowest point of the tilted curve is never above the true answer.",1.4),
 ("dual","So every price gives a lower bound. Plot the bound against the price. This curve is the dual function.",1.4,"The dual"),
 ("max","The best price is two. There the bound is one, and it meets the true answer exactly. This is strong duality.",1.1),
 ("when","It holds for convex problems, under mild conditions. For other problems, a gap can remain.",.9),
 ("kkt","At the solution, three things are true. You are inside the rules. The price is not negative. And the forces balance: the slope is matched by the push of the wall.",1,"The KKT conditions"),
 ("slack","And one more. If you do not touch a wall, its price is zero. A wall you never touch cannot push you.",1),
 ("ml","A support vector machine uses this. Only the points that touch the margin have a price above zero. They alone fix the line.",1,"Why ML cares"),
 ("quiz","Your turn. Move the wall, so that x must be at least minus one. What is the price now?",4.5,"Your turn"),
 ("answer","Zero. The minimum is at zero, and it does not touch the wall.",.9),
 ("end","Swap each wall for a price. The right price gives the same answer.",1)])
script("10.11-subgradients-proximal-lasso", title="Subgradients, proximal methods and the lasso", yt="Why the Lasso Gives Exact Zeros | ML Math 10.11",
 about="The absolute value has a corner, so it has no slope at zero. That corner is a gift: it is what pushes useless weights to exactly zero. This lesson explains subgradients, solves the simplest lasso problem in one picture, and turns the answer into the proximal gradient method.",
 learn=["What a subgradient is", "Why an absolute value penalty gives exact zeros", "The soft threshold rule", "How proximal gradient descent works"],
 refs=["Parikh and Boyd, Proximal Algorithms: https://web.stanford.edu/~boyd/papers/prox_algs.html", "Hastie, Tibshirani and Wainwright, Statistical Learning with Sparsity (free PDF): https://hastie.su.domains/StatLearnSparsity/", GBC + " (section 7.1)"], tags=["lasso", "subgradient", "proximal gradient", "soft thresholding", "sparsity"],
 lines=[
 ("corner","This is the size of x, its absolute value. On the right the slope is one. On the left it is minus one. And at the corner?",.7,"A corner"),
 ("sub","Many lines fit under the corner without crossing the curve. Each of their slopes is a subgradient. Here, anything from minus one to one.",1.2),
 ("flat","Zero is one of them. So the corner is a minimum, although the slope never passes smoothly through zero.",.9),
 ("lasso","The lasso uses this. It fits the data, and adds a penalty for the size of each weight.",.8,"The lasso"),
 ("three","Say the data alone wants a weight of three, and the penalty is one. The lowest point moves to two.",1.1),
 ("zero","If the data only wants zero point six, the lowest point is the corner. The weight becomes exactly zero.",1.2),
 ("soft","So the rule is simple. Move every weight one unit towards zero, and stop there. This is the soft threshold.",1.4,"Shrink, and stop at zero"),
 ("prox","For a real model, alternate. Take a gradient step for the data, then shrink. This is the proximal gradient method.",1.1,"The proximal method"),
 ("ml","The weights that reach zero are switched off. The model tells you which inputs it does not need.",1,"Why ML cares"),
 ("quiz","Your turn. The penalty is one, and the data wants minus two and a half. What does the lasso choose?",4.5,"Your turn"),
 ("answer","One unit towards zero. Minus one and a half.",.9),
 ("end","A corner at zero makes exact zeros.",1)])
script("10.12-linear-quadratic-semidefinite", title="Linear, quadratic and semidefinite programs", yt="Linear, Quadratic and Semidefinite Programs | ML Math 10.12",
 about="Three famous families of convex problems, each wider than the one before. A bakery gives us the linear program, a closest point gives us the quadratic program, and a two by two matrix turns straight walls into a round one: the semidefinite program.",
 learn=["Why a linear program is solved at a corner", "How a quadratic program differs", "What it means for a matrix to be the unknown", "How the three families fit inside one another"],
 refs=[BV + " (chapter 4)", "Vandenberghe and Boyd, Semidefinite Programming: https://web.stanford.edu/~boyd/papers/sdp.html"], tags=["linear programming", "quadratic programming", "semidefinite programming", "convex optimization"],
 lines=[
 ("bake","A bakery has flour for five cakes a day. It makes at most four of the red kind, and four of the blue.",.6,"A bakery"),
 ("walls","Each limit is a straight wall. Together they fence in every plan that is possible.",.9),
 ("profit","A red cake earns three, and a blue one earns two. Plans with equal profit lie on a straight line.",.9,"Linear programs"),
 ("slide","Slide that line outwards as far as it will go. It leaves the region at a corner: four red and one blue, for a profit of fourteen.",1.1),
 ("corner","In a linear program, if there is a best plan, some corner reaches it. So solvers can walk from corner to corner.",.9),
 ("quad","Now let the goal be curved. Say you want the plan closest to this point. The circles grow until they touch the region.",1.1,"Quadratic programs"),
 ("side","They can touch in the middle of a side. Straight walls with a curved goal make a quadratic program. Support vector machines are of this kind.",1),
 ("sdp","Go one step further, and let the unknown be a matrix. We ask that its eigenvalues are never negative.",.9,"Semidefinite programs"),
 ("round","For this small matrix, that means x squared plus y squared is at most one. The wall is now round. This is a semidefinite program.",1.1),
 ("nest","Each family contains the one before. All of them are convex, so none of them has false valleys.",1),
 ("quiz","Your turn. Back to the bakery. Now a red cake earns two, and a blue one three. Which corner is best?",4.5,"Your turn"),
 ("answer","One red and four blue, for fourteen again.",.9),
 ("end","Straight walls and a straight goal put the answer at a corner.",1)])
script("10.13-splitting-methods", title="Splitting methods", yt="Coordinate Descent, ADMM, Mirror Descent and Frank-Wolfe | ML Math 10.13",
 about="When a problem is hard as a whole, split it into pieces that are easy. This lesson tours four ways to do that: one knob at a time, one machine at a time, steps that respect probabilities, and steps that only ever ask for a corner.",
 learn=["How coordinate descent moves", "How ADMM makes separate parts agree", "Why mirror descent suits probabilities", "How Frank-Wolfe avoids projections"],
 refs=["Boyd et al., Distributed Optimization and Statistical Learning via ADMM: https://web.stanford.edu/~boyd/papers/admm_distr_stats.html", BUB + " (sections 3.3 and 4)", "Stephen Wright, Coordinate Descent Algorithms: https://arxiv.org/abs/1502.04759"], tags=["coordinate descent", "ADMM", "mirror descent", "Frank-Wolfe"],
 lines=[
 ("whole","Some problems are hard as a whole, and easy in pieces. Here are four ways to split them.",.6,"Easy in pieces"),
 ("coord","One. Turn one knob at a time. Fix y, and find the best x. Then fix x, and find the best y.",.8,"Coordinate descent"),
 ("stairs","The path is a staircase down to the minimum. This is coordinate descent, and it is very fast for the lasso.",1.6),
 ("admm","Two. Split the data between machines. Each one finds its own answer, but they must agree in the end.",.9,"ADMM"),
 ("agree","So they share an average, and every machine pays for being away from it. Round after round, they come together. This is ADMM.",1.6),
 ("mirror","Three. Some unknowns are probabilities, positive numbers that add up to one. A plain step can leave that set.",.9,"Mirror descent"),
 ("mult","So multiply instead of adding. Good options grow, bad ones shrink, then rescale so that the sum is one. This is mirror descent.",1.5),
 ("frank","Four. Stay inside a region without ever projecting back. Ask which corner is best for the current slope, and walk part of the way towards it.",1.1,"Frank-Wolfe"),
 ("fw","Each step only needs one easy linear problem. This is Frank-Wolfe.",1.4),
 ("quiz","Your turn. The function is x squared, minus x y, plus y squared. With y fixed at six, which x does coordinate descent pick?",5,"Your turn"),
 ("answer","The x slope is two x minus y. It is zero at x equals three.",.9),
 ("end","If the whole is hard, find a split whose pieces are easy.",1)])
script("10.14-optimising-without-gradients", title="Optimising without gradients", yt="Evolution Strategies and Bayesian Optimisation | ML Math 10.14",
 about="Sometimes there is no slope to follow: you can only try a setting and see the score. This lesson shows two ways to search anyway. Evolution strategies use many cheap tries, and Bayesian optimisation makes the most of a few expensive ones.",
 learn=["When gradients are not available", "How evolution strategies work", "How Bayesian optimisation picks the next trial", "Which one to use when"],
 refs=["Peter Frazier, A Tutorial on Bayesian Optimization: https://arxiv.org/abs/1807.02811", "Nikolaus Hansen, The CMA Evolution Strategy, a Tutorial: https://arxiv.org/abs/1604.00772", "Salimans et al., Evolution Strategies as a Scalable Alternative to Reinforcement Learning: https://arxiv.org/abs/1703.03864"], tags=["evolution strategies", "Bayesian optimization", "hyperparameter tuning", "black box optimization"],
 lines=[
 ("box","Here is a black box. You choose a setting, and it gives back a score. No formula, and no slope.",.7,"A black box"),
 ("grid","You could try every setting on a grid. With ten values for each of six knobs, that is a million tries.",.9),
 ("cloud","A better idea is to throw a cloud of tries at the problem. Keep the best few.",.9,"Evolution strategies"),
 ("move","Move the cloud to the centre of the winners, and throw again.",1.2),
 ("gen","Generation after generation, the cloud slides down the valley and tightens around the minimum. This is an evolution strategy.",2),
 ("dear","But what if one try takes a whole day? Then you want to learn as much as possible from each one.",.9,"Bayesian optimisation"),
 ("model","From a few tries, build a guess of the whole curve. Near the tries we are sure. Between them, the band of doubt is wide.",1.2),
 ("next","Try next where the band reaches lowest. That may be a promising place, or just one we know little about.",1.2),
 ("learn","Each try shrinks the band around it. After a few rounds, we close in on the minimum.",1.8),
 ("ml","This is a common way to choose learning rates and network sizes.",.9,"Why ML cares"),
 ("quiz","Your turn. One try takes a millisecond, and you have a thousand processors. Which method fits best?",4.5,"Your turn"),
 ("answer","An evolution strategy. Tries are cheap, and they can all run at once.",.9),
 ("end","No slope? Then spend your tries wisely.",1)])
script("10.15-discrete-optimisation", title="Discrete optimisation", yt="Greedy vs Dynamic Programming, and Submodularity | ML Math 10.15",
 about="Some choices come in whole pieces: this coin or that one, this sensor or not. There is no slope between them. This lesson pays six with odd coins to compare greedy choice and dynamic programming, then shows a family of problems where greedy is provably good.",
 learn=["Why greedy choices can fail", "How dynamic programming builds on smaller answers", "What submodular means", "Why greedy is within 63 percent for coverage problems"],
 refs=["Jeff Erickson, Algorithms (free), chapters 3 and 4: https://jeffe.cs.illinois.edu/teaching/algorithms/", "Krause and Golovin, Submodular Function Maximization: https://las.inf.ethz.ch/files/krause12survey.pdf"], tags=["dynamic programming", "greedy algorithm", "submodular", "discrete optimization"],
 lines=[
 ("coins","You have coins of one, three and four. Pay six with as few coins as you can.",.7,"Pay six"),
 ("greedy","The greedy way takes the largest coin that fits. Four, then one, then one. Three coins.",.9,"Greedy"),
 ("better","But three and three makes six with only two. Greedy looked one step ahead, and that was not enough.",1),
 ("table","Dynamic programming solves every smaller amount first. One needs one coin. Two needs two. Three needs one, and four needs one.",1,"Dynamic programming"),
 ("five","For each new amount, try each coin as the last one, and look up the rest. Five is a four and then a one, so two coins.",1),
 ("six","For six, the last coin can be one, three or four. What is left is five, three or two. Three is the cheapest, so six takes two coins.",1.2),
 ("cover","Sometimes greedy is good. Place a few sensors to cover as much of this floor as you can.",.9,"When greedy is good"),
 ("dim","Each new sensor adds less, because some of its floor is already covered. This is called submodular: the gains keep shrinking.",1.4),
 ("bound","For such problems, greedy always reaches at least sixty three percent of the best possible value.",.9),
 ("ml","It helps to choose which data to label, or which features to keep.",.9,"Why ML cares"),
 ("quiz","Your turn. Same coins. What is the fewest you need to pay ten?",5,"Your turn"),
 ("answer","Three. Four, three and three. Greedy would need four coins.",.9),
 ("end","Greedy is quick. Dynamic programming is sure.",1)])
script("10.16-minimax-and-bilevel", title="Minimax and bilevel problems", yt="Minimax and Bilevel Optimisation: GANs and Tuning | ML Math 10.16",
 about="What if two sides turn different knobs of the same function, one to make it small and the other to make it large? Or if one problem sits inside another? This lesson shows why simple gradient steps spiral away in a two player game, how looking ahead fixes it, and where nested problems appear in machine learning.",
 learn=["What a minimax problem and its balance point are", "Why plain gradient steps can spiral away", "How the extragradient method looks ahead", "What a bilevel problem is"],
 refs=["Goodfellow et al., Generative Adversarial Networks: https://arxiv.org/abs/1406.2661", "Gidel et al., A Variational Inequality Perspective on Generative Adversarial Networks: https://arxiv.org/abs/1802.10551", "Franceschi et al., Bilevel Programming for Hyperparameter Optimization and Meta-Learning: https://arxiv.org/abs/1806.04910"], tags=["minimax", "bilevel optimization", "GAN", "saddle point", "extragradient"],
 lines=[
 ("play","Two players share one landscape. Red moves along x, and wants to go low. Blue moves along y, and wants to go high.",.7,"Two players"),
 ("bal","They come to rest on the saddle. Red cannot go lower, and blue cannot go higher. This balance is a minimax point.",1.2),
 ("game","But take a flatter game, x times y. Red steps downhill, blue steps uphill, both at the same time.",.9,"The spiral"),
 ("spin","They should meet at the centre. Instead they circle around it, and drift further out with every step.",2),
 ("look","The cure is to look ahead. Take a trial step, measure the slopes there, then make the real step from where you started.",1.1,"Looking ahead"),
 ("into","Now the path winds inwards. This is the extragradient method.",1.8),
 ("gan","Generative adversarial networks are such a game. One network makes fake pictures, and the other tries to catch them.",.9,"Why ML cares"),
 ("nest","In other problems, one search sits inside another. Outside, you choose a setting. Inside, a model is trained with it.",1,"Bilevel problems"),
 ("outer","Each choice outside gives a new valley inside. The outer score is measured at the bottom of that valley. This is a bilevel problem.",1.6),
 ("quiz","Your turn. Red wants x squared minus y squared to be small, and blue wants it large. Where do they settle?",4.5,"Your turn"),
 ("answer","At zero, zero. Red wants x at zero, and blue wants y at zero.",.9),
 ("end","With two goals, look for balance, and look ahead.",1)])

# Paths of a search, drawn step by step, and round or narrow valleys seen from above.
OPT = SURF + r'''
// The first k steps of a walk through pts, k need not be whole. Returns the path and its head, in pixels.
const trace = (P, pts, k) => {
  k = Math.max(0, Math.min(pts.length - 1, k)); const n = Math.floor(k), q = pts.slice(0, n + 1).map(([x, y]) => [P.X(x), P.Y(y)]);
  if (k > n) { const [a, b] = q[n], c = P.X(pts[n + 1][0]), e = P.Y(pts[n + 1][1]); q.push([a + (c - a) * (k - n), b + (e - b) * (k - n)]); }
  return { d: "M" + q.map((p) => p.map((v) => v.toFixed(1)).join(" ")).join("L"), head: q.at(-1) };
};
// A dot swells and settles at each moment, so that a still picture follows the voice.
const pulse = (e, ...ms) => { const r = +(e.dataset.r ??= e.getAttribute("r")), k = ms.reduce((s, m) => s + Math.sin(Math.PI * go(m, 0.9)), 0); e.setAttribute("r", (r * (1 + 0.5 * k)).toFixed(2)); };
const run = (next, p, n) => { const out = [p]; for (let i = 0; i < n; i++) out.push(next(out.at(-1), i)); return out; };
const rings = (P, n, kap, parent = "art") => { const g = add("g", {}, parent), e = Array.from({ length: n }, () => add("ellipse", { cx: P.X(0), cy: P.Y(0), fill: "none", stroke: "#a89f8b", "stroke-width": 4 }, g)); const fit = (k) => e.forEach((c, i) => { const r = (P.X(10) - P.X(0)) * ((i + 1) / n); set(c, { rx: r, ry: r / Math.sqrt(k) }); }); fit(kap); return { g, fit }; };
const disc = (col, r = 18, parent = "art") => add("circle", { r, fill: col }, parent);
const put = (e, [x, y], o = 1) => set(e, { cx: x, cy: y, o });
// Repeatable noise.
const dice = (seed) => { let s = seed; const u = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; return { u, n: () => Math.sqrt(-2 * Math.log(u())) * Math.cos(6.28318 * u()) }; };
const plain = (o) => plane({ step: [0, 0], ...o });
'''
sq = "<sup>2</sup>"
X, Y = "<i>x</i>", "<i>y</i>"

# ---------------------------------------------------------------- 10.1
page("10.1-what-it-means-to-optimise", "What it means to optimise", "goal-0.3",
 d(330,"say","make one number as small as possible","goal","ball-0.3") + d(560,"mid q","that number is the objective","goal:called","ball-0.3")
 + d(330,"say","walk downhill until it is flat","ball:walk","local-0.3") + d(330,"say","local minimum","local:local","top-0.3") + d(440,"mid q","lowest nearby","local:local+0.6","top-0.3") + d(580,"say",red("global minimum"),"glob:global","top-0.3") + d(690,"mid q","lowest of all","glob:lowest","top-0.3")
 + d(330,"say","slope = 0, three times","top","two-0.3") + d(460,"mid","2 valleys, 1 hilltop","top:valleys","two-0.3")
 + d(330,"say","a saddle","two:flat","ml-0.3") + d(450,"mid",red("one way: a valley"),"two:valley","ml-0.3") + d(530,"mid",blue("the other: a hilltop"),"two:hilltop","ml-0.3")
 + d(330,"say","a true minimum needs every direction to curve up","ml:true","quiz-0.4") + d(640,"mid",blue("some curve down: a saddle"),"ml:often","quiz-0.4"),
 [(400,"eq",f"{X}{sq} − 4{X} + 7")], [(600,"eq",f"2{X} − 4 = 0","answer"), (720,"eq",f"{X} = 2, value 3","answer:two#2")],
 "Know the lowest point, and know where you can get stuck", "10.2 Convex sets and convex functions", OPT + r'''
const f = (x) => x ** 4 / 4 - x ** 3 / 3 - x * x, df = (x) => x ** 3 - x * x - 2 * x, A = add("g", {}), P = plain({ x: [-1.95, 2.95], y: [-3.5, 2.2], parent: A });
add("line", { x1: 95, x2: 1025, y1: 1005, y2: 1005, stroke: INK, "stroke-width": 4 }, A); word(560, 1062, "the knob", "sm q", A); const wrong = word(130, 60, "how wrong", "sm q", A, "start");
const post = pen(GOLD, 9, A), curve = pen(INK, 9, A), low = pen(GOLD, 5, A, { "stroke-dasharray": "3 14" }), flats = [-1, 2, 0].map(() => pen(GOLD, 12, A)), knob = disc(RED, 20, A), b1 = disc(INK, 24, A), b2 = disc(RED, 24, A), wig = [shape(BLUE, A), shape(BLUE, A)];
curve.setAttribute("d", P.path(f, -1.9, 2.9));
const w1 = run((x) => x - 0.03 * df(x), -1.82, 160), w2 = run((x) => x - 0.03 * df(x), 0.35, 160), pos = (w, k) => { const n = Math.min(159, Math.floor(k * 160)); return w[n] + (w[n + 1] - w[n]) * (k * 160 - n); };
const S = surface({ f: (x, y) => x * x - y * y, r: [-1.3, 1.3, -1.3, 1.3], z: [-1.69, 1.69], n: 34, k: 0.55, cy: 540 }), cx = pen(RED, 11), cy = pen(BLUE, 11), sd = disc(INK, 20);
const M = add("g", {}), mini = []; for (let j = 0; j < 7; j++) for (let i = 0; i < 7; i++) { const down = [9, 18, 23, 32, 40, 45].includes(j * 7 + i), e = pen(down ? BLUE : INK, 7, M), x = 125 + i * 132, y = 120 + j * 132, s = down ? -1 : 1; e.setAttribute("d", "M" + [-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1].map((u) => `${x + 40 + u * 42} ${(y + 45 - s * (u * u * 62 - 31)).toFixed(1)}`).join("L")); mini.push([e, down]); }
const Q = add("g", {}), Z = plane({ x: [0, 4], y: [0, 8], parent: Q, step: [1, 1] }), qc = pen(INK, 9, Q), qd = disc(RED, 22, Q); qc.setAttribute("d", Z.path((x) => x * x - 4 * x + 7, 0, 4)); [1, 2, 3].forEach((v) => word(Z.X(v), 1056, v, "sm q", Q)); [3, 7].forEach((v) => word(66, Z.Y(v) + 14, v, "sm q", Q));
lesson((t) => {
  set(A, { o: 1 - go("two-0.4", 0.4) });
  const kx = track(-1.7, ["knob:one-0.2", 1.2, 0.4], ["knob:height", 1.6, 2.6], ["goal:find", 1.6, 2]), ko = 1 - go("ball-0.3", 0.3);
  put(knob, [P.X(kx), 1005], ko); set(post, { d: `M${P.X(kx)} 1005V${P.Y(f(kx))}`, o: ko }); set(low, { d: `M95 ${P.Y(f(2))}H1025`, o: show("goal:lowest", "ball-0.3") });
  const k1 = pos(w1, go("ball:walk", 2.6)), wob = t > at("local:every") ? 0.16 * Math.sin((t - at("local:every")) * 5) * show("local:every", "local.end", 0.3) : 0, x1 = k1 + wob, x2 = pos(w2, go("glob:reach", 2.4));
  put(b1, [P.X(x1), P.Y(f(x1)) - 24], show("ball", "top-0.2")); put(b2, [P.X(x2), P.Y(f(x2)) - 24], show("glob", "top-0.2"));
  flats.forEach((e, i) => { const x = [-1, 2, 0][i], k = go(["top:valleys", "top:valleys+0.35", "top:hill"][i], 0.4); set(e, { d: `M${P.X(x) - 110 * k} ${P.Y(f(x))}H${P.X(x) + 110 * k}`, o: k > 0 ? 1 : 0 }); });
  const s = show("two-0.1", "ml-0.4"), a = -35 + 26 * Math.sin(0.35 * (t - at("two"))); S.view(s, { a, p: 32, s: 235 }); const u = 1.3 * go("two:valley", 0.8), v = 1.3 * go("two:hilltop", 0.8);
  set(cx, { d: s ? S.curve((q) => [q, 0], -u - 1e-3, u) : "", o: s * (u > 0 ? 1 : 0) }); set(cy, { d: s ? S.curve((q) => [0, q], -v - 1e-3, v) : "", o: s * (v > 0 ? 1 : 0) }); put(sd, S.pt(0, 0), s);
  set(M, { o: show("ml", "quiz-0.4") }); mini.forEach(([e, down], i) => set(e, { o: go("ml+" + (0.03 * i).toFixed(2), 0.3) * (down ? 1 : 1 - 0.75 * go("ml:often")) }));
  set(Q, { o: go("quiz", 0.4) }); const q = 3.6 - 1.6 * go("answer:zero", 1); put(qd, [Z.X(q), Z.Y(q * q - 4 * q + 7)], go("answer", 0.3));
});''')
# ---------------------------------------------------------------- 10.2
page("10.2-convex-sets-and-functions", "Convex sets and convex functions", "bent-0.3",
 d(330,"say","the line leaves the shape","bent:line","func-0.3") + d(560,"say",red("not convex"),"bent:not","func-0.3")
 + d(330,"say","the line is never below the curve","chord","wavy-0.3") + d(560,"say",blue("convex"),"chord:convex","wavy-0.3") + d(330,"say","the line cuts a bump","wavy:cuts","why-0.3") + d(450,"say",red("not convex"),"wavy:not","why-0.3")
 + d(330,"say","a valley, and a lower point","why:valley","trap-0.3") + d(330,"say","a convex curve stays under the line","trap:convex","so-0.3") + d(560,"say","so this was no valley","trap:not","so-0.3")
 + d(330,"say","every local minimum is global","so:every","ml-0.3")
 + d(250,"say","linear regression, logistic regression","ml","quiz-0.4") + d(730,"say","neural networks","ml:neural","quiz-0.4"),
 [(400,"say","2 at <i>x</i> = 0, 6 at <i>x</i> = 10<br>at most what at <i>x</i> = 5?")], [(640,"big","≤ 4","answer:four")],
 "If the line never dips under the curve, there are no traps", "10.3 Gradient descent and the learning rate", OPT + r'''
const A = add("g", {}), B = add("g", {}), egg = add("ellipse", { cx: 560, cy: 540, rx: 430, ry: 300, transform: "rotate(-18 560 540)", fill: GOLD, "fill-opacity": 0.35, stroke: INK, "stroke-width": 7 }, A);
// A bent shape: a wide smile between two arcs around (560, 230).
const C = [560, 250], arcP = (r, a) => [C[0] + r * Math.cos(a * R), C[1] + r * Math.sin(a * R)], xy = (p) => p.map((v) => v.toFixed(1)).join(" ");
add("path", { d: `M${xy(arcP(480, 10))}A480 480 0 0 1 ${xy(arcP(480, 170))}A110 110 0 0 1 ${xy(arcP(260, 170))}A260 260 0 0 0 ${xy(arcP(260, 10))}A110 110 0 0 1 ${xy(arcP(480, 10))}Z`, fill: GOLD, "fill-opacity": 0.35, stroke: INK, "stroke-width": 7 }, B);
const seg = pen(BLUE, 10), out = pen(RED, 12), e1 = disc(BLUE, 22), e2 = disc(BLUE, 22);
const F = add("g", {}), P = plain({ x: [-3, 3], y: [-0.6, 9.4], parent: F }), f = (x) => 0.85 * x * x + 0.4, g = (x) => 0.55 * x * x + 1.5 * Math.sin(2.4 * x + 0.4) + 2.1;
const curve = pen(INK, 9, F), bump = pen(RED, 14, F), chord = pen(BLUE, 9, F), c1 = disc(BLUE, 20, F), c2 = disc(BLUE, 20, F);
const T = add("g", {}), Z = plain({ x: [-3, 3], y: [-0.6, 9.4], parent: T }), h = (x) => 0.5 * x * x - 1.679 * x + 2.357, under = add("path", { fill: BLUE, "fill-opacity": 0.13 }, T), tl = pen(BLUE, 9, T), bowl = pen(INK, 9, T), tc = pen(INK, 9, T), pa = disc(INK, 22, T), pb = disc(RED, 22, T);
bowl.setAttribute("d", Z.path((x) => 6 + 6 * (x + 1.5) ** 2, -1.95, -1.05)); under.setAttribute("d", `M${Z.X(-1.5)} ${Z.Y(6)}L${Z.X(2)} ${Z.Y(1)}V${Z.Y(-0.6)}H${Z.X(-1.5)}Z`);
const N = add("g", {}), P1 = plain({ x: [-3, 3], y: [0, 9], box: [170, 80, 780, 400], parent: N }), P2 = plain({ x: [-3, 3], y: [0, 9], box: [170, 590, 780, 400], parent: N }), n1 = pen(INK, 9, N), n2 = pen(INK, 9, N), nb = [disc(RED, 19, N), disc(RED, 19, N)];
const g2 = (x) => 0.5 * x * x + 1.5 * Math.sin(4.2 * x + 0.6) + 2.3; n1.setAttribute("d", P1.path((x) => 0.9 * x * x + 0.5, -3, 3)); n2.setAttribute("d", P2.path(g2, -3, 3));
const roll = (fn, x) => { const w = run((x) => x - 0.012 * (fn(x + 1e-4) - fn(x - 1e-4)) / 2e-4, x, 220); return (k) => w[Math.round(219 * k)]; }, r1 = roll((x) => 0.9 * x * x + 0.5, -2.7), r2 = roll(g2, 2.6);
const starts = [-2.8, -1.2, 1.9, 2.9].map((x) => [x, disc(RED, 20, F)]);
const Q = add("g", {}), V = plane({ x: [0, 10], y: [0, 8], step: [5, 2], parent: Q }), ql = pen(BLUE, 8, Q), qc = pen(INK, 7, Q), qs = [disc(BLUE, 21, Q), disc(BLUE, 21, Q)], qd = disc(RED, 23, Q); put(qs[0], [V.X(0), V.Y(2)]); put(qs[1], [V.X(10), V.Y(6)]); word(V.X(5), 1058, "5", "sm q", Q); word(V.X(10), 1058, "10", "sm q", Q); [2, 4, 6].forEach((v) => word(62, V.Y(v) + 14, v, "sm q", Q));
lesson((t) => {
  const bt = go("bent-0.1", 0.5), s = 1 - go("func-0.3", 0.3); set(A, { o: s * (1 - bt) }); set(B, { o: s * bt });
  const w = 0.8 * t, inA = [[560 + 300 * Math.cos(w + 2.6), 540 + 170 * Math.sin(w + 2.6)], [560 + 290 * Math.cos(1.37 * w), 540 + 160 * Math.sin(1.37 * w + 0.3)]], swing = 6 * Math.sin(1.1 * (t - at("bent"))), inB = [arcP(370, 165 + swing * 0.8), arcP(370, 18 + swing)];
  const [p, q] = [0, 1].map((i) => inA[i].map((v, j) => v + (inB[i][j] - v) * bt)), so = s * go("shape:two", 0.4), sl = go("shape:join", 0.7);
  put(e1, p, so); put(e2, q, so); set(seg, { d: `M${xy(p)}L${xy([p[0] + (q[0] - p[0]) * sl, p[1] + (q[1] - p[1]) * sl])}`, o: so * (sl > 0 ? 1 : 0) });
  let lo = 2, hi = -1; for (let i = 0; i <= 200; i++) { const u = i / 200, r = Math.hypot(p[0] + (q[0] - p[0]) * u - C[0], p[1] + (q[1] - p[1]) * u - C[1]); if (r < 260) { lo = Math.min(lo, u); hi = u; } }
  const mix = (u) => [p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u]; set(out, { d: hi > lo ? `M${xy(mix(lo))}L${xy(mix(hi))}` : "", o: s * go("bent:leaves", 0.4) });
  const fo = show("func-0.2", "why-0.3") + show("so-0.2", "ml-0.3"), wv = t < at("so-0.3") ? go("wavy-0.2", 0.9) : 0, fn = (x) => f(x) + (g(x) - f(x)) * wv; set(F, { o: fo });
  if (fo) {
    curve.setAttribute("d", P.path(fn, -3.05, 3.05));
    const go2 = t - at("chord"), m = clamp(go2 / 0.8), a0 = -2 + m * (1 - wv) * (0.75 * Math.sin(0.9 * go2)), b0 = 2.4 - m * (1 - wv) * (1.1 * (1 - Math.cos(0.7 * go2))) / 2, a = a0 + (-1.9 - a0) * wv, b = b0 + (1.35 - b0) * wv, l = (x) => fn(a) + ((fn(b) - fn(a)) * (x - a)) / (b - a), co = t < at("so-0.3") ? 1 : 0, k = go("func:join", 0.7);
    put(c1, [P.X(a), P.Y(fn(a))], co * go("func:pick")); put(c2, [P.X(b), P.Y(fn(b))], co * go("func:pick")); set(chord, { d: `M${P.X(a)} ${P.Y(l(a))}L${P.X(a + (b - a) * k)} ${P.Y(l(a + (b - a) * k))}`, o: co * (k > 0 ? 1 : 0) });
    set(bump, { d: P.path((x) => (fn(x) > l(x) + 0.02 ? fn(x) : NaN), a, b), o: co * go("wavy:cuts", 0.4) });
    starts.forEach(([x, e], i) => { const y = x * (1 - go(`so:downhill+${(0.15 * i).toFixed(2)}`, 1.6)); put(e, [P.X(y), P.Y(f(y)) - 20], go("so", 0.4)); });
  }
  set(T, { o: show("why-0.1", "so-0.3") }); put(pa, [Z.X(-1.5), Z.Y(6) - 4], go("why:rest", 0.3)); put(pb, [Z.X(2), Z.Y(1)], go("why:lower", 0.3)); const j = go("why:join", 0.8), tr = go("trap:convex", 0.8);
  set(tl, { d: `M${Z.X(-1.5)} ${Z.Y(6)}L${Z.X(-1.5 + 3.5 * j)} ${Z.Y(6 - 5 * j)}`, o: j > 0 ? 1 : 0 }); set(under, { o: go("trap:curve", 0.5) }); set(bowl, { o: go("why:valley-0.6") * (1 - tr) }); set(tc, { d: Z.path(h, -2.2, -2.2 + 5.2 * go("trap:under", 1.2)), o: tr });
  set(N, { o: show("ml-0.1", "quiz-0.4") }); [n2, nb[1]].forEach((e) => set(e, { o: go("ml:neural-0.3") })); const x1 = r1(go("ml:regression", 1.8)), x2 = r2(go("ml:networks", 1.8)); put(nb[0], [P1.X(x1), P1.Y(0.9 * x1 * x1 + 0.5) - 19]); set(nb[1], { cx: P2.X(x2), cy: P2.Y(g2(x2)) - 19 });
  set(Q, { o: go("quiz", 0.4) }); const ql1 = go("answer:line", 0.8), sag = 0.055 + 0.035 * Math.sin(1.3 * t); set(ql, { d: `M${V.X(0)} ${V.Y(2)}L${V.X(10 * ql1)} ${V.Y(2 + 4 * ql1)}`, o: ql1 > 0 ? 1 : 0 }); qc.setAttribute("d", V.path((x) => 2 + 0.4 * x - sag * x * (10 - x), 0, 10)); put(qd, [V.X(5), V.Y(4)], go("answer:four", 0.3));
});''')
# ---------------------------------------------------------------- 10.3
page("10.3-gradient-descent", "Gradient descent", "slope-0.3",
 d(330,"eq",f"error = {X}{sq}","slope","rule-0.3") + d(470,"eq",f"slope = 2 × 4 = {shade('8')}","slope:two","rule-0.3","font-size:80px") + d(610,"say","so go left","slope:left","rule-0.3")
 + d(330,"mid","learning rate × slope","rule:learning","many-0.3") + d(240,"mid",f"new {X} = {X} −","rule:new","many-0.3")
 + d(460,"eq",f"4 − ¼ × 8 = {red('2')}","step:quarter","small-0.3","font-size:80px") + d(580,"eq",f"2 − ¼ × 4 = {red('1')}","again:shorter","small-0.3","font-size:80px") + d(700,"eq",f"1 − ¼ × 2 = {red('½')}","again:one","small-0.3","font-size:80px")
 + d(480,"say",f"rate {shade('0.01')}: it crawls","small","bounce-0.3") + d(600,"mid q","90 steps so far","small:crawls","bounce-0.3") + d(480,"say",f"rate {shade('1')}: it bounces","bounce","blow-0.3") + d(480,"say",f"rate {shade('1.1')}: it blows up","blow","many-0.3")
 + d(330,"say","many knobs: the slope becomes the gradient","many:gradient","quiz-0.4") + d(650,"mid q","same rule","many:same","quiz-0.4"),
 [(400,"mid",f"error = {X}{sq}, at {X} = 3"), (490,"mid","learning rate ½")], [(640,"eq","3 − ½ × 6 = 0","answer:half")],
 "Too small crawls, too large blows up", "10.4 Convergence rates", OPT + r'''
const f = (x) => x * x, A = add("g", {}), P = plane({ x: [-4.65, 4.65], y: [-1.6, 21.6], step: [1, 0], parent: A }); [-4, -2, 2, 4].forEach((v) => word(P.X(v), P.Y(0) + 56, fix(v), "sm q", A));
const curve = pen(INK, 8, A), tan = pen(GOLD, 9, A), path = pen(RED, 7, A), marks = Array.from({ length: 9 }, () => disc(RED, 13, A)), ball = disc(RED, 23, A), hop = shape(RED, A), left = shape(BLUE, A); curve.setAttribute("d", P.path(f, -4.647, 4.647));
add("line", { x1: 95, x2: 1025, y1: P.Y(0), y2: P.Y(0), stroke: INK, "stroke-width": 4 }, A);
const go1 = (eta, x, n) => run((x) => x - eta * 2 * x, x, n).map((x) => [x, x * x]), W = { good: go1(0.25, 4, 5), small: go1(0.01, 4, 90), bounce: go1(1, 4, 5), blow: go1(1.1, 1.5, 6), quiz: go1(0.5, 3, 1) };
const S = surface({ f: (x, y) => x * x + 0.5 * y * y, r: [-2, 2, -2, 2], z: [0, 6], n: 34, k: 0.35, cy: 560 }), lev = pen(INK, 3), sp = pen(RED, 9), sb = disc(RED, 20), sw = run(([x, y]) => [x - 0.24 * x, y - 0.12 * y], [-1.8, 1.8], 14);
const chain = (ref, n, each) => { const t0 = at(ref); let s = 0; for (let i = 0; i < n; i++) s += go(t0 + i * each, each * 0.75); return s; };
lesson((t) => {
  const o = 1 - show("many-0.3", "quiz", 0.4), q = t > at("quiz-0.2"); set(A, { o });
  const m = q ? "quiz" : t > at("blow-0.2") ? "blow" : t > at("bounce-0.2") ? "bounce" : t > at("small-0.2") ? "small" : "good", w = W[m];
  const k = m === "good" ? go("step:move", 0.9) + chain("again:one", 1, 0.8) + chain("again:one#2", 1, 0.8) + chain("again:shrink", 2, 0.7) : m === "small" ? 90 * line("small:learning", at("small.end") + 1.2 - at("small:learning")) : m === "bounce" ? chain("bounce:jump", 5, 0.8) : m === "blow" ? chain("blow:larger", 6, 0.62) : go("answer:land", 0.8);
  const n = trace(P, w, k), x = P.X.length ? w[Math.floor(Math.min(k, w.length - 1))][0] : 0, u = k % 1, nx = w[Math.min(w.length - 1, Math.floor(k) + 1)][0], xx = x + (nx - x) * u, dip = Math.sin(Math.PI * u) * 0;
  set(path, { d: n.d, o: m === "small" ? 0 : 1 }); put(ball, m === "small" ? [P.X(xx), P.Y(f(xx))] : n.head, go("start:stand", 0.3));
  marks.forEach((e, i) => { const j = m === "small" ? i * 10 : i; w[j] && k >= j + (i ? -0.01 : 0.02) ? put(e, [P.X(w[j][0]), P.Y(w[j][1])], 0.55) : set(e, { o: 0 }); });
  const s = show("slope:slope", "step:move", 0.4) + (q ? show("answer", "answer:land", 0.3) : 0), a = q ? 3 : 4; set(tan, { d: `M${P.X(a - 0.75)} ${P.Y(a * a - 1.5 * a)}L${P.X(a + (q ? 0.7 : 0.55))} ${P.Y(a * a + 2 * a * (q ? 0.7 : 0.55))}`, o: s });
  set(left, { d: arrow(P.X(3.7), P.Y(8), P.X(3.7) - 190 * go("slope:left", 0.5), P.Y(8), 14), o: show("slope:left", "rule") });
  const l = show("many-0.1", "quiz-0.4"); S.view(l, { a: -30 + 5 * (t - at("many")) / 3, p: 42, s: 205 }); const c = Math.min(14, 14 * go("many", 6)), g = l ? run((p) => p, 0, 0) && sw.slice(0, Math.ceil(c) + 1) : [];
  if (l) { const i = Math.floor(c), h = sw[i], e = sw[Math.min(14, i + 1)], p = [h[0] + (e[0] - h[0]) * (c - i), h[1] + (e[1] - h[1]) * (c - i)]; sp.setAttribute("d", S.path([...sw.slice(0, i + 1), p], true)); put(sb, S.pt(...p)); lev.setAttribute("d", [0.4, 1.2, 2.4, 4].map((v) => S.level(v, 40)).join("")); } set(sp, { o: l }); set(sb, { o: l }); set(lev, { o: 0.45 * l });
});''')
# ---------------------------------------------------------------- 10.4
KAP = "<i>κ</i>"
page("10.4-convergence-rates", "Convergence rates", "narrow-0.3",
 d(330,"say","ten times as curved one way","narrow:ten","why-0.3") + d(560,"say","so it zigzags","narrow:zigzags","why-0.3")
 + d(330,"say",blue("steep walls limit the step"),"why:walls","kappa-0.3") + d(560,"say",red("the floor needs longer ones"),"why:floor","kappa-0.3")
 + d(330,"mid",f"{blue('<i>L</i>')}: largest curvature","kappa:largest","log-0.3") + d(410,"mid",f"{red('<i>μ</i>')}: smallest curvature","kappa:smallest","log-0.3") + d(520,"eq",f"{KAP} = {frac(blue('<i>L</i>'), red('<i>μ</i>'))}","kappa:divide","log-0.3","font-size:80px")
 + d(710,"eq",f"{frac(KAP+' − 1', KAP+' + 1')} = {frac('9','11')}","rate:fraction","log-0.3","font-size:80px")
 + d(330,"say","distance left, on a log scale","log:log","ml-0.3") + d(560,"say",f"{KAP} = 10: {blue('35 steps')}","count:thirty","ml-0.3") + d(660,"say",f"{KAP} = 100: {red('346 steps')}","count:hundred#2","ml-0.3") + d(770,"mid q","to get 1000 times closer","count:thousand","ml-0.3")
 + d(330,"say","scale your inputs","ml:scale","quiz-0.4") + d(450,"mid q","it makes the valley rounder","ml:scale+0.8","quiz-0.4"),
 [(400,"say","curvatures from 2 to 50")], [(630,"eq",f"{KAP} = 25","answer:twenty")],
 "Round is fast, narrow is slow", "10.5 Stochastic gradient descent", OPT + r'''
const A = add("g", {}), P = plain({ x: [-10, 10], y: [-10, 10], parent: A }), E = rings(P, 5, 1, A), path = pen(RED, 8, A), pts = Array.from({ length: 14 }, () => disc(RED, 11, A)), ball = disc(RED, 20, A), goal = disc(INK, 12, A), up = shape(BLUE, A), flat = shape(RED, A), Lt = word(0, 0, "L", "blue", A), Mt = word(0, 0, "μ", "red", A); [Lt, Mt].forEach((e) => e.setAttribute("font-style", "italic")); put(goal, [P.X(0), P.Y(0)]);
const gd = (k, p, n) => run(([x, y]) => [x * (1 - 2 / (1 + k)), y * (1 - (2 * k) / (1 + k))], p, n), one = [[-8, 5], [0, 0]], zig = gd(10, [-9, 2.6], 40);
const G = add("g", {}), g0 = add("g", {}, G), mk = (y, s) => { add("line", { x1: 190, x2: 1010, y1: y, y2: y, stroke: SOFT, "stroke-width": 3 }, g0); word(172, y + 15, s, "sm q", g0, "end"); }; ["1", "0.1", "0.01", "0.001"].forEach((s, i) => mk(150 + i * 250, s)); add("line", { x1: 190, x2: 190, y1: 110, y2: 940, stroke: INK, "stroke-width": 4 }, g0); const sl = word(600, 1035, "steps", "sm q", G);
const l1 = pen(BLUE, 9, G), l2 = pen(RED, 9, G), d1 = disc(BLUE, 17, G), d2 = disc(RED, 17, G), t1 = word(0, 0, "35", "blue", G), t2 = word(0, 0, "346", "red", G);
const chain = (ref, n, each) => { const t0 = at(ref); let s = 0; for (let i = 0; i < n; i++) s += go(t0 + i * each, each * 0.8); return s; };
const uv = [word(560, 1050, "metres", "sm q", A), word(560, 60, "", "sm q", A)];
lesson((t) => {
  const late = t > at("ml-0.35"), q = go("quiz-0.1", 0.7), k = late ? (t > at("quiz-0.4") ? 1 + 24 * q : 60 + (1 - 60) * go("ml:scale", 1.6)) : 1 + 9 * go("narrow:squeeze", 1); E.fit(k);
  set(A, { o: late ? go("ml-0.2") : 1 - go("log-0.3", 0.3) }); set(uv[0], { o: 0 });
  const nar = t > at("narrow-0.1"), w = nar ? zig : one, n = nar ? chain("narrow:zigzags-0.4", 40, 0.42) : go("round:one", 0.9), tr = trace(P, w, n), on = late ? 0 : nar ? 1 - 0 : 1; set(path, { d: tr.d, o: on * (nar ? go("narrow:zigzags-0.4", 0.2) : go("round:points", 0.2)) }); put(ball, tr.head, on * (nar ? go("narrow:direction", 0.4) : 1 - go("narrow-0.3", 0.2)));
  pts.forEach((e, i) => { nar && w[i] && n >= i ? put(e, [P.X(w[i][0]), P.Y(w[i][1])], on * (n > 0 ? 1 : 0)) : set(e, { o: 0 }); });
  const a = go("why:walls", 0.6), b = go("why:floor", 0.6), ex = 1 - go("log-0.3", 0.3); set(up, { d: arrow(P.X(4.2), P.Y(0), P.X(4.2), P.Y(0) - 130 * a, 14), o: a * (late ? 0 : ex) }); set(flat, { d: arrow(P.X(0), P.Y(-4.6), P.X(9 * b), P.Y(-4.6), 14), o: b * (late ? 0 : ex) });
  set(Lt, { x: P.X(4.2), y: P.Y(0) - 158, o: late ? 0 : go("kappa:l") }); set(Mt, { x: P.X(9.6), y: P.Y(-4.6) + 16, o: late ? 0 : go("kappa:mu") });
  set(G, { o: show("log-0.1", "ml-0.35") }); const M = 45 * (1 + (390 / 45 - 1) * go("count:condition", 1.4)), X = (s) => 190 + (820 * s) / M, Y = (s, r) => 150 + (250 * -Math.log10(r)) * s, r1 = 9 / 11, r2 = 99 / 101, a1 = Math.min(34.42, M) * go("log:fixed", 1.8), a2 = Math.min(345.4, M) * go("log:fixed+0.4", 1.8);
  l1.setAttribute("d", `M190 150L${X(a1)} ${Y(a1, r1)}`); l2.setAttribute("d", `M190 150L${X(a2)} ${Y(a2, r2)}`); put(d1, [X(34.42), Y(34.42, r1)], go("count:thirty")); put(d2, [X(345.4), Y(345.4, r2)], go("count:hundred#2")); set(t1, { x: X(34.42) + 58, y: 885, o: go("count:thirty") }); set(t2, { x: X(345.4) + 30, y: 860, o: go("count:hundred#2") });
});''')
# ---------------------------------------------------------------- 10.5
page("10.5-stochastic-gradient-descent", "Stochastic gradient descent", "mean-0.3",
 d(330,"say",red("true gradient")+": the average","mean","batch-0.3") + d(560,"mid q","one look at every example","mean:million","batch-0.3")
 + d(330,"say",shade("a mini batch: 4 at random"),"batch:few","walk-0.3") + d(560,"mid q","a bit wrong, but cheap","batch:wrong","fair-0.3") + d(560,"say","right on average","fair:average","walk-0.3")
 + d(330,"say",blue("all the data")+": smooth","walk","size-0.3") + d(440,"say",red("small batches")+": shaky, but cheap","walk:stochastic","size-0.3")
 + d(330,"say","4 × the batch, ½ the noise","size:four","jitter-0.3") + d(560,"eq","noise ∝ "+frac("1","√<i>B</i>"),"size:halves","jitter-0.3","font-size:80px")
 + d(330,"say","fixed rate: it keeps wandering","jitter:fixed","epoch-0.3") + d(560,"say","lower the rate: it settles","decay","epoch-0.3")
 + d(330,"say","one epoch","epoch:epoch","quiz-0.4") + d(450,"mid","1000 examples ÷ 50 = 20 steps","epoch:thousand","quiz-0.4"),
 [(400,"say","a batch 100 times larger")], [(620,"eq","1 ÷ √100 = "+frac("1","10"),"answer")],
 "Many rough steps beat one perfect step", "10.6 Momentum and Nesterov acceleration", OPT + r'''
const D = dice(11), O = [330, 790], A = add("g", {}), data = Array.from({ length: 28 }, (_, i) => { const x = 330 + 330 + 125 * D.n(), y = 790 - 330 + 125 * D.n(); return [Math.min(1000, x), Math.max(80, y)]; });
const mean = (s) => [0, 1].map((j) => s.reduce((a, i) => a + data[i][j], 0) / s.length), all = data.map((_, i) => i), mu = mean(all), rays = data.map(() => add("path", { fill: "#a9bcd3" }, A)), dt = data.map((p) => put(disc(BLUE, 15, A), p)), sel = data.map((p) => put(add("circle", { r: 25, fill: "none", stroke: GOLD, "stroke-width": 8 }, A), p)), big = shape(RED, A), few = shape(GOLD, A), old = [0, 1, 2, 3, 4].map(() => add("path", { fill: GOLD, "fill-opacity": 0.35 }, A)); put(disc(INK, 20, A), O);
const pick = () => { const s = new Set(); while (s.size < 4) s.add(Math.floor(D.u() * 28)); return [...s]; }, batches = Array.from({ length: 6 }, pick);
const B = add("g", {}), P = plain({ x: [-10, 10], y: [-10, 10], parent: B }), E = rings(P, 5, 3, B), smooth = pen(BLUE, 9, B), rough = pen(RED, 6, B), h1 = disc(BLUE, 20, B), h2 = disc(RED, 20, B); put(disc(INK, 11, B), [P.X(0), P.Y(0)]);
const N = dice(5), full = run(([x, y]) => [x - 0.09 * x, y - 0.27 * y], [-8.6, 4.6], 12), sgd = run(([x, y]) => [x - 0.09 * (x + 5 * N.n()), y - 0.09 * (3 * y + 7 * N.n())], [-8.6, 4.6], 60), W = dice(3), wander = run(([x, y]) => [x - 0.12 * (x + 9 * W.n()), y - 0.12 * (3 * y + 13 * W.n())], [1.5, 1], 46), settle = run(([x, y], i) => { const r = 0.12 / (1 + i / 7); return [x - r * (x + 9 * W.n()), y - r * (3 * y + 13 * W.n())]; }, wander.at(-1), 90);
const lim2 = (v) => Math.max(-2.3, Math.min(2.3, v)), C = add("g", {}), ct = [[330, "batch of 4", 1], [800, "batch of 16", 0.5]].map(([cx, s, r]) => { word(cx, 830, s, "q", C); add("circle", { cx, cy: 520, r: 200 * r, fill: "none", stroke: INK, "stroke-width": 4, "stroke-dasharray": "4 14", "stroke-linecap": "round" }, C); const p = Array.from({ length: 60 }, () => put(disc(GOLD, 11, C), [cx + 92 * r * lim2(N.n()), 520 + 92 * r * lim2(N.n())])); put(disc(RED, 17, C), [cx, 520]); return p; });
const G = add("g", {}), cells = []; for (let i = 0; i < 1000; i++) cells.push(add("rect", { x: 118 + (i % 50) * 17.8, y: 95 + Math.floor(i / 50) * 44, width: 13, height: 36, rx: 3, fill: SOFT }, G));
const Q = add("g", {}), qp = Array.from({ length: 90 }, () => [lim2(N.n()), lim2(N.n()), disc(GOLD, 11, Q)]); put(disc(RED, 15, Q), [560, 540]);
lesson((t) => {
  const o = 1 - go("walk-0.3", 0.3); set(A, { o }); const m = go("mean:average", 0.6), f = go("batch:few", 0.4), fair = t > at("fair:another") ? Math.min(5, 1 + Math.floor((t - at("fair:another")) / 1.05)) : 0, s = batches[fair];
  data.forEach((p, i) => { const k = go("data+" + (0.045 * i).toFixed(3), 0.4), a = go("data:opinion-0.6", 0.8), dim = 1 - 0.65 * f, on = s.includes(i); set(dt[i], { o: k * (on ? 1 : dim) }); const q = [O[0] + (p[0] - O[0]) * 0.94, O[1] + (p[1] - O[1]) * 0.94]; set(rays[i], { d: arrow(...O, O[0] + (q[0] - O[0]) * a, O[1] + (q[1] - O[1]) * a, 5), o: a > 0 ? 1 - 0.75 * Math.max(m, f) : 0 }); set(sel[i], { o: f && on ? f : 0 }); });
  set(big, { d: arrow(...O, O[0] + (mu[0] - O[0]) * m, O[1] + (mu[1] - O[1]) * m, 20), o: m > 0 ? 1 - 0.45 * f : 0 }); const fm = mean(s), fk = fair ? 1 : go("batch:arrow", 0.5); set(few, { d: arrow(...O, O[0] + (fm[0] - O[0]) * fk, O[1] + (fm[1] - O[1]) * fk, 14), o: fk > 0 ? 1 : 0 });
  old.forEach((e, i) => { const b = mean(batches[i]); set(e, { d: arrow(...O, ...b, 10), o: fair > i ? 1 : 0 }); });
  const wk = show("walk-0.1", "size-0.3"), jt = show("jitter-0.1", "epoch-0.3"); set(B, { o: Math.max(wk, jt) });
  const a = trace(P, full, 12 * go("walk:smooth-0.8", 2.6)), b = trace(P, sgd, 60 * line("walk:stochastic", 4.6)); set(smooth, { d: a.d, o: wk }); put(h1, a.head, wk); set(rough, { d: b.d, o: wk * go("walk:stochastic", 0.1) }); put(h2, b.head, wk * go("walk:stochastic", 0.1));
  if (jt) { const j = 46 * line("jitter", at("decay") - at("jitter")), l = 90 * line("decay", at("epoch-0.4") - at("decay")), c = trace(P, wander, j), e = trace(P, settle, l); set(rough, { d: l > 0 ? e.d : c.d, o: jt * 0.75 }); put(h2, l > 0 ? e.head : c.head, jt); }
  set(C, { o: show("size-0.1", "jitter-0.3") }); ct.forEach((c, i) => c.forEach((e, j) => set(e, { o: go(`${i ? "size:four" : "size"}+${(0.012 * j).toFixed(3)}`, 0.3) * 0.8 })));
  const eo = show("epoch-0.1", "quiz-0.4"); set(G, { o: eo }); if (eo) { const r = 20 * line("epoch:thousand", 3.6); cells.forEach((e, i) => { const y = Math.floor(i / 50); set(e, { fill: y < Math.floor(r) ? BLUE : y < r ? GOLD : SOFT }); }); }
  set(Q, { o: go("quiz", 0.4) }); const z = 175 * (1 - 0.9 * go("answer:ten", 1.2)); qp.forEach(([x, y, e]) => put(e, [560 + z * x, 540 + z * y], 0.8));
});''')
# ---------------------------------------------------------------- 10.6
page("10.6-momentum-and-nesterov", "Momentum and Nesterov", "ball-0.3",
 d(330,"say",blue("plain descent")+": zigzag","ball:now","rule-0.3") + d(560,"say",red("heavy ball")+": keeps its speed","ball:heavy","rule-0.3")
 + d(300,"mid q","velocity","rule","nest-0.3") + d(370,"eq",f"{red('<i>v</i>')} = 0.9 {red('<i>v</i>')} + {shade('push')}","rule:keep","nest-0.3","font-size:80px") + d(490,"eq",f"{X} = {X} + {red('<i>v</i>')}","rule:push","nest-0.3","font-size:80px") + d(650,"say","zigzags cancel","cancel:cancel","ten-0.3") + d(740,"say","progress adds up","cancel:add","ten-0.3")
 + d(650,"eq",f"{frac('1','1 − 0.9')} = 10","ten:one#2","nest-0.3","font-size:80px")
 + d(330,"say","look ahead first","nest:look","fast-0.3") + d(450,"mid q","move with the velocity","nest:move","fast-0.3") + d(540,"mid",shade("then correct with the slope there"),"nest:measure","fast-0.3")
 + d(300,"mid","condition number 100","fast:condition","quiz-0.4") + d(410,"say",f"{blue('plain')}: 346 steps","fast:three","quiz-0.4") + d(510,"say",f"{red('momentum')}: 35","fast:shrinks","quiz-0.4") + d(660,"eq","√100 = 10","root","quiz-0.4"),
 [(400,"say","keep 0.99 of the velocity")], [(620,"eq",f"{frac('1','0.01')} = 100","answer")],
 "Zigzags cancel, and progress adds up", "10.7 Adaptive methods", OPT + r'''
const A = add("g", {}), P = plain({ x: [-10, 10], y: [-10, 10], parent: A }), E = rings(P, 5, 16, A), pg = pen(BLUE, 6, A), pm = pen(RED, 8, A), hb = disc(BLUE, 17, A), hr = disc(RED, 25, A); put(disc(INK, 11, A), [P.X(0), P.Y(0)]);
const gd = run(([x, y]) => [x * (1 - 0.115), y * (1 - 0.115 * 16)], [-9, 2.2], 40).map(([x, y]) => [x, y]), mo = (() => { const out = [[-9, 2.2]]; let v = [0, 0]; for (let i = 0; i < 70; i++) { const [x, y] = out.at(-1); v = [0.86 * v[0] - 0.02 * x, 0.86 * v[1] - 0.02 * 16 * y]; out.push([x + v[0], y + v[1]]); } return out; })();
// One update, large: old velocity, push, new velocity.
const V = add("g", {}), v0 = [170, 420], a1 = [330, 90], a2 = [-20, 330], vo = shape("#dba394", V), vp = shape(GOLD, V), vn = shape(RED, V), names = [word(430, 380, "0.9 × old velocity", "red", V, "start"), word(560, 640, "push downhill", "shade", V, "start"), word(110, 700, "new velocity", "red", V, "start")]; put(disc(INK, 18, V), v0);
const C = add("g", {}), ud = Array.from({ length: 8 }, () => shape(BLUE, C)), rt = Array.from({ length: 8 }, () => shape(RED, C)), cl = [word(560, 120, "across the valley", "sm q", C), word(560, 700, "along the valley", "sm q", C), word(560, 480, "sum: 0", "blue", C), word(560, 960, "sum: 8 pushes", "red", C)];
const T = add("g", {}), Z = plane({ x: [0, 50], y: [0, 11], step: [0, 0], box: [150, 90, 860, 850], parent: T }), sp = pen(RED, 10, T), cap = pen(GOLD, 6, T, { "stroke-dasharray": "3 14" }); add("path", { d: "M150 90V940H1010", fill: "none", stroke: INK, "stroke-width": 4 }, T); word(580, 1020, "steps", "sm q", T); word(180, 70, "speed, in pushes", "sm q", T, "start"); word(128, Z.Y(10) + 15, "10", "sm q", T, "end"); word(128, Z.Y(1) + 15, "1", "sm q", T, "end");
const M = add("g", {}), p0 = [150, 300], vv = [560, 330], ahead = [p0[0] + vv[0], p0[1] + vv[1]], nv = shape(RED, M), ng = shape(GOLD, M), nr = shape(INK, M), nd = [disc(INK, 20, M), add("circle", { r: 20, fill: "none", stroke: RED, "stroke-width": 7 }, M)], nt = [word(330, 560, "velocity", "red", M), word(ahead[0] + 40, ahead[1] + 80, "slope measured here", "shade", M), word(620, 330, "real step", "", M)]; put(nd[0], p0); put(nd[1], ahead);
const G = add("g", {}), LX = (s) => 190 + (820 * s) / 400, LY = (s, r) => 150 + 250 * s * -Math.log10(r); ["1", "0.1", "0.01", "0.001"].forEach((s, i) => { add("line", { x1: 190, x2: 1010, y1: 150 + i * 250, y2: 150 + i * 250, stroke: SOFT, "stroke-width": 3 }, G); word(172, 165 + i * 250, s, "sm q", G, "end"); }); add("line", { x1: 190, x2: 190, y1: 110, y2: 940, stroke: INK, "stroke-width": 4 }, G); word(600, 1035, "steps", "sm q", G); word(230, 90, "distance left", "sm q", G, "start"); const g1 = pen(BLUE, 9, G), g2 = pen(RED, 9, G), e1 = word(LX(345) + 66, 882, "346", "blue", G), e2 = word(LX(35) + 60, 880, "35", "red", G);
lesson((t) => {
  const again = show("nest-0.1", "nest:look-0.3", 0.3), o = 1 - go("rule-0.3", 0.3) + again, k = again ? 0 : t > at("ball:now") ? 40 * line("ball:now", 11) : 12 * line("zig", at("zig.end") + 0.8 - at("zig")), a = trace(P, gd, k), on = t < at("ball-0.2") || t > at("ball:now-0.1") ? 1 : 0; set(A, { o }); set(pg, { d: a.d, o: on }); put(hb, a.head, on);
  const h = trace(P, mo, again ? 70 * line("nest", at("nest:look") - at("nest") + 0.4) : 70 * line("ball:heavy", 6.5)), r = go("ball:heavy-0.4", 0.3); set(pm, { d: h.d, o: r }); put(hr, h.head, r);
  set(V, { o: show("rule-0.1", "cancel-0.3") }); const u1 = go("rule:velocity", 0.7), k9 = 1 - 0.1 * go("rule:nine", 0.6), u2 = go("rule:push", 0.7), u3 = go("rule:downhill", 0.7), b = [v0[0] + a1[0] * 1.9 * k9 * u1, v0[1] + a1[1] * 1.9 * k9 * u1], c = [b[0] + a2[0] * u2, b[1] + a2[1] * u2];
  set(vo, { d: arrow(...v0, ...b, 20), o: u1 > 0 ? 1 : 0 }); set(vp, { d: arrow(...b, ...c, 18), o: u2 > 0 ? 1 : 0 }); const full = [v0[0] + a1[0] * 1.71 + a2[0], v0[1] + a1[1] * 1.71 + a2[1]]; set(vn, { d: arrow(...v0, v0[0] + (full[0] - v0[0]) * u3, v0[1] + (full[1] - v0[1]) * u3, 24), o: u3 > 0 ? 1 : 0 });
  set(names[0], { x: 470, y: 420, o: go("rule:nine") }); set(names[1], { x: 740, y: 760, o: u2 }); set(names[2], { x: 170, y: 760, o: u3 });
  set(C, { o: show("cancel-0.1", "ten-0.3") }); const j = go("cancel:cancel", 0.8), w = go("cancel:agree", 1); ud.forEach((e, i) => { const s = i % 2 ? 1 : -1, x = 176 + i * 110, p = go("cancel+" + (0.1 * i).toFixed(1), 0.3); set(e, { d: arrow(x, 290 - s * 85, x, 290 + s * 85, 14), o: p * (1 - 0.7 * j) }); }); rt.forEach((e, i) => { const x = 130 + i * 110 * w, y = 810 + (i - 3.5) * 24 * (1 - w); set(e, { d: arrow(x, y, x + 104, y, 14), o: go("cancel:along", 0.4) }); }); set(cl[1], { o: go("cancel:along") }); set(cl[2], { o: j }); set(cl[3], { o: w });
  set(T, { o: show("ten-0.1", "nest-0.3") + go("quiz", 0.4) }); const s = 50 * go("ten:speed", 3); sp.setAttribute("d", Z.path((x) => 10 * (1 - 0.9 ** x), 0, s)); set(cap, { d: `M150 ${Z.Y(10)}H1010`, o: go("ten:ten") });
  set(M, { o: show("nest:look-0.1", "fast-0.3") }); const n1 = go("nest:move", 0.8), n2 = go("nest:measure", 0.7), n3 = go("nest:correct", 0.7), tip = [ahead[0] - 60, ahead[1] - 250], real = [p0[0] + (tip[0] - p0[0]) * n3, p0[1] + (tip[1] - p0[1]) * n3];
  set(nv, { d: arrow(...p0, p0[0] + vv[0] * n1 * 0.96, p0[1] + vv[1] * n1 * 0.96, 18), o: n1 > 0 ? 1 - 0.5 * n3 : 0 }); set(nd[1], { o: n1 }); set(ng, { d: arrow(ahead[0] - 5, ahead[1] - 22, ahead[0] - 60 * n2, ahead[1] - 250 * n2, 18), o: n2 > 0 ? 1 : 0 }); set(nr, { d: arrow(...p0, ...real, 20), o: n3 > 0 ? 1 : 0 }); set(nt[0], { x: 330, y: 590, o: n1 }); set(nt[1], { x: 640, y: ahead[1] + 90, o: n2 }); set(nt[2], { x: 380, y: 272, o: n3 });
  set(G, { o: show("fast-0.1", "quiz-0.3") }); const x1 = 345.4 * go("fast:plain", 2.2), x2 = 34.42 * go("fast:shrinks", 1.2); g1.setAttribute("d", `M190 150L${LX(x1)} ${LY(x1, 99 / 101)}`); g2.setAttribute("d", `M190 150L${LX(x2)} ${LY(x2, 9 / 11)}`); set(e1, { o: go("fast:three") }); set(e2, { o: go("fast:shrinks+1") });
});''')
# ---------------------------------------------------------------- 10.7
m1, m2 = red("<i>m</i>"), blue("<i>s</i>")
page("10.7-adaptive-methods", "Adaptive methods", "prob-0.3",
 d(330,"say","one learning rate, two needs","prob","idea-0.3") + d(330,"say","step = gradient ÷ its usual size","idea:divide","ada-0.3")
 + d(330,"say","AdaGrad","ada","rms-0.3") + d(440,"mid","÷ √(sum of all squares)","ada:divides","rms-0.3") + d(530,"mid q","the steps keep shrinking","ada:steps","rms-0.3")
 + d(330,"say","RMSProp","rms","adam-0.3") + d(440,"mid","÷ √(running average of squares)","rms:running","adam-0.3") + d(610,"mid q","the steps stay alive","rms:steps","adam-0.3")
 + d(330,"say","Adam","adam","fix-0.3") + d(440,"mid",f"{m1}: average gradient","adam:momentum-1","fix-0.3") + d(520,"mid",f"{m2}: average square","adam:squares","fix-0.3") + d(630,"eq",f"step = rate × {frac(m1, '√'+m2)}","adam:divides","fix-0.3","font-size:72px")
 + d(330,"say","early averages are too small","fix:early","w-0.3") + d(560,"say",red("corrected"),"fix:corrects","w-0.3")
 + d(330,"say","AdamW","w","quiz-0.4") + d(440,"mid","also shrink every weight a little","w:shrinks","quiz-0.4"),
 [(380,"mid","Adam, first step"), (460,"mid","gradient 500, rate 0.001")], [(620,"say","0.001 × "+frac("500","500")+" = 0.001","answer:five")],
 "Give each weight a step of its own size", "10.8 Newton, Gauss-Newton, BFGS and conjugate gradient", OPT + r'''
const A = add("g", {}), ys = [330, 760], goalX = 940, tr = ys.map((y, i) => { add("line", { x1: 110, x2: 1015, y1: y, y2: y, stroke: INK, "stroke-width": 5, "stroke-linecap": "round" }, A); add("path", { d: `M${goalX} ${y + 34}V${y - 60}l58 24l-58 24`, fill: GOLD, stroke: INK, "stroke-width": 4 }, A); word(110, y - 125, i ? "weight 2, gradient ≈ 0.1" : "weight 1, gradient ≈ 10", "sm q", A, "start"); return [shape(i ? BLUE : RED, A), disc(i ? BLUE : RED, 26, A)]; });
const B = add("g", {}), Z = plain({ x: [0, 60], y: [0, 1.15], box: [150, 110, 860, 800], parent: B }); add("path", { d: "M150 110V910H1010", fill: "none", stroke: INK, "stroke-width": 4 }, B); word(580, 990, "steps taken", "sm q", B); word(180, 88, "step size", "sm q", B, "start"); const ca = pen(BLUE, 9, B), cr = pen(RED, 9, B), la = word(720, 640, "AdaGrad", "blue", B), lr = word(720, 250, "RMSProp", "red", B);
const rnd = dice(21), gs = Array.from({ length: 90 }, () => 1 + 0.9 * rnd.n()), ada = [], rms = []; let sA = 0, sR = 1.8; gs.forEach((g) => { sA += g * g; sR = 0.95 * sR + 0.05 * g * g; ada.push(1 / Math.sqrt(sA)); rms.push(1 / Math.sqrt(sR)); });
const C = add("g", {}), U = plain({ x: [0, 90], y: [-1.6, 3.6], box: [120, 110, 890, 820], parent: C }); add("line", { x1: 120, x2: 1010, y1: U.Y(0), y2: U.Y(0), stroke: INK, "stroke-width": 4 }, C); const gd = gs.map((g, i) => put(disc("#b9ad93", 9, C), [U.X(i), U.Y(g)])), pm = pen(RED, 10, C), ps = pen(BLUE, 10, C), am = [], as = []; let m = 1, s = 1.8; gs.forEach((g) => { m = 0.9 * m + 0.1 * g; s = 0.95 * s + 0.05 * g * g; am.push(m); as.push(Math.sqrt(s)); }); const lg = [word(130, 1010, "dots: gradients", "sm q", C, "start"), word(500, 1010, "average", "sm red", C, "start"), word(720, 1010, "usual size", "sm blue", C, "start")];
const F = add("g", {}), H = plain({ x: [0, 40], y: [0, 1.25], box: [150, 110, 860, 800], parent: F }); add("path", { d: "M150 110V910H1010", fill: "none", stroke: INK, "stroke-width": 4 }, F); word(580, 990, "steps taken", "sm q", F); add("path", { d: `M150 ${H.Y(1)}H1010`, stroke: GOLD, "stroke-width": 6, "stroke-dasharray": "3 14", "stroke-linecap": "round" }, F); const f1 = pen(INK, 9, F), f2 = pen(RED, 10, F); word(1000, H.Y(1) - 32, "true average", "sm shade", F, "end"); const fl = word(560, H.Y(0.62), "running average", "", F, "start");
const W = add("g", {}), bars = [310, -230, 120, 380, -300, 210, -90, 260].map((h, i) => [h, add("rect", { x: 135 + i * 110, width: 74, rx: 8, fill: h > 0 ? RED : BLUE }, W)]); add("line", { x1: 105, x2: 1015, y1: 560, y2: 560, stroke: INK, "stroke-width": 5 }, W); word(560, 1010, "eight weights", "sm q", W);
const Q = add("g", {}); add("rect", { x: 190, y: 160, width: 200, height: 720, rx: 14, fill: BLUE }, Q); word(290, 940, "gradient 500", "sm q", Q); const qb = add("rect", { x: 660, width: 200, rx: 10, fill: RED }, Q), ql = word(760, 940, "the step", "sm q", Q), qv = word(760, 0, "0.001", "red", Q);
const line2 = (P, arr, n) => { n = Math.max(1, Math.min(arr.length, Math.floor(n))); return "M" + arr.slice(0, n).map((v, i) => `${P.X(i).toFixed(1)} ${P.Y(v).toFixed(1)}`).join("L"); };
lesson((t) => {
  const o = show(0.1, "ada-0.3") + show("same-0.1", "fix-0.3"); set(A, { o }); const same = t > at("same-0.2"), id = t > at("idea-0.1") && !same, P1 = !same && !id;
  const k1 = same ? go("same:move-0.4", 3) : id ? 0.62 * go("idea:divide", 2) : t > at("prob:second#2-0.5") ? 0 : go("prob:moves", 1.6), k2 = same ? go("same:move-0.4", 3) : id ? 0.62 * go("idea:divide", 2) : t > at("prob:second#2-0.5") ? go("prob:moves#2-0.2", 1.4) : 0.01 * go("prob:moves", 1.6), fly = P1 ? go("prob:flies-0.2", 0.7) : 0;
  [k1, k2].forEach((k, i) => { const x = 140 + (goalX - 140) * k + (i ? 0 : 1300 * fly), y = ys[i] - 26 - (i ? 0 : 420 * fly); put(tr[i][1], [x, y]); const len = (i ? 26 : 330) + ((160 - (i ? 26 : 330)) * (same ? 1 : go("idea:divide", 0.8))); set(tr[i][0], { d: arrow(x + 34, y, Math.min(x + 34 + len, Math.max(1050, x + 60)), y, 14), o: (go(i ? "two:other" : "two:ten", 0.4)) * (fly > 0 ? 1 - go("prob:flies-0.2", 0.2) : 1) * (1 - (same ? go("same:speed", 0.4) : 0)) }); });
  set(B, { o: show("ada-0.1", "adam-0.3") }); ca.setAttribute("d", line2(Z, ada, 2 + 58 * go("ada:divides", 3.6))); set(ca, { o: go("ada:divides", 0.1) }); cr.setAttribute("d", line2(Z, rms, 2 + 58 * go("rms:running", 3))); set(cr, { o: go("rms:running", 0.1) }); set(la, { o: go("ada:shrinking-0.6") }); set(lr, { o: go("rms:average+0.8") });
  set(C, { o: show("adam-0.1", "same-0.3") }); gd.forEach((e, i) => set(e, { o: go("adam+" + (0.012 * i).toFixed(3), 0.2) })); pm.setAttribute("d", line2(U, am, 1 + 89 * go("adam:gradients", 2))); set(pm, { o: go("adam:gradients", 0.1) }); ps.setAttribute("d", line2(U, as, 1 + 89 * go("adam:squares", 2))); set(ps, { o: go("adam:squares", 0.1) }); set(lg[1], { o: go("adam:gradients") }); set(lg[2], { o: go("adam:squares") });
  set(F, { o: show("fix-0.1", "w-0.3") }); f1.setAttribute("d", H.path((x) => 1 - 0.9 ** x, 0, 40 * go("fix:averages", 2.4))); const c = go("fix:corrects", 1.2); f2.setAttribute("d", H.path((x) => 1 - (1 - c) * 0.9 ** x, 0, 40)); set(f2, { o: c }); set(fl, { o: go("fix:small-0.4") * 1 });
  set(W, { o: show("w-0.1", "quiz-0.4") }); let z = 1; for (let i = 0; i < 5; i++) z *= 1 - 0.07 * go(`w:shrinks+${(0.75 * i).toFixed(2)}`, 0.5); bars.forEach(([h, e]) => set(e, { y: h > 0 ? 560 - h * z : 560, height: Math.abs(h) * z }));
  set(Q, { o: go("quiz", 0.4) }); const q = go("answer:thousandth", 0.6); set(qb, { y: 872, height: 8, o: q }); set(qv, { y: 840, o: q });
});''')
# ---------------------------------------------------------------- 10.8
page("10.8-newton-and-friends", "Newton and friends", "fit-0.3",
 d(330,"say",blue("a parabola with the same slope and bend"),"fit:parabola","rep-0.3") + d(660,"say",f"0 → {red('1')}","jump:one","rep:zero-0.3") + d(330,"say","again, and again","rep","rule-0.3") + d(660,"say",f"0 → 1 → {red('0.736')}","rep:zero","rule-0.3") + d(760,"say",f"→ {red('0.694')}","rep:zero#2","rule-0.3")
 + d(330,"eq",f"step = {frac('slope','curvature')}","rule:slope","cost-0.3","font-size:80px") + d(540,"eq","<i>H</i><sup>−1</sup>∇<i>f</i>","rule:inverse","cost-0.3") + d(700,"mid",blue("plain descent"),"valley:gradient","cost-0.3") + d(780,"mid",red("Newton: one step"),"valley:newton","cost-0.3")
 + d(330,"say","1,000,000 weights","cost:million","gn-0.3") + d(440,"say",red("1,000,000,000,000 numbers in <i>H</i>"),"cost:entries-0.8","gn-0.3")
 + d(330,"say","Gauss-Newton","gn:gauss-newton","bfgs-0.3") + d(460,"eq","<i>H</i> ≈ <i>J</i><sup>T</sup><i>J</i>","gn:builds","bfgs-0.3") + d(330,"say","BFGS","bfgs","cg-0.3") + d(460,"mid","curvature ≈ change of slope ÷ change of <i>x</i>","bfgs:gradient","cg-0.3") + d(330,"say","conjugate gradient","cg","quiz-0.4") + d(560,"say","2 knobs, 2 steps","cg:two","quiz-0.4"),
 [(380,"mid",f"at {X} = 5"), (460,"mid","slope 8, curvature 4")], [(630,"eq",f"5 − {frac('8','4')} = 3","answer")],
 "The slope gives the direction, the curvature the distance", "10.9 Constraints and Lagrange multipliers", OPT + r'''
const f = (x) => Math.exp(x) - 2 * x, d1 = (x) => Math.exp(x) - 2, A = add("g", {}), P = plain({ x: [-0.65, 1.75], y: [0.25, 1.95], parent: A }); add("line", { x1: 95, x2: 1025, y1: 1005, y2: 1005, stroke: INK, "stroke-width": 4 }, A); word(P.X(0), 1062, "0", "sm q", A); word(P.X(1), 1062, "1", "sm q", A);
const curve = pen(INK, 9, A), par = pen(BLUE, 7, A), drop = pen(GOLD, 6, A, { "stroke-dasharray": "3 14" }), low = disc(BLUE, 15, A), ball = disc(RED, 23, A), sl = shape(GOLD, A); curve.setAttribute("d", P.path(f, -0.65, 1.68)); const N = run((x) => x - d1(x) / Math.exp(x), 0, 3);
const B = add("g", {}), Z = plain({ x: [-10, 10], y: [-10, 10], parent: B }), E = rings(Z, 5, 10, B), pg = pen(BLUE, 7, B), nw = shape(RED, B), s0 = disc(INK, 20, B), hb = disc(BLUE, 16, B), zg = run(([x, y]) => [x * (1 - 2 / 11), y * (1 - 20 / 11)], [-9, 2.6], 40); put(s0, [Z.X(-9), Z.Y(2.6)]);
// Conjugate gradient on the same kind of valley, less narrow.
const K = 5, st = [-8.5, 3], cg = (() => { let x = st, r = [-x[0], -K * x[1]], p = r, out = [x]; for (let i = 0; i < 2; i++) { const Ap = [p[0], K * p[1]], rr = r[0] ** 2 + r[1] ** 2, a = rr / (p[0] * Ap[0] + p[1] * Ap[1]); x = [x[0] + a * p[0], x[1] + a * p[1]]; const q = [r[0] - a * Ap[0], r[1] - a * Ap[1]], b = (q[0] ** 2 + q[1] ** 2) / rr; p = [q[0] + b * p[0], q[1] + b * p[1]]; r = q; out.push(x); } return out; })(), cp = pen(RED, 10, B), cd = cg.map(() => disc(RED, 17, B));
const H = add("g", {}), cells = []; for (let j = 0; j < 24; j++) for (let i = 0; i < 24; i++) cells.push([Math.max(i, j), add("rect", { x: 120 + i * 36.5, y: 100 + j * 36.5, width: 31, height: 31, rx: 4, fill: i === j ? RED : INK }, H)]);
const J = add("g", {}), tile = (x, y, r, c, col, s = 62) => { for (let j = 0; j < r; j++) for (let i = 0; i < c; i++) add("rect", { x: x + i * s, y: y + j * s, width: s - 7, height: s - 7, rx: 7, fill: col }, J); }; tile(110, 440, 3, 7, BLUE); tile(580, 320, 7, 3, BLUE); tile(830, 440, 3, 3, RED); word(324, 400, "Jᵀ", "q", J); word(670, 285, "J", "q", J).setAttribute("font-style", "italic"); word(918, 400, "≈ H", "q", J); word(795, 550, "=", "", J);
const G = add("g", {}), Y = plain({ x: [-0.65, 1.75], y: [0.25, 1.95], parent: G }), gc = pen(INK, 9, G), gt = [pen(GOLD, 10, G), pen(GOLD, 10, G)], gd = [disc(RED, 20, G), disc(RED, 20, G)]; gc.setAttribute("d", Y.path(f, -0.65, 1.68));
const Q = add("g", {}), V = plane({ x: [0, 6], y: [0, 18], step: [1, 0], parent: Q }), qc = pen(INK, 9, Q), qp = pen(GOLD, 9, Q), qb = disc(RED, 23, Q); qc.setAttribute("d", V.path((x) => 2 * (x - 3) ** 2, 0, 6)); [1, 2, 3, 4, 5].forEach((v) => word(V.X(v), 1058, v, "sm q", Q));
lesson((t) => {
  set(A, { o: 1 - go("rule-0.3", 0.3) }); const i = t > at("rep:again#2-0.1") ? 2 : t > at("rep-0.1") ? 1 : 0, x0 = N[i], k = go(["jump:jump", "rep:zero-0.3", "rep:zero#2-0.3"][i], 0.8), q = (x) => f(x0) + d1(x0) * (x - x0) + (Math.exp(x0) * (x - x0) ** 2) / 2, pk = go(["fit:fit", "rep-0.1", "rep:again#2-0.1"][i], 0.6), x = x0 + (N[i + 1] - x0) * k, m = q(N[i + 1]);
  par.setAttribute("d", P.path(q, x0 - 1.6 * pk, x0 + 1.6 * pk + 1e-3)); set(par, { o: pk > 0 ? 1 : 0 }); put(low, [P.X(N[i + 1]), P.Y(m)], k > 0 || pk >= 1 ? 1 : 0); set(drop, { d: `M${P.X(N[i + 1])} ${P.Y(m)}V${P.Y(f(N[i + 1]))}`, o: k }); put(ball, [P.X(x), P.Y(f(x))]); set(sl, { d: arrow(P.X(0), P.Y(1) , P.X(0) + 190, P.Y(1) + (190 * 930 / 1.7) / (930 / 2.4), 13), o: show("curve:slope", "fit:fit") });
  const vo = show("rule-0.1", "cost-0.3") + show("cg-0.1", "quiz-0.4"), c = t > at("cg-0.2"); set(B, { o: vo }); E.fit(c ? K : 10); const zk = 40 * line("valley:zigzags-0.6", 9), tr = trace(Z, zg, zk); set(pg, { d: tr.d, o: c ? 0 : go("valley:gradient", 0.2) }); put(hb, tr.head, c ? 0 : go("valley:gradient", 0.2));
  const n = go("valley:straight", 0.7); set(nw, { d: arrow(Z.X(-9), Z.Y(2.6), Z.X(-9 + 9 * n), Z.Y(2.6 - 2.6 * n), 18), o: c || !n ? 0 : 1 }); put(s0, c ? [Z.X(st[0]), Z.Y(st[1])] : [Z.X(-9), Z.Y(2.6)]);
  const ck = go("cg:directions", 0.9) + go("cg:quadratic", 0.9), ct = trace(Z, cg, ck); set(cp, { d: ct.d, o: c && ck ? 1 : 0 }); cd.forEach((e, j) => put(e, [Z.X(cg[j][0]), Z.Y(cg[j][1])], c && ck >= j - 0.01 ? 1 : 0));
  const ho = show("cost-0.1", "gn-0.3"); set(H, { o: ho }); if (ho) { const r = 3 + 21 * go("cost:hessian-0.8", 2.4); cells.forEach(([a, e]) => set(e, { o: a < r ? 1 : 0 })); }
  set(J, { o: show("gn-0.1", "bfgs-0.3") });
  set(G, { o: show("bfgs-0.1", "cg-0.3") }); [-0.25, 1.25].forEach((a, j) => { const s = j ? go("bfgs:step#2-0.3", 0.5) : go("bfgs:gradient", 0.5), w = 0.32 * s; set(gt[j], { d: `M${Y.X(a - w)} ${Y.Y(f(a) - d1(a) * w)}L${Y.X(a + w)} ${Y.Y(f(a) + d1(a) * w)}`, o: s > 0 ? 1 : 0 }); put(gd[j], [Y.X(a), Y.Y(f(a))], s); });
  set(Q, { o: go("quiz", 0.4) }); const qk = go("answer:five", 0.9), qx = 5 - 2 * qk; put(qb, [V.X(qx), V.Y(2 * (qx - 3) ** 2)]); set(qp, { d: `M${V.X(4.6)} ${V.Y(4.8)}L${V.X(5.4)} ${V.Y(11.2)}`, o: 1 - go("answer:five", 0.3) });
});''')
# ---------------------------------------------------------------- 10.9
LAM = "<i>λ</i>"
page("10.9-lagrange-multipliers", "Lagrange multipliers", "line-0.3",
 d(330,"eq",f"{X} + {Y} = 10","line:x","grad-0.3") + d(470,"say",shade("area = <i>x</i><i>y</i>"),"line:equal","grad-0.3") + d(610,"say","crossing curves: you can still do better","walk:cross","touch-0.3") + d(610,"say","just touching: best","touch:touch","grad-0.3") + d(720,"eq",red("(5, 5)"),"touch:five","grad-0.3")
 + d(330,"say",f"{shade('gradient of the area')}","grad:gradient","solve-0.3") + d(440,"say",blue("gradient of the constraint"),"grad:gradient#2","solve-0.3") + d(660,"eq",f"{shade('∇<i>f</i>')} = {LAM} {blue('∇<i>g</i>')}","eq:multiple","solve-0.3")
 + d(330,"eq",f"{mat([shade('<i>y</i>')],[shade('<i>x</i>')])} = {LAM} {mat([blue('1')],[blue('1')])}","solve:gradient","price-0.3","font-size:84px") + d(600,"eq",f"{X} = {Y} = {LAM} = 5","solve:equal","price-0.3","font-size:84px")
 + d(330,"say",f"{LAM} = 5 is a price","price","quiz-0.4") + d(450,"mid","budget 10: area 25","price:better","quiz-0.4") + d(530,"mid","budget 11: area 30.25","price:extra","quiz-0.4")
 + d(680,"mid q","used for probabilities, and for weights kept small","ml:probabilities","quiz-0.4"),
 [(400,"eq",f"{X} + {Y} = 4")], [(620,"eq","(2, 2)","answer")],
 "At the best point, the two gradients line up", "10.10 Duality and the KKT conditions", OPT + r'''
const A = add("g", {}), P = plane({ x: [0, 11], y: [0, 11], parent: A }), F = add("g", {}, A), con = pen(BLUE, 10, A), warm = pen(GOLD, 9, A), dot = disc(RED, 23, A), ga = shape(GOLD, A), gc = shape(BLUE, A), more = shape("#805600", A); [5, 10].forEach((v) => { word(P.X(v), 1058, v, "sm q", A); word(66, P.Y(v) + 14, v, "sm q", A); });
const hyp = (c) => P.path((x) => c / x, 0.05, 11), lev = [4, 9, 16, 36, 49, 64].map((c) => set(pen("#a99877", 4, F), { d: hyp(c) }));
const fr = add("rect", { fill: GOLD, "fill-opacity": 0.22, stroke: "none" }, A);
const Q = add("g", {}), Z = plane({ x: [-1, 5], y: [-1, 5], parent: Q }), ql = pen(BLUE, 10, Q), qc = add("circle", { cx: Z.X(0), cy: Z.Y(0), fill: "none", stroke: GOLD, "stroke-width": 8 }, Q), qd = disc(RED, 23, Q); put(disc(INK, 14, Q), [Z.X(0), Z.Y(0)]); ql.setAttribute("d", `M${Z.X(-1)} ${Z.Y(5)}L${Z.X(5)} ${Z.Y(-1)}`); [2, 4].forEach((v) => { word(Z.X(v), Z.Y(0) + 56, v, "sm q", Q); word(Z.X(0) - 34, Z.Y(v) + 15, v, "sm q", Q); });
lesson((t) => {
  pulse(dot, "eq:multiple", "eq:lambda", "solve:y", "solve:lambda", "solve:equal", "price:worth", "ml:learning");
  set(A, { o: 1 - go("quiz-0.4", 0.4) }); const B = 10 + go("price:extra", 1), l = go("line-0.2", 0.8); set(con, { d: `M${P.X(0)} ${P.Y(B)}L${P.X(B * l)} ${P.Y(B - B * l)}`, o: l > 0 ? 1 : 0 }); lev.forEach((e, i) => set(e, { o: go("line:equal+" + (0.12 * i).toFixed(2), 0.4) }));
  const x = t < at("line") ? 5 + 3.4 * Math.sin(0.55 * (t - 0.5) - 0.8) : track(5 + 3.4 * Math.sin(0.55 * (at("line") - 0.5) - 0.8), ["line", 1.2, 1.4], ["walk:walk", 3.4, 4], ["touch", 1.2, 5]) + (B - 10) / 2, y = B - x; put(dot, [P.X(x), P.Y(y)]);
  set(fr, { x: P.X(0), y: P.Y(y), width: P.X(x) - P.X(0), height: P.Y(0) - P.Y(y), o: Math.max(1 - go("walk", 0.5), go("price:better", 0.4)) }); warm.setAttribute("d", hyp(x * y)); set(warm, { o: go("walk", 0.4) });
  const a = go("grad:gradient", 0.7), b = go("grad:gradient#2", 0.7), px = P.X(x), py = P.Y(y), v = 1 - go("price", 0.3); set(ga, { d: arrow(px, py, px + 235 * a, py - 235 * a, 26), o: a ? v : 0 }); set(gc, { d: arrow(px, py, px + 105 * b, py - 105 * b, 15), o: b ? v : 0 });
  const m = show("line:grows", "walk", 0.4); set(more, { d: arrow(P.X(6.3), P.Y(6.3), P.X(6.3) + 200 * go("line:grows", 0.6), P.Y(6.3) - 200 * go("line:grows", 0.6), 16), o: m });
  set(Q, { o: go("quiz", 0.4) }); const r = 0.5 + (Math.SQRT2 * 2 - 0.5) * go("answer", 1.2); set(qc, { r: r * 155, o: go("answer", 0.2) }); put(qd, [Z.X(2), Z.Y(2)], go("answer:circle", 0.3));
});''')
# ---------------------------------------------------------------- 10.10
page("10.10-duality-and-kkt", "Duality and the KKT conditions", "best-0.3",
 d(330,"eq",f"smallest {X}{sq}","best","tilt-0.3","font-size:80px") + d(440,"eq",f"with {X} ≥ 1","best","tilt-0.3","font-size:80px") + d(600,"eq",f"{X}{sq} + {shade(LAM)}(1 − {X})","price:lambda","tilt-0.3","font-size:80px") + d(730,"mid q",f"{LAM} is the price","price:pay","tilt-0.3")
 + d(330,"say","price "+"<span id='pl' class='shade'>1</span>","tilt","kkt-0.3") + d(440,"say","bound "+"<span id='pb' class='blue'>0.75</span>","tilt:lowest","kkt-0.3") + d(580,"say","never above the true answer, 1","tilt:never","max-0.3") + d(580,"say","at price 2 they meet: strong duality","max:meets","kkt-0.3")
 + d(280,"mid","inside the rules","kkt:inside","ml-0.3") + d(370,"mid",f"{LAM} ≥ 0","kkt:price","ml-0.3") + d(460,"mid","slope = push of the wall","kkt:slope","ml-0.3") + d(550,"mid",f"wall not touched: {LAM} = 0","slack:zero","ml-0.3") + d(700,"mid q","the KKT conditions","slack:push","ml-0.3")
 + d(330,"say","support vectors: the points with a price","ml:touch","quiz-0.4"),
 [(385,"say",f"smallest {X}{sq}"), (480,"say",f"with {X} ≥ −1")], [(660,"eq",f"{LAM} = 0","answer")],
 "The right price gives the same answer as the wall", "10.11 Subgradients, proximal methods and the lasso", OPT + r'''
const A = add("g", {}), P = plain({ x: [-1.6, 2.6], y: [-1.2, 5.2], box: [95, 60, 930, 900], parent: A }), wall = add("rect", { y: 60, height: 900, fill: INK, "fill-opacity": 0.13 }, A), edge = pen(INK, 9, A), ax = pen(INK, 4, A), curve = pen(INK, 9, A), til = pen(GOLD, 9, A), ball = disc(RED, 24, A), low = disc(BLUE, 19, A), dash = pen(BLUE, 5, A, { "stroke-dasharray": "3 14" }), f1 = shape(GOLD, A), f2 = shape(INK, A); ax.setAttribute("d", `M95 ${P.Y(0)}H1025`); curve.setAttribute("d", P.path((x) => x * x, -1.6, 2.28)); const n0 = word(P.X(0), P.Y(0) + 62, "0", "sm q", A), n1 = word(0, P.Y(0) + 62, "1", "sm q", A);
const D = add("g", {}), Z = plain({ x: [0, 4.2], y: [0, 1.25], box: [165, 690, 840, 290], parent: D }), dx = pen(INK, 4, D), dc = pen(BLUE, 9, D), dd = disc(BLUE, 18, D), dt = pen(INK, 5, D, { "stroke-dasharray": "3 13" }); dx.setAttribute("d", "M165 670V980H1010"); dt.setAttribute("d", `M165 ${Z.Y(1)}H1010`); word(1005, 1052, "price", "sm q", D, "end"); word(185, 660, "bound", "sm blue", D, "start"); word(1005, Z.Y(1) - 22, "true answer: 1", "sm q", D, "end"); word(Z.X(2), 1052, "2", "sm q", D);
const M = add("g", {}), U = dice(9), cl = []; for (let s of [1, -1]) for (let i = 0; i < 11; i++) { const u = -330 + 66 * i, w = s * (175 + 40 + 190 * U.u()); cl.push([u, w, s]); } const sv = [[-190, 120, 1], [150, 120, 1], [-20, -120, -1]], rot = (u, w) => [560 + u * 0.82 + w * 0.57, 540 - u * 0.57 * -1 - w * 0.82], pl = (w) => `M${rot(-520, w)}L${rot(520, w)}`; const ln = [set(pen(INK, 10, M), { d: pl(0) }), set(pen(INK, 4, M, { "stroke-dasharray": "3 14" }), { d: pl(120) }), set(pen(INK, 4, M, { "stroke-dasharray": "3 14" }), { d: pl(-120) })]; const pts = cl.map(([u, w, s]) => put(disc(s > 0 ? RED : BLUE, 20, M), rot(u, w))), svs = sv.map(([u, w, s]) => { put(disc(s > 0 ? RED : BLUE, 20, M), rot(u, w)); return put(add("circle", { r: 36, fill: "none", stroke: GOLD, "stroke-width": 9 }, M), rot(u, w)); });
lesson((t) => {
  pulse(low, "max:exactly", "when:convex", "when:gap"); pulse(dd, "max:exactly", "when:convex", "when:gap"); pulse(ball, "best:value", "slack:touch", "slack:zero");
  const ml = show("ml-0.1", "quiz-0.4"), q = t > at("quiz-0.35"); set(A, { o: q ? go("quiz-0.1", 0.4) : 1 - go("ml-0.4", 0.3) }); set(M, { o: ml }); svs.forEach((e) => set(e, { o: go("ml:touch") }));
  const dual = show("dual-0.2", "kkt-0.3"), W = q ? -1 : 1, gone = q ? 0 : show("price:away", "max:meets", 0.5) * 1, w = q ? P.X(-1) : P.X(1); set(A, { transform: `translate(${168 * 0 + 0} 0) translate(560 60) scale(${1 - 0.38 * dual}) translate(-560 -60)` });
  set(wall, { x: 95, width: w - 95, o: go(q ? 0 : "wall:wall", 0.5) * (1 - 0.8 * gone) }); set(edge, { d: `M${w} 60V960`, o: go(q ? 0 : "wall:wall", 0.5) * (1 - 0.8 * gone) }); set(n1, { x: w + (q ? -34 : 34), text: q ? "−1" : "1", o: go(q ? 0 : "wall:one") });
  const k = t > at("kkt-0.2"), lam = q ? 0 : k ? 2 : t > at("max-0.1") ? track(3.4, ["max", 1.2, 2]) : t > at("dual:plot") ? 4 * line("dual:plot", at("max-0.2") - at("dual:plot")) : track(0, ["price:charge", 0.8, 1], ["tilt", 1, 0.6], ["tilt:lowest-0.5", 1.6, 3.2], ["dual-0.3", 0.8, 0]), x = lam / 2, g = lam - (lam * lam) / 4;
  const to = k || q ? 0 : show("price:charge", "kkt-0.3"); til.setAttribute("d", P.path((x) => x * x + lam * (1 - x), -1.6, 2.6)); set(til, { o: to }); const lo = k || q ? 0 : show("tilt:lowest", "kkt-0.3"); put(low, [P.X(x), P.Y(g)], lo); set(dash, { d: `M95 ${P.Y(g)}H1025`, o: lo * 0.8 }); set(curve, { o: 1 - 0.65 * to });
  const bx = q ? 1.9 * (1 - go("quiz:minus", 1.2)) : t < at("wall:wall") ? 1.9 * (1 - go("wall:small", 1.2)) + 0 : track(0, ["wall:wall", 0.4, 1.12], ["best:stand", 0.5, 1]); put(ball, [P.X(bx), P.Y(bx * bx)], 1 - 0.75 * to);
  const a = go("kkt:slope", 0.6), b = go("kkt:push", 0.6), sl = go("slack", 0.5); set(f1, { d: arrow(P.X(1) + 30, P.Y(1), P.X(1) + 30 + 1, P.Y(1), 1), o: 0 }); set(f2, { d: arrow(P.X(1) + 28, P.Y(1), P.X(1) + 28 + 210 * b, P.Y(1), 20), o: k && !q && b ? 1 : 0 }); set(f1, { d: arrow(P.X(1) - 28, P.Y(1), P.X(1) - 28 - 210 * a, P.Y(1), 20), o: k && !q && a ? 1 : 0 });
  set(D, { o: dual }); dc.setAttribute("d", Z.path((l) => l - (l * l) / 4, 0, t > at("max-0.1") ? 4 : lam)); put(dd, [Z.X(lam), Z.Y(g)]); $("pl").textContent = lam.toFixed(1); $("pb").textContent = (g + 1e-9).toFixed(2).replace("-", "−");
});''')
# ---------------------------------------------------------------- 10.11
page("10.11-subgradients-proximal-lasso", "Subgradients and the lasso", "sub-0.3",
 d(330,"say",shade("subgradients: from −1 to 1"),"sub:subgradient","lasso-0.3") + d(600,"say","0 is one, so the corner is a minimum","flat","lasso-0.3")
 + d(300,"mid",f"{blue('fit')} + {shade('penalty')}","lasso:adds","soft-0.3") + d(370,"eq",f"{blue('½(<i>x</i> − <span id=want>3</span>)'+sq)} + {shade('|<i>x</i>|')}","lasso:penalty","soft-0.3","font-size:72px") + d(520,"say",f"data wants 3: get {red('2')}","three:moves","soft-0.3") + d(620,"say",f"data wants 0.6: get {red('0')}","zero:exactly","soft-0.3")
 + d(330,"say","the soft threshold","soft:move","prox-0.3") + d(450,"mid q","one unit towards zero, and stop there","soft:one","prox-0.3")
 + d(330,"say",blue("1. a gradient step"),"prox:gradient","ml-0.3") + d(440,"say",red("2. shrink"),"prox:shrink","ml-0.3") + d(330,"say","zero weights are switched off","ml:switched","quiz-0.4"),
 [(400,"mid","penalty 1"), (480,"mid","the data wants −2.5")], [(630,"eq","−1.5","answer:minus")],
 "A corner at zero makes exact zeros", "10.12 Linear, quadratic and semidefinite programs", OPT + r'''
const A = add("g", {}), P = plain({ x: [-2.4, 2.4], y: [-1.7, 2.7], parent: A }), axs = pen(INK, 4, A), v = pen(INK, 10, A), fan = Array.from({ length: 13 }, () => pen(GOLD, 5, A)), sub = pen(GOLD, 9, A), cd = disc(RED, 23, A); axs.setAttribute("d", `M95 ${P.Y(0)}H1025M${P.X(0)} 75V1005`); 
const oneR = word(P.X(1.62), P.Y(0.62), "slope 1", "shade", A), oneL = word(P.X(-1.62), P.Y(0.62), "slope −1", "shade", A);
const B = add("g", {}), Z = plain({ x: [-1.6, 4.6], y: [-0.4, 7.6], parent: B }), bx = pen(INK, 4, B), fit = pen(BLUE, 6, B), pen1 = pen(GOLD, 6, B), sum = pen(RED, 10, B), want = pen(BLUE, 5, B, { "stroke-dasharray": "3 13" }), md = disc(RED, 23, B); bx.setAttribute("d", `M95 ${Z.Y(0)}H1025`); [0, 1, 2, 3, 4].forEach((k) => word(Z.X(k), Z.Y(0) + 54, k, "sm q", B));
const S = add("g", {}), ws = [3, -1.6, 0.6, 2.2, -0.4, 1.4, -2.6, 0.8], W = add("g", {}); [-1, 1].forEach((s) => add("path", { d: `M105 ${540 - s * 125}H1015`, stroke: GOLD, "stroke-width": 5, "stroke-dasharray": "3 14", "stroke-linecap": "round" }, S)); const soft = (w) => Math.sign(w) * Math.max(0, Math.abs(w) - 1), ghost = ws.map((w, i) => add("rect", { x: 130 + i * 112, y: w > 0 ? 540 - 125 * w : 540, width: 70, height: Math.abs(w) * 125, rx: 8, fill: BLUE, "fill-opacity": 0.22 }, S)), bars = ws.map((w, i) => add("rect", { x: 130 + i * 112, width: 70, rx: 8, fill: BLUE }, S)); add("line", { x1: 100, x2: 1020, y1: 540, y2: 540, stroke: INK, "stroke-width": 5 }, S); const nt = word(560, 1010, "eight weights", "sm q", S);
const Q = add("g", {}), qx = numline({ x0: -3, x1: 3, parent: Q }), qa = shape(GOLD, Q), qw = disc(BLUE, 26, Q), qr = disc(RED, 26, Q); put(qw, [qx(-2.5), 540]);
lesson((t) => {
  pulse(cd, "flat:corner", "flat:smoothly");
  set(A, { o: 1 - go("lasso-0.3", 0.3) }); v.setAttribute("d", `M${P.X(-2.4)} ${P.Y(2.4)}L${P.X(0)} ${P.Y(0)}L${P.X(2.4)} ${P.Y(2.4)}`); const ln = (e, m, k, o) => set(e, { d: `M${P.X(-1.55 * k)} ${P.Y(-1.55 * m * k)}L${P.X(1.55 * k)} ${P.Y(1.55 * m * k)}`, o });
  fan.forEach((e, i) => { const k = go("sub:many+" + (0.09 * i).toFixed(2), 0.4); ln(e, -0.96 + 0.16 * i, k, k ? 0.6 * (1 - 0.75 * go("sub:slopes", 0.5)) : 0); }); const m = t > at("flat-0.1") ? Math.sin(1.1 * (at("flat-0.1") - at("sub:slopes"))) * (1 - go("flat", 0.6)) : 0.97 * Math.sin(1.1 * (t - at("sub:slopes"))); ln(sub, m, 1, go("sub:slopes", 0.4)); const cx = track(2, ["corner:right", 1.2, 1], ["corner:left", 1.1, -1], ["corner:corner-0.5", 0.8, 0]); put(cd, [P.X(cx), P.Y(Math.abs(cx))], go("corner:absolute", 0.3)); set(oneR, { o: show("corner:slope", "sub-0.1") }); set(oneL, { o: show("corner:minus", "sub-0.1") });
  set(B, { o: show("lasso-0.1", "soft-0.3") }); const a = track(3, ["zero:only-0.2", 1.2, 0.6]), p = go("lasso:penalty", 0.8), F = (x) => 0.5 * (x - a) ** 2, G = (x) => F(x) + Math.abs(x) * p, x = Math.max(0, a - p * 1) ; fit.setAttribute("d", Z.path(F, -1.6, 4.6, 260)); pen1.setAttribute("d", Z.path(Math.abs, -1.6, 4.6, 124)); set(pen1, { o: go("lasso:penalty") }); sum.setAttribute("d", Z.path(G, -1.6, 4.6, 310)); set(sum, { o: go("three:lowest-0.8") }); set(want, { d: `M${Z.X(a)} ${Z.Y(0)}V${Z.Y(0) - 330}`, o: go("three:wants") }); const k = go("three:moves", 1), xx = t > at("zero-0.1") ? Math.max(0, a - 1) : a - k; put(md, [Z.X(xx), Z.Y(G(xx))], go("three:lowest", 0.4)); const w = $("want"); if (w) w.textContent = fix(a, a === 3 ? 0 : 1);
  // The threshold on many weights, then the repeated method.
  const so = show("soft-0.1", "quiz-0.4"), px = t > at("prox-0.2"), s1 = go("soft:move", 1.6), g1 = [0.5, -0.5, 0.35, 0.8, -0.35, 0.9, -0.4, 0.3]; set(S, { o: so });
  ws.forEach((w, i) => { let h, gh, col = BLUE; if (!px) { h = w + (soft(w) - w) * s1; gh = w; col = s1 > 0.5 ? RED : BLUE; } else { const c = go("prox:step", 0.8), d = go("prox:shrink", 0.8), up = soft(w) + g1[i] * 1.3; h = soft(w) + g1[i] * 1.3 * c; h = h + (soft(up) - h) * d; gh = 0; col = d > 0.5 ? RED : BLUE; } set(bars[i], { y: h > 0 ? 540 - 125 * h : 540, height: Math.abs(h) * 125, fill: col }); set(ghost[i], { o: gh ? 1 : 0 }); });
  set(Q, { o: go("quiz", 0.4) }); const r = go("answer:unit", 0.9); put(qr, [qx(-2.5 + r), 540], r > 0 ? 1 : 0); set(qa, { d: arrow(qx(-2.5), 460, qx(-2.5 + r), 460, 16), o: r > 0 ? 1 : 0 });
});''')
# ---------------------------------------------------------------- 10.12
page("10.12-linear-quadratic-semidefinite", "Linear to semidefinite programs", "walls-0.3",
 d(330,"eq",f"{red(X)} + {blue(Y)} ≤ 5","walls","quad-0.3","font-size:80px") + d(440,"eq",f"{red(X)} ≤ 4, &nbsp;{blue(Y)} ≤ 4","walls:straight","quad-0.3","font-size:80px") + d(590,"eq",f"profit 3{red(X)} + 2{blue(Y)}","profit:three","quad-0.3","font-size:80px") + d(710,"say","4 red, 1 blue: 14","slide:four","quad-0.3")
 + d(330,"say","quadratic program","quad:curved","sdp-0.3") + d(450,"mid","straight walls, curved goal","side:straight","sdp-0.3")
 + d(330,"say","semidefinite program","sdp","nest-0.3") + d(470,"eq",mat(["1 + <i>x</i>","<i>y</i>"],["<i>y</i>","1 − <i>x</i>"]),"sdp:matrix","nest-0.3","font-size:80px") + d(690,"mid","eigenvalues ≥ 0","sdp:eigenvalues","nest-0.3") + d(780,"mid",f"means {X}{sq} + {Y}{sq} ≤ 1","round:means","nest-0.3")
 + d(330,"say","all of them are convex","nest:all","quiz-0.4"),
 [(400,"eq",f"profit 2{red(X)} + 3{blue(Y)}")], [(620,"say","1 red, 4 blue: 14","answer")],
 "Straight walls, straight goal: look at the corners", "10.13 Splitting methods", OPT + r'''
const A = add("g", {}), P = plane({ x: [-0.4, 6], y: [-0.4, 6], parent: A }), pol = [[0, 0], [4, 0], [4, 1], [1, 4], [0, 4]], reg = add("path", { d: "M" + pol.map(([x, y]) => `${P.X(x)} ${P.Y(y)}`).join("L") + "Z", fill: GOLD, "fill-opacity": 0.35, stroke: INK, "stroke-width": 7, "stroke-linejoin": "round" }, A); [1, 2, 3, 4, 5].forEach((v) => { word(P.X(v), P.Y(0) + 52, v, "sm q", A); word(P.X(0) - 32, P.Y(v) + 15, v, "sm q", A); }); word(P.X(5.62), P.Y(0) + 52, "red", "sm red", A); word(P.X(0) + 16, P.Y(5.62), "blue", "sm blue", A, "start");
const plans = []; for (let i = 0; i <= 4; i++) for (let j = 0; j <= 4; j++) if (i + j <= 5) plans.push(put(disc(INK, 11, A), [P.X(i), P.Y(j)])); const wl = ["M4 -0.4L4 6", "M-0.4 4L6 4", "M-0.4 5.4L5.4 -0.4"].map((s) => { const [a, b, c, d] = s.match(/-?[\d.]+/g).map(Number); return [a, b, c, d, pen(INK, 5, A)]; }), pro = [pen(RED, 10, A), pen(RED, 4, A), pen(RED, 4, A)], win = disc(RED, 24, A), tgt = disc(BLUE, 20, A), ring = [0, 1, 2].map(() => add("circle", { fill: "none", stroke: BLUE, "stroke-width": 6 }, A)), walk = disc(BLUE, 20, A);
const B = add("g", {}), Z = plane({ x: [-1.5, 1.5], y: [-1.5, 1.5], step: [0.5, 0.5], parent: B }), rd = add("circle", { cx: Z.X(0), cy: Z.Y(0), r: 310, fill: GOLD, "fill-opacity": 0.35, stroke: INK, "stroke-width": 8, pathLength: 1, "stroke-dasharray": "1 1" }, B), sm = Array.from({ length: 169 }, (_, i) => [((i % 13) - 6) * 0.22, (Math.floor(i / 13) - 6) * 0.22, add("circle", { r: 11 }, B)]); sm.forEach(([x, y, e]) => set(put(e, [Z.X(x), Z.Y(y)]), { fill: Math.hypot(x, y) <= 1 ? BLUE : "#d8a79a" })); const lg = [word(560, 1058, "blue: both eigenvalues ≥ 0", "sm blue", B)];
const N = add("g", {}), ov = [[210, 130, "linear", RED, 690], [335, 240, "quadratic", BLUE, 590], [455, 355, "semidefinite", INK, 480]].map(([rx, ry, s, c, cy], i) => [add("ellipse", { cx: 560, cy, rx, ry, fill: c, "fill-opacity": 0.07, stroke: c, "stroke-width": 8 }, N), word(560, [705, 440, 215][i], s, i === 2 ? "" : ["red", "blue"][i], N)]);
const cut = (e, a, b, c, o) => { const p = []; for (const [x, y] of [[-0.4, (c + 0.4 * a) / b], [6, (c - 6 * a) / b], [(c + 0.4 * b) / a, -0.4], [(c - 6 * b) / a, 6]]) if (x >= -0.401 && x <= 6.001 && y >= -0.401 && y <= 6.001) p.push(`${P.X(x)} ${P.Y(y)}`); set(e, { d: p.length > 1 ? `M${p[0]}L${p[1]}` : "", o }); };
lesson((t) => {
  pulse(win, "slide:profit", "corner:best", "corner:reaches", "side:quadratic", "side:support");
  const q = t > at("quiz-0.35"); set(A, { o: q ? go("quiz-0.1", 0.4) : 1 - go("sdp-0.3", 0.3) }); set(reg, { o: go("walls:fence", 0.6) }); plans.forEach((e, i) => set(e, { o: go("bake+" + (0.05 * i).toFixed(2), 0.3) * (q ? 1 : 1 - go("quad-0.2")) }));
  wl.forEach(([a, b, c, d, e], i) => { const k = go(["bake:four", "bake:four+0.8", "bake:five"][i], 0.7); set(e, { d: `M${P.X(a)} ${P.Y(b)}L${P.X(a + (c - a) * k)} ${P.Y(b + (d - b) * k)}`, o: k ? 1 - 0.8 * go("profit", 0.4) : 0 }); });
  const v = q ? 5 + 9 * go("answer", 1.4) : track(4, ["profit:equal", 1, 6], ["slide", 2, 14]), po = q ? go("answer", 0.3) : show("profit:line", "quad-0.3"); cut(pro[0], q ? 2 : 3, q ? 3 : 2, v, po); [3, 9].forEach((c, i) => cut(pro[i + 1], 3, 2, c, q ? 0 : show("profit:equal", "slide", 0.3) * 0.5));
  put(win, q ? [P.X(1), P.Y(4)] : [P.X(4), P.Y(1)], q ? go("answer:four", 0.3) : show("slide:corner", "quad-0.3")); const s = show("corner:walk", "quad-0.3", 0.3), k = 4 * line("corner:walk", 1.8), i = Math.min(3, Math.floor(k)), pt = [pol[4], pol[0], pol[1], pol[2]], a = pt[Math.min(3, i)], b = pt[Math.min(3, i + 1)]; put(walk, [P.X(a[0] + (b[0] - a[0]) * (k - i)), P.Y(a[1] + (b[1] - a[1]) * (k - i))], s);
  const qd = q ? 0 : show("quad:point", "sdp-0.3"), r = go("quad:grow", 1.6); put(tgt, [P.X(4), P.Y(3)], qd); ring.forEach((e, j) => set(e, { cx: P.X(4), cy: P.Y(3), r: 145.3 * Math.SQRT2 * r * [1, 0.66, 0.33][j] + 0.1, o: qd * (r > 0 ? [1, 0.6, 0.4][j] : 0) })); if (!q && t > at("quad:touch")) put(win, [P.X(3), P.Y(2)], show("quad:touch", "sdp-0.3"));
  set(B, { o: show("sdp-0.1", "nest-0.3") }); sm.forEach(([x, y, e], j) => set(e, { o: go("sdp:eigenvalues+" + (0.006 * j).toFixed(3), 0.3) * (1 - 0.55 * go("round:wall")) })); const c = go("round:wall", 1.2); set(rd, { "stroke-dashoffset": 1 - c, "fill-opacity": 0.35 * c, o: c ? 1 : 0 }); set(lg[0], { o: go("sdp:eigenvalues") });
  set(N, { o: show("nest-0.1", "quiz-0.4") }); ov.forEach(([e, w], j) => { const o = go("nest+" + (0.7 * j).toFixed(1), 0.5); set(e, { o }); set(w, { o }); });
});''')
# ---------------------------------------------------------------- 10.13
page("10.13-splitting-methods", "Splitting methods", "coord-0.3",
 d(300,"mid q","1. coordinate descent","coord:one","admm-0.3") + d(380,"say","one knob at a time","coord:turn","admm-0.3") + d(520,"mid",red("best <i>x</i>, with <i>y</i> fixed"),"coord:best","admm-0.3") + d(600,"mid",blue("best <i>y</i>, with <i>x</i> fixed"),"coord:best#2","admm-0.3")
 + d(300,"mid q","2. ADMM","admm:two","mirror-0.3") + d(380,"say","one part per machine","admm:split","mirror-0.3") + d(490,"say","and a price for disagreeing","agree:pays","mirror-0.3")
 + d(300,"mid q","3. mirror descent","mirror:three","frank-0.3") + d(380,"say","stay in the probabilities","mirror:probabilities","frank-0.3") + d(620,"say","multiply, then rescale","mult:multiply","frank-0.3")
 + d(300,"mid q","4. Frank-Wolfe","frank:four","quiz-0.4") + d(380,"say","ask for the best corner","frank:corner","quiz-0.4") + d(560,"say","walk part of the way","frank:walk","quiz-0.4"),
 [(390,"eq",f"{X}{sq} − {X}{Y} + {Y}{sq}"), (500,"mid",f"{Y} = 6")], [(620,"eq",f"{X} = 3","answer:three")],
 "Find a split whose pieces are easy", "10.14 Optimising without gradients", OPT + r'''
const f = (x, y) => x * x - x * y + y * y, tile = [[0, 0, GOLD], [1, 0, BLUE], [0, 1, RED], [1, 1, INK]].map(([i, j, c]) => [i, j, add("rect", { width: 330, height: 330, rx: 18, fill: c })]);
const A = add("g", {}), P = plane({ x: [-3, 7.5], y: [-3, 7.5], parent: A }), lv = pen("#a89f8b", 4, A), sx = pen(RED, 10, A), sy = pen(BLUE, 10, A), ln = pen(GOLD, 6, A, { "stroke-dasharray": "3 14" }), b = disc(INK, 21, A); lv.setAttribute("d", [1.2, 5, 12, 22, 36].map((v) => lines(P, contour(f, [-3, 7.5, -3, 7.5], v, 70))).join("")); word(P.X(6), P.Y(0) + 54, "6", "sm q", A); word(P.X(0) - 34, P.Y(6) + 15, "6", "sm q", A); word(P.X(3), P.Y(0) + 54, "3", "sm q", A);
const st = [[-1, 6], [3, 6], [3, 1.5], [0.75, 1.5], [0.75, 0.375], [0.1875, 0.375], [0.1875, 0.094]];
const M = add("g", {}), ma = [[250, 260], [870, 260], [250, 820], [870, 820]], start = [[-70, 105], [95, 60], [-105, -45], [60, -115]], mach = ma.map(([x, y]) => { add("rect", { x: x - 145, y: y - 145, width: 290, height: 290, rx: 24, fill: "none", stroke: INK, "stroke-width": 6 }, M); for (let i = 0; i < 9; i++) put(disc("#c9bfa9", 9, M), [x - 90 + (i % 3) * 90, y - 90 + Math.floor(i / 3) * 90]); return [pen(GOLD, 5, M, { "stroke-dasharray": "3 13" }), disc(RED, 20, M)]; }); add("circle", { cx: 560, cy: 540, r: 105, fill: "none", stroke: BLUE, "stroke-width": 7 }, M); const av = disc(BLUE, 20, M), al = word(560, 712, "shared average", "sm blue", M);
const B = add("g", {}), pr = [0.2, 0.2, 0.2, 0.2, 0.2], gain = [1.5, 0.75, 1.15, 0.6, 0.9], bars = pr.map((_, i) => [add("rect", { x: 130 + i * 185, width: 130, rx: 10, fill: [RED, BLUE, RED, BLUE, BLUE][i] }, B), word(195 + i * 185, 0, "", "sm", B)]); add("line", { x1: 100, x2: 1020, y1: 900, y2: 900, stroke: INK, "stroke-width": 5 }, B); word(560, 985, "the sum is always 1", "sm q", B); const seq = run((p) => { const q = p.map((v, i) => v * gain[i]), s = q.reduce((a, c) => a + c); return q.map((v) => v / s); }, pr, 6);
const F = add("g", {}), C = [[-3.4, -2.6], [2.6, -3.6], [4, 1.2], [0.6, 4], [-3.6, 2]], V = plain({ x: [-4.4, 4.8], y: [-4.4, 4.8], parent: F }), goal = [2.2, 0.4], el = add("path", { d: "M" + C.map(([x, y]) => `${V.X(x)} ${V.Y(y)}`).join("L") + "Z", fill: GOLD, "fill-opacity": 0.3, stroke: INK, "stroke-width": 7, "stroke-linejoin": "round" }, F), aim = pen(BLUE, 5, F, { "stroke-dasharray": "3 13" }), cor = add("circle", { r: 32, fill: "none", stroke: BLUE, "stroke-width": 8 }, F), pth = pen(RED, 9, F), fb = disc(RED, 21, F), sl = shape(GOLD, F); put(disc(INK, 12, F), [V.X(goal[0]), V.Y(goal[1])]);
const fw = [[-2.6, 1.4]], pick = []; for (let k = 0; k < 9; k++) { const [x, y] = fw.at(-1), g = [x - goal[0], y - goal[1]], c = C.reduce((a, q) => (q[0] * g[0] + q[1] * g[1] < a[0] * g[0] + a[1] * g[1] ? q : a)); pick.push(c); const d = [c[0] - x, c[1] - y], s = clamp(-(g[0] * d[0] + g[1] * d[1]) / (d[0] ** 2 + d[1] ** 2)); fw.push([x + s * d[0], y + s * d[1]]); }
lesson((t) => {
  pulse(b, "stairs:fast", "quiz:six", "quiz:pick");
  const j = go("whole:pieces", 0.9), wo = 1 - go("coord-0.3", 0.3); tile.forEach(([a, c, e], i) => set(e, { x: 560 - 330 + a * 330 + (a ? 70 : -70) * j, y: 540 - 330 + c * 330 + (c ? 70 : -70) * j, "fill-opacity": 0.75, o: wo * go(0.1) }));
  const q = t > at("quiz-0.35"); set(A, { o: q ? go("quiz-0.1", 0.4) : show("coord-0.1", "admm-0.3") }); const t0 = at("stairs"), k = q ? go("answer", 1) : go("coord:find", 0.9) + go("coord:find#2", 0.9) + [0, 1, 2, 3].reduce((s, i) => s + go(t0 + 0.3 + i * 0.8, 0.6), 0);
  let dx = "", dy = "", h = st[0]; for (let i = 0; i < 6; i++) { const u = clamp(k - i); if (u <= 0) break; h = [st[i][0] + (st[i + 1][0] - st[i][0]) * u, st[i][1] + (st[i + 1][1] - st[i][1]) * u]; const s = `M${P.X(st[i][0])} ${P.Y(st[i][1])}L${P.X(h[0])} ${P.Y(h[1])}`; i % 2 ? (dy += s) : (dx += s); } sx.setAttribute("d", dx); sy.setAttribute("d", dy); put(b, [P.X(h[0]), P.Y(h[1])]); set(ln, { d: `M95 ${P.Y(6)}H1025`, o: q ? 1 : show("coord:fix", "coord:fix#2") });
  set(M, { o: show("admm-0.1", "mirror-0.3") }); const r = Array.from({ length: 6 }, (_, i) => go(at("agree:round") + i * 0.75, 0.6)).reduce((a, c) => a + c, 0), shr = 0.5 ** r, c0 = [0, 1].map((i) => start.reduce((a, s) => a + s[i], 0) / 4); mach.forEach(([l, e], i) => { const [x, y] = ma[i], p = start[i].map((v, n) => c0[n] + (v - c0[n]) * shr); put(e, [x + p[0], y + p[1]], go("admm:answer-0.6", 0.4)); const ux = 560 - x, uy = 540 - y, L = Math.hypot(ux, uy); set(l, { d: `M${x + ux * 0.49} ${y + uy * 0.52}L${560 - (ux / L) * 118} ${540 - (uy / L) * 118}`, o: go("agree:share") }); }); put(av, [560 + c0[0], 540 + c0[1]], go("agree:average")); set(al, { o: go("agree:average") });
  set(B, { o: show("mirror-0.1", "frank-0.3") }); const s = Array.from({ length: 6 }, (_, i) => go(at("mult:multiply") + i * 1.05, 0.7)).reduce((a, c) => a + c, 0), n = Math.min(5, Math.floor(s)); bars.forEach(([e, w], i) => { const p = seq[n][i] + (seq[n + 1][i] - seq[n][i]) * (s - n), H = p * 860 * go("mirror", 0.6); set(e, { y: 900 - H, height: H }); set(w, { y: 900 - H - 22, text: p.toFixed(2) }); });
  set(F, { o: show("frank-0.1", "quiz-0.4") }); const m = go("frank:walk", 0.9) + Array.from({ length: 8 }, (_, i) => go(at("fw") + 0.2 + i * 0.6, 0.45)).reduce((a, c) => a + c, 0), z = trace(V, fw, m), i = Math.min(8, Math.floor(m + 0.02)), g = go("frank:corner", 0.4); pth.setAttribute("d", z.d); put(fb, z.head); put(cor, [V.X(pick[i][0]), V.Y(pick[i][1])], g); set(aim, { d: `M${z.head.join(" ")}L${V.X(pick[i][0])} ${V.Y(pick[i][1])}`, o: g }); set(sl, { o: 0 });
});''')
# ---------------------------------------------------------------- 10.14
page("10.14-optimising-without-gradients", "Optimising without gradients", "grid-0.3",
 d(330,"say","6 knobs, 10 values each","grid","cloud-0.3") + d(560,"say",red("1,000,000 tries"),"grid:million","cloud-0.3")
 + d(330,"say","evolution strategy","cloud","dear-0.3") + d(450,"mid","1. throw a cloud of tries","cloud:throw","dear-0.3") + d(530,"mid",red("2. keep the best few"),"cloud:keep","dear-0.3") + d(610,"mid","3. move the cloud there","move","dear-0.3") + d(690,"mid q","repeat","gen","dear-0.3")
 + d(330,"say","Bayesian optimisation","dear","quiz-0.4") + d(530,"mid",blue("a guess, with a band of doubt"),"model:guess","quiz-0.4") + d(690,"mid",red("try where the band is lowest"),"next","quiz-0.4"),
 [(395,"mid","1 ms a try,<br>1000 processors")], [(640,"say","evolution strategy","answer")],
 "Spend your tries wisely", "10.15 Discrete optimisation", OPT + r'''
const X0 = add("g", {}); add("rect", { x: 370, y: 350, width: 380, height: 380, rx: 26, fill: INK }, X0); word(560, 580, "?", "xl on", X0); const ai = shape(BLUE, X0), ao = shape(RED, X0), ti = word(205, 460, "0.3", "blue", X0), to = word(915, 460, "7.2", "red", X0); word(205, 670, "setting", "sm q", X0); word(915, 670, "score", "sm q", X0);
const G = add("g", {}), gd = []; for (let j = 0; j < 10; j++) for (let i = 0; i < 10; i++) gd.push(put(disc(INK, 13, G), [150 + i * 91, 130 + j * 91]));
// The cloud: a bumpy valley with its lowest point at (2.4, -1.6).
const A = add("g", {}), P = plain({ x: [-5, 5], y: [-5, 5], parent: A }), f = (x, y) => 0.5 * ((x - 2.4) ** 2 + 1.7 * (y + 1.6) ** 2 + 0.9 * (x - 2.4) * (y + 1.6)) + 0.5 * Math.sin(2.2 * x) * Math.sin(2 * y), lv = pen("#a89f8b", 4, A); lv.setAttribute("d", [0, 2, 5, 9, 15, 23, 33].map((v) => lines(P, contour(f, [-5, 5, -5, 5], v, 90))).join(""));
const D = dice(29), gens = []; let mu = [-2.6, 2.7], sd = 1.05; for (let g = 0; g < 7; g++) { const p = Array.from({ length: 26 }, () => [mu[0] + sd * D.n(), mu[1] + sd * D.n()].map((v) => Math.max(-4.9, Math.min(4.9, v)))), order = p.map((q, i) => [f(...q), i]).sort((a, b) => a[0] - b[0]).slice(0, 6).map((v) => v[1]); gens.push({ p, best: new Set(order), mu, sd }); mu = [0, 1].map((k) => order.reduce((a, i) => a + p[i][k], 0) / 6); sd *= [0.95, 0.95, 0.95, 0.95, 0.6, 0.45, 0.45][g]; }
const cl = Array.from({ length: 26 }, () => disc(BLUE, 13, A)), ctr = add("circle", { fill: "none", stroke: RED, "stroke-width": 6, "stroke-dasharray": "4 14", "stroke-linecap": "round" }, A);
// Bayesian optimisation in one dimension: a Gaussian process through the tries so far.
const B = add("g", {}), Z = plain({ x: [0, 10], y: [-4.2, 4.6], parent: B }), F = (x) => 1.5 * Math.sin(0.9 * x + 0.6) + 0.9 * Math.sin(2.1 * x) + 0.12 * (x - 5) ** 2 - 1, band = add("path", { fill: BLUE, "fill-opacity": 0.18 }, B), truth = pen("#a89f8b", 5, B, { "stroke-dasharray": "3 13" }), mean = pen(BLUE, 8, B), nx = pen(RED, 5, B, { "stroke-dasharray": "3 13" }), tries = Array.from({ length: 9 }, () => disc(INK, 19, B)), cand = disc(RED, 19, B); add("line", { x1: 95, x2: 1025, y1: 1000, y2: 1000, stroke: INK, "stroke-width": 4 }, B); word(560, 1058, "the setting", "sm q", B); truth.setAttribute("d", Z.path(F, 0, 10)); const tl = word(120, 60, "dotted: the hidden truth", "sm q", B, "start");
const K = (a, b) => 3.2 * Math.exp(-((a - b) ** 2) / 2 / 1.05 ** 2), solve = (M, y) => { const n = y.length, A = M.map((r, i) => [...r, y[i]]); for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { const c = A[j][i] / A[i][i]; for (let k = i; k <= n; k++) A[j][k] -= c * A[i][k]; } const x = Array(n); for (let i = n - 1; i >= 0; i--) { x[i] = A[i][n]; for (let k = i + 1; k < n; k++) x[i] -= A[i][k] * x[k]; x[i] /= A[i][i]; } return x; };
const xs = Array.from({ length: 101 }, (_, i) => i / 10), post = (T) => { const M = T.map((a, i) => T.map((b, j) => K(a, b) + (i === j ? 1e-4 : 0))), w = solve(M, T.map(F)); return xs.map((x) => { const k = T.map((a) => K(a, x)), v = solve(M, k); return [k.reduce((s, c, i) => s + c * w[i], 0), Math.sqrt(Math.max(0, 3.2 - k.reduce((s, c, i) => s + c * v[i], 0)))]; }); };
const T = [1.2, 4.6, 8.4], fits = [post(T)], nextX = []; for (let i = 0; i < 6; i++) { const p = fits.at(-1), b = p.reduce((a, [m, s], j) => (m - 1.8 * s < a[0] ? [m - 1.8 * s, xs[j]] : a), [1e9, 0]); nextX.push(b); T.push(b[1]); fits.push(post(T)); }
const Q = add("g", {}), qd = Array.from({ length: 400 }, (_, i) => put(disc(BLUE, 11, Q), [125 + (i % 20) * 46, 105 + Math.floor(i / 20) * 46]));
lesson((t) => {
  set(X0, { o: 1 - go("grid-0.3", 0.3) }); const s = 0.8 + 2.4 * line("box", 6), n = Math.floor(s) % 3; const a = go("box:setting-0.3", 0.5), b = go("box:score-0.3", 0.5); set(ai, { d: arrow(110, 545, 110 + 235 * a, 545, 18), o: a ? 1 : 0 }); set(ao, { d: arrow(775, 545, 775 + 235 * b, 545, 18), o: b ? 1 : 0 }); set(ti, { text: ["0.3", "1.5", "2.8"][n], o: a }); set(to, { text: ["7.2", "3.1", "4.6"][n], o: b });
  set(G, { o: show("grid-0.1", "cloud-0.3") }); gd.forEach((e, i) => set(e, { o: go("grid+" + (0.025 * i).toFixed(3), 0.2) }));
  set(A, { o: show("cloud-0.1", "dear-0.3") }); const cue = [at("cloud:throw"), at("move:throw")], gt = at("gen"); for (let i = 0; i < 5; i++) cue.push(gt + 0.2 + i * 1.35); let g = 0; cue.forEach((c, i) => { if (t >= c) g = i; }); const G0 = gens[g], c0 = cue[g], keep = g === 0 ? go("cloud:keep", 0.4) : go(c0 + (g === 1 ? 0.5 : 0.35), 0.25); cl.forEach((e, i) => { const k = go(c0, 0.35), q = G0.p[i], z = [0, 1].map((j) => G0.mu[j] + (q[j] - G0.mu[j]) * k); set(put(e, [P.X(z[0]), P.Y(z[1])], t < c0 ? 0 : G0.best.has(i) ? 1 : 1 - 0.7 * keep), { fill: G0.best.has(i) && keep > 0.5 ? RED : BLUE }); });
  const mv = g === 0 ? go("move:move", 0.8) : go(c0 + 0.75, 0.45), nxt = gens[Math.min(6, g + 1)], m = [0, 1].map((j) => G0.mu[j] + (nxt.mu[j] - G0.mu[j]) * mv), r = G0.sd + (nxt.sd - G0.sd) * mv; set(ctr, { cx: P.X(m[0]), cy: P.Y(m[1]), r: 93 * r * 1.9, o: t < c0 ? 0 : 1 });
  const bo = show("dear-0.1", "quiz-0.4"); set(B, { o: bo }); if (bo) { const st = [at("next:lowest") + 1.6]; for (let i = 1; i < 6; i++) st.push(at("learn") + 0.4 + (i - 1) * 1.25); let u = 0; st.forEach((c) => { u += go(c, 0.6); }); const i = Math.min(5, Math.floor(u)), w = u - i, now = fits[i].map(([m, s], j) => [m + (fits[i + 1][j][0] - m) * w, s + (fits[i + 1][j][1] - s) * w]), pt = (v, j) => `${Z.X(xs[j]).toFixed(1)} ${Z.Y(Math.max(-4.2, Math.min(4.6, v))).toFixed(1)}`;
    band.setAttribute("d", "M" + now.map(([m, s], j) => pt(m + 1.8 * s, j)).join("L") + "L" + now.map(([m, s], j) => pt(m - 1.8 * s, j)).reverse().join("L") + "Z"); mean.setAttribute("d", "M" + now.map(([m], j) => pt(m, j)).join("L")); set(mean, { o: go("model:guess") }); set(band, { o: go("model:band-0.5") }); set(truth, { o: go("model:curve") }); set(tl, { o: go("model:curve") });
    tries.forEach((e, j) => put(e, [Z.X(T[j]), Z.Y(F(T[j]))], j < 3 ? go("dear:learn+" + (0.3 * j).toFixed(1), 0.3) : go(st[j - 3], 0.3))); const j = Math.min(5, st.filter((c) => t >= c + 0.6).length), done = t >= st[5] + 0.5, no = done ? 0 : go("next:lowest-0.6", 0.4); put(cand, [Z.X(nextX[j][1]), Z.Y(Math.max(-4.1, nextX[j][0]))], no); set(nx, { d: `M${Z.X(nextX[j][1])} 1000V${Z.Y(4.4)}`, o: no * 0.8 }); }
  set(Q, { o: go("quiz", 0.4) }); qd.forEach((e, i) => { const o = go("answer:cheap+" + (0.0 + ((i * 37) % 400) * 0.002).toFixed(3), 0.2); set(e, { fill: o > 0.5 ? RED : BLUE, o: 0.35 + 0.65 * o }); });
});''')
# ---------------------------------------------------------------- 10.15
page("10.15-discrete-optimisation", "Discrete optimisation", "greedy-0.3",
 d(330,"say","greedy: largest coin first","greedy","table-0.3") + d(560,"say","4 + 1 + 1: "+red("3 coins"),"greedy:three","table-0.3") + d(660,"say","3 + 3: "+blue("2 coins"),"better:two","table-0.3")
 + d(330,"say","solve the smaller amounts first","table:smaller","cover-0.3") + d(560,"mid",f"last coin 1: 1 + {shade('2')} = 3","six:last","cover-0.3") + d(640,"mid",f"last coin 3: 1 + {shade('1')} = {red('2')}","six:last+0.7","cover-0.3") + d(720,"mid",f"last coin 4: 1 + {shade('2')} = 3","six:last+1.4","cover-0.3")
 + d(330,"say","each new sensor adds less","dim:adds","quiz-0.4") + d(520,"mid q","submodular","dim:submodular","quiz-0.4") + d(640,"say","greedy reaches at least 63% of the best","bound:sixty","quiz-0.4"),
 [(400,"say","coins 1, 3, 4: make ten")], [(620,"eq","4 + 3 + 3","answer:four"), (740,"mid","3 coins","answer:four+0.6")],
 "Greedy is quick, dynamic programming is sure", "10.16 Minimax and bilevel problems", OPT + r'''
const coin = (v, r = 88, parent = "art") => { const g = add("g", {}, parent); add("circle", { r, fill: { 1: "#d8d0bf", 3: BLUE, 4: RED }[v], stroke: INK, "stroke-width": 5 }, g); word(0, r * 0.32, String(v), v === 1 ? "bare" : "on", g).style.fontSize = r + "px"; return g; }, move = (g, x, y, o = 1) => { g.setAttribute("transform", `translate(${x.toFixed(1)} ${y.toFixed(1)})`); g.style.opacity = o; };
const A = add("g", {}), peak = [1, 3, 4].map((v, i) => { const c = coin(v, 88, A); move(c, 330 + i * 230, 200); return c; }), gr = [4, 1, 1].map((v) => coin(v, 80, A)), be = [3, 3].map((v) => coin(v, 80, A)), lab = [word(105, 455, "greedy", "red", A, "start"), word(105, 745, "best", "blue", A, "start"), word(560, 65, "pay 6 with", "q", A)], tot = [word(1000, 595, "= 6", "", A, "end"), word(1000, 885, "= 6", "", A, "end")];
const need = [0, 1, 2, 1, 1, 2, 2], B = add("g", {}), cell = need.map((v, i) => { const x = 105 + i * 132; const b = add("rect", { x, y: 470, width: 116, height: 140, rx: 14, fill: "#fffaf0", stroke: INK, "stroke-width": 5 }, B); word(x + 58, 440, i, "q", B); return [x + 58, b, word(x + 58, 562, v, "lg bare", B)]; }); word(105, 360, "amount to pay", "sm q", B, "start"); word(105, 690, "fewest", "sm q", B, "start"); word(105, 738, "coins", "sm q", B, "start"); const arcs = [1, 3, 4].map((v) => [v, pen({ 1: "#8d8470", 3: BLUE, 4: RED }[v], 7, B), coin(v, 36, B)]);
const C = add("g", {}), RS = 200, sens = [[400, 390], [735, 690], [715, 330], [385, 740], [560, 545]], cid = add("clipPath", { id: "fl" }, C); add("rect", { x: 130, y: 90, width: 860, height: 860 }, cid); add("rect", { x: 130, y: 90, width: 860, height: 860, fill: "#fffaf0", stroke: INK, "stroke-width": 6 }, C); const inn = add("g", { "clip-path": "url(#fl)" }, C), px = []; for (let j = 0; j < 40; j++) for (let i = 0; i < 40; i++) { const x = 140.75 + i * 21.5, y = 100.75 + j * 21.5, k = sens.findIndex(([a, b]) => Math.hypot(x - a, y - b) < RS); if (k >= 0) px.push([k, x, y]); } const own = sens.map((_, k) => add("path", { d: px.filter((p) => p[0] === k).map(([, x, y]) => `M${x - 9} ${y - 9}h18v18h-18z`).join(""), fill: [RED, "#d9684b", "#e08f6f", GOLD, "#efd9a0"][k] }, inn)), rim = sens.map(([x, y]) => add("circle", { cx: x, cy: y, r: RS, fill: "none", stroke: INK, "stroke-width": 4, "stroke-dasharray": "3 13", "stroke-linecap": "round" }, inn)), sp = sens.map(([x, y]) => put(disc(INK, 16, C), [x, y])), cnt = sens.map((_, k) => px.filter((p) => p[0] === k).length), pct = word(560, 1030, "", "sm q", C);
const Q = add("g", {}), qt = [1, 3, 4].map((v, i) => { const c = coin(v, 88, Q); move(c, 330 + i * 230, 260); return c; }), qa = [4, 3, 3].map((v) => coin(v, 95, Q)); word(560, 100, "pay 10 with", "q", Q);
lesson((t) => {
  sp.forEach((e, k) => pulse(e, `bound:greedy+${0.1 * k}`, `bound:percent+${0.1 * k}`, `ml:label+${0.1 * k}`, `ml:features+${0.1 * k}`));
  set(A, { o: 1 - go("table-0.3", 0.3) }); peak.forEach((e, i) => set(e, { o: go(["coins:one", "coins:three", "coins:four"][i], 0.4) }));
  const drop = (g, from, x, y, ref) => { const k = go(ref, 0.6); move(g, from + (x - from) * k, 200 + (y - 200) * k, k > 0 ? 1 : 0); }; [["greedy:four", 790], ["greedy:one", 330], ["greedy:one#2", 330]].forEach(([r, f], i) => drop(gr[i], f, 200 + i * 200, 575, r)); [["better:three", 560], ["better:three#2", 560]].forEach(([r, f], i) => drop(be[i], f, 200 + i * 200, 865, r)); set(lab[0], { o: go("greedy") }); set(lab[1], { o: go("better") }); set(tot[0], { o: go("greedy:three") }); set(tot[1], { o: go("better:six") });
  set(B, { o: show("table-0.1", "cover-0.3") }); const when = ["table:smaller", "table:one", "table:two", "table:three", "table:four", "five:two", "six:two#2"]; cell.forEach(([x, b, w], i) => { set(w, { o: go(when[i], 0.3) }); b.setAttribute("fill", (i === 5 && t > at("five-0.1") && t < at("six-0.1")) || (i === 6 && t > at("six-0.1")) ? "#f6dfa4" : "#fffaf0"); });
  const tg = t > at("six-0.2") ? 6 : 5, bs = tg === 6 ? 3 : 4; arcs.forEach(([v, e, c], i) => { const k = tg === 6 ? go(["six:one", "six:three", "six:four"][i], 0.5) : show(["five:coin", "five:coin+0.3", "five:coin+0.6"][i], "six-0.3", 0.3), x1 = cell[tg][0], x0 = cell[tg - v][0], fade = tg === 6 ? go("six:cheapest") : go("five:four"), hit = tg === 6 ? v === bs : v === 1 || v === 4, h = 90 + v * 46, y = 720; set(e, { d: `M${x1} ${y - 95}C${x1} ${y + h} ${x0} ${y + h} ${x0} ${y - 95}`, o: k * (hit ? 1 : 1 - 0.75 * fade) }); move(c, (x1 + x0) / 2, y - 95 + (h + 95) * 0.75, k * (hit ? 1 : 1 - 0.75 * fade)); });
  set(C, { o: show("cover-0.1", "quiz-0.4") }); const on = ["cover:place", "cover:cover", "dim:new", "dim:covered", "dim:submodular"]; let sum = 0; sens.forEach((_, k) => { const o = go(on[k], 0.5); set(own[k], { o }); set(rim[k], { o }); set(sp[k], { o }); if (o > 0.5) sum = k + 1; }); set(pct, { text: sum ? "floor gained: " + cnt.slice(0, sum).map((c) => `+${Math.round(c / 16)}%`).join("  ") : "" });
  set(Q, { o: go("quiz", 0.4) }); [["answer:four", 790], ["answer:three#2", 560], ["answer:three#3", 560]].forEach(([r, f], i) => { const k = go(r, 0.6); move(qa[i], f + (330 + i * 230 - f) * k, 260 + 420 * k, k > 0 ? 1 : 0); });
});''')
# ---------------------------------------------------------------- 10.16
page("10.16-minimax-and-bilevel", "Minimax and bilevel problems", "bal-0.3",
 d(330,"mid",red("red moves <i>x</i>, wants low"),"bal","game-0.3") + d(410,"mid",blue("blue moves <i>y</i>, wants high"),"bal","game-0.3") + d(550,"eq",f"min{red('<sub><i>x</i></sub>')} max{blue('<sub><i>y</i></sub>')} <i>f</i>","bal:minimax","game-0.3")
 + d(300,"eq",f"<i>f</i> = {red(X)}{blue(Y)}","game:times","gan-0.3") + d(450,"mid",red("red steps by −<i>y</i>"),"game:red","look-0.3") + d(530,"mid",blue("blue steps by +<i>x</i>"),"game:blue","look-0.3") + d(660,"say","it spirals away","spin:drift","look-0.3") + d(450,"mid",shade("1. trial step"),"look:trial","gan-0.3") + d(530,"mid","2. real step, with the slopes from there","look:measure","gan-0.3") + d(710,"say","it spirals in","into:inwards","gan-0.3")
 + d(330,"say",red("one makes fakes"),"gan:makes","nest-0.3") + d(440,"say",blue("one catches them"),"gan:catch","nest-0.3")
 + d(300,"mid",f"{shade('outside: choose a setting')}","nest:outside","quiz-0.4") + d(380,"mid","inside: train a model with it","nest:inside#2","quiz-0.4") + d(520,"say","a bilevel problem","outer:bilevel","quiz-0.4"),
 [(400,"eq",f"<i>f</i> = {red(X+sq)} − {blue(Y+sq)}")], [(620,"eq","(0, 0)","answer")],
 "With two goals, look for balance", "11.1 Floating point", OPT + r'''
const S = surface({ f: (x, y) => x * x - y * y, r: [-1.4, 1.4, -1.4, 1.4], z: [-1.96, 1.96], n: 34, k: 0.5, cy: 540 }), ax = S.axes("x", "y"), cx = pen(RED, 11), cy = pen(BLUE, 11), sb = disc(INK, 23);
const A = add("g", {}), P = plane({ x: [-5, 5], y: [-5, 5], parent: A }), p1 = pen(INK, 7, A), p2 = pen(INK, 9, A), tr = shape(GOLD, A), re = shape(INK, A), ar = shape(RED, A), ab = shape(BLUE, A), hd = disc(INK, 22, A), ce = disc(GOLD, 15, A), dots = Array.from({ length: 30 }, () => disc(INK, 9, A)); put(ce, [P.X(0), P.Y(0)]); word(P.X(4.75), P.Y(0) - 26, "x", "red", A).setAttribute("font-style", "italic"); word(P.X(0) + 36, P.Y(4.6), "y", "blue", A).setAttribute("font-style", "italic");
const h = 0.3, out = run(([x, y]) => [x - h * y, y + h * x], [1.4, 0.4], 27), hh = 0.45, inn = run(([x, y]) => { const a = x - hh * y, b = y + hh * x; return [x - hh * b, y + hh * a]; }, [4, 1.2], 34);
const G = add("g", {}), box = (x, y, w, hgt, c, s) => { add("rect", { x, y, width: w, height: hgt, rx: 20, fill: c }, G); word(x + w / 2, y + hgt / 2 + 17, s, "on", G); }; box(110, 180, 350, 170, RED, "generator"); box(660, 180, 350, 170, BLUE, "critic"); const face = (x, y, c, k) => { const g = add("g", {}, G); add("rect", { x: x - 100, y: y - 100, width: 200, height: 200, rx: 14, fill: "#fffaf0", stroke: c, "stroke-width": 7 }, g); const p = dice(k), e = Array.from({ length: 26 }, (_, i) => { const a = i * 0.349, q = i < 18 ? [62 * Math.cos(a), 62 * Math.sin(a)] : i < 20 ? [i === 18 ? -23 : 23, -18] : [-30 + (i - 20) * 12, 24 + 9 * Math.sin(((i - 20) / 5) * Math.PI)]; return [x + q[0], y + q[1], p.n(), p.n(), disc(c, 7, g)]; }); return (noise) => e.forEach(([a, b, u, v, d]) => put(d, [Math.max(x - 90, Math.min(x + 90, a + 42 * noise * u)), Math.max(y - 90, Math.min(y + 90, b + 42 * noise * v))])); }, fake = face(285, 700, RED, 4), real = face(835, 700, BLUE, 6); word(285, 860, "fake", "red", G); word(835, 860, "real", "blue", G); [[285, 365, 285, 580, RED], [400, 640, 700, 370, INK], [835, 585, 835, 368, BLUE]].forEach(([a, b, c, d, col]) => add("path", { d: arrow(a, b, c, d, 12), fill: col }, G));
const B = add("g", {}), Z = plain({ x: [-3, 3], y: [0, 6], box: [130, 80, 860, 460], parent: B }), O = plain({ x: [-3, 3], y: [0, 4], box: [130, 640, 860, 300], parent: B }), iv = pen(INK, 9, B), ib = disc(RED, 21, B), ov = pen(GOLD, 9, B), od = disc(GOLD, 21, B), dr = pen(GOLD, 5, B, { "stroke-dasharray": "3 13" }); word(130, 45, "inside: train", "sm q", B, "start"); word(130, 625, "outside: the score", "sm q", B, "start"); add("line", { x1: 120, x2: 1000, y1: 950, y2: 950, stroke: INK, "stroke-width": 4 }, B); word(560, 1015, "the setting", "sm q", B);
const inner = (x, s) => 0.75 * (x - s * 0.8) ** 2 + 0.7 + 0.12 * s * s, score = (s) => 0.6 + 0.33 * (s - 0.9) ** 2 + 0.2 * Math.sin(2 * s);
lesson((t) => {
  const q = t > at("quiz-0.35"), so = q ? go("quiz-0.1", 0.4) : 1 - go("game-0.3", 0.3), a = -35 + 18 * Math.sin(0.3 * t); S.view(so, { a, p: 32, s: 215 }); ax(so); const r = q ? go("answer", 1) : go("play:red", 0.8), b = q ? go("answer", 1) : go("play:blue", 0.8); set(cx, { d: so ? S.curve((u) => [u, 0], -1.4 * r - 1e-3, 1.4 * r) : "", o: so * (r ? 1 : 0) }); set(cy, { d: so ? S.curve((u) => [0, u], -1.4 * b - 1e-3, 1.4 * b) : "", o: so * (b ? 1 : 0) });
  const e = q ? go("answer", 1.6) : go("bal:come-0.3", 1.8), w = (1 - e) * 1, bx = w * (0.85 + 0.12 * Math.sin(1.3 * t)), by = -w * (0.75 + 0.12 * Math.cos(1.1 * t)); put(sb, S.pt(bx, by), so);
  set(A, { o: show("game-0.1", "gan-0.3") }); const lk = t > at("look-0.1"), k = 1 * go("game:steps", 0.7) + 26 * line("spin", at("spin.end") + 1.4 - at("spin")), z = trace(P, out, k); set(p1, { d: z.d, o: lk ? 0 : 1 }); const m = lk ? go("look:real", 0.8) + 33 * line("into", at("into.end") + 1.3 - at("into")) : 0, y = trace(P, inn, m); set(p2, { d: y.d, o: lk ? 1 : 0 }); put(hd, lk ? y.head : z.head);
  const pts = lk ? inn : out, n = lk ? m : k; dots.forEach((d, i) => { pts[i] && n >= i ? put(d, [P.X(pts[i][0]), P.Y(pts[i][1])], 0.8) : set(d, { o: 0 }); });
  const g1 = lk ? 0 : show("game:red", "spin", 0.3), g2 = lk ? 0 : show("game:blue", "spin", 0.3), s0 = [P.X(1.4), P.Y(0.4)]; set(ar, { d: arrow(s0[0], s0[1], s0[0] - 120 * g1, s0[1], 14), o: g1 }); set(ab, { d: arrow(s0[0], s0[1], s0[0], s0[1] - 160 * g2, 14), o: g2 });
  const u = go("look:trial", 0.7), v = go("look:real", 0.8), lo = lk ? 1 - go("into", 0.3) : 0, i0 = inn[0], tt = [i0[0] - hh * i0[1], i0[1] + hh * i0[0]]; set(tr, { d: P.vec(i0[0], i0[1], i0[0] + (tt[0] - i0[0]) * u, i0[1] + (tt[1] - i0[1]) * u, 15), o: u ? lo : 0 }); set(re, { d: P.vec(i0[0], i0[1], i0[0] + (inn[1][0] - i0[0]) * v, i0[1] + (inn[1][1] - i0[1]) * v, 15), o: v ? lo : 0 });
  const go3 = show("gan-0.1", "nest-0.3"); set(G, { o: go3 }); if (go3) { fake(1 - 0.85 * line("gan:one", at("gan.end") + 0.5 - at("gan:one"))); real(0.03); }
  set(B, { o: show("nest-0.1", "quiz-0.4") }); const tc = at("outer"), s = t < tc ? -2.2 : -2.2 + 4.8 * line("outer", at("outer.end") + 0.9 - tc), xb = s * 0.8 + (t < tc ? 1.5 * (1 - go("nest:trained", 1)) : 0); iv.setAttribute("d", Z.path((x) => inner(x, s), -3, 3)); put(ib, [Z.X(xb), Z.Y(inner(xb, s)) - 21], go("nest:inside#2")); put(od, [O.X(s), 950], go("nest:outside")); set(ov, { d: O.path(score, -2.2, s), o: t > tc ? 1 : 0 }); set(dr, { d: `M${O.X(s)} 950V${O.Y(score(s))}`, o: go("outer", 0.3) });
});''')
