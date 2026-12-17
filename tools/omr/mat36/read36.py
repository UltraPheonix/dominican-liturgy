"""read36.py: the chant of the Matutinum O.P. 1936 (clean type): heads, bars, flats, words of each staff.  line(p,s,k) -> dict"""
import sys, re, subprocess, os, json, hashlib, unicodedata
from heads import *
def comps(C):
    lab,n=nd.label(C,np.ones((3,3))); return lab,nd.find_objects(lab)
TF=None
def flat_at(C):
    """the flat by its shape (cut from p. 4 of the book): normalised likeness"""
    global TF
    if TF is None:
        B,_=half(5,0); S=staves(B)[3]; K,a=clean(B,S); y=int(yl(S,0,456))-a; t=K[y+3:y+31,452:471]; TF=nd.gaussian_filter(t.astype(float),1.0); np.save('/tmp/omr36/tf.npy',t)
    G=nd.gaussian_filter(C.astype(float),1.0); t=TF-TF.mean(); n=np.sqrt((t**2).sum()); from scipy.signal import fftconvolve as fc
    num=fc(G,t[::-1,::-1],'same'); one=np.ones_like(t); m=fc(G,one,'same')/t.size; v=fc(G*G,one,'same')-t.size*m*m; R=num/(n*np.sqrt(np.maximum(v,1e-3)))
    out=[]; R2=R.copy()
    while len(out)<12:
        y,x=np.unravel_index(R2.argmax(),R2.shape)
        if R2[y,x]<.72: break
        out.append((x,y,round(float(R2[y,x]),2))); R2[max(0,y-20):y+20,max(0,x-16):x+16]=0
    return out
