"""lapcmp.py DIR DATE1 DATE2 [VOL A-B ...]: every Latin line of those days of the 1962 Office against the laptop's reading. Lists what differs in letters (folded) and in accents."""
import sys,re,json,os,datetime,collections,difflib,unicodedata,pickle
sys.path.insert(0,'/tmp/w62'); import lap
from rapidfuzz import fuzz,process
D=sys.argv[1]; d1,d2=sys.argv[2:4]; W='/tmp/wt-push2/'
fold=lambda t:''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('æ','ae').replace('œ','oe').replace('ǽ','ae').replace('j','i')) if not unicodedata.combining(c) and (c.isalpha()))
def stream(v,a,b):
    T=lap.text(v,a,b); w=[]; carry=''
    for p,l in T:
        if l[0]=='\u2194': l=l[1:]
        l=re.sub(r'[|•]',' ',l); ws=l.split()
        if not ws: continue
        if carry: ws[0]=carry+ws[0]; carry=''
        if re.search(r'[A-Za-zæœáéíóúǽý]-$',ws[-1]): carry=ws.pop()[:-1]
        for x in ws:
            f=fold(x)
            if f: w.append((x,f,p))
    return w
S={}
for v,a,b in (('prior',8,750),('altera',8,678)): S[v]=stream(v,a,b)
J={v:' '.join(x[1] for x in S[v]) for v in S}; import bisect
OFF={}
for v in S:
    o=[];k=0
    for x in S[v]: o.append(k); k+=len(x[1])+1
    OFF[v]=o
IDX={}
for v in S:
    d=collections.defaultdict(list)
    for i,x in enumerate(S[v]): d[x[1]].append(i)
    IDX[v]=d
def find(ws):
    """the place where these words stand: seeds of rare words, then an alignment"""
    best=(0,None,None)
    for v in S:
        c=collections.Counter()
        for k,w in enumerate(ws):
            L=IDX[v].get(w,())
            if len(L)<=60:
                for i in L: c[(i-k)//4]+=1
        T={}
        for (q,n) in c.most_common(6):
            a=max(0,q*4-6); seg=S[v][a:a+len(ws)+16]; sm=difflib.SequenceMatcher(None,ws,[x[1] for x in seg],autojunk=False); r=sum(m.size for m in sm.get_matching_blocks())/len(ws)
            if r>best[0]: best=(r,v,(a,sm))
        if best[0]>.985: break
    return best
C=json.load(open(D+'/common.json')); C=C.get('b',C); d=datetime.date.fromisoformat(d1); seen={}
while d<=datetime.date.fromisoformat(d2):
    f='%s/%d/%02d-%02d.json'%(D,d.year,d.month,d.day)
    if os.path.exists(f):
        X=json.load(open(f))
        for h,rows in X['h'].items():
            for r in rows:
                t=X['b'].get(r[0]) or C.get(r[0]) or ''
                if t.startswith('<h>Martyrolog'): continue
                for l in t.split('\n'):
                    if l[:1]=='§' or l.startswith('<h>'): continue
                    q=re.sub(r'<r>[^<]*</r>|<[nk]>.*?</[nk]>|⟦\w*⟧|<[^>]*>',' ',l)
                    ws=[x for x in re.split(r"[^\wæœáéíóúǽý]+",q) if fold(x)]
                    if len(ws)<4: continue
                    k=' '.join(ws)
                    if k in seen: continue
                    seen[k]=(d.isoformat(),h,l)
    d+=datetime.timedelta(1)
print(len(seen),'lines'); out=[]; n=collections.Counter()
for k,(d,h,l) in seen.items():
    ws=k.split(' '); F=[fold(x) for x in ws]; r,v,z=find(F)
    if r<.7: n['not found']+=1; out.append(('?',d,h,round(r,2),k[:150])); continue
    a,sm=z; seg=S[v][a:]; diff=[]; acc=[]; b0=None
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal':
            for i,j in zip(range(i1,i2),range(j1,j2)):
                x,y=ws[i],re.sub(r"[^\wæœáéíóúǽýëï]",'',seg[j][0]); s=lambda t:unicodedata.normalize('NFC',t.lower().replace('j','i'))
                if s(x)!=s(y): acc.append((x,y,seg[j][2]))
        elif i1==0 and i2<=2 or i2==len(ws) and op=='insert': continue          # (the first word: a drop capital stands apart)
        else: diff.append((' '.join(ws[i1:i2]),' '.join(q[0] for q in seg[j1:j2][:max(1,2*(i2-i1)+1)]),seg[min(j1,len(seg)-1)][2]))
    n['same' if not diff else 'differs']+=1
    if diff: out.append(('D',d,h,v,diff,k[:60]))
    if acc: out.append(('A',d,h,v,acc,k[:60])); n['accent']+=1
print(n); pickle.dump(out,open('/tmp/w62/lapcmp.pkl','wb'))
