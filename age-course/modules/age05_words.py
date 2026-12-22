"""Age 5, Starting school: the words and sounds of its 26 lessons."""
from functools import partial

from kidkit import script as _script

script = partial(_script, speed=0.84, slower=1.25)
T = ["age 5", "5 year olds"]
N = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split()
UP = [n.capitalize() + "." for n in N]

script("5.1-tens-and-ones", "Tens and ones", "Bundles of Ten! Tens and Ones | Age 5 Math",
 "Fourteen loose sticks are hard to count. Tie ten of them in a bundle, and the number is easy to see.",
 "count out some straws or pencils. Put a rubber band round every ten, then say the number: how many tens, and how many ones?",
 ["Ten ones make one ten", "Counting in tens and ones", "The first digit of a two-digit number says how many tens"],
 [("mess", "Look at all these sticks! How many are there?", 1.8), ("hard", "They are all mixed up. It is hard to tell.", 1), ("idea", "Sami has an idea. He will count ten, and tie them together.", 1), *[(f"a{i}", UP[i], .25) for i in range(1, 11)], ("tie", "Tie them up! Ten ones make one ten.", 1.4),
  ("left", "How many sticks are left over?", 2.2), ("four", "Four. So we have one ten, and four ones.", 1.3), ("fourteen", "One ten and four ones is fourteen.", 1.4), ("write", "We write a one, for one ten. Then a four, for four ones.", 1.6),
  ("more", "Here are more sticks. Noor ties up a bundle. And another bundle!", 1.6), ("tens", "How many tens can you see?", 2.2), ("two", "Two tens. And three ones left over.", 1.3), ("tt", "Two tens and three ones is twenty three.", 1.5),
  ("pip", "Pip: I have three bundles, and no loose ones!", 1.2), ("ask", "Three tens, and zero ones. What number is that?", 2.8), ("thirty", "Thirty! The zero says there are no loose ones.", 1.5),
  ("why", "Bundles of ten make big numbers easy to count.", 1), ("you", "Now you. Show me one ten with your fingers. How many hands did you need?", 2.6), ("bye", "Two hands! Well done. Bye-bye!", .7)],
 [*[(f"a{i}", "tick") for i in range(1, 11)], ("tie", "slide", .5), ("tie:ten", "ding"), ("four", "ding", .7), ("fourteen", "yay"), ("write:one", "tick"), ("write:four", "tick"), ("more:bundle", "slide", .4), ("more:bundle#2", "slide", .4), ("two", "ding"), ("pip", "boing", .5), ("thirty", "yay"), ("bye", "yay")], ["tens and ones", "place value for kids"] + T)

script("5.2-counting-to-one-hundred", "Counting to one hundred", "Count to 100! | Age 5 Math",
 "A hundred square fills up, row by row. Once you see the pattern, you can count all the way to one hundred.",
 "count in tens while you jump: ten, twenty, thirty. Then pick a number and say the next three.",
 ["Every row of the square has ten numbers", "The same ones pattern comes back in each row", "Counting in tens to one hundred"],
 [("sq", "This is a hundred square. It is empty now. Let's fill it!", 1), ("r1", "One, two, three, four, five, six, seven, eight, nine, ten.", 1), ("row", "That is one row. One row has ten numbers.", 1.2), ("r2", "Eleven, twelve, thirteen, fourteen, fifteen, sixteen, seventeen, eighteen, nineteen, twenty.", 1),
  ("next", "What comes after twenty?", 2.2), ("t1", "Twenty one, twenty two, twenty three.", .9), ("pat", "Can you hear it? One, two, three comes back again.", 1.4), ("fast", "Now watch the rows fill, all the way down!", 3.2), ("hun", "One hundred!", 1.4),
  ("col", "Look at the last numbers in each row. Let's read them together.", .9), *[(f"c{i}", w, .5) for i, w in enumerate(["Ten.", "Twenty.", "Thirty.", "Forty.", "Fifty.", "Sixty.", "Seventy.", "Eighty.", "Ninety.", "One hundred!"], 1)],
  ("wow", "That is counting in tens. It is a fast way to one hundred.", 1.2), ("pip", "Pip: Twenty eight, twenty nine, twenty ten!", 1), ("oops", "Not quite, Pip! What comes after twenty nine?", 2.6), ("th", "Thirty! A new row, and a new ten.", 1.4),
  ("hide", "One number is hiding. Forty four, forty five, then what?", 3), ("fs", "Forty six! You found it.", 1.2), ("you", "Now you. Start at thirty six. Count on three more numbers.", 3.6), ("yes", "Thirty seven, thirty eight, thirty nine! Bye-bye!", .8)],
 [("r1", "slide", .3), ("row", "ding"), ("r2", "slide", .3), ("fast.end", "whoosh"), ("hun", "yay"), *[(f"c{i}", "tick") for i in range(1, 11)], ("oops", "oops"), ("th", "ding"), ("fs", "ding"), ("yes", "yay")], ["count to 100", "hundred square"] + T)

script("5.3-the-number-line", "The number line", "Jump on the Number Line | Age 5 Math",
 "A frog hops along a line of numbers. Numbers get bigger as it goes to the right, and smaller as it goes back.",
 "write the numbers zero to ten on a strip of paper and move a toy along it. Ask which of two numbers is bigger, and look.",
 ["Numbers sit in order on a line", "Bigger numbers are further to the right", "Finding the number in between"],
 [("line", "This is a number line. It starts at zero.", 1), ("same", "The numbers go in order, and every step is the same size.", 1.3), ("frog", "Here is a frog. She sits on zero.", 1), ("hop", "Hop, hop, hop! Where is she now?", 2.2), ("three", "She is on three. Three hops from zero.", 1.3),
  ("on", "She hops on to seven.", 2.2), ("big", "Which is bigger, three or seven?", 2.4), ("sev", "Seven! It is further along the line.", 1.4), ("right", "This way, the numbers get bigger.", 1.4), ("left", "And back this way, they get smaller.", 1.4),
  ("guess", "Now a puzzle. The frog hides behind a leaf. She is just after four, and just before six.", 1.2), ("where", "Where is she?", 2.6), ("five", "On five! Five is in between four and six.", 1.4),
  ("pip", "Pip: I am on nine. I want to be on a bigger number!", 1), ("wh", "Which way should Pip hop?", 2.2), ("ten", "To the right! One hop, and Pip is on ten.", 1.5),
  ("cmp", "Which is smaller, two or eight?", 2.4), ("two", "Two. It is closer to zero.", 1.3), ("you", "Now you. Think of a number bigger than six. Can you point to it?", 2.8), ("bye", "Well done! Hop away, frog. Bye-bye!", .8)],
 [("line", "slide", .3), ("hop:hop", "boing", .6), ("hop:hop#2", "boing", .6), ("hop:hop#3", "boing", .6), ("three", "ding"), ("on:hops", "boing", .6), ("sev", "ding"), ("five", "yay"), ("ten:hop", "boing", .6), ("two", "ding"), ("bye", "yay")], ["number line for kids", "bigger and smaller numbers"] + T)

