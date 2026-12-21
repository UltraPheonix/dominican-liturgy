import sys,json,re,pickle,collections
sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/wt-qc/tools/chant')
import match_offices as m
P=pickle.load(open('P.pkl','rb')); M=json.load(open('/tmp/wt-qc/data/chant/office.json')); r=json.load(open('tie.json'))
mis={x['key'] for x in r['MISMATCH']}
def words(g):
    g=g.split('%%',1)[-1]; g=re.sub(r'%[^\n]*','',g); g=re.sub(r'<sp>(.*?)</sp>',lambda x:m.SP.get(x.group(1),''),g)
    g=re.sub(r'<i>([aeiouæœ]m?)</i>',r'\1',g); g=re.sub(r'<i>.*?</i>|<v>.*?</v>','',g); g=re.sub(r'\([^)]*\)','',g); g=re.sub(r'<[^>]*>|[{}\[\]]',' ',g)
    return g.split()
bad=[]
for k,v in M.items():
    kk=k.split('_')[0] if k[:2] in('re','rb') and '_' in k else k
    if kk not in P or k in mis: continue
    kind=P[kk][0]
    if kind not in('an','iv'): continue
    base,_,nm=v[0].partition('~'); fn='/tmp/wt-qc/data/chant/op/'+base.split('!')[0]+'.gabc'
    g=m.mended(base.split('!')[0],open(fn,encoding='utf-8').read())
    if nm: g=m.NAME.sub(nm,g)
    S=words(g); T=re.findall(r'\S+',P[kk][2])
    a=[m.Y(m.K(w)) for w in T if m.K(w)]; b=[m.Y(m.K(w)) for w in S if m.K(w)]
    n=min(len(a),len(b))
    if a[:n]!=b[:n] and ''.join(a)[:40]==''.join(b)[:40]:
        d=[(x,y) for x,y in zip(a,b) if x!=y][:2]
        bad.append((k[:40],v[0],d,P[kk][4]))
print(len(bad))
for b in bad[:40]: print(b)
json.dump(bad,open('spaces.json','w'),ensure_ascii=False)
