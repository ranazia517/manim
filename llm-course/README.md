# The ABC of LLMs

Source of the course videos: 26 modules (A to Z), 135 lessons, for every age.
The topic list is in `plan.json`. The videos are made with the tools of the math
course in `../course`. Read `../course/README.md` first: its set-up and house
style apply here too.

| File | What it does |
| --- | --- |
| `modules/mA.py` ... | Words, pictures and YouTube text, one file per module |
| `modules/kit.py` | Import this first: the page builder plus the robot, people, bubbles, tiles, car, cat |
| `thumbs/A.mjs` ... | Thumbnails, one file per module; `thumbs/kit.mjs` has shared pictures |
| `t` | Runs the tools: `./t voice`, `shots`, `check`, `thumbs`, `finish`, `record` |

## Make a module

1. Write the `script(...)` calls in `modules/mX.py`, slugs like `B1-talking-machines`, and run the file.
2. `./t voice <lesson>` for each lesson, two at a time. Then write the `page(...)` calls and run the file again.
3. `./t shots <lesson> sheet.jpg`, look at every frame, fix, repeat. Then `./t check <lesson>`: no errors.
4. Add `thumbs/X.mjs`, run `./t thumbs <lessons>`, look at them.
5. `./t finish <folder> <lessons>` renders and copies. Look at a few frames of the finished video.

6. Copy `<folder>/<lesson>` to `/mnt/project-files/llm-course/`. Put three files in the Drive folder:
   `<lesson>.mp4`, `<lesson>.srt` and `<lesson>-thumbnail.png`. Set `disableConversionToGoogleType` to
   true, or Drive turns the picture into a Google Doc. Then `./t links ...` writes `links.json`.

## House style, on top of the math course's

- A curious 10-year-old must be able to follow modules A to D, and any adult the rest. Short spoken
  sentences, everyday examples, every technical word explained when it first appears. 70 to 110 seconds.
- Show, then name. The picture must carry the idea with the sound off.
- The robot is the model. It is a program, so never show it as having real feelings or wishes.
- Real numbers only. Compute them with a small open model such as GPT-2 where possible, and say so.
- Models, prices, laws and rankings: check the maker's own page on the day, put the month and year on
  screen, and link the page in `refs`. Compare products fairly: same criteria for all, no favourite,
  no "best" without saying best at what and who measured it.
- Say what is not known. Where experts disagree, give both sides.
- YouTube titles end in `| ABC of LLMs A1`. No "<" or ">" in descriptions.
