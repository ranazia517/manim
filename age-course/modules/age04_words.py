"""Age 4, Counting for real: the words and sounds of its 20 lessons."""
from functools import partial

from kidkit import script as _script

script = partial(_script, speed=0.8, slower=1.35)
T = ["age 4", "4 year olds"]
N = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
UP = [n.capitalize() + "." for n in N]

script("4.1-count-to-ten", "Count to ten", "Count to 10 with Frogs | Age 4 Math",
 "Ten frogs jump onto ten lily pads. One jump, one number, all the way to ten.",
 "climb the stairs together and say one number for each step. If your child skips a number, say it together and carry on.",
 ["Saying the numbers from one to ten in order", "One number for each jump", "Counting on after five"],
 [("pond", "Look! Ten lily pads, and ten frogs.", .7), ("jump", "One frog jumps at a time. Let's count the jumps!", .9), *[(f"a{i + 1}", w, .55 if i != 4 else .9) for i, w in enumerate(UP)], ("all", "Ten frogs on ten lily pads!", 1.2),
  ("pip", "Pip: I can count! Seven, eight, ten!", .9), ("oops", "Wait, Pip! What comes after eight?", 2.2), ("nine", "Nine! Eight, nine, ten.", 1.1),
  ("you", "Now you jump, like a frog. Ten little jumps. Ready?", .8), *[(f"b{i + 1}", w, .5) for i, w in enumerate(UP)], ("wow", "Ten jumps! Well done!", 1), ("bye", "Bye-bye, frogs!", .6)],
 [*[(f"a{i}", "plop", .8) for i in range(1, 11)], ("all", "yay"), ("oops", "oops"), ("nine", "ding"), *[(f"b{i}", "boing", .5) for i in range(1, 11)], ("wow", "yay")], ["count to 10", "counting frogs"] + T)

script("4.2-the-last-number", "The last number tells how many", "Count, Mix, Count Again! | Age 4 Math",
 "Noor counts five apples. Pip mixes them up. Are there still five? The last number we say tells how many there are.",
 "count five spoons, move them around, and ask how many there are now. If your child counts again, that is fine: it takes time to trust the number.",
 ["The last number says how many", "Moving things does not change how many", "You can start counting from any side"],
 [("app", "Noor has some apples. How many? Let's count.", .8), *[(f"a{i + 1}", UP[i], .6) for i in range(5)], ("how", "We stopped at five. So there are five apples.", 1.3),
  ("pip", "Pip: Let me mix them up!", 1.6), ("ask", "Oh, Pip! How many apples are there now?", 2.4), ("again", "Let's count again.", .6), *[(f"b{i + 1}", UP[i], .6) for i in range(5)], ("still", "Five! Still five. Pip only moved them.", 1.3),
  ("side", "Now let's start from the other side.", .7), *[(f"c{i + 1}", UP[i], .5) for i in range(5)], ("same", "Five again! The last number tells how many.", 1.3),
  ("eat", "Pip: May I eat one?", .8), ("four", "Crunch! Now there are four.", 1.2), ("you", "Now you. Count your toes on one foot. How many?", 2.6), ("bye", "Bye-bye!", .6)],
 [*[(f"{k}{i}", "tick") for k in "abc" for i in range(1, 6)], ("how:five#2", "ding"), ("pip.end", "whoosh"), ("still", "yay"), ("same", "ding"), ("four:crunch", "munch"), ("you", "ding")], ["counting objects", "how many"] + T)

script("4.3-see-it-without-counting", "See it without counting", "How Many? Look Fast! | Age 4 Math",
 "Dots flash for a moment and hide again. With small groups, your eyes know the number before you count.",
 "roll a dice and say the number as fast as you can. Start with one, two and three only.",
 ["Seeing one, two and three at once", "Knowing the dots on a dice", "Seeing four as two and two"],
 [("game", "Let's play a game. Some dots will come, and then hide.", .7), ("quick", "Look quickly! How many?", .7), ("q1", "Ready?", 2.8), ("two", "Two! Your eyes just knew it.", 1), ("q2", "Again. Ready?", 2.8), ("three", "Three dots!", 1),
  ("dice", "This is a dice. It has dots on each side.", .9), ("d1", "One.", .7), ("d2", "Two.", .7), ("d3", "Three.", .7), ("d4", "Four, like four corners.", .9), ("d5", "Five. Four corners, and one in the middle.", 1.1),
  ("pip", "Pip: My turn to roll!", 1.4), ("q3", "Quick! How many?", 2), ("four", "Four! Two and two.", 1.2), ("q4", "Last one. Ready?", 2.8), ("five", "Five! Did you see it?", 1.1),
  ("you", "Now you. Show me three fingers, very quickly!", 1.8), ("bye", "Bye-bye!", .6)],
 [("q1.end+0.35", "pop"), ("two", "ding"), ("q2.end+0.35", "pop"), ("three", "ding"), *[(f"d{i}", "tick") for i in range(1, 6)], ("pip.end+0.1", "roll", .8), ("pip.end+1.3", "thud", .6), ("four", "ding"), ("q4.end+0.35", "pop"), ("five", "yay"), ("you", "tick")], ["subitizing", "dice dots"] + T)

