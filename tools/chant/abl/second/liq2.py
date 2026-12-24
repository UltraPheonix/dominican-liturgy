import sys; sys.path.insert(0,'/tmp/qc/abl'); from run import *; import unicodedata
A=pickle.load(open('a.pkl','rb')); I=[]
for f,r,o in A:
    a,z=PG[f]; S=[s for p in range(a,z+1) for s in page(1,p)]; b=r['b']; T=[t for t in r['T'] if t[0]=='n']; R=r['R']; D=r['D']; P=[None if x is None else D[x] for x in R]
    for i,t in enumerate(T):
        if not P[i]: continue
        n,x,k,_=P[i]; im=S[n]['img']<150; y=int(230-20*(k-3)); x=int(x); 
        st=im[y+16:y+34,max(0,x-15):x-5].mean(0).max(initial=0)>.85      # stem on the left
        rt=im[y+13:y+26,x+7:x+15].mean(0).max(initial=0)*.6           # something under the right half
        nx=[P[j] for j in range(max(0,i-2),min(len(T),i+3)) if j!=i and P[j] and P[j][0]==n]
        low=any(0<q[1]-x<26 and q[2]<k for q in nx); under=any(abs(q[1]-x)<6 and q[2] in(k-2,k-1) for q in nx)
        c=b[t[2]+1:t[2]+2]
        lt=im[y+17:y+34,x-7:x-1].mean()
        if im[y-2:y+22,x+22:x+34].mean()>.35: continue
        if st and lt<.45 and not any(q[0]==n and 5<q[1]-x<26 and q[2] in (k-1,k-2,k-3,k-4) and q[3]>.4 for q in D):
            # porrectus begins with a stem and a slope: leave out
            if im[y-2:y+22,x+22:x+34].mean()>.35: continue
            cr=S[n]['img'][max(0,y-60):y+80,max(0,x-60):x+80]; cr=cv2.copyMakeBorder(cr,0,max(0,140-cr.shape[0]),0,max(0,140-cr.shape[1]),cv2.BORDER_CONSTANT,value=255); cr=cv2.cvtColor(cv2.resize(cr,(196,196)),cv2.COLOR_GRAY2BGR)
            q=b.rfind('(',0,t[2]); w=b[max(0,q-7):b.find(')',t[2])+1].replace('\n',' '); w=''.join(ch for ch in unicodedata.normalize('NFD',w) if ord(ch)<128)
            top=np.full((34,196,3),255,np.uint8); cv2.putText(top,'%s %d:%s'%(os.path.basename(f)[7:-5],a,chr(97+k)),(2,13),cv2.FONT_HERSHEY_SIMPLEX,.42,(0,0,0),1); cv2.putText(top,w,(2,29),cv2.FONT_HERSHEY_SIMPLEX,.45,(0,0,220),1); I.append(cv2.copyMakeBorder(np.vstack([top,cr]),1,1,1,1,cv2.BORDER_CONSTANT,value=(200,200,200)))
print(len(I)); N=8
I+=[np.full_like(I[0],255)]*((-len(I))%N); cv2.imwrite('/tmp/qc/r/lz.png',np.vstack([np.hstack(I[s:s+N]) for s in range(0,len(I),N)]))
