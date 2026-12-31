#!/bin/bash
# Puts the committed source files of the course into the fork's main branch: ./merge.sh "Module 28"
# Pushes the branch, opens a pull request (or takes the open one), checks it, merges it, and brings the branch up to date.
# Stops without merging when something other than stats-course/ changed, a file is large, or GitHub reports a conflict.
set -euo pipefail; cd "$(dirname "$0")"
R=${REPO:-ranazia517/manim}; base=${BASE:-master}; what=${1:?what is in it, such as "Module 28"}
b=${BRANCH:-$(git rev-parse --abbrev-ref HEAD)}; stop() { echo "not merged: $*" >&2; exit 1; }
[ "$b" != "$base" ] || stop "work on a branch, not on $base"
git fetch -q origin "$base"
files=$(git diff --name-only "origin/$base...HEAD"); [ -n "$files" ] || { echo "nothing new to merge"; exit 0; }
other=$(grep -v '^stats-course/' <<<"$files" || true); [ -z "$other" ] || stop "files outside stats-course/: $other"
media=$(grep -E '\.(mp4|wav|zip|env)$' <<<"$files" || true); [ -z "$media" ] || stop "not source files: $media"
big=$(git ls-tree -r -l --full-tree HEAD stats-course | awk '$4 > 3000000' || true); [ -z "$big" ] || stop "large files: $big"
git push -q origin "HEAD:refs/heads/$b"; sha=$(git rev-parse HEAD)
n=$(gh api "repos/$R/pulls?state=open&head=${R%%/*}:$b&base=$base" --jq '.[0].number // empty')
if [ -z "$n" ]; then
  count=$(wc -l <<<"$files")
  body="${PR_HEAD:-}## Motivation
Keeps the source files of the statistics course in the main branch as its modules are finished.

## Proposed changes
- $what: $count files under \`stats-course/\` (lesson pages, narration text, captions, descriptions, thumbnails, Drive links, tools).

Nothing outside \`stats-course/\` changes. Videos and narration audio are not in git.

## Test
**Code**: \`./merge.sh \"$what\"\`

**Result**: only course files changed, none of them media or over 3 MB, and no conflict with \`$base\`.
${PR_FOOT:-}"
  n=$(gh api "repos/$R/pulls" -f title="Statistics course: $what" -f head="$b" -f base="$base" -f body="$body" --jq .number)
  gh api "repos/$R/issues/$n/assignees" -f "assignees[]=${R%%/*}" >/dev/null 2>&1 || true
  gh api "repos/$R/pulls/$n/requested_reviewers" -f "reviewers[]=${R%%/*}" >/dev/null 2>&1 || true
fi
echo "pull request https://github.com/$R/pull/$n"
if [ "$(gh api "repos/$R/pulls/$n" --jq .draft)" = true ]; then gh api -X POST "repos/$R/pulls/$n/ccr/ready_for_review" >/dev/null; fi
for i in 1 2 3 4 5 6; do m=$(gh api "repos/$R/pulls/$n" --jq '"\(.mergeable) \(.mergeable_state) \(.head.sha)"'); [ "$m" = "true clean $sha" ] && break; sleep 5; done
[ "$m" = "true clean $sha" ] || stop "GitHub says: $m"
gh api -X PUT "repos/$R/pulls/$n/merge" -f merge_method=merge -f sha="$sha" --jq .message
git fetch -q origin "$base"; git merge -q --ff-only "origin/$base"; git push -q origin "HEAD:refs/heads/$b"
git diff --quiet "origin/$base" HEAD -- . && echo "stats-course/ is the same in $base and here"
