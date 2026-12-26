import json
L=lambda p:json.JSONDecoder().raw_decode((lambda s:s[s.index('{'):])(open(p,encoding='utf-8').read()))[0]
A=L('/tmp/qc/hw/ht_b.js')['1939'];B=L('/tmp/wt-push2/data/holyweek_text.js')['1939']
def w(a,b,d):
    if len(a)!=len(b): print(d,'LEN',len(a),len(b))
    for x,y in zip(a,b):
        if x.get('blocks'): w(x['blocks'],y['blocks'],d)
        elif x!=y: print(d,y['t'],{k:(x.get(k),y.get(k)) for k in set(x)|set(y) if x.get(k)!=y.get(k)},y.get('la','')[:90])
for d in A:
    for s,t in zip(A[d],B[d]): w(s['blocks'],t['blocks'],d)
