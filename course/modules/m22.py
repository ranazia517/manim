"""Module 22, Generative models: words and pictures of its fourteen lessons."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from build import *

PML2 = "Kevin Murphy, Probabilistic Machine Learning: Advanced Topics (free): https://probml.github.io/pml-book/book2.html"
CS236 = "Stanford CS236 notes on deep generative models: https://deepgenerativemodels.github.io/notes/"
UDL = "Simon Prince, Understanding Deep Learning (free): https://udlbook.github.io/udlbook/"
ARX = "https://arxiv.org/abs/"
WENG = "Lilian Weng, "
SONG = "Yang Song, Generative Modeling by Estimating Gradients of the Data Distribution: https://yang-song.net/blog/2021/score/"
WIKI = "https://en.wikipedia.org/wiki/"

script("22.1-what-it-means-to-generate", title="What it means to generate", yt="What Does It Mean to Generate? | ML Math 22.1",
 about="A model that draws a new cat has learned where cats live in the space of all pictures. This lesson turns that idea into a heap of sand with a fixed amount, shows how maximum likelihood shapes it, and meets the other school, where a judge replaces the likelihood.",
 learn=["Data as points, and a model as a heap of sand", "Generating as drawing a sample", "Maximum likelihood, with numbers", "Learning against a judge instead", "What each family of models gives up"],
 refs=[CS236, UDL + " (chapter 14)", PML2 + " (chapter 20)", "Goodfellow, Tutorial on Generative Adversarial Networks: " + ARX + "1701.00160"], tags=["generative models", "maximum likelihood", "generative ai math", "sampling"],
 lines=[
 ("cat","This cat does not exist. A computer drew it. What did it have to learn first?",.7,"A cat that does not exist"),
 ("space","Think of every possible picture as one point. Almost all of them are noise. The cats live together, in a few small places.",.9,"Every picture is a point"),
 ("heap","So a generator is a map of these places. Picture it as a heap of sand. High where cats are common, and flat where there are none.",.9,"A heap of sand"),
 ("draw","To generate, draw a point at random, and prefer the high places. You get a new cat, close to the old ones, but not the same.",.9,"Generate is to sample"),
 ("learn","How does it learn the heap? The amount of sand is fixed. So move it to where the data is. That is maximum likelihood.",.9,"Maximum likelihood"),
 ("num","Take two pictures of cats. Model A gives them a half and a tenth. Model B gives three tenths to each. Multiply. Five percent against nine. B wins, because it misses nobody.",1,"Miss nobody"),
 ("judge","There is another way. Forget the numbers. Let the model draw, and let a judge say, real or fake. The model learns to fool the judge.",.9,"Or fool a judge"),
 ("trade","Each way has its price. The first covers everything, and can be blurry. The second is sharp, but may forget some cats.",.9,"Two characters"),
 ("map","The rest of this module is a tour. Every model here finds its own way around one problem. The sand must always add up to one.",.8),
 ("quiz","Your turn. A model gives probability zero to one picture in the data. What is the likelihood of the whole data set?",5,"Your turn"),
 ("answer","Zero. One factor of zero, and the whole product is gone.",.8),
 ("end","Learn where the data lives, then draw from there.",1)])

script("22.2-autoregressive-models", title="Autoregressive models", yt="Autoregressive Models: One Piece at a Time | ML Math 22.2",
 about="Every large language model writes one word at a time. Behind it stands one exact rule of probability: a long joint chance is a product of short questions. This lesson works through the numbers, shows why training is fast and writing is slow, and lets the same idea paint pictures.",
 learn=["The chain rule of probability", "The chance of a sentence, by hand", "Why training runs in parallel but sampling does not", "Pixels one after another", "Where errors come from"],
 refs=[UDL + " (chapter 12)", CS236 + "autoregressive/", "van den Oord and others, Pixel Recurrent Neural Networks: " + ARX + "1601.06759", "Vaswani and others, Attention Is All You Need: " + ARX + "1706.03762"], tags=["autoregressive models", "chain rule of probability", "language models", "pixelcnn"],
 lines=[
 ("say","The cat sat on the. You already know what may come next. Can this alone write a whole book?",.7,"What comes next?"),
 ("chain","A sentence is one of billions. You cannot make a list of them all. But you can ask one small question after another.",.9,"Small questions"),
 ("num","How likely is, the cat sat? Start with, the. Twenty percent. After the, cat. Ten percent. After the cat, sat. Fifty percent. Multiply, and you get one percent.",.9,"The chance of a sentence"),
 ("exact","This is not a trick. The chain rule says it is always exact, and it always adds up to one. No total to compute.",.9,"Always exact"),
 ("write","To write, ask for the next word, roll the dice, and add the word to the end. Then ask again. That is how a language model writes.",1,"Roll, add, repeat"),
 ("train","Training is quick. The whole text is known, so you can ask all the questions at once. You only have to hide what comes later.",.9,"Training: all at once"),
 ("slow","Writing is slow. Each word has to wait for the one before. A thousand words take a thousand rounds.",.9,"Writing: one by one"),
 ("pixel","Pictures work in the same way. Paint one pixel, look at everything so far, and paint the next. Row by row.",1,"Pictures too"),
 ("err","There is one weakness. A mistake stays in the text, and all the later words build on it.",.8,"No way back"),
 ("quiz","Your turn. The first letter has a chance of one half. After it, the second one has a chance of four tenths. How likely are both together?",4.5,"Your turn"),
 ("answer","One half times four tenths. Two tenths, or twenty percent.",.8),
 ("end","One long question becomes many short ones.",1)])

script("22.3-variational-autoencoders", title="Variational autoencoders and the reparameterisation trick", yt="Variational Autoencoders and the Reparameterisation Trick | ML Math 22.3",
 about="Squeeze a picture into two numbers, then paint it again from those two numbers. Do it with little clouds instead of points, and you can walk between pictures and invent new ones. The hard part is learning through a roll of the dice, and one small trick solves it.",
 learn=["Encoder, code and decoder", "Why the code must be a cloud, not a point", "The two parts of the loss", "Why you cannot send a gradient through a dice roll", "The reparameterisation trick"],
 refs=["Kingma and Welling, Auto-Encoding Variational Bayes: " + ARX + "1312.6114", "Kingma and Welling, An Introduction to Variational Autoencoders: " + ARX + "1906.02691", UDL + " (chapter 17)", CS236 + "vae/"], tags=["variational autoencoder", "vae", "reparameterization trick", "latent space"],
 lines=[
 ("code","Describe a face with only two numbers. Then let somebody draw it again from those numbers. Could that work?",.7,"A face in two numbers"),
 ("auto","One network squeezes the picture into a code. Another one paints it again. If the copy is good, the code has kept what matters.",.9,"Encoder and decoder"),
 ("gap","Now pick a random code, to get a new face. But most codes were never used. You land in a gap, and get nonsense.",.9,"Gaps in the map"),
 ("cloud","So don't use points. Let the encoder give a small cloud, with a centre and a width. Now everything near the centre must give a good picture too.",.9,"Clouds, not points"),
 ("pull","And pull all the clouds towards one common bell. They overlap, and the gaps close. That is a variational autoencoder.",.9,"Pull them together"),
 ("loss","So the loss has two parts. Paint a good copy, and stay close to the bell. Together, they are the ELBO, from module seventeen.",.9,"Two parts of the loss"),
 ("dice","But there is a problem. The code is drawn at random. How would you move a dice roll a little to the left? The gradient stops here.",.9,"A dice roll in the way"),
 ("trick","The trick is to move the dice aside. Roll a standard number first. Then multiply by the width, and add the centre. The result is the same. But now the centre and the width can learn.",1,"The trick"),
 ("walk","Now you can walk. From one face to another, every step on the way is a face as well.",.9,"Walk between faces"),
 ("quiz","Your turn. The centre is three, and the width is two. The dice give minus one. What is the code?",4.5,"Your turn"),
 ("answer","Three, plus two times minus one. One.",.8),
 ("end","Keep the dice outside, and learning can pass through.",1)])

script("22.4-vector-quantisation", title="Vector quantisation and discrete latents", yt="Vector Quantisation and Gumbel-Softmax, Visually | ML Math 22.4",
 about="A painter with only eight tubes of colour picks the nearest one each time. A VQ model does that with small pieces of a picture, and turns the picture into a short list of code numbers that a language model can write. This lesson counts the bits, and shows two ways to learn through a choice.",
 learn=["A codebook, and the nearest entry", "How much smaller the picture gets, in bits", "The straight-through trick", "Choosing at random with Gumbel noise", "Gumbel-softmax: a soft choice that can learn"],
 refs=["van den Oord and others, Neural Discrete Representation Learning: " + ARX + "1711.00937", "Jang, Gu and Poole, Categorical Reparameterization with Gumbel-Softmax: " + ARX + "1611.01144", "Maddison, Mnih and Teh, The Concrete Distribution: " + ARX + "1611.00712", PML2 + " (chapter 21)"], tags=["vq-vae", "vector quantization", "gumbel softmax", "discrete latents"],
 lines=[
 ("tubes","A painter has only eight tubes of colour. For every spot, she takes the nearest one. Would you still know the picture?",.7,"Eight colours"),
 ("book","A network can do the same with pieces of a picture. It keeps a list of typical pieces. This is the codebook. Every piece is replaced by the nearest entry.",.9,"The codebook"),
 ("list","Now the picture is a list of numbers. Entry five, entry two, entry five again. And a list is something that a language model can write.",.9,"A picture as a list"),
 ("bits","How small is it? Take a grid of thirty two by thirty two pieces, and about a thousand entries. That is ten bits for each piece. Around a hundred and fifty times smaller than the picture.",1,"Count the bits"),
 ("jump","But how can it learn? The nearest entry is a jump. Move a little, and nothing changes. So the slope is zero.",.9,"A choice has no slope"),
 ("straight","The usual answer is a bit bold. Forward, take the nearest entry. Backward, act as if nothing had happened, and send the gradient straight through.",1,"Straight through"),
 ("move","At the same time, each entry moves to the middle of the pieces that chose it.",.9),
 ("gumbel","Sometimes you want a random choice instead. Take the log of each chance, add a special noise, and pick the largest. Every option wins exactly as often as it should.",1,"The Gumbel trick"),
 ("soft","Then soften it. Replace pick the largest with a softmax. At a high temperature, it blends. At a low one, it chooses. And now it has a slope.",.9,"Gumbel-softmax"),
 ("quiz","Your turn. A codebook has two hundred and fifty six entries. How many bits does each piece need?",4.5,"Your turn"),
 ("answer","Eight. Two to the power of eight is two hundred and fifty six.",.8),
 ("end","A short list of good pieces can say almost everything.",1)])

script("22.5-normalising-flows", title="Normalising flows", yt="Normalising Flows, Visually | ML Math 22.5",
 about="Start with a plain bell of sand and stretch, squeeze and bend the table under it until it has the shape of your data. Nothing gets lost, so you can always say how high the sand is. This lesson does the bookkeeping with exact numbers, and shows the layer that makes it cheap.",
 learn=["Stretch the space, and the density goes down", "The change of variables formula", "Many simple steps make a complex shape", "The coupling layer", "What flows are good at, and what they cost"],
 refs=["Papamakarios and others, Normalizing Flows for Probabilistic Modeling and Inference: " + ARX + "1912.02762", "Dinh, Sohl-Dickstein and Bengio, Density Estimation using Real NVP: " + ARX + "1605.08803", CS236 + "flow/", UDL + " (chapter 16)"], tags=["normalizing flows", "change of variables", "real nvp", "jacobian determinant"],
 lines=[
 ("sheet","Take a rubber sheet with sand on it. Stretch it here, and squeeze it there. Can you turn a plain bell into any shape?",.7,"Sand on rubber"),
 ("half","Start with one direction. Stretch the sheet to twice its width. The sand spreads out, so it is only half as high. The amount stays the same.",.9,"Twice as wide, half as high"),
 ("rule","That is the whole rule. New height is old height, divided by the stretch.",.9,"The rule"),
 ("two","In two dimensions, a small square becomes a small tilted tile. Now divide by how much its area has grown. That number is the determinant.",.9,"In two dimensions"),
 ("flow","One simple step is not enough. So do many, one after another. The bell bends, and splits, and takes the shape of the data. This is a normalising flow.",1,"Many simple steps"),
 ("back","Every step can be undone. Forward, you turn noise into a sample. Backward, you take a real picture, and read off its exact probability.",.9,"Forward and back"),
 ("cost","But in many dimensions, a determinant is slow to compute. And undoing a step can be hard.",.8,"The cost"),
 ("couple","So use a clever layer. Split the numbers into two halves. Keep the first. Shift and stretch the second, by amounts that depend on the first. Easy to undo, and the determinant is only a product.",1,"The coupling layer"),
 ("price","There is a price. Nothing may be thrown away. So the code is as large as the picture.",.8,"The price"),
 ("quiz","Your turn. The sand has a height of zero point eight. You stretch the sheet to four times its width. How high is it now?",4.5,"Your turn"),
 ("answer","Zero point eight, divided by four. Zero point two.",.8),
 ("end","Bend the space, and keep count of the sand.",1)])

script("22.6-gans", title="GANs and Wasserstein GANs", yt="GANs and Wasserstein GANs, Visually | ML Math 22.6",
 about="A forger paints, a detective judges, and both get better. This lesson follows the game to its end, shows why it so often breaks down, and explains the repair: measure how far the sand has to be carried, not only whether two heaps overlap.",
 learn=["The game between generator and discriminator", "What the perfect detective says", "Why the gradient can vanish", "Earth mover distance", "Mode collapse"],
 refs=["Goodfellow and others, Generative Adversarial Networks: " + ARX + "1406.2661", "Arjovsky, Chintala and Bottou, Wasserstein GAN: " + ARX + "1701.07875", "Gulrajani and others, Improved Training of Wasserstein GANs: " + ARX + "1704.00028", UDL + " (chapter 15)"], tags=["gan", "wasserstein gan", "earth mover distance", "mode collapse"],
 lines=[
 ("forger","A forger paints fake pictures. A detective has to find them. What happens if both keep learning?",.7,"Forger and detective"),
 ("game","The forger never sees a real picture. The only hint is the detective's verdict. This pair of networks is called a GAN.",.9,"The game"),
 ("best","What does a perfect detective say? At each point, compare the two heaps. Three parts real, and one part fake, means a chance of three in four that it is real.",.9,"The perfect detective"),
 ("half","The forger moves its heap, until it lies exactly on the real one. Now the detective can only say, fifty fifty. The game is over.",1,"The end of the game"),
 ("break","That is the theory. In practice, the heaps may not touch at first. Then the detective is always right. The verdict is flat, and the forger learns nothing.",.9,"When the heaps don't touch"),
 ("earth","So ask a better question. How much work is it to carry one heap over to the other? This is the earth mover, or Wasserstein, distance.",.9,"Carry the sand"),
 ("slope","If the heap comes closer, the work goes down. Always. So there is a slope to follow, even from far away.",.9,"A slope everywhere"),
 ("critic","A network can estimate it. This critic gives a score, not a verdict. The only rule is that its score must never be too steep.",.9,"The critic"),
 ("mode","One danger stays. The forger finds one picture that works, and paints only that. This is called mode collapse.",.9,"Mode collapse"),
 ("quiz","Your turn. Two heaps have the same shape. One lies three metres to the right of the other. What is the earth mover distance?",4.5,"Your turn"),
 ("answer","Every grain travels three metres. So the distance is three.",.8),
 ("end","Ask how far, not only whether.",1)])

script("22.7-score-matching", title="Energy-based models and score matching", yt="Energy-Based Models and Score Matching | ML Math 22.7",
 about="Give every picture an energy, low for good ones. The hard part is the total, which nobody can add up. Then look at the slope instead of the height, and the total simply disappears. This is the idea behind modern image generators.",
 learn=["Energy: low means likely", "Why the total Z is out of reach", "The score, and why Z drops out", "Denoising score matching", "Why several noise levels are needed"],
 refs=[SONG, "Hyvärinen, Estimation of Non-Normalized Statistical Models by Score Matching: https://jmlr.org/papers/v6/hyvarinen05a.html", "Song and Ermon, Generative Modeling by Estimating Gradients: " + ARX + "1907.05600", "Song and Kingma, How to Train Your Energy-Based Models: " + ARX + "2101.03288"], tags=["energy based models", "score matching", "denoising score matching", "score function"],
 lines=[
 ("land","Think of a landscape. Good pictures lie in the valleys, and bad ones up on the hills. Can you use it to make new pictures?",.7,"A landscape of pictures"),
 ("energy","The height is called the energy. A low energy means a likely picture. The rule is e to the minus energy.",.9,"Energy"),
 ("total","But a probability has to add up to one. So you must divide by the total over all possible pictures. And that is hopeless.",.9,"The hopeless total"),
 ("slope","Here is the way out. Don't ask how high you are. Ask which way is up. Take the log, and then the slope. The total is only a constant, and a constant has no slope.",1,"Ask for the slope"),
 ("score","What is left is called the score. At every point, it is an arrow towards more likely places.",.9,"The score"),
 ("how","How can a network learn these arrows, when nobody knows the true ones? Take a real picture, and add some noise. The way back to the picture is the arrow that you want.",1,"Learn by denoising"),
 ("avg","Many pictures could have led to the same noisy point. The network learns the average of all the ways back. And that average is exactly the score of the noisy data.",.9),
 ("far","Far from the data, a little noise never gets there. So the arrows are wrong. Use many levels of noise, from large to small.",.9,"Many levels of noise"),
 ("use","Then start anywhere, follow the arrows, and add a bit of noise at each step. You arrive at a new picture.",.9,"Follow the arrows"),
 ("quiz","Your turn. Take a standard bell. The log of it is minus x squared over two. What is the score at x equals two?",5,"Your turn"),
 ("answer","The slope is minus x. So minus two. It points back to the middle.",.8),
 ("end","Forget the height. Learn which way is up.",1)])

script("22.8-differential-equations", title="Differential equations for ML", yt="Differential Equations for Machine Learning | ML Math 22.8",
 about="A cup of coffee cools quickly at first, then slowly. One short rule about the change tells the whole story. This lesson follows the rule in steps, sees what goes wrong when the steps are too big, and ends with networks that are differential equations themselves.",
 learn=["A rule for the change, not for the value", "Euler steps, by hand", "Why big steps can blow up", "Better solvers", "Residual networks and neural ODEs"],
 refs=["Chen and others, Neural Ordinary Differential Equations: " + ARX + "1806.07366", "3Blue1Brown, Differential Equations: https://www.3blue1brown.com/topics/differential-equations", "Paul's Online Notes, Differential Equations: https://tutorial.math.lamar.edu/Classes/DE/DE.aspx", PML2], tags=["differential equations", "euler method", "neural ode", "runge kutta"],
 lines=[
 ("cup","Your coffee is ninety degrees hot, and the room has twenty. How warm is it in ten minutes?",.7,"A cup of coffee"),
 ("rule","You don't know the answer, but you know a rule. In every minute, it loses about a tenth of the gap to the room. This is a differential equation. It tells you the change, not the value.",.9,"A rule for the change"),
 ("field","So at every point there is a small arrow. Start somewhere, and follow the arrows. That path is the solution.",.9,"Follow the arrows"),
 ("euler","A computer takes steps. The gap is seventy degrees. One minute later, sixty three. Then about fifty seven. This is the Euler method.",.9,"Euler steps"),
 ("exact","The true curve bends all the time, and the step is straight. So there is a small error. With smaller steps, it gets smaller.",.9),
 ("blow","And with big steps? Take thirty minutes at once. The coffee would lose three times its gap, and end up at minus a hundred and twenty degrees.",.9,"Steps that are too big"),
 ("rk","Better solvers look before they jump. They try the slope at a few places in between, and mix them. With the same work, the error is far smaller.",.9,"Look before you jump"),
 ("res","Now look at a residual network. Each layer adds a small change to its input. That is one Euler step.",.9,"A network is a solver"),
 ("node","So let the number of layers go to infinity. The network gives the arrow, and a solver finds the path. This is a neural ODE.",.9,"Neural ODEs"),
 ("quiz","Your turn. You start at one, and the slope always equals the value. Take one Euler step of size one. Where are you?",5,"Your turn"),
 ("answer","One plus one. Two. The true answer is e, about two point seven.",.8),
 ("end","Know the change, and follow it step by step.",1)])

script("22.9-stochastic-calculus", title="Stochastic calculus", yt="Stochastic Calculus for Machine Learning, Visually | ML Math 22.9",
 about="A grain of pollen shakes in water, and nobody can predict its path. The cloud of a thousand grains is easy to predict. This lesson explains random motion with drift and noise, the odd extra term in Itô's lemma, and the equation that moves the whole cloud.",
 learn=["Brownian motion and the square root of time", "Drift plus noise: an SDE", "Itô's lemma, and why there is an extra term", "The Fokker-Planck equation as moving sand", "Why this matters for diffusion models"],
 refs=["Särkkä and Solin, Applied Stochastic Differential Equations (free): https://users.aalto.fi/~asolin/sde-book/sde-book.pdf", "Itô's lemma, overview: " + WIKI + "It%C3%B4%27s_lemma", "Fokker-Planck equation, overview: " + WIKI + "Fokker%E2%80%93Planck_equation", PML2], tags=["stochastic calculus", "ito lemma", "brownian motion", "fokker planck"],
 lines=[
 ("pollen","A grain of pollen shakes in water. It gets a random kick at every moment. Where will it be in an hour?",.7,"A grain of pollen"),
 ("root","Nobody knows. But let a thousand grains go. After four times as long, the cloud is only twice as wide. The width grows with the square root of time.",.9,"The square root of time"),
 ("sde","Now add a wind. In each short moment, a grain moves a little with the wind, and gets a random kick. Drift plus noise. That is a stochastic differential equation.",.9,"Drift plus noise"),
 ("small","But be careful with the kicks. In a tiny time step, the wind is tiny. The kick is about the square root of that step, and so it is much larger.",.9,"Kicks are bigger than steps"),
 ("ito","So squares do not vanish. The square of a kick is, on average, the time step itself. Normal calculus throws squares away. Here, you must keep them.",1,"Keep the squares"),
 ("lemma","Here is an example. The position is zero on average. But the squared position grows. After three seconds, it is three. That extra growth is Itô's lemma.",1,"Itô's lemma"),
 ("cloud","One path is wild. The cloud is calm. The wind carries it, and the noise spreads it out. The Fokker Planck equation describes this flow of sand.",.9,"The calm cloud"),
 ("pull","If the wind always blows towards the middle, the two forces find a balance. The cloud settles into a bell, and stays there.",.9,"A balance"),
 ("ml","That is how diffusion models turn any picture into pure noise. And the same equation tells them how to go back.",.8,"Why ML cares"),
 ("quiz","Your turn. After one hour, the cloud is one metre wide. How wide is it after nine hours?",4.5,"Your turn"),
 ("answer","The square root of nine. Three metres.",.8),
 ("end","One path is wild, but the cloud is calm.",1)])

script("22.10-diffusion-models", title="Diffusion models", yt="Diffusion Models, Visually | ML Math 22.10",
 about="Add a little noise to a picture, again and again, until nothing is left. Then teach a network to go back one small step. Start from pure noise, take many small steps, and a new picture appears. This lesson shows the exact recipe, with numbers.",
 learn=["Forward: mixing a picture with noise", "Why you can jump to any step at once", "Training: guess the noise", "Reverse: many small steps back", "Why small steps are easy"],
 refs=["Ho, Jain and Abbeel, Denoising Diffusion Probabilistic Models: " + ARX + "2006.11239", WENG + "What are Diffusion Models?: https://lilianweng.github.io/posts/2021-07-11-diffusion-models/", UDL + " (chapter 18)", "Luo, Understanding Diffusion Models: A Unified Perspective: " + ARX + "2208.11970"], tags=["diffusion models", "ddpm", "denoising", "generative ai"],
 lines=[
 ("ink","A drop of ink spreads in a glass of water. You cannot turn it back. Or can you?",.7,"A drop of ink"),
 ("forward","Do the same to a picture. Add a little noise. Then a little more. After many steps, there is only noise.",.9,"Forward: add noise"),
 ("mix","Here is the recipe. Take zero point eight of the picture, and zero point six of the noise. The squares add up to one. So the size stays the same.",.9,"The recipe"),
 ("jump","And there is a shortcut. You don't need all the small steps. One mix takes you directly to any level.",.8,"A shortcut"),
 ("train","Now train a network. Give it the noisy picture, and ask, which noise did I add? The error is just a squared difference. That is all.",1,"Training: guess the noise"),
 ("back","To make a new picture, start with pure noise. Guess the noise, and take away a small part of it. Add a pinch of fresh noise. Then repeat.",1,"Reverse: small steps back"),
 ("coarse","First the large shapes appear. Then the details. And at the end, there is a picture that nobody has ever seen.",1),
 ("why","Why so many steps? From pure noise, the best guess in one step is a blurry average of everything. A small step back is much easier to learn.",.9,"Why many small steps"),
 ("latent","Many image generators do all this on a small code instead of on the pixels. That is much faster.",.8,"On codes, not pixels"),
 ("quiz","Your turn. You keep zero point six of the picture. How much noise do you add, if the squares must add up to one?",5,"Your turn"),
 ("answer","Zero point three six plus zero point six four is one. So zero point eight.",.8),
 ("end","Learn one small step back, and walk all the way home.",1)])

script("22.11-score-sde-and-probability-flow", title="The score SDE view and the probability flow ODE", yt="The Score SDE and the Probability Flow ODE | ML Math 22.11",
 about="Make the steps of a diffusion model endlessly small, and you get a flowing cloud. The cloud can run backwards if you know one thing, the score. And there are two ways back: one with dice, and one without. This lesson shows both.",
 learn=["Diffusion in continuous time", "Reversing time needs only the score", "The probability flow ODE", "Same clouds, different paths", "What you gain without dice"],
 refs=["Song and others, Score-Based Generative Modeling through SDEs: " + ARX + "2011.13456", SONG, "Song, Meng and Ermon, Denoising Diffusion Implicit Models: " + ARX + "2010.02502", "Karras and others, Elucidating the Design Space of Diffusion-Based Generative Models: " + ARX + "2206.00364"], tags=["score sde", "probability flow ode", "ddim", "diffusion models"],
 lines=[
 ("film","Record a cloud of points, while noise pulls it apart. Then play the film backwards. What pushes the points back?",.7,"A film played backwards"),
 ("cont","Let the noise steps get smaller and smaller. In the end, you have a smooth process. A little drift, and a little noise, at every moment.",.9,"Endlessly small steps"),
 ("back","There is a beautiful result about such processes. They can run backwards. And you need only one thing for it. The score, at every time. The arrow towards more likely places.",.9,"The way back"),
 ("learn","And that arrow is just what a network learns, when it removes noise. So the network can turn the film around.",.9),
 ("sde","This is the way back with dice. Follow the arrows, and add fresh noise. Start twice at the same point, and you end up at two different pictures.",.9,"Back with dice"),
 ("ode","But there is a second way. Use half of the arrow, and no dice at all. This is the probability flow ODE.",.9,"Back without dice"),
 ("same","The paths look very different. Some are wild, and some are smooth. But the clouds are the same, at every single moment.",1,"Same clouds"),
 ("gain","Smooth paths have advantages. A solver can take large steps. So you need twenty steps instead of a thousand.",.9,"Fewer steps"),
 ("pair","And each picture belongs to exactly one point of noise. Move the noise a little, and the picture changes a little.",.9,"One noise, one picture"),
 ("quiz","Your turn. You run the version without dice twice, from the same noise. Do you get the same picture, or two different ones?",4.5,"Your turn"),
 ("answer","The same one. Without dice, the start decides everything.",.8),
 ("end","The score runs the film backwards, with dice or without.",1)])

script("22.12-guidance-and-conditioning", title="Guidance and conditioning", yt="Guidance: How a Prompt Steers a Diffusion Model | ML Math 22.12",
 about="How does a sentence steer a picture that starts as pure noise? At each step the network makes two guesses, one with your words and one without. Then it walks further in the direction of the difference. That is guidance, and this lesson does it with numbers.",
 learn=["Conditioning: giving the network your words", "Bayes' rule for arrows", "Classifier-free guidance, by hand", "What the guidance scale changes", "Steering with sketches and other hints"],
 refs=["Ho and Salimans, Classifier-Free Diffusion Guidance: " + ARX + "2207.12598", "Dhariwal and Nichol, Diffusion Models Beat GANs on Image Synthesis: " + ARX + "2105.05233", "Dieleman, Guidance: a cheat code for diffusion models: https://sander.ai/2022/05/26/guidance.html", "Zhang and others, Adding Conditional Control to Text-to-Image Diffusion Models: " + ARX + "2302.05543"], tags=["classifier free guidance", "guidance scale", "text to image", "conditioning"],
 lines=[
 ("want","You don't want any picture. You want a cat with a hat. How do you tell the noise?",.7,"A cat with a hat"),
 ("cond","First, give the network your words, as an extra input. Then its arrow points to pictures that fit the words.",.9,"Conditioning"),
 ("weak","But this is often too weak. You get a cat, and the hat is missing. The model listens, but not very well.",.8,"It listens, but not well"),
 ("bayes","Bayes' rule can help. The arrow with the words is the plain arrow, plus one more. That extra arrow says, make the words fit better.",.9,"One extra arrow"),
 ("push","So make the extra arrow longer. Multiply it by two, or by five. This is called guidance.",.9,"Make it longer"),
 ("free","And you need no second network. During training, simply leave out the words now and then. So the same network can give both arrows. With the words, and without.",.9,"Classifier-free guidance"),
 ("num","Now with numbers. Without the words, it says two. With them, three. The difference is one. With a scale of five, take two, plus five times one. Seven.",1,"With numbers"),
 ("trade","A small scale gives variety. A large one follows your words. But if you push too hard, all pictures look alike, and the colours burn.",1,"Variety or obedience"),
 ("other","The hint does not have to be text. It can be a sketch, a pose, or another picture.",.8,"Other hints"),
 ("quiz","Your turn. Without the words, one. With the words, three. The scale is three. What is the guided value?",5,"Your turn"),
 ("answer","One, plus three times two. Seven.",.8),
 ("end","Take the difference your words make, and push it further.",1)])

script("22.13-flow-matching", title="Flow matching", yt="Flow Matching, Visually | ML Math 22.13",
 about="Draw a straight line from a point of noise to a picture. Teach a network the speed along that line. Do it for many pairs, and you have a generator that is simpler than diffusion and needs only a few steps. This lesson builds it from scratch.",
 learn=["Straight lines from noise to data", "What the network has to guess", "Why the average speed is the right one", "Why the real paths never cross", "Straighter paths, fewer steps"],
 refs=["Lipman and others, Flow Matching for Generative Modeling: " + ARX + "2210.02747", "Liu, Gong and Liu, Flow Straight and Fast: " + ARX + "2209.03003", "Lipman and others, Flow Matching Guide and Code: " + ARX + "2412.06264", "Esser and others, Scaling Rectified Flow Transformers: " + ARX + "2403.03206"], tags=["flow matching", "rectified flow", "generative models", "neural ode"],
 lines=[
 ("line","Here is a point of noise, and here is a picture. What is the simplest way from one to the other? A straight line.",.7,"A straight line"),
 ("half","At time zero, you are at the noise. At time one, at the picture. In between, you mix the two. And the speed is just the picture, minus the noise.",.9,"Mix the two"),
 ("train","So the training is easy. Pick a noise, a picture, and a time. Go to that point on the line, and let the network guess the speed. That is flow matching.",1,"Guess the speed"),
 ("cross","But wait. Many lines cross at the same point. Some go up, and some go down. What should the network say?",.9,"Lines that cross"),
 ("mean","The average. And this is the beautiful part. If every point moves with the average speed, the whole cloud still arrives in the right shape.",.9,"The average is right"),
 ("bend","The real paths never cross. They bend, and turn away before they meet.",.9,"Paths that never cross"),
 ("gen","To make something new, start with noise, ask for the speed, and take a step. Then ask again. It is a differential equation, without any dice.",.9,"Generate"),
 ("few","The straighter the paths, the larger the steps. If a path were perfectly straight, one single step would be enough.",.9,"Straight means fast"),
 ("ml","Many newer models for pictures, video, and sound are trained in this way.",.7,"Where it is used"),
 ("quiz","Your turn. The noise is at two, and the picture is at ten. Where are you after a quarter of the time?",4.5,"Your turn"),
 ("answer","The way is eight long, and a quarter of it is two. So you are at four.",.8),
 ("end","Learn the speed, and follow it from noise to data.",1)])

script("22.14-judging-a-generator", title="Judging a generator", yt="How to Judge a Generative Model: FID, Precision, Recall | ML Math 22.14",
 about="One model draws beautiful dogs and nothing else. Another draws every animal, a little blurred. Which one is better? This lesson works out FID by hand, shows how likelihood can mislead you, and separates quality from variety.",
 learn=["Why there is no single right answer", "FID, computed by hand", "Precision and recall for generators", "How a high likelihood can go with bad samples", "Copies, and why people still have to look"],
 refs=["Heusel and others, GANs Trained by a Two Time-Scale Update Rule (FID): " + ARX + "1706.08500", "Kynkäänniemi and others, Improved Precision and Recall Metric: " + ARX + "1904.06991", "Theis, van den Oord and Bethge, A Note on the Evaluation of Generative Models: " + ARX + "1511.01844", PML2 + " (chapter 20)"], tags=["fid score", "generative model evaluation", "precision and recall", "likelihood"],
 lines=[
 ("two","One model draws perfect dogs, and nothing else. Another draws every animal, but a little blurred. Which one is better?",.7,"Dogs or a whole zoo?"),
 ("hard","There is no right answer to compare with. The pictures are new. So you have to compare two whole crowds.",.8,"Compare two crowds"),
 ("feat","First, turn each picture into numbers, with a trained network. Then fit a bell to the real ones, and another bell to the fakes.",.9,"Two bells"),
 ("fid","FID is the distance between the two bells. Say the real one has a centre of five, and a width of two. The fake one, eight and one. Three squared, plus one squared. Ten. Lower is better.",1,"FID by hand"),
 ("one","But one number hides the reason. Are the pictures bad? Or is something missing?",.7,"What one number hides"),
 ("prec","So ask two questions. How many of the fakes look real? That is precision. And how many of the real ones could the model have made? That is recall.",1,"Precision and recall"),
 ("dogs","The model with the dogs has a high precision, and a low recall. The blurred zoo has it the other way round.",.9),
 ("like","And the likelihood? It can fool you. Take a good model, and let it draw pure noise, ninety nine times in a hundred. The log likelihood drops by less than five. In a large picture, nobody would notice.",1,"Likelihood can mislead"),
 ("copy","And watch out for copies. A model that only repeats its training pictures gets a wonderful score.",.8,"Copies"),
 ("quiz","Your turn. The real world has ten kinds of animals, all equally common. A model draws only perfect dogs. What are its precision and its recall?",5.5,"Your turn"),
 ("answer","All its pictures are good. So one hundred percent. But it covers only one kind of ten. So ten percent.",.8),
 ("end","Ask how good, ask how varied, and then look for yourself.",1)])
