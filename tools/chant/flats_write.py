"""wr: write the sound of the B's into a gabc as hard signs (x / y) that also a Roman-minded program (exsurge, Gregorio) sings right: a sign again after a bar or at a new word.
fix(body, want) -> new body; want = list of 'x'/'y' for every B in order, None = keep"""
import re
SEP='/ `,;:'
def isb(q,cl): return (ord(q.lower())-97-3-BP[cl])%7==0
BP={}
def bposition(clef):
    """height (0=d) of b for a clef like c4, f3, cb3"""
    m=re.match(r'([cf])b?(\d)',clef); line=int(m[2]); y=2*(line-1)   # d=first line -> 0
    return y-1 if m[1]=='c' else y+3
def parse(body):
    return re.findall(r'([^()]*)\(([^()]*)\)',body), re.sub(r'.*\)','',body,flags=re.S)
def states(body):
    """(pitch letter, roman state) for every B in order, with the index of the syllable"""
    T,_=parse(body); st={}; cl=None; out=[]
    for i,(t,b) in enumerate(T):
        m=re.match(r'^\s*([cf]b?\d)\s*$',b)
        if m: cl=m[1]; st={}; continue
        tx=re.sub(r'<[^>]*>','',t)
        if i and re.match(r'\s',t) and tx.strip(): st={}
        for m in re.finditer(r'([a-m])([xy#])|([:;,])|([a-mA-M])(?![xy#0-9])|[cf]b?\d',b):
            if m[1]: st[m[1]]=m[2]
            elif m[3]: st={}
            elif m[4]:
                if cl and (ord(m[4].lower())-97-3-bposition(cl))%7==0: out.append((i,m[4].lower(),st.get(m[4].lower(),'y')))
            else: cl=m[0]; st={}
    return out
def fix(body,want):
    out=[]; st={}; ps={}; cl=None; n=0; pos=0          # st: the Roman state, ps: the state that nothing but a sign or a clef ends
    for si,m in enumerate(re.finditer(r'([^()]*)\(([^()]*)\)',body)):
        t,b=m[1],m[2]; pos=m.end()
        c=re.match(r'^\s*([cf]b?\d)\s*$',b)
        if c: cl=c[1]; st={}; ps={}; out.append(m[0]); continue
        tx=re.sub(r'<[^>]*>','',t)
        if si and re.match(r'\s',t) and tx.strip(): st={}
        # groups
        parts=re.split(r'([/ `,;:]+)',b); nb=[]
        for part in parts:
            if not part or part[0] in SEP:
                if any(q in ':;,' for q in part): st={}
                nb.append(part); continue
            if re.fullmatch(r'[cf]b?[1-4]',part): cl=part; st={}; ps={}; nb.append(part); continue      # a new clef in the middle: (z0::c3)
            toks=re.findall(r'[a-m][xy#]|[a-mA-M]|.',part); g=[]; ins=None
            for q in toks:
                if re.match(r'^[a-m][xy#]$',q):
                    # does the next B want this sign?
                    k=n; w=want[k] if k<len(want) else None
                    if w is None or w==q[1] or (ord(q[0])-97-3-bposition(cl))%7: st[q[0]]=ps[q[0]]=q[1]; g.append(q)
                    else: pass                                   # the book has not this sign here: left out
                    continue
                if re.match(r'^[a-mA-M]$',q) and cl and (ord(q.lower())-97-3-bposition(cl))%7==0:
                    w=want[n]; n+=1; cur=st.get(q.lower(),'y')
                    if w and (w!=cur or w!=ps.get(q.lower(),'y')):
                        if any(re.match(r'^[a-mA-M]$',z) and z.lower()==q.lower() for z in g): g.append(q.lower()+w)   # changes inside the group
                        else:
                            at=0
                            while at<len(g) and not re.match(r'^[a-mA-M]',g[at]): at+=1      # after the number of a bar (;1)
                            g.insert(at,q.lower()+w)
                        st[q.lower()]=ps[q.lower()]=w
                g.append(q)
            nb.append(''.join(g))
        out.append(t+'('+''.join(nb)+')')
    assert n==len(want),(n,len(want))
    r=''.join(out)+body[pos:]
    got=[s[2] for s in states(r)]; assert all(w is None or w==g for w,g in zip(want,got)) and len(got)==len(want),[(i,w,g) for i,(w,g) in enumerate(zip(want,got)) if w!=g][:5]
    return r
if __name__=='__main__':
    print(bposition('c4'),bposition('c3'),bposition('f3'),bposition('c2'))
    print(fix('(c4) Glo(f)ri(ixhi)a(ih) (;) Pa(i)tri,(hiHG/ivHG;ih) (::)',['x','x','x','y','y','x']))
