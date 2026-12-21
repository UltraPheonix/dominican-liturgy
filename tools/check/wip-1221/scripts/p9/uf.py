"""uf.py: Duet's unchecked fills against the reader's text of their page: every word whose letters or accents differ -> items to read on the image"""
import json,re,sys,unicodedata,difflib
sys.path.insert(0,'/tmp/w09'); sys.path.insert(0,'/tmp/p9'); import rd
from cmp import n
F=json.load(open('gaps/fill_use.json')); E=json.load(open('gaps/fill_eye.json'))
U={k:v for k,v in F.items() if v.get('checked')!='image' and k not in E}
TOK=re.compile(r"\S+")
def pages(v):
    p=str(v.get('pdf','')); m=re.findall(r'\d+',p)
    if not m: return []
    a=int(m[0]); b=int(m[-1]); return list(range(a-1,b+2))
def core(w): return re.sub(r'^[^\w]+|[^\w]+$','',w)
items=[];stat={}
for k,v in sorted(U.items()):
    vol=v.get('vol'); P=pages(v)
    if not vol or not P: stat[k]='no page'; continue
    txt=' '.join(re.sub(r'\s+',' ',b['text']) for p in P for b in (rd.page(vol,p) if True else []))
    txt=re.sub(r'(\w)- (\w)',r'\1\2',txt)
    S=TOK.findall(txt); SN=[n(x) for x in S]
    lines=[re.sub(r'<[^>]+>|⟦\w*⟧','',l) for l in v['la'].split('\n')]
    W=[w for l in lines for w in TOK.findall(l)]; WN=[n(w) for w in W]
    sm=difflib.SequenceMatcher(None,WN,SN,autojunk=False); M=[m for m in sm.get_matching_blocks() if m.size>=3]
    if not M: stat[k]='not found on page'; continue
    j0=max(0,M[0].b-M[0].a); j1=min(len(S),M[-1].b+M[-1].size+(len(W)-M[-1].a-M[-1].size))
    seg=S[j0:j1]; sm=difflib.SequenceMatcher(None,WN,[n(x) for x in seg],autojunk=False); nd=0
    for op,i1,i2,k1,k2 in sm.get_opcodes():
        if op=='equal':
            for q in range(i2-i1):
                a=core(W[i1+q]); b=core(seg[k1+q])
                if a and b and a!=b and not (a.isupper() or b.isupper() and len(b)>2):
                    items.append([k,vol,P,i1+q,a,b,W[i1+q-1] if i1+q else '']); nd+=1
        else:
            if WN[i1:i2] and all(not x for x in WN[i1:i2]): continue
            items.append([k,vol,P,i1,' '.join(W[i1:i2]),' '.join(seg[k1:k2]),W[i1-1] if i1 else '']); nd+=1
    stat[k]=nd
json.dump(items,open('uf_items.json','w'),ensure_ascii=False); json.dump(stat,open('uf_stat.json','w'),ensure_ascii=False)
import collections
print(len(items), collections.Counter(type(x).__name__ if not isinstance(x,str) else x for x in stat.values()), sum(1 for x in stat.values() if x==0))
