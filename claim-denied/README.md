# Claim Denied

Vertical paper cut-out Shorts. A deadpan insurance adjuster looks into a real plan that went absurdly wrong.
Each episode is a page whose picture depends only on the time, like the lessons in `course/`.
`001-whale` is self-contained. Later episodes share `kit/` (drawing, captions, closing form, sound); `002-bats` is the example to copy.

## Make an episode

1. Take the next story from `backlog.md`. Open at least two good sources and check every fact in the script. Write them in `sources.md`.
2. `NNN-name/lines.json` (one spoken line per row, `A` is the adjuster), `voices.json`, and `index.html` copied from `kit/page.html`. Aim for 30 to 50 seconds, 90 to 130 words.
3. `node voice.mjs NNN-name [line ids]`, then `node check_voice.mjs NNN-name`. Reword and re-record any line that is misheard. Harmless differences are fine (firebombs, hangar).
4. `build_audio.py`: pauses, events (`e.EV`, always with `stamp`), effects and a tune of its own. Run it.
5. `scenes.js`: characters, props and scenes, then `episode({ no, quiet, chipOff, scenes })`. Draw crowds with `lite()`, or frames become very slow.
6. `node shots.mjs NNN-name sheet.jpg a1+.3 g3:14 stamp+1.6 ...`: look at every scene. Text must fit its sign, captions must not hide the joke, nothing may be cut off.
7. `node render.mjs NNN-name` (about four minutes, in the background), then check the MP4: length, decoding, about -15 LUFS, one frame a second.
8. Publish `meta.json`: Zapier "Make API Mutating Request", POST to `https://www.googleapis.com/upload/youtube/v3/videos` (`uploadType=resumable`, `part=snippet,status`, `notifySubscribers=false`), then `curl -X PUT` the file to the returned address. Add it to playlist `PLU1DA4Qr3EJc` (`playlistItems`), send `captions.srt` the same way (`captions`), and confirm it is processed and scheduled for its own hour (see Rules). List the story in `backlog.md` with its video id.

## Rules

- Do not name or draw real people. The dialogue is invented; the events must be true. The description says so.
- Joke about the decision, never about victims. Skip stories where people died, unless the deaths are not part of the joke and it can be told kindly.
- Change the claimant, the way the story unfolds, the look, the music and the verdict every time. YouTube does not pay for interchangeable videos.
- The first word comes at about 0.12 s, and the first line states the strange fact ("Something melted my car", not "Name, please"). In the first 30 Shorts, those had a median of 1,065 views; those with 0.35 s or more of quiet first had 98. `python3 faststart.py NNN-name` cuts the quiet start of a finished one.
- No wolves, animals in suits, noir, or marketing exposés.
- Twelve Shorts a day, alternating hour by hour with the micro_learning project's twelve (user, 28 Dec 2026: "a short every hour"; before that, ten a day from 28 Dec, and one every hour before that). Our slots are the even UTC hours: 00, 02, 04, 06, 08, 10, 12, 14, 16, 18, 20 and 22:00 UTC (odd hours in Istanbul), one Short each, never more than 12 in a UTC day. The odd UTC hours belong to micro_learning. Upload every finished Short as soon as YouTube accepts it, with `"privacyStatus": "private"` and `"publishAt"` set to the next free slot (at least 15 minutes ahead); YouTube makes it public then. Extra finished Shorts wait for later days and stay in the Drive folder.
- ON HOLD, waiting for the user's answer (28 Dec 2026): its even-date hours overlap micro_learning's. Schedule nothing for 1 January or later until they answer. The plan was: US daytime test, 1 to 14 January 2027 (user, 28 Dec 2026): still ten a day. Odd dates keep the slots above. Even dates (2, 4, 6, 8, 10, 12, 14 Jan) use 14, 15, 16, 17, 18, 19, 20, 21, 22 and 23:00 UTC (5 PM to 2 AM Istanbul time). Never swap a Short between the groups after it is scheduled, and note any missed slot in backlog.md. Compare median views of the two groups on 17 January, each Short at the same age (72 hours if a count was saved, otherwise the 17 January count). From 15 January go back to the slots above unless the user says otherwise.
- Every finished MP4 is also kept in the private Google Drive folder "Claim Denied Shorts" (user, 25 Dec 2026), whether or not YouTube has taken it yet. The Drive connector refuses files over 7 MB, so open a resumable upload with the Zapier Drive request (`POST https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable`, folder id in `parents`), send the file with `curl -X PUT`, and compare the returned `md5Checksum` with the local file. The folder id is in the project memory.
- Not made for kids. Shorts count toward the channel's upload limit; ours are about 12 a day. If YouTube refuses one, stop uploading for that run, leave it under "waiting", and keep making the next ones.
- Keep keys, tokens and upload addresses out of this repository.

Font: Lilita One (SIL Open Font License). Voices: Kokoro. Sounds and music are synthesised by the scripts.
