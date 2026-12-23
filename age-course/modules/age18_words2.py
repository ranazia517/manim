"""Age 18: the words of lessons 23 to 44. Relativity, quantum physics, statistics, the universe, and the end of the course."""
from age18_words import script

script("18.23-relativity-time", "Relativity: time", "Why a Moving Clock Ticks Slower | Age 18 Physics",
 "Build a clock from two mirrors and one flash of light, put it on a very fast train, and time itself has to stretch. All you need is Pythagoras.",
 "bounce a ball straight up and down while walking, and let someone standing still draw the path that they see.",
 ["Light has one speed for everybody", "The light clock", "Muons, planes and satellites"], """
ask: You run after a wave in the sea, and it seems slower. Now run after a ray of light. Is it slower? Young Einstein thought about that for ten years.
mea: The answer from the laboratory is no. Whoever measures it, whether at rest or in a rocket, always finds the same speed. c.
two: That is all we need. Two sentences. The laws of nature are the same for everybody who moves evenly. And light has the same speed for everybody.
clo: Now build the simplest clock in the world. Two mirrors, and between them a flash of light. Up, down. Tick. Up, down. Tock.
tra: Put it on a train, that races past you. The woman on the train sees her light go straight up. For her, nothing is special.
you2: But what do you see? While the light goes up, the train moves on. So for you, the light runs on a slanted path. And that is longer.
sam: Longer path, same speed. So for you, it takes more time. The moving clock ticks slower!
pyt: How much slower? A right triangle. The slanted side, c t. The way of the train, v t. The height, c times t nought. Pythagoras!
gam: Solve it. t is t nought, over the root of one minus v squared over c squared. That factor is called gamma.
num: In a car, gamma is one, and then thirteen zeros. You notice nothing. At sixty percent of c, it is one point two five. At ninety-nine percent, about seven.
all: And it is not only this clock. If your heart did not slow down with it, you could tell from inside that you are moving. But the first sentence forbids that. So time itself runs slower.
sym: Now she looks out of the window. For her, you are the one who moves. So she says, that your clock is slow. Both are right! How that fits, comes in the next lesson.
muo: Is it really true? High in the air, muons are born. They live only two millionths of a second. That is enough for some six hundred metres. And yet they reach the ground. Because for us, their clock runs slowly.
pla: In nineteen seventy-one, two men flew round the world with atomic clocks. Afterwards, the clocks differed by billionths of a second. Just as Einstein had said.
twi: One twin flies to a star and back. When she lands, she is younger than her brother. She turned round, he did not. So this time, it is not the same for both.
trap: The clock on the train is not broken. And she does not feel slower. For her, one second is one second. Only the comparison between the two is different.
you: Now you. A rocket flies with gamma equal to two. On board, one year goes by. How much on Earth?
yes: Two years.
end: Light does not give way. So time must.
""", [("sam:slower", "ding"), ("gam:gamma", "tick"), ("trap", "oops", .3), ("yes:two", "ding")], ["special relativity", "time dilation", "light clock", "einstein"])

script("18.24-relativity-space-and-simultaneity", "Relativity: space", "A Long Ladder in a Short Barn | Age 18 Physics",
 "The ladder is longer than the barn, and still it fits inside for a moment, says the farmer. Impossible, says the runner. Both are right.",
 "clap when you hear a far-off friend clap. You are both sure you clapped together. Who is right, and how could you check?",
 ["What at the same time means", "Length contraction", "Spacetime and its interval"], """
ask: A runner carries a ladder of ten metres. The barn has only eight. Can the ladder be completely inside, with both doors shut? Not by any trick, says common sense.
fla: Before we answer, a question that sounds silly. What does it mean, that two things happen at the same time?
tra: A train again. In the middle of the carriage, a lamp flashes. The light runs to the front, and to the back. The woman inside says, it arrives at both ends at the same time. Of course.
pla: Now you, on the platform. For you, the light has the same speed on both sides. But the back wall comes towards the light. And the front wall runs away. So for you, the back is hit first.
sim: At the same time for her. Not at the same time for you. And nobody is wrong. There is no common now.
len: And from this follows something about lengths. How do you measure a ladder that flies past? You must mark both ends at the same time. But whose time?
con: So a moving object is shorter. Its length, divided by gamma. And only along the way that it moves. Not in height, and not in width.
far: At sixty percent of c, gamma is one point two five. So for the farmer, the ladder has just eight metres. It fits! For one moment, he shuts both doors at once.
run: But for the runner, the ladder is at rest. Ten metres long. And the barn races towards him, and has shrunk to six point four. It can never fit!
who: So who is right? Both. For the runner, the doors do not close at the same time. First, the front one shuts and opens again. Only later, the back one. The ladder slips through.
mua: And our muon? It says, my clock is quite normal. But the mountain that races at me, is thin as a plate. The same result, from its own view.
dia: Draw it. Place to the right, time upwards. Light runs along the diagonal. For someone in motion, both axes are tilted towards the light. And with them, the lines of now.
int: Is there anything left, on which all agree? Yes. c t, squared, minus x squared. The interval. Everybody gets the same number.
geo: Like the length of a stick that you turn. Its width and its height change. Its length does not. Time and space are only shadows. Real is what lies behind them. Spacetime.
cau: And cause and effect? Safe. If one thing can cause another, then it comes first, for everybody. Nothing goes faster than light. That protects it.
trap: The ladder is not squeezed. Nothing presses on it. It does not break. It is only another view of the same thing.
you: Now you. A rocket is a hundred metres long. It flies past you with gamma equal to two. How long is it for you?
yes: A hundred over two. Fifty metres.
end: There is no now that belongs to everyone. But there is one spacetime.
""", [("sim:now", "tick"), ("far:fits", "ding"), ("trap", "oops", .3), ("yes:fifty", "ding")], ["length contraction", "relativity of simultaneity", "ladder paradox", "spacetime"])

script("18.25-e-mc2", "E = mc²", "Where the Most Famous Equation Comes From | Age 18 Physics",
 "Everybody knows it. Few have seen where it comes from. A box, two flashes of light and one look from a moving train are enough.",
 "work out together how much energy sits in one grain of rice (about 0.02 g), and how long it would light a 10 watt lamp.",
 ["Light carries momentum", "Einstein's argument", "Energy, momentum and rest energy"], """
ask: It is on shirts and on mugs. E is m c squared. But where does it come from? And what does it really say?
box: Einstein had the idea a few months after his first paper. We think of a body, that lies quite still. It sends out two flashes. One to the left, one to the right. Both equally strong. Together, they carry away the energy E.
sti: Light has momentum. Energy, over c. But the two kicks cancel. So the body stays where it is.
mov: Now look at the same thing from a train that moves slowly downwards. For you, the body drifts upwards, with the speed v. Before, and after. For it never got a push.
til: But the flashes? For you, they are tilted a little. Both of them go slightly upwards. By the angle v over c.
mom: So together, they carry some momentum upwards. E over c, times v over c. E v, over c squared.
pro: From whom did they get it? From the body. But its speed is still v! And momentum is mass times speed. So if the momentum got smaller, and the speed did not, the mass must have got smaller.
res: By E over c squared. There it is. Whoever gives away energy, becomes lighter. E is m c squared.
mea: So mass is energy, that lies still. And energy has mass. A hot cup of tea is heavier than a cold one. By about a billionth of a gram.
wou: A charged battery is heavier. A stretched spring, too. You just never notice it, because c squared is so enormous. Nine, with sixteen zeros.
gra: The other way round. One gram, fully changed, would light a whole city for days. In the sun, four million tonnes disappear each second. We live on that.
you3: And you yourself? Most of your mass is not the mass of the quarks. It is the energy with which they are held together. You are made of motion.
ful: The full equation is a right triangle. E squared is m c squared, squared, plus p c, squared. The rest is one side. The motion is the other.
lig: For light, m is zero. Then E is p c. For a body at rest, p is zero. There is our formula again.
fas: And if you push something nearly to c? Then the energy grows and grows. But not the speed. That is why nothing with mass ever gets there.
trap: It does not say how to change mass into energy. For that, you need special ways. Nuclei, or antimatter. A stone on your desk is quite harmless.
you: Now you. A body gives off the energy nine times ten to the sixteen joules. How much lighter is it?
yes: Divided by c squared. One kilogram.
end: Mass is energy that is resting. And now you know why.
""", [("res:lighter", "ding"), ("ful:triangle", "tick"), ("trap", "oops", .3), ("yes:one", "ding")], ["mass energy equivalence", "e=mc2 derivation", "relativistic momentum", "rest energy"])

