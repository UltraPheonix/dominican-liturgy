"""chk62.py: a second look, by geometry alone: at the place of every note of a delivered piece, which height on the staff is black on the page?
The lines of the staff are found again beside each note. Prints the notes where another height is blacker, or none is."""
import sys,json,os,pickle; ARG=sys.argv[1:]; sys.argv=['x']
from deliver import *
from sheets import items
from lib62 import page,getS
import numpy as np
def look(B,S,h,r):
    sp=S['sp']; xc=(h['x']+h['x1'])/2; y0=np.interp(xc,S['xs'],S['ys'])
    a=B[:, max(0,int(h['x']-4*sp)):max(1,int(h['x']-.3*sp))]; b=B[:, int(h['x1']+.3*sp):int(h['x1']+4*sp)]
    w=np.concatenate([a,b],1)
    if w.shape[1]<20: return None
    pr=w.mean(1); best=(-1,0,sp)
    for q in np.linspace(.94,1.06,7)*sp:
        for d in np.arange(-1.3*sp,1.3*sp,1.0):
            ys=[int(round(y0+d+i*q)) for i in range(4)]
            if ys[0]<2 or ys[3]>=B.shape[0]-2: continue
            s=sum(pr[y-1:y+2].max() for y in ys)-.25*sum(pr[int(y0+d+(i+.5)*q)] for i in range(3))
            if s>best[0]: best=(s,d,q)
    s,d,q=best; bot=y0+d+3*q; X0=int(h['x']+.2*(h['x1']-h['x'])); X1=max(X0+2,int(h['x1']-.2*(h['x1']-h['x'])))
    sc=[]
    for k in range(-3,4):
        y=bot-(r+k)*q/2; box=B[max(0,int(y-.36*q)):int(y+.36*q)+1,X0:X1]; sc.append(box.mean() if box.size else 0)
    return s,sc
def rest(B,S,dd,c):
    """black places of the size of a note, between the first and the last note of the staff, where no note was read"""
    H=dd['H'][:c]
    if len(H)<2: return []
    sp=S['sp']; hw=float(np.median([h['x1']-h['x'] for h in H])); out=[]; w=max(3,int(hw*.62)); X=[(h['x']-.35*hw,h['x1']+.35*hw) for h in H]
    x0=int(H[0]['x']); x1=int(H[-1]['x1']); I=np.cumsum(np.cumsum(np.pad(B.astype(float),((1,0),(1,0))),0),1); hh=max(3,int(.62*sp))
    for x in range(x0,x1,3):
        xc=x+w/2
        if any(a<=xc<=b for a,b in X): continue
        y=np.interp(xc,S['xs'],S['ys'])
        for k in range(-3,9):
            yc=y+3*sp-k*sp/2; a=int(yc-hh/2); b=a+hh
            if a<1 or b>=B.shape[0]: continue
            m=(I[b,x+w]-I[a,x+w]-I[b,x]+I[a,x])/(w*hh)
            if m>.9 and (not out or x-out[-1][0]>hw): out.append((x,k,round(float(m),2)))
    return out
if __name__=='__main__':
    P={}
    for g in ARG:
        J=json.load(open(W+'ties_ready_%s.json'%g)); done=set()
        for k,v in J.items():
            i=v[0].split('!')[0].split('~')[0]
            if i in done or not os.path.exists(W+'sheets/%s.png'%i): continue
            done.add(i)
            try: z=pick(k,R)[3]
            except Exception as e: P.setdefault(i,[]).append(('no z',str(e)[:40])); continue
            G=open(W+'gabc/%s.gabc'%i).read().strip(); 
            if '<sp>V/' in G and '*(' in G: G=re.sub(r' \*\(::\) [^*]*$','',G)
            N=[x for x in items(G) if x[0]=='n']; n=0; bad=[]
            for li,dd in enumerate(z['DR']):
                B,SG=page(*dd['at'][:2]); S=getS(SG,dd); c=dd['cut'][-1] if dd['cut'] else len(dd['H'])
                for q in rest(B,S,dd,c): bad.append(('BLACK',li)+q)
                for h in dd['H'][:c]:
                    if n>=len(N): bad.append(('more heads than notes',li)); break
                    r=N[n][1]; q=look(B,S,h,r); n+=1
                    if q is None: bad.append((li,n,r,'no staff')); continue
                    s,sc=q; m=int(np.argmax(sc))
                    if s<1.4 or sc[3]<.7 or sc[m]>sc[3]+.13: bad.append((li,n,r,'%+d'%(m-3),round(s,1),[round(float(x),2) for x in sc]))
            if n!=len(N): bad.append(('notes',len(N),'heads',n))
            P[i]=(len(N),bad)
    json.dump(P,open('/tmp/qc/r/m62/chk_%s.json'%'_'.join(ARG),'w'),default=str)
    print(len(P),'pieces',sum(p[0] for p in P.values() if isinstance(p,tuple)),'notes; flagged',sum(len(p[1]) for p in P.values() if isinstance(p,tuple)),'in',sum(bool(p[1]) for p in P.values() if isinstance(p,tuple)))
    for i,p in P.items():
        if isinstance(p,list): print(i,p)
        elif p[1]: print(i,p[0],p[1][:6])
