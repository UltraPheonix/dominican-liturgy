"""lap.py: the laptop's reading (Apple Vision) of the Breviary of 1962 as running text, column by column. text(vol, n) -> [(page 'n_side_col', line)]"""
import json,os,re,functools,statistics as st
D='/tmp/w62/lap/vision_brev62/'
def half(v,n,s):
    f='%s%s_%03d_%d.json'%(D,v,n,s)
    if not os.path.exists(f): return None
    J=[x for x in json.load(open(f)) if x['box'][3]<150 and x['text'].strip()]
    body=[x for x in J if 250<x['box'][2]<520 and x['box'][1]>170]
    if len(body)<8: return J,None
    xs=sorted(x['box'][0]+x['box'][2]/2 for x in body); 
    # the gap between the two bunches of centres
    g=max(((b-a),(a+b)/2) for a,b in zip(xs,xs[1:]))
    L=[x for x in body if x['box'][0]+x['box'][2]/2<g[1]]; R=[x for x in body if x['box'][0]+x['box'][2]/2>=g[1]]
    if g[0]<150 or len(L)<4 or len(R)<4: return J,None
    m=(st.quantiles([x['box'][0]+x['box'][2] for x in L],n=10)[8]+st.quantiles([x['box'][0] for x in R],n=10)[0])/2
    return J,m
@functools.lru_cache(None)
def cols(v,n):
    out=[]
    for s in (0,1):
        h=half(v,n,s)
        if not h: continue
        J,m=h; J=sorted(J,key=lambda x:x['box'][1]+x['box'][3]/2)
        head=[x for x in J if x['box'][1]+x['box'][3]/2<168]; J=[x for x in J if x not in head]
        if m is None: out.append(('%d_%d_w'%(n,s),[x['text'] for x in J])); continue
        A=[],[]; 
        for x in J:
            a,b=x['box'][0],x['box'][0]+x['box'][2]
            if a<m-70 and b>m+70:
                w=x['text']; q=(m-a)/(b-a)*len(w); sp=[i for i,ch in enumerate(w) if ch==' ']; mid=abs((a+b)/2-m)<40 and b-a<560
                if mid or not sp or b-a<430: x['span']=1; A[0].append(x)          # (a heading over both columns)
                else:
                    k=min(sp,key=lambda i:abs(i-q)-(3 if w[i-1] in '-|' else 0)); A[0].append(dict(x,text=w[:k].rstrip(' |'),sp=1)); A[1].append(dict(x,text=w[k:].lstrip(' |'),sp=1))
            else: A[0 if (a+b)/2<m else 1].append(x)
        for c in (0,1): out.append(('%d_%d_%d'%(n,s,c),[('\u2194' if x.get('span') else '')+x['text'] for x in A[c]]))
    return out
def text(v,a,b):
    T=[]
    for n in range(a,b+1):
        for p,L in cols(v,n):
            for l in L: T.append((p,l))
    return T
if __name__=='__main__':
    import collections
    c=collections.Counter(); ex=[]
    for v,N in (('prior',751),('altera',679)):
        for n in range(8,N):
            for p,L in cols(v,n):
                c[v,'cols']+=1; c[v,'whole' if p.endswith('w') else 'ok']+=1; c[v,'lines']+=len(L); k=sum(l[0]=='\u2194' for l in L); c[v,'span']+=k
                if k and len(ex)<2000: ex.append((v,p,[l for l in L if l[0]=='\u2194'][:2]))
    print(c); 
    for e in ex[5:400:40]: print(e)
