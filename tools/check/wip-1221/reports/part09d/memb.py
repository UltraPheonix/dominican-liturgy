import json,re,sys
sys.argv=[sys.argv[0]]+sys.argv[1:]
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
a,b=int(sys.argv[1]),int(sys.argv[2]); B=[]
for n in range(a,b+1):
    for x in lj('/tmp/w09/breviarium_1909_v2/p%04d.json'%n):
        t=re.sub(r'-\s*\n\s*','',x.get('text') or ''); t=re.sub(r'\s*\n\s*',' ',t)
        if t: B.append((n,t))
i=0
while i<len(B):
    n,t=B[i]
    if re.search(r'Memoria[me]?\b',t) and len(t)<700:
        s=[t[:230]]
        j=i+1
        while j<len(B) and j<i+4 and not re.search(r'Memoria[me]?\b|Nocturno|NOCTURNO|HORAS|AD (LAUD|VESP|II)',B[j][1]):
            s.append(B[j][1][:75]); j+=1
        print(n,' | '.join(s)); i=j
    else: i+=1
