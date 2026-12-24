"""bb.py OUT f v:pdf:row[:row2] ...: staves with the reader's letters"""
import sys; sys.path.insert(0,'/tmp/qc/bur'); from pr import *
I=[]
for a in sys.argv[3:]:
    q=list(map(int,a.split(':'))); S=al50.page(q[0],q[1]); r=range(q[2],(q[3] if len(q)>3 else q[2])+1) if len(q)>2 else range(len(S))
    for n in r:
        s=S[n]; im=cv2.cvtColor(s['img'],cv2.COLOR_GRAY2BGR); o=al50.order(s['n'])
        for i,(x,k,f) in enumerate(o):
            if f>.55: cv2.putText(im,chr(97+k),(int(x)-7,(56,76)[i%2]),0,.65,(200,60,0) if f>.75 else (0,140,200),2)
        cv2.putText(im,'%d:%d:%d'%(q[0],q[1],n),(4,40),0,.6,(0,0,220),2); I.append(im[30:345])
w=max(i.shape[1] for i in I); I=[np.hstack([i,np.full((i.shape[0],w-i.shape[1],3),255,np.uint8)]) for i in I]; f=float(sys.argv[2])
im=np.vstack(I); xs=np.where((im.min(2)<128).mean(0)>.01)[0]; im=im[:,max(0,xs[0]-10):xs[-1]+10]
cv2.imwrite(sys.argv[1],cv2.resize(im,None,fx=f,fy=f,interpolation=cv2.INTER_AREA)); print(im.shape)
