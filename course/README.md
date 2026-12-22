# Visual math for machine learning

Source for the course videos: 28 modules, 278 lessons. The full topic list is in
`plan.json`. The videos do not use manim.

Each lesson is a folder in `lessons/`, named by its number in the plan, and is a
[HyperFrames](https://github.com/heygen-com/hyperframes) project: a web page
whose animation becomes a video. Write lessons in `modules/`, one file per
module. The folder's `script.json`, `index.html`, `captions.srt`, `youtube.json`
and `assets/cues.js` are generated from it. (2.4 is older: its page is edited
by hand.)

| File | What it does |
| --- | --- |
| `modules/m01.py` to `m28.py` | Words, pictures and YouTube text of each module's lessons |
| `modules/drawing.py`, `modules/matrixkit.py`, `modules/data/` | Drawing helpers and data that some modules share |
| `build.py` | `script()` and `page()`, which the module files call |
| `build_voice.py` | Narration, word timings, captions and YouTube details |
| `shared/lesson.js`, `shared/lesson.css` | Drawing and timing functions, and the look |
| `shots.mjs` | Contact sheet of a lesson, for checking |
| `thumbnails.mjs` | Thumbnails: add a line per lesson |
| `render.mjs`, `finish.sh` | Render, check and copy the finished files |
| `record.py` | Excel record of all lessons |

## Set up

Needs Node.js 22.19+, Playwright with Chromium, FFmpeg and Python 3.10+.

```sh
pip install kokoro-onnx soundfile openpyxl
export DO_NOT_TRACK=1                                    # HyperFrames sends usage data without it
npx hyperframes@0.10.59 tts "Hello" -o /tmp/hello.wav   # first time only: downloads the voice
```

## Make a module

1. Write the `script(...)` calls in `modules/mNN.py` and run the file.
2. `python build_voice.py lessons/<lesson>` for each lesson. Two at a time is
   about right for 4 cores.
3. Write the `page(...)` calls and run the module file again. Run it after any
   new narration too, since the durations come from it.
4. Copy `shared/*` into each lesson's `assets/` if you changed it.
5. `node shots.mjs <lesson> sheet.jpg` and look at every frame. Fix, repeat.
6. `npx hyperframes@0.10.59 check` in each lesson folder: no errors.
7. Add thumbnails to `thumbnails.mjs`.
8. `./finish.sh <folder> <lessons>` renders at 1080p, 30 frames a second. The
   Drive connector refuses files over about 7 MB, so a bigger video also gets a
   smaller copy in `<folder>/<lesson>/drive/`. Check that its thin lines and
   small text look clean, upload that copy, and add `"drive_copy": "reduced"` to
   the lesson's `links.json`. The full-quality file stays in `<folder>/<lesson>/`.

`render.mjs` gives the same picture as `hyperframes render` (SSIM above 0.99 on
every frame compared) about four times faster, because it reuses frames in
which nothing moves.

## House style

- 75 to 120 seconds a lesson. One idea, one example that runs through it, told
  in short spoken sentences. Picture first, formula second.
- Start on the example, not on a definition. End with "Your turn": a question,
  a 3 to 5 second pause (`quiz`), the reply (`answer`), then one line to keep (`end`).
  Every lesson needs lines with those three ids.
- Say numbers as words, and only numbers you have computed. Check every claim,
  and give real references whose links open.
- Art on the left (x 95 to 1025), words on the right (`d()`, x from 1150, 680
  wide). Red is the main thing, blue the other, ochre what links them; ink for
  the rest. Text in ochre uses `shade`. No music.
- `d(top, class, html, from, to)`: `say` lines are 83 px a line, `eq` 106,
  `mid` 70. A `say` of more than about 22 characters wraps, so leave room below.
- Keep labels off lines and shapes. Never leave the screen empty for more than
  a second, and start each scene on the first word about it.
- Moments such as `"sum:eight"` must be words of that line, in lower case.
- All drawing is a pure function of time: no timers, no randomness without a
  fixed seed.
