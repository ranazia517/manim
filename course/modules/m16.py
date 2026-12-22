"""Module 16, Finding structure without labels: words and pictures of its nine lessons."""
from matrixkit import *

ISL = "James, Witten, Hastie and Tibshirani, An Introduction to Statistical Learning (free): https://www.statlearning.com/"
PRML = "Christopher Bishop, Pattern Recognition and Machine Learning (free PDF): https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/"

script("16.1-principal-component-analysis", title="Principal component analysis", yt="PCA: The Best Shadow of Your Data | ML Math 16.1",
 about="Principal component analysis looks for the line whose shadows spread out the most. The same line also loses the least. This lesson turns a line through a cloud of points until both are visible, then gets it in one step from the covariance matrix.",
 learn=["What a principal component is", "Why most spread and least loss pick the same line", "How the covariance matrix gives the answer", "How to read the share of variance kept"],
 refs=[MML + " (chapter 10)", ISL + " (chapter 12)", "Turk and Pentland, Eigenfaces for Recognition: https://direct.mit.edu/jocn/article/3/1/71/3025/Eigenfaces-for-Recognition"], tags=["pca", "principal component analysis", "dimensionality reduction", "eigenvectors"],
 lines=[
 ("ask","Every dot is a student, with a score in maths and a score in physics. Two numbers each. Can we keep just one?",.9,"Two numbers into one"),
 ("centre","First, move the middle of the cloud to zero.",.9),
 ("line","Now draw a line through it, and drop every dot onto the line. The shadow is the one number we keep.",.9),
 ("spin","Turn the line, and watch the shadows. Here they bunch up, and the students all look the same.",1),
 ("best","And here they spread out the most. This line is the first principal component.",1.1,"The first component"),
 ("loss","Now look at the dashed lines. That is what we throw away. On the same line, they are the shortest.",1.1,"Two views, one line"),
 ("pyth","It has to be so. By Pythagoras, what we keep squared, plus what we lose squared, is always the same total.",1.1),
 ("cov","To find the line, you do not need to turn anything. Take the covariance matrix. Its top eigenvector is the line.",1,"The covariance matrix"),
 ("lam","The eigenvalue is the spread along it. Here, nine one way, and one the other way. So one number keeps ninety percent.",1.1),
 ("ml","With more columns, keep the first few components. A photo of a face has thousands of pixels, but a hundred numbers can go a long way.",1),
 ("quiz","Your turn. The two eigenvalues are three and one. What share does the first component keep?",4,"Your turn"),
 ("answer","Three out of four. Seventy five percent.",.8),
 ("end","Look for the direction where your data spreads the most, and keep that.",1)])

script("16.2-probabilistic-pca-factor-analysis-ica", title="Probabilistic PCA, factor analysis and ICA", yt="Hidden Causes: Probabilistic PCA, Factor Analysis, ICA | ML Math 16.2",
 about="Three models tell the same story: a few hidden numbers made the data you see. They differ in the noise, and in the shape of what is hidden. This lesson builds a cloud from one hidden number, gives each sensor its own noise, and then pulls two voices apart.",
 learn=["How a hidden number can generate data", "What probabilistic PCA adds to PCA", "What factor analysis changes about the noise", "How ICA separates mixed signals, and when it cannot"],
 refs=[PRML + " (chapter 12)", "Tipping and Bishop, Probabilistic Principal Component Analysis: https://www.microsoft.com/en-us/research/publication/probabilistic-principal-component-analysis/", "Hyvärinen and Oja, Independent Component Analysis: Algorithms and Applications: https://www.cs.helsinki.fi/u/ahyvarin/papers/NN00new.pdf"], tags=["probabilistic pca", "factor analysis", "ica", "latent variables"],
 lines=[
 ("ask","PCA finds a line in your data. But why is there a line at all? Let us tell a story of how the data was made.",.9,"A story of hidden causes"),
 ("hide","Pick one hidden number at random. Nobody ever sees it.",.8),
 ("place","It says how far to go along a line.",.8),
 ("noise","Then add a little noise, the same in every direction. That is one data point.",.8),
 ("many","Do it again and again, and you get a cloud with a long side. This story is probabilistic PCA.",1,"Probabilistic PCA"),
 ("why","A story has uses. It gives every point a probability, and it can fill in a value that is missing.",1),
 ("fa","Now say one sensor is good, and the other is bad. The noise is small this way, and big that way. That is factor analysis.",1.1,"Factor analysis"),
 ("ica","Next, a party. Two people talk, and two microphones each hear a mix of both.",1,"Two voices, two microphones"),
 ("plot","Plot one microphone against the other. The dots fill a slanted box.",1),
 ("fail","PCA gives two lines at right angles. They miss the sides of the box.",1),
 ("find","ICA looks for directions where the signals are independent. It finds the two sides. Each side is one voice.",1.1,"Independent components"),
 ("gauss","But if both voices were bell shaped, the box would be a smooth oval. No sides, so nothing to find.",1.1),
 ("quiz","Your turn. Ten sensors, one hidden cause, and every sensor has its own noise level. Which model fits?",4,"Your turn"),
 ("answer","Factor analysis. It learns the noise of each sensor.",.8),
 ("end","Ask what hidden numbers could have made your data. Then work backwards.",1)])

script("16.3-k-means-and-hierarchical-clustering", title="k-means and hierarchical clustering", yt="k-means and Hierarchical Clustering, Step by Step | ML Math 16.3",
 about="Two ways to find groups when nobody has labelled anything. k-means moves a few centres until nothing changes. Hierarchical clustering joins the closest pair, again and again, and draws the family tree.",
 learn=["The two steps of k-means", "Why k-means always stops, and why it can stop in a bad place", "How to choose the number of groups", "How to read a dendrogram"],
 refs=[ISL + " (chapter 12)", "Arthur and Vassilvitskii, k-means++: The Advantages of Careful Seeding: https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf", "Stanford CS229, k-means notes: https://cs229.stanford.edu/notes2020spring/cs229-notes7a.pdf"], tags=["k-means", "clustering", "hierarchical clustering", "dendrogram"],
 lines=[
 ("ask","Your eye sees three groups here. How would a computer find them, if nobody told it the answer?",.9,"Groups without labels"),
 ("drop","Drop three centres, anywhere.",.8,"k-means"),
 ("near","Step one. Every dot joins its nearest centre.",.9),
 ("move","Step two. Every centre moves to the middle of its dots.",1),
 ("again","Now repeat. Join the nearest, move to the middle, until nothing changes. That is k-means.",1.4),
 ("down","It always stops, because both steps can only make the total squared distance smaller.",1),
 ("bad","But it can stop in a bad place. Start here, and one centre sits between two groups for ever. So try several starts, and keep the best.",1.1,"A bad start"),
 ("many","How many centres? Try one, two, three, and four, and plot the total distance. Look for the bend.",1.1,"How many groups?"),
 ("tree","There is another way, with no centres at all. Join the two closest dots. Then the next two closest. And go on until all are one.",1.2,"Hierarchical clustering"),
 ("cut","The joins make a tree. Cut it low for many small groups, or high for a few big ones.",1.2),
 ("quiz","Your turn. One group holds the numbers one, two, and six. Where does its centre move?",4,"Your turn"),
 ("answer","To three. That is the mean of the group.",.8),
 ("end","Join the nearest, move to the middle, and repeat.",1)])

script("16.4-gaussian-mixtures", title="Gaussian mixtures", yt="Gaussian Mixtures: Clusters With Doubt | ML Math 16.4",
 about="k-means puts every point in exactly one group, even the ones in the middle. A Gaussian mixture lets a point belong a little to each. This lesson adds two bells into one curve, reads the shares off the picture, and moves to ovals in two dimensions.",
 learn=["How a mixture of bell curves makes one density", "What the weights mean", "How to compute the share of each group for a point", "Why mixtures can fit long and tilted clusters"],
 refs=[MML + " (chapter 11)", PRML + " (chapter 9)", "Stanford CS229, Mixtures of Gaussians and the EM algorithm: https://cs229.stanford.edu/notes2020spring/cs229-notes7b.pdf"], tags=["gaussian mixture", "gmm", "soft clustering", "responsibilities"],
 lines=[
 ("ask","Here are the weights of two hundred penguins. Two humps. Perhaps there are two species, but nobody wrote down which is which.",.9,"Two humps"),
 ("bells","So say there are two bells, one for each species.",.9),
 ("mix","Make each bell as big as its share. Here, sixty percent and forty percent. Then add them up. That is a Gaussian mixture.",1.1,"The mixture"),
 ("make","To make a new penguin, first choose a bell, by the shares. Then draw a weight from it.",1),
 ("point","Now take one penguin, right here. Which species is it?",.8,"Whose point is it?"),
 ("share","Look at the height of each bell at this point. The blue one is three times as high as the red.",1),
 ("resp","So it is blue with a chance of three quarters, and red with one quarter. This is its responsibility.",1.1),
 ("slide","Slide to the left, and it is surely blue. Slide to the right, and it is surely red. In the middle, the mixture says it does not know.",1.2),
 ("two","In two dimensions, each bell is an oval. It can be long, and it can tilt.",1,"Ovals in two dimensions"),
 ("kmeans","k-means draws a straight wall in the middle, so it cuts the long group. The mixture follows its shape.",1.1),
 ("fit","But how do you find the bells, when nobody tells you which point came from which? That is the next lesson.",1),
 ("quiz","Your turn. At one point, the blue bell has height nine, and the red bell has height one. What is the chance of blue?",4,"Your turn"),
 ("answer","Nine out of ten.",.8),
 ("end","A mixture does not only say which group. It says how sure it is.",1)])

script("16.5-em-algorithm", title="The EM algorithm and why it works", yt="The EM Algorithm and Why It Works | ML Math 16.5",
 about="To fit the bells you need to know which point came from which. To know that, you need the bells. EM breaks the circle by guessing one, fixing the other, and going round. This lesson runs it on real dots, then shows why every step climbs.",
 learn=["Why fitting a mixture is a chicken and egg problem", "What the E step and the M step do", "How a lower bound touches the likelihood", "Why EM never goes down, and where it can get stuck"],
 refs=[PRML + " (chapter 9)", MML + " (chapter 11)", "Dempster, Laird and Rubin, Maximum Likelihood from Incomplete Data via the EM Algorithm: https://www.jstor.org/stable/2984875", "Neal and Hinton, A View of the EM Algorithm: https://www.cs.toronto.edu/~radford/ftp/emk.pdf"], tags=["em algorithm", "expectation maximization", "elbo", "maximum likelihood"],
 lines=[
 ("ask","If you knew the colour of every dot, you could fit the two bells. If you knew the bells, you could colour the dots. You know neither.",1,"Chicken and egg"),
 ("guess","So start with a guess. Two bells, in the wrong place.",.9),
 ("e","Now colour each dot by how much each bell claims it. This is the E step.",1,"The two steps"),
 ("m","Then refit each bell to its dots, where a dot counts by its share. This is the M step.",1.2),
 ("loop","Colour. Refit. Colour. Refit. The bells walk to the two groups.",2.2),
 ("why","But why does it work? This curve is the likelihood, for every place the red bell could be. We want the top.",1,"Why it works"),
 ("hard","It is hard to climb directly, because each dot is a sum over two bells inside a log.",1),
 ("touch","The E step builds an easier curve. It lies under the real one, and touches it exactly where we stand.",1.1,"The lower bound"),
 ("top","The M step jumps to the top of the easy curve. The real curve is above it, so we must have gone up.",1.2),
 ("rep","Build a new one, and jump again. Every step goes up, or stays.",1.6),
 ("stuck","But it only finds a top near the start. Another start can end on another hill. So try a few.",1.1),
 ("quiz","Your turn. You run EM, and the likelihood goes down at step five. What does this tell you?",4,"Your turn"),
 ("answer","There is a bug in your code. EM can never go down.",.8),
 ("end","Guess what is hidden, fit, and guess again. Each round is at least as good.",1)])

script("16.6-spectral-clustering-graph-laplacian", title="Spectral clustering and the graph Laplacian", yt="Spectral Clustering and the Graph Laplacian | ML Math 16.6",
 about="Two rings, one inside the other. k-means cannot split them, but a graph can. This lesson joins each dot to its neighbours, builds the Laplacian matrix, and reads the groups from its smallest eigenvectors.",
 learn=["Why k-means fails on rings", "How to turn points into a graph", "What the Laplacian measures", "Why its smallest eigenvectors show the groups"],
 refs=["Ulrike von Luxburg, A Tutorial on Spectral Clustering: https://arxiv.org/abs/0711.0189", "Ng, Jordan and Weiss, On Spectral Clustering: https://papers.nips.cc/paper/2092-on-spectral-clustering-analysis-and-an-algorithm", "Daniel Spielman, Spectral and Algebraic Graph Theory (free draft): http://cs-www.cs.yale.edu/homes/spielman/sagt/"], tags=["spectral clustering", "graph laplacian", "fiedler vector", "eigenvectors"],
 lines=[
 ("ask","Two rings. Easy for you. But k-means cuts straight through both of them, because it only knows distance to a centre.",1,"Where k-means fails"),
 ("graph","So forget centres. Join every dot to its nearest neighbours. Now the rings are two separate webs.",1.1,"From dots to a graph"),
 ("small","Take a smaller graph. Two triangles, and one bridge between them. Where would you cut?",1),
 ("lap","Write it as a matrix. On the diagonal, how many friends each node has. Then minus one for every link. This is the Laplacian.",1.2,"The Laplacian"),
 ("height","Now give every node a height. The Laplacian adds up one thing: the squared step along every link.",1.1),
 ("flat","If all heights are equal, the sum is zero. That is the first eigenvector, and it tells us nothing.",1.1),
 ("fied","The second eigenvector is the smoothest one that is not flat. One triangle goes up, and the other goes down. The only big step is on the bridge.",1.2,"The second eigenvector"),
 ("sign","So cut where the sign changes. The groups come out by themselves.",1.1),
 ("rings","Back to the rings. Two separate webs, so there are two ways to be flat on every link. Zero comes twice, and it marks the two rings.",1.2,"Back to the rings"),
 ("algo","In practice, take the first few eigenvectors as new coordinates, and run k-means there. This is spectral clustering.",1),
 ("quiz","Your turn. A graph falls into three separate pieces. How many eigenvalues of its Laplacian are zero?",4,"Your turn"),
 ("answer","Three. One for each piece.",.8),
 ("end","Do not ask what is close to a centre. Ask what is connected.",1)])

