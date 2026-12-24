import sys,pickle,re,collections; sys.path.insert(0,'/tmp/wt-push2/tools/chant'); import flats_write as fw
W='/tmp/wt-push2/'; O=pickle.load(open('/tmp/qc/g28/flat28.pkl','rb')); D=collections.defaultdict(dict)
for f,pos,w in O:
    if w=='x': D[f][pos]=w
strip=lambda t:re.sub(r'(?<![cf])([a-m])[xy#]','',t); n=0
sys.path.insert(0,'/tmp/qc/fl')
for f,L in sorted(D.items()):
    s=open(W+f,encoding='utf-8').read(); h,sep,b=s.partition('%%'); st=fw.states(b); w=[q[2] for q in st]
    # the B's of the body in order, with their places (as al50.gabc counts them)
    import al28; T=al28.gabc(W+f)[2]; cl=None; k=0; ch=0
    for t in T:
        if t[0]=='c': cl=t[1]
        elif t[0]=='n' and cl and (t[1]-3-fw.bposition(cl))%7==0:
            assert st[k][1].lower()==chr(97+t[1]),(f,k)
            if t[2] in L: w[k]='x'; ch+=1
            k+=1
    assert k==len(st) and ch==len(L),(f,k,len(st),ch,len(L))
    if f.endswith('ky-X-ite.gabc'): w=['x']*len(w)
    nb=fw.fix(b,w); assert [q[2] for q in fw.states(nb)]==w and strip(nb)==strip(b),f; n+=sum(a!=q[2] for a,q in zip(w,st)); open(W+f,'w',encoding='utf-8').write(h+sep+nb)
print(len(D),'files',n,"B's to flat")
