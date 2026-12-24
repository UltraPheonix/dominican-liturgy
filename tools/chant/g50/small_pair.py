"""every pair of notes of one neume: is the second small on the page?"""
import sys; sys.path[:0]=['/tmp/qc/lq','/tmp/qc/fl']; from al50 import *; import pickle,collections
def runs(im,k,a,z):
    y=230-20*(k-3); b=im<140; best={}
    for yy in range(y-5,y+6):
        if not 0<=yy<im.shape[0]: continue
        row=b[yy]; x=max(0,int(a))
        while x<min(len(row),z):
            if row[x]:
                s=x
                while s>0 and row[s-1]: s-=1
                e=x
                while e<len(row)-1 and row[e+1]: e+=1
                if e-s+1<70: best.setdefault(yy,[]).append((s,e)); 
                x=e+1
            else: x+=1
    return best
def blob(im,k,a,z):
    """the blob centred on the row of k with its centre in a..z: (width, centre); lines of the staff left out"""
    R=runs(im,k,a,z); C=collections.defaultdict(list)
    for yy,L in R.items():
        for s,e in L:
            c=(s+e)/2
            if a<=c<=z and e-s+1>=6: C[round(c/6)].append((e-s+1,c))
    if not C: return None
    # neighbouring bins together
    k0=max(C,key=lambda q:len(C[q])+len(C.get(q+1,[]))); L=C[k0]+C.get(k0+1,[])
    if len(L)<5: return None
    return float(np.median([w for w,_ in L])),float(np.median([c for _,c in L])),len(L)
def one(a):
    f,pg,M=a; nn=len(re.findall('[a-m]',re.sub(r'\)[^(]*\(','',open(W+f,encoding='utf-8').read().partition('%%')[2]),re.I))
    try: r=run(W+f,tuple(pg),M,3 if nn<420 else 4+nn//160)
    except Exception as e: return f,None,[]
    R=r['R']; D=r['D']; b=r['b']; T=[t for t in r['T'] if t[0]=='n']; o=[]
    for i in range(1,len(T)):
        p,t=T[i-1],T[i]; mid=b[p[2]+1:t[2]]
        if mid not in ('','!') or R[i-1] is None or b[t[2]].isupper(): continue
        if t[1]==p[1]: continue
        last=b[t[2]+1:t[2]+2]
        # the second note must end its neume or stand before / 
        if re.match(r'[a-m]',last or ' ',re.I): continue
        d=D[R[i-1]]; im=r['S'][d[0]][2]['img']; q=blob(im,t[1],d[1]-7,d[1]+27)
        o.append((i,chr(97+p[1])+b[t[2]],last if last in '~<>' else '',q,d[0],d[1],t[2],R[i] is not None and (D[R[i]][0]==d[0]) and D[R[i]][1]-d[1]))
    return f,r['q'],o
if __name__=='__main__':
    from multiprocessing import Pool
    M=pagemap(); P=json.load(open('/tmp/qc/fl/g50_pages.json')); P.update(json.load(open('/tmp/qc/fl/g50_pages2.json'))); L=[(f,p,M) for f,p in sorted(P.items()) if tuple(p) in M and os.path.exists(W+f)]
    with Pool(3) as po: A=po.map(one,L,chunksize=8)
    pickle.dump(A,open('/tmp/qc/lq/pair.pkl','wb')); h=collections.defaultdict(collections.Counter)
    for f,q,o in A:
        if not q or q<.9: continue
        for x in o:
            dn='down' if x[1][1]<x[1][0] else 'up'; h[('small ' if x[2]=='~' else x[2] or 'full ')+dn][int(x[3][0]) if x[3] else -1]+=1
    for k in h: print(k,sum(h[k].values()),sorted(h[k].items())[:44])