script("16.7-manifold-learning", title="Manifold learning", yt="Manifold Learning: Isomap, t-SNE and UMAP Explained | ML Math 16.7",
 about="Data with many columns often lies on a thin, curved sheet. This lesson unrolls a spiral with MDS and Isomap, then maps five hundred real handwritten digits with PCA and with t-SNE, and says what you should not read into such a picture.",
 learn=["How MDS turns distances back into a map", "Why Isomap walks along the data", "What t-SNE and UMAP try to keep", "What the gaps in a t-SNE picture do not mean"],
 refs=["Tenenbaum, de Silva and Langford, A Global Geometric Framework for Nonlinear Dimensionality Reduction: https://www.science.org/doi/10.1126/science.290.5500.2319", "van der Maaten and Hinton, Visualizing Data using t-SNE: https://www.jmlr.org/papers/v9/vandermaaten08a.html", "McInnes, Healy and Melville, UMAP: https://arxiv.org/abs/1802.03426", "Wattenberg, Viégas and Johnson, How to Use t-SNE Effectively: https://distill.pub/2016/misread-tsne/"], tags=["manifold learning", "t-sne", "umap", "isomap", "mds"],
 lines=[
 ("ask","These dots live on a flat page. But really, they lie on one curved line. One number is enough to say where each dot is.",1,"Data on a curved sheet"),
 ("mds","Start with a simpler puzzle. You only know the distances between four towns. Can you draw the map?",1,"MDS: a map from distances"),
 ("place","Yes. Move the towns until every distance fits. This is multidimensional scaling, or MDS.",1.2),
 ("wrong","But on the spiral, distance can lie. These two dots look close. Along the line, they are far apart.",1.1,"Isomap: walk, do not fly"),
 ("walk","So walk from neighbour to neighbour, and add up the steps. Feed these distances to MDS, and the spiral unrolls. That is Isomap.",1.6),
 ("digit","Now real data. Five hundred handwritten digits, with sixty four pixels each. PCA gives this map. It is a mess in the middle.",1.1,"t-SNE and UMAP"),
 ("tsne","t-SNE wants only one thing. Dots that are neighbours in the data should be neighbours in the picture.",1),
 ("pull","So neighbours pull each other, and all the others push away. Now each digit has its own island. And nobody told it the labels.",1.3),
 ("umap","UMAP has the same idea. It builds a graph of neighbours first, and it is usually faster on big data.",1),
 ("warn","But be careful. The size of an island, and the gap between two islands, can mean nothing. Only the neighbours count.",1.2,"What not to believe"),
 ("quiz","Your turn. In a t-SNE picture, two islands are far apart. Are they very different in the data?",4,"Your turn"),
 ("answer","You cannot tell. Only who is close to whom was kept.",.8),
 ("end","Trust the neighbours, not the empty space.",1)])

script("16.8-matrix-completion-recommender-systems", title="Matrix completion and recommender systems", yt="How Recommenders Guess What You Like: Matrix Completion | ML Math 16.8",
 about="A table of people and films is almost empty, and the job is to fill it in. If taste comes down to a few hidden numbers, the table has low rank and the holes can be computed. This lesson does it with four people, four films and two numbers each.",
 learn=["Why a table of ratings has low rank", "How a dot product predicts a rating", "How the hidden numbers are learned from known cells only", "Where the method fails: new people and new films"],
 refs=["Koren, Bell and Volinsky, Matrix Factorization Techniques for Recommender Systems: https://datajobs.com/data-science-repo/Recommender-Systems-%5BNetflix%5D.pdf", "Candès and Recht, Exact Matrix Completion via Convex Optimization: https://arxiv.org/abs/0805.4471", "Google, Recommendation Systems course: https://developers.google.com/machine-learning/recommendation"], tags=["matrix completion", "recommender system", "matrix factorization", "collaborative filtering"],
 lines=[
 ("ask","Four people rate four films. But nobody has seen them all, so the table has holes. What goes in the holes?",1,"A table with holes"),
 ("taste","Suppose taste is only two numbers. How much you like action, and how much you like romance.",1,"Two hidden numbers"),
 ("film","And each film has two numbers too. How much action is in it, and how much romance.",1),
 ("dot","The rating is the dot product. Ana likes action, two, and romance, one. The film has one and one. Two plus one is three.",1.2),
 ("rank","So the whole table is one tall matrix, times one wide matrix. It has rank two. For a big table, that is far fewer numbers than cells.",1.2,"Low rank"),
 ("learn","But nobody tells us these numbers. Start with random ones. Then change them until the known cells fit.",1,"Learning the numbers"),
 ("only","The holes do not count in the error. Only the ratings we have.",1),
 ("fill","When the known cells fit, multiply. The holes fill up. Ben will not like this one. But he will love that one.",1.3,"Filling the holes"),
 ("big","The Netflix Prize had a hundred million ratings. That sounds like a lot. But ninety nine percent of the table was empty.",1.1),
 ("reg","With so few cells, keep the numbers small, or they fit the noise. That is regularisation.",1),
 ("cold","And a new film has no ratings at all. Then there is nothing to learn from. This is the cold start problem.",1.1,"Cold start"),
 ("quiz","Your turn. You like action two, and romance one. A film has action one, and romance two. What will you rate it?",4,"Your turn"),
 ("answer","Four. Two times one, plus one times two.",.8),
 ("end","A few hidden numbers for you, a few for the film, and one dot product.",1)])

script("16.9-topic-models-anomaly-detection", title="Topic models and anomaly detection", yt="Topic Models and Anomaly Detection | ML Math 16.9",
 about="Two uses of the same idea: build a model of how the data came about. A topic model says that a text is a mix of topics, and finds them from word counts alone. An anomaly detector asks which points the model finds very unlikely.",
 learn=["How a document can be a mix of topics", "What a topic model learns, and from what", "How to spot a point that does not belong", "Why checking one column at a time is not enough"],
 refs=["Blei, Ng and Jordan, Latent Dirichlet Allocation: https://www.jmlr.org/papers/v3/blei03a.html", "David Blei, Probabilistic Topic Models: https://dl.acm.org/doi/10.1145/2133806.2133826", "Chandola, Banerjee and Kumar, Anomaly Detection: A Survey: https://dl.acm.org/doi/10.1145/1541880.1541882"], tags=["topic model", "lda", "anomaly detection", "mahalanobis distance"],
 lines=[
 ("ask","A thousand news stories, and nobody has sorted them. What are they about?",.9,"What is it about?"),
 ("topic","Say a topic is a bag of words. In the sport bag, goal and team come up often. In the money bag, it is bank and price.",1,"A topic is a bag of words"),
 ("doc","A story is a mix. This one is seventy percent sport, and thirty percent money.",1),
 ("write","To write a word, first pick a bag by the mix. Then pull a word out of it. And so on, for every word.",1.3),
 ("back","We only see the words. A topic model works backwards. It finds the bags, and the mix of every story, that best explain the counts.",1.1,"Working backwards"),
 ("mat","As a picture, the big table of word counts is close to bags times mixes. Low rank, once more.",1.1),
 ("name","The best known one is called LDA. It gives you lists of words. You give them their names.",1),
 ("odd","Now turn the question around. You have a model of normal data. What does not fit?",1,"What does not fit?"),
 ("server","Every dot is a computer. How busy it is, and how warm. Busy ones are warm.",1),
 ("point","Look at this one. Its load is normal. Its heat is normal too. But the two together are not. It is hot, and doing nothing.",1.2),
 ("ring","So fit a bell to the cloud, and draw rings of equal chance. Our dot is far outside. That is an anomaly.",1.2,"Rings of equal chance"),
 ("quiz","Your turn. A story is half sport, and half money. The word goal is four percent of the sport bag, and never in the money bag. How often will it come up?",4,"Your turn"),
 ("answer","Two percent. Half of four, plus half of zero.",.8),
 ("end","Model how normal data is made. Then you can explain it, and see what does not belong.",1)])

# ---------------------------------------------------------------- pictures
# Points around a centre, a blend of two colours, a bell and an oval.
DOTS = r'''
const cloud = (n, seed, [mx, my], sx, sy = sx, deg = 0) => dice(n, seed).map(([a, b]) => { const p = ap(rot(deg), [a * sx, b * sy]); return [mx + p[0], my + p[1]]; });
const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const blend = (a, b, s) => { const p = rgb(a), q = rgb(b); return `rgb(${p.map((v, i) => Math.round(v + (q[i] - v) * clamp(s))).join(",")})`; };
const bell = (x, m, s) => Math.exp(-((x - m) ** 2) / (2 * s * s)) / (s * Math.sqrt(2 * Math.PI));
const oval = ([mx, my], M, r) => (v) => { const p = ap(M, [r * v[0], r * v[1]]); return [mx + p[0], my + p[1]]; };
const ringPts = range(73).map((i) => [Math.cos(i * 5 * R), Math.sin(i * 5 * R)]);
const d2 = (p, q) => (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2;
const avg = (ps) => ps.reduce((s, p) => [s[0] + p[0] / ps.length, s[1] + p[1] / ps.length], [0, 0]);
// k-means: every round of labels and centres, from a start.
const rounds = (pts, cs) => { const out = []; for (let it = 0; it < 30; it++) { const l = pts.map((p) => cs.map((c, i) => [d2(p, c), i]).sort((a, b) => a[0] - b[0])[0][1]), nx = cs.map((c, i) => { const g = pts.filter((_, j) => l[j] === i); return g.length ? avg(g) : c; }); out.push({ l, from: cs, to: nx, cost: pts.reduce((s, p, j) => s + d2(p, nx[l[j]]), 0) }); if (nx.every((c, i) => d2(c, cs[i]) < 1e-9)) break; cs = nx; } return out; };
const star = (g, col, r = 30) => { const e = add("path", { fill: col, stroke: INK, "stroke-width": 7 }, g); return (x, y, o = 1) => set(e, { d: `M${x} ${y - r}L${x + r} ${y}L${x} ${y + r}L${x - r} ${y}Z`, o }); };
'''


def p16(slug, title, first, side, quiz, answer, end, nxt, js):
    pic(slug, title, first, side, quiz, answer, end, nxt, DOTS + js)


small = lambda s, px: f"<span style='font-size:{px}px'>{s}</span>"

