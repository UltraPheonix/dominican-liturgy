import json,glob,re,difflib,sys
sys.path.insert(0,'/tmp/p9'); from cmp import n
F=json.load(open('/tmp/p9/gaps/fill_use.json')); E=json.load(open('/tmp/p9/gaps/fill_eye.json'))
U={k:v for k,v in F.items() if v.get('checked')!='image' and k not in E}
L=set()
for f in glob.glob('data/office/20*/*.json')+['data/office/common.json']:
    d=json.load(open(f)); b=d.get('b',d)
    for v in b.values():
        if isinstance(v,str):
            for l in v.split('\n'):
                l=re.sub(r'<[^>]+>|⟦\w*⟧','',l).strip(); l=re.sub(r'^(℣\.|℟\.|℟\.br\.|Ant\.)\s*','',l)
                if len(l)>25: L.add(l)
NL={n(l):l for l in L}
res={}
for k,v in U.items():
    parts=[re.sub(r'<[^>]+>|⟦\w*⟧','',l).strip() for l in v['la'].split('\n') if l.strip() and not re.match(r'<r>(Sec|Léctio|Homil)',l)]
    parts=[re.sub(r'^(℣\.|℟\.|℟\.br\.|Ant\.)\s*','',p) for p in parts if len(p)>3]
    out=[]
    for p in parts:
        q=n(p)
        if q in NL: out.append(('same-letters',p,NL[q])); continue
        c=[x for x in NL if q[:40] in x or x[:40] in q]
        if c:
            x=max(c,key=lambda x:difflib.SequenceMatcher(None,q,x,autojunk=False).ratio()); out.append(('near',p,NL[x]))
        else: out.append(('none',p,None))
    res[k]=out
json.dump(res,open('/tmp/p9/u54.json','w'),ensure_ascii=False)
import collections
print(collections.Counter(tuple(sorted(set(o[0] for o in out))) for out in res.values()))
