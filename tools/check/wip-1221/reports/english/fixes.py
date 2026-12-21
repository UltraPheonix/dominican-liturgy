import pickle,sys,re,json,collections
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
cases=json.load(open('cases.json'))
def st(l): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>|\u2060|⟨\w+⟩|^⟦\w*⟧','',l)).strip()
# index: normalized latin line -> {english: [(rite,date,hour,row,line)]}
IDX=collections.defaultdict(lambda:collections.defaultdict(list))
for rite in ('1954','1909'):
    sh=load(rite)[2]
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        if len(la)!=len(en): continue
        for i,(a,b) in enumerate(zip(la,en)):
            sa=st(a)
            if len(sa)<12 or 'English in prep' in b: continue
            IDX[sa][st(b)].append((rite,k,i))
def norm(s): return re.sub(r'[^a-z ]','',s.lower().replace('æ','ae').replace('œ','oe').replace('é','e'))
fx=[]
for c in cases:
    if c['tag'] not in('EN-ANT-WRONG','EN-VERSE-WRONG','EN-TRUNC'): continue
    rite=c['rite']; pat=c['latin_pattern']
    # exact latin lines matching
    lat_lines=[s for s in IDX if re.search(pat,s)]
    for s in lat_lines:
        engs=IDX[s]
        # which english is used in this rite's future places
        for e,pl in engs.items():
            rp=[p for p in pl if p[0]==rite]
            if not rp: continue
            places=sorted({(a[0],a[1],a[2],p[2]) for p in rp for a in P[p[0]][p[1]]['at'] if a[0]>='2026-12-21'})
            if not places: continue
            others={}
            for e2,pl2 in engs.items():
                if e2!=e: others[e2]=sorted({(p2[0],a[0],a[1]) for p2 in pl2 for a in P[p2[0]][p2[1]]['at']})[:3]
            fx.append({'tag':c['tag'],'rite':rite,'la':s,'en_now':e,'other_english_on_file_for_this_exact_Latin':others,'places':places})
json.dump(fx,open('fx_raw.json','w'),ensure_ascii=False,indent=1)
print(len(fx))
for f in fx: print(f['tag'],f['rite'],f['la'][:60],'|',f['en_now'][:50],'|',len(f['places']),'| others:',[(k[:40],v[0]) for k,v in f['other_english_on_file_for_this_exact_Latin'].items()][:2])