script("4.4-zero-means-none", "Zero means none", "What Is Zero? | Age 4 Math",
 "Three biscuits leave the plate one by one, until the plate is empty. An empty plate has a number too: zero.",
 "at snack time, count down as the pieces go. When the plate is empty, say it together: zero!",
 ["Zero means there are none", "Counting down from three", "Finding zero in funny places"],
 [("plate", "There are three biscuits on the plate.", .9), ("n", "Noor takes one. Now there are two.", 1.1), ("s", "Sami takes one. Now there is one.", 1.1), ("p", "Pip: And one for me!", .9), ("how", "How many biscuits are on the plate now?", 2.4), ("none", "None! The plate is empty.", 1), ("zero", "We have a number for that. Zero!", 1.4),
  ("draw", "Zero looks like an egg. Draw it in the air. Round and round!", 2),
  ("funny", "How many elephants are in this room?", 2.2), ("ele", "Zero elephants!", 1.1), ("hats", "How many hats is Pip wearing?", 2.2), ("hat0", "Zero hats!", .9),
  ("down", "Let's count down, like a rocket. Ready?", .7), ("r3", "Three.", .6), ("r2", "Two.", .6), ("r1", "One.", .6), ("r0", "Zero!", 1.6),
  ("you", "Now you. How many lions are in your kitchen?", 2.2), ("yes", "Zero, I hope!", .9), ("bye", "Bye-bye!", .6)],
 [("n:one", "munch"), ("s:one", "munch"), ("p", "munch"), ("none", "oops", .5), ("zero:zero", "ding"), ("ele", "boing", .6), ("hat0", "ding"), ("r3", "tick"), ("r2", "tick"), ("r1", "tick"), ("r0", "whoosh", 1.4), ("yes", "yay")], ["zero for kids", "counting down"] + T)

script("4.5-pushing-harder", "Pushing harder", "Small Push, Big Push | Age 4 Physics",
 "Sami gives a ball a small push, and then a big push. The lines on the floor show how far it went each time.",
 "roll a ball gently, then harder, and mark where it stops each time. Ask first: which one will go further?",
 ["A small push moves things a little", "A big push moves things further", "Marking a place, so we can compare"],
 [("ball", "Sami has a ball.", .7), ("small", "First, a small push.", 1.9), ("stop", "It rolls a little way, and stops. Let's put a flag there.", 1.2), ("big", "Now the same ball, and a big push!", 2.4), ("far", "Wow! It rolls much further.", 1.2), ("look", "Look at the lines. Small push, short line. Big push, long line.", 1.5),
  ("pip", "Pip: I will push it!", 1), ("pip2", "Pip has small wings. What will happen?", 2.2), ("tiny", "A tiny push, and a tiny roll!", 1.3), ("help", "Let's all push together. One, two, three, push!", 2.2), ("goal", "It went into the goal!", 1.2),
  ("you", "Now you. Blow on your hand softly. Then blow hard! Can you feel it?", 2.4), ("bye", "Bye-bye!", .6)],
 [("small:push", "roll", .5), ("stop:flag", "pop"), ("big:push", "whoosh"), ("big:push+0.1", "roll"), ("far", "ding"), ("pip2.end+1.6", "tick"), ("tiny", "boing", .4), ("help:push", "whoosh"), ("goal", "yay"), ("you:softly", "puff", .4), ("you:hard", "puff", 1.3)], ["force for kids", "push harder"] + T)

