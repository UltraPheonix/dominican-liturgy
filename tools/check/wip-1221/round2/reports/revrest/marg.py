import sys,json,re,pickle
sys.path[:0]=['/tmp/qc/out/revlat','/tmp/qc/out/revrest']
from pg import pic; from crop import page
import numpy as np
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
d=json.load(open('/tmp/qc/out/revlat/la_restore.json'))
MW=pickle.load(open('/tmp/qc/out/revlat/w/mw.pkl','rb'))
def pdf(p):
    # printed number of the page read in the head line
    for q in (range(p+9,p+17)):
        W,H,L=MW[q-1]
        if any(w==str(p) and min(b,t)<.14*H for w,l,b,r,t in L): return q
    off=lambda p:15 if p<60 else 13 if p<193 else 12 if p<235 else 10
    return -(p+off(p))
if __name__=='__main__':
    P=[]
    for i in range(8,47):
        for p in re.findall(r'p\. (\d+)(?:-(\d+))?(?! \(IA)',d[i]['page']):
            for q in p:
                if q and (i,int(q)) not in P and not(i==39 and q=='5'): P.append((i,int(q)))
    out=[(i,p,pdf(p)) for i,p in P]; print(out)
    print(page('m',30).get_images())