script("18.26-curved-spacetime", "Curved spacetime", "Falling Straight Through Bent Space | Age 18 Physics",
 "Einstein's happiest thought: a falling person feels no weight. From there it is a straight road to bent light, GPS and black holes.",
 "stick a strip of tape 'straight' on a ball or globe: two strips that start side by side at the equator meet at the pole.",
 ["The equivalence principle", "Straight lines on curved surfaces", "Black holes and gravitational waves"], """
ask: In nineteen hundred and seven, Einstein sat in the patent office. And he had, as he said later, the happiest thought of his life. If somebody falls, he does not feel his own weight.
lif: You stand in a lift, without windows. Your feet press on the floor. Are you on Earth? Or is a rocket pulling you through empty space? You cannot tell.
flo: And if you float? Then you may be far away from all stars. Or the rope has just been cut. Again, no difference. This is the equivalence principle.
bea: Now a ray of light crosses the rocket. The rocket speeds up. So for you inside, the light bends down a little. But then gravity must bend light, as well!
how: But light always takes the straightest way. So if it bends, then space itself must be bent.
ant: What is straight on a curved surface? Ask an ant on a ball. It just walks straight on. Two ants start side by side at the equator, both to the north. And at the pole, they bump into each other. Nobody has pulled them.
fal: That is what gravity is. No force. The Earth bends spacetime. And the apple goes as straight as it can. The one who is really being pushed is you. By the floor.
tim: It is mostly time that is bent. Down here, it goes slower than up there. Things fall to where time goes slowly.
gps: The clocks in the navigation satellites run thirty-eight millionths of a second faster, each day. If nobody corrected that, your map would be wrong by kilometres after one day.
equ: The equation has ten parts, but one sentence is enough. Matter tells spacetime how to curve. Spacetime tells matter how to move. That is from John Wheeler.
sun: In nineteen nineteen came the test. During a solar eclipse, stars near the sun stood a little beside their place. By just as much as he had said. The next day, he was famous.
mer: And Mercury? The tiny rest that nobody could explain. It came out exactly right.
hol: Now squeeze the matter together, more and more. In the end, everything bends inwards, even light. A black hole. For the sun, that would be three kilometres. For the Earth, a marble.
hor: Its edge is called the horizon. Nobody comes back from there. Because every path into the future leads inwards.
pho: In twenty nineteen, we saw the first picture of one. A dark spot, in a ring of glowing gas.
wav: And when two of them crash together, spacetime itself shakes. In twenty fifteen, a machine felt it. Four kilometres long, and shaken by less than a thousandth of a proton.
trap: The picture with the ball on the rubber sheet is a bit of a cheat. There, it is gravity that pulls the ball down. In truth, nothing pulls.
you: Now you. You are in a falling lift, and let go of your key. What do you see?
yes: It floats beside you. As if there were no gravity.
end: The apple does not fall down. It goes straight on, in a bent world.
""", [("ant:pole", "tick"), ("hol:hole", "tick"), ("trap", "oops", .3), ("yes:floats", "ding")], ["general relativity", "curved spacetime", "black holes", "equivalence principle"])

script("18.27-the-wave-function", "The wave function", "A Cloud of Chance That Follows a Rule | Age 18 Physics",
 "Where is the electron? Before you look, there is no answer, only a wave of possibilities. And that wave obeys an exact law.",
 "sprinkle fifty grains of rice through a funnel onto paper one by one and mark each: a pattern grows from single hits.",
 ["Psi and its square", "Schrödinger's equation", "What a measurement does"], """
ask: One single electron flies towards a screen with two slits. Behind it, one dot. The next one, another dot. Where will the third one land?
dot: Nobody can tell you. But if you wait for thousands of them, stripes appear. Each one lands alone. And together, they paint the pattern of a wave.
psi: So there must be something that goes through both slits. We call it psi. The wave function. It has a value at each place, and at each time.
com: And that value is a complex number. An arrow, that turns. We cannot see it. No device shows psi itself.
bor: What we can see, is its size, squared. Max Born understood that in nineteen twenty-six. Where psi squared is large, you will often find the electron. Where it is zero, never.
nor: And since it must be somewhere, the whole area under psi squared is one.
sup: Two ways? Then you add the arrows. Not the chances! In some places, they point the same way. A bright stripe. In others, against each other. Dark. That is something that no normal chance can do.
rul: And how does psi move? For that, there is an equation. Erwin Schrödinger found it on a winter holiday.
equ: i h bar, times the change of psi by time, is H psi. H stands for the energy. Kinetic, plus potential. It is the Newton's law of the small world.
det: Notice this. The equation is quite exact. No chance in it at all. If you know psi now, you know it for ever.
pac: A free electron is a small packet of waves. It moves along. And while it moves, it gets wider.
loo: So where does the chance come from? From looking. As soon as you measure, you find one place. And right after that, psi is narrow. We say, it has collapsed.
wha: What happens there exactly? Physicists have argued about that for a hundred years. The numbers always fit. What it means, is still open.
cat: Schrödinger himself thought of a cat, that would be alive and dead at once. He did not want to say that this is true. He wanted to show how strange it is.
big: And why do you never see that with a ball? Its wavelength is much too small. And the air bumps into it all the time. The arrows get out of step. Only the ordinary chances are left.
use: This equation gives us all of chemistry. Each colour, each bond, each chip in your phone.
trap: The electron is not smeared out like butter. You never find half of one. What is spread, is the possibility to find it.
you: Now you. At one place, psi is three times as large as at another. How much more often do you find the electron there?
yes: Three squared. Nine times.
end: The chance has a rule. And the rule is a wave.
""", [("dot:stripes", "tick"), ("bor:squared", "ding"), ("trap", "oops", .3), ("yes:nine", "ding")], ["wave function", "schrodinger equation", "born rule", "quantum mechanics"])

script("18.28-particle-in-a-box", "Particle in a box", "Only Certain Waves Fit | Age 18 Physics",
 "Lock an electron between two walls. It may not have just any energy, it can never lie still, and the size of the box decides the colour it shines in.",
 "hold a slinky or rope at both ends and shake it: find the shapes with one, two and three bellies.",
 ["Standing waves between walls", "Energy levels", "Quantum dots and real screens"], """
ask: Why does an atom have only certain energies? Why steps, and not a ramp? The simplest answer is a box.
box: An electron, between two hard walls. Inside, it is free. Outside, it can never be. So psi must be zero at both walls.
str: You know that. A guitar string, held at both ends. Which waves fit in? One half wave. Two. Three. Nothing in between.
equ: Let us work it out. Inside, there is only kinetic energy. So the second derivative of psi, is minus k squared, times psi. The solution, sine k x.
wal: At the left wall, sine is zero by itself. At the right wall, k times L must be a whole number of pi. So the wall makes the whole numbers!
ene: The momentum is h bar k. The energy is the momentum squared, over two m. So E is n squared, h squared, over eight m L squared.
lad: One, four, nine, sixteen. A ladder, whose steps get higher and higher.
low: The lowest one is n equals one. Not zero! Psi would be zero everywhere, and there would be no electron. So it can never lie still. Even at the coldest cold. This is the zero-point energy.
pro: Where is it? For n equals one, mostly in the middle. For n equals two, left or right. But in the middle, never!
nod: But how does it get from left to right, if it is never in the middle? That is a question for a little ball. A wave is in both halves at once.
hig: For very large n, the hills get so close together, that you find it everywhere equally often. Just like a ball that flies to and fro. The old physics comes back.
col: If it falls down a step, it gives off a photon. The energy is the difference. So the colour depends on the box.
siz: And look at the L. It is squared, at the bottom. A smaller box, larger energies. So a tiny crystal glows blue, a larger one red. The same stuff! Only the size is different.
dot: These are quantum dots. You find them in many televisions. Their discovery won the Nobel Prize, in twenty twenty-three.
mol: The colour of carrots, too. There, electrons run along a chain of carbon atoms. A long, thin box.
rea: Real walls are not infinitely high. Then a little bit of the wave sticks out. And that leads us to something that really should not be possible.
trap: The curve is not the path of the electron. It does not wiggle up and down. The height is psi. The electron moves along the box.
you: Now you. The first step has one electron volt. How much does the third one have?
yes: Three squared. Nine electron volts.
end: Lock up a wave, and you get steps. That is where the word quantum comes from.
""", [("wal:whole", "ding"), ("low:lowest", "tick"), ("trap", "oops", .3), ("yes:nine", "ding")], ["particle in a box", "energy levels", "zero point energy", "quantum dots"])

