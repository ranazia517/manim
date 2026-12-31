# How to read the math in ML papers

A video course, from the first symbol to whole papers: 253 lessons in 20 modules.
Each lesson is a page that is a pure function of time. It is narrated, drawn frame by frame and turned into a video.

- `lessons.txt` is the plan. `python3 plan.py` turns it into `plan.json`.
- `modules/m<N>.mjs` holds the lessons of a module: words, drawings and the question at the end.
- `shared/paper.js` is the drawing kit (formulas with named parts, plots, tables, networks), `shared/paper.css` the look.

Setup: `sh setup.sh` fetches KaTeX and the fonts.

| Command | What it does |
|---|---|
| `./t draft 5 5.1 5.2` | builds lessons with guessed times and checks them for overlaps, empty scenes and text off the page |
| `./t shots out.jpg 5.1 5.2` | contact sheet of drafts |
| `./t all 5 5.1 5.2` | narration, thumbnails, video, copy to the finished folder |
| `./q 5 5.1 5.2` | the same, waiting in line behind other jobs |
| `./sheet.sh out.jpg 12 5.1` | contact sheet of finished videos, a frame every 12 seconds |
| `python3 drive.py list 5.1` | files to upload, `links` stores their addresses |

In narration, `[a]word` marks a moment. Drawings use it as `"a"`, `"a+0.5"`, or `"2"` for the second line.
Videos and audio are not kept in the repository.
