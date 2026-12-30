#!/bin/sh
# Pictures from a finished video, spread over its length: ./frames.sh AM1.1 [out.jpg]
v=$(ls lessons/"$1"-*/*.mp4) ; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v"); t=$(mktemp -d)
for i in 1 2 3 4 5 6 7 8 9 10 11 12; do echo "$i $(python3 -c "print($d*($i-0.35)/12)")"; done | xargs -P4 -L1 sh -c 'ffmpeg -v error -ss "$3" -i "$1" -frames:v 1 -vf scale=640:-1 "$0/$(printf %02d "$2").jpg"' "$t" "$v"
ffmpeg -v error -y -framerate 1 -pattern_type glob -i "$t/*.jpg" -vf tile=4x3:padding=6 -frames:v 1 "${2:-/tmp/frames-$1.jpg}"; rm -r "$t"