script("18.29-tunnelling", "Tunnelling", "Through a Wall It Cannot Climb | Age 18 Physics",
 "A ball that is too slow never gets over the hill. A quantum wave leaks through. Without this trick the sun would not shine.",
 "hold a glass of water at an angle, look down through the side, and press a wet finger on it: light leaks across the tiny gap.",
 ["Waves inside a barrier", "Why thickness matters so much", "The sun, microscopes and memory"], """
ask: Roll a ball up a hill. If it is too slow, it comes back. Every time. A million times out of a million. In the quantum world, that is not true.
wav: There, it is a wave that comes. It hits the wall. Most of it is thrown back. But look at the wall itself.
ins: Inside, the energy is too small. What does the equation say? The second derivative of psi, is plus something times psi. Not minus, plus.
exp: With a minus, you get a sine. With a plus, an exponential. So it does not swing in there. It fades. But it is not zero!
out: And if the wall is thin, there is still a little bit left on the other side. And from there on, it swings again. The electron is through.
fra: Not a part of it. The whole one, or not at all. Only the chance is small.
thi: How small? e to the minus two kappa d. d is the thickness. It sits in the exponent. So twice as thick is not half the chance. It is the chance, squared. A thousandth becomes a millionth.
mas: And the mass sits in there, too. An electron gets through easily. A proton, hardly. A football, never. You could wait much longer than the universe is old.
sun: Now look at the sun. Two protons push each other away. For the heat in there, the hill is far too high. By all the old rules, the sun should be dark.
shi: But now and then, one of them tunnels. Very, very rarely. But there are so many protons, that it is enough. Each sunny day is a tunnelling day.
alp: And the other way round, in uranium. The alpha particle hits its wall, a thousand million million million times each second. After billions of years, it gets out. George Gamow worked that out, in nineteen twenty-eight.
mic: You can use it to see atoms. A fine needle comes very near to a metal. Electrons jump across the gap. One atom further away, and the current is about ten times smaller.
ima: So the needle feels each single atom. With that, people have written letters out of atoms.
mem: A memory stick stores its data with electrons behind a thin wall. To write, they are pushed through by tunnelling. Afterwards, they stay there for years.
chi: And in the newest chips, it is a problem. The walls are only a few atoms thick. And they leak.
trap: It does not borrow energy, to get over the top. It does not go over at all. On the other side, it has just the same energy as before.
you: Now you. Through one layer, one in ten gets through. How many through three equal layers, one behind the other, as one thick wall?
yes: A tenth, times a tenth, times a tenth. About one in a thousand.
end: What a ball can never do, a wave does a little bit. And that is why it is warm here.
""", [("out:through", "ding"), ("shi:tunnels", "tick"), ("trap", "oops", .3), ("yes:thousand", "ding")], ["quantum tunnelling", "scanning tunnelling microscope", "alpha decay", "fusion in the sun"])

script("18.30-uncertainty-principle", "Uncertainty", "A Short Wave Has No Single Note | Age 18 Physics",
 "It is not our instruments that are too rough. A wave simply cannot have both an exact place and an exact wavelength. You can hear it.",
 "clap once, then hum a long note. Try to sing the pitch of the clap. You cannot, because it has none.",
 ["Place against wavelength", "Heisenberg's inequality", "Why atoms do not collapse"], """
ask: You cannot know exactly where an electron is, and how fast it is, at the same time. You have probably heard that. But why not? Do we just need better instruments?
son: Listen to a long, pure note. You know its pitch exactly. But when is it? Everywhere, for the whole time.
cla: And now a clap. You know exactly when. But what is its pitch? It has none. It is all of them at once.
fou: You know why, from the Fourier transform. If you want something short, you have to mix many waves. So that they cancel everywhere else.
exa: One wave. It is everywhere. Two waves, a beat. Ten, and there is a small packet. The narrower it should be, the more waves you need.
bro: And now comes de Broglie. The momentum is h over the wavelength. So the wavelength is the momentum!
hei: So a narrow place, means many momenta. A single momentum, means every place. That is not a fault of the instrument. That is what waves are.
for: In numbers, delta x times delta p, is at least h bar over two. Werner Heisenberg, in nineteen twenty-seven. He was twenty-five.
sli: You can see it. Send light through a slit. Make the slit narrower. Now you know better where it goes through. And behind it, the beam gets wider!
tin: h bar is tiny. One, with thirty-three zeros and a point in front. For a football, this plays no role at all.
ele: But for an electron in an atom? Its place is known to a tenth of a nanometre. Then its speed is uncertain by about six hundred kilometres per second.
ato: And here is the answer to an old riddle. Why does the electron not fall into the nucleus? There, its place would be very narrow. So its momentum would be huge. And the energy to match. It costs too much.
bal: So there is a best size. Near enough for the attraction, wide enough for the wave. That is the size of the atom. That is why you do not fall through the floor.
cal: You can even work it out. Put p equal to h bar over r, look for the lowest energy, and you get half an ångström. Correct!
tim: There is something like it for energy and time. What lives only briefly has no exact energy. So its spectral line is wide.
emp: And even empty space is never quite still. Quite still would be too exact.
trap: It is not that you bump against the electron when you look. That happens too. But even if nobody looks, it does not have both of them exactly.
you: Now you. You make the box for an electron ten times smaller. What happens to the spread of its momentum?
yes: At least ten times larger.
end: The world is not blurred because we see badly. It is made of waves.
""", [("hei:waves", "tick"), ("sli:wider", "ding"), ("trap", "oops", .3), ("yes:ten", "ding")], ["uncertainty principle", "heisenberg", "wave packet", "size of the atom"])

