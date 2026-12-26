"""the English of the Passions word by word against the St Dominic Missal of 1959 (its text layer) and the Douay-Rheims of the site"""
import re,sys,difflib,unicodedata,pymupdf
sys.path.insert(0,'/tmp/qc/hw'); from plat import W,D,find
d=pymupdf.open('/tmp/en_sources/dm.pdf')
def F(w): return ''.join(c for c in unicodedata.normalize('NFD',w.lower()) if c.isalpha())
def dm(a,b):
    out=[]
    for n in range(a,b+1):
        t=d[n-1].get_text(); t=re.sub(r'-\s*\n','',t)
        for x in t.split():
            if F(x): out.append((F(x),x,n))
    return out
PG={'mt':(313,327),'mc':(333,341),'lc':(346,354),'jo':(366,378)}
if __name__=='__main__':
    for c in D:
        V=dm(*PG[c]); T=[]
        for b in find(D[c][0]):
            if b['t']=='T' and b.get('pp')!='title':
                for x in re.sub(r'\{[^}]*\}|\^',' ',b['en']).split():
                    if F(x): T.append((F(x),x))
        sm=difflib.SequenceMatcher(None,[t[0] for t in T],[v[0] for v in V],autojunk=False); M=[x for x in sm.get_matching_blocks() if x.size>=4]
        a0,b0=M[0].a,M[0].b; a1,b1=M[-1].a+M[-1].size,M[-1].b+M[-1].size
        same=sum(x.size for x in M); print('###',c,'ours',len(T),'missal',len(V),'same',same,'first match at our word',a0,' '.join(t[1] for t in T[a0:a0+8]),'| last',a1)
        for op,i1,i2,j1,j2 in sm.get_opcodes():
            if op!='equal' and i1>=a0 and i2<=a1:
                o=' '.join(t[1] for t in T[i1:i2]); v=' '.join(x[1] for x in V[j1:j2])
                if difflib.SequenceMatcher(None,''.join(t[0] for t in T[i1:i2]),''.join(x[0] for x in V[j1:j2])).ratio()<.86: print('  p%d %s [ours: %s | 1959: %s ]'%(V[min(j1,len(V)-1)][2],' '.join(t[1] for t in T[max(0,i1-3):i1]),o[:200],v[:200]))
