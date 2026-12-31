#!/bin/bash
# After a module is uploaded to Drive: records its links, commits and merges the source files into the main branch:
# ./done.sh <module> <zip id> <video ids in lesson order>   (TRAILER, PR_HEAD, PR_FOOT: optional text for the commit and pull request)
set -e; cd "$(dirname "$0")"; m=$1; z=$2; shift 2; n=1; ids=(); for v in "$@"; do ids+=("$m.$n" "$v"); n=$((n+1)); done
[ $((n-1)) = "$(ls lessons | grep -c "^$m\.")" ] || { echo "module $m needs $(ls lessons | grep -c "^$m\.") video ids"; exit 1; }
python3 drive.py ziplinks "$z" "${ids[@]}" | tail -n 1
git add lessons/"$m".*; git add -u -- . ':!lessons'
git commit -qm "Module $m rendered and in Drive${TRAILER:+

$TRAILER}"
./merge.sh "Module $m"
