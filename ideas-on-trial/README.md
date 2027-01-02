# Ideas on Trial

Source of vertical 45 to 60 second videos. Each one takes a piece of popular
advice, lets the viewer judge it, shows what a real study found, and ends with
a question to answer from memory.

An episode is a folder in `episodes/`: `script.json` holds the words, pauses and
sounds, `scene.js` draws the pictures, `youtube.json` has the title and text.
`stage.js` has what all episodes share: colours, students, countdown, captions.

```sh
python build.py episodes/001-read-it-again              # voice, sounds, timings, captions
node render.mjs episodes/001-read-it-again sheet.jpg    # contact sheet: look at every frame
node render.mjs episodes/001-read-it-again              # the video
```

It uses the voice of `../course` and the sounds of `../age-course`; see
`../course/README.md` for what to install. Videos are not kept in the repository.

## House rules

- Read the study itself, not a summary of it. Name it on screen with its size.
- Say where the advice does hold. "Half true" is a good verdict.
- Never copy sentences from a book, and never tell a story that did not happen.
- Each episode gets its own pictures. Only the opening tag, the countdown and
  the order are shared: YouTube does not pay for videos made from one template.
- No health, money or legal advice.