script("5.4-greater-less-equal", "Greater, less, equal", "Greater, Less, Equal: What Do the Signs Mean? | Age 5 Math",
 "A balance tips to the side with more blocks. Its shape turns into the signs for greater, less and equal.",
 "make two piles of blocks and lay two pencils between them, wide apart next to the bigger pile. Read it aloud: four is less than six.",
 ["Equal means the same on both sides", "Using the words greater than and less than", "The wide side of the sign faces the bigger number"],
 [("bal", "Here is a balance. Every block weighs the same.", 1), ("put", "Three blocks go here, and three blocks go there.", 1.6), ("lev", "It stays level! Three and three are equal.", 1.4), ("eq", "This is the equals sign. Two lines, the same length.", 1.6),
  ("add", "Now we add two more on this side. What will happen?", 2.4), ("tip", "It tips! Five is more than three.", 1.4), ("gr", "We say, five is greater than three.", 1.3), ("sign", "Look at this sign. It is wide on one side, and it has a point on the other.", 1.5), ("wide", "The wide side is next to the bigger number. The point is next to the smaller number.", 1.8),
  ("turn", "Now two blocks here, and six blocks there. Which side goes down?", 2.6), ("less", "The six side! Two is less than six.", 1.4), ("sg2", "The wide side still faces the bigger number.", 1.5),
  ("pip", "Pip: I will sit on it! Now I am greater!", 1.4), ("no", "Oh, Pip! Off you get. We are weighing blocks.", 1.3),
  ("q", "Your turn. Four, and four. Which sign goes in the middle?", 2.8), ("e2", "Equals! They are the same.", 1.2), ("q2", "Nine, and seven. Where does the wide side go?", 2.8), ("nine", "Next to nine! Nine is greater than seven.", 1.5), ("bye", "You read the signs! Bye-bye!", .8)],
 [("put:here", "thud", .5), ("put:there", "thud", .5), ("lev", "ding"), ("eq", "tick"), ("add:add", "thud", .5), ("tip", "slide", .5), ("sign", "tick"), ("less", "ding"), ("pip.end", "thud", .8), ("no", "boing", .5), ("e2", "ding"), ("nine", "yay")], ["greater than less than", "equals sign"] + T)

script("5.5-what-is-it-made-of", "What is it made of?", "Wood, Metal, Plastic or Glass? | Age 5 Physics",
 "The same spoon turns into wood, metal, plastic and glass. We look, tap and test each one.",
 "find four spoons or cups made of different materials. Tap them, feel them and talk about what is the same and what is different.",
 ["An object is one thing, and its material is what it is made of", "Naming wood, metal, plastic and glass", "Materials look, feel and sound different"],
 [("sp", "This is a spoon. What is it made of?", 2), ("wood", "It is made of wood. Wood comes from trees.", 1.4), ("mat", "The spoon is a thing. Wood is the material.", 1.4), ("met", "Whoosh! Now it is a metal spoon. It is shiny.", 1.3), ("tapm", "Tap it. Ting! And it feels cold.", 1.5),
  ("pla", "Now it is plastic. It is light, and it can be any colour.", 1.5), ("bend", "You can bend it a little.", 1.5), ("gla", "And now it is glass. You can see right through it!", 1.5), ("care", "But careful! Glass can break.", 1.5),
  ("four", "Wood, metal, plastic, glass. One kind of thing, four materials.", 1.6), ("test", "Let's test them. A torch shines behind each one.", 1.2), ("thr", "Which one lets the light through?", 2.6), ("clear", "The glass one! We say it is see-through.", 1.4),
  ("mag", "Now a magnet. Which spoon will it pull?", 2.6), ("steel", "The metal one. This metal is steel, and magnets pull steel.", 1.5),
  ("pip", "Pip: What is my egg shell made of?", 1.2), ("shell", "Shell! That is a material too.", 1.2), ("win", "What is a window made of?", 2.4), ("wg", "Glass, so that we can see out.", 1.2), ("you", "Now you. Touch something near you. What is it made of?", 2.8), ("bye", "Good testing! Bye-bye!", .7)],
 [("sp", "pop"), ("wood", "thud", .5), ("met:whoosh", "whoosh"), ("tapm:ting", "ding", 1.2), ("pla", "whoosh", .7), ("bend", "boing", .5), ("gla", "whoosh", .7), ("care:break", "oops"), ("clear", "ding"), ("steel", "click", 1.4), ("shell", "yay"), ("wg", "ding"), ("bye", "yay")], ["materials for kids", "wood metal plastic glass"] + T)

script("5.6-number-bonds-to-ten", "Number bonds to ten", "Pairs That Make 10 | Age 5 Math",
 "Ten beads on a rod slide apart. One and nine, two and eight, three and seven: every pair makes ten.",
 "hold up some fingers and ask how many are folded down. The two numbers always make ten.",
 ["The pairs of numbers that make ten", "When one number goes up, its partner goes down", "Finding the missing partner"],
 [("rod", "Here are ten beads on a rod.", 1), ("one", "Slide one bead away. One on this side, and nine on that side.", 1.4), ("ten1", "One and nine make ten.", 1.2), ("two", "Slide another. Two and eight make ten.", 1.5), ("three", "Three and seven make ten.", 1.4), ("four", "Four and six make ten.", 1.4), ("five", "Five and five make ten. The same on both sides!", 1.5),
  ("see", "Look at them all. This side goes up by one. That side goes down by one.", 1.8), ("stair", "It looks like stairs!", 1.3),
  ("hide", "Now a guessing game. Pip hides some beads under a hat.", 1.2), ("pip", "Pip: No peeking!", 1), ("q1", "We can see seven beads. How many are under the hat?", 3), ("a1", "Three! Seven and three make ten.", 1.4), ("q2", "Again! We can see six. How many are hiding?", 3), ("a2", "Four! Six and four make ten.", 1.4),
  ("fin", "Your fingers know it too. Hold up all ten. Now fold down two.", 2.2), ("up", "How many are still up?", 2.4), ("eight", "Eight! Two and eight make ten.", 1.3), ("you", "Now you. If I say nine, what do you say?", 2.6), ("yes", "One! Nine and one make ten. Bye-bye!", .8)],
 [("one:slide", "slide", .4), ("ten1", "ding"), ("two", "slide", .4), ("three", "slide", .4), ("four", "slide", .4), ("five", "slide", .4), ("five:ten", "ding"), ("stair", "yay", .7), ("pip", "boing", .5), ("a1", "yay"), ("a2", "yay"), ("eight", "ding"), ("yes", "yay")], ["number bonds to 10", "make ten"] + T)