def line(B,S,nxt=None,dbg=False):
    sp=S['sp']; C,a=clean(B,S); O,b=blobs(C,max(0,int(min(S['ys'])-a-sp*1.1)),int(min(S['ys'])-a+3*sp+sp*.5)); lab,ob=comps(C); H=[]; yb=lambda x:yl(S,3,x)-a
    lo_,hi_=max(0,int(min(S['ys'])-a-sp*1.1)),int(min(S['ys'])-a+3*sp+sp*.5); C3=C.copy(); C3[lo_:hi_]=nd.binary_closing(C[lo_:hi_],np.ones((3,3)),iterations=2); O3,b3=blobs(C3,lo_,hi_)      # a head full of white specks
    for q in b3:
        if lo_<(q[2]+q[3])/2<hi_ and 11<=q[1]-q[0]<=19 and 11<=q[3]-q[2]<=21 and not any(q[0]-3<z[1] and z[0]<q[1]+3 and q[2]-3<z[3] and z[2]<q[3]+3 for z in b): b.append(q)
    b.sort()
    for x0,x1,y0,y1,ar in b:
        xc=(x0+x1)/2; pos=(yb(xc)-(y0+y1)/2)/(sp/2)
        if pos<-4.6 or pos>9.4 or x0<120: continue
        big=lab[(y0+y1)//2,(x0+x1)//2]
        if big and ob[big-1][1].stop-ob[big-1][1].start>44 and ob[big-1][0].stop-ob[big-1][0].start>62: continue                      # the great initial letter
        w,h=x1-x0,y1-y0
        # lyrics below the staff: a blob there belongs to a big or many-holed component; heads stand within reach of the staff
        if w>=23:                                                            # an oblique stroke: two notes
            m=O[y0:y1,x0:x1]; l=np.where(m[:,:5].any(1))[0].mean()+y0; r=np.where(m[:,-5:].any(1))[0].mean()+y0
            H.append({'x':x0,'x1':x0+14,'p':(yb(x0)-l)/(sp/2),'k':'o1','a':ar}); H.append({'x':x1-14,'x1':x1,'p':(yb(x1)-r)/(sp/2),'k':'o2','a':ar}); continue
        n=max(1,int(round(h/ (sp*.62)))) if h>24 else 1
        for q in range(n):                                                   # heads touching one above the other
            yy0=y0+h*q/n; yy1=y0+h*(q+1)/n; pc=(yb(xc)-(yy0+yy1)/2)/(sp/2)
            # square or lozenge: how wide the black is near the top and bottom of the head, against its middle
            cy=int((yy0+yy1)/2); Wm=C[cy-1:cy+2,max(0,x0-6):x1+6].any(0).sum(); t=C[max(0,cy-8):max(0,cy-8)+2,max(0,x0-3):x1+3].any(0).sum(); u=C[cy+7:cy+9,max(0,x0-3):x1+3].any(0).sum()
            H.append({'x':x0,'x1':x1,'p':pc,'k':'d' if min(t,u)<=.62*Wm and w<=15 else 's','a':ar,'t':(int(t),int(u),int(Wm))})
    bars=[]; flats=[]
    top,bot=yl(S,0,0)-a,0
    for i,sl in enumerate(ob,1):
        y0,y1,x0,x1=sl[0].start,sl[0].stop,sl[1].start,sl[1].stop; w,h=x1-x0,y1-y0; xc=(x0+x1)/2; t=yl(S,0,xc)-a; u=yl(S,3,xc)-a
        if x0<S['x0']-8 or x0>S['x1']+14: continue
        if w<=7 and h>6 and y0<u-4 and y1>t+4 and y1<u+sp*1.2 and y0>t-sp*1.2:
            if any(q['x']-4<=xc<=q['x1']+4 for q in H): continue               # a stem
            bars.append([x0,y0,y1])
    for x,y,v in flat_at(C):
        pos=(yb(x)-(y+1))/(sp/2)
        if -1<pos<8 and 120<x<S['x1']+6: flats.append([int(x)-9,int(x)+9,round(float(pos),2),v])
    M=[]                                                                      # a bar broken by the lines is one bar
    for x0,y0,y1 in sorted(bars):
        z=next((m for m in M if abs(m[0]-x0)<=4),None)
        if z: z[1]=min(z[1],y0); z[2]=max(z[2],y1)
        else: M.append([x0,y0,y1])
    bars=[[x0,':' if y1-y0>2.5*sp else ';' if y1-y0>1.2*sp else ',',round((y1-y0)/sp,2)] for x0,y0,y1 in M if y1-y0>.75*sp]
    H=[q for q in H if not any(f[0]-2<=q['x']<=f[1] and q['a']<200 for f in flats)]
    # the clef: two heads one above the other at the left end
    L=sorted([q for q in H if q['x']<min(q_['x'] for q_ in H)+90],key=lambda q:q['x']) if H else []; clef=None
    for i in range(len(L)):
        for j in range(len(L)):
            d=L[i]['p']-L[j]['p']
            if 1.6<d<2.5 and abs(L[i]['x']-L[j]['x'])<=5 and L[i]['x']<=L[0]['x']+26:
                ln=(L[i]['p']+L[j]['p'])/2; f=any(q is not L[i] and q is not L[j] and q['x']<L[i]['x']-6 for q in L)
                clef=('f' if f else 'c',int(round(ln/2))+1,L[i]['x']); break
        if clef: break
    if clef: H=[q for q in H if q['x']>clef[2]+8]
    H=[q for q in H if q['x']<S['x1']+8]
    if H and H[-1]['x']>S['x1']-60:                                          # the custos: a small head with a long stem at the end of the line
        m=max(q['x'] for q in H); z=[q for q in H if q['x']==m]
        if len(z)==1 and z[0]['a']<175 and (z[0]['x1']-z[0]['x']<=12): H.remove(z[0])
    for q in H: q['r']=int(round(q['p'])); q['e']=round(abs(q['p']-q['r']),2)
    return {'clef':clef,'H':sorted(H,key=lambda q:(q['x'])),'bars':sorted(bars),'flats':flats,'a':a,'sp':sp}
def words(B,S,nxt):
    """the lyric line under the staff, read by Tesseract: [(x0,x1,text)]"""
    h,w=B.shape; xm=w//2; y0=int(min(S['ys'])+3*S['sp']+S['sp']*.55); y1=int((nxt or max(S['ys'])+200)); y1=min(y1,int(max(S['ys'])+5.55*S['sp']))
    I=np.where(B[y0:y1],0,255).astype('uint8'); key=hashlib.sha1(I.tobytes()).hexdigest()[:14]; f='/tmp/omr36/w_'+key
    if not os.path.exists(f+'.tsv'):
        # the notes under the staff are wiped: every component touching a head's row above the text
        Image.fromarray(np.pad(I,20,constant_values=255)).save(f+'.png'); subprocess.run('TESSDATA_PREFIX=/tmp/tessdata tesseract %s.png %s -l lat --psm 6 tsv'%(f,f),shell=True,capture_output=True)
    R=[]
    for l in open(f+'.tsv').read().split('\n')[1:]:
        c=l.split('\t')
        if len(c)>11 and c[11].strip(): R.append((int(c[6])-20,int(c[6])-20+int(c[8]),c[11],int(c[7]),int(c[9])))
    return R
if __name__=='__main__':
    p,s=map(int,sys.argv[1:3]); B,_=half(p,s); SS=staves(B)
    for k,S in enumerate(SS):
        if len(sys.argv)>3 and k!=int(sys.argv[3]): continue
        r=line(B,S); print(k,r['clef'],'flats',r['flats'],'bars',r['bars']); print('  ',' '.join('%d:%s%d%s'%(q['x'],q['k'],q['r'],'!' if q['e']>.28 else '') for q in r['H'])); print('  ',' '.join(w[2] for w in words(B,S,None)))
