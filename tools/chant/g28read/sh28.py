import sys; sys.path[:0]=['/tmp/qc/g28','/tmp/qc/fl']; from al28 import *; from run28 import pg; import pickle,unicodedata
A=pickle.load(open('/tmp/qc/g28/un28.pkl','rb')); I=[]; mode=sys.argv[4] if len(sys.argv)>4 else 'other'
for f,q,o,e in A:
    if q<.9: continue
    O=[]; last=-9
    for i,x in o:
        liq=bool(re.search(r'\][~<>]|\[.[~<>]\]',x))
        if liq==(mode=='liq'):
            if i!=last+1: O.append((i,x))
            last=i
    if not O: continue
    b0=open(f,encoding='utf-8').read(); nn=len(re.findall('[a-m]',re.sub(r'\)[^(]*\(','',b0.partition('%%')[2]),re.I)); r=run(f,pg(f),M28(),3 if nn<420 else 4+nn//160); R=r['R']; D=r['D']
    for i,x in O:
        j=next((k for k in range(i-1,-1,-1) if R[k] is not None),None); j2=next((k for k in range(i+1,len(R)) if R[k] is not None),None)
        if j is None or (j2 is not None and j2-i<i-j): j=j2
        d=D[R[j]]; im=r['S'][d[0]][2]['img'][60:350,:]; u=int(max(0,min(im.shape[1]-360,d[1]-180))); c=cv2.cvtColor(im[:,u:u+360],cv2.COLOR_GRAY2BGR); cv2.line(c,(int(d[1])-u,0),(int(d[1])-u,12),(0,0,255),2)
        t=np.full((30,360,3),255,np.uint8); cv2.putText(t,f.split('g28-')[1][:-5]+' '+''.join(ch for ch in unicodedata.normalize('NFD',x.replace('\n',' ')) if ord(ch)<128),(2,20),0,.42,(0,0,200),1); I.append(cv2.copyMakeBorder(np.vstack([t,c]),1,1,1,1,cv2.BORDER_CONSTANT,value=(0,160,200)))
a,n=int(sys.argv[2]),int(sys.argv[3]); print(len(I)); I=I[a:a+n]; N=5; I+=[np.full_like(I[0],255)]*((-len(I))%N); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[s:s+N]) for s in range(0,len(I),N)]))
