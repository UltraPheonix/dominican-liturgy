"""real words only: ours has a word that the page has not, or the reverse, or another word; with both contexts"""
import re,sys,json,collections; sys.argv=['x']+sys.argv[1:]
src=open('/tmp/w62/lapcmp.py').read().split("print(len(seen),'lines')")[0]; exec(src)
from rapidfuzz.distance import Levenshtein as Lv
VOC=collections.Counter(w for v in S for _,w,_ in S[v]); n=0
for k,(d,h,l) in seen.items():
    ws=k.split(' '); F=[fold(x) for x in ws]; r,v,z=find(F)
    if r<.8: continue
    a,sm=z; seg=S[v][a:]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal' or i2<=2 or (i2==len(ws) and op!='replace') : continue
        x=''.join(F[i1:i2]); y=''.join(q[1] for q in seg[j1:j2])
        if x==y or (x and y and Lv.distance(x,y)<=max(1,len(x)//4)): continue
        A=[w for w in F[i1:i2] if VOC[w]>2]; Bb=[q[1] for q in seg[j1:j2] if VOC[q[1]]>4 and len(q[1])>1]
        if not A and not Bb: continue
        if sorted(F[i1:i2])==sorted(q[1] for q in seg[j1:j2]): continue
        # a word broken over the line end, or moved by the reader
        near=' '.join(q[1] for q in seg[max(0,j1-6):j2+7]); 
        if A and all(w in near.split() for w in A) and not Bb: continue
        if Bb and all(w in F[max(0,i1-7):i2+8] for w in Bb) and not A: continue
        n+=1; print(str(d)[5:],h[:3],v[0]+seg[min(j1,len(seg)-1)][2],round(r,2),'| '+' '.join(ws[max(0,i1-3):i1])+' ['+' '.join(ws[i1:i2])[:60]+'] '+' '.join(ws[i2:i2+2]),'| '+' '.join(q[0] for q in seg[max(0,j1-3):j1])+' ['+' '.join(q[0] for q in seg[j1:j2])[:60]+'] '+' '.join(q[0] for q in seg[j2:j2+2]))
print(n)
