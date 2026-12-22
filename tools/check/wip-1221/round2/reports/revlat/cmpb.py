import json,difflib,re
from load import load,occ
from ff import I
E=[x for x in json.load(open('/tmp/qc/out/reveng/en_final.json')) if x.get('la_book')]
F=[x for x in load() if 'old' in x]
# where does each la stand
norm=lambda s:re.sub(r'^(⟦[^⟧]*⟧)','',s)
P={}
for of in I:
    for d,H in I[of].items():
        for h,rows in H.items():
            for i,t in rows: P.setdefault((of,i,t),[]).append((d,h))
out=[]
for x in E:
    la=x['la']; loc=None
    for (of,i,t),v in P.items():
        if la in t: loc=(of,v[0][0],v[0][1],[z[0] for z in v]); break
    new=la
    for f in F:
        if loc and f['office']!=loc[0]: continue
        if '\n' in f['old']: continue
        if loc and 'Constit' not in f['book'] and 'Martyr' in f['book'] and not any(z[5:]==f['d'][5:] for z in loc[3]): continue
        if f['old'] in new and not f['note'].startswith('{hold'): new=new.replace(f['old'],f['new'])
    a=new.replace('\n',' ').split(); b=x['la_book'].replace('\n',' ').split()
    if a!=b:
        sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
        D=[(' '.join(a[max(0,p-1):q+1]),' '.join(b[max(0,r-1):s+1])) for o,p,q,r,s in sm.get_opcodes() if o!='equal']
        out.append((loc[:3] if loc else None,x['part'],x['i'],D))
out.sort(key=lambda z:(z[0] or ('','9'))[1])
print(len(E),len(out))
for l,p,i,D in out:
    print(l,p,i); [print('    mine:',m[:150],'|| book:',n[:150]) for m,n in D[:9]]
