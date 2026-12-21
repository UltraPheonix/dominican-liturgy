#!/usr/bin/env python3
# compact view: c.py DATE HOUR... ; hides repeated choir/full rubric lines, conclusion after-lines
import sys,re
seen=set()
import json,os
S='/tmp/qc/out/xmas09/seen.json'
if os.path.exists(S): seen=set(json.load(open(S)))
d=sys.argv[1]; lang='la'
hs=sys.argv[2:]
if hs and hs[-1] in('la','both'): lang=hs.pop()
for h in hs:
    print('=====',d,h)
    for l in open('/tmp/qc/out/xmas09/d/%s.%s.%s.txt'%(d,h,lang)):
        l=l.rstrip('\n'); k=l.strip(); k=re.sub(r'^\[\d+( EN)?\] ','',k)
        if not k or k.startswith('######') : continue
        if re.match(r'^(⟦[^⟧]*⟧)?<n>',k) or re.match(r'^⟦(n|ns|nl|cn|ncf|c|s|l|a|af)⟧',k) or k.startswith(('Glória Patri, et F','Sicut erat')) or len(k)<0:
            if k in seen:
                m=re.match(r'^\[\d+\]',l); 
                if m: print(m.group(0),'~')
                continue
            seen.add(k)
        print(re.sub(r'<br>\s*',' / ',l.replace('    ',' ',1)))
json.dump(sorted(seen),open(S,'w'))
