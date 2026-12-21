# proof that the shared code gives the same 1909 days: N0 = HEAD, N1 = HEAD + the changed tools of /tmp/wt-f54 ; the same builder output goes through both
set -e; F=/tmp/f54; cd /tmp/wt-f54
for n in N0 N1; do git archive HEAD tools data js | tar x -C $F/$n; done
for f in posture.py after.sh fix24.py allel24.py b24/finish24.py b24/hymn24.py b24/sancti24.py b24/proper24.py; do cp tools/office/$f $F/N1/tools/office/$f; done
cd $F/N0; time nice python3 tools/b09/build.py > $F/log/b09.txt 2>&1; nice python3 tools/b09/psalter09.py /tmp/w09 --write >> $F/log/b09.txt 2>&1
rm -rf $F/raw09; cp -r data/office1909 $F/raw09; rm -rf $F/N1/data/office1909; cp -r $F/raw09 $F/N1/data/office1909
for n in N0 N1; do cd $F/$n; nice python3 tools/b09/finish09.py > $F/log/f09_$n.txt 2>&1; nice bash tools/office/after.sh 1909 >> $F/log/f09_$n.txt 2>&1; nice python3 tools/office/en_in.py 1909 >> $F/log/f09_$n.txt 2>&1; done
echo ALLDONE
