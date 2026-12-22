"""Age 3, Playing with numbers and things: the words and sounds of its 16 lessons."""
from kidkit import script

T = ["age 3", "3 year olds"]

script("3.1-one-two-three", "One, two, three", "Count to 3 with Ducks | Age 3 Math",
 "Three ducks come to the pond, one at a time. Noor counts them, and Pip the bird needs some help.",
 "put three spoons or three socks in a row. Your child touches each one and says one number for it.",
 ["Saying one, two, three in order", "One number for each thing", "The last number says how many"],
 [("look", "Look! A pond.", .7), ("one", "Here comes a duck. One!", 1.1), ("two", "Here comes another duck. One, two!", 1.1), ("three", "And one more. One, two, three!", 1.2),
  ("lets", "Let's count the ducks together. Ready?", .7), ("c1", "One.", .7), ("c2", "Two.", .7), ("c3", "Three.", .7), ("all", "Three ducks!", 1.1),
  ("pip", "Pip: My turn! One, two, three, four! Four ducks!", .8), ("oops", "Uh-oh, Pip! You counted one duck two times.", .8), ("rule", "One number for each duck. Let's help Pip.", .7),
  ("d1", "One.", .8), ("d2", "Two.", .8), ("d3", "Three.", .8), ("yes", "Pip: Three! Three ducks!", 1),
  ("fingers", "Can you show me three fingers?", 3), ("great", "Great! Now find three things near you, and count them.", 1), ("bye", "Bye-bye, ducks!", .6)],
 [("one:one-0.15", "splash"), ("two:one-0.2", "splash"), ("three:one#2-0.2", "splash"), ("c1", "tick"), ("c2", "tick"), ("c3", "tick"), ("all", "yay"), ("oops", "oops"), ("d1", "tick"), ("d2", "tick"), ("d3", "tick"), ("yes", "yay"), ("great", "ding")], ["count to 3", "counting ducks"] + T)

script("3.2-one-for-you", "One for you, one for me", "One Cup for Everyone! | Age 3 Math",
 "Noor, Sami and Pip want a drink, but one cup is missing. Matching one thing to one friend is the first step to counting.",
 "let your child set the table: one spoon for each person. Ask, does everyone have one?",
 ["Giving exactly one to each friend", "Seeing when one is missing", "Seeing when one is left over"],
 [("hot", "Phew! Noor, Sami and Pip are thirsty.", .7), ("cups", "Here are some cups. One for each friend.", .6), ("n", "One for Noor.", .6), ("s", "One for Sami.", .6), ("p", "And one for Pip?", 1),
  ("none", "Pip: No cup for me!", .8), ("need", "Oh no! We need one more cup.", .9), ("got", "Here it is. One for Pip.", .8), ("every", "Now everyone has one cup.", 1.1),
  ("bis", "Now, biscuits! One for Noor. One for Sami. One for Pip.", .9), ("left", "Look! One biscuit is left over.", .9), ("ask", "There are more biscuits than friends.", .8), ("pipe", "Pip: Mine!", .7), ("half", "Pip wants to share it. Good idea, Pip!", 1.2),
  ("you", "Now you. Can you find one sock for each foot?", 2.4), ("yes", "One for this foot, and one for that foot. Well done!", .9), ("bye", "Bye-bye!", .6)],
 [("n", "pop"), ("s", "pop"), ("none", "oops"), ("got", "pop"), ("every", "yay"), ("bis:noor", "pop"), ("bis:sami", "pop"), ("bis:pip", "pop"), ("half:share", "munch"), ("yes", "ding")], ["one to one matching", "sharing for kids"] + T)

