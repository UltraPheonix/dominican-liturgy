import re,bisect,difflib,sys
from corp import *
C=corpus()
def where(v,i):
    s,pos=C[v]; return pos[bisect.bisect_right([p[0] for p in pos],i)-1][1]
rows=[l.rstrip('\n').split('\t')[:3] for l in open('scan.tsv')]
# full lines again
import datetime
from s import Day
full={}
d=datetime.date(2027,3,28)
while d<=datetime.date(2027,6,30):
    N=Day('new',str(d))
    for h,R in N.D['h'].items():
        for r in R:
            for l in N.g(r[0]).split('\n'):
                if re.match(r'^(⟦\w+⟧)?<n>',l) or l.startswith('<h>'): continue
                l=re.sub(r'^⟦\w+⟧','',l); l=re.sub(r'<r>.*?</r>|<n>.*?</n>|<[^>]+>','',l).replace('✠','').strip()
                full.setdefault(l[:200],l)
    d+=datetime.timedelta(1)
seen=set(); none=[]
for n,d,t in rows:
    if d.endswith('Prim'): continue
    l=full.get(t,t); l=re.sub(r'(Per (eúmdem )?(Dóminum|Christum)|Qui (tecum )?viv).*$','',l); l=re.sub(r'(,?\s*allel[uú]i?a[.,]?)+\s*$','',l,flags=re.I); q=norm(l)
    if len(q)<30: continue
    best=None
    for st in range(0,max(1,len(q)-18),9):
        ch=q[st:st+18]
        for v in '12':
            i=C[v][0].find(ch); k=0
            while i>=0 and k<6:
                a=max(0,i-st-10); w=C[v][0][a:a+len(q)+60+len(q)//8]
                # quick score
                sc=sum(1 for z in range(0,len(q)-12,12) if q[z:z+12] in w)/max(1,len(range(0,len(q)-12,12)))
                if best is None or sc>best[0]: best=(sc,v,a,w)
                i=C[v][0].find(ch,i+1);k+=1
        if best and best[0]>.85: break
    if not best: none.append((d,t[:80])); continue
    sc,v,a,w=best
    m=difflib.SequenceMatcher(None,q,w,autojunk=False); ops=m.get_opcodes(); out=[]
    for k,(o,i1,i2,j1,j2) in enumerate(ops):
        if o=='equal' or (i1==0 and k==0 and o=='insert') or (k==len(ops)-1 and o=='insert'): continue
        x,y=q[i1:i2],w[j1:j2]
        if x in('allelui','alleluia','allelu') : continue
        out.append('%s[%s>%s]%s'%(q[max(0,i1-9):i1],x,y,q[i2:i2+7]))
    key=tuple(out)
    if key in seen or not out: continue
    seen.add(key)
    print(n,d,'%s:%d %.2f'%(v,where(v,a),sc),'|',l[:36],'|','  '.join(out)[:330])
print('NONE',none)
