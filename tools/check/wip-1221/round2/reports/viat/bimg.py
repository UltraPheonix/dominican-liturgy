import subprocess,sys
from PIL import Image
# bimg.py BOOK PDF OUT [x0 y0 x1 y1] [w]
b,n,o=sys.argv[1:4]; c=sys.argv[4:8]; w=int(sys.argv[8]) if len(sys.argv)>8 else 1100
subprocess.run(['nice','python3','-W','ignore','/tmp/qc/t/q.py','img',b,n,f'img/{o}.png']+c,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
im=Image.open(f'img/{o}.png').convert('L'); s=w/im.size[0]; im.resize((w,int(im.size[1]*s)),Image.LANCZOS).save(f'img/{o}.png'); print(o,im.size)
