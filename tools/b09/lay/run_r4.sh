# run_r4.sh TREE : what the days take after the build (headings, sources of homilies, rubrics, Office of the Dead); then tools/office/after.sh 1909 and tools/office/en_in.py 1909, twice
# the lessons of 21 June; the Office of the Dead on its five days (also 12 July, 6 Sept., 10 Nov.). July to December get their headings and rubrics with their own deliveries (D2p2, D2p3).
# A second run changes no text. After it: tools/office/posture.py 1909, then the usual steps of a push.
set -e; H=$(cd "$(dirname "$0")"; pwd)
python3 "$H/2_add_heads.py" "$1" 2026-12-23 2027-06-30 --write
python3 "$H/3_add_rubrics.py" "$1" 2026-12-23 2027-06-30 --write
python3 "$H/4_june21.py" "$1" --write
python3 "$H/5_dead.py" "$1" --write
python3 "$H/7_novem.py" "$1" --write