# ---------------------------------------------------------------- 16.1
p16("16.1-principal-component-analysis", small("Principal component analysis", 112), "ask:two-0.4",
 d(330,"say","two numbers a student","ask:two","centre-0.3") + d(330,"say","centre the data","centre","line-0.3")
 + d(330,"say",RED("shadow") + " = the number we keep","line","best-0.3") + d(330,"say",RED("first principal component"),"best","loss-0.3")
 + d(330,"say",RED("most kept")+"<br>= "+BLUE("least lost"),"loss","cov-0.3") + d(540,"mid","kept² + lost² = total","pyth:keep","cov-0.3")
 + d(330,"mid q","covariance matrix","cov","ml-0.3") + d(400,"eq",mx([["5","4"],["4","5"]]),"cov:covariance","ml-0.3") + d(640,"say","top eigenvector = the line","cov:eigenvector","lam-0.3")
 + d(640,"eq",f"{RED('9')} and {BLUE('1')}","lam:nine","ml-0.3") + d(780,"eq",f"{RED('9')} / 10 = 90%","lam:ninety","ml-0.3")
 + d(330,"say","many columns, a few components","ml","quiz-0.4"),
 [(380,"eq",f"{RED('3')} and {BLUE('1')}")], [(660,"big","75%","answer")],
 "Keep the direction where the data spreads the most", "16.2 Probabilistic PCA, factor analysis and ICA", r'''
const W = world(8.6), raw = dice(44, 5), m0 = avg(raw), c0 = raw.map((p) => [p[0] - m0[0], p[1] - m0[1]]);
// Give the cloud exactly the spread 9 along 45 degrees and 1 across.
const s11 = c0.reduce((s, p) => s + p[0] * p[0], 0) / 44, s12 = c0.reduce((s, p) => s + p[0] * p[1], 0) / 44, s22 = c0.reduce((s, p) => s + p[1] * p[1], 0) / 44, l11 = Math.sqrt(s11), l21 = s12 / l11, l22 = Math.sqrt(s22 - l21 * l21);
const pts = c0.map(([x, y]) => { const a = x / l11, b = (y - l21 * a) / l22; return ap(rot(45), [3 * a, b]); });
const ln = ray(W, INK, 5), drops = pts.map(() => add("line", { stroke: BLUE, "stroke-width": 5, "stroke-dasharray": "7 7" }, W.c)), ds = pts.map(() => dot(W.c, 0, 0, 11, INK)), sh = pts.map(() => dot(W.c, 0, 0, 11, RED, { "fill-opacity": 0.75 }));
const lx = tx(W.g, 1015, 0, "maths", "q", 0.2, "line-0.3", "end"), ly = tx(W.g, 0, 120, "physics", "q", 0.2, "line-0.3", "start"), ar = vec(W, RED, 16), ab = vec(W, BLUE, 16), tri = stroke(W.c, INK, 7), who = pts.map((p, i) => [Math.abs((p[0] ** 2 - p[1] ** 2)), i]).sort((a, b) => b[0] - a[0])[0][1];
// Kept and lost, as one bar.
const G = grp("line:shadow", "cov-0.3"), k1 = add("rect", { x: 1150, y: 700, height: 70, fill: RED }, G), k2 = add("rect", { y: 700, height: 70, fill: BLUE }, G), t1 = tx(G, 1150, 840, "kept", "red", null, null, "start"), t2 = tx(G, 1830, 840, "lost", "blue", null, null, "end");
// A face made of pixels, and a short column of numbers.
const F = grp("ml-0.1", "quiz-0.4"), N = 26; range(N * N).forEach((q) => { const i = q % N, j = Math.floor(q / N), x = (i - 12.5) / 12.5, y = (j - 12.5) / 12.5, r = Math.hypot(x / 0.72, y / 0.92), eye = Math.hypot(Math.abs(x) - 0.28, y + 0.18) < 0.1, mo = Math.abs(Math.hypot(x, y - 0.12) - 0.38) < 0.055 && y > 0.3, hair = r < 1 && y < -0.42 - 0.3 * x; const v = r > 1 ? 0.12 : eye || mo ? 0.9 : hair ? 0.8 : 0.22 + 0.25 * (x + 0.72); add("rect", { x: 95 + i * 23, y: 230 + j * 23, width: 22, height: 22, fill: INK, "fill-opacity": v.toFixed(2) }, F); }); tx(F, 394, 900, "thousands of pixels", "q");
add("path", { d: arrow(720, 530, 840, 530, 16), fill: INK, "data-in": "ml:hundred" }, F); const nums = grp("ml:hundred", null, F); ["2.7", "−1.4", "0.8", "0.3", "−0.2", "⋮"].forEach((s, i) => tx(nums, 940, 290 + i * 100, s, i ? "" : "red")); tx(nums, 940, 900, "100 numbers", "q");
const Q = world(3), qo = loop(Q, INK, 6), qr = vec(Q, RED, 18), qb = vec(Q, BLUE, 18);
lesson((t) => {
  W.g.style.opacity = show(0.1, "ml-0.3"); const o = 1 - go("centre:move", 1.2), off = [2.6 * o, 2 * o]; set(lx, { y: W.Y(0) - 25 }); set(ly, { x: W.X(0) + 25 });
  const th = track(80, ["spin", 2.2, 135], ["best", 2, 45], ["loss:same", 0.01, 45]), u = [Math.cos(th * R), Math.sin(th * R)], on = go("line:drop", 0.7), li = go("line:line"), gone = 1 - go("cov", 0.6) * 0.75; ln(u, li);
  pts.forEach((p, i) => { const q = [p[0] + off[0], p[1] + off[1]], k = p[0] * u[0] + p[1] * u[1], a = W.to(q), b = W.to([k * u[0], k * u[1]]), e = [a[0] + (b[0] - a[0]) * on, a[1] + (b[1] - a[1]) * on]; const f = 1 - 0.85 * show("pyth", "cov-0.3"); const me = i === who ? 1 : f; set(ds[i], { cx: a[0], cy: a[1], o: me * (1 - 0.45 * go("best") * (1 - go("cov"))) }); set(sh[i], { cx: e[0], cy: e[1], o: on > 0 ? me * gone * (t > at("cov") ? 1 - go("cov") : 1) : 0 }); set(drops[i], { x1: a[0], y1: a[1], x2: e[0], y2: e[1], o: on * me * (1 - go("cov")) * (0.35 + 0.65 * go("loss:dashed")) }); });
  const p = pts[who], k = p[0] * u[0] + p[1] * u[1]; set(tri, { d: poly([W.to([0, 0]), W.to(p), W.to([k * u[0], k * u[1]])], "Z"), o: show("pyth:pythagoras", "cov-0.3") });
  const kept = 9 * Math.cos((th - 45) * R) ** 2 + Math.sin((th - 45) * R) ** 2; set(k1, { width: 68 * kept }); set(k2, { x: 1150 + 68 * kept, width: 68 * (10 - kept) }); t1.textContent = `kept ${fix(kept, 1)}`; t2.textContent = `lost ${fix(10 - kept, 1)}`;
  const c = Math.SQRT1_2; ar([3 * c, 3 * c], go("cov:eigenvector")); ab([-c, c], go("lam:one"));
  Q.g.style.opacity = go("quiz-0.2"); qo(diag(Math.sqrt(3), 1)); qr([Math.sqrt(3), 0]); qb([0, 1]);
});
''')

# ---------------------------------------------------------------- 16.2
p16("16.2-probabilistic-pca-factor-analysis-ica", small("Probabilistic PCA, factor analysis and ICA", 104), "hide-0.3",
 d(330,"say","a hidden number " + OCHRE("<i>z</i>"),"hide:hidden","many-0.3") + d(450,"mid","moves you along a line","place","many-0.3") + d(530,"mid","plus noise","noise:noise","many-0.3")
 + d(330,"say","probabilistic PCA","many","fa-0.3") + d(500,"mid","data = " + OCHRE("<i>z</i>") + " × direction + noise","many:cloud","fa-0.3") + d(590,"mid q","same noise in every direction","many:cloud","fa-0.3") + d(720,"say",RED("fill in the missing value"),"why:missing","fa-0.3")
 + d(330,"say","factor analysis","fa","ica-0.3") + d(450,"mid q","each sensor has its own noise","fa:sensor","ica-0.3")
 + d(330,"say","each microphone hears a mix","ica:two","plot-0.3") + d(330,"say","one dot for each moment","plot","fail-0.3")
 + d(330,"say",OCHRE("PCA: always at right angles"),"fail","find-0.3") + d(330,"say","ICA: " + BLUE("voice 1") + " and " + RED("voice 2"),"find","gauss-0.3") + d(540,"mid q","independent component analysis","find","gauss-0.3")
 + d(330,"say","bell shaped: no sides to find","gauss","quiz-0.4"),
 [(380,"say","10 sensors, each with its own noise")], [(650,"say",RED("factor analysis"),"answer")],
 "Ask what hidden numbers could have made your data", "16.3 k-means and hierarchical clustering", r'''
// A cloud with a long side opens the lesson.
const O = grp(0.1, "hide-0.3"), OP = plane({ x: [-4.4, 4.4], y: [-4.4, 4.4], parent: O }), w = [1.6, 1.0]; const cut = (v) => Math.max(-2.1, Math.min(2.1, v)), zs = dice(90, 21).map((p) => p.map(cut)), ns = dice(90, 77).map((p) => p.map(cut));
zs.forEach((z, i) => dot(O, OP.X(w[0] * z[0] + 0.35 * ns[i][0]), OP.Y(w[1] * z[0] + 0.35 * ns[i][1]), 10, INK)); add("path", { d: OP.path((x) => x * 0.625, -4.4, 4.4), stroke: RED, "stroke-width": 7, fill: "none" }, O);
// The hidden number on top, the data below.
const H = grp("hide-0.1", "ica-0.3"), HX = (z) => 560 + z * 160; add("line", { x1: 95, x2: 1025, y1: 230, y2: 230, stroke: INK, "stroke-width": 4 }, H); add("path", { d: poly(range(121).map((i) => { const z = -2.9 + i * 5.8 / 120; return [HX(z), 230 - 260 * bell(z, 0, 1)]; })), fill: "none", stroke: GOLD, "stroke-width": 7 }, H); tx(H, 1010, 200, "z", "shade").setAttribute("font-style", "italic");
const P = plane({ x: [-4.4, 4.4], y: [-3.2, 3.2], box: [95, 300, 930, 676], parent: H }), axisL = stroke(H, "#9a968c", 6), zd = dot(H, 0, 0, 17, GOLD), dn = add("line", { stroke: GOLD, "stroke-width": 5, "stroke-dasharray": "6 10" }, H), me = dot(H, 0, 0, 17, GOLD), ha = add("circle", { fill: "none", stroke: BLUE, "stroke-width": 5, "stroke-dasharray": "8 8" }, H), na = add("path", { fill: BLUE }, H);
const ds = zs.map(() => dot(H, 0, 0, 9, INK)), z0 = 1.1, base = [w[0] * z0, w[1] * z0], off = [-0.28, 0.42], el = [-1.4, 0, 1.4].map(() => add("ellipse", { fill: "none", stroke: BLUE, "stroke-width": 6 }, H));
const miss = add("line", { stroke: RED, "stroke-width": 6, "stroke-dasharray": "10 10", x1: P.X(2), x2: P.X(2), y1: 300, y2: 976, "data-in": "why:fill", "data-out": "fa-0.3" }, H), md = dot(H, P.X(2), P.Y((1.6 * 2) / (2.56 + 0.1225)), 20, RED, { "data-in": "why:missing", "data-out": "fa-0.3" }); tx(H, 1015, 960, "sensor 1", "sm q", "fa", null, "end"); tx(H, 115, 350, "sensor 2", "sm q", "fa", null, "start");
// Two voices and the two mixes of them.
const saw = (x) => 2 * (x - Math.floor(x)) - 1, tri = (x) => 2 * Math.abs(saw(x)) - 1, A = [[1, 0.45], [0.35, 0.9]], v1 = (s) => tri(4 * s), v2 = (s) => saw(6.7 * s + 0.2);
const S = grp("ica-0.1", "plot-0.3"), wav = (f, y, k, a) => poly(range(Math.max(2, Math.floor(900 * k))).map((i) => [95 + i * 930 / 899, y - a * f(i / 899)]));
const sv = [stroke(S, BLUE, 8), stroke(S, RED, 8), stroke(S, INK, 8), stroke(S, INK, 8)]; [["voice 1", 105, "blue"], ["voice 2", 335, "red"]].forEach(([s, y, c]) => tx(S, 95, y, s, "sm " + c, "ica", null, "start")); [["microphone 1", 575], ["microphone 2", 805]].forEach(([s, y]) => tx(S, 95, y, s, "sm", "ica:microphones", null, "start"));
// One microphone against the other.
const M = world(2), u = rnd(9), uu = range(260).map(() => [2 * u() - 1, 2 * u() - 1]), gg = dice(260, 31), md2 = uu.map(() => dot(M.c, 0, 0, 8, INK, { "fill-opacity": 0.7 })), pc = [0, 1].map(() => ray(M, GOLD, 9)), a1 = vec(M, BLUE, 18), a2 = vec(M, RED, 18); tx(M.g, 1015, 985, "microphone 1", "sm q", "plot", null, "end"); tx(M.g, 575, 125, "microphone 2", "sm q", "plot", null, "start");
const ang = 0.5 * Math.atan2(2 * (A[0][0] * A[1][0] + A[0][1] * A[1][1]), A[0][0] ** 2 + A[0][1] ** 2 - A[1][0] ** 2 - A[1][1] ** 2);
// One cause, ten noisy sensors.
const Q = grp("quiz-0.2"); const q10 = [30, 90, 50, 140, 40, 110, 70, 25, 120, 60]; q10.forEach((h, i) => { const x = 140 + i * 93, y = 740; add("line", { x1: 560, y1: 250, x2: x, y2: y, stroke: RULE, "stroke-width": 5 }, Q); add("path", { d: `M${x} ${y - h}V${y + h}M${x - 18} ${y - h}h36M${x - 18} ${y + h}h36`, stroke: BLUE, "stroke-width": 7 }, Q); dot(Q, x, y, 17, INK); }); dot(Q, 560, 250, 62, GOLD); tx(Q, 560, 268, "z", "bare").setAttribute("font-style", "italic");
lesson((t) => {
  const zz = track(-1.8, ["hide:random", 0.9, z0]); set(zd, { cx: HX(zz), cy: 230, o: go("hide") * (1 - go("many")) }); const pl = go("place", 0.9); set(axisL, { d: P.path((x) => x * 0.625, -4.4, 4.4), o: go("place") * (1 - 0.5 * go("many")) });
  const nz = go("noise:noise", 0.8), px = P.X(base[0]), py = P.Y(base[1]); set(dn, { x1: HX(z0), y1: 250, x2: HX(z0) + (px - HX(z0)) * pl, y2: 250 + (py - 270) * pl, o: show("place", "many-0.3") * (pl > 0 ? 1 : 0) });
  set(me, { cx: px + (P.X(base[0] + off[0]) - px) * nz, cy: py + (P.Y(base[1] + off[1]) - py) * nz, fill: nz > 0.98 ? INK : GOLD, o: show("place:line", "many") }); set(ha, { cx: px, cy: py, r: 75, o: show("noise", "many") }); set(na, { d: nz > 0.05 ? arrow(px, py, px + (P.X(base[0] + off[0]) - px) * nz, py + (P.Y(base[1] + off[1]) - py) * nz, 9) : "", o: show("noise:noise", "many") });
  const f = go("fa:small", 1), g = go("fa:big", 1), sx = 0.35 - 0.23 * f, sy = 0.35 + 0.4 * g; ds.forEach((e, i) => set(e, { visibility: Math.abs(w[1] * zs[i][0] + sy * ns[i][1]) < 3.15 ? "visible" : "hidden", cx: P.X(w[0] * zs[i][0] + sx * ns[i][0]), cy: P.Y(w[1] * zs[i][0] + sy * ns[i][1]), o: go(at("many") + i * 0.035, 0.3) * (1 - 0.6 * go("why:missing") * (1 - go("fa"))) }));
  el.forEach((e, i) => { const z = [-1.3, 0, 1.3][i]; set(e, { cx: P.X(w[0] * z), cy: P.Y(w[1] * z), rx: 1.6 * sx * 105.7, ry: 1.6 * sy * 105.6, o: go("fa:noise") }); });
  const k1 = line("ica:two", 1.6), k2 = line("ica:microphones", 1.6), fs = [v1, v2, (s) => 0.62 * (A[0][0] * v1(s) + A[0][1] * v2(s)), (s) => 0.7 * (A[1][0] * v1(s) + A[1][1] * v2(s))]; sv.forEach((e, i) => { const k = i < 2 ? k1 : k2; set(e, { d: k > 0 ? wav(fs[i], [190, 420, 660, 890][i], k, 62) : "" }); });
  M.g.style.opacity = show("plot-0.1", "quiz-0.4"); const gm = go("gauss:bell", 1.4); md2.forEach((e, i) => { const s = [uu[i][0] + (0.5 * gg[i][0] - uu[i][0]) * gm, uu[i][1] + (0.5 * gg[i][1] - uu[i][1]) * gm], p = M.to(ap(A, s)); set(e, { cx: p[0], cy: p[1], o: go(at("plot") + i * 0.008, 0.2) }); });
  pc[0]([Math.cos(ang), Math.sin(ang)], show("fail", "find:sides-0.2")); pc[1]([-Math.sin(ang), Math.cos(ang)], show("fail", "find:sides-0.2")); a1([A[0][0], A[1][0]], show("find:sides", "gauss:bell")); a2([A[0][1], A[1][1]], show("find:sides+0.3", "gauss:bell"));
});
''')

