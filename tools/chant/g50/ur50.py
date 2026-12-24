from cf50 import *
T=pickle.load(open('tp50.pkl','rb')); M=pagemap(); P=json.load(open('g50_pages2.json')); R=pickle.load(open('cf50_2.pkl','rb')); I=[]
def pic_(f,n,x,cap,kb):
    im=cv2.cvtColor(RR['S'][n][2]['img'],cv2.COLOR_GRAY2BGR)[40:300]; y=230-20*(kb-3)-40; cv2.circle(im,(int(x),y),22,(0,0,255),3); cv2.putText(im,cap,(900,18),cv2.FONT_HERSHEY_SIMPLEX,.6,(200,0,0),2); I.append(im[:, 80:1900])
for f,v in R.items():
    if any(h[0]=='unread' for h in v['hard']) or v['d']:
        RR,o,pic,bad,ex,st=full(f,M,P,T)
        for i,a in enumerate(o):
            if a[3] is None:
                g=a[0]; q=[u for u in range(g-1,-1,-1) if RR['R'][u] is not None]; w=[u for u in range(g+1,len(RR['R'])) if RR['R'][u] is not None]
                n,x=RR['D'][RR['R'][(q or w)[0]]][:2]; L=[s for s in pic.get(n,[]) if s[1]==a[2] and s[0]<x+34]; s=L[-1][2] if L else 'y'
                if s!=st[i][2]: print('unread',f[5:-5],i,'file',st[i][2],'line',s,RR['b'][max(0,a[1]-30):a[1]+12]); pic_(f,n,x,'%s unread %d file %s line %s'%(f[5:-5],i,st[i][2],s),a[2])
            elif a[3]!=st[i][2]:
                n,x=RR['D'][RR['R'][a[0]]][:2]; print('change',f[5:-5],i,st[i][2],'>',a[3],RR['b'][max(0,a[1]-30):a[1]+12]); pic_(f,n,x,'%s %d file %s page %s'%(f[5:-5],i,st[i][2],a[3]),a[2])
if I: J=np.vstack(I); cv2.imwrite('/tmp/qc/r/g1.png',cv2.resize(J,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA)); print(len(I))
