from lib import *
T=json.load(open(SITE))
def toks(t): return t.split()
DATE=re.compile(r'(?:Kal[ée]nd|N[óo]n[ai]|Id[uú]|Idib|Pr[íi]die).{0,40}(?:Lun|$)',re.I)
def site_tokens(k):
    out=[]
    for i,p in enumerate(T[k]['paras']):
        for w in p.split(): out.append((w,i))
    return out
def vis_tokens(k):
    """vision tokens of the pages, hyphens joined; each (word, meta)"""
    W=[]
    for n,s in T[k]['pages']:
        if n>185: continue
        W+=words(n,s)
    out=[];i=0
    while i<len(W):
        w=W[i][0]
        if re.search(r'[a-zá-úæœǽý][-­–¬]$',w) and i+1<len(W) and W[i+1][3]!=W[i][3]:
            # join with next line's first alphabetic word
            j=i+1
            out.append((w[:-1]+W[j][0],W[i],W[j])); i=j+1; continue
        out.append((w,W[i],None)); i+=1
    return out
def align(a,b):
    """a,b lists of strings; returns opcodes on keys"""
    return difflib.SequenceMatcher(None,[key(x) or x for x in a],[key(x) or x for x in b],autojunk=False).get_opcodes()
if __name__=='__main__':
    import collections
    C=collections.Counter(); tot=0
    for k in T:
        st=site_tokens(k); vt=vis_tokens(k)
        ops=align([x[0] for x in st],[x[0] for x in vt])
        for op,i1,i2,j1,j2 in ops:
            if op=='equal':
                for i,j in zip(range(i1,i2),range(j1,j2)):
                    if st[i][0]!=vt[j][0]: C[('eq',)]+=1
                    tot+=1
            elif i2>i1: C[op]+=i2-i1
    print(tot,C)