script("5.7-adding-by-jumping-on", "Adding by jumping on", "Add by Jumping! 6 + 3 | Age 5 Math",
 "The frog starts on six and jumps three times. She does not need to go back to one. She lands on nine.",
 "put a number strip on the floor. Start on one number, roll a dice, and jump on that many steps.",
 ["Adding means counting on", "Start from the first number, not from one", "Reading a sum with plus and equals"],
 [("frog", "Our frog is back on the number line. She sits on six.", 1.2), ("add", "Let's add three. That means three jumps on.", 1.2), ("j1", "Seven.", .7), ("j2", "Eight.", .7), ("j3", "Nine!", 1.1), ("nine", "Six add three is nine.", 1.4),
  ("sum", "We write it like this. Six, plus three, equals nine.", 1.8), ("plus", "This sign is plus. It tells the frog to jump on.", 1.5),
  ("pip", "Pip: I start on six. Six, seven, eight. I land on eight!", 1.2), ("oops", "Wait, Pip. You counted six, but you were there already!", 1.3), ("rule", "The first jump goes to seven.", 1.6), ("pip2", "Pip: Seven, eight, nine! Now it is nine.", 1.3),
  ("next", "Next one. Four, plus five. Where does the frog start?", 2.4), ("st", "She starts on four. Count the jumps with me.", 1), *[(f"k{i}", UP[4 + i], .6) for i in range(1, 6)], ("kn", "Nine! Four plus five equals nine.", 1.4),
  ("swap", "Is it quicker to start on the bigger number? Start on five, and jump four.", 2.8), ("same", "Nine again! And one jump less.", 1.4),
  ("you", "Now you. Start on seven. Jump on two. Where do you land?", 3.2), ("yes", "Nine! Seven plus two equals nine. Bye-bye!", .8)],
 [("j1", "boing", .6), ("j2", "boing", .6), ("j3", "boing", .6), ("nine", "ding"), ("sum:plus", "tick"), ("sum:equals", "tick"), ("oops", "oops"), ("pip2:nine", "yay"), *[(f"k{i}", "boing", .6) for i in range(1, 6)], ("kn", "ding"), ("same", "ding"), ("yes", "yay")], ["adding on a number line", "addition for kids"] + T)

script("5.8-which-material-for-the-job", "Which material for the job?", "A Paper Umbrella?! | Age 5 Physics",
 "Pip goes out in the rain with a paper umbrella, then a wool one, then a plastic one. Which one keeps Pip dry?",
 "wrap a dry tissue in paper, in cloth and in a plastic bag. Drip water on each and see which tissue stays dry. Keep plastic bags away from faces.",
 ["Waterproof means that water does not get through", "Some materials soak up water", "We choose a material for what it can do"],
 [("rain", "It is raining! Pip wants to go out.", 1.2), ("pap", "Pip: I made an umbrella out of paper!", 1.3), ("ask", "Will a paper umbrella keep Pip dry?", 2.4), ("sog", "Oh no! The paper goes soft, and it tears.", 1.6), ("wet", "Pip: Now I am wet!", 1.2),
  ("wool", "Let's try wool. It is warm and soft.", 1.4), ("ask2", "Will it stop the rain?", 2.4), ("drip", "Drip, drip. The wool soaks up the water, and then it lets it through.", 1.8),
  ("pla", "Now let's try plastic.", 1.6), ("dry", "The rain runs off! Pip is dry.", 1.5), ("wp", "Plastic is waterproof. That means water does not get through.", 1.7),
  ("job", "So wool is a bad umbrella. But is it a bad material?", 2.2), ("cold", "No! On a cold day, wool keeps you warm.", 1.6), ("each", "Every material is good for some jobs.", 1.3),
  ("win", "What would you use for a window? Wood, or glass?", 2.6), ("gl", "Glass! We need to see through it.", 1.4), ("pan", "What about a cooking pan? Paper, or metal?", 2.6), ("mt", "Metal! Paper would burn.", 1.4), ("pil", "And a pillow? Stone, or feathers?", 2.4), ("fe", "Feathers! Good night, Pip.", 1.3),
  ("you", "Now you. Look at your shoes. Why are they made of that?", 2.8), ("bye", "Good thinking! Bye-bye!", .7)],
 [("rain", "splash", .5), ("sog:tears", "oops"), ("drip:drip", "plop", .6), ("drip:drip#2", "plop", .6), ("dry", "yay"), ("wp", "ding"), ("cold", "ding", .7), ("gl", "ding"), ("mt", "ding"), ("fe", "puff"), ("bye", "yay")], ["waterproof for kids", "choosing materials"] + T)

script("5.9-taking-away-by-jumping-back", "Taking away by jumping back", "Subtract by Jumping Back! 9 - 3 | Age 5 Math",
 "The frog stands on nine and jumps back three. She lands on six, just where the last lesson began.",
 "use a number strip and a toy. Add with jumps to the right, then take the same number away and watch it come home.",
 ["Taking away means counting back", "Reading a sum with minus", "Taking away undoes adding"],
 [("frog", "Our frog is on nine.", 1), ("back", "Let's take away three. That means three jumps back.", 1.3), ("j1", "Eight.", .7), ("j2", "Seven.", .7), ("j3", "Six!", 1.1), ("six", "Nine take away three is six.", 1.4), ("sum", "We write nine, minus three, equals six.", 1.7), ("min", "This sign is minus. It is one short line. It tells the frog to jump back.", 1.7),
  ("rem", "Do you remember? Six plus three took us to nine.", 1.8), ("undo", "And nine minus three takes us home to six. Taking away undoes adding!", 2),
  ("pip", "Pip: I am on eight, and I jump back five!", 1), ("cnt", "Count back with Pip.", .8), *[(f"k{i}", UP[8 - i], .6) for i in range(1, 6)], ("th", "Three! Eight minus five equals three.", 1.4),
  ("all", "What if the frog on four jumps back four?", 3), ("zero", "She lands on zero! Four minus four equals zero.", 1.5),
  ("snack", "Now with grapes. Seven grapes. Noor eats two. How many are left?", 3.2), ("five", "Five! Seven minus two equals five.", 1.4), ("you", "Now you. Start on ten. Jump back one. Where are you?", 2.8), ("yes", "Nine! Bye-bye, frog!", .8)],
 [("j1", "boing", .6), ("j2", "boing", .6), ("j3", "boing", .6), ("six", "ding"), ("sum:minus", "tick"), ("undo:six", "ding"), *[(f"k{i}", "boing", .6) for i in range(1, 6)], ("th", "ding"), ("zero", "boing"), ("snack:eats", "munch"), ("five", "ding"), ("yes", "yay")], ["subtraction on a number line", "taking away for kids"] + T)

script("5.10-finding-the-difference", "Finding the difference", "How Many More? | Age 5 Math",
 "Two towers stand side by side. The extra blocks light up: that is the difference between the two numbers.",
 "build two towers of bricks, side by side. Ask how many more the taller one has, and count only the extra bricks.",
 ["The difference is how many more", "Lining up two groups to compare them", "The difference is zero when two groups are the same"],
 [("tow", "Noor built a tower. So did Sami.", 1.3), ("cnt", "Noor has seven blocks. Sami has four blocks.", 1.4), ("who", "Who has more?", 2), ("noor", "Noor! But how many more?", 1.4), ("line", "Put the towers side by side. These blocks match, one to one.", 1.8), ("ext", "And these ones are extra. Count them.", .9), ("x1", "One.", .6), ("x2", "Two.", .6), ("x3", "Three.", .9), ("dif", "Three more! The difference between seven and four is three.", 1.8),
  ("grow", "If Sami adds three blocks, what happens?", 2.4), ("sam", "Now they are the same! The difference is zero.", 1.6),
  ("worm", "Now two worms. The pink one is eight beans long. The brown one is six beans long.", 1.6), ("q", "What is the difference?", 2.8), ("two", "Two! The pink worm is two beans longer.", 1.4),
  ("pip", "Pip: I have five nuts. The squirrel has nine nuts.", 1.4), ("q2", "How many more nuts does the squirrel have?", 3), ("four", "Four more! From five up to nine is four.", 1.5), ("line2", "You can jump on the number line too. Five to nine, four jumps.", 2), ("pip2", "Pip: May I have two, please? Then we both have seven!", 1.8),
  ("you", "Now you. Hold up five fingers on one hand, and two on the other. What is the difference?", 3.2), ("yes", "Three! Well done. Bye-bye!", .8)],
 [("tow:tower", "thud", .5), ("line:side", "slide", .4), *[(f"x{i}", "tick") for i in (1, 2, 3)], ("dif", "ding"), ("sam", "yay"), ("two", "ding"), ("four", "ding"), ("pip2.end", "yay"), ("yes", "yay")], ["find the difference math", "how many more"] + T)

