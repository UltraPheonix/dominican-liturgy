# writes ledger.tsv from the dictionary V (index in list_09c.json -> days, verdict, how) and the list X of rubrics the list lacked
import json,collections,re
L=json.load(open('/tmp/qc/part/list_09c.json')); V={}; X=[]
def s(ix,days,ver,how):
    for i in (ix if hasattr(ix,'__iter__') else [ix]): V[i]=(days,ver,how)
exec(open('/tmp/qc/out/part09c/verdicts.py').read())
with open('/tmp/qc/out/part09c/ledger.tsv','w') as f:
    f.write('page\trubric\tdays governed\tverdict\thow checked / evidence\n')
    for i,r in enumerate(L):
        d,v,h=V.get(i,('','not-checked',''))
        f.write('\t'.join(['pdf %d'%r['p'],' '.join(re.sub(r'\s+',' ',r['t']).split()[:8]),d,v,h])+'\n')
    for p,t,d,v,h in X: f.write('\t'.join(['pdf %s (added)'%p,t,d,v,h])+'\n')
c=collections.Counter(V.get(i,('','not-checked',''))[1] for i in range(len(L))); print(len(L),sum(c.values()),dict(c)); print('added',len(X),dict(collections.Counter(x[3] for x in X)))
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: print([i for i in range(len(L)) if i not in V])