script("4.6-everything-falls-down", "Everything falls down", "Let Go! What Falls? | Age 4 Physics",
 "A ball, a spoon and a feather all let go at the same time, and all of them come down. The Earth pulls everything down.",
 "drop a sock and a sheet of paper onto the bed. Then squash the paper into a ball and drop it again. What changed?",
 ["Things fall down when we let go", "The Earth pulls things down", "A feather comes down slowly, because the air holds it back"],
 [("hold", "Noor holds a ball. What happens when she lets go?", 2), ("drop", "It falls down!", 1.3), ("spoon", "And a spoon?", 1.4), ("drop2", "Down it falls!", 1.2), ("fea", "And a feather?", 1.4), ("float", "It falls too. Slowly, slowly, down.", 2.2),
  ("all", "Now all of them together. Three, two, one, go!", 2), ("down", "They all came down. The feather was last.", 1.1), ("air", "The feather is very light and wide, so the air slows it down.", 1.3),
  ("up", "Does anything fall up?", 2), ("no", "No! The Earth pulls everything down, down to the ground.", 1.3), ("pip", "Pip: Not me! I have wings!", 1.2), ("rest", "Pip has to flap and flap. And when he stops?", 1.4), ("plop", "Pip: Oof!", 1),
  ("you", "Now you. Jump up high! Where do you land?", 2.2), ("bye", "Down again! Bye-bye!", .6)],
 [("hold.end+1.5", "whoosh", .3), ("drop", "thud"), ("spoon.end+1.0", "whoosh", .3), ("drop2", "ding", .7), ("all:go+0.55", "thud"), ("down", "ding", .6), ("pip", "whoosh"), ("plop", "thud"), ("you:jump", "boing", .7), ("bye", "ding")], ["gravity for kids", "falling objects"] + T)

script("4.7-one-more-one-less", "One more, one less", "The Bus Is Coming! One More | Age 4 Math",
 "A little bus stops for its riders. One gets on, one gets off, and the number on the bus changes by one.",
 "play bus with chairs and teddies. Each time, ask: one gets on, so how many are there now?",
 ["One more is the next number", "One less is the number before", "Checking by counting"],
 [("bus", "Here comes the bus! Three friends are on it.", 1), ("stop", "The bus stops. Bear gets on.", 1.2), ("ask", "One more! How many friends now?", 2.2), ("four", "Four! One more than three is four.", 1.2), ("stop2", "Beep, beep! Next stop. The kitten gets on.", 1.2), ("ask2", "One more than four?", 2.2), ("five", "Five!", 1.1),
  ("off", "Next stop. The duck gets off. Bye, duck!", 1.2), ("less", "One less. How many now?", 2.2), ("four2", "Four! One less than five is four.", 1.2),
  ("line", "Look at the numbers. One more goes up. One less goes down.", 1.4), ("pip", "Pip: Wait for me!", 1), ("run", "Pip gets on. One more! How many now?", 2.2), ("five2", "Five friends on the bus!", 1.1),
  ("you", "Now you. Show four fingers. Now one more!", 2), ("yes", "That is five. Well done!", .9), ("bye", "Bye-bye, bus!", .6)],
 [("bus", "roll", .5), ("stop:gets", "pop"), ("four", "ding"), ("stop2:gets", "pop"), ("five", "ding"), ("off:gets", "pop"), ("four2", "ding"), ("line:up", "tick"), ("line:down", "tick"), ("run:gets", "boing", .6), ("five2", "yay"), ("yes", "ding")], ["one more one less", "number bus"] + T)

script("4.8-longer-shorter-taller", "Longer, shorter, taller", "Which Snake Is Longest? | Age 4 Math",
 "Three snakes all say they are the longest. To find out, they line up at the same start line.",
 "line up some pencils with their ends at the edge of a book. Which is longest? Which is shortest?",
 ["Using the words longer, shorter and taller", "Starting from the same line", "Putting three things in order"],
 [("sn", "Three snakes! Each one says, I am the longest.", 1), ("hard", "It is hard to see. They all start in a different place.", 1.2), ("line", "Let's line them up. Tails on the line, please!", 1.8), ("now", "Now we can see. Which snake is the longest?", 2.4), ("green", "The green one! And the red one is the shortest.", 1.3), ("ord", "Short, longer, longest.", 1.4),
  ("tall", "Tall is for things that stand up. Who is taller, Noor or the bear?", 2.4), ("bear", "The bear is taller.", 1.1), ("pip", "Pip: I am taller now!", 1.1), ("box", "Pip! You are standing on a box.", .9), ("fair", "We all have to stand on the floor. Then it is fair.", 1.3),
  ("you", "Now you. Stand next to someone. Who is taller?", 2.2), ("bye", "Bye-bye, snakes!", .6)],
 [("sn", "whoosh", .4), ("line:line", "slide", .4), ("green", "ding"), ("ord:short", "tick"), ("ord:longer", "tick"), ("ord:longest", "ding"), ("bear", "thud", .6), ("pip", "boing"), ("box", "oops"), ("fair:fair", "ding"), ("you", "tick")], ["longer and shorter", "comparing length"] + T)