script("5.11-pushes-pulls-and-twists", "Pushes, pulls and twists", "Push, Pull, Twist: What Is a Force? | Age 5 Physics",
 "A door, a drawer and a jar lid each need a different kind of force. An arrow shows which way it goes.",
 "walk round the kitchen and open things together. For each one, say push, pull or twist before you touch it.",
 ["A push moves something away from you", "A pull brings something towards you", "A twist turns something round", "The word force"],
 [("door", "Here is a door. How do we open it?", 1.8), ("push", "Sami pushes. The door swings away from him.", 1.5), ("ar", "This arrow shows the push.", 1.2), ("draw", "Now a drawer. Push, or pull?", 2.4), ("pull", "Pull! The drawer comes towards Noor.", 1.6), ("jar", "And this jar of jam. If you push the lid, nothing happens.", 1.6), ("pull2", "If you pull it, nothing happens.", 1.5), ("twist", "Twist! The lid turns round and round, and off it comes.", 2),
  ("force", "Pushes, pulls and twists have one name. We call them forces.", 1.6), ("do", "A force can start things moving. It can stop them, or turn them.", 1.6),
  ("strong", "A little force opens the drawer a little.", 1.6), ("big", "A big force opens it a lot. Look, a longer arrow!", 2),
  ("pip", "Pip: I pull the door, and it will not open!", 1.3), ("sign", "Read the sign, Pip. It says push!", 1.4), ("ok", "Pip: Oh! Push. There it goes.", 1.4),
  ("quiz", "Let's play. A light switch?", 2), ("q1", "Push!", 1), ("tap", "A water tap?", 2), ("q2", "Twist!", 1), ("sock", "Taking off your socks?", 2), ("q3", "Pull!", 1.1),
  ("you", "Now you. Find one thing to push, one to pull, and one to twist.", 2.4), ("bye", "Bye-bye!", .7)],
 [("push:pushes", "slide", .4), ("ar", "tick"), ("pull:pull", "slide", .5), ("jar:nothing", "oops", .4), ("pull2:nothing", "oops", .4), ("twist:twist", "slide", .4), ("twist.end", "pop"), ("force", "ding"), ("big", "slide", .6), ("pip", "thud", .5), ("ok:goes", "yay"), ("q1", "click"), ("q2", "splash", .5), ("q3", "pop"), ("you", "ding")], ["forces for kids", "push pull twist"] + T)

script("5.12-make-ten-to-add", "Make ten to add", "The Make 10 Trick: 8 + 5 | Age 5 Math",
 "Eight and five looks hard. Fill the ten frame first, then add what is left over: ten and three is thirteen.",
 "draw two rows of five boxes. Use buttons of two colours for eight and five, and fill up the ten before you count the rest.",
 ["Filling a ten frame", "Splitting a number to make ten", "Ten and some more is easy to add"],
 [("fr", "This is a ten frame. It has ten boxes.", 1.2), ("eight", "Eight red dots go in. How many boxes are empty?", 2.6), ("two", "Two! Eight needs two more to make ten.", 1.4), ("five", "Now here come five blue dots. Eight plus five. What is it?", 2), ("trick", "Here is a trick. Fill the ten first!", 1.2), ("mv", "Two blue dots jump in. The frame is full. That is ten!", 1.8), ("left", "How many blue dots are left?", 2.4), ("three", "Three. Ten and three is thirteen.", 1.5), ("sum", "So eight plus five equals thirteen.", 1.6),
  ("why", "Why is it a good trick? Because ten and some more is easy.", 1.4), ("e1", "Ten and one, eleven. Ten and two, twelve. Ten and three, thirteen.", 1.6),
  ("n", "Try nine plus four. How many does nine need?", 2.6), ("one", "Just one. One jumps in, and three are left.", 1.8), ("th2", "Ten and three. Thirteen again!", 1.4),
  ("pip", "Pip: Seven plus five! I need help.", 1.2), ("q", "Seven needs three. How many are left from the five?", 3), ("tw", "Two! Ten and two is twelve.", 1.4), ("pip2", "Pip: Twelve! That was easy.", 1.1),
  ("you", "Now you. Nine plus two. Make ten first. What is it?", 3.4), ("yes", "Ten and one. Eleven! Bye-bye!", .8)],
 [("eight", "pop"), ("two", "ding", .7), ("five", "pop"), ("mv:jump", "boing", .7), ("mv:ten", "ding"), ("sum", "yay"), ("e1:eleven", "tick"), ("e1:twelve", "tick"), ("e1:thirteen", "tick"), ("one:jumps", "boing", .7), ("th2", "ding"), ("tw", "ding"), ("pip2", "yay"), ("yes", "yay")], ["make ten strategy", "ten frame"] + T)

script("5.13-teen-numbers", "Teen numbers", "What Is Inside 13? Teen Numbers | Age 5 Math",
 "Open up thirteen and there is a ten and a three inside. Every teen number hides a ten.",
 "write a big 10 on a card and the numbers 1 to 9 on small cards. Lay a small card over the zero to make each teen number.",
 ["Every teen number is one ten and some ones", "Reading and writing eleven to nineteen", "Why thirteen is not thirty-one"],
 [("th", "This is the number thirteen. Let's look inside.", 1.3), ("open", "Open the doors! What do you see?", 2), ("in", "One full ten, and three ones.", 1.5), ("card", "Here is a card with ten. And here is a card with three.", 1.4), ("sl", "Slide the three over the zero. Thirteen!", 1.8), ("one", "The one means one ten. The three means three ones.", 1.7),
  ("f", "Now fifteen. What is inside?", 2.4), ("f2", "One ten, and five ones.", 1.5), ("e", "And eighteen?", 2.2), ("e2", "One ten, and eight ones.", 1.5), ("teen", "Can you hear it? Eighteen, fifteen, thirteen. Teen means ten!", 1.7), ("odd", "Two of them have funny names. Eleven, and twelve.", 1.3), ("el", "Eleven is one ten and one. Twelve is one ten and two.", 1.8),
  ("pip", "Pip: I wrote sixteen. Six, one!", 1.2), ("oops", "Hmm. That says sixty one, Pip. The ten comes first.", 1.6), ("fix", "One, then six. That is sixteen.", 1.5),
  ("line", "Here they all are, in a row.", .7), *[(f"n{i}", UP[i], .3) for i in range(11, 21)], ("tw", "Twenty is two tens!", 1.4), ("you", "Now you. One ten and four ones. What number is it?", 3), ("yes", "Fourteen! Well done. Bye-bye!", .8)],
 [("open:open", "slide", .5), ("in", "ding"), ("sl:slide", "slide", .4), ("sl:thirteen", "ding"), ("f2", "ding", .7), ("e2", "ding", .7), ("teen:teen", "yay", .6), ("oops", "oops"), ("fix", "ding"), *[(f"n{i}", "tick") for i in range(11, 21)], ("tw", "ding"), ("yes", "yay")], ["teen numbers", "numbers 11 to 20"] + T)

