"""the lines without a certain place: every run of 4 words (or the whole of a short line) looked for anywhere in the book; what is found nowhere is shown"""
import sys,pickle,re; sys.path.insert(0,'/tmp/wt-push2/tools/office/o62/read'); sys.argv=['x']; import lapfit as L
from rapidfuzz import fuzz
Q=[o for o in pickle.load(open('/tmp/w62/lapfit.pkl','rb')) if o['k']=='place']
J={v:' '+' '.join(x[1] for x in L.S[v])+' ' for v in L.S}; TAG=L.TAG; n=0; seen=set()
import collections
WS=set(x[1] for v in L.S for x in L.S[v])
def there(w):
    s=' '+' '.join(w)+' '; return any(s in J[v] for v in J)
for o in Q:
    w=[x[2] for x in L.words(o['l'])]; F=[L.fold(x) for x in w]; k=' '.join(F)
    if k in seen: continue
    seen.add(k); N=4 if len(F)>5 else len(F)
    bad=[i for i in range(len(F)-N+1) if not there(F[i:i+N])]
    if not bad: continue
    # join neighbouring bad windows; a window is bad when one word was misread: so ask whether its two halves with one word left out stand somewhere
    G=[]; 
    for i in bad:
        if G and i<=G[-1][1]+1: G[-1][1]=i
        else: G.append([i,i])
    out=[]
    for a,b in G:
        z=F[a:b+N]; txt=' '.join(w[a:b+N])
        best=max(fuzz.partial_ratio(' '.join(z),J[v]) for v in J)
        if best<90: out.append('%d %s'%(best,txt[:140]))
    if out: n+=1; print(o['d'][5:],o['h'][:3],'|',' || '.join(out))
print(n)
