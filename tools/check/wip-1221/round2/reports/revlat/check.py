#!/usr/bin/env python3
"""check la_fixes.json against the data: python3 check.py [ROOT]   (ROOT = /tmp/wt-push2)
Every `old` must stand in the Latin of the Hour on each date named, once in its text; `new` must not stand there already; the replacements of one text must not touch each other."""
import json,sys,glob,functools
W=sys.argv[1] if len(sys.argv)>1 else '/tmp/wt-push2';F=json.load(open(sys.argv[2] if len(sys.argv)>2 else '/tmp/qc/out/revlat/la_fixes.json')); C={}; bad=0; n=0; done=0; use={}
@functools.lru_cache(60)
def day(b,d): return json.load(open('%s/data/%s/%s/%s.json'%(W,b,d[:4],d[5:])))
DIR={'1954':'office','1909':'office1909'}
for r in F:
    b=DIR[r['office']]; C.setdefault(b,json.load(open('%s/data/%s/common.json'%(W,b))))
    if not r['dates']: print('NO DATE',r['old'][:60]); bad+=1
    for d in r['dates']:
        D=day(b,d); T=[]
        for h,rows in D['h'].items():
            if r['hour'] in (h,'*'):
                for x in rows:
                    if x and x[0]: T.append((x[0],(D.get('b') or {}).get(x[0]) or (D.get('p') or {}).get(x[0]) or C[b].get(x[0]) or ''))
        H=[(i,t) for i,t in T if r['old'] in t]; n+=1
        if not H:
            if any(r['new'] in t for i,t in T): done+=1; print('ALREADY DONE',d,r['office'],r['new'][:60])
            else: bad+=1; print('OLD NOT THERE',d,r['office'],r['old'][:80])
            continue
        for i,t in H:
            if t.count(r['old'])!=1: bad+=1; print('NOT ONCE',d,i,t.count(r['old']),r['old'][:60])
            if r['new'] not in r['old'] and r['new'] in t and not (r['old'] in r['new']): bad+=1; print('NEW ALREADY THERE',d,i,r['new'][:60])
            if r['old'] in r['new'] and r['new'] in t: bad+=1; print('NEW ALREADY THERE',d,i,r['new'][:60])
            a=t.index(r['old']); use.setdefault((r['office'],d,i),[]).append((a,a+len(r['old']),r['old'][:40],r.get('apply',True)))
for k,v in use.items():
    v=sorted(z for z in v if z[3])
    for p,q in zip(v,v[1:]):
        if q[0]<p[1]: bad+=1; print('OVERLAP',k,p[2],'|',q[2])
print('%d corrections, %d places (office, date), %d already done, %d faults'%(len(F),n,done,bad)); sys.exit(bad>0)
