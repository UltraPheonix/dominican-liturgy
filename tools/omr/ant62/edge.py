"""edge.py: line ends where the custos and the next line's first note disagree, looked at again in the picture.
A note next to the clef, or a custos cut by the paper's edge, is accepted only when the two then agree."""
import json,sys,numpy as np
st=lambda r,q:q-(r['clef'][1]-1)*2+(0 if r['clef'][0]=='c' else 4)
def strip(r,C={},end=False):
    at=r.get('end',r['at']) if end else r['at']; f='/tmp/r3/strips/t%d_%04d.npz'%tuple(at[:2])
    if f not in C:
        if len(C)>40: C.clear()
        z=np.load(f); C[f]={k:z[k] for k in z.files}
    z=C[f]; return z['k%d'%at[2]],z['m'][at[2]]
def dark(a,x0,x1,y0,y1):
    b=a[max(0,int(y0)):int(y1),max(0,int(x0)):int(x1)]; return float((b>110).mean()) if b.size else 0
def solid(a,r,xa,xb):
    """full square heads at row r between xa and xb"""
    y=62-6*r; out=[]; x=xa
    while x<xb-5:
        if dark(a,x,x+8,y-4,y+4)>.88:
            e=x+8
            while e<a.shape[1] and dark(a,e,e+1,y-3,y+3)>.8: e+=1
            s=x
            while s>0 and dark(a,s-1,s,y-3,y+3)>.8: s-=1
            # not part of a taller mass (clef): above and below must be open
            if e-s<=17 and dark(a,s+1,e-1,y-11,y-8)<.5 and dark(a,s+1,e-1,y+8,y+11)<.5: out.append((s,e))
            x=e+3
        else: x+=1
    return out
def rim(a):
    W=a.shape[1]; o=[]
    for q in range(-3,10):
        y=62-6*q
        if y<5 or y>75: continue
        for w in (3,5):
            if dark(a,W-w,W,y-3,y+3)>.8 and dark(a,W-w,W,y-10,y-7)<.6 and dark(a,W-w,W,y+7,y+10)<.6: o.append(q); break
    return o
def mend(p,r):
    """-> what was mended, or None; p and r are changed"""
    if not r['H'] or not p['clef'] or not r['clef']: return None
    C0=r.get('clef0') or r['clef']; R0=dict(r,clef=C0) ; P=dict(p,clef=p.get('clef0') or p['clef'])
    ap,(px,ps)=strip(p,end=True); ar,(rx,rs)=strip(r); W=ap.shape[1]; f=r['H'][0]; fs=(f['x']-rx)/rs
    hit=lambda H,x0,s,a,b:any((h['x']-x0)/s<b+2 and (h['x1']-x0)/s>a-2 for h in H)
    cs=max(0,(r['clef'][2]-rx)/rs)+6
    firsts=[(f['r'],None)]+[(q,S[0]) for q in range(-3,10) for S in [solid(ar,q,cs,fs-3)] if S]
    E=rim(ap); ends=[]
    if p['custos']: ends.append((int(p['custos'][0]),None,0))
    for q in E: ends.append((q,None,1))
    for q,S,c in ends:
        for w,F in firsts:
            if st(P,q)==st(R0,w):
                out=[]
                if F: r['H'].insert(0,{'x':rx+F[0]*rs,'x1':rx+F[1]*rs,'r':w,'k':'s','e':.4,'mend':1}); out.append('first')
                if c:
                    old=p['custos']; p['custos']=[q,0]; out.append('rim')
                    if old is not None:
                        for s,e in solid(ap,int(old[0]),W-48,W-3):
                            if e<W-5 and not hit(p['H'],px,ps,s,e): p['H'].append({'x':px+s*ps,'x1':px+e*ps,'r':int(old[0]),'k':'s','e':.4,'mend':1}); p['H'].sort(key=lambda h:h['x']); out.append('last')
                return '+'.join(out) or 'same'
    return None
