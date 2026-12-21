# P.py A B [w] : pages of vol 1, one line per block, cut
import sys,json,re,os
w=int(sys.argv[3]) if len(sys.argv)>3 else 170
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    p='/tmp/w09/breviarium_1909_v1/p%04d.json'%n
    print('@@',n)
    for x in (lj(p) if os.path.exists(p) else []):
        t=re.sub(r'-\n','',x.get('text') or '').replace('\n',' ')
        t=re.sub(r'^#+ ','## ',t); print(' ',t if len(t)<=w else t[:w]+'…')
