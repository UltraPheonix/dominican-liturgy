"""align.py (24 Dec 2026; needs the machine reading of 1862 in /tmp/omr36b and /tmp/r3, saved with the work files): for every chant from the Antiphonary of 1862: does the first note of each syllable stand over its vowel on the page?"""
import sys,re,os,glob,json,difflib,collections
sys.path.insert(0,'/tmp/omr36b'); os.chdir('/tmp/omr36b')
from al62 import *
W='/tmp/wt-push2/data/chant/op/'
BK={t:Book(t) for t in (1,2)}; IX={t:{tuple(r['at']):i for i,r in enumerate(BK[t].rows)} for t in BK}
ALLQ={}; V='aeiouy'; out=[]; allv=[]; skipped=[]
def nn(x): return re.sub('[^a-m]','',re.sub(r'[g-m][xy]|[a-m][x]e|ex(?=e)','',x.lower()))
for f in sorted(glob.glob(W+'J*.gabc')):
    b=os.path.basename(f)[:-5]; m=re.match(r'J(\d)-(\d+)-(\d+)',b)
    if not m: skipped.append(b); continue
    t,p,r=map(int,m.groups())
    if (t,p,r) not in IX[t]: skipped.append(b); continue
    g=open(f,encoding='utf-8').read().split('%%')[-1]; g=re.sub(r'<sp>[^<]*</sp>|<i>[^<]*</i>|<[^>]*>|[{}]','',g)
    syl=[]; clef=None
    for x,n in re.findall(r'([^()]*)\(([^)]*)\)',g):
        if re.match(r'^[cf]b?\d$',n): clef=clef or n; continue
        if re.match(r'^[:;,`]+\d?$',n): continue
        z=nfd(x); k=nn(n)
        if z: syl.append([z,k,x.strip()])
        elif syl: syl[-1][1]+=k
        else: syl.append(['',k,''])
    mine=''.join(s[1] for s in syl); mt=''.join(s[0] for s in syl)
    i=IX[t][(t,p,r)]; T=[];TX=[];N=[];NX=[]
    for j,x in enumerate(BK[t].rows[i:i+22]):
        for h in sorted(x['H'],key=lambda h:h['x']): N.append(chr(100+int(round(h['r'])))); NX.append((j,h['x']))
        for c,xx in x['L']:
            for z in nfd(c): T.append(z); TX.append((j,xx))
        if len(N)>len(mine)*1.25+25: break
    def al(a,b):
        d={}
        for u,v,n in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
            for q in range(n): d[u+q]=v+q
        return d
    B=al(mt,''.join(T)); ni=ti=0; bad=[]; seen=0; Q=[]
    FV={}; u=w=0
    for z in syl:
        vs=[q for q,c in enumerate(z[0]) if c in V]; vi=vs[0] if vs else 0
        if len(vs)>1 and (z[0][vi]=='u' and (vi and z[0][vi-1] in 'qg') or z[0][vi]=='i' and vi==0): vi=vs[1]
        v=B.get(w+vi)
        if z[0] and v is not None: FV[u]=TX[v]
        u+=len(z[1]); w+=len(z[0])
    n1,n2=len(mine),len(N); D=[[0.0]*(n2+1) for _ in range(n1+1)]; M=[[0]*(n2+1) for _ in range(n1+1)]
    for a in range(1,n1+1):
        fv=FV.get(a-1); ca=mine[a-1]; Da=D[a]; Dp=D[a-1]; Ma=M[a]
        for c in range(1,n2+1):
            best=Dp[c]-.6; mv=1
            if Da[c-1]>best: best=Da[c-1]; mv=2
            if N[c-1]==ca:
                sc=1.0
                if fv:
                    if NX[c-1][0]!=fv[0]: sc=.25
                    else: sc-=.75*min(1,max(0,abs(NX[c-1][1]-fv[1]+20)-28)/60)
                if Dp[c-1]+sc>=best: best=Dp[c-1]+sc; mv=3
            Da[c]=best; Ma[c]=mv
    A={}; a=n1; c=max(range(n2+1),key=lambda q:D[n1][q])
    while a and c:
        mv=M[a][c]
        if mv==3: A[a-1]=c-1; a-=1; c-=1
        elif mv==2: c-=1
        else: a-=1
    for s in syl:
        vs=[q for q,c in enumerate(s[0]) if c in V]; vi=vs[0] if vs else 0
        if len(vs)>1 and (s[0][vi]=='u' and (vi and s[0][vi-1] in 'qg') or s[0][vi]=='i' and vi==0): vi=vs[1]
        a=A.get(ni); v=B.get(ti+vi)
        if s[1] and s[0] and a is not None and v is not None and NX[a][0]==TX[v][0]:
            seen+=1; dx=NX[a][1]-TX[v][1]; allv.append(dx)
            bad.append((s[2],s[1],round(dx)))
        Q.append((NX[a] if a is not None and s[1] else None, TX[v] if v is not None else None, s[2], s[1]))
        ni+=len(s[1]); ti+=len(s[0])
    F=[]
    for q,(n0,v0,w0,k0) in enumerate(Q):
        if not n0 or not v0: continue
        if n0[0]!=v0[0]: F.append((q,w0,k0,'row',n0[0]-v0[0])); continue
        d=n0[1]-v0[1]
        nx=Q[q+1][1] if q+1<len(Q) else None; pv=Q[q-1][1] if q else None
        if nx and nx[0]==v0[0] and nx[1]>v0[1] and n0[1]>nx[1]-32 and d>25: F.append((q,w0,k0,'late',round(d)))
        elif pv and pv[0]==v0[0] and pv[1]<v0[1] and n0[1]<pv[1]-4: F.append((q,w0,k0,'early',round(d)))
        elif d>60 or d<-150: F.append((q,w0,k0,'far',round(d)))
    bad=F
    jm=[]; ks=sorted(A)
    for p0,p1 in zip(ks,ks[1:]):
        if A[p1]-A[p0]>p1-p0: jm.append((p0,A[p0],A[p1]-A[p0]-(p1-p0),NX[A[p0]]))
    ALLQ[b]=(t,i,Q,len(mine)-len(A),jm)
    out.append((b,seen,len(syl),len(A)/max(1,len(mine)),bad))
import statistics as S
print(len(out),'files;',len(skipped),'skipped',skipped[:10]); print('dx median',S.median(allv),'quantiles',[round(q) for q in S.quantiles(allv,n=20)])
json.dump(out,open('/tmp/qc/sp/align4.json','w'),ensure_ascii=False)

import pickle; pickle.dump(ALLQ,open('/tmp/qc/sp/allq4.pkl','wb'))
