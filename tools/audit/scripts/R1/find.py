import json,re,sys,os
sys.path.insert(0,'/tmp/R1')
ROOT='/home/claude/dominican-liturgy'
def load(fn):
    s=open(os.path.join(ROOT,fn),encoding='utf8').read()
    i=re.search(r'(?:var\s+\w+|window\.\w+)\s*=\s*',s).end(); j=max(s.rfind('}'),s.rfind(']'))+1
    return json.loads(s[i:j])
D=load('data/readings33.js')
pats=sys.argv[1:]
for k,v in D.items():
    for n,r in enumerate(v):
        t=r.get('la') or ''
        for p in pats:
            ii=t.lower().find(p.lower())
            if ii>=0: print(k,n,r['type'],r['ref'],r.get('p33'),'|',t[max(0,ii-70):ii+80])
