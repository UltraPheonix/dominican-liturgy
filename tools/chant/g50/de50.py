"""de50.py: the sound of every B of the Mass chants, read from the signs on the printed staff"""
from tp50 import *; import collections
def bk(clef):
    n=int(clef[-1]); c=3+2*(n-1)          # the place of the clef's line
    B=c-1 if clef[0]=='c' else c+3
    return [q for q in range(-1,15) if (q-B)%7==0]
def decide(r,T):
    toks=r['T']; g=-1; clef=None; res=[]; sig={}          # res: per B note
    # places of B on each staff, from the clef in force there
    st={}; cl=None; G=[]
    for t in toks:
        if t[0]=='c': cl=t[1]
        elif t[0]=='n':
            g+=1; G.append((t,cl)); j=r['R'][g]
            if j is not None: st.setdefault(r['D'][j][0],collections.Counter())[cl]+=1
    rng={}
    for g,(t,cl) in enumerate(G):
        j=r['R'][g]
        if j is not None: n,x=r['D'][j][:2]; a=rng.setdefault(n,[x,x]); a[0]=min(a[0],x); a[1]=max(a[1],x)
    pic={}
    for n,(a,b) in rng.items():
        L=[]; ks=sorted({kb for c in st[n] for kb in bk(c) if 0<=kb<=12})
        for kb in ks:
            for z in find(r['S'][n][2]['img'],kb,T,.72): L.append((z[0],kb)+z[1:])
        ns=sorted(rng); lo=a-75 if n==ns[0] else 0; hi=b+75 if n==ns[-1] else 9e9
        L=[z for z in L if lo<z[0]<hi]
        if len(st[n])>1:
            xs={}
            for g,(t,cl) in enumerate(G):
                j=r['R'][g]
                if j is not None and r['D'][j][0]==n: xs.setdefault(cl,[]).append(r['D'][j][1])
            cut=sorted((min(v),max(v),c) for c,v in xs.items() if c)
            def clef_at(x):
                for i,(q0,q1,c) in enumerate(cut):
                    if i+1==len(cut) or x<cut[i+1][0]-75 or x<q1: return c
            L=[z for z in L if z[1] in bk(clef_at(z[0]))]
        pic[n]=sorted(L)
    # signs of the file, set on the picture
    want=[]; pend=[]; g=-1; used=collections.defaultdict(set); bad=[]
    roman={}; reset=set(); out=[]; cur={}
    seq=[]
    for t in toks:
        if t[0]=='n': g+=1; seq.append(('n',g,t))
        elif t[0]=='s' and t[2] in 'xy': seq.append(('s',g+1,t))
    for z in seq:
        if z[0]!='s': continue
        _,g1,t=z
        if g1>=len(r['R']) or r['R'][g1] is None: bad.append(('no place',t)); continue
        n,x,_,_=r['D'][r['R'][g1]]; c=[s for s in pic[n] if s[1]==t[1] and -80<s[0]-x<6 and s[0] not in used[n]]
        c=[s for s in c if s[2]==t[2]] or [s for s in c if s[3]>=.86]
        if not c: bad.append(('not on page',t,n,x)); continue
        s=max(c); used[n].add(s[0])
        if s[2]!=t[2]: bad.append(('other sign on page',t,n,x,s))
    pic={n:[s for s in pic[n] if s[0] in used[n] or s[3]>=.86] for n in pic}
    extra=[(n,s) for n in pic for s in pic[n] if s[0] not in used[n]]
    for g,(t,cl) in enumerate(G):
        if cl is None or t[1] not in bk(cl): continue
        j=r['R'][g]
        if j is None: out.append((g,t[2],t[1],None)); continue
        n,x=r['D'][j][:2]; L=[s for s in pic[n] if s[1]==t[1] and s[0]<x+4]
        out.append((g,t[2],t[1],L[-1][2] if L else 'y'))
    return out,pic,bad,extra
if __name__=='__main__':
    T=pickle.load(open('tp50.pkl','rb')); M=pagemap(); P=json.load(open('g50_pages.json')); R={}; c=collections.Counter()
    for f in sorted(P):
        r=best(f,M,P)
        if not r: print('no page',f); continue
        o,pic,bad,ex=decide(r,T); R[f]=dict(o=o,bad=bad,ex=ex,q=r['q'],pic=pic,rng=None); 
        c['B']+=len(o); c['unread']+=sum(1 for a in o if a[3] is None); c['flat']+=sum(1 for a in o if a[3]=='x')
        for b in bad: c[b[0]]+=1
        c['extra']+=len(ex); c['files with doubt']+=bool(bad or ex or any(a[3] is None for a in o))
    print(c); pickle.dump(R,open('de50.pkl','wb'))
