# Math and physics olympiad courses, from zero

Source for two video courses that take a child who knows nothing to olympiad
level. `plan.json` holds all 706 lessons (344 math, 362 physics), and all of them
are written here: M1 to M28 and P1 to P33, in four stages (A to D) with one
module per country at the end of stage C.

Each lesson is about five minutes: a puzzle with a countdown, the idea, the
solution, one more problem, the usual trap, and three problems for the viewer.
Write lessons in `modules/`, one file per module. The folders in `lessons/` are
generated from them.

| File | What it does |
| --- | --- |
| `modules/*.mjs` | Words, pictures and YouTube text of each module's lessons |
| `shared/olym.js` | Drawing functions of the scenes |
| `build.mjs`, `voice.py`, `check.mjs`, `thumbs.mjs` | Pages, narration, overlap check, thumbnails |
| `t`, `make.sh` | Run these tools for one or more lessons |

```sh
./t draft M1.2                    # silent draft with a clock line, to look at fast
./make.sh m1 M1.2                 # words, voice, pictures, check
./t shots M1.2 sheet.jpg          # contact sheet, to look at
./t finish <output folder> M1.2   # video, captions, thumbnail
```

In a lesson, `[a!pop]word` sets the moment `a` (with a sound) on that word, and
drawings start at a moment: `.in("a-1")`, `.in("2+3")` (paragraph 2, plus 3 s),
`.in(0.4)` (seconds after the scene starts). `tag` renames a scene's ribbon.
`shared/olym.js` also has graphs (`s.plot`), tables, circuits, fields, gases,
springs, waves, coils and geometry helpers (rotate, reflect, invert, centres).

Rendering, the characters and the sounds are shared with `course/` and
`age-course/`; see `course/README.md` for what must be installed. Videos are not
kept in the repository.
