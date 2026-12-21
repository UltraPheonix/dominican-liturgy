import json,re,al,sys
L=json.load(open('lines.json'))
# normalized joined text per line
NL=[(' '.join(al.pl(w) for w in al.WORD.findall(x['line']))) for x in L]
def find(ctxwords,tidx):
    """ctxwords list of words with target at tidx; find lines containing normalised neighbours"""
    nw=[al.pl(w) for w in ctxwords]
    # use window of up to 2 before and 2 after target
    a=max(0,tidx-2); b=min(len(nw),tidx+3)
    pat=' '.join(nw[a:b])
    res=[]
    for n,t in enumerate(NL):
        j=t.find(pat)
        if j>=0:
            words=al.WORD.findall(L[n]['line'])
            k=len(t[:j].split()) if j>0 else 0
            res.append((n,words[k+(tidx-a)] if k+(tidx-a)<len(words) else None))
    return res
if __name__=='__main__':
    rows=json.load(open('rows2_ord.json')); ctx=json.load(open('ctx2.json'))
    for k,r in enumerate(rows):
        c=ctx[k]; cw=al.WORD.findall(c)
        # locate dots word in ctx
        d=al.lo(r['dots'])
        idxs=[i for i,w in enumerate(cw) if al.lo(w)==d]
        if not idxs: print(k,'noidx',r['dots']); continue
        got=[]
        for ti in idxs[:1]:
            for n,w in find(cw,ti): got.append((L[n]['first'][0],L[n]['places'],w))
        print(k,r['page'],r['dots'],'/',r['vision'],'| site:',sorted(set((g[2]) for g in got)),len(got),got[:2])
