from lib import *
import sys,unicodedata,functools
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe').replace('j','i').replace('J','I')
    return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
W=lambda s: re.findall(r'[a-z]+',na(s))
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
@functools.lru_cache(None)
def pg(n):
    p='/home/claude/b1924/breviarium_1924/p%04d.json'%n
    if not os.path.exists(p): return ''
    t=' '.join(b.get('text','') for b in lj(p)); t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'-\s*\n\s*','',t)
    return ' '+' '.join(W(t))+' '
for s in sys.argv[1:]:
    D=day(s); n=ok=0; bad=[]
    for h in D['h']:
        if h=='Defunctorum': continue
        for r in D['h'][h]:
            c=D['k'].get(r[0]) or ''; ps=set()
            for a,b in re.findall(r'pdf (\d+)(?:-(\d+))?',c): ps|=set(range(int(a),int(b or a)+1))
            t=T(D,r[0])
            if 'Martyrol' in t[:60]: continue
            for L in t.split('\n'):
                if L.startswith('§') or '⟨' in L or '<n>' in L or L.startswith('<h>') or re.match(r'⟦',L): continue
                w=W(re.sub(r'^(<r>[^<]*</r>)','',re.sub('<br>',' ',L)))
                if len(w)<6: continue
                n+=1; k=' '+' '.join(w[1:5])+' '
                if any(k in pg(x)+pg(x+1) for x in ps): ok+=1
                else: bad.append((h[:4],sorted(ps)[:3],' '.join(w[:7])))
    print(s,n,ok)
    seen=set()
    for b in bad:
        if b[2] not in seen: print('   ',b); seen.add(b[2])