# ---------------------------------------------------------------- 16.3
p16("16.3-k-means-and-hierarchical-clustering", small("k-means and hierarchical clustering", 108), "drop-0.3",
 d(330,"say","1. join the nearest centre","near","down-0.3") + d(540,"say","2. move to the middle","move","down-0.3") + d(790,"say","repeat","again:repeat","down-0.3")
 + d(330,"say","total distance only goes down","down","bad-0.3") + d(330,"say",RED("stuck in a bad place"),"bad:stop","many-0.3") + d(540,"mid q","try several starts, keep the best","bad:several","many-0.3")
 + d(330,"say","how many centres?","many","tree-0.3") + d(540,"say",RED("look for the bend"),"many:bend","tree-0.3")
 + d(330,"say","join the closest, again and again","tree:join","quiz-0.4") + d(600,"big","<span id='gn'></span>","cut:low","quiz-0.4") + d(780,"say","groups","cut:low","quiz-0.4"),
 [(380,"eq","1, 2, 6")], [(660,"big","3","answer")],
 "Join the nearest, move to the middle, repeat", "16.4 Gaussian mixtures", r'''
const COL = [RED, BLUE, GOLD], pts = [...cloud(15, 3, [-2.7, 2.1], 0.75), ...cloud(15, 14, [2.7, 2.2], 0.75), ...cloud(15, 8, [0.2, -2.5], 0.75)];
const good = rounds(pts, [[-3.6, -0.6], [-0.6, 3.9], [0.9, 0.6]]), bad = rounds(pts, [[-3.3, 2.6], [-2.1, 1.5], [1.6, 0]]);
const W = world(4.7), link = pts.map(() => add("line", { "stroke-width": 4, "stroke-opacity": 0.55 }, W.c)), ds = pts.map((p) => dot(W.c, ...W.to(p), 14, INK)), cs = COL.map((c) => star(W.c, c, 34));
// The total distance after each half step.
const B = grp("down", "bad-0.3"), cost = [pts.reduce((s, p, j) => s + d2(p, good[0].from[good[0].l[j]]), 0), ...good.map((g) => g.cost)].slice(0, 6), cb = cost.map((c, i) => add("rect", { x: 1160 + i * 105, width: 85, fill: INK, y: 960 - (330 * c) / cost[0], height: (330 * c) / cost[0] }, B));
// The best total for one to four centres.
const E = grp("many-0.1", "tree-0.3"), sse = [rounds(pts, [[0, 0]]), rounds(pts, [[0, 2], [0, -2]]), good, rounds(pts, [[-3.2, 2.6], [-2.2, 1.6], [2.7, 2.2], [0.2, -2.5]])].map((r) => r[r.length - 1].cost), EX = (k) => 230 + k * 220, EY = (v) => 900 - (720 * v) / sse[0]; add("path", { d: "M130 120V900H1010", fill: "none", stroke: INK, "stroke-width": 5 }, E); tx(E, 160, 130, "total distance", "sm q", null, null, "start"); const ep = stroke(E, INK, 8), ed = sse.map((v, k) => { const g = grp("many:" + ["one", "two", "three", "four"][k], null, E); tx(g, EX(k), 980, k + 1); dot(g, EX(k), EY(v), 20, k === 2 ? RED : INK); return g; }), eb = add("circle", { cx: EX(2), cy: EY(sse[2]), r: 55, fill: "none", stroke: RED, "stroke-width": 8, "data-in": "many:bend" }, E);
// Numbers on a line, joined pair by pair into a tree.
const T = grp("tree-0.1", "quiz-0.4"), xs = [1, 1.5, 3, 6, 6.8, 7.4, 10, 11.2], TX = (x) => 60 + x * 80, TY = (h) => 860 - h * 235; let groups = xs.map((x, i) => ({ m: [i], x, h: 0 })); const joins = [], cuts = [];
while (groups.length > 1) { let b = 0, best = 99; for (let i = 0; i + 1 < groups.length; i++) { const g = xs[groups[i + 1].m[0]] - xs[groups[i].m[groups[i].m.length - 1]]; if (g < best - 1e-9) { best = g; b = i; } } const [p, q] = [groups[b], groups[b + 1]]; joins.push({ d: `M${TX(p.x)} ${TY(p.h)}V${TY(best)}H${TX(q.x)}V${TY(q.h)}`, h: best }); groups.splice(b, 2, { m: [...p.m, ...q.m], x: (p.x + q.x) / 2, h: best }); }
const je = joins.map((j) => stroke(T, INK, 8, { d: j.d })), td = xs.map((x) => dot(T, TX(x), 900, 20, INK)), cl = add("line", { x1: 95, x2: 1025, stroke: RED, "stroke-width": 7, "stroke-dasharray": "18 14" }, T);
const Q = grp("quiz-0.2"), QX = numline({ x0: 0, x1: 7, y: 620, parent: Q }); [1, 2, 6].forEach((x) => dot(Q, QX(x), 545, 26, RED)); const qs = star(Q, RED, 40);
lesson((t) => {
  const inBad = t > at("bad") - 0.3, run = inBad ? bad : good; W.g.style.opacity = t < at("bad") - 0.3 ? show(0.1, "bad-0.7") : show("bad-0.2", "many-0.3");
  // When each half step happens.
  const tj = inBad ? [at("bad:bad"), ...range(12).map((i) => at("bad:start") + 0.9 + i * 0.7)] : [at("near:joins"), at("again:join"), ...range(12).map((i) => at("again:nothing") - 0.3 + i * 0.9)], tm = inBad ? [at("bad:bad") + 0.6, ...range(12).map((i) => at("bad:start") + 1.2 + i * 0.7)] : [at("move:moves"), at("again:move"), ...range(12).map((i) => at("again:nothing") + 0.15 + i * 0.9)];
  let c = run[0].from, l = null, a = 1, pl = null; run.forEach((r, k) => { if (t >= tj[k]) { pl = l; l = r.l; a = go(tj[k], 0.35); } if (t >= tm[k]) { const s = go(tm[k], 0.5); c = r.from.map((p, i) => [p[0] + (r.to[i][0] - p[0]) * s, p[1] + (r.to[i][1] - p[1]) * s]); } });
  pts.forEach((p, j) => { set(ds[j], { fill: l ? blend(pl ? COL[pl[j]] : INK, COL[l[j]], a) : INK }); const q = W.to(p); if (l) { const e = W.to(c[l[j]]); set(link[j], { x1: q[0], y1: q[1], x2: e[0], y2: e[1], stroke: COL[l[j]], o: a }); } else link[j].style.opacity = 0; });
  cs.forEach((f, i) => { const p = W.to(c[i]); f(p[0], p[1] - (inBad ? 0 : (1 - go(at("drop") + i * 0.25, 0.5)) * 200), inBad ? 1 : go(at("drop") + i * 0.25, 0.4)); });
  cb.forEach((e, i) => { e.style.opacity = go(at("down") + 0.3 + i * 0.3, 0.3); });
  const ek = [1, 2, 3].filter((k) => t > at("many:" + ["one", "two", "three", "four"][k])).length; set(ep, { d: poly(sse.slice(0, ek + 1).map((v, k) => [EX(k), EY(v)])) });
  const tt = [at("tree:join"), at("tree:next"), ...range(5).map((i) => at("tree:go") + i * 0.45)]; je.forEach((e, i) => { e.style.opacity = go(tt[i], 0.35); }); const cy = track(0.7, ["cut:high", 1.4, 2.8]), n = 8 - joins.filter((j) => j.h < cy).length; set(cl, { y1: TY(cy), y2: TY(cy), o: go("cut:low") }); $("gn").textContent = n;
  // Colour the dots of one group alike.
  let gi = 0; xs.forEach((x, i) => { if (i && x - xs[i - 1] >= cy) gi++; set(td[i], { fill: t > at("cut:low") ? [RED, BLUE, GOLD, INK, "#8a8578", "#b9806c"][gi % 6] : INK }); });
  qs(QX(5 - 2 * go("answer", 1)), 420);
});
''')

