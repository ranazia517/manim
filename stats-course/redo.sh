#!/bin/sh
# Renders lessons again that already have their voice: ./redo.sh 1.9 ...
cd "$(dirname "$0")" || exit 1
for l in "$@"; do { node check.mjs "$l"; node thumbs.mjs "$l"; node render.mjs "$l"; python3 bare.py "$l"; ./sheet.sh "/tmp/sheet-$l.jpg" 8 "$l"; python3 finish.py /mnt/project-files/stats-course "$(ls lessons | grep "^$l-")"; echo done; } > "/tmp/make-$l.log" 2>&1; done
