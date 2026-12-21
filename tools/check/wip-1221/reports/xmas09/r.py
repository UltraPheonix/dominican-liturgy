#!/usr/bin/env python3
# row-level dedupe: r.py DATE HOUR... ; a row already shown (same text) prints as '= first-line'
import sys,re,json,os
S='/tmp/qc/out/xmas09/seenR.json'
seen=set(json.load(open(S))) if os.path.exists(S) else set()
quiet='-q' in sys.argv; a=[x for x in sys.argv[1:] if x!='-q']
d=a[0]
for h in a[1:]:
    if not quiet: print('=====',d,h)
    rows=[];cur=None
    for l in open('/tmp/qc/out/xmas09/d/%s.%s.la.txt'%(d,h)):
        l=l.rstrip('\n')
        m=re.match(r'^\[(\d+)\] ?(.*)',l)
        if m: cur=[m.group(1),[m.group(2)]]; rows.append(cur)
        elif cur: cur[1].append(l.strip())
    for n,t in rows:
        # drop choir/full rubrics seen
        k='\n'.join(t)
        short=[x for x in t if x and not re.match(r'^⟦[^⟧]*⟧',x) and not x.startswith(('Glória Patri, et F','Sicut erat'))]
        if k in seen:
            if not quiet: print('[%s] = %s'%(n,(' / '.join(short))[:90]))
            continue
        seen.add(k)
        if quiet: continue
        out=[]
        for x in t:
            if not x or x.startswith(('Glória Patri, et F','Sicut erat')): continue
            if re.match(r'^⟦[^⟧]*⟧',x) or x.startswith('<n>'):
                if ('L',x) in seen or 'L|'+x in seen: continue
                seen.add('L|'+x)
            out.append(re.sub(r'<br>\s*',' / ',x))
        print('[%s] '%n+'\n   '.join(out))
json.dump(sorted(x for x in seen if isinstance(x,str)),open(S,'w'))
