import sys; sys.path[:0]=['/tmp/qc/out/revlat']
from pg import pic
from PIL import Image
# two.py out  page side y0 y1 [page side y0 y1 ...]  side by side
a=sys.argv[2:]; I=[]
for k in range(0,len(a),4):
    X=(.145,.50) if a[k+1]=='L' else (.505,.865); I.append(pic('25',int(a[k]),(X[0],float(a[k+2]),X[1],float(a[k+3])),760))
S=Image.new('L',(sum(i.width for i in I),max(i.height for i in I)),255); x=0
for i in I: S.paste(i,(x,0)); x+=i.width
S.save(sys.argv[1]); print(S.size)
