"""ordo.py YEAR MM-DD MM-DD [width]: machine reading of a printed Ordo, one line a day."""
import json,os,sys
y,a,b=sys.argv[1:4];w=int(sys.argv[4]) if len(sys.argv)>4 else 520
for m in range(1,13):
    for d in range(1,32):
        k='%02d-%02d'%(m,d)
        if k<a or k>b: continue
        p='/home/claude/labels/labels_ordo_%s/%s.json'%(y,k)
        if not os.path.exists(p): continue
        J=json.load(open(p));print('['+k+']',' '.join(str(x[2]) if isinstance(x,list) else str(x) for x in J['blocks'])[:w])
