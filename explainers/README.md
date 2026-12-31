# Explainers

Short explainer videos on the math and physics questions people search for. One question per video.

One module is one video: `modules/<number>.mjs` holds the words, the marks inside the words (`[a!pop]word`) and the drawing of each scene.
Drawing helpers live in `shared/explain.js`, on top of `../olympiad-course/shared/olym.js`.

    ./t build 07 && ./t draft 07 && ./t build 07   # page with silent timings
    ./t check 07                                   # overlaps, broken lines, empty scenes
    ./sheet.sh 07 /tmp/v07                         # one picture for the end of each spoken line
    python3 voice.py <lesson folder>               # narration and sounds, writes the real timings
    ./t build 07 && ./finish.sh 07                 # thumbnail, video, checks, copy to $OUT

After changing words, delete `lessons/<lesson>/assets/cues.js` and start again with `build` and `draft`.
`node check.mjs --empty <lesson folder> ...` only looks for empty pages, and is quick for many videos.
Aim for 850 to 1,050 words, which is 5.5 to 7 minutes.

A video or a scene with `night: true` is dark, and the letters for colours then stand for lighter ones.
`thumb: { scene, at, view: [x, y, width], words, y, size, col }` makes the thumbnail from the picture at a moment; the words of the scene are left out. `scene` counts from 0.
`s.plot(x, y, w, h, { x, y, in, out })` draws axes; `y` is the top. In `fn` and `each`, `t` is the time of the whole video; `s.at("a")` gives the time of a mark.
When everything on a page has gone and the next thing comes later, the last picture stays until then. A scene that begins empty shows its `chapter`.
