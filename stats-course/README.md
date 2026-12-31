# Statistics for data analysis, from zero to expert

326 lessons in 30 modules (`lessons.txt`, `plan.json`). Each lesson is an HTML page that is a pure
function of time, narrated with a local Kokoro voice and rendered to a 1080p MP4.

1. `./setup.sh` once: browser libraries and fonts into `shared/vendor/`.
2. Write the lesson in `modules/m<module>.mjs`. `[a]word` in a line marks the moment a drawing waits for.
   Its thumbnail goes in `thumbs.mjs`.
3. `./t draft 1 1.1`: silent draft with guessed times, plus a check for empty screens and overlaps.
4. `./t shots out.jpg 1.1`: a sheet of pictures from the draft.
5. `./t all 1 1.1`: voice, thumbnail, video, and a copy in the project folder.
6. `./sheet.sh out.jpg 12 1.1`: a sheet of the finished video.
   `python3 bare.py 1.1` lists nearly empty stretches in it.
7. `python3 drive.py list 1.1`, upload, then `python3 drive.py links 1.1 VIDEO CAPTIONS THUMBNAIL`.

For a whole module: `./make.sh 28 28.1 28.2 ...`, then `./module.sh 28` (checks, zip, picture sheets), upload, then
`./done.sh 28 ZIP VIDEO VIDEO ...`. That records the Drive links, commits, and runs `./merge.sh "Module 28"`, which opens
a pull request with the new source files and merges it into `master`. It stops without merging when files outside
`stats-course/` changed, a file is media or over 3 MB, or GitHub reports a conflict. Use `./merge.sh "what changed"` alone
after any other committed change.

The voice needs a Python with `kokoro_onnx` and `soundfile` (set `VOICE_PYTHON`).
The kit started as a copy of `papers-course/`; `shared/stats.js` adds the statistics drawings.
Videos, narration and vendor files are not in git.
