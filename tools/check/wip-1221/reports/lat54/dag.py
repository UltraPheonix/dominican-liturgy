import cv2,numpy as np,pymupdf,sys,json
R=[(1,380),(381,701),(702,1030),(1031,1351),(1352,1665),(1666,1978),(1979,2192)]
_d={}
def page_img(n,dpi=200):
    i=next(i for i,(x,y) in enumerate(R) if x<=n<=y)
    if i not in _d: _d[i]=pymupdf.open('/mnt/user-data/uploads/overnight/b1924/b1924_part%02d.pdf'%(i+1))
    p=_d[i][n-R[i][0]]; pm=p.get_pixmap(dpi=dpi,colorspace=pymupdf.csGRAY)
    return np.frombuffer(pm.samples,dtype=np.uint8).reshape(pm.height,pm.width)
if __name__=='__main__':
    im=page_img(152)
    t=im[1138:1178,1408:1432]; cv2.imwrite('tpl.png',t); print(t.shape)
    cv2.imwrite('tplbig.png',cv2.resize(t,None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC))
