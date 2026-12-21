import json,re,glob,unicodedata,sys
sys.argv=['x']; src=open('/tmp/f54/mfix.py').read(); i=src.index('F=['); 
ns={}; end=src.index('\n',src.index('F+=')); exec(src[i:end],ns); F=ns['F']
na=lambda s: re.sub(r'[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae')) if not unicodedata.combining(c)).lower().replace('j','i'))
P={}
for f in sorted(glob.glob('/tmp/m25/vision_martyrologium_1925/p*.json')):
    s=open(f).read(); 
    try: t=' '.join(b.get('text','') for b in json.loads(s,strict=False))
    except Exception: t=s
    P[int(re.search(r'p(\d+)\.json',f).group(1))]=na(t)
out=[]
for d,w,r in F:
    c=None
    parts=[x for x in (na(r),na(w)) if len(x)>9]+[na(x) for x in re.split(r'\n|\. ',r) if len(na(x))>9]
    for q in parts:
        c=[n for n,t in P.items() if q in t]
        if c: break
    m,dd=map(int,d.split('-')); est=18+int(((m-1)*30.4+dd-1)*320/365/2)
    c=min(c,key=lambda n:abs(n-est)) if c else None
    out.append((d,w,r,c,est))
json.dump(out,open('/tmp/f54/mp.json','w'),ensure_ascii=False)
for o in out: print(o[0],o[3],o[4], o[3] and 'pp. %d-%d'%(2*o[3]-34,2*o[3]-33),repr(o[1][:40]))
print('=====')
M=json.load(open('/tmp/wt-f54/tools/office/mart25/mart1925.json')); import collections
pg={}
for d in sorted({o[0] for o in out}):
    v=collections.Counter()
    for a in M[d]['paras']:
        t=na(a)
        for i in range(0,max(1,len(t)-24),12):
            h=[n for n,z in P.items() if 18<=n<=190 and t[i:i+24] in z]
            if len(h)==1: v[h[0]]+=1
    pg[d]=v.most_common(3)
# the page of the corrected words themselves
res=[]
for d,w,r in F:
    L=[p for p,_ in pg[d]]; best=None
    q=re.split(r'\n',r.strip())
    for x in ([na(q[0])[-16:]] if na(q[0]) else [])+([na(q[-1])[:16]] if len(q)>1 else []):
        for p in L:
            if x and x in P[p]: best=p; break
        if best: break
    res.append((d,w,r,best or L[0],L)); print(d,best,pg[d])
json.dump(res,open('/tmp/f54/mp.json','w'),ensure_ascii=False)
