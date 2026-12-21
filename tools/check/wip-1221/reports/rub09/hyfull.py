"""Every hymn on the site set beside the same hymn in the 1909 volumes, word by word in order (machine reading; doxologies included)."""
import json,re,glob,sys,collections,difflib
from load import *
from t3d import rng
W=lambda s:re.findall('[a-z]+',na(re.sub('<[^>]+>',' ',s)).replace('j','i'))
def read(p):
    s=open(p).read()
    try: x=json.loads(s,strict=False);return '\n'.join((y.get('text') or '') for y in x if (y.get('category') or '') not in('Page-header','Page-footer'))
    except Exception: return '\n'.join(m.group(1).replace('\\n','\n') for m in re.finditer(r'"text": ?"((?:[^"\\]|\\.)*)"',s))
C9=[];pg=[]
for v in('v1','v2'):
    for p in sorted(glob.glob('/tmp/w09/breviarium_1909_%s/*.json'%v)):
        w=W(re.sub(r'-\s*\n\s*','',read(p)));C9+=w;pg+=[(v,int(p[-9:-5]))]*len(w)
pos=collections.defaultdict(list)
for i in range(len(C9)-2): pos[tuple(C9[i:i+3])].append(i)
S={}
for d in days():
    X=load(d)
    for h in H:
        for q in rows(X,h):
            if (head(q) or '')!='Hymnus': continue
            t=' '.join(l for f,l in q if not l.startswith(('<h>','<n>','<r>')) and 'præparatione' not in l)
            w=W(t)
            if len(w)>12: S.setdefault(tuple(w),[]).append((d,h))
print(len(S),'different hymn texts',file=sys.stderr)
for w,v in sorted(S.items(),key=lambda x:x[1][0]):
    best=None
    for i in pos.get(tuple(w[:3]),[])+pos.get(tuple(w[1:4]),[]):
        b=C9[i:i+len(w)+45];m=difflib.SequenceMatcher(None,w,b,autojunk=False);s=sum(x.size for x in m.get_matching_blocks())
        if best is None or s>best[0]: best=(s,i,b,m)
    dl=rng(sorted({d for d,h in v}))[:110];hs='/'.join(sorted({h[:4] for d,h in v}))
    if not best: print('NOT FOUND |',' '.join(w[:6]),'|',hs,dl);continue
    s,i,b,m=best;o=[]
    for op,a1,a2,b1,b2 in m.get_opcodes():
        if op=='equal' or a1>=len(w): continue
        if op=='insert' and (a1==0 or b2-b1>25): continue
        x,y=' '.join(w[a1:a2]),' '.join(b[b1:b2])
        if x.replace(' ','')==y.replace(' ',''): continue
        if op=='insert': o.append('+['+y+'] after '+w[a1-1])
        else: o.append('%s -> %s'%(x or '-',y or '(not there)'))
    if o: print('%s pdf %d | %s | %s %s | %s'%(pg[i][0],pg[i][1],' '.join(w[:5]),hs,dl,' ; '.join(o)[:420]))
