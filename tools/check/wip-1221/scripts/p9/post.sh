# post.sh "KEEP DATES (YYYY-MM-DD ...)" : pipeline after merges; reverts every other day file to HEAD
set -e
cd /tmp/wt-push2
timeout 900 python3 tools/b09/fill09.py >/dev/null 2>&1 || true
timeout 900 python3 tools/office/en_in.py 1909 | tail -1
timeout 900 bash tools/office/after.sh 1909 | tail -1
python3 - <<'P'
import json,subprocess
cur=json.load(open('/tmp/wt-push2/data/office1909/common.json'))
head=json.loads(subprocess.check_output(['git','-C','/tmp/wt-push2','show','HEAD:data/office1909/common.json']))
miss={k:v for k,v in head.items() if k not in cur}
cur.update(miss); json.dump(cur,open('/tmp/wt-push2/data/office1909/common.json','w'),ensure_ascii=False,separators=(',',':')); print('restored common',len(miss))
P
KEEP=" $1 "
for f in $(git status --short | awk '{print $2}' | grep 'data/office1909/20'); do
  d=$(echo $f | sed -E 's#.*/([0-9]{4})/([0-9-]{5})\.json#\1-\2#')
  case "$KEEP" in *" $d "*) ;; *) git checkout -q -- $f;; esac
done
python3 /tmp/p9/alfix.py $1
git status --short | awk '{print $2}' | grep office1909/20 | tr '\n' ' '; echo
