#!/bin/sh
# Check a finished MP4 and lay out one frame a second. Usage: sh check_video.sh NNN-name sheet.jpg
V="$1/$1.mp4"; ls -l "$V"
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of compact "$V"
ffmpeg -v error -i "$V" -f null - && echo "decodes"
ffmpeg -hide_banner -nostats -i "$V" -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E " I:|Peak:"
ffmpeg -v error -y -i "$V" -vf "fps=1,scale=200:-1,tile=10x6:padding=3" -frames:v 1 -update 1 "$2"