script("3.3-push-and-pull", "Push and pull", "Push or Pull? | Age 3 Physics",
 "Noor pushes a cart away and pulls it back with a string. A push or a pull makes things move: the very first idea of force.",
 "push a box across the floor, then pull a blanket with a toy on it. Say push and pull each time.",
 ["A push sends a thing away", "A pull brings it closer", "Telling a push from a pull"],
 [("cart", "Noor has a cart.", .7), ("push", "She gives it a push. Push!", 1), ("away", "The cart goes away.", 1.1), ("back", "How can Noor get it back?", 1.3), ("rope", "There is a string! Noor pulls. Pull!", 1), ("near", "The cart comes back to her.", 1.1),
  ("say", "Let's do it with our hands. Push!", 1.1), ("say2", "And pull!", 1.1),
  ("sami", "Sami wants a toy from the drawer. Does he push, or pull?", 2.4), ("pull", "He pulls! The drawer opens.", 1.2), ("close", "And now he pushes. The drawer is shut.", 1.2),
  ("swing", "Now Pip is on the swing.", .5), ("pip", "Pip: Push me, please!", .7), ("wee", "Push! Pip goes up, and comes back. Push!", 1.6),
  ("you", "Now you. Find something to push, and something to pull.", 1.6), ("bye", "Push, pull, and bye-bye!", .6)],
 [("push:push#2", "whoosh"), ("push:push#2+0.1", "roll", .7), ("rope:pull", "roll", .7), ("say:push", "whoosh"), ("say2:pull", "whoosh"), ("pull:pulls", "slide", .5), ("close:pushes", "slide", .5), ("close.end", "thud", .6), ("wee", "whoosh"), ("wee:push#2", "whoosh"), ("you", "ding")], ["push and pull", "forces for kids"] + T)

script("3.4-big-and-small", "Big and small", "Big Bear, Small Bear | Age 3 Math",
 "Two bears put on the wrong hats. Then Pip finds out that he is big next to an ant, and small next to a bear.",
 "find two spoons, a big one and a small one. Then look for something smaller than the small one.",
 ["Using the words big and small", "Matching by size", "Big or small depends on what stands beside it"],
 [("bear", "This is a big bear.", .6), ("cub", "And this is a small bear.", .8), ("hats", "They have two hats. A big hat, and a small hat.", .7), ("wrong", "They put them on.", 1), ("oh", "Oh dear! The big hat is too big. And the small hat is too small!", 1.2),
  ("fix", "Let's swap them. The big hat is for the big bear.", .8), ("fix2", "And the small hat is for the small bear.", .8), ("good", "Just right!", 1.2),
  ("pip", "Pip: I am big!", .7), ("ant", "Is Pip big? Next to an ant, Pip is big.", 1.1), ("next", "But next to the bear, Pip is small!", 1.2), ("pip2", "Pip: Oh! Big and small!", .9),
  ("say", "Make yourself big. Stretch up high!", 1.8), ("say2", "Now make yourself small. Very small!", 1.8), ("you", "Can you find a big spoon and a small spoon?", 1.6), ("bye", "Bye-bye, bears!", .6)],
 [("bear", "thud", .8), ("cub", "tick"), ("hats:big", "pop"), ("hats:small", "pop"), ("wrong", "plop"), ("oh", "oops"), ("fix", "whoosh"), ("good", "yay"), ("ant", "boing", .6), ("next", "thud", .8), ("say", "whoosh"), ("say2", "plop"), ("you", "ding")], ["big and small", "sizes for kids"] + T)

script("3.5-fast-and-slow", "Fast and slow", "The Rabbit and the Snail | Age 3 Physics",
 "A rabbit and a snail cross the same path. One gets there soon and one takes a long time: the first idea of speed.",
 "walk across the room like a snail, then run like a rabbit. Clap along, slowly and then fast.",
 ["Using the words fast and slow", "The same path takes more or less time", "Clapping slowly and fast"],
 [("rab", "Here is a rabbit.", .5), ("snail", "And here is a snail.", .7), ("path", "They both want to get to the carrot.", .7), ("go", "Ready, steady, go!", 1.3), ("fast", "The rabbit is fast! It is there already.", 1), ("slow", "The snail is slow. It is still on its way.", 1.6), ("there", "Here it comes. Well done, snail!", 1.1),
  ("same", "They went the same way. The rabbit was fast, and the snail was slow.", 1),
  ("clap", "Let's clap fast, like the rabbit!", 1.9), ("clap2", "Now clap slowly, like the snail.", 3.4),
  ("pip", "Pip: Look at me! Am I fast?", .9), ("fly", "Pip flies fast.", .9), ("walk", "And Pip walks slowly.", 1.7),
  ("quiz", "A car, and a turtle. Which one is fast?", 2.4), ("car", "The car! The car is fast.", 1), ("you", "Now you. Walk slowly like a snail. Then run like a rabbit!", 1.4), ("bye", "Bye-bye!", .6)],
 [("go:go", "whoosh"), ("fast", "ding"), ("there:done", "ding"), *[(f"clap.end+{.15 + .22 * i:.2f}", "clap") for i in range(7)], *[(f"clap2.end+{.3 + i}", "clap") for i in range(3)], ("fly", "whoosh"), ("car", "whoosh"), ("you", "ding")], ["fast and slow", "speed for kids"] + T)