script("5.14-speeding-up-slowing-down", "Speeding up, slowing down", "Why Does the Sledge Speed Up? | Age 5 Physics",
 "A sledge slides down a hill and onto flat snow. It leaves a dot every second, and the dots tell the story.",
 "roll a ball down a slide or a tilted book and clap once each second. Where does it move the furthest between two claps?",
 ["Going downhill, the sledge speeds up", "On the flat, it slows down and stops", "Dots far apart mean fast, dots close together mean slow"],
 [("hill", "Noor sits on her sledge, at the top of a snowy hill.", 1.4), ("go", "Off she goes! Slow at first, then faster and faster!", 2.6), ("flat", "Now the snow is flat. She goes slower, and slower, and stops.", 2.6), ("why", "Why did she speed up?", 2.2), ("down", "The hill goes down, and everything is pulled down. So the sledge speeds up.", 1.8), ("rub", "On the flat, the snow rubs on the sledge. That slows it down.", 1.8),
  ("dots", "Let's watch again. This time, the sledge drops a dot every second.", 1.4), ("go2", "Ready? Go!", 6.5), ("look", "Look at the dots. On the hill, they get further and further apart.", 1.7), ("far", "Far apart means fast.", 1.5), ("near", "Here, they are close together. Close together means slow.", 1.8),
  ("where", "Where was the sledge fastest?", 2.6), ("bot", "At the bottom of the hill! That is the biggest gap.", 1.6),
  ("pip", "Pip: My turn! But I am at the bottom.", 1.3), ("up", "Pip needs a push to go up. And going up, he slows down.", 2), ("back", "Pip: And back I come! Whee!", 1.5),
  ("you", "Now you. Walk slowly. Then faster, and faster! Now slow down, and stop.", 3.4), ("bye", "Stop! Well done. Bye-bye!", .8)],
 [("go", "slide", .6), ("go.end", "slide", .6), ("why", "tick"), ("down", "ding", .6), ("go2:go", "slide", .6), ("far", "ding"), ("near", "tick"), ("bot", "yay"), ("back", "slide", .5), ("bye", "yay")], ["speeding up", "fast and slow for kids"] + T)

script("5.15-counting-in-twos-fives-tens", "Counting in twos, fives and tens", "Count in 2s, 5s and 10s | Age 5 Math",
 "Pairs of shoes, hands with five fingers and boxes of ten march past. Counting in jumps is much quicker.",
 "count the shoes by the door in twos, and the fingers in your family in fives.",
 ["Counting in twos: 2, 4, 6, 8, 10", "Counting in fives: 5, 10, 15, 20", "Counting in tens: 10, 20, 30, 40, 50"],
 [("sh", "Look at all these shoes! They come in pairs. A pair is two.", 1.4), ("t0", "We can count them in twos.", .9), *[(f"t{i}", UP[2 * i], .6) for i in range(1, 6)], ("t9", "Ten shoes! That was quick.", 1.4),
  ("ha", "Now hands. Every hand has five fingers. Count in fives.", 1.1), *[(f"f{i}", UP[5 * i], .7) for i in range(1, 5)], ("f9", "Twenty fingers, on four hands.", 1.4),
  ("bx", "Here come boxes. There are ten crayons in every box. Count in tens.", 1.1), *[(f"b{i}", w, .7) for i, w in enumerate(["Ten.", "Twenty.", "Thirty.", "Forty.", "Fifty."], 1)], ("b9", "Fifty crayons! We did not count them one by one.", 1.5),
  ("pip", "Pip: I will count my feet. Two!", 1.1), ("ducks", "Three friends come too. Four birds, two feet each. How many feet?", 3.2), ("ei", "Two, four, six, eight. Eight feet!", 1.5),
  ("miss", "Which number is missing? Five, ten, something, twenty.", 3), ("ft", "Fifteen!", 1.3), ("miss2", "And here? Two, four, something, eight.", 3), ("sx", "Six!", 1.2),
  ("you", "Now you. Hold up one hand, then two hands. Count in fives!", 2.8), ("bye", "Five, ten! Well done. Bye-bye!", .8)],
 [*[(f"t{i}", "step", 1.3) for i in range(1, 6)], ("t9", "ding"), *[(f"f{i}", "clap") for i in range(1, 5)], ("f9", "ding"), *[(f"b{i}", "thud", .5) for i in range(1, 6)], ("b9", "yay"), ("pip", "boing", .5), ("ei", "ding"), ("ft", "ding"), ("sx", "ding"), ("bye", "yay")], ["skip counting", "count in 2s 5s 10s"] + T)

script("5.16-doubles-and-halves", "Doubles and halves", "Ladybird Doubles! | Age 5 Math",
 "A ladybird has the same spots on both wings. Fold the wings together and they match. That is a double.",
 "paint dots on one half of a paper, fold it, press and open. Count the dots on both sides.",
 ["A double is the same number twice", "Doubles from one to five", "Half is one of two equal parts"],
 [("lady", "Here is a ladybird. She has three spots on this wing.", 1.3), ("same", "And three spots on that wing. The same!", 1.4), ("fold", "Fold the wings together. The spots match.", 1.8), ("dbl", "Three and three is six. Double three is six.", 1.5),
  ("more", "Here come more ladybirds.", .8), ("d1", "Double one is two.", 1), ("d2", "Double two is four.", 1), ("d4", "Double four is eight.", 1), ("d5", "And double five?", 2.6), ("ten", "Ten! Like the fingers on two hands.", 1.4),
  ("mir", "A mirror makes doubles too. Two flowers, and two in the mirror.", 1.5), ("m4", "Double two is four.", 1.3),
  ("half", "Now the other way. Eight berries, shared by Noor and Sami.", 2.2), ("h4", "Four each. Half of eight is four.", 1.6), ("undo", "Double four is eight. Half of eight is four. They belong together!", 1.8),
  ("h6", "What is half of six?", 2.8), ("th", "Three!", 1.2), ("pip", "Pip: I have five berries. I cannot make two fair halves!", 1.4), ("odd", "That is right, Pip. One is left over in the middle.", 1.6), ("eat", "Pip: I will eat that one.", 1.2),
  ("you", "Now you. What is double three?", 2.8), ("bye", "Six! Fly away, ladybird. Bye-bye!", .9)],
 [("same", "tick"), ("fold:fold", "clap", .6), ("dbl", "ding"), ("d1", "tick"), ("d2", "tick"), ("d4", "tick"), ("ten", "yay"), ("m4", "ding"), ("h4", "ding"), ("undo", "tick"), ("th", "ding"), ("odd", "oops", .5), ("eat", "munch"), ("bye", "yay")], ["doubles and halves", "ladybird doubles"] + T)

