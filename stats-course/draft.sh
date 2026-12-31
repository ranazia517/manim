#!/bin/bash
# Usage: ./draft.sh <module> <ids...>: draft pages, look for nearly empty stretches, make sheets /tmp/z-<id>.jpg
cd "$(dirname "$0")"; m=$1; shift
sed -i -E 's/([A-Za-z]+)-\[([a-z])\]/[\2]\1-/g' modules/m$m.mjs
./t draft $m "$@" 2>&1 | grep -v "^    at" || true
for i in "$@"; do rm -f /tmp/z-$i.jpg; ./t shots /tmp/z-$i.jpg $i 2>&1 | grep -iE "error|over|small|off" | head -8; done
node empty.mjs "$@"
