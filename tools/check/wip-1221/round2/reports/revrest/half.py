import sys; sys.path[:0]=['/tmp/qc/out/revlat']
from pg import pic
# half.py page side out [y0 y1 width]
p=int(sys.argv[1]); s=sys.argv[2]; y0,y1=(float(sys.argv[4]),float(sys.argv[5])) if len(sys.argv)>5 else (.1,.95); w=int(sys.argv[6]) if len(sys.argv)>6 else 900
X=(.145,.50) if s=='L' else (.505,.865)
im=pic('25',p,(X[0],y0,X[1],y1),w); im.save(sys.argv[3]); print(im.size)
