"""Module 7, Probability: words and pictures of its lessons."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from build import *

BH = "Blitzstein and Hwang, Introduction to Probability (free online): https://www.probabilitybook.net/"
GS = "Grinstead and Snell, Introduction to Probability (free PDF): https://math.dartmouth.edu/~prob/prob/prob.pdf"
SEE = "Seeing Theory, a visual introduction to probability (Brown University): https://seeing-theory.brown.edu/"

script("7.1-sample-spaces-events", "Sample spaces, events and the axioms", yt="Probability From Two Dice: Events and the Three Axioms | ML Math 7.1",
 about="Roll two dice and there are thirty six things that can happen. Lay them out in a square, and every probability question becomes a question about counting tiles. This lesson uses that square to build sample spaces, events and the three axioms that all of probability rests on.",
 learn=["The sample space as a map of everything that can happen", "Events as regions of that map", "Adding chances, and correcting for overlap", "The three axioms of probability", "The complement: the chance that something does not happen"],
 refs=[MML + " (chapter 6)", BH + " (chapter 1)", SEE], tags=["probability basics", "sample space", "axioms of probability", "inclusion exclusion"], lines=[
 ("roll","Roll two dice. The red one can land six ways, and so can the blue one. That makes thirty six squares.",.7,"Everything that can happen"),
 ("space","This map of everything that can happen is the sample space.",.9),
 ("event","An event is a set of squares. Take the event that the sum is seven. It has six squares.",.8,"Events"),
 ("prob","All squares are equally likely, so its probability is six out of thirty six. One in six.",1),
 ("double","Doubles are another event. Also six squares, and none of them is shared.",.8,"Adding chances"),
 ("add","So for seven or a double, just add. Twelve out of thirty six.",.9),
 ("over","Now take a sum of ten or more. Six squares again, but two of them are doubles.",.8),
 ("fix","Add six and six, and you count those two twice. Take them away once. Ten squares.",1),
 ("rules","All of probability rests on three rules. No chance is below zero. Everything together adds up to one. And events that share nothing simply add.",1.1,"The three axioms"),
 ("ml","A model that names the next word plays by the same rules. One chance for each word, and together they make one.",.9),
 ("quiz","Your turn. What is the chance that the sum is not seven?",4,"Your turn"),
 ("answer","Five in six. Everything, minus one sixth.",.8),
 ("end","Draw everything that can happen. Then count.",1)])

script("7.2-conditional-probability", "Conditional probability and independence", yt="Conditional Probability: Shrink the World, Then Count | ML Math 7.2",
 about="Will it rain? Thirty days in a hundred. But look up and see clouds, and the answer changes. This lesson shows conditional probability as zooming in on part of the picture, turns it into the product rule, and explains what it means for two things to be independent.",
 learn=["Conditioning as shrinking the world to what you know", "The formula for conditional probability", "The product rule", "What independence means, and how it looks", "Why the order of the condition matters"],
 refs=[MML + " (chapter 6)", BH + " (chapter 2)", SEE], tags=["conditional probability", "independence probability", "product rule", "probability for machine learning"], lines=[
 ("days","Here are one hundred days. It rained on thirty of them. So the chance of rain is thirty percent.",.8,"One hundred days"),
 ("look","But you look up, and you see clouds. Half of the days are cloudy.",.7),
 ("given","Now the other days no longer matter. Among the fifty cloudy days, it rained on twenty five. The chance is a half.",1,"Shrink the world"),
 ("name","This is a conditional probability. The chance of rain, given clouds.",.9),
 ("rule","Take the days with both, and divide by the days with clouds.",1),
 ("prod","Turn it around, and you get the product rule. The chance of both is the chance of clouds, times the chance of rain given clouds.",1,"The product rule"),
 ("coin","Now flip a coin every day. Heads on half of the dry days, and on half of the rainy days.",.7,"Independence"),
 ("ind","Knowing the coin tells you nothing about the rain. They are independent. Then, and only then, you can just multiply.",1.1),
 ("ml","A language model is one long chain of these. The chance of the next word, given every word before it.",.9),
 ("quiz","Your turn. It rained on thirty days, and twenty five of those were cloudy. What is the chance of clouds, given rain?",5,"Your turn"),
 ("answer","Five in six. It is not the same as rain given clouds.",.8),
 ("end","New knowledge shrinks the world. Then you count again.",1)])

script("7.3-bayes-rule", "Bayes’ rule", yt="Bayes' Rule With 1000 People: Why a Positive Test Can Mislead | ML Math 7.3",
 about="A test catches nine out of ten sick people, and yours is positive. How worried should you be? Much less than most people think. This lesson counts a thousand people to find the answer, then reads Bayes' rule straight off the picture: prior, likelihood and posterior.",
 learn=["Solving a Bayes problem by counting people", "Why rare things stay unlikely after one positive test", "Prior, likelihood and posterior", "Updating again when new evidence arrives", "Where Bayes' rule appears in machine learning"],
 refs=[MML + " (chapter 6)", BH + " (chapter 2)", "3Blue1Brown, Bayes theorem: https://www.3blue1brown.com/lessons/bayes-theorem"], tags=["bayes rule", "bayes theorem", "base rate fallacy", "posterior probability"], lines=[
 ("test","One person in a hundred has a certain illness. A test catches nine out of ten sick people. But it also gives a false alarm for one in ten healthy people.",.7,"A positive test"),
 ("you","Your test is positive. How likely is it that you are ill?",1.2),
 ("crowd","Picture a thousand people. Ten are ill.",.7,"Count a thousand people"),
 ("sick","The test finds nine of them.",.7),
 ("well","The other nine hundred and ninety are healthy. One in ten of them gets a false alarm. That is ninety nine people.",.9),
 ("both","So one hundred and eight people test positive, and only nine of them are ill. One in twelve. About eight percent.",1.2),
 ("rule","That is Bayes' rule. The ones that are ill and positive, out of everyone who is positive.",1,"Bayes' rule"),
 ("names","What you believed before is the prior. How well it explains the test is the likelihood. What you believe now is the posterior.",1),
 ("again","Take a second test, and start from the new belief. Positive again? Now it is forty five percent.",1,"Learning step by step"),
 ("ml","Spam filters and many scientists learn this way. Belief in, evidence in, better belief out.",.9),
 ("quiz","Your turn. Say one person in ten is ill, with the same test. You test positive. What is the chance now?",5,"Your turn"),
 ("answer","One half. Out of a hundred people, nine are ill and positive, and nine are false alarms.",.9),
 ("end","Evidence does not replace what you knew. It updates it.",1)])

script("7.4-random-variables", "Random variables", yt="Random Variables: PMF, PDF and CDF Without the Confusion | ML Math 7.4",
 about="A random variable turns chance into a number. This lesson starts with the sum of two dice and a bar for every value, moves to a bus that can come at any moment, and shows why chance is then an area under a curve. One running total, the CDF, ties the two together.",
 learn=["What a random variable is", "The probability mass function for countable values", "The density for continuous values, and why area is what counts", "Why one exact value has probability zero", "The cumulative distribution function"],
 refs=[MML + " (chapter 6)", BH + " (chapters 3 and 5)", SEE], tags=["random variable", "pmf vs pdf", "cumulative distribution function", "probability density"], lines=[
 ("dice","Roll two dice, and write down only the sum. That turns chance into a number. It is a random variable.",.8,"Chance as a number"),
 ("pmf","Stack up the squares with the same sum. Seven is the most likely. Two and twelve are rare.",.8,"Bars"),
 ("mass","One bar for each value, and the bars add up to one. This is the mass function.",1),
 ("bus","Now a bus. It comes at any moment in the next ten minutes, all equally likely.",.7,"Areas"),
 ("point","What is the chance that it comes after exactly three minutes, to the last decimal? Zero. There are too many moments.",1),
 ("dens","So we spread the chance out like sand. The height is called the density, and the chance is the area.",.9),
 ("area","Between two and five minutes, three wide and one tenth high. Thirty percent.",1),
 ("tall","A density can be higher than one. Only its area has to be one.",.9),
 ("cdf","Now add up the area from the left as you go. The running total climbs from zero to one.",.8,"The running total"),
 ("both","It is the cumulative distribution. It works for dice too, where it climbs in steps.",1),
 ("quiz","Your turn. What is the chance that you wait longer than eight minutes?",4,"Your turn"),
 ("answer","Twenty percent. Two minutes wide, one tenth high.",.8),
 ("end","Count bars, or measure area. Either way, it all adds up to one.",1)])

script("7.5-expectation-variance-moments", "Expectation, variance and moments", yt="Expected Value and Variance as a Balancing Act | ML Math 7.5",
 about="Put a die's six faces on a plank, and it balances at three and a half. That balance point is the expected value. This lesson turns the picture into expectation, variance and standard deviation, shows the most useful trick in probability, linearity, and gives a first look at moments.",
 learn=["Expected value as a balance point", "Variance and standard deviation as spread", "Linearity: averages always add", "Higher moments and what they describe", "What a moment generating function is for"],
 refs=[MML + " (chapter 6)", BH + " (chapters 4 and 6)", SEE], tags=["expected value", "variance", "standard deviation", "moments", "moment generating function"], lines=[
 ("plank","Put the six faces of a die on a plank, all the same weight. Where does it balance?",.8,"The balance point"),
 ("mean","At three and a half. That is the expected value. Each number, times its chance, all added up.",.9),
 ("never","You will never roll three and a half. But roll many times, and that is your average.",1),
 ("spread","How far do rolls land from the middle? Take each distance and square it. The average square is the variance. About two point nine.",.9,"Spread"),
 ("sd","Its root is the standard deviation. A typical roll lands about one point seven away.",1),
 ("lin","Now a trick you will use for ever. Averages add. Two dice give seven. Ten dice give thirty five.",.9,"Averages add"),
 ("dep","It works even when the dice are glued together. For variances, that is only safe when they are independent.",1.1),
 ("mom","Average the first power, and you get the centre. The second gives the spread. The third shows which way it leans. These are the moments.",1,"Moments"),
 ("mgf","One curve can hold them all. It is the moment generating function. Its slope at zero is the mean, and its next derivatives give the rest.",1.1),
 ("quiz","Your turn. A coin flip pays four for heads, and costs two for tails. What do you win on average?",5,"Your turn"),
 ("answer","One. Half of four is two. Half of minus two is minus one.",.8),
 ("end","The mean says where. The variance says how far.",1)])

script("7.6-discrete-distributions", "Discrete distributions", yt="Bernoulli, Binomial, Geometric, Poisson: One Coin Explains Them | ML Math 7.6",
 about="Six famous distributions, and all of them can be told with a coin, a die and an inbox. This lesson shows which question each one answers, what its bars look like, and where it turns up in machine learning.",
 learn=["Bernoulli and binomial: one try, and many tries", "Geometric: waiting for the first success", "Categorical and multinomial: more than two results", "Poisson: counting rare events", "How to pick the right one"],
 refs=[MML + " (chapter 6)", BH + " (chapters 3, 4 and 7)", SEE], tags=["binomial distribution", "poisson distribution", "bernoulli", "geometric distribution", "multinomial"], lines=[
 ("bern","Flip a coin once. Heads or tails, yes or no. That is the Bernoulli distribution. One number says it all: the chance of yes.",.8,"One coin"),
 ("bin","Flip ten times, and count the heads. That is the binomial. Five is the most likely, but it happens only one time in four.",.9),
 ("bias","Give the coin a bias, and the whole hill moves.",1),
 ("geo","Another question. How many flips until the first heads? Half the time, one. A quarter of the time, two. Each bar is half the one before. That is the geometric.",1,"Waiting"),
 ("cat","A die has more than two results. One roll is a categorical. Roll it many times, and count each face, and you have a multinomial.",1,"More than two results"),
 ("ml","When a model picks the next word, it draws from a categorical. A die with a hundred thousand faces.",1),
 ("poi","Last one. Emails arrive at any time, three an hour on average. How many come in the next hour? That is the Poisson.",.9,"Counting arrivals"),
 ("zero","No email at all happens in five percent of the hours.",.9),
 ("limit","It is what a binomial becomes with very many tries, each very unlikely.",1),
 ("quiz","Your turn. You count the goals in a football match. Which one fits best?",4,"Your turn"),
 ("answer","The Poisson. Many moments, and a small chance in each.",.8),
 ("end","Do not learn the formulas first. Learn the question each one answers.",1)])

script("7.7-continuous-distributions", "Continuous distributions", yt="Uniform, Exponential, Gamma, Beta, Laplace, Student t in Pictures | ML Math 7.7",
 about="Continuous distributions are shapes with a story. A bus that comes on a schedule, a phone that may ring at any moment, a coin you do not trust, a world with wild surprises. This lesson gives each famous curve its story, so you can recognise it later.",
 learn=["Uniform and exponential waiting times", "Gamma as a sum of waits", "Beta and Dirichlet: beliefs about probabilities", "Laplace and Student t: sharp peaks and heavy tails", "Which curve to reach for, and when"],
 refs=[MML + " (chapter 6)", BH + " (chapters 5 and 8)", SEE], tags=["exponential distribution", "beta distribution", "gamma distribution", "student t distribution", "dirichlet"], lines=[
 ("uni","Every moment equally likely. A flat line. That is the uniform.",.7,"Waiting"),
 ("exp","A phone that can ring at any time. Short waits are common, long ones are rare. That is the exponential.",.9),
 ("mem","It has no memory. If you have waited ten minutes, the wait ahead looks just the same as at the start.",1),
 ("gam","Wait for three calls instead of one, and the waits add up to a hill. That is the gamma.",1),
 ("beta","Now a coin you do not trust. You saw seven heads and three tails. How likely is each possible bias? That is a beta. A curve of beliefs, between zero and one.",.9,"Beliefs about chances"),
 ("more","See ten times as many flips, and the curve gets narrow. You are more sure.",1),
 ("dir","Three results instead of two? The beliefs spread over a triangle. That is the Dirichlet.",1),
 ("lap","Some curves describe errors. The Laplace has a sharp peak. It expects many tiny errors, and a few big ones.",.9,"Errors and surprises"),
 ("stu","And Student's t looks like a bell, but with heavier tails. Surprises happen more often.",1),
 ("quiz","Your turn. You want to describe your belief about how often a shot goes in. Which curve?",4.5,"Your turn"),
 ("answer","The beta. It lives between zero and one, just like a chance.",.8),
 ("end","Each curve is a story about how the numbers came to be.",1)])

script("7.8-the-gaussian", "The Gaussian", yt="The Normal Distribution: Why the Bell Curve Has That Shape | ML Math 7.8",
 about="The bell curve is everywhere: in heights, in noise, in the starting weights of neural networks. This lesson takes its formula apart piece by piece, shows the sixty eight, ninety five rule, and turns any bell into one standard bell.",
 learn=["The two numbers that fix a Gaussian", "Reading its formula one piece at a time", "The 68, 95, 99.7 rule", "Standardizing with z-scores", "What happens when you add Gaussians"],
 refs=[MML + " (chapter 6)", BH + " (chapter 5)", "3Blue1Brown, central limit theorem and the Gaussian: https://www.3blue1brown.com/lessons/clt"], tags=["normal distribution", "gaussian distribution", "bell curve", "z score", "68 95 99.7 rule"], lines=[
 ("bell","Measure the height of many people, and the bars pile up into a bell. That is the Gaussian, or normal distribution.",.8,"The bell"),
 ("two","Two numbers describe it. The mean slides it. The standard deviation makes it wide or narrow.",1),
 ("build","Where does the shape come from? Start with the distance from the mean. Square it. Put a minus in front. Then take the exponential.",.9,"Building the formula"),
 ("shape","Close to the mean, almost nothing is lost. Far away, it dies very fast.",.9),
 ("norm","One number in front makes the area equal to one.",1),
 ("rule","Within one standard deviation, you find sixty eight percent. Within two, ninety five. Within three, nearly everyone.",1.1,"How much is where"),
 ("z","Say the mean is one hundred and seventy, and the standard deviation is eight. Someone of one eighty six is sixteen above. That is two standard deviations.",.9,"One bell for all"),
 ("std","Subtract the mean, divide by the standard deviation, and every bell becomes the same one.",1),
 ("sum","Add two independent bells, and you get a bell again. The variances add. So spreads of three and four make five, like a right triangle.",1.1,"Adding bells"),
 ("quiz","Your turn. The mean is one hundred, and the standard deviation is fifteen. How many people score above one hundred and thirty?",5,"Your turn"),
 ("answer","About two in a hundred. That is two standard deviations up, and half of the five percent outside.",.9),
 ("end","A mean, a spread, and the square of the distance. That is the bell.",1)])

script("7.9-joint-marginal-conditional", "Joint, marginal and conditional distributions", yt="Joint, Marginal and Conditional: One Table, Three Questions | ML Math 7.9",
 about="Weather on one side, how you travel on the other. One small table holds every answer. Add along it, and you get a marginal. Cut a row and rescale it, and you get a conditional. This lesson does both, first with a table and then with a smooth hill.",
 learn=["A joint distribution as a table that adds up to one", "Marginals: adding up what you do not care about", "Conditionals: one row, rescaled", "Checking for independence", "The same moves for continuous variables"],
 refs=[MML + " (chapter 6)", BH + " (chapter 7)", SEE], tags=["joint distribution", "marginal distribution", "conditional distribution", "marginalization"], lines=[
 ("table","Two questions about each day. Dry or rainy? Did you walk, take the bus, or drive?",.7,"One table"),
 ("joint","Every box has a share of the days, and together they make a hundred percent. This is the joint distribution.",1),
 ("marg","Do you only care about how you travel? Then add up each column. Thirty five, forty, twenty five.",.8,"Add up: marginals"),
 ("name","That is the marginal. We wrote it in the margin.",.9),
 ("cond","Now say it rains. Keep only that row. Five, twenty, fifteen.",.8,"Cut and rescale: conditionals"),
 ("scale","That adds up to forty, not a hundred. So divide by forty. Now half of the days go to the bus. That is a conditional.",1.1),
 ("ind","Are weather and travel independent? Then every row would look the same after rescaling. Here they do not.",1),
 ("hill","With smooth quantities, the table becomes a hill. Squash it flat against a wall, and you get a marginal. Cut a slice, and you get a conditional.",1.1,"The same with a hill"),
 ("ml","A model that predicts is a machine for conditionals. The answer, given the input.",.9),
 ("quiz","Your turn. Say it is dry. What is the chance that you walk?",5,"Your turn"),
 ("answer","One half. Thirty out of sixty.",.8),
 ("end","Add up to forget. Cut and rescale to learn.",1)])

script("7.10-covariance-correlation", "Covariance and correlation", yt="Covariance and Correlation as Red and Blue Rectangles | ML Math 7.10",
 about="Do two things rise together? Draw a rectangle from the average to every point, and let the signs decide. This lesson builds covariance from those rectangles, removes the units to get correlation, and shows two traps: a zero that hides a pattern, and a pattern that is not a cause.",
 learn=["Covariance as an average of signed rectangles", "Why its size depends on the units", "Correlation: covariance without units", "Zero correlation does not mean independent", "Correlation is not causation"],
 refs=[MML + " (chapter 6)", BH + " (chapter 7)", "Tyler Vigen, Spurious Correlations: https://www.tylervigen.com/spurious-correlations"], tags=["covariance", "correlation", "correlation vs causation", "statistics for machine learning"], lines=[
 ("cloud","Five days in a small shop. Warmer days to the right, more ice cream sold going up. Do they rise together?",.8,"Do they move together?"),
 ("cross","Draw a cross through the averages.",.7),
 ("rect","From the cross to each point, draw a rectangle. If both are above average, or both below, it counts as plus. If they disagree, it counts as minus.",1,"Signed rectangles"),
 ("cov","Here the areas are two, two, zero, zero and four. The average is one point six. That is the covariance.",1.1),
 ("units","But measure the ice cream in cents instead of euros, and the number is a hundred times bigger. Nothing real has changed.",1,"Remove the units"),
 ("corr","So divide by both standard deviations. Now it always lies between minus one and one. Here, zero point eight. That is the correlation.",1.1),
 ("range","At one, the points lie on a rising line. At zero, no line helps. At minus one, a falling line.",1.1),
 ("zero","Careful. These points follow a perfect curve, and the correlation is zero. It only sees lines.",1,"Two traps"),
 ("cause","And when ice cream sales go up, so do drownings. Ice cream is not the cause. Summer is.",1.1),
 ("quiz","Your turn. The covariance is six. The standard deviations are three and four. What is the correlation?",5,"Your turn"),
 ("answer","One half. Six, divided by twelve.",.8),
 ("end","Covariance gives the direction. Correlation gives the strength.",1)])

script("7.11-multivariate-gaussian", "The multivariate Gaussian", yt="The Multivariate Gaussian: Ellipses, Slices and Shadows | ML Math 7.11",
 about="In two dimensions the bell curve becomes a hill, and from above you see ellipses. This lesson shows how the covariance matrix shapes those ellipses, and the property that makes this distribution so loved in machine learning: every shadow and every slice is again a Gaussian.",
 learn=["The mean vector and the covariance matrix", "Why equal density means an ellipse", "Marginals: shadows that are again Gaussian", "Conditionals: slices that are again Gaussian", "How knowing one value sharpens the guess of another"],
 refs=[MML + " (chapter 6)", BH + " (chapter 7)", "Görtler, Kehlbeck and Deussen, A Visual Exploration of Gaussian Processes: https://distill.pub/2019/visual-exploration-gaussian-processes/"], tags=["multivariate gaussian", "covariance matrix", "gaussian conditional", "multivariate normal"], lines=[
 ("cloud","Measure two things about many people. Here, height and arm span. The points form a cloud, dense in the middle.",.8,"A bell in two dimensions"),
 ("hill","Seen from above, the bell is a hill, and the lines of equal height are ellipses.",1),
 ("mu","The mean vector says where the centre is.",.8,"Mean and covariance"),
 ("cov","The covariance matrix gives the shape. On its diagonal, the spread in each direction. Off the diagonal, how the two move together.",1),
 ("tilt","No covariance, and we have a circle. Turn it up, and the circle becomes a narrow, tilted ellipse.",1.1),
 ("marg","Look at only one of the two, and you see the shadow of the cloud. It is a bell again.",1,"Shadows and slices"),
 ("cond","Now say you know the height. It is one standard deviation above average. Cut the hill at that spot.",.8),
 ("slice","The slice is a bell too. With a correlation of zero point eight, its centre is at zero point eight.",.9),
 ("sharp","And it is narrower. The spread goes down from one to zero point six. Knowing one makes you surer about the other.",1.1),
 ("ml","Gaussian processes and Kalman filters are built on this one step. See something, cut, and get a sharper bell.",1),
 ("quiz","Your turn. Now the height is two standard deviations above average. What is the best guess for the arm span?",5,"Your turn"),
 ("answer","One point six above. The correlation, times two.",.8),
 ("end","Every shadow is a bell, and every slice is a bell.",1)])

script("7.12-transforming-random-variables", "Transforming random variables", yt="Change of Variables: Stretch the Line, Thin the Sand | ML Math 7.12",
 about="Take a random number and square it. What does its distribution look like now? This lesson pictures probability as sand on a rubber band: stretch the band and the sand gets thinner. From that comes the change of variables formula, and the idea behind normalizing flows.",
 learn=["How a function moves probability around", "Why stretching lowers the density", "The change of variables formula", "The Jacobian determinant in more dimensions", "How generative models use it"],
 refs=[MML + " (chapter 6)", BH + " (chapter 8)", "Papamakarios et al., Normalizing Flows for Probabilistic Modeling and Inference: https://arxiv.org/abs/1912.02762"], tags=["change of variables", "transforming random variables", "jacobian determinant", "normalizing flows"], lines=[
 ("sand","Pick a number between zero and one, all equally likely. Picture the chance as sand, spread evenly on a rubber band.",.8,"Sand on a rubber band"),
 ("double","Now double the number. The band is twice as long, with the same sand. So the sand is half as high.",1),
 ("rule","That is the whole idea. Stretch by two, divide by two. The area stays one.",1),
 ("square","Now square the number instead. Zero stays, one stays, but a half goes to a quarter.",.8,"Squaring"),
 ("half","So half of all the sand is now squeezed into the first quarter.",.9),
 ("dens","Near zero, the band is squeezed, and the sand piles up high. Near one, it is stretched, and the sand is thin.",1),
 ("form","How much is it stretched at each spot? That is the slope. So the new density is the old one, divided by the slope.",1.1,"The formula"),
 ("many","In two dimensions, small squares become small slanted boxes. How much their area grows is the determinant of the Jacobian.",1,"More dimensions"),
 ("ml","Normalizing flows do this many times. They start with a simple bell, and bend it, step by step, into the shape of real data.",1.1),
 ("quiz","Your turn. Pick evenly between zero and one, and multiply by four. How high is the new density?",4.5,"Your turn"),
 ("answer","One quarter. Four times as wide, so four times as low.",.8),
 ("end","Chance is never lost. It only gets thinner or thicker.",1)])

script("7.13-conditional-expectation", "Conditional expectation", yt="Conditional Expectation, the Tower Rule and Total Variance | ML Math 7.13",
 about="Two classes take the same test, with different averages. What is the average of the whole school, and where does the spread come from? This lesson answers both questions with one picture, and shows why the conditional expectation is what a good regression model tries to learn.",
 learn=["The average within a group", "The tower rule: average the averages, with weights", "The law of total variance: within plus between", "Conditional expectation as the best guess", "Why regression learns a conditional mean"],
 refs=[MML + " (chapter 6)", BH + " (chapter 9)"], tags=["conditional expectation", "tower rule", "law of total variance", "regression function"], lines=[
 ("two","Two classes take the same test. The red class has an average of seventy. The blue class, eighty.",.8,"An average for each group"),
 ("name","Those are conditional expectations. The average score, given the class.",.9),
 ("all","What is the average of the whole school? Not seventy five. The red class is bigger, with sixty percent of the students.",.8,"The tower rule"),
 ("tower","So weigh them. Sixty percent of seventy, plus forty percent of eighty. Seventy four. The average of the averages is the full average. That is the tower rule.",1.1),
 ("spread","And the spread? It has two sources. Inside each class, students differ. And the classes themselves differ.",.9,"Two kinds of spread"),
 ("within","The variance inside each class is one hundred.",.8),
 ("between","Between the class averages, it is twenty four. Add them. One hundred and twenty four. That is the law of total variance.",1.1),
 ("best","Now, why do we care? Say you must guess a score, and you pay for the square of your error.",.8,"The best guess"),
 ("guess","If you know the class, the cheapest guess is the class average. Always the conditional expectation.",1),
 ("ml","So a model trained on squared errors learns exactly this: the average answer, given the input.",1.1),
 ("quiz","Your turn. Flip a coin. Heads, you roll one die. Tails, you roll two, and add. What is the average result?",6,"Your turn"),
 ("answer","Five and a quarter. Halfway between three and a half and seven.",.8),
 ("end","Average inside the groups. Then average over the groups.",1)])

script("7.14-inequalities", "Inequalities", yt="Markov, Chebyshev and Jensen: Guarantees From Almost Nothing | ML Math 7.14",
 about="Sometimes all you know is an average. That is enough for a guarantee. This lesson explains three inequalities with pictures: Markov from an average, Chebyshev from a spread, and Jensen from a curve that bends upward, and shows why machine learning theory leans on them.",
 learn=["Markov's inequality: what an average alone can promise", "Chebyshev's inequality: a promise for any shape", "Jensen's inequality for curves that bend upward", "Why these bounds are loose but always true", "Where machine learning uses them"],
 refs=[MML + " (chapters 6 and 7)", BH + " (chapter 10)", "Shalev-Shwartz and Ben-David, Understanding Machine Learning (appendix B, free PDF): https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/"], tags=["markov inequality", "chebyshev inequality", "jensen inequality", "probability bounds"], lines=[
 ("wait","The average wait at a clinic is ten minutes. That is all you know. How many people can wait forty minutes or more?",.8,"Markov: only an average"),
 ("mark","At most one in four. If it were more, those people alone would push the average above ten.",1),
 ("rule","That is Markov's inequality. Average, divided by the limit. It needs no shape, only that waits are never negative.",1.1),
 ("cheb","If you also know the spread, you can promise more. At least three quarters of the values lie within two standard deviations.",.9,"Chebyshev: a spread too"),
 ("any","For a bell, it is ninety five percent. But Chebyshev holds for every shape, however strange.",1.1),
 ("jen","The third one is about curves. Take the square, a curve that bends upward. Two and six have an average of four, and four squared is sixteen.",.9,"Jensen: bending curves"),
 ("chord","But square them first, and then average. Four and thirty six give twenty. More.",.9),
 ("always","The straight line between two points always runs above the curve. So the average of the squares is never below the square of the average. That is Jensen.",1.1),
 ("ml","These three do real work. They promise how far a test score can be from the truth, and they give us losses that we can actually compute.",1.1),
 ("quiz","Your turn. The average is five minutes. At most what share of people waits fifty minutes or more?",4.5,"Your turn"),
 ("answer","One tenth. Five, divided by fifty.",.8),
 ("end","Know a little, and you can still promise something.",1)])

script("7.15-law-of-large-numbers-clt", "Convergence, the law of large numbers and the central limit theorem", yt="Law of Large Numbers and Central Limit Theorem, Animated | ML Math 7.15",
 about="One roll of a die is pure chance. The average of a thousand rolls is almost certain. This lesson shows the two great theorems behind that: averages settle down, and their errors take the shape of a bell, whatever you started with.",
 learn=["The law of large numbers", "What it means for random numbers to converge", "Why the error shrinks with the square root of the sample size", "The central limit theorem", "When these theorems fail"],
 refs=[MML + " (chapter 6)", BH + " (chapter 10)", "3Blue1Brown, central limit theorem: https://www.3blue1brown.com/lessons/clt"], tags=["law of large numbers", "central limit theorem", "convergence in probability", "standard error"], lines=[
 ("roll","Roll a die again and again, and keep track of the average.",.7,"Averages settle"),
 ("settle","At first it jumps around. Then it settles near three and a half.",.9),
 ("lln","Every new try takes another road, but they all end up in the same place. That is the law of large numbers.",1),
 ("conv","Pick any band around the true value, however thin. With enough rolls, leaving the band becomes as rare as you like. That is what it means to converge.",1.1),
 ("root","How fast? The error shrinks with the square root of the number of rolls. Four times the data, half the error.",1.1,"How fast"),
 ("one","Now look at the shape. One die is flat.",.6,"A bell from anything"),
 ("more","Add two dice, and you get a tent. Three, and it bends. Ten, and it is a bell.",1),
 ("clt","Start with something lopsided instead. Add enough of them, and it becomes a bell too. That is the central limit theorem.",1.1),
 ("why","It is why the bell is everywhere. Anything built from many small, independent pushes ends up looking like one.",1),
 ("fail","But it needs a finite spread. If single values can be wild enough, the average never settles.",1),
 ("quiz","Your turn. You want an error ten times smaller. How much more data do you need?",4.5,"Your turn"),
 ("answer","A hundred times more. The square root of a hundred is ten.",.8),
 ("end","One roll is chance. A thousand rolls are a pattern.",1)])

script("7.16-markov-chains", "Markov chains", yt="Markov Chains: Tomorrow Only Depends on Today | ML Math 7.16",
 about="Sunny or rainy? In this town, tomorrow only depends on today. That simple rule is a Markov chain, and it has a surprise: wherever you start, the long run looks the same. This lesson finds that long run with a matrix, and shows how the idea ranked the web.",
 learn=["States and transition probabilities", "The Markov property", "The transition matrix", "Stationary distributions", "PageRank as a walk on the web"],
 refs=[BH + " (chapter 11)", GS + " (chapter 11)", "Setosa, Markov Chains explained visually: https://setosa.io/ev/markov-chains/"], tags=["markov chain", "transition matrix", "stationary distribution", "pagerank"], lines=[
 ("town","In this town, a sunny day is followed by another sunny day nine times out of ten. A rainy day is followed by sun half of the time.",.8,"A town with two kinds of days"),
 ("walk","Start on a rainy day, and follow the arrows. Rain, sun, sun, sun, rain.",1),
 ("prop","Tomorrow depends only on today, not on last week. That is a Markov chain.",1),
 ("matrix","Put the numbers in a table. One row for each kind of day. This is the transition matrix, and each row adds up to one.",1,"The transition matrix"),
 ("step","It rains today. Tomorrow, the chance of sun is fifty percent. One day later, seventy. Then seventy eight.",1),
 ("long","It climbs, and then it stops. At five in six.",.9,"The long run"),
 ("other","Start on a sunny day instead, and you come down to the same place. The start is forgotten.",1),
 ("stat","This balance is the stationary distribution. One more step does not change it.",1.1),
 ("ml","Imagine someone who clicks on links at random. The share of time spent on each page was the first idea behind Google's ranking.",1.1,"A walk on the web"),
 ("quiz","Your turn. In another town, both kinds of days stay the same eight times out of ten. In the long run, how often is it sunny?",5,"Your turn"),
 ("answer","Half of the time. The two sides are the same, so nothing pulls either way.",.8),
 ("end","Only today matters. And in the long run, not even today.",1)])

script("7.17-random-processes", "Random processes", yt="Random Walks, Brownian Motion and Gaussian Processes in Pictures | ML Math 7.17",
 about="So far a random draw gave one number. Now it gives a whole path. This lesson walks through the famous random processes, from a coin-flip walk to Brownian motion, arrivals, random curves and fair games, and shows where machine learning uses each of them.",
 learn=["Random walks, and why they spread with a square root", "Brownian motion as the limit of tiny steps", "The Poisson process of arrivals", "Gaussian processes: a distribution over curves", "Martingales as fair games"],
 refs=[BH + " (chapters 11 and 13)", GS + " (chapter 12)", "Rasmussen and Williams, Gaussian Processes for Machine Learning (free PDF): https://gaussianprocess.org/gpml/", "Ho, Jain and Abbeel, Denoising Diffusion Probabilistic Models: https://arxiv.org/abs/2006.11239"], tags=["random walk", "brownian motion", "gaussian process", "poisson process", "martingale"], lines=[
 ("walk","Flip a coin at every step. Heads, one up. Tails, one down. That is a random walk.",.8,"The random walk"),
 ("many","Do it many times. On average, you go nowhere. But the paths spread out.",.9),
 ("root","After one hundred steps, a typical distance is ten. After four hundred, twenty. The spread grows with the square root.",1.1),
 ("brown","Make the steps smaller and smaller, and faster and faster. The path becomes Brownian motion. Jagged, however close you look.",1,"Smaller and smaller steps"),
 ("ml","Diffusion models use this to make pictures. They add noise step by step, and learn to walk back.",1.1),
 ("poi","Other processes count. Calls arrive at random moments, and the count jumps by one. That is a Poisson process.",1,"Counting arrivals"),
 ("gp","And some draw whole curves. Every draw from a Gaussian process is a smooth, random curve.",.9,"Random curves"),
 ("data","Tell it a few points, and only the curves that pass through them remain. Between the points, it knows how unsure it is.",1.1),
 ("mart","Last, a fair game. Your best guess for tomorrow's money is what you have today. That is a martingale. No clever way of betting changes it.",1.1,"A fair game"),
 ("quiz","Your turn. A random walk takes nine hundred steps. What is a typical distance from the start?",4.5,"Your turn"),
 ("answer","Thirty. The square root of nine hundred.",.8),
 ("end","One draw, one whole path.",1)])

# ================================================================ pages
r = lambda s: f"<span class='red'>{s}</span>"
b = lambda s: f"<span class='blue'>{s}</span>"
g = lambda s: f"<span class='shade'>{s}</span>"
# Drawing parts that several of these lessons use.
C = r'''const RED = "#c8381a", BLUE = "#1f5fa8", GOLD = "#e2a413", INK = "#22252b", PALE = "#d9d1c0";
const T = (x, y, s, cls = "", p = "art", a = "middle") => add("text", { x, y, "text-anchor": a, class: cls, text: s }, p);
const box = (x, y, w, h, fill, p, more = {}) => add("rect", { x, y, width: w, height: h, fill, ...more }, p);
const grp = (p = "art") => add("g", {}, p), ln = (d, stroke, w, p, more = {}) => add("path", { d, fill: "none", stroke, "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round", ...more }, p);
const rng = (s) => () => { s = (s + 0x6d2b79f5) | 0; let v = Math.imul(s ^ (s >>> 15), 1 | s); v = (v + Math.imul(v ^ (v >>> 7), 61 | v)) ^ v; return ((v ^ (v >>> 14)) >>> 0) / 4294967296; };
const gauss = (u) => () => Math.sqrt(-2 * Math.log(1 - u())) * Math.cos(2 * Math.PI * u());
const bell = (x, m = 0, s = 1) => Math.exp(-0.5 * ((x - m) / s) ** 2) / (s * Math.sqrt(2 * Math.PI));
const mix = (a, c, k) => a + (c - a) * k, lerp = (p, q, k) => p.map((v, i) => mix(v, q[i], k));
// The region under f between a and c, drawn on plane P.
const under = (P, f, a, c, n = 120) => { if (c - a < 1e-6) return ""; let d = `M${P.X(a).toFixed(1)} ${P.Y(0).toFixed(1)}`; for (let i = 0; i <= n; i++) { const x = a + ((c - a) * i) / n; d += `L${P.X(x).toFixed(1)} ${P.Y(f(x)).toFixed(1)}`; } return d + `L${P.X(c).toFixed(1)} ${P.Y(0).toFixed(1)}Z`; };
// Bars standing on y = base: x of the first, step, width.
const bars = (n, x0, dx, w, base, fill, p) => { const e = Array.from({ length: n }, (_, i) => box(x0 + i * dx, base, w, 0, fill, p)); return (i, h) => set(e[i], { y: base - h, height: Math.max(0, h) }); };
const base = (x1, x2, y, p) => ln(`M${x1} ${y}H${x2}`, INK, 5, p);
'''
fact = "const choose = (n, k) => { let c = 1; for (let i = 0; i < k; i++) c = (c * (n - i)) / (i + 1); return c; };\n"

# ---------------------------------------------------------------- 7.1
page("7.1-sample-spaces-events", "Sample spaces, events and the axioms", "space-0.3",
 d(330,"say",g("sample space") + ": everything that can happen","space:sample","event-0.3")
 + d(330,"eq",r("sum is 7"),"event:seven","over-0.3") + d(450,"eq",frac("6","36") + " = " + frac("1","6"),"prob:six#2","double-0.3") + d(440,"eq",b("double"),"double:doubles","over-0.3") + d(590,"eq",frac("6 + 6","36") + " = " + frac("12","36"),"add:twelve","over-0.3")
 + d(330,"eq",b("double"),"over:doubles","rules-0.3") + d(440,"eq",g("10 or more"),"over:ten","rules-0.3") + d(590,"eq","6 + 6 − 2 = 10","fix:once","rules-0.3")
 + d(260,"say","1. No chance is below 0","rules:no","ml-0.3") + d(480,"say","2. It all adds up to 1","rules:everything","ml-0.3") + d(700,"say","3. No overlap? Add","rules:share","ml-0.3")
 + d(400,"say","the next word: chances that add up to 1","ml:one","quiz-0.4"),
 [(385,"say","chance that the sum is " + r("not 7") + "?")], [(640,"eq","1 − " + frac("1","6") + " = " + frac("5","6"),"answer")],
 "Draw everything that can happen. Then count", "7.2 Conditional probability and independence", C + r'''
const G = grp(), S = 130, x0 = 240, y0 = 195, tiles = [];
for (let i = 1; i <= 6; i++) { T(x0 + (i - 0.5) * S, y0 - 30, i, "red", G); T(x0 - 45, y0 + (i - 0.5) * S + 18, i, "blue", G); }
T(x0 + 3 * S, 82, "red die", "red sm", G); add("text", { transform: `translate(130 ${y0 + 3 * S}) rotate(-90)`, "text-anchor": "middle", class: "blue sm", text: "blue die" }, G);
for (let j = 1; j <= 6; j++) for (let i = 1; i <= 6; i++) { const x = x0 + (i - 1) * S, y = y0 + (j - 1) * S, e = grp(G); box(x + 5, y + 5, S - 10, S - 10, "#fffdf7", e, { rx: 10, stroke: PALE, "stroke-width": 4 }); const l = { gold: box(x + 5, y + 5, S - 10, S - 10, GOLD, e, { rx: 10 }), blue: box(x + 5, y + 5, S - 10, S - 10, BLUE, e, { rx: 10 }), red: box(x + 5, y + 5, S - 10, S - 10, RED, e, { rx: 10 }) }; const dark = T(x + S / 2, y + S / 2 + 18, i + j, "bare", e), lite = T(x + S / 2, y + S / 2 + 18, i + j, "on", e); tiles.push({ i, j, e, l, dark, lite, k: i + j - 2 }); }
const W = grp(); T(130, 210, "The cat sat on the …", "lg", W, "start"); const words = [["mat", 0.5], ["sofa", 0.2], ["floor", 0.15], ["roof", 0.1], ["others", 0.05]].map(([w, p], i) => { const y = 350 + i * 130; T(330, y + 18, w, "", W, "end"); return [box(370, y - 38, 0, 76, i ? INK : RED, W), T(0, y + 17, p.toFixed(2), "sm q", W, "start"), p]; });
lesson((t) => {
  set(G, { o: show(0.1, "ml-0.3") + go("quiz", 0.4) }); const num = go("event:sum", 0.6), quiz = t > at("quiz-0.3");
  tiles.forEach((c) => {
    const in7 = c.i + c.j === 7, dbl = c.i === c.j, ten = c.i + c.j >= 10, w = c.k * 0.05;
    const red = in7 ? show(`event:seven+${w}`, "over-0.3") + go("quiz:seven") : 0, blue = quiz ? (in7 ? 0 : go(`answer:everything+${w}`)) : dbl ? show(`double:doubles+${w}`, "rules-0.3") : 0, gold = quiz ? 0 : ten ? show(`over:ten+${w * 0.5}`, "rules-0.3") : 0, all = quiz ? 0 : show(`rules:everything+${w}`, "ml-0.3") * 0.35, both = dbl && ten ? gold : 0;
    set(c.e, { o: go(`roll:six+${w * 2}`, 0.3) }); set(c.l.red, { o: red }); set(c.l.gold, { o: Math.max(gold, all) }); const s = S - 10 - 46 * both, q = 5 + 23 * both; set(c.l.blue, { o: blue, x: x0 + (c.i - 1) * S + q, y: y0 + (c.j - 1) * S + q, width: s, height: s });
    const on = Math.max(red, blue); set(c.dark, { o: num * (1 - on) }); set(c.lite, { o: num * on });
  });
  set(W, { o: show("ml", "quiz-0.4") }); words.forEach(([e, l, p], i) => { const k = go(`ml:chance+${i * 0.12}`, 0.7); set(e, { width: 900 * p * k }); set(l, { x: 390 + 900 * p * k, o: k }); });
});''')

# ---------------------------------------------------------------- 7.2
page("7.2-conditional-probability", "Conditional probability and independence", "look-0.3",
 d(330,"eq","rain: " + b("30%"),"look","name-0.3") + d(480,"eq","rain, given clouds:","given:among","name-0.3","font-size: 76px") + d(590,"big",b("50%"),"given:half","name-0.3")
 + d(330,"eq","P(" + b("rain") + " | clouds)","name:conditional","coin-0.3") + d(500,"eq","= " + frac("both","clouds") + " = " + frac("25","50"),"rule:both","coin-0.3") + d(760,"eq","both = 0.5 × 0.5","prod:times","coin-0.3","font-size: 84px")
 + d(330,"say",g("independent") + ": knowing one tells you nothing about the other","ind:independent","ml-0.3") + d(640,"eq","just multiply","ind:multiply","ml-0.3")
 + d(400,"say","a chain of conditional chances","ml:chain","quiz-0.4"),
 [(385,"eq","P(clouds | " + b("rain") + ")")], [(640,"eq",frac("25","30") + " = " + frac("5","6"),"answer")],
 "New knowledge shrinks the world. Then count again", "7.3 Bayes’ rule", C + r'''
const G = grp(), S = 84, x0 = 140, y0 = 150, cells = [], cloudWash = box(x0 - 8, y0 - 8, 5 * S + 8, 10 * S + 16, "#b9b7b0", G, { rx: 12 });
let nr = 0, nd = 0; for (let j = 0; j < 10; j++) for (let i = 0; i < 10; i++) { const cloudy = i < 5, rain = cloudy ? j >= 5 : j === 9, e = grp(G), x = x0 + i * S, y = y0 + j * S; box(x + 5, y + 5, S - 10, S - 10, "#fffdf7", e, { rx: 9, stroke: PALE, "stroke-width": 3 }); const k = rain ? nr++ : nd++, bl = rain ? box(x + 5, y + 5, S - 10, S - 10, BLUE, e, { rx: 9 }) : null, coin = k % 2 ? null : add("circle", { cx: x + S / 2, cy: y + S / 2, r: 0, fill: GOLD, stroke: INK, "stroke-width": 3 }, e); cells.push({ e, bl, coin, cloudy, rain, i, j }); }
const cl = T(x0 + 2.5 * S, 118, "clouds", "", G), cr = T(x0 + 7.5 * S, 118, "clear", "q", G), key = T(x0 + 7.5 * S, 118, "", "q", G);
const M = grp(), steps = [["P(the)", 230], ["× P(cat | the)", 400], ["× P(sat | the cat)", 570], ["× P(on | the cat sat)", 740]].map(([s, y]) => T(130, y, s, "lg", M, "start"));
lesson((t) => {
  set(G, { o: show(0.1, "ml-0.3") + go("quiz", 0.4) }); const quiz = t > at("quiz-0.3"), cloud = quiz ? go("quiz:cloudy") : show("look:clouds", "coin-0.3"), only = quiz ? 0 : show("given:other", "coin-0.4", 0.7), wet = quiz ? go("quiz:given", 0.7) : 0;
  set(cloudWash, { o: cloud * 0.9, y: y0 - 8 + 5 * S * wet, height: 10 * S + 16 - 5 * S * wet }); set(cl, { o: cloud }); set(cr, { o: cloud });
  cells.forEach((c, n) => { set(c.e, { o: go(0.3 + n * 0.012, 0.3) * (1 - 0.85 * only * (c.cloudy ? 0 : 1)) * (1 - 0.8 * wet * (c.rain ? 0 : 1)) }); if (c.bl) set(c.bl, { o: quiz ? 1 : go(`days:thirty+${(c.i + c.j) * 0.03}`, 0.3) }); if (c.coin) set(c.coin, { r: 19 * show(`coin:heads+${(c.i + c.j) * 0.04}`, "ml-0.4", 0.3) }); });
  set(M, { o: show("ml", "quiz-0.4") }); steps.forEach((e, i) => set(e, { o: go(["ml", "ml:chain", "ml:next", "ml:given"][i]) }));
});''')

# ---------------------------------------------------------------- 7.3
page("7.3-bayes-rule", "Bayes’ rule", "test:catches-0.6",
 d(300,"say","1 in 100 is " + r("ill"),"test:catches","crowd-0.3") + d(420,"say","ill: 9 of 10 test positive","test:nine","crowd-0.3") + d(610,"say","healthy: 1 of 10 has a " + g("false alarm"),"test:false","crowd-0.3") + d(830,"say","positive: are you ill?","you","crowd-0.3")
 + d(330,"eq",r("10 ill"),"crowd:ten","rule-0.3") + d(440,"eq",r("9 found"),"sick:nine","rule-0.3") + d(550,"eq",g("99 false alarms"),"well:ninety#2","rule-0.3") + d(700,"eq",frac(r("9"),"108") + " ≈ " + r("8%"),"both:twelve","rule-0.3")
 + d(330,"eq",frac(r("ill and positive"),"everyone positive"),"rule:ill","names-0.3","font-size: 80px")
 + d(330,"eq","prior: 1%","names:prior","quiz-0.4") + d(440,"eq","likelihood: 90%","names:likelihood","quiz-0.4") + d(550,"eq",r("posterior: 8%"),"names:posterior","quiz-0.4") + d(700,"eq",r("second test: 45%"),"again:forty","quiz-0.4"),
 [(385,"say","1 in 10 is ill, and your test is positive")], [(640,"eq",frac(r("9"),r("9") + " + " + g("9")) + " = 50%","answer:hundred")],
 "Evidence updates what you knew", "7.4 Random variables", C + r'''
const K = grp(), folk = Array.from({ length: 100 }, (_, i) => add("circle", { cx: 160 + (i % 10) * 90, cy: 130 + Math.floor(i / 10) * 90, r: 26, fill: "#a9a69d" }, K));
const G = grp(), rand = rng(5), order = Array.from({ length: 1000 }, (_, i) => [rand(), i]).sort((p, q) => p[0] - q[0]).map((p) => p[1]), kind = {}; order.forEach((i, k) => (kind[i] = k)); // 0 to 8 ill and found, 9 ill and missed, 10 to 108 false alarms
const dots = Array.from({ length: 1000 }, (_, i) => { const k = kind[i], x = 110 + (i % 40) * 23, y = 90 + Math.floor(i / 40) * 23; return { k, x, y, e: add("circle", { cx: x, cy: y, r: 8, fill: "#a9a69d" }, G) }; }); dots.filter((c) => c.k < 109).forEach((c) => G.appendChild(c.e));
const slot = (k) => { const n = k < 9 ? k : k - 1; return [130 + (n % 18) * 50, 740 + Math.floor(n / 18) * 48]; };
const B = grp(); base(130, 1000, 880, B); const bar = [[230, "before", 0.01], [510, "one test", 9 / 108], [790, "two tests", 0.45]].map(([x, s, p]) => { T(x + 60, 955, s, "sm q", B); return [box(x - 40, 880, 200, 0, RED, B), T(x + 60, 0, "", "lg", B), p]; });
const H = grp(), few = Array.from({ length: 100 }, (_, i) => add("circle", { cx: 160 + (i % 10) * 90, cy: 130 + Math.floor(i / 10) * 90, r: 26, fill: "#a9a69d" }, H));
lesson((t) => {
  set(K, { o: show(0.1, "crowd-0.3") }); folk.forEach((e, i) => set(e, { fill: i === 34 && t > at("test:hundred") ? RED : "#a9a69d", r: 26 + (i === 34 ? 10 * go("test:hundred", 0.4) : 0), o: go(0.2 + i * 0.006, 0.3) }));
  set(G, { o: show("crowd", "names-0.3") }); const mv = go("both:people", 1.2);
  dots.forEach((c, i) => { if (c.k > 108) { set(c.e, { o: 1 - 0.55 * mv }); return; } const ill = c.k < 10, seen = ill ? go("crowd:ten", 0.4) : go(`well:false+${((c.k - 10) * 0.012).toFixed(3)}`, 0.3), found = c.k < 9 ? go("sick:nine", 0.4) : 0; if (c.k === 9) { set(c.e, { fill: seen > 0.5 ? RED : "#a9a69d", r: 8 + 5 * seen, o: 1 - 0.55 * mv }); return; } const [sx, sy] = slot(c.k); set(c.e, { cx: mix(c.x, sx, mv), cy: mix(c.y, sy, mv), r: 8 + 5 * seen + 4 * mv, fill: seen > 0.5 ? (ill ? RED : GOLD) : "#a9a69d", stroke: INK, "stroke-width": 4 * Math.max(found, ill ? 0 : seen) }); });
  set(B, { o: show("names", "quiz-0.4") }); const ks = [go("names:prior", 0.7), go("names:posterior", 0.9), go("again:forty", 1)]; bar.forEach(([e, l, p], i) => { const h = 1500 * p * ks[i]; set(e, { y: 880 - h, height: h }); set(l, { y: 850 - h, text: fix(100 * p * ks[i], 0) + "%", o: ks[i] > 0 ? 1 : 0 }); });
  set(H, { o: go("quiz", 0.4) }); few.forEach((e, i) => { const c = i % 10, row = Math.floor(i / 10), ill = row === 0, pos = ill ? c < 9 : c === 4; set(e, { fill: ill && t > at("quiz:ill") ? RED : pos && !ill && t > at("answer:false") ? GOLD : "#a9a69d", o: t > at("answer:hundred") ? 1 - 0.75 * go("answer:hundred") * (pos ? 0 : 1) : 1, stroke: INK, "stroke-width": pos ? 6 * go("answer:nine", 0.4) : 0 }); });
});''')

# ---------------------------------------------------------------- 7.4
page("7.4-random-variables", "Random variables", "pmf-0.3",
 d(330,"say","one bar for each value: the " + g("mass function"),"pmf:seven","bus-0.3") + d(660,"say","all bars add up to 1","mass:add","bus-0.3")
 + d(330,"say","exactly 3 minutes: chance 0","point:zero","dens-0.3") + d(330,"say","height: " + g("density") + "<br>area: chance","dens:height","tall-0.3") + d(580,"eq","3 × 0.1 = " + r("30%"),"area:thirty","tall-0.3")
 + d(330,"eq","0.5 × 2 = 1","tall:area","cdf-0.3") + d(330,"say","the " + g("cumulative distribution") + ": chance so far","cdf:running","quiz-0.4"),
 [(385,"say","longer than 8 minutes?")], [(640,"eq","2 × 0.1 = " + r("20%"),"answer")],
 "Count bars, or measure area. It adds up to 1", "7.5 Expectation, variance and moments", C + r'''
const G = grp(), sq = []; for (let j = 1; j <= 6; j++) for (let i = 1; i <= 6; i++) { const s = i + j, h = Math.min(i, 13 - s - 0) , lvl = s <= 7 ? i - 1 : 6 - i, e = box(0, 0, 72, 72, INK, G, { rx: 8 }), l = T(0, 0, s, "on sm", G); sq.push({ a: [250 + (i - 1) * 110, 180 + (j - 1) * 110], z: [112 + (s - 2) * 82, 820 - lvl * 82], s, e, l }); }
const sums = Array.from({ length: 11 }, (_, i) => T(148 + i * 82, 965, i + 2, "sm q", G)), floor = base(100, 1015, 904, G);
const A = grp(), P = plane({ x: [0, 10], y: [0, 0.2], step: [0, 0], box: [130, 180, 850, 560], parent: A }), sand = add("path", { fill: "#efd08c", stroke: GOLD, "stroke-width": 5 }, A), hot = add("path", { fill: RED }, A), pin = ln(`M${P.X(3)} ${P.Y(0) - 150}V${P.Y(0.12)}`, RED, 5, A); base(130, 980, P.Y(0), A); for (let v = 0; v <= 10; v += 2) T(P.X(v), P.Y(0) + 66, v, "sm q", A); const hh = T(118, P.Y(0.1) + 16, "0.1", "sm q", A, "end"); T(555, P.Y(0) + 150, "minutes until the bus", "q", A);
const bus = grp(A); box(-75, -128, 150, 92, RED, bus, { rx: 16 }); for (const x of [-56, -14, 28]) box(x, -112, 32, 34, "#f4efe4", bus, { rx: 5 }); for (const x of [-42, 42]) add("circle", { cx: x, cy: -30, r: 20, fill: INK, stroke: "#f4efe4", "stroke-width": 5 }, bus);
const N = grp(); base(130, 980, 860, N); box(480, 260, 150, 600, "#efd08c", N, { stroke: GOLD, "stroke-width": 6 }); T(555, 925, "0.5 wide", "sm q", N); T(660, 570, "2 high", "sm q", N, "start");
const D = grp(), U = plane({ x: [0, 10], y: [0, 0.2], step: [0, 0], box: [130, 60, 850, 400], parent: D }), V = plane({ x: [0, 10], y: [0, 1], step: [2, 0.5], box: [130, 560, 850, 380], parent: D }), us = add("path", { fill: "#efd08c", stroke: GOLD, "stroke-width": 5 }, D), uh = add("path", { fill: RED, "fill-opacity": 0.8 }, D), vc = add("path", { fill: "none", stroke: RED, "stroke-width": 12, "stroke-linecap": "round" }, D), vd = add("circle", { r: 17, fill: RED }, D); base(130, 980, U.Y(0), D); T(118, V.Y(1) + 16, "1", "sm q", D, "end"); T(118, V.Y(0) + 8, "0", "sm q", D, "end"); for (let v = 0; v <= 10; v += 2) T(V.X(v), V.Y(0) + 62, v, "sm q", D);
const E = grp(), Z = plane({ x: [1, 13], y: [0, 1], step: [0, 0.5], box: [130, 160, 850, 700], parent: E }), st = add("path", { fill: "none", stroke: RED, "stroke-width": 12 }, E); T(118, Z.Y(1) + 16, "1", "sm q", E, "end"); T(118, Z.Y(0) + 8, "0", "sm q", E, "end"); for (let v = 2; v <= 12; v++) T(Z.X(v), Z.Y(0) + 62, v, "sm q", E); let cum = 0, dd = `M${Z.X(1)} ${Z.Y(0)}`; for (let v = 2; v <= 12; v++) { cum += (6 - Math.abs(7 - v)) / 36; dd += `H${Z.X(v)}V${Z.Y(cum)}`; } set(st, { d: dd + `H${Z.X(13)}`, pathLength: 1, "stroke-dasharray": 1 });
lesson((t) => {
  set(G, { o: show(0.1, "bus-0.3") }); const mv = go("pmf", 1.4); sq.forEach((c, i) => { const [x, y] = lerp(c.a, c.z, mv), seven = c.s === 7 ? go("pmf:seven") * (1 - go("mass")) : 0; set(c.e, { x, y, o: go(0.3 + i * 0.03, 0.3), fill: seven > 0.5 ? RED : INK }); set(c.l, { x: x + 36, y: y + 52, o: go("dice:sum") }); }); sums.forEach((e) => set(e, { o: go("pmf:same") })); set(floor, { o: mv });
  const quiz = t > at("quiz-0.3"); set(A, { o: show("bus", "tall-0.3") + go("quiz", 0.4) }); const f = () => 0.1, all = quiz ? 1 : go("dens:sand", 1); set(sand, { d: under(P, f, 0, 10 * all, 2), o: all > 0 ? 1 : 0 }); set(hh, { o: quiz ? 1 : go("dens:height") }); set(bus, { transform: `translate(${P.X(track(0.8, ["bus:comes", 1.1, 7.4], ["bus:next", 1, 4.6], ["bus:equally", 1, 9.2], ["point:exactly", 1.2, 3])).toFixed(1)} ${P.Y(0) - 8})`, o: quiz ? 0 : go("bus:bus") * (1 - go("dens-0.2")) }); set(pin, { o: show("point:three", "dens-0.2") });
  set(hot, { d: quiz ? under(P, f, 10 - 2 * go("answer:two", 0.8), 10, 2) : under(P, f, 2, 2 + 3 * go("area:two", 0.9), 2) });
  set(N, { o: show("tall", "cdf-0.3") }); set(D, { o: show("cdf", "both:dice-0.5") }); const x = 10 * line("cdf:add", at("cdf.end") - at("cdf:add") + 0.4); set(us, { d: under(U, f, 0, 10, 2) }); set(uh, { d: under(U, f, 0, x, 2) }); set(vc, { d: x > 0.01 ? `M${V.X(0)} ${V.Y(0)}L${V.X(x)} ${V.Y(x / 10)}` : "" }); set(vd, { cx: V.X(x), cy: V.Y(x / 10) });
  set(E, { o: show("both:dice", "quiz-0.4") }); set(st, { "stroke-dashoffset": 1 - line("both:dice", 2.2) });
});''')

# ---------------------------------------------------------------- 7.5
page("7.5-expectation-variance-moments", "Expectation, variance and moments", "mean-0.4",
 d(330,"say",g("expected value"),"mean:expected","spread-0.3") + d(430,"eq","1×" + frac("1","6") + " + … + 6×" + frac("1","6"),"mean:chance","spread-0.3","font-size: 76px") + d(620,"eq","= " + r("3.5"),"mean:added","spread-0.3")
 + d(330,"say",g("variance") + ": the average square","spread:variance","lin-0.3") + d(520,"eq","≈ 2.9","spread:two","lin-0.3") + d(660,"say",g("standard deviation"),"sd:standard","lin-0.3") + d(760,"eq","√2.9 ≈ " + r("1.7"),"sd:one","lin-0.3")
 + d(330,"say","averages always add","lin:add","mom-0.3") + d(480,"say","variances add if " + g("independent"),"dep:variances","mom-0.3")
 + d(330,"say","1st: the centre","mom:centre","mgf-0.3") + d(450,"say","2nd: the spread","mom:spread","mgf-0.3") + d(570,"say","3rd: the lean","mom:leans","mgf-0.3")
 + d(330,"eq","M(t) = E[e<sup>tX</sup>]","mgf:generating","quiz-0.4") + d(480,"say","slope at 0: " + r("3.5"),"mgf:slope","quiz-0.4"),
 [(385,"say","heads: +4, tails: −2.<br>On average?")], [(640,"eq","4×" + frac("1","2") + " − 2×" + frac("1","2") + " = " + r("1"),"answer")],
 "Mean: where. Variance: how far", "7.6 Discrete distributions", C + r'''
const G = grp(), beam = grp(G), X = (v) => 105 + v * 130, tp = 640; box(X(0.5), tp, 6 * 130, 16, INK, beam); const wts = [1, 2, 3, 4, 5, 6].map((v) => { const e = grp(beam); box(X(v) - 50, tp - 102, 100, 100, BLUE, e, { rx: 12 }); T(X(v), tp - 32, v, "lg on", e); return e; }), tri = add("path", { fill: RED }, G), tl = T(0, tp + 205, "", "red lg", G);
const S = grp(), Y0 = 760, U = 150, sx = (v) => 560 + (v - 3.5) * U, sqs = [6, 5, 4, 1, 2, 3].map((v) => { const w = Math.abs(v - 3.5) * U; const e = box(Math.min(sx(v), sx(3.5)), Y0 - w, w, w, v > 3.5 ? RED : BLUE, S, { "fill-opacity": 0.22, stroke: v > 3.5 ? RED : BLUE, "stroke-width": 5 }); return e; }); base(130, 990, Y0, S); for (let v = 1; v <= 6; v++) { add("circle", { cx: sx(v), cy: Y0, r: 13, fill: INK }, S); T(sx(v), Y0 + 70, v, "", S); } const mid = ln(`M${sx(3.5)} ${Y0 + 20}V330`, INK, 5, S, { "stroke-dasharray": "3 14" }), band = box(sx(3.5 - 1.708), Y0 + 100, 2 * 1.708 * U, 34, GOLD, S, { rx: 8 }), bt = T(560, Y0 + 195, "1.7 each way", "shade", S);
const D = grp(), die = (x, y, s, p) => { const e = grp(p); box(x - s / 2, y - s / 2, s, s, "#fffdf7", e, { rx: s / 7, stroke: INK, "stroke-width": 6 }); T(x, y + s * 0.14, "3.5", s > 120 ? "" : "sm", e); return e; }, d2 = [die(380, 240, 170, D), die(690, 240, 170, D)], plus = T(535, 258, "+", "lg", D), glue = box(465, 215, 140, 50, GOLD, D), two = T(535, 420, "= 7", "lg red", D), d10 = Array.from({ length: 10 }, (_, i) => die(185 + (i % 5) * 180, 610 + Math.floor(i / 5) * 150, 120, D)), ten = T(535, 930, "= 35", "lg red", D);
const M = grp(), P = plane({ x: [0, 10], y: [0, 0.32], step: [0, 0], box: [130, 200, 860, 600], parent: M }), gam = (x) => (x <= 0 ? 0 : (x ** 2 * Math.exp(-x / 1.25)) / (2 * 1.25 ** 3)), hump = add("path", { fill: "#b9cbe0", stroke: BLUE, "stroke-width": 7 }, M); base(130, 990, P.Y(0), M); const cen = ln(`M${P.X(3.75)} ${P.Y(0)}V${P.Y(0.25)}`, RED, 9, M), ct = T(P.X(3.75), P.Y(0) + 62, "centre", "red", M), wide = add("path", { d: arrow(P.X(3.75), 860 + 30, P.X(3.75 + 2.165), 890, 10) + arrow(P.X(3.75), 890, P.X(3.75 - 2.165), 890, 10), fill: GOLD }, M), wt = T(P.X(3.75), 968, "spread", "shade", M), lean = add("path", { d: arrow(P.X(6), 490, P.X(8.7), 670, 14), fill: INK }, M), lt = T(P.X(7.7), 440, "long tail: leans right", "", M);
const F = grp(), Q = plane({ x: [-1, 0.6], y: [0, 9], step: [0.5, 1], box: [130, 130, 860, 800], parent: F }), mg = (x) => { let s = 0; for (let k = 1; k <= 6; k++) s += Math.exp(k * x) / 6; return s; }, cu = ln("", BLUE, 12, F), tan = ln(`M${Q.X(-0.28)} ${Q.Y(1 - 3.5 * 0.28)}L${Q.X(0.6)} ${Q.Y(1 + 2.1)}`, RED, 9, F), dot = add("circle", { cx: Q.X(0), cy: Q.Y(1), r: 18, fill: RED }, F); T(Q.X(0) - 20, Q.Y(0) + 60, "0", "sm q", F); T(Q.X(0.6), Q.Y(0) + 60, "t", "q", F, "end"); T(Q.X(0) - 22, Q.Y(1) - 34, "1", "sm q", F, "end");
const H = grp(), qx = (v) => 560 + (v - 1) * 110, qb = grp(H); box(qx(-3), 600, 8 * 110, 16, INK, qb); for (const [v, s, c] of [[-2, "−2", BLUE], [4, "+4", RED]]) { box(qx(v) - 70, 458, 140, 140, c, qb, { rx: 14 }); T(qx(v), 556, s, "lg on", qb); } const qt = add("path", { fill: INK }, H), qn = T(0, 790, "1", "lg", H);
lesson((t) => {
  set(G, { o: show(0.1, "spread-0.3") }); wts.forEach((e, i) => set(e, { o: go(0.3 + i * 0.15) })); const f = track(2, ["plank:where", 1.4, 5], ["mean", 1.2, 3.5]), tilt = Math.max(-7, Math.min(7, (3.5 - f) * 6)) * go("plank:where-0.6", 0.5); set(beam, { transform: `rotate(${tilt} ${X(f)} ${tp + 16})` }); set(tri, { d: `M${X(f)} ${tp + 18}l60 100h-120Z` }); set(tl, { x: X(f), text: f.toFixed(1), o: go("mean:three", 0.4) });
  set(S, { o: show("spread", "lin-0.3") }); sqs.forEach((e, i) => set(e, { o: go(`spread:square+${i * 0.15}`) })); set(mid, { o: go("spread:middle") }); set(band, { o: go("sd:standard") }); set(bt, { o: go("sd:one") });
  set(D, { o: show("lin", "mom-0.3") }); d2.forEach((e, i) => set(e, { o: go(`lin+${0.2 + i * 0.5}`) })); set(plus, { o: go("lin:averages") }); set(two, { o: go("lin:seven") }); d10.forEach((e, i) => set(e, { o: go(`lin:ten+${i * 0.07}`, 0.3) })); set(ten, { o: go("lin:thirty") }); set(glue, { o: go("dep:glued") * (1 - go("dep:variances")) }); 
  set(M, { o: show("mom", "mgf-0.3") }); set(hump, { d: under(P, gam, 0, 10 * go("mom", 1)) }); set(cen, { o: go("mom:centre") }); set(ct, { o: go("mom:centre") }); set(wide, { o: go("mom:spread") }); set(wt, { o: go("mom:spread") }); set(lean, { o: go("mom:leans") }); set(lt, { o: go("mom:leans") });
  set(F, { o: show("mgf", "quiz-0.4") }); set(cu, { d: Q.path(mg, -1, -1 + 1.6 * go("mgf:curve", 1.4)) }); set(tan, { o: go("mgf:slope") }); set(dot, { o: go("mgf:zero") });
  set(H, { o: go("quiz", 0.4) }); const k = go("answer:one", 0.8); set(qb, { transform: `rotate(${3 * (1 - k)} ${qx(1)} 616)` }); set(qt, { d: `M${qx(1)} 618l60 100h-120Z`, o: k }); set(qn, { x: qx(1), o: k });
});''')

# ---------------------------------------------------------------- 7.6
page("7.6-discrete-distributions", "Discrete distributions", "bern:bernoulli-0.6",
 d(330,"say",r("Bernoulli") + ": one try","bern:bernoulli","bin-0.3") + d(330,"say",r("binomial") + ": how many heads in 10 flips","bin:binomial","geo-0.3") + d(640,"eq","chance of heads<br><span id='pp'>50%</span>","bias:bias","geo-0.3")
 + d(330,"say",r("geometric") + ": how long until the first heads","geo:geometric","cat-0.3")
 + d(330,"say",r("categorical") + ": one roll","cat:categorical","ml-0.3") + d(560,"say",r("multinomial") + ": the counts of many rolls","cat:multinomial","ml-0.3")
 + d(330,"say","the next word: one categorical draw","ml:categorical","poi-0.3") + d(330,"say",r("Poisson") + ": how many arrive in one hour","poi:poisson","quiz-0.4") + d(560,"eq","none: 5%","zero:five","quiz-0.4") + d(700,"say","binomial with many rare tries","limit:binomial","quiz-0.4"),
 [(385,"say","goals in a football match. Which one?")], [(640,"eq",r("Poisson"),"answer")],
 "Learn the question each one answers", "7.7 Continuous distributions", C + fact + r'''
const poisson = (k, m) => { let v = Math.exp(-m); for (let i = 1; i <= k; i++) v *= m / i; return v; }, binom = (k, n, p) => (k > n ? 0 : choose(n, k) * p ** k * (1 - p) ** (n - k));
const A = grp(), ab = bars(2, 260, 340, 260, 850, BLUE, A); base(130, 1000, 853, A); T(390, 930, "tails", "", A); T(730, 930, "heads", "", A); const coin = add("ellipse", { cx: 560, cy: 170, ry: 80, fill: GOLD, stroke: INK, "stroke-width": 7 }, A);
const B = grp(), bb = bars(11, 110, 82, 66, 850, BLUE, B); base(95, 1025, 853, B); for (let i = 0; i <= 10; i++) T(143 + i * 82, 920, i, "sm q", B); const bq = T(553, 755 + 260 - 20, "number of heads", "q", B), q25 = T(143 + 5 * 82, 0, "25%", "red", B);
const D = grp(), db = bars(8, 130, 110, 86, 850, BLUE, D); base(110, 1010, 853, D); const seq = Array.from({ length: 8 }, (_, i) => { T(173 + i * 110, 920, i + 1, "sm q", D); return T(173 + i * 110, 0, ["1/2", "1/4", "1/8", "1/16", "", "", "", ""][i], "sm", D); }); T(560, 995, "flips until the first heads", "q", D);
const E = grp(), eb = bars(6, 150, 145, 110, 850, BLUE, E), rand = rng(11), rolls = Array.from({ length: 60 }, () => Math.floor(rand() * 6)), one = box(485, 110, 150, 150, "#fffdf7", E, { rx: 22, stroke: INK, "stroke-width": 7 }), face = T(560, 214, "", "lg", E); base(130, 1000, 853, E); for (let i = 0; i < 6; i++) T(205 + i * 145, 930, i + 1, "", E);
const W = grp(); T(130, 200, "Once upon a …", "lg", W, "start"); const word = [["time", 0.82], ["midnight", 0.08], ["dream", 0.04], ["hill", 0.02], ["…", 0.04]].map(([w, p], i) => { const y = 340 + i * 130; T(350, y + 18, w, "", W, "end"); return [box(390, y - 38, 0, 76, i ? INK : RED, W), p]; });
const F = grp(); ln("M130 170H1000", INK, 6, F); for (const [x, s] of [[130, "0 min"], [1000, "60 min"]]) { ln(`M${x} 150V190`, INK, 6, F); T(x, 245, s, "sm q", F); } const hits = [0.18, 0.44, 0.83].map((v) => add("circle", { cx: 130 + 870 * v, cy: 170, fill: RED }, F)), fb = bars(9, 130, 98, 78, 850, BLUE, F), fz = box(130, 0, 78, 0, RED, F); base(110, 1010, 853, F); for (let i = 0; i < 9; i++) T(169 + i * 98, 920, i, "sm q", F); T(560, 995, "emails in one hour", "q", F); const out = Array.from({ length: 9 }, (_, i) => box(130 + i * 98, 0, 78, 0, "none", F, { stroke: INK, "stroke-width": 6 })), nt = T(960, 360, "", "", F, "end");
const H = grp(); ln("M130 540H1000", INK, 6, H); for (const [x, s] of [[130, "kick-off"], [1000, "90 min"]]) { ln(`M${x} 515V565`, INK, 6, H); T(x, 630, s, "sm q", H); } const goals = [0.13, 0.56, 0.71].map((v) => add("circle", { cx: 130 + 870 * v, cy: 540, fill: RED }, H));
lesson((t) => {
  set(A, { o: show(0.1, "bin-0.3") }); set(coin, { rx: 80 * Math.abs(Math.cos(Math.min(1, t / 2.2) * 5 * Math.PI)) + 1 }); const p1 = track(0.5, ["bern:number", 0.9, 0.7], ["bern:chance", 1, 0.5]), up = go("bern:heads", 0.8); ab(0, 550 * (1 - p1) * up * 1.2); ab(1, 550 * p1 * up * 1.2);
  set(B, { o: show("bin", "geo-0.3") }); const p = track(0.5, ["bias:bias", 1.4, 0.8], ["bias:moves", 1.2, 0.3]); for (let k = 0; k <= 10; k++) bb(k, 2000 * binom(k, 10, p) * go(`bin:count+${k * 0.05}`, 0.6)); set(q25, { y: 850 - 2000 * 0.246 - 24, o: show("bin:four", "bias-0.3") }); $("pp").textContent = Math.round(100 * p) + "%";
  set(D, { o: show("geo", "cat-0.3") }); for (let k = 0; k < 8; k++) { const m = k === 0 ? "geo:half" : k === 1 ? "geo:quarter" : `geo:each+${(k - 2) * 0.25}`, h = 1250 * 0.5 ** (k + 1) * go(m, 0.6); db(k, h); set(seq[k], { y: 850 - h - 20, o: go(m, 0.6) }); }
  set(E, { o: show("cat", "ml-0.3") }); const n = 1 + Math.floor(59 * line("cat:roll#2", 3)); for (let i = 0; i < 6; i++) eb(i, t < at("cat:roll") ? 0 : 29 * rolls.slice(0, n).filter((v) => v === i).length); set(face, { text: t < at("cat:roll") ? "?" : rolls[n - 1] + 1 });
  set(W, { o: show("ml", "poi-0.3") }); word.forEach(([e, q], i) => set(e, { width: 600 * q * go(`ml:draws+${i * 0.1}`, 0.7) }));
  set(F, { o: show("poi", "quiz-0.4") }); hits.forEach((e, i) => set(e, { r: 24 * go(`poi:any+${i * 0.35}`, 0.3) })); for (let k = 0; k < 9; k++) fb(k, 2200 * poisson(k, 3) * go(`poi:many+${k * 0.06}`, 0.6)); const z = go("zero:five", 0.4), h0 = 2200 * poisson(0, 3); set(fz, { y: 850 - h0, height: h0, o: z });
  const u = go("limit:many", 2.2), nn = Math.round(6 * Math.exp(u * Math.log(200 / 6))); out.forEach((e, k) => { const h = 2200 * binom(k, nn, 3 / nn); set(e, { y: 850 - h, height: h, o: go("limit:binomial") }); }); set(nt, { text: `${nn} tries`, o: go("limit:binomial") });
  set(H, { o: go("quiz", 0.4) }); goals.forEach((e, i) => set(e, { r: 28 * go(`quiz:goals+${i * 0.4}`, 0.3) }));
});''')

# ---------------------------------------------------------------- 7.7
page("7.7-continuous-distributions", "Continuous distributions", "uni:uniform-0.7",
 d(330,"say",r("uniform") + ": every moment the same","uni:uniform","exp-0.3") + d(330,"say",r("exponential") + ": waiting for one call","exp:exponential","gam-0.3") + d(620,"say","no memory: the rest looks like the start","mem:memory","gam-0.3")
 + d(330,"say",r("gamma") + ": waiting for three calls","gam:gamma","beta-0.3") + d(330,"say",r("beta") + ": a belief about a chance","beta:beta","dir-0.3") + d(600,"say","<span id='nn'>7 heads, 3 tails</span>","beta:seven","dir-0.3")
 + d(330,"say",r("Dirichlet") + ": beliefs about three chances","dir:dirichlet","lap-0.3") + d(330,"say",r("Laplace") + ": a sharp peak","lap:laplace","stu-0.3") + d(330,"say",r("Student’s t") + ": heavier tails","stu:heavier","quiz-0.4") + d(760,"mid q","dashed: the bell curve","lap:sharp","quiz-0.4"),
 [(385,"say","how often does a shot go in? Which curve?")], [(640,"eq",r("the beta"),"answer")],
 "Each curve is a story about the numbers", "7.8 The Gaussian", C + r'''
const frame = (x, y, step, lab, name) => { const e = grp(), P = plane({ x, y, step: [0, 0], box: [130, 170, 860, 660], parent: e }); base(130, 990, P.Y(0), e); lab.forEach((v) => T(P.X(v), P.Y(0) + 62, String(v).replace("-", "−"), "sm q", e)); T(560, P.Y(0) + 145, name, "q", e); return [e, P]; };
const [A, PA] = frame([0, 30], [0, 0.27], 0, [0, 10, 20, 30], "minutes"), ghost = ln("", INK, 6, A, { "stroke-dasharray": "3 14" }), ca = add("path", { fill: "#e9b9aa", stroke: RED, "stroke-width": 8 }, A), past = box(PA.X(0), 170, 0, 660, "#f4efe4", A, { "fill-opacity": 0.8 }), tail = add("path", { fill: "#b9cbe0", stroke: BLUE, "stroke-width": 8 }, A);
const [B, PB] = frame([0, 1], [0, 9.5], 0, [0, 0.5, 1], "chance of heads"), cb = add("path", { fill: "#e9b9aa", stroke: RED, "stroke-width": 8 }, B);
const D = grp(), tri = [[560, 130], [130, 875], [990, 875]]; ln("M560 130L130 875H990Z", INK, 7, D); T(560, 95, "A", "", D); T(105, 945, "B", "", D); T(1010, 945, "C", "", D); const u = rng(4), n = gauss(u), gamma = (k) => { let s = 0; for (let i = 0; i < k; i++) s -= Math.log(1 - u()); return s; }, pts = Array.from({ length: 260 }, () => { const w = [gamma(5), gamma(3), gamma(4)], s = w[0] + w[1] + w[2]; return add("circle", { cx: w.reduce((a, v, i) => a + (v / s) * tri[i][0], 0), cy: w.reduce((a, v, i) => a + (v / s) * tri[i][1], 0), r: 0, fill: RED, "fill-opacity": 0.65 }, D); });
const [E, PE] = frame([-5, 5], [0, 0.75], 0, [-4, -2, 0, 2, 4], "error"), ce = add("path", { fill: "#e9b9aa", stroke: RED, "stroke-width": 8 }, E), dash = ln(PE.path((x) => bell(x), -5, 5), INK, 6, E, { "stroke-dasharray": "3 14" });
const [H, PH] = frame([0, 1], [0, 4], 0, [0, 0.5, 1], "chance that a shot goes in"), ch = add("path", { fill: "#e9b9aa", stroke: RED, "stroke-width": 8 }, H), qm = T(560, 520, "?", "xl q", H);
const lg = (z) => { const c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.001208650973866179, -0.000005395239384953]; let x = z, y = z, tmp = x + 5.5; tmp -= (x + 0.5) * Math.log(tmp); let s = 1.000000000190015; for (const v of c) s += v / ++y; return -tmp + Math.log((2.5066282746310005 * s) / x); };
const beta = (a, c) => { const k = lg(a + c) - lg(a) - lg(c); return (x) => (x <= 0 || x >= 1 ? 0 : Math.exp(k + (a - 1) * Math.log(x) + (c - 1) * Math.log(1 - x))); };
const uni = (x) => (x <= 10 ? 0.1 : 0), ex = (x) => 0.25 * Math.exp(-x / 4), ga = (x) => (x * x * Math.exp(-x / 4)) / (2 * 64), lap = (x) => (Math.SQRT1_2) * Math.exp(-Math.SQRT2 * Math.abs(x)), stu = (x) => 0.35355 * (1 + (x * x) / 2) ** -1.5;
lesson((t) => {
  set(A, { o: show(0.1, "beta-0.3") }); const a = go("exp", 1), c = go("gam:add", 1.2), f = (x) => mix(mix(uni(x), ex(x), a), ga(x), c), on = go(0.4, 1); set(ca, { d: under(PA, a > 0 ? f : uni, 0, (a > 0 ? 30 : 10.001) * (a > 0 ? 1 : on), 240) });
  const m = show("mem:waited", "gam-0.2", 0.6), s = go("mem:same", 1.4); set(past, { width: PA.X(10) - PA.X(0), o: m * (1 - s) }); set(tail, { d: m > 0 ? under(PA, (x) => mix(ex(10), ex(0), s) * Math.exp(-(x - mix(10, 0, s)) / 4), mix(10, 0, s), 30) : "", "fill-opacity": mix(1, 0.25, s), o: m });
  set(B, { o: show("beta", "dir-0.3") }); const w = go("more:ten", 1.6), k = Math.round(Math.exp(w * Math.log(10)) * 10) / 10, z = go("beta:seven", 1); set(cb, { d: under(PB, beta(1 + 7 * z * k, 1 + 3 * z * k), 0, 1, 240) }); $("nn").textContent = `${Math.round(7 * k)} heads, ${Math.round(3 * k)} tails`;
  set(D, { o: show("dir", "lap-0.3") }); pts.forEach((e, i) => set(e, { r: 9 * go(`dir:spread+${(i * 0.006).toFixed(3)}`, 0.3) }));
  set(E, { o: show("lap", "quiz-0.4") }); const h = go("stu:looks", 1.1); set(ce, { d: under(PE, (x) => mix(lap(x), stu(x), h), -5, 5, 240), o: go("lap:laplace") }); set(dash, { o: go("lap:sharp") });
  set(H, { o: go("quiz", 0.4) }); const y = go("answer:beta", 1); set(qm, { o: 1 - y }); set(ch, { d: under(PH, (x) => beta(5, 7)(x) * y, 0, 1, 200), o: y > 0 ? 1 : 0 });
});''')

# ---------------------------------------------------------------- 7.8
page("7.8-the-gaussian", "The Gaussian", "two-0.3",
 d(330,"say","mean " + r("μ") + ": where","two:mean","build-0.3") + d(450,"say","standard deviation " + b("σ") + ": how wide","two:standard","build-0.3")
 + d(330,"eq","<i>x</i>","build:distance","rule-0.3") + d(440,"eq","<i>x</i>²","build:square","rule-0.3") + d(550,"eq","−½<i>x</i>²","build:minus","rule-0.3") + d(660,"eq",r("e<sup>−½<i>x</i>²</sup>"),"build:exponential","rule-0.3") + d(810,"eq","× " + frac("1","√(2π)"),"norm:number","rule-0.3")
 + d(330,"eq","1σ: 68%","rule:sixty","z-0.3") + d(440,"eq","2σ: 95%","rule:ninety","z-0.3") + d(550,"eq","3σ: 99.7%","rule:nearly","z-0.3")
 + d(330,"eq","186 − 170 = 16","z:sixteen","sum-0.3") + d(440,"eq","16 ÷ 8 = " + r("2"),"z:two","sum-0.3") + d(620,"eq","<i>z</i> = " + frac("<i>x</i> − μ","σ"),"std:subtract","sum-0.3")
 + d(330,"say","variances add","sum:variances","quiz-0.4") + d(450,"eq","3² + 4² = " + r("5²"),"sum:five","quiz-0.4"),
 [(385,"say","mean 100, σ = 15.<br>Above 130?")], [(640,"eq","≈ " + r("2 in 100"),"answer")],
 "A mean, a spread, and the square of the distance", "7.9 Joint, marginal and conditional distributions", C + r'''
const A = grp(), P = plane({ x: [-6, 6], y: [0, 0.85], step: [0, 0], box: [95, 170, 930, 660], parent: A }), hb = bars(23, P.X(-5.75) , P.X(0.5) - P.X(0), 34, P.Y(0), "#b9cbe0", A), ca = ln("", RED, 11, A), mu = ln("", RED, 6, A, { "stroke-dasharray": "3 14" }), sg = add("path", { fill: BLUE }, A), ml = T(0, P.Y(0) + 72, "μ", "red lg", A), sl = T(0, 0, "σ", "blue", A); base(95, 1025, P.Y(0), A);
const B = grp(), Q = plane({ x: [-3, 3], y: [-4.5, 4.5], step: [1, 1], parent: B }), cb = ln("", RED, 12, B), fill = add("path", { fill: "#e9b9aa" }, B);
const D = grp(), S = plane({ x: [-4, 4], y: [0, 0.44], step: [0, 0], box: [95, 170, 930, 620], parent: D }), zones = [[3, "#f6e3dc"], [2, "#eeb9a9"], [1, RED]].map(([k, f]) => [k, add("path", { fill: f }, D)]); const cd = ln(S.path((x) => bell(x), -4, 4), INK, 9, D); base(95, 1025, S.Y(0), D); const tk = [-3, -2, -1, 0, 1, 2, 3].map((v) => [T(S.X(v), S.Y(0) + 66, v ? `${v < 0 ? "−" : ""}${Math.abs(v)}σ` : "mean", "sm q", D), T(S.X(v), S.Y(0) + 66, 170 + 8 * v, "sm", D), T(S.X(v), S.Y(0) + 66, fix(v), "sm", D)]), who = add("circle", { cx: S.X(2), cy: S.Y(0), r: 22, fill: BLUE, stroke: "#f4efe4", "stroke-width": 5 }, D), jump = add("path", { fill: BLUE }, D), jt = T(S.X(1), S.Y(0) - 110, "16", "blue", D);
const E = grp(), rt = [[230, 850], [710, 850], [710, 490]]; ln("M230 850H710V490Z", INK, 7, E); T(470, 925, "4", "lg", E); T(770, 690, "3", "lg", E); const five = T(425, 640, "5", "lg red", E), hyp = ln("M230 850L710 490", RED, 14, E); const R1 = plane({ x: [-14, 14], y: [0, 0.14], step: [0, 0], box: [130, 90, 860, 300], parent: E }), e3 = ln(R1.path((x) => bell(x, 0, 3), -14, 14), BLUE, 9, E), e4 = ln(R1.path((x) => bell(x, 0, 4), -14, 14), GOLD, 9, E), e5 = ln("", RED, 11, E); base(130, 990, R1.Y(0), E);
const H = grp(), V = plane({ x: [-4, 4], y: [0, 0.44], step: [0, 0], box: [95, 170, 930, 620], parent: H }), hot = add("path", { fill: RED }, H); ln(V.path((x) => bell(x), -4, 4), INK, 9, H); base(95, 1025, V.Y(0), H); for (const [v, s] of [[-2, 70], [0, 100], [2, 130]]) { T(V.X(v), V.Y(0) + 66, s, "", H); ln(`M${V.X(v)} ${V.Y(0) - 12}v24`, INK, 5, H); } const pc = T(V.X(2.9), V.Y(0.09), "2.3%", "red", H);
lesson((t) => {
  set(A, { o: show(0.1, "build-0.3") }); const m = track(0, ["two:slides", 0.9, 2.2], ["two:slides+1", 0.8, 0]), s = track(1.2, ["two:wide", 0.8, 1.9], ["two:narrow", 0.8, 0.6]), jit = [0.9, 1.1, 0.96, 1.05, 0.93, 1.04, 1.07, 0.95]; for (let i = 0; i < 23; i++) hb(i, (P.Y(0) - P.Y(bell(-5.5 + i * 0.5, 0, 1.2))) * jit[i % 8] * go(`bell:bars+${(i * 0.05).toFixed(2)}`, 0.5) * (1 - go("two", 0.6)));
  set(ca, { d: P.path((x) => bell(x, m, s), -6, -6 + 12 * go("bell:gaussian-0.6", 1.2), 240) }); set(mu, { d: `M${P.X(m)} ${P.Y(0)}V${P.Y(bell(0, 0, s))}`, o: go("two:mean") }); set(ml, { x: P.X(m), o: go("two:mean") }); const hy = P.Y(bell(s, 0, s)); set(sg, { d: arrow(P.X(m), hy, P.X(m + s), hy, 12), o: go("two:standard") }); set(sl, { x: P.X(m + s / 2), y: hy + 62, o: go("two:standard") });
  set(B, { o: show("build", "rule-0.3") }); const q1 = go("build:square", 0.9), q2 = go("build:minus", 0.9), q3 = go("build:exponential", 1), q4 = go("norm:makes", 0.8), fn = (x) => { let v = mix(Math.abs(x), x * x, q1); v = mix(v, -0.5 * x * x, q2); return mix(v, Math.exp(-0.5 * x * x), q3) * mix(1, 0.3989, q4); }; const w = 3 * go("build:start", 1); set(cb, { d: Q.path(fn, -w, w, 200) }); set(fill, { d: under(Q, fn, -3, 3), o: go("norm:area") });
  set(D, { o: show("rule", "sum-0.3") }); const zz = 1 - go("z", 0.5); zones.forEach(([k, e]) => { const o = go(["rule:sixty", "rule:ninety", "rule:nearly"][k - 1], 0.7); set(e, { d: under(S, (x) => bell(x), -k, k), o: o * (0.25 + 0.75 * zz) }); }); const sd = go("std:divide", 0.5); tk.forEach(([a, c, e]) => { set(a, { o: zz }); set(c, { o: (1 - zz) * (1 - sd) }); set(e, { o: sd }); }); set(who, { o: go("z:someone") }); set(jump, { d: arrow(S.X(0), S.Y(0) - 80, S.X(2) , S.Y(0) - 80, 12), o: show("z:sixteen", "std:divide") }); set(jt, { o: show("z:sixteen", "std:divide") });
  set(E, { o: show("sum", "quiz-0.4") }); const k5 = go("sum:bell", 1); set(e5, { d: R1.path((x) => bell(x, 0, 5), -14, -14 + 28 * k5) }); set(five, { o: go("sum:five") }); set(hyp, { o: go("sum:five") });
  set(H, { o: go("quiz", 0.4) }); const h = go("answer:two", 1); set(hot, { d: under(V, (x) => bell(x), 2, 2 + 2 * h) }); set(pc, { o: go("answer:hundred") });
});''')

# ---------------------------------------------------------------- 7.9
page("7.9-joint-marginal-conditional", "Joint, marginal and conditional distributions", "joint-0.3",
 d(330,"say",g("joint") + ": every pair has its share","joint:joint","marg-0.3") + d(330,"say",g("marginal") + ": add up what you do not care about","marg:add","cond-0.3")
 + d(330,"say","given " + b("rain") + ": keep one row","cond:keep","ind-0.3") + d(540,"eq","20 ÷ 40 = " + b("50%"),"scale:half","ind-0.3") + d(700,"say",g("conditional"),"scale:conditional","ind-0.3")
 + d(330,"say","independent: every row the same after rescaling","ind:independent","hill-0.3") + d(330,"say","squash: " + g("marginal"),"hill:squash","ml-0.3") + d(450,"say","slice: " + r("conditional"),"hill:slice","ml-0.3")
 + d(400,"eq","P(answer | input)","ml:answer","quiz-0.4"),
 [(385,"eq","P(walk | dry)")], [(640,"eq",frac("30","60") + " = " + r("50%"),"answer")],
 "Add up to forget. Cut and rescale to learn", "7.10 Covariance and correlation", C + r'''
const G = grp(), J = [[30, 20, 10], [5, 20, 15]], Wd = 215, Ht = 190, X0 = 330, Y0 = 210, cx = (j) => X0 + j * Wd, cy = (i) => Y0 + i * (Ht + 14);
["walk", "bus", "car"].forEach((s, j) => T(cx(j) + 100, Y0 - 40, s, "", G)); const rows = ["dry", "rain"].map((s, i) => T(X0 - 40, cy(i) + 112, s, i ? "blue" : "red", G, "end"));
const cells = J.flatMap((q, i) => q.map((v, j) => ({ i, j, v, e: box(cx(j), cy(i), Wd - 14, Ht, i ? BLUE : RED, G, { rx: 14 }), l: T(cx(j) + 100, cy(i) + 122, v, "lg bare", G) })));
const sums = [35, 40, 25].map((v, j) => { const e = grp(G); box(cx(j), cy(2) + 30, Wd - 14, 130, GOLD, e, { rx: 14, "fill-opacity": 0.9 }); T(cx(j) + 100, cy(2) + 122, v, "lg bare", e); return e; }), res = [[[50, 33.3, 16.7]], [[12.5, 50, 37.5]]], rl = [0, 1].map((i) => res[i][0].map((v, j) => T(cx(j) + 100, cy(i) + 116, (v % 1 ? v.toFixed(1) : v) + "%", "bare", G)));
const H = grp(), P = plane({ x: [-3, 3], y: [-3, 3], step: [0, 0], box: [330, 90, 640, 640], parent: H }), rho = 0.7, rng1 = rng(3), nn = gauss(rng1); for (let i = 0; i < 260; i++) { const a = nn(), c = rho * a + Math.sqrt(1 - rho * rho) * nn(); if (Math.abs(a) < 2.9 && Math.abs(c) < 2.9) add("circle", { cx: P.X(a), cy: P.Y(c), r: 7, fill: INK, "fill-opacity": 0.4 }, H); }
for (const k of [0.8, 1.5, 2.2]) { let q = ""; for (let i = 0; i <= 90; i++) { const a = (i / 90) * 2 * Math.PI, u = k * Math.cos(a), w = k * (rho * Math.cos(a) + Math.sqrt(1 - rho * rho) * Math.sin(a)); q += `${i ? "L" : "M"}${P.X(u)} ${P.Y(w)}`; } ln(q, INK, 5, H); }
const M = plane({ x: [-3, 3], y: [0, 0.45], step: [0, 0], box: [330, 770, 640, 200], parent: H }), mb = add("path", { fill: "#efd08c", stroke: GOLD, "stroke-width": 7 }, H), cut = ln("", RED, 9, H), sl = add("path", { fill: "#e9b9aa", stroke: RED, "stroke-width": 7 }, H); base(330, 970, 970, H); const wall = ln("M300 90V730", INK, 5, H);
const F = grp(), io = [["dry or rain", BLUE, 170], ["walk, bus or car", RED, 690]]; box(400, 440, 320, 200, INK, F, { rx: 26 }); T(560, 562, "model", "lg on", F); add("path", { d: arrow(130, 540, 385, 540, 18), fill: BLUE }, F); add("path", { d: arrow(735, 540, 990, 540, 18), fill: RED }, F); T(250, 480, "input", "blue", F); T(870, 480, "answer", "red", F); T(250, 625, "it rains", "q", F); T(870, 625, "bus: 50%", "q", F);
lesson((t) => {
  const quiz = t > at("quiz-0.3"); set(G, { o: show(0.1, "hill-0.3") + go("quiz", 0.4) }); const cond = quiz ? 0 : go("cond:keep", 0.7), scale = quiz ? 0 : go("scale:divide", 0.7), all = quiz ? 0 : go("ind:every", 0.7), dry = quiz ? go("quiz:dry", 0.6) : 0, ans = quiz ? go("answer:half", 0.7) : 0;
  cells.forEach((c, n) => { const fade = c.i === 0 ? cond * (1 - all) : dry, a = go(`joint:every+${n * 0.15}`), rate = c.v / 40; const pct = c.i ? scale : Math.max(all, 0); const sh = mix(c.v / 45, res[c.i][0][c.j] / 60, pct); set(c.e, { "fill-opacity": 0.12 + 0.55 * sh, o: 1 - 0.82 * fade, stroke: c.i ? BLUE : RED, "stroke-width": quiz && !c.i && c.j === 0 ? 10 * ans : 0 }); set(c.l, { o: a * (1 - 0.82 * fade) * (1 - pct) }); });
  rl.forEach((q, i) => q.forEach((e) => set(e, { o: i ? scale : all }))); rows.forEach((e, i) => set(e, { o: 1 - 0.8 * (i ? dry : cond * (1 - all)) }));
  sums.forEach((e, j) => set(e, { o: show(["marg:thirty", "marg:forty", "marg:twenty"][j], "cond-0.2") }));
  set(H, { o: show("hill", "ml-0.3") }); const sq = go("hill:squash", 1.2); set(mb, { d: under(M, (x) => bell(x) * sq, -3, 3), o: sq > 0 ? 1 : 0 }); const x = 1, ct = go("hill:cut", 0.7), cd = go("hill:conditional", 1); set(cut, { d: `M${P.X(x)} ${P.Y(3)}V${mix(P.Y(3), P.Y(-3), ct)}`, o: ct }); set(wall, { o: go("hill:cut") * 0 }); let q = `M${P.X(x)} ${P.Y(3)}`; for (let i = 0; i <= 80; i++) { const y = 3 - (6 * i) / 80; q += `L${P.X(x) - 330 * cd * bell(y, rho * x, 0.714) } ${P.Y(y)}`; } set(sl, { d: q + "Z", o: cd > 0 ? 0.9 : 0 });
  set(F, { o: show("ml", "quiz-0.4") });
});''')

# ---------------------------------------------------------------- 7.10
page("7.10-covariance-correlation", "Covariance and correlation", "rect-0.3",
 d(330,"say",r("agree: plus"),"rect:plus","units-0.3") + d(440,"say",b("disagree: minus"),"rect:minus","units-0.3") + d(580,"eq",frac("2+2+0+0+4","5") + " = " + r("1.6"),"cov:average","units-0.3") + d(780,"say",g("covariance"),"cov:covariance","units-0.3")
 + d(330,"eq","in euros: 1.6","units","range-0.3") + d(440,"eq","in cents: 160","units:hundred","range-0.3") + d(590,"eq",frac("1.6","√2 × √2") + " = " + r("0.8"),"corr:divide","range-0.3") + d(790,"say",g("correlation"),"corr:correlation","range-0.3")
 + d(330,"mid q","correlation","range","zero-0.3") + d(410,"big","<span id='rr'>1.0</span>","range","zero-0.3") + d(330,"eq","correlation = 0","zero:zero","cause-0.3") + d(450,"say","but a perfect pattern","zero:only","cause-0.3") + d(400,"say","correlation is not cause","cause:cause","quiz-0.4"),
 [(385,"say","covariance 6, standard deviations 3 and 4")], [(640,"eq",frac("6","3 × 4") + " = " + r("0.5"),"answer")],
 "Covariance: direction. Correlation: strength", "7.11 The multivariate Gaussian", C + r'''
const G = grp(), P = plane({ x: [0, 6], y: [0, 6], parent: G }), data = [[1, 2], [2, 1], [3, 4], [4, 3], [5, 5]], quad = [[3, 3, 1], [0, 0, 1], [0, 3, 0], [3, 0, 0]].map(([x, y, s]) => box(P.X(x), P.Y(y + 3), P.X(3) - P.X(0), P.Y(0) - P.Y(3), s ? RED : BLUE, G)), rc = data.map(([x, y]) => box(P.X(Math.min(x, 3)), P.Y(Math.max(y, 3)), Math.abs(x - 3) * 155, Math.abs(y - 3) * 155, RED, G, { stroke: RED, "stroke-width": 5 })), rt = data.map(([x, y]) => T(P.X((x + 3) / 2), P.Y((y + 3) / 2) + 26, Math.abs((x - 3) * (y - 3)), "lg bare", G)), cr = [ln(`M${P.X(3)} ${P.Y(6)}V${P.Y(0)}`, INK, 7, G), ln(`M${P.X(0)} ${P.Y(3)}H${P.X(6)}`, INK, 7, G)], dots = data.map(([x, y]) => add("circle", { cx: P.X(x), cy: P.Y(y), fill: INK }, G)); [4, 5].forEach((i) => 0); T(1025, 1056, "warmer", "q", G, "end"); const yl = T(110, 60, "ice cream sold", "q", G, "start");
const R0 = grp(), Q = plane({ x: [-3.2, 3.2], y: [-3.2, 3.2], step: [1, 1], parent: R0 }), n1 = gauss(rng(8)); let za = Array.from({ length: 90 }, () => [n1(), n1()]); { // make the sample exactly uncorrelated, with spread one
  const m = [0, 1].map((k) => za.reduce((a, z) => a + z[k], 0) / 90); za = za.map((z) => [z[0] - m[0], z[1] - m[1]]); const sx = Math.sqrt(za.reduce((a, z) => a + z[0] ** 2, 0) / 90); za = za.map((z) => [z[0] / sx, z[1]]); const c = za.reduce((a, z) => a + z[0] * z[1], 0) / 90; za = za.map((z) => [z[0], z[1] - c * z[0]]); const sy = Math.sqrt(za.reduce((a, z) => a + z[1] ** 2, 0) / 90); za = za.map((z) => [z[0], z[1] / sy]); }
const cloud = za.map(() => add("circle", { r: 13, fill: INK, "fill-opacity": 0.75 }, R0)), fit = ln("", RED, 10, R0);
const Z = grp(), V = plane({ x: [-3.3, 3.3], y: [-1, 9], step: [1, 1], parent: Z }), par = Array.from({ length: 25 }, (_, i) => { const x = -3 + i * 0.25; return add("circle", { cx: V.X(x), cy: V.Y(0.9 * x * x), fill: RED }, Z); }), flat = ln(`M${V.X(-3.3)} ${V.Y(2.925)}H${V.X(3.3)}`, INK, 8, Z, { "stroke-dasharray": "3 16" });
const K = grp(), node = (x, y, s, f, w = 380) => { const e = grp(K); box(x - w / 2, y - 70, w, 140, f, e, { rx: 22 }); T(x, y + 18, s, "on", e); return e; }, sun = node(560, 240, "summer", GOLD), ice = node(320, 760, "ice cream", BLUE), dr = node(800, 760, "drownings", RED), l1 = add("path", { fill: INK, d: arrow(500, 325, 350, 675, 14) }, K), l2 = add("path", { fill: INK, d: arrow(620, 325, 770, 675, 14) }, K), no = ln("M525 760H595", INK, 9, K, { "stroke-dasharray": "3 18" });
const H = grp(); box(310, 330, 520, 390, "#e9b9aa", H, { stroke: RED, "stroke-width": 8, rx: 10 }); T(570, 555, "6", "xl", H); const ha = T(570, 800, "4", "lg", H), hb = T(255, 550, "3", "lg", H);
lesson((t) => {
  set(G, { o: show(0.1, "range-0.3") }); dots.forEach((e, i) => set(e, { r: 22 * go(`cloud+${0.4 + i * 0.3}`, 0.4) })); cr.forEach((e) => set(e, { o: go("cross:cross") })); quad.forEach((e, i) => set(e, { "fill-opacity": 0.13, o: show(i < 2 ? "rect:plus" : "rect:minus", "cov-0.2") }));
  rc.forEach((e, i) => { const o = go(`rect:draw+${i * 0.25}`) ; set(e, { "fill-opacity": 0.28, o }); }); rt.forEach((e, i) => set(e, { o: i === 2 || i === 3 ? 0 : go(["cov:two", "cov:two#2", "", "", "cov:four"][i]) })); set(yl, { text: t > at("units:cents") ? "ice cream sold (cents)" : t > at("units") ? "ice cream sold (euros)" : "ice cream sold" });
  set(R0, { o: show("range", "zero-0.3") }); const rho = track(1, ["range:zero-0.8", 1.3, 0], ["range:minus-0.6", 1.4, -1]), q = Math.sqrt(Math.max(0, 1 - rho * rho)); cloud.forEach((e, i) => set(e, { cx: Q.X(Math.max(-3.1, Math.min(3.1, za[i][0]))), cy: Q.Y(Math.max(-3.1, Math.min(3.1, rho * za[i][0] + q * za[i][1]))) })); set(fit, { d: `M${Q.X(-3.1)} ${Q.Y(-3.1 * rho)}L${Q.X(3.1)} ${Q.Y(3.1 * rho)}`, o: Math.abs(rho) }); $("rr").textContent = fix(rho, 1);
  set(Z, { o: show("zero", "cause-0.3") }); par.forEach((e, i) => set(e, { r: 15 * go(`zero:follow+${i * 0.04}`, 0.3) })); set(flat, { o: go("zero:lines") });
  set(K, { o: show("cause", "quiz-0.4") }); set(ice, { o: go("cause:ice") }); set(dr, { o: go("cause:drownings") }); set(no, { o: show("cause:drownings", "cause:summer") }); set(sun, { o: go("cause:summer-0.3") }); set(l1, { o: go("cause:summer") }); set(l2, { o: go("cause:summer+0.3") });
  set(H, { o: go("quiz:six", 0.4) }); set(hb, { o: go("quiz:three") }); set(ha, { o: go("quiz:four") });
});''')

# ---------------------------------------------------------------- 7.11
page("7.11-multivariate-gaussian", "The multivariate Gaussian", "hill-0.4",
 d(330,"say","equal height: an " + r("ellipse"),"hill:ellipses","mu-0.3") + d(330,"say","mean: where the centre is","mu:mean","marg-0.3")
 + d(470,"eq","<span class='mat'><span>1</span><span id='c1'>0.8</span><span id='c2'>0.8</span><span>1</span></span>","cov:matrix","marg-0.3") + d(740,"say","covariance matrix: the shape","cov:shape","marg-0.3")
 + d(330,"say","shadow: again a bell","marg:shadow","cond-0.3") + d(330,"say","height known: 1 above average","cond:one","ml-0.3") + d(540,"say",r("slice: a bell at 0.8"),"slice:centre","ml-0.3") + d(740,"eq","spread 1 → " + r("0.6"),"sharp:zero","ml-0.3")
 + d(330,"say","see, cut, get a sharper bell","ml:see","quiz-0.4"),
 [(385,"say","height: 2 above average. Best guess for the arm span?")], [(640,"eq","0.8 × 2 = " + r("1.6"),"answer")],
 "Every shadow is a bell, and every slice is a bell", "7.12 Transforming random variables", C + r'''
const G = grp(), P = plane({ x: [-3.2, 3.2], y: [-3.2, 3.2], box: [230, 60, 780, 780], step: [1, 1], parent: G }), n = gauss(rng(21)), z = Array.from({ length: 240 }, () => [n(), n()]).filter(([a, c]) => Math.hypot(a, c) < 3), pts = z.map(() => add("circle", { r: 8, fill: INK }, G)), rings = [0.8, 1.5, 2.2].map(() => ln("", RED, 7, G)), centre = add("circle", { cx: P.X(0), cy: P.Y(0), r: 20, fill: RED, stroke: "#f4efe4", "stroke-width": 5 }, G);
const lh = T(1010, 1040, "height", "q", G, "end"), la = add("text", { transform: "translate(62 450) rotate(-90)", "text-anchor": "middle", class: "q", text: "arm span" }, G), M = plane({ x: [-3.2, 3.2], y: [0, 0.42], step: [0, 0], box: [230, 860, 780, 125], parent: G }), mb = add("path", { fill: "#efd08c", stroke: GOLD, "stroke-width": 6 }, G), mbase = base(230, 1010, 985, G);
const side = add("path", { fill: "#efd08c", stroke: GOLD, "stroke-width": 6, "fill-opacity": 0.8 }, G), cut = ln("", INK, 8, G), sl = add("path", { fill: "#e9b9aa", stroke: RED, "stroke-width": 7, "fill-opacity": 0.9 }, G), hit = add("circle", { fill: RED, stroke: "#f4efe4", "stroke-width": 5 }, G);
lesson((t) => {
  set(G, { o: go(0.1, 0.4) }); const quiz = t > at("quiz-0.3"), rho = track(0.8, ["tilt:circle-0.6", 1, 0], ["tilt:turn", 1.6, 0.95], ["marg-0.2", 0.9, 0.8]), s = Math.sqrt(1 - rho * rho), known = quiz ? 0 : go("cond:cut", 0.5) * (1 - go("quiz-0.4", 0.1));
  pts.forEach((e, i) => { const x = z[i][0], y = rho * x + s * z[i][1]; set(e, { cx: P.X(x), cy: P.Y(y), o: (Math.abs(y) > 3.15 ? 0 : 0.5) * go(`cloud:points+${(i * 0.004).toFixed(3)}`, 0.4) * (1 - 0.6 * go("cond")) }); });
  rings.forEach((e, k) => { const r0 = [0.8, 1.5, 2.2][k]; let q = ""; for (let i = 0; i <= 90; i++) { const a = (i / 90) * 2 * Math.PI; q += `${i ? "L" : "M"}${P.X(r0 * Math.cos(a)).toFixed(1)} ${P.Y(r0 * (rho * Math.cos(a) + s * Math.sin(a))).toFixed(1)}`; } set(e, { d: q, o: go(`hill:lines+${k * 0.25}`) * (1 - 0.45 * go("cond")) }); });
  set(centre, { o: show("mu:mean", "marg-0.2") }); $("c1").textContent = $("c2").textContent = fix(rho, rho * 10 === Math.round(rho * 10) ? (rho ? 1 : 0) : 2);
  const f = go("marg:look", 0.5), g1 = go("marg:shadow", 1.1), gone = go("cond-0.2", 0.5); set(mb, { d: under(M, (x) => bell(x) * g1, -3.2, 3.2), o: g1 > 0 ? 1 - gone : 0 }); set(mbase, { o: f * (1 - gone) });
  const bellAt = (x, m, sd, k) => { let q = `M${P.X(x)} ${P.Y(3.2)}`; for (let i = 0; i <= 100; i++) { const y = 3.2 - (6.4 * i) / 100; q += `L${(P.X(x) + 300 * k * bell(y, m, sd)).toFixed(1)} ${P.Y(y).toFixed(1)}`; } return q + "Z"; };
  const x = quiz ? 2 : 1, c = quiz ? go("quiz:two", 0.7) : go("cond:cut", 0.7), k = quiz ? go("answer:one", 0.8) : go("slice:bell", 0.9); set(cut, { d: `M${P.X(x)} ${P.Y(3.2)}V${mix(P.Y(3.2), P.Y(-3.2), c)}`, o: c > 0 ? 1 : 0 }); set(sl, { d: k > 0 ? bellAt(x, 0.8 * x, 0.6, k * (quiz ? 0.55 : 1)) : "", o: k > 0 ? 1 : 0 }); set(hit, { cx: P.X(x), cy: P.Y(0.8 * x), r: 20 * (quiz ? k : go("slice:centre", 0.4)) });
  const w = show("sharp", "ml", 0.6); set(side, { d: w > 0 ? bellAt(-3.2, 0, 1, w) : "", o: w > 0 ? 1 : 0 });
});''', css=".mat { display: inline-grid; grid-template-columns: 170px 170px; text-align: center; border-left: 7px solid; border-right: 7px solid; border-radius: 26px; padding: 6px 10px; }")

# ---------------------------------------------------------------- 7.12
page("7.12-transforming-random-variables", "Transforming random variables", "double-0.3",
 d(330,"say","2 × wider, 2 × lower","double:twice","square-0.3") + d(480,"say","the area stays 1","rule:area","square-0.3")
 + d(330,"eq","<i>y</i> = <i>x</i>²","square:square","many-0.3") + d(460,"say","half of the sand is below ¼","half:half","form-0.3") + d(500,"eq","new = " + frac("old","slope"),"form:new","many-0.3")
 + d(330,"say","area grows by | det <b>J</b> |","many:determinant","ml-0.3") + d(400,"say","normalizing flows: bend a bell into data","ml:flows","quiz-0.4"),
 [(385,"say","0 to 1, times 4.<br>How high?")], [(640,"eq","1 ÷ 4 = " + r("0.25"),"answer")],
 "Chance is never lost. It gets thinner or thicker", "7.13 Conditional expectation", C + r'''
const A = grp(), P = plane({ x: [0, 2.2], y: [0, 1.6], step: [0, 0], box: [130, 180, 860, 620], parent: A }), sa = add("path", { fill: "#efd08c", stroke: GOLD, "stroke-width": 6 }, A), band = ln("", INK, 14, A), kn = [add("circle", { cy: P.Y(0), r: 16, fill: INK }, A), add("circle", { cy: P.Y(0), r: 16, fill: INK }, A)]; [0, 1, 2].forEach((v) => T(P.X(v), P.Y(0) + 80, v, "", A)); const ht = T(0, 0, "", "shade", A), gr = Array.from({ length: 150 }, (_, i) => { const u = (i * 0.618034) % 1, w = (i * 0.754878) % 1; return [u, w, add("circle", { r: 5, fill: "#a8740a" }, A)]; });
const B = grp(), Xx = (v) => 160 + 800 * v, tp = 400, bot = 860, cols = ["#c8381a", "#1f5fa8", "#e2a413", "#22252b"], strips = Array.from({ length: 10 }, (_, i) => { const f = i % 2 ? "#e2a413" : "#efd08c"; return { i, a: box(Xx(i / 10), tp - 160, 80, 160, f, B), l: add("path", { fill: f, "fill-opacity": 0.35 }, B), b: add("path", { fill: f }, B) }; }); base(150, 970, tp, B); base(150, 970, bot, B); T(110, tp + 14, "x", "", B); T(110, bot + 14, "y", "", B); for (const v of [0, 0.5, 1]) T(Xx(v), tp - 185, v === 0.5 ? "½" : v, "sm q", B); for (const [v, s] of [[0, "0"], [0.25, "¼"], [1, "1"]]) T(Xx(v), bot + 66, s, "sm q", B); const half = ln(`M${Xx(0.5)} ${tp}L${Xx(0.25)} ${bot}`, RED, 9, B), hl = [box(Xx(0), tp - 160, 400, 160, RED, B, { "fill-opacity": 0.35 }), add("path", { fill: RED, "fill-opacity": 0.35 }, B)];
const D = grp(), small = plane({ x: [-0.5, 5.5], y: [-0.5, 5.5], step: [0, 0], box: [110, 90, 900, 900], parent: D }), quads = []; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) quads.push([i, j, add("path", { fill: (i + j) % 2 ? "#efd08c" : "#f7e6bd", stroke: GOLD, "stroke-width": 5 }, D)]); const warp = (x, y, k) => [x + k * (0.32 * y + 0.18 * Math.sin(1.1 * y) + 0.08 * x), y + k * (0.22 * x + 0.05 * x * y * 0.5)];
const F = grp(), V = plane({ x: [-5, 5], y: [0, 0.45], step: [0, 0], box: [95, 200, 930, 640], parent: F }), fl = add("path", { fill: "#e9b9aa", stroke: RED, "stroke-width": 9 }, F); base(95, 1025, V.Y(0), F);
const H = grp(), W = plane({ x: [0, 4.2], y: [0, 1.4], step: [0, 0], box: [130, 180, 860, 620], parent: H }), sh = add("path", { fill: "#efd08c", stroke: GOLD, "stroke-width": 6 }, H); base(130, 990, W.Y(0), H); [0, 1, 2, 3, 4].forEach((v) => T(W.X(v), W.Y(0) + 76, v, "", H)); const wh = T(0, 0, "", "shade", H);
lesson((t) => {
  set(A, { o: show(0.1, "square-0.3") }); const w = 1 + go("double:twice", 1.4), pour = go("sand:sand-0.4", 1), X = P.X(w); set(sa, { d: pour > 0 ? `M${P.X(0)} ${P.Y(0)}V${P.Y(pour / w)}H${X}V${P.Y(0)}Z` : "" }); set(band, { d: `M${P.X(0)} ${P.Y(0)}H${X}` }); set(kn[0], { cx: P.X(0) }); set(kn[1], { cx: X }); gr.forEach(([u, v, e]) => set(e, { cx: P.X(0.01 * w + u * w * 0.98), cy: P.Y((0.03 + v * 0.94) * (pour / w)), o: pour })); set(ht, { x: P.X(w / 2), y: P.Y(1 / w) - 26, text: `height ${fix(1 / w, w === 1 || w === 2 ? (w === 1 ? 0 : 1) : 2)}`, o: pour });
  set(B, { o: show("square", "many-0.3") }); const m = go("square:zero", 1.4), pile = go("dens:squeezed", 1.2); strips.forEach((s) => { const x0 = s.i / 10, x1 = x0 + 0.1, y0 = mix(x0, x0 * x0, m), y1 = mix(x1, x1 * x1, m), o = m > 0 ? 1 : 0, yb = mix(tp, bot, Math.min(1, m * 1.2)); set(s.l, { d: `M${Xx(x0)} ${tp}H${Xx(x1)}L${Xx(y1)} ${yb}H${Xx(y0)}Z`, o }); let q = `M${Xx(y0)} ${bot}`; for (let j = 0; j <= 12; j++) { const y = y0 + ((y1 - y0) * j) / 12, h = Math.min(330, 90 / Math.max(2 * Math.sqrt(y), 0.02)); q += `L${Xx(y)} ${bot - h * pile}`; } set(s.b, { d: q + `L${Xx(y1)} ${bot}Z`, stroke: "#a8740a", "stroke-width": pile > 0 ? 3 : 0, o: pile > 0 ? 1 : 0 }); });
  const hf = show("half", "dens-0.2"); set(half, { o: go("square:half") }); set(hl[0], { o: hf }); set(hl[1], { d: `M${Xx(0)} ${tp}H${Xx(0.5)}L${Xx(0.25)} ${bot}H${Xx(0)}Z`, o: hf });
  set(D, { o: show("many", "ml-0.3") }); const k = go("many:become", 1.6); quads.forEach(([i, j, e]) => { const c = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]].map(([x, y]) => warp(x, y, k)); set(e, { d: "M" + c.map(([x, y]) => `${small.X(x)} ${small.Y(y)}`).join("L") + "Z" }); });
  set(F, { o: show("ml", "quiz-0.4") }); const b1 = 1.9 * go("ml:bend", 2.4); let q = `M${V.X(-5)} ${V.Y(0)}`; for (let i = 0; i <= 240; i++) { const z = -4 + i / 30, y = z * (1 - 0.13 * b1) + b1 * Math.tanh(2 * z), dy = 1 - 0.13 * b1 + (2 * b1) / Math.cosh(2 * z) ** 2; q += `L${V.X(y)} ${V.Y(bell(z) / dy)}`; } set(fl, { d: q + `L${V.X(5)} ${V.Y(0)}Z` });
  set(H, { o: go("quiz", 0.4) }); const s = 1 + 3 * go("answer:four", 1.2); set(sh, { d: `M${W.X(0)} ${W.Y(0)}V${W.Y(1 / s)}H${W.X(s)}V${W.Y(0)}Z` }); set(wh, { x: W.X(s / 2), y: W.Y(1 / s) - 26, text: s === 1 ? "height 1" : `height ${(1 / s).toFixed(2)}` });
});''')

# ---------------------------------------------------------------- 7.13
page("7.13-conditional-expectation", "Conditional expectation", "name-0.3",
 d(330,"eq","E[score | " + r("red") + "] = 70","name","all-0.3","font-size: 80px") + d(440,"eq","E[score | " + b("blue") + "] = 80","name+0.6","all-0.3","font-size: 80px")
 + d(330,"eq",r("0.6 × 70"),"tower:seventy","spread-0.3") + d(440,"eq","+ " + b("0.4 × 80"),"tower:eighty","spread-0.3") + d(550,"eq","= 74","tower:four","spread-0.3") + d(720,"say",g("tower rule"),"tower:rule","spread-0.3")
 + d(330,"say","within: 100","within:hundred","best-0.3") + d(440,"say","between: 24","between:four","best-0.3") + d(550,"say","total: " + r("124"),"between:four#2","best-0.3") + d(720,"say",g("law of total variance"),"between:law","best-0.3")
 + d(330,"say","the cheapest guess is the average","guess:cheapest","ml-0.3") + d(400,"say","a model learns the average answer, given the input","ml:average","quiz-0.4"),
 [(385,"say","heads: 1 die.<br>Tails: 2 dice, added.")], [(640,"eq",frac("3.5 + 7","2") + " = " + r("5.25"),"answer")],
 "Average inside the groups, then over the groups", "7.14 Inequalities", C + r'''
const G = grp(), P = plane({ x: [35, 115], y: [0, 0.034], step: [0, 0], box: [110, 150, 900, 600], parent: G }), f1 = (x) => 0.6 * bell(x, 70, 10), f2 = (x) => 0.4 * bell(x, 80, 10), tot = ln("", INK, 9, G), a1 = add("path", { fill: RED, "fill-opacity": 0.4 }, G), a2 = add("path", { fill: BLUE, "fill-opacity": 0.4 }, G); base(110, 1010, P.Y(0), G); for (const v of [40, 60, 80, 100]) T(P.X(v), P.Y(0) + 62, v, "sm q", G); T(560, P.Y(0) + 250, "test score", "q", G);
const m1 = ln(`M${P.X(70)} ${P.Y(0)}V${P.Y(0.0255)}`, RED, 8, G), m2 = ln(`M${P.X(80)} ${P.Y(0)}V${P.Y(0.0255)}`, BLUE, 8, G), t1 = T(P.X(70) - 14, P.Y(0.0268), "70", "red", G, "end"), t2 = T(P.X(80) + 14, P.Y(0.0268), "80", "blue", G, "start"), mm = ln(`M${P.X(74)} ${P.Y(0) + 80}V${P.Y(0.0285)}`, INK, 10, G), mt = T(P.X(74), P.Y(0) + 150, "74", "lg", G), w1 = add("path", { fill: RED, d: arrow(P.X(70), 860, P.X(80), 860, 12) + arrow(P.X(70), 860, P.X(60), 860, 12) }, G), w2 = add("path", { fill: BLUE, d: arrow(P.X(80), 905, P.X(90), 905, 12) + arrow(P.X(80), 905, P.X(70), 905, 12) }, G), bt = add("path", { fill: INK, d: arrow(P.X(74), 235, P.X(70), 235, 10) + arrow(P.X(74), 235, P.X(80), 235, 10) }, G);
const B = grp(), Q = plane({ x: [45, 95], y: [0, 620], step: [0, 0], box: [130, 160, 860, 640], parent: B }), cost = (v) => 100 + (v - 70) ** 2; base(130, 990, Q.Y(0), B); ln(Q.path(cost, 48, 92), RED, 11, B); for (const v of [50, 60, 70, 80, 90]) T(Q.X(v), Q.Y(0) + 62, v, "sm q", B); T(560, Q.Y(0) + 140, "your guess for a red student", "q", B); T(150, 140, "average cost", "q", B, "start"); const ball = add("circle", { r: 24, fill: INK }, B), low = T(Q.X(70), Q.Y(100) + 78, "lowest", "", B);
const S = grp(), V = plane({ x: [0, 10], y: [0, 10], step: [2, 2], parent: S }), reg = (x) => 2 + 0.9 * x - 0.055 * x * x + 0.9 * Math.sin(0.8 * x), nn = gauss(rng(17)), sc = Array.from({ length: 170 }, (_, i) => { const x = 0.2 + 9.6 * ((i * 0.618034) % 1); return add("circle", { cx: V.X(x), cy: V.Y(reg(x) + 0.75 * nn()), r: 10, fill: INK, "fill-opacity": 0.35 }, S); }), rc = ln("", RED, 14, S); T(1010, 1056, "input", "q", S, "end"); T(115, 130, "answer", "q", S, "start");
const H = grp(), coin = (x, y, s, f) => { const e = grp(H); add("circle", { cx: x, cy: y, r: 95, fill: f, stroke: INK, "stroke-width": 7 }, e); T(x, y + 18, s, f === GOLD ? "bare" : "on", e); return e; }, dice = (x, y, e) => box(x - 60, y - 60, 120, 120, "#fffdf7", e, { rx: 18, stroke: INK, "stroke-width": 7 }), c0 = coin(210, 540, "coin", GOLD), h1 = grp(H), h2 = grp(H); add("path", { d: arrow(320, 490, 520, 320, 12), fill: INK }, h1); dice(620, 290, h1); add("path", { d: arrow(320, 590, 520, 760, 12), fill: INK }, h2); dice(620, 790, h2); dice(770, 790, h2); T(390, 350, "heads", "sm", h1); T(390, 780, "tails", "sm", h2); const v1 = T(770, 312, "3.5", "lg red", H, "start"), v2 = T(870, 820, "7", "lg red", H, "start");
lesson((t) => {
  set(G, { o: show(0.1, "best-0.3") }); const p1 = go("two:red", 0.9), p2 = go("two:blue", 0.9); set(a1, { d: under(P, (x) => f1(x) * p1, 35, 115) }); set(a2, { d: under(P, (x) => f2(x) * p2, 35, 115) }); set(m1, { o: go("two:seventy") }); set(t1, { o: go("two:seventy") }); set(m2, { o: go("two:eighty") }); set(t2, { o: go("two:eighty") }); set(tot, { d: P.path((x) => f1(x) + f2(x), 35, 35 + 80 * go("all:whole", 1.2), 200), o: go("all:whole", 0.2) }); set(mm, { o: show("tower:four", "spread:inside-0.2") }); set(mt, { o: show("tower:four", "spread:inside-0.2") });
  set(w1, { o: go("spread:inside") }); set(w2, { o: go("spread:inside+0.2") }); set(bt, { o: go("spread:themselves") });
  set(B, { o: show("best", "ml-0.3") }); const v = track(49, ["best:guess", 1.2, 88], ["best:square", 1.3, 56], ["guess:cheapest-0.4", 1.4, 70]); set(ball, { cx: Q.X(v), cy: Q.Y(cost(v)) - 24 }); set(low, { o: go("guess:average") });
  set(S, { o: show("ml", "quiz-0.4") }); set(rc, { d: V.path(reg, 0.1, 0.1 + 9.8 * go("ml:average", 1.6)) });
  set(H, { o: go("quiz", 0.4) }); set(h1, { o: go("quiz:heads") }); set(h2, { o: go("quiz:tails") }); set(v1, { o: go("answer:three") }); set(v2, { o: go("answer:seven") });
});''')

# ---------------------------------------------------------------- 7.14
page("7.14-inequalities", "Inequalities", "mark:one-0.7",
 d(330,"eq","at most " + frac("10","40") + " = " + r("¼"),"mark:one","cheb-0.3") + d(530,"say","the share that waits 40 or more","mark:one","cheb-0.3") + d(740,"say",g("Markov") + ": average ÷ limit","rule:average","cheb-0.3")
 + d(330,"say",g("Chebyshev"),"cheb:quarters","jen-0.3") + d(440,"eq","within 2σ:<br>at least " + r("75%"),"cheb:quarters","jen-0.3") + d(720,"eq","this shape: <span id='sh'>95%</span>","any:bell","jen-0.3","font-size: 80px")
 + d(330,"eq",b("4² = 16"),"jen:sixteen","ml-0.3") + d(460,"eq",frac("4 + 36","2") + " = " + r("20"),"chord:twenty","ml-0.3") + d(660,"say",g("Jensen") + ": the average of the squares is never below the square of the average","always:average","ml-0.3")
 + d(400,"say","promises that hold for any data","ml:promise","quiz-0.4"),
 [(385,"say","average 5 minutes. Who waits 50 or more?")], [(640,"eq","at most " + frac("5","50") + " = " + r("10%"),"answer")],
 "Know a little, and you can still promise something", "7.15 Convergence and the law of large numbers", C + r'''
const seesaw = (lim, avg, n, p) => { const e = grp(p), X = (v) => 150 + (v / lim) * 780; base(110, 990, 660, e); for (const v of [0, avg, lim]) { ln(`M${X(v)} 650V674`, INK, 6, e); T(X(v), 735, v, v === avg ? "red" : "", e); } T(560, 850, "minutes of waiting", "q", e); const men = Array.from({ length: n }, (_, i) => { const m = grp(e); add("circle", { cx: 0, cy: -118, r: 27, fill: i === n - 1 ? RED : BLUE }, m); add("path", { d: "M-32 0V-50a32 32 0 0 1 64 0V0Z", fill: i === n - 1 ? RED : BLUE }, m); return m; }); const tri = add("path", { d: `M${X(avg)} 640l-34 -58h68Z`, fill: INK, transform: `translate(0 -8)` }, e); return { e, X, men, tri }; };
const A = seesaw(40, 10, 4, "art"), H = seesaw(50, 5, 10, "art");
const B = grp(), P = plane({ x: [-4, 4], y: [0, 0.62], step: [0, 0], box: [95, 150, 930, 620], parent: B }), cb = ln("", INK, 9, B), ins = add("path", { fill: "#e9b9aa" }, B); B.insertBefore(ins, cb); base(95, 1025, P.Y(0), B); const mk = [-2, 0, 2].map((v) => { T(P.X(v), P.Y(0) + 70, v ? `${v < 0 ? "−" : "+"}2σ` : "mean", "", B); return ln(`M${P.X(v)} ${P.Y(0) + 16}V${v ? P.Y(0.5) : P.Y(0)}`, RED, 6, B, { "stroke-dasharray": "3 14" }); });
// Shapes with mean zero and spread one: a bell, and three lumps with heavy sides.
const lump = (x) => 0.76 * bell(x, 0, 0.35) + 0.12 * bell(x, 2.6, 0.32) + 0.12 * bell(x, -2.6, 0.32), sd2 = Math.sqrt(0.76 * 0.35 ** 2 + 0.24 * (2.6 ** 2 + 0.32 ** 2)), odd = (x) => sd2 * lump(x * sd2), share = (f) => { let s = 0; for (let i = 0; i < 400; i++) s += f(-2 + (i + 0.5) * 0.01) * 0.01; return s; };
const J = grp(), Q = plane({ x: [0, 7], y: [0, 42], step: [1, 10], box: [150, 75, 850, 860], parent: J }), cu = ln("", BLUE, 12, J), ch = ln(`M${Q.X(2)} ${Q.Y(4)}L${Q.X(6)} ${Q.Y(36)}`, RED, 9, J), pts = [[2, 4], [6, 36]].map(([x, y]) => add("circle", { cx: Q.X(x), cy: Q.Y(y), r: 18, fill: INK }, J)), dn = add("circle", { cx: Q.X(4), cy: Q.Y(16), r: 22, fill: BLUE }, J), up = add("circle", { cx: Q.X(4), cy: Q.Y(20), r: 22, fill: RED }, J), t16 = T(Q.X(4) + 34, Q.Y(16) + 40, "16", "blue", J, "start"), t20 = T(Q.X(4) - 34, Q.Y(20) - 10, "20", "red", J, "end"); for (const v of [2, 4, 6]) T(Q.X(v), Q.Y(0) + 66, v, "", J); for (const v of [10, 20, 30, 40]) T(Q.X(0) - 16, Q.Y(v) + 16, v, "sm q", J, "end");
const M = grp(), rowsM = [["Markov", "an average"], ["Chebyshev", "an average and a spread"], ["Jensen", "a curve that bends up"]].map(([a, c], i) => { const e = grp(M), y = 200 + i * 270; box(130, y, 860, 210, "#fffdf7", e, { rx: 20, stroke: PALE, "stroke-width": 5 }); T(180, y + 95, a, "lg", e, "start"); T(180, y + 165, c, "q", e, "start"); return e; });
lesson((t) => {
  set(A.e, { o: show(0.1, "cheb-0.3") }); const mv = go("wait:forty", 1), pt = [mix(6, 0, go("mark", 1)), mix(9, 0, go("mark", 1)), mix(12, 0, go("mark", 1)), mix(13, 40, go("mark", 1))]; A.men.forEach((m, i) => set(m, { transform: `translate(${A.X(pt[i]) + (i < 3 ? (i - 1) * 74 * go("mark", 1) : 0)} 640)`, o: go(0.3 + i * 0.3) })); set(A.tri, { o: 0 });
  set(B, { o: show("cheb", "jen-0.3") }); const k = go("any:shape", 1.5), f = (x) => mix(bell(x), odd(x), k); set(cb, { d: P.path(f, -4, 4, 320) }); set(ins, { d: under(P, f, -2, 2, 240), o: go("cheb:quarters") }); mk.forEach((e) => set(e, { o: go("cheb:deviations") })); $("sh").textContent = Math.round(100 * share(f)) + "%";
  set(J, { o: show("jen", "ml-0.3") }); set(cu, { d: Q.path((x) => x * x, 0, 6.45 * go("jen:square", 1.2)) }); pts.forEach((e, i) => set(e, { o: go(i ? "jen:six" : "jen:two") })); set(dn, { o: go("jen:sixteen") }); set(t16, { o: go("jen:sixteen") }); set(up, { o: go("chord:twenty") }); set(t20, { o: go("chord:twenty") }); set(ch, { o: go("chord:average") });
  set(M, { o: show("ml", "quiz-0.4") }); rowsM.forEach((e, i) => set(e, { o: go(`ml+${0.2 + i * 0.35}`) }));
  set(H.e, { o: go("quiz", 0.4) }); const a = go("answer", 1); H.men.forEach((m, i) => set(m, { transform: `translate(${mix(H.X(5) + (i - 4.5) * 40, i === 9 ? H.X(50) : H.X(0) + (i % 3) * 66 - 10, a)} ${640 - (i === 9 ? 0 : Math.floor(i / 3) * 155 * a)})` })); set(H.tri, { o: 0 });
});''')

# ---------------------------------------------------------------- 7.15
page("7.15-law-of-large-numbers-clt", "Convergence, the law of large numbers and the central limit theorem", "settle:settles-0.5",
 d(330,"say",g("law of large numbers"),"lln:law","root-0.3") + d(520,"say","converge: leaving the band gets as rare as you like","conv:rare","root-0.3")
 + d(330,"eq","error ≈ " + frac("σ","√<i>n</i>"),"root:square","one-0.3") + d(540,"say","4 × the data,<br>half the error","root:four","one-0.3")
 + d(330,"eq","<span id='nd'>1 die</span>","one:one","clt-0.3") + d(330,"say",g("central limit theorem"),"clt:central","fail-0.3") + d(520,"say","many small, independent pushes make a bell","why:pushes","fail-0.3") + d(400,"say","wild values: the average never settles","fail:never","quiz-0.4"),
 [(385,"say","an error 10 times smaller. How much more data?")], [(640,"eq","√100 = 10","answer:root"),(760,"eq",r("100 times"),"answer")],
 "One roll is chance. A thousand are a pattern", "7.16 Markov chains", C + r'''
const A = grp(), P = plane({ x: [0, 400], y: [1, 6], step: [100, 1], box: [130, 90, 860, 800], parent: A }), bandA = box(130, P.Y(3.8), 860, P.Y(3.2) - P.Y(3.8), GOLD, A, { "fill-opacity": 0.35 }), target = ln(`M130 ${P.Y(3.5)}H990`, INK, 5, A, { "stroke-dasharray": "3 14" }); for (let v = 1; v <= 6; v++) T(110, P.Y(v) + 16, v, "sm q", A, "end"); for (const v of [100, 200, 300, 400]) T(P.X(v), 955, v, "sm q", A); T(560, 1030, "number of rolls", "q", A);
const runs = Array.from({ length: 7 }, (_, k) => { const u = rng(40 + k); let s = 0; return { avg: Array.from({ length: 400 }, (_, i) => { s += 1 + Math.floor(6 * u()); return s / (i + 1); }), e: ln("", [RED, BLUE, GOLD, INK, "#7a7f8a", BLUE, GOLD][k], k ? 6 : 10, A) }; }); A.appendChild(runs[0].e);
const pathOf = (V, a, n) => { let q = ""; for (let i = 0; i < n; i++) q += `${i ? "L" : "M"}${V.X(i + 1).toFixed(1)} ${V.Y(a[i]).toFixed(1)}`; return q; };
const E = grp(), Q = plane({ x: [0, 420], y: [0, 0.6], step: [100, 0.2], box: [150, 120, 850, 740], parent: E }), er = ln(Q.path((x) => 1.708 / Math.sqrt(x), 8.2, 420, 300), BLUE, 12, E), mark = [[100, 0.171, "0.17"], [400, 0.0854, "0.085"]].map(([x, y, s]) => { const e = grp(E); add("circle", { cx: Q.X(x), cy: Q.Y(y), r: 20, fill: RED }, e); T(Q.X(x), Q.Y(y) - 40, s, "red", e); return e; }); for (const v of [100, 200, 300, 400]) T(Q.X(v), Q.Y(0) + 62, v, "sm q", E); T(575, Q.Y(0) + 140, "number of rolls", "q", E); T(170, 160, "typical error", "q", E, "start");
const conv = (a, c) => { const o = Array(a.length + c.length - 1).fill(0); a.forEach((x, i) => c.forEach((y, j) => (o[i + j] += x * y))); return o; }, power = (d, n) => { let o = d; for (let i = 1; i < n; i++) o = conv(o, d); return o; };
// A bar chart of the sum of n draws, squeezed to the same width: middle four spreads each way.
const hist = (d, n, fill, wide) => { const e = grp(), o = power(d, n), m = o.reduce((a, p, i) => a + p * i, 0), sd = Math.sqrt(o.reduce((a, p, i) => a + p * (i - m) ** 2, 0)), w = wide / sd, peak = Math.max(...o); o.forEach((p, i) => { const x = 560 + (i - m) * w; if (p > peak * 0.002 && x > 90 && x < 1030) { const h = (560 * p) / w * (wide / 128) * 1.75 * 128 / 1; const hh = Math.min(700, (p / w) * 128 * 1350 / 1 * 1); box(x - w / 2 + Math.min(5, w * 0.08), 860 - hh, w - Math.min(10, w * 0.16), hh, fill, e); } }); base(95, 1025, 863, e); return e; };
const die = Array(6).fill(1 / 6), odd = [0.5, 0.25, 0.12, 0.07, 0.04, 0.02], D = [1, 2, 3, 10].map((n) => hist(die, n, BLUE, 128)), O = [1, 3, 8, 40].map((n) => hist(odd, n, RED, 128)), bellO = grp(), BP = plane({ x: [-3.6328, 3.6328], y: [0, 0.52], step: [0, 0], box: [95, 158, 930, 702], parent: bellO }), bl = ln(BP.path((x) => bell(x), -3.6, 3.6), INK, 9, bellO);
const F = grp(), W = plane({ x: [0, 400], y: [-12, 12], step: [100, 4], box: [130, 90, 860, 800], parent: F }), wild = [3, 14].map((sd, k) => { const u = rng(sd); let s = 0; return { avg: Array.from({ length: 400 }, (_, i) => { s += Math.tan(Math.PI * (u() - 0.5)); return Math.max(-11.9, Math.min(11.9, s / (i + 1))); }), e: ln("", [RED, BLUE][k], 8, F) }; }); T(560, 1000, "number of draws", "q", F);
const H = grp(), few = Array.from({ length: 100 }, (_, i) => box(150 + (i % 10) * 82, 130 + Math.floor(i / 10) * 82, 66, 66, i ? "#b9cbe0" : BLUE, H, { rx: 9 }));
lesson((t) => {
  set(A, { o: show(0.1, "root-0.3") }); runs.forEach((q, k) => { const n = k ? Math.floor(400 * line(`lln+${k * 0.25}`, 2.6)) : Math.floor(400 * Math.pow(line("roll:again", at("settle.end") - at("roll:again")), 1.7)) ; set(q.e, { d: pathOf(P, q.avg, n), o: k ? 0.75 : 1 }); }); set(target, { o: go("settle:three") }); set(bandA, { o: go("conv:band") });
  set(E, { o: show("root", "one-0.3") + go("quiz", 0.4) * 0 }); mark.forEach((e, i) => set(e, { o: go(i ? "root:half" : "root:four") }));
  const seg = (list, times, out) => list.forEach((e, i) => set(e, { o: show(times[i], times[i + 1] || out, 0.5) })); seg(D, ["one", "more:two", "more:three", "more:ten"], "clt-0.3"); $("nd").textContent = t < at("more:two") ? "1 die" : t < at("more:three") ? "2 dice" : t < at("more:ten") ? "3 dice" : "10 dice";
  seg(O, ["clt", "clt:add", "clt:enough", "clt:becomes"], "fail-0.3"); set(bellO, { o: Math.max(show("more:bell", "clt-0.3"), show("clt:bell", "fail-0.3")) });
  set(F, { o: show("fail", "quiz-0.4") }); wild.forEach((q, k) => set(q.e, { d: pathOf(W, q.avg, Math.floor(400 * line(`fail:single+${k * 0.5}`, 3.2))) }));
  set(H, { o: go("quiz", 0.4) }); few.forEach((e, i) => set(e, { o: i ? go(`answer+${(i * 0.012).toFixed(3)}`, 0.3) : 1 }));
});''')

# ---------------------------------------------------------------- 7.16
page("7.16-markov-chains", "Markov chains", "walk-0.3",
 d(330,"say","tomorrow depends only on today","prop:only","matrix-0.3")
 + d(330,"eq","<span class='mat'><span>0.9</span><span>0.1</span><span>0.5</span><span>0.5</span></span>","matrix:numbers","long-0.3") + d(590,"say","transition matrix: each row adds up to 1","matrix:transition","step-0.2") + d(590,"eq","sun: <span id='pr'>50%</span>","step:fifty","long-0.3")
 + d(330,"eq",frac("5","6") + " ≈ " + r("83%"),"long:five","ml-0.3") + d(520,"say","from any start","other:same","ml-0.3") + d(660,"say",g("stationary distribution"),"stat:stationary","ml-0.3")
 + d(400,"say","time spent on a page = its rank","ml:share","quiz-0.4"),
 [(385,"say","both stay the same 8 times out of 10. How often sunny?")], [(640,"eq",r("50%"),"answer")],
 "Only today matters. In the long run, not even today", "7.17 Random processes", C + r'''
const town = (a, c, p) => { const e = grp(p); const L1 = [330, 540], L2 = [790, 540], arc = (d) => ln(d, INK, 8, e), tip = (x, y, ang) => add("path", { d: "M0 0L-34 -17V17Z", transform: `translate(${x} ${y}) rotate(${ang})`, fill: INK }, e); arc("M395 440Q560 330 720 432"); tip(738, 444, 36); arc("M725 640Q560 750 400 648"); tip(382, 636, 216); arc("M262 440C170 260 420 220 385 405"); tip(380, 424, 100); arc("M735 655C700 850 950 830 860 655"); tip(850, 634, 245);
  add("circle", { cx: L1[0], cy: L1[1], r: 120, fill: GOLD }, e); add("circle", { cx: L2[0], cy: L2[1], r: 120, fill: BLUE }, e); T(...[L1[0], L1[1] + 20], "sun", "lg bare", e); T(L2[0], L2[1] + 20, "rain", "lg on", e); T(560, 345, c[0], "", e); T(560, 768, c[1], "", e); T(320, 215, a[0], "", e); T(800, 885, a[1], "", e); return e; };
const G = grp(), tn = town(["0.9", "0.5"], ["0.1", "0.5"], G), who = add("circle", { r: 26, fill: RED, stroke: "#f4efe4", "stroke-width": 7 }, G), days = Array.from({ length: 5 }, (_, i) => { const s = "rsssr"[i], e = grp(G); add("circle", { cx: 330 + i * 115, cy: 985, r: 40, fill: s === "s" ? GOLD : BLUE }, e); return e; });
const S = grp(), P = plane({ x: [0, 8], y: [0, 1], step: [1, 0.25], box: [170, 110, 830, 750], parent: S }), lim = ln(`M170 ${P.Y(5 / 6)}H1000`, INK, 6, S, { "stroke-dasharray": "3 14" }), seq = [0, 1].map((s0) => { let p = s0; const v = [p]; for (let i = 0; i < 8; i++) v.push((p = 0.9 * p + 0.5 * (1 - p))); return { v, l: ln("", s0 ? BLUE : RED, 9, S), d: v.map((y, i) => add("circle", { cx: P.X(i), cy: P.Y(y), fill: s0 ? BLUE : RED }, S)) }; }); for (const [v, s] of [[0, "0"], [0.5, "50%"], [1, "100%"]]) T(150, P.Y(v) + 16, s, "sm q", S, "end"); for (let i = 0; i <= 8; i++) T(P.X(i), P.Y(0) + 62, i, "sm q", S); T(585, P.Y(0) + 140, "days from now", "q", S); T(190, 90, "chance of sun", "q", S, "start"); const l56 = T(1000, P.Y(5 / 6) + 62, "5/6", "", S, "end");
const N = grp(), at2 = [[560, 220], [230, 430], [890, 430], [330, 800], [790, 800]], links = [[1, 0], [2, 0], [0, 3], [3, 0], [3, 1], [4, 0], [4, 2], [0, 4], [1, 3], [2, 4]], rank = (() => { let v = Array(5).fill(0.2); for (let k = 0; k < 200; k++) { const w = Array(5).fill(0.03); links.forEach(([a, c]) => (w[c] += (0.85 * v[a]) / links.filter((q) => q[0] === a).length)); v = w; } return v; })(); links.forEach(([a, c]) => { const [x1, y1] = at2[a], [x2, y2] = at2[c], L0 = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L0, uy = (y2 - y1) / L0, ox = -uy * 14, oy = ux * 14; add("path", { d: arrow(x1 + ux * 60 + ox, y1 + uy * 60 + oy, x2 - ux * 118 + ox, y2 - uy * 118 + oy, 8), fill: "#8b887f" }, N); }); const page = at2.map(([x, y], i) => [add("circle", { cx: x, cy: y, fill: i ? BLUE : RED }, N), T(x, y + 17, "", "on sm", N)]), hop = add("circle", { r: 20, fill: GOLD, stroke: INK, "stroke-width": 6 }, N); const uu = rng(9), trip = [3]; for (let i = 0; i < 12; i++) { const o = links.filter((q) => q[0] === trip[i]); trip.push(o[Math.floor(uu() * o.length)][1]); }
const H = grp(); town(["0.8", "0.8"], ["0.2", "0.2"], H); const hs = [T(330, 985, "50%", "lg", H), T(790, 985, "50%", "lg", H)];
const spot = { s: [330, 640], r: [790, 640] };
lesson((t) => {
  set(G, { o: show(0.1, "step-0.3") }); const m = ["walk:rain", "walk:sun", "walk:sun#2", "walk:sun#3", "walk:rain#2"], route = "rsssr"; let x = 790, y = 600; for (let i = 1; i < 5; i++) { const k = go(`${m[i]}-0.2`, 0.5), a = spot[route[i - 1]], c = spot[route[i]]; if (k > 0) { x = mix(a[0], c[0], k); y = 600 - (a === c ? 210 : 170) * Math.sin(Math.PI * k) * (route[i] === "r" ? -0.9 : 1); } } set(who, { cx: x, cy: y, o: show("walk:rainy", "matrix-0.3") }); days.forEach((e, i) => set(e, { o: show(m[i], "matrix-0.3") }));
  set(S, { o: show("step", "ml-0.3") }); const stage = [go("step", 0.4), go("step:fifty", 0.5), go("step:seventy", 0.5), go("step:seventy#2", 0.5), ...[0, 1, 2, 3, 4].map((i) => go(`long:climbs+${i * 0.35}`, 0.4))]; seq.forEach((q, s) => { const ks = s ? q.v.map((_, i) => go(`other:sunny+${i * 0.3}`, 0.4)) : stage; let path = ""; q.v.forEach((v, i) => { if (ks[i] > 0) { const k = ks[i], a = q.v[Math.max(0, i - 1)]; path += `${i ? "L" : "M"}${P.X(i - (i ? 1 - k : 0))} ${P.Y(mix(a, v, k))}`; } set(q.d[i], { r: 17 * ks[i] }); }); set(q.l, { d: path }); });
  $("pr").textContent = t < at("step:seventy") ? "50%" : t < at("step:seventy#2") ? "70%" : "78%"; set(lim, { o: go("long:stops") }); set(l56, { o: go("long:five") });
  set(N, { o: show("ml", "quiz-0.4") }); const g1 = go("ml:share", 1.2); page.forEach(([e, l], i) => { set(e, { r: mix(62, 36 + 190 * rank[i], g1) }); set(l, { text: Math.round(100 * rank[i]) + "%", o: g1 }); }); const w = Math.max(0, Math.min(11.99, (t - at("ml:clicks")) / 0.55)), i0 = Math.floor(w), k1 = Math.min(1, (w - i0) * 1.6), [ax, ay] = at2[trip[i0]], [bx, by] = at2[trip[i0 + 1]]; set(hop, { cx: mix(ax, bx, k1), cy: mix(ay, by, k1) - 78, o: go("ml:clicks") });
  set(H, { o: go("quiz", 0.4) }); hs.forEach((e) => set(e, { o: go("answer") }));
});''', css=".mat { display: inline-grid; grid-template-columns: 170px 170px; text-align: center; border-left: 7px solid; border-right: 7px solid; border-radius: 26px; padding: 6px 10px; }")

# ---------------------------------------------------------------- 7.17
page("7.17-random-processes", "Random processes", "many-0.3",
 d(330,"eq","100 steps: " + r("10"),"root:ten","brown-0.3") + d(440,"eq","400 steps: " + r("20"),"root:twenty","brown-0.3") + d(590,"eq","spread ≈ √<i>n</i>","root:square","brown-0.3")
 + d(330,"say",g("Brownian motion") + ": steps without a size","brown:brownian","ml-0.3") + d(330,"say","diffusion: add noise, then learn to walk back","ml:noise","poi-0.3") + d(330,"say",g("Poisson process") + ": the count jumps","poi:poisson","gp-0.3")
 + d(330,"say",g("Gaussian process") + ": random curves","gp:gaussian","mart-0.3") + d(560,"say","shaded: how unsure it is","data:unsure","mart-0.3") + d(330,"say",g("martingale") + ": the best guess is today’s value","mart:martingale","quiz-0.4"),
 [(385,"say","900 steps. How far from the start?")], [(640,"eq","√900 = " + r("30"),"answer")],
 "One draw, one whole path", "8.1 Describing and sampling data", C + r'''
const A = grp(), P = plane({ x: [0, 420], y: [-52, 52], step: [100, 20], box: [130, 90, 860, 820], parent: A }), walks = Array.from({ length: 26 }, (_, k) => { const u = rng(100 + k); let s = 0; const v = [0]; for (let i = 0; i < 420; i++) v.push((s += u() < 0.5 ? 1 : -1)); return { v, e: ln("", [BLUE, GOLD, "#7a7f8a"][k % 3], 4, A, { "stroke-opacity": 0.65 }) }; }), env = add("path", { fill: RED, "fill-opacity": 0.14, stroke: RED, "stroke-width": 7 }, A); for (const v of [100, 200, 300, 400]) T(P.X(v), 975, v, "sm q", A); T(560, 1045, "steps", "q", A); const bars2 = [[100, 10], [400, 20]].map(([x, y]) => { const e = grp(A); ln(`M${P.X(x)} ${P.Y(0)}V${P.Y(y)}`, RED, 12, e); T(P.X(x) - 18, P.Y(y) - 22, y, "red lg", e); return e; });
const Z = grp(), Q = plane({ x: [0, 16], y: [-5, 5], step: [2, 1], box: [130, 90, 860, 820], parent: Z }), zw = ln("", RED, 11, Z), coinT = T(170, 160, "", "lg", Z, "start"), first = [1, 1, -1, 1, 1, -1, -1, 1, 1, 1, -1, -1, 1, -1, -1, 1]; T(560, 985, "steps", "q", Z);
const B = grp(), V = plane({ x: [0, 1], y: [-1.6, 1.6], step: [0.125, 0.4], box: [130, 90, 860, 860], parent: B }), bw = ln("", INK, 6, B), fine = (() => { const n = gauss(rng(31)), N = 1024; let s = 0; const v = [0]; for (let i = 0; i < N; i++) v.push((s += n() / Math.sqrt(N))); return v; })();
const I = grp(), nI = gauss(rng(77)), pic = ["..xx..xx..", ".xxxxxxxx.", "xxxxxxxxxx", "xxxxxxxxxx", "xxxxxxxxxx", ".xxxxxxxx.", "..xxxxxx..", "...xxxx...", "....xx....", ".........."].flatMap((q, j) => [...q].map((c, i) => ({ on: c === "x" ? 1 : -1, n: nI(), n2: nI(), e: box(150 + i * 82, 130 + j * 82, 80, 80, INK, I) })));
const C2 = grp(), W = plane({ x: [0, 10], y: [0, 9], step: [0, 1], box: [130, 110, 860, 720], parent: C2 }), times = [0.9, 1.7, 3.3, 3.8, 5.6, 7.4, 7.9, 9.1], st = ln("", BLUE, 12, C2), ring = times.map((x) => add("circle", { cx: W.X(x), cy: 905, fill: RED }, C2)); base(130, 990, 905, C2); T(560, 1010, "time", "q", C2); T(150, 90, "calls so far", "q", C2, "start");
const F = grp(), U = plane({ x: [0, 10], y: [-3.2, 3.2], step: [2, 1], box: [95, 75, 930, 930], parent: F }), xs = Array.from({ length: 61 }, (_, i) => i / 6), kr = (a, c) => Math.exp(-0.5 * ((a - c) / 1.15) ** 2);
// Curves drawn from a Gaussian process, before and after seeing three points.
const chol = (M) => { const n = M.length, L0 = M.map((q) => q.map(() => 0)); for (let i = 0; i < n; i++) for (let j = 0; j <= i; j++) { let s = M[i][j]; for (let k = 0; k < j; k++) s -= L0[i][k] * L0[j][k]; L0[i][j] = i === j ? Math.sqrt(Math.max(s, 1e-9)) : s / L0[j][j]; } return L0; };
const seen = [[1.8, 1.1], [4.6, -0.9], [7.6, 0.8]], Kd = seen.map(([a]) => seen.map(([c]) => kr(a, c))), Ld = chol(Kd), solve = (b0) => { const y = []; for (let i = 0; i < 3; i++) { let s = b0[i]; for (let k = 0; k < i; k++) s -= Ld[i][k] * y[k]; y[i] = s / Ld[i][i]; } const x = [0, 0, 0]; for (let i = 2; i >= 0; i--) { let s = y[i]; for (let k = i + 1; k < 3; k++) s -= Ld[k][i] * x[k]; x[i] = s / Ld[i][i]; } return x; };
const Lp = chol(xs.map((a, i) => xs.map((c, j) => kr(a, c) + (i === j ? 1e-6 : 0)))), ws = xs.map((a) => solve(seen.map(([c]) => kr(a, c)))), nG = gauss(rng(12)), draws = Array.from({ length: 6 }, () => { const z = xs.map(() => nG()), pr = Lp.map((q) => q.reduce((s, v, i) => s + v * z[i], 0)); const at0 = seen.map(([c]) => { const i = Math.min(59, Math.floor(c * 6)), f = c * 6 - i; return pr[i] * (1 - f) + pr[i + 1] * f; }); return { pr, po: xs.map((_, i) => pr[i] + ws[i].reduce((s, w, k) => s + w * (seen[k][1] - at0[k]), 0)) }; }), mean = xs.map((_, i) => ws[i].reduce((s, w, k) => s + w * seen[k][1], 0)), sdv = xs.map((a, i) => Math.sqrt(Math.max(0, 1 - ws[i].reduce((s, w, k) => s + w * kr(a, seen[k][0]), 0))));
const shade = add("path", { fill: GOLD, "fill-opacity": 0.3 }, F), gl = draws.map((_, i) => ln("", [RED, BLUE, GOLD, INK, "#7a7f8a", BLUE][i], 7, F)), sp = seen.map(([x, y]) => add("circle", { cx: U.X(x), cy: U.Y(y), fill: INK, stroke: "#f4efe4", "stroke-width": 5 }, F));
const M = grp(), R2 = plane({ x: [0, 60], y: [0, 40], step: [10, 10], box: [130, 110, 860, 780], parent: M }), money = Array.from({ length: 12 }, (_, k) => { const u = rng(300 + k), v = [20]; for (let i = 0; i < 60; i++) v.push(v[i] + (u() < 0.5 ? 1 : -1)); return { v, e: ln("", "#8b887f", 5, M, { "stroke-opacity": 0.7 }) }; }), flat = ln(`M130 ${R2.Y(20)}H990`, RED, 12, M); T(150, 90, "money", "q", M, "start"); T(560, 985, "rounds of the game", "q", M);
const H = grp(), X9 = plane({ x: [0, 950], y: [-70, 70], step: [300, 30], box: [130, 90, 860, 820], parent: H }), w9 = Array.from({ length: 9 }, (_, k) => { const u = rng(500 + k); let s = 0; const v = [0]; for (let i = 0; i < 900; i++) v.push((s += u() < 0.5 ? 1 : -1)); let q = ""; for (let i = 0; i <= 900; i += 3) q += `${i ? "L" : "M"}${X9.X(i).toFixed(1)} ${X9.Y(Math.max(-69, Math.min(69, v[i]))).toFixed(1)}`; return ln(q, "#8b887f", 4, H, { "stroke-opacity": 0.6, pathLength: 1, "stroke-dasharray": 1 }); }), b9 = ln(`M${X9.X(900)} ${X9.Y(0)}V${X9.Y(30)}`, RED, 14, H), t9 = T(X9.X(900) - 30, X9.Y(30) - 20, "30", "red lg", H); for (const v of [300, 600, 900]) T(X9.X(v), 975, v, "sm q", H);
const trace = (V0, v, n, sx = 1) => { let q = ""; const m = Math.min(v.length - 1, Math.ceil(n)); for (let i = 0; i <= m; i++) { const f = i === m && n < m ? n - (m - 1) : 1, y = i === m && i ? v[i - 1] + (v[i] - v[i - 1]) * f : v[i], x = i === m && i ? i - 1 + f : i; q += `${i ? "L" : "M"}${V0.X(x * sx).toFixed(1)} ${V0.Y(y).toFixed(1)}`; } return q; };
lesson((t) => {
  set(Z, { o: show(0.1, "many-0.3") }); const n0 = 16 * line("walk:heads", at("walk.end") - at("walk:heads") + 0.4), cum = [0]; first.forEach((s) => cum.push(cum[cum.length - 1] + s)); set(zw, { d: n0 > 0 ? trace(Q, cum, n0) : "" }); set(coinT, { text: n0 > 0 ? (first[Math.min(15, Math.floor(n0))] > 0 ? "heads" : "tails") : "" });
  set(A, { o: show("many", "brown-0.3") }); const na = 420 * go("many:times-0.3", 3); walks.forEach((q) => set(q.e, { d: na > 0 ? trace(P, q.v, na) : "" })); let ed = `M${P.X(0)} ${P.Y(0)}`; for (let i = 0; i <= 84; i++) ed += `L${P.X(i * 5)} ${P.Y(Math.sqrt(i * 5))}`; for (let i = 84; i >= 0; i--) ed += `L${P.X(i * 5)} ${P.Y(-Math.sqrt(i * 5))}`; set(env, { d: ed + "Z", o: go("many:spread") }); bars2.forEach((e, i) => set(e, { o: go(i ? "root:twenty" : "root:ten") }));
  set(B, { o: show("brown", "ml-0.3") }); const lev = Math.min(7, Math.floor(8 * line("brown:make", at("brown:becomes") - at("brown:make")))), hop = 2 ** (7 - lev); let bd = ""; for (let i = 0; i <= 1024; i += hop) bd += `${i ? "L" : "M"}${V.X(i / 1024).toFixed(1)} ${V.Y(fine[i]).toFixed(1)}`; set(bw, { d: bd });
  set(I, { o: show("ml", "poi-0.3") }); const nz = Math.round(12 * track(0, ["ml:add", 2, 1], ["ml:walk", 1.8, 0])) / 12; pic.forEach((q) => { const v = q.on * Math.sqrt(1 - nz * nz * 0.98) + nz * q.n * 0.9, c = Math.max(0, Math.min(1, 0.5 + 0.5 * v)); set(q.e, { fill: `rgb(${Math.round(mix(244, 34, c))} ${Math.round(mix(239, 37, c))} ${Math.round(mix(228, 43, c))})` }); });
  set(C2, { o: show("poi", "gp-0.3") }); const x9 = 10 * line("poi:calls", 4.2); let sd = `M${W.X(0)} ${W.Y(0)}`; times.forEach((x, i) => { if (x <= x9) sd += `H${W.X(x)}V${W.Y(i + 1)}`; set(ring[i], { r: x <= x9 ? 20 : 0 }); }); set(st, { d: sd + `H${W.X(x9)}` });
  set(F, { o: show("gp", "mart-0.3") }); const k3 = go("data:only", 1.4); draws.forEach((q, i) => { const n = Math.round(60 * go(`gp:every+${i * 0.25}`, 1.2)); let s = ""; for (let j = 0; j <= n; j++) s += `${j ? "L" : "M"}${U.X(xs[j]).toFixed(1)} ${U.Y(Math.max(-3.2, Math.min(3.2, mix(q.pr[j], q.po[j], k3)))).toFixed(1)}`; set(gl[i], { d: n ? s : "" }); }); sp.forEach((e, i) => set(e, { r: 22 * go(`data:points+${i * 0.2}`, 0.4) })); let hd = ""; xs.forEach((x, i) => (hd += `${i ? "L" : "M"}${U.X(x)} ${U.Y(Math.min(3.2, mean[i] + 2 * sdv[i]))}`)); for (let i = 60; i >= 0; i--) hd += `L${U.X(xs[i])} ${U.Y(Math.max(-3.2, mean[i] - 2 * sdv[i]))}`; set(shade, { d: hd + "Z", o: go("data:unsure") });
  set(M, { o: show("mart", "quiz-0.4") }); const nm = 60 * go("mart:game", 2.6); money.forEach((q) => set(q.e, { d: nm > 0 ? trace(R2, q.v, nm) : "" })); set(flat, { o: go("mart:guess") });
  set(H, { o: go("quiz", 0.4) }); w9.forEach((e) => set(e, { "stroke-dashoffset": 1 - go("quiz:walk", 2.5) })); set(b9, { o: go("answer") }); set(t9, { o: go("answer") });
});''')
