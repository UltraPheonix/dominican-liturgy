#!/bin/bash
# One build-and-check command for the built 1954 Office days (list: tools/office/b24/built_days.txt).
# usage: tools/build_all.sh [WORKTREE]      (default: the repo this script lives in)
# 1 rebuild every listed day (--data); 2 sha of every file written; 3 rebuild and compare (determinism);
# 4 check54.py on every built date, orank_rules54.js, compare_ordo44.py; 5 summary (also tools/check/out/build_all.txt).
# Exit 1 if a build fails or the two rebuilds differ; checker errors are reported, not fatal. Runs on Linux and macOS (bash 3.2).
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "${1:-$HERE/..}" && pwd)"
cd "$ROOT" || exit 2
B=tools/office/b24
LIST=${BUILD_LIST:-$B/built_days.txt}
[ -f "$LIST" ] || { echo "no $LIST"; exit 2; }
if command -v shasum >/dev/null 2>&1; then SHA="shasum -a 256"; else SHA="sha256sum"; fi
T="$(mktemp -d "${TMPDIR:-/tmp}/build_all.XXXXXX")"
mkdir -p tools/check/out
python3 tools/build_all_days.py $LIST dates > "$T/dates"
python3 tools/build_all_days.py $LIST runs > "$T/runs"
NDAYS=$(wc -l < "$T/dates" | tr -d ' ')

# files written: data/office/Y/MM-DD.json of every built date, plus the two shared tables the builders rewrite
files() {
  while read d; do y=${d%%-*}; md=${d#*-}; echo "data/office/$y/$md.json"; done < "$T/dates"
  echo $B/xcheck.json; echo $B/questions.json
}
shas() { files | while read f; do if [ -f "$f" ]; then echo "$($SHA "$f" | awk '{print $1}')  $f"; else echo "MISSING  $f"; fi; done; }

# one pass: every run of the list; $1 = log file. Failures: non-zero exit, or "no builder yet" for a date.
pass() {
  : > "$1"; : > "$1.fail"
  while IFS="$(printf '\t')" read b args; do
    if [ "$b" = merge_eve ]; then python3 $B/merge_eve.py >> "$1" 2>&1; rc=$?
    else [ "$b" = tempora24 ] && args="build $args"; python3 $B/$b.py $args --data >> "$1" 2>&1; rc=$?; fi
    [ $rc -ne 0 ] && echo "$b $args: exit $rc" >> "$1.fail"
  done < "$T/runs"
  grep -i "no builder" "$1" | sed 's/^/no builder: /' >> "$1.fail"
  grep -i "Traceback" "$1" >/dev/null && echo "traceback in build output" >> "$1.fail"
  return 0
}

echo "build_all: $ROOT; $NDAYS days; pass 1 ..."
pass "$T/p1.log"; shas > "$T/sha1"
echo "pass 2 (determinism) ..."
pass "$T/p2.log"; shas > "$T/sha2"
DIFF="$(diff "$T/sha1" "$T/sha2")"

echo "checkers ..."
python3 tools/check/check54.py $(cat "$T/dates") > "$T/check.txt" 2>&1
node tools/check/orank_rules54.js > "$T/rules.txt" 2>&1
python3 tools/office/compare_ordo44.py > "$T/ordo.txt" 2>&1

NFAIL=$(wc -l < "$T/p1.log.fail" | tr -d ' ')
NMISS=$(grep -c '^MISSING' "$T/sha1")
OUT=tools/check/out/build_all.txt
{
  echo "build_all $(date '+%Y-%m-%d %H:%M')  $ROOT  ($(git rev-parse --short HEAD 2>/dev/null))"
  echo "days listed: $NDAYS; files missing after build: $NMISS; build failures: $NFAIL"
  [ -s "$T/p1.log.fail" ] && sed 's/^/  FAIL /' "$T/p1.log.fail"
  grep '^MISSING' "$T/sha1" | sed 's/^/  /'
  echo "checker (check54.py): $(grep -c '^  ERROR' "$T/check.txt") errors, $(grep -c '^  WARN' "$T/check.txt") warnings, $(grep -c '^  QUESTION' "$T/check.txt") questions"
  grep '^  \(ERROR\|WARN\|QUESTION\)' "$T/check.txt" | awk '{print $1, $2}' | sort | uniq -c | sort -rn | sed 's/^/  /'
  grep -i 'Traceback\|Error:' "$T/check.txt" | head -3 | sed 's/^/  checker problem: /'
  if [ -z "$DIFF" ]; then echo "determinism: OK (two rebuilds byte-identical)"; else echo "determinism: DIFFER"; echo "$DIFF" | grep '^[<>]' | sed 's/^/  /'; fi
  echo "rule probes (orank_rules54.js): $(grep '^total failures' "$T/rules.txt")"
  grep '^FAIL' "$T/rules.txt" | cut -c1-150 | sed 's/^/  /'
  echo "Ordo 1944 agreement (compare_ordo44.py):"
  sed 's/^/  /' "$T/ordo.txt" | head -30
} > "$OUT"
cat "$OUT"
rm -rf "$T"
[ "$NFAIL" -ne 0 ] && exit 1
[ -n "$DIFF" ] && exit 1
exit 0