script("3.6-same-and-different", "Same and different", "Find the Same Sock! | Age 3 Math",
 "The washing basket is full of socks. Noor finds the ones that are the same, and Pip likes his two different ones.",
 "tip out some clean socks and find the pairs together. Ask, are these the same or different?",
 ["Finding two things that are the same", "Seeing what is different", "Looking at both colour and pattern"],
 [("bask", "Look at all these socks!", 1), ("red", "This sock is red. Can you find one that is the same?", 2.4), ("found", "Yes! Red and red. They are the same.", 1.1), ("dots", "This one has dots. Where is the other one with dots?", 2.4), ("found2", "Here! Dots and dots. The same.", 1.1),
  ("two", "What about these two? One has stripes. One has a star.", .8), ("diff", "They are not the same. They are different.", 1.2),
  ("pip", "Pip: Look! My socks!", .9), ("pipd", "Are Pip's socks the same?", 1.8), ("no", "No! One is green, and one is yellow. They are different.", .8), ("like", "Pip: I like them!", 1),
  ("odd", "One more game. Which one is different?", 2.6), ("odd2", "The blue one! The others are all red.", 1.1), ("you", "Now you. Look at your socks. Are they the same?", 1.8), ("bye", "Bye-bye!", .6)],
 [("bask", "puff"), ("found", "ding"), ("found2", "ding"), ("diff", "oops", .7), ("pip", "boing", .5), ("odd2", "yay"), ("you", "tick")], ["same and different", "matching socks"] + T)

script("3.7-round-and-pointy", "Round things, pointy things", "Circle, Square, Triangle | Age 3 Math",
 "A ball, a slice of toast and a roof leave their shapes behind: a circle, a square and a triangle.",
 "go on a shape hunt at home. Find something round, and something with corners.",
 ["A circle is round and has no corners", "A square has four corners", "A triangle has three corners"],
 [("ball", "Here is a ball. Let's draw around it.", 1.4), ("circle", "Round and round. It is a circle!", 1.1), ("toast", "Here is some toast. Let's draw around it.", 1.6), ("square", "It has corners. One, two, three, four. It is a square!", 1.2), ("roof", "Here is a roof. Let's draw around it.", 1.5), ("tri", "One, two, three corners. It is a triangle!", 1.2),
  ("air", "Draw a circle in the air with your finger. Round and round!", 2.2),
  ("pip", "Pip: Ouch! Pointy!", .7), ("poke", "Corners are pointy. A circle has no corners.", 1.1),
  ("quiz", "Here is a plate. Is it a circle, or a triangle?", 2.4), ("ans", "A circle! It is round.", 1), ("house", "Now look. A square, a triangle, and a circle. What did we make?", 2), ("home", "A house!", 1.1), ("you", "Now you. Can you find something round?", 1.8), ("bye", "Bye-bye!", .6)],
 [("circle", "ding"), ("square:one", "tick"), ("square:two", "tick"), ("square:three", "tick"), ("square:four", "tick"), ("tri:one", "tick"), ("tri:two", "tick"), ("tri:three", "tick"), ("square:square", "ding"), ("tri:triangle", "ding"), ("pip", "boing"), ("ans", "ding"), ("house:square", "pop"), ("house:triangle", "pop"), ("house:circle", "pop"), ("home", "yay")], ["shapes for kids", "circle square triangle"] + T)

