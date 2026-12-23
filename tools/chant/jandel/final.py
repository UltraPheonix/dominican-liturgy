"""final.py: data/chant/j62.json = the shapes of every piece of 1862, after the places looked at by eye"""
import sys,io,contextlib,json,collections; sys.path.insert(0,'/tmp/qc/jd')
with contextlib.redirect_stdout(io.StringIO()): import exp3 as Y
O=Y.O; A=json.load(open('/tmp/qc/jd/s5.json'))
S=[0,3,5,7,20,22,23,24,25,26,34,35,36,38,43,44,45,46,48,49,53,54,61,69,70,71,72,73,74,76,79,80,87,88,89,90,91,92,93,94,96,97,98,99,101,102,104,105,106,108,109,126,127,128,130,131,132,135,137,138,141,142,143,
146,147,148,149,150,152,155,161,162,164,168,169,170,171,175,176,177,178,179,180,185,186,187,190,191,194,264,301,317,329,337,340,341,343,348,350,360,361,364,365,368,369,370,371,372,446,448]
fix={}
for q in S: fix[(A[q][0],A[q][1])]='s'
for q in (45,46): fix[(A[q][0],A[q][1]+1)]='L'
best={}
for i,c,m,z,k,k2,x in Y.N:
    if x=='?':
        t=Y.T[k].copy(); t.pop('?',None); u=Y.U[k2].copy(); u.pop('?',None); t=t or u; best[(i,z)]=max(t,key=t.get) if t else 's'
D={}; out=[]
for i,(Sh,_,_,r) in O.items():
    q=sum(1 for s in Sh if s[-1]=='?')
    if q>max(3,.08*len(Sh)): out.append((i,q,len(Sh))); continue
    D[i]=''.join(s[:-1]+(fix.get((i,z)) or (best[(i,z)] if s[-1]=='?' else s[-1])) for z,s in enumerate(Sh))
json.dump(D,open('/tmp/wt-push2/data/chant/j62.json','w'),separators=(',',':'),sort_keys=True); print(len(D),'left out',out)
json.dump([[a[0],a[1],v] for a,v in [((k[0],k[1]),v) for k,v in fix.items()]],open('/tmp/wt-push2/tools/chant/jandel/eye.json','w'),separators=(',',':'))
