# wz.py OUT.png PAGEFILE:regex ... : crop the words tesseract finds matching regex, tile them with labels
import sys,subprocess,re
from PIL import Image,ImageDraw
import unicodedata
def bare(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
T=[];O='/tmp/qc/out/rites/img/'
for a in sys.argv[2:]:
    f,rx=a.split(':',1); im=Image.open(O+f+'.png').convert('L')
    t=subprocess.run(['nice','tesseract',O+f+'.png','-','-l','ita+eng','--psm','6','tsv'],capture_output=True,text=True).stdout
    for l in t.split('\n')[1:]:
        c=l.split('\t')
        if len(c)>11 and re.search(rx,bare(c[11])):
            x,y,w,h=map(int,c[6:10]); T.append((f+' '+c[11],im.crop((x-6,y-14,x+w+6,y+h+10))))
Y=sum(max(80,i.height*2)+26 for _,i in T); s=Image.new('L',(900,max(Y,10)),255); d=ImageDraw.Draw(s); y=0
for n,i in T: d.text((4,y),n.encode('ascii','replace').decode(),fill=0); i2=i.resize((i.width*2,i.height*2),Image.LANCZOS); s.paste(i2,(4,y+16)); y+=max(80,i2.height)+26
s.save(sys.argv[1]); print(s.size,[n for n,_ in T])
