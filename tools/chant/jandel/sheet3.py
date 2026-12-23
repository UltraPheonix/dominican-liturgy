import sys,json; sys.path[:0]=['/tmp/qc/jd','/tmp/qc/r']
import cv2,numpy as np,tails as TT
R=json.load(open('/tmp/qc/jd/all.json')); _t={}
def cell(e,lab,CW=128,CH=118):
    i,z,_,x,share,n,k,dd,best=e; at=R[i]['at']; t=int(i[1]); I=np.full((CH,CW,3),255,np.uint8)
    if not at[z]: cv2.putText(I,str(lab)+' none',(2,CH-3),0,.4,(200,0,0),1); return I
    p,l,j=at[z]
    if (t,p,l) not in _t: _t[(t,p,l)]=TT.tails(t,p,l)
    G,P,T,L=_t[(t,p,l)]; a,b,y=P[j]; c=int((a+b)/2); V=cv2.copyMakeBorder(cv2.cvtColor(255-G,cv2.COLOR_GRAY2BGR),0,0,60,60,cv2.BORDER_CONSTANT,value=(255,255,255)); c+=60
    r0=max(0,min(y-48,HHM)); v=V[r0:r0+80,c-46:c+46].copy(); cv2.line(v,(46-9,1),(46+9,1),(0,150,0),3)
    v=cv2.resize(v,(CW,int(80*CW/92)),interpolation=cv2.INTER_LINEAR); I[:min(CH-14,v.shape[0])]=v[:CH-14]
    cv2.putText(I,'%d %s>%s'%(lab,x,best),(2,CH-3),0,.42,(200,0,0),1); cv2.rectangle(I,(0,0),(CW-1,CH-1),(190,190,190),1); return I
HHM=216-80
if __name__=='__main__':
    J=[e for e in json.load(open('/tmp/qc/jd/look3.json')) if e[3]!='?']; J.sort(key=lambda e:(e[3],e[8],e[6],e[0],e[1])); json.dump(J,open('/tmp/qc/jd/look3s.json','w'))
    n=144; C=12
    for q in range(int(sys.argv[1]),int(sys.argv[2])):
        X=[cell(e,q*n+m) for m,e in enumerate(J[q*n:q*n+n])]
        while len(X)%C: X.append(np.full_like(X[0],255))
        cv2.imwrite('/tmp/qc/r/k%02d.png'%q,np.vstack([np.hstack(X[r:r+C]) for r in range(0,len(X),C)]))
    print(len(J))
