#!/bin/bash
# Push ONLY the named files while many agents keep editing the main working tree.
# usage: tools/push_files.sh MSGFILE file1 file2 ...
# Builds a clean worktree from origin/main, copies the files in, serves it on :8769, runs mass_sweep there,
# bumps sw.js, commits as UltraPheonix, pushes; then moves the main repo's HEAD/index to origin/main
# without touching anyone's working files.
set -e
cd "$(dirname "$0")/.."; R=$(pwd); MSGF="$1"; shift
WT=/tmp/pushwt
git fetch -q origin
git worktree remove --force $WT 2>/dev/null || true; rm -rf $WT; git worktree prune
git worktree add -q --detach $WT origin/main
# a path missing from the working tree is removed from the repo (git rm); the others are copied in
ADD=()
for f in "$@"; do if [ -e "$R/$f" ]; then mkdir -p "$WT/$(dirname "$f")"; cp -p "$R/$f" "$WT/$f"; ADD+=("$f"); else git -C $WT rm -q -r --ignore-unmatch -- "$f"; fi; done
cp "$R/tools/check/mass_sweep.py" $WT/tools/check/mass_sweep.py
cd $WT
[ -z "$(python3 tools/shell/build_shell.py)" ] || { echo "tools/shell/build_shell.py wrote a page anew (its menu, row or foot was not that of the list): look at it and push again with that page"; exit 1; }
[ -z "$(python3 tools/theme/covers.py)" ] || { echo "tools/theme/covers.py wrote a page anew (a program had taken its cover away): look at it and push again with that page"; exit 1; }
node tools/speed/min.js || { echo "tools/speed/min.js failed - not pushed"; exit 1; }   # min/: the scripts and styles as the phones download them, from the sources of this very tree
# speed (11 Dec 2026): the sweep loads the Mass page in 224 forms; tools/check/mass_deps.txt lists every file of the site those
# loads asked for (written by the last sweep that passed). When none of the files pushed is among them (nor the sweep itself),
# the sweep would load exactly what it loaded last time and is skipped: as sure as running it, and some four minutes sooner
DEPS=tools/check/mass_deps.txt; need=1
if [ -s "$DEPS" ] && [ -z "$FORCE_SWEEP" ]; then
  need=0; for f in "$@" tools/check/mass_sweep.py; do
    if [ "$f" = tools/check/mass_sweep.py ] && ! git diff --quiet origin/main -- tools/check/mass_sweep.py; then need=1; fi
    m="$f"; case "$f" in js/*.js) m="min/${f#js/}";; *.css) m="min/$(basename "$f")";; esac      # the pages load the small copies
    if [ "$f" != tools/check/mass_sweep.py ] && grep -qxF -e "$f" -e "$m" -- "$DEPS"; then need=1; fi
  done
fi
if [ $need = 1 ]; then
  ( python3 -m http.server 8769 >/dev/null 2>&1 & echo $! > /tmp/pushwt.pid ); sleep 1
  r=$(PORT=8769 SWEEP_DEPS=$WT/$DEPS env $(command -v timeout >/dev/null && echo timeout 1500) $(command -v flock >/dev/null && echo flock /tmp/browser.lock) python3 tools/check/mass_sweep.py 2>&1 | tail -1)   # under the browser lock (helpers share the machine)
  kill $(cat /tmp/pushwt.pid) 2>/dev/null || true
  echo "sweep: $r"
  case "$r" in *"flagged 0"*) ;; *) echo "SWEEP FAILED - not pushed"; exit 1;; esac
else
  echo "sweep: skipped (no file the Mass page loads was changed)"
fi
# the shared texts of an Office stay small: whoever opens it loads them first (25 Dec 2026: it had been 18 MB; tools/office/pack.py)
for c in data/office/common.json data/office1909/common.json; do [ "$(wc -c < $c)" -lt 1000000 ] || { echo "$c is not packed (tools/office/pack.py) - not pushed"; exit 1; }; done
git add -A -- "${ADD[@]}" tools/check/mass_sweep.py min; git add -u -- '*.html'
[ -f "$DEPS" ] && git add -- "$DEPS"
for i in 1 2 3 4 5; do
  v=$(git show origin/main:sw.js | grep -o "propria-v[0-9]*" | head -1 | tr -dc 0-9); n=$((v+1))
  perl -pi -e "s/propria-v[0-9]+/propria-v$n/g" sw.js; git add sw.js   # (perl: the same on a Mac)
  if [ -f tools/status/status_data.py ]; then python3 tools/status/status_data.py 2>/dev/null && git add data/status.json || true; fi   # the roadmap's figures (status.html), worked out afresh at every push (Joseph, 16 Dec 2026: "Every push update the percentages")
  python3 tools/offline/build_list.py >/dev/null && git add data/offline.json data/pk   # what "Use it offline" keeps (js/offline.js)
  python3 tools/offline/hashes.py >/dev/null && git add data/hashes.json   # each file's fingerprint for this version: phones download only what changed (sw.js)
  if [ $i = 1 ]; then git -c user.name=UltraPheonix -c user.email=UltraPheonix@users.noreply.github.com commit -q -F "$MSGF"
  else git -c user.name=UltraPheonix -c user.email=UltraPheonix@users.noreply.github.com commit -q --amend --no-edit; fi
  if git -c push.negotiate=true push -q origin HEAD:main 2>/dev/null; then echo "pushed v$n"; git log --oneline -1; break; fi
  git fetch -q origin; git rebase -q origin/main || { git checkout origin/main -- sw.js; git add sw.js; GIT_EDITOR=true git rebase --continue; }
  [ $i = 5 ] && { echo FAILED; exit 1; }
done
cd $R; git worktree remove --force $WT; git fetch -q origin
git reset -q --mixed origin/main
git checkout origin/main -- sw.js tools/check/mass_sweep.py tools/push_files.sh tools/check/mass_deps.txt min data/pk data/offline.json 2>/dev/null || true
