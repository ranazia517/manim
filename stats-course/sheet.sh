#!/bin/sh
# One picture with frames of finished videos, a frame every N seconds: ./sheet.sh out.jpg N 1.1 1.2 ...
out=$1; n=$2; shift 2; d=$(mktemp -d); k=0
for l in "$@"; do f=$(ls lessons/$l-*/$l-*.mp4 | grep -v -e '-small.mp4'); ffmpeg -v error -i "$f" -vf "fps=1/$n,scale=384:-1,tile=8x20:padding=4" -frames:v 1 $d/$k.png; ffmpeg -v error -i $d/$k.png -vf "cropdetect=limit=8:round=2" -frames:v 1 -f null - ; convert $d/$k.png -trim $d/$k.png 2>/dev/null; k=$((k+1)); done
convert $d/*.png -append -quality 85 "$out" 2>/dev/null || cp $d/0.png "$out"; rm -r $d
