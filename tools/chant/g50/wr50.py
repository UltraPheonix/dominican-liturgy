"""wr50.py: write the sound of the B's, as the page of 1950 has them, into the files"""
from cf50 import *
R=pickle.load(open('cf50.pkl','rb')); H={}
XX={'4214':[21],'4215':[21],'5616':[0],'5838':[24,26,44,45],'op-g50-sanctitatis-se':[10,11],'5315':[0]}
n=collections.Counter(); show=[]
for f,v in sorted(R.items()):
    k=f[5:-5]; w=list(v['w']); s=open(W+f,encoding='utf-8').read(); h,sep,b=s.partition('%%')
    st=fw.states(b)
    if k in XX:
        for i in XX[k]: w[i]='x'
    if k in('4854','6142'):          # the low flat before "di-lé-": both D's of the line
        for i,q in enumerate(st):
            if q[1]=='d': w[i]='x'
    if k=='8039': w=['x']*len(w)      # Deo gratias stands under the notes of Ite: one flat at the head of the line
    un=[i for i,q in enumerate(w) if q is None]
    for i in un: w[i]='y'
    if un: show.append((k,[(i,st[i][2]) for i in un]))
    d=sum(1 for a,q in zip(w,st) if a!=q[2]); n['B']+=len(w); n['changed']+=d; n['files']+=bool(d)
    nb=fw.fix(b,w); st2=fw.states(nb); assert [q[2] for q in st2]==w,(k,[(i,a[2],b2) for i,(a,b2) in enumerate(zip(st2,w)) if a[2]!=b2][:5])
    # nothing but signs may change
    strip=lambda t:re.sub(r'(?<![cf])([a-m])[xy#]','',t); assert strip(nb)==strip(b),k
    if nb!=b: n['written']+=1; H[f]=h+sep+nb
print(n); print(show)
if '--write' in sys.argv:
    for f,t in H.items(): open(W+f,'w',encoding='utf-8').write(t)
    print('written',len(H))
