"""show.py OUT 'ours|page' from n : the places of one kind of disagreement, cut out"""
import sys; sys.path.insert(0,'/tmp/qc/g28'); from mb28 import *; import unicodedata
A=pickle.load(open('/tmp/qc/g28/mb28.pkl','rb')); M=M28(); from run28 import pg; import glob; P={'gabc/'+os.path.basename(f):pg(f) for f in glob.glob(W+'gabc/op-g28*.gabc')}
out,kind,a,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); L=[(f,o) for f,q,O,_ in A if q and q>=.6 for o in O if kind=='*' or (''.join(o[1]) or '-')+'|'+(''.join(z[0] for z in o[2]) or '-')==kind]
print(len(L)); I=[]; C={}
for f,(k,x,y,ctx,ps,p) in L[a:a+n]:
    if f not in C: nn=len(re.findall('[a-m]',re.sub(r'\)[^(]*\(','',open(W+f,encoding='utf-8').read().partition('%%')[2]),re.I)); C[f]=run(W+f,tuple(P[f]),M,3 if nn<420 else 4+nn//160)
    r=C[f]; 
    if y: st,xx=y[0][1],y[0][2]
    elif p: st,xx=p[0],p[1]+25
    else: continue
    im=r['S'][st][2]['img'][70:345,:]; u=int(max(0,min(im.shape[1]-420,xx-210))); c=cv2.cvtColor(im[:,u:u+420],cv2.COLOR_GRAY2BGR); cv2.line(c,(int(xx)-u,0),(int(xx)-u,14),(0,0,255),2)
    w=''.join(ch for ch in unicodedata.normalize('NFD',ctx) if ord(ch)<128); t=np.full((40,420,3),255,np.uint8); cv2.putText(t,'%s %s|%s %s'%(f[5:-5],''.join(x) or '-',''.join(z[0] for z in y) or '-',[z[3:] for z in y][:2] if y else ''),(3,15),0,.45,(0,0,0),1); cv2.putText(t,w,(3,34),0,.45,(0,0,220),1)
    I.append(cv2.copyMakeBorder(np.vstack([t,c]),1,1,1,1,cv2.BORDER_CONSTANT,value=(0,160,200)))
N=5; I+=[np.full_like(I[0],255)]*((-len(I))%N); cv2.imwrite(out,cv2.resize(np.vstack([np.hstack(I[s:s+N]) for s in range(0,len(I),N)]),None,fx=.85,fy=.85,interpolation=cv2.INTER_AREA))
