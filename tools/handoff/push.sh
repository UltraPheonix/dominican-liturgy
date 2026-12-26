#!/bin/bash
# tools/handoff/push.sh MSGFILE : publishes everything changed in this tree (tools/push_files.sh does the work; it goes LIVE).
# Look at the printed list for stray files before you trust it. Ends with "pushed vN" or "FAILED"/"SWEEP FAILED".
cd "$(dirname "$0")/../.." || exit 1
[ -s "$1" ] || { echo "usage: tools/handoff/push.sh MSGFILE"; exit 1; }
python3 tools/theme/covers.py; node tools/speed/min.js | tail -1
F="$(git status --short -uall | grep -v 'b24/dry' | awk '{print $2}' | grep -v '__pycache__' | grep -v '^data/hashes.json$\|^data/status.json$\|^data/offline.json$\|^data/pk/')"
echo "$F" | sed 's/[0-9]*\.gabc/*.gabc/' | sort | uniq -c
git add -N $F 2>/dev/null; git reset -q
bash tools/push_files.sh "$1" $F
