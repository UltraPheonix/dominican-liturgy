"""a day of the restored Holy Week (data/holyweek_text.js 1959) against the machine reading of the Missale O.P. 1965, both ways: cmp59.py KEY A B"""
import sys,re,json,difflib; sys.path.insert(0,'/tmp/qc/hw'); sys.argv,K,A,B=[sys.argv[0]],sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
from p59 import nz,m65
s=open('/tmp/wt-push2/data/holyweek_text.js',encoding='utf-8').read(); J=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]['1959'][K]
ours=[]
def w(L):
    for b in L:
        if b.get('blocks'): ours.extend((x,'F') for x in b.get('la','').split()); w(b['blocks'])
        else: ours.extend((x,b['t']) for x in re.sub(r'[{}*^]',' ',b.get('la','')).split())
for sec in J: w(sec['blocks'])
book=m65(A,B).split()
a=[(nz(x),x,t) for x,t in ours if nz(x) and x not in('C','S')]; b=[(nz(x),x) for x in book if nz(x) and x not in('C','S','€')]
a=[x for x in a if len(x[0])>1 or x[0] in 'aeo']; b=[x for x in b if len(x[0])>1 or x[0] in 'aeo']
print(K,len(a),len(b))
for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[x[0] for x in a],[x[0] for x in b],autojunk=False).get_opcodes():
    if op=='equal': continue
    p=''.join(x[0] for x in a[i1:i2]); q=''.join(x[0] for x in b[j1:j2])
    if op=='replace' and (p==q or difflib.SequenceMatcher(None,p,q).ratio()>.74): continue
    print(op,'| ours',a[i1][2] if i1<len(a) else '',' '.join(x[1] for x in a[i1:i2])[:260],'| book',' '.join(x[1] for x in b[j1:j2])[:260],'| after',' '.join(x[1] for x in a[max(0,i1-3):i1]))