script("4.9-heavy-and-light", "Heavy and light", "The Seesaw Knows! | Age 4 Physics",
 "A seesaw tips down on the heavy side. A big balloon goes up and a small stone goes down: big does not always mean heavy.",
 "hold a tin in one hand and a sock in the other, like a seesaw. Which hand wants to go down?",
 ["Using the words heavy and light", "The heavy side goes down", "Big things can be light, and small things can be heavy"],
 [("see", "Here is a seesaw. Let's put a melon on this side, and a balloon on that side.", 1.4), ("tip", "Down goes the melon! The melon is heavy.", 1.2), ("up", "Up goes the balloon! The balloon is light.", 1.3),
  ("next", "Now a big balloon, and a small stone. Which one is heavy?", 2.6), ("stone", "The stone! It is small, but it is heavy.", 1.3), ("size", "Big does not always mean heavy.", 1.3),
  ("two", "What if both sides are the same? Two apples.", 1.6), ("bal", "It stays flat. They weigh the same.", 1.3), ("pip", "Pip: Now me, and the bear!", 1.6), ("whee", "Pip: Wheee!", 1.4), ("light", "Pip is very light!", 1.1),
  ("arms", "Make a seesaw with your arms. Heavy on this side. Now heavy on that side!", 2), ("you", "Now you. Find something heavy, and something light.", 1.6), ("bye", "Bye-bye!", .6)],
 [("see:melon", "plop"), ("see:balloon", "pop"), ("tip", "thud"), ("next:balloon", "pop"), ("next:stone", "plop"), ("stone", "thud"), ("two:apples", "plop"), ("bal", "ding"), ("whee", "boing"), ("pip.end+1.2", "thud"), ("arms:heavy", "whoosh"), ("arms:heavy#2", "whoosh"), ("you", "ding")], ["heavy and light", "seesaw science"] + T)

script("4.10-making-five", "Making five", "Make 5 with Beads | Age 4 Math",
 "Five beads on a string split into one and four, then two and three. However they split, they are still five.",
 "hide some of five buttons in one hand and show the rest. How many are hiding?",
 ["Five is one and four", "Five is two and three", "The parts always make the same whole"],
 [("bead", "Here are five beads on a string.", .9), ("cnt", "One, two, three, four, five.", 1), ("move", "Let's move one to the side.", 1.1), ("one", "One, and four. Together they make five.", 1.4), ("move2", "Now move one more.", 1.1), ("two", "Two, and three. Together they make five!", 1.4), ("back", "Push them together. Still five.", 1.3),
  ("fing", "Your hand can do it too. Two fingers up, and three down.", 1.6), ("hand", "Two and three. One whole hand!", 1.2),
  ("pip", "Pip: I am hiding some beads!", 1.2), ("hide", "There are five beads. We can see three. How many is Pip hiding?", 3), ("show", "Two! Three and two make five.", 1.3), ("pip2", "Pip: You are good at this!", .9),
  ("you", "Now you. Hold up one finger. How many more to make five?", 2.8), ("four", "Four! Well done!", 1), ("bye", "Bye-bye!", .6)],
 [("cnt:one", "tick"), ("cnt:two", "tick"), ("cnt:three", "tick"), ("cnt:four", "tick"), ("cnt:five", "tick"), ("move:move", "slide", .3), ("one:five", "ding"), ("move2:move", "slide", .3), ("two:five", "ding"), ("back:push", "slide", .3), ("hand", "yay"), ("pip.end", "whoosh"), ("show", "ding"), ("four", "yay")], ["number bonds to 5", "making five"] + T)

