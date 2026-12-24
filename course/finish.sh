#!/bin/sh
# Renders finished lessons, checks each video and copies its four files to a folder.
# A video too big for Google Drive's connector (about 7 MB) also gets a smaller
# copy, <folder>/<lesson>/drive/<lesson>.mp4: look at its thin lines and small
# text, upload it instead, and add "drive_copy": "reduced" to links.json.
# Usage: course/finish.sh <folder> 1.1-what-ml-does-with-math [more lessons]
set -e
out=$1; shift
cd "$(dirname "$0")"
home=${COURSE:-.} # another course: an absolute path
node "${THUMBS:-thumbnails.mjs}" "$@" > /dev/null
for l in "$@"; do
  test -n "$SKIP_RENDER" || node render.mjs "$l"
  v=$home/lessons/$l/$l.mp4
  want=$(grep -o 'TOTAL = [0-9.]*' "$home/lessons/$l/assets/cues.js" | cut -c9-)
  got=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "$v")
  loud=$(ffmpeg -hide_banner -nostats -i "$v" -vn -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | tr -s ' ')
  ffmpeg -v error -i "$v" -f null - # fails if the video does not decode
  echo "$l: $got s, expected $want s, loudness$loud"
  mkdir -p "$out/$l"
  cp "$v" "$home/lessons/$l/captions.srt" "$home/lessons/$l/youtube.json" "$home/lessons/$l/thumbnail.png" "$out/$l/"
  mv "$out/$l/captions.srt" "$out/$l/$l.srt"
  rm -f "$out/$l/drive/$l.mp4"
  if [ "$(stat -c %s "$v")" -gt 6500000 ]; then
    mkdir -p "$out/$l/drive"
    for crf in ${CRFS:-24 27 30 33}; do
      ffmpeg -v error -y -i "$v" -c:v libx264 -preset medium -crf $crf -tune animation -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 96k "/tmp/$l.mp4"
      test "$(stat -c %s "/tmp/$l.mp4")" -gt 6500000 || break
    done
    if [ "$(stat -c %s "/tmp/$l.mp4")" -gt 7000000 ]; then # very busy pictures: smaller size, fixed total
      rate=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v" | awk '{print int(6200000*8/$1/1000-100)}')
      ffmpeg -v error -y -i "$v" -vf scale=1280:-2 -c:v libx264 -preset medium -b:v ${rate}k -maxrate $((rate*2))k -bufsize $((rate*4))k -tune animation -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 96k "/tmp/$l.mp4"
      crf="720p"
    fi
    mv "/tmp/$l.mp4" "$out/$l/drive/$l.mp4"
    echo "$l: Drive copy at quality $crf, $(stat -c %s "$out/$l/drive/$l.mp4") bytes"
  fi
done