script("18.31-spin-and-entanglement", "Entanglement", "They Agree More Than They Should | Age 18 Physics",
 "Two particles, far apart, give matching answers. Did they agree beforehand? A clever bet can test that, and the bet has been won.",
 "put a left and a right glove into two closed bags and mix them. Opening one tells you the other. Entanglement is not like this!",
 ["Spin up or down", "What entangled means", "Bell's test"], """
ask: An electron is a tiny magnet. We send it through a crooked field. You would expect a smear on the screen. All directions, up, down, and between.
two: But there are only two spots. Up, or down. Nothing else. That was found in nineteen twenty-two. It is called spin.
sid: Now take one that has come out up. And ask it sideways. Left, or right? Half and half. Pure chance.
aga: And then up or down again? Again half and half! The question from the side has wiped out the first answer.
ang: Between them, there is a rule. If you turn the device by the angle theta, you get the same answer, with the chance cosine squared, of theta over two.
pai: Now two electrons, born together, so that their spins cancel. One flies to Alice. The other to Bob. A thousand kilometres apart.
mea: Alice measures up. Then Bob, along the same axis, always finds down. Always. And if she finds down, he finds up.
glo: Well, you say. Like a pair of gloves. If I have the left one, you have the right. It was fixed all along. Einstein thought so, too.
bel: For thirty years, that was a matter of taste. Then, in nineteen sixty-four, John Bell found a test. A bet.
gam: Alice and Bob each get a random question. Two directions each. And they win if their answers fit together in a certain way. With gloves, with every secret plan, they can win at most seventy-five percent.
qua: But quantum physics says, eighty-five. A little over. With the angles just right.
exp: And what does nature say? Again and again, it was measured. Eighty-five. With light, with atoms, over more than a thousand kilometres, by satellite. In twenty twenty-two, there was the Nobel Prize for that.
mea2: So the gloves were wrong. The answers were not in there before. And yet they fit. The two are one single thing, with one wave function. Even if they are far apart.
sig: Can you use it to send news faster than light? No. Alice cannot choose what she gets. Bob only sees chance. Only when both compare their lists, the pattern appears.
key: But you can make secret keys with it. Whoever listens in, breaks the pattern, and is noticed.
com: And quantum computers calculate with it. Three hundred such spins have more possibilities, than there are atoms in the universe that we can see.
trap: Alice does not push Bob's electron. Nothing flies across. No signal, no force. It is only that the two together know more, than each of them alone.
you: Now you. Both measure along the same axis. Alice gets down. What does Bob get?
yes: Up. With certainty.
end: The world is more connected than we thought. And that has been measured.
""", [("two:two", "tick"), ("exp:eighty-five", "ding"), ("trap", "oops", .3), ("yes:up", "ding")], ["quantum entanglement", "spin", "bell's theorem", "quantum information"])

script("18.32-the-hydrogen-atom", "The hydrogen atom", "The Shapes That Build the World | Age 18 Physics",
 "One proton, one electron, one equation. Out come round clouds, dumbbells and clover leaves, and with them the whole periodic table.",
 "scatter fine salt on a tray or tight foil over a bowl and hum loudly at it. Which patterns appear?",
 ["Standing waves in three dimensions", "The quantum numbers n, l and m", "From orbitals to the periodic table"], """
ask: One proton. One electron. The simplest atom there is. Three quarters of the normal matter in the universe is made of it. What does it look like?
bax: You know the box. The wave must fit in. Now the box has no hard walls. It is a funnel. The attraction gets stronger, the nearer you come.
dru: And the wave has three dimensions. Think of a drum. It has lines that stay still. Rings, and straight ones. Here, they are surfaces.
one: The simplest one. A round cloud. Thickest at the nucleus, and thinner outwards. That is the ground state. One s.
rad: But where do you most often meet the electron? Very near the nucleus, there is little room. Far out, little cloud. The best distance is nought point five three ångström. Exactly the radius of Bohr.
two: Next, two s. Round again, but with an empty shell inside. A surface, where the electron never is.
ppp: And two p. A dumbbell. Two halves, with a flat surface between them. There are three of those. Along x, y, and z.
ddd: Then the d orbitals. Most of them look like a clover leaf. Five of them. And it goes on, more and more beautiful.
num: Three numbers give each one its name. n is the size, and the energy. l is the shape. m is the direction. None of them was put in by hand. They come out, because the wave must close up with itself.
ene: The energy? Minus thirteen point six electron volts, over n squared. The same as Bohr. And all of the colours of hydrogen are the jumps between these steps.
fou: Count them. n equals one, one orbital. n equals two, four. n equals three, nine. Always n squared.
pau: Now other atoms, with more electrons. Wolfgang Pauli said, no two may be the same. With the spin, there is room for two in each orbital. So two, eight, eighteen.
tab: Do you know these numbers? Two elements in the first row of the periodic table. Eight in the second. The table is a picture of these waves!
bon: And if two atoms come near, their clouds join up. The arrows add. There is more electron between the nuclei. And it holds them together. A chemical bond.
wat: Water is bent, because of the directions of these clouds. And only for that reason is there ice that floats, and life in the lake.
exa: For hydrogen, there is an exact solution. For helium already, there is none. There, computers work hard. But the picture stays.
trap: These are not tracks. The electron does not run along the edge. And the edge that we draw is just a line, inside of which you find it nine times out of ten.
you: Now you. How many electrons fit into the shell with n equals two?
yes: Four orbitals, two in each. Eight.
end: From one equation, all the matter you can touch.
""", [("ppp:dumbbell", "tick"), ("tab:waves", "ding"), ("trap", "oops", .3), ("yes:eight", "ding")], ["hydrogen atom", "atomic orbitals", "quantum numbers", "periodic table"])

script("18.33-probability-distributions-and-the-central-limit", "The central limit", "Average Anything and a Bell Appears | Age 18 Math",
 "Start with a flat, a crooked or a two-humped distribution. Average a few draws and the same bell appears every time. Here is why.",
 "roll one dice 30 times and note the results, then note the average of four dice 30 times. Draw both as bars.",
 ["Expectation and variance", "Convolution", "The central limit theorem and its limits"], """
ask: Choose any distribution. As ugly as you like. In the end, always the same curve comes out. That is one of the most surprising theorems in all of mathematics.
dis: First, the tools. A distribution says how often each value comes. The flat one, for a dice. The falling one, for waiting times. One with two humps.
exp: Its centre of mass is the expected value, mu. The point where it would balance.
var: And how wide is it? Take the distance from mu, square it, and average. That is the variance. Its root is sigma.
sum: Now add two independent values. The centres add up. And the variances add up, too. Not the sigmas! That is Pythagoras, in the world of chance.
con: And the shape? To get a sum of seven, you can take one and six, two and five, and so on. All pairs, multiplied and added. We call that a convolution.
fla: Try it. A flat one, with a flat one. A roof. The roof with a flat one again, already round. And once more. Do you see it?
ugl: Now an ugly one. Everything at the edge, nothing in the middle. Two of them, three humps. Four. Eight. And there is the bell again!
the: The theorem says. Take n independent values, all from the same distribution. It must only have a finite sigma. Then the sum becomes a bell, with n mu, and the root of n, times sigma.
why: Why? Each convolution smooths. The corners go first. In the end, only two things are left. The centre, and the width. Everything else has been forgotten.
fix: And the bell itself? Fold a bell with a bell, and you get a bell. It is the only one of this kind, with a finite width. Whoever gets there, stays there.
fou: With Fourier, the proof takes three lines. There, convolution becomes multiplication. And one minus x over n, to the power of n, that is e to the minus x.
mea: And the mean? Its width is sigma, over the root of n. A hundred measurements, ten times sharper. That is why it is worth measuring again.
use: So surveys work, with a thousand people. So factories can check their goods. Noise in a photo, small errors, all bells.
lim: But beware. If the values depend on each other, it does not hold. In a panic, everybody sells at once.
tai: And some distributions have no finite sigma. A single value can be larger than all the others together. Earthquakes, for example, or book sales. There, no bell comes. Many banks have paid dearly for this mistake.
trap: It is not the values that become normal. It is their sum, or their mean. A million dice throws are still flat.
you: Now you. One measurement has a sigma of twelve. What is the sigma of the mean of thirty-six?
yes: Twelve, over the root of thirty-six. Two.
end: Many small chances, and out of them comes order.
""", [("ugl:bell", "ding"), ("the:bell", "tick"), ("trap", "oops", .3), ("yes:two", "ding")], ["central limit theorem", "probability distributions", "variance", "convolution"])