script("3.8-rolls-or-slides", "It rolls or it slides", "Roll or Slide? | Age 3 Physics",
 "A ball and a box go down the same ramp. Round things roll, and flat things slide.",
 "lean a tray or a big book against a cushion. Send toys down it and guess first: roll or slide?",
 ["Round things roll", "Flat things slide", "Guessing first, then trying"],
 [("ramp", "Sami made a ramp.", .7), ("ball", "Here is a ball. Will it roll down?", 1.6), ("roll", "Yes! It goes round and round. It rolls!", 1.7), ("box", "Here is a box. Will the box roll?", 1.8), ("slide", "No! It does not turn. It slides.", 1.8),
  ("why", "The ball is round, so it rolls. The box is flat, so it slides.", 1.2), ("arms", "Roll your hands, round and round. Now slide them, swoosh!", 1.8),
  ("pip", "Pip: What about my orange?", .8), ("guess", "What do you think? Roll, or slide?", 2.2), ("orange", "It rolls! An orange is round.", 1.6), ("book", "And a book?", 1.8), ("bslide", "It slides! A book is flat.", 1.6),
  ("you", "Now you. Make a ramp, and try your toys.", 1.4), ("bye", "Bye-bye!", .6)],
 [("roll", "roll"), ("slide", "slide"), ("arms:slide", "whoosh"), ("orange", "roll"), ("bslide", "slide"), ("roll:rolls", "ding"), ("slide:slides", "ding"), ("you", "ding")], ["roll or slide", "ramp experiment for kids"] + T)

script("3.9-up-down-in-under", "Up, down, in, under", "Where Is the Kitten? | Age 3 Math",
 "Sami's kitten jumps up on a box, hides in it, and crawls under it. The words that say where a thing is are the start of geometry.",
 "hide a teddy in, on or under something and ask where it is. Then let your child hide it for you.",
 ["Up and down", "On, in and under", "Next to"],
 [("kit", "Sami has a kitten. And a box.", .9), ("up", "The kitten jumps up! It is on the box.", 1.2), ("down", "The kitten jumps down. It is next to the box.", 1.2), ("in", "Hop! Now it is in the box.", 1.3), ("under", "And now? It is under the box!", 1.4),
  ("arms", "Put your hands up, up, up!", 1.3), ("arms2", "And down, down, down.", 1.4),
  ("where", "Oh! Where is the kitten now?", 2.4), ("tail", "I can see a tail. It is in the box!", 1.4),
  ("pip", "Pip: Now find me!", 1), ("where2", "Where is Pip?", 2.2), ("found", "Pip is under the table!", 1), ("pip2", "Pip: You found me!", .9),
  ("you", "Now you. Put your teddy on a chair. Then under the chair.", 2), ("bye", "Bye-bye, kitten!", .6)],
 [("up:jumps", "boing", .7), ("down:jumps", "boing", .7), ("in", "boing", .7), ("in:in", "thud", .5), ("under", "whoosh", .7), ("tail:in", "pop"), ("pip.end", "whoosh"), ("found", "ding"), ("you", "tick")], ["position words", "in on under"] + T)

