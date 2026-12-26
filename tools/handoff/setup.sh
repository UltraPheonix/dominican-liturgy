#!/bin/bash
# tools/handoff/setup.sh : puts the working tools of 26 Dec 2026 where they expect to be, on a new machine (Mac or Linux).
# The scripts name /tmp/wt-push2 (the repo), /tmp/qc/hw, /tmp/qc/site, /tmp/qc/r. Nothing of the site is changed.
R="$(cd "$(dirname "$0")/../.." && pwd)"
[ -e /tmp/wt-push2 ] || ln -s "$R" /tmp/wt-push2
mkdir -p /tmp/qc/hw/m65 /tmp/qc/hw/ohs65 /tmp/qc/hw/src59 /tmp/qc/site /tmp/qc/r /tmp/shots
put() { for f in "$1"/*; do [ -e "$2/$(basename "$f")" ] || cp "$f" "$2/"; done; }
put "$R/tools/handoff/hw/hw" /tmp/qc/hw; put "$R/tools/handoff/hw/site" /tmp/qc/site; put "$R/tools/handoff/hw/r" /tmp/qc/r; put "$R/tools/handoff/hw/src59" /tmp/qc/hw/src59
for f in "$R"/tools/hw39/src65/m65_p*.txt; do t=/tmp/qc/hw/m65/$(basename "$f" | sed "s/m65_//"); [ -e "$t" ] || cp "$f" "$t"; done
[ -e /tmp/qc/hw/ohs65/t.txt ] || cp "$R/tools/hw39/src65/ohs65_first80pages.txt" /tmp/qc/hw/ohs65/t.txt
for c in node python3 git perl; do command -v $c >/dev/null || echo "missing: $c"; done
node -e "require('playwright')" 2>/dev/null || echo "missing: playwright for node (the browser checks need it; ask Joseph before installing anything on his Mac)"
python3 -c "import playwright" 2>/dev/null || echo "missing: playwright for python (tools/check/mass_sweep.py, run by every push of a page's script, needs it)"
python3 -c "import pymupdf" 2>/dev/null || echo "missing: pymupdf (to look at the scans)"
command -v flock >/dev/null || echo "no flock here (a Mac): leave out 'flock ... /tmp/browser.lock' from the commands, and run one browser check at a time"
if [ "$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8791/holyweek.html)" != 200 ]; then (cd /tmp/wt-push2 && nohup python3 tools/speed/serve.py 8791 >/tmp/qc/serve.log 2>&1 &); sleep 2; fi
echo "test site: http://127.0.0.1:8791 -> $(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8791/holyweek.html)"
