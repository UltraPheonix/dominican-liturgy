"""the voices: every C, S and cross of ours has its red mark on the page of the Missal at the same word, and no red mark of the page is without one of ours"""
import sys,re,pymupdf,numpy as np,collections,pickle,os
sys.path.insert(0,'/tmp/qc/hw'); from plat import *
D_=pymupdf.open('/home/claude/dl/missal/M39.pdf')
PG={'mt':(104,105,106,107),'mc':(108,109,110,111),'lc':(111,112,113,114),'jo':(118,119,120)}
Z=4
def reds(pn):
    p=D_[pn-1]; m=p.get_pixmap(matrix=pymupdf.Matrix(Z,Z)); a=np.frombuffer(m.samples,np.uint8).reshape(m.height,m.width,m.n)[:,:,:3].astype(int)
    r=(a[:,:,0]-np.maximum(a[:,:,1],a[:,:,2])>45)&(a[:,:,0]>90)
    import cv2; k=cv2.dilate(r.astype(np.uint8),np.ones((3,3))); n,l,s,c=cv2.connectedComponentsWithStats(k); out=[]
    for i in range(1,n):
        x,y,w,h,A=s[i]
        if 18<=h<=60 and 10<=w<=60: out.append(((x+w/2)/Z,(y+h/2)/Z,w/Z,h/Z,A/(w*h)))
    return out
def words(pn): return [w for w in D_[pn-1].get_text('words')]
if __name__=='__main__':
    for c in PG:
        # the page's words in reading order (block by column), each with a red mark at its left?
        seqP=[]
        for pn in PG[c]:
            R=reds(pn); W_=words(pn); p=D_[pn-1]; wd=p.rect.width
            # four columns: cut by x of words
            xs=sorted(w[0] for w in W_); 
            lines=collections.defaultdict(list)
            for w in W_: lines[(w[5],w[6])].append(w)
            L=[]
            for k,v in lines.items():
                v.sort(key=lambda w:w[0]); L.append((min(x[0] for x in v),min(x[1] for x in v),max(x[2] for x in v),max(x[3] for x in v),v))
            for (x0,y0,x1,y1,v) in L:
                for w in v:
                    # red mark between the previous word's end and this word's start on the same line
                    cy=(w[1]+w[3])/2; h=w[3]-w[1]
                    m=[r for r in R if abs(r[1]-cy)<h*.45 and w[0]-14<r[0]<w[0]+1]
                    inside=[r for r in R if abs(r[1]-cy)<h*.45 and w[0]<=r[0]<=w[2]]
                    seqP.append((N(w[4]),w[4],pn,w[0],w[1],m,inside))
        pickle.dump(seqP,open('/tmp/qc/hw/marks_%s.pkl'%c,'wb')); print(c,len(seqP),'marks',sum(1 for x in seqP if x[5]),'inside',sum(1 for x in seqP if x[6]))
        # ours
        B=find(D[c][0]); T=[x for b in B if b['t']=='T' and b.get('pp')!='title' for x in text(b['la']).split()]
        ours=[]
        for i,x in enumerate(T):
            if x.startswith('⟦'): ours.append((x,[N(y) for y in T[i+1:i+4]],' '.join(T[max(0,i-3):i+5])))
        print('ours',collections.Counter(o[0] for o in ours))
