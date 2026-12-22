#!/bin/sh
# Renders finished lessons, checks each video and copies its four files to a folder.
# Usage: course/finish.sh <folder> 1.1-what-ml-does-with-math [more lessons]
set -e
out=$1; shift
cd "$(dirname "$0")"
node thumbnails.mjs "$@" > /dev/null
for l in "$@"; do
  test -n "$SKIP_RENDER" || node render.mjs "$l"
  v=lessons/$l/$l.mp4
  want=$(grep -o 'TOTAL = [0-9.]*' "lessons/$l/assets/cues.js" | cut -c9-)
  got=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "$v")
  loud=$(ffmpeg -hide_banner -nostats -i "$v" -vn -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | tr -s ' ')
  ffmpeg -v error -i "$v" -f null - # fails if the video does not decode
  echo "$l: $got s, expected $want s, loudness$loud"
  mkdir -p "$out/$l"
  cp "$v" "lessons/$l/captions.srt" "lessons/$l/youtube.json" "lessons/$l/thumbnail.png" "$out/$l/"
  mv "$out/$l/captions.srt" "$out/$l/$l.srt"
done
