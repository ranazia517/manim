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
Aim for 1,100 to 1,300 words, which is 7 to 8 minutes.
