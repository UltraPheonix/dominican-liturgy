import sys,pickle; from pieces import *
A=[x for s in segs for x in s[2]]
def run(a,b,d,flt=None):
    s=text(d); miss=[];tot=0
    for n,t in A:
        if not a<=n<=b: continue
        k=kind(t)
        if not k and len(t)<200: k='?' if len(t)>45 and not re.search('pag\.|Lectio|Lectiones',t) else ''
        if not k or (k=='TXT' and len(t)<30): continue
        tot+=1
        if not has(probe(t),s): miss.append((n,k,t[:110]))
    print('##',a,b,d,day(d)['t'][0][:50],'pieces',tot,'missing',len(miss))
    for m in miss: print('     ',*m)
for r in sys.argv[1:]:
    a,b,d=r.split(','); run(int(a),int(b),d)
