# O Level and A Level courses (Cambridge)

Five courses, 440 lessons: OM (Mathematics 4024), OA (Additional Mathematics 4037), OP (Physics 5054),
AM (A Level Mathematics 9709), AP (A Level Physics 9702). `plan.txt` is the source of the lesson list;
`python3 plan.py` turns it into `plan.json`.

## Making a lesson

    sh setup.sh                    # once in a new container: fonts, KaTeX, GSAP. The voice: see "Set up" in ../course/README.md
    (write modules/AM1.2.mjs)
    ./t look AM1.2                 # guessed times: checks overlaps, writes /tmp/look-AM1.2-1.jpg ... Look at every sheet.
    ./t shots AM1.2 /tmp/x.jpg s3l2.end s0l1+4    # single moments
    ./t make AM1.2 AM1.3 ...       # voice, build, check, thumbnail, video, copy to $OUT; about 4 minutes each. Run in the background.

Google Drive: `python3 drive.py list AM1.2 ...`, the batch action of the Drive connector, `python3 drive.py put ids.txt AM1.2 ...` (see drive.py).

Voices and videos each take a lock, so only one of each runs at a time. Then look at frames of the finished video: `./frames.sh AM1.2`.

## Thumbnails

The drawing gets the left side, whole; the words get a dark panel on the right, so nothing covers anything. `thumb: { scene, at, view, words: ["white", "yellow"] }`:
the picture takes what lies in the left two thirds of `view` at that moment, and everything that lies on it, and makes it as large as it fits.
If something is missing or too much, give `focus: [x, y, width, height]` (page units); if no moment of the lesson makes a good picture, give a small drawing
of its own: `thumb: { words, draw: (s) => {...} }` with every `.in(0.1)`. Words: short ones (one long word gets small); `&nbsp;` keeps two together.
`./t thumbs AM1.1 AM1.2 ...` makes them again without a new video, copies them to $OUT when the lesson is there, and makes a sheet: LOOK at every one. After a change in a module run `node build.mjs ID` first.

## A module

`lesson({ yt, about, learn, tags, refs, thumb, js, scenes })`; read `modules/AM1.1.mjs` (maths) and `modules/OP1.1.mjs`
(physics, with its own drawings in `js`). Pattern: hook, idea or show, rule, two or three worked examples (ex), trap, exam, recap.
About 1,100 to 1,500 words, 7 to 12 minutes; the last lesson of a unit works through exam-style questions, written by us.

- `k`: hook idea show rule ex exam trap recap. `chapter`: the name in the YouTube chapters. `tag`: the ribbon.
- `say`: spoken lines, numbers and symbols written as words. `[a]word` marks a moment; `[a!pop*0.4]word` adds a sound
  (names in ../age-course/sounds.py). `["Pause the video.", 8]` waits 8 seconds and shows a clock.
- Moments in drawings: `"a"`, `"a+0.5"`, `"3"` (third line), `"3+1.2"`, `"3.end"`, a number (seconds of the scene).
- `q`, `marks`: the question card. `work: [[moment, tex, "M1", note], ...]`: the solution; tex starting with `!` is a
  highlighted answer, `#` is plain words. `lay: { size, gap }` when it gets long. `points`, `wrong`, `right`. `traps: [[moment, wrong tex, moment, right tex], ...]` for the trap scene.
- `draw: (s) => {...}`: x 0 to 1920, y 0 to 1080. Beside `work`, stay right of x = 1200. Used most: `s.t` text, `s.f` formula with
  `\p{name}{}` parts (`.hl .show .note`), `s.ax` graph (`.curve .live .area .pt .run .seg .vec .t .circ .corner`; `eq: true` for the same scale on both axes), `s.val` moving value, `s.path` a path that changes, `s.arcd` arcs and sectors,
  `s.box .dot .ln .arr .poly .ang .seg .vec .card .tree .num .g`. Every thing takes `.in(moment)`, `.out`, `.mv`, `.fd`, `.pulse`.
- TeX macros: `\u{kg}` unit, `\d`, `\dd{}`, `\v{}` bold vector, `\vv{AB}`, `\col{}`, `\so`, `\E`, `\P`, `\Var`.
- g is 9.8 in OP, 9.81 in AP, 10 in the mechanics of AM.

Videos, voices and pictures are never committed.

## The letter a in the voice
The voice reads a lone "a" as the article ("uh"). `build.mjs` finds the places where it is a letter ("two a plus d", "point A", "Part a.") and gives the voice
"eigh"; captions keep the a. The rules look at the next word (`NEXT`), so they can miss one ("a sine b x"): write `a~` there. The other way round, "a k" or "a x" as an
article plus a letter is taken for two letters: write "a letter k" or "a value of x". See all lines that changed: `grep '"say"' lessons/<ID>-*/script.json`.
A mark may stand on the letter itself (`[a]a.`): the timings call the spoken "eigh" "a" again.
