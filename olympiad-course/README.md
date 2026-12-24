# Math and physics olympiad courses, from zero

Source for two video courses that take a child who knows nothing to olympiad
level. `plan.json` holds all 706 lessons (344 math, 362 physics). Stage A
(M1 to M5 and P1 to P5, 118 lessons) is written here.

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
./make.sh m1 M1.2                 # words, voice, pictures, check
./t shots M1.2 sheet.jpg          # contact sheet, to look at
./t finish <output folder> M1.2   # video, captions, thumbnail
```

Rendering, the characters and the sounds are shared with `course/` and
`age-course/`; see `course/README.md` for what must be installed. Videos are not
kept in the repository.