script("3.10-float-or-sink", "Splash: float or sink?", "Will It Float? | Age 3 Physics",
 "A leaf, a stone, a spoon and an apple go into the water. Noor guesses first, and one of them is a surprise.",
 "try it in a bowl of water, with a grown-up beside the child the whole time. Guess first, then drop it in. Empty the bowl when you finish.",
 ["Some things stay on top of the water: they float", "Some things go down: they sink", "Guess first, then look"],
 [("tub", "Noor has a big bowl of water.", .8), ("leaf", "Here is a leaf. What will it do?", 1.6), ("fl", "Splash! It stays on top. It floats.", 1.4), ("stone", "Here is a stone. What will it do?", 1.6), ("sk", "Splosh! Down it goes. It sinks.", 1.5), ("spoon", "Here is a metal spoon. Float, or sink?", 2.2), ("sk2", "Down it goes. The spoon sinks.", 1.4),
  ("hands", "Show me with your hand. Float, up on top.", 1.5), ("hands2", "And sink, down, down, down.", 1.5),
  ("apple", "Now an apple!", .5), ("pip", "Pip: It is big. It will sink!", 1.5), ("sur", "Splash! Look! The apple floats!", 1.3), ("pip2", "Pip: Oh! It floats!", .9), ("big", "Big things can float. You have to try it to find out.", 1.2),
  ("you", "Try it in a bowl of water, with a grown-up next to you.", 1.4), ("bye", "Splash, splash, bye-bye!", .6)],
 [("fl", "splash", .7), ("sk", "plop"), ("sk", "splash"), ("sk2", "plop"), ("sk2", "splash", .8), ("sur", "splash"), ("sur:floats", "yay"), ("you", "ding")], ["float or sink", "water experiment for kids"] + T)

script("3.11-more-and-less", "More and less", "Who Has More Berries? | Age 3 Math",
 "Two plates of berries line up side by side, so we can see who has more. Then Pip spreads his berries out. Does he have more now?",
 "make two rows of raisins or buttons and match them up. Then spread one row out and ask again: which row has more? Many three-year-olds say the longer row, and that is normal.",
 ["Lining things up to compare", "Using the words more and less", "Spreading things out does not make more"],
 [("ber", "Noor and Sami picked berries.", .8), ("who", "Who has more? Let's line them up.", 1.8), ("match", "One and one. Two and two. Three and three.", .9), ("extra", "Look! Noor has some extra berries. Noor has more.", 1.2), ("give", "Let's give Sami more. Now they have the same!", 1.4),
  ("juice", "Here is some juice. This glass has more juice.", 1), ("less", "And this glass has less.", 1.2),
  ("pip", "Pip: My turn! I make a long row.", 1.4), ("pip2", "Pip: Now I have more!", .8), ("hmm", "Hmm. Does Pip have more? Let's match them.", 1.6), ("m", "One and one. Two and two. Three and three. Four and four.", .8), ("same", "They are the same! Pip only spread them out.", 1.3),
  ("quiz", "Which plate has more biscuits?", 2.4), ("ans", "This one! It has more.", 1.1), ("you", "Now you. Make two rows of buttons or spoons. Which row has more?", 1.6), ("bye", "Bye-bye!", .6)],
 [("who:line", "whoosh", .6), ("extra", "ding"), ("give:more", "pop"), ("give:same", "ding"), ("pip.end", "slide", .4), ("pip2", "boing", .5), ("same", "yay"), ("ans", "ding"), ("you", "tick")], ["more and less", "comparing for kids"] + T)

script("3.12-light-and-dark", "Light and dark", "Who Turned Off the Light? | Age 3 Physics",
 "The lamp goes off and the colours go away. Then Noor finds a torch. We need light to see.",
 "make a den with a blanket and take a torch inside. Point the light at the ground or the blanket, never at eyes.",
 ["We need light to see", "In the dark, colours are hard to see", "Lamps, torches and the sun give light"],
 [("room", "Here is Noor's room. Look at all the colours!", 1.1), ("off", "Click! The light is off. It is dark.", 1.5), ("where", "Where are the colours? We cannot see them now.", 1.3), ("on", "Click! The light is on. There they are!", 1.4), ("same", "The toys were there all the time. We need light to see them.", 1.2),
  ("eyes", "Cover your eyes. It is dark!", 1.7), ("eyes2", "Now open them. It is light!", 1.3),
  ("off2", "Click! Dark again. But Noor has a torch.", 1), ("beam", "The torch makes light. What can you see?", 1.6), ("bear", "A teddy!", 1.3), ("ball", "A ball!", 1.3), ("pip", "Pip: And me! Hello!", 1.3),
  ("sun", "Outside, the big light comes from the sun.", 1.2), ("night", "At night the sun is gone, and it is dark.", 1.5), ("moon", "Good night, Pip.", .9), ("bye", "Good night! Bye-bye!", .6)],
 [("off", "click"), ("on", "click"), ("off2", "click"), ("beam", "click"), ("bear", "pop"), ("ball", "pop"), ("pip", "boing", .5), ("sun", "ding"), ("on:there", "ding")], ["light and dark", "torch play"] + T)

