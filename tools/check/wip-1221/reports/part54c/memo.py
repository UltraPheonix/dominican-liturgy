import re,os,datetime
from tab import load,secs
from hom import na,MO,seq
P=re.compile(r'(\[(?:Text|Sect|Titl|List)\]\s*(?:#+\s*)?(?:Die|DIE)\s+(\d+)\s+(\w+))|((In j Vesperis et Laudibus|Item in j Vesperis et Laudibus|In Laudibus|In j Vesperis|In \(j Vesperis et\) Laudibus|Fiat|Memoria in j Vesperis et Laudibus|Memoria in Laudibus|fiat)\s*(?:fiat\s+)?Memoria (?:de )?(S\w*\.? [^.\[]{3,70}))')
cur=None
STOP=set('sanctae sancti sanctorum papae et mart martyris martyrum virginis virg confessoris episcopi conf abbatis presbyteri primi eremitae sociorum doctoris ecclesiae episc viduae i ii'.split())
for n,t in seq:
    for m in P.finditer(t):
        if m.group(1):
            mo=MO.get(na(m.group(3)).strip())
            if mo: cur=(mo,int(m.group(2)))
        else:
            kind=m.group(5); nm=m.group(6).strip()
            key=[w for w in na(nm).split() if len(w)>4 and w not in STOP][:3]
            for y in (2026,2027):
                d='%d-%02d-%02d'%(y,cur[0],cur[1])
                if not os.path.exists('g/%s.txt'%d): continue
                p=str(datetime.date.fromisoformat(d)-datetime.timedelta(1))
                r=load(d); L=[s for s,b in secs(r.get('L',[])) if s.startswith('Memoria')]
                V=[]
                if os.path.exists('g/%s.txt'%p): V=[s for s,b in secs(load(p).get('V',[])) if s.startswith('Memoria')]
                hl=any(k[:6] in na(' '.join(L)) for k in key); hv=any(k[:6] in na(' '.join(V)) for k in key)
                wantV='j Vesp' in kind
                flag='OK ' if hl and (hv==wantV) else 'XX '
                print(flag,n,d,kind[:26],'|',nm[:40],'| L',hl,'V',hv,'|',r['t'][:48],'| prevV:',(load(p)['t'][:40] if V is not None and os.path.exists('g/%s.txt'%p) else ''))
