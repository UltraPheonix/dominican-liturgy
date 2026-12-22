from flags import *
def vf(k):
    st,vt,VM,vo=vdiff(k); out=[]
    def pos(i):
        for d_ in range(0,12):
            for j in (i-d_,i+d_):
                if j in VM: return vt[VM[j]],(i-j)
        return None,0
    for i1,i2,a,b,j in vo:
        if not a or b in('~',''): continue
        if i2-i1>1 or ' ' in b: continue
        if a.strip('⟪⟫')==b: continue
        w,off=pos(i1); out.append(dict(a=a,v=b,i1=i1,i2=i2,k=k,w=w,off=off,ctx=' '.join(x[0] for x in st[max(0,i1-3):i2+3])))
    return out
if __name__=='__main__':
    import collections
    A=[f for k in T for f in vf(k)]; print(len(A))
    same=[f for f in A if nfd(f['a'])==nfd(f['v'])]; print('accent only',len(same)); 
    p=[f for f in A if key(f['a'])==key(f['v']) and f not in same]; print('punct/case',len(p))
    for f in A[200:260]: print(f['k'],f['a'],'|',f['v'],end=' ; ')
