# pg.py BOOKPAGE OUT.png [x0 y0 x1 y1] : crop of the Caeremoniale page (300 dpi scaled)
import sys,subprocess
from PIL import Image
PDF='/mnt/user-data/uploads/overnight/pdfs/1869_Caeremoniale_juxta_ritum_OP_IA_Google_copy2.pdf'; OFF=int(open('/tmp/qc/out/posture/off').read())
Image.MAX_IMAGE_PIXELS=None
def crop(p,box=(0,0,1,1),w=1000):
    subprocess.run(['pdftoppm','-r','200','-f',str(p+OFF),'-l',str(p+OFF),'-gray','-png','-singlefile',PDF,'/tmp/qc/out/posture/img/_p'],check=True)
    im=Image.open('/tmp/qc/out/posture/img/_p.png'); W,H=im.size
    im=im.crop((int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)))
    return im.resize((w,int(im.size[1]*w/im.size[0])),Image.LANCZOS)
if __name__=='__main__':
    b=tuple(float(x) for x in sys.argv[3:7]) or (0,0,1,1); crop(int(sys.argv[1]),b).save(sys.argv[2])
