import sys,json,re
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
a,b,w=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
for n in range(a,b+1):
    print('=== pdf',n)
    for x in lj('/tmp/w09/breviarium_1909_v2/p%04d.json'%n):
        t=re.sub(r'-\s*\n\s*','',x.get('text') or ''); t=re.sub(r'\s*\n\s*',' / ',t)
        if t: print(t[:w]+('…' if len(t)>w else ''))
