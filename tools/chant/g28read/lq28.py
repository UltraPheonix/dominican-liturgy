"""notes written small (~) that the page shows full, and forms with w"""
import sys; sys.path[:0]=['/tmp/qc/g28','/tmp/qc/fl']; from al28 import *; from run28 import pg; import glob,unicodedata
def one(f):
    b0=open(f,encoding='utf-8').read(); nn=len(re.findall('[a-m]',re.sub(r'\)[^(]*\(','',b0.partition('%%')[2]),re.I)); r=run(f,pg(f),M28(),3 if nn<420 else 4+nn//160); R=r['R']; D=r['D']; b=r['b']; T=[t for t in r['T'] if t[0]=='n']; I=[]
    if r['q']<.6: return []
    for i,t in enumerate(T):
        nx=b[t[2]+1:t[2]+2]; w=nx=='w' or b[t[2]-1:t[2]]=='w'
        if (nx=='~' and R[i] is not None) or w:
            j=next((k for k in (i,i-1,i+1,i-2) if 0<=k<len(R) and R[k] is not None),None)
            if j is None: continue
            d=D[R[j]]; im=r['S'][d[0]][2]['img'][60:350,:]; u=int(max(0,min(im.shape[1]-240,d[1]-120))); c=cv2.cvtColor(im[:,u:u+240],cv2.COLOR_GRAY2BGR); cv2.line(c,(int(d[1])-u,0),(int(d[1])-u,12),(0,0,255),2)
            x=b[max(0,t[2]-12):t[2]+8].replace('\n',' '); tt=np.full((44,240,3),255,np.uint8); cv2.putText(tt,f.split('g28-')[1][:-5],(2,16),0,.42,(0,0,200),1); cv2.putText(tt,''.join(ch for ch in unicodedata.normalize('NFD',x) if ord(ch)<128),(2,36),0,.45,(0,0,200),1); I.append(cv2.copyMakeBorder(np.vstack([tt,c]),1,1,1,1,cv2.BORDER_CONSTANT,value=(0,160,200)))
    return I
if __name__=='__main__':
    from multiprocessing import Pool
    L=[f for f in sorted(glob.glob('/tmp/wt-push2/gabc/op-g28*.gabc')) if pg(f)]
    with Pool(3) as p: I=sum(p.map(one,L,chunksize=4),[])
    print(len(I)); N=8; I+=[np.full_like(I[0],255)]*((-len(I))%N); cv2.imwrite('/tmp/qc/r/g1.png',np.vstack([np.hstack(I[s:s+N]) for s in range(0,len(I),N)]))