script("18.34-statistical-mechanics", "Statistical mechanics", "Counting Gives You Temperature | Age 18 Physics",
 "Why does tea cool down and never warm up by itself? Not because it is forbidden, but because you can count. The rest is a very, very large number.",
 "put 10 coins heads up in a box, shake it, count the heads, and shake again. How often do you get back to ten?",
 ["Microstates and entropy", "What temperature really is", "The Boltzmann factor"], """
ask: Tea gets cold. Never does a cold cup get hot by itself. But no law about atoms forbids it. Each single collision could run backwards. So why does it never happen?
coi: Let us count. Four coins. All heads, there is one way. Two heads, two tails, there are six. So half and half comes six times as often.
hun: With a hundred coins, all heads is still one way. Half and half has a hundred thousand million million million million ways. That is a one, with twenty-nine zeros.
mic: Each single arrangement is a microstate. All of them are equally likely. What we see from outside is only the macrostate. How many heads.
gas: Now a gas in a box. All of the atoms in the left half? Possible. The chance is a half, to the power of N. With N equal to ten to the twenty-three. You may wait for ever.
ent: Ludwig Boltzmann made a quantity of that. S is k log W. W is the number of ways. That is the entropy. The formula stands on his grave, in Vienna.
law: And so the second law is no riddle. Entropy grows, because there are so many more messy states. Nature does not strive for anything. It only stumbles to where there is the most room.
log: Why the logarithm? For two boxes, the ways multiply. But the entropies should add up. That is exactly what a logarithm does.
tou: And now temperature. Two bodies touch. Energy may go to and fro. When does it stop? When a small bit of energy brings one just as many new ways, as it costs the other.
tem: So one over T is the slope of S, by E. Cold means, one more joule opens up a great many new ways. Hot means, it hardly matters any more. So heat flows from hot to cold. Because then the total grows.
bol: And if one single atom sits in a warm bath? Each joule that it takes, is missing in the bath. And that costs ways. So the chance for the energy E falls, like e to the minus E over k T.
fac: That is the Boltzmann factor. Perhaps the most useful formula in all of physics.
air: Example, the air. The higher, the more energy. So it gets thinner, exponentially. On the highest mountains, there is only a third left.
rea: Or chemistry. Only a few molecules have enough energy to react. Ten degrees warmer, and there are about twice as many. That is why milk lasts longer in the fridge.
par: Add up all these factors, and you get one number, Z. It holds everything. Energy, pressure, entropy. All of it by taking derivatives.
inf: And even information is entropy. To delete one bit, you must give off a little bit of heat. Computers are part of physics.
trap: Your room can be tidied. Entropy may well get smaller, in one place. But somewhere else, it must grow by more. You get warm while you tidy up.
you: Now you. Three coins. How many microstates are there, and how many of them have exactly one head?
yes: Eight. And three of them have one head.
end: The arrow of time is nothing but counting.
""", [("ent:entropy", "ding"), ("fac:formula", "tick"), ("trap", "oops", .3), ("yes:three", "ding")], ["statistical mechanics", "entropy", "boltzmann factor", "second law of thermodynamics"])

script("18.35-heat-and-the-diffusion-equation", "Heat and diffusion", "Every Bump Gets Smoother | Age 18 Physics",
 "A hot spot on a rod, a drop of ink in water, a drunk walker in a square: three stories, and one equation that always forgets.",
 "drop food colouring into a glass of cold water and one of warm water, do not stir, and compare after ten minutes.",
 ["The heat equation", "Random walks", "Why sharp things fade first"], """
ask: A metal rod, hot in the middle, and cold at the ends. What happens? The bump gets lower, and wider. But by which rule?
flo: Fourier needed two sentences. First. Heat flows from hot to cold. And the steeper the slope, the more. Flow is minus k, times d T by d x.
sto: Second. If more flows into a small piece than out, it gets warmer.
equ: Put them together. The change in time is D, times the second derivative in space. That is the heat equation.
rea: Read it like this. Are you colder than the average of your neighbours? Then you get warmer. A valley fills up. A hill melts away.
com: It nearly looks like the wave equation. But there, bending makes an acceleration. Here, it makes a speed. So nothing swings. It only gets smoother.
bel: Start with one hot point. What comes out? A bell curve! It gets wider and lower. But the area stays the same. No heat is lost.
wid: And its width grows with the root of the time. That is important. For twice the way, four times the time.
wal: Why a bell? Look at one single particle. It gets bumped, left, right, left. A walk without a goal. Each step is chance.
man: After n steps, how far? On average, nowhere. But typically, the root of n steps. And a thousand walkers together? A bell. It is the central limit theorem again!
ein: Einstein understood that in nineteen hundred and five. Pollen grains dance in water, because atoms push them. And from the width, one could count the atoms. After that, nobody doubted them any more.
cak: And in the kitchen? A cake twice as thick needs four times as long. And a cell must be small. Over a hundredth of a millimetre, oxygen needs a fraction of a second. Over a metre, years. That is why you have blood.
fou: Now with waves. Each sine keeps its shape. It only gets smaller. And a wave twice as fine dies away four times as fast.
sha: So corners go first. The fine details vanish. The big shape lasts longest. That is how a photo is softened, on your phone.
bac: Can you calculate it backwards? Hardly. A tiny error in the fine waves would explode. The equation forgets. And here you can see the arrow of time.
pic: And today, computers paint pictures with it. They learn, step by step, to turn noise back into a picture. That is called a diffusion model.
trap: Not everything that spreads is diffusion. The smell of food comes mostly on the wind. Without any wind, you would wait for hours.
you: Now you. A drop of ink is one centimetre wide after one minute. After how many minutes is it three centimetres wide?
yes: Three squared. Nine minutes.
end: The world levels things out. Slowly, and with a root.
""", [("bel:bell", "ding"), ("man:theorem", "tick"), ("trap", "oops", .3), ("yes:nine", "ding")], ["heat equation", "diffusion", "random walk", "brownian motion"])

script("18.36-semiconductors-and-transistors", "Transistors", "The Switch You Own Billions Of | Age 18 Physics",
 "Sand that is melted, cleaned and slightly dirtied again becomes a switch with no moving parts. Three gates later, it can calculate.",
 "find an old, broken, unplugged radio or toy with an adult, open it and look for chips. Never open anything that plugs into a wall socket.",
 ["Bands and gaps", "Doping and the junction", "The transistor as a switch"], """
ask: In your phone, there are more switches than people on Earth. More than ten billion. None of them moves. How does such a switch work?
ban: In one atom, the electrons sit on steps. Bring many atoms together, and each step splits up into very many. They melt into bands.
gap: Between two bands, there is a gap. No electron may live there. And now it depends. Is the band half full, as in copper? Then they can move. A metal.
ins: Is it quite full, and the gap wide? Like a car park without a single free space. Nobody can move. An insulator.
sem: And silicon is between them. Full, but with a small gap. One point one electron volts. A little heat or light lifts some of them up. A semiconductor.
hol: Whoever jumps up, leaves a hole. A neighbour slides in, and the hole moves on. So the hole moves like a positive charge.
dop: Now a trick. We make the pure crystal a little bit dirty. One foreign atom in a million. Phosphorus has one electron too many. It is free to move. That is n-type.
ppp: Boron has one too few. So a hole. That is p-type.
jun: Put both together. At the border, electrons fall into holes. A thin layer is left, without anything that moves. And a field, that points across.
dio: Push from one side, and the layer gets thin. Current flows. Push from the other side, and it gets thicker. Nothing. A one-way street. The diode.
led: If an electron falls into a hole, it can give off light. That is an L E D. And the other way round, light pulls the two apart. That is a solar cell.
tra: And now the switch. Two islands of n, in a sea of p. Between them, no way through. Above, a metal plate, separated by a very thin glass. The gate.
gat: Give the gate a plus. It pulls electrons up, under the glass. They form a bridge. And the current flows. Take the plus away, and the bridge is gone. On, off. One, zero.
nnn: Two in a row. Current flows only if both are on. That is AND. Put them side by side, and you have OR.
com: And from such gates, you can build everything. Adding, storing, comparing. A film, a game, a computer that speaks. All of it is just on and off.
siz: The first one, in nineteen forty-seven, was as large as a hand. Today, a hundred of them would fit side by side on a red blood cell. In its width.
trap: The holes are not particles that you could take out. A hole is an empty place. Like the bubble in water, that goes up, because the water goes down.
you: Now you. You give the gate no voltage at all. Does a current flow between the two islands?
yes: No. There is no bridge. The switch is off.
end: A little dirt in the right place. And sand begins to think.
""", [("dio:diode", "tick"), ("gat:bridge", "ding"), ("trap", "oops", .3), ("yes:off", "ding")], ["semiconductors", "transistor", "band gap", "p-n junction"])

