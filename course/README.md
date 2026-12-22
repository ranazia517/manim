# Visual math for machine learning

Source for the course videos. The full topic list is in the
[course plan](https://claude.ai/artifact/UzYyqfNVAh4FbyKeq3BKMP).

Each lesson is a folder in `lessons/`, named by its number in the plan. Lessons
are [HyperFrames](https://github.com/heygen-com/hyperframes) projects: a web page
whose animation is rendered to video. They do not use manim.

| File | What it is |
| --- | --- |
| `script.json` | The narration, one line per idea. Edit this to change the words. |
| `index.html` | The animation. Every move is timed from a line's `id`. |
| `assets/cues.js`, `captions.srt` | Line timings and subtitles, written by `build_voice.py` |

## Make a video

Needs Node.js 22.19+, FFmpeg and Python 3.10+.

```sh
pip install kokoro-onnx soundfile
npx hyperframes@0.10.59 tts "Hello" -o /tmp/hello.wav   # first time only: downloads the voice

python course/build_voice.py course/lessons/2.4-dot-product
cd course/lessons/2.4-dot-product
npm run check
npm run render -- -o 2.4-dot-product.mp4
```

`voice.wav` and the MP4 are not committed. HyperFrames sends usage data unless
`DO_NOT_TRACK=1` is set.
