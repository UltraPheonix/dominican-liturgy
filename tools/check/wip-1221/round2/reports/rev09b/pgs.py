# compact: antiphons, versicles, responsory incipits, chapters, rubrics of pages
import sys,re
from corp import lj
v,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); w=int(sys.argv[4]) if len(sys.argv)>4 else 110
for n in range(a,b+1):
    o=[]
    for x in lj('/tmp/w09/breviarium_1909_v%s/p%04d.json'%(v,n)):
        if x.get('category') in('Page-header','Page-footer'): continue
        for t in (x.get('text') or '').replace('-\n','').split('\n\n'):
            t=t.replace('\n',' ').strip()
            if re.match(r"^[A-ZÆŒ].*[,:;.] ?\*",t) and 'Aña' not in t and not t.startswith(('R','V','Inv','Y')): continue
            o.append(t if len(t)<=w else t[:w*2//3]+'…'+t[-w//3:])
    print('=== pdf',n,' | '.join(o))