script("4.11-sharing-fairly", "Sharing fairly", "One for You, One for Me: Fair Shares | Age 4 Math",
 "Six strawberries, two friends. One for you, one for me, until they are all gone. Now it is fair.",
 "let your child share out a snack between two plates, one at a time, and then count each plate. Cut small round fruit such as grapes into long quarters for children under five.",
 ["Sharing one at a time", "Fair means the same for everyone", "Six shared by two is three each"],
 [("six", "Mum gives Noor and Sami six strawberries.", 1), ("grab", "Sami takes four, and Noor gets two.", 1.1), ("fair", "Is that fair?", 2.2), ("no", "No! Noor has less. She is sad.", 1.1), ("start", "Let's put them back, and share again.", 1.4), ("r1", "One for you, one for me.", 1), ("r2", "One for you, one for me.", 1), ("r3", "One for you, one for me.", 1), ("gone", "All gone! Let's count.", .8), ("t", "Three, and three. The same! That is fair.", 1.4),
  ("pip", "Pip: What about me?", .9), ("three", "Now there are three friends. One, one, one.", 1.3), ("again", "And one, one, one.", 1.3), ("two", "Two for each friend. Fair again!", 1.3), ("pip2", "Pip: Yum! Thank you!", 1.1),
  ("you", "Now you. Share six things with a friend, or a teddy.", 1.8), ("bye", "Bye-bye!", .6)],
 [("grab:four", "whoosh", .6), ("no", "oops"), ("start:back", "whoosh", .5), *[(f"r{i}:one{s}", "pop") for i in (1, 2, 3) for s in ("", "#2")], ("t:three", "tick"), ("t:three#2", "tick"), ("t:fair", "yay"), *[(f"{l}:one{s}", "pop") for l in ("three", "again") for s in ("", "#2", "#3")], ("two", "ding"), ("pip2:yum", "munch"), ("you", "tick")], ["fair sharing", "sharing for kids"] + T)

script("4.12-smooth-and-rough", "Smooth and rough", "Where Does the Car Stop? | Age 4 Physics",
 "The same toy car rolls onto a smooth floor and onto a rough carpet. The carpet stops it soon, because rough things grip.",
 "roll a toy car on a bare floor and then on a towel. Feel each one with a hand first, and guess where the car will stop.",
 ["Using the words smooth and rough", "Things go further on a smooth floor", "Rough things slow them down"],
 [("car", "Sami has a toy car, and a little ramp.", .9), ("tile", "This floor is smooth. Feel it! It is flat and slippy.", 1.1), ("go", "Let it go!", 2.6), ("far", "The car goes a long, long way.", 1.2), ("rug", "This carpet is rough. Feel it! It is bumpy.", 1.1), ("guess", "Will the car go as far?", 2.2), ("go2", "Let it go!", 2.2), ("soon", "It stops soon! The rough carpet slows it down.", 1.4),
  ("both", "Smooth, far. Rough, not so far.", 1.4), ("pip", "Pip: I will slide in my socks!", 1), ("wee", "Pip: Wheee!", 1.6), ("rug2", "And on the carpet?", 1.6), ("stop", "Pip: Oh. I stopped.", 1.1),
  ("hands", "Rub your hands together. Can you feel them grip?", 2.4), ("you", "Now you. Find something smooth, and something rough.", 1.6), ("bye", "Bye-bye!", .6)],
 [("go:go", "roll"), ("far", "ding"), ("go2:go", "roll", .6), ("soon", "oops", .5), ("both:smooth", "tick"), ("both:rough", "tick"), ("wee", "slide", .6), ("stop", "thud", .6), ("hands:rub", "slide", .3), ("you", "ding")], ["friction for kids", "smooth and rough"] + T)

script("4.13-my-shadow", "My shadow", "Why Is My Shadow So Big? | Age 4 Physics",
 "Noor stands in front of a lamp and a dark shape copies her on the wall. Near the lamp the shadow is big. Far from the lamp it is small.",
 "shine a torch at a wall in a dim room and make animals with your hands. Move closer to the torch and watch them grow. Never point it at eyes.",
 ["A shadow is a dark place where the light cannot get to", "The shadow copies your shape", "Near the light, the shadow is bigger"],
 [("lamp", "Click! Noor turns on a lamp.", 1), ("who", "Who is that on the wall?", 1.8), ("sh", "It is her shadow! Noor stops the light, so the wall is dark there.", 1.4), ("wave", "Noor waves. Her shadow waves too!", 1.8), ("near", "Now she walks to the lamp. Look at the shadow!", 1.8), ("big", "It grows! It is very big.", 1.3), ("far", "Now she walks away from the lamp.", 1.8), ("small", "It shrinks. Now it is small.", 1.3),
  ("pip", "Pip: Eek! A monster!", 1.3), ("look", "Look again, Pip. Who is standing near the lamp?", 2), ("me", "Pip: Oh! It is me!", 1.1), ("off", "Click! No light, no shadow.", 1.6), ("on", "Click! There it is again.", 1.2),
  ("you", "Now you. Find your shadow. Can you make it wave?", 1.8), ("bye", "Bye-bye, shadow!", .6)],
 [("lamp:click", "click"), ("sh:shadow", "ding"), ("big", "boing", .5), ("small", "tick"), ("pip", "oops"), ("me", "yay"), ("off:click", "click"), ("on:click", "click"), ("you", "ding")], ["shadows for kids", "light and shadow"] + T)

