from al50 import *
FIX={'gabc/5072.gabc':(446,'',4),'gabc/5102.gabc':(503,'',4)}
OV={'gabc/op-g50-o-patriarcha-al.gabc':(2,195),'gabc/op-g50-quasi-stella-fr-gr.gabc':(2,195),'gabc/op-g50-sanctitatis-se.gabc':(2,196),'gabc/op-g50-angeli-co.gabc':(2,214),'gabc/5877.gabc':(1,375),'gabc/op-g50-circumduxit-co.gabc':(2,193),'gabc/op-g50-magnificat-of.gabc':(2,192),'gabc/4292.gabc':(2,194),'gabc/op-g50-ego-autem-oliva-in.gabc':(2,178),'gabc/7303.gabc':(2,364,1),'gabc/7321.gabc':(2,374,1),'gabc/7309.gabc':(2,367,2),'gabc/7324.gabc':(2,374,2),'gabc/7979.gabc':(2,374,2)}
def best(f,M,P):
    k=tuple(P[f])
    if f in OV: return run(W+f,k,{k:OV[f][:2]},span=OV[f][2] if len(OV[f])>2 else 6)
    if k not in M: return None
    r=run(W+f,k,M)
    if r['q']<.965:
        v,p=M[k]; p-=3
        if p<1: v,p=max(1,v-1),max(1,421+p) if v==2 else 1
        r2=run(W+f,k,{k:(v,p)},span=9)
        if r2['q']>r['q']+.004: r=r2
    return r
def crops(r):
    """(kind, crop) of every sign the file has, left of the note it stands before"""
    T=r['T']; g=0; out=[]
    for i,t in enumerate(T):
        if t[0]=='n': g+=1
        elif t[0]=='s' and t[2] in 'xy' and g<len(r['R']) and r['R'][g] is not None:
            n,x,k,_=r['D'][r['R'][g]]; q,si,s=r['S'][n]; y=230-20*(t[1]-3); im=s['img']; x=int(x); 
            if y-34<0 or x-70<0: continue
            out.append((t[2],im[y-34:y+34,x-70:x+14],n))
    return out
if __name__=='__main__':
    M=pagemap(); P=json.load(open('g50_pages.json')); A={'x':[],'y':[]}
    for f in sorted(P)[:140]:
        r=best(f,M,P)
        if r and r['q']>.97:
            for k,c,_ in crops(r): A[k].append(c)
    print({k:len(v) for k,v in A.items()})
    for k in 'xy':
        L=[c for c in A[k] if c.shape==(68,84)][:120]; rows=[np.hstack(L[i:i+20]) for i in range(0,len(L)//20*20,20)]; cv2.imwrite('/tmp/qc/r/sg_%s.png'%k,np.vstack(rows))
