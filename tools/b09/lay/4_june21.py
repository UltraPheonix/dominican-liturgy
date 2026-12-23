"""4_june21.py TREE [--write]: lessons j-iij of 21 June 2027 (table and page: june21.json). A second run changes nothing."""
import json,sys,os,hashlib
T=sys.argv[1]; J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'june21.json'))); f=T+'/data/office1909/%s.json'%J['day'].replace('-','/',1)
C=json.load(open(T+'/data/office1909/common.json')); s=open(f).read(); X=json.loads(s); b=X.setdefault('b',{}); n=0
for r in X['h']['Matutinum']:
    L=b.get(r[0],C.get(r[0],'')).split('\n'); E=b.get(r[1],C.get(r[1],'')).split('\n')
    if not L[0].startswith('<h>Lectio '): continue
    for o,(la,en) in zip(J['old'],J['lessons']):
        i=next((i for i,l in enumerate(L) if l.replace('<c>','').replace('</c>','').startswith(o)),None)
        if i is None: continue
        assert len(L)==len(E),(L[0],len(L),len(E))
        L[i]=la; E[i]=en; k=0
        if o==J['old'][0]:
            if L[i-1]==J['oldhead']: L[i-1]='<r>%s</r>'%J['head'][0]; E[i-1]='<r>%s</r>'%J['head'][1]
            else: L.insert(i,'<r>%s</r>'%J['head'][0]); E.insert(i,'<r>%s</r>'%J['head'][1])
        for q,t in ((0,'\n'.join(L)),(1,'\n'.join(E))): k=hashlib.sha1((('en' if q else '')+t).encode()).hexdigest()[:10]; b[k]=t; r[q]=k
        n+=1; break
use={k for rs in X['h'].values() for r in rs for k in r if k}; X['b']={k:v for k,v in b.items() if k in use}
if n and '--write' in sys.argv: open(f,'w').write(json.dumps(X,ensure_ascii=False,separators=(',',':'))+('\n' if s.endswith('\n') else ''))
print(n,'lessons of',J['day'])
