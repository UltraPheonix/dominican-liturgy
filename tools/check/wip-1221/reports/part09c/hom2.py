exec(open('/tmp/qc/out/part09c/hom.py').read().split("for i in sorted")[0])
import datetime
R=[]
for i in sorted(P.K):
    ds=[d for d,t in P.T.items() if any(k in t for k in P.K[i].split('|')) and (i in (14,29,30,33,116,126) or 'octava' not in t.split('~')[0][:12])]
    b=[(n,re.sub(r'\s+',' ',t)[:130]) for n,t in P.segs[i][2] if re.search(r'^Homilia in Evang',t)]
    if not b or not ds: continue
    q=re.search(r'Evangelium (.*?)[\.,]',b[0][1]); w=nn(q[1].replace('Si-mile','Simile').replace('de-cem','decem'))
    for d in ds:
        x=site(d); lon='lec' 
        if x=='-': st='three lessons'
        else: st='OK' if w[:14] in nn(x) and (('thesau' in w)==('thesau' in nn(x)) or 'simile' not in w) and (('decem' in w)==('decem' in nn(x)) or 'simile' not in w) else 'WRONG'
        R.append((d,st,day(d)['t'][0].split('~')[0].strip()[:40],b[0][0],q[1][:40],x[:60]))
for r in sorted(R): print(*r,sep=' | ')
