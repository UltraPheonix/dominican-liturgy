import json,re,sys,unicodedata,difflib,collections
sys.path.insert(0,'/tmp/w09'); sys.path.insert(0,'/tmp/p9'); import rd
from cmp import n
F=json.load(open('gaps/fill_use.json')); E=json.load(open('gaps/fill_eye.json'))
U={k:v for k,v in F.items() if v.get('checked')!='image' and k not in E}
TOK=re.compile(r"\S+")
def pages(v):
    m=re.findall(r'\d+',str(v.get('pdf','')))
    return list(range(int(m[0])-1,int(m[-1])+2)) if m else []
def core(w): return re.sub(r'^[^\w]+|[^\w]+$','',w)
strip=lambda w:''.join(ch for ch in unicodedata.normalize('NFD',w.lower()) if not unicodedata.combining(ch))
items=[];multi=[];stat={}
for k,v in sorted(U.items()):
    vol=v.get('vol'); P=pages(v)
    if not vol or not P: stat[k]='no page'; continue
    txt=re.sub(r'(\w)-\s+(\w)',r'\1\2',' '.join(re.sub(r'\s+',' ',b['text']) for p in P for b in rd.page(vol,p)))
    S=TOK.findall(txt); SN=[n(x) for x in S]; nd=0; nf=0
    for li,l in enumerate(v['la'].split('\n')):
        if re.match(r'^(?:⟦\w*⟧)?<r>(?:Sec|Léctio|Homil|Lectio|Sermo|\()',l): continue
        l=re.sub(r'<[^>]+>|⟦\w*⟧','',l); W=TOK.findall(l); WN=[n(w) for w in W]
        if sum(1 for x in WN if x)<3: continue
        sm=difflib.SequenceMatcher(None,WN,SN,autojunk=False); M=[m for m in sm.get_matching_blocks() if m.size>=3]
        if not M: nf+=1; continue
        # densest cluster: start from longest block
        big=max(M,key=lambda m:m.size); off=big.b-big.a
        j0=max(0,off-5); j1=min(len(S),off+len(W)+5); seg=S[j0:j1]
        sm=difflib.SequenceMatcher(None,WN,[n(x) for x in seg],autojunk=False)
        for op,i1,i2,k1,k2 in sm.get_opcodes():
            if op=='equal':
                for q in range(i2-i1):
                    a=core(W[i1+q]); b=core(seg[k1+q])
                    if a and b and a!=b:
                        if a.isupper() and len(a)>1 or b.isupper() and len(b)>1:
                            if a.lower()!=b.lower() and strip(a)==strip(b): pass
                            else: continue
                        items.append([k,li,i1+q,vol,P,a,b,core(W[i1+q-1]) if i1+q else '']); nd+=1
            else:
                if i1==0 and op=='insert' or i2==len(W) and op=='insert' and k1>=len(seg)-5: continue
                if not any(WN[i1:i2]) and not any(n(x) for x in seg[k1:k2]): continue
                multi.append([k,li,i1,' '.join(W[i1:i2]),' '.join(seg[k1:k2])]); nd+=1
    stat[k]=(nd,nf)
json.dump(items,open('uf_items.json','w'),ensure_ascii=False); json.dump(multi,open('uf_multi.json','w'),ensure_ascii=False); json.dump(stat,open('uf_stat.json','w'),ensure_ascii=False)
c=collections.Counter()
for it in items: a,b=it[5],it[6]; c['case' if a.lower()==b.lower() else 'accent' if strip(a)==strip(b) else 'letters']+=1
print(len(items),c,len(multi),sum(1 for s in stat.values() if s==(0,0)),sum(1 for s in stat.values() if isinstance(s,tuple) and s[1]))
for m in multi[:30]: print(m[0][:24],m[1],'|',m[3][:60],'|',m[4][:60])
