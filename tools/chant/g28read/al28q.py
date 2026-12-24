"""every small note, large: is its place right?"""
import sys; sys.path[:0]=['/tmp/qc/g28','/tmp/qc/fl']; from al28 import *; from run28 import pg; import glob,unicodedata
def one(f):
    b0=open(f,encoding='utf-8').read(); nn=len(re.findall('[a-m]',re.sub(r'\)[^(]*\(','',b0.partition('%%')[2]),re.I)); r=run(f,pg(f),M28(),3 if nn<420 else 4+nn//160); R=r['R']; D=r['D']; b=r['b']; T=[t for t in r['T'] if t[0]=='n']; I=[]
    if r['q']<.6: return []
    for m in re.finditer(r'([a-m])!?([a-m])[~<>]',b):
        i=next((k for k,t in enumerate(T) if t[2]==m.start()),None)
        if i is None: continue
        j=next((k for k in (i,i-1,i+2,i-2,i+3) if 0<=k<len(R) and R[k] is not None),None)
        if j is None: continue
        d=D[R[j]]; x0=d[1]+(0 if j==i else 60*(i-j)); im=r['S'][d[0]][2]['img'][60:300,:]; u=int(max(0,min(im.shape[1]-150,x0-60))); c=cv2.cvtColor(im[:,u:u+150],cv2.COLOR_GRAY2BGR)
        x=b[max(0,m.start()-9):m.end()+1].replace('\n',' '); tt=np.full((36,150,3),255,np.uint8); cv2.putText(tt,f.split('g28-')[1][:-5][:18],(2,13),0,.4,(0,0,200),1); cv2.putText(tt,''.join(ch for ch in unicodedata.normalize('NFD',x) if ord(ch)<128),(2,30),0,.43,(0,0,200) if j==i else (200,0,0),1); I.append(cv2.copyMakeBorder(np.vstack([tt,c]),1,1,1,1,cv2.BORDER_CONSTANT,value=(0,160,200)))
    return I
if __name__=='__main__':
    from multiprocessing import Pool
    P=json.load(open('/tmp/qc/fl/g50_pages.json')); P.update(json.load(open('/tmp/qc/fl/g50_pages2.json')))
    L=[f for f in sorted(glob.glob('/tmp/wt-push2/gabc/op-g28*.gabc')) if pg(f)]
    with Pool(3) as p: I=sum(p.map(one,L,chunksize=4),[])
    print(len(I)); N=12; I+=[np.full_like(I[0],255)]*((-len(I))%N); cv2.imwrite('/tmp/qc/r/g1.png',np.vstack([np.hstack(I[s:s+N]) for s in range(0,len(I),N)]))
