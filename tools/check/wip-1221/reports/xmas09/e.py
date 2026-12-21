#!/usr/bin/env python3
# english view: only EN rows, every line shown once over the whole review
import sys,re,json,os
S='/tmp/qc/out/xmas09/seenE.json'
seen=set(json.load(open(S))) if os.path.exists(S) else set()
d=sys.argv[1]
for h in sys.argv[2:]:
    print('=====',d,h); en=False
    for l in open('/tmp/qc/out/xmas09/d/%s.%s.both.txt'%(d,h)):
        l=l.rstrip('\n')
        m=re.match(r'^\[(\d+)( EN)?\] ',l)
        if m: en=bool(m.group(2)); l2=l[m.end():]; tag='[%s]'%m.group(1)
        else: l2=l; tag='   '
        if not en: continue
        k=l2.strip()
        if not k or k in seen: continue
        seen.add(k); print(tag,re.sub(r'<br>\s*',' / ',k))
json.dump(sorted(seen),open(S,'w'))
