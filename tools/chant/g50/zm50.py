from un50 import *
M=pagemap(); P=json.load(open('g50_pages.json')); I=[]
def z(f,frag,w=640):
    f='gabc/%s.gabc'%f; r=best(f,M,P); b=r['b']; at=b.find(frag)
    if at<0: print('no',f,frag,'|',re.sub(r'\s+',' ',b)[:0]); q=re.escape(frag[:6]); print([b[m.start():m.start()+40] for m in re.finditer(q,b)][:4]); return
    T=[t for t in r['T'] if t[0]=='n']; R=r['R']; D=r['D']
    g=[i for i,t in enumerate(T) if at<=t[2]<at+len(frag)]; m=[i for i in g if R[i] is not None] or [i for i in range(max(0,g[0]-3),min(len(R),g[-1]+4)) if R[i] is not None]
    n=collections.Counter(D[R[i]][0] for i in m).most_common(1)[0][0]; xs=[D[R[i]][1] for i in m if D[R[i]][0]==n]; c=int((min(xs)+max(xs))/2)
    im=cv2.cvtColor(r['S'][n][2]['img'],cv2.COLOR_GRAY2BGR)
    for i in range(len(T)):
        if R[i] is not None and D[R[i]][0]==n: cv2.putText(im,chr(97+T[i][1]),(int(D[R[i]][1])-7,66 if i%2 else 46),cv2.FONT_HERSHEY_SIMPLEX,.65,(150,90,0),2)
    c0=max(0,min(im.shape[1]-w,c-w//2)); cr=im[:310,c0:c0+w].copy(); cv2.rectangle(cr,(0,0),(w,26),(255,255,255),-1); cv2.putText(cr,'%s  %s   (%s)'%(f[5:-5][-16:],frag[:46],r['S'][n][0]),(4,18),cv2.FONT_HERSHEY_SIMPLEX,.5,(0,0,200),1); I.append(cr)
if __name__=='__main__':
    for a in sys.argv[2:]: z(*a.split('@',1))
    c=3; B=I+[np.full_like(I[0],255)]*((-len(I))%c); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(B[i:i+c]) for i in range(0,len(B),c)])); print(len(I))
