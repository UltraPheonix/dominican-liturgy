import sys; a=sys.argv[:]; sys.argv=['x']; sys.path.insert(0,'/tmp/qc/lq'); from odd import *
ONLY=a[4] if len(a)>4 else 'op-g50'
I=[]
for f,p in sorted(P.items()):
    if ONLY not in f or tuple(p) not in M or not os.path.exists(W+f): continue
    nn=len(re.findall('[a-m]',re.sub(r'\)[^(]*\(','',open(W+f,encoding='utf-8').read().partition('%%')[2]),re.I))
    r=run(W+f,tuple(p),M,3 if nn<420 else 4+nn//160)
    if r['q']<.9: continue
    R=r['R']; D=r['D']; b=r['b']; T=[t for t in r['T'] if t[0]=='n']
    for i,t in enumerate(T):
        if not re.match(r"[a-mA-M][v]?\)",b[t[2]:t[2]+3]): continue
        h=b.rfind('(',0,t[2]); syl=re.search(r"([^()\s]*)$",b[:h])[1]; nxs=re.match(r"[^(]*\)\s*([^(]*)",b[t[2]:]); nxs=(nxs[1] if nxs else '')
        pl=lambda z:''.join(c for c in unicodedata.normalize('NFD',re.sub('<[^>]*>','',z)) if ord(c)<128 and c.isalpha()).lower()
        s0,n0=pl(syl),pl(nxs)
        if not (re.search(r'([lmnrtdgxcsb]|au|eu|ai|ei)$',s0) or re.match(r'(j|ia|gn|m|g)',n0)): continue
        j=i if R[i] is not None else next((k for k in (i-1,i+1) if 0<=k<len(R) and R[k] is not None),None)
        if j is None: continue
        d=D[R[j]]; im=r['S'][d[0]][2]['img'][100:290]; u=max(0,int(d[1])-30); c=im[:,u:u+68]; c=cv2.copyMakeBorder(c,26,0,0,max(0,68-c.shape[1]),cv2.BORDER_CONSTANT,value=255); c=cv2.resize(c,None,fx=1.35,fy=1.35)
        cv2.putText(c,os.path.basename(f)[7:19],(1,10),0,.34,0,1); cv2.putText(c,(s0[-6:]+b[h:t[2]+2][-9:]),(1,25),0,.36,0,1); I.append(cv2.copyMakeBorder(c,1,1,1,1,cv2.BORDER_CONSTANT,value=0))
print(len(I)); N=16; s0,s1=int(a[2]),int(a[3]); J=I[s0:s1]; J+=[np.full_like(I[0],255)]*((-len(J))%N); cv2.imwrite(a[1],np.vstack([np.hstack(J[s:s+N]) for s in range(0,len(J),N)]))
