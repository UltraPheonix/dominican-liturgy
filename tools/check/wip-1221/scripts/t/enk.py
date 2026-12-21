import json,glob,collections,re,sys
A,B=sys.argv[1],sys.argv[2]; skip=set(open('/tmp/qc/t/enk_seen.txt').read().split('\n')) if len(sys.argv)>3 else set()
def com(b):
    try: C=json.load(open(b+'/common.json')); return C.get('b',C)
    except Exception: return {}
CA,CB=com(A),com(B); G=collections.defaultdict(list)
for f in sorted(glob.glob(B+'/20*/*.json')):
    g=f.replace(B,A); O=json.load(open(g)); N=json.load(open(f))
    o=lambda i:O['b'].get(i) or CA.get(i,''); n=lambda i:N['b'].get(i) or CB.get(i,'')
    for h in N['h']:
        for r,q in zip(O['h'][h],N['h'][h]):
            if len(r)>1 and len(q)>1 and o(r[1])!=n(q[1]):
                L=n(q[0]).split('\n')
                for i,(x,y) in enumerate(zip(o(r[1]).split('\n'),n(q[1]).split('\n'))):
                    if x!=y: G[(L[i] if i<len(L) else '',x,y)].append(f[-15:-5]+' '+h[:4])
S=lambda t: re.sub(r'<[^>]+>|⟦.*?⟧','',t)
seen=[]
for (l,x,y),v in sorted(G.items(),key=lambda z:-len(z[1])):
    if re.search(r'(?i)through the same',x): continue
    k=S(y)[:80]; seen.append(k)
    if k in skip: continue
    print(len(v),v[0],'|',S(l)[:120],'|+',S(y)[:230])
open('/tmp/qc/t/enk_seen.txt','a').write('\n'.join(seen)+'\n')
