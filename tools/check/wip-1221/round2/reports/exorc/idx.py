import json,re,os,sys
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
d,a,b,off=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
for n in range(a,b+1):
    p='%s/p%04d.json'%(d,n)
    if not os.path.exists(p): print(n,'-'); continue
    j=lj(p); h=[x['text'].replace('\n',' ')[:80] for x in j if 'eader' in (x['category'] or '') or 'itle' in (x['category'] or '')]
    print(n,n-off,' | '.join(h)[:300])
