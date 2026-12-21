# pg.py OUT DPI v:page ... : pages of the 1909 Breviary side by side
import sys,subprocess
from PIL import Image
I=[]
for a in sys.argv[3:]:
    v,n=a.split(':'); o='/tmp/b09/p%s_%s_%s'%(v,n,sys.argv[2])
    subprocess.run(['pdftoppm','-f',n,'-l',n,'-r',sys.argv[2],'-gray','-png','-singlefile','/tmp/b09/b%s.pdf'%v,o],check=True); im=Image.open(o+'.png'); w=im.width; I.append(im.crop((int(w*.12),0,int(w*.86),im.height)))
W=sum(i.width for i in I); c=Image.new('L',(W,max(i.height for i in I)),255); x=0
for i in I: c.paste(i,(x,0)); x+=i.width
c.save(sys.argv[1]); print(c.size)
