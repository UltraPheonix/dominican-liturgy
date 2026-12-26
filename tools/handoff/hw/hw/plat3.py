"""against the Vulgate of the site (chapter, verse): every difference in word or accent"""
import re,sys,difflib
sys.path.insert(0,'/tmp/qc/hw'); from plat import *
R={'mt':('Matthæus',(26,1),(27,66)),'mc':('Marcus',(14,1),(15,46)),'lc':('Lucas',(22,1),(23,53)),'jo':('Joannes',(18,1),(19,42))}
for c,(k,bk) in D.items():
    f,a,b=R[c]; V=[]
    for l in open(W+'bible/la/%s.txt'%f,encoding='utf-8'):
        m=re.match(r'(\d+)\t(\d+)\t(.*)',l)
        if m and a<=(int(m[1]),int(m[2]))<=b: V+=[(N(x,1),x,'%s:%s'%(m[1],m[2])) for x in m[3].split() if N(x)]
    B=find(k); T=[(N(x,1),x) for y in B if y['t']=='T' and y.get('pp')!='title' for x in text(y['la']).split() if not x.startswith('⟦') and N(x)]
    print('###',c,len(T),len(V))
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[x[0] for x in T],[x[0] for x in V],autojunk=False).get_opcodes():
        if op!='equal': print('  ',V[min(j1,len(V)-1)][2],' '.join(x[1] for x in T[max(0,i1-3):i1]),'[ours',' '.join(x[1] for x in T[i1:i2]),'| Vulgate',' '.join(x[1] for x in V[j1:j2]),']')
