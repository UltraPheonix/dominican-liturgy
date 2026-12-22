import sys,os,numpy as np,subprocess,glob
sys.path.insert(0,'/home/claude/dominican-liturgy/tools/pdfomr')
from m39app import staves,deskew
from PIL import Image
for pp in map(int,sys.argv[1:]):
    pg=pp+16; f0='tmp/n'
    subprocess.run(['pdfimages','-f',str(pg),'-l',str(pg),'-png','/mnt/user-data/uploads/overnight/pdfs/1913_Processionarium_Cormier.pdf',f0],check=True)
    fs=glob.glob(f0+'-*.png'); f=max(fs,key=lambda x:Image.open(x).size[0]); g0=Image.open(f).convert('L')
    im=g0.resize((int(g0.width*1.5),int(g0.height*1.5)),Image.LANCZOS); g,a=deskew(np.array(im).astype(float)); np.save('tmp/proc_%d.npy'%pg,g.astype(np.uint8))
    for x in fs: os.remove(x)
    print(pp,g.shape,len(staves(g)))