# ---------------------------------------------------------------- 16.4
p16("16.4-gaussian-mixtures", "Gaussian mixtures", "ask:perhaps-0.3",
 d(330,"say","maybe two species","ask:perhaps","bells-0.3") + d(330,"say",BLUE("one bell") + " and " + RED("another"),"bells","mix:sixty-0.3") + d(330,"eq",f"{BLUE('60%')} + {RED('40%')}","mix:sixty","make-0.3") + d(470,"say","a Gaussian mixture","mix:gaussian","make-0.3")
 + d(330,"say","1. choose a bell","make:choose","point-0.3") + d(440,"say","2. draw a weight","make:draw","point-0.3")
 + d(330,"say",BLUE("3") + " to " + RED("1"),"share:three","slide-0.3") + d(470,"eq",f"{BLUE('¾')} and {RED('¼')}","resp:three","slide-0.3") + d(620,"say","responsibility","resp:responsibility","slide-0.3")
 + d(330,"say","blue: <span id='rb' class='blue'></span>","slide","two-0.3") + d(430,"say","red: <span id='rr' class='red'></span>","slide","two-0.3") + d(620,"say","it does not know","slide:middle","two-0.3")
 + d(330,"say","each bell is an oval","two:oval","kmeans-0.3") + d(330,"say","k-means: a straight wall","kmeans:straight","kmeans:mixture-0.3") + d(330,"say","mixture: follows the shape","kmeans:mixture","fit-0.3") + d(330,"say","where are the bells?","fit","quiz-0.4"),
 [(380,"eq",f"{BLUE('9')} and {RED('1')}")], [(660,"big","90%","answer")],
 "It says which group, and how sure it is", "16.5 The EM algorithm and why it works", r'''
const m1 = 3.7, s1 = 0.36, m2 = 5.1, s2 = 0.45, a1 = (x) => 0.6 * bell(x, m1, s1), a2 = (x) => 0.4 * bell(x, m2, s2), tot = (x) => a1(x) + a2(x);
const G = add("g", {}), P = plane({ x: [2.4, 6.8], y: [0, 0.8], step: [0, 0], box: [95, 250, 930, 660], parent: G }); add("line", { x1: 95, x2: 1025, y1: 910, y2: 910, stroke: INK, "stroke-width": 5 }, G); [3, 4, 5, 6].forEach((k) => tx(G, P.X(k), 975, k + " kg", "sm q"));
// Two hundred penguins drawn from the mixture, in bins.
const us = rnd(17), smp = dice(200, 41).map(([z]) => (us() < 0.6 ? m1 + s1 * z : m2 + s2 * z)), bins = range(22).map((i) => smp.filter((x) => x >= 2.4 + i * 0.2 && x < 2.6 + i * 0.2).length), bars = bins.map((n, i) => add("rect", { x: P.X(2.4 + i * 0.2) + 2, width: P.X(2.6) - P.X(2.4) - 4, y: P.Y(n / 40), height: 910 - P.Y(n / 40), fill: "#b9b2a2" }, G));
const c1 = stroke(G, BLUE, 9), c2 = stroke(G, RED, 9), ct = stroke(G, INK, 9), fall = range(9).map(() => dot(G, 0, 0, 15, INK));
// Where the blue bell is three times as high as the red one, and where they are equal.
const solve = (k) => { let a = m1, b = m2; for (let i = 0; i < 50; i++) { const c = (a + b) / 2; a1(c) > k * a2(c) ? (a = c) : (b = c); } return a; }, x3 = solve(3), x1 = solve(1), pl = add("line", { stroke: INK, "stroke-width": 4, "stroke-dasharray": "8 9" }, G), pd = dot(G, 0, 910, 20, INK), h1 = dot(G, 0, 0, 16, BLUE), h2 = dot(G, 0, 0, 16, RED), b1 = add("rect", { x: 95, y: 110, height: 80, fill: BLUE }, G), b2 = add("rect", { y: 110, height: 80, fill: RED }, G);
// A long tilted cloud and a round one.
const W = world(4.6), A = mm(rot(35), diag(2, 0.42)), mA = [-0.5, 0.9], B = diag(0.6, 0.6), mB = [1.9, 0], pa = dice(60, 13).map((v) => { const p = ap(A, v); return [mA[0] + p[0], mA[1] + p[1]]; }), pb = cloud(40, 29, mB, 0.6), all = [...pa, ...pb], km = rounds(all, [mA, mB]), kl = km[km.length - 1];
const inv = ([[a, b], [c, d]]) => { const D = a * d - b * c; return [[d / D, -b / D], [-c / D, a / D]]; }, dens = (p, m, M, w) => { const v = ap(inv(M), [p[0] - m[0], p[1] - m[1]]); return (w * Math.exp(-(v[0] ** 2 + v[1] ** 2) / 2)) / Math.abs(M[0][0] * M[1][1] - M[0][1] * M[1][0]); };
const rs = all.map((p) => { const a = dens(p, mA, A, 0.6), b = dens(p, mB, B, 0.4); return b / (a + b); }), wd = all.map((p) => dot(W.c, ...W.to(p), 12, INK)), ov = [[mA, A, BLUE], [mB, B, RED]].flatMap(([m, M, c]) => [1, 2].map((r) => stroke(W.c, c, r === 1 ? 7 : 5, { d: poly(ringPts.map((v) => W.to(oval(m, M, r * 1.1)(v))), "Z") }))), wall = stroke(W.c, INK, 9), [k0, k1] = kl.to, mid = [(k0[0] + k1[0]) / 2, (k0[1] + k1[1]) / 2], nv = [-(k1[1] - k0[1]), k1[0] - k0[0]]; set(wall, { d: poly([W.to([mid[0] - 5 * nv[0], mid[1] - 5 * nv[1]]), W.to([mid[0] + 5 * nv[0], mid[1] + 5 * nv[1]])]) });
const Q = grp("quiz-0.2"); add("rect", { x: 260, y: 900 - 72 * 9, width: 230, height: 648, fill: BLUE }, Q); add("rect", { x: 630, y: 828, width: 230, height: 72, fill: RED }, Q); add("line", { x1: 180, x2: 940, y1: 900, y2: 900, stroke: INK, "stroke-width": 6 }, Q); tx(Q, 375, 985, "9", "lg blue"); tx(Q, 745, 985, "1", "lg red");
lesson((t) => {
  G.style.opacity = show(0.1, "two-0.3"); bars.forEach((e, i) => { e.style.opacity = go(at(0.3) + i * 0.06, 0.3) * (1 - 0.65 * go("bells")) * (1 - go("make") * 0.7); });
  const w1 = 0.5 + 0.1 * go("mix:big", 1), w2 = 0.5 - 0.1 * go("mix:big", 1); const d1 = line("bells:two", 1.1);
  set(c1, { d: P.path((x) => w1 * bell(x, m1, s1), 2.4, 2.4 + 4.4 * d1) }); set(c2, { d: P.path((x) => w2 * bell(x, m2, s2), 2.4, 2.4 + 4.4 * d1) }); const dt = line("mix:add", 1.3); set(ct, { d: P.path((x) => tot(x) + 0.004, 2.4, 2.4 + 4.4 * dt), o: 1 - 0.75 * go("make") });
  const now1 = [0, 0, 1, 0, 1, 1, 0, 0, 1]; fall.forEach((e, i) => { const s = i ? at("make:draw") + 0.5 + i * 0.32 : at("make:draw"), z = [0.4, -0.9, 0.5, 1.1, -0.8, 1.3, -0.3, 0.1, -0.1][i], x = now1[i] ? m2 + s2 * z : m1 + s1 * z, y = now1[i] ? a2(x) : a1(x), q = go(s, 0.5); set(e, { cx: P.X(x), cy: P.Y(y) + (893 - P.Y(y)) * q, fill: now1[i] ? RED : BLUE, o: show(s - 0.15, "point-0.2", 0.15) }); });
  const pick = show("make:choose", "make:draw+0.6"); set(c1, { "stroke-width": 9 + 9 * pick }); set(c2, { o: 1 - 0.7 * pick });
  const x = track(x3, ["slide:left", 1.2, 3.3], ["slide:right", 1.6, 5.7], ["slide:middle", 1.2, x1]), po = go("point:penguin"), so = go("share:height"), r = a1(x) / tot(x); set(pd, { cx: P.X(x), o: po }); set(pl, { x1: P.X(x), x2: P.X(x), y1: 890, y2: 250, o: po }); set(h1, { cx: P.X(x), cy: P.Y(a1(x)), o: so }); set(h2, { cx: P.X(x), cy: P.Y(a2(x)), o: so }); const ro = go("resp"); set(b1, { width: 930 * r, o: ro }); set(b2, { x: 95 + 930 * r, width: 930 * (1 - r), o: ro }); $("rb").textContent = fix(100 * r) + "%"; $("rr").textContent = fix(100 - Math.round(100 * r)) + "%";
  W.g.style.opacity = show("two-0.1", "quiz-0.4"); const ko = go("kmeans") * (1 - go("kmeans:mixture")), mo = go("kmeans:mixture"), un = go("fit"); wd.forEach((e, i) => { const base = i < 60 ? 0 : 1, kk = kl.l[i], c = mo > 0 ? rs[i] : ko > 0.5 ? kk : base; set(e, { fill: un > 0.5 ? "#8a8578" : blend(BLUE, RED, c) }); }); ov.forEach((e) => { e.style.opacity = go("two:oval") * (1 - go("kmeans")) + mo * (1 - un); }); wall.style.opacity = ko;
});
''')

# ---------------------------------------------------------------- 16.5
p16("16.5-em-algorithm", small("The EM algorithm and why it works", 112), "ask:knew#2-0.6",
 d(330,"say","which dots? which bells?","ask:neither","guess-0.3") + d(330,"say","start with a guess","guess","e-0.3")
 + d(330,"say","<b style='font-weight:500'>E step</b>: colour each dot","e:colour","why-0.3") + d(560,"say","<b style='font-weight:500'>M step</b>: refit each bell","m:refit","why-0.3") + d(810,"mid q","round <span id='rd'></span>","loop","why-0.3")
 + d(330,"say","the likelihood","why","hard-0.3") + d(330,"mid","log-likelihood =","hard","touch-0.3") + d(430,"eq",op("∑","","dots") + "log ( " + BLUE("□") + " + " + RED("□") + " )","hard:sum","touch-0.3","font-size:80px")
 + d(330,"say",BLUE("E step")+": an easier curve, just below","touch","stuck-0.3") + d(620,"say",RED("M step")+": jump to its top","top","stuck-0.3")
 + d(330,"say","it finds a top, not always the highest","stuck","quiz-0.4"),
 [(380,"say","the likelihood went down")], [(650,"say",RED("a bug in the code"),"answer")],
 "Guess what is hidden, fit, and guess again", "16.6 Spectral clustering and the graph Laplacian", r'''
// EM on real dots.
const xs = [...cloud(16, 5, [-2.1, 0], 0.62), ...cloud(12, 19, [1.9, 0], 0.75)].map((p) => p[0]).sort((a, b) => a - b), E = [{ m: [-0.6, 0.5], s: [1.1, 1.1], w: [0.5, 0.5] }], share = (x, p) => { const a = p.w[0] * bell(x, p.m[0], p.s[0]), b = p.w[1] * bell(x, p.m[1], p.s[1]); return b / (a + b); };
for (let k = 0; k < 40; k++) { const p = E[k], r = xs.map((x) => share(x, p)), f = (g) => { const n = g.reduce((a, b) => a + b, 0), m = g.reduce((s, v, i) => s + v * xs[i], 0) / n; return [n / xs.length, m, Math.sqrt(g.reduce((s, v, i) => s + v * (xs[i] - m) ** 2, 0) / n)]; }, b = f(r), a = f(r.map((v) => 1 - v)); E.push({ m: [a[1], b[1]], s: [a[2], b[2]], w: [a[0], b[0]] }); }
const G = add("g", {}), P = plane({ x: [-4.4, 4.4], y: [0, 0.5], step: [0, 0], box: [95, 200, 930, 560], parent: G }); add("line", { x1: 95, x2: 1025, y1: 760, y2: 760, stroke: INK, "stroke-width": 5 }, G);
const c1 = stroke(G, BLUE, 10), c2 = stroke(G, RED, 10), up = xs.map((x, i) => { let n = 0; for (let j = i - 1; j >= 0 && x - xs[j] < 0.27; j--) n++; return n % 3; }), ds = xs.map((x, i) => dot(G, P.X(x), 815 + up[i] * 42, 18, "#8a8578"));
// The likelihood for every place of the red bell, and the easier curves below it.
const D = [...cloud(9, 23, [-3.4, 0], 0.5), ...cloud(14, 6, [0, 0], 0.55), ...cloud(16, 12, [4, 0], 0.7)].map((p) => p[0]), one = (x, m) => Math.exp(-((x - m) ** 2) / 2), LL = (m) => D.reduce((s, x) => s + Math.log(0.5 * one(x, 0) + 0.5 * one(x, m)), 0), rr = (m0) => D.map((x) => one(x, m0) / (one(x, 0) + one(x, m0))), bound = (m0) => { const r = rr(m0), l0 = LL(m0); return (m) => l0 + D.reduce((s, x, i) => s - (r[i] * ((x - m) ** 2 - (x - m0) ** 2)) / 2, 0); }, step = (m0) => { const r = rr(m0); return D.reduce((s, x, i) => s + r[i] * x, 0) / r.reduce((a, b) => a + b, 0); };
const gridm = range(241).map((i) => -6 + i * 0.05), lls = gridm.map(LL), hi = Math.max(...lls), lo = Math.min(...lls), top1 = hi + 0.1 * (hi - lo), L_ = add("g", {}), V = plane({ x: [-6, 6], y: [lo - 0.04 * (hi - lo), top1], step: [0, 0], box: [95, 130, 930, 780], parent: L_ }); add("line", { x1: 95, x2: 1025, y1: 910, y2: 910, stroke: INK, "stroke-width": 5 }, L_); tx(L_, 560, 990, "place of the red bell", "q"); const real = stroke(L_, INK, 10), easy = stroke(L_, BLUE, 9), here = dot(L_, 0, 0, 22, RED), guide = add("path", { fill: RED }, L_);
const walk = [1.05]; for (let k = 0; k < 14; k++) walk.push(step(walk[k])); const other = [-1.3]; for (let k = 0; k < 14; k++) other.push(step(other[k]));
const Q = grp("quiz-0.2"), qv = [150, 330, 470, 560, 500]; add("path", { d: "M130 150V900H1010", fill: "none", stroke: INK, "stroke-width": 5 }, Q); tx(Q, 160, 140, "likelihood", "sm q", null, null, "start"); stroke(Q, INK, 9, { d: poly(qv.map((v, i) => [230 + i * 170, 880 - v])) }); qv.forEach((v, i) => { dot(Q, 230 + i * 170, 880 - v, i === 4 ? 26 : 17, i === 4 ? RED : INK); tx(Q, 230 + i * 170, 980, i + 1, "sm q"); });
const lerp = (a, b, s) => a + (b - a) * s;
lesson((t) => {
  G.style.opacity = show(0.1, "why-0.3"); // Half steps: colour at tc[k], refit at tm[k].
  const t0 = at("loop:refit#2") + 0.8, tc = [at("e:colour"), at("loop:colour"), at("loop:colour#2"), ...range(12).map((i) => t0 + i * 0.42)], tm = [at("m:refit"), at("loop:refit"), at("loop:refit#2"), ...range(12).map((i) => t0 + 0.2 + i * 0.42)];
  let p = E[0], c = null, pc = null, a = 1, n = 0; tm.forEach((m, k) => { if (t >= tc[k]) { pc = c; c = E[k]; a = go(tc[k], 0.4); n = k + 1; } if (t >= m) { const s = go(m, k < 3 ? 0.9 : 0.3), q = E[k], z = E[k + 1]; p = { m: [0, 1].map((i) => lerp(q.m[i], z.m[i], s)), s: [0, 1].map((i) => lerp(q.s[i], z.s[i], s)), w: [0, 1].map((i) => lerp(q.w[i], z.w[i], s)) }; } }); $("rd").textContent = Math.max(1, n);
  // At the start: the colours alone, then the bells alone.
  const last = E[40], s1 = show("ask:colour", "ask:knew#2-0.2"), s2 = show("ask:fit", "ask:neither-0.2"), pre = t < at("guess") - 0.1, q = pre ? last : p, bo = pre ? s2 : go("guess:two");
  set(c1, { d: P.path((x) => q.w[0] * bell(x, q.m[0], q.s[0]), -4.4, 4.4), o: bo }); set(c2, { d: P.path((x) => q.w[1] * bell(x, q.m[1], q.s[1]), -4.4, 4.4), o: bo });
  ds.forEach((e, i) => { const x = xs[i], g = "#8a8578"; set(e, { fill: pre ? blend(g, share(x, last) > 0.5 ? RED : BLUE, Math.max(s1, show("ask:colour#2", "ask:neither-0.2"))) : c ? (() => { const v = pc ? lerp(share(x, pc), share(x, c), a) : share(x, c), m = blend(BLUE, RED, v); return pc || a >= 1 ? m : a < 0.5 ? g : m; })() : g, o: go(at(0.2) + i * 0.03, 0.3) }); });
  L_.style.opacity = show("why-0.1", "quiz-0.4"); const dl = line("why", 1.8); set(real, { d: V.path(LL, -6, -6 + 12 * dl) });
  const st = t > at("stuck:another"), W = st ? other : walk, tb = st ? range(8).map((i) => at("stuck:another") + 0.7 + i * 0.55) : [at("touch:builds"), ...range(7).map((i) => at("rep") + 0.1 + i * 0.75)], tj = st ? tb.map((v) => v + 0.25) : [at("top:jumps"), ...range(7).map((i) => at("rep") + 0.45 + i * 0.75)];
  let m = W[0], k = -1, s = 0; tb.forEach((v, i) => { if (t >= v) k = i; if (t >= tj[i]) { s = go(tj[i], i || st ? 0.3 : 0.9); m = lerp(W[i], W[i + 1], s); } });
  if (k >= 0) { const f = bound(W[k]); set(easy, { d: V.path(f, -6, 6), o: go(tb[k], 0.25) }); set(here, { cx: V.X(m), cy: V.Y(t >= tj[k] && s < 1 ? f(m) : LL(m)), o: 1 }); const u = !st && k === 0 && t >= tj[0] ? go("top:real") : 0, yb = V.Y(f(m)), yr = V.Y(LL(m)); set(guide, { d: "", o: u }); if (!st && k === 0 && t >= tj[0]) set(here, { cy: yb + (yr - yb) * u }); } else { easy.style.opacity = 0; set(here, { cx: V.X(m), cy: V.Y(LL(m)), o: go("touch-0.2") * (st ? 1 : 1) }); }
});
''')