script("5.17-the-four-seasons", "The four seasons", "One Tree, Four Seasons | Age 5 Physics",
 "One tree goes through a whole year: blossom, green leaves, falling leaves and bare branches. The days grow longer, then shorter.",
 "choose a tree near your home and take a photo of it every month. In some places the seasons are wet and dry instead: talk about yours.",
 ["The names of the four seasons, in order", "What a tree does in each season", "Days are longest in summer and shortest in winter"],
 [("tree", "This is one tree. Let's watch it for a whole year.", 1.3), ("spr", "It is spring. Small leaves come out, and flowers too.", 1.8), ("sum", "Now it is summer. The tree is full of green leaves. It is warm.", 1.8), ("aut", "Now it is autumn. The leaves turn gold and red, and they fall.", 2.2), ("win", "Now it is winter. The branches are bare. In some places it snows.", 2), ("then", "What comes after winter?", 2.4), ("ag", "Spring again! The seasons go round and round.", 1.7),
  ("day", "The days change too. Look at the sun.", 1.2), ("long", "In summer, the sun goes high, and the day is long.", 2.2), ("short", "In winter, the sun stays low, and the day is short.", 2.2),
  ("pip", "Pip: I am going out in my swimming hat!", 1.2), ("snow", "It is snowing, Pip! What do you need?", 2.4), ("coat", "Pip: A warm scarf. That is better!", 1.4),
  ("q1", "In which season do the leaves fall?", 2.6), ("a1", "Autumn!", 1.2), ("q2", "In which season are the days longest?", 2.6), ("a2", "Summer!", 1.2), ("place", "Not every place has four seasons. Some have a wet season, and a dry season.", 1.7),
  ("you", "Now you. Look out of the window. What season is it?", 2.6), ("bye", "Bye-bye, tree!", .8)],
 [("spr", "pop"), ("sum", "ding", .6), ("aut:fall", "whoosh", .6), ("win:snows", "puff"), ("ag", "yay"), ("long", "tick"), ("short", "tick"), ("snow", "oops"), ("coat", "ding"), ("a1", "ding"), ("a2", "ding"), ("bye", "yay", .7)], ["four seasons for kids", "why days get longer"] + T)

script("5.18-half-and-quarter", "Half and quarter", "Is It Really Half? Pizza Fractions | Age 5 Math",
 "A pizza is cut fairly, and then unfairly. Only equal pieces are halves and quarters.",
 "let your child cut a sandwich in two, and let the other person choose first. The pieces will be very fair!",
 ["Halves are two equal parts", "Quarters are four equal parts", "Pieces that are not equal are not halves"],
 [("piz", "Noor and Sami have one pizza.", 1.1), ("cut", "Cut it in two. Snip! One piece is big, and one is small.", 1.7), ("fair", "Is that fair?", 2.2), ("no", "No! These are not halves.", 1.3), ("cut2", "Try again. Cut it right through the middle.", 1.8), ("half", "Now both pieces are the same size. Each one is a half.", 1.7), ("whole", "Two halves make one whole.", 1.6),
  ("fr", "Two more friends come to eat. Now there are four.", 1.4), ("cut4", "Cut each half in half again.", 1.8), ("quar", "Four pieces, all the same size. Each one is a quarter.", 1.7), ("four", "Four quarters make one whole.", 1.6),
  ("big", "Which is bigger, a half or a quarter?", 2.8), ("hb", "A half! When we share with more friends, each piece gets smaller.", 1.8),
  ("shape", "Other things have halves too. Is this square cut in half?", 2.6), ("yes", "Yes! The two parts are the same.", 1.4), ("shape2", "And this one?", 2.4), ("no2", "No. One part is bigger.", 1.3),
  ("pip", "Pip: I want the biggest half!", 1.2), ("ph", "Oh, Pip! Halves are always the same size.", 1.5), ("you", "Now you. Fold a piece of paper in half. Do the sides match?", 2.8), ("bye", "Well folded! Bye-bye!", .8)],
 [("cut:snip", "slide", .4), ("no", "oops"), ("cut2:cut", "slide", .4), ("half", "ding"), ("whole", "pop"), ("cut4", "slide", .4), ("quar", "ding"), ("four", "pop"), ("hb", "ding"), ("yes", "ding"), ("no2", "oops", .6), ("ph", "boing", .5), ("bye", "yay")], ["fractions for kids", "half and quarter"] + T)

script("5.19-shapes-and-their-corners", "Shapes and their corners", "Which Shape Rolls? Sides and Corners | Age 5 Math",
 "Shapes race down a hill. The circle rolls smoothly, and the ones with corners bump along.",
 "go on a corner hunt. Touch each corner of a book, a window and a plate, and count them.",
 ["Counting sides and corners", "A triangle has three, a square and a rectangle have four, a hexagon has six", "A circle has no corners, so it rolls smoothly"],
 [("tri", "Here is a triangle. Let's count its sides.", 1), ("s", "One, two, three straight sides.", 1.4), ("c", "And its corners. One, two, three.", 1.6), ("sq", "A square has four sides, and four corners. All the sides are the same length.", 1.8), ("rec", "A rectangle has four corners too. Two sides are long, and two are short.", 1.8), ("pen", "Five sides. This is a pentagon.", 1.6), ("hex", "Six sides. This is a hexagon. Bees make shapes like this!", 1.8), ("cir", "And a circle. How many corners?", 2.4), ("zero", "Zero! It is round all the way.", 1.4),
  ("race", "Now, a rolling race! Which shape will roll best?", 2.6), ("go", "Go! The triangle goes bump, bump, bump.", 2.2), ("sqr", "The square bumps too.", 2), ("hexr", "The hexagon bumps less. It is nearly round.", 2.2), ("cirr", "And the circle rolls smoothly!", 2), ("wh", "That is why wheels are round.", 1.4),
  ("pip", "Pip: My cart has square wheels!", 1.8), ("fix", "Bump, bump! Poor Pip. Let's give you round ones.", 1.8), ("ok", "Pip: Much better!", 1.3),
  ("you", "Now you. Find a shape with four corners. Touch each one.", 2.8), ("bye", "Bye-bye, shapes!", .8)],
 [("s:one", "tick"), ("s:two", "tick"), ("s:three", "tick"), ("c:one", "pop"), ("c:two", "pop"), ("c:three", "pop"), ("sq", "ding", .5), ("rec", "ding", .5), ("pen", "ding", .5), ("hex", "ding", .5), ("zero", "yay"), ("go:bump", "thud", .6), ("go:bump#2", "thud", .6), ("go:bump#3", "thud", .6), ("sqr", "thud", .6), ("hexr", "roll", .5), ("cirr", "roll", .7), ("wh", "ding"), ("fix:bump", "thud", .6), ("fix:bump#2", "thud", .6), ("ok", "yay")], ["2d shapes", "sides and corners"] + T)

