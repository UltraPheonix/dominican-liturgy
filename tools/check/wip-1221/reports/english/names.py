import pickle,sys,re,collections,unicodedata
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def strip(l):
    l=re.sub(r'^⟦\w*⟧','',l); l=re.sub(r'<[^>]+>|\u2060|⟨\w+⟩','',l); return l.strip()
def nm(w): return ''.join(c for c in unicodedata.normalize('NFD',w) if unicodedata.category(c)!='Mn').replace('æ','ae').replace('œ','oe').lower()
for rite in ('1954','1909'):
    sh=load(rite)[2]
    latw=set(); enw=collections.defaultdict(lambda:[0,None,None])
    items=[]
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        for l in la: latw.update(nm(w) for w in re.findall(r"[^\W\d_]+",strip(l)))
        for i,l in enumerate(en):
            s=strip(l)
            if re.match(r'^(⟦\w*⟧)?<n>',l): continue
            for m in re.finditer(r"(?<![.!?:] )(?<!^)\b[A-ZÁÉÍÓÚÆ][^\W\d_]+",s):
                w=m.group(0)
                d=enw[w]; d[0]+=1
                if d[1] is None: d[1]=(k,v['at'][0][:2],s[:100])
    c=[]
    for w,(n,ex,_) in enw.items():
        if re.search(r'(um|us|ii|ae|em|am|o|is|i|æ|ís|ónis|ónem)$',nm(w)) and nm(w) in latw and len(w)>4:
            c.append((n,w,ex))
    c.sort(reverse=True)
    print(rite,len(c))
    for x in c[:150]: print(x[0],x[1],'|',x[2][1],x[2][2][:80] if x[2] else '')
