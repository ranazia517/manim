#!/bin/sh
# Narrates, renders, checks and copies lessons, one after another: ./make.sh <module> 1.3 1.4 ...   Results go to /tmp/make-<lesson>.log
cd "$(dirname "$0")" || exit 1; m=$1; shift
./t voice "$m" "$@" > /tmp/make-voice.log 2>&1
for l in "$@"; do { node check.mjs "$l"; node thumbs.mjs "$l"; node render.mjs "$l"; python3 bare.py "$l"; ./sheet.sh "/tmp/sheet-$l.jpg" 8 "$l"; python3 finish.py /mnt/project-files/stats-course "$(ls lessons | grep "^$l-")"; echo done; } > "/tmp/make-$l.log" 2>&1; done
