# Claim Denied

Vertical paper cut-out Shorts. A deadpan insurance adjuster looks into a real plan that went absurdly wrong.
Each episode is a page whose picture depends only on the time, like the lessons in `course/`.

1. `lines.json`: the script, one spoken line per row (`A` adjuster, `O` owner).
2. `node voice.mjs 001-whale`: record the voices (Kokoro, free). Convert to 16-bit WAV, then check them against the script.
3. `python3 001-whale/build_audio.py`: timing, sound effects, music, word times and `captions.srt`.
4. `scenes.js`: the pictures. Open `index.html` and click to play.
5. `node shots.mjs 001-whale sheet.jpg 0.5 3 25`: look at chosen moments.
6. `node render.mjs 001-whale`: the MP4.

Rules: verify every fact with two sources; do not name or draw real people; change the claimant, structure and verdict every time.
Font: Lilita One (SIL Open Font License).
