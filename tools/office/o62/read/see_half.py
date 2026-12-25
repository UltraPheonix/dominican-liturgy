"""half.py OUT v_p_s ...: half pages side by side"""
import sys; sys.path.insert(0,'/tmp/wt-push2/tools/office/o62/read'); import cols,pymupdf
from PIL import Image
D={}; I=[]
for a in sys.argv[2:]:
    v,p,s=a.split('_'); v={'p':'prior','a':'altera'}.get(v,v); D.setdefault(v,pymupdf.open(cols.BK%v)); i=cols.page(D[v],int(p),int(s)); I.append(i.resize((620,int(i.height*620/i.width)),Image.LANCZOS))
n=3; R=[I[k:k+n] for k in range(0,len(I),n)]; c=Image.new('RGB',(620*min(n,len(I)),sum(max(i.height for i in r) for r in R)),'white'); y=0
for r in R:
    for k,i in enumerate(r): c.paste(i,(620*k,y))
    y+=max(i.height for i in r)
c.save(sys.argv[1]); print(c.size)