script("18.37-the-standard-model", "The standard model", "Everything We Know on One Table | Age 18 Physics",
 "Twelve particles of matter, a handful of force carriers and one Higgs. Everything you have ever touched needs only three of them.",
 "make cards for the seventeen particles and build a proton (two up, one down) and a neutron (one up, two down) from them.",
 ["Quarks and leptons", "Forces as exchange", "The Higgs and the open questions"], """
ask: What is everything made of? People have asked that for two and a half thousand years. Today, the answer fits on one table.
you1: Begin with yourself. Molecules, atoms, nuclei, protons. And inside a proton, quarks. Two up, and one down.
fir: Up, down, and the electron. From these three, everything is made that you can touch. Add the neutrino. It hardly ever does anything. Sixty billion of them fly through your thumbnail each second.
gen: And then something strange. All that is there again, only heavier. And then a third time, heavier still. Charm, strange, and the muon. Top, bottom, and the tau. When the muon was found, a physicist asked, who ordered that?
six: Six quarks, six leptons. Twelve pieces of matter. And for each one, there is an antiparticle.
for: And what holds them together? In this picture, forces are an exchange. Like two people on the ice, who throw a ball to each other. They drift apart.
pho: For electricity, it is the photon. It has no mass. So it reaches as far as you like.
glu: For the strong force, the gluon. It holds the quarks. And it pulls more, the further they are apart. Tear at them, and new ones appear. Nobody has ever seen a quark alone.
wea: For the weak force, W and Z. They are heavy. So their reach is tiny. They can turn a down into an up. That is beta decay. Without them, the sun would not burn.
hig: One question was left. Where does the mass come from? In nineteen sixty-four, Peter Higgs and others had an idea. A field, that fills all of space. Whoever feels it, has mass. Whoever does not, runs with the speed of light.
lhc: If you hit this field hard, it should ring. In twenty twelve, it did. In a ring of twenty-seven kilometres, near Geneva. The last piece was found.
tes: How good is this theory? For the electron, it predicts the strength of its magnet. Theory and measurement agree to about twelve digits. Nothing in science is more exact.
mis: And still, it cannot be the end. Gravity is missing.
dar: The dark matter is missing. The mass of the neutrinos is not in there. And nobody knows why there are three families.
ant: And why are we here at all? In the big bang, matter and antimatter should have been made equally. And then nothing would be left. But a little was left over. One in a billion. That is us.
wai: So a new physics is waiting somewhere. Perhaps you will find it.
trap: The Higgs gives mass to quarks and electrons. But most of your weight does not come from there. It comes from the energy in the protons. You remember, E is m c squared.
you: Now you. The up quark has two thirds of a charge, and the down has minus one third. What does a neutron have, with one up and two down?
yes: Two thirds, minus one third, minus one third. Zero.
end: Seventeen particles, one table. And many empty places at the edge.
""", [("lhc:found", "ding"), ("mis:missing", "oops", .3), ("trap", "oops", .3), ("yes:zero", "ding")], ["standard model", "quarks and leptons", "higgs boson", "particle physics"])

script("18.38-dark-matter-and-dark-energy", "The dark universe", "95 Percent of Everything Is Missing | Age 18 Physics",
 "Galaxies spin too fast, light bends too much, and space grows faster and faster. Something is out there that no telescope has ever seen.",
 "on a very dark, clear night, look for the band of the Milky Way. Every star you see belongs to the bright five percent.",
 ["Rotation curves", "Lenses and colliding clusters", "The accelerating universe"], """
ask: How do you weigh a galaxy? You look at how fast its stars go round. Kepler and Newton do the rest.
kep: In the solar system, it is simple. The further out, the slower. Neptune crawls. The speed falls with one over the root of r.
exp: In a galaxy, most of the light is in the middle. So the stars at the edge should crawl, too.
rub: In the nineteen seventies, Vera Rubin measured it. And the curve did not fall. It stayed flat. Far out, the stars are much too fast. They should fly away.
mas: Unless there is much more mass than we can see. An enormous, dark ball, in which the bright galaxy floats like a coin. Dark matter.
len: Could it be a mistake? Look at light. Mass bends it. Far galaxies are pulled into arcs, behind a cluster. And from the arcs, you can weigh it. Again, five times too much.
bul: And then the bullet cluster. Two clusters flew through each other. The gas crashed, and got stuck in the middle. But the weight flew on. So most of the mass is not where the gas is. It just goes through.
wha: What is it? No normal atoms. It does not shine, and it casts no shadow. Perhaps a new particle. Deep under mountains, people wait for a single hit. So far, in vain.
alt: Some say, perhaps the law of gravity is wrong at the edge. That fits many galaxies well. But not the clusters. It is still being argued about.
nee: Without dark matter, we would not be here. It fell together first. And the gas fell into its valleys. There, the galaxies grew.
ene: Now the second riddle. Space expands. And gravity should brake that. In nineteen ninety-eight, two teams wanted to measure how much. With exploding stars.
acc: The stars were too faint. So too far away. It does not get slower. It gets faster! Nobody had expected that. In twenty eleven, there was the Nobel Prize.
dar: Something pushes. We call it dark energy. Perhaps it is the energy of empty space itself. It does not get thinner when space grows. So in the end, it wins.
wor: But if you calculate it, with quantum physics, the result is wrong. By up to a hundred and twenty zeros. The worst guess in the history of physics.
pie: So this is the budget. Sixty-eight percent dark energy. Twenty-seven percent dark matter. And five percent, all that we know. Stars, planets, you.
new: New telescopes are measuring it right now. There are first hints that dark energy may change with time. Hints, not proof.
trap: Dark does not mean black. A black cloud, you would see. It would hide the stars. This stuff is transparent. Light simply goes through.
you: Now you. A star far out circles twice as fast as the visible mass allows. How many times too much mass is there?
yes: Mass goes with the speed squared. So four times as much as we see.
end: We have only read five percent of the book.
""", [("rub:flat", "oops", .3), ("acc:faster", "tick"), ("trap", "oops", .3), ("yes:four", "ding")], ["dark matter", "dark energy", "galaxy rotation curves", "accelerating universe"])

script("18.39-chaos", "Chaos", "One Hair Apart, a World Apart | Age 18 Physics",
 "Two pendulums, let go from almost the same place. For a few seconds they are twins. Then each goes its own way. No chance is involved.",
 "drop two paper strips from the same height in exactly the same way. How long do they fall alike?",
 ["Sensitive dependence", "The logistic map", "Order inside chaos"], """
ask: Laplace dreamed that whoever knows all places and speeds, knows the future. The equations are exact. So why can nobody say what the weather will be in a month?
two: Here are two double pendulums. We let both go from the same place. Nearly. They are one thousandth of a degree apart.
twi: They swing like twins. One second. Two. Five. And then, suddenly, each goes its own way. And they never find each other again.
nob: There is no chance in it. No dice. Each one follows its equation, exactly. And still, you cannot predict it.
lor: Edward Lorenz found that, in nineteen sixty-one. He wanted to repeat a weather calculation. And to save time, he typed in nought point five nought six, instead of nought point five nought six one two seven.
cof: He went to get a coffee. When he came back, the weather was completely different. He first thought that the machine was broken.
exp: The error grows exponentially. It doubles, and doubles. For the weather, about every two days. So with a ten times better measurement, you do not win ten times as many days. Only about a week.
but: The flap of a butterfly in Brazil. Could it set off a tornado in Texas? That was the title of a talk of his. Since then, it is called the butterfly effect.
sim: And it does not need much. One line is enough. x becomes r, times x, times one minus x. Take it as rabbits. Many have many young, but too many get hungry.
smo: With r equal to two point eight, the number settles down. At three point two, it jumps between two values. At three point five, between four. Then eight. Sixteen.
cha: And at three point six, it is chaos. The number never repeats. Out of a parabola, that you drew when you were fifteen!
fei: Mitchell Feigenbaum looked at the distances between those splits. Each one is four point six six nine times shorter than the last. And the same number comes up in dripping taps, and in lasers. Order, in the middle of chaos.
att: And Lorenz's weather, drawn in space, never leaves a certain shape. It looks like a butterfly. You do not know where you are on it. But you know that you are on it.
cli: That is why you can say something about the climate, but not about the third of July. The point is unknown. The shape is known.
sol: Even our solar system is a little chaotic. Over a hundred million years, nobody can say where the Earth stands. But do not worry about today.
use: And your heart? A little bit of irregularity is healthy.
trap: Chaos is not the same as chance. Start twice from exactly the same place, and you get exactly the same. But in the real world, exactly does not exist.
you: Now you. An error doubles each day. By how much has it grown after ten days?
yes: Two to the ten. About a thousand times.
end: The future is fixed. And yet it stays a surprise.
""", [("twi:suddenly", "tick"), ("cha:chaos", "ding"), ("trap", "oops", .3), ("yes:thousand", "ding")], ["chaos theory", "butterfly effect", "logistic map", "double pendulum"])

