# pg.py VOL A B [W]: machine text of pages, long texts shortened
import sys
sys.argv=[sys.argv[0]]+sys.argv[1:]
from corp import lj
v,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); w=int(sys.argv[4]) if len(sys.argv)>4 else 200
for n in range(a,b+1):
    print('=== pdf',n)
    for x in lj('/tmp/w09/breviarium_1909_v%s/p%04d.json'%(v,n)):
        if x.get('category') in('Page-header','Page-footer'): continue
        t=(x.get('text') or '').replace('-\n','').replace('\n',' ')
        print(t if len(t)<=w else t[:w*2//3]+' … '+t[-w//3:])
