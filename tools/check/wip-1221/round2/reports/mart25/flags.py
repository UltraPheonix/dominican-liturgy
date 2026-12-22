from cmp import *
HAND=re.compile(r"^(?:Memori[ae]m?|Festum|I{1,3}|cl\w*\.?|classis\.?|d\.|1|[1Il|]?\W*[º°o]\W*|\d+\W*|✡|✠|\W+|Pen\w*|[Uu]ltimo|loco:?|Loco:?|Legitur|die|Novembris|Anniversárium|A|JANUARIUS|FEBRUARIUS|MARTIUS|APRILIS|MAJUS|MAIUS|JUNIUS|JULIUS|AUGUSTUS|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER|Duplex|Simplex|Totum|Semiduplex)$")
def hand(s): return all(HAND.match(w) for w in s.split())
def flags(k,D):
    st,dt,M,do,par=ddiff(k,D[k][1]); _,vt,VM,vo=vdiff(k); F={}
    def pos(i):
        # vision word near site index i
        for d_ in range(0,12):
            for j in (i-d_,i+d_):
                if j in VM: return vt[VM[j]],(i-j)
        return None,0
    for i1,i2,a,b,j in do:
        if a.replace('⟪','').replace('⟫','').lower()==b.lower() and ('⟪' in a or '⟫' in a): continue
        if not a and hand(b): continue
        F.setdefault((i1,i2),{'a':a})['d']=b
    dbad={i for f in F for i in range(f[0],max(f[1],f[0]+1))}
    for i1,i2,a,b,j in vo:
        if not a or b in('~',''):  # vision-only insertion or missing
            continue
        if i2-i1>1 or ' ' in b: # unequal replace: no reading of Vision there; dots decides
            continue
        if a.strip('⟪⟫')==b: continue
        F.setdefault((i1,i2),{'a':a})['v']=b
    for i,w,t in par: F.setdefault((i-1,i+1),{'a':t})['p']=w
    out=[]
    for (i1,i2),f in sorted(F.items()):
        w,off=pos(i1); f.update(i1=i1,i2=i2,k=k,w=w,off=off,ctx=' '.join(x[0] for x in st[max(0,i1-3):i2+3])); out.append(f)
    # unread: site words with neither
    return out
if __name__=='__main__':
    import collections
    P=load(); D=dots(P); ks=[k for k in D if k in T]; n=0
    for k in ks:
        fl=flags(k,D); n+=len(fl)
        for f in fl: print(k,f['i1'],f['a'],'| d:',f.get('d'),'| v:',f.get('v'),'| p:',f.get('p'))
    print(len(ks),n,[k for k in D if k not in T])
