set -e
cd /tmp/wt-push2
rm -rf /tmp/p9/FT && B9_FROM=2026-11-01 B9_TO=2027-12-31 B9_OUT=/tmp/p9/FT timeout 900 python3 tools/b09/build.py | tail -1
F9_BASE=/tmp/p9/FT timeout 900 python3 tools/b09/finish09.py | tail -1
python3 tools/b09/merge09.py /tmp/p9/FT 2027-01-02 2027-01-03 2027-01-04 | tail -1
timeout 900 python3 tools/b09/fill09.py >/dev/null 2>&1
timeout 900 python3 tools/office/en_in.py 1909 | tail -1
timeout 900 bash tools/office/after.sh 1909 | tail -1
python3 - <<'P'
import json,subprocess
cur=json.load(open('/tmp/wt-push2/data/office1909/common.json'))
head=json.loads(subprocess.check_output(['git','-C','/tmp/wt-push2','show','HEAD:data/office1909/common.json']))
miss={k:v for k,v in head.items() if k not in cur}
cur.update(miss); json.dump(cur,open('/tmp/wt-push2/data/office1909/common.json','w'),ensure_ascii=False,separators=(',',':')); print('restored common',len(miss))
P
for f in 04-04 04-07 04-09 04-10 04-19 04-23 04-24 04-26 04-27 04-30 05-02 05-04 05-05 05-09 05-15; do git checkout -q -- data/office1909/2027/$f.json; done
python3 - <<'P'
import json,subprocess
R='/tmp/wt-push2'
Ch=json.loads(subprocess.check_output(['git','-C',R,'show','HEAD:data/office1909/common.json'])); Cc=json.load(open(R+'/data/office1909/common.json'))
for k,h in (('2027/04-12','Vespera'),('2027/04-28','Vespera')):
    p='data/office1909/%s.json'%k
    a=json.loads(subprocess.check_output(['git','-C',R,'show','HEAD:'+p])); b=json.load(open(R+'/'+p))
    b['h'][h]=a['h'][h]
    for r in a['h'][h]:
        for i in r:
            if i and i not in Cc and i not in b.get('b',{}): b.setdefault('b',{})[i]=a.get('b',{}).get(i) or Ch[i]
    json.dump(b,open(R+'/'+p,'w'),ensure_ascii=False,separators=(',',':'))
P
git status --short | awk '{print $2}' | grep office1909/20 | tr '\n' ' '
