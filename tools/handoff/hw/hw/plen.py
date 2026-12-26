"""English of Mark, Luke, John against the Douay-Rheims, verse by verse; and paragraph by paragraph against the Latin's verses"""
import re,sys,difflib
sys.path.insert(0,'/tmp/qc/hw'); from plat import W,D,find,N,text
R={'mc':('Marcus','Marcus',(14,1),(15,46)),'lc':('Lucas','Lucas',(22,1),(23,53)),'jo':('Joannes','Joannes',(18,1),(19,42)),'mt':('Matthæus','Matthew',(26,1),(27,66))}
def F(w): return re.sub('[^a-z]','',w.lower())
def verses(p,a,b):
    o=[]
    for l in open(p,encoding='utf-8'):
        m=re.match(r'(\d+)\t(\d+)\t(.*)',l)
        if m and a<=(int(m[1]),int(m[2]))<=b: o.append(((int(m[1]),int(m[2])),m[3]))
    return o
if __name__=='__main__':
    for c in ('mc','lc','jo'):
        la,en,a,b=R[c]; V=[(F(x),x,v) for v,t in verses(W+'bible/en/%s.txt'%en,a,b) for x in t.split() if F(x)]
        T=[];P=[]
        for n,y in enumerate([y for y in find(D[c][0]) if y['t']=='T' and y.get('pp')!='title']):
            for x in re.sub(r'\{[^}]*\}|\^',' ',y['en']).split():
                if F(x): T.append((F(x),x,n))
        sm=difflib.SequenceMatcher(None,[t[0] for t in T],[v[0] for v in V],autojunk=False); print('###',c,len(T),len(V)); at={}
        for op,i1,i2,j1,j2 in sm.get_opcodes():
            if op!='equal': print('  ',V[min(j1,len(V)-1)][2],' '.join(x[1] for x in T[max(0,i1-4):i1]),'[ours',' '.join(x[1] for x in T[i1:i2]),'| Douay',' '.join(x[1] for x in V[j1:j2]),']')
            else:
                for k in range(i2-i1): at.setdefault(T[i1+k][2],[]).append(V[j1+k][2])
        # the verses of the Latin of each paragraph
        LV=[(N(x),v) for v,t in verses(W+'bible/la/%s.txt'%la,a,b) for x in t.split() if N(x)]
        LT=[(N(x),n) for n,y in enumerate([y for y in find(D[c][0]) if y['t']=='T' and y.get('pp')!='title']) for x in text(y['la']).split() if not x.startswith('⟦') and N(x)]
        lt={}
        for i,j,k in difflib.SequenceMatcher(None,[t[0] for t in LT],[v[0] for v in LV],autojunk=False).get_matching_blocks():
            for q in range(k): lt.setdefault(LT[i+q][1],[]).append(LV[j+q][1])
        for n in sorted(lt):
            A=(min(lt[n]),max(lt[n])); B=(min(at.get(n,[(0,0)])),max(at.get(n,[(0,0)])))
            if A!=B: print('   paragraph',n+1,'Latin',A,'English',B)
