"""pr.py: the staves of the Processionaria of 1913 (v=13) and 1930 (v=30); p = page of the PDF"""
import sys,os,pickle,re,json,glob,numpy as np,cv2,pymupdf
sys.path.insert(0,'/tmp/qc/fl'); import st50
FN={13:glob.glob('/mnt/user-data/uploads/overnight/pdfs/1913*')[0],30:glob.glob('/mnt/user-data/uploads/overnight/pdfs/1930*')[0]}
WD={13:float(os.environ.get('W13','2190')),30:float(os.environ.get('W30','2200'))}; _D={}
def half(D,p):   # 1930: p = the printed page; two printed pages on a scan
    pg=D[(p-p%2+26)//2-1]; z=2*WD[30]/pg.rect.width; m=pg.get_pixmap(matrix=pymupdf.Matrix(z,z),colorspace=pymupdf.csGRAY); a=np.frombuffer(m.samples,np.uint8).reshape(m.height,m.stride)[:,:m.width]; w=m.width//2
    return (a[:,:w+30] if p%2==0 else a[:,w-30:]).copy()
def img(v,p):
    k=(os.getpid(),v)
    if k not in _D: _D[k]=pymupdf.open(FN[v])
    if v==30: return half(_D[k],p)
    pg=_D[k][p-1]; z=WD[v]/pg.rect.width; m=pg.get_pixmap(matrix=pymupdf.Matrix(z,z),colorspace=pymupdf.csGRAY); return np.frombuffer(m.samples,np.uint8).reshape(m.height,m.stride)[:,:m.width].copy()
st50.img=img
import al50; al50.CA='/tmp/qc/bur/cache/'
