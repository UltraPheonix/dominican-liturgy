import csv,sys,re,unicodedata,json,subprocess,os
from PIL import Image
def bare(w): return ''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c)).lower()
def find(p,word):
    res=[]
    for pp in (p-1,p,p+1):
        try: rows=list(csv.reader(open('/tmp/m25/t/p%04d.tsv'%pp,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
        except Exception: continue
        for r in rows:
            if len(r)>=12 and r[0]=='5' and bare(r[11])[:5]==bare(word)[:5]: res.append((pp,int(r[6]),int(r[7]),int(r[8]),int(r[9]),r[11]))
    return res
def crop(p,box,out,dpi=200,pad=(250,40)):
    f='/tmp/qc/out/lat54/w/mm_%d.png'%p
    if not os.path.exists(f): subprocess.run(['pdftoppm','-f',str(p),'-l',str(p),'-r',str(dpi),'-png','-singlefile','/mnt/user-data/uploads/overnight/pdfs/martyrologium_1925.pdf',f[:-4]])
    im=Image.open(f); s=im.size[0]/5233.0  # tess frame width 5233?
    return im,s
if __name__=='__main__':
    p=int(sys.argv[1]); 
    for w in sys.argv[2:]: print(w,find(p,w))