script("4.14-putting-groups-together", "Putting groups together", "2 Ducks and 3 Ducks | Age 4 Math",
 "Two ducks swim over to three ducks. How many are there all together? Putting groups together is the start of adding.",
 "put two cars and three cars on the floor and push them together. Ask: how many all together?",
 ["Two groups can make one big group", "Counting them all together", "Two and three make five"],
 [("a", "Here are three ducks.", .9), ("b", "And here are two ducks.", 1), ("swim", "The two ducks swim over to the three ducks.", 1.8), ("how", "How many ducks are there all together?", 1.2), ("cnt", "Let's count them all.", .6), *[(f"c{i + 1}", UP[i], .6) for i in range(5)], ("five", "Five! Three and two make five.", 1.5),
  ("fr", "Now some frogs. One frog here, and three frogs there.", 1.2), ("jump", "Jump! Now they are together. How many?", 2.8), ("four", "Four! One and three make four.", 1.4),
  ("pip", "Pip: Two worms here, and two worms there!", 1.2), ("ask", "How many worms all together?", 2.8), ("w", "Four worms! Two and two make four.", 1.2), ("run", "Pip: They got away!", 1.1),
  ("you", "Now you. Two fingers on this hand, two on that hand. How many?", 2.8), ("yes", "Four! Well done!", .9), ("bye", "Bye-bye, ducks!", .6)],
 [("a", "splash", .5), ("b", "splash", .5), *[(f"c{i}", "tick") for i in range(1, 6)], ("five", "yay"), ("jump:jump", "boing", .7), ("four", "ding"), ("w", "ding"), ("run", "whoosh"), ("yes", "yay")], ["adding for kids", "putting together"] + T)

script("4.15-taking-away", "Taking away", "Pop! Taking Away | Age 4 Math",
 "Seven balloons, and two of them pop. How many are left? Taking away is the start of subtraction.",
 "line up seven raisins. Eat two, and count how many are left. If you use real balloons, a grown-up should pick up every broken piece at once.",
 ["Taking away makes less", "Counting what is left", "Seven take away two is five"],
 [("bal", "Sami has some balloons. Let's count.", .7), *[(f"a{i + 1}", UP[i], .45) for i in range(7)], ("sev", "Seven balloons!", 1), ("uh", "Uh-oh. Here comes Pip.", 1.2), ("p1", "Pop!", .9), ("p2", "Pop!", 1), ("sorry", "Pip: Oops! Sorry!", 1), ("away", "Two balloons are gone. How many are left?", 1), *[(f"b{i + 1}", UP[i], .5) for i in range(5)], ("five", "Five are left. Seven, take away two, is five.", 1.5),
  ("cook", "Now, four cakes. The bear eats one.", 1.5), ("ask", "How many are left?", 2.8), ("three", "Three! Four, take away one, is three.", 1.4), ("wind", "Whoosh! The wind takes all the balloons away.", 1.8), ("zero", "Now there are zero balloons.", 1.3),
  ("you", "Now you. Hold up five fingers. Take away one. How many?", 2.8), ("yes", "Four! Well done!", .9), ("bye", "Bye-bye!", .6)],
 [*[(f"a{i}", "tick") for i in range(1, 8)], ("p1", "clap", 1.6), ("p2", "clap", 1.6), ("sorry", "oops"), *[(f"b{i}", "tick") for i in range(1, 6)], ("five:five#2", "ding"), ("cook:eats", "munch"), ("three", "ding"), ("wind:whoosh", "whoosh", 1.4), ("zero", "oops", .5), ("yes", "yay")], ["taking away", "subtraction for kids"] + T)

