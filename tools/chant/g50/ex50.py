"""ex50.py: marks of the page inside a chant that no note of ours accounts for"""
from un50 import *
M=pagemap(); P=json.load(open('g50_pages.json')); I=[]; L=[]
for f in sorted(P):
    if tuple(P[f]) not in M and f not in OV: continue
    r=best(f,M,P); D=r['D']; R=r['R']; T=[t for t in r['T'] if t[0]=='n']; used={x for x in R if x is not None}; a,b=min(used),max(used)
    fl={}
    for n,(q,i,s) in enumerate(r['S']): fl[n]={(round(x,1),k):v for x,k,v in s['n']}
    ends={}
    for x in used: n,xx,_,_=D[x]; e=ends.setdefault(n,[xx,xx]); e[0]=min(e[0],xx); e[1]=max(e[1],xx)
    for j in range(a+1,b):
        if j in used: continue
        n,x,k,ct=D[j]
        if ct<.1: continue
        v=fl[n].get((round(x,1),k),0)
        if n not in ends or v<.72: continue
        S=r['S'][n][2]
        if x>S['x1']-28 or x<S['x0']+48: continue           # custos, clef
        # a sign, or the shadow of a neighbour (the same x, one place off)
        if any(abs(D[u][1]-x)<9 and abs(D[u][2]-k)<=1 and D[u][0]==n for u in used if abs(u-j)<6): continue
        if any(abs(D[u][1]-x)<16 and D[u][2]==k and D[u][0]==n for u in used if abs(u-j)<8): continue
        # a clef in the middle of the line: two marks over one another, two places apart
        if any(abs(q[0]-x)<5 and abs(q[1]-k)==2 and q[2]>.72 for q in S['n']) and x>300 and any(z<x for z in [q0 for q0 in [x]]) and any(t[0]=='c' for t in r['T'][3:]): continue
        # a slanting stroke: thick ink that is not square
        im=S['img']; y=int(230-20*(k-3)); c=im[max(0,y-13):y+14,int(x)-13:int(x)+14]<150
        if c.size<700: continue
        sq=c[3:24,4:23].mean(); side=max(c[:, :2].mean(), c[:, -2:].mean())
        if sq<.8: continue
        if k<1: continue
        rl=[]
        for yy in range(y-7,y+8):
            row=im[yy]<150; q0=q1=int(x)
            if not row[q0]: rl.append(0); continue
            while row[q0-1]: q0-=1
            while row[q1+1]: q1+=1
            rl.append(q1-q0+1)
        if np.median(rl)>27 or np.median(rl)<14: continue
        prev=max((u for u in range(len(R)) if R[u] is not None and R[u]<j),default=None)
        t=T[prev]; body=r['b']; cap=re.sub(r'\s+',' ',body[max(0,t[2]-26):t[2]+1]+'^'+body[t[2]+1:t[2]+16])
        I.append((r,n,x,k)); L.append((f,j,n,x,k,cap,round(float(sq),2)))
print(len(L)); out=[]
for m,((r,n,x,k),l) in enumerate(zip(I,L)):
    im=cv2.cvtColor(r['S'][n][2]['img'],cv2.COLOR_GRAY2BGR); T=[t for t in r['T'] if t[0]=='n']
    for i,t in enumerate(T):
        j=r['R'][i]
        if j is not None and r['D'][j][0]==n: cv2.putText(im,chr(97+t[1]),(int(r['D'][j][1])-7,64 if i%2 else 48),cv2.FONT_HERSHEY_SIMPLEX,.6,(150,90,0),2)
    c0=max(0,min(im.shape[1]-470,int(x)-235)); cr=im[28:300,c0:c0+470].copy(); cv2.circle(cr,(int(x)-c0,230-20*(k-3)-28),19,(0,0,255),2); cv2.rectangle(cr,(0,0),(470,18),(255,255,255),-1); cv2.putText(cr,'%d %s %s'%(m,l[0][5:-5][-14:],l[5][-46:]),(2,14),cv2.FONT_HERSHEY_SIMPLEX,.42,(0,0,0),1); out.append(cr)
for s in range(0,len(out),40):
    B=out[s:s+40]; B+=[np.full_like(out[0],255)]*((-len(B))%5); cv2.imwrite('/tmp/qc/r/ex%d.png'%(s//40),np.vstack([np.hstack(B[i:i+5]) for i in range(0,len(B),5)]))
pickle.dump(L,open('ex50.pkl','wb'))