script("3.13-three-four-five", "Three, four, five", "Count to 5 with Candles | Age 3 Math",
 "It is Sami's birthday. Five fingers go up, one for each candle on the cake.",
 "count fingers, one hand at a time, and count stairs as you climb. Real candles are for grown-ups only.",
 ["Counting on from three to five", "One finger for each candle", "Five is one whole hand"],
 [("cake", "It is a birthday! Here is a cake.", .9), ("cand", "Let's put on the candles. Hold up your hand and count.", 1), ("c1", "One.", .9), ("c2", "Two.", .9), ("c3", "Three.", .9), ("c4", "Four.", .9), ("c5", "Five.", .9), ("hand", "Five candles, and five fingers. One whole hand!", 1.3),
  ("pip", "Pip: One, two, three, five!", .8), ("oops", "Wait, Pip! After three comes four. Then five.", 1), ("again", "Let's say it together.", .5), ("d1", "One.", .7), ("d2", "Two.", .7), ("d3", "Three.", .7), ("d4", "Four.", .7), ("d5", "Five!", 1),
  ("blow", "Now blow out the candles. Ready? Blow!", 1.8), ("dark", "All out! Hooray!", 1.1), ("you", "High five! That is five fingers.", 1.5), ("bye", "Happy birthday! Bye-bye!", .6)],
 [*[(f"c{i}", "pop") for i in range(1, 6)], ("hand", "yay"), ("oops", "oops"), *[(f"d{i}", "tick") for i in range(1, 6)], ("blow.end", "puff"), ("dark:hooray", "yay"), ("you", "clap")], ["count to 5", "birthday counting"] + T)

script("3.14-loud-and-quiet", "Loud and quiet", "Boom! Loud and Quiet Drums | Age 3 Physics",
 "Sami taps a drum with rice on top. A soft tap hardly moves the rice. A big bang makes it jump: sound is shaking.",
 "put a little rice on a pan lid and tap near it, softly and then harder. Watch the rice. Stay with small children, and sweep up afterwards.",
 ["Using the words loud and quiet", "A soft tap is quiet, a hard hit is loud", "Sounds shake things"],
 [("drum", "Sami has a drum. There is some rice on it.", .9), ("soft", "He taps it softly.", 1.4), ("q", "Hush. That is quiet. The rice moves a tiny bit.", 1.2), ("hard", "Now he hits it hard!", 1.6), ("l", "Boom! That is loud. Look at the rice jump!", 1.4), ("why", "The drum shakes. A big shake makes a loud sound.", 1.3),
  ("clap", "Let's clap quietly.", 2), ("clap2", "Now clap loudly!", 2),
  ("lion", "Here is a mouse, and here is a lion. Who is loud?", 2.4), ("roar", "The lion! And the mouse is quiet.", 1.2), ("pip", "Pip: I can be loud! Tweet!", 1.1), ("sh", "Hush, Pip. The baby is asleep.", .9), ("pip2", "Pip: Oh. Tweet.", 1.2),
  ("you", "Now you. Say hello in a quiet voice.", 1.8), ("you2", "And now in a loud voice!", 1.8), ("bye", "Bye-bye!", .6)],
 [("soft.end+0.1", "soft"), ("soft.end+0.75", "soft"), ("hard.end+0.1", "loud", 2), ("hard.end+0.85", "loud", 2), ("l", "loud", 1.6), *[(f"clap.end+{.2 + .55 * i:.2f}", "clap", .25) for i in range(3)], *[(f"clap2.end+{.2 + .55 * i:.2f}", "clap", 1.5) for i in range(3)], ("roar", "ding"), ("you2", "ding", .7)], ["loud and quiet", "sound for kids"] + T)

