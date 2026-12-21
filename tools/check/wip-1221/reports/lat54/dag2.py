import cv2,numpy as np,json,dag,pickle,sys
tpl=cv2.imread('tpl.png',0)
ps=json.load(open('/tmp/wt-qc/tools/office/b24/psalms24.json'))
pages=sorted({p for v in ps.values() for p in v['pages']})
print(len(pages),pages[:3],pages[-3:])
res={}
for p in pages:
    im=dag.page_img(p)
    r=cv2.matchTemplate(im,tpl,cv2.TM_CCOEFF_NORMED)
    ys,xs=np.where(r>0.55)
    # non-max suppression
    pts=[]
    for y,x in sorted(zip(ys,xs),key=lambda t:-r[t[0],t[1]]):
        if all(abs(x-a)>15 or abs(y-b)>15 for a,b,_ in pts): pts.append((int(x),int(y),float(r[y,x])))
    res[p]=pts
    dag._d.clear() if len(dag._d)>1 else None
pickle.dump(res,open('dag_res.pkl','wb'))
print({p:len(v) for p,v in list(res.items())[:30]})
