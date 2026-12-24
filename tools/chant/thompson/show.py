"""th.py OUT W id ... : the pieces on Fr Thompson's own pages (PDF), from the first to the last words; pages of several systems"""
import sys,re,json,unicodedata,pymupdf,os,pickle
from PIL import Image,ImageDraw
nf=lambda s: re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('j','i')) if not unicodedata.combining(c)))
D={v:pymupdf.open('/tmp/qc/noc/%s.pdf'%v) for v in ('a1','a2a','a2b','a3','a4')}
PK='/tmp/qc/w50/th_rows.pkl'
if os.path.exists(PK): ROW=pickle.load(open(PK,'rb'))
else:
    ROW={}
    for v,d in D.items():
        for n,p in enumerate(d):
            R={}; M=p.rotation_matrix
            for b in p.get_text('dict')['blocks']:
                for l in b.get('lines',[]):
                    for s in l['spans']:
                        if not s['font'].startswith('Times'): continue
                        o_=pymupdf.Point(s['origin'])*M; bx=pymupdf.Rect(s['bbox'])*M; bx.normalize(); y=round(o_.y); sd=0 if bx.x0<p.rect.width/2 else 1; k=next((q for q in R if q[0]==sd and abs(q[1]-y)<3),(sd,y)); R.setdefault(k,[]).append((bx.x0,s['text'],s['size']))
            ROW[v,n+1]=[(y[1],''.join(t for _,t,_ in sorted(R[y])),min(x for x,_,_ in R[y]),y[0]) for y in sorted(R)]
    pickle.dump(ROW,open(PK,'wb'))
def words(i):
    s=open('/tmp/wt-push2/data/chant/op/%s.gabc'%i,encoding='utf-8').read().split('%%')[-1]; s=re.sub(r"<sp>.?(ae|æ).?</sp>",'æ',s); s=re.sub(r"<sp>.?(oe|œ).?</sp>",'œ',s); s=re.sub(r'<[^>]*>[^<]*</[^>]*>|\([^)]*\)','',s); return nf(s)
def find(i):
    v='a'+re.match(r'Ta(\w+?)-',i)[1]; w=words(i); out=[]
    for (a,n),R in ROW.items():
        if a!=v: continue
        T='';at=[]
        for y,t,x,_ in R: at.append(len(T)); T+=nf(t)
        p=T.find(w[1:19])
        while p>=0:
            j=max(m for m in range(len(at)) if at[m]<=p); e=len(w)+p; k=max(m for m in range(len(at)) if at[m]<e)
            hy=sum('-' in R[m][1] for m in range(j,k+1)); 
            # how much of the piece follows really
            import difflib
            q=difflib.SequenceMatcher(None,T[p:p+len(w)],w[1:],autojunk=False).ratio(); out.append((round(q,2),hy,n,j,k)); p=T.find(w[1:19],p+1)
    out.sort(key=lambda o:(-round(o[0],1),-o[1])); return v,out
def crop(i,dpi=170):
    v,o=find(i)
    if not o: return None
    q,hy,n,j,k=o[0]; R=ROW[v,n]; p=D[v][n-1]; y0=R[j][0]-47; y1=max(R[k][0],R[j][0])+6; w2=p.rect.width/2 if p.rect.width>p.rect.height else p.rect.width; sd=R[j][3]
    x=p.get_pixmap(dpi=dpi,colorspace=pymupdf.csGRAY,clip=pymupdf.Rect(sd*w2+(8 if sd==0 else 0),max(0,y0),min(p.rect.width,sd*w2+w2+4),min(p.rect.height,y1))); im=Image.frombytes('L',(x.width,x.height),x.samples); ImageDraw.Draw(im).text((2,2),'%s p%d %.2f'%(i,n,q),fill=0); return im
if __name__=='__main__':
    W=int(sys.argv[2]); I=[]
    for i in sys.argv[3:]:
        c=crop(i)
        if c is None: print('not found',i); continue
        I.append(c.resize((W,int(c.height*W/c.width))))
    cols=int(os.environ.get("COLS","2")); h=sum(c.height+6 for c in I)/cols; C=[[]];t=0
    for c in I:
        if t>=h and len(C)<cols: C.append([]);t=0
        C[-1].append(c);t+=c.height+6
    o=Image.new('L',(cols*(W+8),max(sum(c.height+6 for c in q) for q in C)),128)
    for a,q in enumerate(C):
        y=0
        for c in q: o.paste(c,(a*(W+8),y)); y+=c.height+6
    o.save(sys.argv[1]); print(o.size)
