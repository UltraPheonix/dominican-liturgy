import json,glob,re,collections,sys
os_root='/tmp/wt-qc/'
def pages_of(k):
    ps=set()
    for m in re.finditer(r'pdf (\d+)(?:-(\d+))?',k or ''):
        a=int(m.group(1)); b=int(m.group(2) or a)
        ps.update(range(a,b+1))
    return ps
def clean(l):
    l=re.sub(r'^(⟦[^⟧]*⟧)+','',l)
    return l
L={}  # line -> dict
psl={}  # psalm refs
nb=0
for f in sorted(glob.glob(os_root+'data/office/20*/*.json')):
    d=json.load(open(f)); 
    if d.get('src')!='b24a': continue
    date=f[-15:-5].replace('/','-') if False else re.search(r'(\d{4})/(\d\d-\d\d)',f).group(0).replace('/','-')
    for hr,rows in d['h'].items():
        for r in rows:
            i=r[0]; t=d['b'].get(i)
            if t is None: continue
            k=d['k'].get(i,'')
            ps=pages_of(k)
            for ln in t.split('\n'):
                ln=clean(ln.strip())
                if not ln or ln.startswith('<h>') or ln.startswith('<n>'): continue
                if ln.startswith('§'):
                    e=psl.setdefault(ln,{'first':(date,hr,i),'places':0}); e['places']+=1; continue
                for seg in re.split(r'<br>',ln):
                    seg=re.sub(r'<r>.*?</r>','',seg).strip()
                    seg=re.sub(r'<[^>]+>','',seg).strip()
                    if not seg: continue
                    e=L.get(seg)
                    if e is None:
                        e=L[seg]={'first':[date,hr,i],'places':0,'pages':set(),'ids':set(),'k':k[:300]}
                    e['places']+=1; e['pages']|=ps; e['ids'].add(i)
out=[]
for s,e in L.items():
    out.append({'line':s,'first':e['first'],'places':e['places'],'pages':sorted(e['pages']),'ids':sorted(e['ids']),'k':e['k']})
json.dump(out,open('/tmp/qc/out/lat54/w/lines.json','w'),ensure_ascii=False)
json.dump([{'ref':k,**v} for k,v in psl.items()],open('/tmp/qc/out/lat54/w/psl.json','w'),ensure_ascii=False)
print(len(out),len(psl),sum(x['places'] for x in out))
