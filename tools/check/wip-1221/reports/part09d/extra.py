import json,re,sys
sys.path.insert(0,'.')
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
L=json.load(open('/tmp/qc/part/list_09d.json'))
KEY=re.compile(r'(\bpagg?\.|\bMemoria\b|\bMemoriæ\b|\bMemoriam\b|\bdica[nt]|\bdicitur\b|\bdicuntur\b|\bdicendi?\b|\bfiat\b|\bfiant\b|\bomitt|\bomiss|\blega[tn]|\blecta\b|\blegend|\butrisque\b|\bExtra T|\bextra T|\bTempore P|\binfra Oct|\bInfra Oct|\but supra|\but in\b.*(Festo|Vesperis|Communi|Laud)|\bde Communi|\btransf[ei]r|\btransl)')
W=re.compile(r'(Lectio [ijvx]+|léctio|Homil[íi]a)')
out=[]
for n in range(247,1114):
    lst=[re.sub(r'\W+','',x['t']) for x in L if x['p'] in(n,n-1)]
    for x in lj('/tmp/w09/breviarium_1909_v2/p%04d.json'%n):
        t=re.sub(r'-\s*\n\s*','',x.get('text') or ''); t=re.sub(r'\s*\n\s*',' ',t).strip()
        if not t or len(t)>900 or not KEY.search(t): continue
        k=re.sub(r'\W+','',t)
        if any(k[:60] in a or a[:60] in k for a in lst): continue
        out.append((n,t))
json.dump(out,open('extra.json','w'),ensure_ascii=False)
print(len(out),sum(len(t) for _,t in out))
