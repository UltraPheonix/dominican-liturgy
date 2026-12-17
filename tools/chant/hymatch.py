import json,re,difflib,unicodedata,glob,os
K=lambda s:''.join(c for c in unicodedata.normalize('NFD',re.sub(r'<[^>]+>','',s).lower().replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('j','i')) if c.isalpha() and c<'\x7f')
W='/tmp/wt-push2/'; m=json.load(open(W+'data/chant/office.json')); m=m.get('map',m)
def gt(g): return K(re.sub(r'\([^)]*\)','',re.sub(r'<i>[^<]*</i>|<sp>[^<]*</sp>','',g.split('%%')[-1])))
S={}
for k,v in m.items():
    if k.startswith('hy'): S.setdefault(v[0],[v,[]])[1].append(k)
T={}
for f in S:
    p=W+'data/chant/op/%s.gabc'%f
    if os.path.exists(p): T[f]=gt(open(p).read())
GB=[x for x in json.load(open(W+'tools/omr/gb_op.json')) if x.get('op')=='hy']
d=json.load(open('/tmp/qc/miss.json'))
# the full first strophe of each missing hymn
import subprocess
out=[]
for k,o in d.items():
    if o['kind']!='hy': continue
    t=o['txt']; kk=K(t); n=min(len(kk),95)
    c=[]
    for f,x in T.items():
        a=x[:n]; r=difflib.SequenceMatcher(None,kk[:n],a,autojunk=False).ratio() if x[:6]==kk[:6] or x[:20]==kk[:20] else 0
        if r>.8: c.append((round(r,2),'map',f,S[f][0][1:6],S[f][1][:1]))
    for g in GB:
        x=gt(g['gabc']); 
        if x[:6]==kk[:6]:
            r=difflib.SequenceMatcher(None,kk[:n],x[:n],autojunk=False).ratio()
            if r>.8: c.append((round(r,2),'gb',g['id'],g['mode'],g['book'][:22]+' '+str(g['page'])))
    c.sort(key=lambda z:-z[0]); out.append((sum(len(v) for v in o['d'].values()),o['h'][:4],{r:len(v) for r,v in o['d'].items()},o['d'][list(o['d'])[0]][0],t[:60],len(kk),c[:4]))
for x in sorted(out,key=lambda z:-z[0]): print(*x[:6]); [print('      ',c) for c in x[6]]
