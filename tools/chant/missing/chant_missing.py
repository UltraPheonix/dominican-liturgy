import re,json,collections,sys,glob
src=open('/tmp/wt-push2/tools/chant/match_offices.py',encoding='utf-8').read()
i=src.index('def name(t, a, b)'); code=src[:i].replace('__file__',"'/tmp/wt-push2/tools/chant/match_offices.py'")
O=json.load(open('/tmp/wt-push2/data/chant/office.json')); O=O.get('map',O)
res={}
for base in ('data/office','data/office1909'):
    ns={'__name__':'x'}; exec(code.replace("for base in ('data/office', 'data/office1909'):","for base in ('%s',):"%base),ns)
    P=ns['pieces'](); res[base]=P
def has(k): return k in O or any(q.startswith(k+'_') for q in ())
J=[q for q in O]
import bisect; S=sorted(O)
def tied(k):
    if k in O: return True
    i=bisect.bisect_left(S,k); return i<len(S) and S[i].startswith(k+'_')
N={'an':'antiphons','re':'Matins responsories','iv':'invitatories','hy':'hymns','rb':'short responsories'}
allmiss={}; allk={}
for base,P in res.items():
    c=collections.defaultdict(lambda:[0,0,0,0])
    for k,(kind,w,t,hs,n,f) in P.items():
        a=c[kind]; a[0]+=1; a[2]+=n; allk[k]=kind
        if not tied(k): a[1]+=1; a[3]+=n; allmiss[k]=(kind,t,n)
    print(base); [print('  ',N.get(q,q),'pieces',v[0],'missing',v[1],'| places',v[2],'missing',v[3]) for q,v in c.items()]
cc=collections.Counter(v[0] for v in allmiss.values()); ca=collections.Counter(allk.values()); print('both together: missing',{N.get(a,a):(b,ca[a]) for a,b in cc.items()},sum(cc.values()),'of',len(allk))
Ta=[k for k,v in O.items() if v[0].startswith('Ta')]; print('Ta tied',len(Ta),len({O[k][0] for k in Ta}))
src=collections.Counter('Ta' if O[k][0].startswith('Ta') else 'GB' if O[k][0].isdigit() else re.match(r'[A-Za-z]+',O[k][0])[0] if re.match(r'[A-Za-z]+',O[k][0]) else O[k][0][:3] for k in allk if k in O); print(src)
print([ (v[1][:50],v[2]) for v in sorted(allmiss.values(),key=lambda v:-v[2])[:12]])
out=[]
for base,P in res.items():
    for k,(kind,w,t,hs,n,f) in P.items():
        if not tied(k): out.append(dict(office=base[5:],kind=N.get(kind,kind),key=k,la=t,places=n,hours=sorted(map(str,hs))[:6] if hasattr(hs,'__iter__') and not isinstance(hs,str) else str(hs),first=str(f)[-16:]))
json.dump(out,open('/tmp/qc/out/chant33/missing.json','w'),ensure_ascii=False,indent=0); print(len(out), out[0])
