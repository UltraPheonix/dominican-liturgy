# every place in vol 1 pdf 770-1311 that speaks of a Memoria: page + heading + text
import json,re,os,sys
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    p='/tmp/w09/breviarium_1909_v1/p%04d.json'%n
    if not os.path.exists(p): continue
    B=[re.sub(r'\s+',' ',re.sub(r'-\n','',x.get('text') or '')) for x in lj(p)]
    for i,t in enumerate(B):
        if re.search(r'Memori(a|am|æ|as)\b',t) and len(t)<900: print(n,'|',t[:420],'>>',(B[i+1][:110] if i+1<len(B) else ''))
