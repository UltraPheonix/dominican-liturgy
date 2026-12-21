from memfer import *
from collections import defaultdict
cnt=0
allc=defaultdict(list)
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    for h in('Laudes','Vespera'):
        seenA={};seenC={};seenV={}
        # main
        for hd,ls in blocks(x,h):
            if hd.startswith('Memoria'): break
            for f,l in ls:
                t=nk(l)
                if l.startswith('<r>Ant.'): seenA.setdefault(t.replace('ant ','',1),'MAIN '+hd)
                if hd=='Oratio' and not l.startswith(('<r>','<n>')) and len(t)>30: seenC.setdefault(t[:80],'MAIN')
                if l.startswith('<r>℣') and hd in('Hymnus','Versiculus'): seenV.setdefault(t,'MAIN '+hd)
        for hd,a,v,r,c,ls in memo(x,h):
            cnt+=1
            c=[q for q in c if len(nk(q))>15]
            if len(a)!=1 or len(v)<1 or len(r)<1 or len(c)!=1: print('STRUCT',d,h[:4],hd,len(a),len(v),len(r),len(c),[q[:50] for q in c])
            for q in a:
                t=nk(q).replace('ant ','',1)
                if t in seenA: print('DUPANT',d,h[:4],hd,'==',seenA[t],'|',t[:60])
                seenA[t]=hd
            for q in v[:1]:
                t=nk(q)
                if t in seenV: print('DUPVERS',d,h[:4],hd,'==',seenV[t],'|',t[:60])
                seenV[t]=hd
            for q in c:
                t=nk(q)[:80]
                if t in seenC: print('DUPCOL',d,h[:4],hd,'==',seenC[t],'|',t[:60])
                seenC[t]=hd
print(cnt)