script("18.40-groups-and-symmetry", "Groups", "What Leaves a Snowflake the Same | Age 18 Math",
 "Turn a snowflake by sixty degrees and nothing seems to have happened. Collect all such moves and you hold a group, one of the deepest ideas in mathematics.",
 "cut a paper square, number its corners on both sides, and find all eight ways to put it back into its outline.",
 ["Symmetry as a move", "The rules of a group", "Subgroups, order and a famous proof"], """
ask: Why is a snowflake beautiful? Because it is symmetric, you say. But what does that mean, exactly? And can you calculate with it?
mov: Close your eyes. I turn the snowflake by sixty degrees. Open them. You notice nothing. That is a symmetry. A move that leaves everything as it was.
cou: How many are there? Six turns. And six mirrors. Twelve in all.
sma: Let us take something smaller. A triangle, with the corners a, b, c. Three turns, by nought, a hundred and twenty, and two hundred and forty degrees. And three flips. Six moves.
mul: And now the idea. You can multiply moves. First one, then the other. And the result is always one of the six.
rul: Four rules. Two moves together are again a move. The brackets do not matter. There is one that does nothing. And each one can be undone. Whoever obeys these, is a group.
ord: But look! First turn, then flip. And now, first flip, then turn. The corners stand differently. So here, a times b is not b times a.
exa: Groups are everywhere. The whole numbers, with plus. The hours of a clock. Twelve hours do nothing. The turns of a ball. And the moves of a Rubik's cube, forty-three billion billion of them.
sam: And now the magic. A triangle with its six moves, and three cups that you swap around. They have the same table. So they are the same group. What you know about one, you know about the other.
sub: Inside a group, there are smaller ones. The three turns alone, they are a group. The flips alone are not. Two flips make a turn.
lag: And here is a theorem. The size of a subgroup always divides the size of the group. In a group of six, there can be one with three, or two. But never with four.
use: So if someone has a group with seven elements, then you know at once, there is nothing inside. Seven is prime.
cry: Crystals can only be built in two hundred and thirty ways. And patterns on a wall, in seventeen. The Alhambra shows nearly all of them. Mathematicians counted that, with groups.
gal: And Evariste Galois was only twenty, when he died in a duel. He had used groups to show, why there is no formula for equations with x to the five.
key: Today, the lock in your browser is a group. Points on a curve, that you can add. Easy forwards, nearly impossible backwards.
phy: And in physics, each force belongs to a group. In the next lesson, you will see why symmetries are more than pretty.
trap: Do not forget the move that does nothing. It counts. Without it, you do not have a group.
you: Now you. How many symmetries does a square have, with turns and flips?
yes: Four turns, and four flips. Eight.
end: Do not look at the thing. Look at what you may do with it.
""", [("ord:differently", "oops", .3), ("lag:divides", "ding"), ("trap", "oops", .3), ("yes:eight", "ding")], ["group theory", "symmetry", "lagrange theorem", "abstract algebra"])

script("18.41-symmetry-and-conservation", "Noether's idea", "Why Energy Is Conserved | Age 18 Physics",
 "Energy, momentum and spin do not just happen to stay the same. Emmy Noether found the reason in 1918: each one comes from a symmetry.",
 "play billiards or marbles in two different places in the room, or on two different days. Which rules change?",
 ["Symmetries of the laws", "Noether's theorem", "Why it leads modern physics"], """
ask: Energy is conserved. Momentum is conserved. You have used that for years. But did you ever ask, why? Is it just so?
emm: The answer was found by Emmy Noether, in nineteen eighteen. At first, she was not allowed to teach in her own name, because she was a woman. Einstein called her a genius.
sym: Her idea begins with symmetry. But not that of a snowflake. That of the laws themselves.
pla: Do an experiment here. And then the same one, two metres further on. The result is the same. The laws do not care where you are. That is a symmetry.
tim: Do it today, and do it tomorrow. The same. The laws do not care when.
dir: Turn the whole laboratory round. The same again. They do not care about the direction.
the: And now her theorem. To each such smooth symmetry, there belongs something that is conserved. Always.
spa: Because the place does not matter, momentum is conserved. Because the time does not matter, energy is conserved. Because the direction does not matter, angular momentum is conserved.
how: How can that be? Remember the Lagrangian. If a coordinate is missing in it, then its momentum stays. And missing means, you can shift it, and nothing changes.
pro: In one line. The change of p by time, is the slope of L by x. If shifting changes nothing, the slope is zero. So p stays. That is the whole proof, in the simplest case.
ene: You can see it with a picture. Suppose gravity were weaker on Mondays. You lift a stone on Monday, cheaply. And let it fall on Tuesday. You would gain energy, from nothing. So if energy is to be conserved, the law must not change with time.
bro: The other way round, as well. On a hill, the place does matter. So the momentum of the ball does not stay. The hill breaks the symmetry.
uni: And the universe as a whole? It expands. Today is not like yesterday. So for the whole of it, energy need not be conserved. Light, that travels for billions of years, really does lose energy.
cha: Electric charge is conserved, too. Which symmetry belongs to that? The arrow of the wave function. If you turn all of the arrows by the same angle, nobody notices.
gau: Then somebody asked, what if you turn them differently at each place? For that to work, you need a new field. And that is precisely the electromagnetic one. Light comes out of a symmetry!
sta: The strong and the weak force come about in the same way. So today, one does not look for forces. One looks for symmetries.
trap: It must be a smooth symmetry, one that you can turn a little bit. A mirror is not. For that, this theorem gives you nothing.
you: Now you. A ball rolls on a table that is quite even, and endless, to the east. What is conserved?
yes: Its momentum towards the east. Because shifting changes nothing.
end: What stays the same, tells you what does not matter. And the other way round.
""", [("the:theorem", "tick"), ("spa:conserved", "ding"), ("trap", "oops", .3), ("yes:momentum", "ding")], ["noether's theorem", "symmetry", "conservation laws", "emmy noether"])

