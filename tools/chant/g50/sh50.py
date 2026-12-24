"""sh50.py: strips of the hard places, with our notes written over the printed ones (red = B, with the state read)"""
from cf50 import *
def strip(r,o,n,ex=None,syl=None):
    im=cv2.cvtColor(r['S'][n][2]['img'],cv2.COLOR_GRAY2BGR); st={a[0]:a for a in o}
    b=r['b']; g=-1
    for t in r['T']:
        if t[0]!='n': continue
        g+=1; j=r['R'][g]
        if j is None or r['D'][j][0]!=n: continue
        x,k=r['D'][j][1:3]; isB=g in st; lab=chr(97+k)+((st[g][3] or '?') if isB else '')
        cv2.putText(im,lab,(int(x)-8,92 if g%2 else 76),cv2.FONT_HERSHEY_SIMPLEX,.55,(0,0,220) if isB else (150,90,0),2 if isB else 1)
    for s in ex or []: cv2.rectangle(im,(int(s[0])-22,int(230-20*(s[1]-3))-26),(int(s[0])+22,int(230-20*(s[1]-3))+26),(0,150,0),2)
    return im
def miss(r,o):
    """B-notes with no place: the staves between their neighbours"""
    out=[]
    for a in o:
        if a[3] is None:
            g=a[0]; L=[r['D'][r['R'][q]] for q in range(max(0,g-6),min(len(r['R']),g+7)) if r['R'][q] is not None]
            t=[z for z in r['T'] if z[0]=='n'][g]; ctx=r['b'][max(0,t[2]-45):t[2]+25].replace('\n',' ')
            out.append((g,sorted({l[0] for l in L}),ctx))
    return out
if __name__=='__main__':
    T=pickle.load(open('tp50.pkl','rb')); M=pagemap(); P=json.load(open('g50_pages.json')); out=[]; k=0
    fs=sys.argv[2:]; I=[]
    for f in fs:
        f='gabc/%s.gabc'%f; r,o,pic,bad,ex,st=full(f,M,P,T); need=set()
        for n,sg in ex: need.add(n)
        for a in o:
            if a[3]!=None and False: pass
        R=pickle.load(open('cf50.pkl','rb'))[f]
        for h in R['hard']:
            if h[0] in('file sign, page otherwise','other sign'): 
                j=r['R'][o[h[1]][0]]
                if j is not None: need.add(r['D'][j][0])
        for g,ns,ctx in miss(r,o): need.update(ns); print(f[5:-5],'unread',g,ns,ctx)
        for b in bad:
            if b[0]!='no place' and any(h[0].startswith(('file','other')) for h in R['hard']): print(f[5:-5],b[0],r['b'][max(0,b[1][3]-40):b[1][3]+25].replace('\n',' '))
        for n in sorted(need):
            im=strip(r,o,n,pic.get(n)); cv2.putText(im,'%s  staff %d  pdf %s'%(f[5:-5],n,r['S'][n][0]),(1250,70),cv2.FONT_HERSHEY_SIMPLEX,.6,(0,0,0),1); I.append(im[60:330])
    w=1990; J=np.vstack([np.vstack([i,np.full((6,i.shape[1],3),90,np.uint8)]) for i in I]); J=cv2.resize(J,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA); cv2.imwrite(sys.argv[1],J); print(J.shape)
