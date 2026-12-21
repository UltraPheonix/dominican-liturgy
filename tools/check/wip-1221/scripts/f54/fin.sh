# fin.sh DIR : the built dry days -> data/office, check54, finish, after, en_in   (DIR/data/office first = the worktree's data)
cd $1; D=$(grep -o "dry/20../..-..\.json" /tmp/f54/log/build_$2.txt | sort -u | sed 's#dry/##')
rm -rf data/office; cp -r /tmp/wt-f54/data/office data/office
[ "$2" = FB ] && { rm -rf data/office; cp -r /tmp/f54/headdata data/office; }
export B24PAGES=/home/claude/b24pages/breviarium_1924 LABELS=/home/claude/labels
: > /tmp/f54/log/check_$2.txt
for d in $D; do x=$(echo $d | sed 's#/#-#; s#.json##'); python3 tools/check/check54.py $x --file tools/office/b24/dry/$d >> /tmp/f54/log/check_$2.txt 2>&1; cp tools/office/b24/dry/$d data/office/$d; done
python3 tools/office/b24/finish24.py $(for d in $D; do echo data/office/$d; done) | tail -3
bash tools/office/after.sh 1954 | grep -v "2027/\|not matched" ; python3 tools/office/en_in.py 1954 | tail -1
