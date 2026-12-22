#!/usr/bin/env python3
"""check_restore.py [ROOT]: la_restore.json on ROOT (default /tmp/wt-a, where la_fixes.json is applied) after la_additions.json and la_additions_en.json are applied in memory. Every old and en_old must stand once, no new line may stand there already; at the end Latin and English of each cell touched have the same number of lines."""
import json,sys,functools
W=sys.argv[1] if len(sys.argv)>1 else '/tmp/wt-a'; O='/tmp/qc/out/revlat/'; J=lambda f:json.load(open(O+f)); C={}; T={}; bad=0
b=lambda o:{'1954':'office','1909':'office1909'}[o]
def cell(o,d,h):
    """the cells of an Hour: {i:[la,en]}"""
    if (o,d,h) not in T:
        if o not in C: C[o]=json.load(open('%s/data/%s/common.json'%(W,b(o))))
        D=json.load(open('%s/data/%s/%s/%s.json'%(W,b(o),d[:4],d[5:]))); B=D.get('b') or {}; g=lambda i:B.get(i) or C[o].get(i) or ''
        T[o,d,h]=[[g(r[0]),g(r[1]) if len(r)>1 else ''] for r in D['h'][h] if r]
    return T[o,d,h]
def put(r,d,k,old,new,what):
    global bad
    H=[c for c in cell(r['office'],d,r['hour']) if old in c[k]]
    if len(H)!=1 or H[0][k].count(old)!=1: bad+=1; print(what,'OLD',[c[k].count(old) for c in H],d,r['office'],repr(old[:70])); return
    for l in new.split('\n'):
        if l.startswith('<n>') and l not in old and l in H[0][k].split('\n') and 'Primo loco' not in l: bad+=1; print(what,'NEW THERE',d,l[:60])
    H[0][k]=H[0][k].replace(old,new); 
    if (id(H[0]),r['office'],d) not in S: S.append((id(H[0]),r['office'],d)); CE.append((r['office'],d,H[0]))
S=[];CE=[]
for r in J('la_additions.json'):
    for d in r['dates']: put(r,d,0,r['old'],r['new'],'addition')
for r in J('la_additions_en.json'):
    for d in r['dates']: put(r,d,1,r['en_old'],r['en_new'],'addition en')
n=0
for r in J('la_restore.json'):
    if not r['dates']: bad+=1; print('NO DATE',r['note'][:50])
    for d in r['dates']:
        n+=1
        if r.get('stands'):
            if not any(r['stands'] in c[0] for c in cell(r['office'],d,r['hour'])): bad+=1; print('NOT THERE',d,r['stands'])
        if r['old']: put(r,d,0,r['old'],r['new'],'la')
        if r['en_old']: put(r,d,1,r['en_old'],r['en_new'],'en')
for o,d,c in CE:
    P=[l for l in c[0].split('\n') if not l.startswith('<')]; st=sum(l.count('*') for l in P); sn=sum(l.startswith('<n>*') for l in c[0].split('\n'))
    if o=='1909' and st!=sn: print('STARS',d,'text',st,'notes',sn)
    a,e=c[0].split('\n'),c[1].split('\n')
    while e and e[-1]=='' : e.pop()
    if len(a)!=len(e): bad+=1; print('LINES',o,d,len(a),len(e))

if len(sys.argv)>2:
    for o,d,c in CE:
        if d in sys.argv[2:]: print('##',o,d); print(*['%s\n   %s'%(x if len(x)<260 else x[:120]+' ... '+x[-120:],y if len(y)<260 else y[:120]+' ... '+y[-120:]) for x,y in zip(c[0].split('\n'),c[1].split('\n'))],sep='\n')
print('%d records, %d places, %d cells, %d faults'%(len(J('la_restore.json')),n,len(CE),bad)); sys.exit(bad>0)
