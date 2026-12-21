import pickle,sys,re,collections,json
sys.path.insert(0,'/tmp/qc/out/english')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def sig(l):
    f=re.match(r'^⟦(\w*)⟧',l); fl=f.group(1) if f else ''
    b=re.sub(r'^⟦\w*⟧','',l)
    b=b.lstrip('\u2060')
    if not b.strip(): k='B'
    elif re.match(r'^<n>\d+:\d+',b): k='V'+re.match(r'^<n>(\d+:\d+[a-z]?)',b).group(1)
    elif b.startswith('<h>'): k='H'
    elif re.match(r'^<n>[^<]*</n>$',b.strip()): k='N'
    elif b.startswith('<n>'): k='n'
    elif re.match(r'^<r>(Ant\.|Aña\.)</r>',b): k='A'
    elif re.match(r'^<r>(Psalmus|Psalm|Canticum|Canticle)\b',b): k='P'
    elif re.match(r'^<r>[℣℟]',b): k=b[3]
    elif b.startswith('<r>'): k='r'
    elif b.startswith('<c>'): k='c'
    else: k='T'
    return k,fl
out={}
for rite in ('1954','1909'):
    base,common,sh=load(rite)
    L=[]
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        if len(la)!=len(en): L.append((k,'rawlen',len(la),len(en))); continue
        for i,(a,b) in enumerate(zip(la,en)):
            sa,fa=sig(a); sb,fb=sig(b)
            if fa!=fb: L.append((k,'flag',i,fa,fb))
            if sa!=sb:
                # tolerate
                L.append((k,'kind',i,sa,sb))
    out[rite]=L
    c=collections.Counter((x[1],) for x in L)
    print(rite,c)
pickle.dump(out,open('c2.pkl','wb'))
