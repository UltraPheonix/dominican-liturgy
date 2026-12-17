"""apply.py MODEL OUT: the model reads every staff; its heads replace the measuring reader's in the rows (same coordinates); differences counted"""
import sys,json,glob,os; sys.path.insert(0,'/tmp/omr36')
import numpy as np,torch,re
src=open('/mnt/user-data/outputs/lap62/chant_train.py').read()
ns={}; a=src.index('def blk('); b=src.index('def strip('); c=src.index('def peaks('); d=src.index('def judge(')
exec("import torch,torch.nn as nn,torch.nn.functional as F\nNC,RO,NR=6,-3,13\ndev='cpu'\n"+src[a:b]+src[c:d].replace("with torch.no_grad():",""),ns)
torch.set_num_threads(1)
net=ns['Net'](); net.load_state_dict(torch.load(sys.argv[1])); net.eval(); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
NAT={}
for q in json.load(open('/tmp/r3/nat.json')):
    if q[0]>=.84 and 31<=q[4]<=35: NAT.setdefault((q[1],q[2]),[]).append(q)
def one(f):
    k=os.path.basename(f)[1:-5]; g='%s/r%s.json'%(out,k)
    R=json.load(open(f)); z=np.load('/tmp/r3/strips/t%s.npz'%k); m=z['m']
    if len(m)!=len(R): return (k,'rows differ')
    n=[0]*6
    with torch.no_grad():
        for i,r in enumerate(R):
            a=z['k%d'%i].astype(np.float32)/255.; x0,sc=m[i]; W=a.shape[1]//2*2; p,v=net(torch.from_numpy(a[:,:W])[None,None]); P=ns['peaks'](p[0],.35); v=torch.sigmoid(v[0]).numpy()
            px=lambda x:x*2*sc+x0+sc/2
            H=[{'x':px(x)-13,'x1':px(x)+13,'r':r_,'e':0.0 if s>.6 else .4,'k':'s' if c==0 else 'd','s':round(s,2)} for c,r_,x,s in P if c<2]
            r['old']={'H':r['H'],'custos':r['custos'],'clef':r['clef'],'flats':r['flats'],'bars':r['bars']}; r['H']=H
            cu=[q for q in P if q[0]==2 and q[3]>.4]; r['custos']=[cu[-1][1],0] if cu else None
            r['flats']=[[px(q[2]),q[1],q[3]] for q in P if q[0]==3 and q[3]>.4]
            cl=[q for q in P if q[0] in(4,5) and q[2]<60]; cl=max(cl,key=lambda q:q[3]) if cl else None
            r['clef']=['c' if cl[0]==4 else 'f',cl[1]//2+1,px(cl[2])-12] if cl and cl[3]>.4 and cl[1]%2==0 else (['?',4,r['x0']] if not r['clef'] else r['clef'])
            b=[]
            for kk,h in ((1,3.1),(0,2.1)):
                q=v[kk]
                for x in range(1,len(q)-1):
                    if q[x]>.45 and q[x]>=q[x-1] and q[x]>q[x+1]: b.append([px(x)-3,h,0])
            b.sort(); b=[x for j,x in enumerate(b) if not any(abs(x[0]-y[0])<6 and (y[1]>x[1]) for y in b)]; r['bars']=b
            o={(round((h['x']+h['x1'])/2/12),h['r']) for h in r['old']['H']}; w={(round((h['x']+h['x1'])/2/12),h['r']) for h in H}
            old=r['old']['H']; nat=[(px(0)*0+x0+q[3]*sc,5) for q in NAT.get((k,i),())]; r['nat']=[list(q) for q in nat]
            for h in H: h['e']=0.0 if any(abs(h['x']-o_['x'])<15 and o_['r']==h['r'] for o_ in old) else .4
            r['lost']=sum(not any(abs(h['x']-o_['x'])<15 for h in H) for o_ in old if o_['e']<.3 and 20<=o_['h']<=36)
            r['bars']=[b_ for b_ in r['bars'] if not any(-30<b_[0]+3-f_[0]<14 for f_ in r['flats']) and not any(abs(b_[0]+3-q[0])<26 for q in nat)]
            n[0]+=len(H); n[1]+=len(r['old']['H']); same=len(r['old']['H'])==len(H) and all(a_['r']==b_['r'] and abs(a_['x']-b_['x'])<14 for a_,b_ in zip(sorted(r['old']['H'],key=lambda h:h['x']),sorted(H,key=lambda h:h['x']))); n[2]+=same; r['same']=bool(same); n[3]+=1
    json.dump(R,open(g,'w'),default=float); return n
if __name__=='__main__':
    from multiprocessing import Pool
    F=[f for f in sorted(glob.glob('/tmp/r3/out3/r*.json')) if not os.path.exists(out+'/'+os.path.basename(f))]; F=F[:int(sys.argv[3])] if len(sys.argv)>3 else F
    with Pool(2) as P: S=P.map(one,F,chunksize=8)
    print([s for s in S if isinstance(s,tuple)][:5]); print('model notes, old notes, lines the same, lines',np.sum([s[:4] for s in S if not isinstance(s,tuple)],0))
