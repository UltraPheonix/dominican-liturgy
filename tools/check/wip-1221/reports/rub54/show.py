import sys
from lib import *
d=D.date.fromisoformat(sys.argv[1]); H=sys.argv[2].split(','); w=int(sys.argv[3]) if len(sys.argv)>3 else 160; only=sys.argv[4] if len(sys.argv)>4 else None; full=len(sys.argv)>5
x=day(d); print('##',d,x.title,'~',x.rank)
for h in H:
    print('######',h)
    for hd,ls in blocks(x,h):
        if only and not re.search(only,hd): continue
        print('['+hd+']')
        if hd=='Conclusio' and not full: 
            print('   ',' | '.join(re.sub('<.*?>','',l)[:60] for f,l in ls if not l.startswith('<n>') and 'n' not in f)); continue
        for f,l in ls:
            if ('n' in f or l.startswith('<n>') and f) and not full: continue
            l=l.replace('<r>','').replace('</r>','')
            if l.strip(): print('   ',(f+': ' if f else '')+(l if len(l)<=w else l[:w//2]+' … '+l[-w//2:]))