script("18.42-proof-and-what-cannot-be-proved", "What cannot be proved", "Some Infinities Are Bigger | Age 18 Math",
 "Euclid proved that primes never end. Cantor found sizes of infinity. Gödel showed that some truths can never be proved. Three proofs, three shocks.",
 "write 'the sentence on the other side is true' and 'the sentence on the other side is false' on two sides of a card.",
 ["What a proof is", "Cantor's diagonal", "Gödel's limit"], """
ask: In physics, an experiment decides. In mathematics, only a proof does. And it holds for ever. But is there a proof for everything that is true?
euc: Begin with the oldest one. How many primes are there? Suppose, only finitely many. Multiply them all, and add one.
rem: This number leaves the remainder one, with each of them. So none of them divides it. So there is another prime. A contradiction. There are infinitely many. Two thousand three hundred years old, and not one scratch.
inf: Now, infinity itself. How do you compare two infinite sets? As a child does, who cannot count. One from here, one from there. If it comes out even, they are equally large.
eve: So, one and two. Two and four. Three and six. Each number finds its partner. There are just as many even numbers, as there are whole numbers! Galileo was already puzzled by that.
fra: And fractions? They lie so close together. But you can walk through them in a zigzag. One after the other. So you can count them. Again, equally many.
rea: So is all infinity the same? Georg Cantor thought about the points on a line. All the decimals between nought and one. Suppose you had a list of all of them.
dia: Take the first digit of the first one. And change it. The second digit of the second. Change it. The third of the third. And so on, down the diagonal.
new: The new number is not the first. There, it has a different first digit. It is not the second either. It is nowhere on the list! But the list was complete. So there is no such list.
big: There are more points on a line, than there are whole numbers. One infinity is larger than the other. And above that, there is another. And it never ends.
hil: David Hilbert was thrilled. And he had a dream. A few basic sentences, clear rules. And from them, everything true should follow. We must know, we will know, he said, in nineteen thirty.
god: One day before, in the same city, a shy man of twenty-four had said something. Kurt Gödel. Hardly anybody listened.
sen: He built a sentence, out of numbers alone, that says of itself, I cannot be proved.
two: Think it over. If you could prove it, it would be false. Then the rules would prove something false. If you cannot, then it is true. So either the rules are broken, or something true cannot be proved.
alw: You could add it as a new rule. But then you can build a new sentence like it. There is always one left over.
tur: Alan Turing showed the same for computers. No program can say, for all programs, whether they will ever stop. So the first limit of computers was known, before there were any.
exa: It touches real questions. Is there an infinity between the whole numbers and the line? From our usual rules, you can prove neither yes nor no.
trap: That does not mean that everything is uncertain. Two plus two stays four. What is proved, is proved. It only means, that we will never be finished.
you: Now you. Multiply two, three, and five, and add one. Does two, three or five divide the result?
yes: Thirty-one. No. There is always one left over.
end: Mathematics knows its own limits. It has even proved them.
""", [("rem:contradiction", "ding"), ("new:nowhere", "tick"), ("trap", "oops", .3), ("yes:no", "ding")], ["mathematical proof", "cantor diagonal argument", "godel incompleteness", "infinity"])

script("18.43-simulating-physics", "Simulating physics", "A Planet System in Ten Lines | Age 18 Physics",
 "Most equations cannot be solved on paper. A computer takes tiny steps instead. Ten lines of Python make planets fly, and one swapped line keeps them there.",
 "type the ten lines into a free Python app and change one number. What happens if the planet starts a little faster?",
 ["From equation to steps", "Why Euler's planet flies away", "Checking a simulation"], """
ask: Three bodies pull at each other. For that, there is no neat formula. But spacecraft fly to Jupiter all the same. How?
ide: The idea is very old. Leonhard Euler already had it. If you know now, and you know the change, then you know the next moment. Nearly.
ste: So take small steps. Three lines are enough. Work out the force. Change the speed. Change the place. And again. A computer does that a million times, and does not get bored.
cod: Here is the program. Start at x equal to one, y equal to nought. The speed, one, upwards. The step, a hundredth.
loo: Then a loop. r is the distance. The acceleration, minus the place, over r to the three. That is all of Newton's gravity, in one line.
upd: And now two short lines. Place plus speed, times d t. Speed plus acceleration, times d t. Draw a dot. Done. Let us start it.
fly: Look. It circles! But not quite. With each round, it gets a little further out. A real planet does not do that.
why: Why? Each step goes straight on, along the tangent. And the tangent always lies outside of the circle. So Euler's planet gains energy, from nothing. A small mistake, always in the same direction.
tri: Smaller steps help. But there is a trick, that costs nothing at all. Swap the two lines. First the speed. And then the place, with the new speed.
sta: One swapped line. And the orbit stays closed, for thousands of rounds. The energy trembles a little. But it does not run away.
rea: That is no accident. This method keeps something that nature keeps, too. A good simulation has the same symmetries as the law.
che: And how do you know that you can trust it? Three tests. Take half the step. Does the result stay the same? Is the energy conserved? And do you get the right answer, where you know it?
mor: Now add a second planet. A moon. A third sun. Only one more line each. And you see something that nobody has ever worked out on paper.
wea: The weather report does the same. The Earth is covered with a net of boxes. In each one, the same equations. Billions of steps, every few hours.
use: Crash tests, bridges, new medicines, the flow around a wing. First it happens in the computer. Then in the world.
sci: So there is now a third way to do science. Theory, experiment, and simulation.
trap: A nice picture is not a proof. The computer calculates everything that you tell it to. Even nonsense. Always check.
you: Now you. x is ten, the speed is three, the step is nought point one. What is the next x?
yes: Ten, plus nought point three. Ten point three.
end: Ten lines, and you have your own universe. Go on, change something!
""", [("fly:further", "oops", .3), ("sta:closed", "ding"), ("trap", "oops", .3), ("yes:ten#2", "ding")], ["physics simulation", "python", "euler method", "n-body problem"])

script("18.44-what-we-still-do-not-know", "What we do not know", "The Last Lesson Is a List of Questions | Age 18 Physics",
 "From counting to three to the edge of knowledge. The last lesson of this course does not have answers. It has questions, and a place for you.",
 "write down one question that nobody could answer for you so far, and keep the paper for ten years.",
 ["The big open questions", "How far this course has come", "How to go on"], """
ask: This is the last lesson. And it is different. Today, I will not explain anything to you. Today, I will tell you what nobody knows.
one: What is dark matter? It holds each galaxy together. And we do not know what it is.
two: What is dark energy? It is the largest part of everything. And we do not know what it is, either.
thr: How do gravity and quantum physics fit together? Both are right. And both cannot be right at the same time. In the middle of a black hole, they meet. And there, our formulas break.
fou: Why is there something at all? Matter and antimatter should have wiped each other out. A tiny rest was left. Why?
fiv: What was before the big bang? Was there a before? We do not even know if the question makes sense.
six: How did life begin? Out of dead matter came something that copies itself. It happened at least once. Perhaps only here. Perhaps everywhere.
sev: And how does your head do it? Eighty-six billion cells, all of them physics. And yet you feel something, while you look at this. How?
mat: In mathematics, a million dollars are waiting. For Riemann's idea about the primes. It has been open since eighteen fifty-nine.
sim: And some riddles are so simple, that a child can understand them. Take a number. If it is even, halve it. If it is odd, times three, plus one. Do you always end at one? Nobody can prove it.
bac: Now look back. It began with one, two, three. With a ball that rolls. With big and small.
way: Then came plus and times. Fractions. Letters that stand for numbers. Slopes and areas. And in the end, waves of chance, and bent time.
sam: And have you noticed? They were always the same few ideas. Cut it into small pieces. Look for what stays the same. Draw a picture. And ask, what if?
wro: Nobody who found something great, was always right. Kepler tried for years, with the wrong curve. Einstein got it wrong for a whole year. They only went on.
you1: You do not have to be a genius. You have to be curious. And stubborn. And you may ask, even if everybody else nods.
now: Everything you have learned here, was once on a list like this one. Until somebody could not leave it alone.
trap: One last trap. Never believe that everything has been found. In nineteen hundred, many thought that physics was nearly finished. Five years later, came Einstein.
you: Now you. For the last time, and this time without an answer from me. Which question will not leave you alone?
yes: Good. Then begin there.
end: Thank you for coming along. The rest of the way is yours.
""", [("bac:back", "tick"), ("trap", "oops", .3), ("yes:begin", "ding")], ["open questions in physics", "unsolved problems", "dark matter", "future of science"])
