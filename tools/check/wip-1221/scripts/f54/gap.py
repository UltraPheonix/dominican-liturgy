import sys,json,re,difflib,collections
src=open('/tmp/m25/dif.py').read().split('# whole-year')[0]; exec(src)
M=json.load(open('/tmp/m25/m1890.json')); 
A=collections.Counter(Q.bare(w) for t in T.values() for w in t)
def words(x): return re.findall(r'[^\W\d_]+',x if isinstance(x,str) else ' '.join(x) if isinstance(x,list) else json.dumps(x,ensure_ascii=False))
for k in M:
    A.update(Q.bare(w) for w in words(M[k]))
unk=[];gap=[]
for k,e in D.items():
    W=[w for p in e['paras'] for w in re.findall(r"[^\W\d_]+",p)]; O=T.get(k) or []
    bw=[Q.bare(w) for w in W]; bo=[Q.bare(w) for w in O]
    for i,w in enumerate(W):
        if A[bw[i]]==0: unk.append((k,' '.join(W[max(0,i-2):i+3]),w))
    sm=difflib.SequenceMatcher(None,bw,bo,autojunk=False); S_=set(bw)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op in('insert','replace') and j2-j1>=3:
            m=[o for o in O[j1:j2] if Q.bare(o) not in S_]
            if len(m)>=2: gap.append((k,' '.join(W[max(0,i1-3):i1]),'['+' '.join(W[i1:i2])[:80]+']',' '.join(O[j1:j2])[:160],len(m)))
json.dump([unk,gap],open('/tmp/m25/gap.json','w'),ensure_ascii=False); print(len(unk),len(gap))