script("4.16-magnets", "Magnets pick some things", "What Does a Magnet Pick Up? | Age 4 Physics",
 "Noor moves a magnet over a tray. The paper clip jumps up and the crayon stays. Which things does a magnet pull?",
 "go around the house with a big fridge magnet and guess before you test. Use one that is too big to swallow, and keep small strong magnets well away from children.",
 ["A magnet pulls some things without touching them", "It pulls many things made of iron or steel", "It does not pull wood, plastic or paper"],
 [("mag", "This is a magnet.", .8), ("tray", "Here are a clip, a crayon, a key, and a leaf.", 1.1), ("clip", "Noor holds the magnet over the clip.", 1.3), ("jump", "Snap! The clip jumps up!", 1.3), ("cray", "Now the crayon. Will it jump?", 2.2), ("stay", "No. The crayon stays.", 1.2), ("key", "What about the key? This one is made of steel.", 2.2), ("snap", "Snap! The magnet pulls it.", 1.2), ("leaf", "And the leaf?", 1.8), ("no", "The leaf stays.", 1.1),
  ("why", "A magnet pulls things made of iron or steel. It does not pull wood, or paper.", 1.5), ("pip", "Pip: Will it pull me?", 1.8), ("no2", "No, Pip! You are made of feathers and tummy.", 1.3),
  ("paper", "Look at this! The magnet is under the table, and the clip moves on top.", 2.6), ("you", "Now you. What sticks on your fridge door?", 2), ("bye", "Bye-bye!", .6)],
 [("jump:snap", "click", 1.6), ("stay", "oops", .5), ("snap:snap", "click", 1.6), ("no", "tick"), ("why:pulls", "ding"), ("no2", "boing", .5), ("paper.end", "slide", .3), ("you", "ding")], ["magnets for kids", "magnetic or not"] + T)

script("4.17-flat-and-solid", "Flat shapes and solid shapes", "Boxes, Cans and Clay | Age 4 Math",
 "Press a box into clay and it leaves a square. Press a can and it leaves a circle. Solid things have flat shapes on them.",
 "press a clean toy brick, a cup and a lid into play dough. Which shape does each one leave?",
 ["A box has flat faces", "A box can leave a square, and a can leaves a circle", "Solid shapes can stack, roll, or do both"],
 [("clay", "Here is some soft clay.", .8), ("box", "Press a box into the clay.", 1.6), ("sq", "Look! It left a square.", 1.2), ("can", "Now press a can. What will it leave?", 2.6), ("ci", "A circle!", 1.2), ("flat", "The square and the circle are flat. The box and the can are solid. You can hold them.", 1.5),
  ("stack", "Boxes are good for stacking. One, two, three!", 1.4), ("ball", "Can you stack a ball?", 2.2), ("roll", "No! It rolls away.", 1.4), ("can2", "A can is clever. It can stand, and it can roll.", 1.8),
  ("pip", "Pip: Look what I made!", 1.2), ("foot", "Which shape did Pip leave?", 1.6), ("print", "Bird feet!", 1.1), ("you", "Now you. Find a box. How many flat sides does it have?", 2.4), ("bye", "Bye-bye!", .6)],
 [("box:press", "plop"), ("sq", "ding"), ("can.end+1.4", "plop"), ("ci", "ding"), ("stack:one", "thud", .5), ("stack:two", "thud", .5), ("stack:three", "thud", .5), ("roll", "roll", .7), ("can2:stand", "thud", .5), ("can2:roll", "roll", .6), ("pip", "boing", .5), ("print", "yay"), ("you", "tick")], ["3d shapes for kids", "solid shapes"] + T)

script("4.18-bouncy-stretchy-squashy", "Bouncy, stretchy, squashy", "Bounce, Stretch, Squash! | Age 4 Physics",
 "Noor bounces a ball, stretches a band and squashes a sponge. When she lets go, each one goes back to its own shape. Clay does not.",
 "squash a sponge, stretch a sock and press some dough. Which ones go back? Keep stretchy bands away from faces and mouths.",
 ["Pushing and pulling can change a shape", "Some things go back when we let go", "Some things stay changed"],
 [("ball", "This ball is bouncy. Boing!", 2.2), ("sq", "When it hits the floor, it goes flat for a moment. Then it jumps back.", 1.6), ("band", "This band is stretchy. Noor pulls it. Long!", 1.5), ("let", "She lets go. It is short again.", 1.4), ("spo", "This sponge is squashy. Press it down.", 1.6), ("up", "Let go. Up it comes!", 1.4),
  ("back", "The ball, the band and the sponge all go back.", 1.3), ("clay", "What about clay? Squash it.", 1.6), ("stay", "Will it go back?", 2.2), ("no", "No! Clay stays squashed.", 1.2),
  ("pip", "Pip: Am I squashy?", 1), ("hug", "A little bit! Here is a hug.", 1.6), ("me", "Now move like them. Bounce, bounce, bounce!", 1.6), ("me2", "Stretch up high!", 1.6), ("me3", "And squash down small.", 1.6),
  ("you", "Now you. Can you find something squashy?", 1.8), ("bye", "Boing, boing, bye-bye!", .6)],
 [("ball:boing", "boing"), ("ball.end+0.9", "boing", .6), ("band:pulls", "slide", .4), ("let", "boing", .7), ("spo:press", "puff"), ("up", "pop"), ("back", "ding"), ("clay:squash", "plop"), ("no", "oops", .6), ("hug", "yay"), ("me:bounce", "boing", .6), ("me:bounce#2", "boing", .6), ("me:bounce#3", "boing", .6), ("me2", "whoosh"), ("me3", "plop"), ("you", "ding")], ["bouncy stretchy", "materials for kids"] + T)

