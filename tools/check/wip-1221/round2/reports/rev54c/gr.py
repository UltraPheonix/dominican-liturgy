from lib import *
import sys,glob,unicodedata
def na(s): return ''.join(c for c in unicodedata.normalize('NFD',s.replace('æ','ae').replace('ǽ','ae')) if not unicodedata.combining(c)).lower()
ds=sorted({f[-12:-8].replace('/','')+'-'+f[-7:-5] if 0 else f.split('/')[-2]+'-'+f.split('/')[-1][:-5] for f in glob.glob(M+'/20*/*.json')})
pats=[re.compile(na(p)) for p in sys.argv[1:]]
hit={p.pattern:[] for p in pats}; ex={}
for s in ds:
    if s<'2026-12-22': continue
    D=day(s)
    for h in D['h']:
        for r in D['h'][h]:
            for col in (0,1):
                t=na(T(D,r[col])) if len(r)>col and isinstance(r[col],str) else ''
                for p in pats:
                    m=p.search(t)
                    if m: hit[p.pattern].append((s[5:],h[:4],col)); ex.setdefault(p.pattern,T(D,r[col])[max(0,m.start()-60):m.end()+160])
for p,v in hit.items(): print(p,len(v),v[:14],'|',ex.get(p,'')[:260].replace('\n',' / '))
