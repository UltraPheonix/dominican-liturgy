"""Mixed sources: every line of the 1909 data looked up in the machine readings of the two 1909 volumes (two readers) and in the 1924 book's data."""
import json,re,os,glob,sys,collections
from load import *
def words(s):
    s=na(re.sub(r'<[^>]+>','',s)).replace('j','i').replace('v','u')
    s=re.sub(r'(\w)- (\w)',r'\1\2',s)
    return re.findall('[a-z]+',s)
def sh(w,n=4): return {hash(tuple(w[i:i+n])) for i in range(len(w)-n+1)}
def read(p):
    s=open(p).read()
    try: x=json.loads(s,strict=False)
    except Exception: return ' '.join(m.group(1).replace('\\n','\n') for m in re.finditer(r'"text": ?"((?:[^"\\]|\\.)*)"',s))
    if isinstance(x,list): return '\n'.join((y.get('text') or '') if isinstance(y,dict) else str(y) for y in x)
    return json.dumps(x,ensure_ascii=False)
S9=set()
for v in ('v1','v2'):
    for p in sorted(glob.glob('/tmp/w09/breviarium_1909_%s/*.json'%v)):
        S9|=sh(words(re.sub(r'-\s*\n\s*','',read(p))))
for p in glob.glob('/tmp/w09/vision_breviarium_1909_v1/*.json'):
    S9|=sh(words(re.sub(r'-\s*\n\s*','',read(p))))
print('1909 shingles',len(S9),file=sys.stderr)
S24=set()
for f in sorted(glob.glob('/tmp/wt-qc/data/office/20*/*.json'))+['/tmp/wt-qc/data/office/common.json']:
    D=json.load(open(f));B=D.get('b') or D
    for t in B.values():
        if isinstance(t,str):
            for l in t.split('\n'): S24|=sh(words(l))
print('1924 shingles',len(S24),file=sys.stderr)
W=collections.defaultdict(list)
for d in days():
    X=load(d)
    for h in H:
        for q in rows(X,h):
            hd=head(q)
            for f,l in q:
                if l.startswith('§') or 'præparatione' in l: continue
                W[l].append((d,h,f,hd))
out=[]
for l,v in W.items():
    w=words(l)
    if len(w)<6: continue
    s=sh(w);a=len(s&S9)/len(s);b=len(s&S24)/len(s)
    if a<0.6: out.append((round(a,2),round(b,2),len(v),v[0][0],v[0][1],v[0][2],v[0][3],l))
out.sort(key=lambda x:(-x[1],x[0]))
with open('mixed.txt','w') as g:
    for o in out: g.write(' | '.join(map(str,o))[:420]+'\n')
print(len(W),'lines',len(out),'weak; of these in 1924',sum(o[1]>=.6 for o in out))
