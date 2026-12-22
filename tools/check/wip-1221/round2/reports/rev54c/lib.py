import json,os,re,glob
M='/tmp/wt-push2/data/office'; DS=['/tmp/qc/out/r54/D2p2b/data/office','/tmp/qc/out/r54/D2p2c/data/office']
C=json.load(open(M+'/common.json'))
PS={}
def path(d):
    f='/%s/%s.json'%(d[:4],d[5:])
    for D in DS:
        if os.path.exists(D+f): return D+f
    return M+f
def day(d): return json.load(open(path(d)))
def psal(ref):
    m=re.match(r'§(\d+|[^.]+)\.(.+)$',ref)
    if not m: return ref
    k=m.group(1)
    if k not in PS: PS[k]=json.load(open(M+'/psalter/%s.json'%k)) if os.path.exists(M+'/psalter/%s.json'%k) else {}
    v=PS[k]; ref=ref[1:]
    return v.get(ref) or "!!"+ref
def T(D,i): 
    t=D['b'].get(i,C.get(i))
    return t if t is not None else '!!'+str(i)
def rows(D,h,col=0):
    for r in D['h'].get(h,[]):
        yield T(D,r[col]) if len(r)>col and isinstance(r[col],str) else '!!NO'
