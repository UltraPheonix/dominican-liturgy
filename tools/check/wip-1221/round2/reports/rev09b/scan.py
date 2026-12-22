import datetime,re,sys,collections,bisect
from s import Day
from corp import *
C=corpus(); lines=collections.OrderedDict()
d=datetime.date(2027,3,28)
while d<=datetime.date(2027,6,30):
    x=str(d); N=Day('new',x)
    for h,R in N.D['h'].items():
        for r in R:
            for l in N.g(r[0]).split('\n'):
                if re.match(r'^(⟦\w+⟧)?<n>',l) or '§' in l[:3] or l.startswith('<h>'): continue
                l=re.sub(r'^⟦\w+⟧','',l); l=re.sub(r'<r>.*?</r>|<n>.*?</n>|<[^>]+>','',l).replace('✠','').strip()
                if l: lines.setdefault(l,[]).append(x[5:]+h[:4])
    d+=datetime.timedelta(1)
print(len(lines),'lines',file=sys.stderr)
def where(v,i):
    s,pos=C[v]; return pos[bisect.bisect_right([p[0] for p in pos],i)-1][1]
def inn(q):
    for v in '12':
        i=C[v][0].find(q)
        if i>=0: return v,i
out=open('scan.tsv','w')
nb=0
for l,ds in lines.items():
    q=norm(l)
    if len(q)<4 or inn(q): continue
    W=[w for w in l.split() if norm(w)]; i=0; br=[]
    while i<len(W):
        lo=i; j=i+1; last=None
        # grow
        while j<=len(W) and inn(norm(' '.join(W[i:j]))): last=j; j+=1
        if last is None: br.append('['+W[i]+']'); i+=1; continue
        if i>0: br.append(' '.join(W[max(0,i-3):i])+' || '+' '.join(W[i:i+3]))
        i=last
    nb+=1; out.write('\t'.join([str(len(ds)),ds[0],l[:200],' ## '.join(br[:8])])+'\n')
print(nb,'not found whole',file=sys.stderr)
