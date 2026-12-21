import pickle,sys,re,collections
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def st(l): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>|\u2060|⟨\w+⟩|⟦\w*⟧','',l)).strip()
for rite in ('1954','1909'):
    sh=load(rite)[2]
    bylat=collections.defaultdict(lambda:collections.defaultdict(list)); byen=collections.defaultdict(lambda:collections.defaultdict(list))
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        L=st('\n'.join(la)); E=st('\n'.join(en))
        if len(L)<25: continue
        bylat[L][E].append(k); byen[E][L].append(k)
    a=[(L,d) for L,d in bylat.items() if len(d)>1 and not all('English in prep' in e for e in d)]
    b=[(E,d) for E,d in byen.items() if len(d)>1 and 'English in prep' not in E]
    print(rite,'same Latin diff English:',len(a),'same English diff Latin:',len(b))
    pickle.dump((a,b),open('dup_%s.pkl'%rite,'wb'))
