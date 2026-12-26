from eng import *; from point import *
import sys
cl0={'c':'c3','x':'c3','s':'c2'}; ten={'c':'h','x':'e','s':'i'}
ok=tot=0; bad=collections.defaultdict(list); K=collections.Counter(); O=collections.Counter()
L=list(sh.members('mt'))
cln=lambda x: re.sub(r'[a-m][xy]|[v/ !,\d]','',x)
for n,(id,v,cl,bar,cur,f) in enumerate(L):
    if cl!=cl0[v] or bar==',' : continue
    nx=L[n+1][1] if n+1<len(L) else '-'; txt=''.join(a for a,_ in cur).strip(); 
    q='?' in txt[-4:]
    kind='med' if bar==';' else 'q' if q and v!='c' else 'fin'
    if v=='c' and bar=='::' : kind={'s':'toS','x':'toX'}.get(nx,'fin')
    S,M=stress(cur); N,A=point(v,kind,S,f)
    act=[cln(x) for _,x in cur]; exp=[cln(N.get(i,ten[v])) for i in range(len(cur))]
    # beginnings of Christ's sentences are not the ending's business
    if v=='x': exp=[a if len(a)>4 and i<2 and i not in N else e for i,(a,e) in enumerate(zip(act,exp))]
    K[(v,kind)]+=1
    if act==exp: O[(v,kind)]+=1
    else: bad[(v,kind)].append((txt[-44:],' '.join(act[-7:]),' '.join(exp[-7:])))
for k in K: print(k,O[k],'of',K[k])
for k in bad:
    print('==',k)
    for t,a,e in bad[k]: print('   %-44s J: %-34s rule: %s'%(t,a,e))