script("4.19-morning-noon-night", "Morning, noon and night", "What Comes First? A Day with Noor | Age 4 Math",
 "The sun crosses the sky while Noor eats breakfast, plays, and goes to bed. A day has an order.",
 "at bedtime, tell the day back together. What did we do first? And then? And last?",
 ["Morning, noon, evening and night come in order", "Using the words first, then and last", "The sun shows the time of day"],
 [("mor", "Good morning! The sun comes up.", 1.2), ("eat", "Noor eats her breakfast.", 1.4), ("noon", "Now the sun is high. It is noon, the middle of the day.", 1.3), ("play", "Noor plays outside.", 1.5), ("eve", "The sun goes down. It is evening.", 1.4), ("bath", "Noor brushes her teeth.", 1.5), ("night", "Now it is night. The moon is out. Noor goes to sleep.", 1.8),
  ("mix", "Pip: I mixed up the pictures!", 1.1), ("help", "Let's help Pip. What comes first?", 2.4), ("f", "First, breakfast in the morning.", 1.2), ("then", "Then what? Bed, or play?", 2.4), ("p", "Play! Then she plays at noon.", 1.2), ("last", "And last, bed at night.", 1.3), ("again", "And after the night? The morning comes again!", 1.6),
  ("you", "Now you. What did you do first today?", 2.4), ("bye", "Bye-bye! Good night, Pip!", .6)],
 [("mor", "ding"), ("eat", "munch", .7), ("play", "boing", .5), ("bath", "slide", .25), ("mix", "oops"), ("f:breakfast", "pop"), ("p:play", "pop"), ("last:bed", "pop"), ("again:morning", "yay"), ("you", "tick")], ["times of the day", "first then last"] + T)

script("4.20-water-changes", "Water changes", "Ice, Water, Gone! | Age 4 Physics",
 "Water goes hard in the freezer, melts in a warm hand, and a puddle dries up in the sun. It is all the same water.",
 "freeze water in a tub with a toy in it, then watch it melt in a bowl. Draw round a puddle with chalk and look again later.",
 ["Water turns to ice when it is very cold", "Ice turns back to water when it gets warm", "A puddle dries when its water goes into the air"],
 [("pour", "Noor pours some water into a tray.", 1.4), ("cold", "It goes into the freezer, where it is very cold.", 1.6), ("wait", "We wait, and wait.", 1.6), ("ice", "Look! The water is hard now. It is ice.", 1.3), ("hold", "Noor holds the ice. Her hand is warm.", 1.8), ("melt", "Drip, drip! It melts. It is water again.", 1.5),
  ("rain", "Here is a puddle after the rain.", 1), ("pip", "Pip: Splash, splash!", 1.4), ("chalk", "Sami draws a line around it.", 1.6), ("sun", "The sun shines all day.", 2.2), ("gone", "Where did the puddle go?", 2.4), ("air", "It dried up. The water went into the air, too small to see.", 1.6),
  ("three", "Water can be hard ice. It can be wet. And it can go up into the air.", 1.8), ("end", "You know so much now! You can count to ten, and share, and make five.", 1), ("bye", "Well done! Bye-bye!", .7)],
 [("pour:pours", "splash", .5), ("cold:freezer", "thud", .5), ("wait:wait", "tick"), ("wait:wait#2", "tick"), ("ice", "ding"), ("melt:drip", "plop", .6), ("melt:drip#2", "plop", .6), ("pip:splash", "splash"), ("pip:splash#2", "splash"), ("chalk:draws", "slide", .25), ("air:air", "ding", .7), ("three:ice", "tick"), ("three:wet", "plop", .6), ("three:air", "whoosh", .6), ("end", "ding"), ("bye", "yay")], ["states of water", "ice melting"] + T)
