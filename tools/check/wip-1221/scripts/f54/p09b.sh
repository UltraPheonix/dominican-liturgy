set -e; F=/tmp/f54; cd /tmp/wt-f54
for n in N0 N1; do git archive 18f27205 tools data js | tar x -C $F/$n; done
for f in posture.py after.sh fix24.py allel24.py b24/finish24.py b24/hymn24.py b24/sancti24.py b24/proper24.py b24/en24.json; do cp tools/office/$f $F/N1/tools/office/$f; done
cd $F/N0; nice python3 tools/b09/build.py > $F/log/b09.txt 2>&1; nice python3 tools/b09/psalter09.py /tmp/w09 --write >> $F/log/b09.txt 2>&1
rm -rf $F/N1/data/office1909; cp -r data/office1909 $F/N1/data/office1909
for n in N0 N1; do cd $F/$n; nice python3 tools/b09/finish09.py > $F/log/f09_$n.txt 2>&1; nice bash tools/office/after.sh 1909 >> $F/log/f09_$n.txt 2>&1; nice python3 tools/office/en_in.py 1909 >> $F/log/f09_$n.txt 2>&1; tail -1 $F/log/f09_$n.txt; done
cd $F; diff -rq N0/data/office1909 N1/data/office1909 && echo "1909 IDENTICAL $(find N1/data/office1909 -name '*.json' | wc -l) files"
