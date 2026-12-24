"""bars.py: the bars of a straightened staff. returns [(x,kind)] kind: ';' half  ':' full  '::' double"""
import numpy as np,cv2
def bars(im,x0,x1):
    b=im<150; H=b.shape[0]; out=[]; h=b[96:246]                       # lines at 110 150 190 230
    # longest dark run (gaps of 3 allowed) in each column
    g=cv2.morphologyEx(h.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,1),np.uint8)).astype(bool)
    W=g.shape[1]; run=np.zeros(W,int); top=np.zeros(W,int)
    for x in range(max(0,x0+20),min(W,x1+6)):
        c=np.concatenate([[0],g[:,x].astype(np.int8),[0]]); d=np.diff(c); s=np.where(d==1)[0]; e=np.where(d==-1)[0]
        if len(s): k=(e-s).argmax(); run[x]=e[k]-s[k]; top[x]=s[k]+96
    x=0; R=[]
    while x<W:
        if run[x]>=52:
            j=x
            while j<W and run[j]>=45: j+=1
            k=x+run[x:j].argmax()
            if j-x<=12: R.append((x,j-1,int(run[k]),int(top[k])))
            x=j
        else: x+=1
    v=cv2.morphologyEx(b.astype(np.uint8),cv2.MORPH_OPEN,np.ones((13,9),np.uint8)); keep=[]
    for a,c,r,t in R:
        if v[max(0,t-8):t+r+8,max(0,a-14):a-1].sum()>40 or v[max(0,t-8):t+r+8,c+2:c+15].sum()>40: continue      # the stem of a note
        keep.append((a,c,r,t))
    i=0
    while i<len(keep):
        a,c,r,t=keep[i]
        if i+1<len(keep) and keep[i+1][0]-c<30 and r>100 and keep[i+1][2]>100: out.append(((a+keep[i+1][1])/2,'::')); i+=2; continue
        out.append(((a+c)/2,':' if r>=108 else ';')); i+=1
    return out
