#!/bin/bash
# Set up a FRESH cloud session for the 1954 Office work (see NOW.md § 0). Safe to run twice.
# Before running: clone the repo to /home/claude/dominican-liturgy and stage from the laptop (device_stage_files):
#   ~/Desktop/overnight/wip/env_1924.tgz                  book text + labels the builders read (/home/claude/labels, b24pages, b1924)
#   ~/Desktop/overnight/wip/<newest wip_*.tgz named in NOW.md>   unpushed work (patches, handoffs, helper tools)
#   ~/Desktop/overnight/results/eyecheck_breviarium_1924.jsonl   eye answers (the builders read it at the staged path)
#   optional: ~/Desktop/overnight/results/recheck.tar (word-recheck sheets); ~/Desktop/overnight/b1924/b1924_part01..07.pdf (page images)
# usage: bash tools/setup_session.sh [path to the wip tgz]      (D and T override /home/claude and /tmp, for testing only)
set -e
U=/mnt/user-data/uploads/Desktop/overnight
D=${D:-/home/claude}; T=${T:-/tmp}
WIP=${1:-$(ls -t $U/wip/wip_*.tgz 2>/dev/null | head -1)}
REPO=$(git rev-parse --show-toplevel)
ok(){ echo "ok   $*"; }; miss(){ echo "MISSING $*"; }
[ -f $U/results/eyecheck_breviarium_1924.jsonl ] && ok "eye answers" || miss "stage results/eyecheck_breviarium_1924.jsonl (builds differ without it)"
# 1. book text and labels
if [ -d $D/labels ] && [ -d $D/b24pages ] && [ -d $D/b1924 ]; then ok "book text already in $D"
elif [ -f $U/wip/env_1924.tgz ]; then tar -xzf $U/wip/env_1924.tgz -C $D; ok "book text -> $D/labels, b24pages, b1924"
else miss "stage wip/env_1924.tgz"; fi
# 2. unpushed work -> worktrees $T/wt-h1, $T/wt-h2 on their base, plus helper tools
if [ -n "$WIP" ] && [ -f "$WIP" ]; then
  rm -rf $T/restore; mkdir -p $T/restore; tar -xzf "$WIP" -C $T/restore; ok "unpacked $(basename $WIP)"
  BASE=$(cat $T/restore/BASE 2>/dev/null || echo 0896e81b)
  for w in h1 h2; do
    [ -f $T/restore/wt-$w.patch ] || continue
    if [ -d $T/wt-$w ]; then ok "$T/wt-$w exists (left as is)"; continue; fi
    git -C "$REPO" worktree add -q --detach $T/wt-$w $BASE
    (cd $T/wt-$w && git apply $T/restore/wt-$w.patch && { [ ! -s $T/restore/wt-${w}_untracked.tar ] || tar -xf $T/restore/wt-${w}_untracked.tar; })
    ok "$T/wt-$w restored ($(git -C $T/wt-$w status --short | wc -l) changed files, base $BASE)"
  done
  [ -d $T/h1 ] || { cp -r $T/restore/h1 $T/h1; ok "helper tools -> $T/h1 (pass.sh = full rebuild in $T/wt-h1)"; }
  mkdir -p $D/.mt $D/.rc $T/recheck
  cp -rn $T/restore/mt/. $D/.mt/ 2>/dev/null || true; cp -rn $T/restore/rc/. $D/.rc/ 2>/dev/null || true
  cp -n $T/restore/recheck/*.json $T/recheck/ 2>/dev/null || true; ok "word-recheck key/prompt/answers -> $D/.rc, $T/recheck"
else miss "stage the newest wip/wip_*.tgz"; fi
if [ -f $U/results/recheck.tar ]; then tar -xf $U/results/recheck.tar -C $T && cp -n $T/recheck/key.json $D/.rc/ 2>/dev/null; ok "recheck sheets -> $T/recheck"; fi
ls $U/b1924/b1924_part0*.pdf >/dev/null 2>&1 && ok "page images: $U/b1924/b1924_partNN.pdf" || echo "note page images not staged (stage b1924/b1924_partNN.pdf when a page must be looked at)"
# 3. tools
command -v pdftoppm >/dev/null && ok pdftoppm || miss "pdftoppm (apt poppler-utils)"
command -v node >/dev/null && ok node || miss node
if python3 - <<'P' 2>/dev/null
from playwright.sync_api import sync_playwright
with sync_playwright() as p: p.chromium.launch().close()
P
then ok "playwright chromium"
else pip install -q --break-system-packages playwright && python3 -m playwright install chromium >/dev/null && ok "playwright installed"; fi
# 4. quick health
(cd "$REPO" && node tools/check/orank_rules54.js | tail -1)
echo "ready. Next: NOW.md § 4."
