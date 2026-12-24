from sg50 import *
def tmpl():
    M=pagemap(); P=json.load(open('g50_pages.json')); A={'x':[],'y':[]}
    for f in sorted(P):
        r=best(f,M,P)
        if r and r['q']>.97:
            for k,c,_ in crops(r):
                if c.shape==(68,84): A[k].append(c[:, 16:52].astype(np.float32))
    T={}
    for k in 'xy':
        m=np.median(np.stack(A[k]),0)
        for _ in range(3):      # keep those like the middle one, moved into place
            Z=[]
            for c in A[k]:
                q=cv2.matchTemplate(cv2.copyMakeBorder(c,4,4,4,4,cv2.BORDER_REPLICATE),m,cv2.TM_CCOEFF_NORMED); _,mx,_,l=cv2.minMaxLoc(q)
                if mx>.6: Z.append(cv2.copyMakeBorder(c,4,4,4,4,cv2.BORDER_REPLICATE)[l[1]:l[1]+68,l[0]:l[0]+36])
            m=np.mean(np.stack(Z),0).astype(np.float32)
        T[k]=m; print(k,len(A[k]),len(Z)); cv2.imwrite('/tmp/qc/r/t_%s.png'%k,cv2.resize(m,None,fx=5,fy=5))
    pickle.dump(T,open('tp50.pkl','wb')); return T
def find(im,kb,T,lo=.8):
    """signs on the place kb of a straightened staff: [(x of the middle, kind, score, score of the other)]"""
    y=230-20*(kb-3)
    if y-40<0 or y+40>im.shape[0]: return []
    s=im[y-40:y+40].astype(np.float32); r={k:cv2.matchTemplate(s,T[k],cv2.TM_CCOEFF_NORMED).max(0) for k in 'xy'}; b=np.maximum(r['x'],r['y']); out=[]
    x=0; w=len(b)
    while x<w:
        if b[x]>lo and b[x]==b[max(0,x-20):x+21].max():
            k='x' if r['x'][max(0,x-3):x+4].max()>=r['y'][max(0,x-3):x+4].max() else 'y'; o='y' if k=='x' else 'x'
            out.append((x+18,k,float(b[x]),float(r[o][max(0,x-3):x+4].max()))); x+=20
        else: x+=1
    return out
if __name__=='__main__':
    T=tmpl(); a=cv2.imread('/tmp/qc/r/t_x.png'); b=cv2.imread('/tmp/qc/r/t_y.png'); cv2.imwrite('/tmp/qc/r/g1.png',np.hstack([a,b]))
