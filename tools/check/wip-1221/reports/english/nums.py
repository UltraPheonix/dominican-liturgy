import pickle,sys,re,collections
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def strip(l):
    l=re.sub(r'^⟦\w*⟧','',l); l=re.sub(r'<[^>]+>|\u2060|⟨\w+⟩','',l); return l.strip()
res=collections.defaultdict(list)
for rite in ('1954','1909'):
    sh=load(rite)[2]
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        if len(la)!=len(en): continue
        for i,(a,b) in enumerate(zip(la,en)):
            if 'English in prep' in b: continue
            if re.match(r'^(⟦\w*⟧)?<n>',a) and not re.match(r'^(⟦\w*⟧)?<n>\d+:',a): 
                pass
            sa=re.sub(r'^\d+:\d+[a-z]?\s*','',strip(a)); sb=re.sub(r'^\d+:\d+[a-z]?\s*','',strip(b))
            na=sorted(re.findall(r'\d+',sa)); nb=sorted(re.findall(r'\d+',sb))
            if na!=nb:
                res[rite].append((k,i,na,nb,sa[:90],sb[:90],len(v['at']),v['at'][0][:2]))
for rite in res:
    print(rite,len(res[rite]))
    for x in res[rite]: print(x)
