"""zi50.py OUT PKL PAGES idx...: enlarged pictures of the places idx of nt50"""
from un50 import *
M=pagemap(); P=json.load(open(sys.argv[3])); G=pickle.load(open(sys.argv[2],'rb')); I=[]
for m in map(int,sys.argv[4:]):
    g=G[m]; f=g[0][0]; r=best(f,M,P); T=[t for t in r['T'] if t[0]=='n']; b=r['b']; n=g[0][3]; x=np.mean([a[4] for a in g]); im=cv2.cvtColor(r['S'][n][2]['img'],cv2.COLOR_GRAY2BGR)
    for i,t in enumerate(T):
        j=r['R'][i]
        if j is not None and r['D'][j][0]==n: cv2.putText(im,chr(97+t[1]),(int(r['D'][j][1])-7,66 if i%2 else 46),cv2.FONT_HERSHEY_SIMPLEX,.65,(150,90,0),2)
    i=g[0][2]; p=T[max(0,i)][2]; cap=re.sub(r'\s+',' ',b[max(0,p-34):p]+'['+b[p]+']'+b[p+1:p+36]); w=640; c0=max(0,min(im.shape[1]-w,int(x)-w//2)); cr=im[:308,c0:c0+w].copy(); cv2.rectangle(cr,(0,0),(w,24),(255,255,255),-1)
    cv2.putText(cr,'%d %s %s'%(m,f[5:-5][-14:],cap),(3,16),cv2.FONT_HERSHEY_SIMPLEX,.44,(0,0,200),1); I.append(cr)
I+=[np.full_like(I[0],255)]*((-len(I))%3); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]))
