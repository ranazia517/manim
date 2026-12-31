#!/bin/sh
# Renders a narrated video, checks its length, sound and decoding, makes its thumbnail and copies its four files.
# Usage: ./finish.sh 01 [02 ...]     to /mnt/project-files/search-topics/<video>/ (or $OUT)
set -e
cd "$(dirname "$0")"; export COURSE=$PWD; out=${OUT:-/mnt/project-files/search-topics}
for n in "$@"; do
  l=$(cd lessons && ls -d "$n"-*); v=lessons/$l/$l.mp4
  node thumbs.mjs "$l"; node ../course/render.mjs "$l"
  want=$(grep -o 'TOTAL = [0-9.]*' "lessons/$l/assets/cues.js" | cut -c9-); got=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "$v")
  loud=$(ffmpeg -hide_banner -nostats -i "$v" -vn -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | tr -s ' ')
  ffmpeg -v error -i "$v" -f null -
  echo "$l: $got s, expected $want s, loudness$loud, $(stat -c %s "$v") bytes"
  mkdir -p "$out/$l"; cp "$v" "lessons/$l/youtube.json" "lessons/$l/thumbnail.png" "$out/$l/"; cp "lessons/$l/captions.srt" "$out/$l/$l.srt"
done
