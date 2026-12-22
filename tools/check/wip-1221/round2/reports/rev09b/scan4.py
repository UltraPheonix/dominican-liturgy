import re,bisect
from corp import *
C=corpus()
def where(v,i):
    s,pos=C[v]; return pos[bisect.bisect_right([p[0] for p in pos],i)-1][1]
R=[l.rstrip('\n').split('\t') for l in open('scan3.txt')] if 0 else None
import csv
S={}
seen=set()
bad=re.compile(r'\|\| (allel|et regnat|et regnas|cum Deo|aliórum pl|Dóminum nostrum|Christum Dóminum|nostrum Jesum|Jesum Christum|Fílium tuum|in unitáte|tecum vivit|Luna)|Luna \S+ \|\|')
full={}
for l in open('/tmp/qc/out/rev09b/scan.tsv'):
    n,d,t,b=l.rstrip('\n').split('\t')
    if d.endswith('Prim'): continue
    for x in b.split(' ## '):
        if ' || ' not in x or bad.search(x) or x in seen: continue
        seen.add(x)
        a,c=x.split(' || ')
        if re.search(r'[.:!?]$',a.strip()) or a.strip().endswith('*') or c.strip().startswith('*') or 'allelúia' in a.split()[-1].lower(): continue
        A=norm(a);B=norm(c); hit=None
        for v in '12':
            s=C[v][0]; i=s.find(A)
            while i>=0:
                e=i+len(A); w=s[e:e+len(B)+25]
                # similarity
                import difflib
                r=difflib.SequenceMatcher(None,B,w[:len(B)+2]).ratio()
                if hit is None or r>hit[0]: hit=(r,v,where(v,i),w[:len(B)+6])
                i=s.find(A,i+1)
        print(n,d,'|',a,'||',c,'  <book>', '' if not hit else '%s:%d %s'%(hit[1],hit[2],hit[3]), '' if hit and hit[0]>.75 else '  <<<<')