script("5.20-sun-moon-and-stars", "Sun, moon and stars", "Where Does the Sun Go at Night? | Age 5 Physics",
 "A big sky turns from day to night over a small house. Then we fly up and see why: the Earth is spinning.",
 "look for the moon together, by day and by night, and draw its shape. Never look straight at the sun.",
 ["The sun gives us light in the day", "The moon and stars are easy to see at night", "Day and night come because the Earth spins"],
 [("day", "Good morning! The sun is up, and it lights the sky.", 1.6), ("eye", "The sun is very bright. Never look straight at it.", 1.5), ("cross", "All day, the sun moves across the sky.", 2.2), ("set", "Then it goes down. The sky gets dark.", 1.8), ("star", "Now we can see the moon and the stars!", 1.7), ("far", "Stars are suns too. They look tiny because they are very, very far away.", 1.9), ("moon", "The moon is a big ball of rock. It has no light of its own. The sun lights it up.", 1.9),
  ("q", "So where does the sun go at night?", 2.6), ("up", "Let's fly up, and look!", 1.8), ("earth", "This is the Earth. It is a ball, and we live on it.", 1.6), ("spin", "The Earth spins round, like a top.", 2.2), ("lit", "On this side, the sun is shining. It is day.", 1.7), ("dark", "On that side, it is dark. It is night.", 1.7), ("home", "Watch our little house. Day, and night, and day again.", 3.4), ("stay", "The sun did not go away. We turned!", 1.7),
  ("pip", "Pip: I will turn round too! Whoa, I am dizzy!", 1.8), ("shape", "The moon seems to change its shape. Sometimes round, sometimes thin.", 2.2),
  ("you", "Now you. Hold up a ball, and shine a torch on it. Which side is night?", 2.6), ("bye", "The dark side! Good night. Bye-bye!", .9)],
 [("day", "ding"), ("set", "tick"), ("star", "pop"), ("up:fly", "whoosh"), ("spin", "slide", .3), ("lit", "ding", .6), ("dark", "tick"), ("stay", "yay"), ("pip.end", "boing", .5), ("bye", "ding")], ["day and night for kids", "sun moon stars"] + T)

script("5.21-measuring-length", "Measuring length", "How Long Is a Pencil? | Age 5 Math",
 "A pencil is measured in clips, then in centimetres. We start at the end, leave no gaps, and read the number.",
 "measure the table in hands: first with yours, then with your child's. Ask why you got two different numbers.",
 ["Measuring with things of the same size", "No gaps and no overlaps", "Reading a ruler in centimetres, starting at zero"],
 [("pen", "How long is this pencil? Let's measure it.", 1.3), ("clip", "We put clips next to it, end to end. No gaps!", 1), *[(f"a{i}", UP[i], .35) for i in range(1, 6)], ("five", "The pencil is five clips long.", 1.4),
  ("sami", "Sami measures it with beans.", 1.6), ("ten", "He says, it is ten beans long!", 1.4), ("who", "Who is right?", 2.2), ("both", "Both! Beans are shorter than clips, so it takes more of them.", 1.8), ("need", "To agree, we all need the same size. So we use centimetres.", 1.6),
  ("rul", "This is a ruler. Each little step is one centimetre.", 1.6), ("zero", "Put the end of the pencil at zero.", 1.6), ("read", "Now read the number at the tip. What is it?", 2.8), ("fift", "Fifteen! The pencil is fifteen centimetres long.", 1.6),
  ("pip", "Pip: My feather is from two to ten. It is ten long!", 1.5), ("oops", "Look, Pip. Your feather does not start at zero.", 1.6), ("move", "Move it to zero. Now it ends at eight.", 1.8), ("eight", "Eight centimetres!", 1.2),
  ("q", "How long is this crayon?", 3), ("six", "Six centimetres. Well read!", 1.3), ("you", "Now you. How many hands long is your bed?", 2.4), ("bye", "Bye-bye!", .8)],
 [*[(f"a{i}", "tick") for i in range(1, 6)], ("five", "ding"), ("ten", "pop"), ("both", "ding"), ("rul", "slide", .3), ("zero:zero", "click"), ("fift", "yay"), ("oops", "oops"), ("move:move", "slide", .4), ("eight", "ding"), ("six", "ding"), ("you", "ding", .6)], ["measuring length", "how to use a ruler"] + T)

script("5.22-o-clock-and-half-past", "O'clock and half past", "Tell the Time: O'Clock and Half Past | Age 5 Math",
 "The long hand sweeps a full turn, and it is one hour later. Half a turn, and it is half past.",
 "point at a real clock when you do the same thing each day: seven o'clock, time for bed.",
 ["The short hand shows the hour", "At o'clock, the long hand points straight up", "At half past, the long hand points straight down"],
 [("cl", "This is a clock. The numbers go from one to twelve, all the way round.", 1.5), ("sh", "The short hand tells the hour.", 1.4), ("lo", "The long hand tells the minutes. It moves faster.", 1.5), ("up", "When the long hand points straight up, it is o'clock.", 1.6), ("three", "The short hand points to three. It is three o'clock!", 1.6), ("full", "Watch! The long hand goes all the way round.", 3), ("four", "The short hand moved to four. Now it is four o'clock. One hour has gone by.", 1.8),
  ("q1", "What time is it now?", 2.8), ("sev", "Seven o'clock!", 1.4),
  ("half", "Now the long hand goes only half way round. It points straight down.", 2.4), ("hp", "This is half past seven.", 1.5), ("bet", "The short hand is half way too, between seven and eight.", 1.9), ("q2", "What time is this?", 3), ("two", "Half past two!", 1.4),
  ("day", "Here is Noor's day.", .8), ("d1", "Half past seven, breakfast.", 1.4), ("d2", "Nine o'clock, school.", 1.4), ("d3", "Half past twelve, lunch.", 1.4), ("d4", "Seven o'clock, bath.", 1.4),
  ("pip", "Pip: My clock always says snack time!", 1.3), ("sil", "Silly Pip! The hands must point to a number.", 1.6), ("you", "Now you. Be a clock! Point one arm straight up. It is o'clock!", 2.6), ("bye", "Tick, tock. Bye-bye!", .8)],
 [("sh", "tick"), ("lo", "tick"), ("three", "ding"), ("full.end", "slide", .3), ("four", "ding"), ("sev", "ding"), ("hp", "ding"), ("two", "ding"), ("d1", "munch", .5), ("d2", "tick"), ("d3", "munch", .5), ("d4", "splash", .5), ("pip", "boing", .5), ("bye:tick", "click", 1.5), ("bye:tock", "click", 1.5)], ["telling the time", "o'clock and half past"] + T)

script("5.23-making-sounds", "Making sounds", "What Makes a Sound? | Age 5 Physics",
 "A rubber band, a drum and your own throat all shake when they make a sound. Stop the shaking, and the sound stops.",
 "stretch a rubber band over an empty box and pluck it. Look closely, then touch it gently to stop the sound.",
 ["Sounds are made when something shakes", "The shaking has a name: vibration", "Bigger shaking makes a louder sound"],
 [("band", "This is a rubber band on a box. Noor plucks it.", 2), ("see", "Did you see it? It shakes to and fro, very fast.", 1.8), ("stop", "Noor touches it. The shaking stops, and the sound stops too!", 1.8), ("word", "Fast shaking has a name. We call it vibration.", 1.7),
  ("drum", "Now a drum, with some rice on top.", 1.4), ("bang", "Bang! The rice jumps!", 1.6), ("skin", "The skin of the drum shakes, and it throws the rice up.", 1.7), ("soft", "Hit it softly. A small shake, and a quiet sound.", 1.9), ("loud", "Hit it hard. A big shake, and a loud sound!", 2),
  ("throat", "Put your hand on your throat. Now hum with me. Hmmmm.", 3.2), ("feel", "Can you feel it? Your throat is shaking too!", 1.8),
  ("ear", "How does the sound get to you? The shaking goes through the air, all the way to your ear.", 2.4),
  ("pip", "Pip: Tweet, tweet! Is my throat shaking?", 1.4), ("yes", "Yes, Pip! Birds sing by shaking the air too.", 1.6),
  ("q", "The bell is still ringing. How can we stop it?", 2.8), ("hold", "Hold it! No shaking, no sound.", 1.6), ("you", "Now you. Hum, and pinch your nose. What happens?", 3), ("bye", "Funny! Bye-bye!", .8)],
 [("band:plucks", "boing", .8), ("see", "boing", .4), ("stop:stops", "click"), ("word", "ding", .7), ("bang:bang", "loud", .8), ("soft:softly", "soft", 1.5), ("loud:hard", "loud"), ("ear", "whoosh", .4), ("q", "ding", 1.2), ("hold:hold", "click"), ("yes", "yay"), ("you", "tick")], ["sound for kids", "vibration"] + T)