# ---------------------------------------------------------------- 16.6
p16("16.6-spectral-clustering-graph-laplacian", small("Spectral clustering and the graph Laplacian", 106), "ask:easy-0.4",
 d(330,"say","k-means cuts through both rings","ask:cuts","graph-0.3") + d(330,"say","join each dot to its nearest neighbours","graph:join","small-0.3") + d(330,"say","two triangles, one bridge","small","lap-0.3") + d(540,"say","where to cut?","small:cut","lap-0.3")
 + d(330,"eq","<i>L</i> = degree − links","lap","height-0.3","font-size:76px") + d(460,"say","the Laplacian","lap:laplacian","height-0.3")
 + d(330,"say","sum of squared steps","height","sign-0.3") + d(530,"big","<span id='sq'></span>","height","sign-0.3","font-size:130px")
 + d(740,"say","flat: tells us nothing","flat:first","fied-0.3") + d(740,"say",RED("the second eigenvector"),"fied:second","sign-0.3")
 + d(330,"say","cut where the sign changes","sign","rings-0.3") + d(330,"say","two webs, two zeros","rings","algo-0.3")
 + d(330,"say","eigenvectors, then k‑means","algo:eigenvectors","quiz-0.4") + d(640,"say","spectral clustering","algo:spectral","quiz-0.4"),
 [(380,"say","3 separate pieces")], [(660,"big","3 zeros","answer")],
 "Ask what is connected, not what is close to a centre", "16.7 Manifold learning", r'''
const W = world(3.7), j = dice(60, 33), pts = [...range(18).map((i) => [1.25, i * 20, i]), ...range(42).map((i) => [2.95, (i * 360) / 42, i + 18])].map(([r, a, i]) => [(r + 0.07 * j[i][0]) * Math.cos(a * R), (r + 0.07 * j[i][0]) * Math.sin(a * R)]), ring = (i) => (i < 18 ? 0 : 1);
const near = pts.map((p, i) => pts.map((q, k) => [d2(p, q), k]).sort((a, b) => a[0] - b[0]).slice(1, 3).map((v) => [i, v[1]])).flat(), web = near.map(([a, b]) => add("line", { stroke: INK, "stroke-width": 5 }, W.c)), wall = add("line", { stroke: INK, "stroke-width": 8, "stroke-dasharray": "20 14" }, W.c), km = rounds(pts, [[-1, 0.4], [1, -0.4]]), kl = km[km.length - 1], ds = pts.map(() => dot(W.c, 0, 0, 15, INK)), cs = [star(W.c, BLUE), star(W.c, RED)];
// Two triangles and a bridge, with a height for every node.
const N = [[140, 150], [290, 400], [440, 230], [680, 230], [830, 400], [980, 150]], ED = [[0, 1], [0, 2], [1, 2], [2, 3], [3, 4], [3, 5], [4, 5]], G = grp("small-0.1", "rings-0.3"), H = add("g", {}, G);
const el = ED.map(([a, b]) => add("line", { x1: N[a][0], y1: N[a][1], x2: N[b][0], y2: N[b][1], stroke: INK, "stroke-width": 8 }, H)), nd = N.map(([x, y]) => dot(H, x, y, 40, INK)), nt = N.map(([x, y], i) => tx(H, x, y + 17, i + 1, "on")), cutL = add("line", { x1: 560, x2: 560, y1: 90, y2: 480, stroke: RED, "stroke-width": 9, "stroke-dasharray": "20 14" }, G);
const LAP = N.map((_, i) => N.map((_, k) => (i === k ? ED.filter((e) => e.includes(i)).length : ED.some((e) => e.includes(i) && e.includes(k)) ? -1 : 0))), M = add("g", {}, G), mm6 = mat(M, 260, 520, 82, LAP.map((r) => r.map((v) => fix(v))), "sm", 100); LAP.forEach((r, i) => r.forEach((v, k) => { mm6.t[i][k].setAttribute("y", 520 + (i + 0.5) * 82 + 16); mm6.t[i][k].setAttribute("class", i === k ? "sm blue" : v ? "sm red" : "sm q"); }));
const Z = add("g", {}, G), Y0 = 760, zl = add("line", { x1: 95, x2: 1025, y1: Y0, y2: Y0, stroke: "#9a968c", "stroke-width": 4, "stroke-dasharray": "4 12" }, Z), hl = ED.map(() => add("line", { stroke: INK, "stroke-width": 6 }, Z)), stem = N.map(() => add("line", { "stroke-width": 7, stroke: RULE }, Z)), head = N.map(() => dot(Z, 0, 0, 24, INK));
const wild = [0.9, -0.6, 0.35, -0.8, 0.7, -0.3], flat = Array(6).fill(0.45), fied = [-0.465, -0.465, -0.261, 0.261, 0.465, 0.465].map((v) => -v);
const Q = grp("quiz-0.2"), qn = [[190, 250], [430, 190], [340, 440], [700, 220], [930, 330], [370, 700], [610, 640], [660, 870], [420, 910]], qc = [0, 0, 0, 1, 1, 2, 2, 2, 2], qe = [[0, 1], [1, 2], [0, 2], [3, 4], [5, 6], [6, 7], [7, 8], [5, 8]]; qe.forEach(([a, b]) => add("line", { x1: qn[a][0], y1: qn[a][1], x2: qn[b][0], y2: qn[b][1], stroke: INK, "stroke-width": 8 }, Q)); const qd = qn.map((p) => dot(Q, ...p, 34, INK));
lesson((t) => {
  W.g.style.opacity = t < at("small") ? show(0.1, "small-0.3") : show("rings-0.1", "quiz-0.4"); const kc = show("ask:cuts", "graph-0.2"), rc = go("rings:marks"), mv = go("algo:coordinates", 1.6), w = Math.max(show("graph:join", "small"), go("rings")) * (1 - mv);
  pts.forEach((p, i) => { const s = ring(i), e = [[-1.9, 1.9][s] + 0.16 * j[i][1], [-1.4, 1.4][s] + 0.16 * j[i][0]], q = W.to([p[0] + (e[0] - p[0]) * mv, p[1] + (e[1] - p[1]) * mv]); set(ds[i], { cx: q[0], cy: q[1], fill: rc > 0 ? blend(INK, s ? BLUE : RED, rc) : blend(INK, kl.l[i] ? RED : BLUE, kc) }); });
  web.forEach((e, k) => { const [a, b] = near[k], p = W.to(pts[a]), q = W.to(pts[b]), s = go(at("graph:join") + a * 0.02, 0.3); set(e, { x1: p[0], y1: p[1], x2: p[0] + (q[0] - p[0]) * s, y2: p[1] + (q[1] - p[1]) * s, o: w * (s > 0 ? 1 : 0) }); });
  const [a, b] = kl.to, mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], nv = [-(b[1] - a[1]), b[0] - a[0]], u = W.to([mid[0] - 5 * nv[0], mid[1] - 5 * nv[1]]), v = W.to([mid[0] + 5 * nv[0], mid[1] + 5 * nv[1]]); set(wall, { x1: u[0], y1: u[1], x2: v[0], y2: v[1], o: kc }); cs.forEach((f, i) => f(...W.to(kl.to[i]), show("ask:k-means", "graph-0.2")));
  const upG = 1 - go("lap-0.1", 0.8); H.setAttribute("transform", `translate(0 ${upG * 260})`); cutL.style.opacity = go("sign:cut"); 
  M.style.opacity = show("lap", "height-0.3"); LAP.forEach((r, i) => r.forEach((q, k) => { mm6.t[i][k].style.opacity = i === k ? go(at("lap:diagonal") + i * 0.15, 0.3) : q ? go(at("lap:minus") + (i + k) * 0.08, 0.3) : go("lap:every", 0.5) * 0.6; }));
  Z.style.opacity = go("height-0.1"); const f1 = go("flat:equal", 1), f2 = go("fied:smoothest", 1.6), h = N.map((_, i) => { const s = wild[i] + (flat[i] - wild[i]) * f1; return (s + (fied[i] - s) * f2) * go("height:give", 0.8); });
  h.forEach((q, i) => { const y = Y0 - 230 * q, c = q > 0.01 ? RED : q < -0.01 ? BLUE : INK; set(stem[i], { x1: N[i][0], x2: N[i][0], y1: Y0, y2: y }); set(head[i], { cx: N[i][0], cy: y, fill: c }); const sg = go("sign:groups") ; set(nd[i], { fill: blend(INK, i < 3 ? RED : BLUE, Math.max(sg, f2)) }); });
  hl.forEach((e, k) => { const [x, y] = ED[k]; set(e, { x1: N[x][0], x2: N[y][0], y1: Y0 - 230 * h[x], y2: Y0 - 230 * h[y], stroke: k === 3 && t > at("fied:bridge") ? GOLD : INK, "stroke-width": k === 3 && t > at("fied:bridge") ? 13 : 6 }); });
  $("sq").textContent = fix(ED.reduce((s, [x, y]) => s + (h[x] - h[y]) ** 2, 0), 2); qd.forEach((e, i) => set(e, { fill: blend(INK, [RED, BLUE, GOLD][qc[i]], go(at("answer") + qc[i] * 0.4, 0.4)) }));
});
''')

