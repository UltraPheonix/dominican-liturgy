import sys,json,os,glob
y=sys.argv[1]
for d in sys.argv[2:]:
    for p in glob.glob('/home/claude/labels/labels_ordo_%s/%s.json'%(y,d)):
        J=json.load(open(p));print('==',y,d,'\n'.join(str(b[2]) if isinstance(b,list) else str(b) for b in J['blocks'])[:1200])
