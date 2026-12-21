# lessons over the whole 1954 year with English/Latin ratio far from normal (short of 0.75 or over 1.6): candidates for English of another passage
import json,glob,re
W='/tmp/wt-qc/data/office/'; C=json.load(open(W+'common.json')); seen={}
strip=lambda t:re.sub(r'<[^>]+>|⟦\w+⟧|⟨[^⟩]*⟩','',t)
for f in sorted(glob.glob(W+'202*/*.json')):
    D=json.load(open(f)); B=D.get('b') or {}; P=D.get('p') or {}; g=lambda i:B.get(i) or P.get(i) or C.get(i) or ''
    for i,r in enumerate(D['h'].get('Matutinum',[])):
        if len(r)<2: continue
        la,en=g(r[0]),g(r[1])
        if '<h>Lectio' not in la: continue
        a=max((strip(x) for x in la.split('\n')),key=len); b=max((strip(x) for x in en.split('\n')),key=len)
        if len(a)<200: continue
        q=len(b)/len(a)
        if q<0.8 or q>1.55: seen.setdefault((a[:60],b[:60],round(q,2),len(a)),[]).append(f[-15:-5]+' %d'%i)
for k,v in sorted(seen.items(),key=lambda x:x[0][2]): print(k[2],k[3],k[0],'|',k[1],'|',v[:4],len(v))
