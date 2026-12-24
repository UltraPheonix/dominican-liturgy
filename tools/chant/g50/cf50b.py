from de50 import *
sys.path.insert(0,'/tmp/wt-push2/tools/chant'); import flats_write as fw
def full(f,M,P,T):
    r=best(f,M,P); o,pic,bad,ex=decide(r,T); s=open(W+f,encoding='utf-8').read(); b=s.partition('%%')[2] or s; st=fw.states(b); return r,o,pic,bad,ex,st
if __name__=='__main__':
    T=pickle.load(open('tp50.pkl','rb')); M=pagemap(); P=json.load(open('g50_pages2.json')); c=collections.Counter(); H=[]; res={}
    for f in sorted(P):
        if tuple(P[f]) not in M and f not in OV: continue
        r,o,pic,bad,ex,st=full(f,M,P,T)
        if len(st)!=len(o) or any(chr(97+a[2])!=b[1] for a,b in zip(o,st)): print('order differs',f,len(st),len(o)); continue
        # explicit signs of the file against the page: the B that the sign first touches
        hard=set()
        for b in bad:
            if b[0]=='not on page':
                # the next B of that letter: does the page say the same by the line?
                pos=b[1][3]; nx=[i for i,a in enumerate(o) if a[1]>pos and a[2]==b[1][1]]
                if nx and o[nx[0]][3]!=b[1][2]: hard.add(('file sign, page otherwise',nx[0]))
            elif b[0]=='other sign on page':
                pos=b[1][3]; nx=[i for i,a in enumerate(o) if a[1]>pos and a[2]==b[1][1]]
                if nx: hard.add(('other sign',nx[0]))
        for i,a in enumerate(o):
            if a[3] is None: hard.add(('unread',i))
        for n,sg in ex: hard.add(('extra on page',(n,int(sg[0]),sg[1],sg[2],round(sg[3],2))))
        w=[a[3] for a in o]; d=[(i,st[i][2],w[i]) for i in range(len(w)) if w[i] and w[i]!=st[i][2]]
        c['B']+=len(w); c['changed']+=len(d); c['->x']+=sum(1 for q in d if q[2]=='x'); c['->y']+=sum(1 for q in d if q[2]=='y'); c['files changed']+=bool(d); c['files hard']+=bool(hard)
        for h in hard: c[h[0]]+=1
        res[f]=dict(w=w,hard=sorted(hard,key=str),d=d,q=r['q'],syl=[s[0] for s in st])
    print(c); pickle.dump(res,open('cf50_2.pkl','wb'))
    print('changed to natural:'); 
    for f,v in res.items():
        y=[q for q in v['d'] if q[2]=='y']
        if y: print(f[5:-5],round(v['q'],2),len(y),y[:6])
