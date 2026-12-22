# compare worktree with v615 (/tmp/wt-live): words must be the same; direction lines counted by number
import sys; sys.path.insert(0,'/tmp/qc/out/posture')
from lib import *
import difflib
OWN=re.compile(r'^⟦\w+⟧<n>.*⟨\w+⟩</n>$'); OLD=re.compile(r'^⟦\w*⟧<n>In choir \(Cær')
rites=[a for a in sys.argv[1:] if a in ('1954','1909')] or ['1954','1909']
def core(cells):    # the lines that are not directions, sequence, flags off for the blessing
    A=[];E=[]
    for a,e in cells:
        e=e if e is not None else a
        if len(e)!=len(a): e=(e+['']*len(a))[:len(a)]
        for x,y in zip(a,e):
            if OWN.match(x) or OLD.match(x): continue
            A.append(x);E.append(y)
    return A,E
for rite in rites:
    bad=collections.Counter(); ex=collections.defaultdict(list); add=collections.Counter(); rem=collections.Counter(); exa={}
    N=days(rite); O=days(rite,'/tmp/wt-live')
    for (dt,d,X),(dt0,d0,Y) in zip(N,O):
        assert dt==dt0
        meta=lambda q:{k:v for k,v in q.items() if k not in('h','b','k')}
        if meta(d)!=meta(d0): bad['meta']+=1
        for h in Y:
            if [len(c) for c in X[h]] is None: pass
            if len(X[h])!=len(Y[h]): bad['rows']+=1; ex['rows'].append((dt,h))
            for i in (0,1):
                n,o=core(X[h])[i],core(Y[h])[i]
                if n!=o:
                    for t in difflib.unified_diff(o,n,lineterm='',n=0):
                        if t[:2] in('--','++','@@'): continue
                        k=(i,t[0],re.sub(r'\s+',' ',t[1:])[:90]); bad[k]+=1; ex[k].append((dt,h))
            cn=lambda C: collections.Counter((x,y) for a,e in C for x,y in zip(a,(e if e is not None else a)) if OWN.match(x) or OLD.match(x))
            a,b=cn(X[h]),cn(Y[h])
            for (x,y),v in (a-b).items(): add[(x,y)]+=v; exa.setdefault(('+',x),[]).append(dt+' '+h)
            for (x,y),v in (b-a).items(): rem[(x,y)]+=v; exa.setdefault(('-',x),[]).append(dt+' '+h)
    print('=====',rite,'WORDS (not directions) changed:'); 
    for k,v in bad.most_common(60): print('  ',k,v,ex[k][:3])
    if 'v' in sys.argv:
        print('-- added'); 
        for (x,y),v in sorted(add.items(),key=lambda t:-t[1]): print('  +%5d %s || %s   %s'%(v,x[:230],re.sub(r'^⟦\w*⟧<n>','',y)[:60],exa[('+',x)][:2]))
        print('-- removed')
        for (x,y),v in sorted(rem.items(),key=lambda t:-t[1]): print('  -%5d %s   %s'%(v,x[:200],exa[('-',x)][:2]))
    else: print('added',sum(add.values()),'removed',sum(rem.values()))