# ---------------------------------------------------------------- 16.7
DIGITS = (Path(__file__).parent / "data/digits.json").read_text()
p16("16.7-manifold-learning", "Manifold learning", "ask:really-0.3",
 d(330,"say","one number says where each dot is","ask:really","mds-0.3")
 + d(330,"mid q","distances between the towns","mds","wrong-0.3") + d(410,"eq",mx([["0","4","5","3"],["4","0","3","5"],["5","3","0","4"],["3","5","4","0"]]),"mds","wrong-0.3","font-size:80px") + d(800,"say","MDS","place:mds","wrong-0.3")
 + d(330,"say",BLUE("close on the page"),"wrong:close","digit-0.3") + d(430,"say",RED("far along the line"),"wrong:far","digit-0.3") + d(660,"say","Isomap: walk from neighbour to neighbour","walk:neighbour","digit-0.3")
 + d(330,"say","500 real digits, 64 pixels each","digit","umap-0.3") + d(560,"say","PCA","digit:pca","tsne-0.3") + d(560,"say","t-SNE","tsne","umap-0.3") + d(660,"mid","neighbours pull,<br>all others push","pull:pull","umap-0.3")
 + d(330,"say","UMAP: a graph of neighbours first","umap","warn-0.3") + d(330,"say",RED("do not read the gaps or the sizes"),"warn","quiz-0.4"),
 [(380,"say","two islands, far apart: very different?")], [(660,"say",RED("you cannot tell"),"answer")],
 "Trust the neighbours, not the empty space", "16.8 Matrix completion and recommender systems", "const DATA = " + DIGITS + ";" + r'''
// A spiral with its dots spread evenly along it, and the same line unrolled.
const N = 80, raw = range(4000).map((i) => { const a = 3 + (i / 3999) * 12.6; return [0.42 * a * Math.cos(a), 0.42 * a * Math.sin(a)]; }), len = [0]; for (let i = 1; i < raw.length; i++) len.push(len[i - 1] + Math.sqrt(d2(raw[i], raw[i - 1]))); const TOT = len[len.length - 1]; let q = 0; const sp = range(N).map((k) => { const s = (TOT * k) / (N - 1); while (q < 3998 && len[q + 1] < s) q++; return raw[q]; });
const dir = range(N - 1).map((k) => Math.atan2(sp[k + 1][1] - sp[k][1], sp[k + 1][0] - sp[k][0])); for (let k = 1; k < N - 1; k++) while (dir[k] < dir[k - 1] - Math.PI) dir[k] += 2 * Math.PI; const seg = sp.slice(1).map((p, k) => Math.sqrt(d2(p, sp[k])));
const unroll = (s) => { const e = 1 - s, base = dir[39]; const out = [[0, 0]]; for (let k = 0; k < N - 1; k++) { const a = base * e + (dir[k] - base) * e; out.push([out[k][0] + seg[k] * Math.cos(a), out[k][1] + seg[k] * Math.sin(a)]); } const x = out.map((p) => p[0]), y = out.map((p) => p[1]), a = Math.min(...x), b = Math.max(...x), c = Math.min(...y), f = Math.max(...y), z = 900 / Math.max(b - a, f - c); return out.map(([u, v]) => [560 + (u - (a + b) / 2) * z, 540 - (v - (c + f) / 2) * z]); };
const S = add("g", {}), sl = stroke(S, RULE, 6), arc = stroke(S, RED, 12), fly = add("line", { stroke: BLUE, "stroke-width": 9 }, S), sd = sp.map((_, i) => dot(S, 0, 0, 12, blend(RED, BLUE, i / (N - 1)))), rA = 30;
// The dot on the next turn that is closest to dot rA.
const rB = range(N).slice(rA + 16).sort((a, b) => d2(sp[a], sp[rA]) - d2(sp[b], sp[rA]))[0];
// Four towns that look for their places.
const T = grp("mds-0.1", "wrong-0.3"), goal = [[290, 720], [830, 720], [830, 315], [290, 315]], st = [[360, 380], [560, 800], [900, 640], [640, 240]], pr = [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]], want = [4, 5, 3, 3, 5, 4], tl = pr.map(() => add("line", { "stroke-width": 7 }, T)), tn = pr.map(() => tx(T, 0, 0, "", "sm")), td = goal.map(() => dot(T, 0, 0, 40, INK)), tt = goal.map((_, i) => tx(T, 0, 0, "ABCD"[i], "on"));
// Five hundred digits: PCA first, then t-SNE.
const HUE = ["#c8381a", "#1f5fa8", "#b07a00", "#22252b", "#4f7f3a", "#8a4f9e", "#1f8a8a", "#c25a86", "#7a5a33", "#6f7680"], D = grp("digit-0.1", "quiz-0.4"), web = stroke(D, INK, 2.5, { "stroke-opacity": 0.55 }), dg = DATA.d.map(([k]) => add("text", { class: "bare", "text-anchor": "middle", style: `font-size: 34px; fill: ${HUE[k]}`, text: k }, D)), at2 = (d, s) => { const x = d[1] + (d[3] - d[1]) * s, y = d[2] + (d[4] - d[2]) * s; return [115 + x * 890, 985 - y * 890]; };
const me = DATA.n.map((n, i) => [DATA.d[i][1] > 0.25 && DATA.d[i][1] < 0.75 && n.every((k) => DATA.d[k][0] === DATA.d[i][0]) ? Math.min(...n.map((k) => Math.hypot(DATA.d[k][1] - DATA.d[i][1], DATA.d[k][2] - DATA.d[i][2]))) : 0, i]).sort((a, b) => b[0] - a[0])[0][1], marks = range(4).map(() => add("circle", { r: 26, fill: "none", stroke: RED, "stroke-width": 6 }, D)), pull = stroke(D, RED, 6), isl = [[0, 0.5, 0.07, 80], [6, 0.84, 0.35, 95]].map(([, x, y, r]) => add("circle", { cx: 115 + x * 890, cy: 985 - y * 890, r, fill: "none", stroke: RED, "stroke-width": 8 }, D)), gap = add("line", { x1: 115 + 0.56 * 890 + 25, y1: 985 - 0.12 * 890, x2: 115 + 0.84 * 890 - 75, y2: 985 - 0.35 * 890 + 60, stroke: RED, "stroke-width": 8, "stroke-dasharray": "16 12" }, D);
const Q = grp("quiz-0.2"); cloud(26, 4, [300, 790], 62).forEach((p) => dot(Q, ...p, 13, BLUE)); cloud(26, 15, [830, 280], 62).forEach((p) => dot(Q, ...p, 13, RED)); add("line", { x1: 430, y1: 670, x2: 700, y2: 400, stroke: "#9a968c", "stroke-width": 7, "stroke-dasharray": "16 12" }, Q); tx(Q, 640, 585, "?", "xl");
lesson((t) => {
  S.style.opacity = t < at("mds") ? show(0.1, "mds-0.3") : show("wrong-0.1", "digit-0.3"); const u = unroll(go("walk:unrolls", 2)), cl = line("ask:curved", 1.6); set(sl, { d: cl > 0 ? poly(u.slice(0, Math.max(2, Math.ceil(N * cl)))) : "", o: 1 }); sd.forEach((e, i) => { const w = show("wrong:two", "walk") && i !== rA && i !== rB; set(e, { cx: u[i][0], cy: u[i][1], r: i === rA || i === rB ? 10 + 11 * go("wrong:two") : 10 - 5 * go("walk:unrolls", 2), o: go(at(0.2) + i * 0.012, 0.3) }); });
  set(fly, { x1: u[rA][0], y1: u[rA][1], x2: u[rB][0], y2: u[rB][1], o: show("wrong:close", "walk:unrolls-0.2") }); const wl = Math.max(line("wrong:line", 1.3) * (t < at("walk") ? 1 : 0), t >= at("walk") ? line("walk:neighbour", 1.8) : 0); set(arc, { d: wl > 0 ? poly(u.slice(rA, rA + Math.max(2, Math.ceil((rB - rA + 1) * wl)))) : "", o: wl > 0 ? 1 : 0 });
  const s = go("place:move", 1.8), pos = st.map((p, i) => [p[0] + (goal[i][0] - p[0]) * s, p[1] + (goal[i][1] - p[1]) * s]); pos.forEach((p, i) => { set(td[i], { cx: p[0], cy: p[1] }); set(tt[i], { x: p[0], y: p[1] + 17 }); }); pr.forEach(([a, b], k) => { const p = pos[a], z = pos[b], l = Math.sqrt(d2(p, z)) / 135, ok = Math.abs(l - want[k]) < 0.05, f = k === 1 || k === 4 ? 0.28 : 0.5, L0 = Math.sqrt(d2(p, z)), nx = -(z[1] - p[1]) / L0, ny = (z[0] - p[0]) / L0; set(tl[k], { x1: p[0], y1: p[1], x2: z[0], y2: z[1], stroke: ok ? INK : "#c9a59b", o: go("mds:distances") }); set(tn[k], { x: p[0] + (z[0] - p[0]) * f + 46 * nx, y: p[1] + (z[1] - p[1]) * f + 46 * ny + 14, text: fix(l, 1), class: ok ? "sm" : "sm red", o: go("mds:distances") }); });
  const m = go("pull:pull", 3.2), P = DATA.d.map((d) => at2(d, m)); dg.forEach((e, i) => set(e, { x: P[i][0].toFixed(1), y: (P[i][1] + 11).toFixed(1), o: go(at("digit") + (i % 50) * 0.02, 0.3) })); set(web, { d: t > at("umap") - 0.2 && t < at("warn") + 0.3 ? DATA.n.flatMap((n, i) => n.slice(0, 2).map((k) => `M${P[i].map((v) => v.toFixed(0)).join(" ")}L${P[k].map((v) => v.toFixed(0)).join(" ")}`)).join("") : "", o: show("umap:graph", "warn-0.2") });
  const po = show("tsne:neighbours", "pull:push"), near = DATA.n[me]; set(pull, { d: near.map((k) => `M${P[me].join(" ")}L${P[k].join(" ")}`).join(""), o: po }); marks.forEach((e, i) => { const q = P[i ? near[i - 1] : me]; set(e, { cx: q[0], cy: q[1], o: po }); }); isl.forEach((e) => { e.style.opacity = go("warn:size"); }); gap.style.opacity = go("warn:gap");
});
''')

# ---------------------------------------------------------------- 16.8
p16("16.8-matrix-completion-recommender-systems", small("Matrix completion and recommender systems", 100), "ask:holes-0.3",
 d(330,"say","what goes in the holes?","ask:holes","taste-0.3") + d(330,"say","taste = " + RED("action") + ", " + BLUE("romance"),"taste:action","dot-0.3") + d(560,"say","film = " + RED("action") + ", " + BLUE("romance"),"film:action","dot-0.3")
 + d(330,"eq",f"{RED('2 · 1')} + {BLUE('1 · 1')} = 3","dot:two#2","rank-0.3") + d(470,"say","a dot product","dot:product","rank-0.3") + d(330,"say","tall × wide = the table","rank:tall","learn-0.3") + d(560,"say","rank 2","rank:rank","learn-0.3")
 + d(330,"say","start at random, change until it fits","learn","fill-0.3") + d(650,"mid q","error on the known cells","learn:change","fill-0.3") + d(720,"big","<span id='er'></span>","learn:change","fill-0.3","font-size:120px")
 + d(330,"say",RED("the holes are filled"),"fill","big-0.3") + d(330,"say","100 million ratings","big","reg-0.3") + d(540,"say","99% is empty","big:ninety","reg-0.3") + d(330,"say","error + " + OCHRE("size of the numbers"),"reg","cold-0.3") + d(560,"mid q","regularisation","reg:regularisation","cold-0.3") + d(330,"say","cold start","cold","quiz-0.4"),
 [(380,"say",f"you: {RED('2')}, {BLUE('1')}"),(470,"say",f"film: {RED('1')}, {BLUE('2')}")], [(660,"big","4","answer")],
 "A few numbers for you, a few for the film, one dot product", "16.9 Topic models and anomaly detection", r'''
const U = [[2, 1], [0.5, 2], [2, 2], [1, 2]], V = [[1, 1], [2, 0], [0, 2], [1, 1.5]], names = ["Ana", "Ben", "Cara", "Dan"], hole = [[1, 1], [1, 2], [0, 3], [3, 0]], isH = (i, k) => hole.some((h) => h[0] === i && h[1] === k), dotp = (a, b) => a[0] * b[0] + a[1] * b[1], sh = (v) => (Math.abs(v - Math.round(v)) < 0.05 ? fix(v) : fix(v, 1));
// Learn the two small matrices from the known cells alone.
const u = dice(16, 4), RUN = []; let A = U.map((_, i) => [0.9 + 0.45 * u[i][0], 0.9 + 0.45 * u[i][1]]), B = V.map((_, i) => [0.9 + 0.45 * u[i + 4][0], 0.9 + 0.45 * u[i + 4][1]]); const truth = U.map((a) => V.map((b) => dotp(a, b)));
for (let it = 0; it <= 24000; it++) { const E = A.map((a, i) => B.map((b, k) => (isH(i, k) ? 0 : dotp(a, b) - truth[i][k]))); if (it % 20 === 0) RUN.push({ A, B, e: Math.sqrt(E.flat().reduce((s, v) => s + v * v, 0) / 12) }); const a2 = A.map((a, i) => a.map((v, d) => v - 0.03 * E[i].reduce((s, e, k) => s + e * B[k][d], 0))); B = B.map((b, k) => b.map((v, d) => v - 0.03 * E.reduce((s, r, i) => s + r[k] * A[i][d], 0))); A = a2; }
window.RUN = RUN;
const S = 165, X0 = 365, Y0 = 345, G = add("g", {}), cells = names.map((n, i) => { tx(G, 78, Y0 + (i + 0.5) * S + 18, n, "", null, null, "start"); return V.map((_, k) => { const c = add("g", {}, G), r = add("rect", { x: X0 + k * S + 4, y: Y0 + i * S + 4, width: S - 8, height: S - 8, rx: 8 }, c); return { c, r, t: tx(c, X0 + (k + 0.5) * S, Y0 + (i + 0.5) * S + 22, "", "bare") }; }); });
const film = V.map((_, k) => tx(G, X0 + (k + 0.5) * S, 130, "film " + (k + 1), "sm q")), fu = U.map((_, i) => [0, 1].map((d) => tx(G, 233 + d * 84, Y0 + (i + 0.5) * S + 18, "", "sm bare " + ["red", "blue"][d]))), fv = V.map((_, k) => [0, 1].map((d) => tx(G, X0 + (k + 0.5) * S, 215 + d * 70, "", "sm bare " + ["red", "blue"][d]))), box1 = add("rect", { x: 62, y: Y0 + 8, width: 293, height: S - 16, rx: 10, fill: "none", stroke: GOLD, "stroke-width": 7 }, G), box2 = add("rect", { x: X0 + 10, y: 158, width: S - 20, height: 145, rx: 10, fill: "none", stroke: GOLD, "stroke-width": 7 }, G), tall = add("rect", { x: 190, y: Y0, width: 168, height: 4 * S, rx: 10, fill: "none", stroke: INK, "stroke-width": 6 }, G), wide = add("rect", { x: X0, y: 158, width: 4 * S, height: 145, rx: 10, fill: "none", stroke: INK, "stroke-width": 6 }, G);
// A big table with one cell in a hundred filled.
const BG = grp("big-0.1", "cold-0.3"), K = 62; add("rect", { x: 95, y: 75, width: K * 15, height: K * 15, fill: "#e6decd" }, BG); const v = rnd(3), full = range(K * K).filter(() => v() < 0.012).map((q, i) => { const e = add("rect", { x: 95 + (q % K) * 15, y: 75 + Math.floor(q / K) * 15, width: 15, height: 15, fill: i % 3 ? BLUE : RED }, BG); return e; });
const C = grp("cold-0.1", "quiz-0.4"); range(6).forEach((i) => range(6).forEach((k) => { const n = k === 5, e = add("rect", { x: 110 + k * 150 + (n ? 20 : 0), y: 180 + i * 130, width: 140, height: 120, rx: 8, fill: n ? "none" : (i * 5 + k * 3) % 4 ? BLUE : "#e6decd", "fill-opacity": n ? 1 : 0.35 + 0.13 * ((i * 7 + k * 5) % 5), stroke: n ? RED : "none", "stroke-width": 6, ...(n ? { "data-in": "cold:new" } : {}) }, C); if (n) tx(C, 950, 265 + i * 130, "?", "red", "cold:new"); })); tx(C, 950, 140, "new", "red", "cold:new");
const Q = grp("quiz-0.2"); tiles(Q, 180, 330, 190, [["2", "1"]], (_, i, k) => (k ? BLUE : RED), "lg on"); tiles(Q, 180, 640, 190, [["1", "2"]], (_, i, k) => (k ? BLUE : RED), "lg on"); tx(Q, 370, 290, "you", "q"); tx(Q, 370, 910, "film", "q"); tx(Q, 275, 600, "×"); tx(Q, 465, 600, "×"); tx(Q, 720, 455, "2", "lg red", "answer"); tx(Q, 860, 455, "+ 2", "lg blue", "answer+0.4"); tx(Q, 790, 640, "= 4", "xl", "answer+0.9");
lesson((t) => {
  G.style.opacity = show(0.1, "big-0.3"); const learn = t >= at("learn:random") - 0.1, s = t < at("learn:change") ? 0 : line("learn:change", at("fill") - at("learn:change")), n = Math.round((RUN.length - 1) * s ** 3), M = learn ? RUN[n] : { A: U, B: V, e: 0 };
  const sw = learn ? 1 : 1 - go("learn", 0.4) * 0.8, fo = go("fill:holes");
  names.forEach((_, i) => { fu[i].forEach((e, d) => set(e, { text: learn ? fix(M.A[i][d], 1) : sh(U[i][d]), o: go(at("taste:" + (d ? "romance" : "action")) + i * 0.12, 0.3) * sw })); });
  V.forEach((_, k) => { fv[k].forEach((e, d) => set(e, { text: learn ? fix(M.B[k][d], 1) : sh(V[k][d]), o: go(at("film:" + (d ? "romance" : "action")) + k * 0.12, 0.3) * sw })); });
  cells.forEach((r, i) => r.forEach((c, k) => { const h = isH(i, k), p = dotp(M.A[i], M.B[k]), tr = truth[i][k], off = learn ? Math.min(1, Math.abs(p - tr)) : 0, ho = h ? fo : 1; set(c.r, { fill: h ? (fo > 0 ? GOLD : PAPER) : BLUE, "fill-opacity": h ? 0.35 * fo : (0.12 + 0.13 * tr).toFixed(3), stroke: h ? RED : "none", "stroke-width": h ? 5 : 0, "stroke-dasharray": h ? "12 10" : "" }); set(c.t, { text: h ? (fo > 0.3 ? sh(tr) : "?") : sh(tr), class: h ? "bare red" : tr > 4.5 ? "bare on" : "bare" }); c.c.style.opacity = go(at(0.2) + (i + k) * 0.08, 0.3) * (h && t > at("only") && t < at("fill") ? 1 - 0.7 * show("only", "fill-0.2") : 1); }));
  box1.style.opacity = show("dot:ana", "rank-0.3"); box2.style.opacity = show("dot:film", "rank-0.3"); tall.style.opacity = show("rank:tall", "learn-0.3"); wide.style.opacity = show("rank:wide", "learn-0.3"); $("er").textContent = fix(M.e, 2);
  const bn = cells[1][1].r, by = cells[1][2].r; set(bn, { "stroke-width": 5 + 9 * show("fill:like", "fill:love-0.3") }); set(by, { "stroke-width": 5 + 9 * go("fill:love") });
  full.forEach((e, i) => { e.style.opacity = go(at("big") + i * 0.025, 0.2); });
});
''')

