# fo.py SCAN... : crop each half page of the Formularium to its frame, at native scale -> fo_<scan><L|R>.png
import sys,pymupdf
from PIL import Image
d=pymupdf.open('/home/claude/rites/formularium_1913.pdf')
for n in map(int,sys.argv[1:]):
    p=d[n-1]; z=200/72
    r=p.rect
    for s,c in (('L',pymupdf.Rect(r.x0+r.width*.18,r.y0+r.height*.10,r.x0+r.width*.475,r.y0+r.height*.90)),('R',pymupdf.Rect(r.x0+r.width*.525,r.y0+r.height*.10,r.x0+r.width*.83,r.y0+r.height*.90))):
        pm=p.get_pixmap(dpi=165,clip=c); pm.save('/tmp/qc/out/rites/img/fo_%02d%s.png'%(n,s)); print(n,s,pm.width,pm.height)
