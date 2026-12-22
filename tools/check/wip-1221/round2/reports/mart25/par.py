from flags import *
def linefo(k,i,VM,vt):
    """is site word i first of its line (ignoring handwriting numbering) and its indentation"""
    if i not in VM: return None
    w=vt[VM[i]][1]; n,s,li,y=w[1],w[2],w[3],w[4]
    first=min(w2[1][5] for w2 in vt if w2[1][1:4]==(n,s,li))
    L=[l for l in vis(n,s)]; near=[l[1] for l in L if abs(l[0]-y)<260 and len(l[3])>40]; near.sort(); base=near[len(near)//4] if near else 0
    return w[5]-first, round(w[5]-base), n,s
def parcheck(k):
    st,vt,VM,vo=vdiff(k); out=[]
    for i in range(1,len(st)):
        sb=st[i][1]!=st[i-1][1]; r=linefo(k,i,VM,vt)
        if sb:
            if r is None or r[0]>60 or not 12<r[1]<110: out.append((k,i,'site break',r,st[i-1][0]+' | '+' '.join(x[0] for x in st[i:i+3])))
        elif r and r[0]<5 and 22<r[1]<80 and re.search(r'[.»]$',st[i-1][0]) and vt[VM[i]][1][7]>0 and st[i][0][0].isupper():
            out.append((k,i,'indent',r,st[i-1][0]+' | '+' '.join(x[0] for x in st[i:i+3])))
    return out
if __name__=='__main__':
    ALLK=sorted(T,key=lambda k:(k<'12-23',k)); a,b=sys.argv[1:3]
    n=0
    for k in ALLK[ALLK.index(a):ALLK.index(b)+1]:
        for x in parcheck(k): print(*x); n+=1
    print(n)