# ---------------------------------------------------------------- 16.9
p16("16.9-topic-models-anomaly-detection", small("Topic models and anomaly detection", 116), "topic-0.3",
 d(330,"say","a topic = a bag of words","topic:bag","doc-0.3") + d(330,"say","a story = a mix of topics","doc","back-0.3") + d(560,"eq",f"{RED('70%')} + {BLUE('30%')}","doc:seventy","back-0.3") + d(720,"mid","pick a bag, pull out a word","write:pick","back-0.3")
 + d(330,"say","we only see the words","back","mat-0.3") + d(560,"say","find the bags and the mixes","back:finds","mat-0.3") + d(330,"say","counts ≈ bags × mixes","mat","name-0.3") + d(330,"say","LDA","name","odd-0.3") + d(440,"mid q","latent Dirichlet allocation","name","odd-0.3") + d(600,"say","you name the topics","name:names","odd-0.3")
 + d(330,"say","what does not fit?","odd","server-0.3") + d(330,"say","load and heat of computers","server","point-0.3") + d(330,"say","each number is normal","point:normal","ring-0.3") + d(560,"say",RED("the pair is not"),"point:together","ring-0.3")
 + d(330,"say","rings of equal chance","ring","ring:anomaly-0.3") + d(330,"say",RED("an anomaly"),"ring:anomaly","quiz-0.4") + d(450,"say","<span id='md'></span> spreads away","ring:far","quiz-0.4"),
 [(380,"say","half sport, half money"),(480,"say",RED("goal") + ": 4% of sport")], [(660,"big","2%","answer")],
 "Model what is normal, then see what does not fit", "17.1 Bayesian networks and d-separation", r'''
// A pile of stories.
const O = grp(0.1, "topic-0.3"); range(9).forEach((i) => { const x = 130 + (i % 3) * 300, y = 110 + Math.floor(i / 3) * 300, g = add("g", {}, O); add("rect", { x, y, width: 240, height: 260, rx: 8, fill: "#fbf8f1", stroke: INK, "stroke-width": 5 }, g); range(6).forEach((k) => add("line", { x1: x + 26, x2: x + 214 - ((i * 7 + k * 5) % 4) * 26, y1: y + 48 + k * 34, y2: y + 48 + k * 34, stroke: "#9a968c", "stroke-width": 9, "stroke-linecap": "round" }, g)); });
// Two bags of words and one story.
const G = grp("topic-0.1", "mat-0.3"), bag = (x, col, name, words, from) => { const g = add("g", {}, G); add("path", { d: `M${x + 90} 130h260q-30 40 0 60q90 70 90 160q0 110-110 110h-220q-110 0-110-110q0-90 90-160q30-20 0-60z`, fill: col, "fill-opacity": 0.13, stroke: col, "stroke-width": 7, "stroke-linejoin": "round" }, g); const nm = tx(g, x + 220, 105, name, col === RED ? "red" : "blue"); return { g, nm, w: words.map(([s, dx, dy, z], i) => { const e = tx(g, x + 220 + dx, dy, s, "bare", from + (i < 2 ? ":" + s : ":" + words[1][0] + "+" + (0.4 + i * 0.15).toFixed(2))); e.style.fontSize = z + "px"; e.style.fill = col; return e; }) }; };
const bS = bag(95, RED, "sport", [["goal", -55, 280, 84], ["team", 70, 350, 74], ["match", -75, 415, 48], ["coach", 95, 425, 42]], "topic"), bM = bag(585, BLUE, "money", [["bank", -55, 280, 84], ["price", 70, 350, 74], ["loan", -80, 415, 48], ["tax", 95, 425, 42]], "topic");
const PG = grp("doc-0.1", "mat-0.3"); add("rect", { x: 150, y: 520, width: 820, height: 480, rx: 10, fill: "#fbf8f1", stroke: INK, "stroke-width": 6 }, PG); const story = ["goal", "team", "bank", "match", "goal", "coach", "price", "team", "goal", "bank"], isS = (w) => ["goal", "team", "match", "coach"].includes(w), sw = story.map((w) => { const e = add("text", { class: "bare", "text-anchor": "middle", text: w }, PG); return e; }), slot = (i) => [150 + 820 * [0.17, 0.5, 0.83][i % 3], 660 + Math.floor(i / 3) * 95]; const mixb = [add("rect", { x: 180, y: 548, width: 532, height: 36, rx: 6, fill: RED }, PG), add("rect", { x: 712, y: 548, width: 228, height: 36, rx: 6, fill: BLUE }, PG)];
// Counts as bags times mixes.
const M = grp("mat-0.1", "name-0.3"), BG = [[9, 0], [7, 1], [4, 0], [1, 6], [0, 8], [0, 4]], MX = [[0.9, 0.7, 0.1, 0.5, 0], [0.1, 0.3, 0.9, 0.5, 1]], wl = ["goal", "team", "match", "price", "bank", "loan"], sz = 78, prod = BG.map((r) => MX[0].map((_, k) => r[0] * MX[0][k] + r[1] * MX[1][k])); const heat = (g, x, y, rows, col, max) => rows.forEach((r, i) => r.forEach((v, k) => add("rect", { x: x + k * sz + 3, y: y + i * sz + 3, width: sz - 6, height: sz - 6, rx: 6, fill: typeof col === "function" ? col(i, k) : col, "fill-opacity": (0.08 + (0.9 * v) / max).toFixed(2) }, g)));
heat(M, 210, 330, prod, INK, 9); wl.forEach((w, i) => tx(M, 195, 330 + (i + 0.5) * sz + 14, w, "sm q", null, null, "end")); tx(M, 405, 305, "stories", "sm q"); const M2 = grp("mat:bags", null, M); tx(M2, 655, 585, "≈", "lg"); heat(M2, 715, 330, BG, (i, k) => (k ? BLUE : RED), 9); tx(M2, 793, 305, "bags", "sm q"); const M3 = grp("mat:mixes", null, M); M3.setAttribute("transform", "translate(0 0)"); tx(M3, 895, 585, "×", ""); { const z = 32; MX.forEach((r, i) => r.forEach((v, k) => add("rect", { x: 925 + k * z + 2, y: 535 + i * z + 2, width: z - 4, height: z - 4, rx: 4, fill: i ? BLUE : RED, "fill-opacity": (0.08 + 0.9 * v).toFixed(2) }, M3))); tx(M3, 1000, 510, "mixes", "sm q"); }
// Two lists of words without a name.
const LI = grp("name-0.1", "odd-0.3"); [["goal", "team", "match", "coach"], ["bank", "price", "loan", "tax"]].forEach((ws, c) => { const x = 330 + c * 460, col = c ? BLUE : RED; add("rect", { x: x - 190, y: 330, width: 380, height: 560, rx: 14, fill: col, "fill-opacity": 0.1, stroke: col, "stroke-width": 6 }, LI); tx(LI, x, 275, "topic " + (c + 1), "q", null, "name:names-0.2"); tx(LI, x, 275, c ? "money" : "sport", c ? "lg blue" : "lg red", "name:names"); ws.forEach((w, i) => tx(LI, x, 450 + i * 120, w, "bare", "name:lists")); });
// Load and heat of many computers.
const C = grp("odd-0.1", "quiz-0.4"), P = plane({ x: [0, 100], y: [20, 95], step: [0, 0], box: [150, 90, 875, 830], parent: C }); add("path", { d: "M150 90V920H1025", fill: "none", stroke: INK, "stroke-width": 5 }, C); tx(C, 1015, 995, "load", "q", "server:busy", null, "end"); tx(C, 170, 130, "heat", "q", "server:warm", null, "start");
const mu = [52, 58], Lc = [[15.5, 0], [9.6, 3.6]], comp = dice(90, 26).map((z) => { const p = ap(Lc, z); return [mu[0] + p[0], mu[1] + p[1]]; }), cd = comp.map((p) => dot(C, P.X(p[0]), P.Y(p[1]), 12, BLUE, { "fill-opacity": 0.8 })), bad = [30, 71], z0 = (bad[0] - mu[0]) / Lc[0][0], z1 = (bad[1] - mu[1] - Lc[1][0] * z0) / Lc[1][1], maha = Math.hypot(z0, z1);
const rg = [1, 2, 3].map((r) => stroke(C, GOLD, 7, { d: poly(ringPts.map((v) => { const p = ap(Lc, [r * v[0], r * v[1]]); return [P.X(mu[0] + p[0]), P.Y(mu[1] + p[1])]; }), "Z") })), bx = add("line", { x1: P.X(30), x2: P.X(30), y1: P.Y(71), y2: 920, stroke: RED, "stroke-width": 5, "stroke-dasharray": "10 10" }, C), by = add("line", { x1: 150, x2: P.X(30), y1: P.Y(71), y2: P.Y(71), stroke: RED, "stroke-width": 5, "stroke-dasharray": "10 10" }, C), sd1 = Lc[0][0], sd2 = Math.hypot(...Lc[1]), nx = add("rect", { x: P.X(mu[0] - 2 * sd1), y: 924, width: P.X(4 * sd1) - P.X(0), height: 14, fill: BLUE }, C), ny = add("rect", { x: 130, y: P.Y(mu[1] + 2 * sd2), width: 14, height: P.Y(0) - P.Y(4 * sd2), fill: BLUE }, C), bd = dot(C, P.X(30), P.Y(71), 24, RED);
const Q = grp("quiz-0.2"); add("rect", { x: 150, y: 420, width: 410, height: 200, fill: RED, "fill-opacity": 0.85 }, Q); add("rect", { x: 560, y: 420, width: 410, height: 200, fill: BLUE, "fill-opacity": 0.85 }, Q); tx(Q, 355, 540, "sport", "lg on"); tx(Q, 765, 540, "money", "lg on"); tx(Q, 355, 720, "goal: 4%", "red"); tx(Q, 765, 720, "goal: 0%", "blue"); tx(Q, 560, 880, "½ · 4% + ½ · 0%", "lg", "answer");
lesson((t) => {
  bS.g.style.opacity = go("topic-0.1"); bM.g.style.opacity = go("topic:money"); const un = go("back"), fd = go("back:finds", 1);
  [bS, bM].forEach((b, k) => { b.w.forEach((e) => { if (un > 0) e.style.opacity = 1 - un + fd; }); b.nm.style.opacity = 1 - un; }); mixb.forEach((e, k) => { e.style.opacity = go("doc:" + (k ? "thirty" : "seventy")) * (1 - un + fd); });
  story.forEach((w, i) => { const s = i === 0 ? at("write:pull") : at("write:so") - 0.2 + (i - 1) * 0.28, a = go(s, 0.7), src = isS(w) ? [315, 300] : [805, 300], q = slot(i); set(sw[i], { x: src[0] + (q[0] - src[0]) * a, y: src[1] + (q[1] - src[1]) * a, fill: "", o: a > 0 ? 1 : 0 }); const g = un * (1 - fd); sw[i].style.fill = blend(isS(w) ? RED : BLUE, INK, g); });
  cd.forEach((e, i) => { e.style.opacity = go(at("odd") + i * 0.025, 0.25); }); bd.style.opacity = go("point:this"); bx.style.opacity = show("point:load", "ring-0.2"); nx.style.opacity = show("point:load", "ring-0.2"); by.style.opacity = show("point:heat", "ring-0.2"); ny.style.opacity = show("point:heat", "ring-0.2"); rg.forEach((e, i) => { e.style.opacity = go(at("ring:rings") + i * 0.35, 0.4); }); $("md").textContent = fix(maha, 1);
});
''')
