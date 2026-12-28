#!/bin/sh
# Contact sheets of a video at the end of each spoken line: ./sheet.sh 01 out   makes out-1.jpg, out-2.jpg ... (16 pictures each)
cd "$(dirname "$0")"
node -e 'const w={};global.window=w;eval(require("fs").readFileSync(process.argv[1],"utf8"));console.log(Object.keys(w.CUES).map(k=>k+".end-0.1").join("\n"))' lessons/$1-*/assets/cues.js | split -l 16 - /tmp/sheet-$1-
i=1; for f in /tmp/sheet-$1-*; do ./t shots $1 $2-$i.jpg $(cat $f) & i=$((i+1)); done; wait; rm /tmp/sheet-$1-*
