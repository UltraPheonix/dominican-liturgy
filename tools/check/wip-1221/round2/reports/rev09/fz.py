# for each unmatched sentence: nearest place in the machine text and the differing bits
import sys,re
from loc import *
import difflib
def near(y):
    n=na(y); best=None
    for b in TX:
        T=TX[b]
        for k in range(0,max(1,len(n)-11),6):
            g=n[k:k+12]
            i=T.find(g); c=0
            while i>=0 and c<6:
                st=max(0,i-k-8); seg=T[st:st+len(n)+20]
                r=difflib.SequenceMatcher(None,n,seg,autojunk=False)
                m=sum(x.size for x in r.get_matching_blocks())/len(n)
                if best is None or m>best[0]: best=(m,b,page(b,i),r,seg,n)
                i=T.find(g,i+1); c+=1
    if not best: return 'NOWHERE'
    m,b,p,r,seg,n=best
    o=[]
    ops=[x for x in r.get_opcodes() if x[0]!='equal']
    for t,a1,a2,b1,b2 in ops:
        if (a1==0 and a2==0) or (a1==len(n)): continue
        o.append('site "%s[%s]%s" book-ocr "%s"'%(n[max(0,a1-8):a1],n[a1:a2],n[a2:a2+8],seg[b1:b2]))
    return 'vol%s pdf %d (%.2f): %s'%(b[-1],p,m,'; '.join(o)[:400])
for l in open(sys.argv[1]):
    m=re.match(r'(\S+) (\w+) NOTFOUND: (.*)',l.rstrip('\n'))
    if not m or m.group(2)=='Prim' and 'prim' not in sys.argv: continue
    print(m.group(1),m.group(2))
    for y in m.group(3).split(' || '):
        if len(na(y))<6: continue
        print('   ',y[:70],'=>',near(y))
