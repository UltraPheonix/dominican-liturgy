import sys;sys.path.insert(0,'/tmp/qc/out/part09a')
from ft import *
# z.py DATE HOURS W : one line per hour, all features very short, notes kept
W=int(sys.argv[3]) if len(sys.argv)>3 else 70
for d in sys.argv[1].split(','):
    D=load(d);print('=====',d,title(D)[:60])
    for h in sys.argv[2].split(','):
        o=[]
        for k,v in feats(D,h):
            if k=='ps': v=re.sub('«(.{22}).*?»',r'«\1»',v)
            if k.startswith('hymn.pen') or 'Breviarium p. 29' in v or 'Quando vero plures' in v or 'Si immediate non' in v: continue
            o.append(k.replace('Responsorium','R').replace('note:','n:')+'='+v[:W])
        print('##',h[:5],' ; '.join(o))
