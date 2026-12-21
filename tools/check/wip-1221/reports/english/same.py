import pickle,sys,re,collections
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def strip(l):
    l=re.sub(r'^⟦\w*⟧','',l); l=re.sub(r'<[^>]+>|\u2060|⟨\w+⟩','',l); return l.strip()
def bare(l): return re.sub(r'^\s*(\d+:\d+[a-z]?|Ant\.|Aña\.|℣\.|℟\.)\s*','',strip(l)).strip()
out={}
for rite in ('1954','1909'):
    sh=load(rite)[2]
    lines=collections.defaultdict(lambda:[set(),set(),None])
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        for i in range(min(len(la),len(en))):
            if bare(la[i])==bare(en[i]) and len(bare(la[i]))>3 and 'English in prep' not in en[i]:
                raw=la[i]
                isn=bool(re.match(r'^(⟦\w*⟧)?<n>',raw))
                d=lines[(strip(la[i]),isn)]
                for a in v['at']:
                    if a[0]>='2026-12-21': d[0].add(a[0]); d[1].add(a[1])
    out[rite]={k:(len(v[0]),min(v[0]),sorted(v[1])) for k,v in lines.items() if v[0]}
    print(rite,len(out[rite]))
pickle.dump(out,open('same.pkl','wb'))
