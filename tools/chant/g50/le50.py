"""signs printed at the very end of a line (after its last note): what stands at the start of the next line?"""
from cf50 import *
T=pickle.load(open('tp50.pkl','rb')); M=pagemap(); P=json.load(open('g50_pages.json')); I=[]
for f in sorted(P):
    if tuple(P[f]) not in M and f not in OV: continue
    r,o,pic,bad,ex,st=full(f,M,P,T); last={}; first={}
    for g,j in enumerate(r['R']):
        if j is not None: n,x=r['D'][j][:2]; last[n]=max(last.get(n,0),x); first[n]=min(first.get(n,9e9),x)
    ns=sorted(last)
    for a,b in zip(ns,ns[1:]):
        for s in pic.get(a,[]):
            if s[0]>last[a]+4 and s[0]<r['S'][a][2]['x1']:
                nx=[z for z in pic.get(b,[]) if z[0]<first[b]+80]; g=[q for q in o if r['R'][q[0]] is not None and r['D'][r['R'][q[0]]][0]==b]
                print(f[5:-5],'staff',a,s[2],'place',s[1],'| next line begins with sign',[z[2] for z in nx],'| B-notes there',[(q[1] and q[3]) for q in g][:5],'| at x',int(s[0]),'last note',int(last[a]))
                A=r['S'][a][2]['img'][60:262,1300:1800]; B=r['S'][b][2]['img'][60:262,150:650]; I.append(np.hstack([A,np.full((202,8),90,np.uint8),B]))
R=[np.hstack(I[i:i+2]+([np.full_like(I[0],255)] if len(I[i:i+2])<2 else [])) for i in range(0,len(I),2)]; cv2.imwrite('/tmp/qc/r/g1.png',cv2.resize(np.vstack(R),None,fx=.75,fy=.75)); print(len(I))
