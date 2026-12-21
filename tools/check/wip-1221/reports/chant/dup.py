import sys,json,re,collections,os
sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/wt-qc/tools/chant')
import match_offices as m
M=json.load(open('/tmp/wt-qc/data/chant/office.json'))
used={v[0].split('~')[0].split('!')[0] for v in M.values()}
G=collections.defaultdict(list)
for f in os.listdir('/tmp/wt-qc/data/chant/op'):
    i=f[:-5]; g=open('/tmp/wt-qc/data/chant/op/'+f,encoding='utf-8').read()
    L=m.SPELL(m.Y(m.lyrics(g,True)))
    if len(L)<12: continue
    notes=re.sub(r'\s+','',''.join(re.findall(r'\(([^)]*)\)',g.split('%%')[-1])))
    G[L].append((i,notes,i in used))
n=0;out=[]
for L,v in G.items():
    if len({x[1] for x in v})>1:
        n+=1; out.append((L[:40],[(a,u) for a,b,u in v]))
print(n); 
both=[o for o in out if sum(1 for a,u in o[1] if u)>1]
print('groups with >1 used',len(both)); print(both[:15])
json.dump(out,open('dup.json','w'),ensure_ascii=False)
