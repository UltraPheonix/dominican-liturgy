import json,re,sys,collections
sys.path.insert(0,'/tmp/qc/fl'); from g50 import J
def pagemap():
    M={}
    for v in (1,2):
        N={}
        for p in range(1,422):
            for x in sorted(J(v,p),key=lambda x:x['box'][1])[:5]:
                m=re.fullmatch(r'\W*(\d{1,3})(\*?)\W*',x['text'].strip())
                if m: N[p]=(int(m[1]),m[2]); break
        # keep a number only where a neighbour agrees; fill between
        ok={p:n for p,n in N.items() if any(N.get(p+d)==(n[0]+d,n[1]) for d in (-1,1))}
        for p in range(1,422):
            if p in ok: M.setdefault(ok[p],(v,p)); continue
            for d in (1,-1,2,-2,3,-3):
                if p+d in ok: M.setdefault((ok[p+d][0]-d,ok[p+d][1]),(v,p)); break
    return M
if __name__=='__main__':
    M=pagemap(); n=[k[0] for k in M if not k[1]]; s=[k[0] for k in M if k[1]]
    print(len(n),max(n),[i for i in range(1,max(n)) if i not in n][:40]); print(len(s),max(s),[i for i in range(1,max(s)) if i not in s])
    import os
    W='/tmp/wt-push2/'; O=json.load(open('/tmp/qc/fl/open_left.json')); g=[k for k in O if k.startswith('gabc/')]; rest=[]; P={}
    for k in g:
        h=open(W+k,encoding='utf-8').read().split('%%')[0]; m=re.search(r'Graduale O\.P\.[^;]*?1950, pp?\. ?(\d+)(\*?)',h)
        if m: P[k]=(int(m[1]),m[2])
        else: rest.append((k,O[k],re.sub(r'\s+',' ',h)[-140:]))
    print(len(P),sum(O[k] for k in P),sum(1 for v in P.values() if v in M)); print(len(rest),sum(r[1] for r in rest)); [print(r) for r in rest]
    json.dump({k:list(v) for k,v in P.items()},open('/tmp/qc/fl/g50_pages.json','w'))
