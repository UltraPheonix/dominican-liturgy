# pages of the Formularium 1913 as pictures: ff.py N... (pdf page = two book pages)
import sys,pymupdf
d=pymupdf.open('/home/claude/rites/formularium_1913.pdf')
for n in map(int,sys.argv[1:]):
    p=d[n-1]; pm=p.get_pixmap(dpi=int(1500/(p.rect.width/72)),colorspace=pymupdf.csGRAY); pm.save('/tmp/qc/out/chap/img/f_%03d.png'%n); print(n,pm.width,pm.height)
