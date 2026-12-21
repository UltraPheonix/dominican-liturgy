import cv2,numpy as np,json,dag,pickle,sys
tpl=cv2.imread('tpl.png',0)
def detect(p,scales=(0.5,0.6,0.7,0.8,0.9,1.0,1.15,1.3),thr=0.78):
    im=dag.page_img(p); best=[]
    for s in scales:
        t=cv2.resize(tpl,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
        if t.shape[0]<8: continue
        r=cv2.matchTemplate(im,t,cv2.TM_CCOEFF_NORMED)
        ys,xs=np.where(r>thr)
        for y,x in zip(ys,xs): best.append((float(r[y,x]),int(x),int(y),s))
    best.sort(reverse=True); pts=[]
    for sc,x,y,s in best:
        if all(abs(x-a)>20 or abs(y-b)>20 for _,a,b,_ in pts): pts.append((sc,x,y,s))
    return pts,im.shape
if __name__=='__main__':
    for p in (82,92,152,99):
        pts,sh=detect(p); print(p,sh,len(pts),[(round(a,2),b,c,d) for a,b,c,d in pts][:8])
