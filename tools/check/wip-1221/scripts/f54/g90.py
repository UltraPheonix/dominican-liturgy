import json,re,difflib,sys
exec(open('/tmp/m25/dif.py').read().split('D=json')[0])
D=json.load(open('/tmp/m25/days.json')); M=json.load(open('/tmp/m25/m1890.json'))
n=0
for k in sorted(D):
    W=[w for p in D[k]['paras'] for w in re.findall(r'[^\W\d_]+',p)]; t=(M.get(k) or {}).get('text') or ''
    if not t: print('no1890',k); continue
    O=re.findall(r'[^\W\d_]+',t); bo=[Q.bare(x) for x in O]; bw=[Q.bare(x) for x in W]; S_=set(bw)
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,bw,bo,autojunk=False).get_opcodes():
        m=[o for o in bo[j1:j2] if o not in S_ and len(o)>3 and not difflib.get_close_matches(o,S_,1,.8)]
        if len(m)>=8: n+=1; print(k,' '.join(W[max(0,i1-2):i1]),'[',' '.join(W[i1:i2])[:40],']',' '.join(O[j1:j2])[:140])
print(n)
