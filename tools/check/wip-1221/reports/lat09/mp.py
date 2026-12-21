import pymupdf,sys
from PIL import Image
d=pymupdf.open('/tmp/mart/m.pdf')
def sheet(pages,out,dpi=95):
    ims=[]
    for n in pages:
        d[n-1].get_pixmap(dpi=dpi).save('/tmp/qc/out/lat09/_t.png');ims.append(Image.open('/tmp/qc/out/lat09/_t.png').copy())
    W=Image.new('RGB',(sum(i.width for i in ims),max(i.height for i in ims)),'white');x=0
    for i in ims: W.paste(i,(x,0));x+=i.width
    W.save(out);print(out,W.size)
if __name__=='__main__': sheet([int(x) for x in sys.argv[2:]],sys.argv[1])
