"""MOD, p. lxv: first, last or only prayer with the long ending; prayers in the middle with the short one."""
import json,re
from collections import Counter
from load import na
A=json.load(open('/tmp/qc/out/rub09/facts.json'))
def kind(p):
    t=na(p).strip()
    t=re.sub(r'[^a-z ]','',t)
    if 'praeparatione' in t: return 'prep'
    if re.search(r'in unitate (ejusdem )?spiritus sancti deus per omnia saecula saeculorum$',t): return 'LONG'
    if re.search(r'per (eumdem )?christum dominum nostrum$',t) or re.search(r'qui (tecum )?viv\w+ et regn\w+ per omnia saecula saeculorum$',t): return 'short'
    if t.endswith('christum dominum nostrum'): return 'short'
    return '?'+t[-50:]
c=Counter();ex={}
for d in sorted(A):
    for h in('Laudes','Vespera'):
        x=A[d][h];P=[]
        if x.get('prayer'): P.append(x['prayer'][-1] if x['prayer'][0].startswith('Kyrie') else x['prayer'][0])
        for m in x['mem']: P.append(m['pr'][-1] if m['pr'] else 'praeparatione')
        k=[kind(p) for p in P];n=len(k)
        for i,q in enumerate(k):
            e='LONG' if i in(0,n-1) else 'short'
            if q=='prep': continue
            if q!=e: c[(e,q if q[0]!='?' else '?')]+=1;ex.setdefault((e,q if q[0]!='?' else '?'),[]).append((d,h,i,n,q[-60:],P[i][:50]))
print(c)
for k,v in ex.items(): print(k,len(v),len(set(x[0] for x in v)),'days');[print('   ',x) for x in v[:22]]