script("3.15-what-comes-next", "What comes next?", "What Comes Next? Patterns | Age 3 Math",
 "Red, blue, red, blue. Noor makes a necklace and has to choose the next bead. Then we clap and stamp a pattern.",
 "make a row with a spoon, a cup, a spoon, a cup. Let your child put down the next one, then make a pattern for you.",
 ["Seeing a pattern that repeats", "Choosing what comes next", "Making a pattern with claps and stamps"],
 [("neck", "Noor is making a necklace.", .8), ("b1", "Red.", .5), ("b2", "Blue.", .5), ("b3", "Red.", .5), ("b4", "Blue.", .5), ("b5", "Red.", .6), ("next", "What comes next?", 2.6), ("blue", "Blue! Red, blue, red, blue. It is a pattern.", 1.4),
  ("pip", "Pip: I want to help! Red, blue, red, red!", 1), ("oops", "Hmm. Something is not right. Can you see it?", 2.2), ("fix", "After red comes blue. Now it is right!", 1.3),
  ("body", "Let's make a pattern with our bodies. Clap, stamp, clap, stamp.", 1), ("k1", "Clap.", .5), ("k2", "Stamp.", .5), ("k3", "Clap.", .5), ("k4", "What comes next?", 2), ("k5", "Stamp!", 1.1),
  ("fruit", "Apple, banana, apple, banana, apple. What comes next?", 2.6), ("ban", "A banana! Yes!", 1.2), ("you", "Now you. Spoon, cup, spoon, cup. What comes next?", 1.8), ("bye", "Bye-bye!", .6)],
 [*[(f"b{i}", "pop") for i in range(1, 6)], ("blue", "ding"), ("pip:blue", "pop"), ("oops", "oops", .7), ("fix", "ding"), ("body:clap", "clap"), ("body:stamp", "thud"), ("body:clap#2", "clap"), ("body:stamp#2", "thud"), ("k1", "clap"), ("k2", "thud"), ("k3", "clap"), ("k5", "thud"), ("ban", "yay"), ("you", "tick")], ["patterns for kids", "what comes next"] + T)

script("3.16-hot-and-cold", "Hot and cold", "Hot Soup, Cold Ice | Age 3 Physics",
 "Steam curls off the soup and an ice cube melts in the sun. Pip learns to wait until the soup cools.",
 "hold an ice cube together over a bowl and watch it turn to water. Keep hot food, drinks and cookers out of reach.",
 ["Using the words hot and cold", "Hot soup cools down", "Ice melts into water when it gets warm"],
 [("soup", "Here is some soup. Can you see the steam?", 1), ("hot", "The soup is hot. Do not touch!", 1.2), ("ice", "And here is some ice. Brr! The ice is cold.", 1.3),
  ("pip", "Pip: I want soup now!", .8), ("wait", "Wait, Pip! It is too hot. Let it cool.", 1), ("blow", "Blow on it, gently.", 2.2), ("warm", "Now there is no more steam. It is just warm.", .9), ("yum", "Pip: Yum!", 1),
  ("melt", "But look at the ice! What is happening?", 2.4), ("water", "The sun warms it, and it melts. It turns into water.", 1.5),
  ("quiz", "Is this hot, or cold? Ice cream.", 2.2), ("a1", "Cold!", .9), ("quiz2", "And a cup of tea?", 2), ("a2", "Hot! So we do not touch it.", 1.2), ("you", "Hug yourself when it is cold. Brr!", 1.6), ("end", "You know so many things now! You can count, and match, and guess, and try.", 1), ("bye", "Well done! Bye-bye!", .7)],
 [("hot", "sizzle"), ("ice:burr", "ding", .7), ("blow.end+0.2", "puff"), ("blow.end+1.1", "puff"), ("yum", "munch"), ("water", "plop", .5), ("a1", "ding"), ("a2", "ding"), ("end", "ding"), ("bye", "yay")], ["hot and cold", "melting ice for kids"] + T)
