import sys; sys.path[:0]=['/tmp/qc/fl','/tmp/qc/g28']; import al28; sys.modules['al50']=al28
import os; os.chdir('/tmp/qc/fl')
src=open('/tmp/qc/fl/cf50.py').read(); i=src.index("if __name__=='__main__':"); exec(src[:i])
from run28 import pg; import glob
T=pickle.load(open('/tmp/qc/fl/tp50.pkl','rb')); M=al28.M28(); P={'gabc/'+os.path.basename(f):list(pg(f)) for f in sorted(glob.glob(W+'gabc/op-g28*.gabc')) if pg(f)}; c=collections.Counter()
for f in sorted(P):
    try: r,o,pic,bad,ex,st=full(f,M,P,T)
    except Exception as e: print(f,'ERR',repr(e)[:100]); continue
    if not o and not bad and not ex: c['no B']+=1; continue
    if len(st)!=len(o) or any(chr(97+a[2])!=b[1] for a,b in zip(o,st)): print('order differs',f,len(st),len(o)); continue
    d=[(i,o[i][1],st[i][2],a[3],r['b'][max(0,a[1]-12):a[1]]+'['+r['b'][a[1]]+']'+r['b'][a[1]+1:a[1]+6]) for i,a in enumerate(o) if a[3] and a[3]!=st[i][2]]; u=sum(1 for a in o if a[3] is None); c['B']+=len(o); c['diff']+=len(d); c['unread']+=u; c['files']+=1
    if d or u or [b for b in bad if b[0]!='no place']: print(f[12:-5],round(r['q'],2),'B',len(o),'unread',u,'DIFF',[(q[2]+'>'+q[3],q[4].replace('\n',' ')) for q in d][:8],'BAD',[b[0][:12]+' '+str(b[1][1:3]) for b in bad if b[0]!='no place'][:4],'EX',[(n,int(s[0]),s[1],s[2],round(s[3],2)) for n,s in ex][:4])
print(c)
import pickle as _p
I=[]; OUT=[]
for f in sorted(P):
    try: r,o,pic,bad,ex,st=full(f,M,P,T)
    except Exception: continue
    if len(st)!=len(o): continue
    G=[t for t in r['T'] if t[0]=='n']; pos={t[2]:i for i,t in enumerate(G)}; g={}
    for i,a in enumerate(o):
        if a[3] and a[3]!=st[i][2]:
            j=r['R'][pos[a[1]]]; n,x=r['D'][j][:2]; g.setdefault(n,[]).append((x,a[2],st[i][2]+'>'+a[3],a[1])); OUT.append((f,a[1],a[3]))
    for n,L in sorted(g.items()):
        im=cv2.cvtColor(r['S'][n][2]['img'][70:350,:],cv2.COLOR_GRAY2BGR)
        for x,k,w,p in L: cv2.line(im,(int(x),0),(int(x),16),(0,0,255) if w[-1]=='x' else (255,0,0),4)
        for s in pic.get(n,[]): cv2.line(im,(int(s[0]),0),(int(s[0]),16),(0,150,0),6)
        im=cv2.resize(im,(1000,int(im.shape[0]*1000/im.shape[1])),interpolation=cv2.INTER_AREA); t=np.full((18,1000,3),255,np.uint8); cv2.putText(t,f[12:-5]+' '+' '.join(chr(97+k)+w for x,k,w,p in L),(4,13),0,.42,(0,0,200),1); I.append(np.vstack([t,im]))
print(len(I)); h=(len(I)+1)//2
for k,A in enumerate((I[:h],I[h:])): cv2.imwrite('/tmp/qc/r/g%d.png'%(k+1),np.vstack(A))
_p.dump(OUT,open('/tmp/qc/g28/flat28.pkl','wb'))
