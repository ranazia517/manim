"""Module 6, Multivariable and matrix calculus: words and pictures of its twelve lessons."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from build import *

CAL = "OpenStax, Calculus Volume 3 (free): https://openstax.org/details/books/calculus-volume-3"
MCD = "Parr and Howard, The Matrix Calculus You Need For Deep Learning: https://arxiv.org/abs/1802.01528"
ADS = "Baydin et al., Automatic Differentiation in Machine Learning, a Survey: https://arxiv.org/abs/1502.05767"

script("6.1-functions-as-landscapes", title="Functions as landscapes", yt="Functions Are Landscapes: Surfaces and Contour Maps | ML Math 6.1",
 about="A function with two inputs is a landscape: two numbers say where you stand, and the function says how high you are. This lesson slices a landscape at equal heights to make a contour map, shows how to read steep and flat ground from it, and explains why people picture training a model as a walk downhill.",
 learn=["How a function of two variables becomes a surface", "How slicing a surface gives a contour map", "How to read steepness, peaks and pits from contour lines", "What a loss landscape is"],
 refs=[CAL + " (section 4.1)", MML + " (chapter 7, gradient descent on a contour plot)"], tags=["multivariable functions", "contour map", "level curves", "loss landscape"],
 lines=[
 ("land","Stand anywhere on this island. Two numbers say where you are: how far east, and how far north.",.5,"Two inputs, one height"),
 ("high","A third number says how high you are. Two inputs, one output.",.6),
 ("name","So a function of two variables is a landscape. We write f of x and y.",.8),
 ("cut","Paper is flat. So how do you draw a mountain? Slice it at one height, and mark the edge of the slice.",.7,"From mountain to map"),
 ("more","Slice again at every height, then look straight down. You get a contour map.",1.2),
 ("walk","Walk along one line, and you stay at the same height.",.8,"Reading the map"),
 ("steep","Where the lines crowd together, the ground is steep. Where they spread out, it is nearly flat.",.8),
 ("rings","Closed rings mean a peak, or a pit. The numbers tell you which.",.8),
 ("loss","In machine learning, east and north are two knobs, and height is the error. Training is a walk to low ground.",.8,"The loss landscape"),
 ("many","Real models have millions of knobs. Nobody can picture that, but the same words still work: height, slope, valley.",.8),
 ("quiz","Your turn. The function is x squared plus y squared. What shape is the contour at height four?",4,"Your turn"),
 ("answer","A circle of radius two. Every point on it is two steps from the centre.",.8),
 ("end","Two inputs make a landscape. Contours draw it on flat paper.",1)])
script("6.2-partial-derivatives-gradient", title="Partial derivatives and the gradient", yt="Partial Derivatives and the Gradient, Visually | ML Math 6.2",
 about="How steep is a hillside? It depends which way you walk. Partial derivatives ask the question one direction at a time, and the gradient collects the answers in a single vector. This lesson finds both by slicing a surface, computes them for a small formula, and shows what they mean for training a model.",
 learn=["Why a slope on a surface needs a direction", "How to compute a partial derivative by holding the other inputs still", "What the gradient is, and how to write it", "What one partial derivative means for one weight of a model"],
 refs=[MML + " (section 5.2)", CAL + " (sections 4.3 and 4.6)"], tags=["partial derivatives", "gradient", "multivariable calculus", "nabla"],
 lines=[
 ("two","On a landscape, how steep is it? That depends on which way you walk.",.5,"Which way?"),
 ("east","So ask two easy questions. First, walk only east, and keep y still.",.5),
 ("slice","That cuts the landscape along one curve, and a curve has an ordinary slope. This is the partial derivative in x.",.8,"One direction at a time"),
 ("north","Now keep x still, and walk only north. Another curve, another slope. That is the partial derivative in y.",.8),
 ("calc","Let us compute them. f is x squared, plus x times y. For the x slope, treat y as a plain number. You get two x plus y.",.8,"Computing them"),
 ("calcy","For the y slope, treat x as the plain number. x squared does not change, so you get just x.",.8),
 ("put","At the point one, one, the slopes are three and one.",.6),
 ("grad","Stack the two slopes into one vector, and you have the gradient. Its symbol is an upside down triangle.",.8,"The gradient"),
 ("field","Every point has its own gradient. Together they make a field of arrows, and each one points uphill.",.9),
 ("ml","In training, each knob gets one partial derivative. It says how the error changes if you turn that knob alone.",.9,"Why ML cares"),
 ("quiz","Your turn. f is x times y. What is its gradient at two, five?",4,"Your turn"),
 ("answer","The x slope is y, so five. The y slope is x, so two.",.9),
 ("end","One slope for each input. Stack them, and that is the gradient.",1)])
script("6.3-directional-derivatives", title="Directional derivatives", yt="Why the Gradient Points Uphill | ML Math 6.3",
 about="You know the slope going east and the slope going north. What about every other direction? One dot product answers it. This lesson turns a walker right round on a hillside, watches the slope rise and fall like a cosine, and shows why the gradient is the steepest way up and why gradient descent goes the opposite way.",
 learn=["How to find the slope in any direction with a dot product", "Why the gradient is the steepest way up, and its length is that slope", "Why the gradient is at right angles to contour lines", "Why gradient descent follows minus the gradient"],
 refs=[CAL + " (section 4.6)", MML + " (sections 5.2 and 7.1)"], tags=["directional derivative", "gradient", "steepest ascent", "gradient descent"],
 lines=[
 ("hill","You are on a hillside. Go one step east, and you climb three. Go one step north, and you climb four.",.5,"East and north"),
 ("ask","What if you go in some other direction?",.6),
 ("zoom","Zoom in far enough, and any smooth hill looks like a flat ramp. Its contour lines are straight.",.8,"Zoom in to a ramp"),
 ("split","Any step is a bit of east and a bit of north. So the climb is three times the first, plus four times the second.",.8),
 ("dot","That is a dot product: the gradient, with your direction. It is called the directional derivative.",.8,"The slope in any direction"),
 ("ex","Face north east, and each part is about zero point seven. The slope is just under five.",.8),
 ("turn","Now turn slowly, all the way round, and watch the slope rise and fall.",3.6),
 ("best","It is largest when you face along the gradient. There it is five, the length of the gradient itself.",.8,"Why the gradient points uphill"),
 ("why","That is because a dot product depends on the cosine of the angle, and a cosine is never more than one.",.8),
 ("zero","Make a quarter turn, and the slope is zero. You are walking along a contour line.",.8),
 ("down","Turn right round, and you go down as steeply as you can. Gradient descent takes exactly this direction.",.9),
 ("quiz","Your turn. The gradient is six, eight. How steep is the steepest way up?",4,"Your turn"),
 ("answer","Ten. Six squared plus eight squared is a hundred, and its root is ten.",.8),
 ("end","The gradient points straight uphill. Its length says how steep that is.",1)])
script("6.4-the-jacobian", title="The Jacobian", yt="The Jacobian: Every Curve Is a Matrix Up Close | ML Math 6.4",
 about="A function that takes in several numbers and gives out several numbers can bend the whole plane. Up close, though, it acts like a matrix. That matrix is the Jacobian. This lesson bends a grid, zooms in until the bend is gone, and reads off the Jacobian column by column.",
 learn=["How a function of two inputs and two outputs moves the plane", "Why a smooth function looks like a matrix up close", "How to build the Jacobian from small nudges or partial derivatives", "How to read its shape: rows are outputs, columns are inputs"],
 refs=[MML + " (section 5.3)", MCD], tags=["jacobian matrix", "vector valued functions", "local linear map", "backpropagation math"],
 lines=[
 ("in","This machine takes in two numbers and gives out two numbers. So it moves every point somewhere new.",.6,"Bending the plane"),
 ("warp","The first output is x squared. The second is x plus y. Watch the grid.",2),
 ("bent","The lines bend, so no single matrix can describe the whole thing.",.7),
 ("zoom","But follow one tiny square near the point one, one, and zoom in on where it lands.",.7,"Zoom in"),
 ("para","Up close, the bend is almost gone. The square has become a parallelogram, just as a matrix would make it.",.9),
 ("cols","Which matrix? Nudge the inputs. A small step in x moves the outputs by two parts and one part. A small step in y moves them by zero and one.",.9,"Finding the matrix"),
 ("jac","Those are the columns. This is the Jacobian at the point one, one.",.8),
 ("entries","Each entry is a partial derivative: one output against one input. Rows are outputs. Columns are inputs.",.9,"Reading it"),
 ("use","Multiply it by a small change going in, and you get the small change coming out, very nearly.",.9),
 ("ml","Every layer of a neural network has a Jacobian. Backpropagation chains them together.",.9,"Why ML cares"),
 ("quiz","Your turn. A machine has three inputs and two outputs. What shape is its Jacobian?",4,"Your turn"),
 ("answer","Two rows and three columns. One row for each output.",.8),
 ("end","Up close, every smooth function is a matrix. That matrix is the Jacobian.",1)])
script("6.5-chain-rule-computation-graphs", title="The multivariable chain rule and computation graphs", yt="Backpropagation From Scratch: The Chain Rule on a Graph | ML Math 6.5",
 about="Draw a calculation as boxes and arrows, and the chain rule becomes a walk: multiply the slopes along each path, and add the paths together. This lesson finds how a tiny model's loss depends on its weight, using nothing harder than multiplication, and arrives at backpropagation.",
 learn=["How to draw a calculation as a computation graph", "The local slope of each small step", "How to multiply slopes backwards from the loss to a weight", "Why paths add when a value is used twice"],
 refs=[MML + " (section 5.6)", GBC + " (section 6.5)", CAL + " (section 4.5)"], tags=["backpropagation", "chain rule", "computation graph", "neural network math"],
 lines=[
 ("graph","Here is a tiny model. Multiply an input by a weight, add a bias, and compare the result with a target.",.6,"A tiny model"),
 ("fwd","Run it forwards. Two times three is six. Add one: seven. The target is five, so it misses by two. Squared, the loss is four.",.8),
 ("ask","Now the question behind all training. If the weight grows a little, what happens to the loss?",.8,"The question"),
 ("local","Each step only needs its own small slope. Squaring two has slope four. Subtracting and adding have slope one. Multiplying by three has slope three.",.8,"Slopes, step by step"),
 ("back","Start at the loss and walk back, multiplying as you go. Four, four, four. Then four times three is twelve.",.8),
 ("so","So the loss rises twelve times as fast as the weight. And the bias got its answer on the way: four.",.9),
 ("fork","One more rule. What if a value is used twice? Here x is three. It goes into a, and into b, and f multiplies them.",.8,"When paths split"),
 ("paths","Along the top path, the slopes multiply to eighteen. Along the bottom path, thirty six.",.7),
 ("add","Paths add. Together, fifty four.",.8),
 ("rule","Multiply along each path, then add the paths. That is the multivariable chain rule.",.8),
 ("bp","On a neural network, this walk backwards is called backpropagation.",.8,"Backpropagation"),
 ("quiz","Your turn. A slope of four comes back to a multiply step, where the input is five. What is the slope for the weight?",4,"Your turn"),
 ("answer","Four times five. Twenty.",.8),
 ("end","Multiply along paths. Add across paths. Start from the loss.",1)])
script("6.6-the-hessian", title="The Hessian and curvature in many directions", yt="The Hessian: Valleys, Peaks and Saddles | ML Math 6.6",
 about="On a curve, one number says how it bends. On a landscape, the bend depends on the direction. The Hessian is a small matrix that holds all of those bends at once. This lesson turns a slice through a bowl, finds the gentlest and sharpest curvature as eigenvalues, and uses their signs to tell valleys, peaks and saddles apart.",
 learn=["Why curvature on a surface depends on direction", "What the four entries of a two by two Hessian mean", "How eigenvalues give the gentlest and sharpest curvature", "How signs tell a valley from a peak or a saddle"],
 refs=[MML + " (section 5.7)", GBC + " (section 4.3.1)", CAL + " (section 4.7)", "Dauphin et al., Identifying and attacking the saddle point problem: https://arxiv.org/abs/1406.2572"], tags=["hessian matrix", "saddle point", "curvature", "second derivative test"],
 lines=[
 ("one","On a curve, the second derivative says how it bends. On a landscape, the bend depends on where you cut.",.6,"Bending depends on direction"),
 ("slice","Slice this bowl one way, and it bends sharply. Slice it the other way, and it bends more gently.",.8),
 ("four","To capture that, take each slope, and differentiate it again in each direction. Two slopes, two directions, four numbers.",.7,"Four second derivatives"),
 ("hess","This square of second derivatives is the Hessian. For our bowl it is three, one, one, three.",.7),
 ("match","The two corners match. For smooth functions, it does not matter which direction you differentiate first.",.8),
 ("dir","To get the curvature in one direction, put that direction on both sides of the matrix.",.8,"Curvature in any direction"),
 ("spin","Turn the slice right round. The curvature swings between two and four.",3),
 ("eig","Those extremes are the eigenvalues of the Hessian, and the directions are its eigenvectors.",.9),
 ("signs","Where the ground is level, the signs tell you what you stand on. All positive: a valley. All negative: a peak.",.8,"Valley, peak or saddle"),
 ("saddle","One of each: a saddle. Up one way, down the other.",.9),
 ("ml","With thousands of knobs, there are thousands of directions, and level ground is far more likely to be a saddle than a valley.",.9),
 ("quiz","Your turn. The ground is level, and the eigenvalues are five and minus one. What is it?",4,"Your turn"),
 ("answer","A saddle. It curves up in one direction, and down in the other.",.8),
 ("end","The Hessian holds the curvature in every direction at once.",1)])
script("6.7-multivariable-taylor", title="Multivariable Taylor expansion", yt="Taylor Expansion in Many Dimensions, Visually | ML Math 6.7",
 about="A complicated surface can be copied, near one point, by something simple: first a flat floor, then a tilted plane, then a bent sheet. The gradient sets the tilt and the Hessian sets the bend. This lesson builds the three copies, tests them with numbers, and shows which one gradient descent and Newton's method rely on.",
 learn=["How to copy a surface near a point", "What the gradient and Hessian terms do", "How accurate each copy is on a real example", "The link to gradient descent and Newton's method"],
 refs=[MML + " (section 5.8)", GBC + " (sections 4.3 and 4.3.1)", CAL + " (section 4.4)"], tags=["taylor series", "tangent plane", "newton's method", "quadratic approximation"],
 lines=[
 ("hard","Here is a complicated surface. Suppose you only care about what happens near this one point.",.6,"Copying a surface"),
 ("floor","The simplest copy is a flat floor at the right height. It is only right at the point itself.",.8),
 ("plane","Better, tilt it to match the slopes. That is the tangent plane, and the gradient sets the tilt.",.8,"Tilt it, then bend it"),
 ("bend","Better still, bend it. Now it matches the curvature too, and the Hessian sets the bend.",.9),
 ("form","So we have the height, plus the gradient times the step, plus half of step, Hessian, step.",.9,"The formula"),
 ("num","Test it. The function is e to the x, times the cosine of y. From the origin, step zero point two in x, and zero point one in y.",.7,"Testing it"),
 ("floors","The flat floor says one.",.3),
 ("planes","The tangent plane says one point two.",.3),
 ("bends","The bent copy says one point two one five. The truth is one point two one five three.",.9),
 ("far","Step far away, though, and the copy drifts off. It is a local map, not the whole country.",.9),
 ("ml","Gradient descent trusts the plane for one small step. Newton's method trusts the bent copy, and jumps to where that is level.",.9,"Why ML cares"),
 ("quiz","Your turn. The height is ten, the gradient is two, minus one, and the step is one, one. What does the plane say?",4.5,"Your turn"),
 ("answer","Ten, plus two, minus one. Eleven.",.8),
 ("end","Height, then slope, then curvature. Each term makes a better local copy.",1)])
script("6.8-matrix-calculus", title="Matrix calculus", yt="Matrix Calculus Without the Pain | ML Math 6.8",
 about="A model may have thousands of weights, so nobody writes their derivatives one by one. Matrix calculus handles whole vectors and matrices at once. This lesson builds the three gradients that machine learning uses most, uses shapes to check them, and clears up the row or column confusion between books.",
 learn=["The gradient of a dot product", "Why a gradient has the same shape as its input", "The gradient of a quadratic form", "The gradient of the least squares error, and how shapes check it", "What layout conventions are"],
 refs=[MCD, MML + " (sections 5.4, 5.5 and 9.2)", "Petersen and Pedersen, The Matrix Cookbook: https://www.math.uwaterloo.ca/~hwolkowi/matrixcookbook.pdf"], tags=["matrix calculus", "least squares gradient", "matrix derivatives", "numerator layout"],
 lines=[
 ("many","A model can have thousands of weights. Finding their slopes one by one is hopeless, so we differentiate whole vectors at once.",.7,"Whole vectors at once"),
 ("first","Start small. a dot x is two x one, plus five x two. The slopes are two and five. So the gradient is just a.",.9),
 ("shape","Look at its shape. There is one slope for each input, so the gradient has the same shape as the input.",.8,"Shapes match"),
 ("grid","That is true for a matrix too. A grid of weights gets a grid of slopes.",.9),
 ("quad","Next, x transpose A x. It is the matrix version of a x squared. If A is symmetric, the gradient is two A x.",.9,"The quadratic form"),
 ("ls","Now the big one. X holds the data, w the weights, and y the targets. The error is the squared length of the miss, r.",.8,"Least squares"),
 ("res","Its gradient is two, X transpose, r.",.7),
 ("check","Do the shapes fit? X is five by two, and r has five numbers. To get back to two slopes, X has to lie on its side.",1),
 ("layout","One warning. Some books write a gradient as a column, others as a row. The numbers are the same.",.7,"Layout conventions"),
 ("tip","These are called layout conventions. If a formula looks flipped, check which one the book uses.",.9),
 ("quiz","Your turn. W has three rows and four columns, and the loss is one number. What shape is the gradient for W?",4,"Your turn"),
 ("answer","Three rows and four columns. One slope for each weight.",.8),
 ("end","Differentiate whole vectors at once, and let the shapes check your work.",1)])
script("6.9-automatic-differentiation", title="Automatic differentiation", yt="How Computers Find Derivatives: Forward vs Reverse Mode | ML Math 6.9",
 about="PyTorch, JAX and TensorFlow all find exact derivatives without guessing and without a giant formula. They break a program into small steps and apply the chain rule to each one. This lesson runs the same small calculation in forward mode and in reverse mode, and shows why training a network goes backwards.",
 learn=["How automatic differentiation records a calculation", "Forward mode: one pass for each input", "Reverse mode: one pass for each output", "Why neural networks use reverse mode, and what it costs in memory"],
 refs=[ADS, MML + " (section 5.6.2)", "PyTorch, A Gentle Introduction to torch.autograd: https://docs.pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html"], tags=["automatic differentiation", "autograd", "reverse mode", "forward mode"],
 lines=[
 ("how","How does a computer find a derivative? Not by guessing with tiny steps, and not by writing one enormous formula.",.6,"Small steps"),
 ("steps","It records the calculation as small steps. Here, a is x times y, b is x squared, and f adds them.",.7),
 ("vals","With x at three and y at two, a is six, b is nine, and f is fifteen.",.8),
 ("fwd","Forward mode sends slopes along with the values. To ask about x, give x a slope of one, and y a slope of zero.",.6,"Forward mode"),
 ("fwdb","Then a changes at rate two, b at rate six, and f at rate eight.",.7),
 ("again","That only answers for x. For y, run it all again. This time you get three.",.9),
 ("rev","Reverse mode starts at the other end. Give f a slope of one, and pass it back. a gets one, and b gets one.",.6,"Reverse mode"),
 ("revb","Then x collects two from a and six from b. Eight. And y gets three. Both answers in one pass.",.9),
 ("cost","So forward mode needs one pass for each input. Reverse mode needs one for each output.",.8,"Which one to use"),
 ("ml","A network has millions of weights going in, and one loss coming out. So we go backwards, once. That is backpropagation.",.8),
 ("price","The price is memory. It has to keep the values from the way forward.",.9),
 ("quiz","Your turn. One input, and a thousand outputs. Which mode?",3.5,"Your turn"),
 ("answer","Forward. One input means one pass.",.8),
 ("end","Same chain rule, two directions. Many inputs and one loss: go backwards.",1)])
script("6.10-multiple-integrals", title="Multiple integrals and change of variables", yt="Double Integrals and the Jacobian Determinant | ML Math 6.10",
 about="One integral adds strips to get an area. Two add columns to get a volume. This lesson builds a volume out of columns, then switches to polar coordinates, where the tiles are no longer the same size. The factor that repairs this is the Jacobian determinant, and it also powers a family of generative models.",
 learn=["A double integral as a sum of thin columns", "How to do it one direction at a time", "Why polar coordinates need an extra r", "The Jacobian determinant as an area stretch", "Where normalizing flows use it"],
 refs=[CAL + " (sections 5.1, 5.3 and 5.7)", MML + " (section 6.7.2)", "Dinh et al., Density estimation using Real NVP: https://arxiv.org/abs/1605.08803"], tags=["double integral", "polar coordinates", "jacobian determinant", "change of variables"],
 lines=[
 ("vol","One integral adds thin strips to get an area. Two integrals add thin columns to get a volume.",.6,"Adding columns"),
 ("cols","Cover the floor with tiles. On each tile stands a column, as tall as the function. Add them all.",.8),
 ("fine","Make the tiles smaller, and the total closes in on the true volume. Here, that is three.",1),
 ("order","On paper, go one direction at a time. First add up along y, then along x.",1.2),
 ("change","Sometimes square tiles are a poor fit. For a circle, use distance and angle instead.",.8,"Changing variables"),
 ("tiles","But look at these tiles. Near the centre they are tiny, and further out they are wide.",.8),
 ("grow","A tile twice as far out is twice as wide. So each tile has to count r times.",.9),
 ("jac","Where does that r come from? It is the determinant of the Jacobian. It says how much area gets stretched.",.9,"The Jacobian determinant"),
 ("disk","Check it on a circle of radius two. Add up r over the whole circle, and you get four pi. That is the right area.",.9),
 ("ml","Some models that generate images bend simple noise into complicated shapes. This same factor keeps the total probability at one.",.9,"Why ML cares"),
 ("quiz","Your turn. New variables make every tile twice as wide and three times as tall. What is the factor?",4,"Your turn"),
 ("answer","Six. Two times three is the determinant.",.8),
 ("end","Change the variables, and pay the stretch: the Jacobian determinant.",1)])
script("6.11-divergence-and-laplacian", title="Vector fields, divergence and the Laplacian", yt="Divergence and the Laplacian, Visually | ML Math 6.11",
 about="Put an arrow at every point and you have a vector field. Divergence asks whether more flows out of a small circle than into it. Apply that question to a gradient field and you get the Laplacian, which compares a point with its surroundings. This lesson shows both with moving dust, a cooling hot spot, and a link to diffusion models.",
 learn=["What a vector field is", "Divergence: sources, sinks and pure rotation", "How to compute divergence from two slopes", "The Laplacian as the divergence of the gradient", "How it describes spreading heat"],
 refs=[CAL + " (sections 6.1 and 6.5)", "Song et al., Score-Based Generative Modeling through Stochastic Differential Equations: https://arxiv.org/abs/2011.13456"], tags=["vector fields", "divergence", "laplacian", "diffusion models math"],
 lines=[
 ("field","Put an arrow at every point, and you have a vector field. Wind is one. The gradient is another.",.6,"Vector fields"),
 ("dust","Now drop in some dust, and let it follow the arrows.",1.2),
 ("ring","Draw a small circle, and ask one question. Does more flow out than in?",.7,"Divergence"),
 ("source","Here the dust spreads out. More leaves than enters, so the divergence is positive.",1.2),
 ("sink","Turn the arrows round, and the dust gathers. The divergence is negative.",1.2),
 ("spin","And here it only goes round. Whatever leaves also comes back in. The divergence is zero.",1.2),
 ("calc","To compute it, add two slopes: how the x part changes along x, and how the y part changes along y. For the field x, y, that is one plus one. Two.",.9,"Computing it"),
 ("lap","Now take a landscape, find its gradient, and take the divergence of that. This is the Laplacian.",.8,"The Laplacian"),
 ("mean","It compares a point with its surroundings. At the bottom of a pit it is positive. On top of a peak it is negative.",.9),
 ("heat","Heat obeys it. A hot spot is a peak, so it cools, and the heat spreads out until it is even.",1.2),
 ("ml","Diffusion models learn a vector field that carries noise back towards a picture.",.9,"Why ML cares"),
 ("quiz","Your turn. The field is three x, minus y. What is its divergence?",4,"Your turn"),
 ("answer","Three, minus one. Two. More flows out than in.",.8),
 ("end","Divergence is what flows out. The Laplacian is the divergence of the gradient.",1)])
script("6.12-implicit-differentiation", title="Implicit differentiation and the implicit function theorem", yt="Implicit Differentiation: Slopes Without a Formula | ML Math 6.12",
 about="A circle has a slope at almost every point, but no single formula of the form y equals something. Implicit differentiation finds the slope straight from the equation. This lesson does it with one small step along a circle, shows exactly where it breaks, and explains the implicit function theorem and its use in machine learning.",
 learn=["How to find a slope from an equation that is not solved for y", "Why the curve runs at right angles to the gradient", "Where the method fails", "What the implicit function theorem promises", "How ML differentiates through the solution of an equation"],
 refs=[CAL + " (section 4.5, implicit differentiation)", "Blondel et al., Efficient and Modular Implicit Differentiation: https://arxiv.org/abs/2105.15183", "Bai, Kolter and Koltun, Deep Equilibrium Models: https://arxiv.org/abs/1909.01377"], tags=["implicit differentiation", "implicit function theorem", "deep equilibrium models", "calculus"],
 lines=[
 ("circ","Here are all the points where x squared plus y squared is twenty five. They make a circle.",.5,"A curve without a formula"),
 ("notf","One x can have two values of y, so y is not a function of x. Yet at three, four, the curve clearly has a slope.",.8),
 ("idea","The trick is to walk along the curve. The left side has to stay at twenty five, so its change is zero.",.8,"Keep the equation true"),
 ("step","A tiny step changes x squared by two x d x, and y squared by two y d y. Together, zero.",.9),
 ("solve","At three, four, that is six d x plus eight d y equals zero. So the slope is minus three quarters.",.9),
 ("see","You can see why. The gradient is six, eight, and it points straight out. The curve runs at a right angle to it.",.9,"What the picture says"),
 ("rule","In general, the slope is minus the x partial, over the y partial.",.9),
 ("fail","But at five, zero, the y partial is zero. The curve is vertical there, and y is not a function of x.",.9,"The implicit function theorem"),
 ("ift","The implicit function theorem turns this into a promise. Smooth equation, y partial not zero? Then near that point, y is a function of x, with this slope.",.9),
 ("ml","Some models give their answer as the solution of an equation. This lets us train them without storing every step of the solver.",.9,"Why ML cares"),
 ("quiz","Your turn. x times y equals twelve. What is the slope at three, four?",4.5,"Your turn"),
 ("answer","Minus y over x. Minus four thirds.",.9),
 ("end","You do not need a formula for y. Only an equation that stays true.",1)])

# Fractions of partial derivatives, and small matrices, for the right column.
lim = lambda hi, lo: f'∫<span style="display:inline-flex;flex-direction:column;justify-content:space-between;height:2.9em;vertical-align:middle;font-size:.42em;line-height:1;margin:0 .35em 0 .05em"><span style="padding-left:.45em">{hi}</span><span>{lo}</span></span>'
par = lambda a, b: frac(f"∂{a}", f"∂{b}")
mat = lambda *rows: ("<span style='display:inline-grid;grid-template-columns:repeat(%d,auto);column-gap:36px;row-gap:10px;vertical-align:middle;text-align:center;line-height:1.1;"
                     "border:solid;border-width:0 6px;border-radius:22px;padding:0 22px'>" % len(rows[0]) + "".join(f"<span>{c}</span>" for r in rows for c in r) + "</span>")
i_ = lambda s: f"<i>{s}</i>"
red, blue, shade = (lambda c: lambda s: f"<span class='{c}'>{s}</span>")("red"), (lambda c: lambda s: f"<span class='{c}'>{s}</span>")("blue"), (lambda c: lambda s: f"<span class='{c}'>{s}</span>")("shade")

# Landscapes: a surface seen from the south, drawn back to front, that can be
# tipped up until it is a map. `a` is the turn and `p` the tilt, in degrees.
SURF = r'''
const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b", SOFT = "#d9d1c0";
const blend = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
const surface = ({ f, r: [x0, x1, y0, y1], z: [lo, hi], n = 30, k = 1, cx = 560, cy = 560, parent = "art", sea = null, low = [246, 236, 212], high = [226, 164, 19] }) => {
  const g = add("g", {}, parent), S = { g, f, a: -35, p: 35, s: 150 }, xm = (x0 + x1) / 2, ym = (y0 + y1) / 2, zm = (lo + hi) / 2, quads = [];
  const px = (i) => x0 + ((x1 - x0) * i) / n, py = (j) => y0 + ((y1 - y0) * j) / n;
  for (let j = n - 1; j >= 0; j--) for (let i = 0; i < n; i++) quads.push([i, j, add("path", { stroke: INK, "stroke-opacity": 0.16, "stroke-width": 1.5, "stroke-linejoin": "round" }, g)]);
  const paint = () => quads.forEach(([i, j, e]) => {
    const h = [S.f(px(i), py(j)), S.f(px(i + 1), py(j)), S.f(px(i + 1), py(j + 1)), S.f(px(i), py(j + 1))], z = (h[0] + h[1] + h[2] + h[3]) / 4;
    const dx = ((h[1] + h[2] - h[0] - h[3]) / 2 / (px(1) - px(0))) * k, dy = ((h[2] + h[3] - h[0] - h[1]) / 2 / (py(1) - py(0))) * k, lit = (0.55 * dx - 0.35 * dy + 0.76) / Math.hypot(dx, dy, 1);
    const c = blend(sea === null ? low : [203, 217, 226], blend(low, high, clamp((z - lo) / (hi - lo))), sea === null ? 1 : clamp((z - sea) / 0.09 + 0.5));
    e.setAttribute("fill", `rgb(${c.map((v) => Math.round(v * clamp(0.84 + 0.2 * lit))).join()})`);
  });
  S.pt = (x, y, z = S.f(x, y)) => {
    const c = Math.cos(S.a * R), s = Math.sin(S.a * R), X = (x - xm) * c - (y - ym) * s, Y = (x - xm) * s + (y - ym) * c;
    return [cx + S.s * X, cy - S.s * (Y * Math.sin(S.p * R) + (z - zm) * k * Math.cos(S.p * R))];
  };
  // Can this point be seen, or does the surface stand in front of it?
  S.seen = (x, y, z = S.f(x, y)) => {
    const c = Math.cos(S.p * R), dx = -c * Math.sin(S.a * R), dy = -c * Math.cos(S.a * R), dz = Math.sin(S.p * R) / k, e = (hi - lo) * 0.012;
    for (let t = 0.04; t < 9; t += 0.06) {
      const X = x + t * dx, Y = y + t * dy, Z = z + t * dz;
      if (Z > hi || X < x0 || X > x1 || Y < y0 || Y > y1) return true;
      if (S.f(X, Y) > Z + e) return false;
    }
    return true;
  };
  const xy = (p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`;
  S.path = (pts, all) => { let d = "", pen = false; for (const p of pts) { if (!all && !S.seen(...p)) { pen = false; continue; } d += (pen ? "L" : "M") + xy(S.pt(...p)); pen = true; } return d; };
  S.curve = (fn, a, b, m = 80, all) => S.path(Array.from({ length: m + 1 }, (_, i) => fn(a + ((b - a) * i) / m)), all);
  S.level = (v, m = 60) => contour(S.f, [x0, x1, y0, y1], v, m).filter(([p]) => S.seen(p[0], p[1], v)).map(([p, q]) => "M" + xy(S.pt(p[0], p[1], v)) + "L" + xy(S.pt(q[0], q[1], v))).join("");
  let last = "", painted = null;
  S.view = (o, view = {}, version = 0) => {
    Object.assign(S, view); g.style.opacity = o;
    if (o === 0) return;
    if (painted !== version) { painted = version; paint(); }
    const key = [S.a, S.p, S.s, version].join();
    if (key === last) return; last = key;
    const grid = Array.from({ length: n + 1 }, (_, j) => Array.from({ length: n + 1 }, (_, i) => xy(S.pt(px(i), py(j)))));
    quads.forEach(([i, j, e]) => e.setAttribute("d", `M${grid[j][i]}L${grid[j][i + 1]}L${grid[j + 1][i + 1]}L${grid[j + 1][i]}Z`));
  };
  // Arrows and names for the two inputs, along the front edges.
  S.axes = (nx, ny, base = lo) => {
    const G = add("g", {}, parent), m = (x1 - x0) * 0.07, it = nx.length === 1 ? { "font-style": "italic" } : {}, e = [0, 1].map(() => add("path", { fill: INK }, G)), t = [nx, ny].map((s) => add("text", { "text-anchor": "middle", class: "q", text: s, ...it }, G));
    return (o) => {
      G.style.opacity = o; if (!o) return;
      const at3 = (x, y) => S.pt(x, y, base), A = at3(x0, y0 - m), B = at3(x1, y0 - m), C = at3(x1 + m, y0), D = at3(x1 + m, y1);
      set(e[0], { d: arrow(...A, ...B, 5) }); set(e[1], { d: arrow(...C, ...D, 5) });
      set(t[0], { x: (A[0] + B[0]) / 2 - (nx.length > 1 ? 70 : 40), y: (A[1] + B[1]) / 2 + 62 }); set(t[1], { x: (C[0] + D[0]) / 2 + (ny.length > 1 ? 96 : 62), y: (C[1] + D[1]) / 2 + 46 });
    };
  };
  return S;
};
// Short pieces of the line where f equals v.
const contour = (f, [x0, x1, y0, y1], v, n = 60) => {
  const out = [], hx = (x1 - x0) / n, hy = (y1 - y0) / n, F = Array.from({ length: n + 1 }, (_, j) => Array.from({ length: n + 1 }, (_, i) => f(x0 + i * hx, y0 + j * hy) - v || 1e-9));
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
    const c = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]], hit = [];
    for (let q = 0; q < 4; q++) { const [a, b] = c[q], [d, e] = c[(q + 1) % 4], u = F[b][a], w = F[e][d]; if (u > 0 !== w > 0) { const t = u / (u - w); hit.push([x0 + (a + (d - a) * t) * hx, y0 + (b + (e - b) * t) * hy]); } }
    for (let q = 0; q + 1 < hit.length; q += 2) out.push([hit[q], hit[q + 1]]);
  }
  return out;
};
const lines = (P, segs) => segs.map(([p, q]) => `M${P.X(p[0]).toFixed(1)} ${P.Y(p[1]).toFixed(1)}L${P.X(q[0]).toFixed(1)} ${P.Y(q[1]).toFixed(1)}`).join("");
const pen = (col, w, parent = "art", more = {}) => add("path", { fill: "none", stroke: col, "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round", ...more }, parent);
const shape = (col, parent = "art") => add("path", { fill: col }, parent);
const word = (x, y, text, cls = "", parent = "art", anchor = "middle") => add("text", { x, y, "text-anchor": anchor, class: cls, text }, parent);
'''

GRAPH = SURF + r'''
// A graph of boxes: [name, x, y, value, moment of the value, slope that comes back, its moment].
const graph = (nodes, edges, r = 56) => {
  const g = add("g", {}), at0 = Object.fromEntries(nodes.map((n) => [n[0], n]));
  const es = edges.map(([a, b, s, m, side = 1, back]) => {
    const [, x1, y1] = at0[a], [, x2, y2] = at0[b], L = Math.hypot(x2 - x1, y2 - y1), c = (x2 - x1) / L, q = (y2 - y1) / L, k = r + 6;
    const plain = add("path", { d: arrow(x1 + c * k, y1 + q * k, x2 - c * k, y2 - q * k, 7), fill: INK }, g);
    const hot = shape(RED, g);
    word((x1 + x2) / 2 + q * 40 * side, (y1 + y2) / 2 - c * 40 * side + 15, s, "shade", g).dataset.m = m;
    return [g.lastChild, m, hot, [x2 - c * k, y2 - q * k, x1 + c * k, y1 + q * k], back, plain];
  });
  const ns = nodes.map(([name, x, y, v, m, s, ms, below]) => {
    add("circle", { cx: x, cy: y, r, fill: INK }, g);
    const val = word(x, y + 19, v, "on", g), n = word(x, below ? y + r + 52 : y - r - 24, name, "q", g); if (name.length === 1) n.setAttribute("font-style", "italic");
    const back = s ? word(x, y + r + (below ? 104 : 52), s, "red", g) : null; return [val, m, back, ms];
  });
  const api = (o) => {
    g.style.opacity = o; if (!o) return;
    es.forEach(([e, m, hot, [x1, y1, x2, y2], back, plain]) => { set(e, { o: go(m) }); if (back) { const k = go(back, 0.45); set(hot, { d: arrow(x1, y1, x1 + (x2 - x1) * k, y1 + (y2 - y1) * k, 13), o: k > 0 ? 1 : 0 }); set(plain, { o: 1 - k }); } });
    ns.forEach(([v, m, b, ms]) => { set(v, { o: go(m) }); if (b) set(b, { o: go(ms) }); });
  };
  api.plain = es.map((e) => e[5]);
  return api;
};
const network = (sizes) => {
const net = add("g", {}), X = (i) => 150 + i * 205, Y = (i, j) => 540 + (j - (sizes[i] - 1) / 2) * 170, wires = [], boxes = [];
sizes.forEach((c, i) => { if (i) for (let a = 0; a < sizes[i - 1]; a++) for (let b = 0; b < c; b++) wires.push([i, add("line", { x1: X(i - 1), y1: Y(i - 1, a), x2: X(i), y2: Y(i, b), "stroke-width": 4 }, net)]); });
sizes.forEach((c, i) => { for (let j = 0; j < c; j++) boxes.push([i, add("rect", { x: X(i) - 38, y: Y(i, j) - 38, width: 76, height: 76, rx: 10 }, net)]); }); word(X(4), 660, "loss", "q", net);
return (o, on) => { set(net, { o }); wires.forEach(([i, e]) => set(e, { stroke: on(i - 0.5) ? RED : SOFT })); boxes.forEach(([i, e]) => set(e, { fill: on(i) ? RED : INK })); };
};
'''

# ---------------------------------------------------------------- 6.1
page("6.1-functions-as-landscapes", "Functions as landscapes", "high-0.3",
 d(330,"mid",f"{red('east')}, {blue('north')}","high","cut-0.3") + d(410,"mid",f"→ {shade('height')}","high:high","cut-0.3") + d(560,"eq",f"{shade('height')} = <i>f</i>(<i>x</i>, <i>y</i>)","name:function","cut-0.3","font-size:80px")
 + d(330,"say","slice at one height","cut:slice","more:straight-0.3") + d(330,"say","contour map","more:contour","steep-0.3") + d(450,"mid q","each line is one height","more:contour+0.8","steep-0.3")
 + d(330,"say",f"{red('close lines')}: steep","steep:crowd","loss-0.3") + d(440,"say",f"{blue('wide gaps')}: flat","steep:spread","loss-0.3") + d(600,"say","rings: a peak or a pit","rings","loss-0.3")
 + d(330,"mid","two knobs: where you are","loss:two","quiz-0.4") + d(420,"mid","error: how high","loss:height","quiz-0.4") + d(560,"say","training walks downhill","loss:training","quiz-0.4")
 + d(790,"mid q","height, slope, valley","many:height","quiz-0.4"),
 [(400,"eq","<i>x</i><sup>2</sup> + <i>y</i><sup>2</sup> = 4")], [(600,"say","a circle of radius 2","answer")],
 "Two inputs make a landscape. Contours draw it flat", "6.2 Partial derivatives and the gradient", SURF + r'''
const hill = (x, y) => 3 * Math.exp(-((x + 0.9) ** 2 + (y + 0.2) ** 2) / 1.1) + 1.9 * Math.exp(-((x - 1.1) ** 2 + (y - 0.8) ** 2) / 0.7), box = [-2.6, 2.6, -2.6, 2.6], top0 = [-0.9, -0.2];
const S = surface({ f: hill, r: box, z: [0, 3.05], sea: 0.1, n: 48, cy: 570 }), axes = S.axes("east", "north");
const levels = [0.5, 1, 1.5, 2, 2.5], rings = levels.map((v) => pen(INK, 4)), slab = add("path", { fill: BLUE, "fill-opacity": 0.13, stroke: BLUE, "stroke-width": 3 });
const post = pen(GOLD, 9), foot = pen(INK, 5, "art", { "stroke-dasharray": "3 13" }), you = add("circle", { r: 18, fill: RED });
// Where the main hill has height v, in direction u from its top.
const ring = (v, u) => { let a = 0, b = 1.75; for (let i = 0; i < 30; i++) { const m = (a + b) / 2; hill(top0[0] + m * Math.cos(u), top0[1] + m * Math.sin(u)) > v ? (a = m) : (b = m); } return [top0[0] + a * Math.cos(u), top0[1] + a * Math.sin(u)]; };
const lens = [[-1.63, -0.72, RED], [1.55, -1.5, BLUE]].map(([x, y, c]) => [x, y, add("circle", { fill: "none", stroke: c, "stroke-width": 9 })]);
const tags = [["1", -2.2, 1], ["2", -2.2, 2]].map(([s, u, v]) => [u, v, word(0, 0, s, "sm")]), peaks = [["3", -0.9, -0.2], ["1.9", 1.1, 0.8]].map(([s, x, y]) => [x, y, word(0, 0, s, "red")]);
// The loss landscape is the island upside down.
const loss = (x, y) => 3.05 - hill(x, y), L2 = surface({ f: loss, r: box, z: [0, 3.05], n: 40, k: 0.62, cy: 540 }), ax2 = L2.axes("knob 1", "knob 2", 3.05), bands = pen(INK, 3), trail = pen(RED, 9), ball = add("circle", { r: 19, fill: RED });
const walk = [[-0.25, 1.75]]; for (let i = 0; i < 400; i++) { const [x, y] = walk.at(-1), h = 1e-4, gx = (loss(x + h, y) - loss(x - h, y)) / 2 / h, gy = (loss(x, y + h) - loss(x, y - h)) / 2 / h; walk.push([x - 0.03 * gx, y - 0.03 * gy]); }
const Q = add("g", {}), P = plane({ x: [-3, 3], y: [-3, 3], parent: Q }), circ = add("circle", { cx: P.X(0), cy: P.Y(0), r: P.X(2) - P.X(0), fill: "none", stroke: RED, "stroke-width": 10, pathLength: 1, "stroke-dasharray": "1 1" }, Q);
for (const v of [-2, 2]) word(P.X(v) + (v < 0 ? -44 : 34), P.Y(0) + 56, fix(v), "sm q", Q);
lesson((t) => {
  const up = go("more:look", 1.8), o = 1 - go("loss-0.4", 0.4);
  S.view(o, { a: -35 + 35 * up, p: 32 + 58 * up, s: 141 + 38 * up }); axes(o * (1 - go("more:look", 0.5)));
  const x = track(-2.1, ["land:east-0.4", 1.4, 0.2], ["high", 1.4, -0.75]), y = track(-2.2, ["land:north-0.2", 1.4, -1.5], ["high", 1.4, -0.3]), first = show(0.3, "cut-0.2"), h = go("high:how", 0.8);
  const base = S.pt(x, y, 0), head = S.pt(x, y);
  set(foot, { d: "M" + S.pt(-2.6, y, 0) + "L" + base + "L" + S.pt(x, -2.6, 0), o: first * go("land:two") }); set(post, { d: `M${base}L${head}`, o: first * h }); set(you, { cx: head[0], cy: head[1], o: first });
  const v0 = track(3.4, ["cut:slice", 1, 1.5]), cut = show("cut:slice-0.2", "more-0.1");
  set(slab, { d: "M" + [[-2.6, -2.6], [2.6, -2.6], [2.6, 2.6], [-2.6, 2.6]].map(([a, b]) => S.pt(a, b, v0)).join("L") + "Z", o: cut });
  levels.forEach((v, i) => { const on = v === 1.5 ? go("cut:mark", 0.5) : go(`more+${0.1 + 0.25 * i}`, 0.3); set(rings[i], { o: on * o, stroke: v === 1.5 && (t < at("more") || (t > at("walk") && t < at("steep"))) ? RED : INK, "stroke-width": v === 1.5 && t < at("more") ? 9 : 4.5 }); if (on * o > 0) rings[i].setAttribute("d", S.level(v)); });
  if (t > at("walk-0.2") && t < at("steep")) { const [a, b] = ring(1.5, 0.9 - 6.2832 * line("walk", at("steep-0.6") - at("walk"))), q = S.pt(a, b); set(you, { cx: q[0], cy: q[1], o: show("walk", "steep-0.3", 0.3) }); }
  lens.forEach(([a, b, e], i) => { const q = S.pt(a, b); set(e, { cx: q[0], cy: q[1], r: 85 * go(i ? "steep:spread" : "steep:crowd", 0.6), o: show(i ? "steep:spread" : "steep:crowd", "rings") }); });
  tags.forEach(([u, v, e]) => { const [a, b] = ring(v, u), q = S.pt(a, b); set(e, { x: q[0], y: q[1] + 15, o: show("rings:numbers", "loss-0.4") }); });
  peaks.forEach(([a, b, e]) => { const q = S.pt(a, b); set(e, { x: q[0], y: q[1] + 17, o: show("rings:peak", "loss-0.4") }); });
  const l = show("loss", "quiz-0.4"); L2.view(l, { a: -35, p: 60, s: 141 }); set(bands, { o: l * 0.6 }); if (l && !bands.getAttribute("d")) bands.setAttribute("d", levels.map((v) => L2.level(3.05 - v)).join("")); ax2(l);
  const m = Math.round(400 * go("loss:training", 4.5)), q = L2.pt(...walk[m]);
  set(trail, { d: l ? L2.path(walk.slice(0, m + 1), true) : "", o: l * go("loss:training", 0.2) }); set(ball, { cx: q[0], cy: q[1], o: l * go("loss:error", 0.3) });
  set(Q, { o: go("quiz", 0.4) }); set(circ, { "stroke-dashoffset": 1 - go("answer", 1.4), o: go("answer", 0.1) });
});''')
# ---------------------------------------------------------------- 6.2
page("6.2-partial-derivatives-gradient", "Partial derivatives and the gradient", "slice-0.3",
 d(300,"say",f"slope going {red('east')}","slice:slope","calc-0.3") + d(400,"eq",red(par("<i>f</i>","<i>x</i>")),"slice:partial","calc-0.3","font-size:72px") + d(610,"say",f"slope going {blue('north')}","north:slope","calc-0.3") + d(710,"eq",blue(par("<i>f</i>","<i>y</i>")),"north:partial","calc-0.3","font-size:72px")
 + d(260,"eq","<i>f</i> = <i>x</i><sup>2</sup> + <i>x</i><i>y</i>","calc:f","ml-0.3") + d(400,"eq",red(par("<i>f</i>","<i>x</i>")+" = 2<i>x</i> + <i>y</i>") + red("<span id='n1'> = 3</span>"),"calc:slope","ml-0.3","font-size:68px") + d(570,"eq",blue(par("<i>f</i>","<i>y</i>")+" = <i>x</i>") + blue("<span id='n2'> = 1</span>"),"calcy","ml-0.3","font-size:68px")
 + d(760,"eq",shade("∇<i>f</i> = ") + mat([red("3")],[blue("1")]),"grad:vector","ml-0.3","font-size:80px")
 + d(330,"say","one partial derivative for each knob","ml","quiz-0.4") + d(560,"mid q","how the error changes if you turn that knob alone","ml:error","quiz-0.4"),
 [(400,"eq","<i>f</i> = <i>x</i><i>y</i> at (2, 5)")], [(620,"eq",shade("∇<i>f</i> = ") + mat([red("5")],[blue("2")]),"answer:five")],
 "One slope for each input. Stack them: the gradient", "6.3 Directional derivatives", SURF + r'''
const f = (x, y) => x * x + x * y, box = [0, 2.4, 0, 2.4], S = surface({ f, r: box, z: [0, 11.52], n: 30, k: 0.16, cx: 545, cy: 545 }), axes = S.axes("x", "y");
const map = pen(INK, 4), ex = pen(RED, 11), ey = pen(BLUE, 11), tx = pen(INK, 7), ty = pen(INK, 7), dot = add("circle", { r: 19, fill: INK });
const field = shape("#805600"), ax = shape(RED), ay = shape(BLUE), ag = shape(GOLD), lx = word(0, 0, "3", "red"), ly = word(0, 0, "1", "blue");
const Q = add("g", {}), P = plane({ x: [0, 7], y: [0, 7], parent: Q }), qm = pen(INK, 4, Q), qx = shape(RED, Q), qy = shape(BLUE, Q), qg = shape(GOLD, Q), qd = add("circle", { cx: P.X(2), cy: P.Y(5), r: 17, fill: INK }, Q);
qm.setAttribute("d", [4, 10, 16, 22, 28].map((v) => lines(P, contour((x, y) => x * y, [0, 7, 0, 7], v))).join(""));
for (const v of [2, 4, 6]) { word(P.X(v), 1058, v, "sm q", Q); }
word(P.X(0) - 30, P.Y(5) + 15, "5", "sm q", Q);
lesson((t) => {
  const up = go("grad-0.2", 1.6), o = 1 - go("quiz-0.4", 0.4);
  S.view(o, { a: -35 + 35 * up, p: 30 + 60 * up, s: 292 + 78 * up }); axes(o * (1 - go("grad-0.2", 0.5)));
  set(map, { o: o * up }); if (up > 0 && o) map.setAttribute("d", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((v) => S.level(v)).join(""));
  const flat = 1 - up, r = track(0, ["east:east", 1.8, 1]), n = go("north:walk", 1.8);
  const wx = t < at("east") ? 1 + 0.55 * Math.cos(1.4 * t) : track(1 + 0.55 * Math.cos(1.4 * at("east")), ["east", 0.5, 0.1], ["east:east", 1.8, 2.3], ["slice:slope-0.4", 0.7, 1]), wy = t < at("east") ? 1 + 0.55 * Math.sin(1.4 * t) : track(1 + 0.55 * Math.sin(1.4 * at("east")), ["east", 0.5, 1], ["north", 0.5, 0.1], ["north:walk", 1.6, 2.3], ["north:slope-0.5", 0.7, 1]);
  const p = S.pt(wx, wy); set(dot, { cx: p[0], cy: p[1], o });
  set(ex, { d: S.curve((x) => [x, 1], 0, 2.4 * r + 1e-3), o: o * flat * (r > 0 ? 1 : 0) }); set(ey, { d: S.curve((y) => [1, y], 0, 2.4 * n + 1e-3), o: o * flat * (n > 0 ? 1 : 0) });
  const a = 0.75 * go("slice:slope", 0.6), b = 0.95 * go("north:slope", 0.6);
  set(tx, { d: S.curve((x) => [x, 1, 2 + 3 * (x - 1)], 1 - a, 1 + a, 1, true), o: o * flat * (a > 0 ? 1 : 0) }); set(ty, { d: S.curve((y) => [1, y, 2 + (y - 1)], 1 - b, 1 + b, 1, true), o: o * flat * (b > 0 ? 1 : 0) });
  $("n1").style.opacity = go("put:three"); $("n2").style.opacity = go("put:one#3");
  const c = S.pt(1, 1), u = 100, g1 = go("grad:two", 0.7), g2 = go("grad:two+0.5", 0.7), g3 = go("grad:gradient", 0.7), m = o * up;
  set(ax, { d: arrow(c[0], c[1], c[0] + 3 * u * g1, c[1], 13), o: m }); set(ay, { d: arrow(c[0], c[1], c[0], c[1] - u * g2, 13), o: m }); set(ag, { d: arrow(c[0], c[1], c[0] + 3 * u * g3, c[1] - u * g3, 15), o: m });
  set(lx, { x: c[0] + 170, y: c[1] + 62, o: m * go("grad:two+0.6") }); set(ly, { x: c[0] - 40, y: c[1] - 50, o: m * go("grad:two+1") });
  let d = ""; const w = line("field", 1.8) * 14; for (let i = 0; i < 7; i++) for (let j = 0; j < 7; j++) { const x = 0.17 + i * 0.343, y = 0.17 + j * 0.343, k = clamp(w - i - j); if (k <= 0 || Math.hypot(x - 1.35, y - 1.1) < 0.5) continue; const q = S.pt(x, y), L = Math.hypot(2 * x + y, x), z = (18 + 10 * L) * k; d += arrow(q[0], q[1], q[0] + (z * (2 * x + y)) / L, q[1] - (z * x) / L, 6); }
  set(field, { d, o: m });
  set(Q, { o: go("quiz", 0.4) }); const k1 = go("answer:five", 0.7), k2 = go("answer:two", 0.7), k3 = go("answer:two+0.6", 0.7), q = [P.X(2), P.Y(5)];
  set(qx, { d: arrow(...q, q[0] + 5 * 75 * k1, q[1], 13) }); set(qy, { d: arrow(...q, q[0], q[1] - 2 * 75 * k2, 13) }); set(qg, { d: arrow(...q, q[0] + 5 * 75 * k3, q[1] - 2 * 75 * k3, 15) });
});''')
# ---------------------------------------------------------------- 6.3
page("6.3-directional-derivatives", "Directional derivatives", "ask-0.2",
 d(330,"say","and any other way?","ask","zoom:flat-0.3") + d(330,"say","up close, a flat ramp","zoom:flat","split:climb-0.3")
 + d(260,"mid",f"climb = {shade('3')} × east + {shade('4')} × north","split:climb","best-0.3","white-space:nowrap;font-size:52px") + d(360,"eq",f"= {shade('∇<i>f</i>')} · {blue('<i>u</i>')}","dot:dot","best-0.3")
 + d(490,"mid q","slope in direction <i>u</i>","ex-0.3","quiz-0.4") + d(545,"big blue","<span id='sl'>5</span>","ex-0.3","quiz-0.4")
 + d(260,"say","steepest: along the gradient","best","zero-0.3") + d(260,"eq",f"slope = 5 cos <i>θ</i>","zero-0.2","down-0.3") + d(370,"mid","along a contour: 0","zero:zero","down-0.3") + d(260,"say",f"steepest down: {red('−∇<i>f</i>')}","down","quiz-0.4"),
 [(400,"eq",f"{shade('∇<i>f</i>')} = (6, 8)")], [(520,"eq","6<sup>2</sup> + 8<sup>2</sup> = 100","answer:six"),(650,"big","10","answer")],
 "The gradient points straight uphill", "6.4 The Jacobian", SURF + r'''
const G = add("g", {}), P = plane({ x: [-1.6, 1.6], y: [-1.6, 1.6], step: [0, 0], parent: G }), map = pen(INK, 4, G), O = [P.X(0), P.Y(0)], U = P.X(1) - P.X(0);
add("rect", { x: 95, y: 75, width: 930, height: 930, fill: "none", stroke: SOFT, "stroke-width": 4 }, G);
const clip = add("circle", { cx: O[0], cy: O[1], r: U, fill: "none", stroke: SOFT, "stroke-width": 6 }, G);
const down = shape(RED, G), grad = shape(GOLD, G), east = shape(RED, G), north = shape(BLUE, G), e3 = word(O[0] + U * 0.62, O[1] + 66, "climb 3", "red", G), n4 = word(O[0] - 30, O[1] - U * 0.6, "climb 4", "blue", G, "end");
const legs = pen(INK, 6, G, { "stroke-dasharray": "3 14" }), dir = shape(BLUE, G), me = add("circle", { cx: O[0], cy: O[1], r: 18, fill: INK }, G), arc = pen(INK, 5, G), ask = word(O[0] + 1.12 * U, O[1] - 0.52 * U, "?", "lg", G);
// Slope against direction, for one full turn.
const W = add("g", {}), Y = (v) => 860 - v * 20, X = (u) => 1160 + (u / 360) * 640, th = Math.atan2(4, 3) / R;
add("line", { x1: 1160, x2: 1800, y1: Y(0), y2: Y(0), stroke: INK, "stroke-width": 3 }, W); const wave = pen(BLUE, 8, W), bead = add("circle", { r: 15, fill: BLUE }, W);
word(1160, 1010, "east", "sm q", W, "start"); word(1800, 1010, "once round", "sm q", W, "end");
const T = add("g", {}), g6 = pen(GOLD, 16, T), b6 = pen(RED, 10, T), h8 = pen(BLUE, 10, T); word(500, 960, "6", "red", T); word(790, 590, "8", "blue", T); const ten = word(430, 500, "10", "lg shade", T);
lesson((t) => {
  const m = track(1, ["zoom", 2.6, 0.03]), f = (x, y) => 3 * x + 4 * y + m * (1.3 * Math.sin(2.2 * x) * Math.cos(1.6 * y) - 1.1 * y * y + 0.6 * x * x * y), o = 1 - go("quiz-0.4", 0.4);
  if (o) map.setAttribute("d", [-10, -8, -6, -4, -2, 0, 2, 4, 6, 8, 10].map((v) => lines(P, contour(f, [-1.6, 1.6, -1.6, 1.6], v + 0.0001, 44))).join(""));
  set(G, { o });
  const a = go("hill:east", 0.8), b = go("hill:north", 0.8), off = 1 - go("ask-0.2");
  set(east, { d: arrow(...O, O[0] + U * a, O[1], 15), o: off }); set(north, { d: arrow(...O, O[0], O[1] - U * b, 15), o: off }); set(e3, { o: off * go("hill:three") }); set(n4, { o: off * go("hill:four") });
  const turn = 45 + 360 * line("turn:slowly", at("best-0.5") - at("turn:slowly")), u = t < at("ask") ? 28 : track(track(28, ["ex", 0.9, 45]) + turn - 45, ["best", 0.9, 360 + th], ["zero", 1.3, 450 + th], ["down", 1.3, 540 + th]);
  const L = U * go("ask", 0.7), q = [O[0] + L * Math.cos(u * R), O[1] - L * Math.sin(u * R)];
  set(dir, { d: arrow(...O, ...q, 15) }); set(ask, { o: show("ask:other", "zoom") }); set(legs, { d: `M${O}H${q[0]}V${q[1]}`, o: show("split:east", "turn") });
  set(clip, { o: show("ex", "quiz") });
  const g = go("dot:gradient", 0.8) * 1.25 * U; set(grad, { d: arrow(...O, O[0] + g * 0.6, O[1] - g * 0.8, 24) }); G.insertBefore(grad, dir);
  const dn = go("down:gradient", 0.8) * 1.25 * U; set(down, { d: arrow(...O, O[0] - dn * 0.6, O[1] + dn * 0.8, 24) }); G.insertBefore(down, dir);
  const s = 5 * Math.cos((u - th) * R), out = t > at("quiz-0.45");
  if (!out) $("sl").textContent = Math.abs(s) < 0.02 ? "0" : fix(s, Math.abs(Math.abs(s) - 5) < 0.004 ? 0 : 2);
  set(W, { o: show("turn-0.2", "quiz-0.4") }); const e = t < at("best") ? turn : u, k = Math.min(405, turn);
  let d = ""; for (let i = 45; i <= k; i += 3) d += `${i > 45 && i % 360 !== 0 ? "L" : "M"}${X(i % 360).toFixed(1)} ${Y(5 * Math.cos((i - th) * R)).toFixed(1)}`;
  set(wave, { d }); set(bead, { cx: X(e % 360), cy: Y(5 * Math.cos((e - th) * R)) });
  const z = show("why:angle", "down"), w = t < at("zero") ? th + 32 * 0 : u - 360; set(arc, { d: z && u - 360 > th + 1 ? `M${O[0] + 90 * Math.cos(th * R)} ${O[1] - 90 * Math.sin(th * R)}A90 90 0 0 0 ${O[0] + 90 * Math.cos(w * R)} ${O[1] - 90 * Math.sin(w * R)}` : "", o: z });
  set(T, { o: go("quiz", 0.4) }); const k6 = go("quiz:six", 0.7), k8 = go("quiz:eight", 0.7), k10 = go("quiz:eight+0.5", 0.7);
  set(b6, { d: `M260 880H${260 + 480 * k6}` }); set(h8, { d: `M740 880V${880 - 640 * k8}`, o: k8 > 0 ? 1 : 0 }); set(g6, { d: `M260 880L${260 + 480 * k10} ${880 - 640 * k10}`, o: k10 > 0 ? 1 : 0 }); set(ten, { o: go("answer") });
});''')
# ---------------------------------------------------------------- 6.4
page("6.4-the-jacobian", "The Jacobian", "warp:first-0.3",
 d(330,"eq","(<i>x</i>, <i>y</i>) →","warp:first-0.2","zoom-0.3") + d(440,"eq",f"({red('<i>x</i><sup>2</sup>')}, {blue('<i>x</i> + <i>y</i>')})","warp:first","zoom-0.3") + d(610,"say","no single matrix","bent:single","zoom-0.3")
 + d(330,"say","zoom in","zoom:zoom","cols-0.3") + d(440,"say","a parallelogram, like a matrix makes","para:parallelogram","cols-0.3")
 + d(330,"eq","<i>J</i> = "+mat([red("<span id='j1'>2</span>"),blue("<span id='j3'>0</span>")],[red("<span id='j2'>1</span>"),blue("<span id='j4'>1</span>")]),"cols:nudge","entries-0.3","font-size:110px")
 + d(610,"mid",f"{red('nudge <i>x</i>')}: first column","cols:small","entries-0.3") + d(700,"mid",f"{blue('nudge <i>y</i>')}: second column","cols:small#2","entries-0.3")
 + d(290,"eq","<i>J</i> = "+mat([red(par("<i>u</i>","<i>x</i>")),blue(par("<i>u</i>","<i>y</i>"))],[red(par("<i>v</i>","<i>x</i>")),blue(par("<i>v</i>","<i>y</i>"))]),"entries","use-0.3","font-size:72px") + d(660,"mid","rows: outputs <i>u</i>, <i>v</i>","entries:rows","use-0.3") + d(740,"mid","columns: inputs <i>x</i>, <i>y</i>","entries:columns","use-0.3")
 + d(320,"eq",mat([red("2"),blue("0")],[red("1"),blue("1")])+" "+mat(["0.1"],["0.1"])+" = "+mat([shade("0.2")],[shade("0.2")]),"use:multiply","ml-0.3","font-size:74px;white-space:nowrap") + d(560,"mid","the true change: (0.21, 0.2)","use:very","ml-0.3")
 + d(330,"say","one Jacobian for each layer","ml:layer","quiz-0.4") + d(560,"eq","<i>J</i><sub>3</sub> <i>J</i><sub>2</sub> <i>J</i><sub>1</sub>","ml:chains","quiz-0.4"),
 [(400,"say","3 inputs, 2 outputs")], [(620,"big","2 × 3","answer")],
 "Up close, every smooth function is a matrix", "6.5 The multivariable chain rule and computation graphs", SURF + r'''
const F = (x, y) => [x * x, x + y];
add("rect", { x: 95, y: 75, width: 930, height: 930 }, add("clipPath", { id: "win" }));
const G = add("g", {}), C = add("g", { "clip-path": "url(#win)" }, G), sq = add("path", { fill: GOLD, "fill-opacity": 0.45, stroke: "none" }, C);
const ink = pen(SOFT, 3, C), hor = pen(RED, 6, C), ver = pen(BLUE, 6, C), hor2 = pen(RED, 4, C), ver2 = pen(BLUE, 4, C), rim = pen("#805600", 7, C);
add("rect", { x: 95, y: 75, width: 930, height: 930, fill: "none", stroke: SOFT, "stroke-width": 4 }, G);
const ax = shape(RED, G), ay = shape(BLUE, G), p0 = add("circle", { r: 17, fill: INK }, G), la = word(0, 0, "(2, 1)", "lg red", G), lb = word(0, 0, "(0, 1)", "lg blue", G);
// Layers of a network, each with its Jacobian.
const N = add("g", {}); [1, 2, 3].forEach((k) => { const x = 270 + (k - 1) * 290; add("rect", { x: x - 95, y: 430, width: 190, height: 220, rx: 16, fill: INK }, N); add("text", { x, y: 570, "text-anchor": "middle", class: "lg on", text: "layer" }, N).style.fontSize = "60px"; add("path", { d: arrow(x - 195 + (k === 1 ? 20 : 0), 540, x - 102, 540, 9), fill: INK }, N); });
add("path", { d: arrow(945, 540, 1030, 540, 9), fill: INK }, N);
const js = [1, 2, 3].map((k) => word(270 + (k - 1) * 290, 760, `J${"₁₂₃"[k - 1]}`, "lg red", N)); js.forEach((e) => e.setAttribute("font-style", "italic"));
const M = add("g", {}); add("rect", { x: 410, y: 130, width: 300, height: 260, rx: 16, fill: INK }, M);
for (const i of [0, 1, 2]) add("path", { d: arrow(230, 180 + i * 80, 398, 180 + i * 80, 12), fill: BLUE }, M); for (const i of [0, 1]) add("path", { d: arrow(722, 210 + i * 100, 890, 210 + i * 100, 12), fill: RED }, M);
const cells = [0, 1].flatMap((r) => [0, 1, 2].map((c) => [r, c, add("rect", { x: 335 + c * 155, y: 560 + r * 155, width: 140, height: 140, rx: 10, fill: GOLD }, M)]));
const rl = [0, 1].map((r) => add("path", { d: arrow(810, 630 + r * 155, 930, 630 + r * 155, 12), fill: RED }, M)), cl = [0, 1, 2].map((c) => add("path", { d: arrow(405 + c * 155, 450, 405 + c * 155, 548, 12), fill: BLUE }, M));
lesson((t) => {
  const s = go("warp:watch-0.3", 2.6), z = go("zoom:zoom-0.3", 3.2), o = 1 - go("ml-0.4", 0.4);
  // From the whole plane down to a window 0.2 wide around the image of (1, 1).
  const h = 2.25 * (0.1 / 2.25) ** z, w = (h - 0.1) / 2.15, cx = 1.05 + 0.95 * w, cy = 2.05 - 0.05 * w;
  const at2 = (x, y) => { const [u, v] = F(x, y); return [560 + (465 * (x + (u - x) * s - cx)) / h, 540 - (465 * (y + (v - y) * s - cy)) / h]; };
  const draw = (fn, a, b, n = 24) => { let d = ""; for (let i = 0; i <= n; i++) { const q = fn(a + ((b - a) * i) / n); d += `${i ? "L" : "M"}${clampBig(q[0])} ${clampBig(q[1])}`; } return d; };
  set(G, { o });
  if (o) {
    const near = z > 0.98, k = [0, 1, 2, 3, 4, 5, 6, 7, 8];
    let gx = ""; const st = z > 0.5 ? 0 : 1; if (st) for (let v = 0; v <= 4; v++) { const X = 560 + (465 * (v - cx)) / h, Y = 540 - (465 * (v - cy)) / h; gx += `M${X} 75V1005M95 ${Y}H1025`; } set(ink, { d: gx, o: 1 - clamp(z * 4) });
    const wide = near ? 0 : 1; set(hor, { d: wide ? k.map((i) => draw((x) => at2(x, i / 4), 0, 2)).join("") : "", o: 1 - clamp(z * 3 - 1.6) }); set(ver, { d: wide ? k.map((i) => draw((y) => at2(i / 4, y), 0, 2)).join("") : "", o: 1 - clamp(z * 3 - 1.6) });
    const f = clamp(z * 3 - 1.2), m = Array.from({ length: 11 }, (_, i) => 0.75 + i * 0.05); set(hor2, { d: f ? m.map((v) => draw((x) => at2(x, v), 0.75, 1.25)).join("") : "", o: f }); set(ver2, { d: f ? m.map((v) => draw((y) => at2(v, y), 0.75, 1.25)).join("") : "", o: f });
    const e = 0.05, side = draw((x) => at2(x, 1), 1, 1 + e, 8) + draw((y) => at2(1 + e, y), 1, 1 + e, 8).replace("M", "L") + draw((x) => at2(x, 1 + e), 1 + e, 1, 8).replace("M", "L") + "Z", on = go("zoom:follow", 0.4);
    set(sq, { d: side, o: on }); set(rim, { d: side, o: on });
  }
  const a = at2(1, 1), i = go("cols:small", 0.8), j = go("cols:small#2", 0.8), u = 465;
  set(p0, { cx: a[0], cy: a[1], o: go("zoom:point") }); set(ax, { d: arrow(...a, a[0] + u * i, a[1] - (u / 2) * i, 18), o }); set(ay, { d: arrow(...a, a[0], a[1] - (u / 2) * j, 18), o });
  set(la, { x: a[0] + 330, y: a[1] - 50, o: o * go("cols:two") }); set(lb, { x: a[0] - 115, y: a[1] - 100, o: o * go("cols:zero") });
  $("j1").style.opacity = go("cols:two"); $("j2").style.opacity = go("cols:one"); $("j3").style.opacity = go("cols:zero"); $("j4").style.opacity = go("cols:one#2");
  set(N, { o: show("ml", "quiz-0.4") }); js.forEach((e, k) => set(e, { o: go(`ml:jacobian+${0.2 * k}`) }));
  set(M, { o: go("quiz", 0.4) }); cells.forEach(([r, c, e]) => set(e, { o: go(`answer+${0.15 * (r * 3 + c)}`, 0.3) })); rl.forEach((e) => set(e, { o: go("answer:two") })); cl.forEach((e) => set(e, { o: go("answer:three") }));
});
function clampBig(v) { return Math.max(-4000, Math.min(6000, v)).toFixed(1); }''')
# ---------------------------------------------------------------- 6.5
page("6.5-chain-rule-computation-graphs", "The chain rule on graphs", "fwd-0.3",
 d(330,"mid","loss = (<i>w</i><i>x</i> + <i>b</i> − target)<sup>2</sup>","fwd","fork-0.3","white-space:nowrap;font-size:56px") + d(450,"eq",f"loss = {blue('4')}","fwd:loss","local-0.3") + d(570,"say",f"nudge {red('<i>w</i>')}: how does the loss change?","ask:weight","local-0.3")
 + d(450,"say",f"{shade('slope of each step')}","local","back-0.3")
 + d(450,"eq",f"{shade('4 × 1 × 1 × 3')}","back:multiplying","fork-0.3") + d(560,"eq",f"= {red('12')}","back:twelve","fork-0.3") + d(720,"mid",f"{red(par('loss','<i>w</i>')+' = 12')}, &nbsp;{red(par('loss','<i>b</i>')+' = 4')}","so:twelve","fork-0.3","white-space:nowrap")
 + d(300,"mid","<i>a</i> = 2<i>x</i>, &nbsp;<i>b</i> = <i>x</i><sup>2</sup>, &nbsp;<i>f</i> = <i>a</i><i>b</i>","fork:goes","bp-0.3") + d(430,"eq",f"9 × 2 = {red('18')}","paths:top","bp-0.3") + d(540,"eq",f"6 × 6 = {blue('36')}","paths:bottom","bp-0.3") + d(680,"eq",f"{red('18')} + {blue('36')} = {shade('54')}","add","bp-0.3") + d(830,"mid","multiply along, add across","rule","bp-0.3")
 + d(400,"say","backpropagation","bp:backpropagation","quiz-0.4"),
 [(400,"say","What reaches <i>w</i>?")], [(620,"big","20","answer:twenty")],
 "Multiply along paths. Add across paths", "6.6 The Hessian and curvature in many directions", GRAPH + r'''
const one = graph([["w", 165, 250, "2", "fwd:two", "12", "back:twelve"], ["x", 165, 530, "3", "fwd:three"], ["× ", 395, 390, "6", "fwd:six", "4", "back:four#3"], ["b", 395, 690, "1", "fwd:one", "4", "so:four"], ["+ ", 610, 530, "7", "fwd:seven", "4", "back:four#2"], ["target", 610, 850, "5", "fwd:five"], ["miss", 805, 690, "2", "fwd:two#2", "4", "back:four", 1], ["loss", 955, 400, "4", "fwd:four"]],
  [["w", "× ", "3", "local:multiplying", 1, "back:times"], ["x", "× ", "", "local"], ["× ", "+ ", "1", "local:adding", 1, "back:four#3-0.2"], ["b", "+ ", "1", "local:adding", 1, "so:bias"], ["+ ", "miss", "1", "local:subtracting", 1, "back:four#2-0.2"], ["target", "miss", "", "local"], ["miss", "loss", "4", "local:squaring", -1, "back:walk"]], 54);
const two = graph([["x", 190, 540, "3", "fork:three", "54", "add:fifty"], ["a", 530, 290, "6", "fork:a#2"], ["b", 530, 790, "9", "fork:b"], ["f", 880, 540, "54", "fork:f"]],
  [["x", "a", "2", "paths:slopes", 1, "paths:multiply"], ["x", "b", "6", "paths:slopes#1", 1, "paths:bottom+0.6"], ["a", "f", "9", "paths:slopes", 1, "paths:top"], ["b", "f", "6", "paths:slopes", 1, "paths:bottom"]], 66);
const net = network([3, 5, 5, 4, 1]);
const last = graph([["w", 210, 330, "?", "quiz", "20", "answer:twenty"], ["x", 210, 740, "5", "quiz:five"], ["× ", 760, 535, "", "quiz", "4", "quiz:four"]], [["w", "× ", "5", "answer:five", 1, "answer:five"], ["x", "× ", "", "quiz"]], 80);
lesson((t) => {
  one(show(0.2, "fork-0.3")); two(show("fork:twice-0.4", "bp-0.3")); last(go("quiz", 0.4));
  const wave = 4.3 - line("bp+0.5", 3) * 5; net(show("bp", "quiz-0.4"), (i) => wave < i);
});''')
# ---------------------------------------------------------------- 6.6
page("6.6-the-hessian", "The Hessian", "slice-0.3",
 d(330,"say",f"{red('one way')}: sharp bend","slice:sharply","four-0.3") + d(440,"say",f"{blue('the other')}: gentle","slice:gently","four-0.3")
 + d(260,"eq","<i>H</i> = "+mat([par("²<i>f</i>","<i>x</i><sup>2</sup>"),par("²<i>f</i>","<i>x</i>∂<i>y</i>")],[par("²<i>f</i>","<i>y</i>∂<i>x</i>"),par("²<i>f</i>","<i>y</i><sup>2</sup>")]),"four:four","hess:three-0.4","font-size:66px")
 + d(260,"eq","<i>H</i> = "+mat(["3",shade("1")],[shade("1"),"3"]),"hess:three","signs-0.3","font-size:100px") + d(530,"mid",f"{shade('the corners match')}","match:corners","dir-0.3")
 + d(510,"eq","<i>u</i><sup>T</sup> <i>H</i> <i>u</i> = <span id='kv' class='red'>3</span>","dir:put","eig-0.3") + d(510,"mid",f"eigenvalues {red('4')} and {blue('2')}","eig:eigenvalues","signs-0.3")
 + d(330,"eq","valley: + +","signs:valley-0.4","ml:thousands-0.3") + d(450,"eq","peak: − −","signs:peak-0.4","ml:thousands-0.3") + d(570,"eq",red("saddle: + −"),"saddle:saddle-0.3","ml:thousands-0.3")
 + d(330,"say","many directions: mostly saddles","ml:thousands","quiz-0.4"),
 [(400,"say","eigenvalues 5 and −1")], [(620,"big","saddle","answer")],
 "The Hessian holds the curvature in every direction", "6.7 Multivariable Taylor expansion", SURF + r'''
const f = (x, y) => 0.5 * (3 * x * x + 2 * x * y + 3 * y * y), B = surface({ f, r: [-1.4, 1.4, -1.4, 1.4], z: [0, 7.84], n: 30, k: 0.24, cy: 500 }), axB = B.axes("x", "y", 3);
const c1 = pen(RED, 11), c2 = pen(BLUE, 11), sheet = add("path", { fill: RED, "fill-opacity": 0.1 }), dot = add("circle", { r: 17, fill: INK });
// The slice, seen from the side.
const I = add("g", {}), px = (s) => 1480 + s * 190, py = (z) => 960 - z * 46; add("line", { x1: 1160, x2: 1800, y1: py(0), y2: py(0), stroke: INK, "stroke-width": 3 }, I); const p1 = pen(RED, 9, I), p2 = pen(BLUE, 9, I), t1 = word(0, 0, "", "red", I);
let A = 2, C = 2; const g = (x, y) => 0.5 * (A * x * x + C * y * y), M = surface({ f: g, r: [-1.3, 1.3, -1.3, 1.3], z: [-2.2, 2.2], n: 30, k: 0.36, cy: 560 }), mx = pen(RED, 10), my = pen(BLUE, 10), md = add("circle", { r: 18, fill: INK });
const para = (k) => { let d = ""; for (let i = -40; i <= 40; i++) { const s = (i / 40) * Math.min(1.65, Math.sqrt(9.6 / k)); d += `${i > -40 ? "L" : "M"}${px(s).toFixed(1)} ${py(0.5 * k * s * s).toFixed(1)}`; } return d; };
lesson((t) => {
  const o = 1 - go("signs-0.4", 0.4); B.view(o, { a: -35, p: 42, s: 230 }); axB(o * (1 - 0));
  const u = t < at("four") ? track(45 + 16 * Math.sin(Math.min(t, at("slice")) * 1.1) * (1 - go("slice", 0.5)), ["slice:other", 1.3, 135]) : track(135, ["dir", 0.8, 0]) + 360 * line("spin", at("eig-0.6") - at("spin")) + 45 * go("eig-0.5", 0.6);
  const end = (v) => 1.4 / Math.max(Math.abs(Math.cos(v * R)), Math.abs(Math.sin(v * R))), cut = (v) => { const e = end(v); return B.curve((s) => [s * Math.cos(v * R), s * Math.sin(v * R)], -e, e, 90); };
  if (!o) { set(c1, { o: 0 }); set(c2, { o: 0 }); }
  const both = go("eig:extremes", 0.5), k = 3 + Math.sin(2 * u * R), hot = t < at("dir") && u > 90;
  if (o) { set(c1, { d: cut(u), o, stroke: hot ? BLUE : RED }); set(c2, { d: both ? cut(135) : "", o: o * both }); }
  const e = end(u), q = [[-e, 0], [e, 0], [e, 1], [-e, 1]].map(([s, h]) => B.pt(s * Math.cos(u * R), s * Math.sin(u * R), h * 7.84)); set(sheet, { d: "M" + q.join("L") + "Z", o: o * (1 - both), fill: hot ? BLUE : RED });
  const c = B.pt(0, 0); set(dot, { cx: c[0], cy: c[1], o });
  set(I, { o: Math.max(show("slice", "four:four-0.4"), show("dir:curvature", "signs-0.3")) }); set(p1, { d: para(k), stroke: hot ? BLUE : RED }); set(p2, { d: para(2), o: both });
  $("kv").textContent = fix(k, Math.abs(k - Math.round(k)) < 0.004 ? 0 : 2);
  A = track(2, ["signs:peak-0.9", 1, -2], ["saddle", 1.1, 2], ["quiz-0.4", 0.1, 0], ["answer", 1.4, 2.5]); C = track(2, ["signs:peak-0.9", 1, -2], ["quiz-0.4", 0.1, 0], ["answer", 1.4, -0.5]);
  const n = go("signs", 0.4) * (1 - show("quiz-0.8", "quiz-0.3", 0.35)); M.view(n, { a: -35, p: 48, s: 235 }, A + "," + C);
  const w = n, tone = (v) => (v > 0.01 ? RED : v < -0.01 ? BLUE : INK); if (w) { set(mx, { d: M.curve((x) => [x, 0], -1.3, 1.3), o: w, stroke: tone(A) }); set(my, { d: M.curve((y) => [0, y], -1.3, 1.3), o: w, stroke: tone(C) }); } else { set(mx, { o: 0 }); set(my, { o: 0 }); }
  const m = M.pt(0, 0); set(md, { cx: m[0], cy: m[1], o: n });
});''')
# ---------------------------------------------------------------- 6.7
page("6.7-multivariable-taylor", "Taylor expansion in many dimensions", "floor-0.3",
 d(330,"say","height only","floor:flat","form-0.3") + d(440,"say",f"+ tilt: {blue('gradient')}","plane:tilt","form-0.3") + d(550,"say",f"+ bend: {red('Hessian')}","bend:bend","form-0.3")
 + d(330,"eq","<i>f</i>(<i>p</i>)","form:height","num-0.3") + d(450,"eq",f"+ {blue('∇<i>f</i>')} · <i>s</i>","form:gradient","num-0.3") + d(570,"eq",f"+ ½ <i>s</i><sup>T</sup> {red('<i>H</i>')} <i>s</i>","form:half","num-0.3") + d(720,"mid q","<i>s</i> is the step","form:step","num-0.3")
 + d(240,"eq","<i>f</i> = <i>e<sup>x</sup></i> cos <i>y</i>","num:function","far-0.3") + d(350,"mid","step (0.2, 0.1)","num:step","far-0.3")
 + d(480,"say","floor: 1","floors","far-0.3") + d(570,"say",blue("plane: 1.2"),"planes","far-0.3") + d(660,"say",red("bent: 1.215"),"bends","far-0.3") + d(770,"say","truth: 1.2153","bends:truth","far-0.3")
 + d(330,"say","only good nearby","far:drifts","ml-0.3")
 + d(330,"say",f"{blue('gradient descent')}: a small step down the slope","ml","quiz-0.4") + d(640,"say",f"{red('Newton')}: jump to the bottom of the bowl","ml:newton's","quiz-0.4"),
 [(290+80,"mid","height 10, gradient (2, −1)"),(460,"mid","step (1, 1)")], [(640,"eq","10 + 2 − 1","answer:plus"),(750,"big","11","answer:eleven")],
 "Height, then slope, then curvature", "6.8 Matrix calculus", SURF + r'''
const f = (x, y) => Math.exp(x) * Math.cos(y), D = 1.5, S = surface({ f, r: [-D, D, -D, D], z: [0, 4.5], n: 30, k: 0.45, cy: 520 }), axes = S.axes("x", "y");
const ghost = pen(RED, 3, "art", { "stroke-opacity": 0.3 }), mesh = pen(RED, 5), dot = add("circle", { r: 18, fill: INK });
const V = add("g", {}), bar = (y, a, b, st, fmt) => { const X = (v) => 140 + ((v - a) / (b - a)) * 840; add("line", { x1: 115, x2: 1005, y1: y, y2: y, stroke: INK, "stroke-width": 4 }, V); for (let v = a; v < b + 1e-9; v += st) { add("line", { x1: X(v), x2: X(v), y1: y - 14, y2: y + 14, stroke: INK, "stroke-width": 4 }, V); word(X(v), y + 74, v.toFixed(fmt), "sm q", V); } return X; };
const X1 = bar(330, 1, 1.25, 0.05, 2), X2 = bar(790, 1.195, 1.22, 0.005, 3), zoom = add("path", { d: `M${X1(1.195)} 345L140 700M${X1(1.22)} 345L980 700`, stroke: SOFT, "stroke-width": 4 }, V); word(560, 640, "a closer look", "q", V);
const mark = (X, y, v, c, m, s, dy = 0, dx = 0) => { const g = add("g", { "data-in": m }, V); add("circle", { cx: X(v), cy: y, r: 20, fill: c }, g); if (s) word(X(v) + dx, y - 48 - dy, s, c === BLUE ? "blue" : c === RED ? "red" : "", g); };
mark(X1, 330, 1.2153, INK, "bends:truth", ""); mark(X1, 330, 1, INK, "floors", "floor"); mark(X1, 330, 1.2, BLUE, "planes", "plane", 0, -40); mark(X1, 330, 1.215, RED, "bends", "bent", 0, 50); mark(X2, 790, 1.2, BLUE, "planes+0.3", "plane"); mark(X2, 790, 1.215, RED, "bends+0.3", "bent", 0, -40); mark(X2, 790, 1.2153, INK, "bends:truth", "truth", 60, 50);
// One slice of a loss: where each method steps.
const W = add("g", {}), P = plane({ x: [-2, 2], y: [0, 4], step: [1, 1], parent: W }), g = (x) => Math.exp(-x) + 0.6 * x + 0.35, g0 = g(-1), g1 = -Math.E + 0.6, g2 = Math.E, jump = -1 - g1 / g2;
pen(INK, 9, W).setAttribute("d", P.path(g, -1.4, 2)); const tan = pen(BLUE, 8, W), cup = pen(RED, 8, W, { "stroke-dasharray": "2 17" }), s1 = add("circle", { r: 19, fill: BLUE }, W), s2 = add("circle", { r: 19, fill: RED }, W); add("circle", { cx: P.X(-1), cy: P.Y(g0), r: 19, fill: INK }, W);
const Q = add("g", {}), q = (v) => 960 - (v - 8) * 170, base = add("line", { x1: 150, x2: 970, y1: q(10), y2: q(10), stroke: INK, "stroke-width": 6 }, Q), u1 = shape(BLUE, Q), u2 = shape(RED, Q), fin = add("line", { x1: 520, x2: 970, y1: q(11), y2: q(11), stroke: GOLD, "stroke-width": 10 }, Q); word(200, q(10) - 24, "10", "lg", Q); const n2 = word(410, q(11) + 20, "+ 2", "blue", Q), n1 = word(760, q(11.5) + 20, "− 1", "red", Q), eleven = word(900, q(11) - 26, "11", "lg shade", Q);
lesson((t) => {
  const o = Math.max(show(0.1, "num:from-0.3"), show("far", "ml-0.3")); S.view(o, { a: -35, p: 33, s: 215 }); axes(o);
  const al = go("plane:tilt-0.2", 1.4), be = go("bend:bend-0.2", 1.6), w = track(0.9, ["far", 1.8, 1.5]), on = o * go("floor", 0.6), A = (x, y) => 1 + al * x + 0.5 * be * (x * x - y * y);
  if (on) {
    let a = "", b = ""; const c = be > 0.5 ? RED : al > 0.5 ? BLUE : INK;
    for (let i = -4; i <= 4; i++) { const v = (w * i) / 4; for (const fn of [(x) => [x, v, A(x, v)], (y) => [v, y, A(v, y)]]) { a += S.curve(fn, -w, w, 24, true); b += S.curve(fn, -w, w, 24); } }
    set(ghost, { d: a, o: on, stroke: c }); set(mesh, { d: b, o: on, stroke: c });
  } else { set(ghost, { o: 0 }); set(mesh, { o: 0 }); }
  const c = S.pt(0, 0); set(dot, { cx: c[0], cy: c[1], o: o * go("hard:point-0.4") });
  set(V, { o: show("num:from", "far-0.3") }); set(W, { o: show("ml", "quiz-0.4") });
  const k = go("ml:small", 0.8), T = (x) => g0 + g1 * (x + 1), U = (x) => T(x) + 0.5 * g2 * (x + 1) ** 2, j = go("ml:jumps", 1), sx = -1 + 0.3 * k, jx = -1 + (jump + 1) * j;
  set(tan, { d: P.path(T, -1.25, -1.25 + 1.3 * go("ml:plane", 0.8)) }); set(s1, { cx: P.X(sx), cy: P.Y(T(sx)), o: k > 0 ? 1 : 0 }); set(cup, { d: P.path(U, -1.45, -1.45 + 2.5 * go("ml:bent", 1)) }); set(s2, { cx: P.X(jx), cy: P.Y(U(jx)), o: j > 0 ? 1 : 0 });
  set(Q, { o: go("quiz", 0.4) }); const a = go("answer:two", 0.6), b = go("answer:one", 0.6); set(u1, { d: arrow(520, q(10), 520, q(10 + 2 * a), 18) }); set(u2, { d: arrow(660, q(12), 660, q(12 - b), 18), o: b > 0 ? 1 : 0 }); set(n2, { o: a }); set(n1, { o: b }); set(fin, { o: go("answer:eleven") }); set(eleven, { o: go("answer:eleven") });
});''')
# ---------------------------------------------------------------- 6.8
page("6.8-matrix-calculus", "Matrix calculus", "first-0.3",
 d(300,"eq","<i>f</i> = <i>a</i> · <i>x</i>","first:dot","shape-0.3") + d(410,"mid","= 2<i>x</i><sub>1</sub> + 5<i>x</i><sub>2</sub>","first:two","shape-0.3") + d(560,"eq",f"{shade('∇<i>f</i>')} = <i>a</i>","first:gradient","shape-0.3")
 + d(330,"say","the gradient has the shape of its input","shape:gradient","quad-0.3") + d(560,"say","vector or matrix","grid:matrix","quad-0.3")
 + d(330,"eq","<i>f</i> = <i>x</i><sup>T</sup><i>A</i><i>x</i>","quad:x","ls-0.3") + d(450,"eq",f"{shade('∇<i>f</i>')} = 2<i>A</i><i>x</i>","quad:gradient","ls-0.3") + d(600,"mid q","like <i>a</i><i>x</i><sup>2</sup> → 2<i>a</i><i>x</i>","quad:two","ls-0.3")
 + d(300,"eq",f"{red('<i>r</i>')} = <i>X</i>{blue('<i>w</i>')} − <i>y</i>","ls:targets","layout-0.3") + d(410,"eq",f"error = ‖{red('<i>r</i>')}‖<sup>2</sup>","ls:squared","layout-0.3") + d(570,"eq",f"{shade('∇')} = 2<i>X</i><sup>T</sup>{red('<i>r</i>')}","res:two","layout-0.3") + d(730,"mid","(2 × 5)(5 × 1) → 2 × 1","check:side","layout-0.3")
 + d(330,"say","column or row?","layout:column","quiz-0.4") + d(440,"say","same numbers","layout:same","quiz-0.4") + d(600,"mid q","this course: the shape of the input","tip","quiz-0.4"),
 [(400,"say","<i>W</i> is 3 × 4, the loss is one number")], [(650,"big","3 × 4","answer")],
 "Differentiate whole vectors. Let shapes check you", "6.9 Automatic differentiation", SURF + r'''
// A block of tiles. T turns it on its side, from 0 to 1.
const block = (r, c, col, name, vals, parent = "art") => {
  const g = add("g", {}, parent), tiles = []; for (let i = 0; i < r; i++) for (let j = 0; j < c; j++) tiles.push([i, j, add("rect", { rx: 8, fill: col }, g), vals ? add("text", { "text-anchor": "middle", class: "on", text: vals[i * c + j] }, g) : null]);
  const tag = add("text", { "text-anchor": "middle", class: "lg", "font-style": "italic", text: name || "" }, g);
  return (o, x, y, s, T = 0, grow = 1, name2) => {
    g.style.opacity = o; if (!o) return; const w = s - 10;
    tiles.forEach(([i, j, e, v], k) => { const X = x + s * (j + (i - j) * T), Y = y + s * (i + (j - i) * T), q = clamp(grow * (tiles.length + 3) - k); set(e, { x: X + (w * (1 - q)) / 2, y: Y + (w * (1 - q)) / 2, width: w * q, height: w * q }); if (v) { set(v, { x: X + w / 2, y: Y + w / 2 + 19, o: q }); } });
    set(tag, { x: x + (s * (c + (r - c) * T)) / 2 - 5, y: y - 34, text: name2 || name || "" });
  };
};
const cloud = add("g", {}), many = Array.from({ length: 144 }, (_, k) => add("rect", { x: 135 + (k % 12) * 71, y: 125 + Math.floor(k / 12) * 71, width: 58, height: 58, rx: 6, fill: BLUE }, cloud)), hoop = pen(GOLD, 14, cloud, { d: "M110 100H1000V990H110Z" });
const a1 = block(2, 1, INK, "a", ["2", "5"]), x1 = block(2, 1, BLUE, "x", ["x₁", "x₂"]), g1 = block(2, 1, "#805600", "∇f", ["2", "5"]), W = block(3, 4, BLUE, "W"), GW = block(3, 4, GOLD, "∇");
const xt = block(1, 2, BLUE, "xᵀ"), A = block(2, 2, INK, "A"), xq = block(2, 1, BLUE, "x"), A2 = block(2, 2, INK, "2A"), xr = block(2, 1, BLUE, "x"), gq = block(2, 1, GOLD, "∇f");
const X = block(5, 2, INK, "X"), w = block(2, 1, BLUE, "w"), y = block(5, 1, "#5c5a55", "y"), r = block(5, 1, RED, "r"), gw = block(2, 1, GOLD, "∇"), lay = block(3, 1, "#805600", "", ["2", "5", "1"]);
const sign = (s) => word(0, 0, s, "xl"), minus = sign("−"), eq = sign("="), eq2 = sign("=");
lesson((t) => {
  const m = 1 - go("first-0.4", 0.4); set(cloud, { o: m }); many.forEach((e, k) => set(e, { o: 0.25 + 0.75 * clamp(line("many", 2.4) * 160 - k) })); set(hoop, { o: go("many:whole") });
  const v = show("first", "quad-0.3"), g = go("grid", 0.8), small = 1 - g;
  a1(v * small * (1 - go("shape:look", 0.5)), 200, 420, 150); x1(v * small, 460, 420, 150); g1(v * small * go("first:gradient", 0.3), 760, 420, 150, 0, go("first:gradient", 1));
  W(Math.max(v * g, go("quiz", 0.4)), 105, 400, 108); GW(Math.max(v * go("grid:slopes-0.4", 0.3), go("answer", 0.3)), 595, 400, 108, 0, t > at("quiz") ? go("answer", 1.2) : go("grid:slopes-0.4", 1.2));
  const q = show("quad", "ls-0.3"), q2 = q * go("quad:gradient", 0.5); xt(q, 210, 260, 110); A(q, 480, 205, 110); xq(q, 750, 205, 110);
  A2(q2, 210, 640, 110); xr(q2, 480, 640, 110); set(eq2, { x: 665, y: 790, o: q2 }); gq(q2, 750, 640, 110);
  const l = show("ls", "layout-0.3"), T = go("check:lie-0.3", 1.4), back = go("res", 0.8), c = l * (1 - back), s = 100;
  X(l * go("ls:x"), 110 + 60 * back, 330, s, T, go("ls:x", 1), T > 0.5 ? "Xᵀ" : "X"); w(c * go("ls:w"), 355, 330, s, 0, go("ls:w", 0.6)); set(minus, { x: 520, y: 620, o: c * go("ls:y") }); y(c * go("ls:y"), 600, 330, s, 0, go("ls:y", 0.8)); set(eq, { x: 770, y: 620, o: c * go("ls:r") });
  r(l * go("ls:r"), 860 - (860 - 440 - 280 * T) * back, 330, s, 0, go("ls:r", 0.8));
  gw(l * go("check:side", 0.4), 910, 330, s, 0, go("check:side", 0.8));
  lay(show("layout", "quiz-0.4"), 320, 330, 150, track(0, ["layout:row-0.2", 1.2, 1], ["tip:flipped-0.2", 1, 0]));
});''')
# ---------------------------------------------------------------- 6.9
page("6.9-automatic-differentiation", "Automatic differentiation", "steps:a#1-0.3",
 d(300,"eq","<i>a</i> = <i>x</i><i>y</i>","steps:x","fwd-0.3") + d(410,"eq","<i>b</i> = <i>x</i><sup>2</sup>","steps:b","fwd-0.3") + d(520,"eq","<i>f</i> = <i>a</i> + <i>b</i>","steps:f","fwd-0.3")
 + d(300,"say",red("forward mode"),"fwd","rev-0.3") + d(400,"mid","slopes travel with the values","fwd:slopes","rev-0.3","white-space:nowrap;font-size:54px") + d(520,"eq",par("<i>f</i>","<i>x</i>")+" = 8","fwdb:eight","rev-0.3","font-size:76px") + d(700,"eq",par("<i>f</i>","<i>y</i>")+" = 3","again:three","rev-0.3","font-size:76px") + d(870,"mid q","two inputs, two passes","again:three+0.5","rev-0.3")
 + d(300,"say",blue("reverse mode"),"rev","cost-0.3") + d(400,"mid","slopes travel back from <i>f</i>","rev:back","cost-0.3") + d(520,"eq",par("<i>f</i>","<i>x</i>")+" = 8","revb:eight","cost-0.3","font-size:76px") + d(700,"eq",par("<i>f</i>","<i>y</i>")+" = 3","revb:three","cost-0.3","font-size:76px") + d(870,"mid q","one pass","revb:one","cost-0.3")
 + d(310,"say",f"{red('forward')}: a pass for each input","cost:forward","ml-0.3") + d(530,"say",f"{blue('reverse')}: a pass for each output","cost:reverse","ml-0.3")
 + d(330,"say","millions in, one loss out","ml:millions","quiz-0.4") + d(560,"say",f"go {blue('backwards')}, once","ml:backwards","quiz-0.4") + d(700,"mid",f"{shade('the price: memory')}","price","quiz-0.4"),
 [(400,"say","1 input, 1,000 outputs")], [(620,"big","forward","answer")],
 "Many inputs, one loss: go backwards", "6.10 Multiple integrals and change of variables", GRAPH + r'''
const spots = { x: [180, 360], y: [180, 790], b: [520, 230], a: [520, 640], f: [880, 440] }, G = graph([["x", ...spots.x, "3", "vals:three"], ["y", ...spots.y, "2", "vals:two"], ["b", ...spots.b, "9", "vals:nine"], ["a", ...spots.a, "6", "vals:six"], ["f", ...spots.f, "15", "vals:fifteen"]],
  [["x", "b", "", 0], ["x", "a", "", 0], ["y", "a", "", 0], ["b", "f", "", 0], ["a", "f", "", 0]], 70), over = add("g", {});
const ops = [["b", "square"], ["a", "times"], ["f", "add"]].map(([k, s]) => word(spots[k][0] + (k === "f" ? 0 : 0), spots[k][1] - 160, s, "sm q", over)); 
const pairs = [["x", "b"], ["x", "a"], ["y", "a"], ["b", "f"], ["a", "f"]], hot = pairs.map(() => shape(RED, over)), rates = Object.keys(spots).map((k) => [k, word(spots[k][0], spots[k][1] + 130, "", "lg red", over)]);
// Three sweeps: which slope each box has, and when it gets it.
const sweeps = [
  { from: "fwd", to: "again:run", col: RED, back: 0, r: { x: ["1", "fwd:one"], y: ["0", "fwd:zero"], a: ["2", "fwdb:two"], b: ["6", "fwdb:six"], f: ["8", "fwdb:eight"] }, e: ["fwdb:six-0.4", "fwdb:two-0.4", "fwdb:two-0.4", "fwdb:eight-0.4", "fwdb:eight-0.4"] },
  { from: "again:run", to: "rev-0.3", col: RED, back: 0, r: { x: ["0", "again:run+0.3"], y: ["1", "again:run+0.3"], a: ["3", "again:time"], b: ["0", "again:time"], f: ["3", "again:three"] }, e: ["again:time-0.4", "again:time-0.4", "again:time-0.4", "again:three-0.4", "again:three-0.4"] },
  { from: "rev", to: "cost-0.3", col: BLUE, back: 1, r: { f: ["1", "rev:one"], a: ["1", "rev:one#2"], b: ["1", "rev:one#3"], x: ["2 + 6 = 8", "revb:eight"], y: ["3", "revb:three"] }, e: ["revb:six", "revb:two", "revb:three-0.4", "rev:one#3-0.4", "rev:one#2-0.4"] }];
const N = network([5, 5, 4, 3, 1]), chips = add("g", {}); [5, 5, 4, 3].forEach((c, i) => { for (let j = 0; j < c; j++) add("rect", { x: 150 + i * 205 - 46, y: 540 + (j - (c - 1) / 2) * 170 - 46, width: 92, height: 92, rx: 14, fill: "none", stroke: GOLD, "stroke-width": 10 }, chips); });
const C = add("g", {}); [["3 inputs", 3, 1, RED, 0], ["2 outputs", 3, 2, BLUE, 1]].forEach(([s, a, b, col, k]) => { const y = 300 + k * 480; add("rect", { x: 420, y: y - 130, width: 280, height: 260, rx: 16, fill: INK, "data-in": k ? "cost:reverse" : "cost:forward" }, C); for (let i = 0; i < a; i++) add("path", { d: arrow(230, y + (i - 1) * 80, 408, y + (i - 1) * 80, 10), fill: k ? INK : RED, "data-in": k ? "cost:reverse" : `cost:forward+${0.4 * i}` }, C); for (let i = 0; i < b; i++) add("path", { d: arrow(712, y + (i - (b - 1) / 2) * 100, 890, y + (i - (b - 1) / 2) * 100, 10), fill: k ? BLUE : INK, "data-in": k ? `cost:reverse+${0.4 * i}` : "cost:forward" }, C); const g = word(560, y + 20, k ? "2 passes" : "3 passes", "on", C); g.dataset.in = k ? "cost:reverse+0.6" : "cost:forward+0.9"; });
const Q = add("g", {}), fan = Array.from({ length: 13 }, (_, i) => [add("line", { x1: 220, y1: 540, x2: 820, y2: 90 + i * 75, "stroke-width": 5 }, Q), add("rect", { x: 820, y: 62 + i * 75, width: 56, height: 56, rx: 8 }, Q)]); add("circle", { cx: 220, cy: 540, r: 60, fill: INK }, Q);
lesson((t) => {
  const o = show(0.2, "cost-0.3"); G(o); set(over, { o }); ops.forEach((e, i) => set(e, { o: 1 - go("vals", 0.3) }));
  const s = sweeps.find((s) => t >= at(s.from) && t < at(s.to));
  rates.forEach(([k, e]) => { if (!s) return set(e, { o: 0 }); const [v, m] = s.r[k]; let text = v; if (k === "x" && s.back) text = t > at("revb:eight") ? "8" : t > at("revb:six") ? "2 + 6" : "2"; set(e, { text, fill: s.col, class: s.back ? "lg blue" : "lg red", o: go(k === "x" && s.back ? "revb:two" : m, 0.3) }); });
  hot.forEach((e, i) => { set(G.plain[i], { o: 1 }); if (!s) return set(e, { o: 0 }); let [p, q] = pairs[i].map((k) => spots[k]); if (s.back) [p, q] = [q, p]; const k = go(s.e[i], 0.45), L = Math.hypot(q[0] - p[0], q[1] - p[1]), c = (q[0] - p[0]) / L, w = (q[1] - p[1]) / L, z = 76 + (L - 152) * k; set(e, { d: arrow(p[0] + c * 76, p[1] + w * 76, p[0] + c * z, p[1] + w * z, 13), fill: s.col, o: k > 0 ? 1 : 0 }); set(G.plain[i], { o: 1 - k }); });
  const wave = 4.3 - line("ml:go", 2.2) * 5; N(show("ml", "quiz-0.4"), (i) => wave < i); set(chips, { o: show("price:keep-0.4", "quiz-0.4") });
  set(C, { o: show("cost", "ml-0.3") }); set(Q, { o: go("quiz", 0.4) }); const a = go("answer", 0.6); fan.forEach(([l, r]) => { set(l, { stroke: a > 0.5 ? RED : SOFT }); set(r, { fill: a > 0.5 ? RED : INK }); });
});''')
# ---------------------------------------------------------------- 6.10
page("6.10-multiple-integrals", "Double integrals", "cols:cover-0.2",
 d(300,"mid","height: <i>f</i> = <i>x</i> + <i>y</i>","cols:column","change-0.3") + d(400,"mid q","total volume","cols:add","order-0.3") + d(460,"big","<span id='tot'>2</span>","cols:add","order-0.3")
 + d(420,"eq",lim("2","0")+lim("1","0")+"(<i>x</i> + <i>y</i>) <i>dy dx</i>","order:one","change-0.3","font-size:62px") + d(580,"eq","= "+lim("2","0")+"(<i>x</i> + ½) <i>dx</i>","order:along","change-0.3","font-size:62px") + d(750,"eq","= 3","order:x","change-0.3","font-size:80px")
 + d(330,"say",f"distance {red('<i>r</i>')}, angle {blue('<i>θ</i>')}","change:distance","grow-0.3") + d(480,"say","but the tiles are not equal","tiles:tiny","grow-0.3")
 + d(300,"mid","width of a tile: <i>r</i> <i>dθ</i>","grow:wide","jac-0.3") + d(420,"eq",f"<i>dx dy</i> = {red('<i>r</i>')} <i>dr dθ</i>","grow:count","jac:determinant-0.4","font-size:80px")
 + d(280,"mid","determinant of","jac:determinant","disk-0.3") + d(370,"eq",mat(["cos <i>θ</i>","−<i>r</i> sin <i>θ</i>"],["sin <i>θ</i>","<i>r</i> cos <i>θ</i>"]),"jac:determinant","disk-0.3","font-size:72px") + d(600,"eq",f"= {red('<i>r</i>')}","jac:determinant+0.8","disk-0.3") + d(730,"mid q","how much area is stretched","jac:how","disk-0.3")
 + d(330,"eq",lim("2π","0")+lim("2","0")+f"{red('<i>r</i>')} <i>dr dθ</i>","disk:add","ml-0.3","font-size:72px") + d(520,"eq","= 4π","disk:four","ml-0.3") + d(650,"mid q","π × 2<sup>2</sup>, the area","disk:right","ml-0.3")
 + d(330,"say","bend the noise, keep the total at 1","ml:bend","quiz-0.4"),
 [(400,"say","twice as wide, 3 times as tall")], [(650,"big","× 6","answer")],
 "Change the variables, and pay the stretch", "6.11 Vector fields, divergence and the Laplacian", SURF + r'''
const flat = add("g", {}), P1 = plane({ x: [0, 3], y: [0, 3], step: [0, 0], parent: flat }), bump = (x) => 0.8 + 0.9 * Math.sin(1.1 * x) + 0.25 * x; const strips = Array.from({ length: 15 }, (_, i) => add("rect", { x: P1.X(i * 0.2) + 2, y: P1.Y(bump(i * 0.2 + 0.1)), width: 58, height: P1.Y(0) - P1.Y(bump(i * 0.2 + 0.1)), fill: GOLD }, flat)); pen(INK, 9, flat, { d: P1.path(bump, 0, 3) }); add("line", { x1: 95, x2: 1025, y1: 1005, y2: 1005, stroke: INK, "stroke-width": 4 }, flat);
// Columns on [0, 2] x [0, 1], as tall as x + y at the corner nearest the origin.
const S = surface({ f: () => 0, r: [0, 2, 0, 1], z: [0, 3], n: 1, k: 0.5, cx: 540, cy: 560 }); S.view(0, { a: -35, p: 30, s: 400 });
const poly = (pts) => "M" + pts.map((p) => S.pt(...p).map((v) => v.toFixed(1)).join(" ")).join("L") + "Z", T3 = add("g", {});
add("path", { d: poly([[0, 0, 0], [2, 0, 0], [2, 1, 0], [0, 1, 0]]), fill: "#ece4d3", stroke: INK, "stroke-width": 3 }, T3);
const sets = [2, 4, 8, 16].map((m) => { const g = add("g", {}, T3), h = 1 / m, cs = []; for (let j = m - 1; j >= 0; j--) for (let i = 0; i < 2 * m; i++) { const x = i * h, y = j * h, w = Math.max(1, 4 / m), e = [["#e9b440"], ["#c98f12"], ["#a87409"]].map(([c]) => add("path", { fill: c, stroke: "#5b4210", "stroke-width": w, "stroke-linejoin": "round" }, g)); cs.push([x, y, h, e]); } return { g, cs, last: "" }; });
const lx = word(330, 960, "x", "q", T3), ly = word(935, 985, "y", "q", T3); lx.setAttribute("font-style", "italic"); ly.setAttribute("font-style", "italic");
const build = (s, grow, hot) => { const key = grow + "," + hot; if (key === s.last) return; s.last = key; s.cs.forEach(([x, y, h, e]) => { const z = (x + y) * grow, a = x + h, b = y + h, on = hot >= 0 && x <= hot && hot < a; [[[x, y, z], [a, y, z], [a, b, z], [x, b, z]], [[x, y, 0], [a, y, 0], [a, y, z], [x, y, z]], [[a, y, 0], [a, b, 0], [a, b, z], [a, y, z]]].forEach((p, i) => { e[i].setAttribute("d", poly(p)); e[i].setAttribute("fill", (on ? ["#e0593c", "#c8381a", "#9c2a12"] : ["#ecbb4f", "#cf9516", "#a87409"])[i]); }); }); };
// The disk, in square tiles and in polar tiles.
const D = add("g", {}), U = 215, O = [560, 540], sq = add("g", {}, D), po = add("g", {}, D); for (let i = -5; i < 5; i++) for (let j = -5; j < 5; j++) add("rect", { x: O[0] + i * 86, y: O[1] + j * 86, width: 80, height: 80, fill: [0, 1].some((a) => [0, 1].some((b) => Math.hypot(i + a, j + b) > 5.001)) ? "#e6c3b8" : "#ecd9a8" }, sq);
const tile = (r0, r1, a0, a1) => { const p = (r, a) => `${(O[0] + U * r * Math.cos(a * R)).toFixed(1)} ${(O[1] - U * r * Math.sin(a * R)).toFixed(1)}`; return `M${p(r0, a0)}L${p(r1, a0)}A${U * r1} ${U * r1} 0 0 0 ${p(r1, a1)}L${p(r0, a1)}A${U * r0} ${U * r0} 0 0 1 ${p(r0, a0)}Z`; };
const cells = []; for (let a = 0; a < 16; a++) for (let r = 0; r < 5; r++) cells.push([a, r, add("path", { d: tile(r * 0.4, r * 0.4 + 0.4, a * 22.5, a * 22.5 + 22.5), stroke: "#f4efe4", "stroke-width": 6 }, po)]);
add("circle", { cx: O[0], cy: O[1], r: 2 * U, fill: "none", stroke: INK, "stroke-width": 7 }, D); const ray = pen(RED, 11, D), ang = pen(BLUE, 9, D), wid = [1, 2].map(() => pen(INK, 11, D)), wl = [word(0, 0, "1", "lg", D), word(0, 0, "2", "lg", D)];
let seed = 5; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, gs = () => Math.sqrt(-2 * Math.log(rnd())) * Math.cos(2 * Math.PI * rnd());
const F = add("g", {}), pts = Array.from({ length: 420 }, () => [gs(), gs(), add("circle", { r: 9, fill: RED, "fill-opacity": 0.6 }, F)]);
const Q = add("g", {}); add("rect", { x: 200, y: 700, width: 160, height: 160, fill: BLUE, rx: 4 }, Q); const big = add("rect", { fill: GOLD, rx: 4 }, Q); Q.insertBefore(big, Q.firstChild); const cuts = pen("#f4efe4", 6, Q);
lesson((t) => {
  set(flat, { o: 1 - go("vol:two-0.3", 0.5) }); strips.forEach((e, i) => { const h = P1.Y(0) - P1.Y(bump(i * 0.2 + 0.1)), k = go(`vol+${0.1 * i}`, 0.5); set(e, { height: h * k, y: P1.Y(0) - h * k }); });
  const o = show("vol:two-0.2", "change-0.3"); set(T3, { o }); const lev = t < at("fine:smaller") ? 0 : t < at("fine:total") ? 1 : t < at("fine:true") ? 2 : 3, grow = t < at("cols:tiles") ? go("vol:two", 1.2) * (1 - go("cols", 0.5)) : go("cols:column-0.3", 1.4);
  const sweep = line("order:along#2", 1.9), hot = t > at("order:along") && sweep < 1 ? Math.max(0.01, sweep * 1.99) : -1;
  if (o) sets.forEach((s, i) => { const on = i === (t > at("order") ? 2 : lev); set(s.g, { o: on ? 1 : 0 }); if (on) build(s, grow, t > at("order") ? hot : -1); });
  $("tot").textContent = t > at("fine:three") ? "→ 3" : ["2", "2.5", "2.75", "2.875"][lev];
  const p = go("change:distance-0.2", 0.7), dk = show("change", "ml-0.3"); set(D, { o: dk }); set(sq, { o: 1 - p }); set(po, { o: p });
  const near = show("tiles:tiny", "grow-0.2"), far = show("tiles:wide", "grow-0.2"), gr = show("grow", "jac-0.2"), fillN = line("disk:add", 2.6) * 80, filling = t > at("disk");
  cells.forEach(([a, r, e], k) => { let c = "#ecd9a8"; if (filling) c = k < fillN ? GOLD : "#ecd9a8"; else if (near > 0.5 && r === 0 && a === 1) c = RED; else if (far > 0.5 && r === 4 && a === 1) c = BLUE; else if (gr > 0.5 && a === 1 && (r === 2 || r === 4)) c = GOLD; set(e, { fill: c }); });
  const s = show("change:distance", "tiles"), th = 55 * go("change:angle-0.2", 0.8); set(ray, { d: `M${O}L${O[0] + 2 * U * go("change:distance", 0.7) * Math.cos(th * R)} ${O[1] - 2 * U * go("change:distance", 0.7) * Math.sin(th * R)}`, o: s }); set(ang, { d: th > 1 ? `M${O[0] + 120} ${O[1]}A120 120 0 0 0 ${O[0] + 120 * Math.cos(th * R)} ${O[1] - 120 * Math.sin(th * R)}` : "", o: s });
  wid.forEach((e, i) => { const r = i ? 2 : 1, q = (a) => `${O[0] + U * r * Math.cos(a * R)} ${O[1] - U * r * Math.sin(a * R)}`; set(e, { d: `M${q(22.5)}A${U * r} ${U * r} 0 0 0 ${q(45)}`, o: gr * go("grow:twice", 0.4) }); set(wl[i], { x: O[0] + (U * r + (i ? 52 : -78)) * Math.cos(33.75 * R), y: O[1] - (U * r + (i ? 52 : -78)) * Math.sin(33.75 * R) + 28, o: gr * go("grow:twice", 0.4) }); });
  const f = show("ml", "quiz-0.4"), b = go("ml:bend", 2.6); set(F, { o: f }); if (f) pts.forEach(([x, y, e]) => { const X = x * (1 + 0.25 * b), Y = y * (1 - 0.6 * b) + b * (0.75 * x * x - 1.1); set(e, { cx: O[0] + 150 * X, cy: O[1] + 60 - 150 * Y, o: Math.hypot(x, y) > 2.6 ? 0 : 1 }); });
  set(Q, { o: go("quiz", 0.4) }); const a = go("quiz:twice", 0.8), c = go("quiz:three", 0.8); set(big, { x: 200, y: 860 - 160 * (1 + 2 * c), width: 160 * (1 + a), height: 160 * (1 + 2 * c), transform: "translate(420 0)" }); const n = go("answer", 0.5); set(cuts, { d: "M780 380V860M620 540H940M620 700H940", o: n });
});''')
# ---------------------------------------------------------------- 6.11
page("6.11-divergence-and-laplacian", "Vector fields and the Laplacian", "ring-0.3",
 d(330,"say","more out than in?","ring:more","calc-0.3") + d(520,"eq",red("divergence &gt; 0"),"source:positive","sink-0.2") + d(520,"eq",blue("divergence &lt; 0"),"sink:negative","spin-0.2") + d(520,"eq","divergence = 0","spin:zero","calc-0.3")
 + d(280,"eq","<i>F</i> = (<i>x</i>, <i>y</i>)","calc:field","lap-0.3") + d(400,"eq","∇ · <i>F</i> =","calc:add","lap-0.3") + d(520,"eq",red(par("<i>x</i>","<i>x</i>"))+" + "+blue(par("<i>y</i>","<i>y</i>")),"calc:how","lap-0.3","font-size:76px") + d(700,"eq",f"= {red('1')} + {blue('1')} = 2","calc:one","lap-0.3")
 + d(300,"mid","the Laplacian","lap:laplacian","heat-0.3") + d(390,"eq","∇ · ∇<i>f</i> = "+par("²<i>f</i>","<i>x</i><sup>2</sup>")+" + "+par("²<i>f</i>","<i>y</i><sup>2</sup>"),"lap:divergence","heat-0.3","font-size:64px;white-space:nowrap") + d(600,"say",f"pit: {blue('positive')}","mean:pit","heat-0.3") + d(700,"say",f"peak: {red('negative')}","mean:peak","heat-0.3")
 + d(330,"say","peaks cool, pits warm","heat:cools","ml-0.3") + d(330,"say","from noise to picture","ml:carries","quiz-0.4"),
 [(400,"eq","<i>F</i> = (3<i>x</i>, −<i>y</i>)")], [(620,"eq","3 − 1 = 2","answer")],
 "Divergence is what flows out", "6.12 Implicit differentiation and the implicit function theorem", SURF + r'''
add("rect", { x: 95, y: 75, width: 930, height: 930 }, add("clipPath", { id: "win" }));
const G = add("g", {}), P = plane({ x: [-2.2, 2.2], y: [-2.2, 2.2], step: [0, 0], parent: G }), C = add("g", { "clip-path": "url(#win)" }, G); add("rect", { x: 95, y: 75, width: 930, height: 930, fill: "none", stroke: SOFT, "stroke-width": 4 }, G);
const arrows = shape("#a89d86", C), ring = add("circle", { cx: 560, cy: 540, fill: "none", "stroke-width": 10 }, G);
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, gs = () => Math.sqrt(-2 * Math.log(rnd())) * Math.cos(2 * Math.PI * rnd());
const dust = Array.from({ length: 170 }, () => [rnd() * 2 - 1, rnd() * 2 - 1, rnd(), add("circle", { r: 8, fill: GOLD }, C)]);
// Each field, and where its flow carries a grain that starts at (a, b) after time s.
const wind = { F: (x) => [1, 0.5 * Math.sin(1.5 * x)], go: (a, b, s) => { const x0 = 2.6 * a - 0.9; return [x0 + 1.8 * s, 2.5 * b - (Math.cos(1.5 * (x0 + 1.8 * s)) - Math.cos(1.5 * x0)) / 3]; } };
const out = { F: (x, y) => [x, y], go: (a, b, s) => [1.5 * a * Math.exp(1.3 * s - 0.6), 1.5 * b * Math.exp(1.3 * s - 0.6)] }, inn = { F: (x, y) => [-x, -y], go: (a, b, s) => [2.6 * a * Math.exp(-1.6 * s), 2.6 * b * Math.exp(-1.6 * s)] };
const spin = { F: (x, y) => [-y, x], go: (a, b, s) => { const r = 2.6 * Math.sqrt(Math.abs(a)), u = b * Math.PI + 1.5 * s; return [r * Math.cos(u), r * Math.sin(u)]; } }, mixed = { F: (x, y) => [3 * x, -y], go: (a, b, s) => [1.1 * a * Math.exp(2.1 * s - 0.9), 2.4 * b * Math.exp(-0.7 * s)] };
const times = [[0, wind], ["source-0.3", out], ["sink-0.3", inn], ["spin-0.3", spin], ["calc-0.3", out], ["quiz-0.6", mixed]];
const heat = (tau) => (x, y) => [[2, -1.05, -0.1], [-2, 1.05, 0.25]].reduce((s, [A, a, b]) => s + (A * 0.9 * Math.exp(-((x - a) ** 2 + (y - b) ** 2) / (0.9 + 4 * tau))) / (0.9 + 4 * tau), 0);
const S = surface({ f: heat(0), r: [-2.6, 2.6, -2.6, 2.6], z: [-2, 2], n: 40, k: 0.75, cy: 540, low: [222, 231, 238] }), slopes = shape(INK), rp = pen(RED, 9), rb = pen(BLUE, 9), minus = word(0, 0, "−", "xl red"), plus = word(0, 0, "+", "xl blue"), names = [word(0, 0, "peak", "red"), word(0, 0, "pit", "blue")];
// A face made of dots, and the noise it comes from.
const M = add("g", {}), face = []; for (let i = 0; i < 150; i++) face.push([2 * Math.cos((i / 150) * 2 * Math.PI), 2 * Math.sin((i / 150) * 2 * Math.PI)]); for (let i = 0; i < 60; i++) { const a = (200 + (i / 59) * 140) * R; face.push([1.2 * Math.cos(a), 1.2 * Math.sin(a) + 0.1]); } for (const s of [-1, 1]) for (let i = 0; i < 26; i++) { const a = i * 2.4, r = 0.27 * Math.sqrt(i / 26); face.push([s * 0.72 + r * Math.cos(a), 0.7 + r * Math.sin(a)]); }
const bits = face.map((p) => [p, [1.05 * gs(), 1.05 * gs()], add("circle", { r: 10, fill: RED }, M)]);
lesson((t) => {
  const idx = times.reduce((k, [m], i) => (t >= at(m) ? i : k), 0), fl = times[idx][1], since = t - at(times[idx][0]), q = t > at("quiz-0.6"), blink = idx ? clamp(since / 0.4) : 1;
  const o = q ? go("quiz-0.4", 0.4) : 1 - go("lap-0.4", 0.4); set(G, { o });
  if (o) {
    let d = ""; for (let i = -4; i <= 4; i++) for (let j = -4; j <= 4; j++) { const x = i * 0.5, y = j * 0.5, [u, v] = fl.F(x, y), L = Math.hypot(u, v); if (L < 0.05) continue; const k = (Math.min(1, 0.35 + 0.3 * L) * 84 * (idx ? blink : go(0.4 + (i + j + 8) * 0.12, 0.4))) / L; d += arrow(P.X(x) - (k * u) / 2, P.Y(y) + (k * v) / 2, P.X(x) + (k * u) / 2, P.Y(y) - (k * v) / 2, 7); } set(arrows, { d });
    const on = q ? 1 : go("dust:dust", 0.6); dust.forEach(([a, b, f, e]) => { const s = (t / 2.8 + f) % 1, [x, y] = fl.go(a, b, s); set(e, { cx: P.X(x).toFixed(1), cy: P.Y(y).toFixed(1), o: (on * blink * Math.min(1, 6 * s, 6 * (1 - s))).toFixed(3) }); });
    set(ring, { r: 210 * go("ring:circle", 0.7), o: q ? 1 : go("ring:circle", 0.2), stroke: fl === out || fl === mixed ? RED : fl === inn ? BLUE : INK });
  }
  const l = show("lap", "ml-0.3"), tau = 1.6 * line("heat:cools-0.2", 5.2), tq = Math.round(tau * 200) / 200; S.f = heat(tq); S.view(l, { a: -35, p: 42, s: 141 }, tq);
  const g = l * show("lap:gradient", "mean-0.2"); let d = ""; if (g) for (let i = -4; i <= 4; i++) for (let j = -4; j <= 4; j++) { const x = i * 0.55, y = j * 0.55, h = 1e-3, u = (S.f(x + h, y) - S.f(x - h, y)) / 2 / h, v = (S.f(x, y + h) - S.f(x, y - h)) / 2 / h, L = Math.hypot(u, v); if (L < 0.12 || !S.seen(x, y)) continue; const k = 0.2 * Math.min(1, L) + 0.12, p = S.pt(x, y), e = S.pt(x + (k * u) / L, y + (k * v) / L); d += arrow(...p, ...e, 8); } set(slopes, { d, o: g });
  const m = show("mean:bottom", "heat"), pk = show("mean:peak-0.4", "heat"), loop = (a, b, r) => S.curve((u) => [a + r * Math.cos(u), b + r * Math.sin(u)], 0, 6.2832, 70); if (m) set(rb, { d: loop(1.05, 0.25, 0.6) }); if (pk) set(rp, { d: loop(-1.05, -0.1, 0.45) }); set(rb, { o: m }); set(rp, { o: pk });
  const a = S.pt(-1.05, -0.1), b = S.pt(1.05, 0.25); set(minus, { x: a[0], y: a[1] - 40, o: pk * go("mean:negative") }); set(plus, { x: b[0], y: b[1] + 20, o: m * go("mean:positive") }); set(names[0], { x: a[0] - 210, y: a[1] + 30, o: pk }); set(names[1], { x: b[0] + 200, y: b[1] - 150, o: m });
  const f = show("ml", "quiz-0.6"), z = go("ml:carries-0.2", 2.8); set(M, { o: f }); if (f) bits.forEach(([p, n, e]) => set(e, { cx: (560 + 200 * (n[0] + (p[0] - n[0]) * z)).toFixed(1), cy: (540 - 200 * (n[1] + (p[1] - n[1]) * z)).toFixed(1) }));
});''')
# ---------------------------------------------------------------- 6.12
page("6.12-implicit-differentiation", "Implicit differentiation", "notf-0.3",
 d(280,"eq","<i>x</i><sup>2</sup> + <i>y</i><sup>2</sup> = 25","notf-0.2","rule-0.3") + d(400,"mid q","no single <i>y</i> for each <i>x</i>","notf:two","idea-0.3") + d(400,"mid","change of the left side = 0","idea:change","see-0.3","white-space:nowrap;font-size:56px")
 + d(500,"eq",f"{red('2<i>x dx</i>')} + {blue('2<i>y dy</i>')} = 0","step:two","see-0.3","font-size:80px") + d(610,"eq",f"{red('6 <i>dx</i>')} + {blue('8 <i>dy</i>')} = 0","solve:six","see-0.3","font-size:80px") + d(740,"eq",frac("<i>dy</i>","<i>dx</i>")+" = "+shade("−¾"),"solve:minus","see-0.3","font-size:80px")
 + d(420,"eq",f"{shade('∇')} = (6, 8)","see:six","rule-0.3") + d(540,"say","the curve is at a right angle to it","see:right","rule-0.3")
 + d(300,"eq",frac("<i>dy</i>","<i>dx</i>")+" = − "+frac("∂<i>F</i>/∂<i>x</i>","∂<i>F</i>/∂<i>y</i>"),"rule:slope","ml-0.3","font-size:80px") + d(530,"say",red("fails if ∂<i>F</i>/∂<i>y</i> = 0"),"fail:zero#2","ml-0.3") + d(680,"say","otherwise, nearby, <i>y</i> is a function of <i>x</i>","ift:near","ml-0.3")
 + d(330,"say","answer: <i>z</i> = <i>g</i>(<i>z</i>)","ml:solution","quiz-0.4") + d(470,"mid q","its slope needs only the solution, not the steps","ml:train","quiz-0.4"),
 [(400,"eq","<i>x</i><i>y</i> = 12, at (3, 4)")], [(620,"eq","− "+frac("<i>y</i>","<i>x</i>")+" = "+shade("− "+frac("4","3")),"answer")],
 "You only need an equation that stays true", "7.1 Sample spaces, events and the axioms", SURF + r'''
const G = add("g", {}), P = plane({ x: [-6, 6], y: [-6, 6], step: [1, 1], parent: G }), U = P.X(1) - P.X(0), circ = pen(INK, 9, G), at2 = (a) => [P.X(5 * Math.cos(a * R)), P.Y(5 * Math.sin(a * R))], A0 = Math.atan2(4, 3) / R;
const up = pen(GOLD, 8, G, { "stroke-dasharray": "3 15" }), twins = [4, -4].map((y) => add("circle", { cx: P.X(3), cy: P.Y(y), r: 18, fill: GOLD }, G)), tan = pen(RED, 9, G), dx = pen(RED, 11, G), dy = pen(BLUE, 11, G), lx = word(0, 0, "dx", "red", G), ly = word(0, 0, "dy", "blue", G); lx.setAttribute("font-style", "italic"); ly.setAttribute("font-style", "italic");
const win = add("rect", { fill: GOLD, "fill-opacity": 0.2, stroke: GOLD, "stroke-width": 7 }, G), part = pen(BLUE, 14, G), grad = shape(GOLD, G), corner = pen(INK, 5, G), me = add("circle", { r: 20, fill: INK }, G), name = word(0, 0, "(3, 4)", "", G), n5 = word(P.X(5) - 100, P.Y(0) + 72, "(5, 0)", "", G), sum = word(560, 660, "", "lg q", G);
const W = add("g", {}), Z = plane({ x: [0, 1.6], y: [0, 1.6], step: [0, 0], parent: W }), g = (z) => 0.45 + 0.75 * Math.tanh(1.1 * z); let z = 0.05, steps = `M${Z.X(z)} ${Z.Y(0)}`; const hops = [`${Z.X(z)} ${Z.Y(0)}`]; for (let i = 0; i < 14; i++) { hops.push(`${Z.X(z)} ${Z.Y(g(z))}`, `${Z.X(g(z))} ${Z.Y(g(z))}`); z = g(z); }
add("line", { x1: Z.X(0), y1: Z.Y(0), x2: Z.X(1.6), y2: Z.Y(1.6), stroke: BLUE, "stroke-width": 7 }, W); pen(INK, 9, W, { d: Z.path(g, 0, 1.6) }); const hop = pen(GOLD, 7, W), fixd = add("circle", { cx: Z.X(z), cy: Z.Y(z), r: 24, fill: RED }, W); word(1000, 235, "z", "blue", W, "end").setAttribute("font-style", "italic"); word(990, 420, "g(z)", "", W, "end").setAttribute("font-style", "italic"); const sol = word(Z.X(z) - 20, Z.Y(z) - 50, "solution", "red", W);
const Q = add("g", {}), H = plane({ x: [0, 9], y: [0, 9], step: [1, 1], parent: Q }); pen(INK, 9, Q, { d: H.path((x) => 12 / x, 1.334, 9) }); const ht = pen(RED, 9, Q); add("circle", { cx: H.X(3), cy: H.Y(4), r: 20, fill: INK }, Q); word(H.X(3) + 90, H.Y(4) - 30, "(3, 4)", "", Q);
lesson((t) => {
  set(G, { o: 1 - go("ml-0.4", 0.4) });
  const k = 360 * go(0.4, 3.4); let d = ""; for (let a = 0; a <= k; a += 3) d += (a ? "L" : "M") + at2(a); set(circ, { d });
  const a = track(100, ["notf:three", 0.8, A0], ["idea:walk", 1.8, A0 - 70], ["idea:left", 1.8, A0 + 60], ["step", 1, A0], ["fail:five", 1, 0], ["ift:near", 1, A0]), p = at2(a);
  set(me, { cx: p[0], cy: p[1], o: go("notf:three", 0.4) });
  const xs = 5 * Math.cos(a * R), ys = 5 * Math.sin(a * R); set(sum, { text: `${fix(xs * xs, 1)} + ${fix(ys * ys, 1)} = 25`, o: show("idea:walk", "step-0.2") });
  const v = show("notf", "idea-0.2"); set(up, { d: `M${P.X(3)} ${P.Y(5.7)}V${P.Y(-5.7)}`, o: v * go("notf:two-0.3") }); twins.forEach((e, i) => set(e, { o: v * go(`notf:two+${0.3 * i}`) }));
  const L = 2.6 * go("notf:slope-0.6", 0.7), s = [Math.sin(a * R), -Math.cos(a * R)], tl = Math.max(show("notf:slope-0.6", "idea-0.2"), show("solve:slope-0.4", "ift:near-0.2")); set(tan, { d: `M${p[0] - s[0] * L * U} ${p[1] + s[1] * L * U}L${p[0] + s[0] * L * U} ${p[1] - s[1] * L * U}`, o: tl });
  const st = show("step:tiny", "see-0.2"), h = go("step:x", 0.6), j = go("step:y", 0.6), b = at2(A0); set(dx, { d: `M${b}h${1.6 * U * h}`, o: st * (h > 0 ? 1 : 0) }); set(dy, { d: `M${b[0] + 1.6 * U} ${b[1]}v${1.2 * U * j}`, o: st * (j > 0 ? 1 : 0) }); set(lx, { x: b[0] + 0.8 * U, y: b[1] - 26, o: st * h }); set(ly, { x: b[0] + 1.6 * U + 50, y: b[1] + 0.75 * U, o: st * j });
  const gr = go("see:gradient", 0.8) * 1.6 * U, go1 = show("see:gradient", "ift:near-0.2"), c = [Math.cos(a * R), Math.sin(a * R)]; set(grad, { d: arrow(...p, p[0] + gr * c[0], p[1] - gr * c[1], 17), o: go1 });
  const e = 34; set(corner, { d: `M${p[0] + e * c[0]} ${p[1] - e * c[1]}L${p[0] + e * (c[0] + s[0])} ${p[1] - e * (c[1] + s[1])}L${p[0] + e * s[0]} ${p[1] - e * s[1]}`, o: go1 * go("see:right") });
  set(name, { x: b[0] - 100, y: b[1] + 74, o: Math.max(show("notf:three", "idea-0.2"), show("step", "fail:five")) }); set(n5, { o: show("fail:five", "ift:near-0.2") });
  const f = go("ift:near", 0.5), q = 1.15 * U; set(win, { x: b[0] - q, y: b[1] - q, width: 2 * q, height: 2 * q, o: f }); let m = ""; for (let i = 0; i <= 20; i++) { const x = 3 - 1.15 + (2.3 * i) / 20; m += `${i ? "L" : "M"}${P.X(x)} ${P.Y(Math.sqrt(25 - x * x))}`; } set(part, { d: m, o: f });
  set(W, { o: show("ml", "quiz-0.4") }); const n = line("ml:give-0.3", 3.2) * (hops.length - 1); set(hop, { d: "M" + hops.slice(0, Math.floor(n) + 1).join("L") }); set(fixd, { o: go("ml:solution") }); set(sol, { o: go("ml:solution") });
  set(Q, { o: go("quiz", 0.4) }); const w = 2.1 * go("answer:minus#2", 0.9); set(ht, { d: `M${H.X(3 - w)} ${H.Y(4 + (4 * w) / 3)}L${H.X(3 + w)} ${H.Y(4 - (4 * w) / 3)}`, o: w ? 1 : 0 });
});''')