script("5.24-days-months-years", "Days, months, years", "7 Days, 12 Months, 1 Year | Age 5 Math",
 "Seven beads make a week. Twelve pictures make a ring. Go once round the ring and a whole year has passed.",
 "at breakfast, say which day it is, which day it was yesterday, and which day comes tomorrow.",
 ["The seven days of the week in order", "Yesterday, today and tomorrow", "Twelve months make a year"],
 [("day", "Every morning, a new day begins. We put one bead on the string.", 1.3), ("d1", "Monday.", .5), ("d2", "Tuesday.", .5), ("d3", "Wednesday.", .5), ("d4", "Thursday.", .5), ("d5", "Friday.", .5), ("d6", "Saturday.", .5), ("d7", "Sunday.", .8), ("week", "Seven days. That is one week!", 1.5), ("after", "What comes after Sunday?", 2.4), ("mon", "Monday again. A new week begins.", 1.5),
  ("tod", "If today is Wednesday, what was yesterday?", 2.8), ("tue", "Tuesday! And tomorrow is Thursday.", 1.6),
  ("mo", "About four weeks make a month. There are twelve months. Say them with me!", 1.2), *[(f"m{i}", w + ".", .28) for i, w in enumerate("January February March April May June July August September October November December".split(), 1)], ("year", "Twelve months. That is one year!", 1.6), ("ring", "And then? January again. The months go round and round.", 1.8),
  ("pip", "Pip: When is my birthday?", 1.2), ("may", "Your birthday is in May, Pip. It comes once every year.", 1.7), ("cake", "Pip: So I must wait twelve months for more cake!", 1.5),
  ("q", "Which is longer, a week or a month?", 2.6), ("a", "A month! And a year is longer still.", 1.5), ("you", "Now you. Which month is your birthday in?", 2.6), ("bye", "Bye-bye! See you tomorrow!", .8)],
 [*[(f"d{i}", "tick") for i in range(1, 8)], ("week", "ding"), ("mon", "pop"), ("tue", "ding"), *[(f"m{i}", "tick") for i in range(1, 13)], ("year", "yay"), ("ring", "slide", .3), ("cake", "munch"), ("a", "ding"), ("bye", "yay", .7)], ["days of the week", "months of the year"] + T)

script("5.25-coins", "Coins", "Ten Ones or One Ten? Coins | Age 5 Math",
 "Ten one-coins change places with a single ten-coin. They buy exactly the same things.",
 "play shop with real coins. Give a price for each toy and pay it in two different ways. Keep small coins away from younger children.",
 ["Coins can be worth different amounts", "Ten ones are worth the same as one ten", "Paying the same price in different ways"],
 [("shop", "Welcome to Sami's shop!", 1.1), ("coin", "This coin is worth one. This coin is worth five. And this coin is worth ten.", 1.8), ("app", "An apple costs three. How can Noor pay?", 2.4), ("p3", "One, two, three ones. Here is your apple!", 1.6), ("ball", "A ball costs ten.", 1.3), ("cnt", "Noor counts ten ones.", 2.2), ("or", "Or she can give just one coin, a ten!", 1.8), ("same", "Ten ones are worth the same as one ten.", 1.7), ("light", "And one coin is much lighter to carry!", 1.5),
  ("pip", "Pip: I have five coins, and you have one. I have more!", 1.4), ("look", "You have more coins, Pip. But which is worth more?", 2.8), ("ten", "Five ones are worth five. The ten is worth more!", 1.7),
  ("car", "A toy car costs seven. We have a five, and some ones.", 1.5), ("q", "How can we make seven?", 2.8), ("sv", "Five, six, seven. One five, and two ones.", 1.7), ("oth", "Is there another way?", 2.4), ("ones", "Seven ones! That works too.", 1.5),
  ("tw", "Two fives. What can you swap them for?", 2.8), ("t10", "One ten!", 1.3), ("real", "Coins look different in every country, but swapping works everywhere.", 1.6), ("you", "Now you. Find a coin at home. What number is on it?", 2.4), ("bye", "The shop is closing. Bye-bye!", .8)],
 [("coin:one", "ding", .5), ("coin:five", "ding", .6), ("coin:ten", "ding", .7), ("p3:one", "tick"), ("p3:two", "tick"), ("p3:three", "tick"), ("or:ten", "ding"), ("same", "yay"), ("ten", "ding"), ("sv:five", "tick"), ("sv:six", "tick"), ("sv:seven", "tick"), ("ones", "ding"), ("t10", "yay"), ("bye", "click")], ["coins for kids", "money math"] + T)

script("5.26-fair-tests", "Fair tests", "Which Car Is Faster? A Fair Test | Age 5 Physics",
 "Two cars race, but one ramp is steeper. Is that fair? We change only one thing and race again.",
 "race two toys down a book. Before you start, ask your child what must be the same to make it fair.",
 ["A fair test changes only one thing", "Everything else stays the same", "Testing more than once to be sure"],
 [("cars", "A red car, and a blue car. Which one is faster?", 1.8), ("race", "Let's race them down the ramps. Ready, steady, go!", 2.4), ("red", "The red car wins!", 1.4), ("wait", "But wait. Look at the ramps. Is this race fair?", 2.8), ("no", "No! The red ramp is higher. The blue car had no chance.", 1.8),
  ("fair", "To be fair, everything must be the same. Only the cars are different.", 1.7), ("same", "The same height. The same floor. And they start together.", 2), ("go2", "Ready, steady, go!", 2.6), ("blue", "Now the blue car wins!", 1.5), ("again", "Let's do it again, to be sure.", 2.8), ("yes", "Blue again! Now we can believe it.", 1.6),
  ("sci", "That is what scientists do. They ask, they guess, they test, and they look.", 2),
  ("pip", "Pip: Which paper plane flies further, big or small?", 1.5), ("throw", "Pip throws the big one hard, and the small one softly.", 2.4), ("q", "Is that a fair test?", 2.6), ("n2", "No! He must throw them both the same.", 1.6), ("ok", "Pip: The same push. Now it is fair!", 2),
  ("end", "You have learned so much! Tens and ones, plus and minus, forces and seasons.", 1.6), ("you", "Now you. Which of your toys rolls the furthest? Make it a fair test!", 2), ("bye", "Well done, scientist! Bye-bye!", .9)],
 [("race:go", "roll", .8), ("red", "ding"), ("no", "oops"), ("same:height", "tick"), ("same:floor", "tick"), ("same:together", "tick"), ("go2:go", "roll", .8), ("blue", "ding"), ("again.end", "roll", .7), ("yes", "yay"), ("sci", "ding", .7), ("throw", "whoosh", .6), ("n2", "oops", .6), ("ok", "whoosh", .6), ("end", "ding"), ("bye", "yay")], ["fair test for kids", "science experiment"] + T)
