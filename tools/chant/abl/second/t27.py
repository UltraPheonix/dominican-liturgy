import sys,os,pickle,re,json,glob,numpy as np,cv2,pymupdf
sys.path.insert(0,'/tmp/qc/fl'); import st50
_D={}
def DDo():
    k=os.getpid()
    if k not in _D: _D[k]=pymupdf.open('/mnt/user-data/uploads/overnight/pdfs/triduo_1927.pdf')
    return _D[k]
W0=float(os.environ.get('W27','1990'))
def img(v,p):
    n=(p-134)//2+70 if p%2==0 else (p-135)//2+70
    pg=DDo()[n-1]; z=2*W0/pg.rect.width; m=pg.get_pixmap(matrix=pymupdf.Matrix(z,z),colorspace=pymupdf.csGRAY); a=np.frombuffer(m.samples,np.uint8).reshape(m.height,m.stride)[:,:m.width]; w=m.width//2
    return (a[:,:w] if p%2==0 else a[:,w:]).copy()
st50.img=img
import al50; al50.CA='/tmp/qc/abl/cache/'
if __name__=='__main__':
    for p in map(int,sys.argv[1:]):
        a,t=st50.deskew(img(1,p)); S=st50.staves(a); print(p,a.shape,round(t,4),len(S),[(np.diff(s['ys']).tolist(),s['x0'],s['x1']) for s in S][:3])
