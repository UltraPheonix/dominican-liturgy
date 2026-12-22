from lib import *
import glob,unicodedata,pickle,sys
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe').replace('j','i').replace('J','I')
    return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
W=lambda s: re.findall(r'[a-z]+',na(s))
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
G=set(); prev=[]
for n in range(80,2193):
    p='/home/claude/b1924/breviarium_1924/p%04d.json'%n
    if not os.path.exists(p): continue
    t=' '.join(b.get('text','') for b in lj(p) if 'eader' not in b.get('category','') or 'Section' in b.get('category',''))
    t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'-\s*\n\s*','',t); t=re.sub(r'(?<=[a-zà-ÿ])-\s+(?=[a-zà-ÿ])','',t)
    w=prev[-3:]+W(t)
    for i in range(len(w)-2): G.add(hash((w[i],w[i+1],w[i+2])))
    prev=w
seen={}
for f in sorted(f for D in DS for f in glob.glob(D+'/20*/*.json')):
    D=json.load(open(f)); d=f[-12:-5]
    for h in D['h']:
        mart=False
        for r in D['h'][h]:
            for L in T(D,r[0]).split('\n'):
                if L.startswith('<h>'): mart=('Martyrol' in L)
                if mart or L.startswith('§') or '⟨' in L: continue
                q=re.sub(r'<[^>]+>',' ',L); q=re.sub(r'⟦\w+⟧','',q)
                if len(q)<30 or q in seen: continue
                seen[q]=(d,h)
bad=[]
for q,(d,h) in seen.items():
    w=W(q); m=[' '.join(w[i:i+3]) for i in range(len(w)-2) if hash((w[i],w[i+1],w[i+2])) not in G]
    if m: bad.append((d,h,len(m),m[:3],q[:60]))
print(len(seen),len(bad))
json.dump(bad,open('ng_bad.json','w'),ensure_ascii=False)
live=set()
for f in glob.glob(M+'/20*/*.json'):
    D=json.load(open(f))
    for v in D['b'].values():
        for L in v.split('\n'): live.add(re.sub(r'⟦\w+⟧','',re.sub(r'<[^>]+>',' ',L)))
for v in C.values():
    for L in (v if isinstance(v,str) else '').split('\n'): live.add(re.sub(r'⟦\w+⟧','',re.sub(r'<[^>]+>',' ',L)))
print('new lines',sum(q not in live for q in seen))
for d,h,n,m,q in bad:
    full=[x for x in seen if x.startswith(q)]
    if any(x not in live for x in full): print(d,h[:4],n,m,'|',q[:40])
