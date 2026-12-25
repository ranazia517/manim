# Math and physics, ages 3 to 18

Source of a video course with a playlist for each year of age. It uses the tools in `course/`.

- `lessons-*.txt` list every lesson; `python3 plan.py` turns them into `plan.json`.
- `modules/ageNN_words.py` holds the words, pauses and sounds of a year. Run it, then `./t voice <lesson>` narrates each lesson.
- `modules/ageNN_a.py` and on hold the pictures. Run them again after narrating, because the pages need the new times.
- `./t shots <lesson> out.jpg [moments]` makes a contact sheet, `node thumbs.mjs <lesson>` the thumbnail, `./t render <lesson>` the video.
- `shared/kids.js` draws the children, Pip the bird and the places; `shared/props.js` the animals and things.

Good to know:

- Listen to small sounds. The voice spells out words with no vowel, such as "Shh" and "Brr".
- `during("line")` is true while a line is spoken; stars from `burst` show only in frames that call it.
- Moments: `"line"`, `"line.end"`, `"line:word#2"`, each with one `+` or `-` in seconds.
